# Collection verification

The [corrective workflow](reading-quality.md) separates packet inventory from first-pass work. The current [coverage](coverage.md) is regenerated from the archive. The JSON snapshots below are historical. Run the build and validation commands for live results.

## Historical validation records for 14 December 2026

Run `python3 scripts/build.py` and `python3 scripts/validate.py` against the current archive. The historical machine-readable gate result is in [validation-results.json](validation-results.json). Source-specific historical checks below retain the scope of their original run.

## Latest Vedic prose and English acquisition gate

The normal build and complete integrity validator passed after the additional Sanskrit prose, Jaiminīya Upaniṣad Brāhmaṇa and historical English acquisitions. The machine-readable result from that run is [validation-results.json](validation-results.json).

| Check | Current verified result |
|---|---|
| Exact acquired files | 424 vendor files, all registered SHA-256 hashes matched |
| Catalogue and source presence | 159 catalogue identities, 135 with primary wording, 207 registered sources |
| Structured source records | 53,205 heterogeneous records across 38 work identities |
| Separate source views | 846, including 142 new Sanskrit prose views |
| New Wikisource prose | Six work identities, 43 raw files, 152 attributed pages, all 2,465,680 raw page characters accounted for |
| Primary and annotation separation | 2,313,100 selected source characters. Explicit references, commentary, images and variants retained in separate exact spans. One mixed Bhṛguvallī view remains mixed |
| Jaiminīya Upaniṣad Brāhmaṇa | 42 source anuvāka groups, all 3,161 token lines and 21,954 raw tokens reconstructed. All 147 unresolved U+007F characters preserved |
| Oertel bilingual article | 182 historical printed pages plus rights cover. Body pages 81–225 yield 145 English OCR views |
| English reader | 7,910 records across 71 identities: 6,730 OCR pages, 1,027 hymn bodies and 153 historical excerpts |
| English OCR inventories | 8,446 source objects partitioned. Twelve earlier empty body objects remain outside content counts |
| New historical prose | Seven volumes, 2,792 English body pages. All 2,780 supplied numeric body-page labels checked against source-leaf identity and expected sequences |
| Additional English Upaniṣads | Three sources, 26 exact excerpts on 22 pages. All 372 source pages inventoried. Eighteen related-only pages excluded |
| Named English Upaniṣads | 61 of 108 have some English wording. Forty-seven have none. Four captured identities retain explicit known gaps |
| Vedic prose coverage table | All 23 current catalogue targets included, with 13 Sanskrit presences and five English presences. Fragment and embedded-work qualifications retained |
| Study and knowledge | All earlier reading, word-study and evidence-model counts unchanged. Independent human philological reviews remain zero |
| Reader and live HTTP | Canonical record round-trips, edition navigation, search, attribution, read-only HTTP behavior and error paths pass |
| First-load response bodies | 107,972 bytes for interface, metadata and catalogue, 232,607 bytes including the default reading |

A separate English source review found two material boundary corrections before publication. Śatapatha part I's printed page 1 is introduction only. Part IV's pages 150–155 insert Vājasaneyi Saṃhitā XVI rather than Śatapatha body text. Both remain in the exact source files outside the relevant body counts. Captured scan images support the latter boundary. Eggeling's omission of XIV.4–9 remains explicit. Aitareya Āraṇyaka Book IV is retained because its translation begins after the introductory discussion on page 261.

The Sanskrit prose validator independently reconstructs all source envelopes and character partitions. A separate HTML parser checks preservation of letters, combining marks and numbers in display conversion. Source defects, the composite Taittirīya Āraṇyaka navigation, Jaiminīya's redirect and numbering defects, and the two-section Kāṇva extent are asserted rather than repaired silently.

Changed import and validation modules compiled successfully, and the whitespace check passed. The full reader gate verifies the current combined archive. No additional rendered pixel-layout verification, complete image-to-OCR collation or human philological approval is claimed.

## Earlier Śatapatha and historical-witness gate

The normal build and complete integrity validator passed after the Śatapatha, historical Sanskrit, Wilson and fifteen additional English Upaniṣad acquisitions. The result is preserved in [validation-results.json](validation-results.json).

