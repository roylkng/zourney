"""Read-only screening of Rigveda drafts. No finding certifies a translation.

Default output is a JSON summary. Use --queue for one JSON object per flagged
verse, including teaching-entry positions (one-based). No archive writes.
"""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import unicodedata


ROOT = Path(__file__).resolve().parents[1]


def tokens(text):
    return re.findall(r"[^\W_]+", unicodedata.normalize("NFC", text.casefold()))


def ellipsis(text):
    return "..." in text or "…" in text


def screen(verse):
    translation = verse.get("translation") or ""
    words = verse.get("words", [])
    glosses = [(word.get("gloss") or "").strip() for word in words]
    gloss_text = " ".join(glosses).replace(" (uncertain)", "").replace(" (attached gloss retained)", "")
    rendering = tokens(translation)
    flags = []
    if not rendering:
        flags.append("empty_translation")
    else:
        if rendering == tokens(verse["padapatha_reference"]):
            flags.append("same_as_padapatha")
        if rendering == tokens(gloss_text):
            flags.append("same_as_gloss_sequence")
    if ellipsis(translation):
        flags.append("translation_ellipsis")
    positions = defaultdict(list)
    for word, gloss in zip(words, glosses):
        if not gloss:
            positions["empty_gloss"].append(word["position"])
        elif gloss.casefold() == "uncertain":
            positions["uncertain_only"].append(word["position"])
        elif ellipsis(gloss):
            positions["gloss_ellipsis"].append(word["position"])
        surface = word["surface"]
        if ((surface in ("tvam", "yūyam") and gloss in ("you two", "you two men"))
                or (surface == "vayam" and gloss == "we two")):
            positions["dual_gloss_for_" + surface].append(word["position"])
    return flags, positions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", action="store_true", help="Print verse-level JSONL instead of totals")
    args = parser.parse_args()
    summary = defaultdict(Counter)
    for path in sorted((ROOT / "data/readings").glob("rv-*.json")):
        packet = json.loads(path.read_text(encoding="utf-8"))
        counts = Counter(hymns=1)
        for verse in packet["verses"]:
            flags, positions = screen(verse)
            words = verse["words"]
            counts.update(verses=1, entries=len(words),
                          lemma_equals_surface=sum(w["lemma"] == w["surface"] for w in words))
            counts.update(flags)
            counts.update({key: len(value) for key, value in positions.items()})
            if flags or positions:
                counts["verses_flagged"] += 1
                if args.queue:
                    print(json.dumps({"id": verse["id"], "file": str(path.relative_to(ROOT)),
                                      "flags": flags, "entry_positions": positions}, ensure_ascii=False))
        summary[packet["id"].split(".")[1]].update(counts)
        summary["total"].update(counts)
    if not args.queue:
        print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
