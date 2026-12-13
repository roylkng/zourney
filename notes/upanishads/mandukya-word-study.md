# Māṇḍūkya Upaniṣad: complete source-token ledger

**Twelve selected primary passages. Complete provisional source accounting. No independent human review.**

This packet adds an auditable word-analysis layer to the existing [narrative study](mandukya.md). Every source graphic token has an explicit analysis, and every display character belongs to a checked span. Compounds, fused sandhi, broken source words, repeated phrases and source anomalies remain visible. The selected source and its wording have not been changed.

| Measurement | Result |
|---|---:|
| Primary passages | 12 |
| Source graphic tokens | 152 |
| Exact source analysis groups | 138 |
| Teaching components | 209 |
| Independent human reviews | 0 |

These are different denominators. A graphic token is a run of characters between spaces or `|` separators. One may contain several sandhied words, while two may contain one word broken by the source layout. A compound counts as one teaching component, with its internal members explained in the analysis. None of these counts is a traditional Padapāṭha total.

## How to read the ledger

Source offsets are zero-based half-open Unicode code-point spans, `[start, end)`, in the unchanged `text` field of each normalized passage. Each row below names the exact source group and all of its teaching components. The JSON additionally contains every graphic token and a complete character partition, including spaces and punctuation. Each token belongs to one group. Fused vowels cannot be divided uniquely between underlying words, so component forms point to their entire source group instead of pretending to have a one-character-to-one-word correspondence.

The scholarly reference text at [TITUS](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/av/upanisad/mandukya/mandut.htm) was consulted for comparison. Its sandhi-free text has not been imported. The base remains the separately licensed Jeff Samuels [GRETIL witness](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_mANDUkyopaniSad-alt.xml). The interpretations below are project analyses, not a reproduction of a dictionary or commentary translation.

## Decisions that materially affect the reading

| Passage | Exact source feature | Treatment |
|---|---|---|
| 2 | `brahmāyamātmā` | Analyse brahma + ayam + ātmā. This is neuter brahman, not the creator-name Brahmā. |
| 5 | `pādah` | Preserve the plain h in the source. Teach the expected nominative pādaḥ as an explicit transcription explanation. |
| 7 | `adṛśyam` | Retain this witness. The consulted reference and commentary mūla read adṛṣṭam. Not perceptible and unseen remain distinct variants. |
| 7 | `avyapa deśyam` | One word is split by source layout. Both graphic tokens are accounted for, with avyapadeśyam joined only in analysis. |
| 7 | `na prajñānaghanaṃ` | The fourth is explicitly denied the mass-of-cognition description used for deep sleep in passage 5. |
| 10 | `nāsyābrahmavitkule` | Retain independent na plus privative a-brahma-vit. The clause denies a non-knower in the lineage. |
| 11 | `ha vā idaṃ` | Surface vā is analysed here as emphatic vai before the following vowel. It differs from disjunctive vā in miteḥ apīteḥ vā. TITUS explicitly separates these forms in its reference line. |
| 12 | `ātmanātmānaṃ` | Distinguish instrumental ātmanā from accusative ātmānam. By the self and the self entered are different grammatical roles. |
| 12 | repeated `ya evaṃ veda` | Account for both source occurrences. The repetition is not silently deleted or counted as a thirteenth passage. |

The [commentary compilation](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mANDUkyopaniSad-comm.htm) is an attributed interpretive reference with an explicit not-proofread warning. Detailed lists of the seven limbs and nineteen openings, or additions such as equal to friends and enemies, remain commentary explanations. They are not new words inserted into the primary sentences.

## 1. MandUp_1

**Source ID:** `mandukya.gretil.01`. 10 graphic tokens, 10 source groups, 23 teaching components.

> omityetadakṣaramidaṃ sarvaṃ tasyopavyākhyānaṃ bhūtaṃ bhavadbhaviṣyaditi sarvamoṅkāra eva | yaccānyattrikālātītaṃ tadapyoṅkāra eva ||

**Original project rendering**

“Oṃ”: this syllable is all this. Its further explanation is this: what has been, what is becoming, and what will be, all is Oṃ alone. Whatever else is beyond the three times is also Oṃ alone.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `omityetadakṣaramidaṃ` [0, 20) | om | Indeclinable particle. **Oṃ, the named utterance.** Lemma: om. Source relation: Teaching separation: om iti etat akṣaram idam. Fused boundaries are an analysis, not additional source characters. |
| Same source group | iti | Indeclinable particle. **thus.** Lemma: iti. Quotation or naming boundary. It is not an additional named object. |
| Same source group | etat | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **this.** Lemma: etad. |
| Same source group | akṣaram | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **syllable.** Lemma: akṣara. Syllable is secured by the sound analysis of passages 8–12. Imperishable is a possible additional resonance, not inserted as a second literal word. |
| Same source group | idam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **this.** Lemma: idam. |
| `sarvaṃ` [21, 27) | sarvam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **all, the whole.** Lemma: sarva. |
| `tasyopavyākhyānaṃ` [28, 45) | tasya | Genitive singular masculine/neuter. **of it, its.** Lemma: tad. |
| Same source group | upavyākhyānam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **further explanation.** Lemma: upavyākhyāna. upa + vi + ā + √khyā underlies the nominal formation. This announces the explanation rather than a new cosmic entity. |
| `bhūtaṃ` [46, 52) | bhūtam | Past passive participle, neuter nominative/accusative singular, substantivized. **what has been.** Lemma: √bhū / bhūta. |
| `bhavadbhaviṣyaditi` [53, 71) | bhavat | Present active participle, neuter nominative/accusative singular, substantivized. **what is or is becoming.** Lemma: √bhū. Source relation: Final t appears as d before the following voiced sound or vowel. The supplied source is unchanged. |
| Same source group | bhaviṣyat | Future active participle, neuter nominative/accusative singular, substantivized. **what will be.** Lemma: √bhū. |
| Same source group | iti | Indeclinable particle. **thus.** Lemma: iti. Quotation or naming boundary. It is not an additional named object. |
| `sarvamoṅkāra` [72, 84) | sarvam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **all, the whole.** Lemma: sarva. |
| Same source group | oṅkāraḥ | Nominative singular masculine. **the utterance Oṃ.** Lemma: oṃkāra. Members: om/oṃ + kāra, naming the sound. The acquired source writes oṅkāra. No pronunciation or acoustic inference is imposed by this transliteration. |
| `eva` [85, 88) | eva | Indeclinable particle. **just, indeed, alone.** Lemma: eva. Restrictive or emphatic focus. English alone does not fit every occurrence. |
| `yaccānyattrikālātītaṃ` [91, 112) | yat | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **whatever.** Lemma: yad. |
| Same source group | ca | Indeclinable particle. **and.** Lemma: ca. |
| Same source group | anyat | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **anything else.** Lemma: anya. |
| Same source group | trikālātītam | Neuter nominative/accusative singular adjective. **beyond the three times.** Lemma: trikālātīta. Members: tri, three + kāla, time + atīta, gone beyond. atīta is the past participial formation of ati + √i. The temporal totality, not a physical theory of time, is the stated scope. |
| `tadapyoṅkāra` [113, 125) | tat | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **that.** Lemma: tad. |
| Same source group | api | Indeclinable particle. **also.** Lemma: api. |
| Same source group | oṅkāraḥ | Nominative singular masculine. **the utterance Oṃ.** Lemma: oṃkāra. Members: om/oṃ + kāra, naming the sound. The acquired source writes oṅkāra. No pronunciation or acoustic inference is imposed by this transliteration. |
| `eva` [126, 129) | eva | Indeclinable particle. **just, indeed, alone.** Lemma: eva. Restrictive or emphatic focus. English alone does not fit every occurrence. |

