# Source check: Yogaśikhā Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/yogasikha-upanishad`
- **Work ID:** `yogasikha-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it is a modern celextel compilation with no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Yogaśikhā Upaniṣad.

## Inspection

- **Hash verified:** the cached `3Upanishads - Krishna Yajur Veda_djvu.txt` is 618,667 bytes with SHA-256 `a5e9903a200f5241eee6e0feaef9050294fcce855470d31d4c12234bb64c841c`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Mahānārāyaṇa, Kṣurikā, Śukarahasya and Brahmavidyā checks).
- **Incipit:** line 10295 heading "32. Yoga Sikha Upanishad", "Translated by P. R. Ramachander / Published by celextel.org", opening with the standard protect-and-nourish invocation and Chapter 1: Brahmā asking Pārameśvara how living beings entangled in the net of illusion attain salvation — the correct Yogaśikhā opening.
- **Close:** line 10496, "Here ends the Yoga-Sikhopanishad belonging to the Krishna-Yajur-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a modern celextel publication. No edition date, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Yogaśikhā translation with correct incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Ramachander translation's reuse terms (celextel) and whether a public-domain English Yogaśikhā translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
