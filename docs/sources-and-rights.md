# Sources, reuse terms, and coverage

This collection preserves two accented Ṛgveda digital editions, source-specific GRETIL and TextGrid witnesses, pinned Sanskrit and English Wikisource revisions, and historical English editions. It also records identified sources that have not been imported. Acquisition, source segmentation, narrative study, word analysis and independent review are separate states.

The machine-readable record is [source-register.json](../data/source-register.json). It records source URLs, upstream revision where available, licences, rights evidence, file sizes, SHA-256 checksums, and known limitations. The current verified inventory is reported in [the validation report](validation.md). Acquired files include text editions, batch API responses, HTML representations and provenance documents. Their count is not a count of books.

## Imported material and its terms

The included VedaWeb and GRETIL Sanskrit witnesses carry source-specific declarations under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Preserve attribution, the licence link, the source's notices, and a description of changes when redistributing them. Redistributed adaptations of these texts must retain compatible share-alike terms. The noncommercial condition remains attached to the imported text and its adaptations.

Included Wikisource snapshots carry [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) terms from the preserved site rights declaration. Each page has pinned revision and contributor-history attribution. A site declaration does not independently establish an unnamed printed edition or override a contrary notice within a particular source. Captured candidates were checked for such notices.

The newly acquired Sanskrit Library Jaiminīya Upaniṣad Brāhmaṇa has a source-specific [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) grant retained with its catalogue page and reader response. The separately acquired Oertel 1896 article retains the JSTOR Early Journal Content notice expressly permitting noncommercial online posting and redistribution. Neither source establishes unrestricted commercial reuse. Their exact evidence, attribution and limits are in the source register and Jaiminīya witness manifest.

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

## 2. GRETIL witnesses and source boundaries

Each included GRETIL XML contains an explicit CC BY-NC-SA 4.0 declaration in its TEI publication statement. Full XML is preserved for each. The first three witnesses also retain their HTML transformations. These are HTTP snapshots rather than Git revisions. The acquired bytes are pinned with SHA-256. Contributor and edition statements are retained per file. The Sāmaveda file also preserves an older restrictive notice, discussed below.

| Source ID | Digital witness | Current state |
| --- | --- | --- |
| `gretil-katha` | [Kaṭha Upaniṣad](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_kathopaniSad.xml) | All 119 source verse IDs verified and extracted |
| `gretil-brihadaranyaka-kanva` | [Bṛhadāraṇyaka Upaniṣad, Kāṇva recension, with commentary](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_bRhadAraNyakopaniSadkANva-recension-comm.xml) | 442 source records with exact source spans. Independent collation pending |
| `gretil-chandogya` | [Chāndogya Upaniṣad with commentary](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_chAndogyopaniSad-comm.xml) | 628 source records, including five recovered addresses. Independent collation pending |

### Kaṭha: a complete numbered digital witness

The source header credits the Vienna University Student Team with data entry and proofreading in summer 2016. It names Patrick Olivelle's *The Early Upaniṣads* (1998), pages 374 to 402, as the Sanskrit base. No English translation has been imported.

The acquired witness has 119 verse identifiers in continuous order. Its six vallīs contain 29, 25, 17, 15, 15, and 18 verses. The first is `KaU_1.1` and the last is `KaU_6.18`. This is a statement about this numbered digital witness, not all Kaṭha recensions or an independent critical collation.

[import_gretil.py](../scripts/import_gretil.py) checks the exact XML checksum and licence, reads TEI `l` elements in document order, and accumulates their contents until each reference appears. This handles a source-markup exception at `KaU_2.15`, whose last line is outside the preceding `lg` element. Reading only the numbered `lg` elements would omit part of that verse.

The importer writes [katha-upanishad.jsonl](../corpus/normalized/katha-upanishad.jsonl). Every record retains its source reference, source path, checksum, licence, and `source_text`. The `text` field changes whitespace and removes the reference label. It does not reconstruct sandhi, restore accents, or silently correct Sanskrit. The source header states that its anusvāra and anunāsika distinction was already dropped for search normalization. That information is not recoverable merely by reformatting the file.

### Bṛhadāraṇyaka: Kāṇva witness and boundary review

The source contains primary text and commentary ascribed to Śaṃkara. The primary-text markers begin with `BrhUp_`. Commentary markers use a distinct `BrhUpBh` or related case variant. The header credits the Sansknet Project and records checking the primary text against Limaye and Vadekar's *Eighteen Principal Upanisads*, volume 1 (1958), and TITUS. It explicitly says the commentary is not proofread.

The acquired body contains 442 distinct exact primary markers across six chapters and 47 sections. There are 435 distinct numeric chapter, section, paragraph addresses because `BrhUp_3,9.28` is split into `:1` through `:8`. Those suffixes must be preserved. The range is `BrhUp_1,1.1` through `BrhUp_6,5.4`, with no internal numeric gaps observed.