**Open question**

Does akṣara intentionally carry both syllable and imperishable, and how should that layered force be retained without expanding the literal sentence?

## 2. MandUp_2

**Source ID:** `mandukya.gretil.02`. 7 graphic tokens, 6 source groups, 11 teaching components.

> sarvaṃ hyetad brahmāyamātmā brahma so 'yamātmā catuṣpāt ||

**Original project rendering**

For all this is brahman. This self is brahman. This very self has four quarters.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `sarvaṃ` [0, 6) | sarvam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **all, the whole.** Lemma: sarva. |
| `hyetad` [7, 13) | hi | Indeclinable particle. **for, indeed.** Lemma: hi. Explanatory or emphatic connection. Its exact force depends on the clause. |
| Same source group | etat | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **this.** Lemma: etad. |
| `brahmāyamātmā` [14, 27) | brahma | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **brahman.** Lemma: brahman. Neuter brahman. Not the masculine deity-name Brahmā, despite the ā formed before a following initial a. Source relation: brahma + ayam gives brahmāyam. The vowel sequence does not create the deity-name Brahmā. |
| Same source group | ayam | Nominative singular masculine. **this.** Lemma: idam. |
| Same source group | ātmā | Nominative singular masculine. **self.** Lemma: ātman. The local text determines the scope. Neither ego nor a fully specified later doctrine is silently substituted. |
| `brahma` [28, 34) | brahma | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **brahman.** Lemma: brahman. Neuter brahman. Not the masculine deity-name Brahmā, despite the ā formed before a following initial a. |
| `so 'yamātmā` [35, 46) | saḥ | Nominative singular masculine. **that, that same one.** Lemma: tad. Demonstrative, often resumes the referent rather than introducing another self. Source relation: saḥ + ayam gives so ’yam. The apostrophe marks elision and is retained in the source token. |
| Same source group | ayam | Nominative singular masculine. **this.** Lemma: idam. |
| Same source group | ātmā | Nominative singular masculine. **self.** Lemma: ātman. The local text determines the scope. Neither ego nor a fully specified later doctrine is silently substituted. |
| `catuṣpāt` [47, 55) | catuṣpāt | Nominative singular masculine. **having four quarters.** Lemma: catuṣpad. Members: catur, four + pad, foot. Possessive compound. Consonant-stem nominative, with final t here. The following passages unfold the four quarters of the same self. |

**Open question**

How does the text intend the demonstrative this to connect immediate self-reference with its universal claim about brahman?

## 3. MandUp_3

**Source ID:** `mandukya.gretil.03`. 8 graphic tokens, 7 source groups, 8 teaching components.

> jāgaritasthāno bahiḥ prajñaḥ saptāṅgaḥ ekonaviṃśatimukhaḥ sthūlabhugvaiśvānaraḥ prathamaḥ pādaḥ ||

**Original project rendering**

The first quarter is Vaiśvānara: its place is waking, it cognizes outwardly, it has seven limbs and nineteen mouths, and it experiences what is gross.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `jāgaritasthāno` [0, 14) | jāgaritasthānaḥ | Nominative singular masculine. **having waking as its sphere.** Lemma: jāgaritasthāna. Members: jāgarita, waking + sthāna, place or sphere. Possessive compound. |
| `bahiḥ prajñaḥ` [15, 28) | bahiḥprajñaḥ | Nominative singular masculine. **outwardly cognizant.** Lemma: bahiḥprajña. Members: bahiḥ, outside + prajña, cognizant. The source prints a space inside the conventional compound. The joined teaching form does not alter the stored wording. |
| `saptāṅgaḥ` [29, 38) | saptāṅgaḥ | Nominative singular masculine. **having seven limbs.** Lemma: saptāṅga. Members: sapta, seven + aṅga, limb. Possessive compound. The list of seven is not supplied in this sentence. The existing narrative study attributes its detailed explanation to commentary. |
| `ekonaviṃśatimukhaḥ` [39, 57) | ekonaviṃśatimukhaḥ | Nominative singular masculine. **having nineteen mouths or openings.** Lemma: ekonaviṃśatimukha. Members: eka-ūna-viṃśati, twenty diminished by one + mukha, mouth. Possessive compound. The count is stated here. The familiar list of nineteen faculties comes from interpretation, not an enumerated list in this passage. |
| `sthūlabhugvaiśvānaraḥ` [58, 79) | sthūlabhuk | Nominative singular masculine. **experiencing the gross.** Lemma: sthūlabhuj. Members: sthūla, gross + bhuj, experiencing or enjoying. Agentive compound in -bhuj. Final k becomes g before the following voiced consonant. |
| Same source group | vaiśvānaraḥ | Nominative singular masculine. **Vaiśvānara, the first-quarter name.** Lemma: vaiśvānara. A name associated with all people or the universal human. This lexical association does not settle the relation between cosmic and individual descriptions. |
| `prathamaḥ` [80, 89) | prathamaḥ | Nominative singular masculine. **first.** Lemma: prathama. |
| `pādaḥ` [90, 95) | pādaḥ | Nominative singular masculine. **quarter, literally foot.** Lemma: pāda. |

**Open question**

How exactly should the universal bodily image relate to the individual waking experiencer? The primary passage states both but does not spell out their connection.

## 4. MandUp_4

**Source ID:** `mandukya.gretil.04`. 8 graphic tokens, 6 source groups, 8 teaching components.

> svapnasthāno 'ntaḥ prajñaḥ saptāṅga ekonaviṃśatimukhaḥ praviviktabhuktaijaso dvitīyaḥ pādaḥ ||

**Original project rendering**

