#!/usr/bin/env python3
"""Preserve Sanskrit Library JUB token groups without inventing verse references.

The separately acquired Oertel English pages use import_english_translations.py.
This importer only creates Sanskrit source groups and a reproducible audit.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "data/jaiminiya-upanishad-brahmana-witness.json"
AUDIT = "data/jaiminiya-upanishad-brahmana-import-audit.json"
SLP1_IAST = str.maketrans({
    "A": "ā", "I": "ī", "U": "ū", "f": "ṛ", "F": "ṝ",
    "x": "ḷ", "X": "ḹ", "E": "ai", "O": "au", "M": "ṃ", "H": "ḥ",
    "K": "kh", "G": "gh", "N": "ṅ", "C": "ch", "J": "jh", "Y": "ñ",
    "w": "ṭ", "W": "ṭh", "q": "ḍ", "Q": "ḍh", "R": "ṇ",
    "T": "th", "D": "dh", "P": "ph", "B": "bh", "S": "ś", "z": "ṣ",
    "L": "ḷ", "\x7f": "⟦U+007F⟧",
})


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def display_lines(lines):
    result = []
    for tokens in lines:
        if not tokens or not tokens[0].startswith("c"):
            raise ValueError("Unexpected Sanskrit Library line-prefix format")
        result.append(" ".join([tokens[0][1:], *tokens[1:]]).translate(SLP1_IAST))
    return "\n".join(result)


def fetch_missing(root=ROOT):
    """Restore missing bytes only if they match the pinned manifest hash."""
    manifest = read_json(root / MANIFEST)
    for item in manifest["local_files"]:
        path = root / item["path"]
        if path.exists():
            continue
        request = urllib.request.Request(item["url"], headers={"User-Agent": "ZourneyStudy/1.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            raw = response.read()
        if len(raw) != item["bytes"] or digest(raw) != item["sha256"]:
            raise ValueError("Upstream bytes differ from pinned source. Do not refresh silently: " + item["url"])
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)


def main(root=ROOT):
    root = Path(root)
    manifest = read_json(root / MANIFEST)
    for item in manifest["local_files"]:
        raw = (root / item["path"]).read_bytes()
        if len(raw) != item["bytes"] or digest(raw) != item["sha256"]:
            raise ValueError("Pinned Sanskrit Library source changed: " + item["path"])
    lines = read_json(root / manifest["path"])["lines"]
    if len(lines) != manifest["expected_token_lines"]:
        raise ValueError("Sanskrit Library token-line inventory changed")
    rows, audit_rows, cursor = [], [], 0
    for group in manifest["source_groups"]:
        start, end = group["line_start"], group["line_end_exclusive"]
        if start != cursor or not start < end <= len(lines):
            raise ValueError("Source groups omit, duplicate or reorder token lines")
        selected = lines[start:end]
        source_text = "\n".join(" ".join(tokens) for tokens in selected)
        display = display_lines(selected)
        number, book, anuvaka = group["source_order"], group["navigation_book"], group["navigation_anuvaka"]
        source_id = manifest["source_id"]
        identifier = f"jub.sl.source{number:04d}"
        warnings = list(manifest["source_warnings"])
        unknown_codes = source_text.count("\x7f")
        bracket_escapes = source_text.count("\\")
        if unknown_codes:
            warnings.append(f"The captured token stream contains {unknown_codes} U+007F control characters in this group. The display marks each as ⟦U+007F⟧. Their philological meaning is unresolved. Raw characters remain unchanged in source_text and vendor JSON.")
        if bracket_escapes:
            warnings.append("Source bracket escape sequences remain visible. Their delimiters have not been interpreted as Sanskrit wording or editorial corrections.")
        selector = {"format": "sanskrit_library_token_json", "json_pointer": "/lines",
                    "line_start": start, "line_end_exclusive": end,
                    "range_unit": "zero_based_array_indices"}
        rows.append({
            "id": identifier, "work_id": manifest["work_id"], "source_id": source_id,
            "source_ref": f"SL-JUB:source-anuvaka-{number:02d}",
            "source_ref_status": "source_colophon_group_not_printed_verse_reference",
            "source_order": number,
            "reference": f"JUB · source book {book} · anuvāka {anuvaka}",
            "source_path": manifest["path"], "source_url": manifest["source_url"],
            "source_sha256": manifest["sha256"], "source_revision_id": manifest["sha256"],
            "source_selector": selector,
            "source_text": source_text, "text": display,
            "source_script": "SLP1_with_reader_line_prefix_and_unresolved_source_markers",
            "script": "IAST", "source_encoding_status": "basic_slp1_transliteration_unresolved_markers_preserved",
            "source_projection": {
                "transformation": "sl-token-join-preserving-prefix-v1",
                "sha256": digest(source_text.encode("utf-8")),
                "source_line_count": len(selected), "source_token_count": sum(map(len, selected)),
            },
            "display_transformation": "remove_first_token_c_prefix_then_basic_slp1_iast_visible_del_v1",
            "source_colophon": {"line_index": group["colophon_line_index"],
                                "tokens": group["colophon_tokens"]},
            "location": {"chapter": book, "section": anuvaka},
            "navigation": {"book": str(book), "section": str(anuvaka),
                           "book_label": f"Source book {book}", "group_label": f"Anuvāka {anuvaka}"},
            "group": f"jub.sl.{book:02d}.{anuvaka:02d}",
            "passage_unit": "source_anuvaka_group",
            "unit_kind": manifest["normalization"]["unit_kind"], "text_type": "primary",
            "source_warnings": warnings, "license": manifest["license"],
            "license_url": manifest["license_url"], "attribution": manifest["attribution"],
            "reading_status": "unstarted", "counts_as_read": False, "independently_reviewed": False,
        })
        audit_rows.append({"id": identifier, "source_order": number, **selector,
                           "source_text_sha256": digest(source_text.encode("utf-8")),
                           "display_text_sha256": digest(display.encode("utf-8")),
                           "source_tokens": sum(map(len, selected)),
                           "unresolved_u007f_count": unknown_codes,
                           "source_backslash_count": bracket_escapes})
        cursor = end
    if cursor != len(lines) or len(rows) != manifest["expected_groups"]:
        raise ValueError("Source group coverage is incomplete")
    output = root / manifest["normalization"]["output_path"]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    audit = {
        "schema_version": 1, "source_id": manifest["source_id"], "work_id": manifest["work_id"],
        "source_sha256": manifest["sha256"], "source_records": len(rows),
        "source_record_unit": "source_anuvaka_group_not_canonical_verse",
        "token_lines": len(lines), "source_tokens": sum(map(len, lines)),
        "records_by_navigation_book": dict(sorted(Counter(str(row["location"]["chapter"]) for row in rows).items())),
        "unresolved_u007f_count": sum(row["unresolved_u007f_count"] for row in audit_rows),
        "source_backslash_count": sum(row["source_backslash_count"] for row in audit_rows),
        "groups": audit_rows, "project_readings_added": 0, "independent_reviews_added": 0,
        "samhita_targets_completed": 0,
    }
    (root / AUDIT).write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Jaiminīya Upaniṣad Brāhmaṇa: {len(rows)} source anuvāka groups, {len(lines):,} token lines. Reading unchanged.")
    return audit


if __name__ == "__main__":
    main()
