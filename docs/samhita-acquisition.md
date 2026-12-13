# Saṃhitā acquisition and source audit

Snapshot: 13 December 2026.

Five additional Saṃhitā witnesses are preserved and normalized as **16,489 source records**. All explicit primary occurrences in the selected snapshots are accounted for. This establishes faithful source capture, not completion of reading, reliable interpretation of every glyph, or coverage of every surviving Vedic recension.

The exact source manifest is [samhita-witnesses.json](../data/samhita-witnesses.json). The detailed occurrence, offset, annotation and numbering inventory is [samhita-import-audit.json](../data/samhita-import-audit.json). All 19 acquired source and evidence files, totalling 26,086,288 bytes, have recorded SHA-256 hashes and source URLs.

## Acquired extent and limits

| Witness | Preserved primary units | Acquired extent | Material limitation |
|---|---:|---|---|
| Kauthuma Sāmaveda, GRETIL | 3,715 labelled source-line occurrences | All 469 XML body blocks, across the witness's four numbered source divisions | Repeated and malformed labels. Underlying print edition unspecified. Current CC declaration and stricter legacy notice both retained |
| Atharvaveda Paippalāda, GRETIL | 7,828 units, comprising 7,674 verse/prose groups and 154 standalone source lines | All 20 kāṇḍas, all 29,186 primary line nodes | Heterogeneous editorial bases, corrections, corruptions and abbreviated repetitions. The source explicitly limits the authority of its numbering |
| Vājasaneyi Mādhyaṃdina, Sanskrit Wikisource | 1,975 numbered mantra occurrences | All 40 primary chapter pages, with the complete page text and separately enclosed commentary also preserved | Community transcription, seven repeated chapter-19 labels, three declared contextual addresses and private-use glyphs in 22 primary passages |
| Taittirīya, accented Sanskrit Wikisource | 2,198 numbered subdivisions and 726 separately retained recitation metadata blocks | Two pinned source pages spanning 7 kāṇḍas and 44 prapāṭhakas | The underlying edition is unidentified. Private-use font codes affect 2,037 primary subdivisions, so complete source capture does not imply complete legibility |
| Atharvaveda Śaunaka, accented Sanskrit Wikisource | 773 headed hymn/part blocks at 731 distinct hymn addresses | All 20 kāṇḍas in the pinned accented page | Book 15 uses colon-labelled parts and repeats 15.5:1. The underlying printed edition remains unverified |

These units are deliberately different. A Sāmaveda line, a Taittirīya subdivision and a Śaunaka hymn are not interchangeable verse counts. The new records remain **unstarted**, with **no independent reading review**.

## Exact sources and distribution evidence

### GRETIL witnesses

- [Sāmavedasaṃhitā XML](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_sAmavedasaMhitA.xml). Anshuman Pandey is credited for entry and contribution. The file identifies Kauthuma śākhā and preserves its 1998 legacy header. SHA-256: `91c28c0394e94dccc9bad12a08224fbcde0a1194402b610df26647621ed92456`.
- [Paippalāda-Saṃhitā XML](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_paippalAdasaMhitA.xml). The 2020-02-10 version credits Arlo Griffiths, Thomas Zehnder, Philipp Kubisch, Duccio Lelli, Alexander Lubotsky, Carmen Spiers and Michael Witzel. Its complete header and frontmatter retain the edition list and the responsibilities and limitations of each kāṇḍa. SHA-256: `c6ffd9e8bae027999794ce90051213888d3b587125af630a7983a496ed657f1d`.

Both current TEI publication statements explicitly declare [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). That declaration is the recorded distribution basis. Sāmaveda also retains an older, stricter notice in its legacy header. Both statements are preserved verbatim in the raw XML and manifest. The collection does not describe this material as universally permissive.

