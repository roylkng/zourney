# Source check: Keith Part II, TS vii.4.19 (defect)

> **On hold.** Read the [supervisor’s corrections](2026-12-29-supervisor-review.md) before using this historical submission. Its findings have no approval.

- **Date:** 2026-12-27
- **Task ID:** `defect/keith-ii-tsvii419`
- **Work ID:** `taittiriya-samhita`
- **Language:** English (`en`)
- **Assigned scope:** Keith Part II severe OCR corruption; unresolved text loss around TS vii.4.19 (object 333 ends at subpart c, 334 begins at l). Compare actual scan images; do not assert passages present.
- **Outcome:** **submitted** — the loss is a **confirmed print omission** in the 1914 edition, not OCR loss. The register flag was corrected accordingly, awaiting supervisor review.

## Prior state

`ia-keith-taittiriya-1914-v2` (Harvard Oriental Series 19, Part 2: Kāṇḍas IV–VII, 1914) was registered with `material_omissions` kind `unresolved_translation_or_ocr_omission`, verification limit "Actual scan images were not checked in this pass." The defect entry in `data/missing-items-register.json` repeated the unresolved flag.

## Inspection (scan images, not OCR alone)

| Object | Printed page | What the image shows |
|---|---|---|
| 333 | 615 | Header "[—vii. 4. 19". Main text ends at vii.4.19 **c** ("O fair one, clad in fair raiment … in the world of heaven be ye two covered. . . .⁷"). The d/e/f at the top are the tail of vii.4.18. Notes 1–6 follow. |
| 334 | 616 | Header "vii. 4. 19—]". Main text resumes at **l** ("When the deer eateth grain…"), then q, r, s, t, then vii.4.20.a. Notes 7–12 follow, including note 7 ("The next verses are hardly translatable… the queen is reluctant and complains") and note 9 (verses n and o alternately spoken by the Parivrkti wife and the Mahiṣī). |

The two objects are consecutive (615 → 616), so no scan page is missing. Subparts **d–k** of vii.4.19 are not printed. Keith's own notes discuss them, confirming the verses belong to the passage and were dropped in the printed edition. The OCR text layer shows the identical jump, so OCR is not the cause. (Whether Keith omitted them as untranslatable or the printer dropped them cannot be decided from this witness alone; footnote 7's "hardly translatable" remark is the only internal evidence.)

The local DJVU XML was also re-extracted for objects 332–335: obj 332 ends vii.4.18, obj 335 continues vii.4.20 — no intervening page exists.

## Change submitted

`data/source-register.json` (`ia-keith-taittiriya-1914-v2`):

- `coverage.material_omissions[0].kind`: `unresolved_translation_or_ocr_omission` → `confirmed_print_omission`.
- Passages/evidence/verification_limit rewritten to record the image inspection and the d–k print omission; the consequence (do not assert all passages are present) is retained.
- Notes 4 and 5 updated to the confirmed-omission wording.

No source bytes, OCR, or reading records were altered. `docs/english-coverage.md` and `docs/source-plan.md` regenerate from the register.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Defect correction only. |
| Structured records, scan views, English records | unchanged | unchanged | No import. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty

Keith's reason for the omission (deliberate, as "hardly translatable", versus printer's error) is undecidable from this witness. The Sanskrit subparts d–k themselves are not supplied by this source; a Sanskrit witness (e.g. the GRETIL Taittirīya Saṃhitā already registered) would be needed for the text, not this translation.

## Next step

Supervisor review of the submitted register correction. If accepted, the defect leaves the queue as reviewed; no further action on this passage is needed.
