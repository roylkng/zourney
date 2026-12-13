# Collection verification

Verified on 13 December 2026. The complete machine-readable gate result is in [validation-results.json](validation-results.json).

## Integrated result

The reproducible build, independent corpus validator and raw-source Rigveda collation completed successfully. Source validators inspect the acquired bytes independently of their importers.

| Check | Verified result |
|---|---|
| Exact vendor inventory | All 64 registered files present, with matching SHA-256 hashes |
| Upstream Git objects | All five supplied VedaWeb blob hashes match |
| Source register | 149 entries, of which 143 have acquired files. Provenance and navigation entries are not counted as books |
| Catalogue | 158 unique records, valid relationship targets, 121 work identities with acquired primary sources |
| Structured collection | 44,712 records across 34 work identities |
| Rigveda | 10,552 stanza IDs, 1,028 hymns, ten maṇḍalas, with both editions reconstructed from their exact source rows |
| Kaṭha | All 119 source verses, including the standalone ending of 2.15 |
| Chāndogya | 628 records, 623 explicit markers and five recovered addresses, with every selected source fragment accounted for |
| Bṛhadāraṇyaka Kāṇva | 442 records at 435 numeric addresses, with repeated, unlabelled and damaged related wording preserved |
| Earlier Taittirīya and Śvetāśvatara imports | 51 primary nodes and 113 numbered stanzas, with commentary, structural links and related material separate |
| Four Vedic prose witnesses | 15,866 occurrence-preserving records, with all non-whitespace body material accounted for |
| Five additional Saṃhitā witnesses | 16,489 source records, with source-specific units, repeated labels, editorial notes and glyph qualifications retained |
| Expanded Upaniṣad import | 126 witness components, 123 primary-bearing components and three excluded indexes. 452 normalized records with 443,867 exact source characters reconstructed |
| Named Muktikā coverage | 108 distinct members with captured primary wording, 22 with structured representations |
| Principal selection | All thirteen have primary representations in the reader. This does not certify a clean critical edition |
| Rigveda word studies | 60 passages, 583 teaching entries and 579 exact source Padapāṭha units |
| Māṇḍūkya narrative study | Exactly twelve primary passage IDs, with translation and explanation, held outside the word-study total |
| Generated data | Progress, index, scope register, checkpoint, graph and embedded reader data agree |
| Independent human philological reviews | Zero |

The source-unit totals are not a combined canonical verse count. A whole source block, one labelled line and an edition-specific prose division are different units.

## Source reconstruction

The original prose boundary verifier remains in place. It checks source hashes, XML positions, exact spans, overlap, marker occurrences, recovered addresses and retained related fragments. Earlier temporary-copy tests rejected omission of the unlabelled opening of Bṛhadāraṇyaka 5.13.4, duplication of a Chāndogya source slice, and deletion of Bṛhadāraṇyaka 3.8.9's damaged trailing material.

The Vedic prose verifier separately checks Kauṣītaki Brāhmaṇa, Tāṇḍya or Pañcaviṃśa Brāhmaṇa, Gopatha Brāhmaṇa and Śāṅkhāyana Āraṇyaka. Repeated labels have occurrence IDs. Unlabelled headings, colophons and other body material remain accountable. Source divisions are not reinterpreted as a uniform verse scheme.

The Saṃhitā verifier caught a substantive Paippalāda omission risk: 154 labelled primary lines occur outside the usual verse containers. They are now explicit records. Its coverage checks account for all 29,186 primary line nodes. Sāmaveda's repeated and malformed labels remain unchanged. Mādhyaṃdina's split primary blocks and commentary boundary are explicit. Taittirīya retains 726 separate recitation metadata blocks and unresolved private-use glyphs in 2,037 primary records. Śaunaka retains colon-labelled hymn parts and duplicate occurrence labels.

The Upaniṣad verifier reconstructs every character of the normalized source bodies into primary or complementary spans. It checks revision identities, raw bytes, reference annotations, interleaved Kārikā boundaries, original versus regularized choices and all three index-only exclusions. Acquired but unnormalized witnesses remain exact raw snapshots. Their presence does not certify source extent, textual quality or complete interpretation.

See [Saṃhitā acquisition](samhita-acquisition.md), [Upaniṣad acquisition](upanishad-acquisition.md), [Vedic prose acquisition](vedic-prose-acquisition.md) and [the earlier prose audit](prose-source-audit.md).

## Rigveda source comparison

`python scripts/collate_reading_sources.py` passes **120 comparisons for 60 mantras across both acquired witnesses**. The full output is preserved in [rigveda-collation.json](rigveda-collation.json).

The comparison removes pitch notation only on vowels under declared rules. Eight normalization checks preserve ś, decomposed ś, ṣ, s, vowel length and nasal distinctions. The earlier scratch helper removed an acute mark too broadly and could collapse ś into s. The reusable script corrects that weakness, and all six hymns have been rechecked with the corrected method.

Local differences such as ch/cch spelling, nasal notation, inserted consonants and source-specific recitation marks are individually declared. The script does not infer accent equivalence, certify recitation or validate grammatical interpretations. The source Sanskrit bytes are not modified.

## Narrative study integrity

Māṇḍūkya's narrative file maps exactly to `mandukya.gretil.01` through `mandukya.gretil.12`. Every entry has an original project translation and analysis. The corresponding note exists, preserves all selected Sanskrit display strings and agrees with the narrative translations.

The explicit flags `word_by_word_complete: false` and `independently_reviewed: false` prevent a narrative first pass from becoming an exhaustive word or human-review claim. The source's 29 interleaved Kārikā verses remain separate. The variants adṛśyam/adṛṣṭam and the selected source's visible transcription irregularities remain disclosed.

## Reader behavior

`node --check web/app.js` passed. A temporary jsdom 26.1.0 execution of the final standalone HTML reported **zero JavaScript errors** and verified:

- The embedded totals of 44,712 source records, 60 word-study passages and twelve narrative passages.
- All 108 membership rows, a zero-result missing-source filter and 22 structured members.
- Śāṭyāyanī once at 99 and Hayagrīva once at 100.
- Māṇḍūkya 7's translation, grammatical explanations and primary/Kārikā boundary disclosure, without word-study inflation.
- Work, book and section navigation for all five new Saṃhitā witnesses, including their final endpoints.
- Taittirīya's Devanagari text and private-use glyph warning.
- Paippalāda `avp.01.034.001.a` as a separately labelled primary line.
- The first and last RV 1.6 word tables.
- The existing Kaṭha 2.15 exceptional ending.

Earlier DOM checks covered accent-tolerant search, pagination, catalogue filters, relationship links and the previous source-boundary repairs. The new check targets the expanded corpus and separate study layers. jsdom is not a runtime dependency of the collection.

## Limits

The standalone HTML is approximately 48.4 MB because it carries its corpus and provenance offline. DOM behavior has been checked. Actual browser layout, font rendering and performance on the user's device remain unverified. In particular, font-specific source glyphs cannot be made reliable by a successful JavaScript test.

Source integrity does not settle historical dating, disputed Sanskrit, philosophical interpretation or completeness across recensions. Full word study remains limited to the documented Rigveda packets. Māṇḍūkya has a complete provisional narrative first pass, not an expert-certified or exhaustively segmented edition. Independent human review remains outstanding.
