#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recompute the docs from data/readings/ and data/reading-checkpoint.json.

The per-hymn running-total column in docs/session-log.md counts VERSES. It has
been wrong twice because it was maintained by hand and the writer added
pada-unit counts instead. This script derives every figure from the reading
files themselves, so the docs cannot drift from the corpus again.

Usage:
  python scripts/sync_docs_from_readings.py            # report
  python scripts/sync_docs_from_readings.py --write    # rewrite docs
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Standard Rigveda hymn counts per mandala (the inventory, not the read count).
# These are stable textual facts and let the per-mandala Status column be
# derived from the reading files instead of maintained by hand.
MANDALA_TOTALS = {
    1: 191, 2: 43, 3: 62, 4: 58, 5: 87,
    6: 75, 7: 104, 8: 103, 9: 114, 10: 191,
}


def verses_of(doc: dict) -> list:
    vs = doc.get("verses")
    if isinstance(vs, list):
        return vs
    return list(vs.values()) if isinstance(vs, dict) else []


def collect() -> dict:
    """verse and unit totals per (mandala, hymn), from the reading files."""
    rows = collections.OrderedDict()
    total_verses = 0
    for path in sorted(glob.glob(str(ROOT / "data/readings/rv-*.json"))):
        stem = pathlib.Path(path).stem
        m = re.fullmatch(r"rv-(\d+)-(\d+)", stem)
        if not m:
            continue
        mandala, hymn = int(m.group(1)), int(m.group(2))
        doc = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        vs = verses_of(doc)
        rows[(mandala, hymn)] = {"verses": len(vs),
                                 "units": sum(len(x.get("words", [])) for x in vs)}
        total_verses += len(vs)
    return {"rows": rows, "total_verses": total_verses}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    got = collect()
    cp_path = ROOT / "data/reading-checkpoint.json"
    cp = json.loads(cp_path.read_text(encoding="utf-8"))
    cp_count = len(cp["completed_first_pass"])

    if cp_count != got["total_verses"]:
        print("FAIL: checkpoint (%d) disagrees with reading files (%d)"
              % (cp_count, got["total_verses"]))
        return 1

    mandala_tot = collections.defaultdict(lambda: [0, 0, 0])
    for (m, h), v in got["rows"].items():
        t = mandala_tot[m]
        t[0] += 1
        t[1] += v["verses"]
        t[2] += v["units"]

    pct = 100.0 * got["total_verses"] / 10552
    print("hymns read: %d of 1028" % len(got["rows"]))
    print("verses read: %d of 10552 (%.1f%%)" % (got["total_verses"], pct))
    for m in sorted(mandala_tot):
        h, v, u = mandala_tot[m]
        print("  mandala %2d: %3d hymns  %5d verses  %6d units" % (m, h, v, u))

    if not args.write:
        return 0

    # Recompute the running-total column of the per-hymn tables.
    #
    # Two table shapes exist in these files:
    #   4 columns: | Hymn | Verses | Units | Checkpoint after |
    #   5 columns: | Hymn | Verses | Missing forms | Pada units | Checkpoint after |
    # The running total is the LAST numeric column in both. Rewriting a 5-column
    # row with 4 fields would silently drop the "Missing forms" figure, so each
    # row is rebuilt from its own field count rather than from a fixed template.
    run = 0
    totals = {}
    for (m, h), v in sorted(got["rows"].items()):
        run += v["verses"]
        totals[(m, h)] = run

    def fix_row(match):
        full = match.group(0)
        cells = [c.strip() for c in full.strip().strip("|").split("|")]
        mandala, hymn = int(match.group(1)), int(match.group(2))
        if (mandala, hymn) not in totals or len(cells) < 4:
            return full
        label = cells[0].split(".", 1)[1]  # keep RV 5.1 as-is, never RV 5.001
        row = got["rows"][(mandala, hymn)]
        if len(cells) == 4:
            cells[1:4] = [str(row["verses"]), str(row["units"]),
                          str(totals[(mandala, hymn)])]
        elif len(cells) == 5:
            # "Missing forms" is not derivable from the reading files; leave it.
            cells[1] = str(row["verses"])
            cells[3] = str(row["units"])
            cells[4] = str(totals[(mandala, hymn)])
        return "| " + " | ".join(cells) + " |"

    # Sync the per-mandala summary table's Status column. The Hymns/Verses
    # columns carry the mandala inventory total, so they are left as-is; only
    # the Status cell is recomputed from the read count. This table used to
    # drift (Mandala 6 sat at "44 of 75" while the corpus was complete) because
    # nothing derived it from the data.
    def fix_mandala_row(match):
        cells = [c.strip() for c in match.group(0).strip().strip("|").split("|")]
        if len(cells) != 4 or not cells[0].isdigit():
            return match.group(0)
        m = int(cells[0])
        if m not in MANDALA_TOTALS:
            return match.group(0)
        total = MANDALA_TOTALS[m]
        read = mandala_tot.get(m, [0, 0, 0])[0]
        if read == 0:
            status = "\u2b1c pending"
        elif read >= total:
            first = "rv.%02d.001" % m
            last = "rv.%02d.%03d" % (m, total)
            status = ("\u2705 **COMPLETE** \u2014 %d of %d done (`%s`\u2013`%s`)"
                      % (read, total, first, last))
        else:
            last_read = max(h for (mm, h) in got["rows"] if mm == m)
            status = ("\U0001f536 **%d of %d done** (`rv.%02d.001`\u2013`rv.%02d.%03d`); "
                      "**next** (`rv.%02d.%03d`)"
                      % (read, total, m, m, last_read, m, last_read + 1))
        cells[3] = status
        return "| " + " | ".join(cells) + " |"

    # Every figure below is derived from the data, never hand-maintained. Both
    # docs/session-log.md and docs/TODO.md carry the same header and per-mandala
    # table, so the same substitutions are applied to each. Hand-maintained
    # tallies in these files had drifted; deriving them from data/readings/ is
    # the durable fix.
    subs = [
        (r"\| RV (\d+)\.(\d+) \|[^\n]*\|",
         lambda m: fix_row(m) if (int(m.group(1)), int(m.group(2))) in totals
         else m.group(0), 0),
        (r"^\| \d+ \|[^\n]*\|", fix_mandala_row, re.MULTILINE),
        (r"\*\*\d+ of 1,028 hymns, [\d,]+ of 10,552 verses \([\d.]+%\)\*\*",
         "**%d of 1,028 hymns, %s of 10,552 verses (%.1f%%).**" % (
             len(got["rows"]), "{:,}".format(got["total_verses"]), pct), 0),
        (r"`next_passage` = `rv\.\d+\.\d+\.\d+`\.",
         "`next_passage` = `%s`." % cp["next_passage"], 0),
        # The headers carry the checkpoint and passage count in this shape:
        # "Checkpoint: `rv.M.HH.VV` First-pass passages: N".
        (r"\*\*Checkpoint:\*\* `rv\.\d+\.\d+\.\d+`",
         "**Checkpoint:** `%s`" % cp["next_passage"], 0),
        (r"\*\*First-pass passages:\*\* [\d,]+",
         "**First-pass passages:** %s" % "{:,}".format(got["total_verses"]), 0),
        (r"\*\*\d+ done / \d+ remaining \([\d.]+%\)\*\*",
         "**%d done / %d remaining (%.1f%%)**" % (
             len(got["rows"]), 1028 - len(got["rows"]), pct), 0),
    ]
    for rel in ("docs/session-log.md", "docs/TODO.md"):
        path = ROOT / rel
        text = path.read_text(encoding="utf-8")
        for pat, repl, flags in subs:
            text = re.sub(pat, repl, text, flags=flags)
        path.write_text(text, encoding="utf-8")
        print("wrote %s" % rel)
    return 0


if __name__ == "__main__":
    sys.exit(main())
