# Śatapatha book 12: separate Wikisource witness

The pinned TextGrid/GRETIL collection contains books 1–11 and 13–14. Book 12 remains absent from that digital witness. A separately attributed Sanskrit Wikisource transcription now makes book 12 available as 29 whole brāhmaṇa source views. No Wikisource wording has been inserted into TextGrid records.

## Captured extent

The [book index at revision 267389](https://sa.wikisource.org/w/index.php?oldid=267389) links nine chapter indexes. Those indexes contain editorial summaries and link the 29 primary brāhmaṇa pages. The chapter summaries do not contribute primary source views.

| Chapter | Captured brāhmaṇa pages |
|---|---:|
| 12.1 | 4 |
| 12.2 | 4 |
| 12.3 | 5 |
| 12.4 | 4 |
| 12.5 | 2 |
| 12.6 | 1 |
| 12.7 | 3 |
| 12.8 | 3 |
| 12.9 | 3 |
| Total | 29 |

The 29 primary pages contain 30 poem blocks. The 12.5.2 source splits its wording into two blocks around modern image markup. Both blocks remain in source order.

Acquisition retains 60 exact API response files. These include the pinned book index, all nine pinned chapter indexes, all 29 pinned primary revisions, site rights evidence, discovery responses and contributor histories for all 39 logical pages. The histories contain 173 revision records, beginning at each captured revision and continuing through the oldest revision returned by the API. Source page, oldid and contributor-history links remain available in the manifest.

The complete wikitext of the 29 primary pages contains 102,131 characters. The retained primary source spans contain 98,591 characters before display formatting. The reader displays 97,862 characters after removing wiki layout and rendering the label of one external link. These are character counts, not paragraph or mantra counts.

## Preserved source qualifications

The source views retain 458 literal numeric labels. These support source inspection without establishing canonical paragraph segmentation.

| Source location | Observation | Treatment |
|---|---|---|
| 12.1.1 | The first full numeric label follows a dash without double-danda delimiters. | Exact formatting remains in the source. The label inventory includes it. |
| 12.1.3 | The source prints bare `॥११॥` between full addresses ending in 10 and 12. | The abbreviated label is retained. No full address is supplied. |
| 12.7.2 | The source prints bare `॥१८॥` between full addresses ending in 17 and 19. | The abbreviated label is retained. No full address is supplied. |
| 12.9.3 | A paragraph beginning `स वा एष आत्मैव` has no numeric label between source labels 13 and 15. | All wording is retained. No label 12.9.3.14 is invented. |

Seven modern image links, two inline reference notes and two trailing `टिप्पणी` blocks are excluded from the primary display. The raw captures, source annotations and related source material retain them. No Sanskrit spelling, punctuation, apparent defect, heading or colophon within the selected primary blocks has been corrected.

The witness is an unaccented community transcription. Its printed edition, manuscript descent and critical completeness have not been independently verified. Mapping to the Mādhyandina work is provisional, based on the source index and internal book addresses. Capturing every linked digital page does not establish that every historical paragraph survives accurately.

## Files and verification

- `data/satapatha-wiki-witness.json` records exact revisions, response hashes, content hashes, rights evidence, source warnings and contributor histories.
- `corpus/vendor/wikisource/satapatha-12/` preserves all original responses.
- `corpus/source-views/satapatha-wikisource-12.jsonl` contains the 29 reading views.
- `data/satapatha-wiki-source-audit.json` assigns every primary-page source character to a contiguous, nonoverlapping partition.
- `scripts/import_satapatha_wiki.py` creates views from pinned captures.
- `scripts/validate_satapatha_wiki.py` independently checks index inventory, response integrity, source boundaries, all primary wording, display conversion, numbering qualifications and provenance.

The validator passes with 29 source views, 30 primary blocks, 102,131 audited source characters and all 458 numeric labels retained. Every view explicitly contributes zero normalized passages, zero reading records and zero independent-review claims.

Reuse follows the captured [Sanskrit Wikisource rights declaration](https://sa.wikisource.org/w/api.php?action=query&format=json&meta=siteinfo&siprop=rightsinfo): Creative Commons Attribution-ShareAlike 4.0. Contributor attribution and pinned revision links must accompany the derived transcription.
