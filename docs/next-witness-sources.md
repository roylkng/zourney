# Next Vedic witnesses: sources and acquisition decisions

Checked 13 December 2026. This is a source-acquisition report. It does not certify complete historical survival, independent collation, word study or translation.

## Acquired: Ṛgvedic Khilāni

The new source is GRETIL's **Ṛgvedakhilāni**, based on J. Scheftelowitz, *Die Apokryphen des Rgveda (Khilani)*, Breslau 1906. The header attributes data entry to Muneo Tokunaga, March 1995, and the TEI version is dated 31 July 2020. The [live GRETIL header](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_RgvedakhilAni.htm) was inspected separately from the retrieved file.

Its licence states: “Distributed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.” The complete TEI and legacy headers were inspected. No conflicting source-specific prohibition on republication was found in those headers. Attribution and the noncommercial/share-alike conditions remain attached to this witness.

| Provenance field | Value |
|---|---|
| Primary source | [GRETIL XML](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_RgvedakhilAni.xml) |
| Actual retrieval | [Pinned GitHub mirror file](https://github.com/tylergneill/gretil-mirror/blob/8bac5570c5cdaf3fdaeccd5de1e85e7ea8fbaf63/gretil/corpustei/sa_RgvedakhilAni.xml) |
| Mirror revision | `8bac5570c5cdaf3fdaeccd5de1e85e7ea8fbaf63` |
| Git blob | `c3f9e6c2d14445be15c6229339186b8a3dde5818` |
| Local source | `corpus/vendor/gretil/sa_RgvedakhilAni.xml` |
| Byte length | 174,734 |
| SHA-256 | `5c1f2a480dc9a4193f531a23b07169584adb8024ca2e7924d1a84226d24f2932` |

The exact pinned mirror bytes were preserved. They have not been compared byte for byte with the live GRETIL XML. The selected revision precedes the mirror's base-URL rewrite. The source's editorial declaration reports silent correction of apparent errors. A digitally available edition must therefore remain distinguishable from a diplomatic manuscript transcription.

### Structural facts checked locally

The file has **604 labelled parent blocks**: 593 verse groups and 11 prose blocks. These contain 588 distinct parent labels because 16 labels occur twice. There are also 12 unlabelled prose blocks and six headings. These are measurements of this file, not independent proof of a complete ancient corpus.

Of the 584 `RvKh` parent occurrences, 582 use three-part addresses and two use four-part addresses: `RvKh_2.14.9.1` and `RvKh_2.14.9.2`. The 20 `KhKh` occurrences belong to the **Khila-Khila appendix** and use two-part addresses. Both namespaces and every address component are preserved. Nested verse lines are not counted again as parent units.

The completed import also preserves 49 text slots outside the parent blocks, comprising 3,733 characters of Sanskrit variants, orphan lines and editorial material. Together with the 18 original unlabelled blocks, these form 67 related source items. A further 686 formatting slots permit exact reconstruction of all 94,060 parsed body characters. See [the import audit](../data/khilani-import-audit.json). These recovered fragments are source-accounting findings, not newly discovered ancient text.

Acquisition establishes a source snapshot. It does not establish independent print collation or completed reading. Import and reading progress are recorded in their own manifests.

## Previously missing Saṃhitā witnesses: verified routes

The Kāṭhaka source-presence gap has now been addressed with the separately pinned community witness below. Five of these six named targets still lack an acquired witness. The [current coverage table](current-vedic-coverage.md) is regenerated from actual files.

| Work | Source actually inspected | Acquisition decision or remaining check |
|---|---|---|
| Maitrāyaṇī Saṃhitā | GRETIL [analytic text](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/maitrs_au.htm) and [plain text](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/maitrs_pu.htm) | Real machine-readable text, based on Schroeder 1881–1886. The plain version mechanically restores sandhi. Its header inherits TITUS scholarly/noncommercial terms. Public redistribution has not been established. |
| Kāṭhaka Saṃhitā | TITUS [single-file text](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/ks/kst.htm) | A complete-text route is labelled in the TITUS catalogue. The body includes Sanskrit, accents and editorial footnotes. Keep its Schroeder/Fushimi/Gippert provenance. TITUS republication status remains unresolved. A separately assessed Wikisource route is described below. |
| Kapiṣṭhala-Kaṭha Saṃhitā | TITUS [collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/kaps/kaps.htm) and [first chapter with source header](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/kaps/kaps001.htm) | Actual Sanskrit is present. The header uses Raghu Vira's 1968 edition and explicitly warns that 1932 numbering differs. Capture surviving fragments as fragments. TITUS republication status remains unresolved. |
| Sāmaveda, Jaiminīya | IGNCA [Jaiminīya page](https://vedicheritage.gov.in/samhitas/samaveda-samhitas/jaiminiya-samhita-2/) | The retrieved page exposes a chapter heading and navigation. A complete machine-readable Saṃhitā was not obtained. The Wikisource branch index's Saṃhitā link was a redlink when checked, not an acquired text. |
| Sāmaveda, Rāṇāyanīya | IGNCA [Rāṇāyanīya page](https://vedicheritage.gov.in/samhitas/samaveda-samhitas/ranayaniya-samhita/) | Navigation for Pūrvarcika and Uttararcika is visible. That alone does not establish a complete textual witness or complete chant coverage. Verify the actual payloads and source-specific rights. |
| Vājasaneyi Saṃhitā, Kāṇva | IGNCA [Kāṇva Saṃhitā page](https://vedicheritage.gov.in/samhitas/yajurveda/vajasaneyi-kanva-samhita/) | A work page with related literature is present. No complete downloadable machine-readable witness was verified in this pass. This remains a project acquisition gap, not a finding of historical loss. |

## Rights distinction for TITUS and derivative copies

The [TITUS notice](https://titus.uni-frankfurt.de/texte/texte2.htm) says texts “can be used freely for scholarly purposes” and “must not be used for any kind of commercial usage”. It requires source, editor and date attribution. Some resources are restricted to project members.

That notice is evidence for scholarly use. It does **not**, by itself, clearly establish permission to republish complete files in a public Git repository. No TITUS source from this research pass was added to the repository. Links and bibliographic metadata can support further work while the redistribution question remains unresolved.

The [Wikisource Maitrāyaṇī index](https://sa.wikisource.org/w/index.php?title=कृष्णयजुर्वेदः/मैत्रायणीसंहिता&oldid=410465) explicitly identifies TITUS as its original typed source and links a scan for correction. Its generic Creative Commons footer therefore does not settle the upstream source's terms. Resolve the provenance and permissions before treating that transcription as a clean replacement.

The [Wikisource unaccented Kāṭhaka index](https://sa.wikisource.org/w/index.php?title=काठकसंहिता_(विस्वरः)&oldid=218056) provides 40 sthānaka and 13 vacana links. All 53 linked pages have now been fetched and retained with exact revisions, source hashes and contributor histories in [the witness manifest](../data/kathaka-witness.json). The source site declares CC BY-SA 4.0, and the captured wikitext contains no explicit conflicting restriction. Underlying printed-edition provenance remains unverified. This is a source-presence milestone, not a complete critical edition.

The reader exposes 53 chapter-scale views. Sthānaka 37 retains unresolved annotation-template markup. Sthānaka 13 preserves the colophon spelling `काइके`. Two pages contain two poem blocks, all of which are retained. The [independent source audit](../data/kathaka-source-audit.json) accounts for all 821,245 acquired wikitext characters. These views add no canonical verse or reading-completion count.

## Brāhmaṇa and Āraṇyaka routes

The following exact source routes were resolved. These rows identify next inspection targets and do not mark them as acquired or cleared for republication.

| Target | Exact route | Material limit |
|---|---|---|
| Aitareya Brāhmaṇa | [TITUS full body](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/rv/ab/abt.htm) | Actual text and Aufrecht 1879 source header inspected. Scholarly-use terms require a separate redistribution decision. |
| Aitareya Āraṇyaka | [TITUS collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/rv/aa/aa.htm) | Public HTML route in the institutional catalogue. Full body extent has not been audited here. |
| Jaiminīya Upaniṣad Brāhmaṇa | [TITUS collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/jub/jub.htm) | Public HTML route exists. Preserve it separately from the Jaiminīya Brāhmaṇa and embedded Kena Upaniṣad. |
| Mantra / Chāndogya Brāhmaṇa | [TITUS collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/manb/manb.htm) | Determine the edition's scope before equating the Mantra text with the entire Chāndogya textual complex. |
| Devatādhyāya Brāhmaṇa | [TITUS collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/dab/dab.htm) | Actual chapter text is available. Complete extent and redistribution remain to be checked. |
| Vaṃśa Brāhmaṇa | [TITUS collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/vb/vb.htm) | Public catalogue route. No new corpus capture in this pass. |
| Taittirīya Brāhmaṇa | [TITUS collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/tb/tb.htm) | Public HTML route. The restricted plain-text route is a different access path. |
| Taittirīya Āraṇyaka | [TITUS collection](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/ta/ta.htm) | The institutional catalogue specifies only prapāṭhakas 1, 4 and 5 for this HTML resource. It cannot close the whole-work gap. |

The [GRETIL index](https://gretil.sub.uni-goettingen.de/gretil.html) supplies Śatapatha Mādhyandina books **1–11 and 13–14**, explicitly omitting book 12. The TITUS catalogue instead distinguishes a complete version incorporating book 12. A GRETIL-only import must retain that missing-book status. The GRETIL index does not offer converted TEI files for most of the above prose targets. A catalogue entry should not be mistaken for an available XML file.

An additional [Wikisource Jaiminīya Upaniṣad Brāhmaṇa index](https://sa.wikisource.org/w/index.php?title=जैमिनीयोपनिषद्ब्राह्मणम्&oldid=403949) links four chapters. The first contains substantial numbered Sanskrit. Its declared typed source is [Peter Freund's Brāhmaṇa directory](https://peterffreund.com/Vedic_Literature/Vedic%20Literature%20Unicode/Brahmana%20Loop/Brahmanas/). Check that upstream transcription's edition and rights before import. The existence of this resource does not establish that the related Jaiminīya Saṃhitā is present.

## Legibility repair route

The [TITUS Taittirīya Saṃhitā body](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/ts/tst.htm) is a legible accented witness based on Weber 1871–1872, edited electronically by Makoto Fushimi with a TITUS version by Jost Gippert. It contains variant apparatus as well as the main text. It can be consulted for source comparison when resolving the existing private-use glyph problem. Do not replace unknown characters by guessed matches, merge readings across editions, or treat comparison access as permission to redistribute that complete file.

## Next concrete actions

1. Establish named printed editions for Kāṭhaka and separate its remaining annotation markup before detailed passage study.
2. Establish a redistribution basis or a fresh transcription from a suitable edition for the TITUS-dependent gaps.
3. Audit the Kāṇva, Jaiminīya and Rāṇāyanīya payloads beyond their catalogue pages, including musical and oral material as distinct evidence types.
4. Resolve the existing Taittirīya glyph problem against attributable evidence.
5. Continue contextual word study, with acquisition, legibility, collation and independent review measured separately.
