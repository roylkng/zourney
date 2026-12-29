# Source check: Māṇḍūkya Upaniṣad — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/mandukya-upanishad`
- **Work ID:** `mandukya-upanishad`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL alt witness was verified complete (12 Upaniṣad passages interleaved with 29 Kārikā verses). No register edit was needed.

## Witness audited

`gretil-mandukya-samuels` (GRETIL TEI,
`sa_mANDUkyopaniSad-alt.xml`).

## Inspection (local XML)

- **Opening:** `Śāntipāṭaḥ` heading, the bhadrāṁ karṇebhiḥ
  and svasti praśasti blocks, `oṃ śāntiḥ | śāntiḥ | śāntiḥ
  ||`, the pūrṇam-ādiḥ prelude, and a second śānti — then
  "Māṇḍūkya Upaniṣad" and Verse 1 (`oṃ ity etad akṣaram
  idaṃ sarvaṃ…`).
- **Body:** twelve Upaniṣad passages (Verses 1–12, in
  `<p>` and `<lg>` blocks across differently nested TEI
  structure) interleaved under explicit alternating
  "Māṇḍūkya Upaniṣad" / "Māṇḍūkya Kārikā" headings with
  twenty-nine Gauḍapāda Kārikā verses (Verse 1–29).
  Verse 12 (`amātraś caturtho 'vyavahāryaḥ…`) is present
  in its own "Māṇḍūkya Upaniṣad" block.
- **Terminal matter:** the final block is Kārikā Verse 29
  (`amātro 'nantamātraś ca dvaitasyopaśamaḥ śivaḥ |
  oṅkāro vidito yena sa munirnetaro janaḥ ||`).
- **Mixed layer:** the Gauḍapāda Kārikā commentary is
  interleaved with the primary text under explicit
  headings; only the twelve Upaniṣad passages are primary
  text, as the register records.

## Omitted / duplicate layers

- No missing Upaniṣad passages or Kārikā verses relative
  to the expected 12 + 29 structure.
- The Kārikā layer is a commentary, not primary text; it
  must not be counted as Upaniṣad extent.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the alt witness's nesting is a
transcription artifact of the underlying edition (pending,
not an extent defect). Next concrete action: supervisor to
accept this verification; no import is implied by this
audit.