| Check | Current verified result |
|---|---|
| Exact acquired files | 300 vendor files, all registered SHA-256 hashes matched |
| Catalogue and primary source presence | 159 catalogue identities, 128 with acquired primary wording |
| Structured source records | 53,163 heterogeneous records across 37 work identities |
| Separate source views | 704, including 533 historical Sanskrit pages and 29 Śatapatha book twelve brāhmaṇa pages |
| Śatapatha TextGrid books | 13 pinned components, 7,194 source-labelled units, all 1,622,693 parsed body characters reconstructed. Book twelve is absent from this series |
| Śatapatha Wikisource book twelve | 29 primary pages, 30 poem blocks, all 102,131 source characters accounted for, 458 literal numeric labels retained and 173 contributor-history revisions captured |
| Historical Sanskrit scans | Three witnesses, fifteen exact files, 1,196 OCR objects accounted for. The abbreviated Jaiminīya volume stays reference-only |
| English reader content | 4,947 records across 63 work identities. These comprise 3,793 OCR pages, 1,027 Rigveda hymn bodies and 127 newly selected English excerpts |
| Ordinary English OCR inventories | All 4,611 source OBJECTs accounted for. Twelve empty body objects stay outside content counts |
| New historical English Upaniṣads | Six source components, fifteen identities, 127 exact excerpts on 99 pages, 1,664 source pages inventoried |
| English named-list coverage | 58 of 108 have acquired wording, fifty lack it, and three acquired identities have specifically recorded omissions |
| English exclusion boundaries | Three commentary-only pages and three Sanskrit-only pages do not count as new English content. Every projected source character is assigned to a nonoverlapping span |
| Wilson second Aṣṭaka | 384 source objects, 336 nonempty reader pages, 335 supplied body pagination labels checked and eight scan-linked verse transcriptions |
| Rigveda source collation | All 120 comparisons pass across sixty mantras and both witnesses |
| Study and evidence | Existing Rigveda, Māṇḍūkya and knowledge-model counts remain unchanged. Independent human philological reviews remain zero |
| Reader data and live HTTP | Exact canonical record round-trips, work and edition navigation, search, attribution, counts and live read-only API checks pass |
| Current first-load response bodies | 107,950 bytes for interface, metadata and catalogue, 232,585 bytes including the default reading |

Independent source review caught a material Śatapatha boundary defect: twenty-one section labels in book fourteen introduce wording without finer paragraph labels. The corrected importer assigns them their own source units instead of attaching them to preceding paragraphs. A second implementation then compared all 7,194 labels and their following wording. Malformed labels, repeated labels and the unresolved fused book-one prefix remain explicit.

The historical English review separately checked the three known partial-work cases and every selected Gopālatāpanī excerpt. A focused negative case found that the coverage validator could trust a generated source-ID list that had itself lost a source and its omission warning. The validator now reconstructs those IDs independently from the source register. Repeating that negative case is rejected with “English source inventory differs from the source register”. The generator preserves all three known-gap records and never certifies complete English works.

`node --check web/library/app.js`, Python compilation and `git diff --check` passed. The reader's existing live API gate checks every new source record and exact canonical content. Earlier executed DOM scenarios below retain their original snapshot scope. No new rendered pixel-layout verification, image-to-OCR certification or human philological approval is claimed.

## Earlier Maitrāyaṇī and English-reader gate

The normal build and complete integrity validator passed after the Maitrāyaṇī Sanskrit acquisition, historical English imports, separate English coverage accounting and edition-aware reader changes.

| Check | Current verified result |
|---|---|
| Exact acquired files | 162 vendor files, all registered SHA-256 hashes matched |
| Catalogue and primary source presence | 159 catalogue identities, 125 with acquired primary wording |
| Structured source records | 45,969 heterogeneous source records across 36 work identities |
| Separate source views | 142, including the Maitrāyaṇī plain parallel |
| Maitrāyaṇī analytic witness | 653 sections. All 915,457 parsed body characters preserved, with 656 label occurrences and combined or repeated labels retained |
| Maitrāyaṇī plain parallel | All 903,054 parsed body characters preserved as a separate source view |
| English reader content | 4,484 records across 48 work identities: 3,457 OCR pages plus 1,027 Rigveda hymn-scale bodies |
| English OCR inventories | All 4,227 source OBJECTs accounted for. Twelve empty body objects and 758 ancillary objects do not count as translation content |
| Independent OCR projection check | All 1,556,641 WORD nodes reached through their LINE structure, without omitted or merged word-node content |
| English named Upaniṣads | 43 of 108 source captures, with the remaining 65 explicitly listed. All thirteen principal selections have English sources |
| Rigveda English source coverage | 1,028 captured hymn pages, 1,027 bodies, one notice-only gap, four separately preserved commentary bodies and a known mixed-Latin hymn |
| Defective Rigveda I | 720 raw OBJECTs retained separately. No reader records and no complete-English claim |
| Sanskrit or study counts added by translations | Zero |
| Taittirīya font audit | 8,019 private-use glyph occurrences inventoried, all accounted for. No unproved character substitutions accepted |
| Rigveda and Māṇḍūkya studies | Earlier counts unchanged. Rigveda remains 60 passages, 583 teaching entries and 579 source Padapāṭha units. Māṇḍūkya retains twelve narrative and twelve source-token studies of the same twelve passages |
| Reader data and HTTP | All canonical records round-trip exactly. Edition lists, source-specific navigation, search and fallback, attribution, counts and live read-only API checks pass |
| Current first-load response bodies | 107,887 bytes for interface, metadata and catalogue, 222,420 bytes including the default reading |
| Independent human philological reviews | Zero |

