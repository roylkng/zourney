# Historical English Upaniṣad acquisitions

Acquisition checkpoint: 2026-12-14.

This acquisition adds published English wording for **15 previously uncovered Upaniṣad identities**. It supplies **127 exact OCR excerpts across 99 pages**, drawn from six historical source components. The complete acquired text dumps, OCR XML, scan inventories and acquisition metadata contain **1,664 source-page records** and are preserved unchanged.

These additions move the named-list English source-presence milestone from 43 to 58 of 108 works. They do not establish 58 complete translations. In these additions, Bṛhajjābāla has missing pages, Dakṣiṇāmūrti has deliberate untranslated mantras, and Gopālatāpanī contains Pūrva only. Those three cases are exposed through `coverage.partial_work_ids` and `coverage.work_coverage` in the source register.

## Editions and source extent

The primary evidence is each preserved publication itself, including its title or masthead, article heading, text, signature and ending. Internet Archive catalogue titles alone were not treated as sufficient identity evidence.

| Source component | Publication and attribution | Source pages inventoried | English excerpts | Pages containing selected English |
|---|---|---:|---:|---:|
| [Siddhanta Deepika XII](https://archive.org/details/SiddhantaDeepikaVolume12) | July 1911–June 1912. R. A. Sastry, also signed R. A. S. | 557 | 49 | 49 |
| [Siddhanta Deepika XIII](https://archive.org/details/SiddhantaDeepikaVolume13) | Selected July–September 1912 installments. R. A. Sastry, also signed R. A. S. | 599 | 20 | 20 |
| [The Vedanta Doctrine of Sri Sankaracharya](https://archive.org/details/in.ernet.dli.2015.92950) | Second edition, Madras, 1920. A. Mahadeva Sastri. Dakṣiṇāmūrti appendix | 314 | 9 | 9 |
| [The Theosophist, July 1891](https://archive.org/details/IAPSOP-theosophist_v12_n10_july_1891) | Volume XII, no. 10. Byline credits two members of Kumbakonam T. S. | 66 | 6 | 6 |
| [The Theosophist, January 1899](https://archive.org/details/IAPSOP-theosophist_v20_n04_january_1899) | Volume XX, no. 4. R. Ananthakrishna Sastri, also printed Sastry | 64 | 15 | 6 |
| [The Theosophist, February 1899](https://archive.org/details/IAPSOP-theosophist_v20_n05_february_1899) | Volume XX, no. 5. R. Ananthakrishna Sastri | 64 | 28 | 9 |
| **Total** | Six separately pinned components | **1,664** | **127** | **99** |

The Yogacūḍāmaṇi byline does not name the two translators. No personal names are inferred from the society affiliation. The Deepika attribution retains the name actually printed in that periodical's index and article signatures.

## Work boundaries

`OBJECT` numbers below are zero-based positions in the pinned OCR XML. Printed page labels are inferred from checked consecutive article ranges and are marked as such in every reader record. The source OCR can misread printed numerals.

| Work | Printed range | OCR OBJECT range | Extent or distinction |
|---|---|---|---|
| Kālāgnirudra | Deepika XII, 5–6 | 11–12 | Heading through terminal formula |
| Atharvaśikhā | XII, 55–57 | 61–63 | Heading through terminal formula |
| Atharvaśiras | XII, 100–105 | 106–111 | Ends before the unrelated item “Keep Yoursef Young.” The translator's edition differences remain qualified |
| Jābāla | XII, 151–154 | 157–160 | Sections I–VI. Opens with Bṛhaspati and Yājñavalkya |
| Jābāli | XII, 199–201 | 205–207 | Opens with Pippalāda and Jābāli. The preceding unrelated article on the first page is excluded |
| Bhasmajābāla | XII, 252–263 | 260–271 | Sections I–II. Ends before the unrelated acrostic |
| Rudrākṣajābāla | XII, 323–328 | 333–338 | Begins after the journal masthead and retains the relevant final footnote |
| Vāsudeva | XII, 356–359 | 366–369 | Heading through ending and relevant footnote |
| Rudrahṛdaya | XII, 463–466 | 473–476 | Heading through terminal formula |
| Bṛhajjābāla | XII, 515–519 and XIII, 32–43 | XII 525–529 and XIII 32–43 | First installment is missing printed pages 520–521. Continuation contains Brahmanas IV–VIII |
| Śarabha | XIII, 67–70 | 69–72 | Heading through terminal formula |
| Pañcabrahma | XIII, 101–104 | 103–106 | Begins after the journal masthead and reaches the terminal formula |
| Dakṣiṇāmūrti | 1920 appendix, 211–222 | 293–304 | English is present on 211–213 and 217–222. Sanskrit-only pages 214–216 are excluded from English counts. Five mantras are deliberately untranslated |
| Yogacūḍāmaṇi | July 1891, 613–618 | 40–45 | Begins after an unrelated article and ends before “A Sleeping Titan” |
| Gopālatāpanī | January 1899, 212–219 and February, 289–298 | January 19–26 and February 32–41 | Pūrva only. Numbered English renderings are separated from explicitly labelled commentaries |

The two Gopālatāpanī articles preserve the source's repeated printed number 14 as two occurrences. Continuations of printed units 27, 30 and 37 cross page boundaries and are retained as separate source fragments. These labels are not asserted as a canonical alignment to a Sanskrit recension.

## Known incompleteness

### Bṛhajjābāla

Volume XII OBJECT 529, printed page 519, ends in the middle of a sentence. The next source page begins the unrelated article *The Ten Idylls*. Volume XIII OBJECT 32 explicitly refers back to the first three Brahmanas in volume XII, June 1912, printed pages 515–521. Its continuation starts at Brahmana IV and ends at VIII on printed page 43. The captured first installment therefore lacks pages 520–521, and the continuation does not repair them.

The alternative [IAPSOP volume XII text](https://archive.org/details/IAPSOP-light_of_truth_or_siddhanta_deepika_and_agamic_review_v12_1911-1912) was checked for a repair. It has the same discontinuity. It was retained as research evidence outside the integrated source corpus, not added as another translation witness or used to fill the gap.

### Dakṣiṇāmūrti

The 1920 second-edition title and preface were checked. The appendix contains Sanskrit as well as English. Printed pages 214–216, OCR OBJECTs 296–298, have Sanskrit body text and running headers but no English rendering, so they are inventoried as `non_english_only_page` and excluded from English translation-content totals.

On printed page 217, the translator explicitly explains that five mantras, of 24, 9, 18, 12 and 32 syllables, are not provided in translation. The source gives a reason connected with instruction by a guru. This is recorded as the translator's omission and position. It is not a project restriction, and no replacement wording has been invented.

### Gopālatāpanī

Both installment headings say Part I. The February terminal formula explicitly closes the Pūrva Gopālatāpanī. No Uttara wording was acquired from these articles.

The articles alternate the numbered rendering with commentaries marked Na., Vi. and Ap., including full names when the commentaries are introduced. The selected reader spans retain the numbered rendering. The intervening commentary and editorial material remain separately captured in the audit's `related_material_spans`, each with its exact text, source offsets and hash.

January OBJECTs 20 and 26 and February OBJECT 35 contain only related commentary or editorial material within the selected article. Their text is preserved but contributes zero English Upaniṣad translation records. Across the two articles, 55 such related-material spans are kept separate. Other historical excerpts retain related explanations or footnotes where the source layer is not fully separated, and their `observed_source_layers` and notes make that limitation explicit.

## Preservation and reuse assessment

Each of the six source directories contains the exact acquired `metadata.json`, `*_djvu.txt`, `*_djvu.xml` and `*_scandata.xml`. These 24 files total **35,574,113 bytes**. Every file has a registered SHA-256 and byte count. All 18 non-metadata downloads also match the SHA-1 recorded in the captured Internet Archive metadata. The repository preserves complete selected source files, including pages outside the imported articles.

The publications date from 1891 to 1920. The source-specific reuse assessment is public domain in the United States after expiry of the historical publication term, supported by the preserved date evidence and the [US Copyright Office's Circular 15A](https://www.copyright.gov/circs/circ15a.pdf). The [Digital Library of India description for the 1920 book](https://archive.org/details/in.ernet.dli.2015.92950) also explicitly identifies it as public domain. This assessment does not assert worldwide clearance or a general licence for everything on Internet Archive. Mechanical OCR is not treated as a new exclusive textual licence.

The original OCR bytes are not corrected. Display text follows `djvu-word-line-projection-v1`: each `WORD` element is retained in order, adjacent words in a `LINE` are joined by one space, and source lines are joined by one newline. Excerpt offsets count Unicode codepoints in that declared projection. They are not byte offsets, silently corrected prose or verse numbers.

All source pages are inventoried. Selected, related and excluded character spans partition every projected page without gaps or overlaps. This checks preservation and exact reproducibility of the selected OCR. It does not certify every physical scan image, OCR word, printed source reading or recension alignment.

## Rebuild and verification

The isolated manifest is [historical-upanishad-english-witnesses.json](../data/historical-upanishad-english-witnesses.json). It keeps source identity, acquisition hashes, exact selectors, work boundaries, known gaps and excluded non-English pages separate from the older whole-page English importer.

```bash
python scripts/import_historical_upanishad_english.py
python scripts/validate_historical_upanishad_english.py
```

The independent validator reconstructs the original XML projection, confirms every `WORD` node belongs to the accounted line structure, checks each reader slice and its provenance, partitions every source page, verifies reuse and edition metadata, and tests that the three known partial-work declarations remain attached to their source evidence. It also checks that the Sanskrit-only pages and commentary-only pages are not counted as English translation body.

The final verified totals are six source components, 127 English excerpts on 99 pages, 1,664 source pages inventoried, three commentary-only pages excluded, and three Sanskrit-only pages excluded. Project readings, structured Sanskrit passage counts and independent human philological reviews all increase by **zero**.

## Candidate excluded from English coverage

F. Otto Schrader's [*Minor Upanishads*, volume I, 1912](https://archive.org/details/in.ernet.dli.2015.170085) was examined as a possible English source. Although the repository metadata labels it English, the volume is a Sanskrit critical edition with an English introduction. Its preface says translations were planned in a separate parallel series. It remains a separate Sanskrit candidate in acquisition staging and contributes no English translation coverage.
