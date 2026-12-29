# Source check: Saṃhitopaniṣad Brāhmaṇa

- **Date:** 2026-12-27
- **Task ID:** `find/sa/samhitopanishad-brahmana`
- **Work ID:** `samhitopanishad-brahmana`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Map the five sections to the Burnell commentary and check for independent continuous primary wording. Check the gap at the front of the scan. Mark modern commentary and embedded quotations separately.
- **Outcome:** **blocked** — the only open scan (Burnell 1877, already registered) transmits the text only inside commentary; the complete printed edition (Sharma) reserves all rights. No new capture was made and no source credit was created.

## Prior state

`ia-burnell-samhitopanishad-1877` is already registered as `commentary_scan_reference` (coverage: "commentary_reference_only", `counts_as_acquired_primary: false`, "Front matter incomplete. Objects 20–68 transmit a commentary with cited wording."). Sharma's combined edition was inspected on 27 December 2026 (`docs/samaveda-prose-candidates.md`): Devatādhyāya opening at PDF index 47, Saṃhitopaniṣad opening at index 107, first edition 1965 / offset reprint 1983, edition reserves rights, digitizer CC0 unresolved.

## Inspection (registered files, read from disk)

Page-level text extracted from the registered `source_djvu.xml` (86 OBJECTs; SHA-256 pinned in the register).

### Front gap

- Obj 0: cover ("THE SAMHITOPANISHADBRAHMANA — A BURNELL").
- Obj 1: digitizer credit only.
- **Obj 2 begins mid-sentence at printed page v** ("'Avrizoti' is substituted and the character of the passage is lost…"). Printed pages **i–iv are missing** from the scan (title page, preface opening). The introduction runs v–xx (objs 2–17); obj 18 is corrections; obj 19 is blank.

### Body: commentary with quoted sūtras, five khaṇḍas

Objs 20–68 (printed pp. 1–49) are headed "ATHA SAṂHITOPANIṢADBHĀṢYAM" and consist of continuous commentary prose. The running headers divide the body into five khaṇḍas:

| Section | Objects | Printed pages |
|---|---|---|
| i. | 20–33 | 1–14 |
| ii. | 34–45 | 15–26 |
| iii. | 46–59 | 27–40 |
| iv. | 60–63 | 41–44 |
| v. | 64–68 | 45–49 |

Primary wording appears only **inside quotation** within the commentary: e.g. obj 25 opens the first sūtra in quotes — "atha samhitopanishadadhyayah | atha 'tah simhitopanishado vyakhyasyamah: sarvaparoxa devasamhité…" — with the surrounding prose explicating it. No separate continuous primary-text printing occurs anywhere in the scan. Burnell's introduction (obj 12) describes the work as two prapāṭhakas, which conflicts with his own five-khaṇḍā body division; the body division is what the index follows ("The numbers refer to the sections", obj 69). Objs 69–81 are the Index of Words; objs 82–83 are publisher advertisements; obj 84 is the digitizer credit; obj 85 is blank.

### Comparison with Sharma (PDF index 107)

Sharma's Devatādhyāya–Saṃhitopaniṣad–Vaṃśa volume opens Saṃhitopaniṣad at PDF index 107 with commentator headings and the first khaṇḍā (prior inspection). The Burnell opening sūtra above matches the work's opening as presented there; the two editions share the same five-khaṇḍā text with Sāyaṇa commentary. Sharma remains the only complete printed edition located, and its rights page reserves all rights; the Archive CC0 is a digitizer mark. No capture basis exists for either witness.

### Modern commentary and embedded quotations

- Burnell 1877: the body is a modern (19th-century) commentary/translation apparatus around quoted sūtras; Burnell's English introduction (objs 2–17) is editorial matter, not primary text. Embedded quotations from other Vedic texts occur inside the commentary (e.g. obj 21 quotes Ārṣeyabrāhmaṇa). None of this was treated as primary Saṃhitopaniṣad wording.
- Sharma 1965/1983: Sāyaṇa commentary plus editorial apparatus, as previously recorded. Not imported.

## Files and verification

No new files. The registered Burnell files were read from disk and their digests are pinned in `data/source-register.json` (build validation passed). The Sharma DJVU text layer was re-downloaded to `/tmp/devata-sharma/` for the prior task only; no Sharma bytes are in the repository. Reading checkpoint and independent-review counts unchanged.

## What this source adds

A verified section map for the Burnell commentary (five khaṇḍas, objs 20–68, printed pp. 1–49), confirmation that its primary wording is quotation-only, and confirmation that the front gap is printed pages i–iv. No new primary witness is established.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Inspection of registered files only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused; no packet touched. |

## Remaining uncertainty and next step

Unresolved: (1) a rights-clear complete printed edition of the Saṃhitopaniṣad (Sharma permission, or another edition); (2) the exact extent of the missing printed pages i–iv in Burnell (title page / preface opening — recoverable only from another copy). Next concrete action: supervisor to seek Sharma permission or authorize a different witness; do not retry these candidates without new rights evidence.
