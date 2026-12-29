# Source check: Griffith's White Yajurveda omission (VS 23.20–31)

- **Date:** 2026-12-27
- **Task ID:** `defect/griffith-yajurvi-omission`
- **Work ID:** `vajasaneyi-samhita-madhyandina`
- **Language:** English (`en`)
- **Assigned scope:** Griffith's White Yajurveda omits 23.20–31. Capture alternative edition wording.
- **Outcome:** **submitted** — the omission is confirmed in the printed edition, and the alternative wording is captured from the already-registered Sanskrit witness (Wikisource Mādhyaṃdina, Nirṇaya Sāgar 1929 basis), where verses 23.20–31 stand in sequence before the 23.32 at which Griffith resumes. No English or Latin replacement exists; the Sanskrit wording is recorded as the alternative source, not an English translation.

## Prior state

`ia-griffith-white-yajurveda-1899` was registered with a `translator_omission` for VS 23.20–31 at OBJECT 239, printed page 213, with the evidence that the main text jumps from verse 19 to verse 32 and footnote 20 explains the verses are not reproducible even in a learned European language. No replacement Latin appendix exists in this edition.

## Inspection (registered files, read from disk)

- **Griffith jump confirmed:** the local `textswhiteyajur01grifgoog_djvu.xml` OBJECT 239 (printed 213) begins with verse 19 ("Thee we invoke, troop-lord of troops…") and continues directly to verse 32 ("Now have I glorified with praise strong Dadhikrāvan…"). Verses 20–31 are absent from the printed main text.
- **Alternative wording (Sanskrit):** `corpus/vendor/wikisource/samhitas/vajasaneyi-madhyandina-03.json` (pinned oldid 415739) contains, in sequence:
  - 23.20 `ता ऽ उभौ चतुरः पदः सम्प्र सारयाव स्वर्गे लोके प्रोर्णुवाथां वृषा वाजी रेतोधा …`
  - 23.21–23.31 present (including 23.30/23.31 `यद्धरिणो यवम् अत्ति न पुष्टं …`)
  - 23.32 `दधिक्राव्णो ऽ अकारिषं जिष्णोर् अश्वस्य वाजिनः …` — the verse at which Griffith resumes.
- The Wikisource witness's relation to the 1929 Nirṇaya Sāgar printed edition remains uncollated (already noted in its register entry); the Sanskrit wording is therefore recorded as a witness, not as a verified critical text.

## Change submitted

`data/source-register.json` (`ia-griffith-white-yajurveda-1899`): one note appended recording the verified Sanskrit alternative wording and its location, with the explicit statement that it is not an English translation. No source bytes, coverage state, or counts changed. `docs/english-coverage.md` regenerates from the register.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Correspondence documentation only. |
| Structured records, scan views, English records | unchanged | unchanged | No import. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty

No English or Latin rendering of VS 23.20–31 exists in any located witness; Griffith's footnote 20 asserts the verses are not reproducible even in a learned European language. The Sanskrit wording's edition collation (Nirṇaya Sāgar 1929 vs other Mādhyaṃdina witnesses) remains pending, as already flagged for the Wikisource witness.

## Next step

Supervisor review of the submitted register annotation. If accepted, the defect leaves the queue as reviewed; VS 23.20–31 remain without English coverage in this witness, with the Sanskrit wording as the recorded alternative source.