The [official GRETIL index](https://gretil.sub.uni-goettingen.de/gretil.html) lists Taittirīya and Vājasaneyi without converted files and points to restricted TITUS material. The legacy Śaunaka HTML refers its usage terms back to the original source without an explicit current CC grant. Those legacy/restricted candidates were not treated as rights-cleared imports.

### Pinned Wikisource witnesses

The exact MediaWiki API responses are retained. Each page has its title, page ID, revision ID, revision timestamp, upstream SHA-1, decoded-content SHA-256, response-file hash, stable revision URL and contributor-history URL in the manifest.

The site rights API declares [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That is recorded as site-level evidence, without asserting that it independently authenticates the underlying editions.

- Mādhyaṃdina: the [work index](https://sa.wikisource.org/wiki/शुक्लयजुर्वेदः), all forty chapter pages and the edition preface were acquired. The preface identifies the second Nirṇaya Sāgar edition, Bombay 1929, revised by Vāsudeva Śarmā Paṇśīkar with Uvaṭa and Mahīdhara commentaries. The primary transcription has not been collated against a scan of that edition. Three padded chapter titles were redirects. The original redirects and the separately pinned target pages are both retained.
- Taittirīya: [books 1–4, revision 417990](https://sa.wikisource.org/w/index.php?oldid=417990) and [books 5–7, revision 417991](https://sa.wikisource.org/w/index.php?oldid=417991). This is the accented community witness. No transliteration or guessed font substitution was performed.
- Śaunaka: [accented source, revision 339066](https://sa.wikisource.org/w/index.php?oldid=339066), with the [Atharvaveda work index](https://sa.wikisource.org/wiki/अथर्ववेदः) retained for recension context.

The unaccented Wikisource Taittirīya candidate is **excluded**. Its [7.5 source colophon](https://sa.wikisource.org/w/index.php?oldid=324607) says that it was copied from TITUS and retains an explicit prohibition on republication without permission. The generic site licence was not used to override that work-specific notice. Inspection copies remain outside the repository.

## Source anomalies retained

### Sāmaveda

The reference key in this source uses four numeric division codes. Its body names pūrvārcika, āraṇya, mahānāmnya and uttara. The reader calls them **source divisions**, so this encoding does not become a claim that the Sāmaveda canon has four equivalent Ārcikas or that the musical Gāna collections were acquired.

There are 18 repeated line labels. Each occurrence has its own stable ID. Local verse numbers of zero also remain visible. The source warns that its original encoding emulates Nagari and word boundaries are not always spaced. The importer does not infer new word divisions.

The source supplies 1,875 running stanza-marker occurrences. Among them, one is literally `121clsdir`. The numeric sequence lacks 1179 and 1211 and repeats 1181. These are source-numbering observations, not a finding that two whole stanzas are absent. Single-period endings at 1133 and 1592 are preserved as punctuation variants.

The line associated with running number 1035 begins with the unexplained token `rm` before its numeric label. It is a primary labelled line with an explicit source warning. The prefix remains in `source_text` and is excluded from the Sanskrit display. The other non-primary body material, including titles, traditional attribution lines, counts and colophons, remains accessible as related source material.

### Paippalāda

Extracting only `lg` nodes would omit **154 primary lines**. They stand directly within hymn divisions and have their own explicit letter-suffixed XML IDs. The importer now preserves them as independent source-line records, with their suffixes. Every primary `l` node is accounted for.

All 2,758 nested editorial notes remain associated with their source passages. Their text is separated from the primary display. The 2,533 `corr` and 1,491 `sic` annotations retain their source text and positions. No new correction is presented as established wording. All 20 book headings, 157 trailers and the complete editorial frontmatter are preserved.

The source labels a section `PS_20.54.101` immediately after `PS_20.54.10`. The literal label is retained. Its significance has not been resolved. A mechanical numeric-gap list must not be interpreted as ninety missing sections of Sanskrit.

The frontmatter explains heterogeneous textual bases, unincorporated later editions, arbitrary pāda-like segmentation of some prose, and prior editorial changes to orthography. A complete import of this snapshot does not remove those limitations.

### Mādhyaṃdina

The importer retains **all primary poem blocks before the explicit commentary template**, including chapters whose primary text is split by images or layout. It does not assume that the first poem block is the whole chapter. Uvaṭa/Mahīdhara material remains in the exact source page and is separately inventoried, not folded into the primary text.

Three labels require their chapter to be supplied from the page and adjacent labels:

| Exact source label | Structured reference | Status |
|---|---|---|
| `10` | 10.10 | Chapter supplied from page context |
| `27` | 13.27 | Chapter supplied from page context |
| `5` | 39.5 | Chapter supplied from page context |

These records retain both `source_label` and `source_ref`, with `source_ref_status: chapter_from_page_context` and a visible warning. No independent textual review is claimed. Labels with spaces after the dot or Devanagari digits are preserved in their source form and receive an explicit numeric normalization status.

Chapter 19 repeats 19.6, 19.26, 19.36, 19.46, 19.56, 19.66 and 19.86, while the corresponding labels ending in 7 are absent. Both occurrences remain distinct. The importer does not silently renumber them. Explicit footnotes and the parallel-reference annotations in chapter 40 remain separate from primary wording.

Twenty-two primary passages contain 26 occurrences of private-use character U+F15C. They are unchanged and flagged.

### Taittirīya

All 2,924 explicit four-part source labels are preserved. The 2,198 positive-ending labels become primary subdivisions. The 726 zero-ending labels become separately associated recitation metadata, including repeated headings. No repeated label is discarded.

The source spans all 44 prapāṭhakas. No internal anuvāka or subdivision-number gap was found in this particular transcription. That finding does not verify its wording against an edition.

Private-use Unicode codes occur in 2,037 primary subdivisions. The raw codes, their per-passage counts and source warnings are retained. No visual guess has been converted into Sanskrit text. Some such codes also occur in recitation metadata. A source-font specification or an independently checked parallel is required before producing a reliable repaired display.

### Śaunaka

The 773 headed blocks comprise 725 whole-hymn blocks and 48 colon-labelled hymn parts. Together they reference 731 distinct hymns. The two occurrences of 15.5:1 remain distinct. The original book-11 bracketed alternative numbers are preserved without assuming a checked equivalence between numbering systems.

Stanza numbers remain within each source block. The audit reports the markers matched by the source's punctuation pattern, rather than advertising them as an independently verified canonical verse total.

## Reproducibility and validation

```bash
python scripts/import_samhitas.py
python scripts/import_samhitas.py --check
python scripts/validate_samhitas.py
```

The importer is offline once the pinned snapshots exist. Explicit acquisition commands are separate from normalization. Existing pins are not silently refreshed.

The independent validator exposes:

```python
from validate_samhitas import validate_samhitas
counts = validate_samhitas(root)
```

It does not import the importer. It checks source-file hashes, XML byte slices and paths, decoded API revision content, primary/display derivation, editorial-note and annotation preservation, every explicit marker occurrence, contextual references, unresolved glyph counts, and full source-range partitions. A duplicate slice or a dropped primary occurrence fails validation even if its apparent record count looks plausible.

The check caught the standalone Paippalāda lines during development. The final source inventory accounts for them. The validated source span model remains distinct from philological review.

## Reader integration

Each normalized row supplies `reference`, `group`, `group_label`, `navigation`, `location`, `script`, `passage_unit`, source identity and exact provenance. `source_fragments` point either to a raw XML element and byte range or to a pinned MediaWiki revision and Unicode code-point range. They do not repeat an entire large source page for every mantra.

`display_fragments` record the precise retained display ranges. `related_source_material`, `source_annotations`, `source_segments`, `source_heading_annotation`, `unresolved_glyphs` and `source_warnings` expose the source's editorial and encoding details. The reader should preserve the declared script and navigation instead of assuming every new text is Latin-script GRETIL or follows one common verse hierarchy.

The catalogue can now distinguish these acquired witnesses from still-missing recensions and performance collections. Other Sāmaveda recensions, Vājasaneyi Kāṇva and further Kṛṣṇa Yajurveda witnesses remain separate acquisition tasks. No lost śākhā, unattested wording or missing musical tradition is supplied by inference.