The second quarter is Taijasa: its place is dream, it cognizes inwardly, it has seven limbs and nineteen mouths, and it experiences what is separated or subtle.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `svapnasthāno 'ntaḥ prajñaḥ` [0, 26) | svapnasthānaḥ | Nominative singular masculine. **having dream as its sphere.** Lemma: svapnasthāna. Members: svapna, dream + sthāna, place or sphere. Possessive compound. Source relation: The source apostrophe signals the initial a elided after -o. The source prints a space inside antaḥprajña. |
| Same source group | antaḥprajñaḥ | Nominative singular masculine. **inwardly cognizant.** Lemma: antaḥprajña. Members: antar/antaḥ, within + prajña, cognizant. |
| `saptāṅga` [27, 35) | saptāṅgaḥ | Nominative singular masculine. **having seven limbs.** Lemma: saptāṅga. Members: sapta, seven + aṅga, limb. Possessive compound. The list of seven is not supplied in this sentence. The existing narrative study attributes its detailed explanation to commentary. |
| `ekonaviṃśatimukhaḥ` [36, 54) | ekonaviṃśatimukhaḥ | Nominative singular masculine. **having nineteen mouths or openings.** Lemma: ekonaviṃśatimukha. Members: eka-ūna-viṃśati, twenty diminished by one + mukha, mouth. Possessive compound. The count is stated here. The familiar list of nineteen faculties comes from interpretation, not an enumerated list in this passage. |
| `praviviktabhuktaijaso` [55, 76) | praviviktabhuk | Nominative singular masculine. **experiencing what is separated or subtle.** Lemma: praviviktabhuj. Members: pravivikta, separated + bhuj, experiencer. pravivikta derives from pra + vi + √vic. Subtle is an interpretive contextual gloss. Detached or separated stays a live lexical alternative. See S4, pravivikta and vic. |
| Same source group | taijasaḥ | Nominative singular masculine. **Taijasa, the second-quarter name.** Lemma: taijasa. Related to tejas, brightness. It does not assert that dreams are physical light. |
| `dvitīyaḥ` [77, 85) | dvitīyaḥ | Nominative singular masculine. **second.** Lemma: dvitīya. |
| `pādaḥ` [86, 91) | pādaḥ | Nominative singular masculine. **quarter, literally foot.** Lemma: pāda. |

**Open question**

Does pravivikta chiefly mean separated from external gross objects, finely differentiated, or subtle? What is supplied by the later interpretation of dream impressions?

## 5. MandUp_5

**Source ID:** `mandukya.gretil.05`. 18 graphic tokens, 18 source groups, 23 teaching components.

> yatra supto na kañcana kāmaṃ kāmayate na kañcana svapnaṃ paśyati tatsuṣuptam | suṣuptasthāna ekībhūtaḥ prajñānaghana evānandamayo hyānandabhukcetomukhaḥ prājñastṛtīyaḥ pādah ||

**Original project rendering**

Where a sleeping person desires no desire at all and sees no dream at all, that is deep sleep. The third quarter is Prājña: its place is deep sleep, it has become unified, it is a compact mass of cognition, it is indeed full of bliss, it experiences bliss, and it has awareness as its opening.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `yatra` [0, 5) | yatra | Indeclinable relative locative adverb. **where, when.** Lemma: yatra. Introduces the defining condition resumed by tat. |
| `supto` [6, 11) | suptaḥ | Past passive participle, nominative singular masculine. **asleep, a sleeping person.** Lemma: √svap / supta. An intransitive-state participle. English sleeping is not a claim that the Sanskrit has a present participle. |
| `na` [12, 14) | na | Indeclinable particle. **not.** Lemma: na. |
| `kañcana` [15, 22) | kañcana | Indefinite pronoun, accusative singular masculine. **any at all.** Lemma: kim + cana. Members: kaṃ, accusative of kim + cana, indefinite particle. Read with na and the following accusative noun. Surface ñ is preserved. |
| `kāmaṃ` [23, 28) | kāmam | Accusative singular masculine. **desire, desired object.** Lemma: kāma. |
| `kāmayate` [29, 37) | kāmayate | Present middle third singular. **desires.** Lemma: √kam. The -aya- present formation expresses desire here. It is not rendered as causes another person to desire. |
| `na` [38, 40) | na | Indeclinable particle. **not.** Lemma: na. |
| `kañcana` [41, 48) | kañcana | Indefinite pronoun, accusative singular masculine. **any at all.** Lemma: kim + cana. Members: kaṃ + cana. |
| `svapnaṃ` [49, 56) | svapnam | Accusative singular masculine. **dream.** Lemma: svapna. |
| `paśyati` [57, 64) | paśyati | Present active third singular, present stem paśya-. **sees.** Lemma: √dṛś. |
| `tatsuṣuptam` [65, 76) | tat | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **that.** Lemma: tad. |
| Same source group | suṣuptam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **deep sleep.** Lemma: suṣupta. Substantivized su + supta, deeply or well asleep. |
| `suṣuptasthāna` [79, 92) | suṣuptasthānaḥ | Nominative singular masculine. **having deep sleep as its sphere.** Lemma: suṣuptasthāna. Members: suṣupta, deep sleep + sthāna, place or sphere. Possessive compound. |
| `ekībhūtaḥ` [93, 102) | ekībhūtaḥ | Nominative singular masculine, participial formation. **become one, unified.** Lemma: ekībhūta. Members: ekī, into one + bhūta, become. The formation in -ī with √bhū expresses becoming one. |
| `prajñānaghana` [103, 116) | prajñānaghanaḥ | Nominative singular masculine. **a compact mass of cognition.** Lemma: prajñānaghana. Members: prajñāna, cognition + ghana, compact mass. Passage 7 explicitly negates this same description of the fourth. |
| `evānandamayo` [117, 129) | eva | Indeclinable particle. **just, indeed, alone.** Lemma: eva. Restrictive or emphatic focus. English alone does not fit every occurrence. |
| Same source group | ānandamayaḥ | Nominative singular masculine. **full of or consisting of bliss.** Lemma: ānandamaya. Members: ānanda, bliss + maya, consisting of or abounding in. The suffix does not itself settle whether bliss is constitutive or abundant. |
| `hyānandabhukcetomukhaḥ` [130, 152) | hi | Indeclinable particle. **for, indeed.** Lemma: hi. Explanatory or emphatic connection. Its exact force depends on the clause. |
| Same source group | ānandabhuk | Nominative singular masculine. **experiencing bliss.** Lemma: ānandabhuj. Members: ānanda, bliss + bhuj, experiencer. |
| Same source group | cetomukhaḥ | Nominative singular masculine. **having awareness as its opening.** Lemma: cetomukha. Members: cetas, awareness or mind + mukha, mouth or opening. Gateway to cognition is an interpretive alternative. The compound alone does not fix the direction of the gateway. |
| `prājñastṛtīyaḥ` [153, 167) | prājñaḥ | Nominative singular masculine. **Prājña, the third-quarter name.** Lemma: prājña. Long initial ā distinguishes this name from prajña, cognizant. |
| Same source group | tṛtīyaḥ | Nominative singular masculine. **third.** Lemma: tṛtīya. |
| `pādah` [168, 173) | pādaḥ | Nominative singular masculine. **quarter.** Lemma: pāda. Teaching form pādaḥ. Source pādah is retained as a transcription anomaly, not silently corrected. |

