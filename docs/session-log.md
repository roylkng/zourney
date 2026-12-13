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

## 2026-12-13 · Vedas and Upaniṣads take priority

The user explicitly prioritized completing the Vedas and Upaniṣads thoroughly before wider Hindu literature. The active scope now includes Saṃhitās, Brāhmaṇas, Āraṇyakas and identified Upaniṣads. Later literature remains catalogued but deferred. The named Muktikā register is a 108-member acquisition and study milestone, not a claim that the whole Upaniṣadic tradition has a closed inventory.

### Source-presence milestone

All 108 named members now have a captured source containing primary Sanskrit wording. Three navigation pages do not count as acquisition. Misleading source links required substantive identity checks: Śāṭyāyanī was missing behind a duplicated Hayagrīva index link, ordinary Mahānārāyaṇa was linked where Tripādvibhūti-Mahānārāyaṇa was required, and a Jābāla text was labelled as the intended Jābāli. The sources now have separate verified identities. Jābāli's actual source is a bounded, explicitly qualified OCR section.

The Upaniṣad expansion adds 126 witness components and 452 normalized source records. All thirteen members of the declared principal selection have primary representations in the reader. Twenty-two Muktikā members have structured representations. Capture of the other sources does not imply successful segmentation, reliable transcription or complete interpretation. Maitrī's three source versions, Nādabindu's different extents and Advayatāraka's mixed commentary remain open source work.

### Four Vedic traditions represented

Five newly normalized witnesses complement the two existing Śākala Rigveda editions:

- Kauthuma Sāmaveda, 3,715 labelled source lines.
- Mādhyandina Vājasaneyi, 1,975 numbered occurrences across forty chapters.
- Taittirīya Saṃhitā, 2,198 primary subdivisions and 726 separately retained recitation metadata blocks.
- Śaunaka Atharvaveda, 773 source hymn or part blocks at 731 hymn addresses.
- Paippalāda Atharvaveda, 7,828 source units across twenty kāṇḍas.

These measurements are source units, not a combined canonical verse total. Paippalāda's independent verifier recovered 154 labelled primary lines outside verse containers. Sāmaveda keeps repeated and malformed labels. Taittirīya has unresolved private-use glyphs in 2,037 primary records. Those records are captured but not certified as fully legible Sanskrit.

The Vedic prose import also adds 15,866 occurrence-preserving records from Kauṣītaki Brāhmaṇa, Tāṇḍya or Pañcaviṃśa Brāhmaṇa, Gopatha Brāhmaṇa and Śāṅkhāyana Āraṇyaka. Repeated labels are never overwritten. Śāṅkhāyana chapters 3–6 are a separately identified Kauṣītaki Upaniṣad parallel.

### Reading progress

Rigveda 1.4–1.6 now add thirty mantras. The cumulative six-hymn study has sixty passages, 583 pedagogical entries and 579 exact source Padapāṭha units. Disputed senses and source spellings remain explicit. Concrete morphology corrections include ṛñjate as third plural in 1.6.9, while its lexical and syntactic alternatives remain open. Source `garbha-tvam āīrire` in 1.6.4 stays one supplied separator unit mapped to two teaching entries.

The corrected source-collation script passes 120 comparisons across both Rigveda witnesses. It preserves ś, ṣ and s. An earlier scratch normalization removed an acute mark too broadly, so the six hymns were checked again with vowel-specific pitch removal. This is a source-comparison correction, not an assertion that the provisional grammar is now independently reviewed.

Māṇḍūkya has a complete narrative first pass across its twelve primary passages. Each has exact selected Sanskrit, an original provisional translation, sentence and compound explanation, and unresolved questions. Its separate narrative data layer appears in the offline reader without increasing the word-accounted total.

The primary text distinguishes deep sleep, described as a mass of cognition in passage 5, from the fourth, where passage 7 explicitly rejects that description. The note also separates the universal claims of passage 6 from descriptions of ordinary experience. The 29 interleaved Kārikā verses and the Śaṅkara-attributed explanations are kept separate. The adṛśyam/adṛṣṭam variant is recorded, not silently resolved.

### Integrated verification and next work

The build, independent corpus gate and targeted reader DOM checks pass. The resulting collection has 158 catalogue records, 121 acquired work identities and 44,712 structured records across 34 work identities. All 64 vendor files match their registered hashes. The 108-member coverage view, the twelve Māṇḍūkya narrative notes and the sixty Rigveda word studies remain distinct. Independent human reviews remain zero.

The next received-order Rigveda passage is `rv.01.007.01`. Further thorough work includes exhaustive Māṇḍūkya word accounting, source and edition checks for the captured Upaniṣads, segmentation of the remaining members, and acquisition and study of the other identified Vedic recensions and prose works. The captured material must not be marked complete merely because source presence is now broad.

The research and artifacts are prepared locally. Automatic approval review rejected publishing the earlier reviewed commit 04bc19a to the GitHub default branch because the continuation instruction did not explicitly authorize that publication. No alternate push route was attempted. Publication remains pending explicit approval.

