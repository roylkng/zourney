# Missing-items register

Gathered 22 December 2026. This register collects **every missing item** across the four gap categories, with evidence-based acquirability status. It gathers the gaps; it does not acquire, complete, or certify any of them. The structured source of truth is [`data/missing-items-register.json`](../data/missing-items-register.json).

## Counting rules

- **Generic archive.org hit counts are a weak signal, not witness certification.** A hit count only shows the title string appears somewhere in some text; it does not establish that the actual Upaniṣad wording, a named translator, an edition, or usable rights are present.
- **Zero hits means no located witness**, not that no witness can exist.
- **Rights-blocked and lost/fragmentary items cannot be completed by acquisition alone.** The project's own reviews already decided two Saṃhitā targets are candidate-only.
- This register adds no acquired passages, no reading records, and no independent reviews.

## Summary

| Category | Missing | Witness located | Notes |
|---|---:|---:|---|
| English Upaniṣads | 47 | 0 certified | 34 have generic hits needing verification; 13 have zero located witness |
| Sanskrit prose (Brāhmaṇa/Āraṇyaka) | 10 | 2 (5 now acquired) | Ārṣeya, Ṣaḍviṃśa, Chāndogya, Kāṭhaka remnants, Vaṃśa **acquired 2026-12-22/23** as source views |
| Saṃhitā | 2 | 0 | Both rights-blocked per project review |
| Source defects | 13 | — | Bounded repair work via images; four added 2026-12-25 by the durable GRETIL audit |

## A. English Upaniṣads (47 missing)

None has a certified clean witness yet. The 34 with generic hits require per-text verification of actual wording, translator, edition and rights. The 13 with zero located hits have no witness found in this search.

**Zero located witness (13):** Āruṇeya, Nṛsiṃhatāpanī, Kṣurikā, Śukarahasya, Rāmarahasya, Mudgala, Mahat, Ekākṣara, Akṣi, Pāśupatabrahma, Parabrahma, Śāṭyāyanī, Bahvṛca.

**Generic hits, highest count first (need verification):** Sītā, Nirvāṇa, Tripādvibhūti-mahānārāyaṇa, Sūrya, Ātmā, Avadhūta, Devī, Tripurā, Gaṇapati, Mahāvākya, Yājñavalkya, Dattātreya (8 each); Darśana (7); Gāruḍa, Sarasvatīrahasya (6); Brahmavidyā, Bhāvanā (5); Saṃnyāsa, Saubhāgyalakṣmī (4); Rāmatāpanī, Sāvitrī, Hayagrīva (3); Advayatāraka, Turīyātītāvadhūta, Annapūrṇā, Kuṇḍikā, Tripurātāpinī (2); Triśikhi-brāhmaṇa, Yogaśikhā, Paramahaṃsaparivrājaka, Akṣamālikā, Avyakta, Kaṭharudra, Prāṇāgnihotra (1 each).

The only multi-text compilation found ("Upanishads [110]", a 921-page user upload carrying Theosophical Publishing House translations) is modern, CC BY-NC-ND, with uncertain underlying-publication status — weak provenance for this project's standards.

## B. Sanskrit prose (10 missing)

