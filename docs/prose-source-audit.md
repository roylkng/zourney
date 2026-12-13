# Prose Upaniṣad source audit

Date: 13 December 2026. This audit concerns the two already acquired GRETIL digital witnesses. It does not certify a critical edition, completion of reading, or coverage of every recension.

## Result

| Witness | Regular primary-text label occurrences | Additional addresses recovered from source labels | Structured source records | Numeric addresses | Reading status |
|---|---:|---:|---:|---:|---|
| Chāndogya with commentary | 623 | 5 | 628 | 628 | Unstarted |
| Bṛhadāraṇyaka, Kāṇva, with commentary | 442 | 0 | 442 | 435 | Unstarted |

The Bṛhadāraṇyaka figures differ because `BrhUp_3,9.28` has eight separately labelled parts, `:1` through `:8`. Their suffixes are retained. These are source records, not a claim of 442 separate canonical verses.

All 1,065 regular primary-label occurrences are assigned exactly once. Chāndogya contributes five further records whose addresses come from different numbering conventions within the same source. The imported records have zero completed project readings and zero independent philological reviews.

## Five Chāndogya passages were present under different labels

| Displayed address | Actual source evidence | Extraction decision |
|---|---|---|
| 3.15.5 | Leading `3.15.5`, bold Sanskrit, terminal `//5//` | Preserve wording and number. Map the leading numeric label to conventional `ChUp_3,15.5` in a separate field. |
| 4.7.1 | Heading `4.7.1-2`, first following bold line, terminal `//1 //` | Preserve the line. Record both heading and line-number evidence. |
| 4.7.2 | The same heading, second following bold line, terminal `//2//` | Preserve the line and its own terminal number. |
| 6.2.4 | Leading `6.2.4`, bold Sanskrit, terminal `//4//` | Recover the address from the leading source number. |
| 8.3.5 | Leading `8.3.5`, bold Sanskrit, terminal `//5//` | Recover the address from the leading source number. |

The previous internal-gap calculation found the first three missing regular labels. It missed 6.2.4 and 8.3.5 because they occur at the ends of their sections. This is why continuous numbering within the detected range is insufficient as a completeness test.

No words have been invented, imported from another edition, or silently corrected. The source's `yadavīcaṃ` at 3.15.5, for example, remains as acquired. Recovering an address does not correct or verify the Sanskrit transcription. The normalized `source_ref`, original `source_label`, recovery status and source evidence remain separate fields.

Chāndogya also has three source paragraphs containing two regular labels each: 3.7.2–3, 5.1.9–10 and 5.10.1–2. Each paragraph is partitioned into non-overlapping source ranges. Neither the second passage nor the original paragraph boundary is discarded.

## Additional source boundaries preserved

| Source location | Problem | Handling |
|---|---|---|
| Bṛhadāraṇyaka 5.13.4 | Three opening clauses appear in an unlabelled bold paragraph immediately before the paragraph with the end marker. | Join those opening clauses to the labelled paragraph using two explicit source fragments. A marker-only extractor would lose them. |
| Bṛhadāraṇyaka 3.8.9 | Damaged or repeated wording follows the apparent end label within the same paragraph. | Preserve that tail in `related_source_material`, with its exact byte and text ranges. Do not silently append it as established primary text or silently remove it. |
| Bṛhadāraṇyaka 3.9.28:7–8 | Two unlabelled bold lines repeat the wording already assigned to `:7` before the labelled `:8` fragment. | Retain the occurrence separately with `:8`. Keep the source's explicit part labels, and leave verse division open for collation. |
| Chāndogya 4.17.10 | A further bold transcription precedes the labelled paragraph. | Preserve the parallel transcription separately, rather than doubling the main passage or discarding the source occurrence. |
| Both witnesses | Some primary-text blocks are `l` elements, not `p/hi` elements. Some include editorial `START` headings. | Select the smallest marker-bearing `p` or `l`, irrespective of bold markup. Strip editorial headings only in the displayed layer. Preserve them in source fragments. |

Commentary labelled `ChUpBh_…` or `BrhUpBh_…` is not imported as primary scripture. The complete commentary remains in the unchanged XML and HTML source files. Related unlabelled material is expressly qualified. It does not become a new canonical passage simply because it is displayed next to one.

## Reproducible source accounting

Run:

```bash
python scripts/import_prose.py
python scripts/import_prose.py --check
```

The importer verifies the pinned SHA-256 of each source and its declared licence. It records each selected block's exact UTF-8 byte range, XML location, line numbers, flattened source text and character ranges. Displayed text is produced only by taking the recorded display ranges and normalizing whitespace. Sanskrit spelling, punctuation and Unicode are not emended.

For a multi-passage block, its source ranges partition the entire block. For exceptional trailing text, the passage plus its separately retained related material reconstruct the whole block. These checks reject a missing, overlapping, reordered or unassigned source range.

A separate verification read the written JSONL, reopened each recorded raw byte slice, parsed the XML fragment independently, and matched its text against `source_block_text`. It also checked the display derivation, exact regular-label multiset, full source hashes and unstarted reading status. All checks passed for 626 represented Chāndogya blocks and 445 represented Bṛhadāraṇyaka blocks. Counts of blocks and passage records differ because one passage can span blocks and one block can contain several passages.

### Chapter inventory

| Chapter | Chāndogya source records | Bṛhadāraṇyaka source records |
|---|---:|---:|
| 1 | 104 | 80 |
| 2 | 82 | 66 |
| 3 | 94 | 99 |
| 4 | 78 | 92 |
| 5 | 88 | 30 |
| 6 | 69 | 75 |
| 7 | 51 | Not applicable |
| 8 | 62 | Not applicable |

The machine-readable detail is in `data/prose-source-audit.json`. Continuous numeric addressing is now verified within the detected sections. Terminal completeness, transcription quality and independent cross-edition collation remain open.

## Sources and rights

- [GRETIL Chāndogya XML](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_chAndogyopaniSad-comm.xml). Pinned SHA-256 `f0ca5abef022a3ae52f193c4379fb3fc70f33b3c888ce95ab63ad8bdce7856f9`.
- [GRETIL Bṛhadāraṇyaka Kāṇva XML](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_bRhadAraNyakopaniSadkANva-recension-comm.xml). Pinned SHA-256 `ab3212651fc7206e0fbb1b28ee6dfd15cfc94524309cb0f0c4a7c90d99ea18b2`.
- Exact attribution, edition history and source terms remain in the acquired headers and `data/source-register.json`. Both extractions retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The source headers describe the primary text as checked against Limaye and Vadekar and TITUS, but the commentary as not proofread. That source statement does not constitute an independent project review.
