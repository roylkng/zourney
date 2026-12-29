# Source check: Brahmabindu Upaniṣad — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/brahmabindu-upanishad`
- **Work ID:** `brahmabindu-upanishad`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL Brahmabindu TEI was verified complete (22 verse markers, `BrbUp_1`–`BrbUp_22`, in sequence). No register edit was needed.

## Witness audited

`gretil-brahmabindu` (GRETIL Brahmabindūpaniṣad, TEI,
CC-BY-NC-SA-4.0).

## Inspection (local TEI XML)

- **Opening:** the TEI header identifies the work as
  Brahmabindūpaniṣad; the first verse line is
  `mana eva manuṣyāṇāṃ kāraṇaṃ bandhamokṣayoḥ /`
  (the mind alone is the cause of bondage and
  liberation), preceded by `oṃ`.
- **Body:** 22 verse markers `BrbUp_1` through
  `BrbUp_22` occur in document order (45 `<l>`
  elements, markers embedded in the verse lines).
- **Terminal matter:** the last verse line is
  `sarvānugrāhakatvena tad asmy ahaṃ vāsudeva //
  BrbUp_22 //`.

## Omitted / duplicate layers

- The source title is Brahmabindu; no silent identity
  substitution with the Muktikā-list name Amṛtabindu
  is made, as the register records. Their textual
  relationship requires an explicitly documented
  comparison.
- The TEI carries no xml:id attributes; verse identity
  rests on the embedded `BrbUp_` markers.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the 22-verse numbering matches
other editions' division — pending, not an extent
defect. Next concrete action: supervisor to accept this
verification; no import is implied by this audit.
