# Upaniṣad scope, missing reader access and work identity

Status: 13 December 2026. This is a source and scope audit, not a claim that the Upaniṣads have been thoroughly read. The identification judgments are provisional AI work. Independent human reviews added: **0**.

## What was actually missing

The previous reader had normalized records for **22 of the 108 named Muktikā members**. Some of those records are explicitly whole-work blocks or unresolved source occurrences, so even this number does not mean 22 texts have canonical verse segmentation. The other **86 members** were represented by captured source files, but those files were outside the reader's normalized index. Their absence from passage navigation did not demonstrate that the Sanskrit had been lost or was unavailable. It demonstrated an unfinished display and source-boundary layer.

There was also a real identity error. A captured page titled *Nārāyaṇopaniṣad* contained the **Nārāyaṇa-sūkta with Marathi interpretation**, beginning `सहस्त्रशीर्षं देवं`. A matching page title was insufficient evidence for Muktikā member 18. The earlier unqualified claim of all 108 acquired identities was therefore too strong.

The current correction preserves that page unchanged under `narayana-sukta`. A separate pinned compilation contains the Nārāyaṇa Upaniṣad beginning `अथ पुरुषो ह वै नारायणोऽकामयत` and ending in its own Nārāyaṇātharvaśiras colophon. Only that bounded section is now assigned to `narayana-upanishad`. It is an unproofread OCR witness, so the fix establishes provisional work identity and source presence, not a critical text or certified completeness. See the [original misleadingly titled revision](https://sa.wikisource.org/w/index.php?oldid=37926) and the [replacement compilation revision](https://sa.wikisource.org/w/index.php?oldid=142388).

## What this change makes available

| Layer | Current result | What it establishes |
|---|---:|---|
| Muktikā members with normalized reader records | 22 | Source-specific navigation exists, sometimes as whole-work blocks |
| Previously raw-only Muktikā members with new source views | 86 | Their captured wording is available for inspection |
| Whole-source views | 88 across 87 work identities | Includes two Jābāla witnesses and the separate corrected Nārāyaṇa-sūkta |
| Views classed as primary blocks | 86 | Primary wording with retained invocations, headings and colophons |
| Views classed as mixed primary and commentary | 2 | Advayatāraka and the Nārāyaṇa-sūkta source explicitly retain mixed material |
| Newly added canonical passages or reading records | 0 | Display does not advance study completion |
| Newly added independent human reviews | 0 | Software checks and another AI pass do not substitute for a human review |

These counts are reproducible from `data/upanishad-scope-108.json`, `corpus/normalized/`, `corpus/source-views/upanishad-source-views.jsonl` and `data/source-view-audit.json`.

The importer selects exact character spans from pinned source revisions. Display cleanup removes presentation markup separately. Each view retains its raw selected text, source path, revision, checksum, source notes and annotations. The audit partitions the entire underlying page, including excluded translations, navigation and adjacent works. The independent validator reconstructs all **928,988 source characters** represented in this source-view audit. It does not grade Sanskrit correctness.

Actual content was checked for internal work labels and distinctive openings. The resulting 88 assessments comprise 81 internal-colophon matches with openings recorded, six distinctive-incipit matches and one corrected sūkta identity. The confidence label is `provisional_high` for the identified Upaniṣad witnesses. That means the internal Sanskrit supports the assigned work. It does not mean a named edition has been collated or every version of that work has been acquired.

Several boundaries remain deliberately visible. Advayatāraka interleaves commentary. Sūrya's separately headed Hindi translation is outside the Sanskrit view. Akṣi has an inconsistent final title spelling. The Bhāvanā witness says Bhāva in its title and ending despite its recognizable Śrīguru and Śrīcakra content. Sāvitrī retains inline alternative readings. None of these source spellings has been silently repaired.

## Why 108 is not a universal total

The Muktikā's 108-name list is one declared traditional collection. Our principal selection of 13 is a project reading priority within that larger list. Neither set exhausts all manuscripts or texts ever called *Upaniṣad*. The pinned [Muktikā source](https://sa.wikisource.org/w/index.php?oldid=333651) supplies the named milestone. It does not justify treating every other named text as nonexistent.

Manuscript collections also use other boundaries. The *New Catalogus Catalogorum* records a 52-Upaniṣad Atharvaveda anthology beginning with Muṇḍaka and ending with Āśrama. Some witnesses of that collection are incomplete. This is evidence for a different anthology, not a second universal canon. [NCC I, printed p. 111b](https://vmlt.in/ncc/1?page=75).

The practical unit of acquisition must be **a named work, a specified witness and a stated extent**. Counting titles alone can count aliases twice. Counting a whole web page as one primary work can mix scripture with commentary. Counting a source paragraph as one verse can fabricate a canonical denominator.

## Meaningful candidates outside the declared 108

The following are evidence-backed additions to the research inventory. They are not an exhaustive list. A catalogue attestation establishes that a manuscript or edition was recorded. It does not establish its current accessibility, its date of composition or permission to redistribute a modern transcription. The machine-readable register is `data/upanishad-extended-scope.json`.

| Candidate or textual family | Concrete evidence | Acquisition decision |
|---|---|---|
| **Ārṣeyopaniṣad** | NCC records Adyar witnesses and BORI manuscript 5 of 1919–24. It describes a five-ṛṣi dialogue. [NCC II, pp. 181a–b](https://vmlt.in/ncc/2?page=128) | Named candidate. Keep separate from Ārṣeya Brāhmaṇa and the uncertain Ārṣeyabrāhmaṇopaniṣad title. |
| **Chāgaleyopaniṣad** | Adyar witnesses and BORI manuscript 6 of 1919–24 are recorded. [NCC VII, p. 110a](https://vmlt.in/ncc/7?page=79) | Named candidate with manuscript locators. A school-name resemblance does not establish the text's antiquity. |
| **Bāṣkalopaniṣad / Bāṣkalamantropaniṣad** | NCC treats the names together and records Adyar witnesses plus Schrader's 1908 edition with a vṛtti. [NCC XIII, p. 309a](https://vmlt.in/ncc/13?page=171) | One candidate identity with aliases. Keep primary text and vṛtti separate. |
| **Śaunakopaniṣad** | BORI's catalogue no. 999 describes a complete eight-leaf witness and gives its opening and closing. [Gode, pp. 212–213](https://www.jainqq.org/booktext/Descriptive_Catalogue_Of_Manuscripts_Vol_26/018102) | Named candidate. It is not the Śaunaka Atharvaveda Saṃhitā. |
| **Nīlarudropaniṣad** | Adyar and Alwar manuscript records are listed separately from a Nīlarudrasūkta entry. [NCC X, p. 181b](https://vmlt.in/ncc/10?page=121) | Compare exact incipit and extent before merging the sūkta and Upaniṣad titles. |
| **Kaulopaniṣad** | NCC records several witnesses, including BORI 18 of 1895–98, and warns that some same-title manuscripts contain different texts. [NCC V, p. 114b](https://vmlt.in/ncc/5?page=65) | Acquire by witness. Kaula, Kaulika, Kula and Mantra titles need comparison, not automatic multiplication. |
| **Gaṇeśa-tāpinī, pūrva and uttara** | NCC separately catalogues the two divisions and notes that an undivided title may denote either or both. [NCC V, p. 272a](https://vmlt.in/ncc/5?page=156) | Keep distinct from the already captured Gaṇapati/Atharvaśīrṣa member. Bound the two divisions explicitly. |
| **Yogarājopaniṣad** | BORI catalogue nos. 884–885 give manuscript beginnings and endings. [Gode, pp. 139–140](https://www.jainqq.org/booktext/Descriptive_Catalogue_Of_Manuscripts_Vol_26/018102) | Named candidate. Do not substitute the different Yogatattva or Yogaśikhā members. |
| **Rādhātāpinī / Rādhikātāpanī** | BORI catalogue nos. 906–907 record closely related named witnesses among the Upaniṣads. [Gode, pp. 151–153](https://www.jainqq.org/booktext/Descriptive_Catalogue_Of_Manuscripts_Vol_26/018102) | One candidate family until the witnesses are compared. The catalogue's Vedic attribution is a transmitted claim. |
| **Allopaniṣad** | NCC records manuscripts and discusses Sanskrit-Islamic religious vocabulary. [NCC I, p. 410b](https://vmlt.in/ncc/1?page=252) | Include in the wider history of texts named Upaniṣad. The title alone establishes neither early Vedic origin nor the catalogue's proposed authorship context. |

The NCC is a University of Madras scholarly catalogue. The linked Vande Mataram Library pages are a digital presentation of its entries, not the original holding libraries. The BORI catalogue is P. K. Gode's *Descriptive Catalogue*, volume I, part III, serial 26, published in 1987. The linked site is a third-party reproduction. These catalogue pages are used as research references only, not imported as primary-text corpus files.

## Variants and aliases that should not inflate the count

| Identity problem | Evidence and consequence |
|---|---|
| **Āśrama versus Bhikṣuka** | NCC describes a four-section Āśrama text and witnesses called Bhikṣuka containing only the fourth section with differences. This is a real extent question, not permission to declare two unrelated complete works. Its reported Veda affiliations also differ between editions. [NCC II, pp. 212a–b](https://vmlt.in/ncc/2?page=146) |
| **Caturvedopaniṣad** | The catalogue describes a shorter Mahopaniṣad form with an Atharvaśiras appendix. Track a composite or variant witness and its component relations. [NCC VI, p. 333a](https://vmlt.in/ncc/6?page=227) |
| **Advaitopaniṣad** | NCC has two entries under this title. One refers to a commented text. Another refers to Māṇḍūkya/Gauḍapāda material. A bare title is not enough to identify a new independent Upaniṣad. [NCC I, p. 139b](https://vmlt.in/ncc/1?page=91) |
| **Brahmabindu versus Amṛtabindu** | The repository already preserves a separately named GRETIL Brahmabindu witness. Its relation to the Amṛtabindu member is recorded as unresolved rather than silently merged. [GRETIL witness](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_brahmabindUpaniSad.xml) |
| **Mahānārāyaṇa titles** | The acquired Taittirīya-associated witness is separate from the Tripādvibhūti-Mahānārāyaṇa identity used for Muktikā member 52. Both remain explicit in the repository's identity notes. [Captured ordinary Mahānārāyaṇa](https://sa.wikisource.org/w/index.php?oldid=400459) |
| **Śivasaṃkalpa** | A separately named GRETIL witness is already acquired outside the 108 list. Its source extent is preserved. It must not be reduced automatically to another source's short mantra selection. [GRETIL witness](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_zivasaMkalpopaniSad.xml) |

The same rule applies within the 108: Īśa and Bṛhadāraṇyaka recensions, the three source presentations of Maitrī, alternative Nāda-bindu extents, and pūrva/uttara divisions require comparisons among specified witnesses. Having one candidate witness is not complete coverage of that work's textual history. Repository examples and unresolved source boundaries are recorded in `docs/upanishad-acquisition.md` and `data/upanishad-witnesses.json`.

## “Upaniṣad-Brāhmaṇa” is also a corpus relationship

Jaiminīya Upaniṣad Brāhmaṇa is a substantial Sāmaveda text, already a separate work in the wider Vedic catalogue. GRETIL lists it under Brāhmaṇa. Kena corresponds to its 4.18–21 in the numbering cited by Patrick Olivelle. Acquiring standalone Kena therefore does not acquire the whole Jaiminīya collection. Acquiring the whole collection should not double-count Kena as a newly discovered independent text. Sources: [GRETIL index](https://gretil.sub.uni-goettingen.de/gretil.html), [Olivelle, *The Early Upaniṣads*, Kena chapter, pp. 363–371](https://doi.org/10.1093/oso/9780195124354.003.0007).

Genre labels can overlap across textual traditions. The repository therefore records named works and containment relationships rather than forcing every title into one exclusive modern box. Traditional Muktikā Veda assignments remain separate from historically supported school affiliation and actual physical containment in a Brāhmaṇa or Āraṇyaka witness.

## What remains unfinished

The reader-access gap is now addressed by a separate source-view layer. The scholarly work remains substantial: establish named printed editions for community witnesses, collate uncertain identities and source endings, segment passages only where their boundaries are defensible, compare recensions, translate continuously, account for every source word and obtain independent reviews. The new candidate register also exposes a wider acquisition queue beyond the Muktikā milestone.

No single “all Upaniṣads complete” percentage is justified until its denominator states whether it means list members, named works, recensions, manuscript witnesses, passages, source words or independently reviewed interpretations. The project can report each dimension accurately without pretending they are interchangeable.
