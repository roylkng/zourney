# Collection verification

Verified on 13 December 2026.

## Corpus and generated records

`python scripts/build.py` and `python scripts/validate.py` completed successfully. The validator reads the source files independently of the importer.

| Check | Result |
|---|---|
| Exact vendor inventory | All 20 registered files present, with matching SHA-256 hashes |
| Upstream Git objects | All five supplied VedaWeb blob hashes match |
| Catalogue | 50 unique records, with valid relationship targets |
| Ṛgveda coverage | 10,552 stanza IDs, 1,028 hymns, ten maṇḍalas |
| Ṛgveda source reconstruction | Every row of both editions reconstructed using its recorded line, segment, text and extra fields |
| Source irregularity | Eichler's extra fields preserved rather than discarded |
| Kaṭha | 119 verses in source order, with all TEI line fragments represented |
| Kaṭha 2.15 | Standalone ending retained |
| Chāndogya | 628 records, 623 explicit primary markers and five recovered addresses across 626 represented source blocks |
| Bṛhadāraṇyaka Kāṇva | 442 records at 435 numeric addresses, with 445 source blocks represented, including related repeated or damaged material |
| Taittirīya | 51 text-bearing primary nodes. The empty primary-prefixed cross-reference link is retained as structural metadata |
| Śvetāśvatara | 113 numbered stanzas, with 452 source pāda segments, unnumbered related material and editorial annotations retained |
| Structured collection | 11,905 records across six works. Seven further acquired witnesses remain outside the normalized reader |
| Opening three hymns | Thirty passages, 281 provisional entries, all 279 cited Padapāṭha units represented |
| Generated files | Progress, collection index, checkpoint, graph and embedded reader data agree |
| Independent philological reviews | Zero |

All three reading packets document comparisons with both acquired digital witnesses and preserve their normalization limits. The first hymn's nasal notation in 1.1.2 and consonant spelling in 1.1.4 remain explicit differences. RV 1.2 and 1.3 also received an additional AI cross-check of source-unit coverage and material grammatical decisions. That check does not qualify as independent human philological review.

## Source-boundary checks

The prose validator reconstructs source blocks independently of the importer. It checks exact source hashes, XML positions, byte and character spans, non-overlapping coverage, primary-marker occurrences, recovered-address rules and separately retained fragments. It rejects changes that omit source wording even when the displayed text and generated counts are recomputed.

Three adversarial changes in temporary copies were rejected: removing the unlabelled opening of Bṛhadāraṇyaka 5.13.4, duplicating a Chāndogya source slice across adjacent records, and deleting the damaged trailing material at Bṛhadāraṇyaka 3.8.9. The acquired source files were not modified by these checks.

The additional-witness validator separately selects primary text from the XML, distinguishes text-bearing nodes from empty links and editorial notes, and compares exact labels, wording, source pāda segments and related material. All source disclosures embedded in the reader are checked against their normalized records. See the [prose audit](prose-source-audit.md) and [acquisition audit](acquisition-audit.md) for the concrete exceptions.

## Reader behavior

`node --check web/app.js` passed. The staged whitespace check passes for project-owned files. Verbatim vendor XML retains its upstream trailing whitespace, so it is excluded from that formatting check and verified by its exact hash instead. A separate DOM execution check using jsdom 26.1.0 exercised the final generated standalone HTML and passed 15 assertions covering:

- RV 1.2.1 displays its eleven teaching entries.
- RV 1.3.12 displays its ten teaching entries and Sarasvatī analysis.
- All five recovered Chāndogya addresses open directly and show their source warnings.
- Bṛhadāraṇyaka 5.13.4 retains the unlabelled opening paragraph.
- Bṛhadāraṇyaka 3.9.28.8 exposes the related repeated lines separately.
- Śvetāśvatara 2.2 displays the source ellipsis and its marked pāda segments.
- Śvetāśvatara 1.16 retains the related unnumbered closing phrase.
- Taittirīya's last passage opens with chapter 3 selected.
- Kaṭha 2.15 still displays its exceptional ending.
- The embedded collection retains 11,905 passages, 30 reading records and zero independent reviews.
- No reader JavaScript error is reported.

The initial foundation check also exercised accent-tolerant searches, search pagination, catalogue filters, graph links, the first hymn and final Ṛgveda stanza, and Kaṭha's six-vallī navigation. The continuation checks above focus on the added texts and source disclosures.

The DOM check required no network requests from the reader. jsdom is not a runtime dependency of the collection and is not required for the Python build.

## Limits

Browser layout, typography and responsive screenshots remain unverified because this execution environment has no working browser binary. The DOM check tests interaction and rendered document structure, not pixel layout.

Philological review remains outstanding. Source integrity, word coverage and functioning navigation do not settle disputed grammar, historical dating or philosophical interpretation. The recovered Chāndogya addresses still require independent textual collation. Praśna 2.9's suspected primary/commentary conflation, repeated Brāhmaṇa labels and the remaining unsegmented witnesses are documented work ahead.
