# Source check: Praśna Upaniṣad — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/prasna-upanishad`
- **Work ID:** `prasna-upanishad`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — both witness families were verified complete (67 primary verses, 1.1–6.8, six praśnas). No register edit was needed.

## Witnesses audited

- `gretil-prasna` (GRETIL TEI, Praśnopaniṣad with the
  commentary ascribed to Śaṃkara).
- Six Wikisource question pages (`wikisource-prasna-q1` …
  `q6`, oldids 338887, 216341–216343, 371943, 216345),
  captured in `upanishads-batch-10.json`.

## Inspection (local XML/JSON)

- **Opening:** GRETIL begins at `PrUp_1.1`; Wikisource
  Q1 (`प्रथमः प्रश्नः`) opens with the work heading and the
  six questioners approaching Pippalada.
- **Body:** GRETIL carries 67 distinct `PrUp_` markers in
  order, `PrUp_1.1` through `PrUp_6.8`. The six Wikisource
  pages close at verses 16, 13, 12, 11, 7 and 8
  respectively, each with its `इति प्रश्नोपनिषदि … प्रश्नः ॥`
  colophon — consistent with the GRETIL numbering.
- **Terminal matter:** both families end at verse 6.8
  (`ते तमर्चयन्तस्त्वं हि नः पिता… नमः परमऋषिभ्यो नमः
  परमऋषिभ्यः ॥`), followed by the śvasti prayer and
  `ॐ शान्तिः शान्तिः शान्तिः ॥`. The GRETIL file then
  closes with `iti ṣaṣṭhaḥ praśnaḥ / iti
  praśnopaniṣatsamāptā`. (The "utthiṣṭhata jāgrata" verse
  belongs to the Chāndogya Upaniṣad, not the Praśna; its
  absence here is not an omission.)
- **Mixed layers:** the GRETIL witness interleaves Śaṃkara
  commentary (`PrUpBh_` blocks) with primary verses; the
  Wikisource pages are primary-text community transcriptions.
  The known PrUp_2.9 primary/commentary boundary flag and
  the Q3 missing numeral 4 remain as registered — separate
  boundary issues, not extent gaps.

## Omitted / duplicate layers

- No missing praśnas or verses in either family.
- The two families are parallel witnesses of the same
  primary text (commentary-bearing TEI vs primary-text
  pages), not independent recensions.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the PrUp_2.9 boundary question and Q3's missing
numeral 4 (already flagged in the register). Next concrete
action: supervisor to accept this verification; no import is
implied by this audit.
