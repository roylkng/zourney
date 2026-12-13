# Griffith Rigveda English witness

The complete named hymn-page sequence has been captured from English Wikisource. It supplies **1,027 translation bodies from 1,028 hymn pages**. This is an acquired historical witness, with known missing English content and unreviewed transcription. It does not establish a complete English translation of every Sanskrit verse.

## Extent

| Captured or derived unit | Count | Qualification |
|---|---:|---|
| Named hymn pages | 1,028 | All ten edition books, including the Vālakhilya group |
| Translation bodies in the reader | 1,027 | One record per supplied hymn body, without stanza-level alignment |
| Direct text bodies | 1,023 | Text projected from pinned raw revisions |
| Scan-backed rendered hymn bodies | 4 | Hymns 1.1, 1.32, 4.27 and 5.1 |
| Notice-only page | 1 | Hymn 1.179, retained in the raw source and audit, excluded from translation records |
| Hymns with known Latin translated verses | 1 | Hymn 1.126, verses 6–7 |
| Ancillary work pages | 12 | Root title page, ten book contents pages and preface |
| Referenced scan-page revisions | 21 | Title, preface and dependencies of the four rendered hymns |
| Exact captured API response files | 36 | 2,687,471 bytes, each with URL, length and SHA-256 |

The edition's book counts are 191, 43, 62, 58, 87, 75, 104, 103, 114 and 191. Every address is explicitly present in [the witness manifest](../data/rigveda-english-witness.json). The manifest and [page audit](../data/rigveda-english-import-audit.json) distinguish page capture from the presence of translated content.

## Material limitations

**Missing or non-English content.** The pinned page for 1.179 supplies a notice pointing to the printed appendix, rather than the hymn translation. It is not included in the translation count. Hymn 1.126 retains Latin for verses 6 and 7. No exhaustive language or verse-completeness collation has been performed for the remaining pages. Original printed volumes and their appendices are separate OCR witnesses, with separate scan-completeness qualifications.

**Edition numbering.** Griffith places the eleven Vālakhilya hymns at the end of Book 8. His Book 8 hymns 49–92 correspond to standard Śākala addresses 60–103, and his hymns 93–103 to the Vālakhilya addresses 49–59. The import retains Griffith's own addresses. These labels must not be joined to Sanskrit IDs merely because their numbers match. The [captured Book 8 contents page](https://en.wikisource.org/w/index.php?oldid=14399956) preserves this edition sequence.

**Commentary and spelling.** Most direct pages do not reproduce the published commentary. Four scan-backed hymn records preserve supplied commentary in `commentary_text`. Three use the site's reference lists. The unproofread scan page for 4.27 places its notes in one ordinary paragraph after the poem, and the import separates that complete paragraph at its documented boundary. Historical wording and transcription defects are retained. In 10.90, two `SIC` templates display “cats” and suggest “eats”. The projection retains the displayed source spelling and records the suggestions without applying them.

## Reproducible source projection

Raw API responses are stored without modification under `corpus/vendor/wikisource/english-rigveda/`. Each page has its page ID, pinned revision, timestamp, upstream SHA-1 and local content SHA-256. Direct text spans use Unicode codepoint offsets into the preserved wikitext. The projection removes container markup and normalizes display whitespace. It preserves wording, diacritics, punctuation and visible anchor text.

For the four scan-backed hymns, captured `action=parse` HTML supplies the rendered body, and the associated raw `Page:` revisions are retained separately. The HTML response is itself a hashed source snapshot. A parent revision alone does not freeze every nested template dependency, so the import does not claim that live rendering of that old revision will reproduce the same HTML indefinitely. The committed captured response provides the reproducible input.

The importer selects `div.prp-pages-output[lang=en]`, removes page-number and interface elements, and separately preserves the commentary. It does not manufacture English from transclusion directives. Raw title, preface, book navigation, notices and scan-page material remain available even when they are not exposed as translation records.

## Attribution and reuse

Ralph T. H. Griffith translated the edition titled *The Hymns of the Rigveda, translated with a popular commentary*, second edition, Benares, E. J. Lazarus and Co., 1896–1897. English Wikisource contributors produced the acquired digital transcription. The [pinned work page](https://en.wikisource.org/w/index.php?oldid=14506090) explicitly applies `PD-old` to the original and the historical translation. Its title leaf identifies volume I as 1896.

Wikisource's [copyright policy](https://en.wikisource.org/w/index.php?oldid=15195841) identifies contributor text as CC BY-SA 4.0 unless otherwise stated. This import retains source revision links and contribution-history links, credits Griffith and Wikisource contributors, and records [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) for the acquired transcription and contributions while preserving the public-domain status of the underlying historical translation.

## Verification

```bash
python scripts/import_rigveda_english.py
python scripts/validate_rigveda_english.py
```

The validator verifies every raw file's length and SHA-256, every page's identity and revision hashes, complete named-address coverage, an independent limited projection of all 1,023 direct bodies, rendered-parent identity, commentary boundaries, the missing hymn notice, the known Latin verses, retained correction suggestions and deterministic rebuilding. Translation acquisition adds zero Sanskrit source passages, zero project readings and zero independent philological reviews.

## Original volume I scan defects

The bounded replacement search did not establish a continuous original volume I scan. Its [candidate audit](../data/rigveda-english-rejected-candidates.json) preserves upstream URLs, byte lengths, SHA-256 hashes, actual title-page evidence, pagination discontinuities and separate OCR-empty page indexes.

| Candidate | Finding |
|---|---|
| `in.gov.ignca.16311`, 1896 volume I | Retained as `ia-griffith-rigveda-1896-v1-defective`, with zero reader records. The audited scan misses printed pages 4–5, 32–33, 124–125, 430–431 and 614–615, and duplicates pages 10 and 11 |
| `in.ernet.dli.2015.104118` and `in.ernet.dli.2015.537225`, 1896 volume I | Both reproduce the early gap at pages 4–5 and the duplicated page 10. Neither qualifies as a complete replacement |
| Wikimedia Commons, *The Hymns of the Rigveda Vol 1.djvu* | The updated file has 728 pages, but still lacks pages 4–5. More image pages do not establish continuous coverage |
| `in.ernet.dli.2015.284070`, 1920 volume I | Contains pages 4–5 but omits pages 92–93, and duplicates pages 246–247 and 526–527 |
| `hymnsrigveda00grifgoog` and `hymnsrigveda01grifgoog` | Their `date=1920` metadata is misleading. Actual title leaves identify Harvard scans of volume II, 1890, and volume III, 1891. Neither is volume I |

Only the registered defective 1896 source has files included in the repository. Other candidates are documented research results, with no associated source files included. Known gaps are minimum confirmed defects unless the fuller registered source audit is specified. An unverified 1920 volume I lead is recorded separately without a completeness claim.

These scan findings do not reduce the independently captured Wikisource body count. They do prevent a claim that the project has acquired and verified a complete original all-English Rigveda edition. The original appendix also preserves Latin portions, so recovering missing scan pages alone would not close the English-language gap.
