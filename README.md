# Zourney

A source-accountable study of the Vedas and Upaniṣads. Preserve the Sanskrit, examine every word, compare interpretations and keep unresolved questions visible.

## Start here

- **[Visual collection and reader](docs/collection.html)**. Download and open this standalone file in a browser. It contains the Sanskrit reader, word studies, Māṇḍūkya passage studies, textual relationships and a filterable 108-member coverage register. GitHub's file page displays the HTML source rather than running it.
- **[Māṇḍūkya: all twelve primary passages](notes/upanishads/mandukya.md)**. Original provisional translations, sentence and compound analysis, the four-quarter comparison, textual variants and open questions. This is a complete narrative first pass, with exhaustive word accounting still pending.
- **Rigveda word studies:** [1.1](notes/rigveda/01.001.md), [1.2](notes/rigveda/01.002.md), [1.3](notes/rigveda/01.003.md), [1.4](notes/rigveda/01.004.md), [1.5](notes/rigveda/01.005.md), [1.6](notes/rigveda/01.006.md). Sixty mantras, 583 teaching entries and 579 exact source Padapāṭha units.
- **[Vedic and Upaniṣadic coverage](docs/study-coverage.md)** and **[current measurements](docs/coverage.md)**. Acquisition, source segmentation, narrative study, word analysis and review have separate states.
- **[Textual map and chronology](docs/textual-map-and-chronology.md)**. How the Vedas, recensions and Upaniṣads relate.

## Current priority

Complete the Vedic and Upaniṣadic study before broadening into later Hindu literature. This includes Saṃhitās, Brāhmaṇas, Āraṇyakas and Upaniṣads, with school and recension identities preserved. Later literature remains visible in the catalogue but is deferred.

The **108-member Muktikā register now has captured primary wording for every named member**. That closes the named-list source-presence gap. It does not establish that every captured witness is complete, accurately transcribed, critically edited or thoroughly studied. The list is also not an exhaustive inventory of every text called an Upaniṣad. See [the membership manifest](data/upanishad-scope-108.json) and [source acquisition findings](docs/upanishad-acquisition.md).

The collection currently has **158 catalogue records**, **44,712 structured source records across 34 work identities**, **60 passages with unit-mapped word studies**, **12 separate narrative passage studies**, and **zero independent human reviews**. Structured records are heterogeneous source units, not a combined mantra total. The generated coverage files are authoritative if these measurements change.

## The four Vedas in the reader

| Tradition and selected witness | Structured representation | Material qualification |
|---|---:|---|
| Rigveda, Śākala | 10,552 stanza IDs in two preserved editions | Word studies cover 1.1–1.6. Two digital witnesses do not exhaust the Rigvedic tradition |
| Sāmaveda, Kauthuma | 3,715 labelled source lines | Repeated and malformed source labels remain explicit. This is not a canonical mantra count |
| Śukla Yajurveda, Vājasaneyi Mādhyandina | 1,975 numbered occurrences across 40 chapters | Primary blocks are separated from the explicitly introduced commentary. Printed-edition collation remains pending |
| Kṛṣṇa Yajurveda, Taittirīya | 2,198 numbered subdivisions across seven kāṇḍas | 726 recitation metadata blocks are retained separately. Unresolved font-specific glyphs limit reliable reading |
| Atharvaveda, Śaunaka | 773 hymn or part blocks at 731 distinct hymn addresses | Source units are not an independently verified verse count |
| Atharvaveda, Paippalāda | 7,828 labelled source units across twenty kāṇḍas | Includes 154 directly labelled lines outside verse containers. Editorial layers and numbering qualifications remain visible |

These are selected witnesses. Other recensions, chant traditions, Brāhmaṇas and Āraṇyakas remain work ahead. The source-grounded inventory is in the [Saṃhitā acquisition report](docs/samhita-acquisition.md).

## Upaniṣads and Vedic prose

All thirteen Upaniṣads in the declared principal selection now have primary text available in the reader. Twenty-two members of the 108-name list have structured representations. The rest have exact acquired snapshots with source separation, extent or edition work pending. Maitrī's three long source occurrences remain separate versions rather than being merged into one supposed edition.

The new Vedic prose import adds Kauṣītaki Brāhmaṇa, Tāṇḍya or Pañcaviṃśa Brāhmaṇa, Gopatha Brāhmaṇa and Śāṅkhāyana Āraṇyaka. Their 15,866 records preserve repeated labels as separate occurrences and account for unnumbered material. These are source subdivisions, not uniform canonical verse units. Śāṅkhāyana chapters 3–6 provide a separately identified Kauṣītaki Upaniṣad parallel.

