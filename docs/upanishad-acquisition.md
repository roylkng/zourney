# Upanishad source acquisition and separation

Checkpoint: 2026-12-13.

This checkpoint captures named Sanskrit witnesses. It does not claim that all Upanishads have been read, translated, critically edited, or independently reviewed. The Muktikā list is a defined traditional collection of 108 names. It is not a claim that only 108 Upanishads exist.

## What is present

The new Upanishad manifest contains 126 witness components and 127 register-ready sources, including the shared Wikisource rights declaration. Of those witnesses, 123 contain captured primary wording. Three are navigation pages and explicitly do not count as primary capture. The witnesses cover 106 distinct work identifiers, comprising 103 members of the project's Muktikā list and three separately identified texts outside that mapping. The five previously normalized GRETIL works, Kaṭha, Taittirīya, Chāndogya, Bṛhadāraṇyaka and Śvetāśvatara, supply the other five Muktikā names.

Consequently, a named source containing primary wording has been captured for every member of the defined 108-name list. This is a source-presence statement. It is not a claim of complete recensional coverage, complete transcription, sound Sanskrit, or completion of study. Several important source qualifications appear below.

| Local acquisition measure | Count | Meaning |
|---|---:|---|
| Witness components in this manifest | 126 | A component can be a whole text, a chapter page, an alternate witness, or an index |
| Components containing primary wording | 123 | Excludes three navigation pages |
| Work identifiers represented by primary wording | 106 | Includes three work identities kept separate from the 108-name mapping |
| Normalized witness components | 34 | Exact selected source spans, not necessarily critically established passages |
| New normalized files | 20 | Does not include or replace the five existing large Upanishad files |
| New normalized records | 452 | Mixed units described below, therefore not a verse total |
| Exact source characters reconstructed in normalization audits | 443,867 | Every character of each normalized TEI body or pinned wiki page is accounted for |
| Independent human reviews | 0 | Acquisition and software validation do not count as human philological review |

The 452 records comprise 432 source-numbered passages, one explicitly retained unnumbered prose passage, three separate Maitrāyaṇīya source occurrences, fifteen source work blocks and one scoped compilation block. These categories must not be added together and labelled “mantras read.”

## Principal thirteen

| Work | Local primary representation | Source qualification |
|---|---|---|
| Īśa | 18 GRETIL Kāṇva passages | Primary markers separated from Śaṅkara commentary. Invocation remains in the source audit |
| Kena | 35 source-numbered passages | This witness numbers the first khaṇḍa as nine passages. Its four counts are 9, 5, 12, 9 |
| Kaṭha | Existing 119 source records | Existing GRETIL import preserved unchanged |
| Praśna | 67 passages in six pinned question pages | Separate alternate witness. The original GRETIL 2.9 boundary problem remains flagged |
| Muṇḍaka | 64 source-numbered passages | Six source sections, pinned community transcription |
| Māṇḍūkya | 12 Upanishad passages | The separately headed 29 Kārikā verses are not attributed to the Upanishad |
| Taittirīya | Existing 51 source records | Existing primary/commentary separation preserved unchanged |
| Aitareya | 33 GRETIL primary passages | Primary bold source markers separated from commentary |
| Chāndogya | Existing 628 source records | Existing primary/commentary separation preserved unchanged |
| Bṛhadāraṇyaka | Existing 442 Kāṇva source records | Existing named-recension import preserved unchanged |
| Kauṣītaki | 50 passages across four chapters | Distinct from Kauṣītaki Brāhmaṇa. Chapter counts are 6, 15, 9, 20 |
| Śvetāśvatara | Existing 113 source records | Existing GRETIL witness preserved unchanged |
| Maitrī/Maitrāyaṇīya | Three separately preserved long source occurrences | The page repeats three versions with divergent segmentation. They are not concatenated into one edition or counted as three canonical verses |