## 2026-12-13 · Recovery, modular reader and source-accounted Māṇḍūkya

The user subsequently explicitly authorized GitHub publication and asked for a durable structure beyond one HTML file. The continuation recovered the newer local archive at `e34a5b2`, including its uncommitted source views and knowledge model, into the current checkout while preserving the original checkout. The historical publication block above describes the earlier authorization state.

### Archive and reader

Canonical UTF-8 JSON, JSONL, Markdown and exact vendor snapshots remain the archive. A disposable local SQLite index supports the modular reader in `web/library/`, served with `python scripts/serve.py`. Source pages, catalogue qualifications, study layers and exact evidence links are loaded on demand. The approximately 48 MB generated HTML is removed from the tracked head. An optional legacy export can still be built under `build/`.

The knowledge model has four entities, nine assertions, sixteen exact evidence spans and six assertion relations. These are a small starting model, not a complete account of Vedic knowledge. Primary textual claims, interpretations and project hypotheses remain separate and can disagree. The source of truth is the traceable evidence record and its version history, not a forced reconciliation of every tradition.

### Two additional witnesses

The acquired GRETIL Ṛgveda Khilāni witness yields 604 labelled parent records at 588 distinct labels. All repeated occurrences remain separate. The importer also accounts for eighteen unlabelled elements, forty-nine orphan text slots containing 3,733 characters, and 686 formatting slots. Its independent verifier reconstructs all 94,060 characters of the parsed body. The source includes two four-part labels. No segment is discarded merely because it falls outside an expected verse container. These supplements are not presented as a recovered complete Bāṣkala Saṃhitā.

The unaccented Kāṭhaka Saṃhitā witness preserves all fifty-three pages linked by the pinned Sanskrit Wikisource index, comprising forty sthānaka and thirteen Aśvamedha vacana sections. Each page has a pinned revision, source hash, history attribution and exact source partition. The pages are fifty-three whole-source views, not fifty-three mantras and not reading progress. Sthānaka 37 retains an unresolved source annotation template with an explicit warning. The printed edition and transcription accuracy remain unverified.

### Māṇḍūkya source-token study

The new ledger covers all twelve selected primary passages through 152 graphic source tokens, 138 analysis groups and 209 teaching components. Source text, spans, token membership and character partitions are checked against the acquired witness. Grammar and compound analysis remain a separately described teaching layer. The existing twelve narrative studies are retained alongside the token studies, not counted as twelve additional source passages. Independent human review remains zero.

The ledger preserves material distinctions: `brahmāyamātmā` contains `brahma + ayam + ātmā`, the broken source spelling `avyapa deśyam` remains two graphic tokens with a joined teaching analysis, both negations in `nāsyābrahmavitkule` are explained, and passage 11's emphatic particle is distinguished from its separate disjunctive `vā`. Variant readings and uncertain grammatical choices remain open.

### Current coverage and continuation

The combined archive has 159 catalogue identities, 124 identities with acquired primary wording, 45,316 normalized source records across thirty-five identities and 141 whole-source views. All 108 members of the declared Muktikā list have a captured primary witness, while only twenty-two have normalized passages. This is a source-presence milestone, not completion of the Upaniṣads.

Seven of twelve named Saṃhitā targets have acquired wording. The five remaining acquisition targets are Vājasaneyi Kāṇva, Maitrāyaṇī, Kapiṣṭhala-Kaṭha, Sāmaveda Rāṇāyanīya and Sāmaveda Jaiminīya. Brāhmaṇa and Āraṇyaka gaps, source-quality limitations and the unresolved Taittirīya glyphs also remain. The current coverage report is generated from the canonical archive, while earlier source-research findings retain their original date and qualifications.

The Rigveda study remains sixty passages, 583 teaching entries and 579 source Padapāṭha units. Its next received-order passage is `rv.01.007.01`. The new witness captures do not advance that checkpoint. The full build and integrity gate must pass before publication, and the current machine-readable result is retained in `docs/validation-results.json`.

Final review also found that the new coverage updater initially aliased its historical summary to the mutable current summary. The updater now takes an independent deep copy, and the baseline was restored from the unchanged original survival-audit snapshot. Current acquisition updates must not rewrite that baseline.

The corrected final build and full validation gate passed. All 74 vendor files match their registered hashes. The new witness reconstructions, source-token partitions, canonical-to-index comparisons, source search, HTTP read API and generated progress agree. A focused first-run and repeated-run check confirms that refreshing coverage preserves the original historical summary. Full results are recorded in `docs/validation-results.json`; independent philological review and rendered pixel-layout verification remain outside this software gate.

### Publication status

The validated implementation was committed as `d8281fa`. Automatic approval review rejected `git push origin main`. Its reason was that the trusted user-authored instruction available to that review contained only “continue”, and it did not accept the recovered earlier GitHub authorization as authorization for this accumulated public payload. No alternative write route or retry was attempted. The complete archive and validation result remain ready locally. Publication now requires an explicit current-thread approval of the prepared checkpoint to `roylkng/zourney` on `main`.