**Open question**

How should cetomukha be construed, and what does cognition mean when differentiated dream and waking objects are absent?

## 6. MandUp_6

**Source ID:** `mandukya.gretil.06`. 11 graphic tokens, 10 source groups, 12 teaching components.

> eṣa sarveśvara eṣa sarvajña eṣo 'ntaryāmyeṣa yoniḥ sarvasya prabhavāpyayau hi bhūtānām

**Original project rendering**

This is the lord of all. This is the knower of all. This is the inner controller. This is the source of everything, for it is the arising and the disappearance of beings.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `eṣa` [0, 3) | eṣaḥ | Nominative singular masculine. **this.** Lemma: etad. |
| `sarveśvara` [4, 14) | sarveśvaraḥ | Nominative singular masculine. **lord of all.** Lemma: sarveśvara. Members: sarva, all + īśvara, lord. |
| `eṣa` [15, 18) | eṣaḥ | Nominative singular masculine. **this.** Lemma: etad. |
| `sarvajña` [19, 27) | sarvajñaḥ | Nominative singular masculine. **knower of all.** Lemma: sarvajña. Members: sarva, all + jña, knowing. |
| `eṣo 'ntaryāmyeṣa` [28, 44) | eṣaḥ | Nominative singular masculine. **this.** Lemma: etad. |
| Same source group | antaryāmī | Nominative singular masculine. **inner controller.** Lemma: antaryāmin. Members: antar, within + yāmin, controller from √yam. Masculine -in stem, nominative -ī. Final ī becomes y before the next vowel. |
| Same source group | eṣaḥ | Nominative singular masculine. **this.** Lemma: etad. |
| `yoniḥ` [45, 50) | yoniḥ | Nominative singular. The noun is attested as both masculine and feminine. **source, womb.** Lemma: yoni. This surface form does not decide between the attested genders. The same demonstrative referent remains in view. Cappeller and Monier-Williams register both genders. See S4, yoni, and S10. |
| `sarvasya` [51, 59) | sarvasya | Genitive singular, substantivized neuter in context. **of everything.** Lemma: sarva. |
| `prabhavāpyayau` [60, 74) | prabhavāpyayau | Nominative dual masculine, coordinative compound. **arising and disappearance.** Lemma: prabhavāpyaya. Members: prabhava, arising + apyaya, passing away. The dual enumerates two processes. It does not identify two gods. |
| `hi` [75, 77) | hi | Indeclinable particle. **for, indeed.** Lemma: hi. Explanatory or emphatic connection. Its exact force depends on the clause. |
| `bhūtānām` [78, 86) | bhūtānām | Genitive plural neuter, substantivized participial noun. **of beings.** Lemma: bhūta. |

**Open question**

Does eṣaḥ identify Prājña directly with the causal universal, or refer through Prājña to the self announced in passage 2? What argument connects the two levels?

## 7. MandUp_7

**Source ID:** `mandukya.gretil.07`. 23 graphic tokens, 19 source groups, 29 teaching components.

> nāntaḥ prajñaṃ na bahiḥ prajñaṃ nobhayataḥ prajñaṃ na prajñānaghanaṃ na prajñaṃ nāprajñam | adṛśyamavyavahāryamagrāhyamalakṣaṇamacintyamavyapa deśyamekātmapratyayasāraṃ prapañcopaśamaṃ śāntaṃ śivamadvaitaṃ caturthaṃ manyante sa ātmā sa vijñeyaḥ ||

**Original project rendering**

