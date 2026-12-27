#!/usr/bin/env python3
"""Mandala-level integrity scan of the two preserved GRETIL Rigveda witnesses.

The reading track requires every mandala to be scanned before its per-verse unit
counts are trusted. This script performs that scan against evidence rather than
against a guess:

1. Verse-identifier coverage of each witness against the pinned normalized
   Rigveda witness (corpus/normalized/rigveda.jsonl).
2. Padapatha unit-level anomalies: attached "iti" glosses, units that run two
   pada words together, doubled hyphens, and empty units.
3. A cross-witness check. Each Padapatha verse is re-joined and compared with
   the Saṃhitā reference lines for the same explicit verse identifier, after
   removing pitch, spaces, compound hyphens and the Padapatha's own "iti"
   glosses. A large residual difference means one of the two files does not
   describe the verse it claims to describe.

Nothing is repaired. Findings are recorded so the affected verses can be handled
explicitly when their packets are built.
"""
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "corpus/vendor/gretil/rigveda"
OUT = ROOT / "data/gretil-rigveda-witness-audit.json"

PADAPATHA_MARKER = re.compile(r"//\s*RV_(\d+),(\d+)\.(\d+)\s*//")
SAMHITA_LABEL = re.compile(r"RV_(\d+),(\d{3})\.(\d{2})([a-z]?)\b")
# Fold only separated markers, preserving lexical sequences such as aditiḥ.
ITI = re.compile(r"(?<!\S)iti(?=\s|$)")

# Below this similarity the two GRETIL files are taken to disagree about more
# than orthography, so the verse is queued for explicit human inspection before
# its packet is built. The threshold is a review trigger, not a judgement.
DIVERGENCE_THRESHOLD = 0.80

# Difference classes already documented for this corpus. They are recorded, not
# treated as new defects.
KNOWN_ORTHOGRAPHY = (
    ("cch", "ch"), ("ṃ", "ṃ̐"), ("ṇ", "n"), ("ḷ", "l"),
    ("ā", "a"), ("ī", "i"), ("ū", "u"), ("ṛ", "r"),
)


def strip_pitch(text):
    clusters = []
    for char in unicodedata.normalize("NFD", text):
        if unicodedata.combining(char) and clusters:
            clusters[-1] += char
        else:
            clusters.append(char)
    kept = []
    for cluster in clusters:
        base = cluster[0]
        vowel = base in "aAiIuUeEoO" or (base in "rRlL" and
                                         any(c in cluster for c in "\u0323\u0325"))
        if vowel:
            cluster = cluster.replace("\u0301", "").replace("\u0300", "")
        kept.append(cluster)
    normalized = unicodedata.normalize("NFC", "".join(kept))
    return unicodedata.normalize("NFC", normalized)


def fold(text, *, padapatha=False):
    """Comparable form: no pitch, no separators, no Padapatha 'iti' glosses."""
    text = strip_pitch(text)
    if padapatha:
        text = ITI.sub("", text)
    text = re.sub(r"[\s|.,;:()\[\]{}\"'’‘-]", "", text)
    text = text.replace("ṁ", "ṃ").replace("॥", "").replace("।", "")
    return text


PADA_SEPARATORS = set(" |\t.,;:'\"()[]{}\u2018\u2019\u201c\u201d-\u0964\u0965\u00b7/")


VARGA_HEADER = re.compile(r"^-RV_\d+:\d+/\d+-$")
HYMN_HEADER = re.compile(r"^<b>\(RV_\d+,\d+\)</b>$")
PAGE_MARKER = re.compile(r"^//\d+//[.]?$")


def classify_structural_line(text):
    """Name the kind of non-verse line, so an unclassified one cannot hide."""
    if VARGA_HEADER.match(text):
        return "varga_header"
    if HYMN_HEADER.match(text):
        return "hymn_header"
    if PAGE_MARKER.match(text):
        return "page_marker"
    if re.fullmatch(r"[\d\s]+", text):
        return "numeral"
    if text in ("</body></html>", "</html>", "<body>"):
        return "document_boundary"
    return "UNCLASSIFIED_POTENTIAL_LOST_TEXT"


