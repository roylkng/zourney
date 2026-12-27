#!/usr/bin/env python3
"""Build loss-preserving passage records and a portable offline research reader.

Python standard library only. This never marks a passage read merely because it
has been imported. The separate data/readings records determine reading status.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import runpy
import sys
from collections import Counter, defaultdict
from pathlib import Path
from reading_quality import reading_status

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RV_WORK = "rigveda-samhita-sakala"
RV_SOURCE = "vedaweb-rigveda"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rigveda_edition(edition: str):
    path = ROOT / f"corpus/vendor/vedaweb/rigveda/versions/{edition}.csv"
    raw = path.read_bytes().decode("utf-8")
    lines = raw.split("\n")
    if lines[-1] == "":
        lines.pop()
    stanzas = defaultdict(list)
    issues = []
    seen = set()
    for number, line in enumerate(lines, 1):
        if line.endswith("\r"):
            line = line[:-1]
        fields = line.split("\t")
        if len(fields) < 3:
            raise ValueError(f"{edition}:{number}: expected at least three fields")
        reference, label, text = fields[:3]
        if not re.fullmatch(r"\d{2}\.\d{3}\.\d{2}", reference):
            raise ValueError(f"{edition}:{number}: invalid stanza ID {reference!r}")
        key = reference, label
        if key in seen:
            raise ValueError(f"{edition}:{number}: duplicate stanza/segment {key}")
        seen.add(key)
        record = {"label": label, "text": text, "source_line": number}
        if len(fields) > 3:
            record["extra_fields"] = fields[3:]
            issues.append({"type": "extra_tsv_fields", "edition": edition,
                           "source_line": number, "reference": reference,
                           "segment": label, "fields_preserved": fields[3:]})
        stanzas[reference].append(record)
    return dict(stanzas), {"edition": edition, "path": str(path.relative_to(ROOT)),
                           "sha256": sha256(path), "rows": len(lines),
                           "stanzas": len(stanzas)}, issues


def build_rigveda(config):
    editions = {}
    audits = []
    issues = []
    for name in ("aufrecht", "eichler"):
        editions[name], audit, found = read_rigveda_edition(name)
        audits.append(audit)
        issues.extend(found)
        expected = config["rigveda_expected"]["edition_rows"][name]
        if audit["rows"] != expected:
            raise ValueError(f"Unexpected row count in pinned {name} witness")
    ids = sorted(editions["aufrecht"])
    if set(ids) != set(editions["eichler"]):
        raise ValueError("Rigveda witnesses have different stanza-ID sets")
    expected = config["rigveda_expected"]
    counts = {"books": len({i[:2] for i in ids}),
              "hymns": len({i[:6] for i in ids}), "verses": len(ids)}
    for key, count in counts.items():
        if count != expected[key]:
            raise ValueError(f"Rigveda {key}: {count} differs from pinned expectation {expected[key]}")
    if ids[0] != expected["first_reference"] or ids[-1] != expected["last_reference"]:
        raise ValueError("Rigveda boundary references do not match the verified witness")
    records = []
    alignment = []
    for ref in ids:
        versions = {key: {"script": "Devanagari" if key == "eichler" else "IAST",
                          "source_id": RV_SOURCE,
                          "segments": editions[key][ref]}
                    for key in editions}
        labels = {key: [part["label"] for part in versions[key]["segments"]]
                  for key in versions}
        if labels["aufrecht"] != labels["eichler"]:
            alignment.append({"reference": ref, "segment_labels": labels})
        book, hymn, verse = map(int, ref.split("."))
        records.append({"id": f"rv.{ref}", "work_id": RV_WORK,
                        "source_id": RV_SOURCE, "source_ref": ref,
                        "reference": f"Ṛgveda {book}.{hymn}.{verse}",
                        "location": {"book": book, "hymn": hymn, "verse": verse},
                        "versions": versions})
    output = ROOT / "corpus/normalized/rigveda.jsonl"
    write_jsonl(output, records)
    report = {"schema_version": 1, "counts": counts, "editions": audits,
              "extra_field_issues": issues,
              "segmentation_disagreements": alignment,
              "segmentation_disagreement_count": len(alignment),
              "note": "Witnesses retain their own segment labels. Different segmentation is not automatically a textual omission. No source text was silently corrected."}
    write_json(DATA / "import-audit.json", report)
    return records, report


def load_readings(known_ids):
    annotations = {}
    hymns = []
    for path in sorted((DATA / "readings").glob("*.json")):
        reading = read_json(path)
        hymns.append(reading)
        for verse in reading.get("verses", []):
            key = verse["id"]
            if key not in known_ids:
                raise ValueError(f"Reading refers to absent passage: {key}")
            if key in annotations:
                raise ValueError(f"Duplicate reading annotation: {key}")
            annotations[key] = {**verse, "reading_id": reading["id"],
                                "source_refs": reading.get("source_refs", []),
                                "review_note": reading.get("review_note", "Provisional project reading")}
    return annotations, hymns


def browser_passage(record, sources=None):
    if record["work_id"] == RV_WORK:
        loc = record["location"]
        return {"id": record["id"], "work_id": RV_WORK,
                "reference": record["reference"], "group": f"rv.{loc['book']:02}.{loc['hymn']:03}",
                "group_label": f"Maṇḍala {loc['book']} · Hymn {loc['hymn']}",
                "text_iast": "\n".join(p["text"] for p in record["versions"]["aufrecht"]["segments"]),
                "text_deva": "\n".join(p["text"] for p in record["versions"]["eichler"]["segments"]),
                "source_id": RV_SOURCE,
                "edition_labels": {"iast": "Aufrecht-derived VedaWeb witness",
                                   "deva": "Eichler-derived VedaWeb witness"}}
    ref = record.get("reference") or record.get("source_ref", record["id"])
    location = record.get("location", {})
    if record.get("navigation"):
        navigation = record["navigation"]
        group = record["group"]
    elif record["work_id"] == "katha-upanishad":
        section = int(record["id"].split(".")[1])
        navigation = {"book": "all", "section": str(section),
                      "book_label": "All six vallīs",
                      "group_label": f"Vallī {section}"}
        group = ".".join(record["id"].split(".")[:2])
    else:
        chapter = location["chapter"]
        section = location.get("section", chapter)
        single_group = record["work_id"] == "svetasvatara-upanishad"
        group = (f"{record['work_id']}.{chapter:02}" if single_group
                 else f"{record['work_id']}.{chapter:02}.{section:02}")
        navigation = {"book": str(chapter), "section": str(section),
                      "book_label": f"Chapter {chapter}",
                      "group_label": f"Chapter {chapter}" if single_group else f"Section {chapter}.{section}"}
    devanagari = record.get("script") in {"Deva", "Devanagari", "sa-Deva"}
    source = (sources or {}).get(record["source_id"], {})
    edition_label = source.get("label") or source.get("title") or source.get("name") or record["source_id"]
    result = {"id": record["id"], "work_id": record["work_id"],
            "reference": ref, "group": group,
            "group_label": navigation["group_label"], "navigation": navigation,
            "text_iast": "" if devanagari else record["text"],
            "text_deva": record["text"] if devanagari else "", "source_id": record["source_id"],
            "edition_labels": {"deva" if devanagari else "iast": edition_label}}
    for key in ("source_ref", "source_label", "source_ref_status", "source_notes", "source_warnings",
                "source_segments", "source_segment_boundaries", "passage_unit", "unit_kind",
                "source_record_kind", "source_encoding_status", "edition_status"):
        if record.get(key):
            result[key] = record[key]
    related = record.get("related_source_material", [])
    if related:
        result["related_source_material"] = related
    return result


def load_narrative_readings(known_ids):
    annotations, documents = {}, []
    for path in sorted((DATA / "narrative-readings").glob("*.json")):
        document = read_json(path)
        if document.get("word_by_word_complete") is not False:
            raise ValueError("Narrative notes must not imply exhaustive word analysis")
        if not (ROOT / document["note_path"]).is_file():
            raise ValueError("Narrative reading note is missing")
        documents.append(document)
        for passage in document["passages"]:
            identifier = passage["id"]
            if identifier not in known_ids or identifier in annotations:
                raise ValueError("Absent or duplicate narrative passage: " + identifier)
            annotations[identifier] = {**passage, "work_id": document["work_id"],
                "status": document["status"], "word_by_word_complete": False,
                "independently_reviewed": document["independently_reviewed"],
                "source_refs": document["source_refs"], "note_path": document["note_path"]}
    return annotations, documents


def load_word_ledgers(known_ids):
    """Keep source-token accounting separate from the Rigvedic Padapāṭha ledger."""
    rows = {}
    for path in sorted((DATA / 'word-ledgers').glob('*.json')):
        document = read_json(path)
        if document.get('source_token_accounting_complete') is not True:
            continue
        for passage in document['passages']:
            identifier = passage['id']
            if identifier not in known_ids or identifier in rows:
                raise ValueError('Absent or duplicate source-token ledger passage: ' + identifier)
            rows[identifier] = {**passage, 'work_id': document['work_id'],
                'note_path': document['note_path'], 'status': document['status']}
    return rows


def build_study_progress(works, readings):
    scope = read_json(DATA / "study-scope.json")
    membership = read_json(DATA / scope["muktika_membership_file"].split("/")[-1])
    by_id = {work["id"]: work for work in works}
    def status(work_id):
        work = by_id[work_id]
        return {"work_id": work_id, "title": work.get("title_iast", work["title"]),
                "source_acquired": bool(work["source_ids"]),
                "structured_passages": work["structured_passages"],
                "first_pass_passages": work["first_pass_passages"],
                "narrative_passages": work["narrative_passages"],
                "source_view_count": work["source_view_count"],
                "source_token_study_passages": work["source_token_study_passages"],
                "source_ids": work["source_ids"],
                "identity_notes": work.get("identity_notes", [])}
    entries = [{**entry, **status(entry["work_id"])} for entry in membership["entries"]]
    active = [work for work in works if work["family"] in scope["active_families"]]
    veda_rows = []
    for veda in scope["four_vedas"]:
        matching = [work for work in active if veda in work.get("veda_association", [])]
        veda_rows.append({"veda": veda, "catalogued_works": len(matching),
                          "acquired_works": sum(bool(work["source_ids"]) for work in matching),
                          "structured_works": sum(bool(work["structured_passages"]) for work in matching),
                          "structured_passages": sum(work["structured_passages"] for work in matching),
                          "first_pass_passages": sum(work["first_pass_passages"] for work in matching)})
    result = {"schema_version": 1, "as_of": scope["as_of"], "directive": scope["directive"],
              "completion_requirements": scope["completion_requirements"],
              "scope_limits": scope["scope_limits"], "veda_coverage": veda_rows,
              "minimum_samhita_witnesses": [status(key) for key in scope["minimum_samhita_witnesses"]],
              "principal_upanishads": [status(key) for key in scope["principal_upanishad_selection"]],
              "upanishads_108": entries,
              "upanishads_108_counts": {"listed": len(entries),
                 "with_acquired_source": sum(row["source_acquired"] for row in entries),
                 "with_structured_passages": sum(bool(row["structured_passages"]) for row in entries),
                 "with_project_first_pass": sum(bool(row["first_pass_passages"]) for row in entries),
                 "with_narrative_notes": sum(bool(row["narrative_passages"]) for row in entries),
                 "with_source_token_studies": sum(bool(row["source_token_study_passages"]) for row in entries)},
              "active_work_ids": [work["id"] for work in active],
              "deferred_work_ids": [work["id"] for work in works if work not in active],
              "independent_review_count": sum(row.get("status") == "independently_reviewed"
                                              and bool(row.get("reviewer")) for row in readings.values()),
              "note": "Counts refer to selected digital witnesses and different source units. They are not a claim of finishing the Vedas, all Upanishads, or every recension. Traditional Muktika affiliations and historical school assignments remain separate."}
    write_json(DATA / "study-progress.json", result)
    lines = ["# Vedas and Upaniṣads: coverage register", "", f"As of {scope['as_of']}. Generated from the named scope and actual source records.", "",
             "The current priority is thorough Vedic and Upaniṣadic study before expanding into later Hindu literature. Source capture, structured passages, narrative interpretation and exhaustive word analysis are separate milestones.", "",
             "## Named Saṃhitā witness targets", "",
             "| Witness | Source captured | Structured source units | Separate source views | First-pass passages |",
             "|---|---:|---:|---:|---:|"]
    for row in result["minimum_samhita_witnesses"]:
        lines.append(f"| {row['title']} | {'Yes' if row['source_acquired'] else 'No'} | {row['structured_passages']:,} | {row['source_view_count']} | {row['first_pass_passages']} |")
    lines.extend(["", "These twelve named targets cover four Vedic traditions and both Yajurveda branches. Capture means selected source wording is available. It does not certify a complete critical edition. Kapiṣṭhala survives fragmentarily. Supplements, chant books and associated prose remain separate targets.", "",
                  "## The 108-member Muktikā register", "",
                  "The names and traditional affiliations follow the declared register in `data/upanishad-scope-108.json`. Capture can be partial, mixed with commentary or based on an unverified community transcription. Exact witness limitations remain in the source register.", "",
                  "| No. | Named member | Traditional Veda | Source captured | Structured units | Padapāṭha studies | Source-token studies | Narrative passages |",
                  "|---:|---|---|---:|---:|---:|---:|---:|"])
    for row in entries:
        lines.append(f"| {row['muktika_no']} | {row['title']} | {row['traditional_veda']} | {'Yes' if row['source_acquired'] else 'No'} | {row['structured_passages']:,} | {row['first_pass_passages']} | {row['source_token_study_passages']} | {row['narrative_passages']} |")
    lines.extend(["", "## Identity qualifications", ""])
    for row in entries:
        for note in row["identity_notes"]:
            lines.append(f"- **{row['muktika_no']}. {row['title']}:** {note}")
    lines.extend(["", "## Thorough completion", ""])
    lines.extend(f"- {item}" for item in scope["completion_requirements"])
    lines.extend(["", "The live offline reader has a filterable coverage view. A source capture does not automatically change reading or independent-review status.", ""])
    (ROOT / "docs/study-coverage.md").write_text("\n".join(lines), encoding="utf-8")
    return result


def build_graph(works, readings, passages, sources):
    nodes = {w["id"]: {"id": w["id"], "label": w.get("title_iast") or w["title"],
                         "type": "textual_record"} for w in works}
    edges = []
    for work in works:
        for relation in work.get("relationships", []):
            edges.append({"source": work["id"], "target": relation["target_id"],
                          "type": relation["type"], "source_url": relation.get("source_url"),
                          "note": relation.get("note", "")})
        for veda in work.get("veda_association", []):
            veda_id = "veda:" + veda.lower()
            nodes[veda_id] = {"id": veda_id, "label": veda, "type": "vedic_affiliation"}
            edges.append({"source": work["id"], "target": veda_id,
                          "type": "affiliated_with", "source_url": next((s.get("url") for s in work.get("sources", []) if s.get("url")), None),
                          "note": "Affiliation does not by itself assert containment."})
    passage_lookup = {p["id"]: p for p in passages}
    source_lookup = {s["id"]: s for s in sources}
    for passage_id, reading in readings.items():
        nodes[passage_id] = {"id": passage_id, "label": passage_id, "type": "annotated_passage"}
        passage = passage_lookup[passage_id]
        edges.append({"source": passage["work_id"], "target": passage_id, "type": "contains",
                      "source_url": source_lookup.get(passage["source_id"], {}).get("url"),
                      "note": "Canonical locator in the selected witness."})
        for word in reading.get("words", []):
            lemma = word.get("lemma") or word.get("surface", "")
            term_id = "lexeme:" + hashlib.sha256(lemma.encode()).hexdigest()[:16]
            nodes[term_id] = {"id": term_id, "label": lemma, "type": "provisional_lexical_entry"}
            edges.append({"source": passage_id, "target": term_id, "type": "annotated_with_lemma",
                          "source_url": word.get("source_url"),
                          "note": f"Project analysis at position {word.get('position')}. This is not a universal claim about the term's meaning."})
    return {"schema_version": 1, "nodes": list(nodes.values()), "edges": edges,
            "scope_note": "Typed textual relations and provisional annotations. Not a graph of metaphysical facts or an automatically inferred equivalence of concepts."}


def run_stage(path):
    # Each importer owns its CLI. Build options must not leak into its parser.
    previous = sys.argv
    try:
        sys.argv = [str(path)]
        runpy.run_path(str(path), run_name="__main__")
    finally:
        sys.argv = previous


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--standalone", action="store_true", help="Also export the legacy complete HTML snapshot to build/collection.html")
    args = parser.parse_args()
    config = read_json(DATA / "collection-config.json")
    catalogue = read_json(DATA / "text-catalogue.json")
    source_register = read_json(DATA / "source-register.json")
    sources = source_register["sources"]
    records, audit = build_rigveda(config)
    katha_importer = ROOT / "scripts/import_gretil.py"
    if katha_importer.exists():
        run_stage(katha_importer)
    for name in ("import_prose.py", "import_additional.py", "import_vedic_prose.py", "import_samhitas.py", "import_upanishads.py", "import_khilani.py", "import_source_views.py", "import_kathaka_views.py", "import_maitrayani.py", "import_satapatha.py", "import_satapatha_wiki.py", "import_historical_sanskrit_scans.py", "import_jaiminiya_upanisad_brahmana.py", "import_more_vedic_prose.py", "import_english_translations.py", "import_historical_upanishad_english.py", "import_rigveda_english.py", "import_more_upanishad_english.py"):
        importer = ROOT / "scripts" / name
        if importer.exists():
            run_stage(importer)
    for path in sorted((ROOT / "corpus/normalized").glob("*.jsonl")):
        if path.name != "rigveda.jsonl":
            records.extend(json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
    ids = {r["id"] for r in records}
    if len(ids) != len(records):
        raise ValueError("Duplicate normalized passage IDs")
    readings, hymn_readings = load_readings(ids)
    narrative_readings, narrative_documents = load_narrative_readings(ids)
    token_studies = load_word_ledgers(ids)
    token_counts = Counter(row['work_id'] for row in token_studies.values())
    source_views = [json.loads(line) for path in sorted((ROOT / 'corpus/source-views').glob('*.jsonl'))
                    for line in path.read_text().splitlines() if line.strip()]
    view_counts = Counter(row['work_id'] for row in source_views)
    translations = [json.loads(line) for path in sorted((ROOT / 'corpus/translations').glob('*.jsonl'))
                    for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
    translation_counts = Counter(row['work_id'] for row in translations)
    by_work = Counter(r["work_id"] for r in records)
    passage_work = {r["id"]: r["work_id"] for r in records}
    read_ids = {key for key, value in readings.items() if reading_status(value) != "draft"}
    read_counts = Counter(passage_work[key] for key in read_ids)
    narrative_counts = Counter(passage_work[key] for key in narrative_readings)
    acquired = defaultdict(list)
    for source in sources:
        work_id = config["source_to_work"].get(source["id"])
        if (work_id and source.get("local_files") and source.get("text_type") != "translation"
                and source.get("coverage", {}).get("counts_as_acquired_primary") is not False):
            acquired[work_id].append(source["id"])
    works = []
    for original in catalogue["works"]:
        work = dict(original)
        work["source_ids"] = acquired.get(work["id"], [])
        work["structured_passages"] = by_work[work["id"]]
        work["first_pass_passages"] = read_counts[work["id"]]
        work["narrative_passages"] = narrative_counts[work["id"]]
        work["source_token_study_passages"] = token_counts[work["id"]]
        work["source_view_count"] = view_counts[work["id"]]
        work["availability"] = ("structured" if by_work[work["id"]]
                                else "acquired, segmentation pending" if acquired.get(work["id"])
                                else "catalogued")
        work["reading_status"] = ("source-token first pass, philological review pending" if token_counts[work["id"]]
                                  else "in progress" if read_counts[work["id"]]
                                  else "narrative first pass, word analysis pending" if narrative_counts[work["id"]]
                                  else "unstarted")
        works.append(work)
    independent = sum(1 for r in readings.values()
                      if r.get("status") == "independently_reviewed" and r.get("reviewer"))
    progress = {"schema_version": 1, "as_of": config["as_of"],
                "catalogued_works": len(works), "acquired_work_records": len(acquired),
                "structured_passages": len(records),
                "first_pass_passages": sum(read_counts.values()),
                "reading_packet_passages": len(readings),
                "draft_passages": len(readings) - len(read_ids),
                "narrative_passages": len(narrative_readings),
                "source_views": len(source_views),
                "translation_records": len(translations),
                "translation_works": len(translation_counts),
                "translation_by_work": dict(translation_counts),
                "translation_records_by_kind": dict(Counter(row['unit_kind'] for row in translations)),
                "source_token_study_passages": len(token_studies),
                "source_graphic_tokens_accounted": sum(len(r['source_tokens']) for r in token_studies.values()),
                "source_token_analysis_groups": sum(len(r['analysis_groups']) for r in token_studies.values()),
                "source_token_teaching_components": sum(len(g['components']) for r in token_studies.values() for g in r['analysis_groups']),
                "word_annotations": sum(len(r.get("words", [])) for r in readings.values()),
                "source_padapatha_units_annotated": sum(r.get("source_pada_unit_count", 0) for r in readings.values()),
                "independently_reviewed_passages": independent,
                "rigveda": {**audit["counts"], "editions": 2,
                            "first_pass_passages": read_counts[RV_WORK]},
                "structured_by_work": dict(by_work),
                "scope_note": config["scope_note"],
                "unit_note": "Sanskrit verses, prose divisions, and pedagogical word units are different units. First-pass analysis is provisional, and acquired does not mean read."}
    write_json(DATA / "progress.json", progress)
    write_json(DATA / "collection-index.json", {"schema_version": 1, "works": works})
    study = build_study_progress(works, readings)
    graph = build_graph(works, readings, records, sources)
    write_json(DATA / "knowledge-graph.json", graph)
    next_packet = next((r["id"] for r in records if r["work_id"] == RV_WORK and r["id"] not in readings), None)
    next_rv = next((r["id"] for r in records if r["work_id"] == RV_WORK and r["id"] not in read_ids), None)
    write_json(DATA / "reading-checkpoint.json", {
        "schema_version": 1, "as_of": config["as_of"], "next_passage": next_rv,
        "next_unprocessed_passage": next_packet, "draft_count": len(readings) - len(read_ids),
        "completed_first_pass": sorted(read_ids), "independent_review_count": independent,
        "completed_source_token_first_pass": sorted(token_studies),
        "source_token_open_questions": [{"passage_id": key, "questions": value.get('open_questions', [])}
            for key,value in token_studies.items() if value.get('open_questions')],
        "unresolved": [{"passage_id": key, "questions": value.get("open_questions", [])}
                       for key, value in readings.items() if value.get("open_questions")],
        "hymn_open_questions": [{"id": h["id"], "questions": h.get("open_questions", [])}
                                for h in hymn_readings if h.get("open_questions")],
        "note": "Repair next_passage first. next_unprocessed_passage is inventory only. Legacy labels without evidence are drafts. This checkpoint does not certify mastery."})
    if args.standalone:
        source_lookup = {s["id"]: s for s in sources}
        bundle = {"meta": {"date": config["as_of"], "scope_note": config["scope_note"]},
                  "works": works, "sources": sources, "progress": progress,
                  "readings": {k: v for k, v in readings.items() if k in read_ids}, "narrative_readings": narrative_readings,
                  "passages": [browser_passage(r, source_lookup) for r in records],
                  "graph": graph, "study": study}
        template = (ROOT / "web/template.html").read_text(encoding="utf-8")
        encoded = json.dumps(bundle, ensure_ascii=False, separators=(",", ":"))
        encoded = encoded.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
        html = template.replace("__STYLE__", (ROOT / "web/styles.css").read_text(encoding="utf-8"))
        html = html.replace("__DATA__", encoded)
        html = html.replace("__SCRIPT__", (ROOT / "web/app.js").read_text(encoding="utf-8"))
        if any(marker in html for marker in ("__STYLE__", "__DATA__", "__SCRIPT__")):
            raise ValueError("An unresolved template marker remains")
        (ROOT / "build").mkdir(parents=True, exist_ok=True)
        (ROOT / "build/collection.html").write_text(html, encoding="utf-8")
    summary = (f"# Coverage snapshot\n\nAs of {config['as_of']}. Generated by `python scripts/build.py`.\n\n"
               f"- Catalogue records: {len(works)}. These include overlapping works and recensions.\n"
               f"- Work records with acquired witnesses: {len(acquired)}.\n"
               f"- Structured passage records: {len(records):,}.\n"
               f"- Separate whole-source views: {len(source_views)}. These do not add to structured-passage or reading totals.\n"
               f"- English translation records: {len(translations):,} across {len(translation_counts)} work identities. Source pages and edition sections are separate units, outside Sanskrit and project-study totals.\n"
               f"- Ṛgveda: {audit['counts']['verses']:,} stanza IDs, {audit['counts']['hymns']:,} hymns, two preserved editions.\n"
               f"- Packet inventory: {len(readings):,} passages, including {len(readings)-len(read_ids):,} drafts. First address without a packet: `{next_packet}`.\n"
               f"- Evidence-backed first passes: {sum(read_counts.values())}.\n"
               f"- Separate provisional narrative passage studies: {len(narrative_readings)}. These do not count as exhaustive word analysis.\n"
               f"- Pedagogical entries including drafts: {progress['word_annotations']}.\n"
               f"- Separate source-token studies: {len(token_studies)} passages, {progress['source_graphic_tokens_accounted']} graphic source tokens, {progress['source_token_teaching_components']} teaching components. These are not Padapāṭha counts.\n"
               f"- Independently reviewed passages: {independent}.\n"
               f"- Next passage requiring first-pass work: `{next_rv}`.\n\n"
               "These are different measurements. Full import coverage does not imply full reading or understanding.\n\n"
               f"The two Ṛgveda witnesses differ in segment labels at {len(audit['segmentation_disagreements'])} stanza IDs. "
               f"The import preserves {len(audit['extra_field_issues'])} source row with extra TSV fields. "
               "See `data/import-audit.json` for the exact records.\n")
    (ROOT / "docs/coverage.md").write_text(summary, encoding="utf-8")
    run_stage(ROOT / "scripts/update_vedic_coverage.py")
    run_stage(ROOT / "scripts/update_english_coverage.py")
    from source_plan import update as refresh_source_plan
    refresh_source_plan(ROOT, write=True)
    from source_evaluation import update as refresh_source_evaluation
    from research_cases import update as refresh_research_cases
    refresh_source_evaluation(ROOT, write=True)
    refresh_research_cases(ROOT, write=True)
    from build_store import build_store
    store_result = build_store(root=ROOT)
    print(json.dumps({"progress": progress, "store": store_result, "standalone_export": args.standalone}, ensure_ascii=False))


if __name__ == "__main__":
    main()
