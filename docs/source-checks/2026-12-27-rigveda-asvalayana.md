# Source check: Ṛgveda Saṃhitā, Āśvalāyana

- **Date:** 2026-12-27
- **Task ID:** `find/sa/rigveda-samhita-asvalayana`
- **Work ID:** `rigveda-samhita-asvalayana`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Verify a manuscript or edition against the two-volume publisher record. Record shared verses and additions only from the actual witness. Do not derive this recension from Śākala or the Khilāni.
- **Outcome:** **blocked** — the Chaubey (2009, IGNCA) two-volume critical edition is verified from both archive.org scans, but its imprint reserves all rights and no reuse basis was established. No bytes imported, no source credit created.

## Prior state

No registered source for `rigveda-samhita-asvalayana`. The DK Printworld page is a reseller listing for the Indira Gandhi National Centre for the Arts edition; the Vedic Heritage page is catalogue context only.

## Search record

| Date | Query / candidate | Result |
|---|---|---|
| 2026-12-27 | `python3 scripts/source_plan.py --next` | This task, priority 5, ready. |
| 2026-12-27 | DK Printworld product page | Reseller record: 2 vols, critical edition with padapāṭha; English/Hindi translations of additional mantras. Contents list matches Chaubey. |
| 2026-12-27 | Internet Archive metadata API: `ashvalayana-rigveda-samhita-vol-i` | Chaubey, Vol. I, 851 JP2 leaves, no `licenseurl`. |
| 2026-12-27 | Internet Archive metadata API: `dtcr_…-part-2-mandalas-1-10-ed-by` | Vol. II, 1,162 JP2 leaves; uploader-set CC0 only. |
| 2026-12-27 | DJVU text layers downloaded to `/tmp/ashvalayana-check/` (inspection only) | Both MD5s match metadata exactly. Title pages, body samples, rights notice verified. |
| 2026-12-27 | Web search: CiNii / Vedams Books | Chaubey (ed.), Indira Gandhi National Centre for the Arts, 2009, 2 vols, 1,936 p., ISBN 9788185503172. |

## Edition verified

- **Editor/publisher:** B. B. (Vrajabihārī) Chaubey (ed.), Indira Gandhi National Centre for the Arts, Delhi, **2009**, ISBN 9788185503172, 1,936 pages in 2 volumes.
- **Vol. I** (archive.org `ashvalayana-rigveda-samhita-vol-i`): title page "आश्वलायनशाखीया ऋग्वेदसंहिता, पदपाठयुक्ता, प्रथमो भागः (मण्डलानि १-५)" — Mandalas 1–5, 851 JP2 leaves. Body prints accented saṃhitā text followed by padapāṭha (verified in a mid-text sample, RV 1.1–1.2 area).
- **Vol. II** (archive.org `dtcr_…`): title page "द्वितीयो भागः (मण्डलानि ६-१०) / Volume-II (Mandalas 6-10)" — Mandalas 6–10, 1,162 JP2 leaves. The archive item's filename says "Mandalas 1-10"; the printed title page overrides it.
- **Introduction structure** (publisher contents list): evolution of saṃhitā literature; śākhā-saṃhitās; textual evidence; Āśvalāyana's personality and works; existence of the Āśvalāyana-Saṃhitā; editions of the Khilas; manuscripts used; additional ṛks (in common sūktas and complete additional sūktas); accent treatment; padapāṭha; variants; translations of additional mantras; two indices. The recension is presented as a manuscript-based śākhā text with additional mantras recorded from manuscripts, Khilas and other texts — the edition's own introduction distinguishes shared from additional material; no shared/additional counts were taken from secondary listings in this check.
- **Reuse:** Vol. I's imprint states "सर्वाधिकार सुरक्षित" (all rights reserved). Neither archive item carries a publisher licence; Vol. II's CC0 `licenseurl` is uploader-set (Madhuban Trust), not IGNCA/estate evidence. The edition's English and Hindi translations of additional mantras are Chaubey's own work. No reuse basis was established for edition, scan or OCR.

## What this source adds

Witness identity only: the Chaubey 2009 IGNCA two-volume critical edition (Mandalas I–V / VI–X, saṃhitā + padapāṭha + translations of additional mantras) is the edition behind both scans, and its rights are reserved. The recension is not derived from Śākala or the Khilāni in this check; no verse-level shared/additional counts were recorded from the witness, per scope.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Metadata/body inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused; no packet touched. |

## Remaining uncertainty and next step

Unresolved: (1) IGNCA/estate permission for the 2009 edition; (2) whether the Vol. II scan's front matter differs from the publisher's Vol. II imprint (only the title page was inspected); (3) the edition's additional-mantras count and distribution (verify from the introduction/indexes in a permitted copy, not from retailer listings). Next concrete action: supervisor to seek IGNCA permission or authorize a different witness; do not retry these scans without new rights evidence.
