# Storage and the modular reader

The local reader loads a small catalogue and the selected source record. It does not embed the corpus in an HTML file. The archive remains ordinary versioned files. A disposable SQLite database provides navigation, cross-corpus search, and evidence links.

## Start

From the repository root:

```sh
python scripts/serve.py
```

Open <http://127.0.0.1:8000/>. Python creates the index when it is missing or its canonical inputs have changed. The server binds to a loopback address and accepts read requests only. It does not require an account, a database service, a package installation, an internet connection, or a language model. External source-reference links remain available when an internet connection is present.

The supported project workflow uses Python 3.10 or newer with its standard `sqlite3` module. FTS5 is used when the local SQLite build provides it. A literal substring fallback works without FTS5. The page uses plain JavaScript and CSS with system fonts.

Useful commands:

```sh
python scripts/build_store.py
python scripts/validate_store.py
python scripts/serve.py --port 8080
python scripts/serve.py --rebuild
python scripts/serve.py --no-build
```

`--no-build` refuses a missing or stale index. An explicit index path is supported by `build_store.py --output PATH`, `serve.py --db PATH`, and `validate_store.py --db PATH`. `build_store.py --no-fts --output PATH` exercises portability to SQLite builds without full-text search.

The project's normal build and validation commands also integrate this layer. The prior single-file reader can be generated explicitly with `python scripts/build.py --standalone`, followed by `python scripts/validate.py --standalone`. The optional output is `build/collection.html`. This legacy export contains the structured corpus and its earlier reading interface. Whole-source views, source-token ledgers and the new knowledge interface are available in the modular reader.

## What is canonical

| Layer | Versioned records | What it establishes |
| --- | --- | --- |
| Acquired witnesses | `corpus/vendor/`, `data/source-register.json` | Exact acquired bytes, source identity, edition information, pinned revisions, checksums, attribution and source-specific reuse terms |
| Structured text | `corpus/normalized/*.jsonl` | Stable source-record IDs, preserved source strings, explicit boundaries and normalization provenance |
| Whole-source views | `corpus/source-views/*.jsonl` | Inspectable source material whose complete primary-text segmentation is still pending. Primary, mixed and unresolved scope are labelled |
| Word studies | `data/readings/*.json`, corresponding `notes/` | Original provisional project translations, word accounting, morphology, alternatives, references and unresolved questions |
| Narrative studies | `data/narrative-readings/*.json`, corresponding `notes/` | Passage explanations that do not claim complete word accounting |
| Source-token ledgers | `data/word-ledgers/*.json`, corresponding `notes/` | Exact graphic-token spans and character partitions linked to provisional grammatical components. Their counts stay separate from Rigveda Padapāṭha units |
| Knowledge records | `data/knowledge/entities.json`, `assertions.jsonl`, `relations.jsonl` | Scoped statements, typed evidence, provenance, reasoning and revision relations |
| Derived query index | `build/library.sqlite3` | Fast navigation and search over the layers above. This file is replaceable |
| Reader | `web/library/`, `scripts/serve.py` | A view over the derived index, with no mutating API |

```mermaid
flowchart TD
  A["Witness snapshots and source register"] --> B["Structured records and separate source views"]
  B --> C["Project studies and evidence assertions"]
  A --> D["Rebuildable SQLite index"]
  B --> D
  C --> D
  D --> E["Bounded local API and reader"]
```

Changes belong in the appropriate canonical layer. Correcting an interpretation does not change a source snapshot. Adding a source view does not create structured passages or reading progress. A new assertion can cite existing passages without modifying their wording. The store can be deleted and rebuilt without losing any study or claim.

## SQLite design

Every canonical object stored in the index retains its complete `record_json`. Columns used for filtering and sorting are projections. They do not replace fields that a source-specific importer has preserved.

