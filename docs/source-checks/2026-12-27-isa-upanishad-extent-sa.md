# Source check: Īśa Upaniṣad — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/isa-upanishad`
- **Work ID:** `isa-upanishad`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the Kāṇva TEI witness was verified complete (18 primary verses in order, prelude, śānti and colophon). No register edit was needed.

## Witness audited

`gretil-isa-kanva` (GRETIL TEI, Īśopaniṣad / Īśāvāsyopaniṣad,
Kāṇva recension with the commentary ascribed to Śaṃkara,
`sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.xml`).

## Inspection (local XML)

- **Opening:** title `<p>` (Kāṇva recension with Śaṃkara
  commentary), `oṃ`, `tat sad brāhmaṇe namaḥ`,
  `īśāvāsyopaniṣad`, the pūrṇam-ādiḥ prelude (`oṃ pūrṇam adaḥ
  pūrṇam idaṃ…`), then `oṃ śāntiḥ śāntiḥ śāntiḥ /`.
- **Body:** primary verses are `<p>` elements closed by
  `|| IsUp_N` markers. All 18 markers occur in document
  order (IsUp_1 through IsUp_18), one each — the 18-verse
  Kāṇva form (16 ślokas plus the breath/ashes verse 17 and
  the Agni prayer 18). No verse is missing or duplicated.
- **Intervening units / mixed layer:** Śaṃkara's commentary
  is interleaved throughout as `<lg>`/`<l>` blocks (and
  commentary `<p>` elements between verses), plus
  explanatory lead-ins before several verses. Primary text
  and commentary must be kept distinct; the `IsUp_N`
  markers delimit the primary verses.
- **Terminal matter:** commentary closes with the colophon
  `iti śrīmatparamahaṃsaparivrājakācāryasya
  śrīśaṅkarabhagavataḥ kṛtāvīśāvāsyopaniṣadbhāṣyaṃ
  sampūrṇam`.

## Omitted / duplicate layers

- No omissions found in the primary text.
- This is a commentary-bearing witness: the Śaṃkara
  commentary is a mixed layer, not primary text, and the
  file must not be counted as a bare Saṃhitā text.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the Kāṇva 18-verse form should be
aligned verse-by-verse against the Mādhyandina 16-verse
form (pending, not an extent defect). Next concrete action:
supervisor to accept this verification; no import is implied
by this audit.
