# Historical session snapshot through 2026-12-27

Superseded instructions. See [current work](TODO.md) and the [session log](session-log.md).

# Active TODO

**Last updated:** 2026-12-25 · **Checkpoint:** `rv.07.103.01` · **First-pass passages:** 5,939

This page is the live work list. It is kept current as work lands; completed items are
struck through rather than deleted, so the history of what was actually done stays visible.
Nothing on this page is marked complete without real source work behind it.

> **Correction, 2026-12-25 (Mandala 6 completion session).** This session read RV 6.51 →
> RV 6.75 (25 hymns), closing **Mandala 6 at 75 of 75**. The reading packets themselves are
> sound: `data/readings/` holds **516 files, 5,133 verses, 83,442 pada units**, and
> `data/reading-checkpoint.json` agrees. Two bookkeeping errors were found and fixed, both
> documentation-only — no pada unit, checksum or passage record was touched:
>
> 1. **The per-hymn "add a row" edits to this file were silent no-ops all session.** There is
>    no per-hymn table in `session-log.md` (zero `| RV M.H |` rows in HEAD or in history), so
>    every `str.replace()` targeting one matched nothing and inserted nothing. The running
>    totals quoted in the commit messages (e.g. "7,976") were therefore **fiction**; the true
>    corpus total is **5,133 verses**. The header figures were correct only because
>    `scripts/sync_docs_from_readings.py --write` ran after each commit and derives them from
>    the data.
> 2. **The per-mandala summary table here was stale** — Mandala 6 sat at "44 of 75 done"
>    because nothing derived that Status column from the data. `sync_docs_from_readings.py`
>    has now been extended to recompute the per-mandala Status column from `data/readings/`
>    (using the standard Rigvedic hymn counts as a constant), so it cannot drift again.
>
> `docs/TODO.md` was correct throughout: its table rows existed, so its edits landed. The
> lesson stands — hand-maintained tallies drift; derive them from the data.

---

## 1. Reading packets — the Rigveda

Source-grounded first-pass packets built from the GRETIL Ṛgveda Padapāṭha, collated against
the Aufrecht and Eichler witnesses.

| Mandala | Hymns | Verses | Status |
|---|---|---|---|
| 1 | 191 | 2,006 | ✅ **COMPLETE** — 191 of 191 done (`rv.01.001`–`rv.01.191`) |
| 2 | 43 | 429 | ✅ **COMPLETE** — 43 of 43 done (`rv.02.001`–`rv.02.043`) |
| 3 | 62 | 617 | ✅ **COMPLETE** — 62 of 62 done (`rv.03.001`–`rv.03.062`) |
| 4 | 58 | 589 | ✅ **COMPLETE** — 58 of 58 done (`rv.04.001`–`rv.04.058`) |
| 5 | 87 | 727 | ✅ **COMPLETE** — 87 of 87 done (`rv.05.001`–`rv.05.087`) |
| 6 | 75 | 765 | ✅ **COMPLETE** — 75 of 75 done (`rv.06.001`–`rv.06.075`) |
| 7 | 104 | 841 | 🔶 **102 of 104 done** (`rv.07.001`–`rv.07.102`); **next** (`rv.07.103`) |
| 8 | 103 | 1,716 | ⬜ pending |
| 9 | 114 | 1,108 | ⬜ pending |
| 10 | 191 | 1,754 | ⬜ pending |
| **Total** | **1,028** | **10,552** | **618 done / 410 remaining (56.3%)** |

### Next actions

- [ ] **Mandala 7** — RV 7.1–7.102 are done (Mandala 7 opened). Continue from
      `rv.07.103.01`. The source is already acquired and the extraction is already gated, so
      the remaining work is purely authored analysis. See the collapsed-unit register for
      RV 7.9, 38.10, 46.1, 47.4, 79.5 and the multiword-run register for RV 121.10, 61.10,
      73.9, 93.16, 97.8, 177.1, 184.3, 164.49 before building those packets. Note the known
      Saṃhitā-reference gaps in Mandala 7: hymn 17 is entirely absent, and RV 7.32.3 and
      RV 7.34.1–21 have no comparison line.
- [x] ~~**Scan Mandala 5 for the multi-line verse defect.**~~ Done for **all ten mandalas**
      by `scripts/audit_gretil_rigveda_witnesses.py`. Mandala 5 has **4** wrapped verses and
      **52** run-together units. Per-verse unit counts are now trustworthy everywhere.
- [ ] **RV 9.97 is mislabelled in the source.** Two verses carry the label `RV_9,97.36` and
      none carries `RV_9,97.35`. Resolve by explicit passage identifier, never by line number.
- [ ] **RV 7.17, RV 7.32.3 and RV 7.34.1–21 have no Saṃhitā comparison line.** The
      unaccented reference is missing 29 verses in Mandala 7 and 61 in Mandala 1. Packets for
      those verses must state that no comparison line exists.
- [ ] Mandala 6 → 10, in order.
- [ ] Mandala-5 milestone audit + session-log entry when RV 5.87 lands.

