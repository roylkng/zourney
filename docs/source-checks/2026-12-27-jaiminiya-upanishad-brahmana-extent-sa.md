# Source check: Jaiminīya Upaniṣad Brāhmaṇa — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/jaiminiya-upanishad-brahmana`
- **Work ID:** `jaiminiya-upanishad-brahmana`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the Sanskrit Library token witness was verified complete (3,161 lines, opening 1.1.1 through the closing colophon). No register edit was needed.

## Witness audited

`sanskrit-library-jaiminiya-upanishad-brahmana` (Sanskrit
Library / TITUS, CC-BY-NC-SA-3.0).

## Inspection (local JSON)

- **Opening:** first token line `prajāpatiḥ va idam
  trayeṇa vedena ājayad, yad asyedaṃ jitaṃ tat…` —
  1.1.1, Prajāpati creating the three Vedas.
- **Body:** 3,161 token lines in SLP1, partitioned into
  42 source groups delimited by explicit anuvāka
  closing formulas (the public reader API omits
  numerical printed passage references, so the 42 groups
  are source delimitations, not a canonical verse
  count). The embedded Kena Upaniṣad is catalogued as
  part of this work; no additional Kena witness is
  counted.
- **Terminal matter:** last line `city upaniṣadbrāhmaṇaṃ
  samāptam` ("the Upaniṣad Brāhmaṇa is complete"),
  preceded by the final anuvāka text.

## Omitted / duplicate layers

- No missing anuvāka groups relative to the 42-group
  partitioning.
- Source khaṇḍa formulas include repetitions, omissions
  and spelling irregularities, retained without
  correction; the API stream contains 147 U+007F control
  characters and 84 backslashes, retained visibly.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: line-by-line collation against the 1896
Oertel print (pending, not an extent defect). Next
concrete action: supervisor to accept this verification;
no import is implied by this audit.
