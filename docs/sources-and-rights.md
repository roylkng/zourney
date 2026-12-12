# Sources, reuse terms, and coverage

This first collection preserves two accented Rigveda digital editions and three Upanishad source witnesses. It also records promising collections that have not been imported. Downloading a file, extracting its numbered passages, reading it, and independently checking its text are separate states.

The machine-readable record is [source-register.json](../data/source-register.json). It records source URLs, upstream revision where available, licences, rights evidence, file sizes, SHA-256 checksums, and known limitations. The source register contains ten entries. Four entries have acquired files. The eleven acquired upstream files include source texts, HTML representations, and provenance documents, so their count is not a count of books.

## Imported material and its terms

The imported Sanskrit editions are distributed by their respective sources under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Preserve attribution, the licence link, the source's notices, and a description of changes when redistributing them. Redistributed adaptations of these texts must retain compatible share-alike terms. The noncommercial condition remains attached to the imported text and its adaptations.

These source-text terms do not automatically license project software, unrelated notes, or every text mentioned by the source institutions. VedaWeb's combined TEI header describes resources under several different licences. The two imported edition files have their own explicit CC BY-NC-SA 4.0 declarations.

Ancient authorship does not by itself determine the terms of a particular electronic edition, transcription, translation, annotation, photograph, or recording. A repository's software licence is also not automatically a licence for every text it contains. We retain the actual source-specific grants instead of treating public access as permission for unrestricted reuse.

## 1. Rigveda: VedaWeb