def is_pada_text(line):
    """True only for a line that can carry Padapatha word units.

    The preamble of each GRETIL file holds a licence banner, an encoding legend
    table and URLs. Those lines must never be mistaken for verse text. A line
    qualifies when it holds at least one letter and nothing but letters and
    word-separating punctuation.

    Stray punctuation is tolerated deliberately. RV 4.57.4's continuation line
    ends in a lone '/', and rejecting the line for that character would silently
    discard a pada unit -- exactly the failure this audit exists to catch.
    Anything not accepted is reported separately by
    rejected_unmarked_lines_in_body instead of disappearing.
    """
    if "<" in line or ">" in line or "http" in line:
        return False
    stripped = line.strip()
    if not stripped or stripped.startswith("//"):
        return False
    letters = 0
    for char in stripped:
        if char.isspace() or char in PADA_SEPARATORS:
            continue
        if unicodedata.category(char).startswith("L"):
            letters += 1
            continue
        return False
    return letters > 0


def read_padapatha(mandala):
    """Return {verse_id: [{unit, source_line}, ...]} plus per-verse source lines.

    A verse body normally sits on the same source line as its trailing marker.
    When the body wraps, the marker lands on the *last* line of the body and the
    earlier body line carries no marker at all. Reading only the marker's own
    line therefore orphans the wrapped text and silently shortens the verse.
    Lines are accumulated until a marker is met, and that accumulated text
    belongs to the marker that closes it.
    """
    path = VENDOR / f"rvpp_{mandala:02d}u.htm"
    source_lines = path.read_text(encoding="utf-8").splitlines()
    # The text body begins after the last horizontal rule in the preamble. Without
    # this boundary the licence banner and the encoding legend are absorbed as
    # though they were verse text.
    first_marker = next(index for index, line in enumerate(source_lines)
                        if PADAPATHA_MARKER.search(line))
    last_rule = max(index for index, line in enumerate(source_lines[:first_marker])
                    if "<hr>" in line.lower())
    verses, line_map = {}, {}
    rejected = []
    duplicates = set()
    pending, pending_lines = [], []
    for number, line in enumerate(source_lines, 1):
        if number <= last_rule + 1:
            continue
        match = PADAPATHA_MARKER.search(line)
        if not match:
            text = re.sub(r"<BR>", "", line).strip()
            if is_pada_text(text):
                pending.append(text)
                pending_lines.append(number)
            elif text and not text.startswith("//") and not text.isdigit():
                # A non-empty unmarked line that is not accepted as verse text.
                # Classified, never silently dropped: if a line that is not a
                # known structural marker ever appears here, a pada unit was
                # lost and this audit is the place it becomes visible.
                rejected.append({"source_line": number, "text": text[:120],
                                 "classification": classify_structural_line(text)})
            continue
        body = re.sub(r"<BR>", "", line[:match.start()]).strip()
        chunks = pending + ([body] if body else [])
        sources = pending_lines + ([number] if body else [])
        verse = f"{int(match.group(2)):03d}.{int(match.group(3)):02d}"
        if verse in verses:
            # Keep both source spans, prevent a combined pseudo-verse entering packets.
            duplicates.add(verse)
            line_map[verse].extend(sources)
            pending, pending_lines = [], []
            continue
        for chunk, source_line in zip(chunks, sources):
            for unit in chunk.split("|"):
                unit = unit.strip()
                if unit:
                    verses.setdefault(verse, []).append(
                        {"unit": unit, "source_line": source_line})
        line_map[verse] = sorted(set(sources))
        pending, pending_lines = [], []
    for key in duplicates:
        verses[key] = []  # reserved ID, no usable text until explicitly aligned
    return verses, line_map, rejected


def read_samhita(mandala):
    """Return {verse_id: [(label, text, source_line), ...]}."""
    path = VENDOR / f"rv_hn{mandala:02d}u.htm"
    verses = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = SAMHITA_LABEL.search(line)
        if not match:
            continue
        verse = f"{int(match.group(2)):03d}.{int(match.group(3)):02d}"
        text = re.sub(r"<BR>", "", line[match.end():]).strip()
        text = re.sub(r"\s*\|\|\s*$", "", text).strip()
        verses.setdefault(verse, []).append(
            {"label": match.group(4) or "whole", "text": text, "source_line": number})
    return verses


