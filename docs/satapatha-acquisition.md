# Śatapatha Brāhmaṇa source acquisition

Acquisition date: 14 December 2026.

The archive now preserves thirteen versioned Sanskrit book components of the Mādhyaṃdina Śatapatha Brāhmaṇa from TextGrid/GRETIL. The captured TextGrid series contains books 1–11 and 13–14. **Book 12 is absent from that series.** The exact editions, source URLs, byte hashes and TextGrid fixity metadata are recorded in the [witness manifest](../data/satapatha-witnesses.json). [Institutional source catalogue](https://www.textgridrep.org/search?filter=format:text/xml&filter=project.id:TGPR-2ba9cb1b-9602-202d-71ce-67e63a29de55&filter=work.vocab.eltec.corpusCollection:veda&filter=work.vocab.subject.bk:18.67&limit=50&mode=list&order=desc:issued&query=).

## What is preserved

| Book | Exact TextGrid revision | Labelled source units |
|---|---|---:|
| 1 | 49khv.0 | 835 |
| 2 | 49kmn.0 | 548 |
| 3 | 49khz.0 | 859 |
| 4 | 49kj2.0 | 649 |
| 5 | 49kh7.0 | 470 |
| 6 | 49kmr.0 | 529 |
| 7 | 49khb.0 | 398 |
| 8 | 49khf.0 | 437 |
| 9 | 49khj.0 | 402 |
| 10 | 49kmb.0 | 369 |
| 11 | 49khn.0 | 437 |
| 13 | 49khr.0 | 430 |
| 14 | 49kj5.0 | 831 |
| **Total** | **13 separate versioned objects** | **7,194** |

These units follow the source's actual numeric boundaries. They are a mixture of paragraph and section labels, including malformed labels, rather than an independently established canonical paragraph count. Each record has an occurrence-based identifier, the literal source label, its exact body span, primary-text spans, source URL and edition revision. The [import audit](../data/satapatha-import-audit.json) partitions all 1,622,693 parsed body characters.

The digital headers credit H. S. Ananthanarayana and W. P. Lehman for data entry, with GRETIL conversion and curation credits preserved in full. The source-specific publication statement declares CC BY-NC-SA 4.0. The underlying printed edition is unspecified in the captured headers. [Book 1 source](https://textgridrep.org/browse/49khv.0), [book 2 source](https://textgridrep.org/browse/49kmn.0).

## Boundary findings that change the import

Book 14 contains 21 section-level numeric labels followed by Sanskrit without finer paragraph labels. These include `14.6.4.`, the unpunctuated `14.6.5`, three occurrences of `14.8.13.`, and five occurrences of `14.3.1.`. Each is a separate source unit. Its wording must not inherit the address of the preceding numbered paragraph. Sixty headings in books 2 and 3 have no intervening wording and are retained as ancillary source material.

The importer preserves 64 unbracketed paragraph labels and 20 malformed numeric labels. Examples include `1.1.3[[.]]5`, `1.1.3[.1]1`, `4.5.7.[9]]`, and `14.9.1.[19]]`. The malformed labels receive no inferred canonical paragraph address.

One book 1 line begins `11.7.4.2prajāpatir…` inside the span following `1.7.4.[1]`. The fused prefix and wording are preserved, with an explicit unresolved-boundary warning. They are not silently rewritten as a separate canonical paragraph.

An independent boundary review caught an earlier implementation that preserved all characters but attached unnumbered section wording to the previous paragraph. The corrected importer and its verifier now compare all 7,194 numeric boundaries and their associated wording. This is a software and source-accounting review, not independent human philological review.

## Source limits

The upstream headers report normalization and silent correction of apparent errors. Book 14's revision description also records deletion of defective material. These captures preserve the current pinned digital version. The archive cannot reconstruct text removed before that version.

The source notes that bracketed numbering was added mechanically and that word boundaries may be unspaced. The shared reference template incorrectly names Bhairavastava. That template is retained in the original files but does not determine the work identity or the passage identifiers.

Book 14 includes the Mādhyaṃdina Bṛhadāraṇyaka context. Its numeric labels do not establish automatic equivalence with the separately acquired Kāṇva Bṛhadāraṇyaka witness. No new project readings, translations, word studies or independent review records are produced by this import.

## Separate book twelve witness

The [Wikisource book twelve capture](satapatha-wikisource-book12.md) supplies 29 whole brāhmaṇa views linked from nine chapter indexes. It has its own pinned revisions, contributor histories, CC BY-SA 4.0 attribution and explicit provisional recension mapping. Modern image links, reference notes and trailing commentary are retained in the raw capture and excluded from primary display. The TextGrid series still lacks book twelve. Neither witness is silently completed by copying wording from the other.

## Rebuild and verify

```bash
python scripts/import_satapatha.py
python scripts/validate_satapatha.py
```

The independent verifier checks the repository's MD5 and byte-length fixity, local SHA-256 hashes, literal labels, occurrence order, every primary source block, complete body partitions, malformed-label treatment and the separate study flags. The normal build and collection gate include these checks.
