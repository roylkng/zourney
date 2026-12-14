# Additional Sanskrit Vedic prose witnesses

Acquired on 14 December 2026. This tranche adds 142 qualified source-page views across six Vedic prose work identities. It preserves 43 exact API-response files, 152 distinct page identities, their pinned revision identifiers and contributor attribution. It adds no canonical Sanskrit passage records, English translations, completed readings or independent human reviews.

The exact source register is `data/more-vedic-prose-witnesses.json`. The display and source layers are in `corpus/source-views/more-vedic-prose.jsonl`. Every source character is accounted for by `data/more-vedic-prose-import-audit.json`.

## Extent and identity

| Source ID | Work ID | Views | Captured extent and limit |
| --- | --- | ---: | --- |
| `wikisource-aitareya-brahmana-prose` | `aitareya-brahmana` | 8 | All eight pañcikā bodies linked by the pinned index. Source completeness and printed-edition accuracy remain unverified. |
| `wikisource-aitareya-aranyaka-prose` | `aitareya-aranyaka` | 1 | The single source body contains all five āraṇyaka colophons. Its own notice describes an OCR conversion. |
| `wikisource-taittiriya-brahmana-unaccented` | `taittiriya-brahmana` | 1 | Unaccented body from source marker 1.1.1.1 through 3.12.9.8. Seven malformed identifier lines remain unchanged. |
| `wikisource-taittiriya-aranyaka-unaccented` | `taittiriya-aranyaka` | 10 | Eight directly indexed prapāṭhakas, a mixed Bhṛguvallī source associated with chapter 9, and a linked Mahānārāyaṇa source associated with chapter 10. This is a composite collection with unresolved edition identity. |
| `wikisource-jaiminiya-brahmana` | `jaiminiya-brahmana` | 121 | All body targets linked from the three kāṇḍa indexes, including one redirect. Source numbering defects remain explicit. |
| `wikisource-satapatha-kanva-excerpts` | `shatapatha-brahmana-kanva` | 1 | Only source-labelled sections 3.2.9 and 3.2.10. This is a known partial witness and does not establish acquisition of the whole Kāṇva recension. |

The upstream entry points are pinned as follows. Every individual child body has its own pinned revision URL in the manifest.

