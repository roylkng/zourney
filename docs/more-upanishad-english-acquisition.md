# Additional historical English Upanishad witnesses

Acquired 14 December 2026. This tranche adds English source presence for three previously uncovered Muktikā identities. It adds no Sanskrit passages, project readings, word annotations or independent philological reviews.

## Captured extent

| Catalogue identity | Historical witness | Selected English | Qualification |
|---|---|---|---|
| Kṛṣṇa Upaniṣad | R. Anantakrishna Sastri, *The Theosophist*, XIX.9, June 1898, pp. 555–559 | Three page spans, printed items 1–33 on pp. 557–559 | Entire numbered article body captured. The source expressly follows Appayadikshita’s commentary. Introduction and signature are separate related material. |
| Paramahaṃsa Upaniṣad | Manilal N. Dvivedi’s 1897 translation of Vidyaranya’s *Jivanmukti-viveka*, chapter V, pp. 164–190 | Twenty-one unnumbered quotations on seventeen pages | Embedded quotation witness. The chapter identifies the Upanishad, quotes it and explains it as it proceeds. Its commentary and quotations from other works are excluded from these translation rows. |
| Cūlikā / Mantrikā Upaniṣad | F. Otto Schrader, *The Theosophist*, XXVIII.8, May 1907, pp. 619–626 | Two verse renderings, on pp. 620 and 624 | **Partial. Only verses 1 and 2.** The article explicitly identifies Cūlikā as called Mantrikā in the South and distinguishes their readings. |

Totals are 3 sources, 3 work identities, 26 exact OCR excerpts and 22 pages carrying selected English translation. The three complete source OCR files contain 372 pages. Eighteen additional pages contain only related article or chapter material within the declared contexts and are excluded from translation-page counts.

An article ending or an embedded quotation series does not certify an exhaustive, accurate translation of every Sanskrit recension. All three witnesses retain `complete_work_claim: false`, work-level alignment and `quality_status: uncorrected_ocr`. Mantrikā also has an explicit machine-readable known omission covering all text after the specimen’s second verse.

## Primary source locations and attribution

- [Krishnopanishad, June 1898 issue](https://archive.org/details/IAPSOP-theosophist_v19_n09_june_1898). The printed signature reads R. Anantakrishna Sastri. The author is also catalogued as Ananthakrishna Sastri or Sastry. Article OCR OBJECT indices are 42–46. The numbered English body starts after the introduction on OBJECT 44, with `Om.`, and ends before the signature on OBJECT 46. The next article is *Theosophy in all Lands*. OCR misreads printed p. 558 as 556 on OBJECT 45. The preserved text is not corrected silently.
- [The Jivanmukti-viveka, 1897](https://archive.org/details/jivanmuktiviveka00madhiala). The title page identifies Manilal N. Dvivedi as the English translator and Tookaram Tatya as publisher for the Theosophical Publication Fund. Chapter V spans OBJECT 181–207. Selected quotations begin with Narada’s question and end with the declaration of Brahman and fulfilled duties. The lengthy Brahmopanishad quotation on pp. 178–179, Smṛti citations and Vidyaranya’s explanations remain related material. They are not attributed to Paramahaṃsa.
- [Schrader’s specimen, May 1907 issue](https://archive.org/details/IAPSOP-theosophist_v28_n8_may_1907). Article OBJECT indices are 58–65. The heading identifies the beginning of Cūlikā, called Mantrikā in the South. Only the English blocks on OBJECT 59 and 63 are selected. Their boundaries end before `READINGS.` and `READING.` respectively. The preliminary notice, Sanskrit lines, apparatus and critical notes remain separately recoverable in the article audit. The article ends with `DR. OTTO SCHRADER.` before an unrelated contribution.

## Preservation and verification

The distinct vendor directories preserve the exact downloaded scan PDF, OCR TXT, DjVu XML and retrieved metadata for every source. The two journal issues also preserve their supplied scandata XML. Every file has a recorded SHA-256 hash and size. Downloaded source files are additionally checked against the upstream SHA-1 values in the pinned metadata. Metadata itself is preserved as returned, with its own SHA-256.

The DjVu projection is the established `djvu-word-line-projection-v1`: words on each source line joined by spaces, with lines joined by newlines. It does not normalize spelling, repair punctuation or silently add omitted characters. Character offsets use Unicode codepoints within that projection. Source URLs use each XML page’s recorded `usemap` leaf number.

Every source page is inventoried in `data/more-upanishad-english-import-audit.json`. Selected text, related context and excluded source material form a nonoverlapping, exhaustive partition of every projected page. The audit retains exact related-material text for the declared article and chapter contexts, with `counts_as_translation_body: false`.

Scan inspection checked publication evidence and representative opening, closing and layer boundaries. This was not full word-by-word proofreading. The Dvivedi item’s metadata reports 230 pages, while the captured PDF and XML each expose 226. The selected chapter’s printed pp. 164–190 are continuous. Reconciliation of every physical scan leaf remains unverified.

## Rights basis

The preserved original mastheads or title page establish publication in 1897, 1898 and 1907. The project treats these historical publications as public domain in the United States after expiry of the historical publication term, including the maximum 95-year term. The source register cites [U.S. Copyright Office Circular 15A](https://www.copyright.gov/circs/circ15a.pdf), including the provisions on pre-1978 works and restored foreign works.

This assessment is specific to the preserved historical editions. It does not claim worldwide clearance or that every Internet Archive item is freely reusable. Dvivedi’s original all-rights-reserved notice remains in the source. Reuse is based on the elapsed term, not an assertion that no notice existed. No exclusive licence is asserted over the mechanical scan or OCR transcription.

## Rebuild and validation

`scripts/import_more_upanishad_english.py` reads `data/more-upanishad-english-witnesses.json` and uses the established historical projection. It writes only this tranche’s three JSONL translation files and audit.

`scripts/validate_more_upanishad_english.py` independently reconstructs the projection from XML. It verifies file hashes and sizes, upstream checksums, page inventories, exact span text, source selectors, article boundaries, attribution, rights records, known omissions and unchanged study flags. Its checks do not call the importer’s projection helper.

```sh
python scripts/import_more_upanishad_english.py
python scripts/validate_more_upanishad_english.py
```

Before source-register integration, the validator also accepts `--source-additions` with the staged register JSON. The integration owner adds these functions to the normal build and validation entry points.

## Further acquisition leads and rejected shortcuts

Madhavananda’s *Minor Upanishads*, first issued in parts in 1913 and 1917, remains a useful lead for Ātma and Āruṇeyi. Later scans were located, but the original editions or a verified unchanged historical text were not established in this pass. No later reprint was imported merely on the assumption that its English wording matches those early editions.

Schrader’s 1912 *Minor Upanishads* is a Sanskrit critical edition with an English introduction. It must not be counted as a collection of English translations. The 1907 two-verse specimen is a distinct, directly verified English source.

The 1922 *Kaula and Other Upanishads* includes Sanskrit texts and commentary with English introductory material. Introductory quotation and catalogue coverage do not establish complete English translations of the named Upanishads.

Modern online 108-Upanishad collections commonly reproduce twentieth-century translations. Public accessibility alone does not establish reuse rights. No such collection was substituted for the missing historical witnesses.