def pinned_verses():
    """{mandala: {verse_id: reference}} from the project's pinned witness."""
    books = {}
    for line in (ROOT / "corpus/normalized/rigveda.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            ref = json.loads(line)["source_ref"]
            books.setdefault(int(ref[:2]), {})[ref[3:]] = ref
    return books


def scan(mandala, pinned):
    pada, pada_lines, rejected = read_padapatha(mandala)
    samhita = read_samhita(mandala)
    expected = set(pinned[mandala])
    pada_ids, samhita_ids = set(pada), set(samhita)

    anomalies = {"attached_iti_units": [], "run_together_units": [],
                 "doubled_hyphen_units": [], "empty_units": [],
                 "internal_space_units": [],
                 "verse_split_over_multiple_source_lines": []}
    unit_total = 0
    for verse, units in pada.items():
        if not units:
            continue
        if len(pada_lines[verse]) > 1:
            anomalies["verse_split_over_multiple_source_lines"].append(
                {"passage": f"rv.{mandala:02d}.{verse}", "source_lines": pada_lines[verse]})
        for entry in units:
            unit = entry["unit"]
            unit_total += 1
            locator = f"rv.{mandala:02d}.{verse}"
            if not unit:
                anomalies["empty_units"].append(locator)
                continue
            if " " in unit:
                # An internal space inside one pada unit. Three cases exist and
                # they must not be conflated:
                #   * an attached gloss such as 'vāyo iti', which the source
                #     itself writes with a space;
                #   * a unit that fuses two words without a pipe separator, such
                #     as 'yajñam naḥ' at RV 1.13.8;
                #   * a spurious space inside a single word, such as 'naki ḥ'
                #     at RV 1.48.6.
                # The last two both destroy a unit boundary. They are kept
                # verbatim, because splitting them would be a transcription
                # correction rather than a source reading. The sub-class below is
                # a declared heuristic on the presence of a compound hyphen, not
                # a determination.
                anomalies["internal_space_units"].append(
                    {"passage": locator, "unit": unit, "source_line": entry["source_line"],
                     "carries_attached_gloss": bool(ITI.search(unit)),
                     "sub_class_heuristic": (
                         "likely_two_fused_words" if "-" in unit else
                         "likely_space_inside_one_word")})
            if re.search(r"(?:^|\s)iti|iti(?=[^ ]*-)", unit):
                anomalies["attached_iti_units"].append({"passage": locator, "unit": unit,
                                                        "source_line": entry["source_line"]})
                remainder = unit.split("iti", 1)[1]
                if re.search(r"[A-Za-zḁāīūṝṛḹḷṃḥśṣñṭḍŋ]", remainder):
                    anomalies["run_together_units"].append(
                        {"passage": locator, "unit": unit,
                         "source_line": entry["source_line"]})
            if "--" in unit:
                anomalies["doubled_hyphen_units"].append({"passage": locator, "unit": unit,
                                                          "source_line": entry["source_line"]})
    # Cross-witness residual. Only verses present in both files can be compared.
    # The two GRETIL files are different editions of the same text, so most
    # verses differ orthographically. Sequence comparison, not positional
    # comparison, is used so that one inserted character does not shift the whole
    # verse into apparent disagreement.
    comparable, exact, divergent = 0, 0, []
    for verse in sorted(pada_ids & samhita_ids):
        if not pada[verse]:
            continue
        left = fold(" ".join(entry["unit"] for entry in pada[verse]), padapatha=True)
        right = fold(" ".join(entry["text"] for entry in samhita[verse]))
        comparable += 1
        exact += int(left == right)
        ratio = SequenceMatcher(None, left, right, autojunk=False).ratio()
        if ratio < DIVERGENCE_THRESHOLD:
            divergent.append({"passage": f"rv.{mandala:02d}.{verse}",
                              "similarity": round(ratio, 4),
                              "padapatha_characters": len(left),
                              "samhita_characters": len(right),
                              "padapatha": left, "samhita": right})
    divergent.sort(key=lambda row: row["similarity"])

    return {
        "mandala": mandala,
        "padapatha_file": {"path": f"corpus/vendor/gretil/rigveda/rvpp_{mandala:02d}u.htm",
                           "sha256": hashlib.sha256(
                               (VENDOR / f"rvpp_{mandala:02d}u.htm").read_bytes()).hexdigest(),
                           "verses": len(pada_ids), "pada_units": unit_total},
        "samhita_file": {"path": f"corpus/vendor/gretil/rigveda/rv_hn{mandala:02d}u.htm",
                         "sha256": hashlib.sha256(
                             (VENDOR / f"rv_hn{mandala:02d}u.htm").read_bytes()).hexdigest(),
                         "verses": len(samhita_ids)},
        "pinned_witness": {"verses": len(expected),
                           "hymns": len({v.split(".")[0] for v in expected})},
        "coverage": {
            "ambiguous_padapatha_labels": {k: pada_lines[k] for k in sorted(pada) if not pada[k]},
            "padapatha_missing_against_pinned": sorted(expected - pada_ids),
            "padapatha_extra_against_pinned": sorted(pada_ids - expected),
            "samhita_missing_against_pinned": sorted(expected - samhita_ids),
            "samhita_extra_against_pinned": sorted(samhita_ids - expected),
        },
        "anomalies": {name: value for name, value in anomalies.items()},
        "rejected_unmarked_lines_in_body": {
            "counts": dict(Counter(row["classification"]
                                   for row in rejected)),
            "unclassified": [row for row in rejected
                             if row["classification"]
                             == "UNCLASSIFIED_POTENTIAL_LOST_TEXT"],
            "examples": rejected[:5]},
        "cross_witness": {"verses_compared": comparable,
                          "exact_matches": exact,
                          "above_or_at_threshold": comparable - len(divergent),
                          "residual_present": len(divergent),
                          "worst": divergent[:10],
                          "all_divergent_passages": [row["passage"] for row in divergent]},
    }


def main():
    pinned = pinned_verses()
    mandalas = [scan(mandala, pinned) for mandala in range(1, 11)]
    audit = {
        "schema_version": 1,
        "purpose": ("Mandala-level integrity scan of the preserved GRETIL Rigveda witnesses. "
                    "Findings are recorded, never repaired in place."),
        "method": {
            "padapatha_verse_identifier": "the trailing // RV_m,h.v // marker of each source line",
            "samhita_verse_identifier": "the leading RV_m,hhh.vv label of each source line",
            "pinned_witness": "corpus/normalized/rigveda.jsonl source_ref values",
            "cross_witness_folding": ("pitch removed, whitespace and punctuation removed, "
                                      "compound hyphens removed, standalone Padapatha 'iti' markers removed"),
            "limits": ("Character comparison detects a verse whose two witnesses disagree. It "
                       "does not certify morphology, recension identity or translation."),
        },
        "mandalas": mandalas,
        "totals": {
            "padapatha_verses": sum(m["padapatha_file"]["verses"] for m in mandalas),
            "pada_units": sum(m["padapatha_file"]["pada_units"] for m in mandalas),
            "samhita_verses": sum(m["samhita_file"]["verses"] for m in mandalas),
            "cross_witness_comparisons": sum(m["cross_witness"]["verses_compared"] for m in mandalas),
            "cross_witness_residual": sum(m["cross_witness"]["residual_present"] for m in mandalas),
            "run_together_units": sum(len(m["anomalies"]["run_together_units"]) for m in mandalas),
            "internal_space_units": sum(len(m["anomalies"]["internal_space_units"]) for m in mandalas),
            "internal_space_units_without_gloss": sum(
                1 for m in mandalas for r in m["anomalies"]["internal_space_units"]
                if not r["carries_attached_gloss"]),
            "internal_space_sub_classes": dict(
                Counter(r["sub_class_heuristic"]
                        for m in mandalas for r in m["anomalies"]["internal_space_units"]
                        if not r["carries_attached_gloss"])),
            "doubled_hyphen_units": sum(len(m["anomalies"]["doubled_hyphen_units"]) for m in mandalas),
        },
    }
    OUT.write_text(json.dumps(audit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(audit["totals"], indent=1))
    for row in mandalas:
        gaps = (len(row["coverage"]["padapatha_missing_against_pinned"]),
                len(row["coverage"]["samhita_missing_against_pinned"]))
        print(f"M{row['mandala']:02d} pada={row['padapatha_file']['verses']} "
              f"samhita={row['samhita_file']['verses']} missing={gaps} "
              f"run_together={len(row['anomalies']['run_together_units'])} "
              f"residual={row['cross_witness']['residual_present']}/"
              f"{row['cross_witness']['verses_compared']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())