# Source check: Śukarahasya Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/sukarahasya-upanishad`
- **Work ID:** `sukarahasya-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it is a modern publication by The Theosophical Publishing House with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Śukarahasya Upaniṣad.

## Inspection

- **Hash verified:** the cached `3Upanishads - Krishna Yajur Veda_djvu.txt` is 618,667 bytes with SHA-256 `a5e9903a200f5241eee6e0feaef9050294fcce855470d31d4c12234bb64c841c`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Mahānārāyaṇa and Kṣurikā checks).
- **Incipit:** line 6311 heading "26. Suka Rahasya Upanishad", "Translated by Dr. A. G. Krishna Warner / Published by The Theosophical Publishing House, Chennai", opening verse 1–19 with the Vyāsa–Śiva–Śuka initiation narrative ("Now we expound the Rahasya Upanishad…") — the correct Śukarahasya opening.
- **Close:** line 6487, "Here ends the Sukarahasyopanishad belonging to the Krishna-Yajur-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a Theosophical Publishing House publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Śukarahasya translation with correct incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Warner translation's reuse terms (Theosophical Publishing House) and whether a public-domain English Śukarahasya translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
