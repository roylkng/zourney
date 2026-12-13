# Historical English Veda source audit

Audit date: 2026-12-13.

This audit identifies the actual documents, records their translation and appendix boundaries, and distinguishes source defects from edition choices. It covers eight historical Vedic witnesses containing **4,075 DjVu XML OBJECTs**, plus one unrelated magazine rejected after checking its actual content. It does not certify a complete English translation of every Sanskrit passage.

The machine-readable evidence is [english-veda-source-audit.json](../data/english-veda-source-audit.json). It preserves source URLs, exact XML filenames, byte counts, SHA-256 and MD5 checksums, captured catalogue metadata, title-page OCR, page ranges, opening markers and material limitations. The captured Internet Archive file records agree with the acquired size and MD5 for all nine audited documents. That agreement establishes which bytes were examined. It does not establish correct catalogue identity or complete textual coverage.

The audit does not enroll a source in the reader. [english-witnesses.json](../data/english-witnesses.json) controls the selected OCR witnesses and their imported page groups. Selected-source and retained-incomplete paths in this audit are repository-relative destinations under `corpus/vendor/internet-archive`. Nonvendored rejected candidates have a null `xml_file` and retain their remote source, metadata and checksum evidence. The defective Rigveda Volume I is retained as a raw dump with zero reader records.

## Page indexes and classification

Every range uses the **zero-based ordinal of a DjVu XML `OBJECT`**, including objects that contain no `WORD` text. `start` and `end` are inclusive. `end_exclusive` is also supplied for importers that use half-open ranges. Each audited scripture witness is partitioned exactly once from object zero through its final object.

These indexes are distinct from printed page numbers, Internet Archive leaf labels, Sanskrit canonical addresses and verse counts. For example, Sāmaveda object 12 is the first translation page, printed page 1. Neither number is a verse identifier.

The inspection projected page text by reading `LINE` elements in document order, joining each contained `WORD` text with a separator space, and joining lines with newlines. It preserved text within the word nodes. Joining word nodes without spaces would merge headings and names and can produce false identification or boundary results.

The classifications are:

| Classification | Meaning |
|---|---|
| Translation | Pages containing translation together with the translator's notes, source references and any other material printed on those pages |
| Omission appendix | Source pages containing translations displaced from the main body, including Latin and mixed-language material |
| Ancillary | Front matter, scholarly introduction, standalone excursus, indices, publisher material, library matter or OCR-empty pages |

An OCR-empty page has no readable `WORD` output. Its scan image has not thereby been proved blank. Notes and Sanskrit quotations within translation pages remain part of the acquired page. This audit does not extract them as separate canonical passages.

The translation ranges describe the acquired body extent. They include **twelve OCR-empty objects** that must contribute no translation-content records. The JSON lists these under `empty_body_pages`, supplies adjacent-page evidence, and records the nonempty object count separately from each range's extent count.

| Witness | OCR-empty objects inside body range | Nonempty OCR objects in body range |
|---|---|---:|
| Sāmaveda | 91, 129, 222, 251, 279 | 333 of 338 |
| Atharvaveda II | 100, 140, 192, 208, 222 | 446 of 451 |
| Rigveda II | 108, 264 | 607 of 609 |

Adjacent headings place eleven of these objects before new books, parts or the Vālakhilya section. That supports a blank-separator hypothesis, without proving the images blank. Sāmaveda object 222 has a different ordering anomaly described below. All twelve remain in the preserved raw source and audit.

## Verified editions and body boundaries

The years below are the publication years printed in the audited physical editions. A preface date or later digitization date is not substituted for that year. The Sāmaveda and Rigveda witnesses explicitly identify themselves as second editions. Both Keith parts identify the first edition of 1914.

