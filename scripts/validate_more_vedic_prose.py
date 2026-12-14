#!/usr/bin/env python3
"""Independently audit the pinned, qualified Sanskrit Vedic prose source views.

This validator does not call the importer. It verifies the acquired bytes,
revision and contributor provenance, complete character partitions, source
navigation coverage, label defects and the limits on claims made by each view.
It cannot establish the accuracy or completeness of the underlying edition.
"""
from __future__ import annotations

from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
SOURCE_TO_WORK = {
    "wikisource-aitareya-brahmana-prose": "aitareya-brahmana",
    "wikisource-aitareya-aranyaka-prose": "aitareya-aranyaka",
    "wikisource-taittiriya-brahmana-unaccented": "taittiriya-brahmana",
    "wikisource-taittiriya-aranyaka-unaccented": "taittiriya-aranyaka",
    "wikisource-jaiminiya-brahmana": "jaiminiya-brahmana",
    "wikisource-satapatha-kanva-excerpts": "shatapatha-brahmana-kanva",
}
EXPECTED_VIEWS = {
    "aitareya-brahmana": 8, "aitareya-aranyaka": 1,
    "taittiriya-brahmana": 1, "taittiriya-aranyaka": 10,
    "jaiminiya-brahmana": 121, "shatapatha-brahmana-kanva": 1,
}
ANNOTATION_COUNTS = {
    "source_reference_annotation": 496, "source_image_markup": 26,
    "source_sayana_commentary": 4, "source_modern_commentary": 2,
    "source_variant_annotation": 607,
}


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(value):
    return sha256(value.encode("utf-8") if isinstance(value, str) else value).hexdigest()


def links(source, title):
    targets = re.findall(r"\[\[([^|\]\n]+)(?:\|[^\]]*)?\]\]", source)
    return [title + t if t.startswith("/") else t for t in targets]