| Table | Indexed purpose | Preserved context |
| --- | --- | --- |
| `metadata` | Schema version, counts, FTS availability, input fingerprint | Canonical input paths, SHA-256 hashes and byte sizes |
| `works` | Catalogue order, family and distinct coverage counts | Entire original catalogue record |
| `sources` | Registered source IDs and status | Entire source-register record, including rights and witness qualifications |
| `work_sources` | Many-to-many work/source associations | Explicit catalogue configuration, source work IDs and actual record associations |
| `passages` | Stable ID, work/source ID, source order and reference | Entire normalized record, canonical JSONL path and exact line number |
| `reading_documents` | Packet identity, kind and note location | Entire original study packet, including its sources and method |
| `readings` | Passage translation, status and exact accounting counts | Entire canonical word-study record |
| `narrative_readings` | Passage translation and status | Entire canonical narrative record, outside word-study counts |
| `word_ledgers` | Passage, source graphic-token, analysis-group and teaching-component counts | Entire canonical source-token ledger. A passage can retain both a narrative study and a token ledger |
| `source_views` | Work, source, view type and order | Entire canonical source-view record, with exact source spans and warnings |
| `search_documents`, `passage_fts` | Derived search strings and FTS index | Links to original passage/view IDs. Display strings are taken from the originals |
| `knowledge_entities` | Stable concept/entity IDs | Description, aliases and work scope |
| `assertions` | Entity, assertion type and status | Complete statement, scope, evidence, reasoning, producer and review state |
| `assertion_evidence` | Passage-to-assertion lookup | Exact quoted field, code-point span, source identity, snapshot hash and relationship |
| `assertion_relations` | Typed links between assertions | Rationale, evidence IDs, status and producer |

Foreign keys are enforced. A missing passage, work, source, entity or target assertion causes a failed build. The builder creates a temporary database, validates its foreign keys, rechecks the input fingerprint and atomically replaces the prior index only after success. A failed build leaves the last valid index intact.

Input order is deterministic. Passage ordering follows canonical JSONL file order and line order, grouped by work. These storage units retain their source-defined meaning. A record might be a verse, a numbered prose passage, a smaller source line or a whole text block. The index does not invent missing divisions or claim these are interchangeable verse counts.

The database is a query index, not an archive-compression format. It contains original record JSON, display projections and search structures, so it can be larger than normalized JSONL. That disk cost buys indexed queries. Browser payload is bounded independently of total corpus size. Full snapshots remain outside the initial page.

### Acquisition and study counts

The index computes counts from the canonical records, including per-work counts. It does not trust a previous generated HTML payload or promote a source because it appears in a catalogue.

- `structured_passages` counts normalized source records only.
- `source_views` counts the separate whole-source layer only. Every view must explicitly state `counts_as_structured_passage: false` and `counts_as_read: false`.
- `word_studies`, `word_entries`, and `source_pada_units` describe different aspects of the word ledger.
- `narrative_studies` is separate from complete word accounting.
- `source_token_studies`, `source_graphic_tokens`, `token_analysis_groups` and `token_teaching_components` measure exact-source ledgers. They do not increase the Rigveda Padapāṭha totals.
- A passage with several study layers remains one source passage. The independently reviewed passage count deduplicates across study layers.
- `independent_reviews` is never inferred from the existence of a parser, a study, an assertion or another AI pass.
- A catalogue record can represent a collection, recension or embedded work. Catalogue counts are not a count of mutually exclusive books.

Full source validation remains the responsibility of the project's complete validation pipeline, including vendor checksums, source reconstruction, identity, imported boundaries and exact assertion spans. Store validation proves that the derived index faithfully represents those canonical inputs. It does not independently certify their philology or historical conclusions.

## Read API

All endpoints are `GET`, with `HEAD` also supported. Responses are UTF-8 JSON. Lists use `items`, `total`, `offset`, `limit` and `has_more`. The ordinary list maximum is 100 records. Work and entity lists allow at most 200. There is no endpoint for executing SQL, uploading files or modifying a record.

