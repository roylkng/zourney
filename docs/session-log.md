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


## 2026-12-13 · Continuation: three hymns and source-boundary recovery

The prior chat described a first pass of Ṛgveda 1.2, but the persisted repository checkpoint at commit 02417a8 contained only 1.1. This continuation reconstructs 1.2 against the named sources and adds 1.3. The repository, generated reader and checkpoint now agree on 30 first-pass mantras, 281 teaching entries and 279 source Padapāṭha units. The next received-order passage is `rv.01.004.01`. All philological records remain provisional and the independent review count remains zero.

Concrete interpretive progress:

- RV 1.2 has three groups of addresses: Vāyu, Indra with Vāyu, and Mitra with Varuṇa. Difficult dhenā, vājinīvasu, niṣkṛta and ṛta readings retain alternatives.
- RV 1.3 has four groups: the Aśvins, Indra, all gods, and Sarasvatī. The neuter plural brahmāṇi is studied as ritual formulations in its local context, before comparison with later Brahman terminology.
- Sarasvatī's speech, thought and flood imagery are preserved without inferring a specific modern river location or a universal-consciousness doctrine from these verses alone.

Collection progress:

- Bṛhadāraṇyaka Kāṇva now has 442 structured source records and Chāndogya 628. Five irregular Chāndogya labels, the unlabelled opening of Bṛhadāraṇyaka 5.13.4, multi-passage blocks and ambiguous repeated/trailing material are explicitly accounted for.
- Nine more GRETIL XML witnesses are acquired with exact hashes and header terms. Taittirīya contributes 51 text-bearing primary nodes and Śvetāśvatara 113 numbered stanzas. Seven other witnesses remain acquired but unsegmented.
- The resulting collection has 13 acquired work records and 11,905 normalized source records. These are edition-level corpus measurements, not reading completion.
- Praśna 2.9 has a concrete wording discrepancy between the acquired primary-marked block and IGNCA's shorter parallel. The suspected commentary conflation is documented. No source was silently corrected.
- Repeated source labels in Kauṣītaki, Pañcaviṃśa and Gopatha are counted and retained in raw source. Future import must preserve occurrences, not overwrite records keyed by repeated labels.

The source-boundary and acquisition audits record exact findings. The source integrity gate and reader checks are documented in `docs/validation.md`. Substantive next work is RV 1.4 with continuing open questions, followed by a justified Praśna separation and occurrence-preserving Brāhmaṇa import. No claim of completing all Hindu texts is made.

Final verification passed after all reading edits: the reproducible build, independent corpus validator, JavaScript syntax check and fifteen DOM interaction assertions. Additional AI cross-reviews found no blocking Sanskrit or source-unit coverage defect in RV 1.2 or 1.3. The dhenā alternatives now distinguish Müller's discussion from Monier-Williams's uncertain speech/voice attribution to Sāyaṇa, whose commentary passage has not been directly verified here. Independent human review remains zero and browser pixel layout remains unverified.
