# Source check: Devatādhyāya Brāhmaṇa

- **Date:** 2026-12-27
- **Task ID:** `find/sa/devatadhyaya-brahmana`
- **Work ID:** `devatadhyaya-brahmana`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Identify Daivata versus Devatādhyāya from opening, four sections and close. Compare Pandey with Sharma PDF index 47. Record separate reuse grounds. Inspect the short Archive item for surviving leaves.
- **Outcome:** **blocked** — work identity resolved (Daivata = Devatādhyāya, one Kauthuma work); all three candidate witnesses have unresolved reuse terms or fragmentary extent. No bytes imported, no source credit created.

## Prior state

No registered Sanskrit source for `devatadhyaya-brahmana`. Prior inspection (27 December 2026, `docs/samaveda-prose-candidates.md`) already established Sharma's combined edition at PDF index 47 and left its rights unresolved. The "four sections" phrasing in the Archive manuscript metadata was unexamined.

## Search record

| Date | Query / candidate | Result |
|---|---|---|
| 2026-12-27 | `python3 scripts/source_plan.py --next` | This task, priority 2, ready. |
| 2026-12-27 | Internet Archive metadata API: `india.history.resource.16585` | 5-leaf Devanagari-handwriting manuscript, "edited by Burnell. Cf. I. O., No. 147". |
| 2026-12-27 | DJVU text of `16585` (temp inspection) | Opening `॥ अथेद्धेवताध्यायः` and first-verse garble matching `agnirindraḥ … varuṇaḥ`; section numerals 2–5 in margins; closing colophon garble. Handwriting OCR unreliable. |
| 2026-12-27 | TITUS `dab.htm` / `dab001.htm` | Devatādhyāya-Brāhmaṇa electronically edited by Anshuman Pandey (23.1.1998), TITUS version by Jost Gippert (30.8.2009). Opening verse identical to the manuscript's first line. |
| 2026-12-27 | Internet Archive metadata API: Sharma `jotq_…-ed-by-beli` | Sharma 1983 Tirupati reprint (first ed. 1965); uploader-set CC0; edition itself "All Rights Reserved". |
| 2026-12-27 | DJVU text of Sharma (temp inspection) | Devatādhyāya opening at the same verse as Pandey; three khaṇḍā headings; third khaṇḍā closes at line 3561; commentary closes at line 3683. |

## Identity: Daivata = Devatādhyāya (one work)

- TITUS titles the work **Devatādhyāya-Brāhmaṇa** and the electronic edition is Pandey's; the Pramāṇa/TITUS record names it "Daivata Brahmana (Devatādhyāyabrāhmaṇa)". No separate Daivata work was found: the names are variants for the same short Kauthuma text on the deities of the sāmans and the colours/deities of the metres.
- Opening (Pandey, verse 1.1): `agnirindraḥ prajāpatiḥ somo varuṇastvaṣṭāṅgirasaḥ pūṣā sarasvatīndrāgnī`. The 5-leaf manuscript opens `॥ अथेद्धेवताध्यायः` and its first garbled line reads recognisably as `agnirindraḥ … varuṇaḥ …`, and Sharma's text opens with the same verse. All three witnesses are the same work.
- Section count is **not four in the printed editions**: Sharma's text has three khaṇḍā headings (प्रथमः, द्वितीयः, तृतीयः) and closes at the third; Pandey's TITUS text is divided into three prapāṭhaka-type divisions in secondary listings (26 + 11 + 25 kaṇḍikās in one listing). The Archive manuscript's metadata says "in four sections" and its margins show numerals 2, 3, 4, 5, but with only five handwriting leaves and unreliable OCR the section division cannot be verified from it. The "four sections" claim is therefore recorded as **unresolved**, not adopted.

## Candidates and reuse grounds (separate)

1. **Sharma (1965; offset reprint 1983), Kendriya Sanskrit Vidyapeetha, Tirupati** — complete 3-khaṇḍā text with Sāyaṇa commentary (Devatādhyāya portion 64 pp. of the three-in-one volume). The edition's own rights page reads "All Rights Reserved"; the Archive item's CC0 `licenseurl` and "CC-0. Shri Vipin Kumar Col. Deoband" digitizer stamps come from the Madhuban Trust uploader and contradict the edition notice. **No reuse basis.**
2. **Pandey / TITUS (1998/2009)** — complete electronic text with the same opening; the TITUS frame page states "No parts of this document may be republished in any form without prior permission by the copyright holder", while the TITUS texts index describes downloaded texts as usable for scholarly purposes with attribution. Republication terms for this project are unresolved; TITUS is kept separate per the assignment. **No reuse basis established.**
3. **Archive manuscript `india.history.resource.16585`** — five handwriting leaves only (Burnell / I.O. No. 147), opening rubric and first verse legible in garbled OCR, closing colophon garbled. A fragment, not a complete witness; provenance and reuse terms are not stated in the metadata, and wording cannot be cited from this OCR. **Not a capture candidate as inspected.**

## Files and verification

Inspection-only downloads (temp directories, not registered, not imported):

| File | Bytes | MD5 (metadata = local) | SHA-256 (local) |
|---|---|---|---|
| `16585_djvu.txt` (manuscript) | 7,824 | `6c867774f7a804aab384fb5a74baa68e` | `cceb35f57ebb33db6ea6aa9c8936eab7e564956ad4e7151d3ad15f29c22dae5c` |
| Sharma `…_djvu.txt` | 661,148 | `0e1d874fd5aabaeb941a83d4f08be278` | `1555d723b9a1496e3d437660f4dab1f1ff729c1812190703bcffecd2f699edc7` |

No new corpus files, manifests, or counts. Reading checkpoint and independent-review counts unchanged.

## What this source adds

Identity resolution only: Daivata and Devatādhyāya are one work; the printed editions (Sharma, Pandey/TITUS) present three khaṇḍas opening with the same first verse; the only open scan is a 5-leaf manuscript fragment. The "four sections" description is confined to the manuscript metadata and remains unverified.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; rights basis missing. |
| Structured records, scan views, English records | unchanged | unchanged | Metadata/body inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused; no packet touched. |

## Remaining uncertainty and next step

Unresolved: (1) Sharma edition rights (publisher/estate); (2) TITUS republication terms for this project; (3) whether any witness preserves a fourth section, and the manuscript's contents beyond its five leaves. Next concrete action: supervisor to obtain a rights determination for Sharma or TITUS, or authorize image-level inspection of the Burnell manuscript; do not retry these candidates without new evidence.
