# Zourney working instructions

## Current assignment · sourcing under supervision

On “continue” or `/zourney`, source work takes priority. Read `docs/pi-supervision.md`, `docs/TODO.md` and `docs/source-plan.md` from disk. Run `git status --short --branch`, `python3 scripts/source_plan.py --check` and `python3 scripts/source_plan.py --next`. Check the latest session notes and selected task evidence. Execute one ready assignment, then stop and report. An explicit user assignment takes precedence. `/zourney-status` is read-only.

Follow the source-check template, append a task-specific evidence report and a single attempt in `data/source-attempts.jsonl`, run the full checks in the supervision guide and append to the session log. A worker may submit or report a blocker. Only the supervisor records a review decision or reopens work. Leave local changes for review. Never promote a lead, a commentary-only witness, a different recension, or an English introduction to captured primary or translation credit. Do not change governance, dispatch rules, tests or baselines to make an assignment pass. Re-read these instructions after compaction.

For each acquisition check the relevant source and route in `docs/source-evaluation.md`. Separate catalogue context from candidate links. Identify dependent editions, reprints, OCR and shared translations in the evidence report. Assess availability, textual reliability, independence and reuse individually.

## Active study alongside acquisition

The user has authorized close study and synthesis now, alongside collection. Pi remains the source collector by default. The supervisor leads [the active inquiry](docs/TODO.md#active-study-in-parallel-with-sourcing). A study of a bounded passage does not have to wait for the whole archive. When explicitly assigned study, use the next research question in `docs/TODO.md`. Respect work in progress and coordinate before rebuilding the shared index. Do not run two writers on the archive simultaneously.

Frame each study so people with different beliefs and life histories can examine the same question. Let the texts raise questions of their own. Do not use anyone’s biography as the basis for selecting sources, ordering the programme or deciding what is true. Include the strongest relevant disagreement and explain what would count against our reading. See [the scope of inquiry](docs/research-programme.md#scope-of-inquiry).

The Bhagavad Gītā and Paramahansa Yogananda are optional comparative sources. Distinguish the verse, the translator, Yogananda’s commentary, memoir, tradition-specific practice, and our own inference. Public references are sufficient for comparison. Do not infer a personal initiation history, store private reflections, reconstruct initiation instruction or award acquisition credit for a reference.

## Research procedure

For an explicit synthesis or theory assignment read `docs/research-programme.md`, `docs/research-cases.md` and `docs/knowledge-architecture.md`. Follow the final Pi checklist in the programme. Use one question, a bounded scope and a recorded rival. Keep personal accounts out of shared files unless the contributor explicitly authorizes inclusion. Attribute any approved quotation separately from AI interpretation. Leave unperformed learning tests and independent reviews uncredited. Generated lexical matches, quotations reused across claims and repeated agent agreement cannot establish a theory. Never move a reading checkpoint or consume a sourcing task for synthesis alone.

## Corrective reading rules · only for explicitly assigned reading

These instructions supersede the old "finish the Rigveda" checklist and any cached direction to advance one hymn per run. They apply to Pi sessions, resumed work and other coding agents.

- Pause bulk Rigveda packet generation. On "continue", check `git status --short`, read `docs/TODO.md`, `docs/repository-review-2026-12-27.md` and the current checkpoint. Preserve concurrent edits. Never stage, commit, push or discard another agent's work. Do not replace the session log with the TODO list.
- For source work, continue the Sanskrit and English acquisition priorities below. For reading work, repair existing passages in received order, starting with the first outstanding passage in `data/reading-checkpoint.json`. Keep one coherent passage or short passage group per iteration. The next address without a packet is inventory only.
- Existing `first_pass` labels are historical. Use the evidence requirements in `docs/reading-quality.md`. An unscreened or unfinished entry stays a draft. Never advance a pointer, generate progress by hand, or promote an entry because a script passed. Do not edit the quality policy, tests, or baselines to make your own reading pass.
- Before claiming a repair, show the Sanskrit, previous interpretation, corrected sense, clause structure, evidence and remaining doubts. Check person, number, case, finite verb, negation and referents against the cited passage. Distinguish Padapāṭha editorial markers from spoken Saṃhitā words. A list of glosses is insufficient. Give an exact published comparison and justify important disagreements. If evidence is unavailable, document the gap and leave the passage pending.
- Run `python3 scripts/audit_reading_quality.py`, `python3 scripts/build.py`, `python3 scripts/validate.py`, `python3 scripts/collate_reading_sources.py` and `python3 -m unittest discover -s tests` before reporting success on readings. Stop on a failure, fix its cause and rerun. Report packet inventory, evidence-backed first passes and independent human reviews separately. AI review is never human review.

## Purpose

Build a source-grounded, cumulative study of Hindu textual traditions, beginning with Vedic literature. Preserve the larger inventory while reading passages in their textual, linguistic, ritual, and interpretive contexts.

The user's current priority is thorough coverage of the Vedas and Upaniṣads before expanding into other Hindu literature. Use `data/study-scope.json` and `data/upanishad-scope-108.json` for the named scope. Include Saṃhitās, Brāhmaṇas, Āraṇyakas and identified Upaniṣads, with recensions and partial witnesses explicit. The Muktikā list is a declared 108-member milestone, not a universal closed inventory. Keep the general acquisition of later literature deferred. The targeted comparisons above do not expand the source queue.

Preserve full available Sanskrit and English sources while developing source-linked understanding and the knowledge map. Consult `data/english-coverage.json` for English gaps. Do not substitute more narrative studies for missing source acquisition. Historical OCR, published translations, project interpretations and independent review have separate completion states.

## Source integrity

- Read `README.md`, `data/source-register.json`, and the current reading checkpoint before continuing.
- Preserve acquired source bytes and their provenance. Correct interpretation or transcription in a separate layer, never silently in a vendor file.
- Record edition, recension, source URL, pinned upstream revision, checksums, and source-specific reuse terms for every import.
- Preserve Vedic accents and original script. Treat transliteration, tokenization, and normalization as separately described transformations.
- Do not merge two editions by line number. Retain their own segment labels and align by explicit passage identifiers.
- Check an acquired book's actual title, volume, translation body and terminal pages. Repository metadata can identify the wrong book. An index with every hymn name can still omit translation text. Record missing scan pages, duplicates and passages rendered in another language.
- Published English belongs in `corpus/translations/`. It must not increase primary Sanskrit acquisition, normalized Sanskrit passage counts or project-study completion. Keep translator commentary separate where the source supports an explicit boundary.
- Distinguish primary text, a translator's rendering, a commentator's interpretation, and a project hypothesis.
- Do not infer a scientific prediction from a verbal resemblance. Comparative hypotheses need a stated textual and historical argument.

## Coverage and reading

- Importing or indexing a passage does not mean it has been read, translated, understood, or independently checked.
- Track acquired passages, first-pass readings, word annotations, unresolved readings, and independent review separately.
- Record uncertain grammar, alternative senses, disputed translations, and recension differences as open questions.
- Treat the catalogue as extensible. There is no known single closed inventory of all Hindu texts and commentaries, and some works survive only partly or through quotations.
- A catalogue row can represent a work, collection, recension, or embedded text. These rows are not a count of disjoint books.
- Preserve `embedded_in`, `affiliated_with`, `recension_of`, and `commentary_on` as different relationships.
- Read continuously within the selected edition. The first hymn in a received order is not thereby the earliest composition.
- Advance the checkpoint only when actual reading notes and word accounting are present. Never automatically mark a corpus as read because a parser succeeded.

## Repository workflow

- Use portable UTF-8 JSON/JSONL and Markdown as the source of truth. The local SQLite database is a disposable query index. `web/library/` and `scripts/serve.py` provide the default reader.
- Keep `data/word-ledgers/` graphic-token counts separate from the Rigveda source Padapāṭha units and from narrative-study counts. Multiple study layers can refer to one passage without becoming additional source passages.
- Run `python3 scripts/build.py` and `python3 scripts/validate.py` after changes to source data or reading records.
- Keep the reader usable offline. The standard-library SQLite index is rebuilt from the archive. Do not add a database service, embeddings, or an LLM dependency merely to browse the collection.
- Use `python3 scripts/serve.py` for the default reader. The optional `python3 scripts/build.py --standalone` writes a legacy snapshot to `build/collection.html`. Never restore the old large generated HTML as the canonical archive.
- Validate source counts, stable IDs, lossless source reconstruction, references, and coverage assertions before committing.
- Log substantive new findings and unresolved problems in `docs/session-log.md`.
