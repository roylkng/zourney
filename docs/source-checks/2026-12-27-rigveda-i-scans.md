# Source check: defective Rigveda I scans (Griffith 1896)

- **Date:** 2026-12-27
- **Task ID:** `defect/rigveda-i-scans`
- **Work ID:** `rigveda-samhita-sakala`
- **Language:** English (`en`)
- **Assigned scope:** Defective Rigveda I scans; 1.179 notice lacks translation in Griffith (Wilson supplement covers 1.179 and 1.126.6–7). Repair scans via images.
- **Outcome:** **submitted** — all five page gaps and two duplicates were verified against printed-page labels in the local DJVU XML, with two boundaries confirmed by scan images. The scan stays unpromoted; the Wilson supplement for 1.179 and 1.126.6–7 was already image-verified. No source bytes altered.

## Prior state

`ia-griffith-rigveda-1896-v1-defective` (IGNCA 16311, Griffith Vol. I, Second Edition, 1896) was retained as exact source dumps only: 640 body OBJECTs containing 638 distinct printed pages from an intended 648-page body, with five itemized gaps and two duplicates, plus a mixed-language appendix (objs 659–660). The register note stated source images had not been inspected for every page.

## Inspection

From the registered `16311_djvu.xml` (720 OBJECTs), boundary objects were re-extracted and their printed folios read:

| Gap | Left object (folio) | Right object (folio) | Confirmed by |
|---|---|---|---|
| pp. 4–5 | obj 21 (printed 3, Hymn III opening) | obj 22 (printed 6, Hymn IV v. 2) | OCR + **image n22** |
| pp. 32–33 | obj 49 (printed 31, Hymn XXIV cont.) | obj 50 (printed 34, Hymn XXV v. 21) | OCR |
| pp. 124–125 | obj 139 (printed 123, Hymn XCV end) | obj 140 (printed 126, Hymn XCVII v. 4); obj 141 = printed 127 | OCR + **image n140** |
| pp. 430–431 | obj 443 (printed 429, IV.27) | obj 444 (printed 432, IV.30 v. 6); obj 445 = printed 433 | OCR |
| pp. 614–615 | obj 625 (printed 613, VI.48 v. 2) | obj 626 (printed 616, VI.49); obj 627 = printed 617 | OCR |

Duplicates (already registered): printed 10 at objects 26 and 27; printed 11 at objects 28 and 31. Body ends at OBJECT 658, printed 648 (RV 6.75). Appendix OBJECTS 659–660 print the Latin version of the two stanzas omitted in 1.126 and the mixed English/Latin treatment of 1.179, as already registered.

The two image checks show the printed folios exactly as the OCR boundaries imply (n22 folio "6", Hymn IV v. 2; n140 folio "126", Hymn XCVII v. 4), so the five gaps are physical scan absences, not OCR recognition failures.

## Supplement verification (already registered, reaffirmed)

`ia-wilson-rigveda-1854-v2` (Wilson, second Aṣṭaka, 1854) covers RV 1.122–3.6. Its register notes record visual comparison of printed pages 17–19 and 174–175: RV 1.126.6–7 is English on page 18, and all six verses of RV 1.179 are English on pages 174–175. The Griffith Wikisource witness retains RV 1.179 as a notice without translation and 1.126.6–7 in Latin. No new supplement work was needed; the defect is closed on the scan-integrity question, not on English coverage.

## Change submitted

No register change was required: the five gaps, two duplicates, and the appendix treatment were already itemized accurately, and the image checks confirm them. This report and the `submitted` attempt are the submission. The defective scan remains unpromoted; no page was fabricated, renumbered, deduplicated, or silently restored.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Defect verification only. |
| Structured records, scan views, English records | unchanged | unchanged | No import. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty

The remaining three gap boundaries (32–33, 430–431, 614–615) were confirmed from printed folios in the OCR layer only; their images were not fetched in this pass. The duplicates were likewise confirmed from repeated opening text in OCR, not from images. If a supervisor wants image confirmation for all seven anomalies, fetch n49/n50, n443/n444, n625/n626, n26/n27 and n28/n31.

## Next step

Supervisor review of the submitted verification. If accepted, the defect leaves the queue as reviewed; the defective scan stays audit-only and Wilson remains the English supplement for 1.126.6–7 and 1.179.
