# Source check: Kāṭhaka Āraṇyaka

- **Date:** 2026-12-27
- **Task ID:** `find/sa/kathaka-aranyaka`
- **Work ID:** `kathaka-aranyaka`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Inspect the Witzel catalogue pointer for preliminary Brāhmaṇa sections. Record accessible extent, recension and permission. Do not promote a catalogue entry or another Kāṭhaka work.
- **Outcome:** **blocked** — both catalogue pointers resolve to restricted, unfinished material only. No text was accessible, no bytes imported, no source credit created.

## Prior state

No registered source for `kathaka-aranyaka`. The `docs/samaveda-prose-candidates.md` note (27 December 2026) already called this the fifth outstanding prose identity with no candidate. Related but distinct works are registered separately (Kāṭhaka Saṃhitā, Kāṭha Upaniṣad, Kāṭhaka-Brāhmaṇa remnants) and were not substituted.

## Search record

| Date | Query / candidate | Result |
|---|---|---|
| 2026-12-27 | `python3 scripts/source_plan.py --next` | This task, priority 4, ready. |
| 2026-12-27 | GRETIL catalogue `gretil.html#KathAr` (downloaded, MD5 `af60098dc3b08ecc4e2a62c1610068d7`) | Entry is a stub: "Kathaka-Aranyaka [Brahmana-sections] (input by …)", "Restricted download / proprietary format from TITUS", "Converted file(s) not available at present". No file link. |
| 2026-12-27 | TITUS `texte2.htm#KATHARBR` | "Kāṭhaka-Āraṇyaka (Brāhmaṇa sections)", data entry by M. Witzel (Harvard; *under preparation*), preliminary HTML, **TITUS Members only**. No public text. |
| 2026-12-27 | Web search: Witzel critical edition | *Katha Aranyaka* (Harvard Oriental Series 65, 2004) is a print-only critical edition with German translation, based on a single manuscript; no electronic text located. |
| 2026-12-27 | Web search: extent | Secondary summaries describe the surviving material as the pravargya and its Brāhmaṇa (preliminary Brāhmaṇa sections), not a complete Āraṇyaka. |

## Accessible extent, recension and permission

- **Extent:** No accessible text was found in either pointer. The GRETIL stub carries no file, leaf count, or section list; the TITUS entry is members-only and marked under preparation, so its extent could not be inspected. The only published edition located is Witzel's print critical edition (2004), whose text is not openly available.
- **Recension:** No recension statement could be verified from an accessible witness. The GRETIL bracket "[Brahmana-sections]" and the TITUS parenthetical "(Brāhmaṇa sections)" indicate the surviving material is preliminary Brāhmaṇa material associated with the Āraṇyaka, not a complete Āraṇyaka text. The Kāṭhaka Saṃhitā (Black Yajurveda) and Kaṭha Upaniṣad are different works and were not used.
- **Permission:** TITUS terms allow downloaded http texts for scholarly purposes with attribution, but the KATHARBR entry is restricted to TITUS members, so no public download basis exists. Witzel's print edition is a Harvard University Press publication with no open licence. Nothing here grants a reuse basis.

## Files and verification

No files were downloaded into the repository. The GRETIL catalogue page was inspected in `/tmp` (SHA-256 `4a510b91da2ddc98d341d3e161999f7be208dc0249faecff1735918a1945ec7f`); no new corpus files, manifests, or counts. Reading checkpoint and independent-review counts unchanged.

## What this source adds

Negative evidence only: the two catalogue pointers are stubs, not texts. This closes the "is there an accessible Kāṭhaka Āraṇyaka text?" question for the current routes and prevents promotion of the Kāṭhaka Saṃhitā, Kaṭha Upaniṣad, or Kāṭhaka-Brāhmaṇa remnants as substitutes.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No accessible text; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Catalogue inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused; no packet touched. |

## Remaining uncertainty and next step

Unresolved: the actual extent and recension of Witzel's preliminary Brāhmaṇa sections (members-only), and whether any rights-clear copy of the 2004 print edition or manuscript facsimile exists. Next concrete action: supervisor to authorize TITUS membership access or a library copy inspection of Witzel (2004); do not retry these catalogue pointers without new evidence.
