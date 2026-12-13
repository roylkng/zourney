#!/usr/bin/env python3
"""Verify Wilson's source locators without equating acquisition with study."""
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def validate_wilson_supplements(root=ROOT):
    root = Path(root)
    ledger = json.loads((root / "data/wilson-rigveda-supplements.json").read_text())
    entries = ledger["entries"]
    required = {f"rv.01.126.{v:02d}" for v in (6, 7)} | {
        f"rv.01.179.{v:02d}" for v in range(1, 7)
    }
    assert {e["sanskrit_passage_id"] for e in entries} == required
    assert len(entries) == len(required)
    source_path = entries[0]["source_path"]
    raw = (root / source_path).read_bytes()
    source_sha = hashlib.sha256(raw).hexdigest()
    objects = ET.fromstring(raw).findall(".//OBJECT")
    texts = []
    leaves = []
    for obj in objects:
        lines = [["".join(w.itertext()) for w in line.findall("WORD")]
                 for line in obj.findall(".//LINE")]
        assert [word for line in lines for word in line] == [
            "".join(w.itertext()) for w in obj.findall(".//WORD")
        ], "OCR words outside line projection"
        texts.append("\n".join(" ".join(line) for line in lines))
        leaves.append(int(re.search(r"_(\d+)\.djvu$", obj.get("usemap"))[1]))
    assert len(texts) == 384
    assert all(texts[n].strip() for n in range(34, 370))
    assert "(CXXII.)" in texts[34]
    assert "END  OF  THE  SECOND  ASHTAKA." in texts[369]
    assert "INDEX" in texts[370]
    assert "1854." in texts[4] and "H.  H.  WILSON" in texts[4]

    scan_path = root / Path(source_path).parent / "rigvedasanhitc02wils_scandata.xml"
    scans = {int(p.get("leafNum")): p for p in ET.parse(scan_path).findall(".//pageData/page")}
    excluded = sorted(set(scans) - set(leaves))
    assert excluded == [0, 42, 43, 52, 53, 389, 390, 391, 392, 393]
    for n in excluded:
        assert scans[n].findtext("pageType") in ("Delete", "Color Card", "White Card")
        assert scans[n].findtext("addToAccessFormats") == "false"
    assert {n for n, p in scans.items() if p.findtext("addToAccessFormats") == "true"} == set(leaves)
    verified_page_labels = 0
    for n in range(34, 370):
        label = scans[leaves[n]].findtext("pageNumber")
        if label is None:
            assert n == 34, "Unexpected missing body-page label"
        else:
            assert int(label) == n - 33, "Body pagination mismatch"
            verified_page_labels += 1
    assert verified_page_labels == 335
    inventory = ledger["source_inventory"]
    assert inventory["ocr_objects"] == len(objects)
    assert inventory["translation_objects"] == len(texts[34:370])
    assert inventory["ancillary_objects"] == len(texts[:34] + texts[370:])
    assert inventory["empty_translation_objects"] == sum(not t.strip() for t in texts[34:370])
    assert inventory["scan_metadata_leaves"] == len(scans)
    assert inventory["excluded_scan_leaves"] == excluded
    assert inventory["excluded_interior_scan_leaves"] == [n for n in excluded if min(leaves) < n < max(leaves)]
    canon = {json.loads(line)["id"] for line in
             (root / "corpus/normalized/rigveda.jsonl").read_text().splitlines()}
    for entry in entries:
        assert entry["sanskrit_passage_id"] in canon
        assert entry["source_id"] == ledger["source_id"]
        assert entry["source_path"] == source_path and entry["source_sha256"] == source_sha
        n = entry["object_index"]
        assert entry["source_leaf"] == leaves[n]
        assert entry["printed_page"] == n - 33
        assert entry["reader_translation_id"] == f"translation.{ledger['source_id']}.page{n:04d}"
        span = entry["ocr_span"]
        assert 0 <= span["start"] < span["end"] <= len(texts[n])
        actual = texts[n][span["start"]:span["end"]]
        assert span["text"] == actual
        assert span["sha256"] == hashlib.sha256(actual.encode()).hexdigest()
        assert hashlib.sha256((root / entry["scan_image_path"]).read_bytes()).hexdigest() == entry["scan_image_sha256"]
        for flag in ("independently_reviewed", "counts_as_read", "counts_as_new_source_passage",
                     "counts_as_additional_translation_record"):
            assert entry[flag] is False, "A supplement inflated acquisition or study"
        assert entry["quality_status"] == "selected_scan_compared_assistant_transcription"
        assert entry["scan_transcription"].strip() and entry["transcription_policy"]
    for evidence in ledger["selected_hymn_identity_evidence"]:
        assert evidence["heading"] in texts[evidence["heading_object"]]
    return {"source_id": ledger["source_id"], "source_objects": len(objects),
            "nonempty_translation_pages": 336, "metadata_pagination_labels_checked": verified_page_labels,
            "scan_evidence_linked_verse_transcriptions": len(entries),
            "source_or_study_counts_added_by_supplement_ledger": 0}


if __name__ == "__main__":
    print(json.dumps(validate_wilson_supplements(), ensure_ascii=False, indent=2))
