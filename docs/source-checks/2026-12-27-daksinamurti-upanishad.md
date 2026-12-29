# Source check: Dakṣiṇāmūrti Upaniṣad — English gap

- **Date:** 2026-12-27
- **Task ID:** `gap/en/daksinamurti-upanishad`
- **Work ID:** `daksinamurti-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close, all 11 verses including the five Mahadeva omitted), but it is a modern translation with no reuse basis. No bytes imported, no gap closed.

## Prior state

`ia-mahadeva-daksinamurti-1920` (1920 second-edition appendix, printed pp. 211–222) deliberately omits five mantras from English, explicitly described on printed page 217 (omitted mantra syllable counts 24, 9, 18, 12, 32).

## Inspection

- **Hash verified:** the downloaded `3Upanishads - Krishna Yajur Veda_djvu.txt` is 618,667 bytes with SHA-256 `a5e9903a200f5241eee6e0feaef9050294fcce855470d31d4c12234bb64c841c`, exactly as pinned in `data/english-upanishad-leads.json`.
- **Incipit:** line 1099 heading "7. Dakshinamurti Upanishad", "Translated by P. R. Ramachander / Published by celextel.org", opening with the `Om! May He protect us both together…` invocation and the Brahma-vaṭa / Maṇḍuka narrative.
- **Extent:** all 11 verses present (sampled verses 8–11 at lines 1170–1196), i.e. the five mantras withheld by Mahadeva are rendered here.
- **Close:** line 1196, "Here ends the Dakshinamurti Upanishad belonging to the Krishna-Yajur-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a modern celextel.org publication. No publisher, edition date, or reuse evidence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete English Dakṣiṇāmūrti translation covering the five withheld mantras, with verified incipit and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the Warrier/celextel translation's reuse terms, and whether a public-domain English Dakṣiṇāmūrti translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
