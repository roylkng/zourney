#!/usr/bin/env python3
"""Acquire pinned Saṃhitā witnesses and preserve their labelled source units.

No correction, accent conversion, deduplication, or reading completion occurs.
The manifest distinguishes publisher licence evidence from edition verification.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import html
import json
from pathlib import Path
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from xml.parsers import expat

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
API = "https://sa.wikisource.org/w/api.php"
CC_BY_SA = "https://creativecommons.org/licenses/by-sa/4.0/"
CC_BY_NC_SA = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
DEVANAGARI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def whitespace(text):
    return " ".join(text.split())


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "ZourneyStudy/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code not in {429, 503} or attempt == 2:
                raise
            delay = int(error.headers.get("Retry-After", "30"))
            if delay > 60:
                raise RuntimeError(f"Source requests a pause of {delay} seconds. Resume acquisition later.") from error
            print(f"Source requested retry. Waiting {delay} seconds.", flush=True)
            time.sleep(max(delay, 1))
    raise AssertionError("Unreachable retrieval state")


def api_url(parameters):
    return API + "?" + urllib.parse.urlencode({"action": "query", "format": "json", **parameters})


def acquire(root=ROOT):
    """Resolve current revision IDs once, then save exact pinned API responses."""
    manifest_path = root / "data/samhita-witnesses.json"
    if manifest_path.exists():
        raise ValueError("Manifest already exists. Acquisition never silently refreshes pinned witnesses.")
    stamp = datetime.now(timezone.utc).isoformat()
    witnesses = []
    for filename, source_id, work_id, label, kind in [
        ("sa_sAmavedasaMhitA.xml", "gretil-samaveda-kauthuma", "samaveda-samhita-kauthuma", "Sāmaveda, Kauthuma", "samaveda_lines"),
        ("sa_paippalAdasaMhitA.xml", "gretil-atharvaveda-paippalada", "atharvaveda-samhita-paippalada", "Atharvaveda, Paippalāda", "paippalada_tei"),
    ]:
        relative = "corpus/vendor/gretil/" + filename
        path = root / relative
        url = "https://gretil.sub.uni-goettingen.de/gretil/corpustei/" + filename
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(fetch(url))
        raw = path.read_bytes()
        document = ET.fromstring(raw)
        if not any(n.get("target") == CC_BY_NC_SA for n in document.findall(".//t:licence", NS)):
            raise ValueError("Expected publisher licence is absent: " + filename)
        file = {"path": relative, "sha256": digest(raw), "bytes": len(raw), "url": url}
        witnesses.append({
            "source_id": source_id, "work_id": work_id, "label": label,
            "format": "tei_xml", "path": relative, "sha256": file["sha256"],
            "url": url, "local_files": [file], "retrieved_at": stamp,
            "license": "CC-BY-NC-SA-4.0", "license_url": CC_BY_NC_SA,
            "attribution": [whitespace("".join(n.itertext())) for n in document.findall(".//t:titleStmt/t:respStmt", NS)],
            "edition_statements": [whitespace("".join(n.itertext())) for n in document.findall(".//t:sourceDesc", NS)],
            "rights_evidence": [{"path": relative, "selector": "teiHeader/fileDesc/publicationStmt/availability/licence", "statement": "Current official TEI explicitly declares CC BY-NC-SA 4.0."}],
            "source_rights_statements": ["".join(n.itertext()) for n in document.findall(".//t:availability", NS)] + ["".join(n.itertext()) for n in document.findall(".//t:note[@type='legacyheader']", NS)],
            "normalization": {"kind": kind}, "integration_status": "source_normalization_pending",
            "reading_status": "unstarted", "independently_reviewed": False,
        })
    witnesses[0]["rights_notes"] = [
        "The current publicationStmt declares CC BY-NC-SA 4.0. The legacyheader also preserves Anshuman Pandey's 1998 academic-only, no-modification and consent-for-publication notice. Both are retained. The apparent conflict needs publisher clarification before treating this as an unqualified redistribution grant."
    ]
    witnesses[0]["edition_notes"] = [
        "The source names Kauthuma śākhā and calls the 1998 file complete, but does not name its underlying printed edition.",
        "The source warns that its encoding emulates Nagari and word boundaries are not always spaced."
    ]
    witnesses[1]["edition_notes"] = [
        "The 2020-02-10 version covers all twenty kāṇḍas with heterogeneous editorial bases. Frontmatter specifies the basis and unincorporated editions for each kāṇḍa.",
        "Pāda-like prose segmentation is explicitly described as arbitrary in many places. Editorial corrections, corruptions, ellipses and notes remain source features, not project emendations."
    ]
    requested = [
        ("wikisource-vajasaneyi-madhyandina", "vajasaneyi-samhita-madhyandina", "Vājasaneyi, Mādhyaṃdina", "vajasaneyi_wiki", [
            "शुक्लयजुर्वेदः", "शुक्लयजुर्वेदः/प्राक्कथनम्, विषयानुक्रमणिका च",
            *["शुक्लयजुर्वेदः/अध्यायः " + f"{i:02}".translate(str.maketrans("0123456789", "०१२३४५६७८९")) for i in range(1, 41)]
        ]),
        ("wikisource-taittiriya-accented", "taittiriya-samhita", "Taittirīya, accented community transcription", "taittiriya_wiki", ["तैत्तिरीयसंहिता-१-४", "तैत्तिरीयसंहिता-५-७"]),
        ("wikisource-atharvaveda-saunaka-accented", "atharvaveda-samhita-saunaka", "Atharvaveda, Śaunaka, accented community transcription", "saunaka_wiki", ["शौनकसंहिता (सस्वरा)", "अथर्ववेदः"]),
    ]
    vendor = root / "corpus/vendor/wikisource/samhitas"
    vendor.mkdir(parents=True, exist_ok=True)
    rights_url = api_url({"meta": "siteinfo", "siprop": "rightsinfo"})
    rights_path = vendor / "siteinfo-rights.json"
    rights = rights_path.read_bytes() if rights_path.exists() else fetch(rights_url)
    if not rights_path.exists():
        rights_path.write_bytes(rights)
    rights_file = {"path": str(rights_path.relative_to(root)), "url": rights_url, "sha256": digest(rights), "bytes": len(rights)}
    info = json.loads(rights)["query"]["rightsinfo"]
    if not info.get("url", "").startswith(CC_BY_SA):
        raise ValueError("Wikisource site licence differs")
    for source_id, work_id, label, kind, titles in requested:
        pages, files = [], []
        for offset in range(0, len(titles), 10):
            latest_url = api_url({"prop": "revisions", "rvprop": "ids", "titles": "|".join(titles[offset:offset + 10])})
            latest_path = vendor / (source_id.removeprefix("wikisource-") + f"-revision-index-{offset // 10 + 1:02}.json")
            if not latest_path.exists():
                latest_path.write_bytes(fetch(latest_url))
            latest_raw = latest_path.read_bytes()
            latest = json.loads(latest_raw)
            files.append({"path": str(latest_path.relative_to(root)), "url": latest_url,
                          "sha256": digest(latest_raw), "bytes": len(latest_raw), "role": "revision_resolution_evidence"})
            latest_pages = latest["query"]["pages"]
            if any("missing" in p for p in latest_pages.values()):
                raise ValueError("Missing requested source page")
            revisions = sorted(p["revisions"][0]["revid"] for p in latest_pages.values())
            url = api_url({"prop": "revisions", "rvslots": "main", "rvprop": "ids|timestamp|content|sha1", "revids": "|".join(map(str, revisions))})
            path = vendor / (source_id.removeprefix("wikisource-") + f"-{offset // 10 + 1:02}.json")
            raw = path.read_bytes() if path.exists() else fetch(url)
            if not path.exists():
                path.write_bytes(raw)
            file = {"path": str(path.relative_to(root)), "url": url, "sha256": digest(raw), "bytes": len(raw)}
            files.append(file)
            for key, page in json.loads(raw)["query"]["pages"].items():
                revision = page["revisions"][0]
                text = revision["slots"]["main"]["*"]
                contrary = re.search(r"TITUS|No parts of this document may be republished|without prior permission|not to be copied", text, re.I)
                if contrary:
                    raise ValueError(f"Source-specific restriction must be inspected: {page['title']} / {contrary.group()}")
                role = "primary"
                if page["title"] in {"शुक्लयजुर्वेदः", "शुक्लयजुर्वेदः/प्राक्कथनम्, विषयानुक्रमणिका च", "अथर्ववेदः"}:
                    role = "context"
                pages.append({
                    "path": file["path"], "sha256": file["sha256"], "pageid": page["pageid"],
                    "title": page["title"], "revid": revision["revid"], "timestamp": revision["timestamp"],
                    "mediawiki_sha1": revision["sha1"], "content_sha256": digest(text.encode("utf-8")),
                    "url": "https://sa.wikisource.org/w/index.php?oldid=" + str(revision["revid"]),
                    "history_url": "https://sa.wikisource.org/w/index.php?" + urllib.parse.urlencode({"title": page["title"], "action": "history"}),
                    "json_pointer": f"/query/pages/{key}/revisions/0/slots/main/*", "role": role,
                })
        pages.sort(key=lambda p: titles.index(p["title"]))
        witnesses.append({
            "source_id": source_id, "work_id": work_id, "label": label, "format": "mediawiki_api",
            "url": pages[0]["url"], "path": pages[0]["path"], "sha256": pages[0]["sha256"],
            "local_files": [*files, rights_file], "pages": pages, "retrieved_at": stamp,
            "license": "CC-BY-SA-4.0", "license_url": CC_BY_SA,
            "rights_evidence": [{**rights_file, "statement": "The site API declares CC BY-SA 4.0. Exact revision and contributor-history links retain attribution. This does not certify the underlying edition."}],
            "attribution": ["Sanskrit Wikisource contributors. See the pinned revision and page history for each source page."],
            "edition_status": "community_transcription_underlying_edition_not_collated",
            "edition_notes": ["Page content is preserved as a witness. No new transliteration, accent repair or correction is asserted."],
            "normalization": {"kind": kind}, "integration_status": "source_normalization_pending",
            "reading_status": "unstarted", "independently_reviewed": False,
        })
        print(f"Pinned {source_id}: {len(pages)} page revisions", flush=True)
    manifest = {
        "schema_version": 1, "retrieved_at": stamp, "witnesses": witnesses,
        "excluded_candidates": [{
            "work_id": "taittiriya-samhita", "url": "https://sa.wikisource.org/wiki/तैत्तिरीयसंहिता(विस्वरः)",
            "reason": "The unaccented transcription's colophon says copied from TITUS and prohibits republication without permission. It was inspected outside the repository and is not redistributed here.",
            "evidence_page": "https://sa.wikisource.org/w/index.php?oldid=324607",
        }, {
            "work_id": "atharvaveda-samhita-saunaka", "url": "https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/avs_acu.htm",
            "reason": "Legacy GRETIL HTML refers usage terms back to the source file without an explicit current CC grant. The original was not imported for redistribution.",
        }],
        "catalogue_limits": [
            "These are selected surviving witnesses. No equivalence to all Vedic recensions, every lost śākhā, or completed reading is claimed.",
            "GRETIL's official index currently lists no converted Taittirīya or Vājasaneyi files. The referenced TITUS downloads have separate restrictions."
        ],
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def local_name(node):
    return node.tag.rsplit("}", 1)[-1]


def xml_source(root, witness):
    raw = (root / witness["path"]).read_bytes()
    if digest(raw) != witness["sha256"]:
        raise ValueError("Source bytes changed: " + witness["path"])
    document = ET.fromstring(raw)
    elements = list(document.iter())
    spans, stack = [], []
    parser = expat.ParserCreate()

    def start(name, attrs):
        item = {"source_byte_start": parser.CurrentByteIndex,
                "source_line_start": parser.CurrentLineNumber}
        spans.append(item)
        stack.append(item)

    def end(name):
        item = stack.pop()
        pos = parser.CurrentByteIndex
        item["source_byte_end"] = raw.index(b">", pos) + 1 if raw[pos:pos + 2] == b"</" else pos
        item["source_line_end"] = parser.CurrentLineNumber

    parser.StartElementHandler, parser.EndElementHandler = start, end
    parser.Parse(raw, True)
    if len(elements) != len(spans):
        raise ValueError("XML parser element inventories differ")
    paths = {document: "/" + local_name(document) + "[1]"}
    for node in elements:
        counts = Counter()
        for child in node:
            tag = local_name(child)
            counts[tag] += 1
            paths[child] = paths[node] + f"/{tag}[{counts[tag]}]"
    metadata = {node: {**span, "source_element_index": i, "xpath": paths[node]}
                for i, (node, span) in enumerate(zip(elements, spans))}
    return document, metadata


def xml_fragment(node, metadata, start=0, end=None):
    text = "".join(node.itertext())
    end = len(text) if end is None else end
    if not 0 <= start <= end <= len(text):
        raise ValueError("Invalid XML text range")
    return {"format": "tei_xml", **metadata[node], "text_start": start, "text_end": end,
            "text": text[start:end]}


def flattened_ranges(node):
    chunks, positions, size = [], {}, 0

    def visit(current):
        nonlocal size
        start = size
        if current.text:
            chunks.append(current.text)
            size += len(current.text)
        for child in current:
            visit(child)
            if child.tail:
                chunks.append(child.tail)
                size += len(child.tail)
        positions[current] = (start, size)

    visit(node)
    text = "".join(chunks)
    if text != "".join(node.itertext()):
        raise ValueError("Flattened XML text differs")
    return text, positions


def common_record(witness, ident, reference, source_ref, source_label, location, unit,
                  source_text, text, fragments, *, script="Latn", source_url=None):
    chapter, section = location["chapter"], location["section"]
    record = {
        "id": ident, "work_id": witness["work_id"], "source_id": witness["source_id"],
        "reference": reference, "source_ref": source_ref, "source_label": source_label,
        "source_ref_status": "explicit_source_label", "location": location,
        "passage_unit": unit, "text_type": "primary", "language": "sa", "script": script,
        "source_text": source_text, "text": text, "source_fragments": fragments,
        "source_path": witness["path"], "source_sha256": witness["sha256"],
        "source_url": source_url or witness["url"], "license": witness["license"],
        "license_url": witness["license_url"], "reading_status": "unstarted",
        "independently_reviewed": False,
        "group": f"{witness['work_id']}.{chapter:02}.{section:03}",
        "group_label": f"Section {chapter}.{section}",
        "navigation": {"book": str(chapter), "section": str(section),
                       "book_label": f"Book {chapter}", "group_label": f"Section {chapter}.{section}"},
        "source_notes": ["This is a source-preserving transcription record, not a completed reading or independently collated edition."],
    }
    if witness["format"] == "mediawiki_api":
        record["source_notes"].append("Community transcription. The underlying edition has not been independently collated. Exact revision and contributor history are recorded in the witness manifest.")
    return record


def attach(record, fragment, classification, note):
    record.setdefault("related_source_material", []).append({
        "classification": classification, "text": whitespace(fragment["text"]),
        "source_fragments": [fragment], "note": note,
    })


def finish_audit(witness, records, **fields):
    pua = Counter(c for row in records for c in row["source_text"] if "\ue000" <= c <= "\uf8ff")
    return {
        "source_id": witness["source_id"], "work_id": witness["work_id"],
        "source_records": len(records), "passage_units": dict(Counter(r["passage_unit"] for r in records)),
        "records_by_book": dict(sorted(Counter(r["location"]["chapter"] for r in records).items())),
        "passages_with_source_warnings": sum(bool(r.get("source_warnings")) for r in records),
        "related_material_items": sum(len(r.get("related_source_material", [])) for r in records),
        "private_use_codepoints": {f"U+{ord(c):04X}": n for c, n in sorted(pua.items())},
        "passages_with_private_use_codepoints": sum(any("\ue000" <= c <= "\uf8ff" for c in r["source_text"]) for r in records),
        "source_capture": "complete_bytes_of_selected_witness",
        "textual_completeness": "independent_collation_pending",
        "reading_status": "unstarted", "independently_reviewed": False, **fields,
    }


def numeric_gaps(records, prefix_fields, final_field):
    groups = defaultdict(set)
    for row in records:
        location = row["location"]
        groups[tuple(location[k] for k in prefix_fields)].add(location[final_field])
    result = []
    for prefix, values in sorted(groups.items()):
        positive = {v for v in values if v > 0}
        if not positive:
            continue
        missing = sorted(set(range(1, max(positive) + 1)) - positive)
        if missing:
            result.append({"group": list(prefix), "missing_numbers": missing,
                           "interpretation": "Source-numbering gap only. It does not establish absent wording."})
    return result


SAMA_MARKER = re.compile(r"(?m)^[ \t]*(?:rm[ \t]+)?(\d+)[ \t]+(\d+)[ \t]+(\d+)[ \t]+(\d{2})[ \t]*(\d{2})([a-z])[ \t]+([^\n]*)")


def import_samaveda(root, witness):
    document, metadata = xml_source(root, witness)
    body = document.find(".//t:body", NS)
    blocks = list(body)
    if any(local_name(b) != "p" for b in blocks):
        raise ValueError("Sāmaveda block structure changed")
    records, outside, occurrences, pending = [], [], Counter(), []
    running_numbers, terminal_anomalies = Counter(), []
    for block in blocks:
        source_text = "".join(block.itertext())
        cursor = 0
        for marker in SAMA_MARKER.finditer(source_text):
            if marker.start() > cursor:
                fragment = xml_fragment(block, metadata, cursor, marker.start())
                pending.append(fragment)
                outside.append(fragment)
            numbers = list(map(int, marker.groups()[:5]))
            suffix = marker[6]
            key = ".".join(map(str, numbers)) + suffix
            occurrences[key] += 1
            occurrence = occurrences[key]
            ident = "svk." + ".".join(f"{n:02}" for n in numbers) + suffix + f".occ{occurrence:02}"
            fragment = xml_fragment(block, metadata, marker.start(), marker.end())
            label = source_text[marker.start():marker.start(7)].strip()
            location = {"chapter": numbers[0], "section": numbers[1], "ardha": numbers[2],
                        "dasati": numbers[3], "passage": numbers[4], "suffix": suffix}
            record = common_record(witness, ident, "Sāmaveda " + key, key, label, location,
                                   "source_line", fragment["text"], whitespace(marker[7]), [fragment])
            record["source_occurrence"] = occurrence
            if fragment["text"].lstrip().startswith("rm "):
                record["source_ref_status"] = "explicit_label_after_unresolved_prefix"
                record["source_unresolved_prefix"] = "rm"
                record.setdefault("source_warnings", []).append("The source line starts with the unexplained token rm before its numeric label. The exact prefix remains in source_text. It is not included in the Sanskrit display.")
            terminal = re.search(r"(\.+)[ \t]*([0-9][^ \t]*)$", marker[7])
            if terminal:
                record["source_terminal_marker"] = terminal[2]
                if terminal[2].isdigit():
                    record["source_running_stanza_number"] = int(terminal[2])
                    running_numbers[int(terminal[2])] += 1
                else:
                    terminal_anomalies.append({"source_ref": key, "source_label": terminal[2]})
                    record.setdefault("source_warnings", []).append("The source's terminal stanza token is malformed: " + terminal[2] + ". It is retained literally and has not been silently replaced by an inferred number.")
            if numbers[4] == 0:
                record.setdefault("source_warnings", []).append("The source gives zero as its local verse number. The zero and any repeated occurrences are preserved.")
            record["display_fragments"] = [{"text_start": marker.start(7), "text_end": marker.end(7), "text": marker[7]}]
            record["group"] += f".{numbers[2]:02}"
            record["group_label"] = f"Source division {numbers[0]} · Prapāṭhaka {numbers[1]} · Ardha {numbers[2]}"
            record["navigation"] = {"book": str(numbers[0]), "section": f"{numbers[1]}.{numbers[2]}",
                                    "book_label": f"Source division {numbers[0]}", "group_label": record["group_label"]}
            record["source_notes"].append("The source's line label and terminal running stanza number are retained. Original word boundaries are not reliably spaced. This line is not counted as a complete stanza.")
            for unlabelled in pending:
                if unlabelled["text"].strip():
                    attach(record, unlabelled, "source_heading_or_metadata", "Unnumbered source material preceding this labelled line. Its position is preserved.")
            pending = []
            records.append(record)
            cursor = marker.end()
        if cursor < len(source_text):
            fragment = xml_fragment(block, metadata, cursor, len(source_text))
            pending.append(fragment)
            outside.append(fragment)
    for fragment in pending:
        if fragment["text"].strip():
            attach(records[-1], fragment, "source_trailing_material", "Unnumbered source material after the last labelled line.")
    duplicates = {key: count for key, count in occurrences.items() if count > 1}
    for record in records:
        if record["source_ref"] in duplicates:
            record.setdefault("source_warnings", []).append("This line label is repeated in the source. Each occurrence has its own ID. No inferred correction or deduplication was performed.")
            record["reference"] += f" · occurrence {record['source_occurrence']}"
        if running_numbers.get(record.get("source_running_stanza_number"), 0) > 1:
            record.setdefault("source_warnings", []).append("The source repeats this running stanza number. Separate line occurrences remain intact.")
    # Source p blocks are partitioned by selected line spans and the outside spans.
    # Whitespace-only intervals are inventoried too so reconstruction remains exact.
    audit = finish_audit(witness, records, explicit_primary_marker_occurrences=len(records),
                         distinct_source_line_labels=len(occurrences), repeated_source_labels=duplicates,
                         body_blocks=len(blocks), outside_primary_fragments=outside,
                         running_stanza_marker_occurrences=sum(running_numbers.values()) + len(terminal_anomalies),
                         numeric_running_stanza_markers=sum(running_numbers.values()),
                         missing_running_stanza_numbers=sorted(set(range(1, max(running_numbers) + 1)) - set(running_numbers)),
                         repeated_running_stanza_numbers={str(k): v for k, v in running_numbers.items() if v > 1},
                         malformed_terminal_markers=terminal_anomalies,
                         scope_note="Four numbered source divisions in this Kauthuma witness: pūrvārcika, āraṇya, mahānāmnya and uttara. These are the witness's reference codes, not a claim of four canonical Ārcikas. Source labels contain known repetitions and inconsistencies. No independently collated stanza-total claim is made.")
    return records, audit


def import_paippalada(root, witness):
    document, metadata = xml_source(root, witness)
    body = document.find(".//t:body", NS)
    parent = {child: node for node in document.iter() for child in node}

    def below_verse_group(node):
        while node in parent:
            node = parent[node]
            if local_name(node) == "lg":
                return True
        return False

    nodes = [node for node in body.iter() if local_name(node) == "lg" or
             (local_name(node) == "l" and not below_verse_group(node))]
    selected = set(nodes)
    records, record_for_node, occurrences = [], {}, Counter()
    for node in nodes:
        label = node.get(XML_ID, "")
        match = re.fullmatch(r"PS_(\d+)\.(\d+)\.(\d+)([a-z]?)", label)
        if not match:
            raise ValueError("Unexpected Paippalāda primary label: " + label)
        chapter, section, passage = map(int, match.groups()[:3])
        line_suffix = match[4]
        standalone = local_name(node) == "l"
        if bool(line_suffix) != standalone:
            raise ValueError("Unexpected Paippalāda source container/label combination")
        occurrences[label] += 1
        suffix = f".occ{occurrences[label]:02}" if occurrences[label] > 1 else ""
        ident = f"avp.{chapter:02}.{section:03}.{passage:03}" + ("." + line_suffix if standalone else "") + suffix
        source_text, ranges = flattened_ranges(node)
        notes = node.findall(".//t:note", NS)
        note_ranges = sorted(ranges[n] for n in notes)
        display, cursor = [], 0
        for start, end in note_ranges:
            if start < cursor:
                raise ValueError("Nested source notes need explicit treatment")
            if start > cursor:
                display.append({"text_start": cursor, "text_end": start, "text": source_text[cursor:start]})
            cursor = end
        if cursor < len(source_text):
            display.append({"text_start": cursor, "text_end": len(source_text), "text": source_text[cursor:]})
        location = {"chapter": chapter, "section": section, "passage": passage}
        if standalone:
            location["suffix"] = line_suffix
        record = common_record(witness, ident, f"Paippalāda {chapter}.{section}.{passage}" + line_suffix, label, label,
                               location, "standalone_source_line" if standalone else "verse_or_prose_section",
                               source_text, whitespace("".join(p["text"] for p in display)), [xml_fragment(node, metadata)])
        record["display_fragments"] = display
        record["source_xml_id"] = label
        record["source_ref_status"] = "explicit_xml_id"
        record["source_occurrence"] = occurrences[label]
        if label == "PS_20.54.101":
            record.setdefault("source_warnings", []).append("The source labels this section 20.54.101 after 20.54.10. This nonconsecutive address is retained literally. Its numbering significance remains unresolved and it is not evidence that ninety sections of wording are missing.")
        record["navigation"]["book_label"] = f"Kāṇḍa {chapter}"
        record["group_label"] = record["navigation"]["group_label"] = f"Hymn {chapter}.{section}"
        lines = [node] if standalone else node.findall("t:l", NS)
        record["source_segments"] = [{"label": line.get(XML_ID), "source_text": "".join(line.itertext()),
                                       "text_start": ranges[line][0], "text_end": ranges[line][1]}
                                      for line in lines]
        if standalone:
            record["source_notes"].append("This explicitly labelled source line stands directly within its hymn, outside an lg verse wrapper. Its letter suffix and independent source block are preserved.")
        annotations = []
        for element in node.iter():
            if local_name(element) in {"sic", "corr"}:
                start, end = ranges[element]
                annotations.append({"kind": local_name(element), "attributes": dict(element.attrib),
                                    "text_start": start, "text_end": end, "source_text": source_text[start:end]})
        if annotations:
            record["source_annotations"] = annotations
            record.setdefault("source_warnings", []).append("The source marks editorial corrections or corrupt readings in this section. They remain attributed to the source editors and are not silently certified as settled wording.")
        if "…" in record["text"] or "..." in record["text"]:
            record.setdefault("source_warnings", []).append("The source contains an ellipsis or abbreviated repetition. No missing wording was supplied.")
        for note in notes:
            attach(record, xml_fragment(note, metadata), "source_editorial_note", "Editorial note explicitly nested in this source passage. Removed from primary display, preserved separately.")
        records.append(record)
        record_for_node[node] = record

    def inside_primary(node):
        while node in parent:
            if node in selected:
                return True
            node = parent[node]
        return False

    outside = []
    last_record = None
    pending = []
    for node in body.iter():
        if node in selected:
            last_record = record_for_node[node]
            for previous in pending:
                attach(last_record, previous["fragment"], previous["classification"], previous["note"])
            pending = []
        elif local_name(node) in {"head", "trailer", "note"} and not inside_primary(node):
            # No nested outer block in this source may be counted twice.
            current = parent.get(node)
            if current is not None and local_name(current) in {"head", "trailer", "note"}:
                continue
            fragment = xml_fragment(node, metadata)
            classification = "source_" + local_name(node)
            item = {"fragment": fragment, "classification": classification,
                    "note": "Source structural or editorial material outside numbered passages. Its exact source position is retained."}
            outside.append(item)
            if local_name(node) == "head" or last_record is None:
                pending.append(item)
            else:
                attach(last_record, fragment, classification, item["note"])
    for item in pending:
        attach(records[-1], item["fragment"], item["classification"], item["note"])
    front = document.find("t:text/t:front", NS)
    if front is not None:
        attach(records[0], xml_fragment(front, metadata), "source_frontmatter", "Full editorial provenance and per-kāṇḍa limitations supplied by the source editors.")
    audit = finish_audit(witness, records, explicit_primary_marker_occurrences=len(nodes),
                         distinct_source_labels=len(occurrences), repeated_source_labels={k: v for k, v in occurrences.items() if v > 1},
                         source_lines=sum(1 if local_name(n) == "l" else len(n.findall("t:l", NS)) for n in nodes),
                         standalone_primary_lines=sum(local_name(n) == "l" for n in nodes),
                         nested_editorial_notes=sum(len(n.findall(".//t:note", NS)) for n in nodes),
                         outside_primary_blocks=outside,
                         source_corrections=len(body.findall(".//t:corr", NS)),
                         source_corruptions=len(body.findall(".//t:sic", NS)),
                         internal_numeric_identifier_gaps=numeric_gaps(records, ["chapter", "section"], "passage"),
                         scope_note="All numbered lg nodes and every standalone primary l node in all twenty source kāṇḍas. Source frontmatter explicitly limits editorial uniformity, numbering authority and incorporation of newer editions.")
    return records, audit


def wiki_page(root, page):
    raw = (root / page["path"]).read_bytes()
    if digest(raw) != page["sha256"]:
        raise ValueError("Pinned API response changed: " + page["path"])
    value = json.loads(raw)["query"]["pages"][str(page["pageid"])]
    revision = value["revisions"][0]
    if revision["revid"] != page["revid"] or value["title"] != page["title"]:
        raise ValueError("Pinned source revision differs")
    text = revision["slots"]["main"]["*"]
    if digest(text.encode("utf-8")) != page["content_sha256"]:
        raise ValueError("Decoded source content changed")
    return text


def resolve_redirects(root=ROOT):
    """Acquire explicit redirect targets without discarding the alias snapshots."""
    manifest_path = root / "data/samhita-witnesses.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for witness in manifest["witnesses"]:
        if witness["format"] != "mediawiki_api":
            continue
        targets = {}
        acquired = {p["title"] for p in witness["pages"]}
        for page in witness["pages"]:
            content = wiki_page(root, page)
            match = re.fullmatch(r"\s*#(?:REDIRECT|पुनर्निर्दिष्टम्)\s*\[\[([^\]]+)\]\]\s*", content, re.I)
            if match:
                page["role"] = "redirect"
                page["redirect_target"] = match[1]
                if match[1] not in acquired:
                    targets[match[1]] = page
        if not targets:
            continue
        latest_url = api_url({"prop": "revisions", "rvprop": "ids", "titles": "|".join(targets)})
        latest_raw = fetch(latest_url)
        latest = json.loads(latest_raw)
        revisions = sorted(p["revisions"][0]["revid"] for p in latest["query"]["pages"].values())
        pinned_url = api_url({"prop": "revisions", "rvslots": "main", "rvprop": "ids|timestamp|content|sha1", "revids": "|".join(map(str, revisions))})
        pinned_raw = fetch(pinned_url)
        vendor = root / "corpus/vendor/wikisource/samhitas"
        for suffix, raw, url in [("redirect-index", latest_raw, latest_url), ("redirect-targets", pinned_raw, pinned_url)]:
            path = vendor / (witness["source_id"].removeprefix("wikisource-") + "-" + suffix + ".json")
            if path.exists() and path.read_bytes() != raw:
                raise ValueError("Redirect evidence already exists with different bytes")
            if not path.exists():
                path.write_bytes(raw)
            witness["local_files"].append({"path": str(path.relative_to(root)), "sha256": digest(raw), "bytes": len(raw), "url": url})
        path = witness["local_files"][-1]["path"]
        for key, value in json.loads(pinned_raw)["query"]["pages"].items():
            revision = value["revisions"][0]
            content = revision["slots"]["main"]["*"]
            witness["pages"].append({
                "path": path, "sha256": digest(pinned_raw), "pageid": value["pageid"], "title": value["title"],
                "revid": revision["revid"], "timestamp": revision["timestamp"], "mediawiki_sha1": revision["sha1"],
                "content_sha256": digest(content.encode("utf-8")),
                "url": "https://sa.wikisource.org/w/index.php?oldid=" + str(revision["revid"]),
                "history_url": "https://sa.wikisource.org/w/index.php?" + urllib.parse.urlencode({"title": value["title"], "action": "history"}),
                "json_pointer": f"/query/pages/{key}/revisions/0/slots/main/*", "role": "primary",
            })
        witness["pages"].sort(key=lambda p: (p["role"] != "primary", tuple(int(n.translate(DEVANAGARI_DIGITS)) for n in re.findall(r"[०-९0-9]+", p["title"]))))
        print(f"Pinned {len(targets)} explicit redirect targets for {witness['source_id']}", flush=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def wiki_fragment(page, text, start, end):
    if not 0 <= start <= end <= len(text):
        raise ValueError("Invalid wikitext range")
    return {"format": "mediawiki_wikitext", "source_path": page["path"], "source_sha256": page["sha256"],
            "source_pageid": page["pageid"], "source_revid": page["revid"], "json_pointer": page["json_pointer"],
            "range_unit": "unicode_code_points", "text_start": start, "text_end": end, "text": text[start:end]}


def inventory_range(page, text, start, end, classification):
    # Inventory large commentary and wiki-navigation spans without duplicating
    # whole pages in every passage. The exact bytes remain in the pinned file.
    return {"source_path": page["path"], "source_pageid": page["pageid"], "source_revid": page["revid"],
            "json_pointer": page["json_pointer"], "range_unit": "unicode_code_points",
            "text_start": start, "text_end": end, "text_sha256": digest(text[start:end].encode("utf-8")),
            "classification": classification}


def flag_private_glyphs(record):
    counts = Counter(c for c in record["source_text"] if "\ue000" <= c <= "\uf8ff")
    if counts:
        record["source_encoding_status"] = "private_use_glyphs_unresolved"
        record["unresolved_glyphs"] = {f"U+{ord(c):04X}": n for c, n in sorted(counts.items())}
        record.setdefault("source_warnings", []).append("This source contains font-specific private-use Unicode characters whose glyph mapping is unresolved. They are preserved unchanged. The displayed accents and wording must not be treated as fully legible or verified.")


def import_taittiriya(root, witness):
    records, outside, metadata_rows, occurrences = [], [], [], Counter()
    headings = re.compile(r"(?m)^([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+)[ \t]*(?:\r?\n|$)")
    for page in witness["pages"]:
        text = wiki_page(root, page)
        opening, closing = re.search(r"<pre>\s*", text), re.search(r"</pre>", text)
        if not opening or not closing or closing.start() < opening.end():
            raise ValueError("Taittirīya preformatted block structure differs")
        begin, end = opening.end(), closing.start()
        outside.extend([inventory_range(page, text, 0, begin, "wiki_wrapper"),
                        inventory_range(page, text, end, len(text), "wiki_wrapper")])
        matches = list(headings.finditer(text, begin, end))
        if not matches or text[begin:matches[0].start()].strip():
            raise ValueError("Unaccounted Taittirīya opening text")
        pending = []
        for i, marker in enumerate(matches):
            stop = matches[i + 1].start() if i + 1 < len(matches) else end
            parts = list(map(int, marker[1].split(".")))
            fragment = wiki_fragment(page, text, marker.start(), stop)
            occurrences[marker[1]] += 1
            if parts[-1] == 0:
                item = {"source_label": marker[1], "occurrence": occurrences[marker[1]], "source_fragment": fragment,
                        "classification": "source_recitation_metadata"}
                metadata_rows.append(item)
                pending.append(item)
                continue
            label = marker[1]
            occurrence = occurrences[label]
            ident = "ts." + ".".join(f"{p:02}" for p in parts) + f".occ{occurrence:02}"
            body_text = text[marker.end():stop]
            record = common_record(witness, ident, "Taittirīya " + label, label, label,
                                   {"chapter": parts[0], "section": parts[1], "passage": parts[2], "subpassage": parts[3]},
                                   "numbered_subdivision", fragment["text"], whitespace(body_text), [fragment],
                                   script="Deva", source_url=page["url"])
            record["source_path"], record["source_sha256"] = page["path"], page["sha256"]
            record["source_revid"] = page["revid"]
            record["source_occurrence"] = occurrence
            record["display_fragments"] = [{"text_start": marker.end(), "text_end": stop, "text": body_text}]
            record["source_notes"].append("Four-part numbers and bracketed running counts follow the accented source. Zero-ending numbered blocks are preserved as recitation metadata. No private-use glyph substitutions were made.")
            record["group_label"] = record["navigation"]["group_label"] = f"Prapāṭhaka {parts[0]}.{parts[1]}"
            record["navigation"]["book_label"] = f"Kāṇḍa {parts[0]}"
            for item in pending:
                attach(record, item["source_fragment"], item["classification"], "Zero-ending source label " + item["source_label"] + ". This recitation heading/count is retained as a distinct occurrence.")
            pending = []
            flag_private_glyphs(record)
            if occurrence > 1:
                record.setdefault("source_warnings", []).append("Source address repeats. This occurrence is preserved independently.")
            records.append(record)
        for item in pending:
            attach(records[-1], item["source_fragment"], item["classification"], "Trailing zero-ending source metadata.")
    audit = finish_audit(witness, records, explicit_numbered_marker_occurrences=sum(occurrences.values()),
                         explicit_primary_marker_occurrences=len(records), recitation_metadata_occurrences=len(metadata_rows),
                         recitation_metadata=metadata_rows,
                         repeated_source_labels={k: v for k, v in occurrences.items() if v > 1},
                         outside_primary_regions=outside,
                         internal_subdivision_number_gaps=numeric_gaps(records, ["chapter", "section", "passage"], "subpassage"),
                         internal_anuvaka_number_gaps=numeric_gaps(records, ["chapter", "section"], "passage"),
                         prapathakas=sorted({f"{r['location']['chapter']}.{r['location']['section']}" for r in records}, key=lambda s: tuple(map(int, s.split(".")))),
                         scope_note="All four-part source labels in two accented community pages spanning seven kāṇḍas. The original edition and font-specific private-use glyph mapping remain unverified.")
    return records, audit


SAUNAKA_HEADING = re.compile(r"(?m)^[ \t]*={2,}[ \t]*(काण्डम्|सूक्तम्)[ \t]*[-–][ \t]*([0-9]+(?:\.[0-9]+)?(?::[0-9]+)?)[^\n]*(?:\n|$)")


def import_saunaka(root, witness):
    records, outside, hymn_counts, occurrences, stanza_markers = [], [], Counter(), Counter(), 0
    for page in witness["pages"]:
        text = wiki_page(root, page)
        if page["role"] != "primary":
            outside.append(inventory_range(page, text, 0, len(text), "work_index_and_recension_context"))
            continue
        opening = re.search(r"<poem>\s*<span[^>]*>\s*", text)
        closing = re.search(r"</span>\s*</poem>", text)
        if not opening or not closing:
            raise ValueError("Śaunaka source wrapper differs")
        begin, end = opening.end(), closing.start()
        outside.extend([inventory_range(page, text, 0, begin, "wiki_wrapper"),
                        inventory_range(page, text, end, len(text), "wiki_wrapper")])
        headings = list(SAUNAKA_HEADING.finditer(text, begin, end))
        book = None
        pending = []
        for i, heading in enumerate(headings):
            stop = headings[i + 1].start() if i + 1 < len(headings) else end
            fragment = wiki_fragment(page, text, heading.start(), stop)
            if heading[1] == "काण्डम्":
                book = int(heading[2])
                pending.append(fragment)
                continue
            if book is None:
                raise ValueError("Hymn has no preceding source book heading")
            number_part, separator, part = heading[2].partition(":")
            numbers = list(map(int, number_part.split(".")))
            warnings = []
            if len(numbers) == 2 and numbers[0] != book:
                warnings.append("The source's two-part hymn heading conflicts with its preceding kāṇḍa heading. Both are retained without correction.")
            hymn = numbers[-1]
            ref = f"{book}.{hymn}" + (":" + part if separator else "")
            occurrences[ref] += 1
            occurrence = occurrences[ref]
            body_text = text[heading.end():stop]
            part_id = f".part{int(part):02}" if separator else ""
            location = {"chapter": book, "section": hymn, "passage": int(part) if separator else 1}
            if separator:
                location["part"] = int(part)
            record = common_record(witness, f"avs.{book:02}.{hymn:03}{part_id}.occ{occurrence:02}", "Śaunaka " + ref,
                                   ref, heading.group().strip(), location,
                                   "hymn_part" if separator else "hymn", fragment["text"], whitespace(body_text), [fragment], script="Deva", source_url=page["url"])
            record["source_path"], record["source_sha256"] = page["path"], page["sha256"]
            record["source_revid"] = page["revid"]
            record["source_occurrence"] = occurrence
            record["source_ref_status"] = "explicit_hierarchical_headings"
            heading_annotation = heading.group()[heading.end(2) - heading.start():].strip()
            if heading_annotation:
                record["source_heading_annotation"] = heading_annotation
                record["source_notes"].append("The source supplies an additional bracketed heading number: " + heading_annotation + ". It remains source metadata, without assuming an independently checked numbering equivalence.")
            record["display_fragments"] = [{"text_start": heading.end(), "text_end": stop, "text": body_text}]
            record["navigation"]["book_label"] = f"Kāṇḍa {book}"
            record["group_label"] = record["navigation"]["group_label"] = f"Hymn {book}.{hymn}"
            record["source_notes"].append("This record preserves a complete headed source block, including colon-labelled hymn parts where present. Stanza numbers remain in the text. The record count is not a verse count.")
            markers = list(re.finditer(r"(?:।।|॥)([०-९0-9]+)(?:।।|॥)", body_text))
            labels = [m[1] for m in markers]
            record["source_stanza_labels"] = labels
            stanza_markers += len(markers)
            if len(set(labels)) != len(labels):
                warnings.append("One or more stanza numbers repeat inside this hymn block. The complete block is retained without deduplication.")
            if occurrence > 1:
                warnings.append("This hymn address repeats in the source. Occurrences remain distinct.")
            if warnings:
                record["source_warnings"] = warnings
            for material in pending:
                attach(record, material, "source_book_heading", "Original kāṇḍa heading and any intervening source heading are preserved.")
            pending = []
            records.append(record)
            hymn_counts[book] += 1
        for material in pending:
            attach(records[-1], material, "source_trailing_heading", "Trailing source heading.")
    audit = finish_audit(witness, records, explicit_primary_marker_occurrences=len(records),
                         source_stanza_label_occurrences=stanza_markers, source_blocks_by_book=dict(sorted(hymn_counts.items())),
                         distinct_hymn_addresses_by_book=dict(sorted(Counter(book for book, hymn in {(r['location']['chapter'], r['location']['section']) for r in records}).items())),
                         distinct_hymn_addresses=len({(r["location"]["chapter"], r["location"]["section"]) for r in records}),
                         repeated_source_labels={k: v for k, v in occurrences.items() if v > 1}, outside_primary_regions=outside,
                         scope_note="Every explicitly headed hymn block in the accented community witness is retained. All twenty kāṇḍas are present. This is not a claim of an independently verified stanza count or critical edition.")
    return records, audit


WIKI_DISPLAY_TAG = re.compile(r"</?(?:span|poem)\b[^>]*>|<ref\b[^>]*>.*?</ref>", re.I | re.S)


def wiki_display_fragments(text, start, end):
    fragments, cursor = [], start
    for tag in WIKI_DISPLAY_TAG.finditer(text, start, end):
        if cursor < tag.start():
            fragments.append({"text_start": cursor, "text_end": tag.start(), "text": text[cursor:tag.start()]})
        cursor = tag.end()
    if cursor < end:
        fragments.append({"text_start": cursor, "text_end": end, "text": text[cursor:end]})
    return fragments


def import_vajasaneyi(root, witness):
    records, outside, extents, occurrences, chapter_counts = [], [], [], Counter(), Counter()
    number = re.compile(r"(?m)^[ \t]*(?:(\d+)[ \t]*\.[ \t]*(\d+)|(\d+)(?=[ \t]*$))(?![\d.])[ \t]*(?:\{[^\n}]*\}[ \t]*)?")
    for page in witness["pages"]:
        text = wiki_page(root, page)
        if page["role"] != "primary":
            outside.append(inventory_range(page, text, 0, len(text), "edition_preface_or_work_index"))
            continue
        expected_chapter = int(page["title"].rsplit(" ", 1)[-1].translate(DEVANAGARI_DIGITS))
        boundary = re.search(r"\{\{\s*भाष्यम्", text)
        if not boundary:
            raise ValueError("Expected explicit commentary boundary missing: " + page["title"])
        poems = list(re.finditer(r"<poem[^>]*>(.*?)</poem>", text[:boundary.start()], re.S))
        if not poems:
            raise ValueError("No primary poem blocks: " + page["title"])
        last = 0
        for poem in poems:
            start, end = poem.start(1), poem.end(1)
            extents.append({"source_pageid": page["pageid"], "source_revid": page["revid"],
                            "text_start": start, "text_end": end, "chapter": expected_chapter})
            outside.append(inventory_range(page, text, last, start, "wiki_wrapper_or_intervening_material"))
            last = end
        outside.append(inventory_range(page, text, last, len(text), "subsequent_source_material_including_commentary"))
        for block_index, poem in enumerate(poems, 1):
            block_rows = import_vajasaneyi_block(witness, page, text, poem.start(1), poem.end(1), expected_chapter, block_index, number, occurrences)
            records.extend(block_rows)
            chapter_counts[expected_chapter] += len(block_rows)
    audit = finish_audit(witness, records, explicit_primary_marker_occurrences=sum(occurrences.values()),
                         records_by_source_chapter=dict(sorted(chapter_counts.items())),
                         repeated_source_labels={k: v for k, v in occurrences.items() if v > 1},
                         contextually_completed_chapter_labels=[{"source_ref": r["source_ref"], "source_label": r["source_label"], "status": r["source_ref_status"]} for r in records if r["source_ref_status"] == "chapter_from_page_context"],
                         internal_numeric_identifier_gaps=numeric_gaps(records, ["chapter"], "passage"),
                         primary_source_extents=extents, outside_primary_regions=outside,
                         scope_note="All primary poem blocks before the explicit Uvaṭa/Mahīdhara commentary template are retained, including chapters split across several blocks. Exact page snapshots preserve the separate commentary. Independent comparison with the named 1929 printed edition remains pending.")
    return records, audit


def import_vajasaneyi_block(witness, page, text, start, end, expected_chapter, block_index, number, occurrences):
        records = []
        # Replace only formatting tags with equal-length spaces in the matching
        # view. Thus a number immediately after <span> retains its exact offset.
        view = re.sub(r"</?span\b[^>]*>", lambda m: " " * len(m.group()), text[start:end], flags=re.I)
        matches = list(number.finditer(view))
        if not matches:
            # Retain an entire source block if its page does not permit a clear
            # verse-number extraction. It must not disappear or gain invented labels.
            fragment = wiki_fragment(page, text, start, end)
            display = wiki_display_fragments(text, start, end)
            label = f"chapter {expected_chapter} source block"
            record = common_record(witness, f"vsm.{expected_chapter:02}.block{block_index:02}", "Vājasaneyi chapter " + str(expected_chapter),
                                   label, page["title"], {"chapter": expected_chapter, "section": expected_chapter, "passage": 1},
                                   "chapter_source_block", fragment["text"], whitespace("".join(p["text"] for p in display)),
                                   [fragment], script="Deva", source_url=page["url"])
            record["source_path"], record["source_sha256"] = page["path"], page["sha256"]
            record["source_revid"] = page["revid"]
            record["display_fragments"] = display
            record["source_ref_status"] = "page_title_only"
            record["source_warnings"] = ["This source block has no independently usable per-verse heading pattern. The whole block is retained, with verse segmentation pending."]
            records.append(record)
            return records
        label_start = lambda m: m.start(1) if m[1] is not None else m.start(3)
        prefix = wiki_fragment(page, text, start, start + label_start(matches[0]))
        for i, marker in enumerate(matches):
            stop = start + label_start(matches[i + 1]) if i + 1 < len(matches) else end
            chapter, passage = (int(marker[1]), int(marker[2])) if marker[1] is not None else (expected_chapter, int(marker[3]))
            contextual = marker[1] is None
            if contextual and (chapter, passage) not in {(10, 10), (13, 27), (39, 5)}:
                raise ValueError("Unreviewed bare chapter-context number in primary block")
            label = str(chapter) + "." + str(passage)
            occurrences[label] += 1
            occurrence = occurrences[label]
            fragment = wiki_fragment(page, text, start + label_start(marker), stop)
            display_start = start + marker.end()
            display = wiki_display_fragments(text, display_start, stop)
            primary = whitespace("".join(p["text"] for p in display))
            record = common_record(witness, f"vsm.{chapter:02}.{passage:03}.occ{occurrence:02}", "Vājasaneyi " + label,
                                   label, text[start + label_start(marker):start + (marker.end(3) if contextual else marker.end(2))], {"chapter": chapter, "section": chapter, "passage": passage},
                                   "numbered_mantra", fragment["text"], primary, [fragment], script="Deva", source_url=page["url"])
            record["source_path"], record["source_sha256"] = page["path"], page["sha256"]
            record["source_revid"] = page["revid"]
            record["source_occurrence"] = occurrence
            record["display_fragments"] = display
            heading_annotation = text[start + (marker.end(3) if contextual else marker.end(2)):display_start].strip()
            if heading_annotation:
                record["source_heading_annotation"] = heading_annotation
                record["source_notes"].append("A parallel-reference annotation supplied in the source heading is retained separately. The project has not independently verified its alignment.")
            for note in re.finditer(r"<ref\b[^>]*>(.*?)</ref>", text[display_start:stop], re.S | re.I):
                attach(record, wiki_fragment(page, text, display_start + note.start(), display_start + note.end()),
                       "source_editorial_note", "Explicit source footnote separated from the primary display.")
            record["group_label"] = record["navigation"]["group_label"] = f"Adhyāya {chapter}"
            record["navigation"]["book_label"] = f"Adhyāya {chapter}"
            if i == 0 and prefix["text"]:
                attach(record, prefix, "source_chapter_heading", "The primary block's opening markup and chapter description are preserved separately.")
            warnings = []
            if contextual:
                record["source_ref_status"] = "chapter_from_page_context"
                warnings.append("The source labels this passage only " + record["source_label"] + ". Its chapter is supplied from the page title and neighbouring explicit labels. This contextual address is not an independently reviewed correction.")
            elif record["source_label"] != label:
                record["source_ref_status"] = "explicit_numeric_label_normalized"
            if chapter != expected_chapter:
                warnings.append("The numeric source heading conflicts with its page's chapter title. No silent renumbering was performed.")
            if occurrence > 1:
                warnings.append("The source address repeats. This occurrence is retained independently.")
            if re.search(r"<[^>]+>|\[\[|\{\{", primary):
                warnings.append("Additional wikitext markup remains in this source passage and needs a separate rendering review. Its original content has not been discarded.")
            if warnings:
                record["source_warnings"] = warnings
            flag_private_glyphs(record)
            records.append(record)
        return records


def import_samhitas(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / "data/samhita-witnesses.json").read_text(encoding="utf-8"))
    handlers = {"samaveda_lines": import_samaveda, "paippalada_tei": import_paippalada,
                "taittiriya_wiki": import_taittiriya, "saunaka_wiki": import_saunaka,
                "vajasaneyi_wiki": import_vajasaneyi}
    works, audits = {}, []
    for witness in manifest["witnesses"]:
        for file in witness["local_files"]:
            raw = (root / file["path"]).read_bytes()
            if digest(raw) != file["sha256"] or len(raw) != file["bytes"]:
                raise ValueError("Source snapshot differs: " + file["path"])
        rows, audit = handlers[witness["normalization"]["kind"]](root, witness)
        if len({r["id"] for r in rows}) != len(rows):
            raise ValueError("Duplicate normalized occurrence IDs: " + witness["source_id"])
        works[witness["work_id"]] = rows
        audits.append(audit)
    return works, {"schema_version": 1, "witnesses": audits,
                   "policy": "Preserve source occurrences, accents, annotations and unresolved encodings. Importing never changes reading or independent-review state."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--acquire", action="store_true")
    parser.add_argument("--resolve-redirects", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    if args.acquire:
        acquire(args.root)
    elif args.resolve_redirects:
        resolve_redirects(args.root)
    else:
        works, audit = import_samhitas(args.root)
        outputs = {args.root / "corpus/normalized" / (work + ".jsonl"):
                   "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows)
                   for work, rows in works.items()}
        outputs[args.root / "data/samhita-import-audit.json"] = json.dumps(audit, ensure_ascii=False, indent=2) + "\n"
        for path, value in outputs.items():
            if args.check:
                if not path.exists() or path.read_text(encoding="utf-8") != value:
                    raise ValueError("Generated source records differ: " + str(path))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value, encoding="utf-8")
        for work, rows in works.items():
            print(f"{work}: {len(rows)} source records")


if __name__ == "__main__":
    main()
