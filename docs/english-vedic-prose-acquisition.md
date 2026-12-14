# Historical English Vedic prose acquisition

Acquisition date: 14 December 2026.

Seven original historical volumes add **2,792 OCR source pages** to the English reader. Full OCR XML and plain text, scan metadata, page-number metadata and selected page images are preserved with hashes. These counts describe source pages with associated notes, not Sanskrit verses, proofread translations or completed study.

| Historical witness | Captured body | English OCR pages | Material extent qualification |
|---|---|---:|---|
| Eggeling, Śatapatha part I, 1882 | Books I–II through II.6.4.9, printed 2–451 | 450 | Printed page 1 is editorial introduction and remains ancillary |
| Eggeling, Śatapatha part II, 1885 | Books III–IV through IV.6.9.25, printed 1–455 | 455 | One volume in the five-part series |
| Eggeling, Śatapatha part III, 1894 | Books V–VII through VII.5.2.62, printed 1–417 | 417 | Two scanner leaves marked Delete are excluded upstream, with printed 365–366 still consecutive |
| Eggeling, Śatapatha part IV, 1897 | Books VIII–X through X.6.5.8, printed 1–149 and 156–404 | 398 | The inserted Vājasaneyi XVI translation on 150–155 is retained as related material. Deleted scanner leaves do not break printed 59–60 |
| Eggeling, Śatapatha part V, 1900 | Books XI–XIV.3 through XIV.3.2.31, printed 1–510 | 510 | XIV.4–9 is excluded by the translator |
| Keith, Rigveda Brahmanas, 1920 | Aitareya through VIII.28, printed 107–343. Kauṣītaki through XXX.11, printed 347–530 | 421 | 237 Aitareya pages and 184 Kauṣītaki pages. Section titles and blanks are excluded |
| Keith, Aitareya Āraṇyaka, 1909 | Books I–V through V.3.3, printed 161–304 | 141 | Printed 258–260 contains only discussion. Book IV translation begins on 261 and is retained |

## What the boundaries establish

Eggeling's five volumes contain 2,230 counted body pages. They do not translate the final six chapters of the Mādhyandina Śatapatha. The introduction to part V explicitly assigns those Bṛhadāraṇyaka chapters to the separately published Upaniṣad translation. Journey already has a Bṛhadāraṇyaka witness, but has not verified and merged it into a continuous, edition-consistent Śatapatha translation. The missing extent remains visible in coverage.

Part IV also inserts a complete translation of the Śatarudriya formulas from Vājasaneyi Saṃhitā XVI before Śatapatha IX.1.1.1. Those six pages remain preserved as related source material and do not inflate the Śatapatha translation count. This boundary was identified in a separate, bounded source review recorded in `docs/english-prose-independent-review.md`.

Keith's Aitareya Āraṇyaka needs a different distinction. The fourth book is present in English. Three introductory discussion pages precede its translated verses and are excluded from the count. The mixed page 261 remains because it contains the English verses after the discussion. The source also contains Sanskrit text and a Śāṅkhāyana appendix. Those parts remain in the raw volume and are not credited as new Sanskrit acquisition by this English source.

The Rigveda Brahmanas scan has a stray OCR letter on the otherwise blank printed page 344. Its captured image confirms the absence of translation. The record is excluded, while the raw OCR remains unchanged.

## Page identity and evidence

OCR object number, physical scan leaf and printed page are separate fields. In two Eggeling volumes, deleted scanner leaves make object number plus one an incorrect image locator. The reader derives scan URLs from the actual `usemap` leaf. Supplied numeric page labels are checked against the expected printed sequence. Where a label is absent, the reader keeps the scan-leaf locator and does not invent a printed page.

`data/english-prose-extent-audit.json` records every body and ancillary range. The English importer partitions every source object. `scripts/validate_english_translations.py` independently rebuilds each word-line projection. `scripts/validate_english_prose.py` separately verifies the extent audit and page metadata. This establishes reproducible capture, not full proofreading or canonical Sanskrit-English alignment.

## Sources

- [Eggeling part I](https://archive.org/details/satapathabrhma01eggeuoft)
- [Eggeling part II](https://archive.org/details/satapathabrhma02eggeuoft)
- [Eggeling part III](https://archive.org/details/satapathabrhma03eggeuoft)
- [Eggeling part IV](https://archive.org/details/satapathabrhma04eggeuoft)
- [Eggeling part V](https://archive.org/details/satapathabrhma05eggeuoft)
- [Keith, Rigveda Brahmanas](https://archive.org/details/rigvedabrahanasa00keit)
- [Keith, Aitareya Āraṇyaka](https://archive.org/details/in.gov.ignca.23677)

The source register retains original-edition attribution, publication years, acquisition URLs, file checksums and jurisdiction-scoped rights evidence. The page images establish key titles and boundaries. OCR quality varies substantially, especially in the 1909 Aitareya scan, and every record links back to its scan.