They regard the fourth as neither inwardly cognizant, nor outwardly cognizant, nor cognizant in both ways, nor a compact mass of cognition, nor cognizant, nor non-cognizant. It is not perceptible, is beyond ordinary dealings, cannot be grasped, has no identifying mark, cannot be thought out or designated, has awareness of one self as its core, is the calming of manifold manifestation, is peaceful, auspicious, and nondual. That is the self. That is to be understood.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `nāntaḥ prajñaṃ` [0, 14) | na | Indeclinable particle. **not.** Lemma: na. |
| Same source group | antaḥprajñam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **inwardly cognizant.** Lemma: antaḥprajña. Members: antar/antaḥ, inward + prajña, cognizant. |
| `na` [15, 17) | na | Indeclinable particle. **not.** Lemma: na. |
| `bahiḥ prajñaṃ` [18, 31) | bahiḥprajñam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **outwardly cognizant.** Lemma: bahiḥprajña. Members: bahiḥ, outward + prajña, cognizant. |
| `nobhayataḥ prajñaṃ` [32, 50) | na | Indeclinable particle. **not.** Lemma: na. |
| Same source group | ubhayataḥprajñam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **cognizant in both ways.** Lemma: ubhayataḥprajña. Members: ubhayatas, on both sides or in both ways + prajña, cognizant. |
| `na` [51, 53) | na | Indeclinable particle. **not.** Lemma: na. |
| `prajñānaghanaṃ` [54, 68) | prajñānaghanam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **a compact mass of cognition.** Lemma: prajñānaghana. Members: prajñāna, cognition + ghana, compact mass. The negation distinguishes the fourth from the description of deep sleep in passage 5. |
| `na` [69, 71) | na | Indeclinable particle. **not.** Lemma: na. |
| `prajñaṃ` [72, 79) | prajñam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **cognizant.** Lemma: prajña. Short initial a. Do not read the distinct quarter-name Prājña here. |
| `nāprajñam` [80, 89) | na | Indeclinable particle. **not.** Lemma: na. |
| Same source group | aprajñam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **non-cognizant.** Lemma: aprajña. Members: a, privative + prajña, cognizant. Both the independent na and the internal privative a remain visible. Neither ordinary cognition nor simple non-cognition is affirmed. |
| `adṛśyamavyavahāryamagrāhyamalakṣaṇamacintyamavyapa deśyamekātmapratyayasāraṃ` [92, 168) | adṛśyam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **not perceptible.** Lemma: adṛśya. Members: a, privative + dṛśya, to be seen. Acquired reading adṛśyam. The reference witnesses have adṛṣṭam, unseen. They are not silently equated. See S1–S3. Source relation: Seven teaching components are carried by two printed graphic tokens. No seven-way exact character split is claimed, since the stored source has fused sandhi and a broken word. |
| Same source group | avyavahāryam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **not available for ordinary dealings.** Lemma: avyavahārya. Members: a, privative + vyavahārya, suitable for dealing or transaction. |
| Same source group | agrāhyam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **not graspable.** Lemma: agrāhya. Members: a, privative + grāhya, to be grasped, from √grah. |
| Same source group | alakṣaṇam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **without an identifying mark.** Lemma: alakṣaṇa. Members: a, privative + lakṣaṇa, characteristic mark. |
| Same source group | acintyam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **not capturable in thought.** Lemma: acintya. Members: a, privative + cintya, to be thought, from √cint. |
| Same source group | avyapadeśyam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **not designatable.** Lemma: avyapadeśya. Members: a, privative + vyapadeśya, to be designated. The source breaks avyapa deśyam across a line. This teaching join is explicit, and both source tokens are accounted for. |
| Same source group | ekātmapratyayasāram | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **having awareness of one self as its core.** Lemma: ekātmapratyayasāra. Members: eka, one + ātman, self + pratyaya, awareness or recognition + sāra, core or basis. This is a provisional compound relation. Grounded in recognition of the same self and accessible through self-cognition alone are alternatives. The wording does not by itself choose between them. See S5, pratyaya, and S6, sāra. |
| `prapañcopaśamaṃ` [169, 184) | prapañcopaśamam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **calming or cessation of manifold manifestation.** Lemma: prapañcopaśama. Members: prapañca, manifold expansion or manifestation + upaśama, calming or cessation. Do not reduce this to stopping verbal thought or expand it automatically into physical destruction. |
| `śāntaṃ` [185, 191) | śāntam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **peaceful, calmed.** Lemma: śānta. Past participial adjective associated with √śam. |
| `śivamadvaitaṃ` [192, 205) | śivam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **auspicious.** Lemma: śiva. Adjectival in this list. This word alone does not assert identity with the deity Śiva. |
| Same source group | advaitam | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **without duality.** Lemma: advaita. Members: a, privative + dvaita, duality. The term is in this primary wording. Its presence does not supply every proposition of a later philosophical system. |
| `caturthaṃ` [206, 215) | caturtham | Accusative singular, predicative with caturtham. Masculine and neuter forms coincide. **the fourth.** Lemma: caturtha. Ordinal used substantivally, with quarter or self understood. The primary passage uses caturtha, not the label turīya. |
| `manyante` [216, 224) | manyante | Present middle third plural. **they consider, they regard.** Lemma: √man. Governs the accusative descriptions. The subject group is not named. |
| `sa` [225, 227) | saḥ | Nominative singular masculine. **that, that same one.** Lemma: tad. Demonstrative, often resumes the referent rather than introducing another self. |
| `ātmā` [228, 232) | ātmā | Nominative singular masculine. **self.** Lemma: ātman. The local text determines the scope. Neither ego nor a fully specified later doctrine is silently substituted. |
| `sa` [233, 235) | saḥ | Nominative singular masculine. **that, that same one.** Lemma: tad. Demonstrative, often resumes the referent rather than introducing another self. |
| `vijñeyaḥ` [236, 244) | vijñeyaḥ | Gerundive, nominative singular masculine. **to be known or discerned.** Lemma: vi + √jñā. A requirement or characterization of knowability. It is not a report that a particular reader has realized it. |

**Open question**

What does the self-cognition compound license positively after the exclusions, and how should cognition be predicated without restoring a mode the passage denies?

## 8. MandUp_8

**Source ID:** `mandukya.gretil.08`. 11 graphic tokens, 9 source groups, 15 teaching components.

> so 'yamātmādhyakṣaramoṅkāro 'dhimātraṃ pādā mātrā mātrāśca pādā akāra ukāro makāra iti ||

**Original project rendering**

This same self, considered with respect to the syllable, is Oṃ. Considered with respect to its sound elements, the quarters are the elements, and the elements are the quarters: A, U, and M.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `so 'yamātmādhyakṣaramoṅkāro 'dhimātraṃ` [0, 38) | saḥ | Nominative singular masculine. **that, that same one.** Lemma: tad. Demonstrative, often resumes the referent rather than introducing another self. Source relation: Three graphic tokens contain six teaching components. The apostrophes are source elision signs. The second adverb begins the next explanatory perspective. |
| Same source group | ayam | Nominative singular masculine. **this.** Lemma: idam. |
| Same source group | ātmā | Nominative singular masculine. **self.** Lemma: ātman. The local text determines the scope. Neither ego nor a fully specified later doctrine is silently substituted. |
| Same source group | adhyakṣaram | Indeclinable adverbial compound. **with reference to the syllable.** Lemma: adhyakṣara. Members: adhi, with reference to + akṣara, syllable. |
| Same source group | oṅkāraḥ | Nominative singular masculine. **the utterance Oṃ.** Lemma: oṃkāra. Members: om/oṃ + kāra, naming the sound. The acquired source writes oṅkāra. No pronunciation or acoustic inference is imposed by this transliteration. |
| Same source group | adhimātram | Indeclinable adverbial compound. **with reference to the sound elements or measures.** Lemma: adhimātra. Members: adhi, with reference to + mātrā, measure or sound element. |
| `pādā` [39, 43) | pādāḥ | Nominative plural masculine. **quarters.** Lemma: pāda. |
| `mātrā` [44, 49) | mātrāḥ | Nominative plural feminine. **sound elements or measures.** Lemma: mātrā. |
| `mātrāśca` [50, 58) | mātrāḥ | Nominative plural feminine. **sound elements or measures.** Lemma: mātrā. |
| Same source group | ca | Indeclinable particle. **and.** Lemma: ca. |
| `pādā` [59, 63) | pādāḥ | Nominative plural masculine. **quarters.** Lemma: pāda. |
| `akāra` [64, 69) | akāraḥ | Nominative singular masculine. **the sound A.** Lemma: akāra. Members: a + kāra, a sound-name formation. |
| `ukāro` [70, 75) | ukāraḥ | Nominative singular masculine. **the sound U.** Lemma: ukāra. Members: u + kāra, a sound-name formation. |
| `makāra` [76, 82) | makāraḥ | Nominative singular masculine. **the sound M.** Lemma: makāra. Members: ma + kāra, a sound-name formation. |
| `iti` [83, 86) | iti | Indeclinable particle. **thus.** Lemma: iti. Quotation or naming boundary. It is not an additional named object. |

**Open question**

How should mātrā be translated so that its phonetic role and its relation to measure remain visible through passage 12?

## 9. MandUp_9

