# Source check: Bhāvanā Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/bhavana-upanishad`
- **Work ID:** `bhavana-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it is a modern publication by The Theosophical Publishing House with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Bhāvanā Upaniṣad.

## Inspection

- **Hash verified:** the cached `5Upanishads - Atharva Veda_djvu.txt` is 686,064 bytes with SHA-256 `ef6a4083e0fad478405b69fb34cf599eddbaa80e7f16db40d98b70469ea3c125`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Nṛsiṃhatāpanī, Sītā, Tripādvibhūti, Rāmarahasya, Rāmatāpanī, Paramahaṃsaparivrājaka, Annapūrṇā, Sūrya, Ātmā, Pāśupatabrahma, Parabrahma, Tripurātāpinī and Devī checks).
- **Incipit:** line 1993 heading "6. Bhavana Upanishad", "Translated by Dr. A. G. Krishna Warrier / Published by The Theosophical Publishing House, Chennai", opening with the standard Āśaṅgana praśasti and verse 1: "The holy Teacher is the Power (Para-Sakti) that is the cause of all…" — the correct Bhāvanā opening.
- **Close:** line 2143, "Here ends the Bhavanopanishad, included in the Atharva-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a Theosophical Publishing House publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Bhāvanā translation with correct incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Warrier translation's reuse terms (Theosophical Publishing House) and whether a public-domain English Bhāvanā translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