The English validator reconstructs source pages independently of the importer. It checks exact text, word counts, page hashes, source links, printed-page qualifications, edition attribution and every excluded page. Every OCR record must belong to a declared witness. A source downgraded to a raw-only dump cannot leave stale translation rows outside the reconstruction gate. The separate Vedic audit partitions its eight source files into complete, nonoverlapping OBJECT ranges and agrees with the actual reader totals.

Real-data API and jsdom checks passed eleven edition-navigation scenarios with zero JavaScript errors. Rigveda defaults to the Wikisource Book I transcription. Original Volume II is directly selectable. Keith and Atharvaveda Volume I precede Volume II. Deep links select the correct edition and page, source-only defective scans stay out of the selector, and delayed list responses cannot overwrite a later selection. Source text and separate translator commentary are rendered literally. No pixel-layout verification or image-to-OCR certification is claimed.

The Rigveda source collation also passed its 120 comparisons across sixty mantras and both witnesses. `node --check web/library/app.js`, Python compilation and whitespace checks passed. The current complete result is [validation-results.json](validation-results.json).

## Earlier modular-reader publication gate

The final normal build and complete integrity validator both passed after the Khilāni and Kāṭhaka additions, the Māṇḍūkya source-token ledger, and the modular-reader integration.

| Check | Final verified result |
|---|---|
| Exact acquired files | 74 vendor files, all registered hashes matched |
| Catalogue and source presence | 159 catalogue identities, 124 with acquired primary wording |
| Structured source records | 45,316 records across 35 work identities |
| Separate source views | 141, including all 53 linked Kāṭhaka sections |
| Khilāni source reconstruction | 604 parent records, 67 ancillary items, 49 outside text slots and 686 formatting slots. All 94,060 parsed body characters reconstructed |
| Kāṭhaka source reconstruction | 53 pinned page revisions, 40 sthānaka plus 13 Aśvamedha vacana sections, 821,245 source characters accounted for |
| Rigveda study | 60 passages, 583 teaching entries, 579 source Padapāṭha units |
| Māṇḍūkya source-token study | All 12 selected primary passages, 152 graphic tokens, 138 analysis groups, 209 teaching components |
| Māṇḍūkya narrative study | The same 12 source passages, retained as a separate study layer |
| Evidence model | 4 entities, 9 assertions, 16 exact source spans, 6 assertion relations |
| Reader index and API | Exact canonical round-trips, counts, foreign keys, search and fallback, live read-only HTTP checks passed |
| Initial reader response bodies | 98,589 bytes for interface, metadata and catalogue, 134,939 bytes including the default reading |
| Independent human philological reviews | Zero |

The coverage updater also passed a focused first-run and repeated-run check using the real archive in a temporary root. Its original survival-audit summary remains unchanged while current coverage updates to 43,511 Vedic source records and seven of twelve named Saṃhitā targets with acquired wording. This check caught and corrected an initial shared-object bug. The original historical summary was restored before publication.

The source-unit totals are not a uniform verse count. The final API gate covers the combined archive. The separately described executed DOM check below retains its earlier integration-snapshot scope, and no rendered pixel-layout verification is claimed.

## Modular-reader integration check

The schema-v2 reader was checked against an isolated copy of the archive while source acquisition continued in the main working tree. The snapshot contained 44,712 structured records, 88 whole-source views, sixty Rigveda word studies, twelve Māṇḍūkya narrative studies and twelve separate source-token ledgers. The source-token ledger covered 152 graphic tokens, 138 analysis groups and 209 teaching components. The Rigveda counts remained 583 teaching entries and 579 Padapāṭha units. Independent human reviews remained zero.

