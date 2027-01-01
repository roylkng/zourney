# An evidence base that can grow without losing its sources

## Decision

The authoritative record is a versioned evidence archive. Exact witnesses, passage identities, project interpretations, and claim revisions have separate records. A rebuildable SQLite index serves the reader and search. An HTML page is a view of this archive.

“Single source of truth” means one accountable record of what a source says, where an interpretation came from, and why a conclusion changed. Philosophical agreement and empirical truth require further arguments. A database cannot create that agreement by merging differently scoped statements.

This implements the current Vedic and Upaniṣadic priority. Later literature, observations, and research can join the evidence model without retroactively changing an earlier text.

## Data flow

```mermaid
flowchart TD
  A["Pinned witnesses and provenance"] --> B["Passages, source views and variants"]
  B --> C["Translations and attributed readings"]
  B --> D["Scoped assertions and evidence"]
  C --> D
  E["Later texts and research evidence"] --> D
  B --> F["Rebuildable index and reader"]
  D --> F
```

The first four layers exist in the repository. The later-text and research-evidence path describes the extension process. No empirical dataset or scientific validation has been added in this checkpoint.

## What each layer establishes

| Layer | Authoritative files | Evidence supplied |
| --- | --- | --- |
| Work identity and scope | data/text-catalogue.json, data/study-scope.json, data/upanishad-scope-108.json | Which text, collection, recension or embedded work is meant. Traditional affiliation, physical containment and historical dating remain distinct |
| Witness | corpus/vendor/, data/source-register.json | Exact acquired bytes, source URL, revision, source-specific rights, edition status and checksum |
| Source-preserving representation | corpus/normalized/, corpus/source-views/, import audits | Stable identifiers, source wording, boundaries, order, explicit transformations and unresolved material |
| Study | data/readings/, data/narrative-readings/, notes/ | Provisional translation, grammar, word accounting, alternatives, context and unanswered questions |
| Knowledge | data/knowledge/ | Scoped assertions, exact evidence spans, counter-evidence, producer, review status and typed relations |
| Delivery | build/library.sqlite3, web/library/, scripts/serve.py | Replaceable query and display functions. Deleting the index loses no source or study |

A whole-source view makes a previously hidden witness inspectable. It does not certify that its primary text has been separated from commentary, completely segmented, understood or reviewed. Every such record explicitly opts out of passage and reading counts.

`data/knowledge-graph.json` is a generated map of catalogue relationships and provisional annotations, including drafts. Use it to locate candidates. `data/knowledge/` contains scoped assertion evidence. [Research questions](research-cases.md) use these assertions and keep rival explanations, tests and revisions outside the study counts. See the [synthesis protocol](research-programme.md).

## The identity problem comes before correlation

The Nārāyaṇa correction demonstrates why a title cannot serve as a unique text identifier. The acquired community page titled Nārāyaṇopaniṣad contains the Nārāyaṇa Sūkta with Marathi explanation. It is now assigned to its own work identity. A separately pinned compilation supplies the Muktikā-listed Nārāyaṇa Upaniṣad under a bounded heading and colophon. Its OCR quality remains disclosed.

The same discipline applies to Jābāla and Jābāli, Taittirīya-associated Mahānārāyaṇa and Tripādvibhūti-Mahānārāyaṇa, embedded Upaniṣads, abbreviated titles, and alternate recensions. The [Upaniṣad scope audit](upanishad-scope-and-gaps.md) and [Vedic survival audit](vedic-survival-and-gaps.md) preserve those distinctions.

An assertion should therefore identify a work and a particular witness or passage. When witnesses differ, both readings remain available. An editor's reconstruction is recorded as a reconstruction with an argument. It never silently replaces all witnesses.

## Correlation is several different operations

