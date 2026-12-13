#!/usr/bin/env python3
"""Independent, read-only verification of the selected Saṃhitā witnesses.

This module does not import the importer. It reopens the raw XML/API snapshots,
checks source offsets and rendering, inventories every explicit heading, and
requires a complete partition of each selected body or wikitext page.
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
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def require(value, message):
    if not value:
        raise ValueError("Saṃhitā source integrity: " + message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compact(text):
    return " ".join(text.split())


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def xml_positions(raw, document):
    # Independent lexical tag inventory. Comments and processing instructions
    # are tokenized whole so tag-like wording inside them cannot become nodes.
    token = re.compile(rb"<!--.*?-->|<\?.*?\?>|<![^>]*>|</?[A-Za-z_][A-Za-z0-9_.:-]*(?:[^>\"']|\"[^\"]*\"|'[^']*')*>", re.S)
    entries, stack = [], []
    for match in token.finditer(raw):
        tag = match.group()
        if tag.startswith((b"<!", b"<?")):
            continue
        if tag.startswith(b"</"):
            require(bool(stack), "unexpected lexical XML end tag")
            stack.pop()["end"] = match.end()
        else:
            entry = {"start": match.start(), "end": match.end() if tag.rstrip().endswith(b"/>") else None}
            entries.append(entry)
            if entry["end"] is None:
                stack.append(entry)
    require(not stack, "unclosed lexical XML nodes")
    elements = list(document.iter())
    require(len(entries) == len(elements), "parsed and lexical XML node inventories differ")
    paths = {document: "/" + document.tag.split("}")[-1] + "[1]"}
    for node in elements:
        counts = Counter()
        for child in node:
            name = child.tag.split("}")[-1]
            counts[name] += 1
            paths[child] = paths[node] + f"/{name}[{counts[name]}]"
    return entries, elements, paths


def xml_without_notes(node):
    if node.tag == TEI + "note":
        return ""
    result = node.text or ""
    for child in node:
        result += xml_without_notes(child) + (child.tail or "")
    return result


def partition(length, spans, label):
    cursor = 0
    for start, end in sorted((a, b) for a, b in spans if b > a):
        require(0 <= start <= end <= length, "out-of-bounds source span: " + label)
        require(start == cursor, f"source omission or duplicate at {cursor}/{start}: {label}")
        cursor = end
    require(cursor == length, f"unrepresented source tail at {cursor}/{length}: {label}")


def validate_samhitas(root=ROOT):
    root = Path(root)
    manifest = read_json(root / "data/samhita-witnesses.json")
    audit_document = read_json(root / "data/samhita-import-audit.json")
    audits = {a["source_id"]: a for a in audit_document["witnesses"]}
    result, globally_seen_ids = {}, set()
    for witness in manifest["witnesses"]:
        source, kind = witness["source_id"], witness["normalization"]["kind"]
        audit = audits[source]
        files = {}
        for file in witness["local_files"]:
            raw = (root / file["path"]).read_bytes()
            require(sha(raw) == file["sha256"] and len(raw) == file["bytes"], "acquired bytes changed: " + file["path"])
            files[file["path"]] = raw
        rows = [json.loads(line) for line in (root / "corpus/normalized" / (witness["work_id"] + ".jsonl")).read_text(encoding="utf-8").splitlines()]
        require(len(rows) == audit["source_records"], "source record count differs: " + source)
        require(dict(Counter(r["passage_unit"] for r in rows)) == audit["passage_units"], "passage unit counts differ")
        require({str(k): v for k, v in sorted(Counter(r["location"]["chapter"] for r in rows).items())} == audit["records_by_book"], "navigation book counts differ")
        require(sum(bool(r.get("source_warnings")) for r in rows) == audit["passages_with_source_warnings"], "warning counts differ")
        wiki, xml_document, xml_nodes, raw_xml, positions, paths = {}, None, [], b"", [], {}
        if witness["format"] == "tei_xml":
            raw_xml = files[witness["path"]]
            xml_document = ET.fromstring(raw_xml)
            positions, xml_nodes, paths = xml_positions(raw_xml, xml_document)
            require(any(n.get("target") == witness["license_url"] for n in xml_document.iter(TEI + "licence")), "publisher licence evidence differs")
        else:
            for page in witness["pages"]:
                raw_page = json.loads(files[page["path"]])["query"]["pages"][str(page["pageid"])]["revisions"][0]
                require(raw_page["revid"] == page["revid"], "pinned source revision differs")
                text = raw_page["slots"]["main"]["*"]
                require(sha(text.encode("utf-8")) == page["content_sha256"], "decoded source page hash differs")
                require(raw_page["sha1"] == page["mediawiki_sha1"], "upstream revision hash differs")
                wiki[page["pageid"]] = (page, text)

        def fragment(part):
            if part["format"] == "tei_xml":
                index = part["source_element_index"]
                require(0 <= index < len(xml_nodes), "XML element index is absent")
                node = xml_nodes[index]
                expected = positions[index]
                require(part["source_byte_start"] == expected["start"] and part["source_byte_end"] == expected["end"], "XML byte slice points at a different block")
                require(part["xpath"] == paths[node], "XML path points at a different block")
                snippet = raw_xml[expected["start"]:expected["end"]]
                wrapped = ET.fromstring(b'<wrapper xmlns="http://www.tei-c.org/ns/1.0">' + snippet + b'</wrapper>')
                actual = "".join(node.itertext())
                require("".join(wrapped[0].itertext()) == actual, "raw XML slice and parsed block differ")
                require(part["source_line_start"] == raw_xml[:expected["start"]].count(b"\n") + 1, "XML opening line differs")
                key = ("xml", index)
            else:
                require(part["format"] == "mediawiki_wikitext", "unknown source fragment type")
                require(part["source_pageid"] in wiki, "fragment page is not in this witness")
                page, actual = wiki[part["source_pageid"]]
                require(part["source_revid"] == page["revid"] and part["source_path"] == page["path"], "fragment source revision/path differs")
                require(part["source_sha256"] == page["sha256"] and part["json_pointer"] == page["json_pointer"], "fragment response locator differs")
                require(part["range_unit"] == "unicode_code_points", "wikitext coordinate unit differs")
                key = ("wiki", page["pageid"])
            start, end = part["text_start"], part["text_end"]
            require(0 <= start <= end <= len(actual), "fragment text range is out of bounds")
            require(actual[start:end] == part["text"], "fragment text differs from original source")
            return key, actual

        source_spans, related, occurrence_counts = defaultdict(list), [], Counter()
        for row in rows:
            require(row["source_id"] == source and row["work_id"] == witness["work_id"], "source/work identity differs")
            require(row["id"] not in globally_seen_ids, "duplicate occurrence ID")
            globally_seen_ids.add(row["id"])
            require(row["reading_status"] == "unstarted" and row["independently_reviewed"] is False, "import unexpectedly advanced reading/review")
            require(row["license"] == witness["license"] and row["license_url"] == witness["license_url"], "record licence differs")
            require(len(row["source_fragments"]) == 1, "unexpected primary fragment count")
            primary = row["source_fragments"][0]
            key, original = fragment(primary)
            source_spans[key].append((primary["text_start"], primary["text_end"]))
            require(primary["text"] == row["source_text"], "primary source text differs from its exact span")
            display = row["display_fragments"]
            for part in display:
                require(original[part["text_start"]:part["text_end"]] == part["text"], "display fragment differs from source")
            require(compact("".join(p["text"] for p in display)) == row["text"], "display text differs from recorded fragments")
            occurrence_counts[row["source_ref"]] += 1
            if "source_occurrence" in row:
                require(row["source_occurrence"] == occurrence_counts[row["source_ref"]], "source occurrence order differs")
            for material in row.get("related_source_material", []):
                fragments = material["source_fragments"]
                require(len(fragments) == 1, "unexpected related-material fragment count")
                related_key, _ = fragment(fragments[0])
                require(material["text"] == compact(fragments[0]["text"]), "related source material was changed")
                related.append((row, material, related_key))
            pua = Counter(c for c in row["source_text"] if "\ue000" <= c <= "\uf8ff")
            if pua:
                require(row.get("source_encoding_status") == "private_use_glyphs_unresolved", "private-use characters lack an encoding warning")
                require(row.get("unresolved_glyphs") == {f"U+{ord(c):04X}": n for c, n in sorted(pua.items())}, "unresolved glyph accounting differs")
                require(bool(row.get("source_warnings")), "unresolved source glyphs are unflagged")

            if kind == "paippalada_tei":
                node = xml_nodes[primary["source_element_index"]]
                require(node.tag in {TEI + "lg", TEI + "l"} and node.get(XML_ID) == row["source_ref"], "primary Paippalāda label differs")
                address = re.fullmatch(r"PS_(\d+)\.(\d+)\.(\d+)([a-z]?)", row["source_ref"])
                require(address and tuple(map(int, address.groups()[:3])) == tuple(row["location"][k] for k in ("chapter", "section", "passage")), "Paippalāda navigation address differs")
                require(address[4] == row["location"].get("suffix", ""), "Paippalāda line suffix differs")
                require(row["text"] == compact(xml_without_notes(node)), "editorial notes leaked into primary display or primary wording was dropped")
                expected_notes = Counter("".join(n.itertext()) for n in node.iter(TEI + "note"))
                actual_notes = Counter(m["source_fragments"][0]["text"] for m in row.get("related_source_material", []) if m["classification"] == "source_editorial_note")
                require(expected_notes == actual_notes, "nested editorial note occurrence was dropped/duplicated")
                expected_annotations = Counter((n.tag.split("}")[-1], "".join(n.itertext())) for n in node.iter() if n.tag in {TEI + "sic", TEI + "corr"})
                require(expected_annotations == Counter((a["kind"], a["source_text"]) for a in row.get("source_annotations", [])), "source correction/corruption markup was lost")
                expected_lines = Counter((n.get(XML_ID), "".join(n.itertext())) for n in ([node] if node.tag == TEI + "l" else node.findall(TEI + "l")))
                require(expected_lines == Counter((s["label"], s["source_text"]) for s in row["source_segments"]), "source line labels/text were lost")
            elif kind == "samaveda_lines":
                body = re.sub(r"^\s*(?:rm[ \t]+)?\d+\s+\d+\s+\d+\s+\d{2}\s*\d{2}[a-z][ \t]+", "", row["source_text"], count=1)
                require(row["text"] == compact(body), "Sāmaveda source line display differs")
            elif kind == "taittiriya_wiki":
                require(row["source_text"].splitlines()[0].strip() == row["source_label"], "Taittirīya label differs")
                require(tuple(map(int, row["source_label"].split("."))) == tuple(row["location"][k] for k in ("chapter", "section", "passage", "subpassage")), "Taittirīya navigation address differs")
                require(row["text"] == compact(row["source_text"].partition("\n")[2]), "Taittirīya source wording was changed")
            elif kind == "saunaka_wiki":
                require(row["source_text"].splitlines()[0].strip() == row["source_label"], "Śaunaka heading differs")
                require(row["text"] == compact(row["source_text"].partition("\n")[2]), "Śaunaka hymn wording was changed")
                heading = re.fullmatch(r"=+\s*सूक्तम्\s*-\s*(\d+(?:\.\d+)?)(?::(\d+))?(_\[\d+\])?\s*", row["source_label"])
                require(heading is not None, "Śaunaka heading shape differs")
                label_numbers = list(map(int, heading[1].split(".")))
                loc = row["location"]
                require(label_numbers[-1] == loc["section"], "Śaunaka hymn number differs")
                if heading[2]:
                    require(row["source_ref"].endswith(":" + heading[2]) and loc.get("part") == int(heading[2]), "Śaunaka part suffix was discarded")
                if heading[3]:
                    require(row.get("source_heading_annotation") == heading[3], "Śaunaka alternative heading number was discarded")
                require(row["source_ref"] == f"{loc['chapter']}.{loc['section']}" + (":" + heading[2] if heading[2] else ""), "Śaunaka contextual reference differs")
            elif kind == "vajasaneyi_wiki":
                body = row["source_text"]
                loc = row["location"]
                require(row["source_ref"] == f"{loc['chapter']}.{loc['passage']}", "Vājasaneyi navigation address differs")
                if row["passage_unit"] == "numbered_mantra":
                    require(body.startswith(row["source_label"]), "Vājasaneyi source label differs")
                    body = body[len(row["source_label"]):].lstrip(" \t")
                    if row.get("source_heading_annotation"):
                        note = row["source_heading_annotation"]
                        require(body.startswith(note), "source parallel-reference annotation differs")
                        body = body[len(note):]
                body = re.sub(r"<ref\b[^>]*>.*?</ref>", "", body, flags=re.I | re.S)
                body = re.sub(r"</?(?:span|poem)\b[^>]*>", "", body, flags=re.I)
                require(row["text"] == compact(body), "Vājasaneyi source display lost or added wording")
                refs = Counter(m.group() for m in re.finditer(r"<ref\b[^>]*>.*?</ref>", row["source_text"], re.S | re.I))
                actual_refs = Counter(m["source_fragments"][0]["text"] for m in row.get("related_source_material", []) if m["classification"] == "source_editorial_note")
                require(refs == actual_refs, "explicit primary footnote was lost")

        if kind == "samaveda_lines":
            body = xml_document.find(".//" + TEI + "body")
            pattern = re.compile(r"(?<![\dA-Za-z])(\d+)[ \t]+(\d+)[ \t]+(\d+)[ \t]+(\d{2})[ \t]*(\d{2})([a-z])[ \t]+")
            expected = Counter(".".join(str(int(n)) for n in m.groups()[:5]) + m[6] for block in body for m in pattern.finditer("".join(block.itertext())))
            require(expected == Counter(r["source_ref"] for r in rows), "Sāmaveda explicit marker occurrence was dropped/duplicated")
            for part in audit["outside_primary_fragments"]:
                key, _ = fragment(part)
                source_spans[key].append((part["text_start"], part["text_end"]))
            for block in body:
                index = xml_nodes.index(block)
                partition(len("".join(block.itertext())), source_spans[("xml", index)], "Sāmaveda XML block " + str(index))
        elif kind == "paippalada_tei":
            body = xml_document.find(".//" + TEI + "body")
            parent = {c: n for n in body.iter() for c in n}
            expected_nodes = []
            for node in body.iter():
                if node.tag == TEI + "lg":
                    expected_nodes.append(node)
                elif node.tag == TEI + "l":
                    ancestor = parent.get(node)
                    within_group = False
                    while ancestor is not None:
                        within_group = within_group or ancestor.tag == TEI + "lg"
                        ancestor = parent.get(ancestor)
                    if not within_group:
                        expected_nodes.append(node)
            expected = Counter(n.get(XML_ID) for n in expected_nodes)
            require(expected == Counter(r["source_ref"] for r in rows), "Paippalāda explicit marker occurrence was dropped/duplicated")
            covered = {xml_nodes[r["source_fragments"][0]["source_element_index"]] for r in rows}
            outside_fragments = []
            for item in audit["outside_primary_blocks"]:
                part = item["fragment"]
                fragment(part)
                covered.add(xml_nodes[part["source_element_index"]])
                outside_fragments.append((part["source_element_index"], part["text"]))
            attached = Counter((m["source_fragments"][0]["source_element_index"], m["source_fragments"][0]["text"]) for _, m, _ in related if m["classification"] in {"source_head", "source_trailer", "source_note"})
            require(Counter(outside_fragments) == attached, "outside Paippalāda block is not accessible through related material")

            def covered_text(node, within=False):
                within = within or node in covered
                require(within or not (node.text or "").strip(), "unrepresented XML body text")
                for child in node:
                    covered_text(child, within)
                    require(within or not (child.tail or "").strip(), "unrepresented XML body tail")

            covered_text(body)
        else:
            for item in audit["outside_primary_regions"]:
                page, text = wiki[item["source_pageid"]]
                require(item["source_path"] == page["path"] and item["source_revid"] == page["revid"], "outside-region source locator differs")
                a, b = item["text_start"], item["text_end"]
                require(sha(text[a:b].encode("utf-8")) == item["text_sha256"], "outside-region source hash differs")
                source_spans[("wiki", page["pageid"])].append((a, b))
            if kind == "taittiriya_wiki":
                expected = Counter(m[1] for _, text in wiki.values() for m in re.finditer(r"(?m)^(\d+\.\d+\.\d+\.\d+)[ \t]*$", text))
                actual = Counter(r["source_label"] for r in rows)
                metadata_expected = Counter()
                for item in audit["recitation_metadata"]:
                    part = item["source_fragment"]
                    key, _ = fragment(part)
                    source_spans[key].append((part["text_start"], part["text_end"]))
                    actual[item["source_label"]] += 1
                    metadata_expected[(part["source_pageid"], part["text_start"], part["text_end"])] += 1
                attached = Counter((m["source_fragments"][0]["source_pageid"], m["source_fragments"][0]["text_start"], m["source_fragments"][0]["text_end"]) for _, m, _ in related if m["classification"] == "source_recitation_metadata")
                require(metadata_expected == attached, "Taittirīya zero-ending metadata was not retained accessibly")
                require(expected == actual, "Taittirīya explicit marker occurrence was dropped/duplicated")
                require(audit["recitation_metadata_occurrences"] == len(audit["recitation_metadata"]), "recitation metadata count differs")
            elif kind == "saunaka_wiki":
                expected = Counter(m[0].strip() for page, text in wiki.values() if page["role"] == "primary" for m in re.finditer(r"(?m)^=+\s*सूक्तम्\s*-\s*[^\n]+", text))
                require(expected == Counter(r["source_label"] for r in rows), "Śaunaka explicit heading occurrence was dropped/duplicated")
                for _, material, key in related:
                    if material["classification"] in {"source_book_heading", "source_trailing_heading"}:
                        part = material["source_fragments"][0]
                        source_spans[key].append((part["text_start"], part["text_end"]))
                require(audit["distinct_hymn_addresses"] == len({(r["location"]["chapter"], r["location"]["section"]) for r in rows}), "distinct hymn-address count differs")
            elif kind == "vajasaneyi_wiki":
                expected_starts = Counter()
                for page, text in wiki.values():
                    if page["role"] != "primary":
                        continue
                    commentary = re.search(r"\{\{\s*भाष्यम्", text)
                    require(commentary is not None, "Vājasaneyi commentary boundary is absent")
                    for poem in re.finditer(r"<poem[^>]*>(.*?)</poem>", text[:commentary.start()], re.S):
                        value = re.sub(r"</?span\b[^>]*>", lambda m: " " * len(m[0]), poem[1], flags=re.I)
                        offset = poem.start(1)
                        for line in value.splitlines(keepends=True):
                            marker = re.match(r"^[ \t]*(\d+[ \t]*\.[ \t]*\d+|\d+(?=[ \t]*(?:\r?\n)?$))", line)
                            if marker:
                                expected_starts[(page["pageid"], offset + marker.start(1))] += 1
                            offset += len(line)
                actual_starts = Counter((r["source_fragments"][0]["source_pageid"], r["source_fragments"][0]["text_start"]) for r in rows if r["passage_unit"] == "numbered_mantra")
                require(expected_starts == actual_starts, "Vājasaneyi explicit numeric heading occurrence was dropped/duplicated")
                for _, material, key in related:
                    if material["classification"] == "source_chapter_heading":
                        part = material["source_fragments"][0]
                        source_spans[key].append((part["text_start"], part["text_end"]))
                recovered = {(r["source_ref"], r["source_label"]) for r in rows if r["source_ref_status"] == "chapter_from_page_context"}
                require(recovered == {("10.10", "10"), ("13.27", "27"), ("39.5", "5")}, "declared contextual addresses differ")
                require(all(r.get("source_warnings") for r in rows if r["source_ref_status"] == "chapter_from_page_context"), "contextual address lacks warning")
            for page_id, (page, text) in wiki.items():
                partition(len(text), source_spans[("wiki", page_id)], page["title"])

        counts = {"source_records": len(rows), "local_files": len(files),
                  "passages_with_warnings": sum(bool(r.get("source_warnings")) for r in rows),
                  "private_use_affected_passages": sum(any("\ue000" <= c <= "\uf8ff" for c in r["source_text"]) for r in rows),
                  "explicit_primary_marker_occurrences": audit["explicit_primary_marker_occurrences"]}
        require(counts["private_use_affected_passages"] == audit["passages_with_private_use_codepoints"], "private-use passage count differs")
        require(counts["source_records"] == counts["explicit_primary_marker_occurrences"], "primary occurrence accounting differs")
        result[witness["work_id"]] = counts
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    print(json.dumps(validate_samhitas(args.root), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
