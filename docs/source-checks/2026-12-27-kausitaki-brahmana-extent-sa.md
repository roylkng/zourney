# Source check: Kauṣītaki Brāhmaṇa — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/kausitaki-brahmana`
- **Work ID:** `kausitaki-brahmana`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL Kauṣītaki witness was verified complete (KB_1.1.1 through the XXX.11 terminal passage). No register edit was needed.

## Witness audited

`gretil-kausitaki-brahmana` (GRETIL TEI,
`sa_kauSItakibrAhmaNa.xml`, Kauṣītakibrāhmaṇa or
Śāṅkhāyanabrāhmaṇa).

## Inspection (local XML)

- **Opening:** body head followed by `KB_1.1.1`
  (`atha kauṣītakibrāhmaṇam asmin vai loka ubhaye deva
  manuṣyā āsuḥ / te devāḥ svargaṃ lokam yanto agnim acuḥ
  / tvam no asya lokasya adhyakṣa edhi iti`) and
  `KB_1.1.2`.
- **Body:** 6,915 body children; 6,916 `xml:id`
  occurrences, 6,835 distinct — 81 duplicate IDs, as the
  register records (an ID-keyed dictionary would silently
  discard different source occurrences; the
  occurrence-preserving import retains them).
- **Terminal matter:** the last body text closes the
  XXX.11 passage (`…param eva etad ahar abhyārabhya
  vasanti iti ha sma āha kauṣītakiḥ`, with the
  `(soma: hotraka.śastrāṇi (tṛtīya savanam))` label) —
  the terminal section of the thirty-book Kauṣītaki
  Brāhmaṇa.

## Omitted / duplicate layers

- No missing books relative to the thirty-book extent.
- Duplicate `xml:id` values are a source feature, not a
  capture defect; the source explicitly says it is not
  proofread, and its dot-separated text is preserved
  rather than mistaken for canonical word segmentation.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the duplicate xml:id values mask any
structural gap (occurrence import retained every labelled
division, as registered). Next concrete action:
supervisor to accept this verification; no import is
implied by this audit.
