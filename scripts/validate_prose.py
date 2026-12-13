#!/usr/bin/env python3
"""Independently verify prose source records without importing their importer.

The checks reopen pinned XML bytes and account for marker occurrences, source
blocks, display text and the explicitly reviewed boundary exceptions. No files
are written and no reading status is advanced.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TEI = "{http://www.tei-c.org/ns/1.0}"
LICENSE_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
WITNESSES = (
    ("chandogya-upanishad", "gretil-chandogya", "sa_chAndogyopaniSad-comm.xml", "ChUp", "chandogya",
     "f0ca5abef022a3ae52f193c4379fb3fc70f33b3c888ce95ab63ad8bdce7856f9", 628, 623, 626),
    ("brihadaranyaka-upanishad", "gretil-brihadaranyaka-kanva", "sa_bRhadAraNyakopaniSadkANva-recension-comm.xml", "BrhUp", "brihadaranyaka",
     "ab3212651fc7206e0fbb1b28ee6dfd15cfc94524309cb0f0c4a7c90d99ea18b2", 442, 442, 445),
)
RECOVERED = {
    "ChUp_3,15.5": ("numeric_heading_recovered", "3.15.5"),
    "ChUp_4,7.1": ("heading_and_line_number_recovered", "//1 //"),
    "ChUp_4,7.2": ("heading_and_line_number_recovered", "//2//"),
    "ChUp_6,2.4": ("numeric_heading_recovered", "6.2.4"),
    "ChUp_8,3.5": ("numeric_heading_recovered", "8.3.5"),
}
RELATED = {
    "ChUp_4,17.10": "parallel_transcription_in_source",
    "BrhUp_3,8.9": "unresolved_post_marker_material",
    "BrhUp_3,9.28:8": "unresolved_repeated_lines_before_marker",
}


def require(condition, message):
    if not condition:
        raise ValueError("Prose source integrity: " + message)


def normalize(text):
    return " ".join(text.split())


def resolve_xpath(document, path):
    steps = path.strip("/").split("/")
    root = re.fullmatch(r"([A-Za-z]+)\[(\d+)\]", steps[0])
    require(root is not None and root[1] == document.tag.split("}")[-1] and root[2] == "1",
            "invalid root in recorded XML path")
    element = document
    for step in steps[1:]:
        match = re.fullmatch(r"([A-Za-z]+)\[(\d+)\]", step)
        require(match is not None, "invalid recorded XML path step")
        children = [e for e in element if e.tag.split("}")[-1] == match[1]]
        index = int(match[2]) - 1
        require(0 <= index < len(children), "recorded XML path is absent")
        element = children[index]
    return element


def check_witness(root, spec, audit):
    work, source, filename, prefix, id_prefix, expected_hash, expected_count, expected_labels, expected_blocks = spec
    relative = "corpus/vendor/gretil/" + filename
    raw = (root / relative).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == expected_hash, f"pinned source bytes changed: {relative}")
    document = ET.fromstring(raw)
    body = document.find(".//" + TEI + "body")
    require(body is not None, f"missing source body: {source}")
    require(any(e.get("target") == LICENSE_URL for e in document.iter(TEI + "licence")),
            f"source licence is absent: {source}")
    blocks = [e for e in body.iter() if e.tag in {TEI + "p", TEI + "l"}]
    # Lexical opening-tag positions are an independent check on the importer's
    # Expat-derived offsets. These pinned witnesses have no comments in body.
    body_start = re.search(rb"<body(?:\s[^>]*)?>", raw)
    body_end = raw.rfind(b"</body>")
    require(body_start is not None and body_end > body_start.end(), "raw XML body boundaries differ")
    openers = [body_start.end() + m.start() for m in re.finditer(rb"<(?:p|l)(?=[\s>])[^>]*>", raw[body_start.end():body_end])]
    require(len(openers) == len(blocks), "raw and parsed block inventories differ")
    marker = re.compile(r"\b" + prefix + r"_\d+,\d+\.\d+(?::\d+)?\b")
    source_markers = marker.findall("".join(body.itertext()))
    require(len(source_markers) == expected_labels and len(set(source_markers)) == expected_labels,
            f"unexpected source-marker occurrences: {source}")
    rows = [json.loads(line) for line in (root / "corpus/normalized" / (work + ".jsonl")).read_text(encoding="utf-8").splitlines()]
    require(len(rows) == expected_count, f"incorrect source-record count: {work}")
    require(len({r["id"] for r in rows}) == len(rows), f"duplicate source-record ID: {work}")
    seen_ranges, block_texts, coordinates = defaultdict(list), {}, {}

    def fragment(part, *, cover):
        index = part["block_index"]
        require(type(index) is int and 1 <= index <= len(blocks), "source block index out of range")
        block_id = f"{source}:block:{index:05}"
        require(part["block_id"] == block_id, "source block ID/index mismatch")
        start, end = part["source_byte_start"], part["source_byte_end"]
        require(type(start) is int and type(end) is int and 0 <= start < end <= len(raw),
                f"invalid raw byte range: {block_id}")
        require(start == openers[index - 1], f"byte range points to another block occurrence: {block_id}")
        require(part["source_line_start"] == raw[:start].count(b"\n") + 1
                and part["source_line_end"] == raw[:end].count(b"\n") + 1,
                f"source line locator mismatch: {block_id}")
        element = resolve_xpath(document, part["xpath"])
        require(element is blocks[index - 1], f"XML path points to another block occurrence: {block_id}")
        sliced = ET.fromstring(raw[start:end])
        text = "".join(sliced.itertext())
        require(text == "".join(element.itertext()) == part["source_block_text"],
                f"raw block does not reconstruct recorded text: {block_id}")
        a, b = part["text_start"], part["text_end"]
        require(type(a) is int and type(b) is int and 0 <= a < b <= len(text),
                f"invalid source character range: {block_id}")
        require(text[a:b] == part["text"], f"changed text in source fragment: {block_id}")
        require(block_id not in block_texts or block_texts[block_id] == text,
                f"conflicting source block content: {block_id}")
        point = (start, end, part["xpath"])
        require(block_id not in coordinates or coordinates[block_id] == point,
                f"conflicting source block coordinates: {block_id}")
        block_texts[block_id], coordinates[block_id] = text, point
        if cover:
            seen_ranges[block_id].append((a, b))
        return text

    output_markers, recovery, related_refs, warning_refs = [], [], [], []
    by_ref, order = {}, []
    for record in rows:
        ref = record["source_ref"]
        require(ref not in by_ref, f"duplicate conventional source address: {ref}")
        by_ref[ref] = record
        require(record["work_id"] == work and record["source_id"] == source
                and record["source_path"] == relative and record["source_sha256"] == expected_hash,
                f"wrong provenance: {ref}")
        require(record["source_url"] == "https://gretil.sub.uni-goettingen.de/gretil/corpustei/" + filename,
                f"wrong source URL: {ref}")
        require(record["license"] == "CC-BY-NC-SA-4.0" and record["license_url"] == LICENSE_URL
                and record["text_type"] == "primary", f"wrong licence or text type: {ref}")
        require(record["reading_status"] == "unstarted" and record["independent_review"] is False,
                f"source import incorrectly marks reading or review complete: {ref}")
        location = record["location"]
        parts = [location[k] for k in ("chapter", "section", "passage")]
        require(all(type(n) is int and n > 0 for n in parts), f"invalid location: {ref}")
        suffix = location.get("suffix")
        require(suffix is None or type(suffix) is int and suffix > 0, f"invalid suffix: {ref}")
        expected_ref = f"{prefix}_{parts[0]},{parts[1]}.{parts[2]}" + (f":{suffix}" if suffix else "")
        expected_id = id_prefix + "." + ".".join(f"{n:02}" for n in parts + ([suffix] if suffix else []))
        require(ref == expected_ref and record["id"] == expected_id, f"ID/location mismatch: {ref}")
        order.append(tuple(parts + [suffix or 0]))
        require(record["source_fragments"] and record["display_fragments"], f"missing source/display fragments: {ref}")
        current_blocks = {}
        for part in record["source_fragments"]:
            current_blocks[part["block_id"]] = fragment(part, cover=True)
        combined = "\n".join(f["text"] for f in record["source_fragments"])
        require(combined == record["source_text"], f"source_text dropped or altered a fragment: {ref}")
        displayed = []
        for part in record["display_fragments"]:
            require(part["block_id"] in current_blocks, f"display uses an unrelated block: {ref}")
            a, b = part["text_start"], part["text_end"]
            original = current_blocks[part["block_id"]]
            require(type(a) is int and type(b) is int and 0 <= a < b <= len(original)
                    and original[a:b] == part["text"], f"display range changes source text: {ref}")
            require(any(f["block_id"] == part["block_id"] and f["text_start"] <= a < b <= f["text_end"]
                        for f in record["source_fragments"]), f"display range exceeds this passage's source slice: {ref}")
            displayed.append(part["text"])
        require(record["text"] == normalize("\n".join(displayed)), f"display text has an unrecorded transformation: {ref}")
        require(all(isinstance(n, str) and n for n in record["source_notes"] + record["source_warnings"]),
                f"malformed source notes: {ref}")
        if record["source_warnings"]:
            warning_refs.append(ref)

        status = record["source_ref_status"]
        if ref in RECOVERED:
            recovery.append(ref)
            expected_status, expected_label = RECOVERED[ref]
            require((status, record["source_label"]) == (expected_status, expected_label),
                    f"recovered source-label mapping differs: {ref}")
            require(record["source_notes"] and record["source_warnings"], f"recovered address lacks disclosure: {ref}")
            require(not marker.search(combined), f"recovered passage unexpectedly has a regular marker: {ref}")
            if status == "numeric_heading_recovered":
                require(combined.startswith(expected_label + " "), f"numeric source heading missing: {ref}")
                derived = combined[len(expected_label):]
                require(re.search(r"//\s*" + str(parts[2]) + r"\s*//\s*$", derived),
                        f"recovered terminal verse number differs: {ref}")
            else:
                require(combined.endswith(expected_label), f"source line number differs: {ref}")
                evidence = record.get("address_evidence", [])
                require(len(evidence) == 1, f"missing shared heading evidence: {ref}")
                fragment(evidence[0], cover=False)
                require(evidence[0]["text"].strip() == "4.7.1-2", f"shared source heading differs: {ref}")
                require(record["source_fragments"][0]["block_index"] == evidence[0]["block_index"] + parts[2],
                        f"recovered line is not in the stated source sequence: {ref}")
                derived = combined
        else:
            require(status == "explicit_label" and record["source_label"] == ref,
                    f"regular source label differs: {ref}")
            labels = marker.findall(combined)
            require(labels == [ref], f"wrong, missing or duplicate source-marker occurrence in fragment: {ref}")
            output_markers.extend(labels)
            derived = re.sub(r"^\s*(?:=+\s*)?START\s+(?:ChUp|BrhUp)\s+\d+,\d+\.\d+(?::\d+)?(?:-\d+)?\s*", "", combined)
            derived, removed = re.subn(re.escape(ref) + r"\s*\|\|[/|]*\s*$", "", derived)
            require(removed == 1, f"regular end marker is not at passage boundary: {ref}")
        require(normalize(derived) == record["text"], f"display omitted source words beyond the permitted label removal: {ref}")
        require(not re.search(r"(?:ChUpBh|BrhUpBh)_|START\s", record["text"]),
                f"commentary/editorial label leaked into primary display: {ref}")
        related = record["related_source_material"]
        if ref in RELATED:
            related_refs.append(ref)
            require(len(related) == 1 and related[0]["classification"] == RELATED[ref],
                    f"required exceptional source material is absent or misclassified: {ref}")
            require(record["source_warnings"], f"exceptional source material lacks warning: {ref}")
        else:
            require(not related, f"unexpected related source material: {ref}")
        for item in related:
            require(item["note"] and item["source_fragments"], f"incomplete exceptional source material: {ref}")
            for part in item["source_fragments"]:
                fragment(part, cover=True)
            require(item["text"] == normalize("\n".join(f["text"] for f in item["source_fragments"])),
                    f"exceptional source text changed: {ref}")

    require(order == sorted(order), f"source records not in received address order: {work}")
    require(Counter(output_markers) == Counter(source_markers), f"source-marker occurrence omitted or duplicated: {work}")
    expected_recovery = set(RECOVERED) if prefix == "ChUp" else set()
    expected_related = {ref for ref in RELATED if ref.startswith(prefix + "_")}
    require(set(recovery) == expected_recovery, f"recovered-address inventory differs: {work}")
    require(set(related_refs) == expected_related, f"exceptional-source-material inventory differs: {work}")
    require(set(warning_refs) == expected_recovery | expected_related, f"source-warning inventory differs: {work}")
    require(len(seen_ranges) == expected_blocks, f"represented source-block count differs: {work}")
    for block_id, ranges in seen_ranges.items():
        position = 0
        for start, end in sorted(ranges):
            require(start == position, f"source block omitted, duplicated or sliced with overlap: {block_id}")
            position = end
        require(position == len(block_texts[block_id]), f"source block has a dropped tail: {block_id}")
    if prefix == "BrhUp":
        split = by_ref["BrhUp_5,13.4"]
        require(len(split["source_fragments"]) == 2 and split["source_fragments"][0]["text"] ==
                "kṣatram |\nprāṇo vai kṣatram |\nprāṇo hi vai kṣatram |",
                "Bṛhadāraṇyaka 5.13.4 lost its unlabelled opening clauses")
        first, last = split["source_fragments"]
        require(first["block_index"] + 1 == last["block_index"] and split["source_notes"],
                "Bṛhadāraṇyaka 5.13.4 fragment adjacency or disclosure differs")
        before = "".join(blocks[first["block_index"] - 2].itertext())
        require(before.strip() == "START BrhUp 5,13.4", "Bṛhadāraṇyaka 5.13.4 opening source heading differs")
        tail = by_ref["BrhUp_3,8.9"]
        main = tail["source_fragments"][0]
        extra = tail["related_source_material"][0]["source_fragments"][0]
        require(extra["block_id"] == main["block_id"] and extra["text_start"] == main["text_end"],
                "Bṛhadāraṇyaka 3.8.9 trailing source material is misplaced")
        repeat = by_ref["BrhUp_3,9.28:8"]
        snippets = repeat["related_source_material"][0]["source_fragments"]
        require(len(snippets) == 2 and [p["block_index"] for p in snippets] ==
                [repeat["source_fragments"][0]["block_index"] - 2, repeat["source_fragments"][0]["block_index"] - 1],
                "Bṛhadāraṇyaka 3.9.28 repeated-line occurrences misplaced")
        require(normalize("\n".join(p["text"] for p in snippets)) == by_ref["BrhUp_3,9.28:7"]["text"],
                "Bṛhadāraṇyaka 3.9.28 repeated-line wording differs")
    else:
        parallel = by_ref["ChUp_4,17.10"]
        other = parallel["related_source_material"][0]["source_fragments"]
        require(len(other) == 1 and other[0]["block_index"] + 1 == parallel["source_fragments"][0]["block_index"],
                "Chāndogya 4.17.10 parallel source occurrence is misplaced")
    require(audit["source_path"] == relative and audit["source_sha256"] == expected_hash,
            f"audit provenance differs: {work}")
    require(audit["normalized_source_records"] == len(rows)
            and audit["explicit_primary_marker_occurrences"] == len(output_markers)
            and audit["source_blocks_fully_represented"] == len(seen_ranges),
            f"audit counts stale: {work}")
    require({r["source_ref"] for r in audit["recovered_addresses"]} == set(recovery),
            f"audit recovered-address list stale: {work}")
    require(audit["warnings"] == [{"source_ref": r["source_ref"], "warnings": r["source_warnings"]}
                                 for r in rows if r["source_warnings"]], f"audit warnings stale: {work}")
    require(audit["unreviewed_related_source_material"] == [{"source_ref": r["source_ref"], "material": r["related_source_material"]}
                                                           for r in rows if r["related_source_material"]],
            f"audit exceptional source material stale: {work}")
    return {"records": len(rows), "explicit_primary_marker_occurrences": len(output_markers),
            "recovered_addresses": len(recovery), "represented_source_blocks": len(seen_ranges),
            "passages_with_source_warnings": len(warning_refs)}


def validate_prose(root=ROOT):
    root = Path(root)
    audit = json.loads((root / "data/prose-source-audit.json").read_text(encoding="utf-8"))
    reports = {a["work_id"]: a for a in audit["witnesses"]}
    require(set(reports) == {w[0] for w in WITNESSES}, "audit witness set differs")
    return {spec[0]: check_witness(root, spec, reports[spec[0]]) for spec in WITNESSES}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    print(json.dumps(validate_prose(args.root), ensure_ascii=False, indent=2))
