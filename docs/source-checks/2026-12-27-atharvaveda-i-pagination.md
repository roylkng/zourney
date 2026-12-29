# Source check: Atharvaveda I pagination defect (Griffith 1895)

- **Date:** 2026-12-27
- **Task ID:** `defect/atharvaveda-i-pagination`
- **Work ID:** `atharvaveda-samhita-saunaka`
- **Language:** English (`en`)
- **Assigned scope:** Atharvaveda I pagination limits; some passages only in Latin or referrals. Capture alternative wording with scan-linked correspondence.
- **Outcome:** **submitted** — all seven Latin-only passages are verified present in the appendix with body referrals, scan-linked by object. The register was annotated with the correspondence. No source bytes were altered.

## Prior state

`ia-griffith-atharvaveda-1895-v1` (Harvard Oriental Series, Vol. I: Books I–IX, 1895) was registered with a `translator_english_omission_with_latin_replacement` omission listing AVŚ 1.11.3–6, 4.4 (displayed stanzas 3–8), 6.72, 6.101, 6.138.4–5, 7.35 and 7.90, with appendix objects 489–491. The correspondence between body referrals and appendix renderings had not been checked object by object.

## Inspection (registered files, read from disk)

The local `4712_djvu.xml` (537 OBJECTs) was extracted page by page:

- **Appendix title (obj 488):** "APPENDICES. I Latin version of Hymns and Stanzas omitted in the English Translation. II. Index of Hymns. III. Index of Names, etc."
- **Latin renderings (objs 489–491):**
  - 489: "Book I. 11. 3—6" (Latin, stanzas 3–6), then "Book IV. 4, 3-9" (header reads 3–9; body stops at stanza 8).
  - 490: "Book VI. 72", "Book VI. 101", "Book VI. 138. 4–5".
  - 491: "Book VII. 35", "Book VII. 90" (with a French discussion note by Victor Henry).
- **Body referrals** (English text pointing to the appendix):
  - Obj 33: I.11 stanzas 3–6 "strictly obstetric and not presentable in English: see Appendix."
  - Obj 154: IV.4 "For the six remaining stanzas see Appendix."
  - Obj 302: "HYMN LXXII. See Appendix."
  - Obj 318: "HYMN CI. See Appendix."
  - Obj 340: VI.138 "For stanzas 4 and 5 see Appendix."
  - Obj 360: VII.35 "Stanzas 2 and 3 … See Appendix."
  - Obj 391: VII.90 "For stanza 3 see Appendix."

Every listed passage therefore has both a body referral and a complete Latin rendering in the appendix; the Latin is preserved as Latin and does not fill English coverage. The IV.4 header/body discrepancy (3–9 heading, stanzas through 8 printed) is retained as recorded in the register.

## Change submitted

`data/source-register.json` (`ia-griffith-atharvaveda-1895-v1`): one note appended recording the verified body-referral ↔ appendix correspondence (objects 33, 154, 302, 318, 340, 360, 391 ↔ 489–491). No coverage state, counts, or source bytes changed. `docs/english-coverage.md` regenerates from the register.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Correspondence documentation only. |
| Structured records, scan views, English records | unchanged | unchanged | No import. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty

The Latin renderings are uncorrected OCR; wording-level fidelity to the print was not re-verified against page images in this pass. The IV.4 3–9/8 discrepancy and the appendix's printed pagination (obj 491 header "47") remain as recorded. No other change is implied.

## Next step

Supervisor review of the submitted register annotation. If accepted, the defect leaves the queue as reviewed; the Latin appendix stays flagged as Latin-only, not English coverage.
