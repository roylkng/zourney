#!/usr/bin/env python3
"""Check source-token ledgers against immutable corpus text, not against themselves.

The checks establish character and token accounting. They do not certify the
linguistic analyses, their interpretation, or independent human review.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source_tokens(text):
    """Independently derive graphic token spans by scanning individual characters."""
    result = []
    start = None
    for i, character in enumerate(text):
        separator = character.isspace() or character == "|"
        if separator and start is not None:
            result.append((start, i, text[start:i]))
            start = None
        elif not separator and start is None:
            start = i
    if start is not None:
        result.append((start, len(text), text[start:]))
    return result


def load_corpus(root):
    corpus = {}
    for path in sorted((root / "corpus/normalized").glob("*.jsonl")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            record = json.loads(line)
            require(record["id"] not in corpus,
                    f"Duplicate canonical passage {record['id']} at {path}:{number}")
            corpus[record["id"]] = record
    return corpus


def validate_document(document, corpus, root=ROOT):
    label = document.get("ledger_id", "unknown ledger")
    require(document.get("schema_version") == 1, f"{label}: unsupported schema")
    require(document.get("status") == "provisional_source_token_accounting",
            f"{label}: unsupported review status")
    require(document.get("source_token_accounting_complete") is True,
            f"{label}: explicit accounting status is required")
    require(document.get("independently_reviewed") is False,
            f"{label}: independent review cannot be inferred from this ledger")
    require((root / document["note_path"]).is_file(), f"{label}: missing readable note")
    for field in ("unit_definition", "span_convention", "sandhi_policy",
                  "compound_policy", "completeness_scope", "source_boundary"):
        require(document.get("method", {}).get(field), f"{label}: missing {field}")
    require(document.get("source_refs"), f"{label}: absent source references")
    ids = [p["id"] for p in document["passages"]]
    require(len(ids) == len(set(ids)), f"{label}: duplicate passage")
    if document.get("coverage_scope") == "complete_selected_primary_witness":
        selected = {identifier for identifier, source in corpus.items()
                    if source.get("work_id") == document["work_id"]
                    and source.get("source_id") == document["source_id"]}
        require(set(ids) == selected and bool(selected),
                f"{label}: complete-witness claim does not cover the canonical witness")
    totals = dict(passages=len(ids), source_graphic_tokens=0,
                  analysis_groups=0, teaching_components=0, independent_reviews=0)
    all_ids = set()
    registered = {s["id"]: s for s in json.loads(
        (root / "data/source-register.json").read_text(encoding="utf-8"))["sources"]}
    source = registered.get(document["source_id"])
    require(source is not None, f"{label}: unregistered source")
    for passage in document["passages"]:
        pid = passage["id"]
        require(pid in corpus, f"{pid}: missing canonical passage")
        canonical = corpus[pid]
        require(canonical["work_id"] == document["work_id"], f"{pid}: wrong work")
        require(canonical["source_id"] == document["source_id"], f"{pid}: wrong source")
        require(passage["source_field"] == "text", f"{pid}: unsupported source field")
        text = canonical["text"]
        require(passage["text"] == text, f"{pid}: source display changed")
        require(passage["text_sha256"] == hashlib.sha256(text.encode("utf-8")).hexdigest(),
                f"{pid}: display checksum mismatch")
        require(passage["source_snapshot_sha256"] == canonical["source_sha256"],
                f"{pid}: source identity mismatch")
        require(passage["raw_source_span"] == canonical["source_span"],
                f"{pid}: raw source-span provenance mismatch")
        require(passage["source_path"] == canonical["source_path"],
                f"{pid}: source path mismatch")
        snapshots = [f for f in source["local_files"] if f["path"] == passage["source_path"]]
        require(len(snapshots) == 1, f"{pid}: source snapshot not uniquely registered")
        actual_hash = hashlib.sha256((root / passage["source_path"]).read_bytes()).hexdigest()
        require(actual_hash == snapshots[0]["sha256"] == passage["source_snapshot_sha256"],
                f"{pid}: original source bytes differ from the registered witness")

        tokens = passage["source_tokens"]
        actual_tokens = [(t["start"], t["end"], t["text"]) for t in tokens]
        require(actual_tokens == source_tokens(text), f"{pid}: graphic token coverage mismatch")
        token_by_id = {t["id"]: t for t in tokens}
        require(len(token_by_id) == len(tokens), f"{pid}: duplicate source token ID")
        require(not (all_ids & set(token_by_id)), f"{pid}: cross-passage token ID collision")
        all_ids.update(token_by_id)

        position = 0
        partition_token_ids = []
        for part in passage["character_partition"]:
            start, end = part["start"], part["end"]
            require(start == position and start < end <= len(text),
                    f"{pid}: character partition gap, overlap or invalid bounds")
            value = text[start:end]
            require(part["text"] == value, f"{pid}: character span altered")
            if part["kind"] == "whitespace":
                require(value.isspace(), f"{pid}: hidden source text in whitespace span")
            elif part["kind"] == "punctuation":
                require(set(value) == {"|"}, f"{pid}: hidden source text in punctuation span")
            elif part["kind"] == "graphic_token":
                tid = part["token_id"]
                require(tid in token_by_id, f"{pid}: unknown partition token")
                token = token_by_id[tid]
                require((token["start"], token["end"], token["text"]) == (start, end, value),
                        f"{pid}: partition does not match source token")
                partition_token_ids.append(tid)
            else:
                raise ValueError(f"{pid}: unrecognized partition kind")
            position = end
        require(position == len(text), f"{pid}: character partition omits source tail")
        require(partition_token_ids == [t["id"] for t in tokens],
                f"{pid}: partition omits, reorders or repeats a source token")

        claimed = []
        component_total = 0
        previous_end = 0
        for group in passage["analysis_groups"]:
            gid = group["id"]
            require(gid not in all_ids, f"{pid}: duplicate analysis-group ID")
            all_ids.add(gid)
            start, end = group["source_span"]
            require(previous_end <= start < end <= len(text), f"{gid}: bad group bounds or ordering")
            previous_end = end
            require(group["source_text"] == text[start:end], f"{gid}: group source text changed")
            members = [t for t in tokens if start <= t["start"] and t["end"] <= end]
            expected = [t["id"] for t in members]
            require(expected == group["source_token_ids"] and bool(expected),
                    f"{gid}: wrong token mapping")
            require(members[0]["start"] == start and members[-1]["end"] == end,
                    f"{gid}: group cuts through a graphic token")
            claimed.extend(expected)
            require(group["components"], f"{gid}: unexplained source group")
            for component in group["components"]:
                for field in ("form", "lemma", "morphology", "gloss"):
                    require(isinstance(component.get(field), str) and component[field].strip(),
                            f"{gid}: missing substantive {field}")
                require(component.get("status") == "provisional", f"{gid}: unsupported linguistic status")
            component_total += len(group["components"])
        require(claimed == [t["id"] for t in tokens],
                f"{pid}: source tokens lack exactly one analysis group in source order")
        actual_counts = dict(source_graphic_tokens=len(tokens),
                             analysis_groups=len(passage["analysis_groups"]),
                             teaching_components=component_total)
        require(passage["counts"] == actual_counts, f"{pid}: accounting totals mismatch")
        require(passage.get("translation"), f"{pid}: absent provisional rendering")
        require(passage.get("open_questions"), f"{pid}: unresolved interpretation not recorded")
        for key, value in actual_counts.items():
            totals[key] += value
    require(document["counts"] == totals, f"{label}: aggregate accounting totals mismatch")
    return totals


def validate_all(root=ROOT):
    corpus = load_corpus(root)
    results = {}
    for path in sorted((root / "data/word-ledgers").glob("*.json")):
        document = json.loads(path.read_text(encoding="utf-8"))
        require(document["ledger_id"] not in results, f"Duplicate ledger ID in {path}")
        results[document["ledger_id"]] = validate_document(document, corpus, root)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    arguments = parser.parse_args()
    result = validate_all(arguments.root)
    print(json.dumps(dict(status="passed", ledgers=result,
                         scope="Source-span and token integrity only. Independent human review is not inferred."),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
