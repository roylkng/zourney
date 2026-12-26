#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a cross-hymn artifact register from the preserved pada units.

The running per-hymn notes in docs/session-log.md tracked these classes as the
writer met them, which systematically UNDERCOUNTED them: a glyph variant noticed
in one verse was recorded against that verse only. This script derives the full
inventory from the GRETIL extraction, so the class counts are complete.

Nothing here alters a reading file. The register is a derived view.

Usage:
  python scripts/build_artifact_register.py
"""
from __future__ import annotations

import collections
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "scripts/audit_gretil_rigveda_witnesses.py"

# A pada unit that contains a space is NOT automatically an internal-space
# defect. Attached iti glosses ("oṃ iti") legitimately hold two tokens, and so do
# collapsed glosses ("prayajyo itipra-yajyo"). Only the classes below are defects
# or artifacts; the distinction is recorded rather than flattened.
#
# "iti" must be a SEPARATE token, not a letter sequence inside a word. A naive
# substring test matched karitikaḥ (karit + iti + kaḥ) and aditim (ad + iti + m),
# which are ordinary words. The gloss token is delimited by whitespace, a hyphen,
# or a Devanagari-to-Latin boundary, so "... iti", "...itix" and "-iti" all match
# while "karitikaḥ" does not.


def load_padapatha(mandala: int):
    spec = importlib.util.spec_from_file_location("aud", str(AUDIT))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    pada, _, _ = mod.read_padapatha(mandala)
    return pada


def has_iti_token(unit: str) -> bool:
    """True only if unit contains iti as a separate gloss token."""
    # Split on whitespace and hyphen; a genuine gloss token is exactly "iti".
    for part in re.split(r"[\s-]+", unit):
        if part == "iti":
            return True
    # Collapsed glosses run the token into the next word: "itipra", "itisu".
    # Those still begin with the standalone morpheme, so match iti followed by a
    # word-initial consonant cluster that is NOT part of a longer Devanagari word.
    return bool(re.search(r"(^|[\s-])iti(?=[^a-z\u0900-\u097f]|$)", unit))


def classify(unit: str) -> list:
    """Return every artifact class a single pada unit belongs to."""
    classes = []
    if "--" in unit:
        classes.append("doubled_hyphen")
    if "ḷ" in unit:
        classes.append("glyph_variant_riha")
    if has_iti_token(unit):
        if unit.endswith("iti") or re.search(r"[\s-]iti$", unit):
            classes.append("attached_iti_gloss")
        elif re.search(r"iti\S", unit):
            classes.append("collapsed_iti_gloss")
    if unit.startswith("/") or " /" in unit:
        classes.append("stray_separator")
    if " " in unit and "iti" not in unit and not unit.startswith("/"):
        classes.append("internal_space")
    return classes


def main() -> int:
    counts = collections.Counter()
    per_class = collections.defaultdict(list)
    mandalas = range(1, 7)  # 1-6 are read
    for m in mandalas:
        pada = load_padapatha(m)
        for key, units in pada.items():
            for e in units:
                for cls in classify(e["unit"]):
                    counts[cls] += 1
                    # The pada key alone is NOT unique: RV 1.7.9 and RV 7.9 both
                    # use the key "007.09". The mandala must be carried, or the
                    # later mandala silently overwrites the earlier one.
                    per_class[cls].append({
                        "passage": "rv.%d.%s" % (m, key),
                        "mandala": m,
                        "hymn": key,
                        "unit": e["unit"],
                    })

    out = {
        "note": ("Derived from the GRETIL padapāṭha extraction. This is a "
                 "view over preserved source units; no reading file is "
                 "altered. Counts replace the undercounted running tallies "
                 "kept per hymn in docs/session-log.md."),
        "classes": {k: v for k, v in sorted(counts.items())},
        "by_class": {k: sorted(v, key=lambda d: (d["mandala"], d["hymn"]))
                     for k, v in per_class.items()},
    }
    dest = ROOT / "data/rigveda-artifact-register.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n",
                    encoding="utf-8")
    for k, v in sorted(counts.items()):
        print("%-24s %d" % (k, v))
    print("wrote %s" % dest.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
