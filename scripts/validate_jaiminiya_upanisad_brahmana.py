#!/usr/bin/env python3
"""Independent integrity gate for JUB Sanskrit and its bilingual scan evidence."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError("Jaiminīya Upaniṣad Brāhmaṇa: " + message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def validate_jaiminiya_upanisad_brahmana(root=ROOT, check_registry=True):
    root = Path(root)
    read = lambda name: json.loads((root / name).read_text(encoding="utf-8"))
    manifest = read("data/jaiminiya-upanishad-brahmana-witness.json")
    audit = read("data/jaiminiya-upanishad-brahmana-import-audit.json")
    scan = manifest["historical_scan_verification"]
    for item in manifest["local_files"] + scan["local_files"]:
        raw = (root / item["path"]).read_bytes()
        require(len(raw) == item["bytes"] and sha(raw) == item["sha256"], "source fixity differs: " + item["path"])
    licence = manifest["rights_evidence"]
    catalogue = (root / licence["path"]).read_text(encoding="utf-8")
    require(licence["required_text"] in catalogue and licence["license_href"] in catalogue,
            "source-specific derivative licence evidence is missing")
    for name in ("Peter M. Scharf", "Matthias H. Ahlborn", "Jost Gippert", "Masato Fujii", "Mieko Kajihara", "Hanns Oertel"):
        require(name in catalogue and name in manifest["attribution"], "lost attribution: " + name)

    document = read(manifest["path"])
    require(set(document) == {"lines"}, "public reader response structure changed")
    lines = document["lines"]
    require(len(lines) == manifest["expected_token_lines"] == 3161, "source line count differs")
    require(all(isinstance(tokens, list) and tokens and all(isinstance(token, str) for token in tokens)
                and tokens[0].startswith("c") for tokens in lines), "unexpected raw token or line prefix")
    require(sum(map(len, lines)) == manifest["expected_tokens"] == 21954, "raw token inventory differs")
    endings = []
    for index, tokens in enumerate(lines):
        joined = " ".join(tokens)
        if re.fullmatch(r"c\S+ 'nuvAkas samAptaH \.\.", joined):
            endings.append((index, tokens[0][1:]))
    ordinals = ("praTamo", "dvitIyo", "tftIyo", "caturTo", "paYcamo", "zazWo", "saptamo", "azwamo", "navamo",
                "daSamo", "ekAdaSo", "dvAdaSo", "trayodaSo", "caturdaSo", "paYcadaSo", "zoqaSo", "saptadaSo", "azwAdaSo")
    expected_order = [ordinal for length in (18, 5, 7, 12) for ordinal in ordinals[:length]]
    require([value for _, value in endings] == expected_order, "anuvāka colophons omit, duplicate or reorder source groups")
    require(lines[-1] == ["city", "upanizadbrAhmaRaM", "samAptam", ".."], "final work colophon differs")
    require(lines[0] == ["cprajApatir", "vA", "idaM", "trayeRa", "vedenAjayad", "yad", "asyedaM", "jitaM", "tat", "."], "source opening differs")

    rows = [json.loads(line) for line in (root / manifest["normalization"]["output_path"]).read_text(encoding="utf-8").splitlines()]
    require(len(rows) == len(endings) == manifest["expected_groups"] == 42, "source unit count differs")
    require(len({row["id"] for row in rows}) == len(rows), "duplicate source ID")
    # Independent character-table reconstruction. No code is imported from the importer.
    letters = "AIUfFxXEO MHK GNCJYwWqQRTDPBSzL".replace(" ", "")
    values = ["ā", "ī", "ū", "ṛ", "ṝ", "ḷ", "ḹ", "ai", "au", "ṃ", "ḥ", "kh", "gh", "ṅ", "ch", "jh", "ñ",
              "ṭ", "ṭh", "ḍ", "ḍh", "ṇ", "th", "dh", "ph", "bh", "ś", "ṣ", "ḷ"]
    require(len(letters) == len(values), "validator transliteration table length differs")
    mapping = dict(zip(letters, values))
    mapping["\x7f"] = "⟦U+007F⟧"
    cursor, book, anuvaka, all_tokens = 0, 0, 0, []
    for order, (row, ending) in enumerate(zip(rows, endings), 1):
        terminal, ordinal = ending
        if ordinal == "praTamo":
            book += 1
            anuvaka = 0
        anuvaka += 1
        end = len(lines) if order == len(rows) else terminal + 1
        selected = lines[cursor:end]
        raw_projection = "\n".join(" ".join(tokens) for tokens in selected)
        prepared = "\n".join(" ".join([tokens[0][1:]] + tokens[1:]) for tokens in selected)
        display = "".join(mapping.get(char, char) for char in prepared)
        identifier = f"jub.sl.source{order:04d}"
        selector = {"format": "sanskrit_library_token_json", "json_pointer": "/lines",
                    "line_start": cursor, "line_end_exclusive": end, "range_unit": "zero_based_array_indices"}
        require(row["id"] == identifier and row["source_order"] == order, "source ordering differs")
        require(row["source_id"] == manifest["source_id"] and row["work_id"] == manifest["work_id"], "source/work identity differs")
        require(row["source_text"] == raw_projection and row["text"] == display, "lossless projection or declared transliteration differs")
        require(row["source_selector"] == selector, "raw JSON array selector differs")
        require(row["source_path"] == manifest["path"] and row["source_sha256"] == row["source_revision_id"] == manifest["sha256"], "provenance differs")
        require(row["source_url"] == manifest["source_url"], "source catalogue link differs")
        require(row["source_ref"] == f"SL-JUB:source-anuvaka-{order:02d}" and row["source_ref_status"] == "source_colophon_group_not_printed_verse_reference", "source reference was promoted to a printed verse identifier")
        require(row["source_colophon"] == {"line_index": terminal, "tokens": lines[terminal]}, "colophon locator differs")
        require(row["location"] == {"chapter": book, "section": anuvaka}, "navigation reset differs")
        group = manifest["source_groups"][order - 1]
        require(group == {"source_order": order, "line_start": cursor, "line_end_exclusive": end,
                          "colophon_line_index": terminal, "colophon_tokens": lines[terminal],
                          "navigation_book": book, "navigation_anuvaka": anuvaka}, "manifest group inventory differs from actual colophons")
        require(row["license"] == manifest["license"] == "CC-BY-NC-SA-3.0" and row["license_url"] == manifest["license_url"], "licence differs")
        require(row["attribution"] == manifest["attribution"] and row["text_type"] == "primary", "source attribution or type differs")
        require(row["unit_kind"] == manifest["normalization"]["unit_kind"] == "edition_specific_anuvaka_group_not_canonical_verse", "unit was promoted to a canonical verse")
        require(row["passage_unit"] == "source_anuvaka_group", "source unit classification differs")
        require(row["reading_status"] == "unstarted" and row["counts_as_read"] is False and row["independently_reviewed"] is False, "import advances study or review")
        require(row["source_warnings"][:len(manifest["source_warnings"])] == manifest["source_warnings"], "source limitations were lost")
        require(row["source_projection"] == {"transformation": "sl-token-join-preserving-prefix-v1",
                    "sha256": sha(raw_projection.encode()), "source_line_count": len(selected),
                    "source_token_count": sum(map(len, selected))}, "projection audit differs")
        expected_audit = {"id": identifier, "source_order": order, **selector,
                          "source_text_sha256": sha(raw_projection.encode()), "display_text_sha256": sha(display.encode()),
                          "source_tokens": sum(map(len, selected)), "unresolved_u007f_count": raw_projection.count("\x7f"),
                          "source_backslash_count": raw_projection.count("\\")}
        require(audit["groups"][order - 1] == expected_audit, "group audit differs")
        if "\x7f" in raw_projection:
            require("U+007F" in " ".join(row["source_warnings"]), "unresolved control-character warning is absent")
        all_tokens.extend(selected)
        cursor = end
    require(all_tokens == lines and cursor == len(lines), "source token array is not reconstructed exactly")
    by_book = dict(sorted(Counter(str(row["location"]["chapter"]) for row in rows).items()))
    require(by_book == manifest["groups_by_navigation_book"] == audit["records_by_navigation_book"] == {"1": 18, "2": 5, "3": 7, "4": 12}, "book navigation inventory differs")
    require(audit["source_records"] == 42 and audit["token_lines"] == 3161 and audit["source_tokens"] == 21954, "audit totals differ")
    require(audit["unresolved_u007f_count"] == 147 and audit["source_backslash_count"] == 84, "source anomaly inventory differs")
    require(audit["project_readings_added"] == audit["independent_reviews_added"] == audit["samhita_targets_completed"] == 0, "source acquisition advances unrelated completion")

    article = ET.parse(root / scan["article_xml_path"]).getroot()
    labels = [int(re.sub(r"\D", "", node.findtext("label", ""))) for node in article.findall("./pages/list-item")]
    require(labels == list(range(79, 261)), "JSTOR historical article page labels are not complete and ordered")
    require(article.findtext("year", "").strip() == "1896" and article.findtext("volume", "").strip() == "16", "historical edition identification differs")
    objects = ET.parse(root / scan["djvu_xml_path"]).getroot().findall(".//OBJECT")
    require(len(objects) == scan["source_ocr_pages"] == 183, "bilingual scan object count differs")
    page = lambda index: "\n".join(" ".join("".join(word.itertext()) for word in line.findall("WORD")) for line in objects[index].findall(".//LINE"))
    require("redistribute in any way for non-commercial" in page(0), "JSTOR noncommercial redistribution notice is absent")
    require("Jaiminiya-Upanisad-Beahmanam." in page(3) and "I. 1." in page(3), "bilingual body opening differs")
    require("IV. 28. 1." in page(147) and "he wins the same world with the Sfivitri itself." in page(147), "bilingual body ending differs")
    require(':n"otes.' in page(148).lower(), "separate NOTES boundary differs")
    require("CORRECTIONS" in page(182).upper(), "terminal corrections page differs")
    require(scan["translation_body_objects"] == {"start": 3, "end_exclusive": 148, "printed_start": 81, "printed_end": 225}, "translation extent differs")

    if check_registry:
        sources = {source["id"]: source for source in read("data/source-register.json")["sources"]}
        require(manifest["source_id"] in sources and scan["source_id"] in sources, "sources have not been integrated into source-register.json")
        source = sources[manifest["source_id"]]
        require(source["coverage"]["counts_as_acquired_primary"] is True and source["coverage"]["normalized_source_records"] == 42, "registered Sanskrit count differs")
        require(source["local_files"] == manifest["local_files"], "registered Sanskrit raw files differ")
        require(source["license"] == manifest["license"] and source["work_ids"] == [manifest["work_id"]], "registered Sanskrit rights or work differs")
        translation = sources[scan["source_id"]]
        require(translation["local_files"] == scan["local_files"], "registered bilingual raw files differ")
        require(translation["text_type"] == "translation" and translation["coverage"]["counts_as_acquired_primary"] is False
                and translation["coverage"]["translation_ocr_pages"] == 145, "bilingual translation classification differs")
    return {"source_records": 42, "token_lines": 3161, "source_tokens": 21954,
            "translation_body_pages": 145, "historical_article_pages": 182,
            "unresolved_u007f_characters": 147, "project_readings_added": 0, "samhita_targets_completed": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-unregistered", action="store_true", help="check source data before shared-register integration")
    args = parser.parse_args()
    print(json.dumps(validate_jaiminiya_upanisad_brahmana(check_registry=not args.allow_unregistered), ensure_ascii=False))
