# Sāmaveda prose sources checked on 27 December 2026

> This note predates the [Burnell acquisitions](source-acquisition-2026-12-27.md). The [current plan](source-plan.md) supersedes its next steps.

Four of the five outstanding prose identities have candidates with identifiable Sanskrit content. The fifth is the Kāṭhaka Āraṇyaka. These leads add **zero** archived editions, normalized passages, English translations and reading records. The [register](../data/missing-items-register.json) records the Git revision, file paths, blob hashes and separate Archive metadata under `sama_candidate_audit`.

## One printed volume, three texts

I inspected a temporary copy of [B. R. Sharma’s combined edition](https://archive.org/details/jotq_devatadhyaya-samhitopanisad-vamsa-brahmanas-with-english-commentaries-ed-by-beli). The 259-page PDF matches the Archive metadata SHA-1 and byte length. Its SHA-256 is `7c140457b138f92b6094a1ef23c8c62c01966b1ccce06982cfcd1427c1c72ddf`. The following coordinates are **zero-based PDF indices**. Add one in a PDF reader. Printed numbering restarts. Check the visible heading before aligning a scan with another edition.

| PDF index | What the image establishes |
|---|---|
| [5](https://archive.org/details/jotq_devatadhyaya-samhitopanisad-vamsa-brahmanas-with-english-commentaries-ed-by-beli/page/n5/mode/1up) and [6](https://archive.org/details/jotq_devatadhyaya-samhitopanisad-vamsa-brahmanas-with-english-commentaries-ed-by-beli/page/n6/mode/1up) | The title names the three Brāhmaṇas with commentaries, editor Belikoth Ramachandra Sharma and Tirupati. First edition 1965, offset reprint 1983. |
| 44 | Contents distinguish the text and commentary from notes, appendices and indexes. |
| [47](https://archive.org/details/jotq_devatadhyaya-samhitopanisad-vamsa-brahmanas-with-english-commentaries-ed-by-beli/page/n47/mode/1up) | Devatādhyāya opening with the commentary of Sāyaṇa and editorial apparatus. |
| [107](https://archive.org/details/jotq_devatadhyaya-samhitopanisad-vamsa-brahmanas-with-english-commentaries-ed-by-beli/page/n107/mode/1up) | Saṃhitopaniṣad opening, commentator headings and first khaṇḍa. |
| [225](https://archive.org/details/jotq_devatadhyaya-samhitopanisad-vamsa-brahmanas-with-english-commentaries-ed-by-beli/page/n225/mode/1up) | Vaṃśa opening with commentary. Keep this edition separate from the archived two-page fragment. |
| 253–255, 257–258 | Index pages followed by blank or end leaves in the sample. Whole-volume completeness remains unverified. |

The PDF, DjVu XML, scan metadata and page-number predictions all match the byte lengths and SHA-1 digests in the item metadata. The 259 OCR objects have sequential leaf identifiers matching the 259 PDF positions. The OCR at index 225 garbles the Vaṃśa heading. The image establishes its identity. Use the image for any transcription check.

The [Archive record](https://archive.org/metadata/jotq_devatadhyaya-samhitopanisad-vamsa-brahmanas-with-english-commentaries-ed-by-beli) and digitizer footer indicate CC0. The edition reserves rights on PDF index 6. No evidence checked here resolves whether the digitizer could release all editorial material. I kept the scan outside the shared corpus. The catalogue calls the commentaries English. The body samples show Sanskrit commentary alongside editorial notes. English introductory material alone cannot establish an English rendering of any of the three texts.

## Four electronic leads

I checked files at one pinned revision of the digital collection. Counts refer to markup labels reading *mūlam*. They cannot measure passage coverage. Some labels include commentary or index material. The separate Archive leads below may represent other editions.

| Work and source index | Evidence found | Next check |
|---|---|---|
| [Saṃhitopaniṣad](https://github.com/vishvAsa/vedAH_sAma/blob/2c8f4d54ac050be01b9e8217b90d5b4ab43d78a9/tANDyam/aShTa-brAhmaNAni/saMhitopaniShad-brAhmaNam/sarva-prastutiH/_index.md) | Five files carry 101 labels. The fifth ends with commentary under a primary-text label. A [second presentation](https://github.com/vishvAsa/vedAH_sAma/blob/2c8f4d54ac050be01b9e8217b90d5b4ab43d78a9/tANDyam/kauthumam/brAhmaNam/saMhitopaniShat/mUlam_vn.md) has a closing formula but interleaves the beginnings of sections one and two. | Inspect the [separate historical print](https://archive.org/details/india.history.resource.85682) before importing. Check boundaries by wording. |
| [Devatādhyāya / Daivata](https://github.com/vishvAsa/vedAH_sAma/blob/2c8f4d54ac050be01b9e8217b90d5b4ab43d78a9/tANDyam/aShTa-brAhmaNAni/daivata-brAhmaNam/sarva-prastutiH/_index.md) | Four files carry 106 labels. The index attributes the text to Pandey and the TITUS edition by Gippert, with scholarly noncommercial use indicated. | Verify redistribution terms with the source and check the endings against print. |
| [Jaiminīya Ārṣeya](https://github.com/vishvAsa/vedAH_sAma/blob/2c8f4d54ac050be01b9e8217b90d5b4ab43d78a9/jaiminIyam/brAhmaNam/jaiminIya-ArSheya-brAhmaNam/sarva-prastutiH/_index.md) | Three files carry 1,046 labels. The final material contains numerical lists. The index names a 1967 combined volume. | Inspect the [1967 scan](https://archive.org/details/ftfz_jaiminiyarseya-jaiminiyopanishad-brahmanas-edited-by-bellikoth-ramachandra-sharm) and separate its two works and index. |
| [Sāmavidhāna](https://github.com/vishvAsa/vedAH_sAma/blob/2c8f4d54ac050be01b9e8217b90d5b4ab43d78a9/tANDyam/aShTa-brAhmaNAni/sAmavidhAna-brAhmaNam/sarva-prastutiH/_index.md) | One file carries 278 labels and opens with the Brahman creation account. The index cites Burnell 1873. | Check [the Burnell candidate](https://archive.org/details/india.history.resource.85715) separately from [the 1895 item](https://archive.org/details/ardv_samavidhana-brahmana-commentary-vedartha-prakash-commentator-sayana-transla). The latter has only been checked at metadata level. |

The scan check establishes work identity at sampled pages. It leaves recension, complete extent, duplication and the precise boundaries between text, commentary and apparatus open. No textual readings were imported from these presentations.
