# Source check: Śivasaṃkalpa Upaniṣad — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/sivasamkalpa-upanishad`
- **Work ID:** `sivasamkalpa-upanishad`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL Śivasaṃkalpa TEI was verified complete (28 stanza divisions, `ŚSU_1`–`ŚSU_28`, in sequence). No register edit was needed.

## Witness audited

`gretil-sivasamkalpa` (GRETIL Śivasaṃkalpopaniṣad, TEI,
CC-BY-NC-SA-4.0).

## Inspection (local TEI XML)

- **Opening:** the TEI header identifies the work as
  Śivasaṃkalpopaniṣad; stanza `ŚSU_1` opens with
  `ye 'neda 'm bhūta 'm bhu 'vanaṃ bhaviṣya 't pa
  'rigṛhītam amṛ 'tena sa 'rvam…`
- **Body:** 28 stanza divisions `ŚSU_1` through
  `ŚSU_28` occur in document order (56 `<l>`
  elements), with explicit orig/reg choices (312
  `<orig>`, 45 `<reg>` elements) preserved as
  alternative branches.
- **Terminal matter:** stanza `ŚSU_28` closes with
  `ya imaṃ śivasaṃkalpam sadā dhyāya / te
  paramokṣaṃ gamiṣya / tryambakaṃ yajāmahe suga /
  urvārukam iva ba…` (the Tryambaka mantra).

## Omitted / duplicate layers

- The witness has twenty-eight numbered stanzas and
  explicit orig/reg choices; it is not silently
  reduced to the familiar six-stanza selection, and
  alternative TEI branches are not concatenated in
  displayed Sanskrit, as the register records.
- Vājasaneyi 34 parallels could not be checked in
  this audit; no substitution was made.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the 28-stanza numbering matches
other editions' division — pending, not an extent
defect. Next concrete action: supervisor to accept this
verification; no import is implied by this audit.
