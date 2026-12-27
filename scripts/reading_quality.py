"""Evidence required for a Rigveda first pass. No inference of human review."""
from functools import lru_cache
import json
from pathlib import Path

from audit_reading_quality import screen, tokens, ellipsis
from audit_gretil_rigveda_witnesses import read_padapatha, read_samhita

ROOT = Path(__file__).resolve().parents[1]
# Last position in the original, unassessed archive at 4b152c7.
LEGACY_END = "rv.07.086.08"


@lru_cache(maxsize=1)
def witnesses(book):
    return read_padapatha(book)[0], read_samhita(book)


def source_for(identifier):
    _, book, hymn, verse = identifier.split(".")
    pada, samhita = witnesses(int(book))
    key = f"{hymn}.{verse}"
    if not pada.get(key) or not samhita.get(key):
        raise ValueError(f"{identifier}: missing or ambiguous source. Check the witness before assembly.")
    return [item["unit"] for item in pada[key]], samhita[key]


def reference_text(lines):
    return " ".join(item["text"].rstrip("|").strip() for item in lines)


@lru_cache(maxsize=1)
def translations():
    # Use exact edition record IDs. Never equate hymn numbers between editions.
    result = {}
    for path in sorted((ROOT / "corpus/translations").glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                record = json.loads(line)
                if record["work_id"] == "rigveda-samhita-sakala" and record.get("text"):
                    result[record["id"]] = record["text"]
    return result


def substantive(value):
    return (isinstance(value, str) and bool(tokens(value)) and not ellipsis(value)
            and value.strip().casefold() not in {"uncertain", "unknown", "todo", "tbd", "pending"})


def check_evidence(verse):
    """Reject incomplete claims. A passing citation still needs scholarly judgment."""
    identifier = verse["id"]

    def require(ok, message):
        if not ok:
            raise ValueError(f"{identifier}: {message}")

    evidence = verse.get("first_pass_evidence")
    require(isinstance(evidence, dict), "missing first_pass_evidence")
    for field in ("syntax", "context", "grammar_reference", "comparison"):
        require(substantive(evidence.get(field)), f"missing or unfinished {field}")
    rendering = verse.get("translation")
    require(substantive(rendering) and len(tokens(rendering)) > 1, "missing or unfinished translation")
    require(tokens(rendering) != tokens(verse.get("samhita_unaccented_reference", "")),
            "translation repeats the Saṃhitā")
    notes = verse.get("notes")
    require(any(substantive(n) for n in (notes if isinstance(notes, list) else [notes])),
            "missing reading notes")
    require(tokens(evidence["syntax"]) != tokens(verse["translation"]), "syntax repeats translation")
    require(tokens(evidence["context"]) != tokens(evidence["syntax"]), "context repeats syntax")
    published = translations().get(evidence.get("translation_id"), "")
    quotation = evidence.get("quote")
    require(substantive(quotation) and len(tokens(quotation)) > 1 and quotation in published, "published comparison quote or record mismatch")
    require(tokens(verse["translation"]) != tokens(quotation), "published quotation used as project rendering")
    units, lines = source_for(identifier)
    require([u.strip() for u in verse["padapatha_reference"].split("|")] == units,
            "Padapāṭha differs from vendor source")
    require(verse["samhita_unaccented_reference"].replace("|", " ").split() == reference_text(lines).split()
            and not verse.get("samhita_reference_absent"), "Saṃhitā differs from vendor source")
    positions = []
    for i, word in enumerate(verse["words"], 1):
        position = word.get("source_pada_unit_position")
        require(type(position) is int and 1 <= position <= len(units)
                and word.get("position") == i and word.get("source_pada_unit") == units[position - 1],
                f"incorrect mapping at entry {i}")
        positions.append(position)
        for field in ("lemma", "grammar", "gloss"):
            require(substantive(word.get(field)), f"unfinished {field} at entry {i}")
        if word.get("status") == "uncertain":
            require(substantive(word.get("uncertainty_reason")), f"explain uncertainty at entry {i}")
    require(sorted(positions) == positions and set(positions) == set(range(1, len(units)+1)),
            "units omitted or out of sequence")
    flags, problems = screen(verse)
    require(not flags and not problems, f"quality checks failed {flags} {dict(problems)}")


def reading_status(verse):
    """Old packet metadata is preserved as history, never taken as acceptance."""
    status = verse.get("status", "draft")
    if status == "independently_reviewed":
        if verse.get("reviewer_type") != "human" or not all(
                substantive(verse.get(field)) for field in ("reviewer", "review_reference")):
            raise ValueError(f"{verse['id']}: human reviewer and review reference required")
        check_evidence(verse)
        return status
    if verse.get("independently_reviewed"):
        raise ValueError(f"{verse['id']}: contradictory review metadata")
    if status == "draft":
        return "draft"
    if status != "first_pass":
        raise ValueError(f"{verse['id']}: unsupported reading status {status!r}")
    if "first_pass_evidence" not in verse and verse["id"] <= LEGACY_END:
        return "draft"
    check_evidence(verse)
    return "first_pass"