| Audited source | Printed year | OBJECT count | Translation objects, inclusive | Omission appendix objects, inclusive |
|---|---:|---:|---:|---:|
| [Griffith, Sāmaveda](https://archive.org/details/hymnsofsmaveda00grifiala), second edition | 1907 | 394 | 12–349 | None identified |
| [Griffith, White Yajurveda](https://archive.org/details/textswhiteyajur01grifgoog) | 1899 | 377 | 27–334 | None supplied for the omitted verses |
| [Keith, Taittirīya Saṃhitā, Part I](https://archive.org/details/in.ernet.dli.2015.90137), kāṇḍas I–III | 1914 | 471 | 179–466 | None identified |
| [Keith, Taittirīya Saṃhitā, Part II](https://archive.org/details/in.gov.ignca.23764), kāṇḍas IV–VII | 1914 | 384 | 7–355 | None identified |
| [Griffith, Atharvaveda I](https://archive.org/details/dli.csl.4712), replacement source | 1895 | 537 | 20–487 | 489–491 |
| [Griffith, Atharvaveda II](https://archive.org/details/in.ernet.dli.2015.501810) | 1896 | 514 | 9–459 | 463–465 |
| [Griffith, Rigveda I](https://archive.org/details/in.gov.ignca.16311), rejected as primary scan | 1896 | 720 | 19–658, defective | 659–660 |
| [Griffith, Rigveda II](https://archive.org/details/in.ernet.dli.2015.537226) | 1897 | 678 | 7–615 | 617–619 |

The JSON provides the full ancillary partition for each source. Two mixed-page boundaries require care. White Yajurveda object 334 contains the end of Book XL and the beginning of an excursus. Objects 335–336 contain the standalone continuation of that excursus. Rigveda II object 615 contains the final hymn, 10.191, through its fourth stanza. Object 616 has no OCR text and is outside the translation group.

## Edition omissions and language

### White Yajurveda

Griffith's 1899 edition explicitly omits **VS 23.20–31**. At object 239, printed page 213, the main text moves from verse 19 to verse 32. The note explains that verses 20–29 will not be reproduced and that verses 30–31 would be unintelligible without them. No replacement Latin appendix occurs in the examined back matter. This is an edition omission, not a hole to repair by silently inserting another translation.

The preface refers to Weber's edition containing both Mādhyandina and Kāṇva recensions. That statement does not establish two complete translations. Object 334 explicitly distinguishes the seventeen-verse Book XL sequence used in the body from the Kāṇva eighteen-verse sequence, and gives a Kāṇva-only verse in a note. The witness cannot be promoted as a complete Kāṇva translation on the strength of the preface alone.

### Atharvaveda

The replacement Volume I, `dli.csl.4712`, has the correct 1895 title and covers Books I–IX. Its appendix at objects 489–491 supplies Latin for the following omitted material:

- AVŚ 1.11.3–6.
- AVŚ 4.4, displayed stanzas 3–8. The OCR appendix header reads 3–9, so the discrepancy remains recorded rather than silently creating a ninth stanza.
- AVŚ 6.72 and 6.101.
- AVŚ 6.138.4–5.
- AVŚ 7.35 and 7.90.

Volume II begins with **Book X**, as shown by both its contents and object 9. It covers Books X–XX. The Kuntāpa section begins at object 441. Its appendix at objects 463–465 gives Latin for **AVŚ 20.126.16–17 and 20.136.1–16**. The main body retains its referral for 20.136.

These Latin pages are important source material. They do not establish an English rendering of the passages.

### Rigveda

Volume I's mixed-language appendix at objects 659–660 contains RV 1.126.6–7 in Latin and RV 1.179 in a combination of English and Latin. Stanzas 1.179.3–4 are Latin. The scan itself is rejected as the primary witness for the additional defects listed below.

Volume II's appendix at objects 617–619 supplies displaced passages from RV 10.61.5–9, 10.106.5–8, 10.162, 10.163 and 10.184. RV 10.61.5–8 remain Latin. The appendix attributes the English renderings of 10.61.9 and 10.106.5–8 to Wilson. Those attributions and the mixed languages must survive import.

## Sāmaveda recension evidence

The preface at object 7 describes the editions of Stevenson, Benfey and Satyavrata Sāmaśramī as belonging to the **Rānāyanīya recension**, then states that Griffith follows Benfey's text. This is positive source-specific evidence for labelling the English witness. It should not silently become a Kauthuma-specific translation because a pre-existing Sanskrit entry uses that label.

This acquisition supplies an English edition, not an original Sanskrit Rānāyanīya corpus or a demonstrated correspondence between its sections and another Sanskrit witness. Its body covers Part I, Books I–VI, and Part II, Books I–IX. The contents promise corrigenda on page xxxviii, but the corresponding trailing object has no OCR text. Those promised corrections are not established by the acquired OCR.

Sāmaveda object 221 contains the Part II Book V opening. The contents assigns that opening to page 211, but no `WORD` token on object 221 contains the numeral 211. Object 220 explicitly prints 209, object 222 has no OCR text, and object 223 explicitly prints 212. A fixed offset would incorrectly display 210 for object 221 and call empty object 222 page 211. The audit therefore sets the printed page for object 221 to null and retains 211 only as indirect contents evidence. An out-of-order blank page 210 is a possible explanation, not a verified reconstruction.

## Rejected and defective candidates

### Incorrect Atharvaveda catalogue record

The metadata for [dli.bengal.10689.23045](https://archive.org/details/dli.bengal.10689.23045) names Griffith's Atharvaveda Volume I, dated 1895. The actual 508-object XML is **The New Monthly Magazine, edited by W. Harrison Ainsworth, Vol. 92**. Object 0 contains that title. Object 5 contains magazine contents. Object 7 begins *All the World and His Wife*.

This candidate is rejected as the wrong document. Its XML SHA-256 is `19c24ca11d3cb7af787c752b5cdfec4ef288afed5f8f405b0f1401c9c8c499fe`. The JSON preserves both the misleading metadata and the contradictory title and content evidence. The replacement audited here is `dli.csl.4712`.

### Rigveda Volume I remains an audited alternate

The scan `in.gov.ignca.16311` has ten absent printed body pages and two duplicated scans:

| Defect | Printed pages | Adjacent or duplicated OBJECTs |
|---|---|---|
| Missing translation pages | 4–5 | Between 21 and 22 |
| Missing translation pages | 32–33 | Between 49 and 50 |
| Missing translation pages | 124–125 | Between 139 and 140 |
| Missing translation pages | 430–431 | Between 443 and 444 |
| Missing translation pages | 614–615 | Between 625 and 626 |
| Duplicate scan | 10 | 26 and 27 |
| Duplicate scan, second copy out of sequence | 11 | 28 and 31 |

The 640 translation OBJECTs therefore represent only 638 distinct printed pages from an intended 648-page body. The edition title's phrase “complete in two volumes” cannot establish completeness of this defective scan. Its available raw files are preserved under `corpus/vendor/internet-archive/in.gov.ignca.16311`, with source ID `ia-griffith-rigveda-1896-v1-defective`. Its coverage state is `captured_incomplete_not_promoted`, `counts_as_acquired_primary` is false, and it contributes zero reader records. The preserved dump includes the original duplicate scans and available appendix text. The audit does not restore absent text or count the defective witness as complete while a replacement is sought.

Rigveda Volume II has a separate, ancillary defect. Printed names-index pages **667–670** are absent between objects 672 and 673. The index stops mid-entry and jumps to the corrigenda. This audit did not identify a corresponding loss from that volume's translation body.

## Bounded OCR uncertainties

Keith Part II is heavily corrupted by OCR. Around TS vii.4.19, object 333 ends the main-text portion at subpart `c`. Object 334 begins at `l` and then proceeds to `q`, although its notes discuss intervening subparts. The actual scan images were not compared in this pass. The audit records an unresolved source or OCR omission instead of deciding whether the printed edition omitted the text or the OCR lost it.

Atharvaveda Volume I has 468 translation objects across the intended printed 1–470 sequence. Its Book V and Book VI intervals are each one object shorter than the printed pagination interval. Omitted blank versos, potentially pages 244 and 326 between books, may explain the difference. No missing translation page is established solely by that arithmetic. Object 343 also has damaged or truncated OCR at the end of Book VI. The acquired wording remains uncorrected.

Title and boundary inspection is not a complete image-to-OCR comparison, a verse-by-verse completeness check, a judgement of translation quality or an expert recension review. Checksums verify acquired files. Page groups preserve navigable source boundaries. Neither adds project readings, expert reviews, canonical Sanskrit passages or validated Sanskrit-English alignments.
