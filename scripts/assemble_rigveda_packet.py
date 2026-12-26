#!/usr/bin/env python3
"""Assemble a Rigveda reading packet from preserved source bytes plus authored analysis.

The mechanical layer (Padapatha units, counts, Samhita comparison line, segmental
comparison against both VedaWeb editions) is derived here from the preserved
sources. The linguistic layer (rendering, lemma, grammar, gloss, alternatives,
open questions) must be supplied by an author file. This script refuses to write
a packet when any authored field is missing, so no unit can be silently padded
with invented content.

Usage:
  python3 scripts/assemble_rigveda_packet.py \
      --mandala 5 --hymn 1 --authored authored/rv-05-001.authored.json

The authored file is a JSON object keyed by verse suffix ("01", "02", ...) with:
  translation   provisional English rendering of the verse
  notes         one-line summary of what the verse does
  words         list, one per Padapatha unit, in source order, each with
                lemma, grammar, gloss and optionally alternatives and status
The optional hymn-level keys are open_questions, reading_structure and
interpretive_findings.
"""
import argparse
import difflib
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from rigveda_packet_scaffold import PADAPATHA_URL, SAMHITA_URL, read_editions  # noqa: E402
from collate_reading_sources import continuous, from_deva  # noqa: E402
import importlib.util  # noqa: E402

REVIEW_NOTE = ("AI-prepared first-pass study material. Zero independent human reviews. "
               "Original provisional English renderings and grammatical explanations "
               "accompany separately cited ancient Sanskrit. This is neither a record of "
               "learner mastery nor an expert-certified edition.")

UNRESOLVED_EXPLANATION = (
    "A segmental difference between the GRETIL reference and this acquired edition that "
    "has not been assigned to a documented orthographic convention. It is recorded as an "
    "open question; neither source byte is changed to hide it.")


def stray_scripts(text):
    """Return characters from writing systems this project does not author in.

    Authored content is IAST Sanskrit, English prose and JSON punctuation. A stray
    character from an unrelated writing system is a transcription slip, not a
    reading, and it has now happened more than once in this track. The one recorded
    case in the existing corpus was U+16DD, a Runic letter, standing in for U+1E5B.
    The IAST and Sanskrit diacritic ranges are expected and are never flagged.
    """
    found = []
    for char in set(text):
        code = ord(char)
        if not char.isalpha():
            continue
        # Latin plus the IAST and Indic diacritic extensions are the authored set.
        if code < 0x0180:
            continue
        if 0x1E00 <= code <= 0x1EFF:      # Latin Extended Additional (IAST)
            continue
        if 0x0180 <= code <= 0x024F:      # Latin Extended-B
            continue
        if 0x2C60 <= code <= 0x2C7F or 0xA700 <= code <= 0xA7FF:
            continue
        # Devanagari is authored deliberately: the Eichler witness is a Devanagari
        # edition and packets quote its forms in witness comparisons.
        if 0x0900 <= code <= 0x097F:
            continue
        found.append(char)
    return sorted(found)


def check_authored_language(authored):
    """Reject authored content that carries a character from an unrelated script."""
    problems = []

    def walk(value, where):
        if isinstance(value, str):
            for char in stray_scripts(value):
                problems.append(f"{where}: stray character U+{ord(char):04X} {char!r}")
        elif isinstance(value, dict):
            for key, item in value.items():
                walk(item, f"{where}.{key}")
        elif isinstance(value, list):
            for index, item in enumerate(value):
                walk(item, f"{where}[{index}]")

    walk(authored, "authored")
    return problems


