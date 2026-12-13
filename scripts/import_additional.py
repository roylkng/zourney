#!/usr/bin/env python3
"""Import explicitly identified primary nodes from two acquired TEI witnesses.

The XML remains the authoritative source. Source text and numbering are kept
verbatim. Whitespace folding is the only change in the displayed text. Material
outside numbered nodes is inventoried separately and is not silently inserted
into a verse or called commentary merely because it lacks a number.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def main():
    manifest = json.loads((ROOT / "data/additional-witnesses.json").read_text())
    audits = []
    for witness in manifest["witnesses"]:
        spec = witness.get("normalization")
        if not spec:
            continue
        raw = (ROOT / witness["path"]).read_bytes()
        if hashlib.sha256(raw).hexdigest() != witness["sha256"]:
            raise ValueError(f"Acquired bytes changed: {witness['path']}")
        tree = ET.fromstring(raw)
        body = tree.find(".//t:body", NS)
        body_elements = list(body.iter())
        body_indices = {node: index for index, node in enumerate(body_elements)}
        parent = {child: node for node in body.iter() for child in node}
        def ancestors(node):
            while node in parent:
                node = parent[node]
                yield node
        identified = [node for node in body.iter()
                      if node.get(XML_ID, "").startswith(spec["xml_id_prefix"])]
        links = [node for node in identified if node.tag.rsplit("}", 1)[-1] == "link"]
        if any("".join(node.itertext()).strip() for node in links):
            raise ValueError("A structural link unexpectedly contains source wording")
        nodes = [node for node in identified if node not in links]
        labels = [node.get(XML_ID) for node in nodes]
        if len(nodes) != spec["expected_nodes"] or len(set(labels)) != len(labels):
            raise ValueError(f"Numbered node inventory differs: {witness['source_id']}")
        selected = set(nodes)
        if any(child in selected for node in nodes for child in node.iter() if child is not node):
            raise ValueError("Nested numbered nodes would duplicate source wording")
        # p/head/lg/trailer are source blocks. Choose the outermost eligible block to
        # prevent counting its child lines a second time.
        outside = []
        for node in body.iter():
            if node.tag.rsplit("}", 1)[-1] not in {"p", "head", "lg", "trailer"}:
                continue
            chain = list(ancestors(node))
            if node in selected or any(a in selected for a in chain):
                continue
            if any(a.tag.rsplit("}", 1)[-1] == "note" for a in [node, *chain]):
                continue
            if any(a.tag.rsplit("}", 1)[-1] in {"p", "lg"} for a in chain):
                continue
            if any(child in selected for child in node.iter()):
                continue
            source_text = "".join(node.itertext())
            if source_text.strip():
                outside.append({"body_element_index": body_indices[node],
                                "tag": node.tag.rsplit("}", 1)[-1],
                                "source_text": source_text})
        editorial_notes = {}
        for note in body.findall(".//t:note", NS):
            note_text = "".join(note.itertext())
            anchor = re.match(r"\s*(\[\*\d+\])", note_text)
            if anchor:
                key = anchor.group(1)
                if key in editorial_notes:
                    raise ValueError(f"Ambiguous duplicate editorial note label: {key}")
                editorial_notes[key] = {"source_body_element_index": body_indices[note],
                                        "source_note_label": key, "source_text": note_text}
        records = []
        for node in nodes:
            label = node.get(XML_ID)
            if any(a.tag.rsplit("}", 1)[-1] == "note" for a in ancestors(node)):
                raise ValueError(f"Primary ID occurs within commentary: {label}")
            if node.findall(".//t:note", NS):
                raise ValueError(f"Primary node contains unseparated notes: {label}")
            address = label.removeprefix(spec["xml_id_prefix"])
            if not re.fullmatch(r"\d+(?:\.\d+)+", address):
                raise ValueError(f"Unrecognized source address: {label}")
            parts = list(map(int, address.split(".")))
            if len(parts) != spec["address_parts"]:
                raise ValueError(f"Source address shape changed: {label}")
            location = {"chapter": parts[0], "section": parts[1] if len(parts) == 3 else parts[0],
                        "passage": parts[-1]}
            source_text = "".join(node.itertext())
            record = {
                "id": spec["id_prefix"] + "." + ".".join(f"{part:02}" for part in parts),
                "work_id": witness["work_id"], "source_id": witness["source_id"],
                "source_ref": label, "source_label": label, "source_ref_status": "explicit_xml_id",
                "reference": spec["display_name"] + " " + address,
                "source_path": witness["path"], "source_url": witness["url"],
                "source_sha256": witness["sha256"], "source_xml_id": label,
                "location": location, "text_type": "primary",
                "source_text": source_text, "text": " ".join(source_text.split()),
                "language": "sa", "script": "Latn", "license": witness["license"],
                "license_url": witness["license_url"],
                "source_notes": ["The displayed wording follows the named digital witness. Numbering and source wording are not an independently collated critical edition."]}
            segments = []
            joined_boundaries = []
            for line_number, line in enumerate(node.findall(".//t:l", NS), 1):
                line_segments = line.findall("./t:seg", NS)
                for segment in line_segments:
                    segments.append({"source_body_element_index": body_indices[segment],
                                     "line": line_number, "type": segment.get("type"),
                                     "label": segment.get("n"),
                                     "source_text": "".join(segment.itertext()),
                                     "source_tail": segment.tail or ""})
                for left, right in zip(line_segments, line_segments[1:]):
                    left_text, right_text = "".join(left.itertext()), "".join(right.itertext())
                    if not left.tail and left_text and right_text and left_text[-1].isalnum() and right_text[0].isalnum():
                        joined_boundaries.append({"line": line_number,
                                                  "left_label": left.get("n"),
                                                  "right_label": right.get("n"),
                                                  "source_spacing": "none"})
            if segments:
                record["source_segments"] = segments
            if joined_boundaries:
                record["source_segment_boundaries"] = joined_boundaries
                boundaries = ", ".join(str(b["left_label"]) + "/" + str(b["right_label"]) for b in joined_boundaries)
                record.setdefault("source_warnings", []).append(
                    "The XML has no separating whitespace at source pāda boundaries " + boundaries +
                    ". Display keeps the original character sequence. The original pāda divisions are recorded separately without inferring word boundaries.")
            anchors = list(dict.fromkeys(re.findall(r"\[\*\d+\]", source_text)))
            for anchor in anchors:
                evidence = editorial_notes.get(anchor)
                if evidence is None:
                    raise ValueError(f"Editorial anchor lacks an explicitly labelled note: {label} {anchor}")
                record.setdefault("related_source_material", []).append({
                    "classification": "source_editorial_note", "text": evidence["source_text"],
                    "note": f"Editorial note {anchor} in the acquired digital witness. This is source annotation, not primary Sanskrit wording or a project interpretation.",
                    "source_body_element_index": evidence["source_body_element_index"],
                    "source_note_label": anchor})
            if anchors:
                record["source_notes"].append(
                    "Square-bracketed anchors " + ", ".join(anchors) +
                    " are editorial footnote markers retained from the source. Their explicitly labelled notes are preserved separately below.")
            if any(segment["source_text"].strip() == "..." for segment in segments):
                record.setdefault("source_warnings", []).append(
                    "The source records a literal ellipsis (...) in a tagged segment. This is source notation, not Sanskrit wording. No replacement text is supplied. Numbered-node coverage does not certify textual completeness.")
            records.append(record)
        if witness["work_id"] == "svetasvatara-upanishad":
            opening = next((entry for entry in outside if "brahma-vādino vadanti" in entry["source_text"]), None)
            if opening is None:
                raise ValueError("Unnumbered opening introduction has disappeared")
            records[0].setdefault("source_warnings", []).append("The source puts hariḥ oṃ brahma-vādino vadanti before the numbered 1.1 stanza. It is preserved separately below, not silently omitted or treated as a metrical line.")
            records[0].setdefault("related_source_material", []).append({
                "classification": "unnumbered_opening_introduction", "text": opening["source_text"],
                "note": "Opening words immediately preceding this stanza in the acquired witness.",
                "source_body_element_index": opening["body_element_index"]})
            repeated = [entry for entry in outside if entry["source_text"].strip() == "tad brahmopaniṣat param"]
            if len(repeated) != 1:
                raise ValueError("The unnumbered repetition after Śvetāśvatara 1.16 is missing or ambiguous")
            ending = next(row for row in records if row["source_ref"] == "SvetUp_1.16")
            ending.setdefault("source_warnings", []).append(
                "The source repeats tad brahmopaniṣat param after the numbered 1.16 stanza. This additional source occurrence is preserved separately without treating it as another numbered verse.")
            ending.setdefault("related_source_material", []).append({
                "classification": "unnumbered_repeated_closing_phrase", "text": repeated[0]["source_text"],
                "note": "Unnumbered phrase following stanza 1.16. It repeats that stanza's final tagged pāda. Its source occurrence is retained without silently doubling the main passage.",
                "source_body_element_index": repeated[0]["body_element_index"]})
        output = ROOT / "corpus/normalized" / (witness["work_id"] + ".jsonl")
        output.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records))
        audits.append({"source_id": witness["source_id"], "source_sha256": witness["sha256"],
                       "numbered_records": len(records), "source_labels": labels,
                       "structural_links": [{"xml_id": node.get(XML_ID), "target": node.get("target")} for node in links],
                       "chapter_counts": dict(Counter(str(row["location"]["chapter"]) for row in records)),
                       "outside_numbered_nodes": outside,
                       "source_editorial_notes": list(editorial_notes.values()),
                       "preserved_segments": sum(len(row.get("source_segments", [])) for row in records),
                       "joined_segment_boundaries": [{"source_ref": row["source_ref"], "boundaries": row["source_segment_boundaries"]}
                                                     for row in records if row.get("source_segment_boundaries")],
                       "source_warnings": [{"source_ref": row["source_ref"], "warnings": row["source_warnings"]}
                                           for row in records if row.get("source_warnings")],
                       "note": "Numbered node coverage is verified for this file. Unnumbered invocations, headings, and colophons remain in this inventory and the original XML. This is not reading completion or independent textual collation."})
        print(f"{spec['display_name']}: {len(records)} numbered source nodes")
    (ROOT / "data/additional-normalization-audit.json").write_text(
        json.dumps({"schema_version": 1, "witnesses": audits}, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