Continuous numbering alone does not prove textual completeness. Thirty-four primary markers occur outside bold elements. The smallest containing `p` or `l` blocks identify the 442 candidate passages, and eleven of those blocks also contain a `START` label. At `BrhUp_3,8.9`, further textual material appears after the apparent end marker. The extractor now preserves that raw tail as related source material with exact source spans. It remains separate from the main display wording.

This witness now has a source-accounted normalization. The unlabelled opening clauses of 5.13.4 and repeated material before 3.9.28:8 are also preserved. See [the boundary audit](prose-source-audit.md). Kāṇva and Mādhyandina locators remain distinct, and independent philological collation is still pending.

### Chāndogya: recovered source identifiers

The source contains primary text identified by `ChUp_` and commentary identified by `ChUpBh_`. Its header records the Sansknet input, checking the primary text against Limaye and Vadekar and TITUS, a 2017 disentangling of 7.16.1 from commentary, and an unproofread commentary. [The HTML source header](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_chAndogyopaniSad-comm.htm) preserves these notices.

There are 623 distinct explicit primary markers across eight chapters and 154 sections, from `ChUp_1,1.1` through `ChUp_8,15.1`. A source-block audit recovered five further addresses from alternative numeric labels: 3.15.5, 4.7.1, 4.7.2, 6.2.4 and 8.3.5. The last two are terminal entries that the original internal-gap check missed. All 628 source records preserve the original evidence and qualified address mapping. Independent cross-edition collation remains pending.

Bold-only extraction would omit 43 primary markers. Three `p` elements contain two numbered passages each, and some `START` labels share a paragraph with Sanskrit text. The normalized source spans now account for those blocks. Related wording at 4.17.10 remains separately visible. No verses are silently supplied from a different edition and no reading completion is inferred.

### Additional source witnesses

The earlier acquisition checkpoint added nine XML witnesses. Their current states are updated below. Later Saṃhitā, Upaniṣad and Vedic prose additions are documented in their dedicated reports. Exact source headers retain the named editions and contributors. Hashes and rights evidence are in the source register.

| Source ID | Acquired source | Current structured state |
|---|---|---|
| `gretil-aitareya` | [Aitareyopaniṣad with the commentary ascribed to Śaṃkara](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_aitareyopaniSad-comm.xml) | 33 primary source passages, commentary separate |
| `gretil-isa-kanva` | [Īśopaniṣad (or Īśāvāsyopaniṣad), Kāṇva recension with the commentary ascribed to Śaṃkara](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_IzopaniSad-or-IzAvAsyopaniSadkANva-recension-comm.xml) | 18 primary source passages, commentary separate |
| `gretil-mandukya-samuels` | [Māṇḍūkyopaniṣad](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_mANDUkyopaniSad-alt.xml) | 12 primary passages, 29 interleaved Kārikā verses retained separately |
| `gretil-prasna` | [Praśnopaniṣad with the commentary ascribed to Śaṃkara](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_praznopaniSad-comm.xml) | Acquired. Segmentation pending |
| `gretil-svetasvatara-brzezinski` | [Śvetāśvataropaniṣad](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_zvetAzvataropaniSad-alt.xml) | 113 text-bearing source nodes |
| `gretil-taittiriya` | [Taittirīya-Upaniṣad with Śaṃkarabhāṣya](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_taittirIyopaniSad-zaMkarabhASya.xml) | 51 text-bearing source nodes |
| `gretil-kausitaki-brahmana` | [Kauṣītakibrāhmaṇa (or Śāṅkhāyanabrāhmaṇa)](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_kauSItakibrAhmaNa.xml) | 6,914 source occurrences, repeated labels preserved |
| `gretil-pancavimsa` | [Pañcaviṃśabrāhmaṇa](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_paJcaviMzabrAhmaNa.xml) | 3,564 source occurrences, repeated labels preserved |
| `gretil-gopatha` | [Gopathabrāhmaṇa](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_gopathabrAhmaNa.xml) | 5,242 source occurrences, repeated labels preserved |

## 3. Saṃhitā and expanded Upaniṣad acquisition

The [Saṃhitā report](samhita-acquisition.md) describes Kauthuma Sāmaveda, Paippalāda Atharvaveda, Mādhyandina Vājasaneyi, Taittirīya and Śaunaka Atharvaveda. The [Upaniṣad report](upanishad-acquisition.md) documents the 108-member source-presence milestone and each important qualification. The [Vedic prose report](vedic-prose-acquisition.md) accounts for all labelled and unlabelled source material in four additional prose witnesses.

### Khilāni and Kāṭhaka additions