| Relationship | Required basis | What it does not establish by itself |
| --- | --- | --- |
| Text contained in another text | Source-specific boundaries and identifiers | That every recension has the same boundaries |
| Parallel witnesses or recensions | Identified editions and passage alignment | That either reading is automatically original |
| Shared wording | Exact spans and disclosed script, accent or segmentation comparison | Identical meaning, chronology or direction of borrowing |
| Ritual explanation | A Brāhmaṇa or other source explicitly explaining a cited formula or action | A universal interpretation across ritual schools |
| Commentary on a passage | Named commentator, work, edition and exact location | That the commentator's reading is the primary text's only meaning |
| Conceptual comparison | Occurrence-level meaning, syntax, context and a stated argument | That identical English translations imply identical Sanskrit concepts |
| Empirical comparison | Operational definitions, observations, method and competing explanations | That a verbal resemblance proves an ancient scientific prediction |
| Oral realization | Named recitation tradition, performer, date and lawful recording provenance | That printed verses preserve all melody, timing and performance detail |

Search and possible future embeddings can propose candidates. A candidate becomes a recorded relationship only after its exact evidence and limits are supplied. Similarity scores cannot adjudicate philosophical disagreements.

## What an assertion contains

The implemented assertion records contain:

1. A stable ID, a scoped entity, and a precise statement.
2. A type distinguishing textual report, textual relationship, interpretation, hypothesis, historical claim or empirical observation.
3. A status distinguishing textual attestation, provisional interpretation, open review, rejection and supersession.
4. Work and passage scope, an attribution context, and explicit limits.
5. Evidence with a passage ID, witness ID, source-file hash, normalized-file hash, field path, Unicode code-point offsets, and an exact quotation.
6. The role of each piece of evidence, such as support, challenge, qualification or context.
7. Reasoning, open questions, producer, date, review state and an optional superseded assertion.

The validator checks that each quoted span exists in the cited source-derived record and that the registered hashes match. It rejects a textual-attestation label used to certify a philosophical interpretation. A passed validation proves citation and data integrity, not the truth of an inference.

No numerical confidence score is assigned. A fabricated percentage would hide the separate uncertainties in wording, identity, translation, dating and argument. Those uncertainties remain named in the appropriate fields.

## Three implemented examples

### Shared wording without merged witnesses

The claim **assertion.rv-sv.agni-parallel** links Ṛgveda 6.16.10 with the first two selected Kauthuma Sāmaveda source lines. It cites four exact source spans and describes the pitch and transliteration comparison. The Ṛgvedic and Sāmavedic records retain separate IDs, labels, accents and source provenance.

This establishes a verbal parallel in the selected witnesses. It does not date the relationship, identify borrowing direction or supply Sāmavedic melody.

### A disagreement that remains inspectable

Māṇḍūkya 5 describes the third quarter in relation to deep sleep. Passage 7 denies a predicate used in that description when speaking of the fourth. The repository records the two textual observations separately, then records the interpretive inference that the fourth cannot simply be equated with the ordinary deep-sleep description.

A project-generated candidate asserting that ordinary dreamless blankness is sufficient to identify the fourth is marked rejected as an explanation of these passages. It is not attributed to the user or a named school. It remains visible with the counter-evidence. A more sophisticated interpretation can be added as a new claim rather than erasing the disagreement.

The underlying primary witness is [the GRETIL Māṇḍūkya text](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/mand_upu.htm). The project's entire narrative study and its unresolved questions remain in [the study packet](../notes/upanishads/mandukya.md).

### A shared word whose meaning stays open

The brahman comparison links the ritual setting of Ṛgveda 1.3.5 with Māṇḍūkya 2. The lexical interpretation of the Rigvedic occurrence is provisional. The Māṇḍūkya record separately reports its self-brahman equation. A further record keeps their semantic relationship under review.

This prevents the presence of the same lemma from turning into an unsupported claim that every occurrence expresses one fully developed doctrine. Historical continuity can be argued from a wider sequence of evidence later.

## Enrichment and revision process

