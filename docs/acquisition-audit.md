# Additional witness acquisition and unresolved boundaries

Historical checkpoint: this file records the earlier nine-witness acquisition pass. Current normalization and new witnesses are documented in [the Upaniṣad report](upanishad-acquisition.md), [the Saṃhitā report](samhita-acquisition.md) and [the Vedic prose report](vedic-prose-acquisition.md). Earlier statements that Aitareya, Īśa, Māṇḍūkya or the three Brāhmaṇas await segmentation are superseded by those reports. The original Praśna boundary flag remains open.


13 December 2026. Exact files, hashes, credits and header evidence are recorded in `data/source-register.json`, `data/additional-witnesses.json` and `data/acquisition-audit.json`.

Nine further GRETIL source witnesses are now preserved. Each downloaded TEI header declares CC BY-NC-SA 4.0. The original XML has not been rewritten. This expands acquisition and does not mark any of these texts read.

| Witness | Current state | Source-specific qualification |
|---|---|---|
| Aitareya with commentary ascribed to Śaṃkara | Acquired, boundary audit pending | Primary and commentary labels are distinct, but source prose and verse blocks still need full accounting. |
| Īśa, Kāṇva, with commentary ascribed to Śaṃkara | Acquired, boundary audit pending | Preserve Kāṇva identity, invocations and commentary distinctions. |
| Māṇḍūkya, Jeff Samuels input | Acquired, boundary audit pending | Twelve verse headings span differently nested TEI blocks. Invocations precede the numbered text. |
| Praśna with commentary ascribed to Śaṃkara | Acquired, excluded from normalized primary reader | Confirmed wording discrepancy at 2.9. The primary/commentary boundary needs collation. |
| Śvetāśvatara, Jan Brzezinski input | 113 numbered source stanzas structured | Source headers, unnumbered material, editorial annotations and an ellipsis remain visible in the audit. |
| Taittirīya with Śaṃkarabhāṣya, Ivan Andrijanić input | 51 text-bearing primary source nodes structured | One additional primary-prefixed XML ID is an empty cross-reference link. It is not a 52nd passage. |
| Kauṣītaki Brāhmaṇa, Muneo Tokunaga input | Acquired, occurrence-preserving import pending | 66 XML labels repeat, accounting for 81 extra occurrences. A map keyed only by the label would discard source material. |
| Pañcaviṃśa Brāhmaṇa | Acquired, occurrence-preserving import pending | 17 line-start labels repeat, accounting for 18 extra occurrences. |
| Gopatha Brāhmaṇa, Arlo Griffiths input | Acquired, occurrence-preserving import pending | 15 line-start labels repeat, accounting for 21 extra occurrences. The source's sentence lettering is edition-specific. |

The repetition counts describe the acquired files. They do not imply that repeated text should be removed or that a canonical verse is missing. Each source occurrence must remain recoverable before an editor can decide whether a label is erroneous or a repetition is intentional.

## Praśna 2.9: concrete discrepancy, no silent repair

The [acquired GRETIL XML](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_praznopaniSad-comm.xml) puts expanded wording inside the bold block ending `PrUp_2.9`. Examples include `saṃharañ jagat`, `sthitau ca pari samantādrakṣitā pālayitā`, and `udayāstamayābhyāṃ`. The following `PrUpBh_2.9` paragraph is only a label. GRETIL's [legacy primary-only extraction](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/prasup_u.htm) reproduces the expanded wording, so switching to that extraction would not independently resolve the problem.

The [IGNCA Vedic Heritage parallel](https://vedicheritage.gov.in/hi/upanishads/prashnopanishad/), second praśna, verse 9, gives a shorter two-line primary text without those expansions. This is an observed discrepancy between named witnesses. The explanatory phrasing and empty commentary label support a **suspected primary/commentary conflation**. Establishing the exact editorial history still requires checking the named printed edition and commentary. No corrected Sanskrit has been invented or substituted into the acquired file.

The present decision is to retain the raw witness, record the exact disputed passage, and keep it out of the primary reader until a source-preserving separation is justified. The whole Praśna text is not called unreliable merely because one passage has a documented problem.

## Two further structural lessons

Taittirīya's `TaittU_3.3.1-3.5.1` is an empty TEI link to three existing passages. Counting every matching XML ID as a verse would manufacture a record with no text. The importer selects text-bearing primary nodes and retains the link as structural metadata.

Śvetāśvatara has wording outside its numbered stanza nodes. The opening `hariḥ oṃ brahma-vādino vadanti`, repeated wording after 1.16, invocations and colophons remain separately recorded. Source editorial annotations and an ellipsis at 2.2 are source features, not words supplied or corrected by this project.

Neither a regular label sequence nor a successful XML parse proves that every word has been understood. Reading, grammatical analysis and independent philological review remain separate work.

## Rebuild

`python scripts/build.py` regenerates the structured witnesses and offline reader from the pinned source bytes. `python scripts/validate.py` independently verifies the source hashes, selected source wording, labels, recorded exceptions, counts and generated reader data. The acquisition and segmentation pending witnesses are deliberately excluded from normalized passage counts.
