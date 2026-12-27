#!/usr/bin/env python3
"""Validate exact canonical-to-index records and the local read-only API."""
from __future__ import annotations

import argparse
from collections import Counter
from contextlib import closing
from html.parser import HTMLParser
import json
from pathlib import Path
from reading_quality import reading_status
import re
import sqlite3
import threading
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

from build_store import DEFAULT_DATABASE, ROOT, display_versions, input_manifest, jsonl_records, read_json, search_normalize, store_is_current
from serve import APIError, ReaderServer, open_store, query_api, search_store


def require(condition, message):
    if not condition:
        raise AssertionError(message)


class MarkupAudit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.labels, self.controls, self.assets = [], [], [], []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "label" and "for" in attrs:
            self.labels.append(attrs["for"])
        if tag in {"input", "select", "textarea"}:
            self.controls.append(attrs.get("id"))
        if tag == "script" and attrs.get("src"):
            self.assets.append(attrs["src"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.assets.append(attrs["href"])


def exact_records(connection, table, records, *, id_field="id", db_id="id"):
    count = 0
    for record in records:
        row = connection.execute(f"SELECT record_json FROM {table} WHERE {db_id}=?", (record[id_field],)).fetchone()
        require(row is not None, f"Missing {table} record {record[id_field]}")
        require(json.loads(row[0]) == record, f"Changed canonical {table} record {record[id_field]}")
        count += 1
    actual = connection.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
    require(actual == count, f"Unexpected {table} rows: {actual} != {count}")
    return count


def validate_store(root=ROOT, db_path=None, *, check_http=True):
    root = Path(root).resolve()
    database = Path(db_path) if db_path else root / DEFAULT_DATABASE
    require(database.is_file(), "Missing derived index. Run python scripts/build_store.py.")
    require(store_is_current(root, database), "Derived index is stale. Rebuild it from the current canonical files.")
    fingerprint = input_manifest(root)["fingerprint"]
    result = {"database": str(database), "checks": []}
    markup = MarkupAudit()
    markup.feed((root / "web/library/index.html").read_text(encoding="utf-8"))
    javascript = (root / "web/library/app.js").read_text(encoding="utf-8")
    ids_used = set(re.findall(r'\$\("([a-z-]+)"\)', javascript))
    require(len(markup.ids) == len(set(markup.ids)), "Duplicate HTML IDs")
    require(not ids_used - set(markup.ids), "JavaScript refers to a missing static DOM ID")
    require(all(control in markup.labels for control in markup.controls), "Unlabelled form control")
    require(all(asset.startswith("/") for asset in markup.assets), "Reader requires an external static asset")
    require("innerHTML" not in javascript and "insertAdjacentHTML" not in javascript, "Source strings may enter an HTML parsing sink")
    result["checks"].append("Static DOM IDs, JavaScript ID references, form labels, local assets and text-node rendering checks passed")
    with closing(open_store(database)) as connection:
        require(connection.execute("PRAGMA integrity_check").fetchone()[0] == "ok", "SQLite integrity check failed")
        require(not connection.execute("PRAGMA foreign_key_check").fetchall(), "SQLite foreign keys are broken")
        counts = {}
        counts["works"] = exact_records(connection, "works", read_json(root / "data/text-catalogue.json")["works"])
        counts["sources"] = exact_records(connection, "sources", read_json(root / "data/source-register.json")["sources"])
        per_work = Counter()
        source_counts = Counter()
        first_passage = None
        for path in sorted(root.glob("corpus/normalized/*.jsonl")):
            for line_number, record in jsonl_records(path):
                first_passage = first_passage or record
                row = connection.execute("SELECT * FROM passages WHERE id=?", (record["id"],)).fetchone()
                require(row is not None, f"Missing passage {record['id']}")
                require(json.loads(row["record_json"]) == record, f"Canonical passage changed: {record['id']}")
                require(row["canonical_path"] == str(path.relative_to(root)) and row["canonical_line"] == line_number, f"Lost normalized location for {record['id']}")
                require(row["source_id"] == record["source_id"] and row["work_id"] == record["work_id"], f"Wrong passage provenance for {record['id']}")
                require(row["display_text"] == "\n\n".join(version["text"] for version in display_versions(record)), f"Display text changed for {record['id']}")
                per_work[record["work_id"]] += 1
                source_counts[record["source_id"]] += 1
                require(row["ordinal"] == per_work[record["work_id"]], f"Source ordering changed for {record['id']}")
        counts["structured_passages"] = sum(per_work.values())
        counts["structured_works"] = len(per_work)
        require(connection.execute("SELECT count(*) FROM passages").fetchone()[0] == counts["structured_passages"], "Extra passage records")

        views = []
        view_counts = Counter()
        for path in sorted(root.glob("corpus/source-views/*.jsonl")):
            for line_number, record in jsonl_records(path):
                views.append(record)
                view_counts[record["work_id"]] += 1
                require(record.get("counts_as_structured_passage") is False and record.get("counts_as_read") is False, "Source views must not promote passage/read counts")
                row = connection.execute("SELECT * FROM source_views WHERE id=?", (record["id"],)).fetchone()
                require(row is not None and row["canonical_line"] == line_number and row["canonical_path"] == str(path.relative_to(root)), "Wrong source-view canonical location")
                require(row["display_text"] == record.get("text", record.get("source_text", "")), "Source-view display differs from canonical text")
        counts["source_views"] = exact_records(connection, "source_views", views)

        translations = []
        translation_counts = Counter()
        translation_sources = {source["id"]: source for source in read_json(root / "data/source-register.json")["sources"]}
        for path in sorted(root.glob("corpus/translations/*.jsonl")):
            for line_number, record in jsonl_records(path):
                translations.append(record)
                translation_counts[record["work_id"]] += 1
                require(all(record.get(field) is False for field in
                            ("counts_as_structured_passage", "counts_as_read", "independently_reviewed")),
                        "An imported translation must not promote Sanskrit passage, reading or review counts")
                source = translation_sources[record["source_id"]]
                require(source.get("text_type") == "translation" and
                        source.get("coverage", {}).get("counts_as_acquired_primary") is False,
                        "Translation source was confused with acquired primary text")
                row = connection.execute("SELECT * FROM translations WHERE id=?", (record["id"],)).fetchone()
                require(row is not None and row["canonical_line"] == line_number and row["canonical_path"] == str(path.relative_to(root)), "Wrong translation canonical location")
                require(row["display_text"] == record["text"], "Translation display differs from the captured edition")
                require(row["language"] == record["language"] == "en", "Translation language changed")
                require(row["translator"] == record["translator"] and row["edition_title"] == record["edition_title"], "Translation attribution changed")
                require(row["source_id"] == record["source_id"] and row["work_id"] == record["work_id"], "Translation provenance changed")
                require(row["ordinal"] == translation_counts[record["work_id"]], "Translation section order changed")
        counts["translation_records"] = exact_records(connection, "translations", translations)
        counts["translation_works"] = len(translation_counts)

        word_records, narrative_records, token_records, document_count = [], [], [], 0
        for kind, pattern, records_key in [("word", "data/readings/*.json", "verses"), ("narrative", "data/narrative-readings/*.json", "passages")]:
            for path in sorted(root.glob(pattern)):
                document = read_json(path)
                row = connection.execute("SELECT record_json,canonical_path FROM reading_documents WHERE id=?", (f"{kind}:{document.get('id', path.stem)}",)).fetchone()
                require(row is not None and json.loads(row[0]) == document and row[1] == str(path.relative_to(root)), f"Reading document changed: {path.name}")
                document_count += 1
                (word_records if kind == "word" else narrative_records).extend(document[records_key])
        for path in sorted(root.glob("data/word-ledgers/*.json")):
            document = read_json(path)
            row = connection.execute("SELECT record_json,canonical_path FROM reading_documents WHERE id=?", (f"source_tokens:{document['ledger_id']}",)).fetchone()
            require(row is not None and json.loads(row[0]) == document and row[1] == str(path.relative_to(root)), f"Source-token document changed: {path.name}")
            document_count += 1
            token_records.extend(document["passages"])
        require(connection.execute("SELECT count(*) FROM reading_documents").fetchone()[0] == document_count, "Extra reading documents")
        total = exact_records(connection, "readings", word_records, db_id="passage_id")
        counts["word_drafts"] = sum(reading_status(record) == "draft" for record in word_records)
        counts["word_studies"] = total - counts["word_drafts"]
        counts["narrative_studies"] = exact_records(connection, "narrative_readings", narrative_records, db_id="passage_id")
        counts["source_token_studies"] = exact_records(connection, "word_ledgers", token_records, db_id="passage_id")
        counts["source_graphic_tokens"] = sum(len(record["source_tokens"]) for record in token_records)
        counts["token_analysis_groups"] = sum(len(record["analysis_groups"]) for record in token_records)
        counts["token_teaching_components"] = sum(len(group["components"]) for record in token_records for group in record["analysis_groups"])
        counts["word_entries"] = sum(len(record["words"]) for record in word_records)
        counts["source_pada_units"] = sum(record.get("source_pada_unit_count", 0) for record in word_records)
        counts["independent_reviews"] = connection.execute("SELECT count(*) FROM (SELECT passage_id FROM readings WHERE independently_reviewed=1 UNION SELECT passage_id FROM narrative_readings WHERE independently_reviewed=1 UNION SELECT passage_id FROM word_ledgers WHERE independently_reviewed=1)").fetchone()[0]
        for record in word_records:
            row = connection.execute("SELECT word_count,source_unit_count FROM readings WHERE passage_id=?", (record["id"],)).fetchone()
            require(tuple(row) == (len(record["words"]), record.get("source_pada_unit_count", 0)), "Word accounting changed")
        for record in token_records:
            row = connection.execute("SELECT source_token_count,analysis_group_count,teaching_component_count FROM word_ledgers WHERE passage_id=?", (record["id"],)).fetchone()
            require(tuple(row) == (len(record["source_tokens"]), len(record["analysis_groups"]), sum(len(group["components"]) for group in record["analysis_groups"])), "Graphic-token accounting changed")

        entities_path = root / "data/knowledge/entities.json"
        entities = read_json(entities_path)["entities"] if entities_path.is_file() else []
        counts["entities"] = exact_records(connection, "knowledge_entities", entities)
        assertions_path = root / "data/knowledge/assertions.jsonl"
        assertions = [record for _, record in jsonl_records(assertions_path)] if assertions_path.is_file() else []
        counts["assertions"] = exact_records(connection, "assertions", assertions)
        expected_evidence = sorted((assertion["id"], json.dumps(evidence, ensure_ascii=False, sort_keys=True)) for assertion in assertions for evidence in assertion.get("evidence", []))
        actual_evidence = sorted((row[0], json.dumps(json.loads(row[1]), ensure_ascii=False, sort_keys=True)) for row in connection.execute("SELECT assertion_id,record_json FROM assertion_evidence"))
        require(actual_evidence == expected_evidence, "Assertion evidence changed in index")
        counts["evidence_links"] = len(expected_evidence)
        relations_path = root / "data/knowledge/relations.jsonl"
        relations = [record for _, record in jsonl_records(relations_path)] if relations_path.is_file() else []
        counts["assertion_relations"] = exact_records(connection, "assertion_relations", relations)

        meta = query_api(connection, "/api/meta")
        checkpoint = read_json(root / "data/reading-checkpoint.json")
        require(meta["next_word_study"] == checkpoint["next_passage"], "Reader and checkpoint disagree")
        require(counts["word_studies"] == len(checkpoint["completed_first_pass"]), "Drafts inflated study count")
        require(meta["counts"] == counts, "Metadata counts differ from canonical records")
        require(meta["fingerprint"] == fingerprint, "Index fingerprint differs")
        for row in connection.execute("SELECT * FROM works"):
            work_id = row["id"]
            require(row["passage_count"] == per_work[work_id], f"Per-work passage count differs: {work_id}")
            require(row["source_view_count"] == view_counts[work_id], f"Per-work source-view count differs: {work_id}")
            require(row["translation_count"] == translation_counts[work_id], f"Per-work translation count differs: {work_id}")
            primary_sources = [json.loads(item[0]) for item in connection.execute(
                "SELECT s.record_json FROM sources s JOIN work_sources w ON w.source_id=s.id WHERE w.work_id=?", (work_id,))]
            expected_primary = sum(bool(source.get("local_files")) and source.get("text_type") != "translation"
                                   and source.get("coverage", {}).get("counts_as_acquired_primary") is not False
                                   for source in primary_sources)
            require(row["acquired_source_count"] == expected_primary, "Published translations inflated acquired primary-source counts")
            expected_words = connection.execute("SELECT count(*) FROM readings r JOIN passages p ON r.passage_id=p.id WHERE p.work_id=? AND r.status!='draft'", (work_id,)).fetchone()[0]
            expected_narratives = connection.execute("SELECT count(*) FROM narrative_readings n JOIN passages p ON n.passage_id=p.id WHERE p.work_id=?", (work_id,)).fetchone()[0]
            expected_tokens = connection.execute("SELECT count(*) FROM word_ledgers l JOIN passages p ON l.passage_id=p.id WHERE p.work_id=?", (work_id,)).fetchone()[0]
            require((row["reading_count"], row["narrative_count"], row["token_ledger_count"]) == (expected_words, expected_narratives, expected_tokens), "Per-work study counts differ")
        result["checks"].append("Every canonical work, source, passage, source view, translation, study, assertion and relation round-trips exactly, with canonical file/line provenance")

        require(search_normalize("ś ṣ s ā ī ṛ agním") == "ś ṣ s ā ī ṛ agnim", "Search folding lost phonemic contrasts")
        if first_passage:
            detail = query_api(connection, "/api/passages/" + first_passage["id"])
            require(detail["record"] == first_passage, "Passage detail API altered source record")
            for key, studies in [("word_reading", word_records), ("narrative_reading", narrative_records), ("word_ledger", token_records)]:
                for study in studies:
                    detail = query_api(connection, "/api/passages/" + study["id"])
                    if key == "word_reading":
                        require(detail[key]["effective_status"] == reading_status(study), "Incorrect draft status")
                    require(detail[key] is not None and detail[key]["record"] == study, "Study detail API altered or confused separate study layers")
            for record in token_records[:1]:
                work_id = connection.execute("SELECT work_id FROM passages WHERE id=?", (record["id"],)).fetchone()[0]
                token_page = query_api(connection, "/api/passages", {"work_id": work_id, "study": "tokens", "limit": 100})
                require(record["id"] in {item["id"] for item in token_page["items"]}, "Source-token study filter omitted a ledger")
                unread_page = query_api(connection, "/api/passages", {"work_id": work_id, "study": "unread", "limit": 100})
                require(record["id"] not in {item["id"] for item in unread_page["items"]}, "A source-token study was classified as unread")
            largest_work = max(per_work, key=per_work.get)
            page1 = query_api(connection, "/api/passages", {"work_id": largest_work, "limit": 7})
            page2 = query_api(connection, "/api/passages", {"work_id": largest_work, "limit": 7, "offset": 7})
            require(len(page1["items"]) == 7 and not ({item["id"] for item in page1["items"]} & {item["id"] for item in page2["items"]}), "Pagination overlaps or truncates")
            require(all("record_json" not in item and "record" not in item for item in page1["items"]), "List endpoint leaks full records")
        for source_view in views[:1]:
            require(query_api(connection, "/api/source-views/" + source_view["id"])["record"] == source_view, "Source-view API lost provenance")
        for source_view in views:
            if source_view.get("view_type") in {"mixed_primary_commentary", "scope_unresolved"}:
                detail = query_api(connection, "/api/source-views/" + source_view["id"])
                require(detail["warnings"] and detail["record"]["counts_as_read"] is False, "Mixed source-view qualification lost")
        edition_ordinals = Counter()
        edition_records = {}
        for translation in translations:
            detail = query_api(connection, "/api/translations/" + translation["id"])
            edition_key = (translation["work_id"], translation["source_id"])
            edition_ordinals[edition_key] += 1
            edition_records.setdefault(edition_key, []).append(translation)
            require(detail["record"] == translation and detail["kind"] == "translation", "Translation API changed or misclassified a captured edition")
            require(detail["edition_ordinal"] == edition_ordinals[edition_key], "Translation deep-link position is not relative to its edition")
            require(detail["counts_as_structured_passage"] is False and detail["counts_as_read"] is False, "Translation API lost its counting qualification")
            require(detail["display_versions"] == [{"id": "translation", "language": "en", "text": translation["text"]}], "Translation API display changed")
            for neighbor in (detail["previous"], detail["next"]):
                if neighbor:
                    adjacent = connection.execute("SELECT source_id,work_id FROM translations WHERE id=?", (neighbor["id"],)).fetchone()
                    require(tuple(adjacent) == (translation["source_id"], translation["work_id"]), "Translation navigation crossed an edition boundary")
        for work_id in translation_counts:
            work_detail = query_api(connection, "/api/works/" + work_id)
            editions = work_detail["translation_editions"]
            expected_sources = {source_id for candidate, source_id in edition_records if candidate == work_id}
            require(len(editions) == len(expected_sources) and {edition["source_id"] for edition in editions} == expected_sources,
                    "Edition selector omits indexed text or offers a dump-only source")
            require(sum(edition["record_count"] for edition in editions) == translation_counts[work_id], "Edition counts do not partition the work")
            priorities = [edition["reader_priority"] for edition in editions]
            require(priorities == sorted(priorities), "Edition selector ignores registered reading order")
            for edition in editions:
                records = edition_records[(work_id, edition["source_id"])]
                source = translation_sources[edition["source_id"]]
                require(edition["record_count"] == len(records) and edition["first_id"] == records[0]["id"], "Edition entry starts at the wrong record")
                require(edition["label"] == (source.get("label") or records[0]["edition_title"]), "Edition selector lost the registered label")
                require(edition["edition_title"] == records[0]["edition_title"] and edition["translator"] == records[0]["translator"], "Edition selector changed attribution")
                last_page = query_api(connection, "/api/translations", {"work_id": work_id, "source_id": edition["source_id"], "offset": len(records) - 1, "limit": 1})
                require(last_page["total"] == len(records) and last_page["items"][0]["id"] == records[-1]["id"], "Edition-scoped pagination uses a work-wide position")
        for translation in translations[:1]:
            page = query_api(connection, "/api/translations", {"work_id": translation["work_id"], "limit": 1})
            require(page["total"] == translation_counts[translation["work_id"]] and len(page["items"]) == 1, "Translation pagination lost source sections")
            require("record_json" not in page["items"][0] and "record" not in page["items"][0], "Translation list embedded a full source record")
            source_page = query_api(connection, "/api/translations", {"work_id": translation["work_id"], "source_id": translation["source_id"], "limit": 100})
            require(all(item["source_id"] == translation["source_id"] for item in source_page["items"]), "Translation edition filter crossed sources")
            for force_fallback in (False, True):
                results = search_store(connection, {"q": translation["translator"], "kind": "translation", "limit": 3}, force_fallback=force_fallback)
                require(results["total"] > 0 and all(item["kind"] == "translation" and item["excerpt"] is not None for item in results["items"]), "English translation search failed or returned Sanskrit records")
            available = query_api(connection, "/api/works", {"available": "translation", "limit": 200})
            require(available["total"] == len(translation_counts) and all(item["translation_count"] > 0 for item in available["items"]), "Translation availability filter is wrong")
        entity_page = query_api(connection, "/api/knowledge", {"limit": 200})
        assertion_page = query_api(connection, "/api/assertions", {"limit": 100})
        require(entity_page["total"] == counts["entities"] and assertion_page["total"] == counts["assertions"], "Knowledge API counts differ")
        for assertion in assertions:
            detail = query_api(connection, "/api/assertions/" + assertion["id"])
            require(detail["record"] == assertion, "Assertion detail lost scope or evidence")
        for query in ("agnim", "अग्निमीळे"):
            fts = search_store(connection, {"q": query, "limit": 3})
            fallback = search_store(connection, {"q": query, "limit": 3}, force_fallback=True)
            require(fts["total"] > 0 and fallback["total"] > 0, f"Known corpus search failed: {query}")
            require(len(fts["items"]) <= 3 and len(fallback["items"]) <= 3, "Search exceeded pagination limit")
        search_store(connection, {"q": '\" OR 1=1 --', "limit": 1})
        for params in ({"work_id": "rigveda-samhita-sakala", "limit": 101}, {"work_id": "rigveda-samhita-sakala", "offset": -1}, {"work_id": "rigveda-samhita-sakala", "limit": "zero"}):
            try:
                query_api(connection, "/api/passages", params)
            except APIError as error:
                require(error.status == 400, "Invalid pagination did not return 400")
            else:
                raise AssertionError("Unbounded or invalid pagination accepted")
        try:
            connection.execute("INSERT INTO metadata VALUES('mutation_test','true')")
        except sqlite3.OperationalError as error:
            require("readonly" in str(error).lower() or "read-only" in str(error).lower(), "Unexpected write rejection")
        else:
            raise AssertionError("API database connection accepted a write")
        result["checks"].append("Bounded pagination, edition-scoped translation navigation, separate translation and primary-text counts, complete study detail, Sanskrit/Devanagari/English search, non-FTS fallback, phonemic contrast preservation, and read-only connection verified")
        result["counts"] = counts
        result["fts5"] = meta["fts5"]

    if check_http:
        with ReaderServer(("127.0.0.1", 0), root, database, quiet=True) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            base = f"http://127.0.0.1:{server.server_port}"
            try:
                def request(path, method="GET", headers=None):
                    try:
                        response = urlopen(Request(base + path, method=method, headers=headers or {}), timeout=10)
                    except HTTPError as error:
                        response = error
                    with response:
                        return response.status, response.headers, response.read()
                status, headers, body = request("/")
                require(status == 200 and b"/app.js" in body and len(body) < 30_000, "Initial HTML is missing or embeds a large payload")
                initial_bytes = len(body)
                for path in ("/app.js", "/styles.css", "/api/meta", "/api/works?limit=200"):
                    status, _, body = request(path)
                    require(status == 200, f"HTTP resource failed: {path}")
                    initial_bytes += len(body)
                require(initial_bytes < 250_000, "Initial static assets, metadata and catalogue exceed 250 KB budget")
                require(request("/api/meta", "HEAD")[2] == b"", "HEAD returned a body")
                require(request("/api/meta", "POST")[0] == 405, "Mutation endpoint was not rejected")
                require(request("/api/meta", headers={"Host": "untrusted.invalid"})[0] == 403, "Non-loopback host accepted")
                require(request("/notes/../README.md")[0] == 404, "Filesystem traversal was not rejected")
                require(request("/data/source-register.json")[0] == 404, "Unapproved static file served")
                require(request("/api/passages/missing")[0] == 404, "Missing passage should return 404")
                require(request("/api/translations/missing")[0] == 404, "Missing translation should return 404")
                require(request("/api/translations")[0] == 400, "Translation listing without a work should return 400")
                require(request("/api/passages?work_id=rigveda-samhita-sakala&limit=999999")[0] == 400, "Unbounded HTTP pagination accepted")
                for path, count in [("/api/knowledge", counts["entities"]), ("/api/assertions?limit=10", counts["assertions"])]:
                    status, _, body = request(path)
                    require(status == 200 and json.loads(body)["total"] == count, "HTTP knowledge route failed")
                if views:
                    view = next((record for record in views if record["view_type"] == "mixed_primary_commentary"), views[0])
                    status, _, body = request("/api/source-views/" + quote(view["id"]))
                    require(status == 200 and json.loads(body)["record"] == view, "HTTP source view lost exact record or scope")
                if first_passage:
                    status, _, body = request("/api/passages/" + quote(first_passage["id"]))
                    require(status == 200 and json.loads(body)["record"] == first_passage, "HTTP source record differs")
                if translations:
                    translation = translations[0]
                    status, _, body = request("/api/translations/" + quote(translation["id"]))
                    require(status == 200 and json.loads(body)["record"] == translation, "HTTP translation record or attribution differs")
                    status, _, body = request("/api/translations?work_id=" + quote(translation["work_id"]) + "&limit=1")
                    require(status == 200 and json.loads(body)["total"] == translation_counts[translation["work_id"]], "HTTP translation listing failed")
                result["initial_static_and_catalogue_bytes"] = initial_bytes
                default_bytes = initial_bytes
                for path in ("/api/works/rigveda-samhita-sakala", "/api/passages?work_id=rigveda-samhita-sakala&limit=20&offset=0&study=all", "/api/passages/rv.01.001.01"):
                    status, _, body = request(path)
                    require(status == 200, "Default opening passage failed")
                    default_bytes += len(body)
                result["initial_with_default_reading_bytes"] = default_bytes
                require(default_bytes < 500_000, "Default reader startup exceeds 500 KB including its selected study")
                result["checks"].append("Live HTTP GET/HEAD, static payload budget, JSON detail, 400/404 errors, loopback host restriction, traversal denial and 405 mutation denial verified")
            finally:
                server.shutdown()
                thread.join(timeout=3)
    require(input_manifest(root)["fingerprint"] == fingerprint, "Canonical inputs changed during validation. Rebuild and revalidate.")
    result["status"] = "passed"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path)
    parser.add_argument("--no-http", action="store_true")
    args = parser.parse_args()
    print(json.dumps(validate_store(db_path=args.db, check_http=not args.no_http), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
