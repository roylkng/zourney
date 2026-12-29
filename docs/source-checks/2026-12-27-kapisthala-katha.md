# Source check: Kapiṣṭhala-Kaṭha Saṃhitā

- **Date:** 2026-12-27
- **Task ID:** `find/sa/kapisthala-katha-samhita`
- **Work ID:** `kapisthala-katha-samhita`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Compare Raghu Vira printings against the 1932 control. Identify first-edition versus reprint matter, fragment limits and the source of the uploader's CC0 claim. Keep TITUS separate.
- **Outcome:** **blocked** — edition identity and reprint relationship verified from metadata and OCR inspection; no source-specific reuse basis for the edition, scan or OCR was established, so no bytes were imported and no source credit was created.

## Prior state

No `source-register.json` entry exists for `kapisthala-katha-samhita`. The work is a missing-Sanskrit identity (order 6, priority 0). The only routes are the four candidate links in `data/source-routes.json` (three Internet Archive items plus TITUS, which must stay separate) and two catalogue-context references.

## Search record

| Date | Query / candidate | Result |
|---|---|---|
| 2026-12-27 | `python3 scripts/source_plan.py --next` | This task, priority 0, ready. |
| 2026-12-27 | `python3 scripts/source_plan.py --task find/sa/kapisthala-katha-samhita` | Four links, instruction as above. |
| 2026-12-27 | Internet Archive metadata API: `in.gov.ignca.27174` | 1932 Lahore control; no `licenseurl`. |
| 2026-12-27 | Internet Archive metadata API: `JcAB_kapisthala-katha-samhita-…` | Panini Kanya Maha Vidyalaya / Arya Samaj Foundation scan; uploader-set CC0. |
| 2026-12-27 | Internet Archive metadata API: `rauf_kapisthala-katha-samhita-…` | Madhuban Trust / Vipin Kumar scan; uploader-set CC0. |
| 2026-12-27 | Web search: Raghu Vira 1932 Lahore; Delhi reprint; fragment limits | Corroborates HathiTrust 1968 Delhi record (xxx, 364 p., "Limited (search only)"); a 1996 reprint listing exists. |
| 2026-12-27 | DJVU text layers downloaded to `/tmp/kapisthala-check/` (inspection only) | All three MD5s match the metadata exactly (see Files). |

Rejected / not used: TITUS `kaps.htm` (separate witness, per instruction); `vedicheritage.gov.in` and the Kentucky catalogue PDF (catalogue context only, no edition evidence); the Vishvasa GitHub mirror (derivative of the edition, not a rights or edition control).

## Edition identity (verified)

- **Control (first edition):** Raghu Vira, *Kapiṣṭhala-Kaṭha-Saṃhitā: A Text of the Black Yajurveda*, Mehar Chand Lachhman Das Sanskrit and Prakrit Series, Vol. 1, Sanskrit Book Depot, Said Mitha Bazar, **Lahore**. The IGNCA scan's imprint leaf reads "First edition October, 1932 — 160 Copies". Editor's title page: "critically edited for the first time by Raghu Vira, M.A., Ph.D., D.Litt. et Phil., Professor of Sanskrit, S.D. College, Lahore". Archive item `in.gov.ignca.27174`, from the Archaeological Survey of India collection via IGNCA/DLI; 356 JP2 leaves; PDF 84,221,571 bytes; **no `licenseurl` in the metadata**.
- **Reprint A (JcAB):** same text, Delhi imprint — "MEHARCHAND LACHHMANDAS, Prop., The Sanskrit Book Depot, 2730, Kucha Chelan, Daryaganj, DELHI". 404 JP2 leaves; PDF 184,548,785 bytes; uploaded 2023-11-29 by `indiclibrary6@gmail.com`. HathiTrust records the Delhi Meharchand Lachhmandas edition as **1968**, xxx, 364 p., viewability "Limited (search only)".
- **Reprint B (rauf):** same Delhi imprint. 376 JP2 leaves; PDF 124,788,320 bytes; uploaded 2025-02-16 by `indiclibrary19@gmail.com`. Both reprint scans terminate the Sanskrit text at the same colophon: `॥ इति कपिष्ठलकठसंहितायामष्टाचत्वारिंशत्तमोऽध्यायः ॥` ("the forty-second chapter").

