#!/usr/bin/env python3
"""Report English acquisition independently of Sanskrit and project-study totals."""
from collections import Counter, defaultdict
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    read = lambda name: json.loads((ROOT / name).read_text(encoding="utf-8"))
    sources = [s for s in read("data/source-register.json")["sources"]
               if s.get("text_type") == "translation" and s.get("local_files")]
    works = {w["id"]: w for w in read("data/text-catalogue.json")["works"]}
    scope = read("data/study-scope.json")
    members = read("data/upanishad-scope-108.json")["entries"]
    index = {w["id"]: w for w in read("data/collection-index.json")["works"]}
    by_work, kinds, source_counts = Counter(), Counter(), Counter()
    for path in sorted((ROOT / "corpus/translations").glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            by_work[row["work_id"]] += 1
            kinds[row["unit_kind"]] += 1
            source_counts[row["source_id"]] += 1
    acquired = defaultdict(list)
    for source in sources:
        for work_id in source.get("work_ids", []):
            acquired[work_id].append(source["id"])

    def status(work_id):
        qualifications = []
        for source in sources:
            if work_id not in source.get("work_ids", []):
                continue
            coverage = source.get("coverage", {})
            specific = coverage.get("work_coverage", {}).get(work_id, {})
            if work_id in coverage.get("partial_work_ids", []) or specific.get("known_gaps"):
                qualifications.append({"source_id": source["id"], "extent": specific.get("extent"),
                                       "known_gaps": specific.get("known_gaps", [])})
        return {"work_id": work_id, "title": works[work_id].get("title_iast", works[work_id]["title"]),
                "sanskrit_primary_captured": bool(index[work_id]["source_ids"]),
                "english_edition_files_captured": bool(acquired[work_id]),
                "english_source_ids": acquired[work_id], "english_reader_records": by_work[work_id],
                "english_capture_status": "not_acquired" if not acquired[work_id] else "captured_with_known_gaps" if qualifications else "captured_extent_not_certified",
                "known_english_gaps": qualifications, "complete_english_work_verified": False,
                "proofreading_complete": False, "verse_alignment_complete": False,
                "project_study_increment_from_import": 0}

    upanishads = [{"muktika_no": row["muktika_no"], **status(row["work_id"])} for row in members]
    samhitas = [status(work_id) for work_id in scope["minimum_samhita_witnesses"]]
    principals = [status(work_id) for work_id in scope["principal_upanishad_selection"]]
    vedic_prose = [status(work_id) for work_id, work in works.items()
                   if work["family"] in ("Vedic Brahmanas", "Vedic Aranyakas")]
    counts = {"translation_records": sum(by_work.values()), "translation_records_by_kind": dict(kinds),
              "works_with_english_reader_records": len(by_work),
              "works_with_english_edition_files": sum(bool(value) for value in acquired.values()),
              "english_source_editions_or_components": len(sources),
              "muktika_members_with_english_files": sum(row["english_edition_files_captured"] for row in upanishads),
              "muktika_members_without_english_files": sum(not row["english_edition_files_captured"] for row in upanishads),
              "muktika_members_with_known_english_gaps": sum(bool(row["known_english_gaps"]) for row in upanishads),
              "principal_upanishads_with_english_files": sum(row["english_edition_files_captured"] for row in principals),
              "samhita_targets_with_english_files": sum(row["english_edition_files_captured"] for row in samhitas),
              "vedic_prose_catalogue_targets": len(vedic_prose),
              "vedic_prose_with_sanskrit_primary": sum(row["sanskrit_primary_captured"] for row in vedic_prose),
              "vedic_prose_with_english_files": sum(row["english_edition_files_captured"] for row in vedic_prose),
              "vedic_prose_with_known_english_gaps": sum(bool(row["known_english_gaps"]) for row in vedic_prose)}
    report = {"schema_version": 1, "as_of": read("data/collection-config.json")["as_of"], "counts": counts,
              "counting_rule": "English source-file presence, page or hymn views, proofreading, Sanskrit alignment and project study are distinct. A captured edition can contain omissions, Latin passages and OCR defects.",
              "samhitas": samhitas, "principal_upanishads": principals, "upanishads_108": upanishads,
              "vedic_prose": vedic_prose,
              "sources": [{"source_id": source["id"], "label": source["label"], "url": source["url"],
                           "translator": source.get("translator"), "publication_year": source.get("publication_year"),
                           "work_ids": source.get("work_ids", []), "reader_records": source_counts[source["id"]],
                           "coverage": source.get("coverage", {}), "notes": source.get("notes", [])}
                          for source in sources]}
    (ROOT / "data/english-coverage.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Sanskrit and English acquisition coverage", "", "Generated from the acquired source register and actual English reader records.", "",
             f"The reader has **{counts['translation_records']:,} English source records** across **{counts['works_with_english_reader_records']} work identities**. The records are OCR pages and edition-level sections, not a combined verse total.", "",
             f"Some published English source text is captured for **{counts['muktika_members_with_english_files']} of the 108 named Upaniṣads**. **{counts['muktika_members_without_english_files']} remain without a captured English edition**. At least **{counts['muktika_members_with_known_english_gaps']} captured identities have specifically recorded missing portions**. All {len(principals)} members of the principal selection have an English source capture. These are source-presence figures. Complete English works, translation accuracy and completed study are not certified.", "",
             "## Saṃhitā witness targets", "",
             "| Target | Sanskrit primary wording | English edition files | English reader records |",
             "|---|---:|---:|---:|"]
    for row in samhitas:
        lines.append(f"| {row['title']} | {'Captured' if row['sanskrit_primary_captured'] else 'Missing'} | {'Captured with qualifications' if row['english_edition_files_captured'] else 'Missing'} | {row['english_reader_records']:,} |")
    lines += ["", "English files do not fill a missing Sanskrit witness. In particular, Griffith identifies a Rāṇāyanīya basis for his Sāmaveda translation. This is not automatically paired with the captured Kauthuma Sanskrit.", "",
              "## Named Upaniṣads", "", "| Muktikā number | Work | English edition files | English reader pages or sections |", "|---:|---|---|---:|"]
    for row in upanishads:
        label = "Captured, known missing portions" if row["known_english_gaps"] else "Captured, extent not certified" if row["english_edition_files_captured"] else "Not acquired"
        lines.append(f"| {row['muktika_no']} | {row['title']} | {label} | {row['english_reader_records']} |")
    lines += ["", "## Brāhmaṇa and Āraṇyaka catalogue targets", "",
              "These are the current catalogue identities, including separately catalogued fragments and embedded texts. They are not a claim to exhaust every surviving Vedic prose text. Sanskrit source presence can be partial. See each source's extent audit.", "",
              "| Work | Sanskrit source wording | English source status | English reader pages or sections |",
              "|---|---|---|---:|"]
    for row in vedic_prose:
        label = "Captured, known missing portions" if row["known_english_gaps"] else "Captured, extent not certified" if row["english_edition_files_captured"] else "Not acquired"
        lines.append(f"| {row['title']} | {'Present, extent qualified' if row['sanskrit_primary_captured'] else 'Not acquired'} | {label} | {row['english_reader_records']:,} |")
    lines += ["", "## Specifically recorded English gaps", ""]
    for row in upanishads + vedic_prose:
        for qualification in row["known_english_gaps"]:
            for gap in qualification["known_gaps"]:
                lines.append(f"- **{row['title']}** ({qualification['source_id']}): {gap['description']}")
    lines += ["", "## Captured editions", ""]
    for source in report["sources"]:
        lines.append(f"### {source['label']}")
        lines += ["", f"[Source]({source['url']}). Reader records: {source['reader_records']:,}.", ""]
        lines += ["- " + note for note in source["notes"]]
        lines += [""]
    lines += ["## What remains", "", "Preserve the gaps as source data. OCR correction requires comparison with the scan. A complete list of hymn page titles does not establish complete English text. Translations, editorial explanations and Sanskrit primary wording need distinct evidence links before verse-level alignment or a cumulative knowledge map is expanded.", ""]
    (ROOT / "docs/english-coverage.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"english_coverage": counts}))


if __name__ == "__main__":
    main()
