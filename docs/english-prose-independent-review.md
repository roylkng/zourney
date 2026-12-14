# Independent review of the historical English prose boundaries

Reviewed 14 December 2026 by the English-source acquisition agent, separately from the prose import implementation. The review used the downloaded DjVu XML, page projections, scandata, page metadata and selected scan images. It found two material attribution or page-classification issues, both communicated to the integration owner before final validation.

This is a bounded acquisition-boundary review. It is not complete proofreading, Sanskrit collation, translation verification or independent expert philological review. It adds no project reading or review count.

## Corrected body ranges

All ranges below use zero-based DjVu `OBJECT` indices and an exclusive upper bound. They are OCR source pages containing the relevant translation, with the publisher's notes retained. They are not canonical passage counts.

| Source | Body ranges | Printed pages | Count |
|---|---|---|---:|
| Eggeling, Śatapatha I, 1882 | `[53,503)` | 2–451 | 450 |
| Eggeling, Śatapatha II, 1885 | `[36,491)` | 1–455 | 455 |
| Eggeling, Śatapatha III, 1894 | `[32,449)` | 1–417 | 417 |
| Eggeling, Śatapatha IV, 1897 | `[32,181)` and `[187,436)` | 1–149 and 156–404 | 398 |
| Eggeling, Śatapatha V, 1900 | `[56,566)` | 1–510 | 510 |
| Keith, Aitareya Brāhmaṇa, 1920 | `[122,359)` | 107–343 | 237 |
| Keith, Kauṣītaki Brāhmaṇa, 1920 | `[362,546)` | 347–530 | 184 |
| Keith, Aitareya Āraṇyaka, 1909 | `[171,268)` and `[271,315)` | 161–257 and 261–304 | 141 |
| **Total across seven editions or components** | | | **2,792** |

### Śatapatha I opening

The initially proposed OBJECT 52, printed p. 1, contains the section heading and Eggeling's explanatory introduction to the vow. It contains no translated Śatapatha paragraph. The translation of I.1.1.1 begins near the bottom of OBJECT 53, printed p. 2, with the sacrificer entering on the vow and touching water. OBJECT 52 therefore belongs in related introductory material. The preceding and following text remain preserved in the exact source.

### Śatapatha IV inserted text

OBJECT 181–186, printed pp. 150–155, contains an introduction and a complete inserted translation of the Śatarudriya formulas, Vājasaneyi Saṃhitā XVI. It is not six pages of Śatapatha translation.

On printed p. 150, Eggeling expressly distinguishes the formulas from the Brāhmaṇa, explains that only a few are cited there, and announces that he supplies the whole Śatarudriya translation as context. Śatapatha IX.1.1.1 begins on printed p. 156, OBJECT 187. Both p. 150 and p. 156 were checked against source images, in addition to reading the intervening OCR.

The correct action is to retain `[181,187)` as an inserted Saṃhitā translation and related context while excluding it from the Śatapatha body count. This is an attribution correction, not a claim that the English text is missing from the preserved source. No additional Saṃhitā acquisition or verse alignment is inferred from this insertion.

Source image locators are [part IV, leaf 184, printed p. 150](https://archive.org/details/satapathabrhma04eggeuoft/page/n184/mode/1up) and [leaf 190, printed p. 156](https://archive.org/details/satapathabrhma04eggeuoft/page/n190/mode/1up). The raw review image SHA-256 values were `57b37493eeab3ff6dfabb11730add9f119a10d6149915363ec438a3c36caee28` and `bf866dd30cad36f89ed2628b4ffca8ebfbdb1dfeaba8569782314e9de17c7ab0` respectively.

## Confirmed boundaries and qualifications

The inspected terminal OCR paragraphs support the intended stopping points: Śatapatha II.6.4.9, IV.6.9.25, VII.5.2.62, X.6.5.8 and XIV.3.2.31. The following material is corrections, indexes, blanks or other ancillary content. Corrections remain in the source files and should not be represented as silently applied to the historical body text.

The preface to Śatapatha V explicitly excludes the remaining six chapters of book XIV, the Bṛhadāraṇyaka, and refers readers to Max Müller's separate translation. These five Eggeling parts therefore do not establish a complete English witness for XIV.1–9. A separately captured Upanishad edition must retain its own identity rather than being merged into Eggeling's series without qualification.

Keith's Aitareya Brāhmaṇa ends at VIII.28, printed p. 343. The next pages are a blank and the Kauṣītaki section title and blank. Kauṣītaki starts at printed p. 347 and ends at XXX.11, printed p. 530, before the general index. The saved image of p. 530 agrees with the OCR ending.

Keith's Aitareya Āraṇyaka **does translate Book IV**. The excluded printed pp. 258–260 are preliminary scholarly discussion. Printed p. 261, OBJECT 271, finishes that discussion and then starts the English Mahānāmnī verses. The saved image clearly shows verses 1 and 2 and the beginning of verse 3. Excluding all of Book IV would be an erroneous omission. The saved image of printed p. 304 also confirms the closing translation at V.3.3, before the Sanskrit Śāṅkhāyana appendix on p. 305.

## Scan-leaf discontinuities

Two discontinuities in the XML `usemap` leaf sequence were investigated against the supplied scandata.

| Source | OCR transition | Printed transition | Scanner explanation |
|---|---|---|---|
| Śatapatha III | OBJECT 396, leaf 397 → OBJECT 397, leaf 400 | 365 → 366 | Leaves 398 and 399 are marked `pageType: Delete` and `addToAccessFormats: false`. |
| Śatapatha IV | OBJECT 90, leaf 91 → OBJECT 91, leaf 94 | 59 → 60 | Leaves 92 and 93 carry the same exclusion flags. |

The printed text remains continuous across these transitions. These are recorded scanner exclusions, not demonstrated missing translation pages. Source links must use the actual `usemap` leaf number. A global assumption that scan leaf equals OBJECT index plus one would produce incorrect locators after these points.

## Mechanical checks and limits

The review independently reconstructed the selected XML WORD/LINE projections and compared them with the supplied page caches. No selected page was empty or unusually short under a 150-character screening threshold. No exact duplicate projected page was found within any of the selected editions. Those checks also hold after the additional six-page Śatarudriya exclusion.

A bounded check of unusually small OCR word-box heights was used to locate possible pages dominated by commentary. This led to the Śatarudriya insertion. Other flagged pages examined contained genuine Brāhmaṇa body lines alongside extensive notes and remain valid mixed body-and-notes pages. This heuristic is not proof that every remaining page has been classified exhaustively at word level.

The review inspected the proposed starts and ends, surrounding pages, the known omissions, the two scanner discontinuities and the saved images identified above. OCR quality, especially in the Aitareya Āraṇyaka scan, remains poor. No text was repaired, no publisher notes were silently promoted to Sanskrit wording, and no complete-work or full-proofreading certification is made.

The integration owner's machine-readable record is `data/english-prose-extent-audit.json`. That audit and its validator should retain the corrected ranges, explicit source limits and distinction between acquisition and study.