**Source ID:** `mandukya.gretil.09`. 13 graphic tokens, 12 source groups, 19 teaching components.

> jāgaritasthāno vaiśvānaro 'kāraḥ prathamā mātrāpterādimattvādvāpnoti ha vai sarvān kāmānādiśca bhavati ya evaṃ veda ||

**Original project rendering**

Vaiśvānara, whose place is waking, is A, the first sound element, because of reaching or because of being first. Whoever knows in this way indeed reaches all desired things and becomes first.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `jāgaritasthāno` [0, 14) | jāgaritasthānaḥ | Nominative singular masculine. **having waking as its sphere.** Lemma: jāgaritasthāna. Members: jāgarita, waking + sthāna, place or sphere. Possessive compound. |
| `vaiśvānaro 'kāraḥ` [15, 32) | vaiśvānaraḥ | Nominative singular masculine. **Vaiśvānara, the first-quarter name.** Lemma: vaiśvānara. A name associated with all people or the universal human. This lexical association does not settle the relation between cosmic and individual descriptions. |
| Same source group | akāraḥ | Nominative singular masculine. **the sound A.** Lemma: akāra. Members: a + kāra, a sound-name formation. |
| `prathamā` [33, 41) | prathamā | Nominative singular feminine. **first.** Lemma: prathama. |
| `mātrāpterādimattvādvāpnoti` [42, 68) | mātrā | Nominative singular feminine. **measure, sound element.** Lemma: mātrā. A sound element in this local analysis. The wider measure sense remains relevant to amātra in passage 12. See S8, mātrā. Source relation: This single fused source token crosses from the identification and its reasons into the promised result. mātrā + āpteḥ and vā + āpnoti share vowels in the surface. |
| Same source group | āpteḥ | Ablative singular feminine, causal function in this construction. **because of reaching or pervasion.** Lemma: āpti. Genitive and ablative singular have the same form. The grounds construction selects ablative here. |
| Same source group | ādimattvāt | Ablative singular neuter, causal function in this construction. **because of having a beginning or priority.** Lemma: ādimattva. Members: ādi, beginning + mat, possessing + tva, abstract state. |
| Same source group | vā | Indeclinable particle. **or.** Lemma: vā. Offers alternative grounds for the sound correspondence. |
| Same source group | āpnoti | Present active third singular. **reaches, attains.** Lemma: √āp. |
| `ha` [69, 71) | ha | Indeclinable particle. **indeed.** Lemma: ha. Vedic discourse or emphasis particle, here accompanying vai. |
| `vai` [72, 75) | vai | Indeclinable particle. **indeed, assuredly.** Lemma: vai. |
| `sarvān` [76, 82) | sarvān | Accusative plural masculine. **all.** Lemma: sarva. |
| `kāmānādiśca` [83, 94) | kāmān | Accusative plural masculine. **desires or desired objects.** Lemma: kāma. |
| Same source group | ādiḥ | Nominative singular masculine. **first, a beginning.** Lemma: ādi. Predicate nominative with bhavati. Priority is the contextual sense. |
| Same source group | ca | Indeclinable particle. **and.** Lemma: ca. |
| `bhavati` [95, 102) | bhavati | Present active third singular. **is, becomes.** Lemma: √bhū. English born in the lineage clause is a contextual rendering, not a separate birth verb. |
| `ya` [103, 105) | yaḥ | Nominative singular masculine. **whoever.** Lemma: yad. The surface ya before evam preserves ordinary sandhi. The referent is the person who knows in the stated way. |
| `evaṃ` [106, 110) | evam | Indeclinable particle. **thus, in this way.** Lemma: evam. |
| `veda` [111, 115) | veda | Perfect active third singular with present stative sense. **knows.** Lemma: √vid. Finite verb, not the noun Veda. |

**Open question**

Does āpti emphasize pervasion, attainment, or both, and how does the text intend the knowledge of the correspondence to produce the stated benefit?

## 10. MandUp_10

**Source ID:** `mandukya.gretil.10`. 15 graphic tokens, 15 source groups, 23 teaching components.

> svapnasthānastaijasa ukāro dvitīyā mātrotkarṣād ubhayatvādvotkarṣati ha vai jñānasantatiṃ samānaśca bhavati nāsyābrahmavitkule bhavati ya evaṃ veda ||

**Original project rendering**

Taijasa, whose place is dream, is U, the second sound element, because of elevation or because of its relation to both. Whoever knows in this way indeed raises the continuity of knowledge and becomes equal. No one ignorant of brahman is born or exists in that person’s family.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `svapnasthānastaijasa` [0, 20) | svapnasthānaḥ | Nominative singular masculine. **having dream as its sphere.** Lemma: svapnasthāna. Members: svapna, dream + sthāna, place or sphere. Possessive compound. |
| Same source group | taijasaḥ | Nominative singular masculine. **Taijasa, the second-quarter name.** Lemma: taijasa. Related to tejas, brightness. It does not assert that dreams are physical light. |
| `ukāro` [21, 26) | ukāraḥ | Nominative singular masculine. **the sound U.** Lemma: ukāra. Members: u + kāra, a sound-name formation. |
| `dvitīyā` [27, 34) | dvitīyā | Nominative singular feminine. **second.** Lemma: dvitīya. |
| `mātrotkarṣād` [35, 47) | mātrā | Nominative singular feminine. **measure, sound element.** Lemma: mātrā. A sound element in this local analysis. The wider measure sense remains relevant to amātra in passage 12. See S8, mātrā. |
| Same source group | utkarṣāt | Ablative singular masculine, causal function in this construction. **because of elevation or superiority.** Lemma: utkarṣa. ut + √kṛṣ underlies the nominal formation. The U sound association is the text’s reasoning. |
| `ubhayatvādvotkarṣati` [48, 68) | ubhayatvāt | Ablative singular neuter, causal function in this construction. **because of bothness.** Lemma: ubhayatva. Members: ubhaya, both + tva, abstract state. Being in the middle is a contextual interpretation of the relation, not another explicit word. |
| Same source group | vā | Indeclinable particle. **or.** Lemma: vā. Offers alternative grounds for the sound correspondence. |
| Same source group | utkarṣati | Present active third singular. **raises, advances.** Lemma: ut + √kṛṣ. |
| `ha` [69, 71) | ha | Indeclinable particle. **indeed.** Lemma: ha. Vedic discourse or emphasis particle, here accompanying vai. |
| `vai` [72, 75) | vai | Indeclinable particle. **indeed, assuredly.** Lemma: vai. |
| `jñānasantatiṃ` [76, 89) | jñānasantatim | Accusative singular feminine. **continuity or succession of knowledge.** Lemma: jñānasantati. Members: jñāna, knowledge + santati, continuity or succession. The compound does not settle mental stream versus transmitted line of knowledge. |
| `samānaśca` [90, 99) | samānaḥ | Nominative singular masculine. **equal, alike.** Lemma: samāna. The primary clause gives no explicit comparison. An object such as friend or enemy belongs to the commentary’s explanation. |
| Same source group | ca | Indeclinable particle. **and.** Lemma: ca. |
| `bhavati` [100, 107) | bhavati | Present active third singular. **is, becomes.** Lemma: √bhū. English born in the lineage clause is a contextual rendering, not a separate birth verb. |
| `nāsyābrahmavitkule` [108, 126) | na | Indeclinable particle. **not.** Lemma: na. |
| Same source group | asya | Genitive singular masculine in context. **of this person.** Lemma: idam. |
| Same source group | abrahmavit | Nominative singular masculine. **one who does not know brahman.** Lemma: abrahmavid. Members: a, privative + brahman, brahman + vid, knowing. Negative a is inside the noun. Combined with the independent na, the clause says no non-knower, not no knower. |
| Same source group | kule | Locative singular neuter. **in the family or lineage.** Lemma: kula. |
| `bhavati` [127, 134) | bhavati | Present active third singular. **is, becomes.** Lemma: √bhū. English born in the lineage clause is a contextual rendering, not a separate birth verb. |
| `ya` [135, 137) | yaḥ | Nominative singular masculine. **whoever.** Lemma: yad. The surface ya before evam preserves ordinary sandhi. The referent is the person who knows in the stated way. |
| `evaṃ` [138, 142) | evam | Indeclinable particle. **thus, in this way.** Lemma: evam. |
| `veda` [143, 147) | veda | Perfect active third singular with present stative sense. **knows.** Lemma: √vid. Finite verb, not the noun Veda. |