Source-quality details are in the [Upaniṣad report](docs/upanishad-acquisition.md), [Vedic prose report](docs/vedic-prose-acquisition.md), [earlier prose boundary audit](docs/prose-source-audit.md) and [earlier acquisition checkpoint](docs/acquisition-audit.md).

## Reading without silently skipping words

Every word study retains the cited source units, grammatical analysis, original English rendering, alternatives and unresolved questions. A sandhi segment, grammatical word, compound component and whitespace token are different units. The source-to-teaching mapping makes those distinctions explicit.

Narrative studies have their own data layer. Māṇḍūkya's twelve passages each have a translation and substantive explanation, but those notes do not claim exhaustive word segmentation. The 29 Kārikā verses interleaved in the selected source are kept separate from the Upaniṣad's twelve primary passages.

Begin the continuous Rigveda sequence at 1.1 and continue from the [reading checkpoint](data/reading-checkpoint.json). Received order is not a claim that the opening hymn was the earliest composed. Historical dating, textual sequence and learning order remain distinct. [Jamison and Brereton, *The Rigveda*](https://academic.oup.com/book/33632).

The Upaniṣads belong within, or are affiliated with, the Vedic corpora. They do not all stand after four uniform Vedic books. The catalogue records textual containment, school affiliation, traditional list affiliation and interpretation as different relationships. [Vedic Heritage introduction](https://vedicheritage.gov.in/introduction/) and [Upaniṣad overview](https://vedicheritage.gov.in/Upanishads/).

See the [reading method](docs/research-method.md). Source import never marks a passage understood or reviewed.

## Repository layout

| Path | Purpose |
|---|---|
| `corpus/vendor/` | Exact acquired upstream files |
| `corpus/normalized/` | Source-preserving records with stable IDs and provenance |
| `data/source-register.json` | Sources, pinned revisions, hashes, attribution and rights evidence |
| `data/text-catalogue.json` | Work identities, recensions and sourced relationships |
| `data/study-scope.json` | Current Vedic and Upaniṣadic priority and completion requirements |
| `data/upanishad-scope-108.json` | Named Muktikā membership and identity qualifications |
| `data/readings/` | Provisional translations with unit-mapped word analysis |
| `data/narrative-readings/` | Passage interpretations that do not imply exhaustive word accounting |
| `data/*-import-audit.json` | Exact source partitions, irregularities and preserved related material |
| `data/study-progress.json` | Generated coverage for the active scope |
| `notes/` | Complete human-readable study packets |
| `docs/` | Offline reader, source audits, method, verification and session history |
| `web/` and `scripts/` | Reader source, deterministic import and independent integrity gates |

## Rebuild and verify

Python 3.10 or later is sufficient. No external Python packages, database or online service is needed for the build.

```bash
python scripts/build.py
python scripts/validate.py
python scripts/collate_reading_sources.py
```

Open `docs/collection.html` in a browser. Search displays 50 results per page. The imported text, notes, graph and coverage register work offline. External source links require a connection.

Validation checks exact source hashes, declared identifiers, source occurrences, omitted fragments, commentary boundaries, word mappings and generated reader data. The Rigveda collation removes pitch notation only under documented rules and preserves lexical distinctions such as ś, ṣ and s. These checks establish source accountability and software behavior, not expert philological agreement. See the [verification report](docs/validation.md).

## Sources and reuse

**There is no blanket licence covering the whole repository.** Acquired VedaWeb and GRETIL witnesses carry source-specific **CC BY-NC-SA 4.0** declarations. Included Wikisource revisions carry **CC BY-SA 4.0** site terms, with exact revisions, contributor-history attribution and source-specific qualification. Their underlying printed editions are not automatically verified by that site declaration.

The generated reader includes these texts and carries their applicable restrictions. Ancient wording, modern editions, digital transcriptions, translations and project software are different rights questions. The Sāmaveda source retains both its current TEI licence and its older restrictive notice. A separate Taittirīya candidate carrying a TITUS no-republication notice was excluded.

See [sources and rights](docs/sources-and-rights.md) and the per-witness acquisition reports. Public availability is not treated as permission for unrestricted bulk reuse.

## Continuity

The [session log](docs/session-log.md), [checkpoint](data/reading-checkpoint.json) and [contributor instructions](AGENTS.md) preserve the work. The next received-order hymn is **Rigveda 1.7**. Māṇḍūkya's narrative first pass is complete, while its full word accounting and the unresolved source comparisons remain open.