1. **Register the source.** Record an edition, source location, provenance, rights and exact acquired version. Add another witness instead of overwriting an earlier one. Material available only for reference remains a linked source with its access and reuse limits.
2. **Resolve identity and extent.** Establish incipit, colophon, boundaries and affiliation where possible. Record unresolved identities as unresolved. A catalogue title is a discovery lead.
3. **Preserve and segment.** Keep accents, original script and editorial matter. Add explicit source partitions and stable passage IDs. Keep an incomplete segmentation in the source-view layer.
4. **Study in context.** Produce a rendering and word analysis with alternatives. Attribute each traditional or scholarly interpretation to its own source. A later interpretation does not change the earlier passage.
5. **Add claims and comparisons.** Cite exact supporting and challenging evidence. State the relation type, scope and reasoning. A contradiction needs comparable meanings, referents and contexts before it is classified as a contradiction.
6. **Revise explicitly.** Create a new assertion when its meaning changes, link the earlier assertion through supersession, and explain the reason. Source revisions trigger evidence rechecking. Earlier statements and their provenance remain recoverable through version control.
7. **Rebuild and validate.** Regenerate derived records and the search index, run the integrity gates, and review material differences. Leave the snapshot local for supervisor review. Commit or publish only when authorized.

For observations and scientific research, extend the source registry with the paper or dataset, measurement protocol, date, participant or setting scope, analysis method, uncertainty and relevant replication. The empirical-observation assertion type already requires measurement provenance. A general external-evidence adapter is future work. Current assertions cite corpus passages, and no scientific finding is inferred from them.

A report of a personal experience can be preserved as that person's observation. Its interpretation, reproducibility and generalization are separate claims. This keeps the collection capable of learning from experience without treating every experience as proof of a cosmology.

## Scope and completion

The Muktikā 108 is one named collection. The extended register tracks further attested titles, likely aliases, composites, fragments and disputed identities. A later title's Vedic affiliation is not automatically evidence of an early composition date. The Vedic audit separately tracks manuscript survival, whole-work acquisition, embedded excerpts, oral performance and thorough study.

Completion of a named witness requires accounted-for source material, contextual translation, word or segmentation-unit analysis, explicit unresolved entries, relevant comparisons and separately tracked review. A parser succeeding, a source-view page appearing, or another AI pass running does not satisfy all those requirements.

Current human-review count remains zero. The map includes the [sleep and food comparisons](../notes/research/001-after-stillness.md), [a follow-up on friendship](../notes/research/002-hunger-and-friendship.md), [a comparison of claims to knowledge](../notes/research/003-what-can-we-know.md) and [a disagreement about origins](../notes/research/004-being-and-nonbeing.md). [The seed and salt study](../notes/research/005-seed-and-salt.md) links each occurrence of a refrain to the response that follows it. [The study of guidance](../notes/research/006-trusting-a-teacher.md) connects the same bedside question in two different accounts. [Nārada’s request](../notes/research/007-what-narada-knew.md) separates what a student reports himself, what he has heard and what the narrator says at the end. [Indra’s objection](../notes/research/008-indra-and-deep-sleep.md) contrasts losing recognition with having no second object. [Maitreyī’s objection](../notes/research/009-can-the-knower-be-known.md) separates the question of knowing the knower from the claim of imperishability. [The study of departure](../notes/research/010-what-follows-us.md) distinguishes a continuing subject, prior experience and accessible memory. [Nachiketa’s choice](../notes/research/011-nachiketas-choice.md) connects a repeated verb with a contrast between seeking and knowing. Run `python3 scripts/validate_knowledge.py` for current entity, claim, span and relation totals. It demonstrates the method on actual passages. It is not a comprehensive semantic map of the acquired corpus.

## Standards informing the design

- [W3C PROV-DM](https://www.w3.org/TR/prov-dm/) distinguishes entities, activities, agents, derivation, revision and attribution. The project uses these distinctions without claiming complete PROV serialization.
- [TEI critical apparatus guidelines](https://www.tei-c.org/release/doc/tei-p5-doc/en/html/TC.html) distinguish witnesses, variant readings and editorial intervention. Existing TEI sources are preserved. A full project-authored apparatus export is future work.
- [SQLite appropriate uses](https://www.sqlite.org/whentouse.html) supports the choice of an embedded, local query index. The architectural decision to keep versioned source files authoritative is this project's design.
- [The University of Zurich Paippalāda edition method](https://www.atharvavedapaippalada.uzh.ch/en/about.html) offers a relevant scholarly example of manuscript comparison, explicit editorial choices, parallels, translation and commentary remaining distinguishable.
