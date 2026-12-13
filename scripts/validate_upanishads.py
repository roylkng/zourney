#!/usr/bin/env python3
"""Validate captured Upanishad bytes and exact source-span accounting offline.

This checks acquisition and segmentation, not Sanskrit correctness or a complete
critical edition. It does not promote any reading or human-review status.
"""
from __future__ import annotations

from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {"t": "http://www.tei-c.org/ns/1.0"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_source(root, witness):
    path = root / witness["path"]
    raw = path.read_bytes()
    require(len(raw) == witness["bytes"], f"Byte length changed: {path}")
    require(sha(raw) == witness["sha256"], f"Source hash changed: {path}")
    if "page_id" in witness:
        page = json.loads(raw)["query"]["pages"][str(witness["page_id"])]
        rev = page["revisions"][0]
        require(rev["revid"] == witness["revision_id"], f"Wrong pinned revision: {witness['source_id']}")
        require(rev["timestamp"] == witness["revision_timestamp"], "Revision timestamp changed")
        require(rev.get("sha1") == witness["revision_sha1"], "MediaWiki content sha1 changed")
        require(page["title"] == witness["title"], "Pinned page identity changed")
        text = rev["slots"]["main"]["*"]
        require(sha(text.encode()) == witness["content_sha256"], "Revision text sha256 changed")
        require(not re.search(r"TITUS|republication|all rights reserved|not be reproduced|no bulk", text, re.I),
                f"Source-specific rights notice needs review: {witness['source_id']}")
        return text
    tree = ET.fromstring(raw)
    licences = tree.findall(".//t:licence", NS)
    require(any(n.get("target") == witness["license_url"] for n in licences), "TEI licence differs from manifest")
    return "".join(tree.find(".//t:body", NS).itertext())


def validate(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / "data/upanishad-witnesses.json").read_text())
    audits = json.loads((root / "data/upanishad-import-audit.json").read_text())["witnesses"]
    witnesses = manifest["witnesses"]
    by_source = {w["source_id"]: w for w in witnesses}
    require(len(by_source) == len(witnesses), "Duplicate witness source id")
    audit_by_source = {a["source_id"]: a for a in audits}
    require(len(audit_by_source) == len(audits), "Duplicate audit source id")
    require(set(audit_by_source) == set(by_source), "Audit/source inventory differs")
    sources = {s["id"]: s for s in manifest["sources"]}
    require(len(sources) == len(manifest["sources"]), "Duplicate source-register id")
    require(set(by_source) <= set(sources), "A witness lacks a register-ready source")

    outputs, expected_by_file, rows_by_source, ids = {}, defaultdict(set), defaultdict(list), set()
    for w in witnesses:
        spec = w.get("normalization")
        if spec:
            expected_by_file[spec["output_path"]].add(w["source_id"])
    for relative, source_ids in expected_by_file.items():
        records = [json.loads(line) for line in (root / relative).read_text().splitlines()]
        outputs[relative] = records
        require(set(r["source_id"] for r in records) == source_ids, f"Unexpected/missing source in {relative}")
        for row in records:
            require(row["id"] not in ids, f"Duplicate normalized record id: {row['id']}")
            ids.add(row["id"])
            rows_by_source[row["source_id"]].append(row)

    total_source_chars = 0
    normalized_witnesses = 0
    primary_kind_counts = Counter()
    for witness in witnesses:
        sid = witness["source_id"]
        source = read_source(root, witness)
        audit = audit_by_source[sid]
        require(audit["source_sha256"] == witness["sha256"], f"Audit hash differs: {sid}")
        registered = sources[sid]
        file = next((f for f in registered["local_files"] if f["path"] == witness["path"]), None)
        require(file is not None and file["sha256"] == witness["sha256"] and file["bytes"] == witness["bytes"],
                f"Register-ready bytes differ: {sid}")
        require(witness["work_id"] in registered["work_ids"], f"Register-ready work identity differs: {sid}")
        require(registered["coverage"]["counts_as_acquired_primary"] == witness["counts_as_acquired_primary"],
                f"Acquisition semantics differ: {sid}")
        if witness["coverage_state"] == "acquired_index_only":
            require(witness["counts_as_acquired_primary"] is False and witness["normalization"] is None,
                    f"Index-only source counted as primary: {sid}")
        if not witness.get("normalization"):
            require(not rows_by_source[sid], f"Unnormalized source has rows: {sid}")
            continue

        normalized_witnesses += 1
        total_source_chars += len(source)
        rows = rows_by_source[sid]
        expected = witness["normalization"]["expected_records"]
        require(len(rows) == expected == audit["record_count"], f"Record count differs: {sid}")
        require(audit["reading_count"] == 0 and audit["independent_human_review_count"] == 0,
                f"Acquisition audit claims reading/review: {sid}")
        require(audit["source_chars"] == len(source) and audit["source_projection_sha256"] == sha(source.encode()),
                f"Audit projection differs: {sid}")
        parts = audit["source_partition"]
        cursor = 0
        row_parts = defaultdict(list)
        for part in parts:
            require(part["start"] == cursor < part["end"] <= len(source), f"Gap/overlap in partition: {sid}")
            require(part["source_text"] == source[part["start"]:part["end"]], f"Changed partition text: {sid}")
            cursor = part["end"]
            if part.get("record_id"):
                row_parts[part["record_id"]].append(part)
        require(cursor == len(source), f"Unaccounted trailing source text: {sid}")
        require("".join(p["source_text"] for p in parts) == source, f"Source reconstruction failed: {sid}")
        require(set(row_parts) == {r["id"] for r in rows}, f"Partition record inventory differs: {sid}")
        require(audit["source_labels"] == [r["source_ref"] for r in rows], f"Source labels differ: {sid}")
        for row in rows:
            start, end = row["source_span"]["start"], row["source_span"]["end"]
            require(0 <= start < end <= len(source), f"Bad source span: {row['id']}")
            require(row["source_text"] == source[start:end], f"Normalized source text differs: {row['id']}")
            require("".join(p["source_text"] for p in row_parts[row["id"]]) == row["source_text"],
                    f"Record/source partition differs: {row['id']}")
            require(row["source_sha256"] == witness["sha256"] and row["work_id"] == witness["work_id"],
                    f"Record provenance/identity differs: {row['id']}")
            require(bool(row["text"].strip()), f"Empty primary display: {row['id']}")
            require(row["text_type"] == "primary", f"Wrong text type: {row['id']}")
            primary_kind_counts[row["source_record_kind"]] += 1
            for annotation in row.get("source_annotations", []):
                require(source[annotation["start"]:annotation["end"]] == annotation["source_text"],
                        f"Annotation source span differs: {row['id']}")
                require(annotation["source_text"] not in row["text"], f"Editorial inset leaked into primary display: {row['id']}")
            if row.get("source_choices"):
                require(row.get("regularized_text"), f"TEI choices lack separate regularized reading: {row['id']}")

    # Source-specific invariants address known risks, not generic schema alone.
    mandukya = audit_by_source["gretil-mandukya-samuels"]
    require(mandukya["separate_karika_verse_labels"] == list(range(1, 30)), "Mandukya/Karika separation differs")
    require(len(rows_by_source["gretil-mandukya-samuels"]) == 12, "Mandukya primary count differs")
    require({r["source_ref"] for r in rows_by_source["gretil-kaivalya"]} ==
            {f"KaivUp_{n}" for n in range(1, 25)} | {"KaivUp_14*", "KaivUp_23*", "KaivUp_unnumbered_after_23star"},
            "Kaivalya starred or unnumbered material lost")
    require(Counter(r["location"]["chapter"] for r in rows_by_source["wikisource-kena"]) == {1: 9, 2: 5, 3: 12, 4: 9},
            "Kena source numbering differs")
    require(Counter(r["location"]["chapter"] for r in rows_by_source["wikisource-kausitaki"]) == {1: 6, 2: 15, 3: 9, 4: 20},
            "Kausitaki source numbering differs")
    require([r["witness_occurrence"] for r in rows_by_source["wikisource-maitri"]] == [1, 2, 3],
            "Maitri repeated versions collapsed or reordered")
    for chapter, count in enumerate([16, 13, 12, 11, 7, 8], 1):
        rows = rows_by_source[f"wikisource-prasna-q{chapter}"]
        require([r["location"]["passage"] for r in rows] == list(range(1, count + 1)), "Prasna passage sequence differs")
    recovered = rows_by_source["wikisource-prasna-q3"][3]
    require(recovered["source_ref_status"] == "editorial_address_recovered_from_sequence_and_parallel" and
            "unlabelled" in recovered["source_ref"], "Prasna3.4 missing source numeral concealed")
    q29 = rows_by_source["wikisource-prasna-q2"][8]
    require("इन्द्रस्त्वं प्राण" in q29["text"] and "ज्योतिषां पतिः" in q29["text"], "Prasna2.9 witness identity differs")
    jabali = rows_by_source["wikisource-jabali-compilation"][0]
    require("जाबालिं पैप्पलादिः पप्रच्छ" in jabali["text"] and "जाबाल्युपनिषत्समाप्ता" in jabali["text"],
            "Jabali scoped source identity differs")
    require("गणेशपूर्वतापिन्युपनिषत्" not in jabali["text"], "Adjacent compilation work leaked into Jabali")
    index_only = sorted(w["source_id"] for w in witnesses if not w["counts_as_acquired_primary"])
    require(len(index_only) == 3, "Navigation-only inventory changed and needs explicit review")

    summary = {
        "witnesses": len(witnesses), "sources": len(sources),
        "captured_primary_witnesses": sum(w["counts_as_acquired_primary"] for w in witnesses),
        "captured_work_ids": len({w["work_id"] for w in witnesses if w["counts_as_acquired_primary"]}),
        "index_only_sources": index_only, "normalized_witness_components": normalized_witnesses,
        "normalized_files": len(outputs), "normalized_records": len(ids),
        "record_kind_counts": dict(primary_kind_counts),
        "audited_source_characters": total_source_chars,
        "independent_human_review_count": 0,
        "scope": "Acquired bytes and source segmentation only. Completeness, critical collation, translation and word-by-word reading are not certified.",
    }
    return summary


if __name__ == "__main__":
    print(json.dumps(validate(), ensure_ascii=False, indent=2))
