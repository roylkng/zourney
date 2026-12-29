# Source check: Sāmaveda page-order defect (Griffith 1907)

- **Date:** 2026-12-27
- **Task ID:** `defect/samaveda-page-order`
- **Work ID:** `samaveda-samhita-ranayaniya`
- **Language:** English (`en`)
- **Assigned scope:** Sāmaveda page-order anomaly; OBJECT 221 unresolved printed-page label retained as null. Resolve via images; do not infer from fixed offset.
- **Outcome:** **submitted** — resolved by image inspection: OBJECT 221 is the unnumbered Book V chapter opener and OBJECT 222 is a blank verso. The upstream metadata's inferred page numbers 210/211 are not printed labels. The register note was corrected accordingly, awaiting supervisor review.

## Prior state

`ia-griffith-samaveda-1907` was registered with a note that OBJECT 221's printed-page label was unresolved (null) and that OCR-empty body objects 91, 129, 222, 251, 279 were excluded from English content counts, with empty OCR not by itself proving a blank page.

## Inspection (scan images)

| Object | Image | Finding |
|---|---|---|
| 219 | n219.jpg (via OCR head) | Printed **208** (IV.ii.14, Agni). |
| 220 | n220.jpg | Printed **209** (folio "209", header "iv ii. 14]"), verses 2–3. |
| 221 | n221.jpg | **BOOK V. CHAPTER I. I. Soma Pavamāna** — chapter opener with **no printed folio**. Text begins "The Maruts with their troop adorn and brighten…". |
| 222 | n222.jpg | **Blank verso** — no text; only show-through from the facing page. OCR layer is empty (0 words), consistent with the image. |
| 223 | OCR head | Printed **212** ("212 THE HYMNS OF [PART] II. II. Soma Pavamana"), continuing the hymn. |

The upstream `page_numbers.json` (confidence 100) infers leaf 221 → "209" (prob 93) and leaf 222 → "210" (confidence null), leaf 223 → "211" — i.e. it shifts by one after the opener. The images show the printed sequence is **209 → unnumbered opener → blank → 212**. The register's null for OBJECT 221 was correct; the metadata inference must not be used as a printed label.

## Change submitted

`data/source-register.json` (`ia-griffith-samaveda-1907`):

- The OCR-empty note now states OBJECT 222 was verified blank by scan image (verso of the chapter opener).
- A new note records the resolved sequence (220 = 209; 221 = unnumbered Book V opener, null retained; 222 = blank verso; 223 = 212) and that the upstream 210/211 inference is not a printed label.

No source bytes, OCR, or reading records were altered. `docs/english-coverage.md` regenerates from the register.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Defect resolution only. |
| Structured records, scan views, English records | unchanged | unchanged | No import. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty

The other four OCR-empty body objects (91, 129, 251, 279) were not image-checked in this pass and remain unclassified. No other change is implied by this resolution.

## Next step

Supervisor review of the submitted register correction. If accepted, the defect leaves the queue as reviewed; the remaining empty-OCR objects can be checked in a follow-up defect task if desired.
