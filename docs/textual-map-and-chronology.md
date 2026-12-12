# Textual map and chronology

## Aim and present scope

Build a source-grounded reading journey from the earliest surviving Sanskrit material, preserving full passages, linguistic detail, competing interpretations and an honest record of what has been studied.

The seed catalogue contains **50 named works or recension records**. It is an expandable map. Some rows name texts embedded within other rows. Live acquisition and reading states are derived in `data/collection-index.json` from the preserved witnesses and explicit reading records. A catalogue entry alone does not mean that its full text has been acquired or read.

## Which comes first, Vedas or Upanishads?

**For an oldest-first starting point, begin with the Rigveda Samhita.** The Upanishads belong within, or are affiliated with, the Vedic corpora. The oldest Rigvedic material predates the earliest Upanishads. Jamison and Brereton place Rigvedic oral composition in the later second millennium BCE. They also explain why oral composition and transmission prevent a precise date for an individual hymn. [Rigveda overview](https://academic.oup.com/book/33632), [dating discussion](https://academic.oup.com/book/33632/chapter-abstract/288152909).

Three different orders must remain visible:

| Order | What it answers | Journey use |
|---|---|---|
| Received textual order | Where does a passage stand in the chosen edition? | Stable primary reading sequence and passage identifiers |
| Historical order | Which layers are earlier or later? | Approximate context, with uncertainty |
| Learning order | Which material is useful to study next? | A deliberate teaching choice |

Starting at Rigveda 1.1 follows received order. It does not establish that 1.1 is the earliest composed hymn. Preserve received order for complete coverage and add historical notes when evidence permits.

## Four Vedas, many texts and transmission schools

A **shakha** is a transmission school or branch. It can preserve a distinctive recension and associated texts. A recension, a manuscript, an edition, a translation and a commentary are different objects.

| Vedic corpus | Selected Samhita traditions in this seed | Examples of associated Upanishads |
|---|---|---|
| Rigveda | Shakala | Aitareya, Kaushitaki |
| Yajurveda, Shukla branch | Vajasaneyi Madhyandina, Vajasaneyi Kanva | Isha, Brihadaranyaka |
| Yajurveda, Krishna branch | Taittiriya, Maitrayani, Kathaka, Kapisthala-Katha | Taittiriya, Katha, Shvetashvatara, Maitri |
| Samaveda | Kauthuma, Ranayaniya, Jaiminiya | Chandogya, Kena |
| Atharvaveda | Shaunaka, Paippalada | Mundaka, Prashna, Mandukya |

The two Yajurveda branches remain within one of the four Vedas. These are selected surviving witnesses, not an assertion that every historic school has survived. Kapisthala-Katha is incomplete. The Paippalada tradition has a distinct textual history and an ongoing critical-edition project. Sources: [Yajurveda](https://vedicheritage.gov.in/samhitas/yajurveda/), [Samaveda](https://vedicheritage.gov.in/samhitas/samaveda-samhitas/), [Atharvaveda](https://vedicheritage.gov.in/samhitas/atharvaveda-samhitas/), [Jamison and Witzel, pp. 8 to 9](https://www.ms.uky.edu/~sohum/sanskrit/vedica.pdf), [University of Zurich project](https://www.atharvavedapaippalada.uzh.ch/en.html).

## Four literary categories with overlapping boundaries

| Category | Useful first description |
|---|---|
| Samhita | Collections of hymns, formulas or chant material |
| Brahmana | Ritual explanation and interpretation |
| Aranyaka | Esoteric ritual and speculative material |
| Upanishad | Teachings and inquiry about self, reality, knowledge and liberation, often still within a ritual setting |

The categories describe a complex corpus, rather than four uniform volumes. The Krishna Yajurveda Samhitas already mix mantras and explanatory prose. Some Upanishads are embedded in a Samhita, Brahmana or Aranyaka. The Jaiminiya Upanishad Brahmana is also called Talavakara Aranyaka. [IGNCA introduction](https://vedicheritage.gov.in/introduction/), [Jaiminiya record](https://vedicheritage.gov.in/brahmanas/jaiminiyopanishad-brahmana/).

The following containment relationships are concrete and useful:

| Child work | Larger textual witness | Location |
|---|---|---|
| Isha Upanishad | Vajasaneyi Samhita | Chapter 40, with recension differences |
| Aitareya Upanishad | Aitareya Aranyaka | 2.4 to 2.6 |
| Taittiriya Upanishad | Taittiriya Aranyaka | Chapters 7 to 9 |
| Kaushitaki Upanishad | Shankhayana Aranyaka | Chapters 3 to 6 |
| Chandogya Upanishad | Chandogya Brahmana | Chapters 3 to 10 |
| Brihadaranyaka Upanishad | Shatapatha Brahmana | Recension-specific containment and numbering |

Sources: [Isha affiliation](https://vedicheritage.gov.in/Upanishads/), [Aitareya](https://vedicheritage.gov.in/aranyakas/aitareyaranyaka/), [Taittiriya](https://vedicheritage.gov.in/aranyakas/taittiriya-aranyaka/), [Kaushitaki](https://vedicheritage.gov.in/aranyakas/sankhyayana-aranyaka/), [Chandogya](https://vedicheritage.gov.in/brahmanas/chandogyopanishad-brahmana/), [Brihadaranyaka](https://vedicheritage.gov.in/upanishads/brihadaranyakopanishad/).

A source saying that a text belongs to a school does not by itself prove that it is physically contained in that school’s Samhita. The catalogue therefore distinguishes `school_association`, `parallel_recension_of` and `embedded_in`.

## How many Upanishads?

Different numbers answer different questions.

- **Ten** names a conventional principal selection in Vedanta.
- **Thirteen** is another common principal selection, used for the seed catalogue.
- **Twelve** is the selection edited in Patrick Olivelle’s *The Early Upanisads*. The University of Texas provides transcriptions of those twelve.
- **108** is the influential enumeration in the Muktika Upanishad.
- **More than 108** texts bear the name Upanishad. The genre continued well beyond the earliest Vedic works.

Treat “principal” as an explicit selection rule. Treat Muktika membership as a list-membership relationship. Neither supplies an exhaustive inventory or a single composition date. Sources: [IGNCA Upanishad overview](https://vedicheritage.gov.in/Upanishads/), [Olivelle edition](https://sites.utexas.edu/sanskrit/resources/early-upanisads-olivelle-edition/), [Muktika primary-text excerpts](https://sanskritdocuments.org/doc_upanishhat/muktikaa.html), [Brian Black, The Upanisads](https://iep.utm.edu/upanisad/).

## Chronology without false precision

| Broad layer | Safe historical statement | Material uncertainty |
|---|---|---|
| Rigvedic poetry | Later second millennium BCE | Hymns, compilation and surviving recension have different histories |
| Other Samhitas and Vedic explanatory prose | Subsequent and overlapping Vedic layers | No single strict order covers every passage |
| Earliest prose Upanishads | First millennium BCE, later than the oldest Rigvedic poetry | Individual works are composite and proposed ranges differ |
| Later Upanishads | Continued into the Common Era and later periods | The title alone does not establish antiquity |
| Epics, Puranas, philosophical and sectarian works | Multiple overlapping periods | Composition, expansion, commentary and manuscript dates must be separated |

Witzel’s overview gives approximately 1400 to 400 BCE for the Vedic corpus. Jamison and Witzel use approximately 1500 to 500 BCE as convenient limits while emphasizing dating difficulty. These are scholarly frameworks, not dated publication events. [Witzel, The Vedas](https://academic.oup.com/reference/62357/reference-article-abstract/554511088), [Jamison and Witzel, introduction](https://www.ms.uky.edu/~sohum/sanskrit/vedica.pdf).

Traditional descriptions such as eternal, revealed or authorless concern sacred authority. Record them alongside historical hypotheses without converting one type of statement into the other.

## A wider Hindu textual horizon

The Vedic starting point should grow into the following areas. They need their own selection rules, languages and textual histories.

| Area | What must enter the growing map |
|---|---|
| Vedanga and ritual manuals | Phonetics, ritual, grammar, interpretation, meter, calendrical calculation, plus Shrauta, Grihya and Shulba works |
| Itihasa | Mahabharata and Ramayana, embedded works such as the Bhagavad Gita, recensions and retellings |
| Purana | Individual Puranas, their layers and regional transmission |
| Darshana | Mimamsa, Vedanta, Samkhya, Yoga, Nyaya and Vaisheshika source works |
| Commentarial literature | Bhashya, varttika and tika, each attached to a named author, work and interpretive tradition |
| Agama and Tantra | Shaiva, Vaishnava and Shakta scriptures, ritual manuals and related practice traditions |
| Dharma literature | Dharmasutras, Dharmashastras, commentaries and digests |
| Regional bhakti | Tamil, Kannada, Marathi, Hindi, Bengali and other language traditions |
| Other shastra | Texts on polity, medicine, architecture, arts and related fields where they serve the study question |

This is a growth roadmap rather than a universal closed canon. GRETIL demonstrates the range of genres and languages. Pondicherry’s manuscript collection documents the depth of Shaiva Agama materials. Harvard’s overview illustrates the authority of regional devotional collections. [GRETIL](https://gretil.sub.uni-goettingen.de/gretil.html), [Pondicherry manuscripts](https://ifpindia.org/resources/manuscripts/), [scripture and authority](https://pluralism.org/sites/g/files/omnuum10836/files/pluralism/files/veda-scripture_and_authority_1.pdf).

## Reading and knowledge model

Keep the first implementation small. The catalogue plus passage files and typed links can support a navigable tree and a graph view. A separate graph database is not required to begin.

Each studied passage should preserve the work, recension, edition, stable locator, original text, word segmentation, grammatical notes, literal translation, readable translation, interpretive alternatives, sources, open questions and actual reading status. A translation and its commentary need explicit attribution. A word-by-word gloss can clarify grammar while leaving idiom, metaphor and interpretive uncertainty unresolved.

Add concept links after examining the passage in context. Label a modern application as an inference. Keep textual claims, traditional interpretations, historical hypotheses and empirical claims distinguishable.

“Oldest”, “richest” and “ahead of its time” are different propositions. Antiquity alone does not establish truth. A productive study can test precise claims, compare interpretations and preserve disagreement without preassigning a conclusion.

## Source and completeness discipline

Institutional pages are starting references, not guarantees of perfect classification. Some IGNCA pages contain broad devotional claims or simplified taxonomies. Use their named-text and affiliation records with scholarly and primary-text cross-checks. Do not copy an evaluative claim into the catalogue as an established historical fact.

Full-text acquisition, rights checking and edition selection are separate tasks from cataloguing. Lost works, incomplete witnesses, unsettled readings and unreviewed dates should remain visible. Progress should be measured against a declared surviving edition and reading scope, rather than claiming that every Hindu text or every possible interpretation has been completed.
