#!/usr/bin/env python3
"""Expose pinned Vedic prose witnesses without claiming canonical segmentation.

The selected page bodies retain source order, headings, colophons and numbering.
Explicitly marked commentary, references and source variants are retained in a
separate layer with exact character spans. A source view is not a verse, a
completed reading, an independently collated edition or a completeness claim.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "data/more-vedic-prose-witnesses.json"
OUTPUT = "corpus/source-views/more-vedic-prose.jsonl"
AUDIT = "data/more-vedic-prose-import-audit.json"
COMMENTARY_TEMPLATES = {
    "सायणभाष्यम्": "source_sayana_commentary",
    "टिप्पणी": "source_modern_commentary",
}


def digest(value):
    return hashlib.sha256(value.encode("utf-8") if isinstance(value, str) else value).hexdigest()


def source_content(root, entry):
    raw = (root / entry["path"]).read_bytes()
    if len(raw) != entry["bytes"] or digest(raw) != entry["sha256"]:
        raise ValueError("Acquired response changed: " + entry["path"])
    page = json.loads(raw)["query"]["pages"][str(entry["page_id"])]
    rev = page["revisions"][0]
    source = rev["slots"]["main"]["*"]
    if page["title"] != entry["canonical_title"] or rev["revid"] != entry["revision_id"]:
        raise ValueError("Pinned page or revision changed")
    if rev["sha1"] != entry["revision_sha1"] or digest(source) != entry["content_sha256"]:
        raise ValueError("Pinned source wording changed")
    if len(source) != entry["content_chars"]:
        raise ValueError("Pinned source length changed")
    return source


def body_bounds(source, selection):
    mode = selection["mode"]
    if mode == "poem_envelope":
        opens = list(re.finditer(r"<poem\b[^>]*>", source, re.I))
        closes = list(re.finditer(r"</poem\s*>", source, re.I))
        if not opens or len(opens) != len(closes):
            raise ValueError("Unbalanced or missing inspected poem envelope")
        start, end = opens[0].end(), closes[-1].start()
    elif mode == "big_before_notice":
        opening = re.search(r"<big\b[^>]*>", source, re.I)
        if opening is None or source.count(selection["notice"]) != 1:
            raise ValueError("Inspected body/notice boundary missing")
        start, end = opening.end(), source.index(selection["notice"])
    elif mode == "whole_before_footer":
        start = 0
        marker = selection["footer_marker"]
        if source.count(marker) != 1:
            raise ValueError("Inspected footer boundary missing")
        end = source.index(marker)
    else:
        raise ValueError("Unknown inspected body boundary: " + mode)
    if selection.get("end_before_notice"):
        notice = selection["end_before_notice"]
        if source.count(notice) != 1:
            raise ValueError("Inspected in-body bibliographic notice missing")
        end = source.index(notice)
    if not 0 <= start < end <= len(source):
        raise ValueError("Empty or reversed primary envelope")
    if (start, end) != (selection["start"], selection["end"]):
        raise ValueError("Recorded body bounds differ from the inspected rule")
    return start, end


def balanced_templates(source):
    """Find outer template ranges, including complete nested template wording."""
    stack = []
    ranges = []
    for match in re.finditer(r"\{\{|\}\}", source):
        if match.group() == "{{":
            stack.append(match.start())
        elif stack:
            start = stack.pop()
            if not stack:
                name = source[start + 2:match.start()].split("|", 1)[0].strip()
                ranges.append((start, match.end(), name))
    if stack:
        raise ValueError("Unclosed template must be classified before import")
    return ranges


def image_ranges(source):
    stack = []
    ranges = []
    for match in re.finditer(r"\[\[|\]\]", source):
        if match.group() == "[[":
            stack.append(match.start())
        elif stack:
            start = stack.pop()
            if not stack and re.match(r"\[\[(?:File|Image|चित्र|सञ्चिका):", source[start:], re.I):
                ranges.append((start, match.end(), "source_image_markup"))
    return ranges


def excluded_ranges(source, start, end, page):
    ranges = []
    for a, b, name in balanced_templates(source):
        if b <= start or a >= end:
            continue
        if not start <= a < b <= end:
            raise ValueError("Body boundary cuts a template")
        if name not in COMMENTARY_TEMPLATES:
            raise ValueError("Unclassified template in primary envelope: " + name)
        ranges.append((a, b, COMMENTARY_TEMPLATES[name]))
    for match in re.finditer(r"<ref\b[^>]*>.*?</ref\s*>|<ref\b[^>]*/\s*>", source, re.S | re.I):
        if start <= match.start() < match.end() <= end:
            ranges.append((match.start(), match.end(), "source_reference_annotation"))
    for match in re.finditer(r"<!--.*?-->", source, re.S):
        if start <= match.start() < match.end() <= end:
            ranges.append((match.start(), match.end(), "source_editorial_comment"))
    ranges.extend((a, b, kind) for a, b, kind in image_ranges(source) if start <= a < b <= end)
    if page.get("separate_braced_variants"):
        for match in re.finditer(r"(?<!\{)\{(?!\{)([^{}\n]+)\}(?!\})", source):
            if not start <= match.start() < match.end() <= end:
                continue
            line_start = source.rfind("\n", 0, match.start()) + 1
            if source[line_start:match.start()].lstrip().startswith("VERSE:"):
                # Even malformed addresses and {!} marks belong to the source
                # identifier line. Separating them would silently repair it.
                continue
            if re.fullmatch(r"\s*[0-9]+(?:\.[0-9]+){3}\s*", match.group(1)):
                continue
            ranges.append((match.start(), match.end(), "source_variant_annotation"))
    ranges.sort(key=lambda item: (item[0], -item[1]))
    outer = []
    for item in ranges:
        if outer and item[0] < outer[-1][1]:
            if item[1] <= outer[-1][1]:
                continue
            raise ValueError("Partially overlapping source annotation boundaries")
        outer.append(item)
    return outer


def display_text(value):
    value = re.sub(r"\[\[(?:[^]|]*\|)?([^]]+)\]\]", r"\1", value)
    value = re.sub(r"\[https?://[^\s\]]+\s+([^]]+)\]", r"\1", value)
    value = re.sub(r"<br\s*/?>", "\n", value, flags=re.I)
    value = re.sub(r"</?(?:poem|span|big|small|div|center|font|b|i|u|sup|sub)\b[^>]*>", "", value, flags=re.I)
    value = re.sub(r"^\s*={1,6}\s*(.*?)\s*={1,6}\s*$", r"\1", value, flags=re.M)
    value = re.sub(r"^\s*:+", "", value, flags=re.M)
    value = re.sub(r"'{2,5}", "", value)
    value = html.unescape(value)
    return "\n".join(line.strip() for line in value.splitlines() if line.strip())


def build(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    rows, audits = [], []
    for witness in manifest["witnesses"]:
        for page in witness["pages"]:
            source = source_content(root, page)
            start, end = body_bounds(source, page["selection"])
            excluded = excluded_ranges(source, start, end, page)
            parts = []
            if start:
                parts.append((0, start, "source_heading_or_navigation"))
            cursor = start
            for a, b, kind in excluded:
                if a > cursor:
                    parts.append((cursor, a, "selected_source_wording"))
                parts.append((a, b, kind))
                cursor = b
            if cursor < end:
                parts.append((cursor, end, "selected_source_wording"))
            if end < len(source):
                parts.append((end, len(source), "source_footer_or_commentary"))
            primary = "".join(source[a:b] for a, b, kind in parts if kind == "selected_source_wording")
            visible = display_text(primary)
            if re.search(r"\{\{|<ref\b|\[\[(?:File|Image|चित्र|सञ्चिका):|</?[a-zA-Z]", visible, re.I):
                raise ValueError("Unclassified display markup: " + page["canonical_title"])
            if not visible.strip():
                raise ValueError("An empty or index-only page cannot create a source view")
            identifier = f"sourceview.prose.{witness['work_id']}.{page['page_id']}"
            annotations = [{"classification": kind, "text": source[a:b],
                            "source_span": {"start": a, "end": b}, "sha256": digest(source[a:b])}
                           for a, b, kind in excluded]
            labels = re.findall(page.get("label_pattern", r"(?!)"), primary)
            if labels != page.get("source_labels", []):
                raise ValueError("Recorded source-label inventory changed")
            flags = {"counts_as_structured_passage": False, "counts_as_read": False,
                     "independently_reviewed": False, "canonical_address_verified": False}
            view_type = page.get("view_type", "primary_text_block")
            warnings = [
                "Pinned community transcription. The underlying print edition, accuracy and complete historical extent remain independently unverified.",
                "A view is a source-page body, not a canonical paragraph, mantra, completed reading or independent philological review.",
                "Source spelling, accents, apparent errors, repeated wording and numeric labels are preserved without silent correction.",
            ] + witness["source_warnings"] + page.get("source_warnings", [])
            if annotations:
                warnings.append("Explicit references, commentary, source variants or images are separated with exact source spans and remain available as source annotations.")
            if view_type == "mixed_primary_commentary":
                warnings.append("Primary wording and unsegmented commentary remain interleaved in this particular source body. The view is explicitly mixed.")
            private_use = Counter(c for c in primary if 0xE000 <= ord(c) <= 0xF8FF)
            if private_use:
                warnings.append("Unresolved private-use glyphs remain. No replacement or font interpretation was supplied.")
            rows.append({
                "id": identifier, "work_id": witness["work_id"], "source_id": witness["source_id"],
                "reference": page["reference"], "script": "Devanagari", "text": visible,
                "source_text": source[start:end], "source_span": {"start": start, "end": end},
                "primary_source_text": primary,
                "primary_source_spans": [{"start": a, "end": b, "sha256": digest(source[a:b])}
                                         for a, b, kind in parts if kind == "selected_source_wording"],
                "source_path": page["path"], "source_sha256": page["sha256"],
                "source_url": page["url"], "source_revision_id": page["revision_id"],
                "source_page_id": page["page_id"], "contributor_history_url": page["contributor_history_url"],
                "source_order": page["source_order"], "source_section": page["section_label"],
                "view_type": view_type,
                "text_type": "mixed_source" if view_type == "mixed_primary_commentary" else "primary_with_ancillary_material",
                "unit_kind": "whole_source_view_not_canonical_passage", **flags,
                "identity_status": "pinned_title_index_incipit_and_end_checked",
                "primary_presence_confidence": "provisional_high",
                "source_edition_status": manifest["source_edition_status"],
                "coverage_extent": witness["coverage_extent"],
                "license": manifest["license"], "license_url": manifest["license_url"],
                "source_labels": labels, "source_annotations": annotations,
                "source_warnings": warnings,
                "unresolved_glyphs": {f"U+{ord(c):04X}": n for c, n in sorted(private_use.items())},
                "source_notes": [
                    "Raw API responses, source revisions, complete page bodies and contributor attribution are retained in the witness manifest.",
                    "source_text retains the original envelope. primary_source_spans preserve its wording after explicit annotation separation. Layout markup is changed only in the display projection.",
                    "The full source is reconstructed from the two related-source parts and the untouched envelope. Source views do not create Sanskrit passage or English translation records.",
                ],
                "related_source_material": [
                    {"classification": "source_heading_or_navigation", "text": source[:start]},
                    {"classification": "source_footer_or_commentary", "text": source[end:]},
                ],
            })
            audits.append({
                "view_id": identifier, "work_id": witness["work_id"], "source_id": witness["source_id"],
                "source_page_id": page["page_id"], "source_revision_id": page["revision_id"],
                "source_chars": len(source), "source_projection_sha256": digest(source),
                "body_characters": end - start, "selected_source_characters": len(primary),
                "display_characters": len(visible), "source_label_count": len(labels),
                "annotation_counts": dict(Counter(a["classification"] for a in annotations)),
                "partition": [{"start": a, "end": b, "kind": kind, "sha256": digest(source[a:b])}
                              for a, b, kind in parts],
            })
    report = {
        "schema_version": 1, "source_views": len(rows), "work_identities": len(manifest["witnesses"]),
        "source_characters": sum(a["source_chars"] for a in audits),
        "selected_source_characters": sum(a["selected_source_characters"] for a in audits),
        "views_by_work": dict(Counter(row["work_id"] for row in rows)),
        "view_types": dict(Counter(row["view_type"] for row in rows)),
        "excluded_annotation_counts": dict(Counter(a["classification"] for row in rows for a in row["source_annotations"])),
        "structured_passages_added": 0, "reading_records_added": 0,
        "english_translation_records_added": 0, "independent_human_reviews_added": 0,
        "views": audits,
    }
    return rows, report


def main():
    rows, report = build()
    (ROOT / OUTPUT).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / OUTPUT).write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows), encoding="utf-8")
    (ROOT / AUDIT).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "views"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
