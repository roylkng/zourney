# Source check: Brahmavidyā Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/brahmavidya-upanishad`
- **Work ID:** `brahmavidya-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it appears in a modern celextel compilation with no translator credit and no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Brahmavidyā Upaniṣad.

## Inspection

- **Hash verified:** the cached `3Upanishads - Krishna Yajur Veda_djvu.txt` is 618,667 bytes with SHA-256 `a5e9903a200f5241eee6e0feaef9050294fcce855470d31d4c12234bb64c841c`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Mahānārāyaṇa, Kṣurikā and Śukarahasya checks).
- **Incipit:** line 988 heading "6. Brahma Vidya Upanishad" (no translator or publisher credit printed in the span), opening with the standard protect-and-nourish invocation and verse 1: "I proclaim the Brahman-lore, which is omniscience, which is the highest…" — the correct Brahmavidyā opening.
- **Close:** line 1085, "Here ends the Brahma-Vidyopanishad belonging to the Krishna-Yajur-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the text is presented under the Vedanta Spiritual Library / celextel.org imprint. No edition date, translator, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Brahmavidyā translation with correct incipit and close. It remains a lead only: no source credit was created, and the missing translator credit is recorded rather than guessed.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the translation's authorship and reuse terms (celextel) and whether a public-domain English Brahmavidyā translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
