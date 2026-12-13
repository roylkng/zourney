#!/usr/bin/env python3
"""Independent byte, revision, span and accounting checks for whole-source views."""
from __future__ import annotations
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def need(ok, message):
    if not ok:
        raise ValueError(message)


def validate_source_views(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / "data/upanishad-witnesses.json").read_text())
    witnesses = {w["source_id"]: w for w in manifest["witnesses"]}
    scope = {w["work_id"] for w in json.loads((root / "data/upanishad-scope-108.json").read_text())["entries"]}
    normalized = {json.loads(line)["work_id"] for p in (root / "corpus/normalized").glob("*.jsonl") for line in p.read_text().splitlines() if line.strip()}
    rows = [json.loads(line) for line in (root / "corpus/source-views/upanishad-source-views.jsonl").read_text().splitlines()]
    audit = json.loads((root / "data/source-view-audit.json").read_text())
    parts = {a["view_id"]: a for a in audit["views"]}
    need(len({r["id"] for r in rows}) == len(rows) == len(parts), "Duplicate or missing source-view IDs")
    need(scope - normalized == {r["work_id"] for r in rows} & scope, "Source views do not cover exactly the currently unnormalized Muktika works")
    total_chars = 0
    for row in rows:
        sid = row["source_id"]
        w = witnesses[sid]
        raw = (root / row["source_path"]).read_bytes()
        need(hashlib.sha256(raw).hexdigest() == row["source_sha256"] == w["sha256"], "Changed acquired bytes: " + sid)
        need(len(raw) == w["bytes"], "Changed acquired length: " + sid)
        page = json.loads(raw)["query"]["pages"][str(row["source_page_id"])]["revisions"][0]
        need(page["revid"] == row["source_revision_id"] == w["revision_id"], "Changed source revision: " + sid)
        source = page["slots"]["main"]["*"]
        need(hashlib.sha256(source.encode()).hexdigest() == w["content_sha256"], "Changed source content: " + sid)
        need(row["work_id"] == w["work_id"], "View changes assigned work identity: " + sid)
        need(w.get("counts_as_acquired_primary") is True, "Index-only source exposed as a work text: " + sid)
        need(row["id"].startswith("sourceview.") and row["unit_kind"] == "whole_source_view_not_canonical_passage", "View promoted to canonical passage")
        need(row["counts_as_structured_passage"] is False and row["counts_as_read"] is False and row["independently_reviewed"] is False, "View advances study status")
        need(row["view_type"] in {"primary_text_block", "mixed_primary_commentary", "scope_unresolved"}, "Unknown view type")
        start, end = row["source_span"]["start"], row["source_span"]["end"]
        need(0 <= start < end <= len(source), "Source view is empty or outside acquired text")
        need(row["source_text"] == source[start:end] and bool(row["text"].strip()), "View does not preserve selected source span")
        a = parts[row["id"]]
        need(a["source_sha256"] == w["sha256"] and a["source_chars"] == len(source), "Audit source differs")
        need(a["source_projection_sha256"] == hashlib.sha256(source.encode()).hexdigest(), "Audit projection differs")
        cursor = 0
        for part in a["source_partition"]:
            need(part["start"] == cursor < part["end"] <= len(source), "Audit gap or overlap")
            need(part["source_text"] == source[part["start"]:part["end"]], "Audit source characters changed")
            cursor = part["end"]
        need(cursor == len(source) and "".join(p["source_text"] for p in a["source_partition"]) == source, "Source reconstruction fails")
        for ann in row["source_annotations"]:
            need(start <= ann["start"] < ann["end"] <= end and ann["source_text"] == source[ann["start"]:ann["end"]], "Source annotation boundary differs")
        evidence = a["identity_assessment"]
        need(row["identity_status"] == evidence["identity_status"], "Identity assessment differs")
        if row["identity_status"] == "identity_unverified":
            need(row["primary_presence_confidence"] == "unverified" and row["view_type"] == "scope_unresolved", "Unverified identity promoted")
        else:
            need(all(marker in " ".join(source[start:end].split()) for marker in evidence["internal_markers"]), "Recorded inner identity marker absent")
        need(a["independent_human_review_count"] == 0, "Software audit invents human review")
        total_chars += len(source)
    by_source = {r["source_id"]: r for r in rows}
    old = by_source["wikisource-narayana"]
    corrected = by_source["wikisource-narayana-compilation"]
    need(old["work_id"] == "narayana-sukta" and old["view_type"] == "mixed_primary_commentary", "Wrong Narayana-sukta identity restored")
    need(corrected["work_id"] == "narayana-upanishad" and "अथ पुरुषो ह वै नारायणोऽकामयत" in corrected["text"], "Correct Narayana incipit absent")
    need("इति नारायणाथर्वशिरौपनिषत्समाप्ता" in corrected["text"], "Correct Narayana colophon absent")
    need("परमहंसोपनिषत्" not in corrected["text"], "Adjacent compilation work leaked into Narayana")
    need(by_source["wikisource-advayataraka"]["view_type"] == "mixed_primary_commentary", "Commentary mislabelled primary")
    need("हिन्दी-अनुवादम्" not in by_source["wikisource-surya"]["text"], "Separate Hindi translation leaked into Sanskrit view")
    result = {"source_views": len(rows), "source_view_works": len({r['work_id'] for r in rows}),
              "muktika_works_with_source_views": len({r['work_id'] for r in rows} & scope),
              "view_types": dict(Counter(r['view_type'] for r in rows)),
              "identity_statuses": dict(Counter(r['identity_status'] for r in rows)),
              "audited_source_characters": total_chars,
              "structured_passages_added": 0, "reading_records_added": 0, "independent_human_reviews_added": 0}
    return result


if __name__ == "__main__":
    print(json.dumps(validate_source_views(), ensure_ascii=False, indent=2))
