# Source check: GRETIL Padapāṭha RV 9.97 mislabel

> **On hold.** Read the [supervisor’s corrections](2026-12-29-supervisor-review.md) before using this historical submission. Its findings have no approval.

- **Date:** 2026-12-27
- **Task ID:** `defect/gretil-rvpp-verse-9-97-mislabel`
- **Work ID:** `rigveda-samhita-sakala`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** The preserved GRETIL Padapāṭha file for Mandala 9 labels two different verses both as RV_9,97.36 and carries no label RV_9,97.35. Do not align RV 9.97 by line number or label alone. Resolve by explicit passage identifier with the divergence declared. Vendor bytes are not corrected.
- **Outcome:** **submitted** — mislabel verified and mechanism established from the preserved vendor files: the padapāṭha omits the introductory Saṃhitā verse 97.1, shifting every subsequent label by one, and additionally duplicates the 97.36 marker. No vendor bytes were altered.

## Prior state

`data/missing-items-register.json` already records this defect as `found_and_measured` (discovered by `scripts/audit_gretil_rigveda_witnesses.py`): 1,108 verse markers, 1,107 distinct identifiers; `097.36` duplicated, `097.35` absent.

## Verification (preserved vendor files)

| File | Markers | Hymn 97 |
|---|---|---|
| `corpus/vendor/gretil/rigveda/rvpp_09u.htm` (Padapāṭha) | 1,108 total, 1,107 distinct | 58 markers labelled 1–58, with **36 twice and 35 absent** |
| `corpus/vendor/gretil/rigveda/rv_hn09u.htm` (Saṃhitā) | — | 58 verses, 97.1–97.58, all present |

Alignment by wording (first pada of each verse):

- Saṃhitā **97.1** (`asya preṣā hemanā pūyamāno devo devebhiḥ …`) has **no counterpart** in the padapāṭha file; the padapāṭha starts at `bhadrā vastrā samanyā …` (= Saṃhitā 97.2, labelled 97.1).
- From there the padapāṭha labels run one behind the Saṃhitā: label 97.32 = Saṃhitā 97.33 (`divyaḥ suparṇo …`), label 97.33 = Saṃhitā 97.34 (`tisro vāca …`), label 97.34 = Saṃhitā 97.35 (`somaṃ gāvaḥ dhenavo vāvaśānāḥ …`).
- The marker `RV_9,97.36` occurs **twice**: first with Saṃhitā 97.36 (`evā naḥ soma pariṣicyamāna …`), then again with Saṃhitā 97.37 (`ā jāgṛvir vipra ṛtā matīnām …`); the next marker, 97.37, carries Saṃhitā 97.38.
- At the end, padapāṭha label 97.57 = Saṃhitā 97.58 (`tvayā vayam pavamānena …`), and label 97.58 carries Saṃhitā 98.1 (`abhi no vājasātamaṃ …`, headed `(RV_9,98)` in the file).

So the "missing 35" is the visible symptom of two faults: the omitted introductory verse shifts all labels by one, and the duplicated 36 marker absorbs the label 35 from the sequence. The Saṃhitā witness is the non-defective side for numbering.

## Change submitted

None to vendor bytes or to the register (the defect entry already records the measured state). This report and the `submitted` attempt are the submission, with the mechanism added for the Mandala 9 reading: align padapāṭha verses to the Saṃhitā by wording, declare the −1 shift and the duplicate 36 marker, and do not renumber the vendor file.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Verification only. |
| Structured records, scan views, English records | unchanged | unchanged | No import. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty

Whether the omitted introductory verse and the duplicate marker originate in the GRETIL transcription or in the underlying printed padapāṭha cannot be decided from the vendor files alone; a printed padapāṭha witness would be needed. The mechanism above describes the preserved files only.

## Next step

Supervisor review of the submitted verification. When Mandala 9 is read, resolve RV 9.97 by explicit passage identifier (Saṃhitā numbering) with the divergence declared; do not align by line number or by label alone.