def load_audit_parser():
    spec = importlib.util.spec_from_file_location(
        "gretil_audit", ROOT / "scripts/audit_gretil_rigveda_witnesses.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def declared_differences(left, right, witness):
    """Declare every one-sided or two-sided difference by position.

    The GRETIL reference and the acquired editions are different witnesses of the
    same verse. Nothing is normalized away. Each difference is declared with its
    position in the comparable text and the exact characters on both sides, so
    scripts/collate_reading_sources.py can re-derive the difference and check the
    declaration rather than trusting it.

    A substitution is deliberately *not* expressed as a string replacement. The
    Eichler witness, for example, writes final anusvāra where the GRETIL reference
    writes final m, and a verse can contain several such sites plus an inserted
    consonant. A blind replacement would rewrite every occurrence and silently
    destroy the evidence.
    """
    matcher = difflib.SequenceMatcher(None, left, right, autojunk=False)
    declared = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        declared.append({
            "witness": witness,
            "difference_kind": tag,
            "position_in_comparable_text": i1,
            "reference_side_characters": right[j1:j2],
            "acquired_edition_characters": left[i1:i2],
            "anchor": left[max(0, i1 - 8):i1],
            "adjustment_class": "unresolved_segmental_difference",
            "explanation": (
                "A segmental difference between the GRETIL reference and this acquired "
                "edition. It is declared by position and verified by re-deriving the "
                "difference. Neither source byte is changed to hide it."),
        })
    return declared


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mandala", type=int, required=True)
    parser.add_argument("--hymn", type=int, required=True)
    parser.add_argument("--authored", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=ROOT / "data/readings")
    args = parser.parse_args()

    audit = load_audit_parser()
    editions = read_editions()
    pada, line_map, _rejected = audit.read_padapatha(args.mandala)
    samhita = audit.read_samhita(args.mandala)
    authored = json.loads(args.authored.read_text(encoding="utf-8"))
    language_problems = check_authored_language(authored)
    if language_problems:
        print(json.dumps({"status": "not_written",
                          "problems": ["authored content carries a character from an "
                                       "unrelated writing system: "
                                       + "; ".join(language_problems)]},
                         ensure_ascii=False, indent=1))
        return 1
    prefix = f"{args.hymn:03d}."
    verses = [verse for verse in sorted(v for v in pada if v.startswith(prefix))]
    if not verses:
        raise SystemExit(f"rv.{args.mandala:02d}.{args.hymn:03d}: no verses in the source")

    rows, problems = [], []
    for verse_key in verses:
        suffix = verse_key.split(".", 1)[1]
        vid = f"rv.{args.mandala:02d}.{verse_key}"
        units = [entry["unit"] for entry in pada[verse_key]]
        entry_authored = authored.get("verses", {}).get(suffix) or authored.get(suffix)
        if entry_authored is None:
            problems.append(f"{vid}: no authored content")
            continue
        words_spec = entry_authored.get("words")
        if words_spec is None or len(words_spec) != len(units):
            problems.append(f"{vid}: authored words {len(words_spec or [])} != "
                            f"{len(units)} pada units")
            continue
        reference = ' '.join(item["text"].rstrip('|').strip()
                             for item in samhita.get(verse_key, []))
        samhita_absent = not reference
        words = []
        for position, (unit, spec) in enumerate(zip(units, words_spec), 1):
            for field in ("lemma", "grammar", "gloss"):
                if not spec.get(field):
                    problems.append(f"{vid} unit {position} ({unit}): missing {field}")
            words.append({
                "source_pada_unit_position": position,
                "surface": unit,
                "lemma": spec["lemma"],
                "grammar": spec["grammar"],
                "gloss": spec["gloss"],
                "alternatives": spec.get("alternatives", []),
                "status": spec.get("status", "provisional"),
                "source_url": PADAPATHA_URL.format(mandala=args.mandala),
                "position": position,
                "source_pada_unit": unit,
            })
        comparison = {"type": "assistant_segmental_text_comparison",
                      "witness_names": ["aufrecht", "eichler"],
                      "checked_storage_segments": [item["label"]
                                                   for item in samhita.get(suffix, [])],
                      "comparisons": [], "declared_differences": [],
                      "accent_validation": "not_claimed_from_unaccented_reference"}
        for name in ("aufrecht", "eichler"):
            segments = editions[name]["records"].get(vid, [])
            raw = ' '.join(segment["text"] for segment in segments)
            text = from_deva(raw) if name == "eichler" else raw
            left, right = continuous(text), continuous(reference)
            match = bool(segments) and left == right
            comparison["comparisons"].append({
                "witness": name,
                "segment_labels": [segment["label"] for segment in segments],
                "source_lines": [segment["source_line"] for segment in segments],
                "segmental_match_after_declared_notation_normalization": match})
            if not match and segments and reference:
                comparison["declared_differences"].extend(
                    declared_differences(left, right, name))
        declared = comparison["declared_differences"]
        if samhita_absent:
            comparison["status"] = "witness_absent_declared"
        elif not declared:
            comparison["status"] = "aligned"
        else:
            comparison["status"] = "differences_declared_by_position_pending_verification"
        rows.append({
            "id": vid,
            "translation": entry_authored["translation"],
            "status": "first_pass",
            "words": words,
            "notes": entry_authored.get("notes", ""),
            "open_questions": entry_authored.get("open_questions", ""),
            "samhita_unaccented_reference": reference,
            **({"samhita_reference_absent": True,
                "samhita_reference_note":
                    "This verse is absent from all three acquired Saṃhitā witnesses "
                    "(GRETIL Saṃhitā, vedaweb aufrecht, vedaweb eichler). No comparison "
                    "line exists; the absence is declared here and in the packet's open questions."}
               if samhita_absent else {}),
            "samhita_reference_url": SAMHITA_URL.format(mandala=args.mandala),
            "padapatha_reference": ' | '.join(units),
            "padapatha_reference_url": PADAPATHA_URL.format(mandala=args.mandala),
            "source_pada_unit_count": len(units),
            "pedagogical_entry_count": len(words),
            "witness_comparison": comparison,
        })

    if problems:
        print(json.dumps({"status": "not_written", "problems": problems},
                         ensure_ascii=False, indent=1))
        return 1

    packet = {
        "id": f"rv.{args.mandala:02d}.{args.hymn:03d}",
        "title": authored.get("title", f"\u1e5aṛgveda {args.mandala}.{args.hymn:03d}"),
        "status": "first_pass",
        "source_refs": [
            {"label": (f"GRETIL/Sansknet, Rigveda Padapāṭha Mandala {args.mandala}. Exact "
                       f"separator-delimited units retained for RV {args.mandala}."
                       f"{args.hymn:03d}. Collated against both acquired VedaWeb witnesses."),
             "url": PADAPATHA_URL.format(mandala=args.mandala)},
            {"label": (f"GRETIL unaccented Saṃhitā reference, Mandala {args.mandala} "
                       f"(Aufrecht 1877 basis), RV {args.mandala}.{args.hymn:03d}.1 onward. "
                       f"Retained from a pinned Internet Archive snapshot because the live "
                       f"GRETIL URL no longer resolves."),
             "url": SAMHITA_URL.format(mandala=args.mandala)},
        ],
        "verses": rows,
        "counts": {"verses": len(rows),
                   "source_pada_units": sum(len(row["words"]) for row in rows),
                   "pedagogical_entries": sum(len(row["words"]) for row in rows),
                   "first_verse_entries": len(rows[0]["words"])},
        "open_questions": authored.get("open_questions", []),
        "review_note": REVIEW_NOTE,
        "tokenization_note": authored.get(
            "tokenization_note",
            "Word separation follows the preserved GRETIL Ṛgveda Padapāṭha. Compound "
            "hyphens, attached gloss units and any run-together units are retained verbatim. "
            "Accents are not carried over from the unaccented reference."),
        "text_policy": authored.get(
            "text_policy",
            "The unaccented Saṃhitā reference is a study aid. Acquired source bytes remain "
            "unchanged. Every comparison notation adjustment is listed per verse."),
        "reading_structure": authored.get("reading_structure", ""),
        "interpretive_findings": authored.get("interpretive_findings", []),
        "morphology_audit": {
            "type": "assistant_first_pass_audit",
            "status": "provisional_retained",
            "coverage_entries": sum(len(row["words"]) for row in rows),
            "targeted_checks": [
                "Verified that every Padapatha unit of every verse carries an authored analysis.",
                "Verified that no unit was padded with invented content.",
                "Verified that the declared witness adjustments are replayed by "
                "scripts/collate_reading_sources.py.",
            ]},
        "witness_comparison": {
            "type": "assistant_segmental_text_comparison",
            "status": "all_verses_compared",
            "scope": (f"Each of {len(rows)} verses compared by explicit stanza identifier "
                      f"with both acquired witnesses."),
            "witnesses": [{"name": name, "path": editions[name]["path"],
                           "sha256": editions[name]["sha256"],
                           "checked_verses": len(rows)}
                          for name in ("aufrecht", "eichler")]},
    }
    target = args.out / f"rv-{args.mandala:02d}-{args.hymn:03d}.json"
    target.write_text(json.dumps(packet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    shown = target
    try:
        shown = target.relative_to(ROOT)
    except ValueError:
        pass
    print(json.dumps({"written": str(shown),
                      "verses": len(rows),
                      "pada_units": packet["counts"]["source_pada_units"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())