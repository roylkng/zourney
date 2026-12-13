#!/usr/bin/env python3
"""Check declared study coverage independently of the dashboard generator."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def validate_study_scope(root=ROOT):
    read = lambda name: json.loads((root / name).read_text(encoding="utf-8"))
    scope = read("data/study-scope.json")
    membership = read(scope["muktika_membership_file"])
    study = read("data/study-progress.json")
    works = {work["id"]: work for work in read("data/collection-index.json")["works"]}
    entries = membership["entries"]
    require([entry["muktika_no"] for entry in entries] == list(range(1, 109)), "Muktika sequence incomplete or reordered")
    require(len({entry["work_id"] for entry in entries}) == 108, "Muktika title identity duplicated")
    require(all(entry["work_id"] in works for entry in entries), "Muktika member missing from catalogue")
    require(Counter(entry["traditional_veda"] for entry in entries) == membership["traditional_veda_counts"], "Traditional Veda assignment counts differ")
    require(entries[98]["work_id"] == "satyayani-upanishad" and entries[99]["work_id"] == "hayagriva-upanishad", "Duplicated Hayagriva source-index error reintroduced")
    require(entries[51]["work_id"] == "tripadvibhuti-mahanarayana-upanishad", "Two Mahanarayana identities conflated")
    require(entries[52]["identity_notes"], "Advayataraka source omission concealed")
    expected_members = []
    def check_status(record, work_id):
        work = works[work_id]
        require(record["work_id"] == work_id, "Coverage row mapped to wrong work")
        require(record["source_acquired"] == bool(work["source_ids"]), "Source capture count differs")
        for key in ("structured_passages", "first_pass_passages", "narrative_passages", "source_view_count", "source_token_study_passages", "source_ids"):
            require(record[key] == work[key], "Coverage status differs: " + key)
    for original, generated in zip(entries, study["upanishads_108"]):
        check_status(generated, original["work_id"])
        for key in ("muktika_no", "traditional_veda", "identity_notes"):
            require(generated[key] == original[key], "Scope provenance differs")
        expected_members.append(generated)
    require(len(study["upanishads_108"]) == 108, "Dashboard omits list members")
    require(study["upanishads_108_counts"] == {
        "listed": 108,
        "with_acquired_source": sum(row["source_acquired"] for row in expected_members),
        "with_structured_passages": sum(bool(row["structured_passages"]) for row in expected_members),
        "with_project_first_pass": sum(bool(row["first_pass_passages"]) for row in expected_members),
        "with_narrative_notes": sum(bool(row["narrative_passages"]) for row in expected_members),
        "with_source_token_studies":sum(bool(row["source_token_study_passages"]) for row in expected_members)}, "Muktika dashboard totals differ")
    for key, configured in (("minimum_samhita_witnesses", "minimum_samhita_witnesses"),
                            ("principal_upanishads", "principal_upanishad_selection")):
        require([row["work_id"] for row in study[key]] == scope[configured], "Declared reading selection changed")
        for record in study[key]:
            check_status(record, record["work_id"])
    active = {key for key, work in works.items() if work["family"] in scope["active_families"]}
    require(set(study["active_work_ids"]) == active, "Active scope changed")
    require(set(study["deferred_work_ids"]) == set(works) - active, "Deferred scope changed")
    require([row["veda"] for row in study["veda_coverage"]] == scope["four_vedas"], "One of four Vedas missing")
    for row in study["veda_coverage"]:
        group = [work for key, work in works.items() if key in active and row["veda"] in work.get("veda_association", [])]
        require(row == {"veda": row["veda"], "catalogued_works": len(group),
            "acquired_works": sum(bool(work["source_ids"]) for work in group),
            "structured_works": sum(bool(work["structured_passages"]) for work in group),
            "structured_passages": sum(work["structured_passages"] for work in group),
            "first_pass_passages": sum(work["first_pass_passages"] for work in group)}, "Veda coverage totals differ")
    require(study["independent_review_count"] == read("data/progress.json")["independently_reviewed_passages"], "Dashboard invents review")
    return study["upanishads_108_counts"]


if __name__ == "__main__":
    print(json.dumps(validate_study_scope(), indent=2))