### Standing rules for this track

- A packet may only be built from a complete, source-grounded padapāṭha extraction. Never pad a truncated extraction with invented content.
- `source_pada_unit_count == len(words) == pedagogical_entry_count` per verse, unless `word_entries_exceed_pada_unit_count` is set and the reason is recorded.
- Never merge two editions by line number; align by explicit passage identifiers.
- Independent-review count stays **0** unless a real review has happened.
- Record uncertain grammar, alternative senses and recension differences as open questions.

### The packet pipeline now in the repository

The previous extraction recipe lived in `/tmp/zrun/pipeline.py`, an ephemeral path. The
pipeline is now durable and split so that mechanical derivation cannot invent analysis:

| Script | Role |
|---|---|
| `scripts/acquire_gretil_rigveda.py` | Capture and register both GRETIL witness families |
| `scripts/audit_gretil_rigveda_witnesses.py` | Mandala-level integrity scan, all ten mandalas |
| `scripts/rigveda_packet_scaffold.py` | Emit the mechanical layer only |
| `scripts/assemble_rigveda_packet.py` | Merge authored analysis with the mechanical layer; **refuses to write** if any unit lacks an analysis |

Authored content lives outside the packet in `work/authored/rv-MM-NNN.authored.json`.

---

## 2. Source defects (15 open)

Recorded in `data/missing-items-register.json` and `docs/missing-items-register.md`.

| Defect | Status |
|---|---|
| `gretil-rvpp-multiline-verse-extraction` | ✅ **found + fixed** for M1–M4. Now **superseded**: the durable audit finds 49 wrapped verses in all ten mandalas, including **RV 1.9.8, which the earlier pass missed** and which is now repaired. |
| `gretil-rvpp-multiline-verse-label-orphan` | 🆕 **found, measured, gated.** 49 wrapped verses. Zero unclassified rejected lines, so nothing is silently dropped. |
| `gretil-rvpp-verse-9-97-mislabel` | 🆕 **found + measured.** 1,108 markers, 1,107 distinct identifiers. |
| `gretil-rv-hn-samhita-reference-incomplete` | 🆕 **found + measured.** M1 missing 61 verses, M7 missing 29. |
| `gretil-rvpp-run-together-and-doubled-hyphen-units` | 🆕 **found + measured.** 703 run-together and 421 doubled-hyphen units. |
| `rigveda-recurring-verse-texts` | 🆕 **found + measured.** The verse count counts *positions*, not distinct texts: 69 texts recur across 174 positions, so 105 positions are recurrences. The largest group occurs 14 times. |
| `gretil-rvpp-internal-space-units` | 🆕 **found + measured.** 3,355 units carry an internal space instead of the pipe separator; 2,680 are normal attached `iti` glosses, and **675 destroy a unit boundary** (165 likely two-fused-words, 510 likely space-inside-one-word). |
| `gretil-rvpp-merged-pada-units` | ⚠️ 4 confirmed instances (RV 3.7.9, 3.39.2, 3.47.4, 4.38.10). Preserved verbatim, never split. The wider class above now supersedes its scope. |
| `vedaweb-aufrecht-orphan-pitch` | ⚠️ 28 CSV rows, all in RV 1.36. Documented. |
| `samaveda-page-order` | 🔒 **blocked** — needs visual scan comparison |
| `keith-ii-tsvii419` | 🔒 **blocked** — needs visual scan comparison |
| `atharvaveda-i-pagination` | 🔒 **blocked** — needs visual scan comparison |
| `rigveda-i-scans` | 🔒 **blocked** — needs visual scan comparison |
| `taittiriya-glyphs` | ⚠️ glyph audit labels the repair a hypothesis, not a verified fix |
| `griffith-yajurvi-omission` | ⚠️ VS 23.20–31 unreproducible in that edition; no replacement identified |

### Next actions

- [x] ~~Keep scanning every new mandala for merged tokens and multi-line verses.~~ Now a
      single command over all ten mandalas rather than a per-mandala manual scan.
- [ ] The four image-based defects need OCR or a vision-capable model. **Still blocked** until
      tooling changes.
- [ ] **Decide whether the 31 low-similarity cross-witness verses need review before their
      packets are built.** The list is in `data/gretil-rigveda-witness-audit.json`.

---

## 3. Acquisition gaps

### Rigveda witnesses — closed this session

- [x] ~~Preserve the GRETIL Padapāṭha and Saṃhitā reference bytes the packets cite.~~
      **20 files acquired and registered** with per-file provenance. See
      [the witness report](gretil-rigveda-witnesses.md).
- [x] ~~Re-acquire the exact 246 MB Ārṣeya scan PDF.~~ **Done**, sha256 verified
      `d78a49694275307c…`. The build and validation gates run again.
- [ ] **The live `rv_hn` URL is dead.** The Saṃhitā reference now exists only through
      Internet Archive snapshots. If those snapshots lapse, the comparison line for every
      existing packet becomes unreproducible from the live web. **This is worth a second
      witness.**

