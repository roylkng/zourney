# Zourney working instructions

## Purpose

Build a source-grounded, cumulative study of Hindu textual traditions, beginning with Vedic literature. Preserve the larger inventory while reading passages in their textual, linguistic, ritual, and interpretive contexts.

The user's current priority is thorough coverage of the Vedas and Upaniṣads before expanding into other Hindu literature. Use `data/study-scope.json` and `data/upanishad-scope-108.json` for the named scope. Include Saṃhitās, Brāhmaṇas, Āraṇyakas and identified Upaniṣads, with recensions and partial witnesses explicit. The Muktikā list is a declared 108-member milestone, not a universal closed inventory. Keep later literature catalogued but defer its acquisition and reading during this milestone.

The immediate phase prioritizes full available Sanskrit and English source collection and preserved dumps, then source-linked understanding and the knowledge map. Consult `data/english-coverage.json` for English gaps. Do not substitute more narrative studies for missing source acquisition. Historical OCR, published translations, project interpretations and independent review have separate completion states.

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
- Run `python scripts/build.py` and `python scripts/validate.py` after changes to source data or reading records.
- Keep the reader usable offline. The standard-library SQLite index is rebuilt from the archive. Do not add a database service, embeddings, or an LLM dependency merely to browse the collection.
- Use `python scripts/serve.py` for the default reader. The optional `python scripts/build.py --standalone` writes a legacy snapshot to `build/collection.html`. Never restore the old large generated HTML as the canonical archive.
- Validate source counts, stable IDs, lossless source reconstruction, references, and coverage assertions before committing.
- Log substantive new findings and unresolved problems in `docs/session-log.md`.
