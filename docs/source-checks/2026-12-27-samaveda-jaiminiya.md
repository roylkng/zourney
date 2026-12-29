# Source check: Sāmaveda Saṃhitā, Jaiminīya

- **Date:** 2026-12-27
- **Task ID:** `find/sa/samaveda-samhita-jaiminiya`
- **Work ID:** `samaveda-samhita-jaiminiya`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Check both scan bodies against Caland's abbreviations. Determine whether consecutive mantras are fully written. Verify edition and reuse. Never substitute the Ārṣeya or Jaiminīya Brāhmaṇa.
- **Outcome:** **blocked** — a full-text edition exists (Ravindran, NMM Prakashika, 2013) but its imprint reserves all rights and no reuse basis was established; the other scan is a concordance, not a saṃhitā text. No bytes imported, no source credit created.

## Prior state

No Sanskrit Saṃhitā source for the Jaiminīya recension is registered. The only registered Jaiminīya witness is Caland's 1907 abbreviated edition (`ia-caland-jaiminiya-abbreviated-1907`), explicitly "Abbreviated … No whole-recension credit". The Jaiminīya Ārṣeya and Jaiminīya Upaniṣad-Brāhmaṇa are separate works and were not substituted.

## Search record

| Date | Query / candidate | Result |
|---|---|---|
| 2026-12-27 | `python3 scripts/source_plan.py --next` | This task, priority 1, ready. |
| 2026-12-27 | Internet Archive metadata API: `jaiminiya-samaveda-samhita` | K. A. Ravindran, NMM Prakashika, 2 vols, 653 JP2 leaves, no `licenseurl`. |
| 2026-12-27 | Internet Archive metadata API: `in.ernet.dli.2015.485991` | Raghu Vira, DLI, 153 pages, no `licenseurl`. |
| 2026-12-27 | DJVU text layers downloaded to `/tmp/jaiminiya-check/` (inspection only) | Both MD5s match metadata exactly. Body inspection below. |
| 2026-12-27 | `vedicheritage.gov.in` Jaiminīya page | HTTP 403; not used. |

## Candidate 1 — Ravindran, NMM Prakashika (full text, rights reserved)

- Imprint (OCR, front matter): ISBN 978-93-80829-20-3 (series 978-93-80829-02-9), **"First published in India 2013"**, National Mission for Manuscripts, New Delhi, co-publisher Nag Publishers, ₹600 (2 vols set). **"All rights reserved, No part of this publication may be reproduced or transmitted in any form or by any means … without prior written permission of both the copyright owner … and the publisher."**
- Content: *Jaiminīyasamaveda-saṃhitā — Text of Kerala Tradition*, compiled and edited by K. A. Ravindran (Sree Sankaracharya University, Kalady). The foreword states the edition contains the **Arcika, Sāma and Candrasāma pāṭhas** of the Jaiminīya Saṃhitā, sourced from Kerala Nampūtiri transcripts, in Malayalam script with Devanagari transcription, and that no complete edition previously existed. The scan contains both volumes (Volume 1 at leaf start, "Volume 2" at DJVU line 19477).
- **Fully written:** mid-text samples show consecutive numbered mantras printed in full (e.g. Āgniṣṭoma verses numbered 1536–1545 in the sampled range), not Caland-style abbreviations. This candidate satisfies the "fully written" test.
- **Reuse:** none established. The archive item carries no `licenseurl`; the uploader is a private Gmail address; the imprint reserves all rights. No permission was sought from the publisher on the user's behalf.

## Candidate 2 — Raghu Vira via DLI (concordance, not a saṃhitā text)

- Imprint (OCR): Sarasvatī-Vihāra Granthaḥ, edited by Ācārya Raghu Vira, printed by Sarasvatī Vihāra, Lahore; DLI record gives 153 pages. No `licenseurl`.
- Body inspection: the opening pages are a **concordance** — Jaiminīya ārcika references mapped to Kauthuma-Saṃhitā parallels by prapāṭhaka (e.g. "१.१-१० १.१-१०", "नास्ति" = absent), and the terminal leaves are an incipit index with references. The mid-text full verses are quoted excerpts within the concordance framework. This does **not** present consecutive saṃhitā mantras as a text edition and must not be substituted for the Saṃhitā. (Caland's 1907 abbreviated edition, already registered, remains the only partial-text witness.)

## Files and verification

Inspection-only downloads (temp directory, not registered, not imported):

| File | Bytes | MD5 (metadata = local) | SHA-256 (local) |
|---|---|---|---|
| `Jaiminiya Samaveda samhita_djvu.txt` | 2,167,568 | `f532f610b3b7bb8ea2f27eeb62ea5fab` | `07da0caeac370a08d866bc8d2b6905180ed1877c5bd12621b7e47b08f832d086` |
| `2015.485991.Samaveda-of_djvu.txt` | 623,388 | `86b26cc047fed309c580150daced66bb` | `417cad6ed611c2dd6f375fed4c2f8ad8cdd652dcdd980dee4ee2ba86a2ae0ae8` |

No new corpus files, manifests, or counts. Reading checkpoint and independent-review counts unchanged.

## What this source adds

Verified that a complete, fully written Jaiminīya Saṃhitā edition exists (Ravindran 2013, Kerala tradition, both volumes in one scan) but is under an explicit all-rights-reserved imprint; and that the only other open scan is a Raghu Vira concordance, not a text. This rules out both candidates for capture and confirms Caland (1907, abbreviated) remains the only registered partial witness.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Metadata/body inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused; no packet touched. |

## Remaining uncertainty and next step

Unresolved: (1) publisher/estate permission for the Ravindran 2013 edition (or a rights-clear reprint); (2) whether any other complete Jaiminīya edition (e.g. the 2007 Ravindran Ārṣika-only edition, or a Kerala Namputiri print) is rights-clear — the 2007 edition covers only the Arcika portion (1698 hymns) per the 2013 foreword, so it would not by itself complete the Saṃhitā. Next concrete action: supervisor to seek permission from NMM/Nag Publishers or authorize a different witness; do not retry these scans without new rights evidence.
