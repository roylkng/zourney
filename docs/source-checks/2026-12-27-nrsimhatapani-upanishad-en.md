# Source check: Nṛsiṃhatāpanī Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/nrsimhatapani-upanishad`
- **Work ID:** `nrsimhatapani-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — both candidate spans were verified (hash, incipit, close), but they are a modern celextel compilation with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Nṛsiṃhatāpanī Upaniṣad.

## Inspection

- **Hash verified:** the downloaded `5Upanishads - Atharva Veda_djvu.txt` is 686,064 bytes with SHA-256 `ef6a4083e0fad478405b69fb34cf599eddbaa80e7f16db40d98b70469ea3c125`, exactly as pinned in `data/english-upanishad-leads.json`.
- **Pūrva span:** line 7280 heading "19. Nrisimha Poorva Tapaniya Upanishad", "Translated by P. R. Ramachander / Published by celextel.org", opening with the standard Āśaṅgana praśasti and closing at line 7581: "Here ends the Nrisimha Poorva Tapaniyopanishad, as contained in the Atharva-Veda."
- **Uttara span:** line 7600 heading "20. Nrisimha Uttara Tapaniya Upanishad", same translator and publisher, closing at line 7941: "Here ends the Nrisimha Uttara Tapaniyopanishad, as contained in the Atharva-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a modern celextel publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Pūrva + Uttara translation with correct incipits and closes. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Ramachander translation's reuse terms (celextel) and whether a public-domain English Nṛsiṃhatāpanī translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