The Ṛgveda Khilāni witness is GRETIL's transcription of J. Scheftelowitz's 1906 edition, with input credited to Muneo Tokunaga in March 1995. Its complete header and older notice were inspected. The preserved source declares CC BY-NC-SA 4.0 without a conflicting older restriction. The actual XML bytes were retrieved from `tylergneill/gretil-mirror` at revision `8bac5570c5cdaf3fdaeccd5de1e85e7ea8fbaf63`, blob `c3f9e6c2d14445be15c6229339186b8a3dde5818`. The [live GRETIL header](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_RgvedakhilAni.htm) was checked independently, but byte-for-byte identity with the live XML is not claimed. [The witness manifest](../data/khilani-witness.json) records the actual acquisition and source hash. Its 604 parent records, repeated labels, appendix and ancillary wording remain separately identifiable.

The unaccented Kāṭhaka witness comprises all 53 pages linked by Sanskrit Wikisource's pinned index revision `218056`. [Its manifest](../data/kathaka-witness.json) retains page revisions, contributor-history attribution, file hashes and the captured CC BY-SA 4.0 site declaration. The chapter sources were checked for conflicting notices. No TITUS transcription was imported as this witness. The print edition and accuracy remain unverified. One page's unresolved annotation template is visible and explicitly flagged. The 53 chapter views are source-presence evidence, not a certified critical edition or a completed reading.

### Current licences and earlier notices

The current official Sāmaveda TEI explicitly declares CC BY-NC-SA 4.0. Its embedded 1998 editor notice also limits use, modification and publication. Both statements are retained. This project records the current explicit TEI grant as its acquisition basis, while preserving the older notice and avoiding a claim of unrestricted or commercially permissive reuse. The source does not identify an underlying printed edition.

The Paippalāda TEI has its own CC BY-NC-SA 4.0 declaration, detailed editor credits and qualifications about its heterogeneous source editions. Its scholarly corrections and doubtful readings remain explicit. Neither a later edition nor an inferred clean reading is silently substituted.

The Wikisource sources retain exact response bytes, page IDs, revision IDs, revision timestamps, content hashes and contributor-history links. Their site rights API response is also preserved. The Mādhyandina pages identify a 1929 printed edition whose correspondence still needs direct collation. The accented Taittirīya and Śaunaka sources have unresolved edition attribution. Taittirīya also has extensive private-use font characters that cannot be normalized into guessed Sanskrit.

An unaccented Taittirīya candidate containing a TITUS no-republication notice was excluded. The included accented source is a separately identified witness. No source-specific notice is silently replaced by generic site terms.

### Identity and extent remain distinct from acquisition

A primary-bearing source is now captured for every member of the declared Muktikā list. This does not establish a clean or complete edition of each work. Three navigation-only pages, for Praśna, Darśana and Nṛsiṃhatāpani, remain excluded from primary-acquisition counts.

The Mahānārāyaṇa and Tripādvibhūti-Mahānārāyaṇa identities are separate. Jābāla and Jābāli are separate. Jābāli's captured source is a bounded section in an unproofread compilation. Maitrī's three long source occurrences remain separate versions. Nādabindu's short GRETIL and longer community witnesses are not assumed equivalent. Advayatāraka remains an acquired mixed primary/commentary source awaiting separation.

No modern English translation has been imported as a project translation. Original provisional English study notes distinguish primary Sanskrit, directly consulted commentarial explanations, dictionary evidence and unresolved interpretation.

## 4. Maitrāyaṇī and historical English editions

The acquired Maitrāyaṇī Saṃhitā analytic and plain witnesses are versioned TextGrid objects `49kjp.0` and `49kn5.0`. Both preserve the GRETIL edition header, contributor credits, CC BY-NC-SA 4.0 declaration and earlier scholarly/noncommercial notice. The selected headers do not contain the no-republication clause found in the excluded Taittirīya candidate. The plain file's sandhi restoration is mechanical and does not establish an independent critical edition. [Acquisition and exact partition](maitrayani-acquisition.md).

Historical English editions are preserved through Internet Archive's original OCR derivatives, bibliographic metadata and available scan metadata. The source register records the actual printed edition year, which can differ from catalogue descriptions or preface dates. Aiyar's 1914 collection contributes thirty named Upaniṣads, and Hume's 1921 collection contributes the thirteen principal selections. Griffith and Keith provide the selected Vedic English witnesses. These historical print editions have jurisdiction-scoped public-domain assessments, supported by their captured title pages and the [U.S. Copyright Office duration guidance](https://www.copyright.gov/circs/circ15a.pdf). No modern replacement edition or modern translation is silently included.

English Wikisource's Rigveda transcription retains its own pinned revisions, contribution-history attribution and CC BY-SA 4.0 terms. The public-domain status of Griffith's underlying printed translation is distinct from the rights attached to a later digital contribution. [Rigveda capture evidence](english-rigveda-acquisition.md).

Exact source bytes remain unchanged. Mechanical OCR projections are identified as uncorrected. Commentary, headers, introductions and Latin appendix text are not relabelled Sanskrit primary wording or original project translation. Source capture does not establish that every passage is available in English. The [Vedic source audit](english-veda-source-audit.md) records actual omissions, defective scans and the unrelated magazine rejected despite its Atharvaveda catalogue title.

## 5. Sources recorded for later work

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