The 1932 ABBYY OCR is too degraded in the Devanagari body to confirm the chapter-42 colophon directly; the chapter limit is verified for both reprints, which share the publisher and text. The 1932 scan's introduction describes the manuscript basis: of six manuscripts, the 41-leaf copy is complete only through adhyaya 7 (its eighth leaf ends at the last lines of the fortieth adhyaya) and another copy survives for 13 leaves only ("The rest of the copy has evidently been lost"), with further lost sections catalogued in the introduction. The edition is therefore a fragmentary-text edition ending at chapter 42, not a complete saṃhitā.

## Reuse basis — unresolved

- The CC0 claims on both reprint scans come from the **digitizers, not the publisher or editor's estate**: JcAB pages are stamped "CC-0. Panini Kanya Maha Vidyalaya Collection" (digitized by Arya Samaj Foundation Chennai and eGangotri); rauf pages are stamped "CC-0. Shri Vipin Kumar…" and "In Public Domain" (digitized by Madhuban Trust, Delhi). The `licenseurl` values in both items' metadata are uploader-set.
- The 1932 item carries no licence field at all. The 1968 HathiTrust record is search-only. No publisher or estate authorization was located, and the underlying edition's copyright status was not established (the editor lived into the post-war period; no public-domain basis was asserted).
- Scan and OCR layers are separate from the edition: the reprint OCR is Internet Archive Tesseract output; the 1932 OCR is ABBYY FineReader 11.0. Neither layer inherits a rights basis from a digitizer stamp.
- Consequence: disputed bytes stay out of the project. No registration, no vendor import, no structured credit.

## Files and verification

Inspection-only downloads (temp directory, not registered, not imported):

| File | Bytes | MD5 (metadata = local) | SHA-256 (local) |
|---|---|---|---|
| `27174_djvu.txt` (IGNCA 1932) | 325,020 | `bed07364febc4ba273780b823110d851` | `0bd7112c114caab33354db96ebd19d97291000d1ab0b64f8521e3405fccaf156` |
| `…_Lachhmandas_djvu.txt` (JcAB) | 1,275,845 | `3cdbd92556c83c80f09bb90560e611f7` | `4734dd1e8df950fa19b9a975cc243334cc9dbdeb0f764db56a2cdfb401786411` |
| `…_Lachman Das_djvu.txt` (rauf) | 1,144,025 | `375c5ecd449e87df1b44d9f9865b0e6e` | `c2a6ef67bcb78b9c11bd72822bb85d56c24ce37ec971245cf0b4c7f52fd262f1` |

No new corpus files, manifests, or counts. Reading checkpoint and independent-review counts unchanged.

## What this source adds

Preservation of verified edition identity only: 1932 Lahore first edition (160 copies) versus the Delhi Meharchand Lachhmandas reprint (1968, xxx + 364 p.) represented by both archive.org scans, terminating at chapter 42 of a fragmentary manuscript tradition. The reprint scans are not independent witnesses of each other (same publisher edition, shared introduction and colophon), and neither is independent of the 1932 control. TITUS remains a separate, derivative electronic witness to be assessed on its own terms.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Metadata-only evidence. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused; no packet touched. |

## Remaining uncertainty and next step

Unresolved: (1) publisher/estate reuse terms for the 1932 edition and the Delhi reprint; (2) whether the 1968 reprint added or corrected matter relative to 1932 (leaf counts 356 vs 404 vs 376 include front/back matter, so extent comparison needs leaf-by-leaf inspection once a permitted copy is available); (3) exact terminal leaves of the 1932 scan under a better OCR layer. Next concrete action: supervisor to seek a rights determination (publisher/estate or a public-domain determination with named evidence) or authorize a different, rights-clear witness; do not retry the same CC0-stamped scans without new evidence.