| Work | Witness found | Acquirability |
|---|---|---|
| Ārṣeya Brāhmaṇa, Kauthuma | **ACQUIRED 2026-12-22** — archive.org Tirupati 1967 edition (ed. Bellikoth Ramachandra Sharma, with Śāyaṇa's Vedārthaprakāśa), CC0-marked | 5 exact files preserved (scan PDF, djvu.xml, scandata, page predictions, metadata), checksums verified. Body OBJECTs 24–291 → 268 whole-source views. Commentary intermixed; OCR uncorrected; extent unverified |
| Chāndogya Brāhmaṇa | **ACQUIRED 2026-12-23** — archive.org item `shadvimsha_brahmana` (Public Domain Mark 1.0), Chāndogya Brāhmaṇa (Samaveda), historical print (undated) | 4 exact files preserved + item metadata, checksums verified. Body OBJECTs 0–37 → 38 whole-source views. **Partial extent** (scan far shorter than catalog ten-chapter description); no legible colophon; identity from internal title only; OCR uncorrected |
| Ṣaḍviṃśa Brāhmaṇa | **ACQUIRED 2026-12-22** — archive.org item `shadvimsha_brahmana` (Public Domain Mark 1.0), Ṣaḍviṃśa Brāhmaṇa (Samaveda) with Śāyaṇa's Vedaprakāśa, historical print (undated) | 4 exact files preserved + item metadata, checksums verified. Body OBJECTs 0–224 → 225 whole-source views. Commentary intermixed; OCR uncorrected; edition undated, editor unstated; extent unverified |
| Sāmavidhāna Brāhmaṇa | 4 generic hits | Weak; verify (Ranade edition may exist) |
| Kāṭhaka Brāhmaṇa, remnants | **ACQUIRED 2026-12-23** — archive.org item `shadvimsha_brahmana` (PD Mark 1.0), 10 source views | **Fragmentary**; identity from noisy internal title (कटठकनब्राह्यणम्); opening matches Kāṭhaka tradition; no colophon; second title uninterpretable |
| Vaṃśa Brāhmaṇa | **ACQUIRED 2026-12-23** — archive.org item `shadvimsha_brahmana` (PD Mark 1.0), 2 source views | **Tiny fragment**; identity from noisy internal title (वजब्राह्यण → वंशब्राह्मणम्); lineage content consistent; no colophon |
| Jaiminīya Ārṣeya Brāhmaṇa | 4 generic hits | Weak; likely fragmentary |
| Devatādhyāya Brāhmaṇa | 1 weak hit | Likely lost/fragmentary |
| Saṃhitopaniṣad Brāhmaṇa | none | No witness located |
| Kāṭhaka Āraṇyaka | none | No witness located; likely lost |

## C. Saṃhitā (2 missing) — rights-blocked

Both are already decided candidate-only in [`docs/remaining-samhita-source-review.md`](remaining-samhita-source-review.md). They cannot be acquired without a source-specific redistribution grant.

- **Jaiminīya Sāmaveda Saṃhitā** — Raghu Vira DLI scan located; no redistribution license. Caland 1907 is an abbreviated concordance, not primary.
- **Kapiṣṭhala-Kaṭha Saṃhitā** — TITUS electronic text (Raghu Vira 1968) has actual Sanskrit but no bulk-redistribution grant. Fragmentary surviving tradition.

## D. Source defects (13) — bounded repair work

These are resolved through scan images and independent witnesses, not new acquisition:

1. **Keith II around TS vii.4.19** — severe OCR corruption; unresolved text loss.
2. **Atharvaveda I pagination** — some passages only in Latin or referrals.
3. **Sāmaveda page-order anomaly** — OBJECT 221 unresolved printed-page label.
4. **Defective Rigveda I scans** — 1.179 notice lacks translation (Wilson supplement covers 1.179 and 1.126.6–7).
5. **Taittirīya font-specific glyphs** — limit reliable reading.
6. **Griffith's White Yajurveda omission** — 23.20–31 absent.
7. **VedaWeb Aufrecht orphan pitch marks** — 28 rows in `corpus/vendor/vedaweb/rigveda/versions/aufrecht.csv` carry a combining pitch mark (U+0300/U+0301) immediately after whitespace, with no base letter to attach to. All 28 fall in RV 1.36; the Eichler witness has zero equivalent rows across 21,035 rows checked. Once the comparison string is made continuous the orphan re-attaches to the preceding vowel, so deleting the pitch marks from the Aufrecht side reproduces the Eichler reading exactly. This is a vendor-encoding defect, not a textual divergence. Vendor bytes are preserved unmodified; the defect is declared as the class `aufrecht_orphan_pitch_mark` in every affected reading packet and is never silently normalized.
8. **GRETIL padapāṭha merged pada units** — `rvpp_03u.htm` and `rvpp_04u.htm` present some verses as a single token in which the pada units are joined by `ḥḥ` (double visarga, U+0325 U+0325) separators instead of the ` | ` unit separator used everywhere else. Confirmed against the raw source at the character level in four places:
    - **RV 3.7.9** — the whole verse merged into one token (`citrāyaḥ`, `raśmayaḥ`, `su-yāmāḥ`, `devaḥ`, `hotaḥ`, `mandra-taraḥ`, `cikitvān`, `mahaḥ`, `devān`, `rodasī iti`, `ā`, `iha`, `vakṣi` all inside it).
    - **RV 3.39.2** — two forms `vidathe` and `śasyamānā` merged into `vidatheśasyamānā`, with no `ḥḥ` separator.
    - **RV 3.47.4** — seven forms (`anu-madantiḥ`, `viprāḥ`, `pibaḥ`, `indraḥ`, `somam`, `sa-gaṇaḥ`, `marut-bhiḥ`) merged with `ḥḥ` separators.
    - **RV 4.38.10** (`rvpp_04u.htm`) — the token `jyotiṣāḥapaḥḥtatānaḥsahasra-sāḥḥśata-sāḥḥvājīḥarvāḥpṛṇaktuḥmadhvāḥsamḥimāḥvacāṃsi` merges the units that the Saṃhitā (`rv_hn04u.htm`) shows in two segments: `jyotiṣāpas tatāna` in segment a and `sahasrasāḥ śatasā vājy arvā pṛṇaktu madhvā sam imā vacāṃsi` in segment c.

    Each token is preserved verbatim in the reading packet and is **not** split, because splitting would be a transcription correction rather than a source reading. Because unit counts drive the per-verse consistency gate, a merged token collapses many units into one word entry; that is recorded, not reconciled. Every Mandala must be checked for the same defect before its per-verse unit counts are relied on.

9. **GRETIL padapāṭha multi-line verse extraction** — `rvpp_01u.htm` through `rvpp_04u.htm` split some verses across two or more source lines, and only the **last** of those lines carries the `// RV_M,N.V //` marker. An extraction recipe that takes only the marked line silently drops the padapāṭha units on the earlier line(s). A scan of Mandalas 1–4 found **20 affected verses across 18 hymns**:

    | Verse | Units dropped | Units after repair |
    |---|---|---|
    | RV 1.34.6 | 20 | 21 |
    | RV 1.61.6 | 3 | 19 |
    | RV 1.63.3 | 12 | 20 |
    | RV 1.84.3 | 8 | 16 |
    | RV 1.95.5 | 9 | 17 |
    | RV 1.105.7 | 21 | 22 |
    | RV 1.105.8 | 19 | 20 |
    | RV 1.110.8 | 14 | 18 |
    | RV 1.112.18 | 15 | 21 |
    | RV 1.130.7 | 9 | 26 |
    | RV 1.144.6 | 12 | 19 |
    | RV 1.164.48 | 8 | 20 |
    | RV 1.185.4 | 3 | 17 |
    | RV 1.185.5 | 2 | 16 |
    | RV 1.191.2 | 7 | 13 |
    | RV 4.42.3 | 8 | 19 |
    | RV 4.46.1 | 5 | 11 |
    | RV 4.55.6 | 2 | 18 |
    | RV 4.56.2 | 12 | 15 |
    | RV 4.57.4 | 8 | 15 |

    The extraction recipe in `/tmp/zrun/pipeline.py` has been **fixed** to accumulate unmarked padapāṭha lines onto the verse marked on the following line, and all 20 verses have been rebuilt from the complete reading. Each repaired verse carries `padapatha_repair_note` and `padapatha_recovered_units`, and the unaccented Saṃhitā reference confirms the recovered readings.

    **This defect also explains the nine Mandala-1 verses previously reported as DIVERGENT** and attributed to attached `iti`-units. After the repair only **RV 1.70.3** remains divergent, and that one is explained by Saṃhitā sandhi joining (`garbhaḥ ca` → `garbhaś ca`) against separate padapāṭha units — a notation difference, not a lost reading.

    The danger here is that a split verse silently loses units **without tripping the internal count gate**, because both `source_pada_unit_count` and `len(words)` are computed from the same incomplete extraction. Every Mandala must be scanned for the same defect before its per-verse unit counts are relied on.

    **Update 2026-12-25 — superseded by a durable audit.** The extraction recipe above lived in `/tmp/zrun/pipeline.py`, an ephemeral path. It is now `scripts/audit_gretil_rigveda_witnesses.py`, which scans all ten mandalas and writes `data/gretil-rigveda-witness-audit.json`. It finds **49 wrapped verses** (M1 16, M4 5, M5 4, M6 5, M7 6, M8 8, M9 1, M10 4), reproduces all 20 previously recorded instances **and finds RV 1.9.8, which the earlier pass missed.** That verse had been extracted with 10 units; `asme` stands alone on unmarked source line 251, so the corrected extraction has 11. It is repaired and now carries `padapatha_repair_note` and `padapatha_recovered_units`. **All 3,665 packets match the corrected extraction exactly.** The audit also classifies every unmarked non-verse line it refuses to accept and reports **zero unclassified lines** — 2,024 vārga headers, 1,027 hymn headers, 10 document boundaries — so nothing is silently dropped.

10. **GRETIL Padapāṭha RV 9.97 mislabelled** — `rvpp_09u.htm` carries 1,108 verse markers but only 1,107 distinct identifiers. Two different verses are both labelled `RV_9,97.36` and none carries `RV_9,97.35`. The unaccented Saṃhitā reference settles which side is defective: it places `somaṃ gāvo dhenavo vāvaśānāḥ …` at 9.97.35 and `evā naḥ soma pariṣicyamāna …` at 9.97.36. **RV 9.97 must never be aligned by line number or by label alone.** Vendor bytes are preserved unmodified.

11. **GRETIL unaccented Saṃhitā reference incomplete** — the family cited by every existing packet is missing **61 verses in Mandala 1** (1,945 labelled verses against the pinned witness's 2,006) and **29 in Mandala 7** (812 against 841), the latter being the whole of RV 7.17 plus RV 7.32.3 and RV 7.34.1–21. The eight remaining mandalas match exactly. The reference is a study aid, not an authoritative recension, and packets for the absent verses must state that no comparison line exists.

12. **GRETIL Padapāṭha run-together and doubled-hyphen units** — the earlier merged-pada entry (item 8) recorded four instances. The durable audit counts **703 run-together units**, where an attached `iti` gloss is fused with a following pada word (for example `virūpeitivi-rūpe` at RV 5.1.4), and **421 doubled-hyphen units** where a single compound hyphen is expected (for example `go--bhiḥ` at RV 5.1.3, `dame--dame` at RV 5.1.5). All are preserved verbatim and never split, because splitting would be a transcription correction rather than a source reading.

**Also closed on 2026-12-25:** the exact 246 MB Ārṣeya scan PDF was re-acquired from Internet Archive and verified against its recorded sha256 `d78a49694275307c…`. The build and validation gates run again. The Git LFS decision remains open: a fresh clone still cannot verify that source.

## What this means for completion

- **Genuinely completable now:** the 6 source defects (bounded, image-based), and verification-driven acquisition of any English/Sanskrit witness that survives per-text checking. The Ārṣeya Brāhmaṇa was acquired on 2026-12-22 as 268 whole-source views (extent unverified, reading unstarted).
- **Requires rights clearance:** the 2 Saṃhitās and the Ārṣeya/Chāndogya witnesses.
- **Likely not completable by acquisition:** the lost/fragmentary prose works and the 13 zero-witness English Upaniṣads — these should remain recorded gaps, per the project's own scope limits.

No item here is marked acquired, read, or complete.