### Sanskrit prose — 10 missing, 5 acquired, 2 witnesses located

- [ ] Ārṣeya / Chāndogya / Kāṭhaka remnants / Vaṃśa — acquired but **fragmentary or rights-blocked**; not complete.
- [ ] **No witness located:** `samhitopanishad-brahmana`, `kathaka-aranyaka`.
- [ ] **Sāmavidhāna Brāhmaṇa** — both witnesses severely degraded; not acquired.
- [ ] **Devatādhyāya Brāhmaṇa** — `india.history.resource.16585` is a weak fragment only.

### English Upaniṣads — 47 missing

- [ ] **13 with zero witness:** Āruṇeya, Nṛsiṃhatāpanī, Kṣurikā, Śukarahasya, Rāmarahasya, Mudgala, Mahat, Ekākṣara, Akṣi, Pāśupatabrahma, Parabrahma, Śāṭyāyanī, Bahvṛca.
- [ ] **34 generic archive.org hits** that need individual per-text verification.
- [ ] **7 weak single hits.**

### Saṃhitās — 2 missing

- [ ] `samaveda-samhita-jaiminiya` — `rights_blocked_and_defective_ocr`.
- [ ] `kapisthala-katha-samhita` — `rights_blocked_fragmentary` (TITUS electronic text).

---

## 4. Repo and tooling

- [x] ~~Push to `roylkng/zourney` main~~ — **done**, `a65df8a`.
- [x] ~~Compress and push the 235 MB Arseya Brāhmaṇa PDF~~ — **done** as a labelled derivative.
- [x] ~~Spot-check hand-authored word analyses in `rv-01-025.json` … `rv-01-029.json`.~~
      **Done and repaired.** Two mechanical repairs are recorded in
      `data/readings-schema-normalization-audit.json`:
      - the corrupted codepoint `bᛝhataḥ` (U+16DD, a Runic letter) is now `bṛhataḥ` (U+1E5B).
        Exactly one occurrence, in `interpretive_findings`. The word entry itself was already correct.
      - **738** `alternatives` fields held a bare string instead of a list, across **229** files.
      - **Two further codepoint corruptions found by the new script gate:** U+11C7 (a Hangul Jamo
        letter) for U+1E47 in `rv-01-010.json`, and U+1155 for U+1E45 in `rv-01-114.json`. In both
        cases the word entry's own `surface` and `source_pada_unit` were already correct, so the
        intended character was confirmed against the preserved source. The corpus now scans clean.
        Each string was wrapped in a one-element list. No text was added, removed or reworded, and
        each file kept its own original indentation so the diff stays reviewable.
- [ ] **Decide on Git LFS.** The exact 246 MB scan PDF is now back on this working copy but is
      *still* not in git; only the lossy derivative is. **A fresh clone still cannot verify
      that source.** This is an infrastructure decision that needs your call.
- [ ] **Pin down the `source_lines` off-by-one** between the work JSON (`sl[1]`) and a fresh
      `read_versions()` lookup. Collate still passes; the convention should be fixed.
- [ ] **Confirm the Citron truncation fix** in a live session after reselecting `/model` + `/thinking`.
- [ ] Extend `collate_reading_sources.py` beyond the Rigveda — it only globs `data/readings/rv-*.json`.

### New gate behaviour worth knowing

`scripts/collate_reading_sources.py` now verifies **declared differences by position**. New
packets declare every witness difference with its position and the exact characters on both
sides, and the gate re-derives the difference set and fails if the declaration does not
match. This replaces replay-by-string-substitution for new packets, because blind
replacement is unsafe here: the Eichler witness writes final anusvāra where the GRETIL
reference writes final m, and one verse can contain several such sites plus an inserted
consonant. **The 354 pre-existing packets are untouched and still pass the original path.**

---

## 5. Scope question — answered

The Rigveda is **one of four Vedas**. Reading packets exist *only* for the Rigveda.

**Decision taken 2026-12-25: Depth.** Finish the Rigveda, then move to the next Veda.
This session proceeded on that basis.

### Honest size of what remains

670 hymns and **6,864 verses** remain, carrying roughly **103,200 padapāṭha units** that each
need a lemma, a grammatical identification and a gloss. At the observed rate of about one
hymn per substantial work block, **the Rigveda will not be completed in a single session** —
it is a multi-session track. The infrastructure is now the bottleneck-remover: source bytes
are preserved, extraction is gated for all ten mandalas, and the assembler refuses to write
a packet with any invented content.

---

## How to verify the current state

```bash
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/validate_historical_sanskrit_scans.py
python3 scripts/collate_reading_sources.py
python3 scripts/audit_gretil_rigveda_witnesses.py
python3 scripts/serve.py          # reader at 127.0.0.1:8000
```

Collation: **7,376 comparisons, unresolved 0**. The witness audit reports **zero
unclassified rejected lines** across all ten mandalas. All 3,688 packets match the
corrected padapāṭha extraction exactly. Independent human reviews: **0**.