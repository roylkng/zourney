# Source check: Ṛgveda Saṃhitā, Śākala — Sanskrit extent audit

- **Date:** 2026-12-27
- **Task ID:** `extent/sa/rigveda-samhita-sakala`
- **Work ID:** `rigveda-samhita-sakala`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — extent verified against the local dumps; both CSV editions agree on the full expected inventory, and all existing register notes were confirmed. Vendor bytes untouched.

## Witness audited

`vedaweb-rigveda` (VedaWeb Project, pinned commit
`d3eb8af7324338161520d2d35eae8f7e985a19a5`, CC-BY-NC-SA-4.0):
`aufrecht.csv` (transliteration) and `eichler.csv` (Devanagari),
plus the TEI corpus shell.

## Inspection (local dumps, counted programmatically)

- **Opening:** both CSVs begin with stanza `01.001.01`, segment
  `a` (Aufrecht: `agním īḷe puróhitaṁ yajñásya devám r̥tvíjam`;
  Eichler: `अ॒ग्निमी॑ळे पु॒रोहि॑तं य॒ज्ञस्य॑ दे॒वमृ॒त्विज॑म्`). Neither
  file has a header row — the first row is data.
- **Terminal:** both end with stanza `10.191.04`, segment `c`
  (`samānám astu vo máno yáthā vaḥ súsahā́sati` /
  `स॒मा॒नम॑स्तु वो॒ मनो॒ यथा॑ वः॒ सुस॒हास॑ति`).
- **Extent (identical in both editions):** 10,552 distinct
  stanza identifiers across 1,028 hymns. Distinct stanzas per
  mandala: 1: 2,006 · 2: 429 · 3: 617 · 4: 589 · 5: 727 ·
  6: 765 · 7: 841 · 8: 1,716 · 9: 1,108 · 10: 1,754.
- **Intervening units / segmentation:** the editions segment
  differently (Aufrecht 21,096 segment rows; Eichler 21,034),
  and no `(stanza, segment)` pair is duplicated in either file.
  Segment labels include the dash label `-` (90 rows in both
  editions) and, in Aufrecht only, labels `h` (1) and `g` (1);
  Eichler has fewer `b`/`e`/`f` rows. Segment labels must be
  kept per edition and never aligned by physical line number.
- **Anomaly (preserved):** Eichler line 27 (`01.002.05`, segment
  `a`) has five TSV fields — expected ID, label and text, then
  an extra `a` and an empty string. Original bytes preserved,
  as the register already records.
- **TEI shell:** `vedaweb_corpus.tei` contains only a header
  and ten `<xi:include>` pointers to `rv_book_01.tei` …
  `rv_book_10.tei`, which are **not imported** (zero `<l>`
  verse lines). Its header describes other files and
  translations not acquired here; the Sanskrit extent rests
  entirely on the two CSVs.

## Omitted / duplicate layers

- No missing stanzas or hymns relative to the expected
  1,028-hymn / 10,552-verse Śākala inventory.
- Aufrecht and Eichler are two editions of the same witness
  tradition, not independent recensions; their differences are
  segmentation and orthography, not coverage.
- The unimported TEI book files and the TEI header's
  translations are not part of this acquisition and must not be
  counted as acquired.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register notes already accurate; no edit needed. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: whether the Eichler five-field row is a
transcription artifact upstream (preserved verbatim either
way); verse-level alignment between the two editions'
segmentations (by design, not attempted). Next concrete
action: supervisor to accept this verification; no import is
implied by this audit.