**Open question**

Equal to whom or in what respect? Does jñānasantati refer to a stream of cognition, a transmitted succession of knowledge, or an intentional overlap?

## 11. MandUp_11

**Source ID:** `mandukya.gretil.11`. 14 graphic tokens, 14 source groups, 19 teaching components.

> suṣuptasthānaḥ prājño makārastṛtīyā mātrā miterapītervā minoti ha vā idaṃ sarvamapītiśca bhavati ya evaṃ veda ||

**Original project rendering**

Prājña, whose place is deep sleep, is M, the third sound element, because of measuring or because of entering into dissolution. Whoever knows in this way indeed measures all this and becomes its place of entering or dissolution.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `suṣuptasthānaḥ` [0, 14) | suṣuptasthānaḥ | Nominative singular masculine. **having deep sleep as its sphere.** Lemma: suṣuptasthāna. Members: suṣupta, deep sleep + sthāna, place or sphere. Possessive compound. |
| `prājño` [15, 21) | prājñaḥ | Nominative singular masculine. **Prājña, the third-quarter name.** Lemma: prājña. Long initial ā distinguishes this name from prajña, cognizant. |
| `makārastṛtīyā` [22, 35) | makāraḥ | Nominative singular masculine. **the sound M.** Lemma: makāra. Members: ma + kāra, a sound-name formation. |
| Same source group | tṛtīyā | Nominative singular feminine. **third.** Lemma: tṛtīya. |
| `mātrā` [36, 41) | mātrā | Nominative singular feminine. **measure, sound element.** Lemma: mātrā. A sound element in this local analysis. The wider measure sense remains relevant to amātra in passage 12. See S8, mātrā. |
| `miterapītervā` [42, 55) | miteḥ | Ablative singular feminine, causal function in this construction. **because of measuring.** Lemma: miti. Genitive and ablative singular coincide. The reasons construction supports ablative. |
| Same source group | apīteḥ | Ablative singular feminine, causal function in this construction. **because of entering or dissolution.** Lemma: apīti. Members: api + √i gives the entering sense underlying apīti. Entry, merging and dissolution remain interpretive alternatives. It is not an independent verbal root api meaning dissolve. See S9, apīti. |
| Same source group | vā | Indeclinable particle. **or.** Lemma: vā. Offers alternative grounds for the sound correspondence. |
| `minoti` [56, 62) | minoti | Present active third singular. **measures, establishes.** Lemma: √mi. The measuring association with miti drives the local explanation. A particular metaphysical interpretation of measuring needs further argument. |
| `ha` [63, 65) | ha | Indeclinable particle. **indeed.** Lemma: ha. Vedic discourse or emphasis particle, here accompanying vai. |
| `vā` [66, 68) | vai | Indeclinable particle. **indeed, assuredly.** Lemma: vai. Source surface vā before idam is explained as the sandhi form of emphatic vai. TITUS explicitly gives vai in its unsandhied reference line. Keep distinct from alternative vā in miteḥ apīteḥ vā. |
| `idaṃ` [69, 73) | idam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **this.** Lemma: idam. |
| `sarvamapītiśca` [74, 88) | sarvam | Neuter nominative/accusative singular. Nominal clause or substantivized expression. **all, the whole.** Lemma: sarva. |
| Same source group | apītiḥ | Nominative singular feminine. **entry or dissolution.** Lemma: apīti. Predicate noun with bhavati. Place of entering is an explanatory English expansion. Its grammatical feminine gender does not change the referent. |
| Same source group | ca | Indeclinable particle. **and.** Lemma: ca. |
| `bhavati` [89, 96) | bhavati | Present active third singular. **is, becomes.** Lemma: √bhū. English born in the lineage clause is a contextual rendering, not a separate birth verb. |
| `ya` [97, 99) | yaḥ | Nominative singular masculine. **whoever.** Lemma: yad. The surface ya before evam preserves ordinary sandhi. The referent is the person who knows in the stated way. |
| `evaṃ` [100, 104) | evam | Indeclinable particle. **thus, in this way.** Lemma: evam. |
| `veda` [105, 109) | veda | Perfect active third singular with present stative sense. **knows.** Lemma: √vid. Finite verb, not the noun Veda. |

**Open question**

Is the promised apīti chiefly a merging, a destination into which things enter, or a description of recognizing their causal unity?

## 12. MandUp_12

**Source ID:** `mandukya.gretil.12`. 14 graphic tokens, 12 source groups, 19 teaching components.

> amātraścaturtho 'vyavahāryaḥ prapañcopaśamaḥ śivo 'dvaita evamoṅkāra ātmaiva saṃviśatyātmanātmānaṃ ya evaṃ veda | ya evaṃ veda ||

**Original project rendering**

The fourth is without a sound element or measure, beyond ordinary dealings, the calming of manifold manifestation, auspicious, and nondual. Thus Oṃ is the self itself. Whoever knows in this way enters the self through the self. Whoever knows in this way.

