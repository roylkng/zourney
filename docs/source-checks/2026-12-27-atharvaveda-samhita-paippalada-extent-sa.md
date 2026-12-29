# Source check: Atharvaveda Saṃhitā, Paippalāda — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/atharvaveda-samhita-paippalada`
- **Work ID:** `atharvaveda-samhita-paippalada`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — the GRETIL Paippalāda witness was verified complete (all 20 kāṇḍas, PS_1–PS_20). No register edit was needed.

## Witness audited

`gretil-atharvaveda-paippalada` (GRETIL TEI,
`sa_paippalAdasaMhitA.xml`, 2020-02-10 version).

## Inspection (local XML)

- **Opening:** body div `type="kāṇḍa" n="1"` (PS_1),
  opening with `śaṃ no devīr abhiṣṭaya āpo bhavantu
  pītaye | śaṃ yor abhi sravantu naḥ ||` (the water
  hymn).
- **Body:** all 20 kāṇḍa divs present in sequence
  (PS_1 through PS_20, 7,674 `<lg>` nodes and 29,186
  `<l>` lines), with heterogeneous editorial bases
  specified in the frontmatter per kāṇḍa.
- **Terminal matter:** Kāṇḍa 20 ends at `PSK 20.61.11`
  (`śālālavaṃ saṃvananaṃ vanād vananam ābhṛtam… ā
  mṛtyor ā parāvataḥ ||`), followed by the `anuvāka 10`
  marker.
- **Mixed layers:** editorial corrections, corruptions,
  ellipses and notes (2,759 `<note>` elements, 1,491
  `<sic>` / 2,533 `<corr>`) remain source features, not
  project emendations; pāda-like prose segmentation is
  explicitly arbitrary in many places.

## Omitted / duplicate layers

- No missing kāṇḍas relative to the expected 20-kāṇḍa
  extent.
- The witness is not a uniform critical edition: frontmatter
  explicitly limits editorial uniformity, numbering
  authority and incorporation of newer editions.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: which printed editions underlie each kāṇḍa's
heterogeneous base (frontmatter-specified, not collated).
Next concrete action: supervisor to accept this
verification; no import is implied by this audit.
