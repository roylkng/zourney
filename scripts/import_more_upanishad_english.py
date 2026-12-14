#!/usr/bin/env python3
"""Rebuild additional early English witnesses from pinned historical OCR spans.

The shared historical projection retains its established, lossless coordinate
system. This wrapper owns only the additional manifest, translation files and
audit. It never changes source registration, Sanskrit records or reading state.
"""
import json
from pathlib import Path

from import_historical_upanishad_english import import_witness

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "data/more-upanishad-english-witnesses.json"
AUDIT = "data/more-upanishad-english-import-audit.json"


def main():
    manifest = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
    audits, work_ids, total = [], set(), 0
    for witness in manifest["witnesses"]:
        rows, audit = import_witness(witness, ROOT)
        output = ROOT / "corpus/translations" / (witness["source_id"] + ".jsonl")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n"
                                  for row in rows), encoding="utf-8")
        audits.append(audit)
        work_ids.update(row["work_id"] for row in rows)
        total += len(rows)
    audit = {
        "schema_version": 1,
        "source_count": len(audits),
        "translation_excerpt_count": total,
        "translation_work_count": len(work_ids),
        "source_page_count": sum(w["source_page_count"] for w in audits),
        "structured_sanskrit_passages_added": 0,
        "project_readings_added": 0,
        "independent_philological_reviews_added": 0,
        "witnesses": audits,
        "note": "Exact historical page spans establish source presence. The Culika/Mantrika specimen is explicitly partial. Paramahamsa is preserved through an embedded quotation series. These imports do not certify complete translations, corrected OCR, Sanskrit verse alignment or completed study.",
    }
    (ROOT / AUDIT).write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"more_upanishad_english_sources": len(audits),
                      "translation_excerpts": total, "work_identities": len(work_ids)}))


if __name__ == "__main__":
    main()
