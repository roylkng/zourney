#!/usr/bin/env python3
"""Verify independently audited Vedic prose extents and source-page labels.

The general English validator reconstructs each complete OCR page. This gate
checks the separate evidence for edition boundaries, scanner-leaf identity,
metadata-only page labels and known omissions.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def validate_english_prose(root=ROOT):
    root = Path(root)
    read = lambda name: json.loads((root / name).read_text(encoding="utf-8"))
    audit = read("data/english-prose-extent-audit.json")
    sources = {s["id"]: s for s in read("data/source-register.json")["sources"]}
    manifest = {s["source_id"]: s for s in read("data/english-witnesses.json")["ocr_witnesses"]}

    def require(condition, message):
        if not condition:
            raise AssertionError(message)

    total, labels_checked = 0, 0
    for witness in audit["witnesses"]:
        sid = witness["source_id"]
        declared = manifest[sid]
        registered = {f["path"]: f for f in sources[sid]["local_files"]}
        for path_key, hash_key in (("xml_path", "xml_sha256"), ("page_metadata_path", "page_metadata_sha256")):
            path, sha = witness[path_key], witness[hash_key]
            require(path in registered and registered[path]["sha256"] == sha,
                    f"Unregistered prose extent evidence: {sid}:{path}")
            require(hashlib.sha256((root / path).read_bytes()).hexdigest() == sha,
                    f"Changed prose extent evidence: {sid}:{path}")
        objects = ET.parse(root / witness["xml_path"]).findall(".//OBJECT")
        require(len(objects) == witness["expected_pages"] == declared["expected_pages"],
                f"Prose source page count changed: {sid}")
        metadata = read(witness["page_metadata_path"])
        page_labels = {int(p["leafNum"]): str(p.get("pageNumber", "")).strip() for p in metadata["pages"]}
        assigned = Counter()
        body_count = 0
        overrides = {}
        groups = declared["page_groups"]
        require(len(groups) == len(witness["body_ranges"]), f"Prose body groups changed: {sid}")
        for group, span in zip(groups, witness["body_ranges"]):
            for key in ("work_id", "start_page", "end_page_exclusive"):
                require(group[key] == span[key], f"Prose body extent changed: {sid}:{key}")
            positions = range(span["start_page"], span["end_page_exclusive"])
            require(len(positions) == span["page_count"], f"Prose body count changed: {sid}")
            require("first_printed_page" not in group, f"Prose labels changed to unqualified inference: {sid}")
            missing, labelled = [], 0
            for n in positions:
                assigned[n] += 1
                leaf = int(re.search(r"_(\d+)\.djvu$", objects[n].get("usemap", ""))[1])
                label = page_labels.get(leaf, "")
                if label.isdecimal():
                    expected = span["printed_range"][0] + n - span["start_page"]
                    require(int(label) == expected, f"Prose printed-page sequence differs: {sid}:{n}")
                    overrides[str(n)] = int(label)
                    labelled += 1
                else:
                    missing.append(n)
            require(missing == span["objects_without_numeric_labels"] and labelled == span["numeric_metadata_labels_checked"],
                    f"Prose page-label uncertainty changed: {sid}")
            body_count += len(positions)
            labels_checked += labelled
        require(overrides == declared["printed_page_overrides"], f"Prose page-label assignments differ: {sid}")
        require(witness["ancillary_ranges"] == declared["ancillary_ranges"], f"Prose ancillary extents changed: {sid}")
        for part in witness["ancillary_ranges"]:
            for n in range(part["start_page"], part["end_page_exclusive"]):
                assigned[n] += 1
        require(dict(assigned) == {n: 1 for n in range(len(objects))}, f"Prose pages overlap or disappear: {sid}")
        require(body_count == witness["translation_page_count"] == sources[sid]["coverage"]["translation_ocr_pages"],
                f"Prose translation page count changed: {sid}")
        require(not witness["full_page_proofreading_complete"] and not witness["canonical_verse_alignment_established"]
                and witness["human_reading_or_expert_review_count_added"] == 0, f"Prose import claims review: {sid}")
        for path in witness["scan_evidence_files"]:
            require(path in registered, f"Prose scan evidence unregistered: {path}")
        total += body_count

    require(len(audit["witnesses"]) == audit["source_count"] == 7, "English prose volume inventory changed without extent review")
    require(total == audit["translation_page_count"], "English prose combined page count differs")
    final = sources["ia-eggeling-satapatha-1900-v5"]["coverage"]
    require("shatapatha-brahmana-madhyandina" in final["partial_work_ids"]
            and final["work_coverage"]["shatapatha-brahmana-madhyandina"]["known_gaps"],
            "Eggeling's exclusion of XIV.4–9 has been concealed")
    return {"source_volumes": len(audit["witnesses"]), "english_prose_ocr_pages": total,
            "numeric_metadata_page_labels_checked": labels_checked,
            "source_pages_fully_partitioned": True, "study_or_expert_review_added": 0}


if __name__ == "__main__":
    print(json.dumps(validate_english_prose(), ensure_ascii=False, indent=2))
