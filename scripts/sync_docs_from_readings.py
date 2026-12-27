#!/usr/bin/env python3
"""Check counts and refresh only the delimited summary in docs/TODO.md."""
import argparse
import json
from pathlib import Path
from reading_quality import reading_status

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- reading-summary -->"
END = "<!-- /reading-summary -->"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    checkpoint = json.loads((ROOT / "data/reading-checkpoint.json").read_text(encoding="utf-8"))
    statuses = {}
    for path in sorted(ROOT.glob("data/readings/rv-*.json")):
        for verse in json.loads(path.read_text(encoding="utf-8"))["verses"]:
            if verse["id"] in statuses:
                raise SystemExit(f"Duplicate packet address in {path}")
            statuses[verse["id"]] = reading_status(verse)
    completed = sorted(key for key, status in statuses.items() if status != "draft")
    reviews = sum(status == "independently_reviewed" for status in statuses.values())
    drafts = len(statuses) - len(completed)
    if (completed != checkpoint["completed_first_pass"] or drafts != checkpoint["draft_count"]
            or reviews != checkpoint["independent_review_count"]):
        raise SystemExit("Stale reading checkpoint. Run python3 scripts/build.py first.")
    summary = (f"Packet inventory includes {len(statuses):,} verses. "
               f"Of these, {drafts:,} are drafts and {len(completed):,} have evidence-backed first passes. "
               f"Independent human reviews total {reviews:,}.\n\n"
               f"Next reading to check is `{checkpoint['next_passage']}`. "
               f"The first address without a packet is `{checkpoint['next_unprocessed_passage']}` (inventory only).")
    print(summary)
    if args.write:
        path = ROOT / "docs/TODO.md"
        text = path.read_text(encoding="utf-8")
        if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
            raise SystemExit("Missing or ambiguous reading summary markers")
        head, tail = text.split(START)
        path.write_text(head + START + "\n" + summary + "\n" + END + tail.split(END)[1], encoding="utf-8")


if __name__ == "__main__":
    main()
