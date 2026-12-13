#!/usr/bin/env python3
"""Extract the two pinned GRETIL prose witnesses with explicit source spans.

Source files are never rewritten. Each displayed character comes from one or
more recorded ranges of a source block. Irregular labels and unresolved source
material remain explicit. These are source records, not completed readings.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from xml.parsers import expat

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}
LICENSE = "CC-BY-NC-SA-4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
SPECS = (
    {"work_id": "chandogya-upanishad", "source_id": "gretil-chandogya",
     "file": "sa_chAndogyopaniSad-comm.xml", "prefix": "ChUp", "id_prefix": "chandogya",
     "title": "Chāndogya", "explicit_count": 623, "record_count": 628,
     "sha256": "f0ca5abef022a3ae52f193c4379fb3fc70f33b3c888ce95ab63ad8bdce7856f9"},
    {"work_id": "brihadaranyaka-upanishad", "source_id": "gretil-brihadaranyaka-kanva",
     "file": "sa_bRhadAraNyakopaniSadkANva-recension-comm.xml", "prefix": "BrhUp",
     "id_prefix": "brihadaranyaka", "title": "Bṛhadāraṇyaka (Kāṇva)",
     "explicit_count": 442, "record_count": 442,
     "sha256": "ab3212651fc7206e0fbb1b28ee6dfd15cfc94524309cb0f0c4a7c90d99ea18b2"},
)
START = re.compile(r"^\s*(?:=+\s*)?START\s+(?:ChUp|BrhUp)\s+\d+,\d+\.\d+(?::\d+)?(?:-\d+)?\s*")


def local_name(tag):
    return tag.rsplit("}", 1)[-1]


def whitespace(text):
    return " ".join(text.split())


def xml_inventory(raw):
    """Map ElementTree elements to exact UTF-8 byte ranges and line numbers."""
    root = ET.fromstring(raw)
    parser = expat.ParserCreate(namespace_separator="}")
    stack, ordered = [], []

    def start(name, attrs):
        tag = local_name(name)
        siblings = stack[-1]["children"] if stack else Counter()
        siblings[tag] += 1
        path = (stack[-1]["xpath"] if stack else "") + f"/{tag}[{siblings[tag]}]"
        node = {"tag": tag, "xpath": path, "start": parser.CurrentByteIndex,
                "line_start": parser.CurrentLineNumber, "children": Counter()}
        ordered.append(node)
        stack.append(node)

    def end(name):
        node = stack.pop()
        index = parser.CurrentByteIndex
        if raw[index:index + 2] == b"</":
            index = raw.index(b">", index) + 1
        node["end"] = index
        node["line_end"] = parser.CurrentLineNumber

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.Parse(raw, True)
    elements = list(root.iter())
    if len(elements) != len(ordered):
        raise ValueError("XML parsers disagree on element inventory")
    info = {}
    for element, node in zip(elements, ordered):
        if local_name(element.tag) != node["tag"]:
            raise ValueError("XML parsers disagree on element order")
        info[element] = node
    return root, info


def make_fragment(block, start=0, end=None):
    text = block["text"]
    end = len(text) if end is None else end
    return {"block_id": block["id"], "xpath": block["xpath"],
            "block_index": block["index"], "source_line_start": block["line_start"],
            "source_line_end": block["line_end"], "source_byte_start": block["start"],
            "source_byte_end": block["end"], "source_block_text": text,
            "text_start": start, "text_end": end, "text": text[start:end]}


def display_fragment(block, start, end):
    return {"block_id": block["id"], "text_start": start,
            "text_end": end, "text": block["text"][start:end]}


def make_record(spec, numbers, label, status, fragments, display, notes=None, warnings=None):
    chapter, section, passage, *suffix = numbers
    normalized = f"{spec['prefix']}_{chapter},{section}.{passage}"
    ident = f"{spec['id_prefix']}.{chapter:02}.{section:02}.{passage:02}"
    reference = f"{spec['title']} {chapter}.{section}.{passage}"
    location = {"chapter": chapter, "section": section, "passage": passage}
    if suffix:
        normalized += f":{suffix[0]}"
        ident += f".{suffix[0]:02}"
        reference += f":{suffix[0]}"
        location["suffix"] = suffix[0]
    path = "corpus/vendor/gretil/" + spec["file"]
    return {"id": ident, "work_id": spec["work_id"], "source_id": spec["source_id"],
            "source_path": path, "source_url": "https://gretil.sub.uni-goettingen.de/gretil/corpustei/" + spec["file"],
            "source_sha256": spec["sha256"], "source_ref": normalized,
            "source_label": label, "source_ref_status": status,
            "reference": reference, "location": location, "text_type": "primary",
            "text": whitespace("\n".join(part["text"] for part in display)),
            "source_text": "\n".join(part["text"] for part in fragments),
            "source_fragments": fragments, "display_fragments": display,
            "source_notes": notes or [], "source_warnings": warnings or [],
            "related_source_material": [], "language": "sa", "script": "Latn",
            "license": LICENSE, "license_url": LICENSE_URL,
            "reading_status": "unstarted", "independent_review": False}


def extract_witness(root, spec):
    raw = (root / "corpus/vendor/gretil" / spec["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
        raise ValueError(f"Pinned source bytes changed: {spec['file']}")
    tree, positions = xml_inventory(raw)
    if not any(e.get("target") == LICENSE_URL for e in tree.findall(".//t:licence", NS)):
        raise ValueError("Expected source licence not found")
    body = tree.find(".//t:body", NS)
    if body is None:
        raise ValueError("Missing source body")
    pattern = re.compile(r"\b" + spec["prefix"] + r"_(\d+),(\d+)\.(\d+)(?::(\d+))?\b")
    blocks = []
    for element in body.iter():
        if local_name(element.tag) not in {"p", "l"}:
            continue
        n = len(blocks) + 1
        blocks.append({**positions[element], "element": element, "index": n,
                       "id": f"{spec['source_id']}:block:{n:05}",
                       "text": "".join(element.itertext())})
    selected = []
    for block in blocks:
        matches = list(pattern.finditer(block["text"]))
        if not matches:
            continue
        # Choose the smallest p/l element. Never count the same nested marker twice.
        if any(local_name(e.tag) in {"p", "l"} and pattern.search("".join(e.itertext()))
               for e in block["element"].iter() if e is not block["element"]):
            continue
        selected.append((block, matches))
    records, explicit_labels, preambles, multiple = [], [], [], []
    for block, matches in selected:
        cursor = 0
        if len(matches) > 1:
            multiple.append({"block_id": block["id"], "labels": [m.group() for m in matches]})
        for match in matches:
            label = match.group()
            explicit_labels.append(label)
            closing = re.match(r"\s*(?:\|\||//)(?:[/|]*)", block["text"][match.end():])
            if not closing:
                raise ValueError(f"No closing delimiter after {label}")
            end = match.end() + closing.end()
            if match is matches[-1] and not block["text"][end:].strip():
                end = len(block["text"])
            start = cursor
            preamble = START.match(block["text"][start:match.start()])
            notes = []
            if preamble:
                start += preamble.end()
                preambles.append(label)
                notes.append("Editorial START heading removed from display only. It remains in source_fragments.")
            parts = [make_fragment(block, cursor, end)]
            shown = [display_fragment(block, start, match.start())]
            numbers = tuple(int(n) for n in match.groups() if n is not None)
            record = make_record(spec, numbers, label, "explicit_label", parts, shown, notes)
            if match is matches[-1] and block["text"][end:].strip():
                if label != "BrhUp_3,8.9":
                    raise ValueError(f"Unreviewed non-punctuation text after {label}")
                tail = make_fragment(block, end)
                record["related_source_material"].append({
                    "classification": "unresolved_post_marker_material",
                    "text": whitespace(tail["text"]), "source_fragments": [tail],
                    "note": "The source appends damaged or repeated wording after the explicit end label. Preserved separately, with no correction or claim that it is an additional primary passage."})
                record["source_warnings"].append("Additional wording follows the end label in this source. It is preserved separately and requires textual collation.")
            records.append(record)
            cursor = end

    if len(explicit_labels) != spec["explicit_count"] or len(set(explicit_labels)) != len(explicit_labels):
        raise ValueError("Explicit source-marker inventory changed or repeats")
    body_labels = pattern.findall("".join(body.itertext()))
    if len(body_labels) != len(explicit_labels):
        raise ValueError("Some explicit source-marker occurrences were not assigned")
    recovered = []
    by_ref = {r["source_ref"]: r for r in records}

    def one_block(predicate, description):
        result = [b for b in blocks if predicate(b)]
        if len(result) != 1:
            raise ValueError(f"Expected one {description}, found {len(result)}")
        return result[0]

    if spec["prefix"] == "ChUp":
        for numbers in ((3, 15, 5), (6, 2, 4), (8, 3, 5)):
            label = ".".join(map(str, numbers))
            block = one_block(lambda b: re.match(r"^" + re.escape(label) + r"\s", b["text"]), label)
            end_label = re.search(r"//\s*" + str(numbers[-1]) + r"\s*//\s*$", block["text"])
            if not end_label or not any(e.get("rend") == "bold" for e in block["element"].iter()):
                raise ValueError(f"Recovered passage {label} lacks expected source evidence")
            start = re.match(r"^" + re.escape(label) + r"\s*", block["text"]).end()
            record = make_record(spec, numbers, label, "numeric_heading_recovered",
                                 [make_fragment(block)], [display_fragment(block, start, len(block["text"]))],
                                 ["Source uses a leading dotted numeric heading instead of the regular trailing ChUp_ label. Source wording and terminal verse number are retained unchanged."],
                                 ["The normalized address is recovered from the source's numeric heading. Independent textual collation remains pending."])
            records.append(record)
            recovered.append({"source_ref": record["source_ref"], "source_label": label,
                              "evidence_block_ids": [block["id"]], "status": record["source_ref_status"]})
        heading = one_block(lambda b: b["text"].strip() == "4.7.1-2", "Chāndogya 4.7.1-2 heading")
        for passage in (1, 2):
            block = blocks[heading["index"] - 1 + passage]
            label = re.search(r"//\s*" + str(passage) + r"\s*//\s*$", block["text"])
            if not label or block["element"].get("rend") != "bold":
                raise ValueError("Chāndogya 4.7 line sequence differs")
            record = make_record(spec, (4, 7, passage), label.group().strip(), "heading_and_line_number_recovered",
                                 [make_fragment(block)], [display_fragment(block, 0, len(block["text"]))],
                                 ["Address comes from the preceding source heading 4.7.1-2 and this line's explicit terminal number. No text is supplied from elsewhere."],
                                 ["This passage lacks a regular trailing ChUp_ marker. Its source heading and line number support the displayed address."])
            record["address_evidence"] = [make_fragment(heading)]
            records.append(record)
            recovered.append({"source_ref": record["source_ref"], "source_label": record["source_label"],
                              "evidence_block_ids": [heading["id"], block["id"]],
                              "status": record["source_ref_status"]})
        duplicate = one_block(lambda b: b["text"].startswith("mānavo brahmaivaika ṛtvikkurūn"),
                              "Chāndogya 4.17.10 parallel transcription")
        record = by_ref["ChUp_4,17.10"]
        record["related_source_material"].append({
            "classification": "parallel_transcription_in_source", "text": whitespace(duplicate["text"]),
            "source_fragments": [make_fragment(duplicate)],
            "note": "An additional bold transcription precedes the labelled paragraph in the same source. It is retained separately rather than silently discarded or doubled in the main passage."})
        record["source_warnings"].append("The source also contains a parallel unlabelled transcription immediately before this passage. It is retained separately.")
    else:
        initial = one_block(lambda b: b["text"] == "kṣatram |\nprāṇo vai kṣatram |\nprāṇo hi vai kṣatram |",
                            "Bṛhadāraṇyaka 5.13.4 opening fragment")
        record = by_ref["BrhUp_5,13.4"]
        if record["source_fragments"][0]["block_index"] != initial["index"] + 1:
            raise ValueError("Bṛhadāraṇyaka 5.13.4 source adjacency changed")
        record["source_fragments"].insert(0, make_fragment(initial))
        record["display_fragments"].insert(0, display_fragment(initial, 0, len(initial["text"])))
        record["text"] = whitespace("\n".join(p["text"] for p in record["display_fragments"]))
        record["source_text"] = "\n".join(p["text"] for p in record["source_fragments"])
        record["source_notes"].append("The unlabelled bold opening paragraph immediately after START BrhUp 5,13.4 is joined to the following explicitly labelled paragraph. All three opening clauses are preserved.")
        repeated = [one_block(lambda b, t=t: b["text"] == t,
                             "Bṛhadāraṇyaka 3.9.28 repeated line")
                    for t in ("jāta eva na jāyate ko nv enaṃ janayet punaḥ |",
                              "vijñānam ānandaṃ brahma rātir dātuḥ parāyaṇam ||")]
        record = by_ref["BrhUp_3,9.28:8"]
        record["related_source_material"].append({
            "classification": "unresolved_repeated_lines_before_marker",
            "text": whitespace("\n".join(b["text"] for b in repeated)),
            "source_fragments": [make_fragment(b) for b in repeated],
            "note": "Two unlabelled bold lines repeat the wording in BrhUp_3,9.28:7 immediately before the separately labelled :8 fragment. Their source occurrence is retained. No silent deduplication or reconstructed verse division is claimed."})
        record["source_warnings"].append("The source repeats two lines between labels 3.9.28:7 and :8. This record displays the explicit :8 fragment and preserves the repeated lines separately. Verse division needs collation.")

    records.sort(key=lambda r: (r["location"]["chapter"], r["location"]["section"],
                                r["location"]["passage"], r["location"].get("suffix", 0)))
    if len(records) != spec["record_count"] or len({r["id"] for r in records}) != len(records):
        raise ValueError("Normalized source-address inventory differs")
    # Independently make each display out of its exact recorded source ranges.
    covered = defaultdict(list)
    by_block = {b["id"]: b for b in blocks}
    for record in records:
        for field in ("source_fragments", "display_fragments"):
            for part in record[field]:
                source = by_block[part["block_id"]]["text"]
                if source[part["text_start"]:part["text_end"]] != part["text"]:
                    raise ValueError("Invalid source range")
        if record["text"] != whitespace("\n".join(p["text"] for p in record["display_fragments"])):
            raise ValueError("Display cannot be reconstructed from source ranges")
        if pattern.search(record["text"]) or "START " in record["text"] or re.search(r"(?:ChUpBh|BrhUpBh)_", record["text"]):
            raise ValueError("Editorial or commentary label leaked into primary display")
        for part in record["source_fragments"]:
            covered[part["block_id"]].append((part["text_start"], part["text_end"]))
        for material in record["related_source_material"]:
            for part in material["source_fragments"]:
                covered[part["block_id"]].append((part["text_start"], part["text_end"]))
    for block_id, ranges in covered.items():
        position = 0
        for start, end in sorted(ranges):
            if start != position:
                raise ValueError(f"Source block has an omission or overlap: {block_id}")
            position = end
        if position != len(by_block[block_id]["text"]):
            raise ValueError(f"Source block has an unassigned tail: {block_id}")
    sections = defaultdict(set)
    for record in records:
        loc = record["location"]
        sections[(loc["chapter"], loc["section"])].add(loc["passage"])
    gaps = [{"chapter": c, "section": s, "passage": p}
            for (c, s), ps in sections.items() for p in range(1, max(ps) + 1) if p not in ps]
    if gaps:
        raise ValueError(f"Source numbering has unresolved internal gaps: {gaps}")
    report = {"work_id": spec["work_id"], "source_id": spec["source_id"],
              "source_path": "corpus/vendor/gretil/" + spec["file"], "source_sha256": spec["sha256"],
              "explicit_primary_marker_occurrences": len(explicit_labels),
              "normalized_source_records": len(records),
              "numeric_addresses": len({(r["location"]["chapter"], r["location"]["section"], r["location"]["passage"]) for r in records}),
              "chapters": len({c for c, _ in sections}), "sections": len(sections),
              "chapter_record_counts": dict(sorted(Counter(str(r["location"]["chapter"]) for r in records).items())),
              "recovered_addresses": recovered, "multiple_markers_in_one_block": multiple,
              "editorial_preambles_removed_from_display": preambles,
              "source_blocks_fully_represented": len(covered),
              "internal_numeric_identifier_gaps": gaps,
              "warnings": [{"source_ref": r["source_ref"], "warnings": r["source_warnings"]}
                           for r in records if r["source_warnings"]],
              "boundary_notes": [{"source_ref": r["source_ref"], "notes": r["source_notes"]}
                                 for r in records if r["source_notes"]],
              "unreviewed_related_source_material": [{"source_ref": r["source_ref"], "material": r["related_source_material"]}
                                                    for r in records if r["related_source_material"]],
              "completeness": "source_address_accounting_verified_independent_textual_collation_pending",
              "reading_status": "unstarted", "independently_reviewed_passages": 0}
    return records, report


def extract_prose(root=ROOT):
    records, reports = {}, []
    for spec in SPECS:
        rows, report = extract_witness(Path(root), spec)
        records[spec["work_id"]] = rows
        reports.append(report)
    audit = {"schema_version": 1, "as_of": "2026-12-13", "witnesses": reports,
             "offset_convention": "Source byte ranges are zero-based, end-exclusive UTF-8 offsets. Text ranges are zero-based, end-exclusive Python Unicode-character offsets in source_block_text. XPath uses local TEI element names, with one-based same-name sibling indices.",
             "transformation": "Display is whitespace-normalized text from exact display_fragments. Regular source labels and editorial START headings are excluded from display only. Alternate numeric labels are mapped explicitly. Source spelling, punctuation and Unicode are not emended.",
             "scope": "Accounts for selected primary-text source blocks and explicit source addresses. The full mixed primary/commentary XML remains authoritative. Continuous source numbering is not proof of textual completeness, correct transcription, philological review, or completed study."}
    return records, audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare existing outputs without rewriting")
    args = parser.parse_args()
    records, audit = extract_prose()
    outputs = {ROOT / "corpus/normalized" / (work + ".jsonl"):
               "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows)
               for work, rows in records.items()}
    outputs[ROOT / "data/prose-source-audit.json"] = json.dumps(audit, ensure_ascii=False, indent=2) + "\n"
    for path, text in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                raise ValueError(f"Stale prose output: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    print("Prose source accounting verified: " + ", ".join(f"{work}: {len(rows)}" for work, rows in records.items()))


if __name__ == "__main__":
    main()
