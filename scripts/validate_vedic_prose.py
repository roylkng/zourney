#!/usr/bin/env python3
"""Independent source accounting for the Vedic prose witness import."""
from __future__ import annotations

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def validate_vedic_prose(root=ROOT):
    manifest = json.loads((root / "data/vedic-prose-witnesses.json").read_text())
    reports = {r["source_id"]: r for r in json.loads((root / "data/vedic-prose-import-audit.json").read_text())["witnesses"]}
    result = {}
    for witness in manifest["witnesses"]:
        spec = witness["normalization"]
        raw = (root / witness["path"]).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == witness["sha256"], "Vedic prose source hash changed")
        body = ET.fromstring(raw).find(".//t:body", NS)
        elements = list(body.iter())
        parent = {child: node for node in elements for child in node}
        blocks = {}
        tags = {"p", "l", "head", "trailer"}
        for i, node in enumerate(elements):
            if node.tag.rsplit("}", 1)[-1] not in tags:
                continue
            ancestors, current = [], parent.get(node)
            while current is not None:
                ancestors.append(current)
                current = parent.get(current)
            if not any(n.tag.rsplit("}", 1)[-1] in tags for n in ancestors):
                blocks[i] = "".join(node.itertext())
        selected_nodes = {elements[i] for i in blocks}
        for node in elements:
            for value, start in ((node.text, node), (node.tail, parent.get(node))):
                if not (value or "").strip():
                    continue
                current, covered = start, False
                while current is not None:
                    if current in selected_nodes:
                        covered = True
                    current = parent.get(current)
                require(covered, "Source wording lies outside every audited block")
        pattern = re.compile(spec["pattern"])
        if spec["mode"] == "xml_id":
            labels = [node.get(XML_ID) for node in elements if pattern.fullmatch(node.get(XML_ID, ""))]
        else:
            labels = [match.group() for match in pattern.finditer("".join(body.itertext()))]
        rows = [json.loads(line) for line in (root / spec["output_path"]).read_text().splitlines()]
        require([row["source_ref"] for row in rows] == labels, "Missing, duplicated or reordered source labels")
        require(len({row["id"] for row in rows}) == len(rows), "Source occurrences overwrite each other")
        counts, seen = Counter(labels), Counter()
        spans = defaultdict(list)
        for row in rows:
            label = row["source_ref"]
            seen[label] += 1
            require(row["source_occurrence"] == seen[label] and row["source_occurrence_count"] == counts[label], "Repeated label accounting differs")
            fragment = row["source_fragments"][0]
            index, start, end = fragment["body_element_index"], fragment["text_start"], fragment["text_end"]
            require(index in blocks and 0 <= start < end <= len(blocks[index]), "Invalid source span")
            text = blocks[index][start:end]
            require(text == fragment["text"] == row["source_text"], "Source wording changed")
            if spec["mode"] == "xml_id":
                require(elements[index].get(XML_ID) == label, "XML address differs")
                require(start == 0 and end == len(blocks[index]), "Incomplete XML source node")
                display = text
                match = pattern.fullmatch(label)
            else:
                match = pattern.match(text)
                require(match and match.group() == label, "Textual source marker differs")
                require(fragment["marker_end"] == start + match.end(), "Wrong source-marker boundary")
                display = text[match.end():]
            require(row["text"] == " ".join(display.split()), "Undeclared display transformation")
            groups = match.groups()
            digits = [int(g) for g in groups if g.isdigit()]
            suffix = "".join(g for g in groups if g and not g.isdigit())
            identifier = spec["id_prefix"] + "." + ".".join(f"{n:02}" for n in digits) + suffix
            if counts[label] > 1:
                identifier += f".occ{seen[label]:02}"
                require(row["source_warnings"], "Repeated address has no source warning")
            require(row["id"] == identifier, "Wrong normalized source address")
            require(row["location"] == {"chapter": digits[0], "section": digits[1], "passage": digits[-1]}, "Wrong navigation mapping")
            for key in ("source_id", "work_id", "license", "license_url"):
                require(row[key] == witness[key], "Wrong source identity or rights")
            require(row["source_path"] == witness["path"] and row["source_sha256"] == witness["sha256"], "Wrong provenance")
            require(row["reading_status"] == "unstarted", "Import invents reading progress")
            spans[index].append((start, end))
        report = reports[witness["source_id"]]
        outside = report["outside_labelled_divisions"]
        related = [item for row in rows for item in row["related_source_material"]]
        require(len(related) == len(outside), "Unnumbered source material lost in reader attachments")
        for item in outside:
            i, start, end = item["body_element_index"], item["start"], item["end"]
            require(blocks[i][start:end] == item["source_text"], "Changed unnumbered source wording")
            require(sum(r["body_element_index"] == i and r["text_start"] == start
                        and r["text_end"] == end and r["text"] == item["source_text"] for r in related) == 1,
                    "Unnumbered attachment missing or repeated")
            spans[i].append((start, end))
        for index, value in blocks.items():
            cursor = 0
            for start, end in sorted(spans[index]):
                require(start >= cursor and not value[cursor:start].strip(), "Source slice omitted or overlapped")
                cursor = end
            require(not value[cursor:].strip(), "Source block ending omitted")
        require(report["source_divisions"] == len(rows) and report["distinct_labels"] == len(counts), "Stale source audit")
        require(report["repeated_labels"] == {label: n for label, n in counts.items() if n > 1}, "Wrong repetition audit")
        result[witness["work_id"]] = len(rows)
    return result


if __name__ == "__main__":
    print(json.dumps(validate_vedic_prose(), ensure_ascii=False, indent=2))
