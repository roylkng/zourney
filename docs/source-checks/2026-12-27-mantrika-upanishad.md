# Source check: Mantrikā Upaniṣad — English gap

- **Date:** 2026-12-27
- **Task ID:** `gap/en/mantrika-upanishad`
- **Work ID:** `mantrika-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close, all 20 verses), but it is a modern translation by The Theosophical Publishing House with no reuse basis. No bytes imported, no gap closed.

## Prior state

`ia-schrader-mantrika-specimen-1907` ("A Specimen of Our Forthcoming Upaniṣad Edition", subtitled The Beginning of Cūlikā Upaniṣad, Called Mantrika in the South, printed pp. 619–626) contains English renderings of verses 1 and 2 only. Everything after verse 2 was unacquired in English.

## Inspection

- **Hash verified:** the downloaded `4Upanishads - Shukla Yajur Veda_djvu.txt` is 428,607 bytes with SHA-256 `a47b0e233029dcdcfd69ec4c6ecbf71d0a3be0c672885243d9e76eb6cf04dbf9`, exactly as pinned in `data/english-upanishad-leads.json`.
- **Incipit:** line 4093 heading "9. Mantrika Upanishad", "Translated by Dr. A. G. Krishna Warrier / Published by The Theosophical Publishing House, Chennai", opening with the standard `Om! That (Brahman) is infinite…` invocation and verse 1 (the eight-footed Swan).
- **Extent:** verses 1–20 all present (sampled verses 14–20 at lines 4160–4196).
- **Close:** "Here ends the Mantrikopanishad belonging to the Sukla-Yajur-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a modern Theosophical Publishing House publication. No publisher, edition date, or reuse evidence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete English Mantrikā translation covering the gap textually (all 20 verses, correct incipit and close). It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Warrier translation's reuse terms (Theosophical Publishing House / Theosophical Society) and whether a public-domain English Mantrikā translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
