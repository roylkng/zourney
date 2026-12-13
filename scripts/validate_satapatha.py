#!/usr/bin/env python3
"""Independently account for every source character and every numeric label."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_satapatha(root=ROOT):
    root = Path(root)
    read = lambda name: json.loads((root / name).read_text())
    manifest = read("data/satapatha-witnesses.json")
    report = read("data/satapatha-import-audit.json")
    rows = [json.loads(line) for line in (root / manifest["output_path"]).read_text().splitlines()]
    require(len({row["id"] for row in rows}) == len(rows), "Duplicate Śatapatha source unit ID")
    require(manifest["missing_books"] == report["missing_books"] == [12], "Missing Śatapatha book concealed")
    expected_books = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14]
    require(manifest["source_books"] == report["source_books"] == expected_books, "Śatapatha component inventory changed")
    require([w["book"] for w in manifest["witnesses"]] == expected_books, "Witness list differs from book inventory")
    by_source = defaultdict(list)
    for row in rows:
        by_source[row["source_id"]].append(row)
    audits = {a["source_id"]: a for a in report["witnesses"]}
    chars, malformed, anomalies, unbracketed = 0, 0, 0, 0
    for witness in manifest["witnesses"]:
        raw = (root / witness["path"]).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == witness["sha256"] and len(raw) == witness["bytes"], "Changed Śatapatha source")
        meta = (root / witness["metadata_path"]).read_bytes()
        require(hashlib.sha256(meta).hexdigest() == witness["metadata_sha256"], "Changed TextGrid fixity metadata")
        metadata = ET.fromstring(meta)
        fields = {node.tag.rsplit("}", 1)[-1]: node.text for node in metadata.iter()}
        require(int(fields["extent"]) == len(raw) and fields["messageDigest"] == hashlib.md5(raw).hexdigest(), "Repository fixity mismatch")
        require(fields["textgridUri"] == "textgrid:" + witness["textgrid_id"] and fields["revision"] == "0", "Repository revision mismatch")
        xml = ET.fromstring(raw)
        body = xml.find(".//{http://www.tei-c.org/ns/1.0}body")
        source = "".join(body.itertext())
        audit = audits[witness["source_id"]]
        require(len(source) == witness["body_characters"] == audit["body_characters"], "Parsed body length differs")
        require(hashlib.sha256(source.encode()).hexdigest() == audit["body_sha256"], "Parsed body digest differs")
        body_blocks = [node for node in body.iter() if node.tag.rsplit("}", 1)[-1] in {"ab", "head"}]
        label_texts, pending_label = [], None
        source_content = []
        raw_anomalies = []
        for block in body_blocks:
            require(len(block) == 0, "Unexpected nested source markup")
            value = (block.text or "").strip()
            if not value:
                continue
            if all(c in "0123456789.[]" for c in value):
                pending_label = value
            else:
                if pending_label is not None:
                    label_texts.append(pending_label)
                    pending_label = None
                source_content.append(block.text)
                if value[0].isdigit():
                    raw_anomalies.append(block.text)
        units = by_source[witness["source_id"]]
        require([row["source_ref"] for row in units] == label_texts, "Source numeric labels dropped, altered or reordered")
        require(len(units) == audit["source_units"] and len(set(label_texts)) == audit["distinct_source_labels"], "Source-unit counts differ")
        require(len(units) == witness["expected_source_units"], "Independent source-boundary count differs")
        primary_texts = []
        seen, counts = Counter(), Counter(label_texts)
        for index, row in enumerate(units, 1):
            require(row["work_id"] == manifest["work_id"] == witness["work_id"], "Work identity changed")
            require(row["source_path"] == witness["path"] and row["source_sha256"] == witness["sha256"], "Record provenance differs")
            require(row["source_version"] == "textgrid:" + witness["textgrid_id"], "Record revision differs")
            require(row["source_sequence"] == index and row["location"] == {"book": witness["book"], "source_unit": index}, "Source order differs")
            start, end = row["source_span"]["start"], row["source_span"]["end"]
            require(row["source_text"] == source[start:end] and start < end, "Source unit characters changed")
            values = [source[span["start"]:span["end"]] for span in row["source_primary_spans"]]
            require(all(start <= span["start"] < span["end"] <= end for span in row["source_primary_spans"]), "Primary span outside source unit")
            require(row["text"] == " ".join(" ".join(values).split()), "Display alters source wording")
            primary_texts.extend(values)
            seen[row["source_ref"]] += 1
            require(row["source_occurrence"] == seen[row["source_ref"]] and row["source_occurrence_count"] == counts[row["source_ref"]], "Label occurrence lost")
            require(row["canonical_address_verified"] is False and row["reading_status"] == "unstarted" and row["independently_reviewed"] is False, "Import falsely certifies an address or study")
            parsed = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)\.(?:\[(\d+)\]|(\d+))", row["source_ref"])
            if parsed:
                address = [int(parsed[i]) for i in (1, 2, 3)] + [int(parsed[4] or parsed[5])]
                require(row["parsed_source_address"] == address, "Regular source address changed")
                require(row["source_address_granularity"] == "source_paragraph", "Paragraph address granularity differs")
                unbracketed += parsed[5] is not None
            elif re.fullmatch(r"\d+\.\d+\.\d+\.?", row["source_ref"]):
                require(row["source_address_granularity"] == "source_section", "Section address falsely promoted to paragraph")
                require(row["parsed_source_address"] == [int(n) for n in row["source_ref"].rstrip(".").split(".")], "Section address changed")
            else:
                require(row["parsed_source_address"] is None and row["label_status"] == "malformed_source_label_unresolved", "Malformed label silently repaired")
                malformed += 1
        require(primary_texts == source_content, "Source primary blocks omitted, duplicated or reordered")
        require([entry["text"] for entry in audit["inline_numeric_anomalies"]] == raw_anomalies, "Fused numeric prefix concealed")
        anomalies += len(raw_anomalies)
        cursor = 0
        ids = {row["id"]: row for row in units}
        for part in audit["partition"]:
            require(part["start"] == cursor < part["end"] <= len(source), "Body partition has a gap or overlap")
            excerpt = source[part["start"]:part["end"]]
            require(hashlib.sha256(excerpt.encode()).hexdigest() == part["sha256"], "Partition digest differs")
            if part["kind"] == "source_unit":
                require(ids[part["record_id"]]["source_text"] == excerpt, "Partition source unit differs")
            cursor = part["end"]
        require(cursor == len(source), "Body reconstruction is incomplete")
        chars += len(source)
    require(report["source_units"] == len(rows), "Combined source-unit count differs")
    require(len(rows) == 7194, "Independent pinned source-boundary total differs")
    require(report["canonical_paragraph_count_certified"] is False and report["reading_records_added"] == 0, "Import is counted as reading")
    return {"book_components": len(expected_books), "missing_books": [12], "source_units": len(rows),
            "body_characters_reconstructed": chars, "malformed_labels_retained": malformed,
            "unbracketed_labels_retained": unbracketed, "inline_numeric_anomalies_retained": anomalies,
            "reading_records_added": 0, "independent_reviews_added": 0}


if __name__ == "__main__":
    print(json.dumps(validate_satapatha(), ensure_ascii=False, indent=2))
