# Source check: Tripurā Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/tripura-upanishad`
- **Work ID:** `tripura-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it is a modern publication by The Theosophical Publishing House with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Tripurā Upaniṣad.

## Inspection

- **Hash verified:** the cached `1Upanishads - Rig Veda_djvu.txt` is 142,359 bytes with SHA-256 `03cdbfb3f9873f7c87dc8f6bbeacc8545f4ddf57f15ed7a4432b6cbe1d76f076`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Nirvāṇa, Mudgala and Akṣamālikā checks).
- **Incipit:** line 2792 heading "10. Tripura Upanishad", "Translated by Dr. A. G. Krishna Warner / Published by The Theosophical Publishing House, Chennai", opening with the speech-and-thought invocation and verse 1: "Three cities are there, and pathways three for all…" — the correct Tripurā opening.
- **Close:** line 2987, "Here ends the Tripura Upanishad, included in the Rig-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a Theosophical Publishing House publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Tripurā translation with correct incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Warner translation's reuse terms (Theosophical Publishing House) and whether a public-domain English Tripurā translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
