# Historical Sanskrit Saṃhitā scans acquired on 2026-12-14

## Result and limits

Two previously missing named Saṃhitā witnesses now have preserved Sanskrit scan bodies. Neither the raw scan inventory nor machine OCR establishes a complete, accurate transcription. The Kāṇva scan has a demonstrated textual gap. The Rāṇāyanīya scan has duplicated pages and still requires full collation. A third acquired book, Caland’s Jaiminīya edition, is deliberately abbreviated and remains reference material.

| Target | Exact acquired edition | Source scope | Reader result | Remaining limit |
| --- | --- | --- | --- | --- |
| Sāmaveda Rāṇāyanīya | Theodor Benfey, Leipzig, F. A. Brockhaus, 1848 | Whole 665-page scan and OCR. Sanskrit body OBJECTs 71–234 | 164 uncorrected page views | Printed pages 54–55 appear twice. Full passage collation and reliable transcription remain pending |
| Vājasaneyī Kāṇva | Subrahmaṇya Śāstrī and collaborators, Śeṣācala press, Agadi, 1915 | Whole selected 391-page PDF derivative and OCR. Sanskrit body OBJECTs 12–384 | 369 nonempty page views, 4 visually checked blank pages | Scan jumps from the opening of chapter 39 to chapter 40 verse 14. Complete text remains missing |
| Sāmaveda Jaiminīya | Willem Caland, Breslau, M. & H. Marcus, 1907 | Whole 140-page scan and OCR | Reference files only, no source views | Author abbreviates most verses. This does not close full Saṃhitā acquisition |
| Kapiṣṭhala-Kaṭha | No reproducible primary text imported in this acquisition | Named 1932 edition, 1930 thesis and TITUS digital edition investigated | No new corpus records | A supported reuse route and exact edition scope remain unresolved |

All indices in this document are zero-based DjVu OBJECT and PDF page indices. They are not canonical verse numbers. Archive page links use the scan leaf from XML `usemap`, which can differ from a PDF/OBJECT index. The cited Caland leaves are one greater than their PDF/OBJECT indices. No normalized Sanskrit passages, English translation records, reading records or checkpoint advancement are added by these acquisitions.

## Benfey 1848 and Rāṇāyanīya identification

