# Source check: Kaṭha Upaniṣad — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/katha-upanishad`
- **Work ID:** `katha-upanishad`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL Kaṭha witness was verified complete (119 verse identifiers, 1.1–6.18 in order). No register edit was needed.

## Witness audited

`gretil-katha` (GRETIL TEI, Kaṭha Upaniṣad, `sa_kathopaniSad.xml`;
Sanskrit base: Patrick Olivelle, *The Early Upaniṣads*, 1998,
pp. 374–402, per the source header).

## Inspection (local XML)

- **Opening:** first `<lg>` is verse 1.1 (`uśan ha vai
  vājaśravasaḥ sarvavedasaṃ dadau /` …), marked `KaU_1.1`.
- **Body:** 119 distinct `KaU_` verse identifiers occur in
  document order, from `KaU_1.1` to `KaU_6.18` — the six
  vāḷīs with 29, 25, 17, 15, 15 and 18 verses respectively,
  exactly as the register records. No identifier is missing
  or duplicated.
- **Terminal matter:** last `<lg>` is verse 6.18
  (`mṛtyuproktāṃ naciketo 'tha labdhvā vidyām etāṃ
  yogavidhiṃ ca kṛtsnam …`), marked `KaU_6.18`.
- **Intervening units:** verses are `<lg>` groups of
  `<l>` lines; KaU_2.15 ends in a standalone `<l>` after its
  preceding `<lg>`, as the register notes. The text is a
  bare Sanskrit witness — no commentary or translation is
  mixed in.

## Omitted / duplicate layers

- No omissions relative to the Olivelle-based digital
  witness.
- The header's note that the anusvāra/anunāsika distinction
  was dropped for search normalization stands; the project
  does not reconstruct it.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the Olivelle-based numbering matches
other editions' vāḷī divisions (pending, not an extent
defect). Next concrete action: supervisor to accept this
verification; no import is implied by this audit.