| Route | Parameters | Response |
| --- | --- | --- |
| `/api/meta` | None | Counts, schema version, index fingerprint, search policy and next unannotated Rigveda record |
| `/api/works` | `query`, `family`, `available`, `offset`, `limit` | Small work summaries. `available` supports `structured`, `source_view`, `studied`, `acquired`, `catalogued` |
| `/api/works/{id}` | Stable work ID | Complete catalogue record, distinct coverage counts and linked source-register records |
| `/api/passages` | Required `work_id`, optional `study`, `offset`, `limit` | Bounded passage summaries. `study` supports `all`, `word`, `tokens`, `narrative`, `unread` |
| `/api/passages/{id}` | Stable passage ID | Complete source record, independent script/version displays, provenance, sources, project studies and assertions citing it |
| `/api/source-views` | Required `work_id`, `offset`, `limit` | Bounded view summaries, explicitly excluded from structured/read counts |
| `/api/source-views/{id}` | Stable view ID | Entire selected source view, scope type, source qualifications and provenance |
| `/api/search` | Required `q`, optional `work_id`, `kind`, `offset`, `limit` | Matching passage and/or view summaries. `kind` is `all`, `passage` or `source_view` |
| `/api/sources/{id}` | Registered source ID | Complete source-register entry |
| `/api/knowledge` | `offset`, `limit` | Entity records and assertion counts |
| `/api/assertions` | `entity_id`, `status`, `assertion_type`, `offset`, `limit` | Bounded complete assertion records |
| `/api/assertions/{id}` | Stable assertion ID | Selected assertion and its recorded relations |

Example requests:

```text
http://127.0.0.1:8000/api/passages?work_id=rigveda-samhita-sakala&limit=20
http://127.0.0.1:8000/api/passages/rv.01.001.01
http://127.0.0.1:8000/api/search?q=agnim&work_id=rigveda-samhita-sakala
http://127.0.0.1:8000/api/assertions?status=text_attested
```

The server permits only the three UI assets and Markdown files under `notes/`. Source paths and checksums are exposed as provenance, while arbitrary repository file serving is disabled. Paths escaping `notes/` are rejected. SQL values are bound parameters, query operators are not accepted as executable FTS syntax, invalid pagination is rejected, SQLite connections use `mode=ro` plus `query_only`, and mutating HTTP methods return 405. Source and query strings enter the page as text nodes, never as HTML. A same-origin content-security policy and loopback Host check apply.

This is a local reader, not a production internet application. Public multi-user hosting would require a separate deployment, authentication and concurrency design. Python's own [`http.server` documentation](https://docs.python.org/3/library/http.server.html) describes its production limitations.

## Search semantics

Search indexes source text and the existing project study for a passage. It also indexes the separate source-view layer. It does not fabricate an English translation for a passage that has no project translation.

Case and Vedic pitch marks are folded in the search representation only. The acute accent in **ś** is preserved. Long vowels, retroflex consonants, vocalic r/l, anusvāra and visarga are preserved. Original source and display text are never passed through this folding function.

The FTS5 tokenizer keeps combining marks so Devanāgarī vowel signs and virāma are not discarded as token boundaries. `remove_diacritics` is disabled. A query has up to 16 literal terms, combined with AND. Whitespace separates query terms. Each term is quoted before being bound to `MATCH`. FTS operators typed by a user do not become operators. FTS5 uses token matching, while the fallback uses literal substrings, so their hit counts can differ. The API identifies the search mode explicitly.

Search is neither morphological analysis nor a scholarly concordance. It does not equate all sandhi forms, transliterate a query between scripts, restore unresolved source glyphs, or conflate phonemic distinctions for convenience. Those would be additional described layers, with their own tests and provenance.

