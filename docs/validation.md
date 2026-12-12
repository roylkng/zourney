# Foundation verification

Verified on 13 December 2026.

## Corpus and generated records

`python scripts/build.py` and `python scripts/validate.py` completed successfully. The validator reads the source files independently of the importer.

| Check | Result |
|---|---|
| Exact vendor inventory | All 11 registered files present, with matching SHA-256 hashes |
| Upstream Git objects | All five supplied VedaWeb blob hashes match |
| Catalogue | 50 unique records, with valid relationship targets |
| Ṛgveda coverage | 10,552 stanza IDs, 1,028 hymns, ten maṇḍalas |
| Ṛgveda source reconstruction | Every row of both editions reconstructed using its recorded line, segment, text and extra fields |
| Source irregularity | Eichler's extra fields preserved rather than discarded |
| Kaṭha | 119 verses in source order, with all TEI line fragments represented |
| Kaṭha 2.15 | Standalone ending retained |
| First reading | Nine passages, 89 provisional entries, all 88 cited Padapāṭha units represented |
| Generated files | Progress, collection index, checkpoint, graph and embedded reader data agree |
| Independent philological reviews | Zero |

The first hymn also has a documented comparison with both acquired digital witnesses. Nasal notation in 1.1.2 and consonant spelling in 1.1.4 remain explicit differences. See the reading packet for the normalization limits.

## Reader behavior

`node --check web/app.js` passed. A separate DOM execution check using jsdom 26.1.0 exercised the generated standalone HTML and passed these cases:

- Opening hymn and all eight first-mantra teaching entries display.
- The ninth mantra's eleven teaching entries display.
- A direct link opens the final numbered Ṛgveda stanza.
- IAST and ordinary Devanagari searches find the accented source text.
- Search pagination displays 50 results per page and preserves the actual total count.
- Kaṭha navigation exposes six vallīs with correct section lengths.
- Direct navigation opens the exceptional Kaṭha 2.15 passage.
- The Īśa catalogue record displays sourced containment links and a graph.
- Catalogue filtering changes the visible work list.
- Navigation does not mark passages read or independently reviewed.

The DOM check required no network requests from the reader. jsdom is not a runtime dependency of the collection and is not required for the Python build.

## Limits

Browser layout, typography and responsive screenshots remain unverified because this execution environment has no working browser binary. The DOM check tests interaction and rendered document structure, not pixel layout.

Philological review remains outstanding. Source integrity, word coverage and functioning navigation do not settle disputed grammar, historical dating or philosophical interpretation. The Bṛhadāraṇyaka and Chāndogya witnesses also remain unsegmented, and Chāndogya's identifier gaps remain unresolved.