`validate_store.py` passed exact canonical-to-SQLite comparison, preserved source ordering, full study-document and record round-trips, per-work counts, foreign keys, SQLite integrity, read-only queries, Sanskrit search and the non-FTS fallback. The API checks explicitly preserve a narrative study and source-token ledger on the same passage. The `tokens` study filter returns the ledgers, and those passages are excluded from the `unread` filter.

The HTTP run measured **98,582 response-body bytes** for static assets, metadata and the catalogue, and **134,932 bytes** including the first work, twenty passage summaries and its selected Rigveda study. These are measurements of this integration snapshot. The final full validation result reports the numbers after later source additions.

An executed **jsdom 26.1.0** check reported **zero JavaScript errors** and verified:

- The initial Rigveda passage and seven separate collection/study counters.
- All twelve Māṇḍūkya source-token studies, their grammatical rows, exact mapping, existing narrative studies and working Markdown note link.
- Source-identity qualifications, cited containment relations and navigation to the parent work.
- Whole-source views' explicit exclusion from structured-passage and reading counts.
- Cross-corpus search and delayed-request cases in which an older search or catalogue query must not overwrite the user's latest result.
- Knowledge evidence links opening their exact cited source passage.

Python compilation and `node --check web/library/app.js` passed. This is an execution and data-integrity check. It does not certify pixel layout or philological correctness. jsdom is a temporary verification dependency, not a reader runtime dependency.

## Earlier integrated source checkpoint

This table records the acquisition checkpoint at commit `e34a5b2`, before the modular-reader migration and later source additions. Its counts are historical. The reproducible build, independent corpus validator and raw-source Rigveda collation completed successfully for that checkpoint. Source validators inspect the acquired bytes independently of their importers.

| Check | Verified result |
|---|---|
| Exact vendor inventory | All 64 registered files present, with matching SHA-256 hashes |
| Upstream Git objects | All five supplied VedaWeb blob hashes match |
| Source register | 149 entries, of which 143 have acquired files. Provenance and navigation entries are not counted as books |
| Catalogue | 158 unique records, valid relationship targets, 121 work identities with acquired primary sources |
| Structured collection | 44,712 records across 34 work identities |
| Rigveda | 10,552 stanza IDs, 1,028 hymns, ten maṇḍalas, with both editions reconstructed from their exact source rows |
| Kaṭha | All 119 source verses, including the standalone ending of 2.15 |
| Chāndogya | 628 records, 623 explicit markers and five recovered addresses, with every selected source fragment accounted for |
| Bṛhadāraṇyaka Kāṇva | 442 records at 435 numeric addresses, with repeated, unlabelled and damaged related wording preserved |
| Earlier Taittirīya and Śvetāśvatara imports | 51 primary nodes and 113 numbered stanzas, with commentary, structural links and related material separate |
| Four Vedic prose witnesses | 15,866 occurrence-preserving records, with all non-whitespace body material accounted for |
| Five additional Saṃhitā witnesses | 16,489 source records, with source-specific units, repeated labels, editorial notes and glyph qualifications retained |
| Expanded Upaniṣad import | 126 witness components, 123 primary-bearing components and three excluded indexes. 452 normalized records with 443,867 exact source characters reconstructed |
| Named Muktikā coverage | 108 distinct members with captured primary wording, 22 with structured representations |
| Principal selection | All thirteen have primary representations in the reader. This does not certify a clean critical edition |
| Rigveda word studies | 60 passages, 583 teaching entries and 579 exact source Padapāṭha units |
| Māṇḍūkya narrative study | Exactly twelve primary passage IDs, with translation and explanation, held outside the word-study total |
| Generated data | Progress, index, scope register, checkpoint, graph and embedded reader data agree |
| Independent human philological reviews | Zero |

The source-unit totals are not a combined canonical verse count. A whole source block, one labelled line and an edition-specific prose division are different units.

## Source reconstruction

The original prose boundary verifier remains in place. It checks source hashes, XML positions, exact spans, overlap, marker occurrences, recovered addresses and retained related fragments. Earlier temporary-copy tests rejected omission of the unlabelled opening of Bṛhadāraṇyaka 5.13.4, duplication of a Chāndogya source slice, and deletion of Bṛhadāraṇyaka 3.8.9's damaged trailing material.

The Vedic prose verifier separately checks Kauṣītaki Brāhmaṇa, Tāṇḍya or Pañcaviṃśa Brāhmaṇa, Gopatha Brāhmaṇa and Śāṅkhāyana Āraṇyaka. Repeated labels have occurrence IDs. Unlabelled headings, colophons and other body material remain accountable. Source divisions are not reinterpreted as a uniform verse scheme.

