# Active TODO

**Last updated:** 2026-12-23 · **Checkpoint:** `rv.05.001.01` · **First-pass passages:** 3,641

This page is the live work list. It is kept current as work lands; completed items are
struck through rather than deleted, so the history of what was actually done stays visible.
Nothing on this page is marked complete without real source work behind it.

---

## 1. Reading packets — the Rigveda

Source-grounded first-pass packets built from the GRETIL Ṛgveda Padapāṭha, collated against
the Aufrecht and Eichler witnesses.

| Mandala | Hymns | Verses | Status |
|---|---|---|---|
| 1 | 191 | 2,006 | ✅ complete |
| 2 | 43 | 429 | ✅ complete |
| 3 | 62 | 617 | ✅ complete |
| 4 | 58 | 589 | ✅ complete |
| 5 | 87 | 727 | ⬜ **next** |
| 6 | 75 | 765 | ⬜ pending |
| 7 | 104 | 841 | ⬜ pending |
| 8 | 103 | 1,716 | ⬜ pending |
| 9 | 114 | 1,108 | ⬜ pending |
| 10 | 191 | 1,754 | ⬜ pending |
| **Total** | **1,028** | **10,552** | **354 done / 674 remaining (34.5%)** |

### Next actions

- [ ] **Mandala 5** — acquire `rvpp_05u.htm` and `rv_hn05u.htm`, then build 87 packets starting at `rv.05.001.01`.
- [ ] **Scan Mandala 5 for the multi-line verse defect before trusting any per-verse unit count.** The extraction recipe is fixed, but the register requires each mandala to be scanned.
- [ ] Mandala 6 → 10, in order.
- [ ] Mandala-5 milestone audit + session-log entry when RV 5.87 lands.

### Standing rules for this track

- A packet may only be built from a complete, source-grounded padapāṭha extraction. Never pad a truncated extraction with invented content.
- `source_pada_unit_count == len(words) == pedagogical_entry_count` per verse, unless `word_entries_exceed_pada_unit_count` is set and the reason is recorded.
- Never merge two editions by line number; align by explicit passage identifiers.
- Independent-review count stays **0** unless a real review has happened.
- Record uncertain grammar, alternative senses and recension differences as open questions.

---

## 2. Source defects (9 open)

Recorded in `data/missing-items-register.json` and `docs/missing-items-register.md`.

| Defect | Status |
|---|---|
| `gretil-rvpp-multiline-verse-extraction` | ✅ **found + fixed**; 20 verses rebuilt across M1 and M4. **Still must be scanned per new mandala.** |
| `gretil-rvpp-merged-pada-units` | ⚠️ 4 confirmed instances (RV 3.7.9, 3.39.2, 3.47.4, 4.38.10). Preserved verbatim, never split. |
| `vedaweb-aufrecht-orphan-pitch` | ⚠️ 28 CSV rows, all in RV 1.36. Documented. |
| `samaveda-page-order` | 🔒 **blocked** — needs visual scan comparison |
| `keith-ii-tsvii419` | 🔒 **blocked** — needs visual scan comparison |
| `atharvaveda-i-pagination` | 🔒 **blocked** — needs visual scan comparison |
| `rigveda-i-scans` | 🔒 **blocked** — needs visual scan comparison |
| `taittiriya-glyphs` | ⚠️ glyph audit labels the repair a hypothesis, not a verified fix |
| `griffith-yajurvi-omission` | ⚠️ VS 23.20–31 unreproducible in that edition; no replacement identified |

### Next actions

- [ ] The four image-based defects need OCR or a vision-capable model. Neither `tesseract` nor `ocrmypdf` is installed, and the current model rejects image input. **Blocked until tooling changes.**
- [ ] Keep scanning every new mandala for merged tokens (word entries > 40 chars) and multi-line verses.

---

## 3. Acquisition gaps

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
- [x] ~~Compress and push the 235 MB Arseya Brāhmaṇa PDF~~ — **done** as a labelled derivative (94 MB, ~186 DPI). See the caveat below.
- [ ] **Decide on Git LFS.** `git-lfs` is installed. The exact 246 MB scan PDF is *not* in git; only a lossy derivative is. If the exact bytes should be versioned, LFS is the route. **This is an infrastructure decision that needs your call.**
- [ ] **Spot-check hand-authored word analyses** in `rv-01-025.json` … `rv-01-029.json`: several entries pass a **string** as the 4th tuple element instead of a **list**; `interpretive_findings` in `rv-01-025.json` has a corrupted codepoint (`bᛝhataḥ`, should be `bṛhataḥ`).
- [ ] **Pin down the `source_lines` off-by-one** between the work JSON (`sl[1]`) and a fresh `read_versions()` lookup. Collate still passes; the convention should be fixed.
- [ ] **Confirm the Citron truncation fix** in a live session after reselecting `/model` + `/thinking`.
- [ ] Extend `collate_reading_sources.py` beyond the Rigveda — it only globs `data/readings/rv-*.json`, and `shatapatha-brahmana-madhyandina` has 19 sources.

### Caveat on the compressed PDF

The exact scan PDF (`source.pdf`, 246,697,263 bytes) **exceeds GitHub's 100 MB per-file limit** and is therefore **not tracked in git**. What is tracked is `source_compressed.pdf` (94 MB), a **lossy derivative** at ~186 DPI, registered with role `derived_compressed_scan_pdf` and its own sha256.

- Page count and geometry are unchanged (380 pages, 484.88 × 740.577 pt).
- The exact bytes remain on the local working copy and are re-acquirable from the recorded URL.
- **A fresh clone will not contain the exact scan.** Do not treat the derivative as the vendor source.

---

## 5. Scope question — needs your decision

The Rigveda is **one of four Vedas**. Reading packets exist *only* for the Rigveda. The Sāmaveda, Yajurveda and Atharvaveda are catalogued and acquired as sources but have **zero** reading packets, as do the Upaniṣads and Brāhmaṇas (159 catalogue works, 135 acquired as sources, none read at packet level).

Two very different plans follow from this:

- **Depth** — finish the Rigveda (674 more hymns), then move to the next Veda.
- **Breadth** — start reading packets in the other Vedas and Upaniṣads now, leaving the Rigveda incomplete.

**Not assumed.** Tell me which you want before the next mandala starts.

---

## How to verify the current state

```bash
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/validate_historical_sanskrit_scans.py
python3 scripts/collate_reading_sources.py
python3 scripts/serve.py          # reader at 127.0.0.1:8000
```

All five currently pass. Collation: **7,282 comparisons, unresolved 0**. Integrity audit:
**3,641 verses checked, 1 divergent** (`rv.01.070.03`, explained by Saṃhitā sandhi joining).