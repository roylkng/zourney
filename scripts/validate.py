#!/usr/bin/env python3
"""Read-only integrity gate for acquired sources, passages, and the offline reader.

Run after scripts/build.py. Uses only the Python standard library and does not
import build functions, so source preservation is checked independently.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from reading_quality import reading_status, source_for

ROOT = Path(__file__).resolve().parents[1]
RV_WORK = "rigveda-samhita-sakala"
RV_SOURCE = "vedaweb-rigveda"
KATHA_LENGTHS = (29, 25, 17, 15, 15, 18)
TEI = {"t": "http://www.tei-c.org/ns/1.0"}


class InvalidCollection(ValueError):
    """An actionable collection-integrity failure."""


def require(condition, message):
    if not condition:
        raise InvalidCollection(message)


def read_json(path):
    require(path.is_file(), f"Missing {path}. Run python scripts/build.py first.")
    return json.loads(path.read_text(encoding="utf-8"))


def keyed(items, label):
    result = {}
    for item in items:
        identifier = item.get("id")
        require(isinstance(identifier, str) and identifier, f"Missing {label} ID")
        require(identifier not in result, f"Duplicate {label} ID: {identifier}")
        result[identifier] = item
    return result


def local_path(root, relative):
    require(isinstance(relative, str) and relative, "Empty registered file path")
    path = Path(relative)
    require(not path.is_absolute() and ".." not in path.parts,
            f"Expected a repository-relative path: {relative}")
    resolved = (root / path).resolve()
    require(resolved.is_relative_to(root.resolve()), f"Path leaves repository: {relative}")
    return resolved


def validate_sources(root, sources, works, config):
    registered = {}
    for source_id, source in sources.items():
        for work_id in source.get("work_ids", []):
            require(work_id in works, f"{source_id}: unknown work_id {work_id}")
        if source.get("local_files"):
            require(source.get("license") and source.get("rights_evidence"),
                    f"{source_id}: acquired files need explicit rights evidence")
        for info in source.get("local_files", []):
            relative = info["path"]
            path = local_path(root, relative)
            require(relative.startswith("corpus/vendor/"),
                    f"Registered source file is outside corpus/vendor: {relative}")
            require(path.is_file(), f"Missing acquired source: {relative}")
            content = path.read_bytes()
            digest = hashlib.sha256(content).hexdigest()
            require(digest == info["sha256"], f"SHA256 mismatch: {relative}")
            if "bytes" in info:
                require(len(content) == info["bytes"], f"Byte count mismatch: {relative}")
            blob = info.get("upstream_blob_sha")
            if blob:
                actual = hashlib.sha1(b"blob " + str(len(content)).encode("ascii")
                                      + b"\0" + content).hexdigest()
                require(actual == blob, f"Upstream Git blob mismatch: {relative}")
            if relative in registered:
                require(registered[relative] == digest, f"Conflicting source records: {relative}")
            registered[relative] = digest
    present = {p.relative_to(root).as_posix() for p in (root / "corpus/vendor").rglob("*")
               if p.is_file()}
    require(present == set(registered),
            f"Vendor inventory differs from source register. Unregistered: {sorted(present - set(registered))}")
    for source_id, work_id in config["source_to_work"].items():
        require(source_id in sources, f"Configured source ID does not exist: {source_id}")
        require(work_id in works, f"Configured work ID does not exist: {work_id}")
        declared = sources[source_id].get("work_ids", [])
        require(not declared or work_id in declared,
                f"Configured work contradicts {source_id}.work_ids")
    return len(registered)


def validate_catalogue(works):
    for work_id, work in works.items():
        require(work.get("title"), f"{work_id}: missing catalogue title")
        for relation in work.get("relationships", []):
            require(relation.get("target_id") in works,
                    f"{work_id}: unknown relationship target {relation.get('target_id')}")
            require(relation.get("type") and relation.get("source_url"),
                    f"{work_id}: relationship needs a type and source URL")


def load_passages(root, works, sources):
    directory = root / "corpus/normalized"
    paths = [directory / "rigveda.jsonl"]
    paths.extend(p for p in sorted(directory.glob("*.jsonl")) if p.name != "rigveda.jsonl")
    records = []
    for path in paths:
        require(path.is_file(), f"Missing {path}. Run python scripts/build.py first.")
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            require(line.strip(), f"Blank normalized record: {path.name}:{number}")
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise InvalidCollection(f"{path.name}:{number}: {error}") from error
            require(record.get("work_id") in works,
                    f"{record.get('id')}: unknown normalized work_id")
            require(record.get("source_id") in sources,
                    f"{record.get('id')}: unknown normalized source_id")
            source = sources[record["source_id"]]
            require(source.get("local_files"), f"{record.get('id')}: source has no acquired files")
            require(not source.get("work_ids") or record["work_id"] in source["work_ids"],
                    f"{record.get('id')}: source is registered to a different work")
            records.append(record)
    return records, keyed(records, "normalized passage")


def validate_rigveda(root, records, config):
    stanzas = [r for r in records if r["work_id"] == RV_WORK]
    refs = [r["source_ref"] for r in stanzas]
    require(len(set(refs)) == len(refs), "Duplicate normalized Rigveda reference")
    counts = {"books": len({ref[:2] for ref in refs}),
              "hymns": len({ref[:6] for ref in refs}), "verses": len(refs)}
    require(counts == {"books": 10, "hymns": 1028, "verses": 10552},
            f"Pinned Rigveda witness coverage differs: {counts}")
    expected = config["rigveda_expected"]
    require(all(expected[k] == v for k, v in counts.items()), "Configured Rigveda counts differ")
    require(refs == sorted(refs), "Normalized Rigveda passages are out of received order")
    require(refs[0] == expected["first_reference"] == "01.001.01"
            and refs[-1] == expected["last_reference"] == "10.191.04",
            "Rigveda witness boundary references differ")
    for stanza in stanzas:
        ref = stanza["source_ref"]
        require(re.fullmatch(r"\d{2}\.\d{3}\.\d{2}", ref), f"Invalid Rigveda reference: {ref}")
        book, hymn, verse = map(int, ref.split("."))
        require(stanza["id"] == f"rv.{ref}" and stanza["source_id"] == RV_SOURCE,
                f"Incorrect Rigveda provenance or ID: {ref}")
        require(stanza["location"] == {"book": book, "hymn": hymn, "verse": verse},
                f"Incorrect Rigveda location: {ref}")
        require(stanza["reference"] == f"Ṛgveda {book}.{hymn}.{verse}",
                f"Incorrect Rigveda display reference: {ref}")
        require(set(stanza["versions"]) == {"aufrecht", "eichler"},
                f"Missing or unverified Rigveda version: {ref}")
    audits, issues = [], []
    for edition, script in (("aufrecht", "IAST"), ("eichler", "Devanagari")):
        relative = f"corpus/vendor/vedaweb/rigveda/versions/{edition}.csv"
        raw = (root / relative).read_bytes()
        raw_rows = raw.decode("utf-8").split("\n")
        if raw_rows[-1] == "":
            raw_rows.pop()
        raw_rows = [row[:-1] if row.endswith("\r") else row for row in raw_rows]
        require(len(raw_rows) == expected["edition_rows"][edition],
                f"{edition}: unexpected source row count")
        reconstructed, keys, source_refs = {}, set(), set()
        for stanza in stanzas:
            version = stanza["versions"][edition]
            require(version["script"] == script and version["source_id"] == RV_SOURCE,
                    f"{stanza['id']}/{edition}: incorrect version metadata")
            segments = version["segments"]
            require(segments, f"{stanza['id']}/{edition}: empty segments")
            require([p["source_line"] for p in segments] == sorted(p["source_line"] for p in segments),
                    f"{stanza['id']}/{edition}: source segments reordered")
            for segment in segments:
                number = segment["source_line"]
                require(type(number) is int and 1 <= number <= len(raw_rows),
                        f"{stanza['id']}/{edition}: invalid source_line")
                require(number not in reconstructed, f"{edition}: source line {number} duplicated")
                key = stanza["source_ref"], segment["label"]
                require(key not in keys, f"{edition}: duplicate reference/segment {key}")
                keys.add(key)
                source_refs.add(key[0])
                extras = segment.get("extra_fields", [])
                require(isinstance(extras, list) and all(isinstance(x, str) for x in extras),
                        f"{edition}:{number}: invalid extra_fields")
                reconstructed[number] = "\t".join([key[0], key[1], segment["text"], *extras])
                require(reconstructed[number] == raw_rows[number - 1],
                        f"{edition}:{number}: normalized row does not exactly reconstruct source")
                if extras:
                    issues.append({"type": "extra_tsv_fields", "edition": edition,
                                   "source_line": number, "reference": key[0],
                                   "segment": key[1], "fields_preserved": extras})
        require(set(reconstructed) == set(range(1, len(raw_rows) + 1)),
                f"{edition}: source rows omitted during normalization")
        require(source_refs == set(refs), f"{edition}: stanza reference set differs")
        audits.append({"edition": edition, "path": relative,
                       "sha256": hashlib.sha256(raw).hexdigest(),
                       "rows": len(raw_rows), "stanzas": len(source_refs)})
    disagreements = []
    for stanza in stanzas:
        labels = {edition: [p["label"] for p in stanza["versions"][edition]["segments"]]
                  for edition in ("aufrecht", "eichler")}
        if labels["aufrecht"] != labels["eichler"]:
            disagreements.append({"reference": stanza["source_ref"], "segment_labels": labels})
    audit = read_json(root / "data/import-audit.json")
    for name, value in {"counts": counts, "editions": audits, "extra_field_issues": issues,
                        "segmentation_disagreements": disagreements,
                        "segmentation_disagreement_count": len(disagreements)}.items():
        require(audit.get(name) == value, f"Import audit is stale or incorrect: {name}")
    return counts


def validate_katha(root, records, sources):
    passages = [r for r in records if r["work_id"] == "katha-upanishad"]
    expected = [(section, verse) for section, length in enumerate(KATHA_LENGTHS, 1)
                for verse in range(1, length + 1)]
    require(len(passages) == 119, "Pinned Katha digital witness must contain 119 verses")
    require([r["id"] for r in passages] == [f"katha.{s:02}.{v:02}" for s, v in expected],
            "Katha IDs, section counts, or received order differ")
    relative = "corpus/vendor/gretil/sa_kathopaniSad.xml"
    raw = (root / relative).read_bytes()
    document = ET.fromstring(raw)
    lines = ["".join(line.itertext()) for line in document.findall(".//t:body//t:l", TEI)]
    require(lines, "Katha source contains no TEI verse lines")
    require("\n".join(r["source_text"] for r in passages) == "\n".join(lines),
            "Katha normalization lost, duplicated, reordered, or changed source fragments")
    licence = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
    require(any(node.get("target") == licence for node in document.findall(".//t:licence", TEI)),
            "Katha source licence declaration differs")
    for record, (section, verse) in zip(passages, expected):
        ref = f"KaU_{section}.{verse}"
        require(record["source_id"] == "gretil-katha" and record["source_ref"] == ref,
                f"{record['id']}: Katha source ID/reference differs")
        require(re.findall(r"\bKaU_\d+\.\d+\b", record["source_text"]) == [ref],
                f"{record['id']}: ambiguous or misplaced Katha source marker")
        text = re.sub(rf"\b{re.escape(ref)}\s*//\s*$", "", record["source_text"])
        require(record["text"] == " ".join(text.split()),
                f"{record['id']}: display text is not the declared whitespace normalization")
        require(record["source_path"] == relative
                and record["source_sha256"] == hashlib.sha256(raw).hexdigest(),
                f"{record['id']}: Katha file provenance differs")
        require(record["license"] == sources["gretil-katha"]["license"]
                and record["license_url"] == licence and record["text_type"] == "primary",
                f"{record['id']}: Katha rights or text type differs")
    split = next(r for r in passages if r["source_ref"] == "KaU_2.15")
    require("om ity etat // KaU_2.15 //" in split["source_text"]
            and "sarve vedā yat padam āmananti" in split["text"]
            and "tat te padaṃ saṃgraheṇa bravīmi" in split["text"],
            "Katha 2.15 must include its separately stored final line")


def validate_readings(root, passages):
    annotations, documents = {}, []
    for path in sorted((root / "data/readings").glob("*.json")):
        reading = read_json(path)
        documents.append(reading)
        for verse in reading.get("verses", []):
            identifier = verse["id"]
            require(identifier in passages, f"Unknown reading passage: {identifier}")
            require(identifier not in annotations, f"Duplicate reading passage: {identifier}")
            words = verse.get("words", [])
            require([w.get("position") for w in words] == list(range(1, len(words) + 1)),
                    f"{identifier}: pedagogical entry positions are not contiguous")
            if verse.get("status") == "independently_reviewed":
                require(verse.get("reviewer"), f"{identifier}: independent review has no reviewer")
            if identifier.startswith("rv."):
                expected_units, _ = source_for(identifier)
                require([u.strip() for u in verse.get("padapatha_reference", "").split("|")] == expected_units,
                        f"{identifier}: Padapāṭha differs from the preserved source")
            if "padapatha_reference" in verse:
                units = [unit.strip() for unit in verse["padapatha_reference"].split("|")]
                require(all(units), f"{identifier}: empty source Padapatha unit")
                require(verse.get("source_pada_unit_count") == len(units),
                        f"{identifier}: source Padapatha count differs")
                require(verse.get("pedagogical_entry_count") == len(words),
                        f"{identifier}: pedagogical entry count differs")
                covered = set()
                for word in words:
                    position = word.get("source_pada_unit_position")
                    require(type(position) is int and 1 <= position <= len(units),
                            f"{identifier}: pedagogical entry has no valid source-unit mapping")
                    require(word.get("source_pada_unit") == units[position - 1],
                            f"{identifier}: source Padapatha unit text differs")
                    covered.add(position)
                require(covered == set(range(1, len(units) + 1)),
                        f"{identifier}: source Padapatha units omitted from analysis")
            annotations[identifier] = {**verse, "reading_id": reading["id"],
                                      "source_refs": reading.get("source_refs", []),
                                      "review_note": reading.get("review_note", "Provisional project reading")}
        verses = reading.get("verses", [])
        actual = {"verses": len(verses),
                  "source_pada_units": sum(v.get("source_pada_unit_count", 0) for v in verses),
                  "pedagogical_entries": sum(len(v.get("words", [])) for v in verses),
                  "first_verse_entries": len(verses[0].get("words", [])) if verses else 0}
        for name, count in reading.get("counts", {}).items():
            if name in actual:
                require(count == actual[name], f"{reading['id']}: declared {name} differs from records")
    reading_ids = keyed(documents, "reading document")
    require("rv.01.001" in reading_ids, "Initial Rigveda hymn reading is missing")
    seed = reading_ids["rv.01.001"]
    require([v["id"] for v in seed["verses"]] == [f"rv.01.001.{i:02}" for i in range(1, 10)],
            "Initial Rigveda hymn must retain its nine verse readings")
    require(sum(len(v["words"]) for v in seed["verses"]) == 89
            and sum(v["source_pada_unit_count"] for v in seed["verses"]) == 88
            and len(seed["verses"][0]["words"]) == 8,
            "Initial hymn must retain 89 pedagogical entries mapped to 88 source units, with eight in verse 1")
    split = [w for w in seed["verses"][-1]["words"] if w["source_pada_unit_position"] == 3]
    require([w["surface"] for w in split] == ["pitā", "iva"]
            and all(w["source_pada_unit"] == "pitāiva" for w in split),
            "RV 1.1.9 pitā + iva must remain mapped to the one source unit pitāiva")
    return annotations, documents


def validate_additional(root, records, sources):
    """Check numbered TEI nodes directly, without importing the importer."""
    manifest = read_json(root / "data/additional-witnesses.json")
    audit = {w["source_id"]: w for w in read_json(root / "data/additional-normalization-audit.json")["witnesses"]}
    counts = {}
    xml_id = "{http://www.w3.org/XML/1998/namespace}id"
    for witness in manifest["witnesses"]:
        spec = witness.get("normalization")
        if not spec:
            if witness.get("normalization_owner") in {"vedic_prose", "upanishads"}:
                continue  # The separately invoked source validator owns this witness.
            require(not any(r["source_id"] == witness["source_id"] for r in records),
                    f"Uncleared witness unexpectedly normalized: {witness['source_id']}")
            continue
        raw = local_path(root, witness["path"]).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == witness["sha256"], "Additional witness hash differs")
        document = ET.fromstring(raw)
        body = document.find(".//t:body", TEI)
        elements = list(body.iter())
        parent = {child: node for node in elements for child in node}
        nodes, links = [], []
        for node in elements:
            if not node.get(xml_id, "").startswith(spec["xml_id_prefix"]):
                continue
            if node.tag.rsplit("}", 1)[-1] == "link":
                require(not "".join(node.itertext()).strip(), "A supposedly structural link contains text")
                links.append({"xml_id": node.get(xml_id), "target": node.get("target")})
                continue
            require(node.tag.rsplit("}", 1)[-1] in {"p", "l", "lg"}, "Unknown primary source node type")
            ancestor = node
            while ancestor in parent:
                ancestor = parent[ancestor]
                require(ancestor.tag.rsplit("}", 1)[-1] != "note", "Primary selection is inside a commentary note")
            require(not node.findall(".//t:note", TEI), "Primary selection contains unseparated notes")
            nodes.append(node)
        rows = [r for r in records if r["source_id"] == witness["source_id"]]
        labels = [node.get(xml_id) for node in nodes]
        require(len(rows) == len(nodes) == spec["expected_nodes"], "Additional primary-node count differs")
        require([r["source_ref"] for r in rows] == labels, "Source primary-node labels omitted or reordered")
        for node, record in zip(nodes, rows):
            label = node.get(xml_id)
            raw_text = "".join(node.itertext())
            require(record["source_text"] == raw_text and record["text"] == " ".join(raw_text.split()),
                    f"Changed primary source wording: {label}")
            parts = list(map(int, label.removeprefix(spec["xml_id_prefix"]).split(".")))
            expected_id = spec["id_prefix"] + "." + ".".join(f"{n:02}" for n in parts)
            require(record["id"] == expected_id, f"Incorrect source address mapping: {label}")
            require(record["location"] == {"chapter": parts[0], "section": parts[1] if len(parts) == 3 else parts[0], "passage": parts[-1]},
                    f"Incorrect source navigation: {label}")
            for key, expected in (("source_path", witness["path"]), ("source_url", witness["url"]),
                                  ("source_sha256", witness["sha256"]), ("work_id", witness["work_id"]),
                                  ("license", sources[witness["source_id"]]["license"]),
                                  ("license_url", sources[witness["source_id"]]["license_url"])):
                require(record[key] == expected, f"Incorrect {key}: {label}")
            for material in record.get("related_source_material", []):
                source_node = elements[material["source_body_element_index"]]
                require(material["text"] == "".join(source_node.itertext()), "Related unnumbered wording differs")
            segments = record.get("source_segments", [])
            original_segments = node.findall(".//t:seg", TEI)
            require(len(segments) == len(original_segments), f"Source pāda divisions lost: {label}")
            for saved, original in zip(segments, original_segments):
                require(elements[saved["source_body_element_index"]] is original
                        and saved["source_text"] == "".join(original.itertext())
                        and saved["source_tail"] == (original.tail or "")
                        and saved["label"] == original.get("n")
                        and saved["type"] == original.get("type"), f"Source pāda text or boundary differs: {label}")
        report = audit[witness["source_id"]]
        require(report["source_labels"] == labels and report["numbered_records"] == len(nodes), "Additional normalization audit is stale")
        require(report["structural_links"] == links, "Structural links incorrectly counted as passages")
        require(report["chapter_counts"] == dict(Counter(str(r["location"]["chapter"]) for r in rows)), "Additional chapter counts differ")
        for item in report["outside_numbered_nodes"]:
            require(item["source_text"] == "".join(elements[item["body_element_index"]].itertext()), "Unnumbered source inventory differs")
        if witness["work_id"] == "svetasvatara-upanishad":
            require(any("brahma-vādino vadanti" in r["text"] for r in rows[0].get("related_source_material", [])),
                    "The unnumbered opening introduction was lost")
        counts[witness["work_id"]] = len(rows)
    return counts


def validate_narrative_readings(root, passages):
    annotated = {}
    for path in sorted((root / "data/narrative-readings").glob("*.json")):
        document = read_json(path)
        require(document.get("schema_version") == 1, "Unsupported narrative reading schema")
        require(document.get("word_by_word_complete") is False,
                "Narrative notes cannot imply exhaustive word coverage")
        require(document.get("status") == "provisional_narrative"
                and document.get("independently_reviewed") is False,
                "Narrative review status lacks a supported review record")
        note = local_path(root, document["note_path"])
        require(note.is_file() and len(note.read_text(encoding="utf-8")) > 100,
                "Narrative note is missing or empty")
        require(document.get("source_refs") and all(s.get("url", "").startswith("https://")
                for s in document["source_refs"]), "Narrative source evidence is missing")
        for passage in document["passages"]:
            identifier = passage["id"]
            require(identifier in passages and identifier not in annotated,
                    "Absent or duplicate narrative passage: " + identifier)
            require(passages[identifier]["work_id"] == document["work_id"],
                    "Narrative passage assigned to wrong work")
            require(passage.get("translation") and passage.get("analysis"),
                    "Narrative passage lacks a translation or explanation")
            annotated[identifier] = {**passage, "work_id": document["work_id"],
                "status": document["status"], "word_by_word_complete": False,
                "independently_reviewed": document["independently_reviewed"],
                "source_refs": document["source_refs"], "note_path": document["note_path"]}
        if document["work_id"] == "mandukya-upanishad":
            require([row["id"] for row in document["passages"]] ==
                    [f"mandukya.gretil.{i:02}" for i in range(1, 13)],
                    "Māṇḍūkya narrative note does not cover exactly the twelve primary passages")
    return annotated


def validate_generated_data(root, config, works, sources, records, passages, readings, documents, rv_counts, narratives):
    by_work = Counter(record["work_id"] for record in records)
    completed = {key for key, value in readings.items() if reading_status(value) != "draft"}
    read_counts = Counter(passages[key]["work_id"] for key in completed)
    narrative_counts = Counter(passages[key]["work_id"] for key in narratives)
    token_studies = {}
    for path in sorted((root/'data/word-ledgers').glob('*.json')):
        document = read_json(path)
        if document.get('source_token_accounting_complete') is True:
            for row in document['passages']:
                require(row['id'] in passages and row['id'] not in token_studies, 'Unknown or repeated token-ledger passage')
                token_studies[row['id']] = {**row, 'work_id':document['work_id']}
    token_counts = Counter(row['work_id'] for row in token_studies.values())
    source_views = [json.loads(line) for path in sorted((root/'corpus/source-views').glob('*.jsonl'))
                    for line in path.read_text().splitlines() if line.strip()]
    view_counts = Counter(row['work_id'] for row in source_views)
    translations = [json.loads(line) for path in sorted((root/'corpus/translations').glob('*.jsonl'))
                    for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
    translation_counts = Counter(row['work_id'] for row in translations)
    independent = sum(1 for value in readings.values()
                      if value.get("status") == "independently_reviewed" and value.get("reviewer"))
    acquired = defaultdict(list)
    for source_id, source in sources.items():
        work_id = config["source_to_work"].get(source_id)
        if (work_id and source.get("local_files") and source.get("text_type") != "translation"
                and source.get("coverage", {}).get("counts_as_acquired_primary") is not False):
            acquired[work_id].append(source_id)
    expected = {"schema_version": 1, "as_of": config["as_of"],
                "catalogued_works": len(works), "acquired_work_records": len(acquired),
                "structured_passages": len(records), "first_pass_passages": len(completed),
                "reading_packet_passages": len(readings), "draft_passages": len(readings)-len(completed),
                "narrative_passages": len(narratives),
                "source_views":len(source_views),
                "translation_records":len(translations),
                "translation_works":len(translation_counts),
                "translation_by_work":dict(translation_counts),
                "translation_records_by_kind":dict(Counter(row['unit_kind'] for row in translations)),
                "source_token_study_passages":len(token_studies),
                "source_graphic_tokens_accounted":sum(len(r['source_tokens']) for r in token_studies.values()),
                "source_token_analysis_groups":sum(len(r['analysis_groups']) for r in token_studies.values()),
                "source_token_teaching_components":sum(len(g['components']) for r in token_studies.values() for g in r['analysis_groups']),
                "word_annotations": sum(len(v.get("words", [])) for v in readings.values()),
                "source_padapatha_units_annotated": sum(v.get("source_pada_unit_count", 0) for v in readings.values()),
                "independently_reviewed_passages": independent,
                "rigveda": {**rv_counts, "editions": 2, "first_pass_passages": read_counts[RV_WORK]},
                "structured_by_work": dict(by_work), "scope_note": config["scope_note"]}
    progress = read_json(root / "data/progress.json")
    for name, value in expected.items():
        require(progress.get(name) == value, f"Progress differs from actual data: {name}")
    index = read_json(root / "data/collection-index.json")["works"]
    indexed = keyed(index, "collection-index work")
    require(list(indexed) == list(works), "Generated collection index differs from catalogue IDs/order")
    for work_id, original in works.items():
        projected = {**original, "source_ids": acquired.get(work_id, []),
                     "structured_passages": by_work[work_id], "first_pass_passages": read_counts[work_id],
                     "narrative_passages": narrative_counts[work_id],
                     "source_token_study_passages":token_counts[work_id],
                     "source_view_count":view_counts[work_id],
                     "availability": "structured" if by_work[work_id] else
                     "acquired, segmentation pending" if acquired.get(work_id) else "catalogued",
                     "reading_status": "source-token first pass, philological review pending" if token_counts[work_id] else "in progress" if read_counts[work_id] else
                     "narrative first pass, word analysis pending" if narrative_counts[work_id] else "unstarted"}
        require(indexed[work_id] == projected, f"Stale generated catalogue entry: {work_id}")
    checkpoint = read_json(root / "data/reading-checkpoint.json")
    next_rv = next((r["id"] for r in records if r["work_id"] == RV_WORK and r["id"] not in completed), None)
    next_packet = next((r["id"] for r in records if r["work_id"] == RV_WORK and r["id"] not in readings), None)
    checks = {"as_of": config["as_of"], "next_passage": next_rv,
              "next_unprocessed_passage": next_packet, "draft_count": len(readings)-len(completed),
              "completed_first_pass": sorted(completed), "independent_review_count": independent,
              "completed_source_token_first_pass":sorted(token_studies),
              "source_token_open_questions":[{"passage_id":key,"questions":value.get('open_questions',[])}
                for key,value in token_studies.items() if value.get('open_questions')],
              "unresolved": [{"passage_id": key, "questions": value["open_questions"]}
                             for key, value in readings.items() if value.get("open_questions")],
              "hymn_open_questions": [{"id": d["id"], "questions": d["open_questions"]}
                                      for d in documents if d.get("open_questions")]}
    for name, value in checks.items():
        require(checkpoint.get(name) == value, f"Reading checkpoint differs from actual readings: {name}")
    graph = read_json(root / "data/knowledge-graph.json")
    nodes = keyed(graph["nodes"], "graph node")
    require(set(works) <= set(nodes), "Graph omits catalogue nodes")
    for edge in graph["edges"]:
        require(edge["source"] in nodes and edge["target"] in nodes,
                f"Graph edge has a missing endpoint: {edge}")
    edges = Counter((e["source"], e["target"], e["type"]) for e in graph["edges"])
    for work_id, work in works.items():
        for relation in work.get("relationships", []):
            require(edges[(work_id, relation["target_id"], relation["type"])],
                    f"Graph omits catalogue relationship for {work_id}")
    expected_terms = Counter()
    for identifier, reading in readings.items():
        require(edges[(passages[identifier]["work_id"], identifier, "contains")] == 1,
                f"Graph has incorrect containment for {identifier}")
        for word in reading.get("words", []):
            lemma = word.get("lemma") or word.get("surface", "")
            term_id = "lexeme:" + hashlib.sha256(lemma.encode("utf-8")).hexdigest()[:16]
            expected_terms[(identifier, term_id, "annotated_with_lemma")] += 1
            require(nodes.get(term_id, {}).get("label") == lemma, f"Graph lemma label differs: {lemma}")
    require(Counter({k: v for k, v in edges.items() if k[2] == "annotated_with_lemma"}) == expected_terms,
            "Graph lexical edges differ from actual word entries")
    return progress, index, graph


class ReaderHTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts, self.styles, self.ids = [], [], []
        self.active = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.ids.append(attributes["id"])
        if tag in ("script", "style"):
            self.active, self.parts = tag, []

    def handle_endtag(self, tag):
        if tag == self.active:
            (self.scripts if tag == "script" else self.styles).append("".join(self.parts))
            self.active = None

    def handle_data(self, data):
        if self.active:
            self.parts.append(data)


def validate_html(root, config, sources, records, readings, progress, index, graph, narratives):
    path = root / "build/collection.html"
    require(path.is_file(), "Offline reader is missing. Run python scripts/build.py first.")
    html = path.read_text(encoding="utf-8")
    require(not any(marker in html for marker in ("__STYLE__", "__DATA__", "__SCRIPT__")),
            "Offline reader contains unresolved build markers")
    reader = ReaderHTML()
    reader.feed(html)
    require(len(reader.ids) == len(set(reader.ids)), "Offline reader contains duplicate HTML IDs")
    require({"reader-results", "desk-content", "collection-tree", "work-detail",
             "view-scope", "study-overview", "scope-members", "study-method"} <= set(reader.ids),
            "Offline reader is missing required UI containers")
    data_scripts = [s.strip() for s in reader.scripts if s.strip().startswith("window.ZOURNEY =")]
    require(len(data_scripts) == 1, "Offline reader must embed exactly one collection data bundle")
    payload = data_scripts[0].split("=", 1)[1].lstrip()
    bundle, end = json.JSONDecoder().raw_decode(payload)
    require(payload[end:].strip() in ("", ";"), "Unexpected code after embedded collection data")
    for name, value in {"meta": {"date": config["as_of"], "scope_note": config["scope_note"]},
                        "sources": list(sources.values()), "works": index, "progress": progress,
                        "readings": {k: v for k, v in readings.items() if reading_status(v) != "draft"}, "narrative_readings": narratives, "graph": graph,
                        "study": read_json(root / "data/study-progress.json")}.items():
        require(bundle.get(name) == value, f"Offline reader embeds stale {name}")
    displayed = keyed(bundle.get("passages", []), "embedded passage")
    require(list(displayed) == [r["id"] for r in records], "Offline reader passages differ in IDs/order")
    for record in records:
        shown = displayed[record["id"]]
        require(shown.get("work_id") == record["work_id"] and shown.get("source_id") == record["source_id"],
                f"Offline reader provenance differs: {record['id']}")
        if record["work_id"] == RV_WORK:
            iast = "\n".join(p["text"] for p in record["versions"]["aufrecht"]["segments"])
            deva = "\n".join(p["text"] for p in record["versions"]["eichler"]["segments"])
        elif record.get("script") in {"Deva", "Devanagari", "sa-Deva"}:
            iast, deva = "", record["text"]
        else:
            iast, deva = record["text"], ""
        require(shown.get("text_iast") == iast and shown.get("text_deva") == deva,
                f"Offline reader changed source passage text: {record['id']}")
        for key in ("source_notes", "source_warnings", "related_source_material", "source_segments", "source_segment_boundaries"):
            require(shown.get(key, []) == record.get(key, []),
                    f"Offline reader lost {key}: {record['id']}")
        for key in ("passage_unit", "unit_kind", "source_record_kind", "source_encoding_status", "edition_status"):
            require(shown.get(key) == record.get(key),
                    f"Offline reader lost source-unit qualification {key}: {record['id']}")
        if record.get("navigation"):
            require(shown.get("navigation") == record["navigation"],
                    f"Offline reader changed source navigation: {record['id']}")
    app = (root / "web/app.js").read_text(encoding="utf-8").strip()
    style = (root / "web/styles.css").read_text(encoding="utf-8").strip()
    require(app in [s.strip() for s in reader.scripts], "Offline reader JavaScript is stale or absent")
    require(style in [s.strip() for s in reader.styles], "Offline reader stylesheet is stale or absent")


def validate(root, standalone=False):
    config = read_json(root / "data/collection-config.json")
    catalogue = read_json(root / "data/text-catalogue.json")
    register = read_json(root / "data/source-register.json")
    for name, document in (("config", config), ("catalogue", catalogue), ("source register", register)):
        require(document.get("schema_version") == 1, f"Unsupported {name} schema version")
    works, sources = keyed(catalogue["works"], "catalogue work"), keyed(register["sources"], "source")
    validate_catalogue(works)
    files = validate_sources(root, sources, works, config)
    records, passages = load_passages(root, works, sources)
    rv_counts = validate_rigveda(root, records, config)
    validate_katha(root, records, sources)
    from validate_prose import validate_prose
    prose = validate_prose(root)
    additional = validate_additional(root, records, sources)
    from validate_vedic_prose import validate_vedic_prose
    vedic_prose = validate_vedic_prose(root)
    from validate_samhitas import validate_samhitas
    samhitas = validate_samhitas(root)
    from audit_taittiriya_glyphs import build_audit as rebuild_taittiriya_glyph_audit
    taittiriya_glyphs = rebuild_taittiriya_glyph_audit(root)
    require(read_json(root / "data/taittiriya-glyph-audit.json") == taittiriya_glyphs,
            "Taittiriya encoding audit differs from the preserved source")
    from validate_khilani import validate_khilani
    khilani = validate_khilani(root)
    from validate_kathaka_views import validate_kathaka_views
    kathaka_views = validate_kathaka_views(root)
    from validate_maitrayani import validate_maitrayani
    maitrayani = validate_maitrayani(root)
    from validate_satapatha import validate_satapatha
    satapatha = validate_satapatha(root)
    from validate_satapatha_wiki import validate_satapatha_wiki
    satapatha_wiki = validate_satapatha_wiki(root)
    from validate_historical_sanskrit_scans import validate_historical_sanskrit_scans
    historical_sanskrit = validate_historical_sanskrit_scans(root)
    from validate_jaiminiya_upanisad_brahmana import validate_jaiminiya_upanisad_brahmana
    jaiminiya_upanishad_brahmana = validate_jaiminiya_upanisad_brahmana(root)
    from validate_more_vedic_prose import validate_more_vedic_prose
    more_vedic_prose = validate_more_vedic_prose(root)
    from validate_english_translations import validate_english_translations
    english = validate_english_translations(root)
    from validate_english_prose import validate_english_prose
    english_prose = validate_english_prose(root)
    from validate_more_upanishad_english import validate_more_upanishad_english
    more_upanishad_english = validate_more_upanishad_english(root)
    from validate_historical_upanishad_english import validate_historical_upanishad_english
    historical_upanishad_english = validate_historical_upanishad_english(root)
    from validate_rigveda_english import validate_rigveda_english
    english_rigveda = validate_rigveda_english(root)
    from validate_wilson_supplements import validate_wilson_supplements
    wilson_supplements = validate_wilson_supplements(root)
    from validate_word_ledgers import validate_all as validate_word_ledgers
    word_ledgers = validate_word_ledgers(root)
    from validate_upanishads import validate as validate_upanishads
    upanishads = validate_upanishads(root)
    readings, documents = validate_readings(root, passages)
    narratives = validate_narrative_readings(root, passages)
    progress, index, graph = validate_generated_data(root, config, works, sources, records,
                                                    passages, readings, documents, rv_counts, narratives)
    from validate_study_scope import validate_study_scope
    study = validate_study_scope(root)
    from source_plan import update as check_source_plan
    check_source_plan(root)
    from validate_store import validate_store
    library_store = validate_store(root=root)
    from validate_knowledge import validate_knowledge
    knowledge = validate_knowledge(root=root)
    from source_evaluation import update as check_source_evaluation
    from research_cases import update as check_research_cases
    check_source_evaluation(root)
    check_research_cases(root)
    from validate_source_views import validate_source_views
    source_views = validate_source_views(root=root)
    if standalone:
        validate_html(root, config, sources, records, readings, progress, index, graph, narratives)
    return {"vendored_files_verified": files, "catalogue_records": len(works),
            "normalized_passages": len(records), "rigveda": rv_counts, "katha_verses": 119,
            "prose_witnesses": prose, "additional_structured_witnesses": additional,
            "vedic_prose_witnesses": vedic_prose,
            "samhita_witnesses": samhitas,
            "taittiriya_glyph_inventory":taittiriya_glyphs["counts"],
            "khilani_witness":khilani,
            "kathaka_source_views":kathaka_views,
            "maitrayani_witnesses":maitrayani,
            "satapatha_witnesses":satapatha,
            "satapatha_wikisource_book12":satapatha_wiki,
            "historical_sanskrit_scans":historical_sanskrit,
            "jaiminiya_upanishad_brahmana":jaiminiya_upanishad_brahmana,
            "more_vedic_prose":more_vedic_prose,
            "english_translation_witnesses":english,
            "english_vedic_prose":english_prose,
            "more_upanishad_english":more_upanishad_english,
            "historical_upanishad_english":historical_upanishad_english,
            "english_rigveda_witness":english_rigveda,
            "wilson_rigveda_supplements":wilson_supplements,
            "source_token_ledgers":word_ledgers,
            "upanishad_witnesses": upanishads,
            "upanishad_scope": study,
            "first_pass_passages": progress["first_pass_passages"],
            "narrative_passages": len(narratives),
            "pedagogical_entries": progress["word_annotations"],
            "source_padapatha_units": progress["source_padapatha_units_annotated"],
            "independent_reviews": progress["independently_reviewed_passages"],
            "library_store": library_store, "knowledge": knowledge, "source_views": source_views,
            "standalone_export_checked": standalone}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root (default: this checkout)")
    parser.add_argument("--standalone", action="store_true", help="Also validate build/collection.html when explicitly exported")
    args = parser.parse_args()
    try:
        result = validate(args.root.resolve(), standalone=args.standalone)
    except (InvalidCollection, AssertionError, OSError, KeyError, TypeError, ValueError, ET.ParseError) as error:
        print(f"VALIDATION FAILED: {error}", file=sys.stderr)
        return 1
    print("Collection integrity checks passed.")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
