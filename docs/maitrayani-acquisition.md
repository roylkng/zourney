# Maitrāyaṇī Saṃhitā acquisition

Checked 13 December 2026. The archive now contains a versioned Sanskrit witness of the Maitrāyaṇī Saṃhitā, together with its mechanically transformed plain parallel. This closes a source-presence gap. It does not certify a critical edition, complete historical survival, a translation or completed study.

## Why this source changes the earlier acquisition decision

The earlier [source survey](next-witness-sources.md) inspected GRETIL's legacy HTML, whose historical TITUS notice did not clearly establish redistribution terms. The new source is GRETIL's **7 May 2025 TEI release in the institutional TextGrid repository**. Its own publication statement explicitly declares [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

Both complete TEI headers were inspected. They retain the historical TITUS notice allowing attributed scholarly use and excluding commercial use. Neither header contains an explicit prohibition on republication. The contemporary source-specific licence is recorded alongside that historical notice. No claim of unrestricted commercial reuse is made.

The source derives from Leopold von Schroeder's *Maitrāyaṇī Saṃhitā*, Leipzig 1881–1886, reprinted Wiesbaden 1970–1972. Its digital lineage credits Makoto Fushimi, Osaka, 2015, the TITUS version by Jost Gippert dated 5 May 2016, and the GRETIL conversion and metadata contributors. All original credits remain in the captured XML.

| Witness | Versioned institutional object | Exact bytes | SHA-256 |
|---|---|---:|---|
| Analytic | [textgrid:49kjp.0](https://textgridrep.org/browse/49kjp.0) | 1,170,301 | `ac5925c39670afb4c26701ea650d3dc589c6ca55da75662c48a2a95e5a85cbec` |
| Plain parallel | [textgrid:49kn5.0](https://textgridrep.org/browse/49kn5.0) | 1,161,241 | `13a92ea2ed66916ccb758f10eeb10750d6337a0f77aec4c274a0cc1d8b6d6bc8` |

The [analytic TEI download](https://textgridlab.org/1.0/tgcrud-public/rest/textgrid%3A49kjp.0/data), [plain TEI download](https://textgridlab.org/1.0/tgcrud-public/rest/textgrid%3A49kn5.0/data) and each object's metadata were fetched directly from TextGrid. The captured repository metadata identifies object revision zero, byte extent and MD5 fixity. Those publisher measurements match the local source bytes. Project SHA-256 hashes provide an additional local integrity check.

## Representation and measured extent

The analytic witness retains resolved sandhi with comma markers. The plain witness describes sandhi that was mechanically restored for search. They are **two transformations in one digital lineage**, not independent recensions. Neither is a newly produced project Padapāṭha.

| Measurement | Analytic | Plain parallel |
|---|---:|---:|
| Kāṇḍas represented by source labels | 4 | 4 |
| Prapāṭhakas in the four kāṇḍas | 11 / 13 / 16 / 14 | 11 / 13 / 16 / 14 |
| TEI `ab` blocks | 5,540 | 5,540 |
| Terminal source-label clusters | 653 | 653 |
| Source-label occurrences | 656 | 656 |
| Distinct source labels | 654 | 654 |
| Editorial note spans | 351 | 351 |
| Page-reference spans | 256 | 256 |
| Source headings | 1 | 1 |
| Parsed body characters preserved | 915,457 | 903,054 |
| Normalized section records | 653 | 0 |
| Separate whole-source views | 0 | 1 |

The label sequence begins at `MS_1,1.1` and ends at `MS_4,14.18`. No internal numeric gaps were found within the 54 source-labelled kāṇḍa/prapāṭhaka groups. This is a numbering check on the captured files. It does not independently establish that every section agrees with Schroeder's printed edition.

Two source blocks end in several labels:

- `MS_2,1.1`, `MS_2,1.2` and `MS_2,1.3` occur together at the end of one block. The latter two labels occur again at later block endings.
- `MS_3,4.2` and `MS_3,4.3` occur together at another block ending.

Each combined cluster is retained as **one source section**, with its full label array. The importer neither splits that section into invented subpassages nor deduplicates its labels. The resulting 653 records are edition-specific source sections, not a canonical mantra count.

## Primary text and editorial material

The original XML stays unchanged. The reader's analytic text excludes the TEI's explicitly red editorial spans, blue page-reference spans and heading. Those exact characters are preserved separately as related source material. Section labels remain in the exact source projection and metadata, while the reader displays the section's wording without its terminal label cluster.

The import records exact character ranges back into the parsed TEI body. The analytic records, related material and final formatting reconstruct every body character without a gap or overlap. The plain source view retains its complete parsed body and a separate display projection with editorial layers removed. Header and XML-markup bytes remain in the original vendor files.

Ancillary material is attached to a nearby section for navigation. That attachment does not establish the precise semantic scope of an editor's note or page boundary.

## Material limitations

- Both headers state that apparent errors were silently corrected upstream and describe IAST normalization. This is not a diplomatic manuscript transcription.
- The generic `refsDecl` template incorrectly mentions *Bhairavastava*. Work identity and navigation use the actual Maitrāyaṇī title, bibliographic source and `MS` labels. The defective template remains preserved in the XML.
- Combined and repeated labels need comparison with the printed edition before any correction or further segmentation.
- This import adds no English translation, reading notes, word analysis or independent human review.

## Rebuild and verification

The canonical witness manifest is [data/maitrayani-witness.json](../data/maitrayani-witness.json). The complete generated accounting is [data/maitrayani-import-audit.json](../data/maitrayani-import-audit.json).

```bash
python scripts/import_maitrayani.py
python scripts/validate_maitrayani.py
```

The independent validator reads source bytes, repository metadata and generated records directly. It checks source fixity, the source-specific licence, separate primary/editorial projections, all 656 label occurrences, combined and repeated labels, full-body reconstruction and unchanged reading status.
