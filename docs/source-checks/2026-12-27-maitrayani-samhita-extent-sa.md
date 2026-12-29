# Source check: Maitrāyaṇī Saṃhitā — Sanskrit extent audit

> **On hold.** Read the [supervisor’s corrections](2026-12-29-supervisor-review.md) before using this historical submission. Its findings have no approval.

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/maitrayani-samhita`
- **Work ID:** `maitrayani-samhita`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — both TextGrid witnesses were verified to cover **kāṇḍas 1–4 only**; kāṇḍas 5–7 are absent. An extent note was added to both register entries.

## Witnesses audited

- `textgrid-maitrayani-analytic` (TextGrid 49kjp.0, analytic
  witness with sandhi resolved by commas).
- `textgrid-maitrayani-plain` (TextGrid 49kn5.0, mechanically
  restored plain parallel).

Both derive from Schroeder 1881–1886 through Fushimi/TITUS
and GRETIL.

## Inspection (local XML)

- **Opening:** both files open a single `<div>` with
  `[Page I,1] iṣe tvā subhūtāya vāyavaḥ stha devo vaḥ
  savitā prārpayatu śreṣṭhatamāya karmaṇe…`, marked
  `MS_1,1.1`.
- **Body:** both files contain the same 656 `MS_` section
  references (654 distinct), from `MS_1,1.1` through
  `MS_4,14.18`. Kāṇḍa 1 is present throughout; the last
  reference in both files is `MS_4,14.18`.
- **Terminal matter:** the final text ends at `MS_4,14.18`;
  there is no kāṇḍa 5 material in either file. The
  Maitrāyaṇī Saṃhitā has seven kāṇḍas, so **kāṇḍas 5–7 are
  absent from both witnesses**. The two files are parallel
  transformations of the same partial Schroeder text, not
  independent complete recensions.
- **Mixed layers:** the analytic witness resolves sandhi
  (commas); the plain witness restores it mechanically for
  word search. Both are digital transformations of the
  Schroeder print, with upstream silent corrections and IAST
  normalization (as registered).

## Omitted / duplicate layers

- **Omission (now recorded):** kāṇḍas 5–7 absent from both
  registered witnesses. The earlier register notes did not
  state the partial extent; an extent note was appended to
  both entries.
- **Duplicate layer:** the plain witness is a transformed
  parallel of the analytic witness, not a second source.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Extent note added to two register entries. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: which edition witnesses kāṇḍas 5–7 (the
Maitrāyaṇī Saṃhitā's later kāṇḍas were published by other
hands). Next concrete action: supervisor to accept the
extent notes and decide whether a kāṇḍas 5–7 witness should
be sought as a separate find task.
