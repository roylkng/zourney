# Source check: Ṛgveda Saṃhitā, Śākala — English witness extent audit

> **On hold.** Read the [supervisor’s corrections](2026-12-29-supervisor-review.md) before using this historical submission. Its findings have no approval.

- **Date:** 2026-12-27
- **Task ID:** `extent/en/rigveda-samhita-sakala`
- **Work ID:** `rigveda-samhita-sakala`
- **Language:** English (`en`)
- **Assigned scope:** Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.
- **Outcome:** **submitted** — all four witnesses verified against their local dumps; three register notes corrected (two Wilson pagination errors, one overstated Griffith appendix extent). Vendor bytes untouched. Submitted for supervisor decision.

## Witnesses audited

### `wikisource-rigveda-griffith-1896` (Griffith 1896–1897, Wikisource transcription)

- **Opening/body:** 1,028 hymn pages with revisions in the local capture (books 1–10: 191, 43, 62, 58, 87, 75, 104, 103, 114, 191 — matching the Śākala hymn counts per book).
- **Omissions:** RV 1.179 is a 360-character placeholder ("The following Hymn was originally only found in the Appendix…") with no hymn translation. RV 1.126.6–7 are rendered in Latin (`[Ille loquitur]. Adhaerens, arcte adhaerens…`).
- **Mixed layer:** the direct text largely lacks the published commentary; four scan-backed hymns (1.1, 1.32, 4.27, 5.1) retain commentary separately. Griffith Book 8 ordering puts the Vālakhilya group after the regular hymns, so edition addresses must not be equated with Śākala passage IDs.

### `ia-griffith-rigveda-1897-v2` (Griffith vol. II, 1897, DLI OCR)

- **Opening:** OBJECT 3 (0-based) title prints Second Edition, 1897; OBJECT 5 contents list Books VII, VIII, Vālakhilya, IX, X and Appendix. OBJECT 7 is Book VII Hymn I (Agni).
- **Body/terminal:** OBJECT 615 contains both RV 10.190 (HYMN CXC) and RV 10.191 (CXCI); OBJECT 616 is OCR-empty; the appendix follows at OBJECTs 617–619, then indexes (621–677).
- **Omissions:** OCR-empty body OBJECTs 108 and 264 (confirmed empty WORD text). The appendix covers **RV 10.61** (Latin stanzas 5–8 plus Wilson's English stanza 9) and **RV 10.106** (Wilson's English stanzas 5–8) only. Register note 3 previously listed RV 10.162, 10.163 and 10.184 as appendix-required — **corrected**: they are not appendix items in this scan (body presence by heading grep was inconclusive due to OCR heading noise, so their coverage stays at the prior bounded-audit level).
- **Mixed layer:** appendix includes English translations by Wilson where attributed; Latin text does not count toward English coverage.

### `ia-griffith-rigveda-1896-v1-defective` (Griffith vol. I, 1896, IGNCA scan)

- **Opening/body:** OBJECT 19 is Book I Hymn I (Agni); the body ends at OBJECT 658 (printed p. 648, continuing RV 6.75); OBJECT 659 is the Appendix (Latin version of RV 1.126 stanzas).
- **Omissions:** the scan's 640 body OBJECTs contain 638 distinct printed pages from an intended 648-page body (five gaps and two duplicates, per the earlier `defect/rigveda-i-scans` submission). Retained as exact source dumps only; no reader records are created from it.

### `ia-wilson-rigveda-1854-v2` (Wilson, second Aṣṭaka, 1854)

- **Opening/body:** OBJECT 34 is the first body leaf (Sukta II, hymn CXXII = RV 1.122); OBJECT 369 is the last body leaf, ending with "END OF THE SECOND ASHTAKA."; OBJECT 370 begins the Index. All 384 OCR OBJECTs are accounted for (34 front-matter, 336 body, 14 trailing).
- **Correction 1:** OBJECT 369 carries the continuous Wilson printed **folio 836** (body-relative page 336), not "printed page 336". Printed folios run 501–836 for this body. Register note 6 corrected.
- **Correction 2:** the upstream `rigvedasanhitc02wils_page_numbers.json` does **not** supply a clean 1–336 body sequence. It carries roman labels IX–XXIV (leaves 13–24) and 339 Arabic labels: leaves 34–40 unlabelled, first Arabic label leaf 41 = "7", running to leaf 379 = "341", then jumping to the index folios (leaf 380 = "842" … leaf 383 = "845"). The last body leaf (369) is labelled "331"; the label "336" sits on leaf 374, an index page. Register note 7 corrected.
- **Supplementary coverage:** Wilson renders RV 1.126.6–7 and all six verses of RV 1.179 in English (visually verified against captured page images), supplying the English wording Griffith's Wikisource witness lacks. Wilson interprets through Sāyaṇa; his additions remain his translation choices.

## Duplicate / mixed layers

- Griffith's translation exists in three witnesses (Wikisource transcription, IA vol. I defective, IA vol. II): the same underlying translation in different layers (transcription vs OCR scans). They are not independent translations.
- Wilson's second Aṣṭaka overlaps Griffith only for RV 1.122–3.6; its value here is supplementary (English 1.126.6–7, 1.179), not a parallel full edition.
- Latin renderings (Griffith appendix 10.61.5–8, 1.126.6–7, Wikisource 1.126.6–7) are recorded as non-English layers and excluded from English coverage counts.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | Audit only; no import. |
| Structured records, scan views, English records | unchanged | unchanged | Register note corrections only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: body presence of RV 10.162/163/184 in the 1897 OCR by heading (OCR noise); verse-level OCR accuracy of the 1897 body; whether the defective 1896 vol. I gaps are scan loss or print loss (separately submitted). Next concrete action: supervisor to accept the three register corrections; no further import is implied by this audit.
