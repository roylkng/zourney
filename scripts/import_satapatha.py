#!/usr/bin/env python3
"""Preserve the thirteen available TextGrid Śatapatha book components.

Source units follow actual label occurrences, including malformed ones. They are
not a certified count of canonical paragraphs. Every parsed body character is
partitioned, and unlabelled headings remain separate from displayed primary text.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}
LABEL = re.compile(r"(\d+)\.(\d+)\.(\d+)\.(?:\[(\d+)\]|(\d+))")
HEADING = re.compile(r"\d+\.\d+\.\d+\.?")
NUMERIC = re.compile(r"[0-9.\[\]]+")


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def body_slots(body):
    indices = {node: index for index, node in enumerate(body.iter())}
    slots, cursor = [], 0

    def append(node, value, field):
        nonlocal cursor
        if value:
            slots.append({"element_index": indices[node], "tag": node.tag.rsplit("}", 1)[-1],
                          "field": field, "start": cursor, "end": cursor + len(value), "text": value})
            cursor += len(value)

    def walk(node):
        append(node, node.text, "text")
        for child in node:
            walk(child)
            append(child, child.tail, "tail")

    walk(body)
    return slots


def import_book(witness, root=ROOT):
    raw = (root / witness["path"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != witness["sha256"]:
        raise ValueError("Changed Śatapatha source bytes")
    body = ET.fromstring(raw).find(".//t:body", NS)
    if {node.tag.rsplit("}", 1)[-1] for node in body.iter()} != {"body", "div", "head", "ab"}:
        raise ValueError("New inline markup requires explicit source handling")
    slots = body_slots(body)
    source = "".join(slot["text"] for slot in slots)
    if len(source) != witness["body_characters"]:
        raise ValueError("Changed parsed source extent")
    candidates, content, anomalies = [], [], []
    for slot in slots:
        value = slot["text"].strip()
        if not value:
            continue
        if slot["field"] != "text" or slot["tag"] not in {"head", "ab"}:
            raise ValueError("Text outside classified source blocks")
        if NUMERIC.fullmatch(value):
            candidates.append(slot)
        else:
            content.append(slot)
            if value[0].isdigit():
                anomalies.append(slot)
    markers, headings = [], []
    for position, candidate in enumerate(candidates):
        boundary = candidates[position + 1]["start"] if position + 1 < len(candidates) else len(source)
        # A section heading can introduce actual Sanskrit without paragraph
        # labels. Preserve that address boundary as a separate source unit.
        if any(candidate["end"] <= slot["start"] < boundary for slot in content):
            markers.append(candidate)
        else:
            headings.append(candidate)
    if not markers:
        raise ValueError("No source labels")
    counts = Counter(slot["text"].strip() for slot in markers)
    seen = Counter()
    rows, partition, malformed = [], [], []
    first = markers[0]["start"]
    if first:
        partition.append({"start": 0, "end": first, "kind": "preamble_and_spacing", "sha256": digest(source[:first])})
    for sequence, marker in enumerate(markers, 1):
        start = marker["start"]
        end = markers[sequence]["start"] if sequence < len(markers) else len(source)
        label = marker["text"].strip()
        match = LABEL.fullmatch(label)
        section = HEADING.fullmatch(label)
        seen[label] += 1
        identifier = f"satapatha.textgrid.book{witness['book']:02}.unit{sequence:04}"
        selected = [slot for slot in content if start <= slot["start"] < end]
        related = [slot for slot in headings if start <= slot["start"] < end]
        if not selected:
            raise ValueError(f"Source label without wording: {label}")
        warnings = ["Edition-specific source unit, not an independently verified canonical paragraph.",
                    "Upstream numbering was added mechanically and word boundaries can be unspaced. No wording is silently corrected.",
                    "This TextGrid/GRETIL series has books 1–11 and 13–14. Book 12 is absent. The printed source edition is unspecified."]
        if not match and not section:
            malformed.append({"unit_id": identifier, "source_label": label})
            warnings.append("Malformed source label retained exactly. No canonical paragraph address is inferred.")
        if counts[label] > 1:
            warnings.append("Repeated source label retained as a separate occurrence.")
        local_anomalies = [slot for slot in anomalies if start <= slot["start"] < end]
        if local_anomalies:
            warnings.append("A numeric prefix is fused to Sanskrit in this source unit. It remains unchanged and its paragraph boundary is unresolved.")
        if witness["book"] == 14:
            warnings.append("Book 14 contains the Mādhyaṃdina Bṛhadāraṇyaka context. No equivalence with the separately acquired Kāṇva witness is inferred by number.")
        address = ([int(match[i]) for i in (1, 2, 3)] + [int(match[4] or match[5])] if match
                   else [int(part) for part in label.rstrip(".").split(".")] if section else None)
        if section:
            warnings.append("This source gives a section address followed by Sanskrit without finer paragraph labels. Its wording is not attached to the preceding paragraph.")
        row = {"id": identifier, "work_id": witness["work_id"], "source_id": witness["source_id"],
               "source_ref": label, "source_occurrence": seen[label], "source_occurrence_count": counts[label],
               "reference": f"Śatapatha Brāhmaṇa, Mādhyaṃdina · TextGrid · {label}",
               "source_path": witness["path"], "source_url": witness["url"], "source_sha256": witness["sha256"],
               "source_version": "textgrid:" + witness["textgrid_id"], "source_sequence": sequence,
               "source_span": {"start": start, "end": end}, "source_text": source[start:end],
               "source_primary_spans": [{"start": s["start"], "end": s["end"]} for s in selected],
               "text": " ".join(" ".join(s["text"] for s in selected).split()), "script": "IAST",
               "location": {"book": witness["book"], "source_unit": sequence},
               "group": f"satapatha.textgrid.book{witness['book']:02}",
               "navigation": {"book": str(witness["book"]), "section": "source",
                              "book_label": f"Kāṇḍa {witness['book']}",
                              "group_label": f"Kāṇḍa {witness['book']} · TextGrid source units"},
               "parsed_source_address": address, "canonical_address_verified": False,
               "source_address_granularity": "source_paragraph" if match else "source_section" if section else "unresolved",
               "unit_kind": "edition_specific_labelled_source_unit",
               "label_status": "regular_source_label" if match or section else "malformed_source_label_unresolved",
               "source_warnings": warnings,
               "related_source_material": [{"classification": "source_section_heading", "text": s["text"],
                                            "start": s["start"], "end": s["end"]} for s in related],
               "license": witness["license"], "license_url": witness["license_url"],
               "reading_status": "unstarted", "independently_reviewed": False}
        rows.append(row)
        partition.append({"start": start, "end": end, "kind": "source_unit", "record_id": identifier,
                          "sha256": digest(source[start:end])})
    audit = {"source_id": witness["source_id"], "book": witness["book"], "source_sha256": witness["sha256"],
             "body_characters": len(source), "body_sha256": digest(source), "source_units": len(rows),
             "distinct_source_labels": len(counts), "malformed_labels": malformed,
             "inline_numeric_anomalies": [{"start": s["start"], "end": s["end"], "text": s["text"]} for s in anomalies],
             "source_section_headings": len(headings), "partition": partition,
             "first_source_label": rows[0]["source_ref"], "last_source_label": rows[-1]["source_ref"],
             "reading_records_added": 0, "independent_reviews_added": 0}
    return rows, audit


def main():
    manifest = json.loads((ROOT / "data/satapatha-witnesses.json").read_text())
    rows, audits = [], []
    for witness in manifest["witnesses"]:
        units, audit = import_book(witness)
        rows.extend(units)
        audits.append(audit)
    (ROOT / manifest["output_path"]).write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows))
    report = {"schema_version": 1, "witnesses": audits, "source_books": manifest["source_books"],
              "missing_books": manifest["missing_books"], "source_units": len(rows),
              "canonical_paragraph_count_certified": False, "reading_records_added": 0}
    (ROOT / "data/satapatha-import-audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"satapatha_source_units": len(rows), "books": report["source_books"], "missing_books": report["missing_books"]}))


if __name__ == "__main__":
    main()
