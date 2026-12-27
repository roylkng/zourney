# Missing-items register

This is a diagnostic register. Use the [generated plan](source-plan.md) for all active identities, current coverage and dispatch. [Detailed evidence](../data/missing-items-register.json) includes the original searches and 18 defect records in different states. A closed parser defect stays in the audit history.

## A. English Upaniṣads

As of 27 December, 47 named members lack captured English files. The [targeted search](source-acquisition-2026-12-27.md) found [per-title compilation leads](../data/english-upanishad-leads.json) for all 47, including the 13 previously without generic hits. The original edition, wording and reuse evidence require verification. The four existing partial captures retain their gaps.

## B. Sanskrit prose

Seven of ten previously tracked identities now have registered captures of varying extent. Two more have specific scan candidates. Kāṭhaka Āraṇyaka has a preliminary catalogue lead. Compare the [initial audit](samaveda-prose-candidates.md) and the [later imports](source-acquisition-2026-12-27.md).

| Work | Witness found | Acquirability |
|---|---|---|
| Ārṣeya Brāhmaṇa, Kauthuma | **ACQUIRED 2026-12-22** — archive.org Tirupati 1967 edition (ed. Bellikoth Ramachandra Sharma, with Śāyaṇa's Vedārthaprakāśa), CC0-marked | 5 exact files preserved (scan PDF, djvu.xml, scandata, page predictions, metadata), checksums verified. Body OBJECTs 24–291 → 268 whole-source views. Commentary intermixed; OCR uncorrected; extent unverified |
| Chāndogya Brāhmaṇa | **ACQUIRED 2026-12-23** — archive.org item `shadvimsha_brahmana` (Public Domain Mark 1.0), Chāndogya Brāhmaṇa (Samaveda), historical print (undated) | 4 exact files preserved + item metadata, checksums verified. Body OBJECTs 0–37 → 38 whole-source views. **Partial extent** (scan far shorter than catalog ten-chapter description); no legible colophon; identity from internal title only; OCR uncorrected |
| Ṣaḍviṃśa Brāhmaṇa | **ACQUIRED 2026-12-22** — archive.org item `shadvimsha_brahmana` (Public Domain Mark 1.0), Ṣaḍviṃśa Brāhmaṇa (Samaveda) with Śāyaṇa's Vedaprakāśa, historical print (undated) | 4 exact files preserved + item metadata, checksums verified. Body OBJECTs 0–224 → 225 whole-source views. Commentary intermixed; OCR uncorrected; edition undated, editor unstated; extent unverified |
| Sāmavidhāna Brāhmaṇa | Burnell 1873 volume I acquired | 102 scan views. Devanagari text, Roman commentary and severe OCR defects |
| Kāṭhaka Brāhmaṇa, remnants | **ACQUIRED 2026-12-23** — archive.org item `shadvimsha_brahmana` (PD Mark 1.0), 10 source views | **Fragmentary**; identity from noisy internal title (कटठकनब्राह्यणम्); opening matches Kāṭhaka tradition; no colophon; second title uninterpretable |
| Vaṃśa Brāhmaṇa | **ACQUIRED 2026-12-23** — archive.org item `shadvimsha_brahmana` (PD Mark 1.0), 2 source views | **Tiny fragment**; identity from noisy internal title (वजब्राह्यण → वंशब्राह्मणम्); lineage content consistent; no colophon |
| Jaiminīya Ārṣeya Brāhmaṇa | Burnell 1878 acquired | 30 scan views including appendix. Keep the 1967 lead separate |
| Devatādhyāya Brāhmaṇa | Sharma 1983 scan, PDF index 47, and Pandey electronic text | Reuse terms unresolved |
| Saṃhitopaniṣad Brāhmaṇa | Burnell commentary archived. Sharma scan and five electronic sections located | Continuous primary coverage unresolved |
| Kāṭhaka Āraṇyaka | GRETIL KathAr and TITUS KATHARBR | Restricted preliminary sections. Verify access and extent |

## C. Two missing minimum Saṃhitā targets

The additional Āśvalāyana recension also remains in the active sourcing plan.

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

11. **GRETIL Saṃhitā label parsing resolved.** All 90 unsuffixed references are present. See the [corrected audit](gretil-rigveda-witnesses.md).

12. **Padapāṭha boundaries.** Review 441 possible joined units involving *iti* and 421 doubled hyphens against the source.

The original Ārṣeya scan is tracked in Git LFS.

## What this means for completion

Follow the [live schedule](source-plan.md). Original image checks can resolve page labels and clarify damaged OCR. A missing translation needs its own source. For all 47 Muktikā candidates check permissions, attribution and text identity. Search results alone cannot support a claim that a work is lost.
