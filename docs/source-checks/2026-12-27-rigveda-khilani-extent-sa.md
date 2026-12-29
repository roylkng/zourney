# Source check: Ṛgveda Khilāni — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/rigveda-khilani`
- **Work ID:** `rigveda-khilani`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL Khilāni TEI was verified complete (all five adhyāyas, the saṃhitā/araṇya closing, and the Khila-Khila appendix). No register edit was needed.

## Witness audited

`gretil-rigveda-khilani` (GRETIL Ṛgvedakhilāni,
Scheftelowitz edition transcription, pinned
2020-07-31, CC-BY-NC-SA-4.0).

## Inspection (local TEI XML)

- **Opening:** the TEI header identifies the work
  (Ṛgvedakhilāni, data entry by Muneo Tokunaga, TEI
  conversion by Reinhold Grünendahl). The first verse
  line is `samaikṣiṣya.ūrdhva.mahasa.ādityena.sahiyasā./`
- **Body:** 1,314 `<l>` verse lines and 33 `<p>`
  prose elements across seven top-level divisions —
  the transliteration key, the Adhyāya/Anukramaṇī
  sections (II, III, IV, V), the (saṃhitā/araṇya)
  closing, and the Khila-Khila appendix, kept in its
  separate label namespace as the register records.
- **Terminal matter:** the final prose colophon reads
  `ity.ṛgvede.saṃhitā.araṇye.tṛtīyo.adhyāyaḥ./
  iti.śrī.ṛgvede.śākalake.śākhāyām.daśama.maṇḍale.ṛgveda.khila.sahitas.saṃhitā.araṇya.sahitaś.ca.sampūrṇam.samāptam./`

## Omitted / duplicate layers

- Repeated xml:id labels occur in the source and are
  preserved occurrence-specifically; no deduplication
  was performed.
- Unlabelled material (introductions, colophons,
  source annotations including bracketed [3.1]–[3.4])
  is preserved and classified, as the register
  records.
- The TEI editorial declaration reports silent
  correction of apparent errors; this is not a
  diplomatic manuscript transcription.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the Scheftelowitz division matches
other editions' arrangement — pending, not an extent
defect. Next concrete action: supervisor to accept this
verification; no import is implied by this audit.
