#!/usr/bin/env python3
"""Preserve every labelled occurrence in four Vedic prose witnesses.

The units are edition-specific sentences or divisions, not a uniform verse count.
Repeated source addresses keep separate occurrence IDs. Unlabelled wording and
source headings remain in an audited inventory and, where possible, beside the
adjacent primary passage. No wording is silently emended.
"""
from __future__ import annotations

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def extract(witness, root=ROOT):
    raw = (root / witness["path"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == witness["sha256"]
    body = ET.fromstring(raw).find(".//t:body", NS)
    elements = list(body.iter())
    parent = {child: node for node in elements for child in node}
    block_tags = {"p", "l", "head", "trailer"}
    selected = []
    for i, element in enumerate(elements):
        if element.tag.rsplit("}", 1)[-1] not in block_tags:
            continue
        ancestor = parent.get(element)
        nested = False
        while ancestor is not None:
            if ancestor.tag.rsplit("}", 1)[-1] in block_tags:
                nested = True
            ancestor = parent.get(ancestor)
        if not nested:
            selected.append((i, element))
    pattern = re.compile(witness["normalization"]["pattern"])
    mode = witness["normalization"]["mode"]
    pieces, outside = [], []
    for index, element in selected:
        assert all(child.tag.rsplit("}", 1)[-1] in {"lg", "l"}
                   for child in element.iter() if child is not element), "Unclassified inline markup needs an explicit parser"
        value = "".join(element.itertext())
        if mode == "xml_id":
            label = element.get(XML_ID, "")
            match = pattern.fullmatch(label)
            if match:
                pieces.append({"block": index, "label": label, "groups": match.groups(),
                               "start": 0, "end": len(value), "marker_end": 0,
                               "source_text": value, "text": value})
            elif value.strip():
                outside.append({"body_element_index": index, "start": 0, "end": len(value),
                                "source_text": value, "kind": "source_heading_or_unnumbered_material"})
        else:
            matches = list(pattern.finditer(value))
            if not matches:
                if value.strip():
                    outside.append({"body_element_index": index, "start": 0, "end": len(value),
                                    "source_text": value, "kind": "source_heading_or_colophon"})
                continue
            if value[:matches[0].start()].strip():
                outside.append({"body_element_index": index, "start": 0,
                                "end": matches[0].start(), "source_text": value[:matches[0].start()],
                                "kind": "material_before_first_label"})
            for position, match in enumerate(matches):
                end = matches[position + 1].start() if position + 1 < len(matches) else len(value)
                pieces.append({"block": index, "label": match.group(), "groups": match.groups(),
                               "start": match.start(), "end": end, "marker_end": match.end(),
                               "source_text": value[match.start():end], "text": value[match.end():end]})
    counts = Counter(piece["label"] for piece in pieces)
    occurrences = Counter()
    rows = []
    for piece in pieces:
        label = piece["label"]
        occurrences[label] += 1
        groups = piece["groups"]
        numeric = [int(group) for group in groups if group.isdigit()]
        suffix = "".join(group for group in groups if group and not group.isdigit())
        address = ".".join(f"{n:02}" for n in numeric) + suffix
        occurrence = occurrences[label]
        identifier = witness["normalization"]["id_prefix"] + "." + address
        if counts[label] > 1:
            identifier += f".occ{occurrence:02}"
        warnings = []
        if counts[label] > 1:
            warnings.append(f"This source label occurs {counts[label]} times. This is occurrence {occurrence}. The source repetition is retained, not resolved editorially.")
        if witness["work_id"] == "kausitaki-brahmana":
            warnings.append("The source header says this transcription is not proofread. Dots and joined preverbs follow that transcription and are not a project word segmentation.")
            if "(" in piece["text"]:
                warnings.append("Parenthetical subject labels in this source are retained as editorial features. They must not be silently counted as original scripture words.")
        if witness["work_id"] == "sankhayana-aranyaka" and numeric[0] in (3, 4, 5, 6):
            warnings.append("The source cross-references this section to the Kauṣītaki Upaniṣad. This is an embedded parallel witness, not an additional independent work.")
        if "[" in piece["text"]:
            warnings.append("Bracketed source references or editorial readings are retained. These annotations must remain distinct from the primary wording during close study.")
        fragment = {"body_element_index": piece["block"], "text_start": piece["start"],
                    "text_end": piece["end"], "marker_end": piece["marker_end"],
                    "text": piece["source_text"]}
        rows.append({"id": identifier, "work_id": witness["work_id"],
                     "source_id": witness["source_id"], "source_ref": label,
                     "source_occurrence": occurrence, "source_occurrence_count": counts[label],
                     "source_path": witness["path"], "source_url": witness["url"],
                     "source_sha256": witness["sha256"], "source_text": piece["source_text"],
                     "text": " ".join(piece["text"].split()), "script": "IAST",
                     "reference": witness["normalization"]["title"] + " " + address
                         + (f" [source occurrence {occurrence}]" if counts[label] > 1 else ""),
                     "location": {"chapter": numeric[0], "section": numeric[1], "passage": numeric[-1]},
                     "unit_kind": "edition_specific_source_division", "source_fragments": [fragment],
                     "source_warnings": warnings, "related_source_material": [],
                     "license": witness["license"], "license_url": witness["license_url"],
                     "reading_status": "unstarted"})
    for item in outside:
        before = [row for row in rows if row["source_fragments"][0]["body_element_index"] < item["body_element_index"]]
        target = before[-1] if before else rows[0]
        target["related_source_material"].append({"classification": item["kind"],
            "text": item["source_text"], "body_element_index": item["body_element_index"],
            "text_start": item["start"], "text_end": item["end"],
            "note": "Unnumbered source material retained beside the adjacent labelled occurrence. This attachment is for navigation and does not decide its textual status."})
    report = {"source_id": witness["source_id"], "work_id": witness["work_id"],
              "source_sha256": witness["sha256"], "source_divisions": len(rows),
              "label_occurrences": len(pieces), "distinct_labels": len(counts),
              "repeated_labels": {label: n for label, n in counts.items() if n > 1},
              "repeated_label_extra_occurrences": sum(n - 1 for n in counts.values()),
              "source_blocks": len(selected), "outside_labelled_divisions": outside,
              "chapters": sorted({row["location"]["chapter"] for row in rows}),
              "coverage_note": "Every labelled source occurrence is preserved. Source divisions are not a uniform verse unit and source-label continuity is not independent proof of textual completeness."}
    return rows, report


def main():
    manifest = json.loads((ROOT / "data/vedic-prose-witnesses.json").read_text(encoding="utf-8"))
    audit = []
    for witness in manifest["witnesses"]:
        rows, report = extract(witness)
        output = ROOT / witness["normalization"]["output_path"]
        output.write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows), encoding="utf-8")
        audit.append(report)
        print(f"{witness['work_id']}: {len(rows)} source divisions")
    write_json(ROOT / "data/vedic-prose-import-audit.json", {"schema_version": 1, "witnesses": audit})


if __name__ == "__main__":
    main()
