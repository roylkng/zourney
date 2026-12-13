#!/usr/bin/env python3
"""Offline, loss-audited imports of explicitly identified Upanishad witnesses.

This importer never changes acquired bytes or reading states. It keeps every
character of the inspected TEI body or Wikisource revision in a partition audit.
Numbered passages, source markup, invocations, commentary and uncertain repeated
versions are separate. A source-record count is not a canonical verse count.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def localname(node):
    return node.tag.rsplit("}", 1)[-1]


def tei_projection(body):
    """Return all source character data, plus offsets of every XML element.

Both branches of TEI choice are retained in this audit projection. A separate
documented diplomatic rendering chooses orig, so alternatives never become a
spurious Sanskrit word in the displayed text.
"""
    pieces, spans, offset = [], {}, 0

    def visit(node):
        nonlocal offset
        start = offset
        if node.text:
            pieces.append(node.text)
            offset += len(node.text)
        for child in node:
            visit(child)
            if child.tail:
                pieces.append(child.tail)
                offset += len(child.tail)
        spans[node] = (start, offset)

    visit(body)
    return "".join(pieces), spans


def tei_reading(node, choice="orig"):
    if localname(node) == "choice":
        selected = next((c for c in node if localname(c) == choice), None)
        if selected is None:
            raise ValueError(f"TEI choice has no {choice} branch")
        return tei_reading(selected, choice)
    value = node.text or ""
    for child in node:
        value += tei_reading(child, choice) + (child.tail or "")
    return value


def wiki_display(value):
    """Remove only documented presentation markup, retaining Sanskrit spelling."""
    value = re.sub(r"<!--.*?-->", "", value, flags=re.S)
    value = re.sub(r"</?(?:poem|span|div|center|big|small)\b[^>]*>", "", value, flags=re.I)
    value = re.sub(r"<br\s*/?>", "\n", value, flags=re.I)
    value = re.sub(r"^\s*:+", "", value, flags=re.M)
    value = re.sub(r"'{2,5}", "", value)
    # References and templates are not silently evaluated into a primary text.
    if re.search(r"<ref\b|\{\{", value, re.I):
        raise ValueError("Selected primary span contains an unseparated reference/template")
    return " ".join(html.unescape(value).split())


def partition(source, selected, outside_kind):
    result, cursor = [], 0
    for span in sorted(selected, key=lambda x: (x["start"], x["end"])):
        if not 0 <= cursor <= span["start"] < span["end"] <= len(source):
            raise ValueError("Selected spans overlap, are empty, or leave source bounds")
        if cursor < span["start"]:
            result.append({"start": cursor, "end": span["start"], "kind": outside_kind,
                           "source_text": source[cursor:span["start"]]})
        result.append({**span, "source_text": source[span["start"]:span["end"]]})
        cursor = span["end"]
    if cursor < len(source):
        result.append({"start": cursor, "end": len(source), "kind": outside_kind,
                       "source_text": source[cursor:]})
    if "".join(x["source_text"] for x in result) != source:
        raise ValueError("Source character reconstruction failed")
    return result


def common_record(witness, source_text, identifier, reference, location, source_ref):
    return {
        "id": identifier, "work_id": witness["work_id"], "source_id": witness["source_id"],
        "source_ref": source_ref, "source_label": source_ref,
        "reference": reference, "location": location,
        "source_path": witness["path"], "source_url": witness["url"],
        "source_sha256": witness["sha256"], "source_text": source_text,
        "text_type": "primary", "language": "sa", "script": witness.get("script", "Latn"),
        "license": witness["license"], "license_url": witness["license_url"],
        "source_notes": ["Source acquisition and segmentation do not constitute translation, reading completion, or independent textual review."],
    }


def normalize_tei(witness, raw):
    tree = ET.fromstring(raw)
    body = tree.find(".//t:body", NS)
    elements = list(body.iter())
    indices = {node: index for index, node in enumerate(elements)}
    source, bounds = tei_projection(body)
    spec = witness["normalization"]
    method = spec["method"]
    selections = []

    if method == "tei-bold-markers":
        marker = re.compile(spec["marker_pattern"])
        for node in elements:
            if node.get("rend") == "bold":
                matches = marker.findall("".join(node.itertext()))
                if matches:
                    if len(matches) != 1:
                        raise ValueError("Ambiguous primary marker in bold node")
                    selections.append((node, matches[0], "numbered_primary"))
        if len(marker.findall(source)) != len(selections):
            raise ValueError("A primary marker lies outside selected nodes")
    elif method == "tei-marker-blocks":
        marker = re.compile(spec["marker_pattern"])
        parent = {c: n for n in elements for c in n}
        for node in elements:
            if localname(node) not in {"p", "lg", "l"}:
                continue
            if localname(node) == "l" and localname(parent.get(node, body)) == "lg":
                continue
            matches = marker.findall("".join(node.itertext()))
            if matches:
                if len(matches) != 1:
                    raise ValueError("Marker block has more than one address")
                selections.append((node, matches[0], "numbered_primary"))
        if len(marker.findall(source)) != len(selections):
            raise ValueError("A primary marker was omitted or duplicated")
    elif method == "tei-xml-ids":
        for node in elements:
            if node.get(XML_ID, "").startswith(spec["xml_id_prefix"]):
                selections.append((node, node.get(XML_ID), "numbered_primary"))
    elif method == "tei-mandukya-interleaved":
        state = None
        blocks = list(body)
        for i, node in enumerate(blocks):
            text = "".join(node.itertext())
            if text.strip() in {"Māṇḍūkya Upaniṣad", "Māṇḍūkya Kārikā"}:
                state = "upanishad" if "Upaniṣad" in text else "karika"
                continue
            match = re.match(r"\s*Verse (\d+)\b", text)
            if state == "upanishad" and match:
                selections.append((node, "MandUp_" + match.group(1), "numbered_primary"))
    elif method == "tei-kaivalya-blocks":
        parent = {c: n for n in elements for c in n}
        blocks = [n for n in elements if localname(n) in {"p", "lg", "l"}
                  and localname(parent.get(n, body)) != "lg"]
        for node in blocks:
            text = "".join(node.itertext())
            match = re.search(r"\|\|(\d+\*?)\|\|\s*$", text)
            if match:
                selections.append((node, "KaivUp_" + match.group(1), "numbered_primary"))
            elif text.startswith("yaḥ śatarūdrīyam"):
                selections.append((node, "KaivUp_unnumbered_after_23star", "unnumbered_primary_prose"))
    else:
        raise ValueError(f"Unknown TEI method: {method}")

    if len(selections) != spec["expected_records"]:
        raise ValueError(f"{witness['source_id']}: expected {spec['expected_records']} records, got {len(selections)}")
    rows, selected_spans = [], []
    for ordinal, (node, label, kind) in enumerate(selections, 1):
        start, end = bounds[node]
        source_text = source[start:end]
        number_string = label.split("_", 1)[-1]
        numbers = [int(n) for n in re.findall(r"\d+", number_string)]
        address = ".".join(f"{n:02}" for n in numbers) or f"{ordinal:03}"
        if "unnumbered" in label:
            address = "unnumbered.after-23star"
        elif label.endswith("*"):
            address += ".star"
        identifier = spec["id_prefix"] + "." + address
        location = {"chapter": numbers[0] if len(numbers) > 1 else 1,
                    "section": numbers[1] if len(numbers) > 2 else numbers[0] if len(numbers) > 1 else 1,
                    "passage": numbers[-1] if numbers else ordinal}
        row = common_record(witness, source_text, identifier,
                            witness["display_name"] + " " + number_string, location, label)
        row.update(source_ref_status="explicit_source_marker" if method != "tei-xml-ids" else "explicit_xml_id",
                   source_body_element_index=indices[node], source_span={"start": start, "end": end},
                   source_record_kind=kind)
        display = tei_reading(node, "orig")
        if method == "tei-mandukya-interleaved":
            display = re.sub(r"^\s*Verse \d+\s*", "", display)
        elif method in {"tei-bold-markers", "tei-marker-blocks"}:
            display = re.sub(rf"{re.escape(label)}\s*(?://|\|\|)?\s*$", "", display)
        row["text"] = " ".join(display.split())
        choices = node.findall(".//t:choice", NS)
        if choices:
            row["source_choices"] = [{"source_body_element_index": indices[c],
                                      "original": tei_reading(c, "orig"),
                                      "regularized": tei_reading(c, "reg")} for c in choices]
            row["regularized_text"] = " ".join(tei_reading(node, "reg").split())
            row["source_notes"].append("The main display selects the TEI orig branch. The reg branch is an explicitly separate editorial reading. All accents and choices remain in the acquired XML and partition audit.")
        if witness.get("notes"):
            row["source_notes"].extend(witness["notes"])
        rows.append(row)
        selected_spans.append({"start": start, "end": end, "kind": kind, "record_id": identifier})
    outside = "commentary_editorial_and_unnumbered_source_material" if "comm" in witness["path"] else "unnumbered_or_separately_identified_source_material"
    audit = {"source_chars": len(source), "source_projection_sha256": digest(source.encode()),
             "source_projection": "all_TEI_body_character_data_including_both_choice_branches",
             "source_partition": partition(source, selected_spans, outside)}
    if method == "tei-mandukya-interleaved":
        audit["separation_note"] = "Twelve Upanishad passages are selected only while the explicit Upaniṣad heading is active. Twenty-nine Kārikā verses and all śāntipāṭha wording remain in the complementary source spans. The Kārikā is not silently attributed to the Upanishad."
        state, karika_labels = None, []
        for node in list(body):
            text = "".join(node.itertext())
            if text.strip() == "Māṇḍūkya Kārikā":
                state = "karika"
            elif text.strip() == "Māṇḍūkya Upaniṣad":
                state = "upanishad"
            else:
                m = re.match(r"\s*Verse (\d+)\b", text)
                if state == "karika" and m:
                    karika_labels.append(int(m.group(1)))
        if karika_labels != list(range(1, 30)):
            raise ValueError("Māṇḍūkya Kārikā separation differs")
        audit["separate_karika_verse_labels"] = karika_labels
    return rows, audit


def wiki_source(witness, raw):
    data = json.loads(raw)
    page = data["query"]["pages"][str(witness["page_id"])]
    revision = page["revisions"][0]
    if revision["revid"] != witness["revision_id"]:
        raise ValueError("Pinned Wikisource revision differs")
    return revision["slots"]["main"]["*"]


def normalize_wiki(witness, raw):
    source = wiki_source(witness, raw)
    spec = witness["normalization"]
    method = spec["method"]
    spans = []
    marker = re.compile(r"॥\s*([०-९0-9]+(?:\.[०-९0-9]+)*)\s*॥")
    if method == "wiki-kena":
        heads = list(re.finditer(r"==\s*(प्रथमः|द्वितीयः|तृतीयः|चतुर्थः) खण्डः\s*==", source))
        if len(heads) != 4:
            raise ValueError("Kena section headings differ")
        ranges = [(i + 1, h.end(), heads[i + 1].start() if i + 1 < len(heads) else len(source))
                  for i, h in enumerate(heads)]
    elif method == "wiki-mundaka":
        heads = list(re.finditer(r"॥\s*(प्रथममुण्डके|द्वितीय\s*मुण्डके|तृतीय\s*मुण्डके)\s+(प्रथमः|द्वितीयः)\s+खण्डः\s*॥", source))
        if len(heads) != 6:
            raise ValueError("Mundaka section headings differ")
        ranges = [(i + 1, h.end(), heads[i + 1].start() if i + 1 < len(heads) else len(source))
                  for i, h in enumerate(heads)]
    elif method == "wiki-kausitaki":
        heads = list(re.finditer(r"॥\s*(?:प्रथम|द्वितीय|तृतीय|चतुर्थ)[^॥\n]{0,20}ध्यायः\s*॥", source))
        anchors = ["चित्रो ह वै", "प्राणो ब्रह्मेति", "प्रतर्दनो ह दैवोदासिर", "अथ गार्ग्यो ह वै"]
        if len(heads) != 4:
            raise ValueError("Kausitaki chapter headings differ")
        ranges = [(i + 1, source.index(anchors[i], h.end()), heads[i + 1].start() if i + 1 < len(heads) else len(source))
                  for i, h in enumerate(heads)]
    elif method == "wiki-prasna-part":
        start = source.index(spec["first_text_anchor"])
        ranges = [(spec["chapter"], start, len(source))]
    elif method == "wiki-poem-blocks":
        for i, match in enumerate(re.finditer(r"<poem\b[^>]*>(.*?)</poem>", source, re.S), 1):
            numbers = [spec["chapter"], i] if spec.get("chapter") else [i]
            spans.append((match.start(1), match.end(1), numbers, f"source-poem-block-{i}", "source_work_text_block"))
        ranges = []
    elif method == "wiki-section-block":
        heading = spec["section_heading"]
        start = source.index(heading) + len(heading)
        next_heading = re.search(r"^==[^\n]*==\s*$", source[start:], re.M)
        end = start + next_heading.start() if next_heading else len(source)
        spans.append((start, end, [spec["source_section_number"]], f"source-section-{spec['source_section_number']}", "source_scoped_work_block"))
        ranges = []
    elif method == "wiki-maitri-occurrences":
        starts = [m.start() for m in re.finditer("ॐ बृहद्रथो ह वै", source)]
        closes = list(re.finditer(r"इति मैत्रायण्युपनिषत्समाप्ता\s*॥", source))
        if len(starts) != 3 or len(closes) != 3:
            raise ValueError("Maitri repeated source occurrence inventory differs")
        for i, (start, close) in enumerate(zip(starts, closes), 1):
            spans.append((start, close.end(), [i], f"source-occurrence-{i}", "unresolved_complete_text_occurrence"))
        ranges = []
    else:
        raise ValueError(f"Unknown Wikisource method: {method}")
    recovered_ids = set()
    for chapter, start, end in ranges:
        cursor = start
        for m in marker.finditer(source, start, end):
            raw_label = m.group(1)
            numbers = [int(x) for x in raw_label.translate(DEV_DIGITS).split(".")]
            if method == "wiki-prasna-part" and spec.get("recover_unlabelled_four") and numbers == [5]:
                boundary = source.index("पायूपस्थेऽपानं", cursor, m.start())
                spans.append((cursor, boundary, [chapter, 4], "unlabelled_between_3_and_5", "numbered_primary"))
                recovered_ids.add((chapter, 4))
                cursor = boundary
            if method != "wiki-mundaka":
                if len(numbers) != 1:
                    raise ValueError("Unexpected multi-part marker in locally numbered section")
                numbers = [chapter, numbers[0]]
            spans.append((cursor, m.end(), numbers, raw_label, "numbered_primary"))
            cursor = m.end()
    if len(spans) != spec["expected_records"]:
        raise ValueError(f"{witness['source_id']}: expected {spec['expected_records']} records, got {len(spans)}")
    rows, selected = [], []
    for start, end, numbers, label, kind in spans:
        identifier = spec["id_prefix"] + "." + ".".join(f"{n:02}" for n in numbers)
        raw_text = source[start:end]
        references = list(re.finditer(r"<ref\b[^>]*>.*?</ref\s*>|<ref\b[^>]*/\s*>|-----Page-+[०-९0-9]+--", raw_text, re.S | re.I))
        display_source = raw_text
        for ref in reversed(references):
            display_source = display_source[:ref.start()] + display_source[ref.end():]
        row = common_record(witness, raw_text, identifier,
                            witness["display_name"] + " " + ".".join(map(str, numbers)),
                            {"chapter": numbers[0], "section": numbers[1] if len(numbers) > 2 else numbers[0],
                             "passage": numbers[-1]}, label)
        row.update(text=wiki_display(display_source), source_ref_status="explicit_source_number" if kind == "numbered_primary" else "project_source_occurrence",
                   source_revision_id=witness["revision_id"], source_page_id=witness["page_id"],
                   source_span={"start": start, "end": end}, source_record_kind=kind,
                   edition_status="edition_unverified")
        row["source_notes"].append("Pinned community transcription. The underlying printed edition and recension have not been independently established. Source spelling and numbering are preserved, including apparent errors.")
        row["source_notes"].extend(witness.get("notes", []))
        if tuple(numbers) in recovered_ids:
            row["source_ref_status"] = "editorial_address_recovered_from_sequence_and_parallel"
            row["source_warnings"] = ["This community page includes the wording of Praśna3.4 but omits its ending numeral. The source paragraph between numbered3 and5 is preserved and assigned3.4 by received sequence and the separately acquired GRETIL parallel. No missing numeral is inserted into source_text."]
        if method == "wiki-maitri-occurrences":
            row["witness_occurrence"] = numbers[0]
            row["source_warnings"] = ["This page contains three successive versions of the seven-prapāṭhaka text with divergent segmentation. This record preserves one source occurrence. The occurrences are not one continuous edition and are not counted as separate canonical verses."]
        if references:
            row["source_annotations"] = [
                {"kind": "source_editorial_inset_not_primary_text", "start": start + ref.start(),
                 "end": start + ref.end(), "source_text": ref.group(0)} for ref in references]
            row["primary_source_text"] = display_source
            row["source_notes"].append("Embedded community reference markup or explicit page-break markers are retained verbatim in source_annotations and in the reconstruction audit. Their words are excluded from the primary text display.")
        rows.append(row)
        cursor = start
        for ref in references:
            ref_start, ref_end = start + ref.start(), start + ref.end()
            if cursor < ref_start:
                selected.append({"start": cursor, "end": ref_start, "kind": kind, "record_id": identifier})
            selected.append({"start": ref_start, "end": ref_end, "kind": "source_editorial_inset_not_primary_text", "record_id": identifier})
            cursor = ref_end
        if cursor < end:
            selected.append({"start": cursor, "end": end, "kind": kind, "record_id": identifier})
    return rows, {"source_chars": len(source), "source_projection_sha256": digest(source.encode()),
                  "source_projection": "exact_pinned_revision_wikitext",
                  "source_partition": partition(source, selected, "source_markup_headings_invocations_colophons_and_other_unnumbered_material")}


def parse_witness(witness):
    raw = (ROOT / witness["path"]).read_bytes()
    if digest(raw) != witness["sha256"] or len(raw) != witness["bytes"]:
        raise ValueError(f"Acquired source bytes changed: {witness['path']}")
    if not witness.get("normalization"):
        return [], {"state": witness["coverage_state"], "note": "Exact acquired source retained. No automatic primary-text segmentation, translation, or reading completion is asserted."}
    if witness["normalization"]["method"].startswith("tei-"):
        rows, audit = normalize_tei(witness, raw)
    else:
        rows, audit = normalize_wiki(witness, raw)
    if len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate source record identifier")
    return rows, {**audit, "state": "source_spans_verified_edition_review_pending",
                  "record_count": len(rows), "record_kind_counts": dict(Counter(r["source_record_kind"] for r in rows)),
                  "source_labels": [r["source_ref"] for r in rows], "reading_count": 0,
                  "independent_human_review_count": 0}


def main():
    manifest = json.loads((ROOT / "data/upanishad-witnesses.json").read_text())
    audits, outputs = [], {}
    for witness in manifest["witnesses"]:
        records, audit = parse_witness(witness)
        audits.append({"source_id": witness["source_id"], "work_id": witness["work_id"],
                       "source_path": witness["path"], "source_sha256": witness["sha256"], **audit})
        if witness.get("normalization"):
            output = witness["normalization"]["output_path"]
            outputs.setdefault(output, []).extend(records)
            print(f"{witness['source_id']}: {len(records)} source records")
    for relative, records in outputs.items():
        (ROOT / relative).write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records))
    (ROOT / "data/upanishad-import-audit.json").write_text(json.dumps(
        {"schema_version": 1, "as_of": "2026-12-13", "witnesses": audits}, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
