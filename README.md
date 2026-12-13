# Zourney

An accountable reading journey through Hindu texts, beginning with the oldest surviving Sanskrit collections. Preserve the text, examine every word, compare interpretations, and keep unanswered questions visible.

## Start here

- **[Visual collection and reader](docs/collection.html)**. Download this file and open it in a browser. It works offline and includes the acquired structured texts, a searchable catalogue, typed relationships, and the first three hymns' word studies. GitHub's file page displays source code rather than running the reader.
- **Close readings: [Ṛgveda 1.1](notes/rigveda/01.001.md), [1.2](notes/rigveda/01.002.md), and [1.3](notes/rigveda/01.003.md)**. Thirty mantras, provisional English renderings, 281 teaching entries, alternatives, and open questions.
- **[Source-boundary audit](docs/prose-source-audit.md)** and **[additional acquisition audit](docs/acquisition-audit.md)**. Recovered passage labels, preserved fragments, and witnesses still awaiting normalization.
- **[Textual map and chronology](docs/textual-map-and-chronology.md)**. How the four Vedas, their recensions, and the Upaniṣads relate.
- **[Coverage](docs/coverage.md)** and **[next reading checkpoint](data/reading-checkpoint.json)**. What has been acquired, structured, annotated, and reviewed.

## Current collection

Snapshot: 13 December 2026. The generated coverage file is authoritative when this table changes.

| Material | Acquired and structured | Reading status |
|---|---|---|
| Ṛgveda, selected Śākala witnesses | 10,552 stanza identifiers across 1,028 hymns. Accented IAST and Devanagari witnesses remain separate | First pass for 1.1 through 1.3, all 30 mantras |
| Kaṭha Upaniṣad | 119 source verses across six vallīs | Unstarted |
| Bṛhadāraṇyaka, Kāṇva witness | 442 source records at 435 numeric addresses, with explicit part suffixes and source spans | Unstarted |
| Chāndogya | 628 source records, including five addresses recovered from alternative source labels | Unstarted |
| Taittirīya | 51 text-bearing primary nodes, with commentary and structural links separate | Unstarted |
| Śvetāśvatara, Brzezinski witness | 113 numbered stanzas, with unnumbered material and editorial features explicitly preserved | Unstarted |
| Seven additional acquired witnesses | Aitareya, Īśa Kāṇva, Māṇḍūkya, Praśna, Kauṣītaki Brāhmaṇa, Pañcaviṃśa, Gopatha | Segmentation pending. Praśna 2.9 has a flagged boundary problem |
| Wider textual map | 50 named work or recension records | Expandable catalogue |

There are **13 work records with acquired witnesses**, **11,905 structured source records**, **30 first-pass readings**, and **zero independently reviewed readings**. The first three hymns have **281 pedagogical entries mapped to 279 source Padapāṭha units**. These are different measurements. They do not establish learner completion or exhaustive understanding.

The catalogue's 50 records overlap. Some Upaniṣads are contained within larger works, and recensions can have separate records. This is not a claim that Hindu literature consists of 50 books.

## Where the reading begins