Official implementation references: [SQLite FTS5](https://www.sqlite.org/fts5.html), [Python sqlite3](https://docs.python.org/3/library/sqlite3.html), and [Python http.server](https://docs.python.org/3/library/http.server.html).

## Reading and evidence interface

The Library view fetches a selected work and a page of twenty source-record summaries. Opening a summary fetches that one record. Its script versions remain separate, with original source accents. Source qualifications, unresolved glyph warnings, source boundaries, revision IDs, hashes, reuse terms and the entire preserved record can be inspected. Word studies expose their original project translation, morphology ledger, source unit mapping, alternative readings and open questions. The source-token ledger adds a grouped analysis of every written source token, with exact character spans available for inspection. Original characters stay separate from teaching forms that undo sandhi or join a source line break. Narrative studies remain explicitly separate, including when both layers refer to the same passage. Full Markdown study notes are linked.

The Knowledge view displays assertion type, status, scope, limits, producer and review state. Exact evidence quotations link back to the cited source passage. Typed relations can be opened for a selected assertion. `text_attested` describes a statement's textual support. It does not turn a metaphysical, historical or empirical interpretation into an established fact about the world. Rejected and superseded records remain inspectable rather than being silently erased.

The HTML, JavaScript and CSS contain no corpus payload. The startup metadata and catalogue are bounded. Source text is loaded only for the selected record. A single source-defined record can itself be long, especially an unsegmented whole-source view. Lazy loading prevents it from burdening users who are reading another work, while preserving its exact recorded boundaries.

The layout adapts to narrow screens. Form controls have visible labels, navigation uses native buttons and links, keyboard focus is visible, source sections use semantic headings, and supplemental material uses native expandable details. Script fonts use local fallbacks. No CDN is required.

## Validation and extension

`validate_store.py` checks every complete canonical record against its database representation, exact canonical path/line provenance, original display strings, ordering, per-work counts, study ledgers, narrative records, assertion/evidence/relation records, foreign keys and SQLite integrity. It also exercises the read-only connection, meaningful corpus searches in both FTS and fallback modes, paging, API detail responses, and phonemic contrast preservation.

Live HTTP checks cover successful GET/HEAD requests, invalid bounds, missing records, rejected write methods, denied traversal and non-loopback Host headers. A startup budget check includes the HTML, CSS, JavaScript, metadata and full bounded catalogue. It rejects a regression above 250 KB. The selected passage's requested text is additional and depends on that record's source-defined size.

The earlier modular-reader checkpoint on 2026-12-13 measured **89,563 response-body bytes** for the static interface, metadata and 159-record catalogue. Including the automatically selected first Rigveda passage, its work information, twenty navigation summaries and its complete study brought the default opening to **125,871 bytes**. These are browser-transfer measurements, not an assertion that the full archive or the SQLite file has been compressed to that size. The default-opening regression ceiling is 500 KB.

That earlier run preserved 44,712 structured source records, 88 separate source views, 60 word studies, 12 narrative studies, four knowledge entities, nine assertions, sixteen evidence links and six assertion relations. The independent-review count remained zero. All complete indexed records were compared with their canonical input. JavaScript syntax and static DOM references/labels were checked. A real rendered-browser check could not be completed in this execution environment: the local Chromium executable was absent, the connected Browser extension lacked an originating context, and the cloud browser could not reach the local server. Responsive rendering and interactive behavior should therefore not be described as visually certified by this checkpoint.

The schema-v2 integration check added all twelve Māṇḍūkya source-token ledgers without changing the existing sixty Rigveda word studies or their 579 Padapāṭha units. It preserved 152 source graphic tokens, 138 analysis groups and 209 teaching components separately from twelve narrative studies. The isolated integration snapshot measured 98,582 initial response-body bytes and 134,932 bytes including the default selected reading. Source acquisitions after this check can change these measurements, and the final validation output remains authoritative. Executed jsdom checks verified the token ledger, simultaneous narrative view, cited work relations, whole-source qualifications, search, request-order handling and exact evidence navigation, with zero JavaScript errors. Rendered pixel layout remains unverified.

The final combined build contains 45,316 structured records and 141 separate source views. Its full index and live API validation passed, with 98,589 response-body bytes for the initial interface, metadata and catalogue, and 134,939 bytes including the default selected reading. See the [final verification record](validation.md) for the complete acquisition and study counts.

To extend the project, add or revise canonical records with the required source evidence and run the normal project validation. The next build recomputes the index. Missing optional knowledge or source-view files produce empty tables, so the same reader works before those layers are populated. Changing the builder itself also invalidates the input fingerprint. The current schema is version 2, adding the separate source-token ledger table and per-work count. Extending the schema requires an explicit schema-version change and a full rebuild. Existing source IDs and assertion IDs should remain stable.
