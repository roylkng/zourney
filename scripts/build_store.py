#!/usr/bin/env python3
"""Build a disposable SQLite query index from the versioned UTF-8 archive.

The database is never an archival source. Complete canonical records and their
file/line locations remain available in it to make every query result auditable.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
from reading_quality import reading_status
import re
import sqlite3
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_VERSION = 3
DEFAULT_DATABASE = Path("build/library.sqlite3")


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def jsonl_records(path):
    with Path(path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if line.strip():
                yield line_number, json.loads(line)


def input_files(root=ROOT):
    root = Path(root)
    names = ["data/text-catalogue.json", "data/source-register.json", "data/collection-config.json"]
    names += ["data/knowledge/entities.json", "data/knowledge/assertions.jsonl", "data/knowledge/relations.jsonl"]
    names += ["scripts/reading_quality.py", "scripts/audit_reading_quality.py", "scripts/audit_gretil_rigveda_witnesses.py"]
    paths = [root / name for name in names if (root / name).is_file()]
    for pattern in ("corpus/normalized/*.jsonl", "corpus/source-views/*.jsonl", "corpus/translations/*.jsonl", "data/readings/*.json", "data/narrative-readings/*.json", "data/word-ledgers/*.json"):
        paths.extend(root.glob(pattern))
    paths.extend(root.glob("corpus/vendor/gretil/rigveda/*.htm"))
    return sorted(set(paths))


def input_manifest(root=ROOT):
    root = Path(root).resolve()
    files = [{"path": str(path.relative_to(root)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "bytes": path.stat().st_size}
             for path in input_files(root)]
    # The builder itself is included so a changed transformation requires a rebuild.
    transformation = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    fingerprint = hashlib.sha256(encoded({"schema": SCHEMA_VERSION, "builder": transformation, "files": files}).encode()).hexdigest()
    return {"fingerprint": fingerprint, "builder_sha256": transformation, "files": files}


def search_normalize(value):
    """Case-fold and remove pitch marks only in the derived search representation.

    In particular, the acute in ś is phonemic and MUST survive. Length, retroflex
    consonants, vocalic r/l, anusvara and visarga also survive. No source/display
    text is passed through this transformation.
    """
    output = []
    base = ""
    for char in unicodedata.normalize("NFD", str(value).casefold()):
        if char in "\u0951\u0952\u1cda\u1cdb\u1cdc\u1cdd\u1cde\u1cdf":
            continue
        if char in "\u0300\u0301\u0302" and base in "aeiourl":
            continue
        output.append(char)
        if not unicodedata.combining(char):
            base = char
    return unicodedata.normalize("NFC", "".join(output))


def display_versions(record):
    if record.get("versions"):
        return [{"id": key, "script": version.get("script", ""),
                 "text": "\n".join(segment["text"] for segment in version.get("segments", [])),
                 "segments": version.get("segments", [])}
                for key, version in record["versions"].items()]
    return [{"id": "source", "script": record.get("script", ""),
             "text": record.get("text", record.get("source_text", ""))}]


def warning_list(record):
    warnings = record.get("source_warnings", [])
    if isinstance(warnings, str):
        warnings = [warnings]
    result = list(warnings)
    if record.get("unresolved_glyphs"):
        result.append("This witness contains unresolved source glyphs. The preserved spelling has not been silently repaired.")
    if record.get("view_type") in {"mixed_primary_commentary", "scope_unresolved"}:
        result.append("This is a whole-source view whose primary-text boundaries are not fully segmented. Commentary, translation or uncertain material may be present.")
    return list(dict.fromkeys(str(item) for item in result))


SCHEMA = """
CREATE TABLE metadata (key TEXT PRIMARY KEY, value_json TEXT NOT NULL);
CREATE TABLE works (
 id TEXT PRIMARY KEY, title TEXT NOT NULL, title_iast TEXT NOT NULL, family TEXT NOT NULL,
 ordinal INTEGER NOT NULL, record_json TEXT NOT NULL,
 passage_count INTEGER NOT NULL DEFAULT 0, reading_count INTEGER NOT NULL DEFAULT 0,
 narrative_count INTEGER NOT NULL DEFAULT 0, token_ledger_count INTEGER NOT NULL DEFAULT 0,
 source_view_count INTEGER NOT NULL DEFAULT 0, translation_count INTEGER NOT NULL DEFAULT 0,
 acquired_source_count INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE sources (id TEXT PRIMARY KEY, label TEXT NOT NULL, status TEXT NOT NULL, record_json TEXT NOT NULL);
CREATE TABLE work_sources (
 work_id TEXT NOT NULL REFERENCES works(id), source_id TEXT NOT NULL REFERENCES sources(id),
 PRIMARY KEY(work_id,source_id)
);
CREATE TABLE passages (
 id TEXT PRIMARY KEY, work_id TEXT NOT NULL REFERENCES works(id),
 source_id TEXT NOT NULL REFERENCES sources(id), ordinal INTEGER NOT NULL,
 reference TEXT NOT NULL, source_ref TEXT NOT NULL, display_text TEXT NOT NULL,
 has_warnings INTEGER NOT NULL, canonical_path TEXT NOT NULL, canonical_line INTEGER NOT NULL,
 record_json TEXT NOT NULL, UNIQUE(work_id,ordinal)
);
CREATE INDEX passages_work ON passages(work_id,ordinal);
CREATE INDEX passages_source ON passages(source_id);
CREATE TABLE reading_documents (
 id TEXT PRIMARY KEY, kind TEXT NOT NULL, canonical_path TEXT NOT NULL,
 note_path TEXT, record_json TEXT NOT NULL
);
CREATE TABLE readings (
 passage_id TEXT PRIMARY KEY REFERENCES passages(id), document_id TEXT NOT NULL REFERENCES reading_documents(id),
 status TEXT NOT NULL, translation TEXT NOT NULL, word_count INTEGER NOT NULL,
 source_unit_count INTEGER NOT NULL, independently_reviewed INTEGER NOT NULL,
 record_json TEXT NOT NULL
);
CREATE TABLE narrative_readings (
 passage_id TEXT PRIMARY KEY REFERENCES passages(id), document_id TEXT NOT NULL REFERENCES reading_documents(id),
 status TEXT NOT NULL, translation TEXT NOT NULL, independently_reviewed INTEGER NOT NULL,
 record_json TEXT NOT NULL
);
CREATE TABLE word_ledgers (
 passage_id TEXT PRIMARY KEY REFERENCES passages(id), document_id TEXT NOT NULL REFERENCES reading_documents(id),
 status TEXT NOT NULL, translation TEXT NOT NULL, source_token_count INTEGER NOT NULL,
 analysis_group_count INTEGER NOT NULL, teaching_component_count INTEGER NOT NULL,
 independently_reviewed INTEGER NOT NULL, record_json TEXT NOT NULL
);
CREATE TABLE source_views (
 id TEXT PRIMARY KEY, work_id TEXT NOT NULL REFERENCES works(id),
 source_id TEXT NOT NULL REFERENCES sources(id), ordinal INTEGER NOT NULL,
 reference TEXT NOT NULL, view_type TEXT NOT NULL, display_text TEXT NOT NULL,
 has_warnings INTEGER NOT NULL, canonical_path TEXT NOT NULL, canonical_line INTEGER NOT NULL,
 record_json TEXT NOT NULL, UNIQUE(work_id,ordinal)
);
CREATE INDEX source_views_work ON source_views(work_id,ordinal);
CREATE TABLE translations (
 id TEXT PRIMARY KEY, work_id TEXT NOT NULL REFERENCES works(id),
 source_id TEXT NOT NULL REFERENCES sources(id), ordinal INTEGER NOT NULL,
 language TEXT NOT NULL, reference TEXT NOT NULL, display_text TEXT NOT NULL,
 translator TEXT NOT NULL, edition_title TEXT NOT NULL, publication_year TEXT,
 has_warnings INTEGER NOT NULL, canonical_path TEXT NOT NULL, canonical_line INTEGER NOT NULL,
 record_json TEXT NOT NULL, UNIQUE(work_id,ordinal)
);
CREATE INDEX translations_work ON translations(work_id,ordinal);
CREATE INDEX translations_source ON translations(work_id,source_id,ordinal);
CREATE TABLE search_documents (
 id TEXT NOT NULL, kind TEXT NOT NULL, work_id TEXT NOT NULL REFERENCES works(id),
 reference TEXT NOT NULL, body TEXT NOT NULL, UNIQUE(kind,id)
);
CREATE INDEX search_work ON search_documents(work_id,kind);
CREATE TABLE knowledge_entities (id TEXT PRIMARY KEY, record_json TEXT NOT NULL);
CREATE TABLE assertions (
 id TEXT PRIMARY KEY, entity_id TEXT NOT NULL REFERENCES knowledge_entities(id),
 assertion_type TEXT NOT NULL, status TEXT NOT NULL, record_json TEXT NOT NULL
);
CREATE INDEX assertions_entity ON assertions(entity_id,status);
CREATE TABLE assertion_evidence (
 assertion_id TEXT NOT NULL REFERENCES assertions(id), passage_id TEXT NOT NULL REFERENCES passages(id),
 relationship TEXT NOT NULL, record_json TEXT NOT NULL
);
CREATE INDEX evidence_passage ON assertion_evidence(passage_id);
CREATE TABLE assertion_relations (
 id TEXT PRIMARY KEY, from_id TEXT NOT NULL REFERENCES assertions(id), to_id TEXT NOT NULL REFERENCES assertions(id),
 relation TEXT NOT NULL, record_json TEXT NOT NULL
);
"""


def study_note_path(document, root):
    if document.get("note_path"):
        return document["note_path"]
    match = re.fullmatch(r"rv\.(\d+)\.(\d+)", document.get("id", ""))
    if match:
        candidate = f"notes/rigveda/{int(match[1]):02d}.{int(match[2]):03d}.md"
        if (root / candidate).is_file():
            return candidate
    return None


def build_store(root=ROOT, destination=None, *, enable_fts=True):
    """Atomically rebuild the derived store and return counts/fingerprint metadata."""
    root = Path(root).resolve()
    destination = Path(destination) if destination else root / DEFAULT_DATABASE
    destination = destination.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    manifest = input_manifest(root)
    config = read_json(root / "data/collection-config.json")
    catalogue = read_json(root / "data/text-catalogue.json")["works"]
    sources = read_json(root / "data/source-register.json")["sources"]
    temporary = tempfile.NamedTemporaryFile(prefix=".library-", suffix=".sqlite3", dir=destination.parent, delete=False)
    temporary.close()
    temp_path = Path(temporary.name)
    connection = None
    try:
        connection = sqlite3.connect(temp_path)
        connection.execute("PRAGMA foreign_keys=ON")
        connection.executescript(SCHEMA)
        with connection:
            connection.executemany("INSERT INTO works(id,title,title_iast,family,ordinal,record_json) VALUES(?,?,?,?,?,?)",
                [(work["id"], work["title"], work.get("title_iast", work["title"]), work.get("family", "Other"), n, encoded(work))
                 for n, work in enumerate(catalogue)])
            connection.executemany("INSERT INTO sources VALUES(?,?,?,?)",
                [(source["id"], source.get("label", source.get("title", source["id"])), source.get("status", "unspecified"), encoded(source)) for source in sources])
            known_works = {work["id"] for work in catalogue}
            source_by_id = {source["id"]: source for source in sources}
            associations = set()
            for source in sources:
                for work_id in source.get("work_ids", []):
                    if work_id in known_works:
                        associations.add((work_id, source["id"]))
            for source_id, work_ids in config.get("source_to_work", {}).items():
                for work_id in work_ids if isinstance(work_ids, list) else [work_ids]:
                    if work_id in known_works:
                        associations.add((work_id, source_id))

            order = Counter()
            for path in sorted(root.glob("corpus/normalized/*.jsonl")):
                for line, record in jsonl_records(path):
                    work_id = record["work_id"]
                    order[work_id] += 1
                    versions = display_versions(record)
                    text = "\n\n".join(version["text"] for version in versions)
                    connection.execute("INSERT INTO passages VALUES(?,?,?,?,?,?,?,?,?,?,?)", (
                        record["id"], work_id, record["source_id"], order[work_id],
                        record.get("reference", record["id"]), str(record.get("source_ref", "")), text,
                        bool(warning_list(record)), str(path.relative_to(root)), line, encoded(record)))
                    associations.add((work_id, record["source_id"]))

            view_order = Counter()
            for path in sorted(root.glob("corpus/source-views/*.jsonl")):
                for line, record in jsonl_records(path):
                    if record.get("counts_as_structured_passage") is not False or record.get("counts_as_read") is not False:
                        raise ValueError(f"Source view {record['id']} must explicitly exclude passage/read counts")
                    work_id = record["work_id"]
                    view_order[work_id] += 1
                    text = record.get("text", record.get("source_text", ""))
                    connection.execute("INSERT INTO source_views VALUES(?,?,?,?,?,?,?,?,?,?,?)", (
                        record["id"], work_id, record["source_id"], view_order[work_id], record.get("reference", record["id"]),
                        record.get("view_type", "scope_unresolved"), text, bool(warning_list(record)),
                        str(path.relative_to(root)), line, encoded(record)))
                    associations.add((work_id, record["source_id"]))

            translation_order = Counter()
            for path in sorted(root.glob("corpus/translations/*.jsonl")):
                for line, record in jsonl_records(path):
                    if any(record.get(field) is not False for field in
                           ("counts_as_structured_passage", "counts_as_read", "independently_reviewed")):
                        raise ValueError(f"Translation {record['id']} must explicitly exclude source-passage, reading and independent-review counts")
                    source = source_by_id[record["source_id"]]
                    if (source.get("text_type") != "translation" or
                            source.get("coverage", {}).get("counts_as_acquired_primary") is not False):
                        raise ValueError(f"Translation source {source['id']} must be identified separately from acquired primary text")
                    if record.get("language") != "en" or record.get("unit_kind") not in {"translation_section", "translation_ocr_page"}:
                        raise ValueError(f"Translation {record['id']} has an unsupported language or unit kind")
                    work_id = record["work_id"]
                    translation_order[work_id] += 1
                    connection.execute("INSERT INTO translations VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                        record["id"], work_id, record["source_id"], translation_order[work_id],
                        record["language"], record["reference"], record["text"],
                        record["translator"], record["edition_title"], str(record.get("publication_year", "")),
                        bool(warning_list(record)), str(path.relative_to(root)), line, encoded(record)))
                    associations.add((work_id, record["source_id"]))

            connection.executemany("INSERT INTO work_sources VALUES(?,?)", sorted(associations))
            for kind, pattern, field in [("word", "data/readings/*.json", "verses"), ("narrative", "data/narrative-readings/*.json", "passages")]:
                for path in sorted(root.glob(pattern)):
                    document = read_json(path)
                    document_id = f"{kind}:{document.get('id', path.stem)}"
                    connection.execute("INSERT INTO reading_documents VALUES(?,?,?,?,?)", (
                        document_id, kind, str(path.relative_to(root)), study_note_path(document, root), encoded(document)))
                    for record in document[field]:
                        reviewed = bool(record.get("independently_reviewed", document.get("independently_reviewed", False)))
                        if kind == "word":
                            status = reading_status(record)
                            reviewed = status == "independently_reviewed"
                            connection.execute("INSERT INTO readings VALUES(?,?,?,?,?,?,?,?)", (
                                record["id"], document_id, status,
                                record.get("translation", ""), len(record.get("words", [])), record.get("source_pada_unit_count", 0),
                                reviewed, encoded(record)))
                        else:
                            if document.get("word_by_word_complete") is not False:
                                raise ValueError(f"Narrative {document_id} must explicitly exclude complete word accounting")
                            connection.execute("INSERT INTO narrative_readings VALUES(?,?,?,?,?,?)", (
                                record["id"], document_id, record.get("status", document.get("status", "provisional_narrative")),
                                record.get("translation", ""), reviewed, encoded(record)))

            for path in sorted(root.glob("data/word-ledgers/*.json")):
                document = read_json(path)
                document_id = f"source_tokens:{document['ledger_id']}"
                connection.execute("INSERT INTO reading_documents VALUES(?,?,?,?,?)", (
                    document_id, "source_tokens", str(path.relative_to(root)), study_note_path(document, root), encoded(document)))
                for record in document["passages"]:
                    groups = record["analysis_groups"]
                    components = sum(len(group["components"]) for group in groups)
                    connection.execute("INSERT INTO word_ledgers VALUES(?,?,?,?,?,?,?,?,?)", (
                        record["id"], document_id, record.get("status", document["status"]),
                        record.get("translation", ""), len(record["source_tokens"]), len(groups), components,
                        bool(record.get("independently_reviewed", document.get("independently_reviewed", False))), encoded(record)))

            entities_path = root / "data/knowledge/entities.json"
            if entities_path.is_file():
                connection.executemany("INSERT INTO knowledge_entities VALUES(?,?)", [
                    (entity["id"], encoded(entity)) for entity in read_json(entities_path)["entities"]])
            assertions_path = root / "data/knowledge/assertions.jsonl"
            if assertions_path.is_file():
                for _, assertion in jsonl_records(assertions_path):
                    connection.execute("INSERT INTO assertions VALUES(?,?,?,?,?)", (
                        assertion["id"], assertion["entity_id"], assertion["assertion_type"], assertion["status"], encoded(assertion)))
                    connection.executemany("INSERT INTO assertion_evidence VALUES(?,?,?,?)", [
                        (assertion["id"], evidence["passage_id"], evidence["relationship"], encoded(evidence))
                        for evidence in assertion.get("evidence", [])])
            relations_path = root / "data/knowledge/relations.jsonl"
            if relations_path.is_file():
                connection.executemany("INSERT INTO assertion_relations VALUES(?,?,?,?,?)", [
                    (relation["id"], relation["from_id"], relation["to_id"], relation["relation"], encoded(relation))
                    for _, relation in jsonl_records(relations_path)])

            for row in connection.execute("SELECT p.id,p.work_id,p.reference,p.display_text,r.record_json,n.record_json,l.record_json FROM passages p LEFT JOIN readings r ON r.passage_id=p.id LEFT JOIN narrative_readings n ON n.passage_id=p.id LEFT JOIN word_ledgers l ON l.passage_id=p.id"):
                # Include project studies in search, without inventing a translation for unstudied text.
                body = "\n".join(str(item) for item in [row[2], row[3], row[4] or "", row[5] or "", row[6] or ""])
                connection.execute("INSERT INTO search_documents VALUES(?,?,?,?,?)", (row[0], "passage", row[1], row[2], search_normalize(body)))
            for row in connection.execute("SELECT id,work_id,reference,display_text FROM source_views"):
                connection.execute("INSERT INTO search_documents VALUES(?,?,?,?,?)", (row[0], "source_view", row[1], row[2], search_normalize(row[2] + "\n" + row[3])))
            for row in connection.execute("SELECT id,work_id,reference,display_text,translator,edition_title FROM translations"):
                connection.execute("INSERT INTO search_documents VALUES(?,?,?,?,?)", (
                    row[0], "translation", row[1], row[2], search_normalize("\n".join(row[2:]))))

            acquired_ids = {source["id"] for source in sources if source.get("local_files")
                            and source.get("text_type") != "translation"
                            and source.get("coverage", {}).get("counts_as_acquired_primary") is not False}
            for work in catalogue:
                work_id = work["id"]
                read_count = connection.execute("SELECT count(*) FROM readings r JOIN passages p ON p.id=r.passage_id WHERE p.work_id=? AND r.status!='draft'", (work_id,)).fetchone()[0]
                narrative_count = connection.execute("SELECT count(*) FROM narrative_readings n JOIN passages p ON p.id=n.passage_id WHERE p.work_id=?", (work_id,)).fetchone()[0]
                token_ledger_count = connection.execute("SELECT count(*) FROM word_ledgers l JOIN passages p ON p.id=l.passage_id WHERE p.work_id=?", (work_id,)).fetchone()[0]
                source_count = sum(source_id in acquired_ids for target, source_id in associations if target == work_id)
                connection.execute("UPDATE works SET passage_count=?,reading_count=?,narrative_count=?,token_ledger_count=?,source_view_count=?,translation_count=?,acquired_source_count=? WHERE id=?",
                    (order[work_id], read_count, narrative_count, token_ledger_count, view_order[work_id], translation_order[work_id], source_count, work_id))

            fts = False
            if enable_fts:
                try:
                    connection.execute("CREATE VIRTUAL TABLE passage_fts USING fts5(body,content='search_documents',content_rowid='rowid',tokenize='unicode61 remove_diacritics 0 categories ''L* N* Co M*''')")
                    connection.execute("INSERT INTO passage_fts(passage_fts) VALUES('rebuild')")
                    fts = True
                except sqlite3.OperationalError as error:
                    if "no such module" not in str(error).lower():
                        raise
            counts = {"works": len(catalogue), "sources": len(sources), "structured_passages": sum(order.values()),
                      "structured_works": len(order), "source_views": sum(view_order.values()),
                      "translation_records": sum(translation_order.values()), "translation_works": sum(value > 0 for value in translation_order.values()),
                      "word_studies": connection.execute("SELECT count(*) FROM readings WHERE status!='draft'").fetchone()[0],
                      "word_drafts": connection.execute("SELECT count(*) FROM readings WHERE status='draft'").fetchone()[0],
                      "word_entries": connection.execute("SELECT coalesce(sum(word_count),0) FROM readings").fetchone()[0],
                      "source_pada_units": connection.execute("SELECT coalesce(sum(source_unit_count),0) FROM readings").fetchone()[0],
                      "narrative_studies": connection.execute("SELECT count(*) FROM narrative_readings").fetchone()[0],
                      "source_token_studies": connection.execute("SELECT count(*) FROM word_ledgers").fetchone()[0],
                      "source_graphic_tokens": connection.execute("SELECT coalesce(sum(source_token_count),0) FROM word_ledgers").fetchone()[0],
                      "token_analysis_groups": connection.execute("SELECT coalesce(sum(analysis_group_count),0) FROM word_ledgers").fetchone()[0],
                      "token_teaching_components": connection.execute("SELECT coalesce(sum(teaching_component_count),0) FROM word_ledgers").fetchone()[0],
                      "independent_reviews": connection.execute("SELECT count(*) FROM (SELECT passage_id FROM readings WHERE independently_reviewed=1 UNION SELECT passage_id FROM narrative_readings WHERE independently_reviewed=1 UNION SELECT passage_id FROM word_ledgers WHERE independently_reviewed=1)").fetchone()[0],
                      "entities": connection.execute("SELECT count(*) FROM knowledge_entities").fetchone()[0],
                      "assertions": connection.execute("SELECT count(*) FROM assertions").fetchone()[0],
                      "evidence_links": connection.execute("SELECT count(*) FROM assertion_evidence").fetchone()[0],
                      "assertion_relations": connection.execute("SELECT count(*) FROM assertion_relations").fetchone()[0]}
            metadata = {"schema_version": SCHEMA_VERSION, "as_of": config.get("as_of"), "counts": counts,
                        "fts5": fts, "input_manifest": manifest,
                        "archive_policy": "Versioned source snapshots, normalized JSONL, source register and study/claim records are canonical. This SQLite file is a rebuildable query index.",
                        "search_policy": "Search folds case and Vedic pitch marks only. Phonemic diacritics and original display/source strings are preserved. Terms are literal, combined with AND. Whole-source views and published translations remain separate from Sanskrit structured passages and project reading counts."}
            connection.executemany("INSERT INTO metadata VALUES(?,?)", [(key, encoded(value)) for key, value in metadata.items()])
        if connection.execute("PRAGMA foreign_key_check").fetchall():
            raise ValueError("Derived store contains broken foreign keys")
        connection.execute("PRAGMA optimize")
        connection.close()
        connection = None
        if input_manifest(root)["fingerprint"] != manifest["fingerprint"]:
            raise RuntimeError("Canonical inputs changed during the build. Run the builder again.")
        os.replace(temp_path, destination)
        return {"database": str(destination), "bytes": destination.stat().st_size, "counts": counts, "fts5": fts,
                "fingerprint": manifest["fingerprint"]}
    finally:
        if connection is not None:
            connection.close()
        temp_path.unlink(missing_ok=True)


def store_is_current(root=ROOT, db_path=None):
    database = Path(db_path) if db_path else Path(root) / DEFAULT_DATABASE
    if not database.is_file():
        return False
    try:
        with sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True) as connection:
            row = connection.execute("SELECT value_json FROM metadata WHERE key='input_manifest'").fetchone()
            return bool(row) and json.loads(row[0])["fingerprint"] == input_manifest(root)["fingerprint"]
    except (sqlite3.DatabaseError, KeyError, ValueError):
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Derived database destination")
    parser.add_argument("--no-fts", action="store_true", help="Build the literal-search fallback (also useful for checking portability)")
    args = parser.parse_args()
    print(json.dumps(build_store(destination=args.output, enable_fts=not args.no_fts), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
