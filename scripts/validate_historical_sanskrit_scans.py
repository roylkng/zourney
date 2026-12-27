#!/usr/bin/env python3
"""Independently check historical Sanskrit scan capture and OCR accounting."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def validate_historical_sanskrit_scans(root=ROOT):
    root = Path(root)
    manifest_path = root / "data/historical-sanskrit-scan-witnesses.json"
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    audit = json.loads((root / "data/historical-sanskrit-scan-audit.json").read_text())
    rows = [json.loads(line) for line in (root / "corpus/source-views/historical-sanskrit-scans.jsonl").read_text().splitlines() if line.strip()]
    by_id = {row["id"]: row for row in rows}

    def require(condition, message):
        if not condition:
            raise ValueError(message)

    require(len(by_id) == len(rows), "Duplicate historical scan view IDs")
    require(audit["manifest_sha256"] == hashlib.sha256(manifest_bytes).hexdigest(), "Historical scan manifest changed without regeneration")
    require(audit["structured_passages_added"] == audit["reading_records_added"] == 0, "Scan import must not create reading or passage counts")
    expected_ids, verified_files, object_total = [], 0, 0
    source_audits = {source["source_id"]: source for source in audit["sources"]}
    require(set(source_audits) == {w["source_id"] for w in manifest["witnesses"]}, "Audit source inventory differs")
    for witness in manifest["witnesses"]:
        for item in witness["local_files"]:
            content = (root / item["path"]).read_bytes()
            require(len(content) == item["bytes"] and hashlib.sha256(content).hexdigest() == item["sha256"], f"Historical source bytes changed: {item['path']}")
            for name in ("md5", "sha1"):
                if item.get("upstream_" + name):
                    require(hashlib.new(name, content).hexdigest() == item["upstream_" + name], f"Archive digest mismatch: {item['path']}")
            verified_files += 1
        xml_item = next(item for item in witness["local_files"] if item["role"] == "exact_djvu_ocr_xml")
        pdf_item = next(item for item in witness["local_files"] if item["role"] == "exact_scan_pdf")
        report = source_audits[witness["source_id"]]
        body = {number for first, last in witness["body_object_ranges_inclusive"] for number in range(first, last + 1)}
        pages, source_ids = [], []
        # iterparse is independent of the importer's in-memory object traversal.
        for event, obj in ET.iterparse(root / xml_item["path"], events=("end",)):
            if obj.tag != "OBJECT":
                continue
            index = len(pages)
            all_words = ["".join(element.itertext()) for element in obj.iter("WORD")]
            projected_lines, accounted = [], []
            for line in obj.iter("LINE"):
                line_words = ["".join(element.itertext()) for element in line.iter("WORD")]
                accounted.extend(line_words)
                projected_lines.append(" ".join(line_words))
            require(accounted == all_words, f"Unaccounted WORDs in {witness['source_id']} object {index}")
            text = "\n".join(projected_lines)
            nonempty = any(word.strip() for word in all_words)
            selected = index in body
            expected_class = "selected_primary_scan_body" if selected else "reference_only_edition" if not witness["reader_enabled"] else "ancillary_outside_selected_body"
            identifier = f"sourceview.{witness['view_id_stem']}.scan.{index:04}" if selected and witness["reader_enabled"] and nonempty else None
            page = {
                "object_index": index, "classification": expected_class,
                "line_count": len(projected_lines), "word_count": len(all_words),
                "projection_chars": len(text), "projection_sha256": hashlib.sha256(text.encode()).hexdigest(),
                "has_word_text": bool(nonempty), "view_id": identifier,
            }
            pages.append(page)
            if identifier:
                require(identifier in by_id, f"Missing source OCR page {identifier}")
                row = by_id[identifier]
                require(row["source_text"] == row["text"] == text, f"Modified OCR page {identifier}")
                require(row["source_projection_sha256"] == page["projection_sha256"], f"Projection hash changed: {identifier}")
                require(row["source_span"] == {"start": 0, "end": len(text), "coordinate_system": "decoded_djvu_object_word_projection"}, f"Projection span changed: {identifier}")
                require(row["source_word_count"] == len(all_words), f"WORD count changed: {identifier}")
                for key, expected in {"source_id": witness["source_id"], "work_id": witness["work_id"], "source_path": xml_item["path"], "source_sha256": xml_item["sha256"], "source_scan_path": pdf_item["path"], "source_scan_sha256": pdf_item["sha256"], "source_object_index": index, "source_scan_page_index": index, "source_order": index + 1, "view_type": "scope_unresolved", "unit_kind": "whole_source_view_not_canonical_passage", "source_edition_status": witness["edition_status"], "license": witness["license"]}.items():
                    require(row.get(key) == expected, f"{identifier}: {key} differs")
                require(row["script"] == witness.get("script", "Devanagari"), f"Wrong scan script: {identifier}")
                require(all(row.get(key) is False for key in ("counts_as_structured_passage", "counts_as_read", "independently_reviewed")), f"Source OCR page promoted to study: {identifier}")
                require(all(warning in row["source_warnings"] for warning in witness["reader_warnings"]), f"Missing OCR warning: {identifier}")
                for issue in witness["known_anomalies"]:
                    if index in issue.get("objects", []):
                        require(issue["description"] in row["source_warnings"], f"Missing source anomaly warning: {identifier}")
                expected_ids.append(identifier)
                source_ids.append(identifier)
            obj.clear()
        require(len(pages) == witness["expected_ocr_objects"] == report["source_ocr_objects"], "Historical scan object count differs")
        require(pages == report["pages"], f"Source audit differs: {witness['source_id']}")
        require(report["body_ocr_objects"] == len(body), "Selected body object count differs")
        require(report["separate_source_views"] == len(source_ids), "Source view count differs")
        require(report["captured_word_elements"] == sum(p["word_count"] for p in pages), "Captured WORD count differs")
        require(report["reader_word_elements"] == sum(p["word_count"] for p in pages if p["view_id"]), "Reader WORD count differs")
        require(report["classification_counts"] == dict(Counter(p["classification"] for p in pages)), "Partition count differs")
        require(report["empty_body_object_indices"] == [p["object_index"] for p in pages if p["object_index"] in body and not p["has_word_text"]], "Empty OCR objects differ")
        if not witness["reader_enabled"]:
            require(not source_ids and not body and witness["counts_as_acquired_primary"] is False, "Abbreviated reference promoted to whole primary witness")
        object_total += len(pages)
    require([r["id"] for r in rows] == expected_ids, "Source view inventory or order differs")
    require(audit["separate_source_views"] == len(rows), "Audit total source views differs")
    return {"source_witnesses": len(manifest["witnesses"]), "exact_source_files": verified_files, "accounted_ocr_objects": object_total, "source_views": len(rows), "structured_passages_added": 0, "reading_records_added": 0}


if __name__ == "__main__":
    print(json.dumps(validate_historical_sanskrit_scans(), ensure_ascii=False))
