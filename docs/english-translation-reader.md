# English translations in the reader

Published English translations have their own archive and reader layer. Their section labels, wording, translator, edition, source attribution and qualifications are retained. Capturing a translation does not establish exact alignment with a Sanskrit witness or mark the work as studied.

## Browse and search

Select **Has English translation** in the catalogue availability filter, or choose **Read English translation** on a work that has acquired English sections. The **Browse** selector switches between structured Sanskrit passages, whole-source views and English translations.

Each English section shows its translator, edition title and publication year when supplied. Source warnings remain visible. The complete preserved record and source-register entry remain available under the provenance details. Previous and next links stay within the same work and source edition.

The **English edition or volume** selector lists each indexed witness with its actual source label and record count. The list and pagination stay within the selected edition. Rigveda opens the hymn-scale Wikisource witness at Book I when it is available, with the original scan volumes selectable directly. Other volumes follow the explicit `reader_priority` in the source register, then publication year and source label. This priority controls navigation only and does not rank a translation's quality. Captured files without indexed reader content do not appear as empty choices.

Opening a translation deep link selects that record's exact edition and the correct page within it. Selecting another work resets the edition choice to that work's registered default.

Where an acquired edition separates its commentary from the translated hymn, the reader shows the preserved `commentary_text` under **Translator’s commentary**. It remains distinct from both the translation body and original project studies. Source strings in both sections are rendered as text.

Search includes published translation wording, translator names and edition titles. Choose **English translations only** to restrict results to this layer. English sections do not receive a project study status merely because their text is available.

## Canonical records and derived index

| Item | Representation |
|---|---|
| Canonical English records | `corpus/translations/*.jsonl` |
| Edition identity and captured files | `data/source-register.json` |
| Derived SQLite table | `translations`, in reader schema version 3 |
| Per-work count | `translation_count` |
| Collection counts | `translation_records`, `translation_works` |
| Primary-text acquisition | Excludes translation sources and sources whose coverage explicitly sets `counts_as_acquired_primary` to false |
| Project study and review | Existing Sanskrit passage, word-study, narrative-study and independent-review counts remain separate |

Translation records retain `id`, `work_id`, `source_id`, `language`, `reference`, `text`, `translator`, `edition_title`, `publication_year`, source locations, warnings and any additional capture notes. The reader preserves the complete canonical JSON alongside the indexed columns and records its JSONL file and line number.

The current import layer uses `language: "en"` with `unit_kind: "translation_section"` or `unit_kind: "translation_ocr_page"`. OCR pages retain their transcription warnings and receive an explicit OCR label in the reader. Records explicitly set `counts_as_structured_passage`, `counts_as_read` and `independently_reviewed` to false. Their source-register entries identify `text_type: "translation"` and set `coverage.counts_as_acquired_primary` to false. The builder rejects records that would silently promote captured English wording to project reading or review completion.

An edition can use hymn-scale or chapter-scale sections, or OCR pages. A translation record count is therefore neither a Sanskrit mantra count nor a count of completed translations checked against the Sanskrit.

## Read API

| Route | Result |
|---|---|
| `/api/translations?work_id=WORK_ID&limit=20&offset=0` | Bounded section summaries for a work |
| `/api/translations?work_id=WORK_ID&source_id=SOURCE_ID` | Sections restricted to one registered edition |
| `/api/translations/TRANSLATION_ID` | Exact canonical record, edition attribution, warnings, source provenance and neighbors within that edition |
| `/api/search?q=QUERY&kind=translation` | English translation search |
| `/api/works?available=translation` | Works with indexed English sections |
| `/api/works/WORK_ID` | Work details including ordered `translation_editions`, with actual indexed counts, labels and first-record links |

Deep links use `#translation=TRANSLATION_ID`. Translation detail supplies both the work-wide `ordinal` and the edition-relative `edition_ordinal` used for filtered pagination. Existing Sanskrit passage and whole-source-view links continue to use their own routes.

## Verification

The store validator compares every indexed translation against its complete canonical record and its file location. It checks edition attribution, preserved wording, source identity, section order, separate per-work counts, edition-scoped navigation and pagination, actual edition choices and their registered order, English search in both FTS and substring modes, and live HTTP access.

Focused integration fixtures also cover a work with only an English translation, multiple editions of the same work, literal rendering of source text containing markup, translation search and deep-link navigation. These are source-accounting and reader-behavior checks. They do not certify translation accuracy or completeness against the Sanskrit.
