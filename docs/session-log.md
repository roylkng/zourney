# Session log

## 2026-12-13 · Primary-text foundation

The project begins a systematic Hindu textual collection with Vedic literature as the first reading domain. Earlier cross-disciplinary comparisons remain outside this initial corpus.

This session establishes the catalogue, source register, source-preserving import, offline reader, typed relationships, and a first-pass reading of Ṛgveda 1.1. Exact imported and read counts are generated in `data/progress.json`.

Important distinctions retained:

- Vedas and Upaniṣads are overlapping textual categories.
- The received opening of the Ṛgveda is not identified as the earliest hymn chronologically.
- Edition completeness is tested against that edition, not asserted for all Hindu literature.
- First-pass annotations remain provisional and are not marked independently reviewed.
- Disputed constructions and word senses remain visible in reading records.

Next reading checkpoint: continue from Ṛgveda 1.1 to 1.2 while retaining the explicitly recorded questions from the first hymn. Parallel source work should qualify the earliest prose Upaniṣads and additional Vedic recensions for import.

### Acquisition findings

The first acquisition preserves eleven exact upstream files. VedaWeb supplies two complete numbered Ṛgveda witnesses, each with 10,552 stanza identifiers. GRETIL supplies the Kaṭha, Bṛhadāraṇyaka Kāṇva, and Chāndogya witnesses. Kaṭha is segmented into 119 verified source verses. Bṛhadāraṇyaka and Chāndogya remain at the acquired stage while source boundaries are investigated.

The source checks found specific reasons to preserve edition-level provenance:

- One Eichler TSV row includes two extra fields. They are preserved in the normalization and audit.
- Aufrecht and Eichler have the same stanza identifiers but sometimes use different segment divisions. They are aligned by stanza ID, not physical row.
- Kaṭha 2.15 has a final source fragment outside its preceding verse group. The importer explicitly retains it.
- Chāndogya has three missing primary-text identifiers in the acquired digital witness. This is recorded as an identifier-gap finding, not proof that the corresponding words are absent.
- The inspected DCS Ṛgveda dataset lacks the final numbered stanza. It remains a reference candidate rather than the base witness.

Source-specific rights and integrity hashes are recorded in `data/source-register.json` and `docs/sources-and-rights.md`. No bulk import was made from sources whose reuse permission was not established.

### Verification

The build and independent integrity validator passed. Reader search, navigation, the word-study desk, catalogue filters and graph links passed a DOM execution check. These checks do not establish expert Sanskrit review or browser pixel-layout verification. Details are in `docs/validation.md`.
