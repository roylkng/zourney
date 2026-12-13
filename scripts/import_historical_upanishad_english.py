#!/usr/bin/env python3
"""Rebuild attributed historical English excerpts from pinned OCR character spans.

The exact source files remain untouched. Offsets refer to Unicode codepoints in
the declared WORD/LINE projection, not bytes or a cleaned modern transcription.
Every source page and every character on an excerpted page is accounted for.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "data/historical-upanishad-english-witnesses.json"
AUDIT = "data/historical-upanishad-english-import-audit.json"
TRANSFORM = "djvu-word-line-projection-v1"
COORDINATES = "unicode_codepoints_in_djvu_word_line_projection_v1"


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def page_text(page):
    return "\n".join(" ".join("".join(word.itertext()) for word in line.findall("WORD"))
                     for line in page.findall(".//LINE"))


def import_witness(witness, root=ROOT):
    raw = (root / witness["xml_path"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != witness["xml_sha256"]:
        raise ValueError("Source changed: " + witness["source_id"])
    pages = ET.fromstring(raw).findall(".//OBJECT")
    if len(pages) != witness["expected_pages"]:
        raise ValueError("Source page count changed")
    assignments, articles, non_english = {}, {}, {}
    for group in witness["sections"]:
        for span in group.get("excluded_non_english_page_spans", []):
            non_english[span["object_index"]] = span
        for article in group.get("article_page_spans", []):
            number = article["object_index"]
            if number in articles:
                raise ValueError("Overlapping article declaration")
            articles[number] = article
        for span in group["page_spans"]:
            number = span["object_index"]
            if not 0 <= number < len(pages):
                raise ValueError("Invalid selected page")
            assignments.setdefault(number, []).append((group, span))
    rows, audit_pages = [], []
    for number, page in enumerate(pages):
        text = page_text(page)
        leaf_match = re.search(r"_(\d+)\.djvu$", page.get("usemap", ""))
        leaf = int(leaf_match[1]) if leaf_match else None
        audit = {"object_index": number, "source_usemap": page.get("usemap"),
                 "source_leaf": leaf, "text_chars": len(text), "text_sha256": sha(text),
                 "word_nodes": len(page.findall(".//WORD"))}
        selected = sorted(assignments.get(number, []), key=lambda item: item[1]["start"])
        if not selected and number not in articles:
            audit.update({"classification": "non_english_only_page" if number in non_english else "unselected_source_page", "selected_spans": [],
                          "excluded_spans": [{"start": 0, "end": len(text), "sha256": sha(text)}]})
            audit_pages.append(audit)
            continue
        page_url = (f"https://archive.org/details/{witness['archive_id']}/page/n{leaf}/mode/1up"
                    if leaf is not None else witness["source_url"])
        audit["selected_spans"] = []
        previous_end = 0
        for ordinal, (group, span) in enumerate(selected, 1):
            start, end = span["start"], span["end"]
            if not previous_end <= start < end <= len(text):
                raise ValueError("Overlapping or invalid character span")
            previous_end = end
            excerpt = text[start:end]
            if sha(text) != span["page_text_sha256"] or sha(excerpt) != span["text_sha256"]:
                raise ValueError("Character span changed")
            identifier = f"translation.{witness['source_id']}.page{number:04d}.excerpt{ordinal:02d}"
            printed = span["printed_page"]
            warnings = list(dict.fromkeys(witness.get("source_warnings", []) + group.get("source_warnings", [])))
            row = {"id": identifier, "work_id": group["work_id"], "source_id": witness["source_id"],
               "language": "en", "reference": f"{group['title']} · {witness['translator_short']} · printed page {printed}",
               "text": excerpt, "translator": witness["translator"], "edition_title": witness["edition_title"],
               "publication_year": witness["publication_year"], "source_url": page_url,
               "source_path": witness["xml_path"], "source_sha256": witness["xml_sha256"],
               "source_revision_id": witness["xml_sha256"],
               "source_selector": {"format": "djvu_xml", "object_index": number, "usemap": page.get("usemap"),
                                   "character_start": start, "character_end_exclusive": end,
                                   "coordinate_system": COORDINATES},
               "source_leaf": leaf, "printed_page": printed,
               "printed_page_basis": group["printed_page_basis"], "source_order": number * 100 + ordinal,
               "source_projection": {"transformation": TRANSFORM, "page_sha256": sha(text),
                                     "sha256": sha(excerpt), "page_word_nodes": audit["word_nodes"]},
               "text_type": "historical_translation_with_related_editorial_material",
               "unit_kind": "translation_section", "source_unit_kind": "historical_ocr_page_span",
               "quality_status": "uncorrected_ocr", "alignment_status": "work_level_only_no_verse_alignment",
               "counts_as_structured_passage": False, "counts_as_read": False,
               "independently_reviewed": False, "complete_work_claim": False,
               "witness_extent": group["extent"], "source_warnings": warnings,
               "source_notes": group.get("source_notes", []),
               "observed_source_layers": group["observed_source_layers"],
               "published_source_label": span.get("published_source_label"),
               "known_gaps": group["known_gaps"]}
            if number in articles:
                row["text_type"] = "historical_translation_commentator_blocks_separated"
            rows.append(row)
            audit["selected_spans"].append({"start": start, "end": end, "sha256": sha(excerpt),
                                            "translation_id": identifier, "work_id": group["work_id"]})
        article = articles.get(number)
        boundaries = {0, len(text)}
        for _, span in selected:
            boundaries.update((span["start"], span["end"]))
        if article:
            boundaries.update((article["start"], article["end"]))
        boundaries = sorted(boundaries)
        excluded, related = [], []
        for start, end in zip(boundaries, boundaries[1:]):
            if any(span["start"] <= start and end <= span["end"] for _, span in selected):
                continue
            fragment = {"start": start, "end": end, "sha256": sha(text[start:end])}
            if article and article["start"] <= start and end <= article["end"]:
                fragment.update({"classification": "related_commentator_or_editorial_material",
                                 "text": text[start:end], "counts_as_translation_body": False})
                related.append(fragment)
            else:
                excluded.append(fragment)
        audit.update({"classification": "translation_excerpt_page" if selected else "related_material_only_page",
                      "excluded_spans": excluded, "related_material_spans": related})
        audit_pages.append(audit)
    return rows, {"source_id": witness["source_id"], "source_path": witness["xml_path"],
                  "source_sha256": witness["xml_sha256"], "transformation": TRANSFORM,
                  "coordinate_system": COORDINATES, "source_page_count": len(pages),
                  "translation_excerpt_count": len(rows), "translation_page_count": len(assignments),
                  "unselected_page_count": len(pages) - len(assignments),
                  "commentary_only_page_count": sum(p["classification"] == "related_material_only_page" for p in audit_pages),
                  "non_english_only_page_count": len(non_english),
                  "work_excerpt_counts": dict(Counter(row["work_id"] for row in rows)),
                  "all_source_pages_accounted_for": True, "all_projected_characters_accounted_for": True,
                  "all_physical_scan_leaves_or_words_verified": False, "pages": audit_pages}


def main():
    manifest_path = ROOT / MANIFEST
    if not manifest_path.exists():
        return
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    audits, work_ids, total = [], set(), 0
    for witness in manifest["witnesses"]:
        rows, audit = import_witness(witness)
        output = ROOT / "corpus/translations" / (witness["source_id"] + ".jsonl")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n"
                                  for row in rows), encoding="utf-8")
        audits.append(audit)
        work_ids.update(row["work_id"] for row in rows)
        total += len(rows)
    audit = {"schema_version": 1, "source_count": len(audits), "translation_excerpt_count": total,
             "translation_work_count": len(work_ids), "source_page_count": sum(w["source_page_count"] for w in audits),
             "structured_sanskrit_passages_added": 0, "project_readings_added": 0,
             "independent_philological_reviews_added": 0, "witnesses": audits,
             "note": "Exact historical page spans establish source presence. They do not establish complete translations, corrected OCR, verse alignment or completed study."}
    (ROOT / AUDIT).write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"historical_upanishad_english_sources": len(audits),
                      "translation_excerpts": total, "work_identities": len(work_ids)}))


if __name__ == "__main__":
    main()
