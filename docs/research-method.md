# Reading method and knowledge model

## A collection with accountable reading

The target is comprehensive coverage over time. The first implementation makes that ambition measurable within explicitly identified editions. It does not promise that every extant manuscript is already known or that every Sanskrit word has one settled meaning.

The stages are independent:

1. **Catalogued**: a work or recension has an identified record and evidence for its identity.
2. **Acquired**: source bytes are stored with provenance, reuse terms, and hashes.
3. **Structured**: passages are identified and the import passes integrity checks.
4. **First pass**: the whole selected passage has a provisional rendering and contextual notes.
5. **Word accounted**: every declared source unit is mapped to pedagogical entries with recorded analysis or an explicit unresolved issue. Splitting one source unit into two teaching entries does not create a second source unit.
6. **Compared**: relevant editions, translations, and commentaries have actually been compared.
7. **Independently reviewed**: a named review has checked the analysis. This is not implied by an AI-generated first pass.

Do not collapse these into one completion percentage. A fully acquired edition may have almost no reviewed reading. An annotated word can still have unresolved grammar or meaning.

Narrative studies are stored separately in `data/narrative-readings/`. They can cover a complete short work through translations, sentence analysis and selected compounds without yet establishing exhaustive word accounting. The twelve Māṇḍūkya passage studies use that separate layer. They never inflate the Rigveda word-study totals.

## Current priority and the meaning of all

Complete the Vedic and Upaniṣadic study before broadening into later literature. The active scope includes Saṃhitās, Brāhmaṇas, Āraṇyakas and Upaniṣads, with recension and school identities retained. The [current scope](../data/study-scope.json) sets twelve minimum Saṃhitā targets. Use the [source evaluation](source-evaluation.md) for present limits and the [research programme](research-programme.md) for whole-text interpretation and testing. Other identified recensions remain explicit work ahead.

The 108-name Muktikā register is a named collection with a source-based membership record. Its traditional Veda affiliations are stored separately from historical school affiliations. The catalogue remains extensible beyond that list. A page title or navigation link alone is insufficient evidence that the linked Sanskrit is the requested work.

All captured primary wording must eventually receive an edition and extent check, source-preserving segmentation, translation, complete word analysis, documented comparisons and review. Raw imports, long source blocks, edition-specific subdivisions, canonical verses and actual passage studies remain different measurements.

## What accompanies a passage

- The exact cited source form, with accents where supplied.
- Edition and recension identity, canonical location, and source segment labels.
- A separate word-analysis layer. A sandhi segment, a grammatical word, a compound component, and a whitespace token are different units.
- A provisional English rendering, including the words needed by English grammar.
- Literal syntax and possible alternative constructions.
- Genre and setting, such as praise, ritual instruction, dialogue, speculation, narrative, or prescription.
- Commentary-specific readings attributed to their sources.
- Open questions, reasons for uncertainty, and what could resolve them.
- A record of who or what produced the analysis and the level of review it has received.

## Tree plus graph

A tree is useful for browsing a received textual order: corpus, collection, recension, book, hymn, and passage. It is insufficient for the relationships among works. An Upaniṣad can be embedded in a larger text while also having multiple recensions and independent commentaries.

The graph therefore preserves typed edges. It records which source supports an edge and whether that edge is a textual relationship, an editorial alignment, or a provisional project interpretation. A mention of Agni in a hymn is different from a commentator's identification of Agni with another concept. The graph should preserve that difference.

The portable catalogue and reading records are the foundation. The browser provides three complementary views: a collection tree, a passage reader, and a selected work's relations. Large graph databases can be considered when a demonstrated query needs them.

## Ordering the reading

Begin with the received opening of the Ṛgveda Saṃhitā, while separately learning its historical layers and the functions of Vedic poetry. Canonical order gives a reproducible reading sequence. It is not a claim about which hymn was composed first.

Read early prose Upaniṣads alongside their surrounding Vedic contexts. Expand through other Saṃhitās, Brāhmaṇas, Āraṇyakas, and Upaniṣadic collections. Keep Vedāṅga, philosophical, epic, Purāṇic, Āgamic, Tantric, devotional, and regional literature visible in the catalogue rather than treating the first shelf as the entire tradition.

## Critical commitments

Age, richness, and religious authority are different questions. Historical dating does not determine truth. A traditional attribution is recorded respectfully as a traditional attribution. A historical argument is recorded with its evidence and uncertainty. Neither is silently substituted for the other.

Do not assume that later Vedāntic meanings exhaust the vocabulary of an early hymn. Also do not assume that a ritual or poetic setting excludes philosophical significance. Establish the particular use before generalizing.
