#!/usr/bin/env python3
"""Independently reconstruct historical English spans and their source partitions."""
from collections import Counter
import argparse
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def validate_more_upanishad_english(root=ROOT, source_additions=None):
    root = Path(root)
    read = lambda path: json.loads((root / path).read_text(encoding="utf-8"))
    manifest = read("data/more-upanishad-english-witnesses.json")
    audit = read("data/more-upanishad-english-import-audit.json")
    sources = {s["id"]: s for s in read("data/source-register.json")["sources"]}
    if source_additions:
        for source in json.loads(Path(source_additions).read_text(encoding="utf-8"))["sources"]:
            require(source["id"] not in sources or sources[source["id"]] == source,
                    "Staged source disagrees with a registered source")
            sources[source["id"]] = source
    works = {w["id"] for w in read("data/text-catalogue.json")["works"]}
    audited_sources = {w["source_id"]: w for w in audit["witnesses"]}
    declared_ids = [w["source_id"] for w in manifest["witnesses"]]
    require(len(set(declared_ids)) == len(declared_ids) == len(audited_sources), "Duplicate or missing historical source")
    require(set(audited_sources) == set(declared_ids), "Historical audit source inventory changed")
    total_rows, total_pages, selected_pages, commentary_only_pages, non_english_pages, work_ids, partial_ids = 0, 0, 0, 0, 0, set(), set()
    source_texts = {}
    for witness in manifest["witnesses"]:
        sid = witness["source_id"]
        require(sid in sources, "Unregistered historical English source: " + sid)
        source = sources[sid]
        require(source["text_type"] == "translation" and source["language"] == "en", "Historical source type changed")
        require(source["coverage"]["counts_as_acquired_primary"] is False, "Historical English counts as Sanskrit")
        require(source["local_files"] == witness["local_files"], "Registered historical source inventory changed")
        require(source.get("rights_evidence") and source.get("license"), "Missing historical reuse assessment")
        for file in witness["local_files"]:
            raw_file = (root / file["path"]).read_bytes()
            require(len(raw_file) == file["bytes"] and hashlib.sha256(raw_file).hexdigest() == file["sha256"],
                    "Changed preserved historical source file: " + file["path"])
            if "upstream_sha1" in file:
                require(hashlib.sha1(raw_file).hexdigest() == file["upstream_sha1"], "Historical download differs from upstream checksum")
        raw = (root / witness["xml_path"]).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == witness["xml_sha256"], "Historical source XML hash changed")
        pages = ET.fromstring(raw).findall(".//OBJECT")
        require(len(pages) == witness["expected_pages"], "Historical source page count changed")
        texts = []
        for page in pages:
            projected_lines, line_words = [], []
            for line in page.findall(".//LINE"):
                words = ["".join(word.itertext()) for word in line.findall("WORD")]
                line_words.extend(words)
                projected_lines.append(" ".join(words))
            all_words = ["".join(word.itertext()) for word in page.findall(".//WORD")]
            require(line_words == all_words, "Historical OCR has unaccounted WORD nodes")
            texts.append("\n".join(projected_lines))
        source_texts[sid] = texts
        date = witness["date_evidence"]
        require(date["anchor"] in texts[date["object_index"]], "Historical publication-date evidence changed")
        expected, articles, non_english = {}, {}, {}
        for group in witness["sections"]:
            wid = group["work_id"]
            require(wid in works and wid in source["work_ids"], "Historical work identity changed")
            work_ids.add(wid)
            ranges = group.get("article_page_spans", group["page_spans"])
            first, last = ranges[0], ranges[-1]
            require(group["opening_text"] in texts[first["object_index"]][first["start"]:first["end"]][:400],
                    "Historical source opening boundary changed")
            if group.get("closing_text"):
                require(group["closing_text"] in texts[last["object_index"]][last["start"]:last["end"]],
                        "Historical source terminal boundary changed")
            for item in group.get("article_page_spans", []):
                number = item["object_index"]
                require(number not in articles, "Overlapping historical article declaration")
                text = texts[number]
                require(digest(text) == item["page_text_sha256"] and digest(text[item["start"]:item["end"]]) == item["text_sha256"],
                        "Historical article boundary hash changed")
                articles[number] = item
            for span in group["page_spans"]:
                expected.setdefault(span["object_index"], []).append((group, span))
            for span in group.get("excluded_non_english_page_spans", []):
                number = span["object_index"]
                require(number not in non_english, "Duplicate non-English page exclusion")
                require(digest(texts[number]) == span["page_text_sha256"] == span["text_sha256"], "Non-English page evidence changed")
                non_english[number] = span
            coverage = source["coverage"]["work_coverage"][wid]
            require(coverage["extent"] == group["extent"] and coverage["known_gaps"] == group["known_gaps"],
                    "Historical extent or omission declaration changed")
            require(coverage["counts_as_complete_translation"] is False, "Historical source claims full translation completion")
            if group["known_gaps"]:
                require(wid in source["coverage"]["partial_work_ids"], "Known partial work not machine labelled")
                partial_ids.add(wid)
        rows = [json.loads(line) for line in (root / "corpus/translations" / (sid + ".jsonl")).read_text(encoding="utf-8").splitlines()]
        actual = {row["id"]: row for row in rows}
        require(len(actual) == len(rows), "Duplicate historical translation ID")
        check_source = audited_sources[sid]
        require(len(check_source["pages"]) == len(pages), "Historical page audit omits pages")
        expected_ids, count_pages, count_related_only = set(), 0, 0
        for number, (page, text) in enumerate(zip(pages, texts)):
            check = check_source["pages"][number]
            word_count = len(page.findall(".//WORD"))
            leaf_match = re.search(r"_(\d+)\.djvu$", page.get("usemap", ""))
            leaf = int(leaf_match[1]) if leaf_match else None
            require(check["object_index"] == number and check["source_usemap"] == page.get("usemap") and check["source_leaf"] == leaf,
                    "Historical source page identity changed")
            require(check["text_chars"] == len(text) and check["text_sha256"] == digest(text) and check["word_nodes"] == word_count,
                    "Historical source projection changed")
            spans = sorted(expected.get(number, []), key=lambda item: item[1]["start"])
            if spans:
                count_pages += 1
            if not spans and number in articles:
                count_related_only += 1
            expected_class = "translation_excerpt_page" if spans else ("related_material_only_page" if number in articles else ("non_english_only_page" if number in non_english else "unselected_source_page"))
            require(not (number in non_english and spans), "Sanskrit-only page counted as an English rendering")
            require(check["classification"] == expected_class, "Historical source page misclassified")
            require(len(check["selected_spans"]) == len(spans), "Historical selected span count changed")
            for ordinal, (group, span) in enumerate(spans, 1):
                start, end = span["start"], span["end"]
                require(0 <= start < end <= len(text), "Invalid historical excerpt offsets")
                identifier = f"translation.{sid}.page{number:04d}.excerpt{ordinal:02d}"
                expected_ids.add(identifier)
                require(identifier in actual, "Missing historical English excerpt")
                row = actual[identifier]
                require(digest(text) == span["page_text_sha256"] and digest(text[start:end]) == span["text_sha256"], "Declared span hash changed")
                require(row["text"] == text[start:end] and row["text"].strip(), "Historical excerpt is not exact source text")
                require(row["work_id"] == group["work_id"] and row["source_id"] == sid, "Historical excerpt work/source changed")
                selector = {"format":"djvu_xml", "object_index":number, "usemap":page.get("usemap"),
                            "character_start":start, "character_end_exclusive":end,
                            "coordinate_system":"unicode_codepoints_in_djvu_word_line_projection_v1"}
                require(row["source_selector"] == selector, "Historical excerpt provenance offsets changed")
                require(row["source_path"] == witness["xml_path"] and row["source_sha256"] == witness["xml_sha256"]
                        and row["source_revision_id"] == witness["xml_sha256"], "Historical excerpt source revision changed")
                page_url = (f"https://archive.org/details/{witness['archive_id']}/page/n{leaf}/mode/1up"
                            if leaf is not None else witness["source_url"])
                require(row["source_url"] == page_url and row["source_leaf"] == leaf and row["source_order"] == number * 100 + ordinal,
                        "Historical excerpt locator or order changed")
                require(row["source_projection"] == {"transformation":"djvu-word-line-projection-v1", "page_sha256":digest(text),
                                                     "sha256":digest(text[start:end]), "page_word_nodes":word_count},
                        "Historical excerpt projection metadata changed")
                require(row["printed_page"] == span["printed_page"] and row["printed_page_basis"] == group["printed_page_basis"],
                        "Historical printed-page inference changed")
                for key in ("translator", "edition_title", "publication_year"):
                    require(row[key] == witness[key], "Historical attribution changed")
                for key in ("counts_as_read", "counts_as_structured_passage", "independently_reviewed", "complete_work_claim"):
                    require(row[key] is False, "Historical import advances study or completeness")
                require(row["language"] == "en" and row["unit_kind"] == "translation_section"
                        and row["source_unit_kind"] == "historical_ocr_page_span", "Historical row kind changed")
                require(row["quality_status"] == "uncorrected_ocr" and row["alignment_status"] == "work_level_only_no_verse_alignment", "Historical quality overstated")
                require(row["known_gaps"] == group["known_gaps"] and row["witness_extent"] == group["extent"], "Historical limitations lost")
                warnings = list(dict.fromkeys(witness.get("source_warnings", []) + group.get("source_warnings", [])))
                require(row["source_warnings"] == warnings and row["source_notes"] == group["source_notes"]
                        and row["observed_source_layers"] == group["observed_source_layers"], "Historical layer qualification lost")
                require(row["published_source_label"] == span.get("published_source_label"), "Source numbering was silently harmonized")
                require(check["selected_spans"][ordinal-1] == {"start":start,"end":end,"sha256":digest(text[start:end]),
                                                               "translation_id":identifier,"work_id":group["work_id"]},
                        "Historical selected-span audit differs")
            partitions = sorted(check["selected_spans"] + check["excluded_spans"] + check.get("related_material_spans", []),
                                key=lambda span: (span["start"], span["end"]))
            cursor = 0
            for part in partitions:
                require(part["start"] == cursor and cursor <= part["end"] <= len(text), "Historical source character partition has a gap or overlap")
                require(part["sha256"] == digest(text[part["start"]:part["end"]]), "Historical source partition hash changed")
                cursor = part["end"]
            require(cursor == len(text), "Historical source characters omitted from audit")
            for related in check.get("related_material_spans", []):
                require(number in articles and articles[number]["start"] <= related["start"] < related["end"] <= articles[number]["end"],
                        "Commentary separated outside the declared article")
                require(related["counts_as_translation_body"] is False and related["text"] == text[related["start"]:related["end"]],
                        "Separated commentary counted as translation or changed")
        require(set(actual) == expected_ids, "Unexpected historical English excerpts")
        require(check_source["translation_excerpt_count"] == len(rows) == source["coverage"]["translation_excerpt_count"], "Historical excerpt count differs")
        require(check_source["translation_page_count"] == count_pages == source["coverage"]["translation_page_count"], "Historical translation-page count differs")
        require(check_source["unselected_page_count"] + count_pages == len(pages), "Historical page accounting differs")
        require(check_source["commentary_only_page_count"] == count_related_only, "Commentary-only page count differs")
        require(check_source["non_english_only_page_count"] == len(non_english) == source["coverage"]["non_english_only_pages_excluded"], "Non-English page exclusion count differs")
        require(check_source["work_excerpt_counts"] == dict(Counter(row["work_id"] for row in rows)), "Historical work excerpt totals differ")
        total_rows += len(rows)
        total_pages += len(pages)
        selected_pages += count_pages
        commentary_only_pages += count_related_only
        non_english_pages += len(non_english)
    require(partial_ids == {"mantrika-upanishad"}, "Known partial additional work inventory changed")
    require(work_ids == {"krsna-upanishad", "paramahamsa-upanishad", "mantrika-upanishad"},
            "Additional English identity inventory changed")
    require("MANTRIKA IN THE SOUTH" in source_texts["ia-schrader-mantrika-specimen-1907"][58],
            "Culika/Mantrika identity qualification lost")
    require("DR. OTTO SCHRADER." in source_texts["ia-schrader-mantrika-specimen-1907"][65],
            "Schrader specimen terminal signature lost")
    require("The  plan\nhere  adopted  is  to  quote  this  Upanishad" in source_texts["ia-dvivedi-paramahamsa-1897"][181],
            "Paramahamsa quotation-series attribution lost")
    require("End  of  the  fifth  Chapter" in source_texts["ia-dvivedi-paramahamsa-1897"][207],
            "Paramahamsa containing chapter closure lost")
    require(audit["translation_excerpt_count"] == total_rows and audit["source_page_count"] == total_pages
            and audit["translation_work_count"] == len(work_ids), "Historical aggregate totals differ")
    require(audit["structured_sanskrit_passages_added"] == audit["project_readings_added"] == audit["independent_philological_reviews_added"] == 0,
            "Historical import falsely advances primary acquisition or study")
    return {"sources":len(declared_ids), "translation_excerpts":total_rows, "translation_pages":selected_pages,
            "source_pages":total_pages, "work_identities":len(work_ids), "known_partial_work_identities":len(partial_ids),
            "commentary_only_pages_excluded":commentary_only_pages,
            "non_english_only_pages_excluded":non_english_pages,
            "all_source_pages_and_projected_characters_accounted_for":True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-additions", help="Optional staged register additions before integration")
    args = parser.parse_args()
    print(json.dumps(validate_more_upanishad_english(source_additions=args.source_additions), ensure_ascii=False))
