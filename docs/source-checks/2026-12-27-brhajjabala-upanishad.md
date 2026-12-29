# Source check: Bṛhajjābāla Upaniṣad — English gap (Sāstrī pp. 520–521)

- **Date:** 2026-12-27
- **Task ID:** `gap/en/brhajjabala-upanishad`
- **Work ID:** `brhajjabala-upanishad`
- **Language:** English (`en`)
- **Assigned scope:** Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.
- **Outcome:** **blocked** — the candidate span was verified (hash, incipit, close, all eight Brāhmaṇas), but it is a modern translation with no reuse basis. No bytes imported, no gap closed.

## Prior state

Sāstrī's *Dīpikā* volumes XII (1911–12) and XIII (1912–13) are registered. Volume XII stops at printed p. 519 (Brāhmaṇas I–II and the beginning of III); printed pp. 520–521 are absent from the captured sequence, and the July 1912 continuation begins at Brāhmaṇa IV. The lead candidate in `data/english-upanishad-leads.json` is file `5` of the `1UpanishadsRigVeda` compilation, span lines 2157–2427 ("7. Brihad Jabala Upanishad", credited as OCR to P. R. Ramachander).

## Inspection

- **Hash verified:** the downloaded `5Upanishads - Atharva Veda_djvu.txt` is 686,064 bytes with SHA-256 `ef6a4083e0fad478405b69fb34cf599eddbaa80e7f16db40d98b70469ea3c125`, exactly as pinned in the lead register.
- **Incipit:** line 2157 heading "7. Brihad Jabala Upanishad", "Translated by P. R. Ramachander / Published by celextel.org", opening with the standard `Om! O Devas, may we hear…` invocation.
- **Extent:** all eight Brāhmaṇas are present (First at line 2178, Third at 2277, Fourth at 2290, Eighth at 2393), so the span textually covers the content of the missing pp. 520–521 (end of Brāhmaṇa III).
- **Close:** line 2427 ends "Here ends the Brihad-Jabalopanishad, as contained in the Atharva-Veda." with the `Om Sathya!` blessing — the work's close.
- **Publisher/edition/reuse:** the compilation item metadata gives creator "Unknown" and no `licenseurl`; the translation is a modern celextel.org publication. No publisher, edition date, or reuse evidence was located. The gap therefore cannot be closed from this candidate without a rights determination.

## What this source adds

The lead candidate is confirmed as a complete English Bṛhajjābāla translation covering the gap textually, with verified incipit, eight-Brāhmaṇa extent, and close. It remains a lead only: no source credit was created.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Hash/content inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the translator/publisher's reuse terms for the Ramachander/celextel text, and whether any other English edition (e.g. a public-domain one) covers Brāhmaṇa III. Next concrete action: supervisor to seek permission from the translator/publisher or authorize a different witness; do not import this compilation without new rights evidence.
