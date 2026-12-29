# Source check: Gopālatāpanī Upaniṣad — English gap (Uttara)

- **Date:** 2026-12-27
- **Task ID:** `gap/en/gopalatapani-upanishad`
- **Work ID:** `gopalatapani-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close, verse extent beyond Pūrva), but it is a modern compilation with no reuse basis. No bytes imported, no gap closed.

## Prior state

Sāstrī's *Dīpikā* January 1899 (printed pp. 212–219) and February 1899 (pp. 289–298) installments contain Pūrva Gopālatāpanī only; Uttara is not included, and the February terminal formula closes Pūrva only.

## Inspection

- **Hash verified:** the downloaded `5Upanishads - Atharva Veda_djvu.txt` is 686,064 bytes with SHA-256 `ef6a4083e0fad478405b69fb34cf599eddbaa80e7f16db40d98b70469ea3c125`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Bṛhajjābāla candidate).
- **Incipit:** line 3106 heading "12. Gopala-Tapaniya Upanishad", opening with the standard `Om! O Devas, may we hear…` invocation and "Chapter One".
- **Extent:** the span runs continuously to verse 118 (sampled verses 108–118 at lines 3700–3768) — beyond Pūrva alone, i.e. it textually covers the Uttara material missing from Sāstrī.
- **Close:** line 3768, "Here ends the Gopala-Tapaniyopanishad, as contained in the Atharva-Veda."
- **Publisher/edition/reuse:** no translator/publisher credit appears in the span; the compilation item metadata gives creator "Unknown" and no `licenseurl`. The compilation is a modern celextel.org publication. No publisher, edition date, or reuse evidence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Gopālatāpanī translation covering Pūrva and Uttara, with verified incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the compilation's translator/publisher and reuse terms, and whether a public-domain English Gopālatāpanī (including Uttara) exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
