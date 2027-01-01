# Zourney

A source-accountable study of the Vedas and Upaniṣads. Preserve the Sanskrit, examine every word, compare interpretations and keep unresolved questions visible.

Our [questions](docs/research-programme.md#scope-of-inquiry) concern how we know, how we live together and what we can understand about reality. Readers can examine the arguments from different traditions or from a secular standpoint. No shared belief or spiritual practice is assumed.

## Start here

- **[Study 1 · What changes when we get up from meditation?](notes/research/001-after-stillness.md)** Follow Bhṛgu from food to bliss and back to the person at the door. Compare the Gītā and Yogananda, then try one week of private observation. [Sleep and self-inquiry](docs/sleep-and-self-inquiry.md) gives the supporting comparison.

- **[Study 2 · What do we owe someone who is hungry?](notes/research/002-hunger-and-friendship.md)** Read the exchange from the doorstep. Why does the Ṛgveda advise someone to leave? A repeated promise in the Taittirīya also changes how we read Study 1.

- **[Study 3 · What can we honestly say we know?](notes/research/003-what-can-we-know.md)** The poets find something, then ask who knows. Compare the creation hymn with the Kena and see how a disputed word can change a conversation.

- **[Study 4 · Can something come from nothing?](notes/research/004-being-and-nonbeing.md)** Follow a disagreement about the beginning through the Chāndogya, the Taittirīya and two Ṛgveda hymns. What can a lump of clay tell us about existence?

- **[Study 5 · What can the seed and salt tell us about ourselves?](notes/research/005-seed-and-salt.md)** A son sees nothing inside a seed and tastes salt he can no longer find. How much of *tat tvam asi* can he check for himself?

- **[Study 6 · When should we trust a teacher?](notes/research/006-trusting-a-teacher.md)** A traveller asks his way home. A family asks for recognition. An accused man faces an ordeal. Who can check the answers, and who bears the cost of a mistake?

- **[Study 7 · What was missing from Nārada’s learning?](notes/research/007-what-narada-knew.md)** Nārada knows the teachings and still grieves. What does his teacher do with the list of everything he knows? What have our own studies changed?

- **[Study 8 · Why did Indra come back after the lesson on deep sleep?](notes/research/008-indra-and-deep-sleep.md)** What could distinguish freedom from a night of rest? Follow three returns to the teacher, a buried treasure and a disagreement about what we know when we see nothing.

- **[Study 9 · Can the knower be known?](notes/research/009-can-the-knower-be-known.md)** Maitreyī asks for immortality. What, exactly, would she keep? Compare the two tellings of her conversation and the different things one can learn from salt.

- **[Study 10 · What follows us when we die?](notes/research/010-what-follows-us.md)** Read Yājñavalkya on action, desire and what goes with the self. Compare the promises of rebirth with the limits of memory reports.

- **[Study 11 · Can the desire for freedom help end desire?](notes/research/011-nachiketas-choice.md)** Death offers Nachiketa a longer life in exchange for a question. What makes the boy’s eagerness to know worth keeping? What would letting go mean if a friend were counting on us?

- **[Source evaluation](docs/source-evaluation.md)** covers each registration and pending acquisition route. The [research programme](docs/research-programme.md) prioritizes future materials and explains how to compare whole works, test our own ideas and measure learning. See [worked research questions](docs/research-cases.md).

- **[Pi supervision and assignments](docs/pi-supervision.md)**. Run `/zourney-status` for a read-only briefing or `/zourney` for one [sourcing assignment](docs/source-plan.md). [The 27 December source report](docs/source-acquisition-2026-12-27.md) records the latest imports and limits.

- **[Modular text and evidence reader](docs/storage-and-reader.md)**. Run `python scripts/serve.py` from the repository and open <http://127.0.0.1:8000/>. It loads the selected source, its studies and evidence links on demand. The versioned archive remains available independently of the reader.
- **[Sanskrit and English acquisition coverage](docs/english-coverage.md)**. Published English translations now have their own reader layer, with translator, edition, exact source locator and OCR or omission warnings. [Reader details](docs/english-translation-reader.md).
- **Māṇḍūkya, all twelve primary passages:** [narrative study](notes/upanishads/mandukya.md) and [exact source-token word ledger](notes/upanishads/mandukya-word-study.md). The ledger maps every written token to provisional grammatical analysis, while preserving source spelling, sandhi choices and unresolved interpretation.
- **Early Rigveda study notes, subject to reassessment:** [1.1](notes/rigveda/01.001.md), [1.2](notes/rigveda/01.002.md), [1.3](notes/rigveda/01.003.md), [1.4](notes/rigveda/01.004.md), [1.5](notes/rigveda/01.005.md), [1.6](notes/rigveda/01.006.md). Sixty mantras, 583 teaching entries and 579 exact source Padapāṭha units.
- **[Vedic and Upaniṣadic coverage](docs/study-coverage.md)** and **[current measurements](docs/coverage.md)**. Acquisition, source segmentation, narrative study, word analysis and review have separate states.
- **[Textual map and chronology](docs/textual-map-and-chronology.md)**. How the Vedas, recensions and Upaniṣads relate.
- **[Active work](docs/TODO.md)**. Bulk Rigveda generation is paused. [Reading quality](docs/reading-quality.md) explains which provisional studies receive first-pass credit. In Pi, run `/reload` then `/zourney` from the project root.
- **[The two cited GRETIL Rigveda witnesses](docs/gretil-rigveda-witnesses.md)** — the Padapāṭha and unaccented Saṃhitā reference bytes that every reading packet cites, now preserved with per-file provenance, together with the ten-mandala integrity audit and the four defects it exposed.

## Current priority

Complete the Vedic and Upaniṣadic study before broadening into later Hindu literature. This includes Saṃhitās, Brāhmaṇas, Āraṇyakas and Upaniṣads, with school and recension identities preserved. Later literature remains catalogued for future acquisition. Selected Gītā passages and Yogananda’s public writings are comparative references for the current inquiry.

Collection and close study now proceed together. Pi continues the Sanskrit and English sourcing queue while the supervisor develops small studies from the available material. Published translations remain distinct from project readings. Missing pages, untranslated passages, Latin appendices, uncorrected OCR and uncertain recension alignment are recorded as gaps. A plausible book title or a complete list of hymn links is insufficient evidence of complete text.

The **108-member Muktikā register now has captured primary wording for every named member**. That closes the named-list source-presence gap. It does not establish that every captured witness is complete, accurately transcribed, critically edited or thoroughly studied. The list is also not an exhaustive inventory of every text called an Upaniṣad. See [the membership manifest](data/upanishad-scope-108.json) and [source acquisition findings](docs/upanishad-acquisition.md).

The [generated coverage snapshot](docs/coverage.md), [study measurements](data/study-progress.json) and reader report the current catalogue, source and study totals. Structured records are heterogeneous source units, not a combined mantra total. Exact source-token ledgers, Rigveda Padapāṭha word studies and narrative studies have separate accounting. A passage can have more than one kind of study. Independent human philological reviews remain zero.

## The four Vedas in the reader

| Tradition and selected witness | Structured representation | Material qualification |
|---|---:|---|
| Rigveda, Śākala | 10,552 stanza IDs in two preserved editions | See the generated coverage for first-pass credit. Two digital witnesses do not exhaust the Rigvedic tradition |
| Rigvedic Khilāni supplement | 604 parent source records, with separately preserved ancillary wording | Main and Khila-Khila appendix namespaces remain distinct. This is not a complete Bāṣkala recension |
| Sāmaveda, Kauthuma | 3,715 labelled source lines | Repeated and malformed source labels remain explicit. This is not a canonical mantra count |
| Sāmaveda, Rāṇāyanīya | 164 scan-linked OCR page views from Benfey's 1848 edition | Purvārcika and Uttarārcika verse body. Printed pages 54 and 55 each occur twice. Chant books and an independently corrected transcription are not supplied |
| Śukla Yajurveda, Vājasaneyi Mādhyandina | 1,975 numbered occurrences across 40 chapters | Primary blocks are separated from the explicitly introduced commentary. Printed-edition collation remains pending |
| Śukla Yajurveda, Vājasaneyī Kāṇva | 369 nonempty scan-linked OCR page views from the 1915 edition | The surviving scan jumps from the opening of chapter 39 to the end of chapter 40. This is a partial witness |
| Kṛṣṇa Yajurveda, Taittirīya | 2,198 numbered subdivisions across seven kāṇḍas | 726 recitation metadata blocks are retained separately. Unresolved font-specific glyphs limit reliable reading |
| Kṛṣṇa Yajurveda, Kāṭhaka | 53 chapter-scale source views, comprising 40 sthānaka and 13 Aśvamedha sections | Unaccented community witness. Printed edition remains unverified. One view retains unresolved annotation markup |
| Kṛṣṇa Yajurveda, Maitrāyaṇī | 653 analytic source sections, plus a separate plain parallel | Four kāṇḍas and 54 prapāṭhakas. Combined and repeated source labels are explicit. The plain witness mechanically restores sandhi |
| Atharvaveda, Śaunaka | 773 hymn or part blocks at 731 distinct hymn addresses | Source units are not an independently verified verse count |
| Atharvaveda, Paippalāda | 7,828 labelled source units across twenty kāṇḍas | Includes 154 directly labelled lines outside verse containers. Editorial layers and numbering qualifications remain visible |

These are selected witnesses. Source wording is now captured for ten of the twelve named Saṃhitā targets. This is source presence, not ten complete recensions. Kapiṣṭhala-Kaṭha and a full Jaiminīya witness remain missing. Caland's 1907 Jaiminīya concordance is retained as an explicitly abbreviated reference and does not close that gap. Other chant traditions, Brāhmaṇas and Āraṇyakas remain work ahead. See [current Vedic coverage](docs/current-vedic-coverage.md), [historical Sanskrit scans](docs/historical-sanskrit-scan-acquisition.md), [Maitrāyaṇī acquisition](docs/maitrayani-acquisition.md) and [new witness findings](docs/next-witness-sources.md).

## Upaniṣads and Vedic prose

All thirteen Upaniṣads in the declared principal selection have primary text available in the reader. Twenty-two members of the 108-name list have structured representations. The remaining 86 members have separate, inspectable whole-source views with primary-text, mixed-commentary or unresolved boundaries labelled. Source views do not increase passage or reading-completion counts. Maitrī's three long source occurrences remain separate versions rather than being merged into one supposed edition.

The new Vedic prose import adds Kauṣītaki Brāhmaṇa, Tāṇḍya or Pañcaviṃśa Brāhmaṇa, Gopatha Brāhmaṇa and Śāṅkhāyana Āraṇyaka. Their 15,866 records preserve repeated labels as separate occurrences and account for unnumbered material. These are source subdivisions, not uniform canonical verse units. Śāṅkhāyana chapters 3–6 provide a separately identified Kauṣītaki Upaniṣad parallel.

The [Śatapatha acquisition](docs/satapatha-acquisition.md) adds 7,194 source-labelled units from thirteen TextGrid/GRETIL book components, preserving all 1,622,693 parsed body characters. Book twelve is absent from that digital series. A [separate Wikisource witness](docs/satapatha-wikisource-book12.md) supplies its 29 linked brāhmaṇa pages as whole-source views, with pinned revisions and contributor histories. The editions stay separate. Their printed-edition identification, source defects and numbering qualifications remain explicit.

The [latest Sanskrit prose capture](docs/more-vedic-prose-acquisition.md) adds 142 source views covering Aitareya Brāhmaṇa, Aitareya Āraṇyaka, Taittirīya Brāhmaṇa, Taittirīya Āraṇyaka, Jaiminīya Brāhmaṇa and selected Kāṇva Śatapatha sections. The Jaiminīya capture follows all 121 linked pages across three kāṇḍas. The Kāṇva capture contains only 3.2.9–10. Explicit commentary and variant annotations are separated by source spans, while mixed or composite pages retain their warnings. A title or full index traversal is not a critical-edition completeness certificate.

Jaiminīya Upaniṣad Brāhmaṇa now has a separate Sanskrit Library witness with 42 source anuvāka groups and 3,161 original token lines, alongside 145 pages from Oertel's 1896 bilingual edition. Missing numerical references and 147 unresolved source control characters remain explicit. This prose work does not fill the missing Jaiminīya Saṃhitā target.

Source-quality details are in the [Upaniṣad report](docs/upanishad-acquisition.md), [Vedic prose report](docs/vedic-prose-acquisition.md), [earlier prose boundary audit](docs/prose-source-audit.md) and [earlier acquisition checkpoint](docs/acquisition-audit.md).

English historical-edition captures now provide source wording for **61 of the 108 named Upaniṣads**. Hume's thirteen principal selections and Aiyar's thirty further works retain their 658 OCR reader pages. Six earlier historical components add fifteen identities through 127 exact excerpts. The [latest three witnesses](docs/more-upanishad-english-acquisition.md) add Kṛṣṇa, Paramahaṃsa and a two-verse Mantrikā specimen through 26 further excerpts. Four captured identities have known omissions: Bṛhajjābāla, Dakṣiṇāmūrti, Gopālatāpanī and Mantrikā. The remaining 47 source-presence gaps are enumerated in the [bilingual coverage register](docs/english-coverage.md). These are not 61 certified complete translations. Aiyar's three-chapter Maitreya/Maitreyī remains separate from Hume's seven-prapāṭhaka Maitrī.

The [historical English prose acquisition](docs/english-vedic-prose-acquisition.md) adds 2,792 OCR pages from all five Eggeling Śatapatha parts and Keith's Rigveda Brahmanas and Aitareya Āraṇyaka. Eggeling stops at XIV.3 and excludes XIV.4–9. An inserted Vājasaneyi XVI translation, introductory pages and known commentary-only pages remain preserved outside the relevant body counts. English prose coverage has its own table in the bilingual register. The [Keith Śāṅkhāyana import](docs/source-acquisition-2026-12-27.md) adds 72 English page views. See [live coverage](docs/coverage.md) for current counts.

The Rigveda English witness preserves all 1,028 hymn-page captures but only 1,027 contain actual translation text. Its 1.179 notice remains a gap in Griffith's digital witness. The [separately attributed Wilson supplement](docs/english-rigveda-wilson-supplement.md) now supplies English for all six verses of 1.179 and for the Latin passages 1.126.6–7, with eight scan-linked transcriptions and exact OCR evidence. Griffith's Book 8 sequence differs from the Sanskrit witness's numbering. The archive never joins these editions by equal numeric labels alone.

Historical English source dumps now represent all four Vedic traditions. Their edition boundaries and limitations are recorded in the [Vedic English source audit](docs/english-veda-source-audit.md).

| Tradition | Captured English edition | Material limitation |
|---|---|---|
| Rigveda | Griffith's 1896–1897 edition, pinned Wikisource transcription and Wilson's 1854 second Aṣṭaka | Wilson supplies a distinct English supplement for 1.179 and 1.126.6–7. Defects in Griffith remain recorded |
| Sāmaveda | Griffith, second edition, 1907 | Follows a Rāṇāyanīya source basis. It is not automatically aligned with the captured Kauthuma Sanskrit |
| Yajurveda | Griffith's White Yajurveda, 1899, and Keith's Taittirīya, both parts, 1914 | White Yajurveda omits 23.20–31. Keith II has severe OCR defects and unresolved text around vii.4.19 |
| Atharvaveda | Griffith's Śaunaka translation, volumes I and II, 1895–1896 | Selected passages are supplied only in Latin. Pagination and OCR limits remain explicit |

OCR-empty pages, introductions, indexes and omission appendices remain in the exact source dumps and page inventories. They do not inflate English translation-content or completed-study counts. Printed page labels inferred from a sequence are identified as such in record provenance, and unresolved labels are left unset.

## Reading without silently skipping words

A complete word study retains the cited source units, grammatical analysis, original English rendering, alternatives and unresolved questions. A sandhi segment, grammatical word, compound component and whitespace token are different units. The source-to-teaching mapping makes those distinctions explicit.

Narrative studies and exact source-token ledgers have separate data layers. Māṇḍūkya's narrative studies retain their translations, explanations and unresolved questions. Source-token ledgers account for the selected witness's written tokens and connect them to provisional grammatical analysis. These tokens are counted separately from the transmitted Rigveda Padapāṭha units. The 29 Kārikā verses interleaved in the selected source remain separate from the Upaniṣad's twelve primary passages.

Begin the continuous Rigveda sequence at 1.1 and continue from the [reading checkpoint](data/reading-checkpoint.json). Received order is not a claim that the opening hymn was the earliest composed. Historical dating, textual sequence and learning order remain distinct. [Jamison and Brereton, *The Rigveda*](https://academic.oup.com/book/33632).

The Upaniṣads belong within, or are affiliated with, the Vedic corpora. They do not all stand after four uniform Vedic books. The catalogue records textual containment, school affiliation, traditional list affiliation and interpretation as different relationships. [Vedic Heritage introduction](https://vedicheritage.gov.in/introduction/) and [Upaniṣad overview](https://vedicheritage.gov.in/Upanishads/).

See the [reading method](docs/research-method.md). Source import never marks a passage understood or reviewed.

## Repository layout

| Path | Purpose |
|---|---|
| `corpus/vendor/` | Exact acquired upstream files |
| `corpus/normalized/` | Source-preserving records with stable IDs and provenance |
| `corpus/source-views/` | Whole-source material with explicit extent and commentary qualifications |
| `corpus/translations/` | Attributed published English text, separate from Sanskrit passages and project study |
| `data/source-register.json` | Sources, pinned revisions, hashes, attribution and rights evidence |
| `data/text-catalogue.json` | Work identities, recensions and sourced relationships |
| `data/study-scope.json` | Current Vedic and Upaniṣadic priority and completion requirements |
| `data/upanishad-scope-108.json` | Named Muktikā membership and identity qualifications |
| `data/readings/` | Provisional translations with unit-mapped word analysis |
| `data/narrative-readings/` | Passage interpretations that do not imply exhaustive word accounting |
| `data/word-ledgers/` | Exact graphic-token spans, complete character partitions and provisional analyses |
| `data/research/questions.json` | Versioned research questions, rival explanations and proposed tests linked to claims |
| `data/knowledge/` | Scoped assertions, source evidence and recorded claim revisions |
| `data/*-import-audit.json` | Exact source partitions, irregularities and preserved related material |
| `data/study-progress.json` | Generated coverage for the active scope |
| `data/english-witnesses.json` and `data/english-coverage.json` | English edition boundaries and independently counted bilingual acquisition gaps |
| `notes/` | Complete human-readable study packets |
| `docs/` | Offline reader, source audits, method, verification and session history |
| `web/library/` and `scripts/serve.py` | Modular reader and local read API |
| `build/library.sqlite3` | Rebuildable search and navigation index, excluded from version control |
| `scripts/` | Deterministic import, rebuild and source-integrity gates |

## Rebuild and verify

Python 3.10 or later, including its standard SQLite module, is sufficient. No external Python package or database service is required. The derived index is rebuilt locally from the versioned JSON/JSONL archive.

```bash
python scripts/build.py
python scripts/validate.py
python scripts/collate_reading_sources.py
python scripts/serve.py
```

Open <http://127.0.0.1:8000/>. Work navigation, source search, reading notes and scoped assertions work without an internet connection. External source links require a connection. The normal build produces the query index and generated coverage files. An optional legacy standalone export is available with `python scripts/build.py --standalone`, then `python scripts/validate.py --standalone`. Its output is `build/collection.html`. It does not include the modular reader's whole-source views, source-token ledgers or knowledge interface.

Validation checks exact source hashes, declared identifiers, source occurrences, omitted fragments, commentary boundaries, word mappings and generated reader data. The Rigveda collation removes pitch notation only under documented rules and preserves lexical distinctions such as ś, ṣ and s. These checks establish source accountability and software behavior, not expert philological agreement. See the [verification report](docs/validation.md).

## Sources and reuse

**There is no blanket licence covering the whole repository.** Acquired VedaWeb and GRETIL witnesses carry source-specific **CC BY-NC-SA 4.0** declarations. Included Wikisource revisions carry **CC BY-SA 4.0** site terms, with exact revisions, contributor-history attribution and source-specific qualification. Their underlying printed editions are not automatically verified by that site declaration.

The Sanskrit Library Jaiminīya Upaniṣad Brāhmaṇa carries **CC BY-NC-SA 3.0**. Oertel's article retains JSTOR's Early Journal Content notice permitting noncommercial redistribution. These source-specific restrictions remain attached to their captured files and reader records.

The reader exposes the acquired texts under their applicable source-specific restrictions. Ancient wording, modern editions, digital transcriptions, translations and project software are different rights questions. The Sāmaveda source retains both its current TEI licence and its older restrictive notice. A separate Taittirīya candidate carrying a TITUS no-republication notice was excluded.

Historical English print editions have their own public-domain assessments and captured bibliographic evidence. Their OCR is a mechanical scan derivative, not a newly commissioned modern translation. Wikisource captures retain pinned revision and contributor attribution with the applicable site terms. These additions do not change the restrictions on existing Sanskrit witnesses.

See [sources and rights](docs/sources-and-rights.md) and the per-witness acquisition reports. Public availability is not treated as permission for unrestricted bulk reuse.

## Continuity

The [session log](docs/session-log.md), [checkpoint](data/reading-checkpoint.json), [acquisition continuation](docs/acquisition-continuation.md) and [contributor instructions](AGENTS.md) preserve the work. Use `next_passage` for corrective work. `next_unprocessed_passage` only marks the end of packet inventory. Māṇḍūkya's narrative and source-token work retain separate measurements and unresolved source comparisons. See the [evidence architecture](docs/knowledge-architecture.md) for the cumulative claim model and the [coverage-gap audit](docs/vedic-survival-and-gaps.md) for surviving witnesses still to acquire.
