#!/usr/bin/env python3
"""Expose inspected scan ranges as uncorrected OCR pages, never as mantras."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "data/historical-sanskrit-scan-witnesses.json"
VIEWS = "corpus/source-views/historical-sanskrit-scans.jsonl"
AUDIT = "data/historical-sanskrit-scan-audit.json"


def sha256(value):
    return hashlib.sha256(value).hexdigest()


def main():
    manifest = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
    rows, sources = [], []
    for witness in manifest["witnesses"]:
        for item in witness["local_files"]:
            raw = (ROOT / item["path"]).read_bytes()
            if len(raw) != item["bytes"] or sha256(raw) != item["sha256"]:
                raise ValueError(f"Acquired file changed: {item['path']}")
        xml_file = next(item for item in witness["local_files"] if item["role"] == "exact_djvu_ocr_xml")
        pdf_file = next(item for item in witness["local_files"] if item["role"] == "exact_scan_pdf")
        objects = ET.parse(ROOT / xml_file["path"]).getroot().findall(".//OBJECT")
        if len(objects) != witness["expected_ocr_objects"]:
            raise ValueError(f"Object count changed: {witness['source_id']}")
        body = set()
        for first, last in witness["body_object_ranges_inclusive"]:
            if first < 0 or last >= len(objects) or first > last:
                raise ValueError("Inspected body range is invalid")
            body.update(range(first, last + 1))
        pages, source_rows = [], []
        for index, obj in enumerate(objects):
            lines = obj.findall(".//LINE")
            line_words = [["".join(word.itertext()) for word in line.findall(".//WORD")] for line in lines]
            words = [word for line in line_words for word in line]
            all_words = ["".join(word.itertext()) for word in obj.findall(".//WORD")]
            if words != all_words:
                raise ValueError(f"WORD outside LINE or reordered in {witness['source_id']} OBJECT {index}")
            projected = "\n".join(" ".join(line) for line in line_words)
            nonempty = any(word.strip() for word in words)
            is_body = index in body
            classification = ("selected_primary_scan_body" if is_body else
                              "reference_only_edition" if not witness["reader_enabled"] else
                              "ancillary_outside_selected_body")
            identifier = None
            if witness["reader_enabled"] and is_body and nonempty:
                identifier = f"sourceview.{witness['view_id_stem']}.scan.{index:04}"
                local_anomalies = [issue for issue in witness["known_anomalies"] if index in issue.get("objects", [])]
                warnings = list(witness["reader_warnings"])
                warnings.extend(issue["description"] for issue in local_anomalies)
                row = {
                    "id": identifier,
                    "work_id": witness["work_id"],
                    "source_id": witness["source_id"],
                    "reference": f"{witness['short_title']} · scan page {index + 1} · uncorrected OCR",
                    "script": witness.get("script", "Devanagari"),
                    "text": projected,
                    "source_text": projected,
                    "source_span": {"start": 0, "end": len(projected), "coordinate_system": "decoded_djvu_object_word_projection"},
                    "source_path": xml_file["path"],
                    "source_sha256": xml_file["sha256"],
                    "source_url": f"https://archive.org/details/{witness['archive_identifier']}/page/n{index}/mode/1up",
                    "source_order": index + 1,
                    "source_object_index": index,
                    "source_scan_page_index": index,
                    "source_scan_path": pdf_file["path"],
                    "source_scan_sha256": pdf_file["sha256"],
                    "source_projection": "Every decoded DjVu WORD string in LINE order, with one space between words and one newline between lines. No textual correction or Sanskrit normalization.",
                    "source_projection_sha256": sha256(projected.encode("utf-8")),
                    "source_word_count": len(words),
                    "view_type": "scope_unresolved",
                    "text_type": "primary_with_ancillary_material",
                    "unit_kind": "whole_source_view_not_canonical_passage",
                    "counts_as_structured_passage": False,
                    "counts_as_read": False,
                    "independently_reviewed": False,
                    "identity_status": witness["identity_status"],
                    "primary_presence_confidence": "scan_identity_checked_ocr_unreliable",
                    "source_edition_status": witness["edition_status"],
                    "license": witness["license"],
                    "license_url": witness["license_url"],
                    "source_annotations": [],
                    "source_warnings": warnings,
                    "source_notes": witness["reader_notes"],
                    "related_source_material": []
                }
                rows.append(row)
                source_rows.append(row)
            pages.append({
                "object_index": index, "classification": classification,
                "line_count": len(lines), "word_count": len(words),
                "projection_chars": len(projected), "projection_sha256": sha256(projected.encode("utf-8")),
                "has_word_text": bool(nonempty), "view_id": identifier,
            })
        sources.append({
            "source_id": witness["source_id"], "work_id": witness["work_id"],
            "ocr_path": xml_file["path"], "ocr_sha256": xml_file["sha256"],
            "scan_path": pdf_file["path"], "scan_sha256": pdf_file["sha256"],
            "source_ocr_objects": len(objects), "body_ocr_objects": len(body),
            "nonempty_body_objects": sum(p["has_word_text"] for p in pages if p["object_index"] in body),
            "empty_body_object_indices": [p["object_index"] for p in pages if p["object_index"] in body and not p["has_word_text"]],
            "separate_source_views": len(source_rows),
            "captured_word_elements": sum(p["word_count"] for p in pages),
            "reader_word_elements": sum(r["source_word_count"] for r in source_rows),
            "classification_counts": dict(Counter(p["classification"] for p in pages)),
            "pages": pages,
        })
    (ROOT / VIEWS).write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows), encoding="utf-8")
    report = {
        "schema_version": 1, "manifest_path": MANIFEST,
        "manifest_sha256": sha256((ROOT / MANIFEST).read_bytes()),
        "audit_scope": "Every DjVu OBJECT and WORD is inventoried. The exact original files remain the authority. OCR page presence is not verse completeness or Sanskrit accuracy.",
        "source_witnesses": len(sources), "separate_source_views": len(rows),
        "structured_passages_added": 0, "reading_records_added": 0,
        "reference_only_sources": [w["source_id"] for w in manifest["witnesses"] if not w["reader_enabled"]],
        "sources": sources,
    }
    (ROOT / AUDIT).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in {"sources", "audit_scope"}}))


if __name__ == "__main__":
    main()
