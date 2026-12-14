#!/usr/bin/env python3
"""Independently verify OCR page assignments and English coverage accounting."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def validate_english_translations(root=ROOT):
    root = Path(root)
    read = lambda name: json.loads((root / name).read_text(encoding="utf-8"))
    sources = {s["id"]: s for s in read("data/source-register.json")["sources"]}
    works = {w["id"]: w for w in read("data/text-catalogue.json")["works"]}
    rows = {}
    for path in sorted((root / "corpus/translations").glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            require(row["id"] not in rows, "Duplicate English translation ID")
            require(row["work_id"] in works and row["source_id"] in sources, "Unknown English work/source")
            source = sources[row["source_id"]]
            require(source.get("text_type") == "translation", "English source is not identified as a translation")
            require(source.get("coverage", {}).get("counts_as_acquired_primary") is False, "Translation claims Sanskrit primary acquisition")
            require(row["work_id"] in source.get("work_ids", []), "English source mapped to wrong work")
            require(row.get("counts_as_read") is False and row.get("counts_as_structured_passage") is False,
                    "An imported translation falsely advances reading or Sanskrit passage counts")
            require(row.get("independently_reviewed") is False, "An import claims independent philological review")
            require(row.get("language") == "en" and row.get("translator") and row.get("edition_title"), "Missing language or edition attribution")
            require(row.get("has_translation_text", True) is True, "Gap notices must remain outside translation content counts")
            require(isinstance(row.get("text"), str) and row["text"].strip(), "Empty English translation record")
            rows[row["id"]] = row

    audit = read("data/english-ocr-import-audit.json")
    audit_by_source = {w["source_id"]: w for w in audit["witnesses"]}
    manifest = read("data/english-witnesses.json")
    witness_ids = {w["source_id"] for w in manifest["ocr_witnesses"]}
    require(len(witness_ids) == len(manifest["ocr_witnesses"]), "Duplicate OCR witness declaration")
    require(len(audit_by_source) == len(audit["witnesses"]) and set(audit_by_source) == witness_ids,
            "OCR source audit differs from declared witnesses")
    require({r["source_id"] for r in rows.values() if r["unit_kind"] == "translation_ocr_page"} <= witness_ids,
            "An OCR translation source bypasses exact reconstruction or remains after a dump-only downgrade")
    reconstructed, total_pages, empty_pages = 0, 0, 0
    for witness in manifest["ocr_witnesses"]:
        source_id = witness["source_id"]
        raw = (root / witness["xml_path"]).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == witness["xml_sha256"], "OCR source hash changed")
        objects = ET.fromstring(raw).findall(".//OBJECT")
        require(len(objects) == witness["expected_pages"], "OCR page count changed")
        assignments = {}
        for group in witness["page_groups"]:
            for n in range(group["start_page"], group["end_page_exclusive"]):
                require(n not in assignments and 0 <= n < len(objects), "Overlapping/out-of-range English work pages")
                assignments[n] = group
        empty_body = {r["object_index"]: r for r in witness.get("empty_body_pages", [])}
        require(len(empty_body) == len(witness.get("empty_body_pages", [])), "Duplicate empty body-page declaration")
        require(all(n in assignments for n in empty_body), "Empty body-page declaration outside translated section")
        audited = audit_by_source[source_id]
        require(len(audited["pages"]) == len(objects), "OCR page audit omits pages")
        expected_ids = set()
        for n, page in enumerate(objects):
            lines = []
            words_in_lines = []
            for line in page.findall(".//LINE"):
                words = ["".join(word.itertext()) for word in line.findall("WORD")]
                words_in_lines.extend(words)
                lines.append(" ".join(words))
            all_words = ["".join(word.itertext()) for word in page.findall(".//WORD")]
            require(words_in_lines == all_words, f"OCR words outside accounted line structure: {source_id}:{n}")
            text = "\n".join(lines)
            sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
            check = audited["pages"][n]
            require(check["object_index"] == n and check["source_usemap"] == page.get("usemap"), "OCR page identity changed")
            require(check["text_chars"] == len(text) and check["text_sha256"] == sha and check["word_nodes"] == len(all_words), "OCR page projection differs")
            if n in empty_body:
                require(not text.strip() and not all_words, "Declared empty body page contains OCR words")
                require(check["classification"] == "translation_body_ocr_empty"
                        and check["work_id"] == assignments[n]["work_id"]
                        and check["counts_as_translation_content"] is False,
                        "Empty source page is misclassified as translation content")
                require(f"translation.{source_id}.page{n:04d}" not in rows, "Empty body page counted as English content")
                empty_pages += 1
            elif n in assignments:
                group = assignments[n]
                identifier = f"translation.{source_id}.page{n:04d}"
                expected_ids.add(identifier)
                require(identifier in rows, "Missing English OCR page: " + identifier)
                row = rows[identifier]
                require(row["text"] == text and row["work_id"] == group["work_id"], "OCR text or work assignment changed")
                require(row["source_selector"] == {"format": "djvu_xml", "object_index": n, "usemap": page.get("usemap")}, "OCR source selector changed")
                require(row["source_path"] == witness["xml_path"] and row["source_sha256"] == witness["xml_sha256"], "OCR provenance changed")
                require(row["source_revision_id"] == witness["xml_sha256"] and row["source_order"] == n,
                        "OCR revision or page order changed")
                require(row["source_projection"] == {"transformation": "djvu-word-line-projection-v1", "sha256": sha,
                                                       "word_nodes": len(all_words)}, "OCR projection provenance changed")
                leaf_match = re.search(r"_(\d+)\.djvu$", page.get("usemap", ""))
                leaf = int(leaf_match[1]) if leaf_match else None
                page_url = f"https://archive.org/details/{witness['archive_id']}/page/n{leaf}/mode/1up" if leaf is not None else witness["source_url"]
                require(row["source_leaf"] == leaf and row["source_url"] == page_url, "OCR source-page link changed")
                printed = group["first_printed_page"] + n - group["start_page"] if "first_printed_page" in group else None
                printed = witness.get("printed_page_overrides", {}).get(str(n), printed)
                basis = group.get("printed_page_basis", "inferred_from_declared_edition_page_range") if printed is not None else None
                require(row["printed_page"] == printed and row["printed_page_basis"] == basis, "OCR printed-page qualification changed")
                expected_warnings = list(dict.fromkeys(witness.get("source_warnings", []) + group.get("source_warnings", [])))
                require(row["source_warnings"] == expected_warnings and row["source_notes"] == group.get("source_notes", []),
                        "OCR source qualifications were lost or changed")
                for key in ("translator", "edition_title", "publication_year"):
                    require(row[key] == witness[key], "OCR edition attribution changed")
                require(row["quality_status"] == "uncorrected_ocr" and row["alignment_status"] == "work_level_only_no_verse_alignment", "OCR quality is overstated")
                require(check["classification"] == "translation_page" and check["translation_id"] == identifier, "OCR translation audit mismatch")
                if n == group["start_page"]:
                    require(group["opening_text"] in text[:1200], "OCR work opening boundary changed")
                if n == group["end_page_exclusive"] - 1 and group.get("closing_text"):
                    require(group["closing_text"] in text, "OCR work closing boundary changed")
                reconstructed += 1
            else:
                ranges = [r for r in witness["ancillary_ranges"] if r["start_page"] <= n < r["end_page_exclusive"]]
                require(len(ranges) == 1 and check["classification"] == ranges[0]["classification"], "OCR ancillary page unaccounted or overlapping")
        actual_ids = {key for key, row in rows.items() if row["source_id"] == source_id}
        require(actual_ids == expected_ids, "Unexpected or omitted OCR translation pages")
        require(audited["translation_page_count"] == len(expected_ids), "OCR audited translation total differs")
        require(sources[source_id]["coverage"]["translation_ocr_pages"] == len(expected_ids),
                "Registered OCR translation count differs from actual content")
        require(audited["empty_body_page_count"] == len(empty_body), "OCR empty body-page total differs")
        require(audited["ancillary_page_count"] + len(empty_body) + len(expected_ids) == len(objects),
                "OCR source-page categories do not partition the source")
        total_pages += len(objects)
    require(audit["translation_page_count"] == reconstructed, "Combined OCR total differs")
    require(audit["project_readings_added"] == 0 and audit["structured_sanskrit_passages_added"] == 0, "English import advances study")

    veda_audit = read("data/english-veda-source-audit.json")
    manifest_by_id = {w["source_id"]: w for w in manifest["ocr_witnesses"]}
    for item in veda_audit["items"]:
        source_id = item["source_id"]
        source = sources[source_id]
        registered = {f["path"]: f for f in source["local_files"]}
        require(item["xml_file"] in registered and registered[item["xml_file"]]["sha256"] == item["xml_sha256"],
                "Vedic English extent audit no longer matches its registered source")
        seen = set()
        for part in item["ranges"]:
            require(part["end_exclusive"] == part["end"] + 1 and part["page_count"] == part["end_exclusive"] - part["start"],
                    "Vedic extent audit mixes inclusive and exclusive bounds")
            positions = set(range(part["start"], part["end_exclusive"]))
            require(not seen.intersection(positions), "Vedic source audit ranges overlap")
            seen.update(positions)
        require(seen == set(range(item["expected_pages"])), "Vedic source audit drops source pages")
        source_rows = [r for r in rows.values() if r["source_id"] == source_id]
        require(item["reader_translation_records"] == len(source_rows), "Vedic audit inflates reader content")
        require(item["human_reading_or_expert_review_count_added"] == 0 and item["canonical_verse_alignment_established"] is False,
                "Vedic source audit falsely advances review or alignment")
        if item["reader_eligible"]:
            require(source_id in manifest_by_id, "Vedic reader source is not in the OCR manifest")
            witness = manifest_by_id[source_id]
            require(item["expected_pages"] == witness["expected_pages"], "Vedic audit page count differs")
            require({e["object"] for e in item["empty_body_pages"]} == {e["object_index"] for e in witness.get("empty_body_pages", [])},
                    "Vedic empty body-page exclusions differ")
            require(item.get("printed_page_overrides", {}) == witness.get("printed_page_overrides", {}),
                    "Vedic printed-page uncertainty was lost")
        else:
            require(not source_rows and source_id not in manifest_by_id
                    and source["coverage"]["state"] == "captured_incomplete_not_promoted",
                    "A defective dump-only volume was silently promoted to reader content")

    by_work = Counter(row["work_id"] for row in rows.values())
    kinds = Counter(row["unit_kind"] for row in rows.values())
    coverage = read("data/english-coverage.json")
    require(coverage["counts"]["translation_records"] == len(rows), "English coverage record total differs")
    require(coverage["counts"]["translation_records_by_kind"] == dict(kinds), "English page/section units conflated")
    require(coverage["counts"]["works_with_english_reader_records"] == len(by_work), "English work total differs")
    acquired_sources = [s for s in sources.values() if s.get("text_type") == "translation" and s.get("local_files")]
    acquired_work_ids = {work_id for s in acquired_sources for work_id in s.get("work_ids", [])}
    primary_index = {work["id"]: work for work in read("data/collection-index.json")["works"]}
    for key in ("samhitas", "principal_upanishads", "upanishads_108", "vedic_prose"):
        for row in coverage[key]:
            require(row["sanskrit_primary_captured"] == bool(primary_index[row["work_id"]]["source_ids"]),
                    "Bilingual coverage Sanskrit source presence differs from the primary index")
            require(row["english_reader_records"] == by_work[row["work_id"]], "English per-work total differs")
            require(row["english_edition_files_captured"] == (row["work_id"] in acquired_work_ids), "English capture status differs")
            require(row["proofreading_complete"] is False and row["verse_alignment_complete"] is False,
                    "Unverified proofreading or verse alignment marked complete")
            require(row["complete_english_work_verified"] is False, "Source presence promoted to complete English work")
            expected_source_ids = [s["id"] for s in acquired_sources if row["work_id"] in s.get("work_ids", [])]
            require(row["english_source_ids"] == expected_source_ids, "English source inventory differs from the source register")
            expected_gaps = []
            for source_id in expected_source_ids:
                source_coverage = sources[source_id].get("coverage", {})
                specific = source_coverage.get("work_coverage", {}).get(row["work_id"], {})
                if row["work_id"] in source_coverage.get("partial_work_ids", []) or specific.get("known_gaps"):
                    expected_gaps.append({"source_id": source_id, "extent": specific.get("extent"),
                                          "known_gaps": specific.get("known_gaps", [])})
            require(row["known_english_gaps"] == expected_gaps, "Known English source gaps dropped from coverage")
            expected_status = "not_acquired" if not row["english_edition_files_captured"] else "captured_with_known_gaps" if expected_gaps else "captured_extent_not_certified"
            require(row["english_capture_status"] == expected_status, "English capture qualification differs")
    named = coverage["upanishads_108"]
    require(len(named) == 108 and len({r["work_id"] for r in named}) == 108, "English scope omits or duplicates Upanishads")
    require(coverage["counts"]["muktika_members_with_english_files"] == sum(r["english_edition_files_captured"] for r in named), "English Upanishad total differs")
    require(coverage["counts"]["muktika_members_without_english_files"] == sum(not r["english_edition_files_captured"] for r in named), "English Upanishad gaps concealed")
    require(coverage["counts"]["muktika_members_with_known_english_gaps"] == sum(bool(r["known_english_gaps"]) for r in named), "Known partial-English count differs")
    prose = coverage["vedic_prose"]
    expected_prose = {work_id for work_id, work in works.items()
                      if work["family"] in ("Vedic Brahmanas", "Vedic Aranyakas")}
    require({row["work_id"] for row in prose} == expected_prose and len(prose) == len(expected_prose),
            "Vedic prose coverage omits or duplicates catalogue targets")
    require(coverage["counts"]["vedic_prose_catalogue_targets"] == len(prose), "Vedic prose target total differs")
    require(coverage["counts"]["vedic_prose_with_sanskrit_primary"] == sum(row["sanskrit_primary_captured"] for row in prose),
            "Vedic prose Sanskrit source total differs")
    require(coverage["counts"]["vedic_prose_with_english_files"] == sum(row["english_edition_files_captured"] for row in prose),
            "Vedic prose English source total differs")
    require(coverage["counts"]["vedic_prose_with_known_english_gaps"] == sum(bool(row["known_english_gaps"]) for row in prose),
            "Known Vedic prose English omissions concealed")
    return {"translation_records": len(rows), "translation_works": len(by_work), "ocr_translation_pages_reconstructed": reconstructed,
            "ocr_source_pages_accounted_for": total_pages, "empty_body_pages_excluded_from_content": empty_pages,
            "muktika_english_captures": coverage["counts"]["muktika_members_with_english_files"],
            "sanskrit_or_study_counts_increased_by_translation": False}


if __name__ == "__main__":
    print(json.dumps(validate_english_translations(), ensure_ascii=False, indent=2))