The newly used community sources are [Kena revision 407400](https://sa.wikisource.org/w/index.php?oldid=407400), [Muṇḍaka revision 415828](https://sa.wikisource.org/w/index.php?oldid=415828), [Kauṣītaki revision 155878](https://sa.wikisource.org/w/index.php?oldid=155878) and [Maitrāyaṇīya revision 398073](https://sa.wikisource.org/w/index.php?oldid=398073). Their print editions and recensions are unverified. Source spelling is preserved even where a transcription error appears likely.

## Material identity and source-quality findings

### A list link is not proof of work identity

The community 108-name index contained duplicated Hayagrīva links, an omitted Śāṭyāyanī entry, and two substantively misleading work links. The project's membership manifest is separate from this index.

The ordinary Mahānārāyaṇa page linked from position 52 contains Taittirīya-associated material. It is assigned to `mahanarayana-upanishad`. It does not stand in for `tripadvibhuti-mahanarayana-upanishad`. A distinct [Tripādvibhūti-Mahānārāyaṇa source, revision 207959](https://sa.wikisource.org/w/index.php?oldid=207959), was acquired separately.

The page named `जाबालोपनिषत् (सामवेदः)` contains the Bṛhaspati/Yājñavalkya Jābāla text. It is retained as a second Jābāla witness. Actual Jābāli wording was found in [the 120-text compilation, revision 142397](https://sa.wikisource.org/w/index.php?oldid=142397), under its explicit Jābāli heading and colophon. Its dialogue begins with Paippalāda asking Jābāli. Only that bounded section is normalized as Jābāli. The adjacent nine works are not attributed to it. The compilation's section number 108 is not its Muktikā membership number 104. The compilation is unproofread OCR, with visible page markers and joined words, so its source quality remains explicitly limited.

The GRETIL source titled Brahmabindu is retained under `brahmabindu-upanishad`. Its relationship to Amṛtabindu is not silently resolved by renaming it. A separately named Amṛtabindu witness was acquired. Śivasaṃkalpa is likewise retained under its own source identity rather than silently replacing another list member.

### Primary text and commentary

GRETIL Aitareya and Īśa contain commentary. Only explicitly marked primary nodes are selected. Every intervening commentary character remains in the source reconstruction audit and acquired XML.

The Māṇḍūkya source alternates explicit Upanishad and Kārikā headings. The importer selects twelve Upanishad records and verifies a separate Kārikā sequence numbered 1–29. The Kārikā and invocations remain in complementary audit spans.

The Advayatāraka community page explicitly includes Upaniṣad-Brahmayogin and Appayaśivācārya commentary. It is acquired as mixed primary/commentary material. No automatic primary-text segmentation or understanding is asserted.

Kena 4.4 contains an inline community reference about an elongated vowel. Its full reference markup is separately recorded in `source_annotations` and the audit. It is excluded from the primary display. No community explanation is silently promoted to Sanskrit scripture.

### Source extent and irregular units

The GRETIL Nādabindu witness contains twenty numbered verses. That is its captured extent. It is not automatically expanded into, or equated with, a longer recension. A longer separately named community witness is also captured for later comparison.

The GRETIL Kaivalya witness contains labels 1–24, additional labels 14* and 23*, and an unnumbered prose paragraph beginning `yaḥ śatarūdrīyam` between 23* and 24. All 27 units are retained. The unnumbered paragraph is not dropped to obtain a tidier verse total.

The GRETIL Śivasaṃkalpa witness contains 28 source units and explicit original/regularized TEI choices. The main display uses the original branch. The regularized reading is separate. Both branches remain in the exact reconstruction audit, but they are never concatenated into a false Sanskrit word.

Kauṣītaki chapter 2 has an extra numeral after its heading. That numeral is kept outside primary passage spans, avoiding a duplicate passage. The edition-based Śāṅkhāyana Āraṇyaka chapters 3–6 acquired elsewhere in this project provide a separately identified parallel. No parallel wording is silently substituted into the community witness.

Maitrāyaṇīya remains three separate source occurrences. All headings, boundaries and repeated text remain available. A critical selection between versions requires a later documented comparison.

### Praśna retains both its problems and its alternate witness

The original GRETIL primary-marked 2.9 is expanded relative to the short independent community passage, and the following commentary label is empty. Acquiring an alternate source does not clear that boundary flag or rewrite the GRETIL bytes.

In [question 2 revision 216341](https://sa.wikisource.org/w/index.php?oldid=216341), 2.9 contains the short `indras tvaṃ prāṇa` formulation ending with `jyotiṣāṃ patiḥ`. It remains a distinct witness, not an unlabelled repair.

In [question 3 revision 216342](https://sa.wikisource.org/w/index.php?oldid=216342), the paragraph corresponding to 3.4 is present but its ending numeral is missing. The importer keeps the exact source paragraph and explicitly labels its address as editorially recovered from sequence and the separately acquired parallel. It does not insert a numeral into `source_text`. Numerous visible transcription spellings remain uncorrected.

### Other whole-source blocks

Atharvaśikhā is captured under [revision 230009](https://sa.wikisource.org/w/index.php?oldid=230009). Legacy brace notation in the invocation is preserved and flagged.

Nṛsiṃhatāpani has separate [pūrva revision 369108](https://sa.wikisource.org/w/index.php?oldid=369108) and [uttara revision 369115](https://sa.wikisource.org/w/index.php?oldid=369115) witnesses. The small combined page is navigation only and does not count as capture. Each division is preserved as a work block, not one mantra.

Darśana has ten separately acquired khaṇḍa pages. Their eleven poem blocks include the separately presented opening invocation. Malformed nested poem markup in khaṇḍa 3 remains in raw bytes and is removed only as display markup. These are chapter/source-block records, not a canonical verse count.

Muktikā is retained as a complete captured poem block under [revision 333651](https://sa.wikisource.org/w/index.php?oldid=333651). The verse-list omission around Advayatāraka remains unchanged. The project's explicit membership reconciliation is in `data/upanishad-scope-108.json`.

The Gaṇapati community text contains Latin `x` inside Sanskrit and legacy brace notation. Its acquired snapshot remains flagged for edition comparison. Capture does not certify corrected Sanskrit.

## Rights and reproducibility

GRETIL XML was obtained through links in the [official GRETIL index](https://gretil.sub.uni-goettingen.de/gretil.html). Each new XML file retains its own licence, source edition and attribution header. The six newly downloaded GRETIL files explicitly declare CC BY-NC-SA 4.0. Existing source-specific notices remain intact.

Each Wikisource witness records its page ID, revision ID, timestamp, revision SHA-1, content SHA-256, exact response SHA-256 and byte length. Shared batch responses are preserved byte-for-byte. Their actual retrieval URL and the selector for the individual pinned page are recorded separately from the per-revision replay URL. Wikisource attribution links point to the page history. The institutional [rights API](https://sa.wikisource.org/w/api.php?action=query&format=json&meta=siteinfo&siprop=rightsinfo) response is preserved as evidence for CC BY-SA 4.0.

Captured revision text was scanned for conflicting source-specific restrictions, including TITUS and no-republication notices. None were detected in these included Upanishad snapshots. This scan does not establish an otherwise unknown printed edition. No Sanskrit Documents bulk import is included.

## Validation and remaining work

`python scripts/import_upanishads.py` performs a deterministic offline import from the exact saved files. `python scripts/validate_upanishads.py` independently checks file hashes, pinned identity, record counts, contiguous source partitions, exact reconstruction, source-to-record alignment, annotation boundaries, index-only exclusions and known source-specific edge cases. The function `validate(root)` returns the validation summary for integration into the project gate.

Every character from a normalized source body is either associated with a primary record or retained in an explicitly complementary source span. All unnormalized acquired witnesses remain in their exact raw files. The importer neither invents missing wording nor replaces a difficult source with a cleaner parallel without provenance.

Remaining work is substantive: establish editions and recensions, collate full extents, separate the mixed commentary witnesses, improve safe source-level segmentation, compare alternate versions, analyse every word, translate with documented uncertainty, and obtain independent philological review. Source acquisition closes a collection gap. It does not discharge those obligations.