**Source ID:** `vedaweb-rigveda`\
**Repository:** [VedaWebProject/vedaweb-data](https://github.com/VedaWebProject/vedaweb-data)\
**Pinned commit:** `d3eb8af7324338161520d2d35eae8f7e985a19a5`

The exact source bytes were acquired from this commit with `git show`. Each file's Git blob hash was independently recomputed and matched the upstream tree. SHA-256 checksums are in the source register. The original relative paths are preserved below `corpus/vendor/vedaweb/`.

| Upstream file | Contents | Observed coverage |
| --- | --- | --- |
| `rigveda/versions/aufrecht.csv` | Accented Sanskrit in Latin transliteration | 21,097 segments, 10,552 stanza IDs, 1,028 hymns, ten books |
| `rigveda/versions/eichler.csv` | Accented Sanskrit in Devanagari | 21,035 segments, the same 10,552 stanza IDs and 1,028 hymns |
| `rigveda/TEI/vedaweb_corpus.tei` | Detailed provenance and source-specific rights evidence | Metadata for the larger VedaWeb collection |
| `README.md` and `rigveda/TEI/README.md` | Upstream instructions and licence guidance | Retained unchanged |

Both edition files run from `01.001.01` through `10.191.04`. This establishes the numbered coverage of these digital witnesses. It does not establish that every Rigvedic textual tradition, supplement, commentary, or oral version has been collected or checked.

Despite the `.csv` extension, the edition files are UTF-8 tab-separated text without a header. The ordinary fields are `stanza_id`, `segment_label`, and `text`. A segment may contain more than one metrical pāda. Preserve the upstream labels, including `-`, and retain each edition's segmentation. The different row counts make line-number alignment invalid. Use passage IDs and explicit source segments instead.

One upstream formatting defect is present in the Eichler file. Physical line 27, `01.002.05` segment `a`, has five fields. The first three contain the expected ID, segment, and Sanskrit text. The remaining fields are `a` and an empty string. The vendor file stays unchanged. A parser may use the first three fields only if it records this decision and retains the extra-field evidence.

The rights evidence is in the [pinned TEI header](https://github.com/VedaWebProject/vedaweb-data/blob/d3eb8af7324338161520d2d35eae8f7e985a19a5/rigveda/TEI/vedaweb_corpus.tei), specifically the `biblFull` entries with IDs `aufrecht` and `eichler`. Those entries identify CC BY-NC-SA 4.0 for both imported editions. Preserve the contributor credits in the header, including VedaWeb and the Cologne Center for eHumanities, GRETIL, Detlef Eichler, Dieter Gunkel, Kevin M. Ryan, Daniel Kölligan, and the earlier electronic-text contributors named there.

No VedaWeb translations, token annotations, audio, or complete TEI book files have been imported. Their descriptions in the preserved header are not evidence that those files are present locally.

## 2. Upanishads: GRETIL

All three acquired GRETIL sources contain explicit CC BY-NC-SA 4.0 declarations in their TEI publication statements. We preserve each full XML source and its HTML transformation. These are HTTP snapshots rather than Git revisions, so the register intentionally leaves `commit` and `upstream_blob_sha` null and pins the acquired bytes with SHA-256. Their internal version date is 2020-07-31.

| Source ID | Digital witness | Current state |
| --- | --- | --- |
| `gretil-katha` | [Kaṭha Upaniṣad](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_kathopaniSad.xml) | All 119 source verse IDs verified and extracted |
| `gretil-brihadaranyaka-kanva` | [Bṛhadāraṇyaka Upaniṣad, Kāṇva recension, with commentary](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_bRhadAraNyakopaniSadkANva-recension-comm.xml) | Raw source acquired, segmentation and independent collation pending |
| `gretil-chandogya` | [Chāndogya Upaniṣad with commentary](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_chAndogyopaniSad-comm.xml) | Raw source acquired, identifier gaps recorded, completeness unverified |

### Kaṭha: a complete numbered digital witness

The source header credits the Vienna University Student Team with data entry and proofreading in summer 2016. It names Patrick Olivelle's *The Early Upaniṣads* (1998), pages 374 to 402, as the Sanskrit base. No English translation has been imported.

The acquired witness has 119 verse identifiers in continuous order. Its six vallīs contain 29, 25, 17, 15, 15, and 18 verses. The first is `KaU_1.1` and the last is `KaU_6.18`. This is a statement about this numbered digital witness, not all Kaṭha recensions or an independent critical collation.

[import_gretil.py](../scripts/import_gretil.py) checks the exact XML checksum and licence, reads TEI `l` elements in document order, and accumulates their contents until each reference appears. This handles a source-markup exception at `KaU_2.15`, whose last line is outside the preceding `lg` element. Reading only the numbered `lg` elements would omit part of that verse.

The importer writes [katha-upanishad.jsonl](../corpus/normalized/katha-upanishad.jsonl). Every record retains its source reference, source path, checksum, licence, and `source_text`. The `text` field changes whitespace and removes the reference label. It does not reconstruct sandhi, restore accents, or silently correct Sanskrit. The source header states that its anusvāra and anunāsika distinction was already dropped for search normalization. That information is not recoverable merely by reformatting the file.

### Bṛhadāraṇyaka: Kāṇva witness and boundary review

The source contains primary text and commentary ascribed to Śaṃkara. The primary-text markers begin with `BrhUp_`. Commentary markers use a distinct `BrhUpBh` or related case variant. The header credits the Sansknet Project and records checking the primary text against Limaye and Vadekar's *Eighteen Principal Upanisads*, volume 1 (1958), and TITUS. It explicitly says the commentary is not proofread.

The acquired body contains 442 distinct exact primary markers across six chapters and 47 sections. There are 435 distinct numeric chapter, section, paragraph addresses because `BrhUp_3,9.28` is split into `:1` through `:8`. Those suffixes must be preserved. The range is `BrhUp_1,1.1` through `BrhUp_6,5.4`, with no internal numeric gaps observed.

Continuous numbering alone does not prove textual completeness. Thirty-four primary markers occur outside bold elements. The smallest containing `p` or `l` blocks identify the 442 candidate passages, and eleven of those blocks also contain a `START` label. At `BrhUp_3,8.9`, further textual material appears after the apparent end marker. A future extractor must preserve that raw tail and document its treatment rather than silently attach or discard it. The raw source already preserves it unchanged.

This source is acquired and auditable. A normalized primary-text edition is pending review of those boundaries. Kāṇva and Mādhyandina locators must not be conflated.

### Chāndogya: explicit gaps in source identifiers

The source contains primary text identified by `ChUp_` and commentary identified by `ChUpBh_`. Its header records the Sansknet input, checking the primary text against Limaye and Vadekar and TITUS, a 2017 disentangling of 7.16.1 from commentary, and an unproofread commentary. [The HTML source header](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_chAndogyopaniSad-comm.htm) preserves these notices.

There are 623 distinct explicit primary markers across eight chapters and 154 sections, from `ChUp_1,1.1` through `ChUp_8,15.1`. Internal identifier gaps occur at `ChUp_3,15.5`, `ChUp_4,7.1`, and `ChUp_4,7.2`. These are recorded as identifier gaps. Determining the exact textual extent requires collation against the named edition or another independently identified witness.

Bold-only extraction would omit 43 primary markers. Three `p` elements contain two numbered passages each, and some `START` labels share a paragraph with Sanskrit text. The complete downloaded files are preserved, while segmentation and primary-text completeness remain unverified. No verses are silently supplied from a different edition.

## 3. Sources recorded for later work

| Collection | Useful next role | Current reuse decision |
| --- | --- | --- |
| [Digital Corpus of Sanskrit](https://github.com/OliverHellwig/sanskrit/tree/8aeed5a1343d0e48b64eb32af8c00e8c6eb29359/dcs/data) | Linguistic annotation, stable DCS identifiers, further Vedic texts | Unimported. Its [DCS data README](https://github.com/OliverHellwig/sanskrit/blob/8aeed5a1343d0e48b64eb32af8c00e8c6eb29359/dcs/data/readme.md) grants CC BY 4.0 to that directory and descendants. The grant does not automatically cover sibling collections. |
| [TITUS](https://titus.uni-frankfurt.de/texte/texte2.htm) | Vedic recension and text comparison | Reference only. The notice permits scholarly use with attribution and prohibits commercial use. Some downloads are membership restricted. |
| [Sanskrit Documents](https://sanskritdocuments.org/faq/) | Locating texts and recitation-oriented witnesses | Reference only. Its FAQ requires prior written permission for automated scraping, bulk download, database extraction, or ingestion into external sites, apps, or AI systems. |
| [IGNCA Vedic Heritage](https://vedicheritage.gov.in/) | Institutional textual-family and oral-tradition reference | Reference only. Its [copyright policy](https://vedicheritage.gov.in/copyright-policy/) requires written permission for partial or full reproduction. |
| [SARIT](https://github.com/sarit/SARIT-corpus) | Later philosophical, medical, dharma, epic, and Purāṇic texts | Unimported. The [corpus header](https://github.com/sarit/SARIT-corpus/blob/master/saritcorpus.xml) gives a default CC BY-SA 3.0 licence with per-file overrides. Check the intended file header. |
| [Ambuda](https://ambuda.org/texts/downloads/) | Downloadable TEI, metadata, and proofread text candidates | Unimported. Bulk exports exist, but the maintainers report incomplete explicit licence metadata. [Its text repository](https://github.com/ambuda-org/texts/blob/main/README.md) requires checking individual TEI headers and upstream rights. |

Two DCS checks illustrate why these sources need an acquisition audit. Its separate unaccented Rigveda TSV has 10,551 stanza IDs and lacks 10.191.4 in the inspected snapshot. Current CoNLL-U text is token-oriented and sometimes contains a missing surface form, such as the underscore at Chāndogya's opening where the lemma column has `oṃ`. Annotation data should therefore remain a separately attributed layer until aligned with the selected reading witness. The DCS snapshot is pinned in the register, and no DCS files are vendored.

## Continuing the collection

For each future import, record the exact work and recension, edition or transcription, input contributors, acquisition URL, revision or snapshot date, and source-specific rights evidence. Preserve source bytes and compute checksums before any transformation. Validate expected subdivisions, identifiers, duplicates, gaps, and the boundary between primary text and commentary. Document each transformation and keep uncertain source readings visible.

Do not report the whole Hindu textual tradition as collected, and do not infer that an indexed passage has been read. Reading checkpoints and interpretation belong in separate records that cite the selected source witness.