The acquired [1848 title page](https://archive.org/details/diehymnendessma00benfgoog/page/n7/mode/1up) identifies Benfey, the title, publisher and date. The [first Sanskrit page](https://archive.org/details/diehymnendessma00benfgoog/page/n71/mode/1up) begins the Purvārcika. The [last selected Sanskrit page](https://archive.org/details/diehymnendessma00benfgoog/page/n234/mode/1up) ends the ninth prapāṭhaka and explicitly closes the Uttarārcika.

Recensional identification also uses [Griffith’s preface, printed page iv](https://archive.org/details/hymnsofsmaveda00grifiala/page/n7/mode/1up). Griffith associates Benfey’s edition with the Rāṇāyanīya text previously translated by Stevenson and says he follows Benfey. The exact Griffith OCR is already retained in the repository. This bibliographic identification supports a Rāṇāyanīya witness label. It is not a substitute for independent recension-level collation.

Visual comparison confirms two repeated scan pages. OBJECTs 124 and 126 both contain printed page 54. OBJECTs 125 and 127 both contain printed page 55. All four scan objects remain intact and the corresponding reader views carry duplication warnings. The 164 objects therefore must not be represented as 164 disjoint primary text units.

The selected Sanskrit body is the Purvārcika and Uttarārcika verse text. It does not establish possession of all Rāṇāyanīya songbooks or the complete oral performance tradition. The whole volume includes German introduction, translation, notes and glossary. Those parts remain available in the raw PDF and OCR but are outside the selected Sanskrit reader range. They are not counted as English translation.

## Kāṇva 1915 and its demonstrated missing text

The [terminal text](https://archive.org/details/fvmg_shukla-yajurveda-kanva-samhita-edited-by-subrahmanya-shastri-sanskrit-veda-/page/n384/mode/1up) explicitly identifies the Kāṇva Saṃhitā and chapter 40. The next [publisher colophon](https://archive.org/details/fvmg_shukla-yajurveda-kanva-samhita-edited-by-subrahmanya-shastri-sanskrit-veda-/page/n385/mode/1up) supplies the editorial contributors, Agadi press and printed year 1915. The OCR misrecognizes the publication date, so the date uses the inspected image.

The source starts its primary body at OBJECT 12 with the opening of the Saṃhitā. At the other end, OBJECT 382 closes chapter 38. OBJECT 383 contains the opening of chapter 39 through its first three numbered sections. The immediately following OBJECT 384 starts in the tail of chapter 40 verse 14, continues verses 15–18, and then prints chapter and work colophons. Thus the preserved scan sequence lacks the intervening wording. A terminal colophon does not make this scan complete. The precise number of lost leaves has not been established, and no substitution from Mādhyandina or another Kāṇva source has been inserted.

OBJECTs 98, 220, 222 and 223 have no OCR WORD elements. Their images were inspected and are blank apart from background and faint show-through. They are retained in the exact PDF and object audit, while the reader contains only the 369 nonempty body projections.

The saved PDF is the exact Archive `_text.pdf` derivative, with its original upstream filename, checksums and URL recorded. The larger original PDF was not downloaded. No claim is made that the derivative’s bytes equal the original PDF.

## Why Caland 1907 does not close Jaiminīya

The [title page](https://archive.org/details/diejaiminyasahit00calauoft/page/n7/mode/1up) identifies Caland’s 1907 book. On [printed page 36](https://archive.org/details/diejaiminyasahit00calauoft/page/n44/mode/1up), Caland describes his abbreviation method: most verses appear as initial and final words with Kauthuma correspondence numbers, while selected new or divergent verses are printed in full. The [opening text page](https://archive.org/details/diejaiminyasahit00calauoft/page/n45/mode/1up) demonstrates this layout.

The complete acquired files are useful for identification, differences and future alignment. They do not contain a full continuous transcription of the Saṃhitā. The source register therefore uses `counts_as_acquired_primary: false`, a reference-only edition status and no `source_to_work` mapping. The importer produces no reader view or normalized passage from it. Many German and Roman-script OCR lines have also been misrecognized as Devanagari, so the page images remain essential.

## Preservation, rights and reconstruction

Each edition retains five exact files: scan PDF, DjVu OCR XML, scan-layout XML, Archive page-number predictions and the metadata response. The manifest records 15 file hashes and upstream filenames. The acquisition is pinned by file SHA-256 rather than an invented Archive revision number. Upstream MD5 and SHA-1 digests are checked where supplied. The combined selected-source payload is 91,404,725 bytes.

The rights assessment is explicitly limited to the historical published editions in the United States. Dates 1848, 1907 and 1915 were checked in the actual scans. The [U.S. Copyright Office’s duration guidance](https://www.copyright.gov/circs/circ15a.pdf) supplies the term framework, including the treatment of restored foreign works. The Kāṇva item’s captured metadata additionally specifies [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). No license claim is extended to modern editions or unrelated source collections.

The importer makes a documented OCR projection. It preserves every decoded WORD string, joins words within each source LINE by one space and source lines by a newline, and makes no Sanskrit spelling, accent or transliteration correction. `source_span` refers to that decoded page projection, not a byte offset into XML. Exact XML bytes and all image pages remain preserved separately.

The audit accounts for all 1,196 OCR OBJECTs and every WORD element, separating selected primary-body objects from ancillary and reference-only material. The independent validator reparses the XML, checks the full object partition, hashes, source order, exclusions, page projections, warnings and non-reading flags. It does not certify transcription accuracy or historical completeness.

## Other investigated leads and next acquisition work

The [DharmicData project](https://github.com/bhavykhatri/DharmicData) offers a Kāṇva dataset identified as chapters 2–40 and sourced from IGNCA. Its database license does not establish permission for all underlying content. The [Vedic Heritage copyright policy](https://vedicheritage.gov.in/copyright-policy/) currently requires written permission for reproduction. The dataset was inspected in temporary staging and was not added to the repository. Chapter 1 would remain missing even if a reuse route were resolved.

Kapiṣṭhala-Kaṭha leads include the [Raghu Vira 1932 scan](https://archive.org/details/in.gov.ignca.27174), an [alternative scan](https://archive.org/details/in.ernet.dli.2015.552477), the [SOAS 1930 thesis record](https://soas-repository.worktribe.com/output/383107/kapisthala-katha-samhita) and [TITUS’s edition](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/kaps/kaps001.htm). The 1932 publication cannot inherit the automatic historical-edition conclusion used for these pre-1931 publications. The thesis date alone does not establish rights for a previously unpublished work. No suitable explicit grant was verified for the digital transcription. These remain leads, not acquired reusable corpus text.

The [modern Jaiminīya edition scan](https://archive.org/details/jaiminiya-samaveda-samhita) is another lead, but a verified reuse basis was not established. The next useful work is to secure a full Jaiminīya text and reusable Kapiṣṭhala text, repair the Kāṇva source gap with a separately attributed witness, and establish reliable Sanskrit transcription from the preserved images. A concordance or variant-reading apparatus must not be substituted for a full recension.