The Saṃhitā verifier caught a substantive Paippalāda omission risk: 154 labelled primary lines occur outside the usual verse containers. They are now explicit records. Its coverage checks account for all 29,186 primary line nodes. Sāmaveda's repeated and malformed labels remain unchanged. Mādhyaṃdina's split primary blocks and commentary boundary are explicit. Taittirīya retains 726 separate recitation metadata blocks and unresolved private-use glyphs in 2,037 primary records. Śaunaka retains colon-labelled hymn parts and duplicate occurrence labels.

The Upaniṣad verifier reconstructs every character of the normalized source bodies into primary or complementary spans. It checks revision identities, raw bytes, reference annotations, interleaved Kārikā boundaries, original versus regularized choices and all three index-only exclusions. Acquired but unnormalized witnesses remain exact raw snapshots. Their presence does not certify source extent, textual quality or complete interpretation.

See [Saṃhitā acquisition](samhita-acquisition.md), [Upaniṣad acquisition](upanishad-acquisition.md), [Vedic prose acquisition](vedic-prose-acquisition.md) and [the earlier prose audit](prose-source-audit.md).

## Rigveda source comparison

`python scripts/collate_reading_sources.py` passes **120 comparisons for 60 mantras across both acquired witnesses**. The full output is preserved in [rigveda-collation.json](rigveda-collation.json).

The comparison removes pitch notation only on vowels under declared rules. Eight normalization checks preserve ś, decomposed ś, ṣ, s, vowel length and nasal distinctions. The earlier scratch helper removed an acute mark too broadly and could collapse ś into s. The reusable script corrects that weakness, and all six hymns have been rechecked with the corrected method.

Local differences such as ch/cch spelling, nasal notation, inserted consonants and source-specific recitation marks are individually declared. The script does not infer accent equivalence, certify recitation or validate grammatical interpretations. The source Sanskrit bytes are not modified.

## Narrative study integrity

Māṇḍūkya's narrative file maps exactly to `mandukya.gretil.01` through `mandukya.gretil.12`. Every entry has an original project translation and analysis. The corresponding note exists, preserves all selected Sanskrit display strings and agrees with the narrative translations.

The explicit flags `word_by_word_complete: false` and `independently_reviewed: false` prevent a narrative first pass from becoming an exhaustive word or human-review claim. The source's 29 interleaved Kārikā verses remain separate. The variants adṛśyam/adṛṣṭam and the selected source's visible transcription irregularities remain disclosed.

## Earlier standalone-reader behavior

The following checks describe the previous embedded HTML export. The default reader now uses `web/library/` and the local read API.

`node --check web/app.js` passed. A temporary jsdom 26.1.0 execution of the final standalone HTML reported **zero JavaScript errors** and verified:

- The embedded totals of 44,712 source records, 60 word-study passages and twelve narrative passages.
- All 108 membership rows, a zero-result missing-source filter and 22 structured members.
- Śāṭyāyanī once at 99 and Hayagrīva once at 100.
- Māṇḍūkya 7's translation, grammatical explanations and primary/Kārikā boundary disclosure, without word-study inflation.
- Work, book and section navigation for all five new Saṃhitā witnesses, including their final endpoints.
- Taittirīya's Devanagari text and private-use glyph warning.
- Paippalāda `avp.01.034.001.a` as a separately labelled primary line.
- The first and last RV 1.6 word tables.
- The existing Kaṭha 2.15 exceptional ending.

Earlier DOM checks covered accent-tolerant search, pagination, catalogue filters, relationship links and the previous source-boundary repairs. The new check targets the expanded corpus and separate study layers. jsdom is not a runtime dependency of the collection.

## Limits

The normal reader loads a small interface and fetches the selected source record. The older approximately 48.4 MB standalone HTML is an optional legacy export. DOM behavior and live HTTP responses can be checked without establishing browser pixel layout, font rendering or performance on the user's device. The available Chromium launcher does not have its underlying executable, so no rendered-browser certification is claimed. In particular, font-specific source glyphs cannot be made reliable by a successful JavaScript test.

Source integrity does not settle historical dating, disputed Sanskrit, philosophical interpretation or completeness across recensions. Rigveda word packets use named source Padapāṭha units. Māṇḍūkya's separate source-token ledger accounts for all characters and graphic tokens in twelve selected passages, alongside its existing narrative study. This validates the accounting of one witness, while grammar, interpretation and wider manuscript comparison remain provisional. Independent human review remains outstanding.
