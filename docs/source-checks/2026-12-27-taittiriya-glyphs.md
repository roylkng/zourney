# Source check: Taittirīya font-specific glyphs

- **Date:** 2026-12-27
- **Task ID:** `defect/taittiriya-glyphs`
- **Work ID:** `taittiriya-samhita`
- **Language:** Sanskrit (`sa`)
- **Assigned scope:** Taittirīya font-specific glyphs limit reliable reading. Resolve glyph mapping via images/independent witnesses.
- **Outcome:** **blocked** — the eight private-use codepoints were inventoried with contexts, but no font mapping table or independent accented witness is available, so no mapping was asserted. No source bytes altered.

## Prior state

`wikisource-taittiriya-accented` (revisions 417990/417991, seven kāṇḍas, 2,198 subdivisions) was registered with the note that private-use glyphs occur in 2,037 of 2,198 primary subdivisions and that "the underlying printed edition and font mapping are not identified."

## Inspection

Private-use codepoints in the captured accented text (revision 417990 file):

| Codepoint | Count | Context pattern | Tentative reading (unverified) |
|---|---:|---|---|
| U+F176 | 4,149 | Follows vowel signs (`तन्धू\uf176`, `रस्ता\uf176`, `देवास\uf176`) | Possibly the udātta (acute) mark in this font |
| U+E001 | 3,382 | Always paired with following `॑` after `ृ` (`दृ\ue001॑ह`, `अवि\ue001॑शतिः`) | Possibly part of the vocalic-ṛ rendering in this font |
| U+F156 | 354 | Follows `॒` (`स\uf156स्रा`, `योनि\uf156॒`) | Possibly an anudātta (grave) variant |
| U+F131 | 58 | Follows `॒` (`॒\uf131`) | Possibly a svarita (circumflex) variant |
| U+F185 | 16 | In verse text (`त्यो \uf185 ह्ये`) | Unidentified |
| U+F184, U+F1A2 | 44 / 14 | Only inside a repeated non-verse string in the JSON capture | Not verse glyphs |
| U+E007 | 2 | Before `।` | Unidentified (danda variant?) |

The raw wikitext (oldid 417990, fetched live) contains the glyphs inline inside a `<pre>` block with no font declaration or template; the rendered page carries no `@font-face`. The mapping therefore depends on a viewer-side Vedic font that is not identified in any captured metadata.

## Independent witnesses attempted

- **GRETIL:** no Taittirīya Saṃhitā text file exists at the standard paths (`1_sanskr/1_veda/1_sam/2_krsna/1_ts/ts1.html`, `corpustei/sa_taittiriya-saMhita.xml` — both 404).
- **Repository:** no independent accented or unaccented Taittirīya Saṃhitā witness is registered (only Keith's English translations and the accented Wikisource text itself).
- **Keith translations** (registered, image-verified in part) cannot resolve accent-glyph mapping, since they render no accents.

## Change submitted

None. The register note already flags the unverified mapping; this report records the inventory and the failed resolution attempts so the defect is not repeated without new evidence.

## Measures

| Measure | Before | After | Reason |
|---|---:|---:|---|
| Sanskrit and English work presence | unchanged | unchanged | No import; mapping unresolved. |
| Structured records, scan views, English records | unchanged | unchanged | Inspection only. |
| Packet inventory, drafts, first passes, independent reviews | 5,949 / 5,937 / 12 / 0 | unchanged | Reading work paused. |

## Remaining uncertainty and next step

Unresolved: the font's mapping table (which Vedic font the Wikisource pages assume, and its PUA assignments) and an independent accented witness (e.g. a digitized printed edition with a known accent encoding). Next concrete action: supervisor to obtain the font/mapping documentation or authorize capture of an independently encoded accented edition; do not assert phonological readings from this witness until then.
