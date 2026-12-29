# Source check: Avyakta Upaniṣad — English edition search

- **Date:** 2026-12-27
- **Task ID:** `find/en/avyakta-upanishad`
- **Work ID:** `avyakta-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close), but it appears in a modern compilation with no translator credit and no reuse basis. No bytes imported, no gap closed.

## Prior state

No English source is registered for the Avyakta Upaniṣad.

## Inspection

- **Hash verified:** the cached `2Upanishads - Sama Veda_djvu.txt` is 446,514 bytes with SHA-256 `0c38852c4d24efceef5d738e4a391927f3a9df7ffcb5c6be64a458f24e53960e`, exactly as pinned in `data/english-upanishad-leads.json` (same file as the Āruṇeya, Mahat and Saṃnyāsa checks).
- **Incipit:** line 173 heading "2. Avyakta Upanishad" (no translator or publisher credit printed in the span), opening with the standard limbs-and-speech invocation and verse 1: "The three states of evolution in the beginning were Avyakt (indeterminate), Mahattatwa (determined indeterminate) and Ahamkara (determinate)…" — the correct Avyakta opening.
- **Close:** line 303, "Here ends the Avyaktopanishad, included in the Sama-Veda."
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`. No edition date, translator, publisher permission, or licence was located, and no permission was sought from the publisher on the user's behalf.

## What this source adds

The lead candidate is confirmed as a complete Avyakta translation with correct incipit and close. It remains a lead only: no source credit was created, and the missing translator credit is recorded rather than guessed.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the translation's authorship and reuse terms and whether a public-domain English Avyakta translation exists. Next concrete action: supervisor to seek permission or authorize a different witness; do not import this compilation without new rights evidence.
