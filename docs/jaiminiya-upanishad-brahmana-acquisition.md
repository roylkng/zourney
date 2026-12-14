# Jaiminīya Upaniṣad Brāhmaṇa acquisition

Acquired and checked 14 December 2026. The work identity is `jaiminiya-upanishad-brahmana`. This is the Jaiminīya or Talavakāra Upaniṣad Brāhmaṇa, distinct from the Jaiminīya Saṃhitā and the Jaiminīya Brāhmaṇa proper. Its existing catalogue relationship to the embedded Kena Upaniṣad remains a relationship, not an additional acquisition or an automatic passage alignment.

## Acquired material

| Layer | Selected source | Preserved extent | Counting unit |
|---|---|---|---|
| Sanskrit | Sanskrit Library first XML edition, version 0.1, 2010, public reader response captured in 2026 | All 3,161 token lines, containing 21,954 raw tokens, with final work colophon | 42 source groups bounded by explicit anuvāka colophons |
| English | Hanns Oertel, *The Jāiminīya or Talavakāra Upaniṣad Brāhmaṇa: Text, Translation, and Notes*, JAOS 16, 1896 | Complete 182-page article, printed 79–260, plus one modern JSTOR rights cover | 145 bilingual translation-bearing pages, printed 81–225 |
| Ancillary historical material | Oertel introduction, separate notes, indexes and corrections | Printed 79–80 and 226–260, plus the rights cover | Preserved outside translation-body counts |

Acquisition adds no project reading, word annotation, independent philological review or completed Saṃhitā target. The raw Sanskrit tokens are source tokens, not a project word study.

## Sanskrit provenance and rights

The [source-specific Sanskrit Library catalogue](https://sanskritlibrary.org/catalogsText/titus/vedic/jub.html) identifies Peter M. Scharf as editor, Matthias H. Ahlborn as XML/TEI contributor, and the Sanskrit Library's 2010 copyright. It explicitly grants [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) reuse and derivatives with the stated attribution and the same license.

The catalogue credits Jost Gippert's TITUS 2008 witness, based on Hanns Oertel's 1896 article, entered by Masato Fujii and proofread by Mieko Kajihara in 1995. All credits are retained in the manifest, normalized records and source register. This acquisition relies on the Sanskrit Library's specific grant, rather than extending the project's general TITUS reference-only entry.

The catalogue's public Text button selects `titus/vedic/jub`. The official reader's JavaScript sends that selection to the public [LoadText endpoint](https://sanskritlibrary.org/LoadText?text=titus%2Fvedic%2Fjub&texttype=forTranslation). The exact response and catalogue HTML are preserved under `corpus/vendor/sanskrit-library/jaiminiya-upanishad-brahmana/`, with SHA-256 hashes and request URLs in `data/jaiminiya-upanishad-brahmana-witness.json`.

The response is hash-pinned. The institution does not expose an immutable revision identifier for this public reader response. A later response with different bytes must not silently replace the captured witness. The importer's optional `fetch_missing()` helper restores a missing file only if downloaded bytes match the pinned length and SHA-256. The ordinary build is offline and does not fetch or refresh sources.

## Sanskrit grouping and display

The public API supplies an array of token lines. Every first token begins with the reader's `c` line prefix. Numerical printed passage references are absent. A project-generated canonical verse inventory would therefore exceed the evidence in this response.

The importer partitions the complete array at the explicit anuvāka closing formulas. The four sequences contain 18, 5, 7 and 12 groups. The final work colophon belongs to the last group. Source IDs are sequential, such as `jub.sl.source0001`, and references identify source groups rather than printed verse numbers. Book navigation derives from the four restarts at the first anuvāka. No automatic equivalence to Oertel's numbered subsections is asserted.

`source_text` retains every original token, including the `c` prefix, joined with documented spaces and newlines. The raw JSON remains unchanged. Display text removes the reader prefix and transliterates basic SLP1 letters to IAST. This transformation is explicit and reproducible. It does not repair grammar or variant readings.

Two source issues remain visible:

- **147 U+007F control characters** occur in the captured token stream. The display uses `⟦U+007F⟧` for each occurrence. Their intended phonetic or editorial value has not been guessed. The original code points remain in `source_text` and the vendor file.
- **84 backslashes** occur in bracket escape sequences. Those sequences remain visible and unchanged. The source also contains repeated, omitted or irregular khaṇḍa formulas, including formulas inside a prose line. The larger anuvāka groups avoid treating those irregularities as a clean verse inventory.

These are limitations of this selected electronic witness and its reader projection. Full line-by-line collation against the printed edition is pending. Complete preservation of the captured response is not a claim of a critical or error-free Sanskrit edition.

## Oertel bilingual scan and English extent

The [Internet Archive item](https://archive.org/details/jstor-592488) preserves Oertel's article, [DOI 10.2307/592488](https://doi.org/10.2307/592488). The acquired files are the scan PDF, DjVu OCR XML, scan metadata, archive metadata, and JSTOR's article XML. Their exact bytes and hashes are registered. The JSTOR XML supplies 182 consecutive printed page labels from 79 through 260, independently confirming the historical article range.

Visual checks covered the modern rights notice, printed title page 79, body opening 81, final body 225, separate NOTES opening 226, and final index/corrections page 260. The modern rights cover explicitly permits posting and redistribution for noncommercial purposes. That source-specific notice is preserved with the scan.

The main text interleaves Roman Sanskrit above English translation, with smaller critical notes. Printed page 81 opens I.1.1. Printed page 225 contains IV.28, the final Sanskrit work colophon and the repeated final English sentence. Printed page 226 begins the separate NOTES section.

The generic English importer therefore assigns zero-based OCR objects **3–147 inclusive**, equivalent to printed **81–225**, to this work. That produces **145 translation-bearing page records**. Objects 0–2 and 148–182 are classified as ancillary. Each OCR record preserves the complete page projection. It does not pretend to provide clean English-only prose or sentence-level separation from Sanskrit and footnotes.

OCR diacritics, Sanskrit and numerals are often defective. No silent corrections are applied. The English source is separately identified as a translation and explicitly excluded from primary Sanskrit acquisition and structured Sanskrit totals. Its source ID is `ia-oertel-jaiminiya-upanishad-brahmana-1896`.

## Reproducibility and validation

Run the Sanskrit importer and independent validator after the sources are integrated into the shared register:

```bash
python scripts/import_jaiminiya_upanisad_brahmana.py
python scripts/validate_jaiminiya_upanisad_brahmana.py
```

The validator does not import the importer. It independently reopens the exact token response, identifies every closing formula, verifies the four source sequences, and reconstructs all 3,161 lines and 21,954 tokens without loss, overlap or duplication. It checks the declared transliteration, control-code visibility, source selectors, stable IDs, licenses, attribution and unchanged reading state. It also verifies the historical source hashes, all printed article labels, the rights notice and the body/notes/corrections boundaries.

The Oertel English witness uses `scripts/import_english_translations.py` and its independent generic validator. The complete source-specific manifest is `data/jaiminiya-upanishad-brahmana-witness.json`. Normalized Sanskrit is in `corpus/normalized/jaiminiya-upanishad-brahmana.jsonl`, and its reconstruction audit is `data/jaiminiya-upanishad-brahmana-import-audit.json`.

The 42 Sanskrit source groups and 145 bilingual OCR pages use different units. They must not be added together as a passage count or aligned by their list positions.