class SourceData(HTMLParser):
    """A separate HTML parser checks that layout projection loses no wording."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def semantic_characters(value, wiki=False):
    if wiki:
        value = re.sub(r"\[\[([^\]]+)\]\]", lambda m: m[1].split("|")[-1], value)
        value = re.sub(r"\[https?://[^\s\]]+\s+([^\]]+)\]", lambda m: m[1], value)
        parser = SourceData()
        parser.feed(value)
        parser.close()
        value = "".join(parser.parts)
    # Letter, mark and numeric characters, including Sanskrit vowel marks and
    # accents, must remain identical and ordered through the layout conversion.
    return "".join(c for c in value if unicodedata.category(c)[0] in "LMN")


def validate_more_vedic_prose(root=ROOT):
    root = Path(root)
    manifest = json.loads((root / "data/more-vedic-prose-witnesses.json").read_text())
    audit = json.loads((root / "data/more-vedic-prose-import-audit.json").read_text())
    rows = [json.loads(line) for line in
            (root / "corpus/source-views/more-vedic-prose.jsonl").read_text().splitlines()]
    check(manifest["license"] == "CC-BY-SA-4.0", "Wrong source license")
    check(manifest["license_url"] == "https://creativecommons.org/licenses/by-sa/4.0/", "Wrong license URL")
    check(manifest["source_edition_status"] == "community_transcription_print_edition_unverified", "Edition status inflated")
    check({w["source_id"]: w["work_id"] for w in manifest["witnesses"]} == SOURCE_TO_WORK, "Work mapping changed")
    check(len(rows) == 142 and len({r["id"] for r in rows}) == 142, "View count or identifiers changed")
    check(Counter(r["work_id"] for r in rows) == EXPECTED_VIEWS, "Wrong per-work view counts")
    check(len(manifest["files"]) == 43, "Unexpected acquired file count")
    files = {f["path"]: f for f in manifest["files"]}
    check(len(files) == 43, "Repeated raw file entries")
    actual_files = {str(p.relative_to(root)) for p in
                    (root / "corpus/vendor/wikisource/more-vedic-prose").iterdir() if p.is_file()}
    check(actual_files == set(files), "Unregistered or missing raw acquired file")
    raw_json = {}
    for path, entry in files.items():
        raw = (root / path).read_bytes()
        check(len(raw) == entry["bytes"] and digest(raw) == entry["sha256"], "Raw bytes changed: " + path)
        check(entry["retrieval_url"].startswith("https://sa.wikisource.org/w/api.php?"), "Unidentified acquisition URL")
        raw_json[path] = json.loads(raw)
        check("error" not in raw_json[path] and "continue" not in raw_json[path], "Incomplete or failed API capture")
    rights = raw_json[manifest["rights"]["path"]]["query"]["rightsinfo"]
    check(rights == manifest["rights"]["declared"], "Rights evidence mismatch")
    check(rights["text"] == "Creative Commons Attribution-Share Alike 4.0", "Rights declaration changed")
    check(rights["url"].startswith("https://creativecommons.org/licenses/by-sa/4.0/"), "Rights version mismatch")

    contents = {}
    entries = {}
    witnesses = {w["work_id"]: w for w in manifest["witnesses"]}
    for witness in manifest["witnesses"]:
        current = [witness["index"], *witness["navigation"], *witness["reference_pages"], *witness["pages"]]
        check(sorted({e["page_id"] for e in current}) == witness["captured_page_ids"], "Captured page inventory mismatch")
        needed = {e["path"] for e in current} | {e["attribution_snapshot"]["path"] for e in current} | {manifest["rights"]["path"]}
        check(needed == set(witness["file_paths"]), "Witness raw file inventory mismatch")
        for entry in current:
            page_id = entry["page_id"]
            source_page = raw_json[entry["path"]]["query"]["pages"][str(page_id)]
            revision = source_page["revisions"][0]
            source = revision["slots"]["main"]["*"]
            check(source_page["title"] == entry["canonical_title"], "Page identity changed")
            check(revision["revid"] == entry["revision_id"] and revision["timestamp"] == entry["revision_timestamp"], "Pinned revision changed")
            check(revision["sha1"] == entry["revision_sha1"] and digest(source) == entry["content_sha256"], "Source content hash mismatch")
            check(len(source) == entry["content_chars"], "Source character count changed")
            check(entry["url"] == f"https://sa.wikisource.org/w/index.php?oldid={revision['revid']}", "Unpinned source URL")
            check(entry["contributor_history_url"] == f"https://sa.wikisource.org/w/index.php?curid={page_id}&action=history", "Attribution history missing")
            for key in ("sha256", "bytes", "retrieval_url", "retrieved_at"):
                check(entry[key] == files[entry["path"]][key], "Inconsistent acquired-file metadata")
            attribution = entry["attribution_snapshot"]
            people = raw_json[attribution["path"]]["query"]["pages"][str(page_id)]
            check(people["title"] == source_page["title"], "Attribution page identity mismatch")
            check(len(people.get("contributors", [])) == attribution["registered_contributors"], "Contributor inventory mismatch")
            check(people.get("anoncontributors", 0) == attribution["anonymous_contributors"], "Anonymous attribution count mismatch")
            if page_id in contents:
                check(contents[page_id] == source, "One page ID has conflicting captures")
            contents[page_id], entries[page_id] = source, entry
    check(len(contents) == 152, "Distinct acquired page count changed")

    by_id = {r["id"]: r for r in rows}
    audits = {a["view_id"]: a for a in audit["views"]}
    check(set(by_id) == set(audits), "Audit/view inventory mismatch")
    annotations = Counter()
    source_chars = selected_chars = 0
    by_page = {}
    for witness in manifest["witnesses"]:
        check([p["source_order"] for p in witness["pages"]] == list(range(1, len(witness["pages"]) + 1)), "Source order changed")
        for page in witness["pages"]:
            source = contents[page["page_id"]]
            identifier = f"sourceview.prose.{witness['work_id']}.{page['page_id']}"
            row, detail = by_id[identifier], audits[identifier]
            by_page[page["page_id"]] = row
            selection = page["selection"]
            start, end = selection["start"], selection["end"]
            check(0 <= start < end <= len(source), "Invalid selected envelope")
            if selection["mode"] == "poem_envelope":
                openings = list(re.finditer(r"<poem\b[^>]*>", source, re.I))
                closings = list(re.finditer(r"</poem\s*>", source, re.I))
                check(len(openings) == len(closings) and start == openings[0].end(), "Poem envelope start mismatch")
                natural_end = closings[-1].start()
            elif selection["mode"] == "big_before_notice":
                check(start == re.search(r"<big\b[^>]*>", source, re.I).end(), "Big envelope start mismatch")
                check(source.count(selection["notice"]) == 1, "Ambiguous source footer")
                natural_end = source.index(selection["notice"])
            elif selection["mode"] == "whole_before_footer":
                check(start == 0 and source.count(selection["footer_marker"]) == 1, "Invalid mixed source envelope")
                natural_end = source.index(selection["footer_marker"])
            else:
                raise AssertionError("Unreviewed body selection mode")
            if "end_before_notice" in selection:
                check(source.count(selection["end_before_notice"]) == 1, "Ambiguous in-body source notice")
                natural_end = source.index(selection["end_before_notice"])
            check(end == natural_end, "Source selection end mismatch")
            check(row["source_span"] == {"start": start, "end": end}, "Envelope span mismatch")
            check(row["source_text"] == source[start:end], "Source envelope wording changed")
            prefix, suffix = row["related_source_material"]
            check(prefix["classification"] == "source_heading_or_navigation" and suffix["classification"] == "source_footer_or_commentary", "Related source layers changed")
            check(prefix["text"] == source[:start] and suffix["text"] == source[end:], "Related source wording lost")
            check(prefix["text"] + row["source_text"] + suffix["text"] == source, "Full source reconstruction failed")
            cursor, primary_parts, primary_spans, annotation_parts = 0, [], [], []
            for part in detail["partition"]:
                a, b, kind = part["start"], part["end"], part["kind"]
                check(a == cursor and a < b <= len(source), "Source accounting overlap, omission or reversal")
                check(digest(source[a:b]) == part["sha256"], "Source partition hash mismatch")
                cursor = b
                if kind == "selected_source_wording":
                    check(start <= a < b <= end, "Selected wording crosses inspected envelope")
                    primary_parts.append(source[a:b])
                    primary_spans.append({"start": a, "end": b, "sha256": part["sha256"]})
                elif kind == "source_heading_or_navigation":
                    check((a, b) == (0, start), "Heading partition changed")
                elif kind == "source_footer_or_commentary":
                    check((a, b) == (end, len(source)), "Footer partition changed")
                else:
                    check(kind in ANNOTATION_COUNTS and start <= a < b <= end, "Unclassified excluded material")
                    annotation_parts.append({"classification": kind, "text": source[a:b], "source_span": {"start": a, "end": b}, "sha256": part["sha256"]})
            check(cursor == len(source), "Source accounting does not reach end")
            primary = "".join(primary_parts)
            check(primary == row["primary_source_text"] and primary_spans == row["primary_source_spans"], "Selected source projection mismatch")
            check(annotation_parts == row["source_annotations"], "Separated annotations missing or altered")
            for note in annotation_parts:
                kind, text = note["classification"], note["text"]
                a = note["source_span"]["start"]
                if kind == "source_reference_annotation":
                    check(text.startswith("<ref") and (text.endswith("</ref>") or text.endswith("/>")), "Bad reference boundary")
                elif kind in ("source_sayana_commentary", "source_modern_commentary"):
                    name = "सायणभाष्यम्" if kind == "source_sayana_commentary" else "टिप्पणी"
                    check(text.startswith("{{" + name + "|") and text.endswith("}}"), "Bad commentary boundary")
                elif kind == "source_image_markup":
                    check(re.match(r"\[\[(?:File|Image|चित्र|सञ्चिका):", text, re.I) and text.endswith("]]"), "Bad image boundary")
                else:
                    check(page["separate_braced_variants"] and text.startswith("{") and text.endswith("}"), "Invalid variant separation")
                    line_start = source.rfind("\n", 0, a) + 1
                    check(not source[line_start:a].lstrip().startswith("VERSE:"), "Variant exclusion altered source identifier")
                annotations[kind] += 1
            check(not re.search(r"\{\{|<ref\b|\[\[(?:File|Image|चित्र|सञ्चिका):", primary, re.I), "Explicit ancillary material remains in primary projection")
            check(semantic_characters(primary, wiki=True) == semantic_characters(row["text"]), "Display projection lost or changed source letters, marks or numbers")
            check(row["text"][:180] == page["inspected_incipit"] and row["text"][-280:] == page["inspected_ending"], "Inspected incipit or ending changed")
            check(re.findall(page["label_pattern"], primary) == page["source_labels"] == row["source_labels"], "Source labels altered")
            check(len(primary) == page["selected_source_characters"] == detail["selected_source_characters"], "Selected character accounting mismatch")
            check(detail["source_chars"] == len(source) and detail["source_projection_sha256"] == digest(source), "Full-source audit mismatch")
            check(detail["body_characters"] == end - start and detail["display_characters"] == len(row["text"]), "Body/display count mismatch")
            check(detail["source_label_count"] == len(row["source_labels"]), "Label count mismatch")
            check(detail["annotation_counts"] == dict(Counter(n["classification"] for n in annotation_parts)), "Annotation count mismatch")
            for field in ("counts_as_structured_passage", "counts_as_read", "independently_reviewed", "canonical_address_verified"):
                check(row[field] is False, "Acquisition inflated to reading, review or canonical passage")
            for field, expected in {
                "work_id": witness["work_id"], "source_id": witness["source_id"],
                "source_path": page["path"], "source_sha256": page["sha256"],
                "source_url": page["url"], "source_revision_id": page["revision_id"],
                "source_page_id": page["page_id"], "source_order": page["source_order"],
                "reference": page["reference"], "coverage_extent": witness["coverage_extent"],
                "view_type": page["view_type"], "license": manifest["license"],
                "unit_kind": "whole_source_view_not_canonical_passage",
                "source_edition_status": manifest["source_edition_status"],
            }.items():
                check(row[field] == expected, "View metadata mismatch: " + field)
            source_chars += len(source)
            selected_chars += len(primary)

    # Independent index-following and source-specific extent checks.
    ab = witnesses["aitareya-brahmana"]
    ab_links = [t for t in links(contents[ab["index"]["page_id"]], ab["index"]["canonical_title"]) if "/पञ्चिका " in t]
    check(ab_links == [p["canonical_title"] for p in ab["pages"]], "Aitareya index-linked body omitted")
    check("rtf" in contents[ab["index"]["page_id"]], "Aitareya source-history qualification lost")
    aa = witnesses["aitareya-aranyaka"]
    aa_row = by_page[aa["pages"][0]["page_id"]]
    check("भूमिमुपस्पृशेदग्न" in aa_row["primary_source_text"], "Opening Aitareya prayer lost before poem")
    check("पञ्चममारण्यकं समाप्तम्" in aa_row["primary_source_text"], "Final Aitareya colophon absent")
    check("Indsenz" in aa_row["related_source_material"][1]["text"], "OCR provenance not retained")

    tb = witnesses["taittiriya-brahmana"]
    tb_row = by_page[tb["pages"][0]["page_id"]]
    raw_markers = re.findall(r"(?m)^VERSE:[^\n]*", tb_row["source_text"])
    check(raw_markers == tb_row["source_labels"] and len(raw_markers) == 1820, "Taittiriya raw identifier lines lost")
    standard = r"^VERSE:\s*[0-9]+\s*\{\s*[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+\s*\}\s*$"
    malformed = [line for line in raw_markers if not re.fullmatch(standard, line)]
    check(malformed == tb["observations"]["malformed_marker_lines"] and len(malformed) == 7, "Malformed VERSE lines corrected or changed")

    ta = witnesses["taittiriya-aranyaka"]
    ta_targets = links(contents[ta["index"]["page_id"]], ta["index"]["canonical_title"])
    captured_titles = {e["canonical_title"] for e in [*ta["pages"], *ta["reference_pages"]]}
    check(all(t in captured_titles for t in ta_targets if not t.startswith("वर्गः:")), "Taittiriya index source omitted")
    check(len(ta["reference_pages"]) == 3, "Overlapping parallels or short-link evidence lost")
    check(ta["pages"][8]["view_type"] == "mixed_primary_commentary", "Bhrguvalli mixed commentary misrepresented")
    maha = by_page[ta["pages"][9]["page_id"]]
    check(len(re.findall(r"<poem\b", contents[maha["source_page_id"]])) == 2, "Mahanarayana repeated source body lost")
    check("##" in maha["primary_source_text"] and "{\\म्+}" in maha["primary_source_text"], "Mahanarayana conversion artifacts silently corrected")
    ta6 = by_page[ta["pages"][5]["page_id"]]
    check("Credits ( For prapathaka" not in ta6["text"] and "Credits ( For prapathaka" in ta6["related_source_material"][1]["text"], "TA credits mixed into scripture or lost")

    jb = witnesses["jaiminiya-brahmana"]
    check(links(contents[jb["index"]["page_id"]], jb["index"]["canonical_title"]) == [p["canonical_title"] for p in jb["navigation"]], "Jaiminiya chapter navigation incomplete")
    jb_titles = {p["canonical_title"] for p in jb["pages"]}
    redirect = jb["reference_pages"][0]
    redirected_title = links(contents[redirect["page_id"]], redirect["canonical_title"])[0]
    check(contents[redirect["page_id"]].startswith("#पुनर्निर्दिष्टम्"), "Jaiminiya redirect evidence changed")
    for nav, count in zip(jb["navigation"], (37, 45, 39)):
        targets = [t for t in links(contents[nav["page_id"]], nav["canonical_title"])
                   if t.startswith(nav["canonical_title"] + "/")]
        check(len(targets) == count, "Jaiminiya chapter link count changed")
        check(all((redirected_title if t == redirect["canonical_title"] else t) in jb_titles for t in targets), "Jaiminiya linked body omitted")
    jb_labels = [label for p in jb["pages"] for label in by_page[p["page_id"]]["source_labels"]]
    check(len(jb_labels) == 1192 and len(set(jb_labels)) == 1191, "Jaiminiya raw label inventory changed")
    check([x for x in jb_labels if not re.fullmatch(r"[1-3]\.[0-9]+", x)] == ["1.९", "356", "95", "264"], "Irregular Jaiminiya labels silently normalized")
    check({k: n for k, n in Counter(jb_labels).items() if n > 1} == {"1.325": 2}, "Duplicate Jaiminiya label silently repaired")
    check(any("॥3.264।" in by_page[p["page_id"]]["primary_source_text"] for p in jb["pages"]), "Malformed Jaiminiya delimiter repaired")
    redirect_page = next(p for p in jb["pages"] if p["canonical_title"] == redirected_title)
    check(redirect_page["source_labels"] == [f"2.{i}" for i in range(321, 331)], "Redirect title mismatch hidden")
    check("टंकण तिथि -" not in by_page[jb["pages"][-1]["page_id"]]["text"], "Modern typing date leaked into primary text")
    kanva = witnesses["shatapatha-brahmana-kanva"]
    check(kanva["coverage_extent"]["source_sections"] == ["3.2.9", "3.2.10"] and kanva["coverage_extent"]["completeness"] == "known_partial_no_whole_work_capture", "Partial Kanva source inflated into a whole work")

    check(source_chars == audit["source_characters"] == 2465680, "Total raw character accounting mismatch")
    check(selected_chars == audit["selected_source_characters"] == 2313100, "Total selected character accounting mismatch")
    check(annotations == ANNOTATION_COUNTS == audit["excluded_annotation_counts"], "Annotation accounting totals changed")
    check(audit["views_by_work"] == EXPECTED_VIEWS, "Audit per-work totals changed")
    check(audit["view_types"] == {"primary_text_block": 141, "mixed_primary_commentary": 1}, "Mixed/primary view totals changed")
    for key in ("structured_passages_added", "reading_records_added", "english_translation_records_added", "independent_human_reviews_added"):
        check(audit[key] == 0, "Source acquisition inflated progress")
    # Shared-register integration is checked when present. The standalone module
    # remains useful before the coordinator integrates the six source entries.
    register_path = root / "data/source-register.json"
    if register_path.exists():
        register = json.loads(register_path.read_text())
        candidates = register.get("sources", []) if isinstance(register, dict) else register
        registered = {s["id"]: s for s in candidates}
        for source_id, work_id in SOURCE_TO_WORK.items():
            if source_id not in registered:
                continue
            source = registered[source_id]
            check(source["work_ids"] == [work_id] and source["license"] == manifest["license"], "Integrated registry identity/license mismatch")
            witness = witnesses[work_id]
            check({f["path"] for f in source["local_files"]} == set(witness["file_paths"]), "Integrated registry raw file inventory mismatch")
            for f in source["local_files"]:
                check(f["sha256"] == files[f["path"]]["sha256"] and f["bytes"] == files[f["path"]]["bytes"], "Integrated registry file hash mismatch")
    return {
        "source_views": 142, "work_identities": 6, "raw_files": 43,
        "attributed_source_pages": 152, "source_characters_accounted": source_chars,
        "selected_source_characters": selected_chars,
        "source_label_defects_preserved": True,
        "unverified_canonical_passages_created": 0,
    }


if __name__ == "__main__":
    print(json.dumps(validate_more_vedic_prose(), ensure_ascii=False))
