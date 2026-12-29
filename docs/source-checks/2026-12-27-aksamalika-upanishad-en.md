# Source check: Akṣamālikā Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/aksamalika-upanishad`
- **Work ID:** `aksamalika-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it is a modern celextel compilation with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Akṣamālikā Upaniṣad.

## Inspection

- **Hash verified:** the cached `1Upanishads - Rig Veda_djvu.txt` is 142,359 bytes with SHA-256 `03cdbfb3f9873f7c87dc8f6bbeacc8545f4ddf57f15ed7a4432b6cbe1d76f076`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Nirvāṇa and Mudgala checks).
- **Incipit:** line 261 heading "2. Aksha Malika Upanishad" ("The Upanishad of Rosary Beads"), "Translated by K. Srinivasan / Published by celextel.org", opening with the standard speech-and-mind invocation.
- **Close:** line 554, "Here ends the Aksha-Malikopanishad, as contained in the Rig-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a modern celextel publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Akṣamālikā translation with correct incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Srinivasan translation's reuse terms (celextel) and whether a public-domain English Akṣamālikā translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
