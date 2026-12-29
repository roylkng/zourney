# Source check: Sāvitrī Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/savitri-upanishad`
- **Work ID:** `savitri-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it is a modern publication by The Theosophical Publishing House with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Sāvitrī Upaniṣad.

## Inspection

- **Hash verified:** the cached `2Upanishads - Sama Veda_djvu.txt` is 446,514 bytes with SHA-256 `0c38852c4d24efceef5d738e4a391927f3a9df7ffcb5c6be64a458f24e53960e`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Āruṇeya, Mahat, Saṃnyāsa, Avyakta and Kuṇḍikā checks).
- **Incipit:** line 7067 heading "13. Savitri Upanishad", "Translated by Dr. A. G. Krishna Warrier / Published by The Theosophical Publishing House, Chennai", opening with the standard limbs-and-speech invocation.
- **Close:** line 7168, "Here ends the Savitri Upanishad, included in the Sama-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a Theosophical Publishing House publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Sāvitrī translation with correct incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Warrier translation's reuse terms (Theosophical Publishing House) and whether a public-domain English Sāvitrī translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
