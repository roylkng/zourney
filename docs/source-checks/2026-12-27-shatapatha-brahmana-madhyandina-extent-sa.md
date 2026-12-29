# Source check: Śatapatha Brāhmaṇa, Mādhyandina — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/shatapatha-brahmana-madhyandina`
- **Work ID:** `shatapatha-brahmana-madhyandina`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — all 14 books were verified present (13 TextGrid books 1–11, 13, 14; Wikisource book 12), with the series terminal at 14.3.2.31. No register edit was needed.

## Witnesses audited

- Thirteen TextGrid/GRETIL book files
  (`textgrid-satapatha-madhyandina-01` … `-11`, `-13`, `-14`).
- Wikisource book 12 (`wikisource-satapatha-madhyandina-12`,
  index revision 267389, 29 pinned brāhmaṇa pages).

## Inspection (local XML/JSON)

### TextGrid books 1–11, 13, 14

Each book opens at its `N.1.1.[1]` reference and runs
continuously to its final paragraph:

- Book 1 opens `1.1.1.[1] vratamupaiṣyan…`; book 10 closes
  with the tradition list ending "brahma svayambhu
  brahmaṇe namaḥ".
- Book 14 opens `14.1.1.[1] om devā ha vai sattraṃ
  niṣeduḥ…` and ends at `14.3.2.31` (`athaitadvai āyureta
  jjyotiḥ praviśati ya etamanu vā brūte bhakṣayati vā
  tasya vratacaryā yā sṛṣṭau`) — the same terminal
  paragraph as Eggeling's English series.

### Wikisource book 12

All 29 brāhmaṇa pages linked through nine chapters are
captured (12.1.1–12.9.3), opening with brāhmaṇa 2
(`१२.१.२ श्रद्धाया वै देवा दीक्षां निरमिमत…`) and
closing at 12.9.3.16 with "इति चतुर्थप्रपाठके पञ्चमं
ब्राह्मणम्॥". The nine chapter indexes contain editorial
summaries only and contribute no primary views.

## Omitted / duplicate layers

- No missing books relative to the expected 14-book
  extent; book 12 is absent from the TextGrid selection
  and supplied by the separate Wikisource witness, as
  registered.
- The TextGrid books are digital transformations with
  mechanically added bracketed numbering and silent
  upstream corrections; the Wikisource pages are
  community transcriptions with separated commentary
  blocks. Neither is a critical edition.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the underlying printed editions behind the
TextGrid books (not identified in their headers). Next
concrete action: supervisor to accept this verification;
no import is implied by this audit.
