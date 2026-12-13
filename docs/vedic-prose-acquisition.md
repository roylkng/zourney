# Vedic prose source accounting

13 December 2026. This extension structures the already acquired Kauṣītaki, Pañcaviṃśa and Gopatha Brāhmaṇa witnesses and adds an exact GRETIL Śāṅkhāyana Āraṇyaka witness.

| Witness | Labelled source occurrences | Distinct repeated labels | Extra repeated occurrences |
|---|---:|---:|---:|
| Kauṣītaki Brāhmaṇa | 6,914 | 66 | 81 |
| Pañcaviṃśa Brāhmaṇa | 3,564 | 17 | 18 |
| Gopatha Brāhmaṇa | 5,242 | 15 | 21 |
| Śāṅkhāyana Āraṇyaka | 146 | 0 | 0 |

These are edition-specific source divisions. Some are sentences, others are longer prose sections. They must not be added together and called a count of canonical verses.

## What the import preserves

Every occurrence of a repeated source label receives a separate stable occurrence ID. A dictionary keyed only by the label would silently overwrite different source wording. No repeated text is removed on the assumption that it is an error.

Each normalized record retains its exact source text, source block index, character span, label, occurrence number, source-file hash and licence. The display removes only the reference label and folds whitespace. Original source bytes remain unchanged.

Unnumbered headings and colophons remain in the audit and beside the adjacent labelled passage. Their placement in the reader supports navigation and does not decide whether a fragment belongs to the preceding passage. Gopatha's nested verse lines are accounted for within their outer prose blocks, preventing double counting.

## Textual qualifications

- The Kauṣītaki source explicitly says it is not proofread. Its dots and partially joined preverbs are transcription features, not a validated Padapāṭha. Parenthetical topic labels remain visibly qualified as editorial features.
- Pañcaviṃśa and Gopatha preserve repeated labels. Correcting their intended numbering requires collation with the named edition.
- Gopatha's bracketed readings, editorial references and source corrections remain in the cited witness. They are not silently treated as additional scripture words.
- Śāṅkhāyana chapters 3–6 explicitly cross-reference Kauṣītaki Upaniṣad 1–4. The relationship is an embedded parallel witness. It does not create a new independent Upaniṣad in the catalogue.

The Śāṅkhāyana transcription credits Martin Joachim Kümmel and identifies Bhim Dev's 1980 edition together with the chapters published in A. B. Keith's 1909 appendix. Its current GRETIL TEI header declares CC BY-NC-SA 4.0. [Source and header](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zaGkhAyana-AraNyaka.htm)

Exact metadata is in `data/vedic-prose-witnesses.json`. The generated occurrence inventory is in `data/vedic-prose-import-audit.json`.

## Verification

`scripts/validate_vedic_prose.py` reads the XML independently of the importer. It verifies all label occurrences, non-overlapping source spans, unnumbered attachments, source identity, hashes, display derivation and duplicate-label accounting. It also checks that no non-whitespace wording lies outside the audited blocks.

Importing these witnesses does not mark any passage read or independently reviewed.