| Entry point | Page ID | Pinned revision |
| --- | ---: | --- |
| Aitareya Brāhmaṇa index | 15875 | [326475](https://sa.wikisource.org/w/index.php?oldid=326475) |
| Aitareya Āraṇyaka body and index | 13359 | [415855](https://sa.wikisource.org/w/index.php?oldid=415855) |
| Taittirīya Brāhmaṇa body | 12615 | [417993](https://sa.wikisource.org/w/index.php?oldid=417993) |
| Taittirīya Āraṇyaka index | 13196 | [403939](https://sa.wikisource.org/w/index.php?oldid=403939) |
| Jaiminīya Brāhmaṇa index | 15844 | [215254](https://sa.wikisource.org/w/index.php?oldid=215254) |
| Kāṇva Śatapatha excerpts | 117618 | [415400](https://sa.wikisource.org/w/index.php?oldid=415400) |

## Rights and attribution

The captured Sanskrit Wikisource [rights declaration](https://sa.wikisource.org/w/api.php?action=query&format=json&meta=siteinfo&siprop=rightsinfo) identifies [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Its exact bytes are preserved in `corpus/vendor/wikisource/more-vedic-prose/siteinfo-rights.json`. The source views carry `CC-BY-SA-4.0`, the license link and their revision and contributor-history URLs. They must retain attribution and applicable ShareAlike conditions when reused.

For every captured page, the manifest links a captured public list of registered contributors, the anonymous-contributor count, and the page-history URL. Original bibliographic notices and contributor credits remain in the raw page bodies. This attribution capture is not a download of every historical revision. The Wikisource declaration does not establish independent verification of each underlying printed edition or its textual descent. No public-domain determination for the community transcription is substituted for its stated license.

## Source-specific findings

### Aitareya Brāhmaṇa

All eight pañcikā targets in the pinned index are acquired. The index credits Peter Freund's HTML and notes that a later RTF contains a complete transcription. That source-history qualification is retained. Capturing every linked page does not resolve the extent of the earlier HTML witness or prove the community text complete.

Explicit Sāyaṇa commentary and modern notes occur within several bodies, including pañcikās 3, 4 and 6. They are separated by exact source spans, retained as annotations and excluded from the primary display. Internal labels, headings, colophons, references and spelling are preserved. No canonical paragraph reconstruction is inferred from the page divisions.

### Aitareya Āraṇyaka

The generic index page also contains the actual full body. The selected envelope begins at its opening `<big>` tag and ends before the English conversion notice. It includes the opening prayer that precedes the first `<poem>` block. Selecting only poem blocks would have omitted that wording.

The source describes conversion from an Ānandāśrama, Pune edition using Indsenz Sanskrit OCR. The final fifth-āraṇyaka colophon and the source notice are preserved in their respective layers. This acquisition does not claim OCR correction or collation against the printed scan. The embedded Aitareya Upaniṣad remains part of the parent witness and does not create a second independent work acquisition.

### Taittirīya Brāhmaṇa

The body contains 1,820 raw `VERSE:` identifier lines. Of these, 1,813 follow the source's usual four-component address pattern. Seven do not:

```text
VERSE: 9 { 2.1.3.}
VERSE: 5 { 2.6.3.13)
VERSE: 5 {!} { 2.6.4.18}
VERSE: 6 {!} { 2.6.4.19}
VERSE: 4 {!} { 2.6.7.36}
VERSE: 5 {!} { 2.6.7.37}
VERSE: 6 {!} { 2.6.7.38}
```

The JSON retains the exact original lines, including trailing spaces. Braced material on any `VERSE:` line is retained even when malformed. The importer separates 607 other non-address braced source variants as apparatus. It does not silently select a critical reading, repair underscores or normalize source spelling. The count of source identifier lines is not a count of verified canonical passages.

### Taittirīya Āraṇyaka

The index associates all three Taittirīya Upaniṣad vallīs with prapāṭhaka 9 even though its directly indexed chapters 7 and 8 already contain the first two vallīs. The extra Śikṣāvallī and Brahmānandavallī pages are captured as overlapping reference parallels and do not inflate the ten views.

The linked Bhṛguvallī contains unmarked classical commentary interleaved with primary wording. Its single view is explicitly `mixed_primary_commentary`. This tranche does not reconstruct a primary-only chapter 9 from that page.

The chapter 10 child page is only a short external link. Its observed destination, [Mahānārāyaṇa at revision 400459](https://sa.wikisource.org/w/index.php?oldid=400459), is captured separately. The linked page has two successive Sanskrit text copies. Both remain in source order within one view. They are not claimed as two chapters or independently established recensions. The second copy retains conversion artifacts including braced backslash notation and double-hash marks.

Chapters 1 and 2 retain an opening invocation for the following chapter at their ends. The import does not turn these invocations into additional completed chapters. Chapter 6's in-body bibliographic notice is kept outside the primary display. It records the source editions and named transcription and conversion contributors. The manifest preserves those exact credits without certifying a uniform printed edition for this composite collection.

### Jaiminīya Brāhmaṇa

The three kāṇḍa indexes contain 37, 45 and 39 linked body targets. A decorative image link in the second index is preserved in the index capture but is not treated as scripture. All 121 body targets are followed.

One target in kāṇḍa 2 redirects from a title ending `३२१-` to one ending `३२१-३४०`. The destination's actual labels are 2.321 through 2.330. The separately linked 2.331 through 2.340 body is also acquired. The redirect, misleading title and actual labels remain distinct.

The source contains 1,192 raw numeric label occurrences, of which 1,191 are unique. This is an observation about the witness, not a canonical passage inventory. The following defects are retained:

| Source location | Observed wording or defect |
| --- | --- |
| Kāṇḍa 1, first source page | Mixed-digit label `1.९` |
| Kāṇḍa 1, source 331–340 | `1.325` occurs again between labels 1.334 and 1.336 |
| Kāṇḍa 1, source 351–360 | Bare label `356` without the book prefix |
| Kāṇḍa 2, source 91–100 | Bare label `95` |
| Kāṇḍa 2, source 261–270 | Bare label `264` |
| Kāṇḍa 3, source 261–270 | Label 3.264 closes with a single danda |

Terminal internal labels are 1.364, 2.442 and 3.386. The final page's modern typing-date notice is preserved outside the primary display. Complete coverage of these pinned indexes does not prove complete historical text or establish a critical edition.

### Kāṇva Śatapatha Brāhmaṇa

The source's broad title conceals its small extent. Only sections 3.2.9 and 3.2.10 are present. The manifest and views mark `known_partial_no_whole_work_capture`. These excerpts remain separate from the Mādhyandina recension and leave the wider Kāṇva acquisition gap open.

## Character accounting and validation

The 142 views account for 2,465,680 raw page characters. Of these, 2,313,100 belong to the selected source wording after explicitly marked annotation removal. Every character belongs to exactly one audited span: heading/navigation, selected wording, classified annotation or footer. The untouched envelope plus its prefix and suffix reconstructs the original source page exactly.

There are 141 primary-bearing views and one mixed primary/commentary view. Separated annotation counts are 496 references, 26 image blocks, four Sāyaṇa commentary blocks, two modern commentary blocks and 607 braced source variants. All excluded wording remains available with its exact source range and hash. Display conversion removes layout markup and does not normalize Sanskrit letters, accents, source identifiers or apparent textual errors.

Run:

```bash
python scripts/import_more_vedic_prose.py
python scripts/validate_more_vedic_prose.py
```

`validate_more_vedic_prose(root)` does not call the importer. It independently checks all 43 raw hashes and lengths, all 152 page identities and pinned revisions, attribution snapshots, rights evidence, index-following coverage, complete character partitions, exact source reconstruction and every recorded source label. A separate HTML parser checks that the display projection preserves all letters, combining marks and numeric characters in source order. Specific gates retain the seven malformed Taittirīya identifier lines, Jaiminīya label defects and redirect mismatch, the mixed Bhṛguvallī, both Mahānārāyaṇa copies and the partial Kāṇva extent.

The validator passes for this tranche. Its success establishes acquisition and transformation integrity for these captured sources. It does not establish philological accuracy, verified canonical alignment, independent human review or completed study.
