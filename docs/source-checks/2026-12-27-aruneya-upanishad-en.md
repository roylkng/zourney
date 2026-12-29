# Source check: Āruṇeya Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/aruneya-upanishad`
- **Work ID:** `aruneya-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it is a modern publication by Advaita Ashram with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Āruṇeya Upaniṣad.

## Inspection

- **Hash verified:** the downloaded `2Upanishads - Sama Veda_djvu.txt` is 446,514 bytes with SHA-256 `0c38852c4d24efceef5d738e4a391927f3a9df7ffcb5c6be64a458f24e53960e`, exactly as pinned in `data/english-upanishad-leads.json`.
- **Incipit:** line 53 heading "1. Aruni Upanishad", "Translated by Swami Madhavananda / Published by Advaita Ashram, Kolkatta", opening with the conventional praśasti and verse 1: "Aruna's son went to the sphere of Brahma, the Creator…" — the correct Āruṇeya opening.
- **Close:** line 161, "Here ends the Arunyupanishad, included in the Sama-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is an Advaita Ashram publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Āruṇeya translation with correct incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Madhavananda translation's reuse terms (Advaita Ashram) and whether a public-domain English Āruṇeya translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