| Exact source and span | Teaching form | Grammar and local meaning |
|---|---|---|
| `amātraścaturtho 'vyavahāryaḥ` [0, 28) | amātraḥ | Nominative singular masculine. **without a sound element or measure.** Lemma: amātra. Members: a, privative + mātrā, measure or sound element. Nominative masculine adjective. The phonetic contrast is with the three mātrās. Silence is an interpretation, not an additional source word. |
| Same source group | caturthaḥ | Nominative singular masculine. **the fourth.** Lemma: caturtha. |
| Same source group | avyavahāryaḥ | Nominative singular masculine. **not available for ordinary dealings.** Lemma: avyavahārya. Members: a, privative + vyavahārya, suitable for dealing. |
| `prapañcopaśamaḥ` [29, 44) | prapañcopaśamaḥ | Nominative singular masculine. **calming or cessation of manifold manifestation.** Lemma: prapañcopaśama. Members: prapañca, manifold manifestation + upaśama, calming or cessation. |
| `śivo 'dvaita` [45, 57) | śivaḥ | Nominative singular masculine. **auspicious.** Lemma: śiva. |
| Same source group | advaitaḥ | Nominative singular masculine. **without duality.** Lemma: advaita. Members: a, privative + dvaita, duality. |
| `evamoṅkāra` [58, 68) | evam | Indeclinable particle. **thus, in this way.** Lemma: evam. |
| Same source group | oṅkāraḥ | Nominative singular masculine. **the utterance Oṃ.** Lemma: oṃkāra. Members: om/oṃ + kāra, naming the sound. The acquired source writes oṅkāra. No pronunciation or acoustic inference is imposed by this transliteration. |
| `ātmaiva` [69, 76) | ātmā | Nominative singular masculine. **self.** Lemma: ātman. The local text determines the scope. Neither ego nor a fully specified later doctrine is silently substituted. |
| Same source group | eva | Indeclinable particle. **just, indeed, alone.** Lemma: eva. Restrictive or emphatic focus. English alone does not fit every occurrence. |
| `saṃviśatyātmanātmānaṃ` [77, 98) | saṃviśati | Present active third singular. **enters.** Lemma: sam + √viś. Source relation: ātmanā + ātmānam shares the joining ā. Separate roles are retained: means and object. A non-spatial realization reading is an interpretation, not supplied by a second verb. |
| Same source group | ātmanā | Instrumental singular masculine. **by or through the self.** Lemma: ātman. |
| Same source group | ātmānam | Accusative singular masculine. **the self, as the object of entering.** Lemma: ātman. |
| `ya` [99, 101) | yaḥ | Nominative singular masculine. **whoever.** Lemma: yad. The surface ya before evam preserves ordinary sandhi. The referent is the person who knows in the stated way. |
| `evaṃ` [102, 106) | evam | Indeclinable particle. **thus, in this way.** Lemma: evam. |
| `veda` [107, 111) | veda | Perfect active third singular with present stative sense. **knows.** Lemma: √vid. Finite verb, not the noun Veda. |
| `ya` [114, 116) | yaḥ | Nominative singular masculine. **whoever.** Lemma: yad. The surface ya before evam preserves ordinary sandhi. The referent is the person who knows in the stated way. |
| `evaṃ` [117, 121) | evam | Indeclinable particle. **thus, in this way.** Lemma: evam. |
| `veda` [122, 126) | veda | Perfect active third singular with present stative sense. **knows.** Lemma: √vid. Finite verb, not the noun Veda. Source relation: The source repeats the closing relative clause. The second occurrence is independently accounted for and retained. |

**Open question**

How is entry to be understood when the destination is the self and the fourth is nondual? What does amātra exclude beyond an additional sound element?

## Source and review boundary

The exact base XML has SHA-256 `2a6fe2c4a67df2f11b06fc136c74a0677271c705c5ed9cffa434bf37cd49ba58`. GRETIL credits Jeff Samuels and provides this witness under CC BY-NC-SA 4.0. Its header does not identify a printed edition. The normalized importer separately preserves the twelve primary spans, the invocations and the twenty-nine interleaved Kārikā verses. This ledger analyses only the twelve primary `text` fields. Source headings and commentary are not silently treated as scripture words.

The full exact mapping is in [the canonical ledger](../../data/word-ledgers/mandukya.json). Run `python scripts/validate_word_ledgers.py` to check source hashes, passage IDs, character coverage, token mapping and derived counts. This integrity check does not certify the grammar. Difficult compound relations, the scope of self and cognition, and the text’s promised effects remain open, as documented in the passage questions.

## References

- [[S1] Acquired Jeff Samuels GRETIL Māṇḍūkya witness. Twelve primary spans separated from twenty-nine Kārikā verses. CC BY-NC-SA 4.0.](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_mANDUkyopaniSad-alt.xml)
- [[S2] TITUS reference text based on Limaye–Vadekar1958. Reference-only comparison, no imported source bytes.](https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/av/upanisad/mandukya/mandut.htm)
- [[S3] GRETIL Sanskrit mūla, Kārikā, and Śaṅkara-attributed commentary compilation. Commentary transcription is explicitly not proofread.](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mANDUkyopaniSad-comm.htm)
- [[S4] Cappeller1891 dictionary, GRETIL/CDSL transcription, pravivikta, mi, and miti.](https://gretil.sub.uni-goettingen.de/gretil/6_sres/2_dict/cappse_u.htm)
- [[S5] Monier-Williams1899, p.673, pratyaya.](https://www.sanskrit-lexicon.uni-koeln.de/scans/MWScan/MWScanpdf/mw0673-pratisvana.pdf)
- [[S6] Monier-Williams1899, p.1208, sāra.](https://www.sanskrit-lexicon.uni-koeln.de/scans/MWScan/MWScanpdf/mw1208-sAr.pdf)
- [[S7] Monier-Williams, prapañca, University of Hyderabad/Cologne edition.](https://sanskrit.uohyd.ac.in/SKT/MW/169.html)
- [[S8] Monier-Williams, mātrā, University of Hyderabad/Cologne edition.](https://sanskrit.uohyd.ac.in/SKT/MW/200.html)
- [[S9] Monier-Williams, apīti, University of Hyderabad/Cologne edition.](https://sanskrit.uohyd.ac.in/SKT/MW/12.html)
- [[S10] Monier-Williams 1899, p.858, yoni. Both masculine and feminine are registered. Used for the gender qualification in passage 6.](https://www.sanskrit-lexicon.uni-koeln.de/scans/MWScan/MWScanpdf/mw0858-yoginI.pdf)

Lexical references are cited for ranges of meaning, not as authorities that settle a particular interpretation. Exact base wording is retained under its source licence. The project renderings and analyses remain provisional.