Begin with **Ṛgveda Saṃhitā 1.1**, in received textual order. The Ṛgveda is the oldest surviving Sanskrit collection. Starting with its opening hymn does not mean that hymn was the earliest one composed. Historical dating, received order, and a useful learning sequence are separate questions. [Jamison and Brereton, *The Rigveda*](https://academic.oup.com/book/33632).

The Upaniṣads belong within, or are affiliated with, the Vedic corpora. They are not all a separate collection that appeared after four uniform Vedic books. Some are embedded in Saṃhitās, Brāhmaṇas, or Āraṇyakas. The familiar enumeration of 108 is a specific traditional list, not a complete inventory of every work called an Upaniṣad. [Vedic Heritage introduction](https://vedicheritage.gov.in/introduction/) and [Upaniṣad overview](https://vedicheritage.gov.in/Upanishads/).

The larger horizon includes other Vedic collections, Vedāṅgas, epics, Purāṇas, philosophical schools, named commentaries, Āgamas, Tantras, and regional devotional traditions. A complete surviving-edition reading is a measurable goal. Reading every lost work or settling every possible meaning is not.

## Reading without silently skipping words

Each studied passage keeps its source, location, wording, grammatical analysis, rendering, alternatives, and unresolved questions. Compounds and sandhi require an explicit segmentation model. A filled annotation does not make a disputed meaning certain.

The first hymn demonstrates the method. Its Sanskrit describes Agni through several priestly roles. Its ritual vocabulary is examined in context before later philosophical or modern scientific comparisons are added. Macdonell's reported Sāyaṇa interpretations are identified as indirect reports, not as directly inspected commentary.

See the [reading method](docs/research-method.md). New work should continue at the checkpoint while preserving earlier open questions.

## Tree and graph

The collection tree provides a reading order. The graph records relationships such as `embedded_in`, `school_association`, `parallel_recension_of`, and provisional lexical annotations. Every relation carries its source or qualification. Textual containment, school affiliation, and an interpretive comparison are kept distinct.

The visual reader shows a selected work's immediate neighbourhood and an equivalent list of labelled relationships. It does not turn shared words into proof that two traditions make the same claim.

## Repository layout

| Path | Purpose |
|---|---|
| `corpus/vendor/` | Exact acquired upstream files |
| `corpus/normalized/` | Structured passages with stable IDs and provenance |
| `data/source-register.json` | Sources, pinned revision where available, file hashes, attribution, and terms |
| `data/text-catalogue.json` | Sourced identities, recensions, historical notes, and textual relationships |
| `data/readings/` | Provisional translations and word-level reading records |
| `data/collection-index.json` | Generated catalogue with actual acquisition and reading states |
| `data/knowledge-graph.json` | Generated typed graph |
| `data/import-audit.json` | Edition segmentation differences and preserved source irregularities |
| `notes/` | Human-readable study packets |
| `docs/` | Offline reader, method, chronology, coverage, and session record |
| `web/` | Reader template, CSS, and JavaScript |
| `scripts/` | Reproducible import, build, and validation |

## Rebuild and verify

Python 3.10 or later is sufficient. No external Python packages, database, or online services are required.

```bash
python scripts/build.py
python scripts/validate.py
```

Open `docs/collection.html` in a browser. Search runs when submitted and displays 50 results per page. Source links require a connection, but the imported text, graph, and prepared reading work offline.

The build never marks a passage read because it was imported. Review states come from explicit reading records. Validation checks source hashes, identifiers, coverage, preserved source rows, word mappings, and generated data. The [verification report](docs/validation.md) records the checks performed and their limits.

## Sources and reuse

This is a collection of differently licensed materials. **There is no blanket licence covering the whole repository.** The acquired VedaWeb text editions and the twelve acquired GRETIL witnesses carry **CC BY-NC-SA 4.0** terms. Their original notices, credits, source URLs, and file hashes are retained. The combined VedaWeb header also describes other resources under other terms, so its licences must be read per resource.

The generated reader includes these texts and carries their restrictions. It should not be represented as a universally permissive or commercially reusable corpus. Ancient wording, modern editions, annotations, and digital transcriptions are different rights questions.

See **[sources and rights](docs/sources-and-rights.md)** for precise attribution and exceptions. DCS, TITUS, Sanskrit Documents, IGNCA Vedic Heritage, SARIT, and Ambuda are registered as references or candidates. They have not all been imported, and public availability is not treated as permission for bulk reuse.

## Continuity

The [session log](docs/session-log.md), [machine-readable checkpoint](data/reading-checkpoint.json), and [contributor instructions](AGENTS.md) preserve the work between sessions. The next received-order hymn is **Ṛgveda 1.4**. The first hymn's unresolved readings remain open while the collection grows.
