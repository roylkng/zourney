#!/usr/bin/env python3
"""Build explicitly attributed English source views, never project reading claims.

Historical OCR is indexed by source page. Its WORD strings are retained in order,
with one space between words and one newline between source LINE elements.
Headers, footnotes, spelling defects and non-English passages remain visible.
Exact XML, full-text dumps and acquisition metadata remain in corpus/vendor.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "data/english-witnesses.json"
TRANSFORM = "djvu-word-line-projection-v1"


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def page_text(page):
    return "\n".join(" ".join("".join(word.itertext()) for word in line.findall("WORD"))
                     for line in page.findall(".//LINE"))


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def import_ocr(witness, root=ROOT):
    source = root / witness["xml_path"]
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != witness["xml_sha256"]:
        raise ValueError("Changed OCR source: " + witness["xml_path"])
    pages = ET.fromstring(raw).findall(".//OBJECT")
    if len(pages) != witness["expected_pages"]:
        raise ValueError("Changed OCR page count: " + witness["source_id"])
    texts = [page_text(page) for page in pages]
    assignments = {}
    for group in witness["page_groups"]:
        start, end = group["start_page"], group["end_page_exclusive"]
        if not 0 <= start < end <= len(pages):
            raise ValueError("Invalid page group: " + group["work_id"])
        if group["opening_text"] not in texts[start][:1200]:
            raise ValueError("Opening source heading changed: " + group["work_id"])
        if group.get("closing_text") and group["closing_text"] not in texts[end - 1]:
            raise ValueError("Closing source text changed: " + group["work_id"])
        for number in range(start, end):
            if number in assignments:
                raise ValueError("Overlapping OCR work assignment")
            assignments[number] = group
    empty_body = {item["object_index"]: item for item in witness.get("empty_body_pages", [])}
    if len(empty_body) != len(witness.get("empty_body_pages", [])):
        raise ValueError("Duplicate empty-body page declaration")
    for number in empty_body:
        if number not in assignments or texts[number].strip():
            raise ValueError(f"Invalid empty-body page declaration {witness['source_id']}:{number}")
    rows, audit_pages = [], []
    for number, (page, text) in enumerate(zip(pages, texts)):
        group = assignments.get(number)
        leaf_match = re.search(r"_(\d+)\.djvu$", page.get("usemap", ""))
        leaf = int(leaf_match[1]) if leaf_match else None
        audit = {"object_index": number, "source_usemap": page.get("usemap"),
                 "source_leaf": leaf, "text_chars": len(text), "text_sha256": digest(text),
                 "word_nodes": len(page.findall(".//WORD"))}
        if number in empty_body:
            audit.update({"classification": "translation_body_ocr_empty", "work_id": group["work_id"],
                          "source_notes": empty_body[number].get("notes", []),
                          "counts_as_translation_content": False})
            audit_pages.append(audit)
            continue
        if not group:
            classification = "unassigned_ancillary_page"
            for boundary in witness.get("ancillary_ranges", []):
                if boundary["start_page"] <= number < boundary["end_page_exclusive"]:
                    classification = boundary["classification"]
                    break
            if classification == "unassigned_ancillary_page":
                raise ValueError(f"Unclassified source page {witness['source_id']}:{number}")
            audit["classification"] = classification
            audit_pages.append(audit)
            continue
        if not text.strip():
            raise ValueError(f"Undeclared empty translation body page {witness['source_id']}:{number}")
        identifier = f"translation.{witness['source_id']}.page{number:04d}"
        printed_page = None
        if "first_printed_page" in group:
            printed_page = group["first_printed_page"] + number - group["start_page"]
        overrides = witness.get("printed_page_overrides", {})
        if str(number) in overrides:
            printed_page = overrides[str(number)]
        locator = f"printed page {printed_page}" if printed_page is not None else f"source page {number + 1}"
        # Archive /page/nN uses the scan leaf, not a printed page number. Some
        # OCR derivatives omit leaves. Retain both source identity fields.
        page_url = f"https://archive.org/details/{witness['archive_id']}/page/n{leaf}/mode/1up" if leaf is not None else witness["source_url"]
        warnings = list(witness.get("source_warnings", [])) + list(group.get("source_warnings", []))
        row = {"id": identifier, "work_id": group["work_id"], "source_id": witness["source_id"],
               "language": "en", "reference": f"{group['title']} · {witness['translator_short']} · {locator}",
               "text": text, "translator": witness["translator"], "edition_title": witness["edition_title"],
               "publication_year": witness["publication_year"], "source_url": page_url,
               "source_path": witness["xml_path"], "source_sha256": witness["xml_sha256"],
               "source_revision_id": witness["xml_sha256"],
               "source_selector": {"format": "djvu_xml", "object_index": number, "usemap": page.get("usemap")},
               "source_leaf": leaf, "printed_page": printed_page,
               "printed_page_basis": group.get("printed_page_basis", "inferred_from_declared_edition_page_range") if printed_page is not None else None,
               "source_order": number,
               "source_projection": {"transformation": TRANSFORM, "sha256": digest(text),
                                      "word_nodes": audit["word_nodes"]},
               "text_type": "historical_translation_with_ancillary_material",
               "unit_kind": "translation_ocr_page", "quality_status": "uncorrected_ocr",
               "alignment_status": "work_level_only_no_verse_alignment",
               "counts_as_structured_passage": False, "counts_as_read": False,
               "independently_reviewed": False, "source_warnings": list(dict.fromkeys(warnings)),
               "source_notes": group.get("source_notes", [])}
        rows.append(row)
        audit.update({"classification": "translation_page", "translation_id": identifier, "work_id": group["work_id"]})
        audit_pages.append(audit)
    return rows, {"source_id": witness["source_id"], "source_path": witness["xml_path"],
                  "source_sha256": witness["xml_sha256"], "transformation": TRANSFORM,
                  "pages": audit_pages, "source_page_count": len(pages), "translation_page_count": len(rows),
                  "empty_body_page_count": len(empty_body),
                  "ancillary_page_count": len(pages) - len(rows) - len(empty_body),
                  "work_page_counts": dict(Counter(row["work_id"] for row in rows)),
                  "all_source_pages_accounted_for": True,
                  "all_physical_scan_leaves_or_words_verified": False}


def main():
    manifest_path = ROOT / MANIFEST
    if not manifest_path.exists():
        return
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    output = ROOT / "corpus/translations"
    output.mkdir(parents=True, exist_ok=True)
    audits, total = [], 0
    for witness in manifest.get("ocr_witnesses", []):
        rows, audit = import_ocr(witness)
        path = output / (witness["source_id"] + ".jsonl")
        path.write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows), encoding="utf-8")
        audits.append(audit)
        total += len(rows)
    write_json(ROOT / "data/english-ocr-import-audit.json", {
        "schema_version": 1, "source_count": len(audits), "translation_page_count": total,
        "structured_sanskrit_passages_added": 0, "project_readings_added": 0, "witnesses": audits,
        "note": "Page inventories and preserved OCR are source acquisition, not proofread translations, verse alignments or completed studies."})
    print(json.dumps({"english_ocr_sources": len(audits), "translation_pages": total}))


if __name__ == "__main__":
    main()
