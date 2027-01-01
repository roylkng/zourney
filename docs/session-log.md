# Session log

## 2026-12-27 · Repository and translation review at `4b152c7`

The [repository review](repository-review-2026-12-27.md) recommends pausing new Rigveda packets for quality checks and continuing source acquisition. The rebuild and integrity checks passed. Of 5,829 recorded verses, 2,221 project translations repeat the Sanskrit tokens in order, including every verse in books 2–4. The [read-only audit](../scripts/audit_reading_quality.py) lists passages to inspect. Its flags do not establish a translation error rate.

The 90 reported Saṃhitā gaps are present in the preserved GRETIL files under labels without a segment letter. The older comparison references, grammatical analyses and prose source mappings also need review. The audit changed no source, reading, checkpoint or independent-review count.

## 2026-12-27 · Corrective workflow and RV 1.1 pilot

The current [work list](TODO.md) and [Pi instructions](../AGENTS.md) replace the superseded [session snapshot](session-log-pre-review.md). Earlier history remains available with `git show 000e73b^:docs/session-log.md`. The generator now writes only a bounded summary in the work list.

The rebuild counts 9 evidence-backed provisional readings, 5,820 drafts and zero independent human reviews. The previous 5,829 count measured packet inventory. I retained the existing English for RV 1.1.1–9 after checking the Sanskrit, notes and archived Griffith hymn, adding syntax, context, comparison excerpts and reasons. Verse 7 retains the disputed interpretation of doṣāvastaḥ. Verse 8 depends on the preceding sentence. The next repair is RV 1.2.1. Reassess older notes before accepting them and keep the draft lemma graph out of conclusions.

All 90 unsuffixed Saṃhitā references are present, and the 29 erroneous absence flags in book 7 are corrected. Direct collation now covers 11,658 comparisons. Of these, 3,565 differ after initial normalization. These include orthographic differences. The 3,581 historical Aufrecht-based references remain identifiable separately. Duplicate 9.97.36 is blocked pending explicit alignment. Seven existing prose scans are linked to catalogue works, bringing recorded Sanskrit source presence to 18/23 prose identities. Fragment identities and extent still need checking.

The normal and standalone builds and validators passed, including the localhost reader tests and verification of 475 source files. Ten regression tests passed. The rebuilt reader returned 9 word studies, 5,820 drafts and `rv.01.002.01` as the next reading. Pi's installed resource loader recognized the project instructions and command in an isolated trusted-project check. An already running session still needs a fresh instruction.

## 2026-12-27 · Vāyu, RV 1.2.1–3

I checked the [first three verses](../notes/rigveda/01.002.md) against both VedaWeb witnesses, both GRETIL layers and Griffith 1.2. The 27 teaching entries correspond to 27 source units. The three occurrences of the editorial marker after vāyo remain within their source units. The hymn turns to two addressees at verse 4.

- In 1.2.1, *teṣām pāhi śrudhī havam* still reads “Drink of them and hear the call.” The partitive refers to the Soma portions. Sāyaṇa allows an understood share. The quality suggested by *darśata* remains open.
- In 1.2.2, *ukthebhir jarante tvām acchā* describes one act of singing toward Vāyu. I removed a repeated expression of direction and shortened “know the appointed days” to “know the days.” The surrounding rite suggests timing. See Thomson p. 323 and the parallel in RV 8.2.16. I could check only an indexed excerpt of Sāyaṇa for this verse.
- In 1.2.3, *tava prapṛñcatī dhenā jigāti dāśuṣe* previously gave a “reaching stream.” The working reading now gives Vāyu a voice reaching the giver, following Sāyaṇa’s *vāk* and comparing RV 10.104.10. Griffith’s stream remains plausible. The separated plural *dhenāḥ* in the river comparison at 4.58.6 cautions against treating identical continuous spellings as identical forms. The choice and the force of *prapṛñcatī* remain open. The reader now shows the reasons for uncertain words.

The full audit still flags 4,431 verses for inspection. All 11,658 witness comparisons replayed, including the recorded differences. The build, standalone validation with HTTP checks, JavaScript syntax check and all ten unit tests passed. Of 5,829 packet verses, 12 have evidence-backed first passes and 5,817 remain drafts. There are zero independent human reviews. The next reading is RV 1.2.4.

## 2026-12-27 · Sāmaveda prose source checks

The [source audit](samaveda-prose-candidates.md) and [gap register](../data/missing-items-register.json) distinguish five already captured prose identities from the five outstanding ones. Four outstanding works now have specific electronic leads. The earlier “no witness” statement for Saṃhitopaniṣad was incorrect. The Sharma reprint contains Devatādhyāya, Saṃhitopaniṣad and Vaṃśa with Sanskrit commentary. The third title is hard to recognize in the OCR at index 225 but clear in the scan. I verified all four temporary file hashes, all 259 OCR leaf identifiers, selected body images and the end leaves.

The printed rights notice and digitizer’s CC0 marking remain unresolved. No new source or translation was added to the archive. Check the earlier Saṃhitopaniṣad edition separately. The post-register build, full standalone validation and register count checks passed.

## 2026-12-27 · Acquisition and Pi supervision

The [inspection report](source-acquisition-2026-12-27.md) records five volumes, 492 scan pages and 26 new vendor files. Burnell’s Sāmavidhāna and Jaiminīya Ārṣeya add 102 and 30 Sanskrit source views. The Saṃhitopaniṣad and Vaṃśa commentary scans remain reference-only. Keith’s Śāṅkhāyana adds 72 English pages from the Berkeley copy. I verified the blank page in a different copy, the Berkeley image of printed p. 12, and the transition from translation to appendix. OCR is uncorrected. The remaining commentary, end matter, recension and rights checks are recorded in the source plan.

Active Sanskrit presence rose from 140 to 142 of 148 work identities. English presence rose from 71 to 72. There are 2,009 source views and 7,982 English records. All 47 missing Muktikā English entries now have candidate file and line pointers. No new English Upaniṣad capture was credited. Seven ranges in the broader candidate register lack an established local credit. No blanket reuse evidence was found for this compilation. Structured Sanskrit remains 53,205 passages. Packet inventory is 5,829 with 12 evidence-backed first passes, 5,817 drafts and zero independent reviews. The next reading remains RV 1.2.4.

The [supervisor guide](pi-supervision.md) and [generated source plan](source-plan.md) now control default Pi continuation. The plan includes all active catalogue identities, the known partial-English cases, selected source defects and individual extent audits. First assigned search is Kapiṣṭhala-Kaṭha, including comparison of two reprint leads and the 1932 control. Attempts require a task-specific evidence note. Review of a worker submission is separate from human philological review.

The build, standalone export, full validator with HTTP checks, all 13 tests, source-plan check and diff check passed. All 501 vendor files verified. I checked the five new source associations and the unchanged reading checkpoint through the rebuilt reader. Pi’s installed resource loader recognized AGENTS.md and both project commands in an isolated trusted-project test. No agent was started.

## 2026-12-27 · Source evaluation and research governance

The [source evaluation](source-evaluation.md) now reconciles all 221 registrations with 53,205 structured records, 2,009 views and 7,982 English records. It distinguishes six discovery entries and 215 registrations with files. Sanskrit for 95 of the 108 Muktikā identities relies entirely on Wikisource in the present primary mappings. Of 72 work identities with English reader records, 71 have a single translator credit string. The remaining case has limited overlap. The separate Taittirīya-associated Mahānārāyaṇa still has no reader row. Three stored Sanskrit sources have no rows of their own.

The plan now separates catalogue context from actual candidate links. Twenty-one missing English assignments have only a search route. Six scan metadata descriptions incorrectly called a Public Domain Mark an uploader dedication. Corrected the register and historical scan manifest, regenerated the scan audit and views and retained original vendor bytes. Edition-level reuse questions remain open.

The [research programme](research-programme.md) evaluates future additions, covers the extended and deferred inventory and defines the path from passage to theory and learning checks. The [three cases](research-cases.md) reference all nine existing claims. The validator checks evidence against relation endpoints and rejects current support from rejected or superseded claims. No test of reader learning or independent philological review was performed. No acquisition, reading credit, assertion or queue status changed. The next task remains `find/sa/kapisthala-katha-samhita`.

The standalone build and full validation including HTTP checks passed with 501 vendor files. All 17 unit tests, the wrong-edition rejection, source-plan, source-evaluation, research-case, local document link and diff checks passed. The installed Pi resource loader recognized both prompts and the updated root instructions without starting an agent.

## 2026-12-27 · Integrate GitHub main through RV 7.102

Integrated the 20 upstream commits through `084c756`. The [historical snapshot](session-log-pre-review.md) retains the previous log, including the later inventory checkpoint. All 16 additional hymn packets lacked the required first-pass evidence. Every one of their 110 verses also triggered a screening flag. Changed only hymn and verse statuses to draft, verified the remaining packet bytes against the remote commit and left all authored files intact. No change to the reading gate or its legacy boundary.

The combined archive has 5,939 packet passages, 5,927 drafts, 12 evidence-backed first passes and zero independent reviews. The audit flags 4,541 verses for inspection. The reading checkpoint remains RV 1.2.4 and the inventory gap moves to RV 7.103.1. The 11,878 collation comparisons passed consistency checks, with 3,627 direct GRETIL differences retained for inspection. The standalone rebuild, full validator including HTTP checks and 501 vendor files, all 17 tests, source and research checks and wrong-edition regression passed. The next Pi assignment remains `find/sa/kapisthala-katha-samhita`.

## 2026-12-27 · Review of remote main at `11863c2`

The two commits after `5550875` preserve the source archive, quality rules and Pi instructions. The author timestamp for the initial RV 7.103 packet precedes integration. The follow-up demotes the ten verses to drafts. A clean rebuild in an isolated copy reproduced the tracked files. All 17 tests, full standalone validation with 501 vendor hashes, 11,898 witness comparisons and the source plan passed. The remote totals are 5,949 packets at verse level, 5,937 drafts, 12 credited first passes and zero independent reviews. The next evidence checkpoint remains RV 1.2.4.

Keep RV 7.103 out of accepted study. All ten translations contain ellipses and 48 glosses are incomplete. Compare [the packet](https://github.com/roylkng/zourney/blob/11863c29526c7f0a81dcbb6c786305f3db338e3d/data/readings/rv-07-103.json) with [Griffith 7.103](https://en.wikisource.org/wiki/The_Hymns_of_the_Rigveda/Book_7/Hymn_103) and the preserved Sanskrit. Recheck the comparative na in 2–3, identify the frogs as the hymn’s focus, and reconcile the first-pass prose and conflicting ahariti counts with the draft status and one occurrence in verse 7. The source queue remains the default.

## 2026-12-27 · What the archive can teach us

GitHub main and the local checkout still point to `11863c2`. No subsequent agent submission is visible in the attempt log or open pull requests. All 17 tests, knowledge validation including the wrong-edition check, source evaluation, research cases and source-plan checks passed. Work in another active session may be unpublished.

[Sleep and self-inquiry](sleep-and-self-inquiry.md) compares the captured Māṇḍūkya 5 and Kāṇva Bṛhadāraṇyaka 4.3.19. The selected Sanskrit spans match after two instances of the same spelling and spacing adjustment. The surrounding passages and Indra’s objection in Chāndogya 8.11 raise separate questions about objectless knowing and self-recognition. This exploratory note leaves interpretation and historical dependence open. No change to reading credit, the knowledge graph or the sourcing queue.

## 2026-12-27 · Study begins alongside collection

[Study 1](../notes/research/001-after-stillness.md) explores what changes after meditation, with particular attention to the Bhṛguvallī’s return to food and hospitality. The selected Upaniṣadic passages, Gītā verse references, public excerpts of Yogananda’s commentary and his chapter 14 memoir account have distinct roles. No external work was ingested. The comparison and seven-day private reflection have no recorded participant results or independent review.

The knowledge map adds two entities, five claims, 22 exact spans and four relations. The shared sleep description and the return to food are now inspectable in the local reader. The proposed ethical reading remains provisional. Promises of prosperity and the language about rivals deserve further study. The next supervisor question concerns giving and recognition. Pi continues the existing source queue. There is no change to Rigveda reading credit or acquisition counts.

The standalone build and full validator including HTTP checks passed. All 501 vendor files verified. The 17 unit tests, knowledge checks with the wrong-edition regression, research cases, source evaluation, source plan, reading summary and local document links passed. The installed Pi loader recognized the updated instructions and both project prompts. No agent was started or interrupted.

## 2026-12-27 · Scope of inquiry

Updated the [research programme](research-programme.md#scope-of-inquiry), study template and Pi instructions to invite competing interpretations, distinguish forms of evidence and identify missing perspectives. The next study on giving now begins with Ṛgveda 10.117 and asks about the recipient, friendship and reciprocity alongside the giver’s motives. Confirmed the nine verse locators and the published translation reference. The source queue, study counts and claims are unchanged. The plan check and all 17 tests passed.

## 2026-12-27 · Hunger, friendship and review of the latest draft

[Study 2](../notes/research/002-hunger-and-friendship.md) reads Ṛgveda 10.117 alongside Taittirīya 1.11, 2.2 and 3.6–10. The two English versions of 10.117.4 recommend seeking another giver. They leave the social relationship in dispute. The proposed interpretation of the seeker’s choice depends on the implicit subject. The repeated reward in 3.6–9 occurs four times in the captured Sanskrit. This reduces its value as evidence that recognizing bliss leads to generosity. [The research cases](research-cases.md) and knowledge records add one entity, four claims, sixteen spans and four relations since Study 1. We have no reader results or independent reviews.

Reviewed the last visible Pi work at `11863c2`. The draft status was appropriate. Corrected [the frog hymn’s](../data/readings/rv-07-103.json) title, unsupported review and count claims, and ten repetitive question fields. See [Griffith 7.103.1–3, 7–8 and 10](../corpus/translations/rigveda-griffith-wikisource.jsonl#L618). The draft still needs full translation and grammatical review, particularly the comparisons with *na*. The 167 word records, translation fragments and witnesses remain unchanged. Only the question lists changed in the generated checkpoint. The corresponding hash changed in the coverage report. The next reading remains RV 1.2.4, with 12 credited first passes, 5,937 drafts and zero independent human reviews.

The audit, standalone build, full validation with reader checks, 11,898 witness comparisons, 17 tests, wrong-edition regression, source evaluation, research cases, reading summary and local link checks passed. All 501 vendor files verified. The [plan](source-plan.md) still lists 308 ready tasks, with six Sanskrit gaps and 76 English gaps. Pi’s next assignment is `find/sa/kapisthala-katha-samhita`. The [next supervisor study](TODO.md#active-study-in-parallel-with-sourcing) asks what one can claim to know in Ṛgveda 10.129 and Kena 2.

## 2026-12-28 · What can we honestly say we know?

[Study 3](../notes/research/003-what-can-we-know.md) distinguishes the bond found by the poets in Ṛgveda 10.129.4 from the question of origins in 6–7. Kena 2.5 makes a sweeping celebration of ignorance difficult to sustain. The interpretation survives removing the disputed final clause of the hymn and the disputed wording at Kena 2.1 and 2.3. The suggestion about how to let experience correct a claim is the supervisor’s own proposal.

Compared Kena 2 with the embedded text in `jub.sl.source0040`, the raw Sanskrit Library tokens at `/lines/2919` and `/lines/2923`, Hume’s 1921 OCR pp. 335–340 including p. 336 note 3, and Oertel’s 1896 scan pp. 216–217. Speaker assignment and the difference between *viditam* and *aviditam* are distinct issues. The embedded digital text lacks a positive *vijñātam* at one position where Oertel and the standalone text have it. The cause remains unknown. No vendor correction, complete alignment or source credit. The [next question](TODO.md#active-study-in-parallel-with-sourcing) concerns *sat* and *asat*.

The map now has eight entities, 22 claims, 77 evidence spans and 17 relations, up from seven, 18, 54 and 14. The research cases, source evaluation, local link checks, knowledge validation including wrong-edition rejection, standalone build, full validation and all 17 tests passed. All 501 source files verified. The sourcing plan still has 308 ready tasks beginning with `find/sa/kapisthala-katha-samhita`. RV 1.2.4 remains next for reading, with 12 credited first passes and zero independent reviews.

## 2026-12-28 · Can something come from nothing?

[Study 4](../notes/research/004-being-and-nonbeing.md) compares the position reported and challenged by Śvetaketu’s father in Chāndogya 6.2 with the verse introduced in Taittirīya 2.6 and quoted in 2.7. Chāndogya 3.19 supplies a second account within the same work. Hume’s notes on pp. 241 and 287 support the disagreement reading. The commentary attributed to Śaṅkara distinguishes absence of differentiated names and forms from absolute absence. The narrower contextual reading is provisional. A separate origin for the quoted verse remains possible.

The shared wish to become many occurs twice in Chāndogya 6.2.3 and once in Taittirīya 2.6.1 in the exact-string check. Ṛgveda 10.72.2–3 repeats a birth construction where 10.129.4 describes a bond. Added the comparison to the [evidence records](research-cases.md#does-asat-here-mean-that-absolutely-nothing-existed). No inferred borrowing or advance to the reading checkpoint. The next study asks what the seed and salt examples in Chāndogya 6.12–13 establish.

The map grew from eight entities, 22 claims, 77 cited spans and 17 relations to nine, 28, 101 and 23. Both the standalone build and full validator passed, including verification of 501 vendor files. All 17 tests, the wrong-edition regression, source plan and evaluation, research cases and local link checks passed. The queue still starts with `find/sa/kapisthala-katha-samhita`. RV 1.2.4 remains next for reading, with 12 credited first passes and zero independent reviews.

## 2026-12-28 · The seed and salt

[Study 5](../notes/research/005-seed-and-salt.md) follows Śvetaketu’s answers in Chāndogya 6.12–13 and compares Hume’s identity rendering of *tat tvam asi* with Olivelle’s reading of *tat* as “thus.” The father has already proposed a common root in 6.8.4. The salt demonstrates how changing the method of inquiry can reveal a presence. A shared self requires further argument.

An exact search of 628 records found nine addresses using *tat tvam asi śvetaketo iti*. The first eight are followed by requests for more instruction. The ninth closes with the narrator’s report of understanding. The anomalous spelling at 6.13.2 occurs in the GRETIL XML at line 10818. Published comparisons support a provisional reading with *aṅga*. No source bytes or normalized text were changed.

The archive now has 10 entities, 32 claims, 123 evidence spans and 27 relations. The standalone build, full validation including 501 vendor files, wrong-edition regression, 17 tests, source plan and evaluation, research cases and local link checks passed. Reading credit and independent review remain unchanged. The [next study](TODO.md#active-study-in-parallel-with-sourcing) asks how a learner can check a teacher’s claims in 6.14–16.

## 2026-12-28 · Trust in a teacher

[Study 6](../notes/research/006-trusting-a-teacher.md) reads Chāndogya 6.14–16 with Hume’s pp. 249–250, selected English renderings by Lokeswarananda and the separate GRETIL commentary. The traveller continues asking his way. The bedside question also appears at 8.6.4 in a different account of departure. The ordeal assigns guilt or innocence before its outcome. Its role as a comparison about release gives no warrant for using it to decide guilt.

The same doubled closing expression occurs at 6.7.6 and 6.16.3. The narrator reports understanding without identifying which part persuaded Śvetaketu. The [next inquiry](TODO.md#active-study-in-parallel-with-sourcing) compares Nārada’s own account of knowledge and grief.

Added five claims, 24 evidence spans and five relations, bringing the totals to 37, 147 and 32. The standalone build, full validation including 501 vendor files, wrong-edition check, 17 tests, source plan and evaluation, research cases and local references passed. No acquisition, reading or independent review credit changed.

## 2026-12-29 · What Nārada knew

[Study 7](../notes/research/007-what-narada-knew.md) compares the opening request of Chāndogya 7 with the closing words of the narrator. Nārada reports his grief and attributes the promise of crossing sorrow to what he has heard. The narrator describes Sanatkumāra showing the far shore of darkness. The two occurrences of *pāraṃ* frame the chapter. The closing return to names, mantras and actions complicates a dismissal of learning. At 7.4.1 the archive’s anomalous spelling also occurs at 7.5.1. A published alternative is documented in the note.

The study distinguishes one documented revision in our reading of hospitality from a possible change in how we treat people. No personal responses or measured changes are recorded. The [next question](TODO.md#active-study-in-parallel-with-sourcing) returns to the relation between fullness and dreamless sleep.

The map now has 12 entities, 42 claims, 172 cited spans and 37 relations. The standalone build, full validator including 501 vendor files, wrong-edition regression, 17 tests, research cases, local links, source plan and source evaluation passed. No acquisition, reading checkpoint or independent review credit changed.
## 2026-12-27 · Kapiṣṭhala-Kaṭha Saṃhitā source check (blocked)

Ran the next ready assignment, `find/sa/kapisthala-katha-samhita`. The
[evidence report](source-checks/2026-12-27-kapisthala-katha.md)
verifies the 1932 Lahore first edition (160 copies) via the IGNCA
item `in.gov.ignca.27174` and shows both archive.org reprint scans
(JcAB, rauf) are the Delhi Meharchand Lachhmandas reprint (1968,
xxx + 364 p.), terminating at chapter 42 of a fragmentary
manuscript tradition. All three DJVU text layers matched their
metadata MD5s. The CC0 claims are digitizer stamps (Arya Samaj
Foundation, Madhuban Trust), not publisher rights evidence; the 1932
item has no licence field and the HathiTrust record is search-only.
No reuse basis was established for the edition, scan or OCR, so no
bytes were imported and no source credit was created. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (308 → 307); next assignment is
`find/sa/samaveda-samhita-jaiminiya`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Sāmaveda Saṃhitā, Jaiminīya source check (blocked)

Ran the next ready assignment, `find/sa/samaveda-samhita-jaiminiya`.
The [evidence report](source-checks/2026-12-27-samaveda-jaiminiya.md)
shows the Ravindran NMM Prakashika edition (2013, both volumes in one
scan) prints consecutive mantras in full — Arcika, Sāma and
Candrasāma pāṭhas in the Kerala tradition — but its imprint reserves
all rights and no reuse basis was established. The DLI Raghu Vira
scan is a concordance of Jaiminīya ārcikas to Kauthuma parallels,
not a saṃhitā text. Both DJVU text layers matched their metadata
MD5s. No bytes were imported; Caland (1907, abbreviated) remains the
only registered partial witness. Outcome: **blocked** (one attempt
appended to `data/source-attempts.jsonl`). The task left the ready
list (307 → 306); next assignment is
`find/sa/devatadhyaya-brahmana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Devatādhyāya Brāhmaṇa source check (blocked)

Ran the next ready assignment, `find/sa/devatadhyaya-brahmana`. The
[evidence report](source-checks/2026-12-27-devatadhyaya-brahmana.md)
resolves the identity: Daivata and Devatādhyāya are one Kauthuma
work. Pandey/TITUS and Sharma (1965; reprint 1983) open with the
same first verse and close at the third khaṇḍā; the Archive item
`india.history.resource.16585` is only a five-leaf handwriting
fragment (Burnell, I.O. No. 147) with garbled OCR. Sharma's edition
reserves all rights (digitizer CC0 stamps contradict it), the TITUS
frame bars republication without permission, and the manuscript
has no stated reuse terms. The "four sections" claim in the
manuscript metadata remains unverified. No bytes were imported.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(306 → 305); next assignment is
`find/sa/samhitopanishad-brahmana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Saṃhitopaniṣad Brāhmaṇa source check (blocked)

Ran the next ready assignment, `find/sa/samhitopanishad-brahmana`.
The [evidence report](source-checks/2026-12-27-samhitopanishad-brahmana.md)
maps the registered Burnell 1877 commentary (objects 20–68,
printed pp. 1–49) to five khaṇḍas, confirms primary wording
appears only quoted inside commentary, and fixes the front gap at
printed pages i–iv (object 2 begins mid-sentence at page v).
Sharma's complete printed edition reserves all rights. No bytes
were imported and no source credit was created. Outcome:
**blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(305 → 304); next assignment is
`find/sa/kathaka-aranyaka`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Kāṭhaka Āraṇyaka source check (blocked)

Ran the next ready assignment, `find/sa/kathaka-aranyaka`. The
[evidence report](source-checks/2026-12-27-kathaka-aranyaka.md)
shows both catalogue pointers are stubs: the GRETIL `KathAr` entry
has no file ("Restricted download / proprietary format from TITUS",
"Converted file(s) not available at present") and the TITUS
`KATHARBR` entry is preliminary, under preparation and
members-only. Witzel's 2004 critical edition is print-only. No
accessible text, extent, recension or reuse basis was found, and
no other Kāṭhaka work was substituted. No bytes were imported.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(304 → 303); next assignment is
`find/sa/ashvalayana-brahmana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Ṛgveda Saṃhitā, Āśvalāyana source check (blocked)

Ran the next ready assignment,
`find/sa/rigveda-samhita-asvalayana`. The
[evidence report](source-checks/2026-12-27-rigveda-asvalayana.md)
verifies the Chaubey (ed.), IGNCA 2009 two-volume critical edition
(Mandalas I–V / VI–X, saṃhitā with padapāṭha and translations of
additional mantras) from both archive.org scans (851 and 1,162
leaves; both DJVU text layers matched their metadata MD5s). The
imprint reserves all rights; the Vol. II CC0 mark is uploader-set
only. No reuse basis was established, no bytes were imported and
no shared/additional verse counts were taken from secondary
listings. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(303 → 302). Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Keith Part II, TS vii.4.19 defect resolved (submitted)

Ran the next ready assignment, `defect/keith-ii-tsvii419`. The
[evidence report](source-checks/2026-12-27-keith-ii-tsvii419.md)
inspects the actual scan images: OBJECT 333 (printed p. 615)
ends vii.4.19 at subpart c and OBJECT 334 (printed p. 616)
resumes at subpart l, with footnotes discussing the missing
d–k verses. The objects are consecutive, so subparts d–k are a
confirmed print omission in Keith (1914), not OCR loss. The
register flag was corrected from `unresolved_translation_or_ocr_omission`
to `confirmed_print_omission` and the coverage note regenerated.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`) for supervisor review. The task
left the ready list (302 → 301); next assignment is
`defect/samaveda-page-order`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Sāmaveda page-order defect resolved (submitted)

Ran the next ready assignment, `defect/samaveda-page-order`. The
[evidence report](source-checks/2026-12-27-samaveda-page-order.md)
resolves the anomaly by scan images: OBJECT 220 is printed 209,
OBJECT 221 is the unnumbered Book V chapter opener (null label
retained), OBJECT 222 is a blank verso, and OBJECT 223 is printed
212. The upstream page_numbers inference of 210/211 is not a
printed label. The register note was corrected and the coverage
doc regenerated. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`) for supervisor review. The task left
the ready list (301 → 300); next assignment is
`defect/atharvaveda-i-pagination`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Atharvaveda I pagination defect (submitted)

Ran the next ready assignment, `defect/atharvaveda-i-pagination`.
The [evidence report](source-checks/2026-12-27-atharvaveda-i-pagination.md)
verifies from the local DJVU XML that all seven Latin-only
passages (I.11.3–6, IV.4, VI.72, VI.101, VI.138.4–5, VII.35,
VII.90) have both body referrals (objects 33, 154, 302, 318, 340,
360, 391) and complete Latin renderings (appendix objects
489–491). The register was annotated with the scan-linked
correspondence; Latin remains Latin, not English coverage.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`) for supervisor review. The task
left the ready list (300 → 299); next assignment is
`defect/rigveda-i-scans`. Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first passes)
and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Rigveda I scans defect (submitted)

Ran the next ready assignment, `defect/rigveda-i-scans`. The
[evidence report](source-checks/2026-12-27-rigveda-i-scans.md)
re-verifies the defective Griffith Vol. I scan from the local
DJVU XML: all five gaps (printed pp. 4–5, 32–33, 124–125,
430–431, 614–615) and both duplicates are confirmed by printed
folios, with the pp. 6 and 126 boundaries confirmed by scan
images. The appendix (objects 659–660) and the Wilson V2
supplement for 1.126.6–7 and 1.179 were reaffirmed. No source
bytes were altered and the defective scan stays unpromoted.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`) for supervisor review. The task
left the ready list (299 → 298); next assignment is
`defect/griffith-yajurvi-omission`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Griffith White Yajurveda omission (submitted)

Ran the next ready assignment, `defect/griffith-yajurvi-omission`.
The [evidence report](source-checks/2026-12-27-griffith-yajurvi-omission.md)
confirms from the local DJVU XML that OBJECT 239 (printed p. 213)
jumps from VS 23.19 to 23.32, and verifies that the registered
Wikisource Mādhyaṃdina witness contains verses 23.20–31 in
sequence before the 23.32 at which Griffith resumes. The register
was annotated with the Sanskrit wording as the alternative source
(not an English translation). Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`) for supervisor review.
The task left the ready list (298 → 297); next assignment is
`defect/taittiriya-glyphs`. Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first passes)
and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Taittirīya font-specific glyphs (blocked)

Ran the next ready assignment, `defect/taittiriya-glyphs`. The
[evidence report](source-checks/2026-12-27-taittiriya-glyphs.md)
inventories the eight private-use codepoints in the accented
Wikisource witness (U+F176 ×4,149 and U+E001 ×3,382 dominant),
with context patterns suggesting accent/ṛ functions but no
verified mapping. The glyphs are baked into the wikitext with
no font declaration, GRETIL hosts no Taittirīya Saṃhitā file,
and no independent accented witness exists in the repository,
so no mapping was asserted. Outcome: **blocked** (one attempt
appended to `data/source-attempts.jsonl`). The task left the
ready list (297 → 296); next assignment is
`defect/gretil-rvpp-verse-9-97-mislabel`. Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · GRETIL Padapāṭha RV 9.97 mislabel (submitted)

Ran the last ready defect, `defect/gretil-rvpp-verse-9-97-mislabel`.
The [evidence report](source-checks/2026-12-27-gretil-rvpp-verse-9-97-mislabel.md)
establishes the mechanism from the preserved vendor files: the
padapāṭha omits the introductory Saṃhitā verse 97.1, shifting
every subsequent label by one, and duplicates the 97.36 marker
(Saṃhitā 36 and 37), so label 35 never appears. The Saṃhitā
witness has all 58 verses. No vendor bytes were altered.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`) for supervisor review. All seven
priority-10 defects are now submitted or blocked. The task left
the ready list (296 → 295); next assignment is
`gap/en/shatapatha-brahmana-madhyandina`. Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Śatapatha Brāhmaṇa, Mādhyandina English gap (blocked)

Ran the next ready assignment,
`gap/en/shatapatha-brahmana-madhyandina`. The
[evidence report](source-checks/2026-12-27-shatapatha-madhyandina-gap.md)
matches the candidate to the Sanskrit incipit: the registered
Mādhyaṃdina witness opens 14.4.1.1 with the deva–asura narrative
(`dvayā ha prājāpatyāḥ …`), while Hume's Bṛhadāraṇyaka (objects
94–197) opens with the Kāṇva-style "dawn is the head" verse. No
Mādhyaṃdina-based English rendering of XIV.4–9 was located.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(295 → 294); next assignment is
`gap/en/brhajjabala-upanishad`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Bṛhajjābāla Upaniṣad English gap (blocked)

Ran the next ready assignment, `gap/en/brhajjabala-upanishad`.
The [evidence report](source-checks/2026-12-27-brhajjabala-upanishad.md)
verifies the lead candidate: the downloaded DJVU text matches
the pinned SHA-256, and span 2157–2427 is the full
Ramachander/celextel translation (all eight Brāhmaṇas, correct
incipit and close), textually covering the missing pp. 520–521.
The modern translation has no licence evidence (item creator
Unknown), so no import was made. Outcome: **blocked** (one
attempt appended to `data/source-attempts.jsonl`). The task left
the ready list (294 → 293); next assignment is
`gap/en/mantrika-upanishad`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Mantrikā Upaniṣad English gap (blocked)

Ran the next ready assignment, `gap/en/mantrika-upanishad`. The
[evidence report](source-checks/2026-12-27-mantrika-upanishad.md)
verifies the lead candidate: the downloaded DJVU text matches the
pinned SHA-256, and span 4093–4196 is Warrier's full translation
(verses 1–20, correct incipit and close) from The Theosophical
Publishing House. The modern translation has no licence evidence,
so no import was made. Outcome: **blocked** (one attempt appended
to `data/source-attempts.jsonl`). The task left the ready list
(293 → 292); next assignment is
`gap/en/daksinamurti-upanishad`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Dakṣiṇāmūrti Upaniṣad English gap (blocked)

Ran the next ready assignment, `gap/en/daksinamurti-upanishad`.
The [evidence report](source-checks/2026-12-27-daksinamurti-upanishad.md)
verifies the lead candidate: the downloaded DJVU text matches the
pinned SHA-256, and span 1099–1196 is the full
Ramachander/celextel translation (all 11 verses, including the
five withheld by Mahadeva, with correct incipit and close). The
modern translation has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(292 → 291); next assignment is
`gap/en/gopalatapani-upanishad`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Gopālatāpanī Upaniṣad English gap (blocked)

Ran the next ready assignment, `gap/en/gopalatapani-upanishad`.
The [evidence report](source-checks/2026-12-27-gopalatapani-upanishad.md)
verifies the lead candidate: the downloaded DJVU text matches the
pinned SHA-256, and span 3106–3768 is a complete Gopālatāpanī
translation (verses 1–118, correct incipit and close), textually
covering the Uttara missing from Sāstrī. The modern celextel
compilation has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(291 → 290); next assignment is
`find/en/vajasaneyi-samhita-kanva`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Vājasaneyi Saṃhitā, Kāṇva — English search (blocked)

Ran the next ready assignment, `find/en/vajasaneyi-samhita-kanva`.
The [evidence report](source-checks/2026-12-27-vajasaneyi-kanva-en.md)
shows the only full-English candidate (`yajurvedacomplete`) is
Griffith's Mādhyaṃdina-based translation re-keyed and mislabeled
"Kanva Shakha" — its own footnote distinguishes the Mādhyaṃdina
text. No Kāṇva-specific English edition was located. Outcome:
**blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(290 → 289); next assignment is `find/en/maitrayani-samhita`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maitrāyaṇī Saṃhitā — English edition search (blocked)

Ran the next ready assignment, `find/en/maitrayani-samhita`. The
[evidence report](source-checks/2026-12-27-maitrayani-samhita-en.md)
records that no English translation of the Maitrāyaṇī Saṃhitā was
located: the Archive.org title search returns only Sanskrit
(Schroeder, Satvalekar), German (Schroeder 1879) and Hindi
(Vidyalankar 1986) editions, and the web search providers were
unavailable. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(289 → 288); next assignment is `find/en/kathaka-samhita`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kāṭhaka Saṃhitā — English edition search (blocked)

Ran the next ready assignment, `find/en/kathaka-samhita`. The
[evidence report](source-checks/2026-12-27-kathaka-samhita-en.md)
records that no English Kāṭhaka Saṃhitā translation was located:
the Archive.org title search returns only Hindi (Śrīpāda Śarmā
1943) and Sanskrit editions, and the web search providers were
unavailable. The medical Caraka Saṃhitā and the Kaṭha Upaniṣad
were excluded as instructed. Outcome: **blocked** (one attempt
appended to `data/source-attempts.jsonl`). The task left the
ready list (288 → 287); next assignment is
`find/en/kapisthala-katha-samhita`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Kapiṣṭhala-Kaṭha Saṃhitā — English search (blocked)

Ran the next ready assignment, `find/en/kapisthala-katha-samhita`.
The [evidence report](source-checks/2026-12-27-kapisthala-katha-en.md)
records that the only English candidate, the 1930 SOAS thesis
(output 383107), is inaccessible (HTTP 403 on two attempts), and
the Archive.org title search returns only Sanskrit editions.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(287 → 286); next assignment is
`find/en/samaveda-samhita-kauthuma`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Sāmaveda Saṃhitā, Kauthuma — English search (blocked)

Ran the next ready assignment, `find/en/samaveda-samhita-kauthuma`.
The [evidence report](source-checks/2026-12-27-samaveda-kauthuma-en.md)
records that no English edition explicitly translating the
Kauthuma recension was verified: Stevenson's 1906 preface names
no recension, and the Tulsi Ram Sharma 2013 record contains no
content files. Griffith remains registered under Rāṇāyanīya
only. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(286 → 285); next assignment is
`find/en/samaveda-samhita-jaiminiya`. Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Sāmaveda Saṃhitā, Jaiminīya — English search (blocked)

Ran the next ready assignment, `find/en/samaveda-samhita-jaiminiya`.
The [evidence report](source-checks/2026-12-27-samaveda-jaiminiya-en.md)
records that no English verse translation of the
Jaiminīya/Talavakāra Saṃhitā was located: the Archive.org title
searches return only Mīmāṃsā, Brāhmaṇa, Upaniṣad, and Sanskrit
material, and the web search providers were unavailable.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(285 → 284); next assignment is
`find/en/atharvaveda-samhita-paippalada`. Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Atharvaveda Saṃhitā, Paippalāda — English search (blocked)

Ran the next ready assignment,
`find/en/atharvaveda-samhita-paippalada`. The
[evidence report](source-checks/2026-12-27-atharvaveda-paippalada-en.md)
verifies book-by-book English Paippalāda translations (Griffiths
6–7, Lelli 15, Lubotsky 5, Selva 17, López 13–14) with GRETIL-
consistent numbering, but all are copyrighted scholarly
publications and the archive item carries no licence. Coverage
is partial (no kandas 1, 3, 10–12, 18, 19, 20.31+ in the item).
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(284 → 283); next assignment is
`find/en/shatapatha-brahmana-kanva`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Śatapatha Brāhmaṇa, Kāṇva — English edition search (blocked)

Ran the next ready assignment, `find/en/shatapatha-brahmana-kanva`.
The [evidence report](source-checks/2026-12-27-shatapatha-brahmana-kanva-en.md)
verifies a genuine Kāṇva-specific English edition (C. R.
Swaminathan, 7 volumes, Sanskrit and English; Volume 1 inspected
through book 6), but no reuse basis was established — the archive
item has no licence and the Vol. 2 CC0 mark is uploader-set.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(283 → 282); next assignment is `find/en/taittiriya-brahmana`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Brāhmaṇa — English sections (blocked)

Ran the next ready assignment, `find/en/taittiriya-brahmana`. The
[evidence report](source-checks/2026-12-27-taittiriya-brahmana-en.md)
traces P.-É. Dumont's English sections exactly: PAPS articles
1948–1969 covering kāṇḍa 2 prapāṭhakas 1, 6, 8 and the whole of
kāṇḍa 3 (item title 3.1–12, file name 3.1–13). The French
1.4.3–4 excerpt and Keith's Saṃhitā were distinguished. The
articles are copyrighted journal content with no reuse basis, so
no import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(282 → 281); next assignment is `find/en/tandya-brahmana`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Tāṇḍya Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/tandya-brahmana`. The
[evidence report](source-checks/2026-12-27-tandya-brahmana-en.md)
verifies Caland's Pañcaviṃśa Brāhmaṇa (Bibliotheca Indica No. 255,
Calcutta 1931) as complete: all 25 chapters, indexes intact. Its
rights basis is unresolved as of December 2026 (1931 publication
is not yet US public domain; the duplicate item's PD Mark is
uploader-set). Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(281 → 280); next assignment is `find/en/chandogya-brahmana`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Chāndogya (Mantra) Brāhmaṇa — English search (blocked)

Ran the next ready assignment, `find/en/chandogya-brahmana`. The
[evidence report](source-checks/2026-12-27-chandogya-brahmana-en.md)
records that no English Mantra (Chāndogya) Brāhmaṇa translation
was located: the Archive.org title search returns only Oertel's
extracts, a Sanskrit edition and manuscripts, and the web search
providers were unavailable. Outcome: **blocked** (one attempt
appended to `data/source-attempts.jsonl`). The task left the
ready list (280 → 279); next assignment is
`find/en/jaiminiya-brahmana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Jaiminīya Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/jaiminiya-brahmana`. The
[evidence report](source-checks/2026-12-27-jaiminiya-brahmana-en.md)
traces the English coverage as partial only: Dumont's PAPS
articles (1948–1969) cover kāṇḍā 2.1, 2.6, 2.8 and the whole of
kāṇḍā 3, plus Bodewitz's I.1–65; the Raghu Vira/Lokesh Chandra
1986 edition is a Sanskrit critical edition. All are copyrighted.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(279 → 278); next assignment is `find/en/gopatha-brahmana`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Gopatha Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/gopatha-brahmana`. The
[evidence report](source-checks/2026-12-27-gopatha-brahmana-en.md)
verifies a complete English translation candidate: Hukam Chand
Patyal's PhD thesis (University of Poona, March 1969), with both
halves discussed. The item metadata has no licence evidence, so
no import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(278 → 277); next assignment is `find/en/taittiriya-aranyaka`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Āraṇyaka — English edition search (blocked)

Ran the next ready assignment, `find/en/taittiriya-aranyaka`. The
[evidence report](source-checks/2026-12-27-taittiriya-aranyaka-en.md)
records that no English Taittirīya Āraṇyaka translation was
located: the Archive.org title searches return only Sanskrit
editions (Mahadeva Śāstrī, Mitra 1872), and the web search
providers were unavailable. The embedded Taittirīya and
Mahānārāyaṇa Upaniṣads were not counted as Āraṇyaka coverage.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(277 → 276); next assignment is `find/en/rigveda-khilani`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Ṛgveda Khilāni — English edition search (blocked)

Ran the next ready assignment, `find/en/rigveda-khilani`. The
[evidence report](source-checks/2026-12-27-rigveda-khilani-en.md)
records that no English Khilāni translation was located: the
Archive.org searches return only Mahābhārata/Harivaṃśa Khila
material, and the only Khilāni editions found are Scheftelowitz
(1906, German) and Pāṇḍeya (1979, Hindi/Sanskrit). Outcome:
**blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(276 → 275); next assignment is
`find/en/rigveda-samhita-asvalayana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Ṛgveda Saṃhitā, Āśvalāyana — English search (blocked)

Ran the next ready assignment, `find/en/rigveda-samhita-asvalayana`.
The [evidence report](source-checks/2026-12-27-rigveda-asvalayana-en.md)
verifies English only for Chaubey's additional-mantras translation
(Sūktā I.19 onward); no English translation of the shared text was
located, and Śākala mappings were not used as substitutes. The
translation is copyrighted (IGNCA 2009) with no licence evidence.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(275 → 274); next assignment is `find/en/sadvimsa-brahmana`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Ṣaḍviṃśa Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/sadvimsa-brahmana`. The
[evidence report](source-checks/2026-12-27-sadvimsa-brahmana-en.md)
verifies a complete English translation candidate: W. B. Bollee's
Utrecht proefschrift (1956), covering the whole Ṣaḍviṃśa including
the Adbhuta portion. The dissertation is copyrighted with no
licence evidence, so no import was made. Outcome: **blocked** (one
attempt appended to `data/source-attempts.jsonl`). The task left
the ready list (274 → 273); next assignment is
`find/en/samavidhana-brahmana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Sāmavidhāna Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/samavidhana-brahmana`.
The [evidence report](source-checks/2026-12-27-samavidhana-brahmana-en.md)
records that no English Sāmavidhāna translation was located:
the Archive.org searches return only Sanskrit editions and one
Sanskrit–Bengali edition (1895), and Burnell's Vol. I is Sanskrit
text with commentary. Outcome: **blocked** (one attempt appended
to `data/source-attempts.jsonl`). The task left the ready list
(273 → 272); next assignment is
`find/en/arseya-brahmana-kauthuma`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Ārṣeya Brāhmaṇa, Kauthuma — English search (blocked)

Ran the next ready assignment, `find/en/arseya-brahmana-kauthuma`.
The [evidence report](source-checks/2026-12-27-arseya-brahmana-kauthuma-en.md)
records that no English Kauthuma Ārṣeya translation was located:
the Archive.org searches return only Sanskrit editions (Sharma
1967/1984) and the Jaiminīya Ārṣeya, which was excluded as a
different recension. Outcome: **blocked** (one attempt appended
to `data/source-attempts.jsonl`). The task left the ready list
(272 → 271); next assignment is `find/en/devatadhyaya-brahmana`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Devatādhyāya Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/devatadhyaya-brahmana`.
The [evidence report](source-checks/2026-12-27-devatadhyaya-brahmana-en.md)
records that no English Devatādhyāya/Daivata translation was
located: the Archive.org search returns only Sanskrit/Hindi
editions, and Sharma's "with English commentaries" title is
Sanskrit commentary with English introductory material only.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(271 → 270); next assignment is
`find/en/samhitopanishad-brahmana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Saṃhitopaniṣad Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/samhitopanishad-brahmana`.
The [evidence report](source-checks/2026-12-27-samhitopanishad-brahmana-en.md)
records that no English wording of the five sections was located:
the Archive.org search returns only the Sanskrit Sharma edition,
and the web search providers were unavailable. Outcome:
**blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(270 → 269); next assignment is `find/en/vamsa-brahmana`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vaṃśa Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/vamsa-brahmana`. The
[evidence report](source-checks/2026-12-27-vamsa-brahmana-en.md)
records that no English Vaṃśa Brāhmaṇa translation was located:
the Archive.org searches return only Sanskrit (Burnell 1873)
and Tamil editions. Outcome: **blocked** (one attempt appended
to `data/source-attempts.jsonl`). The task left the ready list
(269 → 268); next assignment is
`find/en/jaiminiya-arseya-brahmana`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Jaiminīya Ārṣeya Brāhmaṇa — English edition search (blocked)

Ran the next ready assignment, `find/en/jaiminiya-arseya-brahmana`.
The [evidence report](source-checks/2026-12-27-jaiminiya-arseya-brahmana-en.md)
records that no English Jaiminīya Ārṣeya translation was located:
the only combined edition found is Sharma's 1967 Sanskrit
critical edition (English introduction only; "Sanskrit and
English Veda" is a series name). Outcome: **blocked** (one
attempt appended to `data/source-attempts.jsonl`). The task left
the ready list (268 → 267); next assignment is
`find/en/kathaka-brahmana-remnants`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Kāṭhaka Brāhmaṇa, remnants — English search (blocked)

Ran the next ready assignment, `find/en/kathaka-brahmana-remnants`.
The [evidence report](source-checks/2026-12-27-kathaka-brahmana-remnants-en.md)
records that no attributed English translation of the remnants was
located: the Archive.org title search returns only a Sanskrit
compilation, and the web search providers were unavailable.
Transmitting-work quotations were not counted as Kāṭhaka
coverage. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(267 → 266); next assignment is `find/en/kathaka-aranyaka`.
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kaṭhaka Āraṇyaka — English fragment search (blocked)

Ran the next ready assignment, `find/en/kathaka-aranyaka`. The
[evidence report](source-checks/2026-12-27-kathaka-aranyaka-en.md)
records that no English translation or fragment rendering was
located: the Archive.org search returns only a Sanskrit
compilation, and Witzel's critical edition (Harvard Oriental
Series 65, 2004) translates into German. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (266 → 265); next assignment is
`find/en/brahmabindu-upanishad`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Brahmabindu Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/brahmabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-brahmabindu-upanishad-en.md)
records that no English Brahmabindu translation was located and
that Amṛtabindu is a distinct work (different opening and close),
not used as a substitute. Outcome: **blocked** (one attempt
appended to `data/source-attempts.jsonl`). The task left the
ready list (265 → 264); next assignment is
`find/en/sivasamkalpa-upanishad`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Śivasaṃkalpa Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/sivasamkalpa-upanishad`.
The [evidence report](source-checks/2026-12-27-sivasamkalpa-upanishad-en.md)
records that no English translation was located: the Archive.org
search returns only a psychology article, and the web search
providers were unavailable. Outcome: **blocked** (one attempt
appended to `data/source-attempts.jsonl`). The task left the
ready list (264 → 263); next assignment is
`find/en/mahanarayana-upanishad`. Reading checkpoint, packet
inventory (5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases, validator
and all 17 tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-27 · Mahānārāyaṇa Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/mahanarayana-upanishad`.
The [evidence report](source-checks/2026-12-27-mahanarayana-upanishad-en.md)
verifies the lead candidate: the downloaded DJVU text matches the
pinned SHA-256, and span 3045–4818 is Swami Vimalananda's full
translation (correct Vāyu incipit and close) from Sri Ramakrishna
Math, Chennai. The modern publication has no licence evidence, so
no import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(263 → 262); next assignment is `find/en/narayana-sukta`. Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nārāyaṇa Sūkta — English edition search (blocked)

Ran the next ready assignment, `find/en/narayana-sukta`. The
[evidence report](source-checks/2026-12-27-narayana-sukta-en.md)
records that no standalone English translation was located
(Archive.org returns only Sanskrit, Tamil and Kannada items) and
documents a numbering collision: GRETIL's RV 1.22 and Griffith's
Book 1/Hymn 22 (pageid 15416) are the Aśvin hymn, not the Sūkta
opening *sahasrasīrṣāṃ devaṃ*. No duplicate standalone row was
created. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(262 → 261); next assignment is `find/en/aruneya-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Āruṇeya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/aruneya-upanishad`.
The [evidence report](source-checks/2026-12-27-aruneya-upanishad-en.md)
verifies the lead candidate: the downloaded DJVU text matches the
pinned SHA-256, and span 53–161 is Swami Madhavananda's full
translation (correct Āruṇi–Brahmā incipit and close) from Advaita
Ashram, Kolkata. The modern publication has no licence evidence,
so no import was made. Outcome: **blocked** (one attempt appended
to `data/source-attempts.jsonl`). The task left the ready list
(261 → 260); next assignment is `find/en/nrsimhatapani-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Nṛsiṃhatāpanī Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/nrsimhatapani-upanishad`.
The [evidence report](source-checks/2026-12-27-nrsimhatapani-upanishad-en.md)
verifies both lead spans: the downloaded DJVU text matches the
pinned SHA-256, and spans 7280–7581 (Pūrva) and 7600–7941
(Uttara) are P. R. Ramachander's full translations (correct
incipits and closes) from celextel. The modern publication has
no licence evidence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (260 → 259); next assignment is
`find/en/ksurika-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Kṣurikā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/ksurika-upanishad`.
The [evidence report](source-checks/2026-12-27-ksurika-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 2943–3027 is P. R. Ramachander's
full translation (correct incipit and close) from celextel. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(259 → 258); next assignment is `find/en/sukarahasya-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Śukarahasya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/sukarahasya-upanishad`.
The [evidence report](source-checks/2026-12-27-sukarahasya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 6311–6487 is Dr. A. G. Krishna
Warner's full translation (correct Vyāsa–Śiva–Śuka incipit and
close) from The Theosophical Publishing House, Chennai. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(258 → 257); next assignment is `find/en/brahmavidya-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Brahmavidyā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/brahmavidya-upanishad`.
The [evidence report](source-checks/2026-12-27-brahmavidya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 988–1085 is a full translation
(correct "I proclaim the Brahman-lore" incipit and close) from the
celextel compilation. No translator credit is printed in the span
and the item metadata gives no licence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(257 → 256); next assignment is
`find/en/trisikhibrahmana-upanishad` (priority 30). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Triśikhi-brāhmaṇa Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/trisikhibrahmana-upanishad`.
The [evidence report](source-checks/2026-12-27-trisikhibrahmana-upanishad-en.md)
verifies the lead candidate: the downloaded DJVU text matches the
pinned SHA-256, and span 6525–6728 is P. R. Ramachander's full
translation (correct ananta incipit and close) from celextel. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(256 → 255); next assignment is `find/en/sita-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Sītā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/sita-upanishad`. The
[evidence report](source-checks/2026-12-27-sita-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 10880–11144 is Dr. A. G. Krishna
Warrier's full translation (correct incipit and close) from The
Theosophical Publishing House, Chennai. The modern publication has
no licence evidence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (255 → 254); next assignment is
`find/en/nirvana-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Nirvāṇa Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/nirvana-upanishad`. The
[evidence report](source-checks/2026-12-27-nirvana-upanishad-en.md)
verifies the lead candidate: the downloaded DJVU text matches the
pinned SHA-256, and span 2157–2402 is Prof. A. A. Ramanathan's
full translation (correct speech-and-mind incipit and close) from
The Theosophical Publishing House, Chennai. The modern publication
has no licence evidence, so no import was made. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (254 → 253); next assignment is
`find/en/tripadvibhuti-mahanarayana-upanishad` (priority 30).
Reading checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Tripādvibhūti-mahānārāyaṇa Upaniṣad — English edition search (blocked)

Ran the next ready assignment,
`find/en/tripadvibhuti-mahanarayana-upanishad`. The
[evidence report](source-checks/2026-12-27-tripadvibhuti-mahanarayana-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 11266–11383 is a full translation
(correct incipit and close) from the celextel compilation. No
translator credit is printed in the span and the item metadata
gives no licence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (253 → 252); next assignment is
`find/en/advayataraka-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Advayatāraka Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/advayataraka-upanishad`.
The [evidence report](source-checks/2026-12-27-advayataraka-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 4: the
SHA-256 matches the pin, and span 374–453 is P. R. Ramachander's
full translation (correct ananta incipit and close) from celextel.
The modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(252 → 251); next assignment is `find/en/ramarahasya-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Rāmarahasya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/ramarahasya-upanishad`.
The [evidence report](source-checks/2026-12-27-ramarahasya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 8909–9770 is Dr. Sunder
Hattangadi and P. R. Ramachander's full translation (correct
incipit and close) from celextel. The modern publication has no
licence evidence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (251 → 250); next assignment is
`find/en/ramatapani-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Rāmatāpanī Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/ramatapani-upanishad`.
The [evidence report](source-checks/2026-12-27-ramatapani-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 9788–10086 is P. R.
Ramachander's full translation (Pūrva and Uttara parts in one
span; correct incipit and close) from celextel. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(250 → 249); next assignment is `find/en/mudgala-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Mudgala Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/mudgala-upanishad`. The
[evidence report](source-checks/2026-12-27-mudgala-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 1: the
SHA-256 matches the pin, and span 1705–1858 is Dr. A. G. Krishna
Warner's full translation (correct incipit and close) from The
Theosophical Publishing House, Chennai. The modern publication
has no licence evidence, so no import was made. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (249 → 248); next assignment is
`find/en/mahat-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Mahat Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/mahat-upanishad`. The
[evidence report](source-checks/2026-12-27-mahat-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 2: the
SHA-256 matches the pin, and span 4090–5647 is Dr. A. G. Krishna
Warner's full translation (correct "Narayana was alone" incipit
and close) from The Theosophical Publishing House, Chennai. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(248 → 247); next assignment is `find/en/yogasikha-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Yogaśikhā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/yogasikha-upanishad`.
The [evidence report](source-checks/2026-12-27-yogasikha-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 10295–10496 is P. R.
Ramachander's full translation (correct Brahmā–Pārameśvara
incipit and close) from celextel. The modern publication has no
licence evidence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (247 → 246); next assignment is
`find/en/turiyatitavadhuta-upanishad` (priority 30). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Turīyātītāvadhūta Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/turiyatitavadhuta-upanishad`.
The [evidence report](source-checks/2026-12-27-turiyatitavadhuta-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 4: the
SHA-256 matches the pin, and span 6742–6821 is Prof. A. A.
Ramanathan's full translation (correct ananta and Brahmā–
Adinārāyaṇa incipit and close) from The Theosophical Publishing
House, Chennai. The modern publication has no licence evidence,
so no import was made. Outcome: **blocked** (one attempt appended
to `data/source-attempts.jsonl`). The task left the ready list
(246 → 245); next assignment is `find/en/sannyasa-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Saṃnyāsa Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/sannyasa-upanishad`. The
[evidence report](source-checks/2026-12-27-sannyasa-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 2: the
SHA-256 matches the pin, and span 6473–7053 is Prof. A. A.
Ramanathan's full translation (correct incipit and close) from
The Theosophical Publishing House, Chennai. The modern publication
has no licence evidence, so no import was made. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (245 → 244); next assignment is
`find/en/paramahamsaparivrajaka-upanishad` (priority 30). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Paramahaṃsaparivrājaka Upaniṣad — English edition search (blocked)

Ran the next ready assignment,
`find/en/paramahamsaparivrajaka-upanishad`. The
[evidence report](source-checks/2026-12-27-paramahamsaparivrajaka-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 8219–8449 is Prof. A. A.
Ramanathan's full translation (correct incipit and close) from
The Theosophical Publishing House, Chennai. The modern publication
has no licence evidence, so no import was made. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (244 → 243); next assignment is
`find/en/aksamalika-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Akṣamālikā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/aksamalika-upanishad`.
The [evidence report](source-checks/2026-12-27-aksamalika-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 1: the
SHA-256 matches the pin, and span 261–554 is K. Srinivasan's full
translation (correct incipit and close) from celextel. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(243 → 242); next assignment is `find/en/avyakta-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Avyakta Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/avyakta-upanishad`. The
[evidence report](source-checks/2026-12-27-avyakta-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 2: the
SHA-256 matches the pin, and span 173–303 is a full translation
(correct three-states incipit and close). No translator credit is
printed in the span and the item metadata gives no licence, so no
import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(242 → 241); next assignment is `find/en/ekaksara-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Ekākṣara Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/ekaksara-upanishad`. The
[evidence report](source-checks/2026-12-27-ekaksara-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 1630–1725 is Dr. A. G. Krishna
Warrier's full translation (correct "one Imperishable" incipit and
close) from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(241 → 240); next assignment is `find/en/annapurna-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Annapūrṇā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/annapurna-upanishad`.
The [evidence report](source-checks/2026-12-27-annapurna-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 85–1244 is Dr. A. G. Krishna
Warrier's full translation (correct incipit and close) from The
Theosophical Publishing House, Chennai. The modern publication
has no licence evidence, so no import was made. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (240 → 239); next assignment is
`find/en/surya-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Sūrya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/surya-upanishad`. The
[evidence report](source-checks/2026-12-27-surya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 11151–11254 is Dr. A. G. Krishna
Warrier's full translation (correct incipit and close) from The
Theosophical Publishing House, Chennai. The modern publication has
no licence evidence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (239 → 238); next assignment is
`find/en/aksi-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Akṣi Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/aksi-upanishad`. The
[evidence report](source-checks/2026-12-27-aksi-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 84–317 is Dr. A. G. Krishna
Warner's full translation (correct Śaṃkriti-to-the-Sun incipit and
close) from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(238 → 237); next assignment is `find/en/kundika-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Kuṇḍikā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/kundika-upanishad`. The
[evidence report](source-checks/2026-12-27-kundika-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 2: the
SHA-256 matches the pin, and span 3891–4076 is Prof. A. A.
Ramanathan's full translation (correct incipit and close) from
The Theosophical Publishing House, Chennai. The modern publication
has no licence evidence, so no import was made. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (237 → 236); next assignment is
`find/en/savitri-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Sāvitrī Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/savitri-upanishad`. The
[evidence report](source-checks/2026-12-27-savitri-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 2: the
SHA-256 matches the pin, and span 7067–7168 is Dr. A. G. Krishna
Warrier's full translation (correct incipit and close) from The
Theosophical Publishing House, Chennai. The modern publication has
no licence evidence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (236 → 235); next assignment is
`find/en/atma-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Ātmā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/atma-upanishad`. The
[evidence report](source-checks/2026-12-27-atma-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 1604–1783 is Dr. A. G. Krishna
Warrier's full translation (correct incipit and close) from The
Theosophical Publishing House, Chennai. The modern publication has
no licence evidence, so no import was made. Outcome: **blocked**
(one attempt appended to `data/source-attempts.jsonl`). The task
left the ready list (235 → 234); next assignment is
`find/en/pasupatabrahma-upanishad` (priority 30). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Pāśupatabrahma Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/pasupatabrahma-upanishad`.
The [evidence report](source-checks/2026-12-27-pasupatabrahma-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 8463–8529 is P. R.
Ramachander's full translation (correct incipit and close) from
celextel. The modern publication has no licence evidence, so no
import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(234 → 233); next assignment is `find/en/parabrahma-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Parabrahma Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/parabrahma-upanishad`.
The [evidence report](source-checks/2026-12-27-parabrahma-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 7960–8208 is Prof. A. A.
Ramanathan's full translation (correct incipit and close) from
The Theosophical Publishing House, Chennai. The modern publication
has no licence evidence, so no import was made. Outcome:
**blocked** (one attempt appended to `data/source-attempts.jsonl`).
The task left the ready list (233 → 232); next assignment is
`find/en/avadhuta-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Avadhūta Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/avadhuta-upanishad`. The
[evidence report](source-checks/2026-12-27-avadhuta-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 626–798 is Prof. A. A.
Ramanathan's full translation (correct Śaṃkriti–Dattātreya incipit
and close) from The Theosophical Publishing House, Chennai. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(232 → 231); next assignment is `find/en/tripuratapini-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Tripurātāpinī Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/tripuratapini-upanishad`.
The [evidence report](source-checks/2026-12-27-tripuratapini-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 11397–12271 is Dr. A. G. Krishna
Warrier's full translation (correct Sadaśiva–Tripura incipit and
close) from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(231 → 230); next assignment is `find/en/devi-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Devī Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/devi-upanishad`. The
[evidence report](source-checks/2026-12-27-devi-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 2587–2852 is Dr. A. G. Krishna
Warrier's full translation (correct gods-ask-the-Goddess incipit
and close) from The Theosophical Publishing House, Chennai. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(230 → 229); next assignment is `find/en/tripura-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Tripurā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/tripura-upanishad`. The
[evidence report](source-checks/2026-12-27-tripura-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 1: the
SHA-256 matches the pin, and span 2792–2987 is Dr. A. G. Krishna
Warner's full translation (correct three-cities incipit and close)
from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(229 → 228); next assignment is `find/en/katharudra-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Kaṭharudra Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/katharudra-upanishad`.
The [evidence report](source-checks/2026-12-27-katharudra-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 2712–2929 is Prof. A. A.
Ramanathan's full translation (correct gods–Brahmā incipit and
close) from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(228 → 227); next assignment is `find/en/bhavana-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Bhāvanā Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/bhavana-upanishad`. The
[evidence report](source-checks/2026-12-27-bhavana-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 1993–2143 is Dr. A. G. Krishna
Warrier's full translation (correct holy-Teacher incipit and close)
from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(227 → 226); next assignment is `find/en/ganapati-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Gaṇapati Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/ganapati-upanishad`.
The [evidence report](source-checks/2026-12-27-ganapati-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 2864–2988 is a full translation
(correct incipit and close). No translator credit is printed in
the span and the item metadata gives no licence, so no import
was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(226 → 225); next assignment is `find/en/darsana-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Darśana Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/darsana-upanishad`. The
[evidence report](source-checks/2026-12-27-darsana-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 2: the
SHA-256 matches the pin, and span 3432–3586 is P. R.
Ramachander's full Jābāla Darśana translation (correct incipit
and close) from celextel. The modern publication has no licence
evidence, so no import was made. Outcome: **blocked** (one attempt
appended to `data/source-attempts.jsonl`). The task left the ready
list (225 → 224); next assignment is
`find/en/mahavakya-upanishad` (priority 30). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Mahāvākya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/mahavakya-upanishad`.
The [evidence report](source-checks/2026-12-27-mahavakya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 3995–4065 is P. R.
Ramachander's full translation (correct incipit and close) from
celextel. The modern publication has no licence evidence, so no
import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(224 → 223); next assignment is
`find/en/pranagnihotra-upanishad` (priority 30). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Prāṇāgnihotra Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/pranagnihotra-upanishad`.
The [evidence report](source-checks/2026-12-27-pranagnihotra-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 5112–5270 is Dr. A. G. Krishna
Warner's full translation (correct "hymn of food" incipit and
close) from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(223 → 222); next assignment is `find/en/yajnavalkya-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Yājñavalkya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/yajnavalkya-upanishad`.
The [evidence report](source-checks/2026-12-27-yajnavalkya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 4: the
SHA-256 matches the pin, and span 6835–7050 is Prof. A. A.
Ramanathan's full translation (correct ananta and Janaka–
Yājñavalkya incipit and close) from The Theosophical Publishing
House, Chennai. The modern publication has no licence evidence,
so no import was made. Outcome: **blocked** (one attempt appended
to `data/source-attempts.jsonl`). The task left the ready list
(222 → 221); next assignment is `find/en/satyayani-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Śāṭyāyanī Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/satyayani-upanishad`.
The [evidence report](source-checks/2026-12-27-satyayani-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 4: the
SHA-256 matches the pin, and span 5758–5995 is Prof. A. A.
Ramanathan's full translation (correct ananta and mind-cause-of-
bondage incipit and close) from The Theosophical Publishing House,
Chennai. The modern publication has no licence evidence, so no
import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(221 → 220); next assignment is `find/en/hayagriva-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Hayagrīva Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/hayagriva-upanishad`.
The [evidence report](source-checks/2026-12-27-hayagriva-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 3782–3908 is P. R.
Ramachander's full translation (correct incipit and close) from
celextel. The modern publication has no licence evidence, so no
import was made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(220 → 219); next assignment is `find/en/dattatreya-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Dattātreya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/dattatreya-upanishad`.
The [evidence report](source-checks/2026-12-27-dattatreya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 2439–2573 is a full translation
(correct incipit and close). No translator credit is printed in
the span and the item metadata gives no licence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(219 → 218); next assignment is `find/en/garuda-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Gāruḍa Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/garuda-upanishad`. The
[evidence report](source-checks/2026-12-27-garuda-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 5: the
SHA-256 matches the pin, and span 2997–3094 is a full translation
(correct incipit and close). No translator credit is printed in
the span and the item metadata gives no licence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(218 → 217); next assignment is
`find/en/saubhagyalaksmi-upanishad` (priority 30). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Saubhāgyalakṣmī Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/saubhagyalaksmi-upanishad`.
The [evidence report](source-checks/2026-12-27-saubhagyalaksmi-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 1: the
SHA-256 matches the pin, and span 2416–2778 is Dr. A. G. Krishna
Warner's full translation (correct Goddess-of-Prosperity incipit
and close) from The Theosophical Publishing House, Chennai. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(217 → 216); next assignment is
`find/en/sarasvatirahasya-upanishad` (priority 30). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sarasvatīrahasya Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/sarasvatirahasya-upanishad`.
The [evidence report](source-checks/2026-12-27-sarasvatirahasya-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 3: the
SHA-256 matches the pin, and span 5441–5981 is Dr. A. G. Krishna
Warner's full translation (correct Āśvalāyana incipit and close)
from The Theosophical Publishing House, Chennai. The modern
publication has no licence evidence, so no import was made.
Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(216 → 215); next assignment is `find/en/bahvrca-upanishad`
(priority 30). Reading checkpoint, packet inventory (5,949
verses: 5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build, source-plan
check, source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Bahvṛca Upaniṣad — English edition search (blocked)

Ran the next ready assignment, `find/en/bahvrca-upanishad`. The
[evidence report](source-checks/2026-12-27-bahvrca-upanishad-en.md)
verifies the lead candidate in the already-downloaded file 1: the
SHA-256 matches the pin, and span 710–813 is Dr. A. G. Krishna
Warner's full translation (correct "Goddess was one" incipit and
close) from The Theosophical Publishing House, Chennai. The
modern publication has no licence evidence, so no import was
made. Outcome: **blocked** (one attempt appended to
`data/source-attempts.jsonl`). The task left the ready list
(215 → 214); next assignment is `extent/en/rigveda-samhita-sakala`
(priority 40) — an extent check, not a find. Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Ṛgveda Saṃhitā Śākala — English extent audit (submitted)

Ran the next ready assignment, `extent/en/rigveda-samhita-sakala`.
The [evidence report](source-checks/2026-12-27-rigveda-samhita-sakala-extent.md)
verifies all four registered English witnesses against their local
dumps (0-based OBJECT indices): the Wikisource Griffith capture
holds 1,028 hymn pages with RV 1.179 a placeholder and RV
1.126.6–7 in Latin; Griffith 1897 vol. II runs Book VII.1 to
RV 10.191 with the appendix covering only 10.61 and 10.106; the
defective 1896 vol. I runs 1.1–6.75 across 638 distinct printed
pages; Wilson's second Aṣṭaka runs RV 1.122–3.6, ending on
printed folio 836. Three register notes were corrected: Wilson's
last body leaf is folio 836 (not printed page 336), the upstream
`page_numbers.json` does not supply a clean 1–336 sequence (leaf
369 is labelled 331; "336" sits on an index page), and the 1897
appendix does not include RV 10.162/163/184. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 214 → 213; next assignment is
`extent/sa/rigveda-samhita-sakala` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Ṛgveda Saṃhitā Śākala — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/rigveda-samhita-sakala`.
The [evidence report](source-checks/2026-12-27-rigveda-samhita-sakala-extent-sa.md)
counts the local VedaWeb dumps programmatically: both the
Aufrecht and Eichler CSVs run from stanza 01.001.01 to
10.191.04 with identical distinct-stanza inventories (10,552
stanzas, 1,028 hymns; per-mandala counts match exactly), no
duplicated (stanza, segment) pairs, differing segmentations
(dash label 90 times in both; Aufrecht-only `h`/`g` labels),
and the documented Eichler line-27 five-field anomaly
preserved. The TEI file is a corpus shell (header plus ten
`<xi:include>` pointers to unimported book files, zero verse
lines). All existing register notes were confirmed, so no
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 213 → 212; next assignment is
`extent/en/isa-upanishad` (priority 40). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Īśa Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/isa-upanishad`. The
[evidence report](source-checks/2026-12-27-isa-upanishad-extent.md)
verifies the Īśa section in the local Hume 1921 DJVU text:
printed pp. 361–364, heading and verse 1 at p. 361, all 18
numbered verses present in sequence (verse 16 OCR-rendered as
"1 6."; verse 18 is the closing Agni prayer), then Mundaka
follows. No omissions, duplicates, or other-language
renderings were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 212 → 211; next assignment is
`extent/en/vajasaneyi-samhita-madhyandina` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vājasaneyi Saṃhitā Mādhyandina — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/vajasaneyi-samhita-madhyandina`. The
[evidence report](source-checks/2026-12-27-vajasaneyi-samhita-madhyandina-extent.md)
verifies the Griffith 1899 body from the local DJVU XML
(0-based OBJECT indices): title at OBJECT 7, preface at 26,
body opening at OBJECT 27 (Book I), all 40 books present,
Book XL verses 16–17 plus the Pramadā Dāsa Mitra excursus
at OBJECT 334, excursus only at 335–336, and the Index of
Hymns from OBJECT 337; all 377 OBJECTs are accounted for.
The known omission VS 23.20–31 (OBJECT 239 opens at verse
19) was already submitted as a defect. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 211 → 210; next assignment is
`extent/sa/isa-upanishad` (priority 40). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Īśa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/isa-upanishad`. The
[evidence report](source-checks/2026-12-27-isa-upanishad-extent-sa.md)
verifies the local GRETIL Kāṇva TEI: opening title, `oṃ`,
`tat sad brāhmaṇe namaḥ`, pūrṇam-ādiḥ prelude and śānti; all
18 primary verses present in document order via the
`IsUp_1`–`IsUp_18` markers (the 18-verse Kāṇva form); Śaṃkara
commentary interleaved as `<lg>`/`<l>` blocks; and the closing
colophon. No omissions or duplicate verses were found, and no
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 211 → 210; next assignment is
`extent/sa/vajasaneyi-samhita-madhyandina` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vājasaneyi Saṃhitā Mādhyandina — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/vajasaneyi-samhita-madhyandina`. The
[evidence report](source-checks/2026-12-27-vajasaneyi-samhita-madhyandina-extent-sa.md)
verifies the local Wikisource capture: all 40 chapter pages
(अध्यायः ०१–४०) plus the root and preface/index pages;
chapter 1 opens with its `<poem>` blocks and chapter 40
opens with the Īśāvāsya Upaniṣad (ज्ञानकाण्डम्) and closes
with Mahīdhara's colophon declaring the mantra portion
complete. Uvaṭa/Mahīdhara commentary templates occur within
chapter pages as a mixed layer, as registered. No register
edit was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 210 → 208; next assignment is
`extent/en/kena-upanishad` (priority 40). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Kena Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/kena-upanishad`.
The [evidence report](source-checks/2026-12-27-kena-upanishad-extent.md)
verifies the Kena section in the local Hume 1921 DJVU text:
printed pp. 334–340, heading and verse 1 at p. 334, all four
khaṇḍas present in order, terminal verse 34 (fourth khaṇḍa,
verse 9) at p. 340, then Katha follows. No omissions,
duplicates, or other-language renderings were found, and no
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 209 → 207; next assignment is
`extent/sa/kena-upanishad` (priority 40). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Kena Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kena-upanishad`.
The [evidence report](source-checks/2026-12-27-kena-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 407400): opening
`॥ अथ केनोपनिषत् ॥` with praśasti and śānti, first-khaṇḍa
heading and verse 1, all four khaṇḍa headings in order, 35
verse-number markers in sequence (9 + 5 + 12 + 9), and the
terminal fourth-khaṇḍa verse 9 with closing praśasti. No
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 208 → 206; next assignment is
`extent/sa/vajasaneyi-samhita-kanva` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vājasaneyi Saṃhitā Kāṇva — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/vajasaneyi-samhita-kanva`.
The [evidence report](source-checks/2026-12-27-vajasaneyi-samhita-kanva-extent-sa.md)
verifies the local DJVU XML: 391 OBJECTs total; body 12–384
has exactly 369 nonempty pages with empty OBJECTs exactly 98,
220, 222 and 223 as registered; OBJECT 12 opens with the
Gaṇeśa/Yājñavalkya namaskāras and verse 1, and OBJECT 384
ends with verse 18, the 40th-adhyāya marker and the
"Kāṇva Saṃhitā samaptā" colophon. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 207 → 205; next assignment is
`extent/en/katha-upanishad` (priority 40). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Kaṭha Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/katha-upanishad`.
The [evidence report](source-checks/2026-12-27-katha-upanishad-extent.md)
verifies the Kaṭha section in the local Hume 1921 DJVU text:
printed pp. 340–360, heading and verse 1 (Vajasravasa and
Naciketas) at p. 340, FIRST, SECOND and THIRD VALLI
divisions in order, and terminal verse 18 (Naciketas
attaining Brahmā) on p. 360, after which Īśa follows. No
omissions, duplicates, or other-language renderings were
found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 205 → 204; next assignment is
`extent/en/taittiriya-samhita` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Saṃhitā — English extent audit (submitted)

Ran the next ready assignment, `extent/en/taittiriya-samhita`.
The [evidence report](source-checks/2026-12-27-taittiriya-samhita-extent.md)
verifies both Keith 1914 volumes from the local DJVU XML
(0-based OBJECT indices): Volume I opens at OBJECT 179
(Kāṇḍa I, TS i.1.1) and ends at OBJECT 466 (printed p. 288,
iii.6.11) — the register note was corrected from "iii.5.11";
Volume II opens at OBJECT 7 (Kāṇḍa IV, TS iv.1.1) and ends
at OBJECTs 354–355 (vii.5.25, "The Horse as the Universe",
p. 637). The known TS vii.4.19 print omission remains
submitted separately. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 204 → 203; next assignment is
`extent/sa/katha-upanishad` (priority 40). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Kaṭha Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/katha-upanishad`.
The [evidence report](source-checks/2026-12-27-katha-upanishad-extent-sa.md)
verifies the local GRETIL TEI: 119 distinct `KaU_` verse
identifiers in document order, from `KaU_1.1` (`uśan ha vai
vājaśravasaḥ…`) to `KaU_6.18` (`mṛtyuproktāṃ naciketo 'tha
labdhvā…`), the six vāḷīs with 29, 25, 17, 15, 15 and 18
verses as registered. The witness is bare Sanskrit with no
commentary mixed in. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 203 → 202; next assignment is
`extent/sa/taittiriya-samhita` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Saṃhitā — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/taittiriya-samhita`.
The [evidence report](source-checks/2026-12-27-taittiriya-samhita-extent-sa.md)
verifies the local accented Wikisource capture: page १–४
(revid 417990) opens at 1.1.0.0 (प्रथमकाण्डे प्रथमः प्रश्नः)
and ends at 4.7.15.7; page ५–७ (revid 417991) opens at
5.1.0.0 and closes with the 7.5.25 horse passage and
closing marker [54]. Four-part labels total 2,924
(1,608 + 1,316). Private-use glyphs remain pervasive, as
registered. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 202 → 201; next assignment is
`extent/en/prasna-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Praśna Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/prasna-upanishad`.
The [evidence report](source-checks/2026-12-27-prasna-upanishad-extent.md)
verifies the Praśna section in the local Hume 1921 DJVU text:
printed pp. 377–389, heading and verse 1 (the six questioners
approaching Pippalada) at p. 377, all six praśnas present in
sequence (running headers 1.10–6.5), and the terminal Sixth
Praśna conclusion with the questioners' praise and adoration
on p. 389, after which Mandukya follows. No omissions,
duplicates, or other-language renderings were found, and no
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 201 → 200; next assignment is
`extent/sa/maitrayani-samhita` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maitrāyaṇī Saṃhitā — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/maitrayani-samhita`.
The [evidence report](source-checks/2026-12-27-maitrayani-samhita-extent-sa.md)
verifies both TextGrid witnesses from the local XML: identical
`MS_` label inventories (656 references, 654 distinct) running
from `MS_1,1.1` (`iṣe tvā subhūtāya vāyavaḥ stha…`) to
`MS_4,14.18`. **Kāṇḍas 5–7 are absent from both witnesses** —
they are parallel transformations of the partial Schroeder
1881–1886 text, and the earlier register notes did not state
the partial extent. An extent note was appended to both
register entries. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 201 → 199; next assignment is
`extent/sa/prasna-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Praśna Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/prasna-upanishad`.
The [evidence report](source-checks/2026-12-27-prasna-upanishad-extent-sa.md)
verifies both witness families from the local files: the
GRETIL TEI carries 67 distinct `PrUp_` markers in order,
`PrUp_1.1` through `PrUp_6.8`, and the six Wikisource
question pages close at verses 16, 13, 12, 11, 7 and 8 with
per-question colophons. Both end at verse 6.8 plus the śvasti
prayer and śānti (the utthiṣṭhata verse belongs to the
Chāndogya, not the Praśna). The known PrUp_2.9 boundary flag
and Q3's missing numeral 4 remain as registered. No register
edit was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 200 → 198; next assignment is
`extent/en/mundaka-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Muṇḍaka Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/mundaka-upanishad`.
The [evidence report](source-checks/2026-12-27-mundaka-upanishad-extent.md)
verifies the Muṇḍaka section in the local Hume 1921 DJVU text:
First Mūḍaka / First Khaṇḍa with verse 1 (Brahmā arose as
first of the gods), the First through Third Mūḍaka divisions
in sequence, and the terminal verse 11 ("This is the truth.
The seer Angiras declared it in ancient time…") plus
adoration, after which Praśna follows. No omissions,
duplicates, or other-language renderings were found, and no
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 198 → 197; next assignment is
`extent/sa/kathaka-samhita` (priority 40). Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12 evidence-backed
first passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check` clean.
Changes left local for review.

## 2026-12-27 · Kāṭhaka Saṃhitā — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kathaka-samhita`.
The [evidence report](source-checks/2026-12-27-kathaka-samhita-extent-sa.md)
verifies all 53 index-linked pages in the local JSON: 40
sthānaka pages (स्थानकम् ०१–४०) and 13 vacana pages
(वचनम् ०१–१३); sthānaka 1 opens "अथ यजुर्वेदीय
काठक-संहिता। अथ प्रथम स्थानकम्" and vacana 13 closes
with the Aśvamedha fifth-grantha and "संपूर्णा च
चरकशाखा" colophon. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 197 → 196; next assignment is
`extent/sa/mundaka-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Muṇḍaka Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/mundaka-upanishad`.
The [evidence report](source-checks/2026-12-27-mundaka-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 415828):
opening śrī + praśasti + śānti + `॥ ॐ ब्रह्मणे नमः ॥`,
प्रथममुण्डके प्रथमः खण्डः, verse 1.1.1, 64 verse markers in
order from १.१.१ to ३.२.११, all three mūḍakas with both
khaṇḍas, and the terminal 3.2.11 with the
"इत्यथर्ववेदीय मुण्डकोपनिषत्समाप्ता" colophon. No register
edit was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 196 → 195; next assignment is
`extent/en/mandukya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Māṇḍūkya Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/mandukya-upanishad`.
The [evidence report](source-checks/2026-12-27-mandukya-upanishad-extent.md)
verifies the Māṇḍūkya section in the local Hume 1921 DJVU
text: printed pp. 390–396, heading and verse 1 ("Om — This
syllable is this whole world") at p. 390, all 16 numbered
verses in sequence in Hume's arrangement (four states, the
letters a, u, m, and the turīya exposition), and terminal
verse 16 ("This is Brahma, the highest mystic teaching") on
p. 396, after which Śvetāśvatara follows. No omissions,
duplicates, or other-language renderings were found, and no
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 195 → 194; next assignment is
`extent/sa/mandukya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Māṇḍūkya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/mandukya-upanishad`.
The [evidence report](source-checks/2026-12-27-mandukya-upanishad-extent-sa.md)
verifies the local GRETIL alt TEI: Śāntipāṭha, praśasti and
śānti, pūrṇam prelude, then twelve Upaniṣad passages
(Verses 1–12, including Verse 12 `amātraś caturtho
'vyavahāryaḥ…`) interleaved under explicit alternating
"Māṇḍūkya Upaniṣad" / "Māṇḍūkya Kārikā" headings with
twenty-nine Gauḍapāda Kārikā verses (Verse 1–29, terminal
Verse 29). Primary and commentary layers are kept distinct,
as registered. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 194 → 193; next assignment is
`extent/en/taittiriya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/taittiriya-upanishad`.
The [evidence report](source-checks/2026-12-27-taittiriya-upanishad-extent.md)
verifies the Taittirīya section in the local Hume 1921 DJVU
text: First Vāḷī (Śikṣā) with the First Anuvaka invocation
and Second Anuvaka on Pronunciation, all three vāḷīs in
order, and the terminal verse 3.13.14 ("Therefore his name
is Idadrā… they call 'Indra'") before Aitareya follows on
printed p. 297. No omissions, duplicates, or other-language
renderings were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 193 → 192; next assignment is
`extent/sa/samaveda-samhita-kauthuma` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sāmaveda Saṃhitā Kauthuma — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/samaveda-samhita-kauthuma`.
The [evidence report](source-checks/2026-12-27-samaveda-samhita-kauthuma-extent-sa.md)
verifies the local GRETIL TEI: opening Pūrvārcika / Āgneya
prathama prapāṭhaka, verse 1.1.1.01 (`agni ā yāhi vītaye…`),
all four numbered source divisions with opening headings and
closing markers (pūrvārcika, āraṇya, mahānāmnya, uttara),
and the terminal verse 4.9.3.0903e with `ityuttarārcikaḥ`
and `iti sāmavedasaṃhitā samāptā`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 192 → 191; next assignment is
`extent/sa/taittiriya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/taittiriya-upanishad`.
The [evidence report](source-checks/2026-12-27-taittiriya-upanishad-extent-sa.md)
verifies the local GRETIL TEI: three vāḷī divs with 51
primary nodes (1.1.1–1.12.1, 2.1.1–2.9.1, 3.1.1–3.10.6),
but the primary text **ends at 3.10.6** — sections 3.11–3.13
(including the Idadrā verse 3.13.14) are entirely absent,
although the Śaṃkara bhāṣya colophon is present. The
witness is truncated; a truncation note was appended to the
register entry. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 191 → 190; next assignment is
`extent/en/aitareya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Aitareya Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/aitareya-upanishad`.
The [evidence report](source-checks/2026-12-27-aitareya-upanishad-extent.md)
verifies the Aitareya section in the local Hume 1921 DJVU
text: First Adhyāya / First Khaṇḍa with verse 1 ("In the
beginning, Atman, verily, one only, was here"), all three
adhyāyas in sequence, and the terminal verse 4 ("So he,
having ascended aloft… became immortal") on printed p. 300,
after which Kaushitaki follows. No omissions, duplicates,
or other-language renderings were found, and no register
edit was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 190 → 189; next assignment is
`extent/en/samaveda-samhita-ranayaniya` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sāmaveda Saṃhitā Rāṇāyanīya — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/samaveda-samhita-ranayaniya`. The
[evidence report](source-checks/2026-12-27-samaveda-samhita-ranayaniya-extent.md)
verifies the Griffith 1907 body from the local DJVU XML
(0-based OBJECT indices): title at OBJECT 4 (1907, 2nd
edition), body opening at OBJECT 12 (Part I, Book I,
Chapter I, Decade I), body terminal at OBJECT 349 (Part
II, Book IX, printed p. 338), the five OCR-empty body
OBJECTs (91, 129, 222, 251, 279) confirmed, and OBJECT 389
empty — the promised corrigenda on p. xxxviii are not
established from this scan. The Rāṇāyanīya/Benfey basis is
as registered. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 189 → 188; next assignment is
`extent/sa/aitareya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Aitareya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/aitareya-upanishad`.
The [evidence report](source-checks/2026-12-27-aitareya-upanishad-extent-sa.md)
verifies the local GRETIL TEI: Śāntipāṭha, `START 1,1.1`
opening, chapter 1 (1.1.1–1.3.14, with the combined
`START 1,3.4-10` block), chapter 2 (2.1–2.6), and chapter 3
(3.1–3.4, terminal `START 3.4` Vāmadeva ascending) with the
`upaniṣad samāptaḥ / oṃ tatsat` close — the standard
24-verse extent. Śaṃkara commentary is interleaved under
`AitUpBh_` headings. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 189 → 187; next assignment is
`extent/sa/samaveda-samhita-ranayaniya` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sāmaveda Saṃhitā Rāṇāyanīya — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/samaveda-samhita-ranayaniya`. The
[evidence report](source-checks/2026-12-27-samaveda-samhita-ranayaniya-extent-sa.md)
verifies the Benfey 1848 body from the local DJVU XML
(0-based OBJECT indices): OBJECT 71 opens the Purvārcika
first prapāṭhaka with the first verse, OBJECT 234 ends
with the śvasti prayer and "उत्तरार्चिकं समाप्तम्" colophon,
and no body OBJECT is empty. Neither exact-text hashing
nor loose first-word signatures found duplicates within
71–234, so the register's "two identified repeated pages"
is uncorroborated by text checks and is recorded as an
open supervisor follow-up. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 188 → 186; next assignment is
`extent/en/chandogya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Chāndogya Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/chandogya-upanishad`.
The [evidence report](source-checks/2026-12-27-chandogya-upanishad-extent.md)
verifies the Chāndogya section in the local Hume 1921 DJVU
text: First Prapāṭhaka / First Khaṇḍa with verse 1 ("One
should reverence the Udgitha as this syllable"), all eight
prapāṭhakas in sequence, and the terminal Fifteenth Khaṇḍa
verse 8.15.1 ("This did Brahma tell to Prajapati…") on
printed p. 274, after which Taittirīya follows. No
omissions, duplicates, or other-language renderings were
found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 187 → 185; next assignment is
`extent/sa/chandogya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Chāndogya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/chandogya-upanishad`.
The [evidence report](source-checks/2026-12-27-chandogya-upanishad-extent-sa.md)
verifies the local GRETIL TEI: 623 distinct primary `ChUp_`
markers in order, from `1,1.1` (`oṃ ity etad akṣaram
udgītham upāsīta`) through `8,15.1` (`na ca punar
āvartate…`), with 543 distinct `ChUpBh_` commentary markers
in parallel. All eight prapāṭhakas are present. No register
edit was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 186 → 184; next assignment is
`extent/en/atharvaveda-samhita-saunaka` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Atharvaveda Saṃhitā Śaunaka — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/atharvaveda-samhita-saunaka`. The
[evidence report](source-checks/2026-12-27-atharvaveda-samhita-saunaka-extent.md)
verifies both Griffith volumes from the local DJVU XML
(0-based OBJECT indices): Volume I opens at OBJECT 20
(Book I, Hymn I, Vācaspati) and ends at OBJECT 487
(Book IX, hymn X), with the appendix title at OBJECT 488;
Volume II opens at OBJECT 9 (Book X, Hymn I) and ends at
OBJECT 459 (HYMN 143, printed p. 451, OCR-read as 461),
with the Kuntāpa section opening at OBJECT 441. The
Latin-only passages and OCR-empty objects are as
registered. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 188 → 183; next assignment is
`extent/en/brihadaranyaka-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bṛhadāraṇyaka Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/brihadaranyaka-upanishad`.
The [evidence report](source-checks/2026-12-27-brihadaranyaka-upanishad-extent.md)
verifies the Bṛhadāraṇyaka section in the local Hume 1921
DJVU text: First Brahmanā with verse 1 ("Verily, the dawn
is the head of the sacrificial horse"), all six adhyāyas in
sequence, and the terminal 6.5.4 tradition list ending
"Prajapati from Brahmā. Brahmā is the Self-existent.
Adoration to Brahmā!" on printed p. 175, after which
Chāndogya follows. No omissions, duplicates, or
other-language renderings were found, and no register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 183 → 182; next assignment is
`extent/sa/atharvaveda-samhita-saunaka` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Atharvaveda Saṃhitā Śaunaka — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/atharvaveda-samhita-saunaka`. The
[evidence report](source-checks/2026-12-27-atharvaveda-samhita-saunaka-extent-sa.md)
verifies the local accented Wikisource witness (revid
339066): all 20 kāṇḍa sections and 773 `सूक्तम्` headings
matching the register count, opening at काण्डम् 1 /
सूक्तम् 1.1 (ये त्रिषप्ताः पर्यन्ति…), and the terminal
hymn 20.143 closing at verse 9 — the same terminal hymn as
Griffith's Volume II. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 187 → 181; next assignment is
`extent/sa/brihadaranyaka-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bṛhadāraṇyaka Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/brihadaranyaka-upanishad`. The
[evidence report](source-checks/2026-12-27-brihadaranyaka-upanishad-extent-sa.md)
verifies the local GRETIL Kāṇva TEI: 442 distinct primary
`BrhUp_` markers in order, from `1,1.1` (the sacrificial
horse) through `6,5.4` (the tradition list ending "brahma
svayaṃbhu | brahmaṇe namaḥ"), all six chapters, with 386
`BrhUpBh_` commentary markers in parallel and the closing
`iti śuklayajurvedīyā bṛhadāraṇyakopaniṣat saṃpūrṇā`
colophon. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 182 → 180; next assignment is
`extent/en/brahma-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Brahma Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/brahma-upanishad`.
The [evidence report](source-checks/2026-12-27-brahma-upanishad-extent.md)
verifies the Brahmopanishad section in the local Aiyar 1914
DJVU text: listed 13th in the contents (Kṛṣṇa-Yajurveda),
opening with Saunaka Mahāśāla questioning Pippalada on the
deities of vak, etc., in the Brahmapura, running through the
prāṇa, saṃdhyā and jñāna discussions, and closing "So ends
the Brahmopanishad" before Vajrāsuchi on printed p. 111.
The five Saṃdhyā sentences absent from the South Indian
edition are a noted edition difference. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review). The
ready list fell 180 → 179; next assignment is
`extent/sa/atharvaveda-samhita-paippalada` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Atharvaveda Saṃhitā Paippalāda — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/atharvaveda-samhita-paippalada`. The
[evidence report](source-checks/2026-12-27-atharvaveda-samhita-paippalada-extent-sa.md)
verifies the local GRETIL TEI: all 20 kāṇḍa divs (PS_1–PS_20)
in sequence, opening with Kāṇḍa 1's `śaṃ no devīr
abhiṣṭaya…` water hymn, and the terminal Kāṇḍa 20 at
`PSK 20.61.11` with the anuvāka 10 marker. Editorial
corrections, corruptions and notes remain source features.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 179 → 178; next
assignment is `extent/sa/brahma-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Brahma Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/brahma-upanishad`.
The [evidence report](source-checks/2026-12-27-brahma-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 328449):
opening `॥ ब्रह्म ॥` with Saunaka Mahāśāla questioning
Pippalada, four numbered sections (१–४) containing 33
danda-terminated verses, and the closing verse 4 with
`इत्यथर्ववेदे ब्रह्मोपनिषत्समाप्ता ॥` — the Atharvaveda
version, distinct from the Kṛṣṇa-Yajurveda one. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 179 → 177; next
assignment is `extent/en/aitareya-brahmana` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Aitareya Brāhmaṇa — English extent audit (submitted)

Ran the next ready assignment, `extent/en/aitareya-brahmana`.
The [evidence report](source-checks/2026-12-27-aitareya-brahmana-extent.md)
corroborates the Keith 1920 volume from the local DJVU XML
(584 OBJECTs): the printed contents list the Aitareya
translation at pp. 105–344, the body is present and
structured, and the Kauṣītaki terminal XXX.11 was located
at OBJECT 545, confirming the register's pp. 347–530
boundary (Aitareya pp. 107–343, VIII.28). No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 177 → 176; next assignment is
`extent/en/kaivalya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kaivalya Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/kaivalya-upanishad`.
The [evidence report](source-checks/2026-12-27-kaivalya-upanishad-extent.md)
verifies the Kaivalya section in the local Aiyar 1914 DJVU
text: listed 5th in the contents (Kṛṣṇa-Yajurveda), opening
with Āśvalāyana going to Lord Paramēśṭhi (Brahmā) to ask for
Brahmavidyā, running through Śraddhā, Bhakti, Dhyāna and
Yoga and the heart-lotus seat, and closing with the
attainer of the Kaivalya state ("Om-Tat-Sat") before
Amṛtabindu follows. No omissions or duplicates were found,
and no register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 176 → 175; next
assignment is `extent/sa/aitareya-brahmana` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Aitareya Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/aitareya-brahmana`.
The [evidence report](source-checks/2026-12-27-aitareya-brahmana-extent-sa.md)
verifies both witnesses complete through the eighth
pañcikā (8.28): the Wikisource capture has all eight
child pages ending 1.30, 2.41, 3.50, 4.32, 5.34, 6.36,
7.34 and 8.28 with the `इत्यैतरेयब्राह्मणेऽष्टमपञ्चिका
समाप्ता॥8॥` colophon; the IA print scan has 158 OBJECTs
(0–157), OBJECT 0 opening with the title and pañcikā 1
headings and OBJECT 157 carrying the 8.28 closing
Sanskrit plus a garbled OCR footer. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 175 → 174; next assignment is
`extent/sa/kaivalya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kaivalya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kaivalya-upanishad`.
The [evidence report](source-checks/2026-12-27-kaivalya-upanishad-extent-sa.md)
verifies the local GRETIL TEI: praśasti, dialogue opening
(`athāśvalāyano bhagavantam parameṣṭhinam
upasametyovāca`), 24 `<lg>` blocks across two divs with
labels 1–24 plus 14* and 23* and an unnumbered prose
paragraph between 23* and 24, ending with the terminal
verse `anena jñānam āpnoti saṃsārārṇavanāśanam`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 174 → 173; next
assignment is `extent/en/jabala-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Jābāla Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/jabala-upanishad`.
The [evidence report](source-checks/2026-12-27-jabala-upanishad-extent.md)
verifies the Jābāla section in the local Siddhānta Dīpikā
Vol. XII DJVU text: heading "JAB ALA UPANJSHAT" (OCR-
garbled), Section I opening with Bṛhaspati addressing
Yājñavalkya on Kurukṣetra, Sections I–VI present, and the
terminal "He is verily the Parama-hamsa. Thus ends the
Upanishat. R. A. S." followed by the translator's four-
classes-of-jīvanmukta discussion, after which Turiya
follows. Jābāla is kept distinct from Jābāli, Bhasmajābāla
and Rudrākṣajābāla. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 174 → 172; next assignment is
`extent/en/kausitaki-brahmana` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kauṣītaki Brāhmaṇa — English extent audit (submitted)

Ran the next ready assignment, `extent/en/kausitaki-brahmana`.
The [evidence report](source-checks/2026-12-27-kausitaki-brahmana-extent.md)
verifies the Kauṣītaki section in the local Keith 1920 DJU
XML (0-based OBJECT indices): title page at OBJECT 360
(printed p. 345), body opening at OBJECT 362 (ADHYAYA I,
i.1 "In this world both the gods and men were"), and the
terminal XXX.11 at OBJECT 545 (printed p. 530), with the
General Index at OBJECT 546. The Aitareya body ends at
OBJECT 358 (p. 343, VIII.28), cleanly separating the two
translations. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 172 → 171; next assignment is
`extent/sa/jabala-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Jābāla Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/jabala-upanishad`.
The [evidence report](source-checks/2026-12-27-jabala-upanishad-extent-sa.md)
verifies both Wikisource witnesses complete: the Yajurveda
page (oldid 100821) opens with the pūrṇam prelude and the
Bṛhaspati–Yājñavalkya dialogue and closes at verse 12 with
`इत्यथर्ववेदीया जाबालोपनिषत्समाप्ता`; the "Sāmaveda"-titled
page (oldid 100824) opens with the Jābāla śloka and the same
dialogue and closes at verse 6 with the Atharvaveda
colophon — confirming it is a duplicate Jābāla witness
mislabelled as Sāmaveda, not Jābāli coverage. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 172 → 170; next assignment is
`extent/sa/kausitaki-brahmana` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kauṣītaki Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kausitaki-brahmana`.
The [evidence report](source-checks/2026-12-27-kausitaki-brahmana-extent-sa.md)
verifies the local GRETIL TEI: body opening at KB_1.1.1
(`atha kauṣītakibrāhmaṇam asmin vai loka ubhaye deva
manuṣyā āsuḥ…`), 6,915 body children with 6,916 xml:id
occurrences (6,835 distinct — 81 duplicate IDs, as
registered), and the terminal XXX.11 passage (`param eva
etad ahar abhyārabhya vasanti… iti ha sma āha
kauṣītakiḥ`). No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 169; next assignment is
`extent/en/shatapatha-brahmana-madhyandina` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śatapatha Brāhmaṇa Mādhyandina — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/shatapatha-brahmana-madhyandina`. The
[evidence report](source-checks/2026-12-27-shatapatha-brahmana-madhyandina-extent.md)
corroborates all five Eggeling volumes from the local
DJVU XML (0-based OBJECT indices): Volume 1's body
opening at OBJECT 150 (I.1.1.1 region), Volume 5's
OBJECT 564 (XIV, 3 ADHYAYA, 2 BRAHMAṆA, 30) and OBJECT
565 (printed p. 510) ending the body at verse 31
("whosoever either teaches, or partakes of, this
(Pravargya) enters that life"), with the Index at
OBJECT 566. The series terminal XIV.3.2.31 and the
designed exclusion of XIV.4–9 are as registered. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 182 → 168; next
assignment is `extent/en/svetasvatara-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Śvetāśvatara Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/svetasvatara-upanishad`.
The [evidence report](source-checks/2026-12-27-svetasvatara-upanishad-extent.md)
verifies the Śvetāśvatara section in the local Hume 1921
DJVU text: First Adhyāya with verse 1 ("Discoursers on
Brahmā say: What is the cause?"), all six adhyāyas in
sequence, and the terminal verse 23 ("To him who has the
highest devotion for God… become manifest") on printed
p. 411, after which Maitri follows. No omissions,
duplicates, or other-language renderings were found, and
no register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 168 → 167; next
assignment is `extent/sa/shatapatha-brahmana-madhyandina`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Śatapatha Brāhmaṇa Mādhyandina — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/shatapatha-brahmana-madhyandina`. The
[evidence report](source-checks/2026-12-27-shatapatha-brahmana-madhyandina-extent-sa.md)
verifies all 14 books from the local files: each of the 13
TextGrid books opens at its `N.1.1.[1]` reference and runs
continuously (book 14 ends at `14.3.2.31`, matching
Eggeling's terminal), and Wikisource book 12 has all 29
brāhmaṇa pages (12.1.1–12.9.3, closing 12.9.3.16). No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 166; next
assignment is `extent/sa/svetasvatara-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Śvetāśvatara Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/svetasvatara-upanishad`.
The [evidence report](source-checks/2026-12-27-svetasvatara-upanishad-extent-sa.md)
verifies the local GRETIL alt TEI: invocation and śānti,
six adhyāya divs with 16, 17, 21, 22, 14 and 23 `<lg>`
blocks (113 distinct `SvetUp_` markers, 1.1 through
6.23), and the terminal trailer `|| iti
śvetāśvataropaniṣat sampūrṇā ||`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 167 → 165; next assignment is
`extent/en/hamsa-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Haṃsa Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/hamsa-upanishad`.
The [evidence report](source-checks/2026-12-27-hamsa-upanishad-extent.md)
verifies the Haṃsa section in the local Aiyar 1914 DJVU
text: heading "HAMSA'-UPANISHAD OF SUKLA-YAJURVEDA",
opening with Gautama addressing Sanatkumāra, the full
dialogue through Haṃsa and Paramahamsa, the 21,600
breaths and the ten stages of Nada, and the terminal
"Thus is the teaching of the Vedas; and thus is the
Upanishad" before Amṛtanāda follows. No omissions or
duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 173 → 164; next assignment is
`extent/sa/hamsa-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Haṃsa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/hamsa-upanishad`.
The [evidence report](source-checks/2026-12-27-hamsa-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 409755):
pūrṇam prelude and śānti, Gautama's question (verse 1,
`भगवन्सर्वधर्मज्ञ सर्वशास्त्रविशारद…`), Sanatkumāra's
reply (verse 2), 21 numbered verses, and the terminal
verse 21 (`सदाशिवः शक्त्यात्मा सर्वत्रावस्थितः…`) with
the pūrṇam prelude and `॥ इति हंसोपनिषत्समाप्ता ॥`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 164 → 163; next
assignment is `extent/sa/shatapatha-brahmana-kanva`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Śatapatha Brāhmaṇa Kāṇva — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/shatapatha-brahmana-kanva`. The
[evidence report](source-checks/2026-12-27-shatapatha-brahmana-kanva-extent-sa.md)
verifies the local Wikisource capture (revid 415400):
exactly two source-labelled sections — 3.2.9 (नवमं
ब्राह्मणम्) and 3.2.10 (दशमं ब्राह्मणम्) — closing at
verse 11 with `इति द्वितीयोऽध्यायः ॥ इति
उद्धारिकाण्डं समाप्तम् ॥`. The witness is partial by
design and does not fill the larger Kāṇva recension gap.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 170 → 162; next
assignment is `extent/sa/aruneya-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Āruṇeya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/aruneya-upanishad`.
The [evidence report](source-checks/2026-12-27-aruneya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 37759):
pūrṇam prelude and śānti, verse 1 (Āruṇi going to
Prajāpati's world asking how to renounce all works),
five numbered verses in sequence, and the terminal verse
5 with the pūrṇam prelude and `॥ इति आरुणेयॊऽपनिषत्समाप्ता
॥`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 163 → 161; next
assignment is `extent/sa/taittiriya-brahmana` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/taittiriya-brahmana`.
The [evidence report](source-checks/2026-12-27-taittiriya-brahmana-extent-sa.md)
verifies both witnesses partial: the Wikisource body spans
only 1.1.1.1 through 3.12.9.8 (kāṇḍas 1–3), and the IA
print scan has 330 OBJECTs (0–329) opening with the title
and the `ब्रह्म संघत्तं तन्मे जिन्वतम्` invocation and
ending mid-sequence at OBJECT 329 with a garbled OCR
footer and no legible terminal colophon. No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 163 → 160; next assignment is
`extent/en/garbha-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Garbha Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/garbha-upanishad`.
The [evidence report](source-checks/2026-12-27-garbha-upanishad-extent.md)
verifies the Garbha section in the local Aiyar 1914 DJVU
text: listed 16th in the contents (Kṛṣṇa-Yajurveda),
opening "Om. The body is composed of the five
(elements)…", running through the five elements, sense
organs, embryo, body-as-sacrifice, nadis and food
division, and closing "Thus ends the moksha-sastra of
Pippalada— thus ends the moksha-sastra of Pippalada.
Thus ends the Upanishad" before Tarasāra follows. No
omissions or duplicates were found, and no register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 164 → 159; next assignment is
`extent/sa/garbha-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Garbha Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/garbha-upanishad`.
The [evidence report](source-checks/2026-12-27-garbha-upanishad-extent-sa.md)
verifies the local GRETIL TEI: title `Garbhopaniṣat`,
verse 1 (`oṃ pañcātmakaṃ pañcasu vartamānaṃ…`), 12
`GarUp_` markers in sequence covering the five-element
and seven-dhātu explanations, embryo development, the
womb hymn (verses 5–10), the yonidvāra passage (11) and
the terminal three-fires exposition (12). No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 160 → 158; next assignment
is `extent/sa/tandya-brahmana` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Tāṇḍya Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/tandya-brahmana`.
The [evidence report](source-checks/2026-12-27-tandya-brahmana-extent-sa.md)
verifies the local GRETIL Pañcaviṃśa TEI: 3,564 `PB`
reference markers (3,546 distinct) in order, from
`PB 1.1.1` (`oṃ mahan me voco bhargo me voco…`) through
`PB 25.18.6`, with all 25 chapters present. Repeated
labels are preserved with occurrence IDs as registered.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 159 → 157; next
assignment is `extent/en/narayana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nārāyaṇa Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/narayana-upanishad`.
The [evidence report](source-checks/2026-12-27-narayana-upanishad-extent.md)
verifies the Nārāyaṇa section in the local Aiyar 1914 DJVU
text: listed 18th in the contents (Kṛṣṇa-Yajurveda),
opening "Om. Then Narayana, the supreme Purusha desired…",
running through Brahmā, Rudra, Indra, Prajāpati emanations,
the Aṣṭākṣara mantra and the japa discussion, and closing
"That he is at once released from all bondage is the
Upanishad" before Bhikṣuka follows. No omissions or
duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 156; next assignment is
`extent/sa/chandogya-brahmana` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Chāndogya Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/chandogya-brahmana`.
The [evidence report](source-checks/2026-12-27-chandogya-brahmana-extent-sa.md)
verifies the local scan (39 OBJECTs): OBJECT 0 opens with
the Chāndogya Brāhmaṇa title and the Savitṛ invocation,
all 38 body OBJECTs (0–37) carry OCR text ending at
OBJECT 37 with the second-part marker (`द्वितीयो भागः 38
(३८)`), and OBJECT 38 is a degraded OCR tail with no
readable Sanskrit. No terminal colophon is legible; the
witness is partial (a ten-chapter work). No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 155; next assignment is
`extent/sa/narayana-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nārāyaṇa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/narayana-upanishad`.
The [evidence report](source-checks/2026-12-27-narayana-upanishad-extent-sa.md)
verifies the scoped heading-18 section in the 120-text
compilation (revid 142388): opening `ॐ अथ पुरुषो ह वै
नारायणोऽकामयत प्रजाः सृजेयेति ॥`, emanation verses
through terminal verse 5 (`नारायणसायुज्यमवाप्नोति ॥५॥`),
and the closing `॥ इति नारायणाथर्वशिरौपनिषत्समाप्ता
॥१८॥` before heading 19 (Mahānārāyaṇa). Only the
heading-18 span is assigned. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 154; next assignment is
`extent/en/paramahamsa-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Paramahaṃsa Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/paramahamsa-upanishad`.
The [evidence report](source-checks/2026-12-27-paramahamsa-upanishad-extent.md)
verifies the embedded quotation series in Dvivedi 1897:
printed p. 164, Chapter V (Renunciation-of-the-accomplished)
announcing the plan to quote the Paramahamsopanishad,
opening with Nārada's question ("which is the path of
those ascetics who are Parama-hamsa's? what is their
condition?"), running continuously through pp. 164–190,
and closing on p. 190 with the condition question
answered, followed by "End of 'The Path of Liberation
in this life.'" on p. 191. Adjacent secondary quotations
are excluded from Paramahaṃsa rows as registered. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 170 → 153; next
assignment is `extent/sa/jaiminiya-brahmana` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Jaiminīya Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/jaiminiya-brahmana`.
The [evidence report](source-checks/2026-12-27-jaiminiya-brahmana-extent-sa.md)
verifies all 121 linked index targets in the local JSON:
kāṇḍa 1 (kaṇḍikās 1–364), kāṇḍa 2 (1–442) and kāṇḍa 3
(1–386) in ten-kaṇḍikā blocks, first page kāṇḍa 1/००१-०१०
and last page kāṇḍa ३/३८१-३८६ closing at 3.386 with the
transcription date stamp. Only kāṇḍas 1–3 are captured —
a partial witness. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 152; next assignment is
`extent/sa/paramahamsa-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Paramahaṃsa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/paramahamsa-upanishad`.
The [evidence report](source-checks/2026-12-27-paramahamsa-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 37944):
pūrṇam prelude and śānti, opening `अथ योगिनां
परमहंसानां कोऽयं मार्नस्तेषं का स्थितिरिति नारदो
भगवन्तमुपगत्योवाच`, four numbered verses, and the
terminal verse 4 with the pūrṇam prelude and `॥ इति
श्रीपरमहंसोपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 151; next assignment is
`extent/en/amrtabindu-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Amṛtabindu Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/amrtabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-amrtabindu-upanishad-extent.md)
verifies the Amṛtabindu section in the local Aiyar 1914
DJVU text: listed 6th in the contents (Kṛṣṇa-Yajurveda),
opening "Om. Manas (mind) is said to be of two kinds, the
pure and the impure…", running through the pure and
impure mind, wisdom and dhyāna without svara, Sabdabrahman
and Parabrahman, and closing "That Vasudeva is Myself.
Such is the Upanishad. Om-Tat-Sat." before Ātmabodha
follows. No omissions or duplicates were found, and no
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 150; next
assignment is `extent/sa/amrtabindu-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Amṛtabindu Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/amrtabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-amrtabindu-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 408674):
praśasti and śānti, `हरिः ॐ ॥ मनो हि द्विविधं
प्रोक्तं…` (manas of two kinds), 22 numbered verses, and
the terminal verse 22 (`सर्वानुग्राहकत्वेन तदस्म्यहं
वासुदेवः ॥ 22॥`) with the praśasti and `॥ इत्यथर्ववेदेऽमृत्बिन्दूपनिषत्समाप्ता
॥`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`;
the task moves to review). The ready list fell 171 → 149;
next assignment is `extent/sa/gopatha-brahmana` (priority
40). Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Gopatha Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/gopatha-brahmana`.
The [evidence report](source-checks/2026-12-27-gopatha-brahmana-extent-sa.md)
verifies the local GRETIL TEI: opening `GBr_0.0.0a` (`oṃ
namo 'tharvavedāya namaḥ`) and `GBr_1,1.1a`, both
divisions (1 = pūrva, 2 = uttara) with all six
prapāṭhakas each (5,241 `GBr_` markers), and the closing
colophons for the sixth prapāṭhaka of the Uttararāma
half and `ity atharvavedabrāhmaṇapūrvottaraṃ samāptam`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 148; next
assignment is `extent/en/aitareya-aranyaka` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Aitareya Āraṇyaka — English extent audit (submitted)

Ran the next ready assignment, `extent/en/aitareya-aranyaka`.
The [evidence report](source-checks/2026-12-27-aitareya-aranyaka-extent.md)
verifies the Keith 1909 English section from the local
DJVU XML (0-based OBJECT indices): OBJECT 171 opens the
translation (Āraṇyaka I, Adhyāya 1, "Now begins the
Mahāvrata rite…"), the body runs printed pp. 161–304,
OBJECT 314 is the last body page (p. 304), and OBJECT 315
is the Śāṅkhāyana appendix. Book IV is translated
(p. 261 Mahānāmnī verses). Three commentary-only pages
(258–260) are excluded from the body count as registered.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 147; next
assignment is `extent/en/amrtanada-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Amṛtanāda Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/amrtanada-upanishad`.
The [evidence report](source-checks/2026-12-27-amrtanada-upanishad-extent.md)
verifies the Amṛtanāda section in the local Aiyar 1914 DJVU
text: listed 26th in the contents (Kṛṣṇa-Yajurveda),
opening "The wise, having studied the Śāstras and
reflected on them again and again and having come to know
Brahmā, should abandon them all like a firebrand…",
running through the six parts of yoga, the five prāṇas
and their colours, and closing "That man is never reborn
wherever he may die, whose breath goes out of the head…"
before Varāha follows. No omissions or duplicates were
found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 146; next assignment is
`extent/sa/aitareya-aranyaka` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Aitareya Āraṇyaka — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/aitareya-aranyaka`.
The [evidence report](source-checks/2026-12-27-aitareya-aranyaka-extent-sa.md)
verifies the local Wikisource page (revid 415855): a
five-āraṇyaka navigation index plus the whole body,
opening `भूमिमुपस्पृशेदग्न इळा नम इळा नम ऋषिभ्यो
मन्त्रकृद्भ्यो…`, and closing with the uttarasaṃti and
`इति वह्वृचब्राह्मणारण्यककाण्डे पञ्चममारण्यकं समाप्तम्
॥ ५ ॥` plus the Ānandāśrama OCR credit. The embedded
Aitareya Upaniṣad remains part of the parent witness. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 145; next
assignment is `extent/sa/amrtanada-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Amṛtanāda Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/amrtanada-upanishad`.
The [evidence report](source-checks/2026-12-27-amrtanada-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 230001):
invocation and śānti, verse 1 (`शास्त्राण्यधीत्य
मेधावी अभ्यस्य च पुनः पुनः…`), 39 numbered verses, and
the terminal verse 39 (`यस्येदं मण्डलं भित्वा मारुतो
याति मूर्धनि… इत्युपनिषत् ॥ ३९ ॥`) with the invocation
and `::॥ इति अमृतनादोपनिषत्समाप्ता ॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 144; next assignment is
`extent/en/atharvasiras-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Atharvaśiras Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/atharvasiras-upanishad`.
The [evidence report](source-checks/2026-12-27-atharvasiras-upanishad-extent.md)
verifies the Atharvaśiras section in the local Siddhānta
Dīpikā Vol. XII DJVU text: heading "ATHARVASIRA
UPAMSHAT", verse 1 (the Devas resorted to Kailāsa and
addressed Rudra "who are you?"), the full dialogue
through verse 79, and the terminal "79. Om! Truth. Thus
ends the Upanishat. R. AS." before the Turiya article
follows. The section is distinct from the neighbouring
Atharvaśikha section. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 143; next assignment is
`extent/en/sankhayana-aranyaka` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śāṅkhāyana Āraṇyaka — English extent audit (submitted)

Ran the next ready assignment, `extent/en/sankhayana-aranyaka`.
The [evidence report](source-checks/2026-12-27-sankhayana-aranyaka-extent.md)
verifies the Keith 1908 translation from the local DJVU
XML (0-based OBJECT indices): OBJECT 20 opens Adhyāya I
("Prajāpati is the year; the Mahāvrata is his body…"),
OBJECT 91 is printed p. 72 (the terminal tradition
list), and OBJECT 92 begins the separate Mahāvrata
appendix (printed p. 73). The translation including
footnotes covers printed pp. 1–72 as registered. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 142; next
assignment is `extent/sa/atharvasiras-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Atharvaśiras Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/atharvasiras-upanishad`. The
[evidence report](source-checks/2026-12-27-atharvasiras-upanishad-extent-sa.md)
verifies the local GRETIL Śira-upaniṣad TEI: 45 units
`SirUp_1`–`SirUp_45` in order (42 `<p>` blocks and 3
`<lg>` blocks: 37, 38, 42), opening with the Devas
addressing Rudra and closing at `SirUp_45` (`ya idam
atharvaśiro brāhmaṇo 'dhīte…`). An initial `<p>`-only
count understated the extent; corrected by this audit.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 141; next
assignment is `extent/sa/sankhayana-aranyaka` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śāṅkhāyana Āraṇyaka — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sankhayana-aranyaka`.
The [evidence report](source-checks/2026-12-27-sankhayana-aranyaka-extent-sa.md)
verifies the local GRETIL TEI: 15 chapter divs `ŚĀ 1,1`
(`prajāpatir vai saṃvatsaraḥ…`) through `ŚĀ 15,1`
(`atha vaṃśaḥ…`), 173 `<p>` blocks, chapters 3–6
cross-referencing Kauṣītaki Upaniṣad 1–4 as registered.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 140; next
assignment is `extent/en/atharvasikha-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Atharvaśikhā Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/atharvasikha-upanishad`.
The [evidence report](source-checks/2026-12-27-atharvasikha-upanishad-extent.md)
verifies the Atharvaśikhā section in the local Siddhānta
Dīpikā Vol. XII DJVU text: heading "ATHARVA
SIKHOPANISHT", verse 1 (Pippalāda, Angiras and
Sanatkumāra addressing Atharvan: what is that
meditation?), the full dialogue through verse 41, and the
terminal "41 Om, Truth. Thus ends the Upanishat. R. AS."
before the next article follows. The section is distinct
from the neighbouring Atharvaśiras section. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 139; next assignment
is `extent/sa/atharvasikha-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Atharvaśikhā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/atharvasikha-upanishad`.
The [evidence report](source-checks/2026-12-27-atharvasikha-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 230009):
opening śloka `ओङ्कारार्थतया भातं तुर्योङ्काराग्रभासुरम्…`,
praśasti, three numbered verses, and the terminal verse 3
with the praśasti, śānti and `॥ इति अथर्ववेदीय
अथर्वशिखोपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 138; next assignment is
`extent/sa/taittiriya-aranyaka` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Taittirīya Āraṇyaka — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/taittiriya-aranyaka`.
The [evidence report](source-checks/2026-12-27-taittiriya-aranyaka-extent-sa.md)
verifies all ten prapāṭhaka pages in the local JSON:
prapāṭhakas 1, 2, 5, 6, 7, 8 and 10 in the children-batch
files, plus prapāṭhaka 3 (child-003, ending `इति
कृष्णयजुर्वेदीयतैत्तिरीयारण्यके तृतीयः प्रपाठकः समाप्तः
॥ ३ ॥`) and prapāṭhaka 4 (child-004, ending 4.42);
prapāṭhaka 1 opens with the praśasti and prapāṭhaka 10
links to the Mahānārāyaṇa, preserved separately (ending
`इति महानारायणोपनिषत्समाप्ता ॥`). No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 137; next assignment is
`extent/en/jaiminiya-upanishad-brahmana` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Jaiminīya Upaniṣad Brāhmaṇa — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/jaiminiya-upanishad-brahmana`. The
[evidence report](source-checks/2026-12-27-jaiminiya-upanishad-brahmana-extent.md)
verifies the Oertel 1896 article from the local DJVU XML
(183 OBJECTs): OBJECT 1 is the article title, OBJECT 3 is
printed p. 81 opening `Jaiminīya-Upaniṣad-Brāhmaṇam.
I. 1. 1.`, OBJECT 147 is printed p. 225 (IV. 28. 1, the
final body page), and OBJECT 148 is printed p. 226 opening
the separate NOTES section. The 183 objects comprise one
modern rights cover and the complete 182-page historical
article. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 136; next
assignment is `extent/en/maitri-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maitrī Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/maitri-upanishad`.
The [evidence report](source-checks/2026-12-27-maitri-upanishad-extent.md)
verifies the Maitrī section in the local Hume 1921 DJVU
text: First Prapāṭhaka with verse 1 ("That which for the
ancients was [merely] a building up [of sacrificial
fires] was, verily, a sacrifice to Brahmā"), all six
adhyāyas in sequence (running headers 1.4–6.26), and the
terminal verse 6.29 ("O king, did the sons of Prajāpati
ascend the path of Brahmā? … this profoundest mystery one
should not mention…") on printed p. 441. No omissions,
duplicates, or other-language renderings were found, and
no register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 135; next
assignment is `extent/sa/jaiminiya-upanishad-brahmana`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Jaiminīya Upaniṣad Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/jaiminiya-upanishad-brahmana`. The
[evidence report](source-checks/2026-12-27-jaiminiya-upanishad-brahmana-extent-sa.md)
verifies the local Sanskrit Library token witness: 3,161
SLP1 token lines, opening `prajāpatiḥ va idam trayeṇa
vedena ājayad…` (1.1.1), partitioned into 42 anuvāka
groups by closing formulas, and the terminal line `city
upaniṣadbrāhmaṇaṃ samāptam` (the Upaniṣad Brāhmaṇa is
complete). The embedded Kena Upaniṣad is counted within
the work. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 134; next assignment is
`extent/sa/maitri-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maitrī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/maitri-upanishad`.
The [evidence report](source-checks/2026-12-27-maitri-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 398073):
opening `॥ अथ मैत्रायण्युपनिषत् ॥` with the pūrṇam
prelude, three successive versions of a seven-prapāṭhaka
text kept as separate source occurrences, and the terminal
`॥ ७.११॥ इति सप्तमः प्रपाठकः ॥ … इति
मैत्रायण्युपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 133; next assignment is
`extent/en/kausitaki-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kauṣītaki Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/kausitaki-upanishad`.
The [evidence report](source-checks/2026-12-27-kausitaki-upanishad-extent.md)
verifies the Kauṣītaki section in the local Hume 1921 DJVU
text: First Adhyāya with verse 1 (Citra Gangyāyani choosing
Āruṇi and dispatching Svetaketu), all adhyāyas in sequence
(running headers 1.2–4.20), and the terminal verse 20
("Then he becomes unitary in this Prana… he who knows this,
yea, he who knows this!") on printed p. 334, after which
Kena follows. No omissions, duplicates, or other-language
renderings were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 132; next assignment is
`extent/sa/kausitaki-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kauṣītaki Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kausitaki-upanishad`.
The [evidence report](source-checks/2026-12-27-kausitaki-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 155878):
opening `॥ कौषीतकिब्राह्मणोपनिषत् ॥` with the invocation
(`ॐ वाङ्मे मनसि प्रतिष्ठिता…`), प्रथमोऽध्यायः (Citra
Gangyāyani choosing Āruṇi), all three adhyāyas in
sequence, and the terminal verse 20 with the invocation
and `::॥ इति कौषीतकिब्राह्मणोपनिषत्समाप्ता ॥`. Distinct
from the separately acquired Kauṣītaki Brāhmaṇa. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 131; next
assignment is `extent/en/brhajjabala-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bṛhajjābāla Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/brhajjabala-upanishad`.
The [evidence report](source-checks/2026-12-27-brhajjabala-upanishad-extent.md)
verifies the combined Vol. XII–XIII witness from the local
DJVU XML/text: Vol. XII OBJECT 529 (printed p. 519) ends
mid-sentence and OBJECT 530 is printed p. 522 ("THE TEN
IDYLLS… Continued from page 516 of Vol. X"), confirming
printed pp. 520–521 are missing; Vol. XIII resumes at the
Eighth Brāhmaṇa (Bhūṣuṇḍa asking the result of studying
the Brihat Jabala) and closes at verse 11 ("Om, Truth.
Thus ends the Upanishat. K. A. SASTRY."). No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 171 → 130; next assignment is
`extent/sa/brhajjabala-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bṛhajjābāla Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/brhajjabala-upanishad`.
The [evidence report](source-checks/2026-12-27-brhajjabala-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 321619):
opening shloka `यज्ज्ञानाग्निः स्वातिरिक्तभ्रमं भस्म
करोति तत्…` plus praśasti, the full text through all
eight brāhmaṇas, and the closing praśasti, śānti and
`इत्यथर्ववेदीय बृहज्जाबालोपनिषत्समाप्ता ॥`. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 129; next assignment
is `extent/sa/nrsimhatapani-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nṛsiṃhatāpanī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/nrsimhatapani-upanishad`. The
[evidence report](source-checks/2026-12-27-nrsimhatapani-upanishad-extent-sa.md)
verifies both divisions complete: the Pūrva (oldid 369108)
opens with the praśasti and śānti and closes `॥ इति
नृसिंहपूर्वतापिन्युपनिषत्समाप्ता ॥`; the Uttara (oldid
369115) opens with the `नृसिंहोत्तरतापिन्यां तुर्यतुर्यात्मकं
महः` śloka and the devas asking Prajāpati, and closes
`इति नृसिंहोत्तरतापिन्युपनिषत्समाप्ता॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 128; next assignment is
`extent/en/kalagnirudra-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kālāgnirudra Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/kalagnirudra-upanishad`.
The [evidence report](source-checks/2026-12-27-kalagnirudra-upanishad-extent.md)
verifies the Kālāgnirudra section in the local Siddhānta
Dīpikā Vol. XII DJVU text: listed 5th in the contents
(R. A. Sastry, p. 5), opening with the Rishi
(Sāmvartaka Agni), metre (Anuṣṭubh) and presiding Deity
(Śrī Kālāgnirudra) header and verse 2 (Sanatkumāra
addressing Lord Kalagni-rudra on Tripundra), running
through 17 numbered verses, and closing "17. Om.*
Truth (Satyam). Thus ends the Upanishat. R. A. SASTRI."
No omissions or duplicates were found, and no register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 127; next assignment
is `extent/sa/kalagnirudra-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kālāgnirudra Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kalagnirudra-upanishad`.
The [evidence report](source-checks/2026-12-27-kalagnirudra-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 58155):
invocation and śānti, verse 1 (Sāmvartaka Agni,
Anuṣṭubh, Śrī Kālāgnirudra, bhasma tripuṇḍra viniyoga),
ten numbered verses, and the terminal verse 10 with the
invocation and `॥ इति कालाग्निरुद्रोपनिषत्समाप्ता ॥`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 126; next
assignment is `extent/en/maitreyi-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maitreyī Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/maitreyi-upanishad`.
The [evidence report](source-checks/2026-12-27-maitreyi-upanishad-extent.md)
verifies the Aiyar section identified with Maitreyī (printed
pp. 24–30): heading "MAITREYA-UPANISHAD OF SAMAVEDA",
opening with the Bṛhadratha tale, closing "hears (this)
once becomes himself Brahman, yea, he becomes himself
Brahman. Thus is the Upanishad." The identification rests
on the three-chapter structure and closing statement
recorded in `data/english-witnesses.json`, not on the
shared Bṛhadratha opening alone; it remains an argued
project decision. An initial correction attempt (removing
the coverage claim) broke the build invariant and was
reverted; no register edit was made. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 125; next
assignment is `extent/sa/maitreyi-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maitreyī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/maitreyi-upanishad`.
The [evidence report](source-checks/2026-12-27-maitreyi-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 65653):
opening shloka `श्रुत्याचार्योपदेशेन मुनयो यत्पदं
ययुः…` plus pūrṇam prelude, three adhyāyas in sequence,
and the terminal third adhyāya with the pūrṇam prelude
and `॥ इति मैत्रेय्युपनिषत्समाप्ता ॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 124; next assignment is
`extent/en/subala-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Subāla Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/subala-upanishad`.
The [evidence report](source-checks/2026-12-27-subala-upanishad-extent.md)
verifies the Subāla section in the local Aiyar 1914 DJVU
text: listed 11th in the contents (Śukla-Yajurveda),
opening with Rāikva asking "What was at first?" (neither
Sat nor asat nor Sat-asat…), running through all sixteen
Kañca divisions including the Nārāyaṇa identifications and
the Vijñāna-ghaṇa burning sequence, and closing at Kañca
XVI ("Thus is the exposition of Nirvana; thus is the
exposition of the Vedas") before Tejobindu follows. No
omissions or duplicates were found, and no register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 123; next assignment is
`extent/sa/subala-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Subāla Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/subala-upanishad`.
The [evidence report](source-checks/2026-12-27-subala-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 334288):
pūrṇam prelude and śānti, `॥ प्रथमः खण्डः ॥` with verse 1
(`तदाहुः किं तदासीत… न सन्नासन्न सदसदिति ॥ १ ॥`), the
full text through the sixteen khaṇḍas, and the terminal
verse 1 (`यस्य देवे परा भक्तिर्यथा देवे तथा गुरौ…`)
with the pūrṇam prelude and `॥ इति
सुबालोपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 122; next assignment is
`extent/sa/ksurika-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kṣurikā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/ksurika-upanishad`.
The [evidence report](source-checks/2026-12-27-ksurika-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 58161):
invocation and śānti, verse 1 (`ॐ क्षुरिकां सम्प्रवक्ष्यामि
धारणां योगसिद्धये…`), 25 numbered verses, and the terminal
verse 25 (`अमृतत्वं समाप्नोति यदा कामात्स मुच्यते…`) with
the invocation and `॥ इति क्षुरिकोपनुषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 171 → 121; next assignment is
`extent/en/mantrika-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Mantrikā Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/mantrika-upanishad`.
The [evidence report](source-checks/2026-12-27-mantrika-upanishad-extent.md)
verifies the Schrader 1907 specimen in the local DJVU text:
heading "A SPECIMEN OF OUR FORTHCOMING UPANISHAD EDITION.
(THE BEGINNING OF C'OLIKA UPANISHAD, CALLED MANTRIKA IN
THE SOUTH)", two English verse blocks ending at the ruled
boundary before READINGS, then the READINGS and CRITICAL
NOTES apparatus. The witness is a two-verse partial
specimen by design, as registered. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 120; next assignment is
`extent/sa/mantrika-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Mantrikā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/mantrika-upanishad`.
The [evidence report](source-checks/2026-12-27-mantrika-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 58163):
opening shloka `स्वाविद्याद्वयतत्कार्यापह्नवज्ञानभासुरम्…`
plus pūrṇam prelude, verse 1 (`ॐ अष्टपादं शुचिं हंसं…`),
19 numbered verses, and the terminal verse 19 with the
pūrṇam prelude and `॥ इति मन्त्रिकोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 119; next
assignment is `extent/en/sarvasara-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sarvasāra Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/sarvasara-upanishad`.
The [evidence report](source-checks/2026-12-27-sarvasara-upanishad-extent.md)
verifies the Sarvasāra section in the local Aiyar 1914 DJVU
text: listed 2nd in the contents (Kṛṣṇa-Yajurveda), opening
with Aiyar's questions-first note and Q1 ("What is Bandha
(bondage)?"), running through the full catechism to Q12
("What is Maya?"), then Nirālamba follows. No omissions or
duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 118; next assignment is
`extent/sa/sarvasara-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sarvasāra Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sarvasara-upanishad`.
The [evidence report](source-checks/2026-12-27-sarvasara-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 58165):
invocation and śānti, verse 1 (`कथं बन्धः कथं मोक्षः
का विद्या काऽविद्येति…`), 21 numbered verses, and the
terminal verse 21 (`नाहं देहो जन्ममृत्यु कुतो मे…`) with
the invocation and `॥ इति सर्वसारॊपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 117; next
assignment is `extent/en/niralamba-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nirālamba Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/niralamba-upanishad`.
The [evidence report](source-checks/2026-12-27-niralamba-upanishad-extent.md)
verifies the Nirālamba section in the local Aiyar 1914 DJVU
text: listed 3rd in the contents (Śukla-Yajurveda), opening
"Harin-Om. I shall relate in the form of a catechism…",
running through all 41 numbered questions (Brahmā,
Īśvara, Jīva, Prakṛti, … Paramapada, Grahya, Agrahya,
Sannyāsin), and closing "Such is the Upanishad" before
Maitreya follows. No omissions or duplicates were found,
and no register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 116; next
assignment is `extent/sa/niralamba-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nirālamba Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/niralamba-upanishad`.
The [evidence report](source-checks/2026-12-27-niralamba-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 58167):
opening shloka `यत्रालम्बालम्बिभावो विद्यते न कदाचन…`
plus pūrṇam prelude, 40 numbered verses, and the terminal
verse 40 (`न स पुनरावर्तते… इत्युपनिषत् ॥ ४० ॥`) with
the pūrṇam prelude and `|| इति निरालम्बोपनिषत्समाप्ता ||`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 115; next
assignment is `extent/sa/sukarahasya-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śukarahasya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sukarahasya-upanishad`.
The [evidence report](source-checks/2026-12-27-sukarahasya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 338851):
invocation and śānti, verse 1 (`अथातो रहस्योपनिषदं
व्याख्यास्यामः ॥ १ ॥`), 53 numbered verses, and the
terminal verse 53 (`यो रहस्योपनिषदमधीते गुर्वनुग्रहात्…`)
with the invocation and `॥ इति शुकरहस्योपनिषत्समाप्ता ॥`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 114; next
assignment is `extent/en/vajrasucika-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vajrasūcikā Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/vajrasucika-upanishad`.
The [evidence report](source-checks/2026-12-27-vajrasucika-upanishad-extent.md)
verifies the Vajrasūcikā section in the local Aiyar 1914 DJVU
text: listed 14th in the contents (Sāmaveda), opening "I now
proceed to declare the vajrasūcikā—the weapon that is the
destroyer of ignorance…", running through the "what is the
brāhmaṇa?" sequence (jīva, body, class, jñāna, karma, doer of
dharma) to the conclusion that only the directly realised
Ātman is the brāhmaṇa, and closing "Thus is the Upanishad"
before Śarīraka follows. No omissions or duplicates were
found, and no register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 113; next
assignment is `extent/sa/vajrasucika-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vajrasūcikā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/vajrasucika-upanishad`.
The [evidence report](source-checks/2026-12-27-vajrasucika-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 398307):
pūrṇam prelude, verse 1 (`ॐ वज्रसूचीं प्रवक्ष्यामि
शास्त्रमज्ञानभेदनम्…`), the full "what is the
brāhmaṇa?" exposition, and the terminal pūrṇam prelude
with `॥ इति वज्रसूच्युपनिषत्समाप्ता ॥` plus the Śrīkṛṣṇa
dedication. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 112; next assignment is
`extent/en/tejobindu-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Tejobindu Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/tejobindu-upanishad`.
The [evidence report](source-checks/2026-12-27-tejobindu-upanishad-extent.md)
verifies the Tejobindu section in the local Aiyar 1914 DJVU
text: listed 12th in the contents (Kṛṣṇa-Yajurveda),
Chapter I opening with Param-Dhyāna upon Tejobindu (the
Ātman of the universe, seated in the heart), running
through all six chapters (Kumara–Śiva dialogue,
jīvanmukti/videhamukti), and closing at Chapter VI
("Thus ends the sixth chapter. Thus ends the
Upanishad") before Brahmopanishad follows. No omissions
or duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 111; next assignment is
`extent/sa/tejobindu-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Tejobindu Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/tejobindu-upanishad`.
The [evidence report](source-checks/2026-12-27-tejobindu-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 418579):
opening shloka `यत्र चिन्मात्रकलना यात्यपह्नवमञ्जसा…`
plus invocation and śānti, प्रथमॊऽध्यायः with verse 1,
six adhyāyas in sequence, and the terminal sixth adhyāya
with the invocation and `॥ इति तेजोबिन्दूपनिषत्समाप्ता ॥`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 110; next
assignment is `extent/en/nadabindu-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nādabindu Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/nadabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-nadabindu-upanishad-extent.md)
verifies the Nādabindu section in the local Aiyar 1914 DJVU
text: listed 29th in the contents (Rgveda), opening with
the syllable-bird exposition (A the right wing, U the left,
M the tail, ardhamatra the head), running through the
mātrās, Sahasrāra, ten kinds of Nada and the yogin's
absorption, and closing "Such is the Upanishad" before
Yogakundalinī follows. No omissions or duplicates were
found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 109; next assignment is
`extent/sa/nadabindu-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nādabindu Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/nadabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-nadabindu-upanishad-extent-sa.md)
verifies both witnesses internally complete with genuinely
different extents: GRETIL has 20 `<lg>` blocks (`NbiUp_1`
through `NbiUp_20`), and Wikisource has 56 numbered verses
(verse 1 `ॐ अकारो दक्षिणः पक्ष…` through verse 56 with
`॥ इति नादबिन्दूपनिषत्समाप्ता ॥`). The lengths must not
be equated, as registered. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 108; next assignment is
`extent/en/dhyanabindu-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Dhyānabindu Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/dhyanabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-dhyanabindu-upanishad-extent.md)
verifies the Dhyānabindu section in the local Aiyar 1914 DJVU
text: listed 24th in the contents (Sāmaveda), opening
immediately after Yogatattva's "Thus ends the Upanishad"
with the seed-letter/bindu discussion, running through the
lotus in the heart, the A/U/M/ardhamatra absorption, the
yoga bandhas and regional dhāraṇa practices, and closing
"Thus is the Upanishad" before Haṃsa follows. No omissions
or duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 107; next assignment is
`extent/sa/dhyanabindu-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Dhyānabindu Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/dhyanabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-dhyanabindu-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 330628):
invocation and śānti, verse 1 (`यदि शैलसमं पापं
विस्तीर्णं बहुयोजनम्… भिद्यते ध्यानयोगेन…`), 106
numbered verses, and the terminal verse 106 (`य एवं
वेद पुरुषः स कैवल्यं समश्नुत इत्युपनिषत् ॥ १०६ ॥`)
with the invocation and `॥ इति ध्यानबिन्दूपनिषत्समाप्ता
॥`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`;
the task moves to review). The ready list fell 171 → 106;
next assignment is `extent/sa/brahmavidya-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Brahmavidyā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/brahmavidya-upanishad`.
The [evidence report](source-checks/2026-12-27-brahmavidya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 58182):
invocation and śānti, verse 1 (`प्रसादाद्ब्रह्मणस्तस्य
विष्णोरद्भुतकर्मणः…`), 110 numbered verses, and the
terminal verse 110 (`सर्वाधिष्ठानसन्मात्रः
स्वात्मबन्धहरोऽस्म्यहम्…`) with the invocation and
`।।इति ब्रह्मविद्योपनिषत्समाप्ता ।।`. No register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 105; next assignment is
`extent/en/yogatattva-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Yogatattva Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/yogatattva-upanishad`.
The [evidence report](source-checks/2026-12-27-yogatattva-upanishad-extent.md)
verifies the Yogatattva section in the local Aiyar 1914 DJVU
text: listed 23rd in the contents (Kṛṣṇa-Yajurveda),
opening "I shall now describe yoga-tattva (yoga-truth) for
the benefit of yogins…", running through the eight
subservients, the bandhas (khechari, jalandhara, uddiyana,
yonibandha, mahābandha, vajroli) and regional dhāraṇā
practices, and closing with the lotus-in-the-heart
discussion before Dhyānabindu follows. No omissions or
duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 104; next assignment is
`extent/sa/yogatattva-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Yogatattva Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/yogatattva-upanishad`.
The [evidence report](source-checks/2026-12-27-yogatattva-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 404678):
invocation and śānti, verse 1 (`योगतत्त्वं प्रवक्ष्यामि
योगिनां हितकाम्यया…`), 143 numbered verses, and the
terminal verse 143 (`निश्चितं त्वात्ममात्रेण
अवशिष्टं योगसेवयेत्युपनिषत् ॥ १४३ ॥`) with the
invocation and `::: '''॥ इति योगतत्त्वोपनिषत् समाप्ता
॥'''`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 103; next
assignment is `extent/en/atmabodha-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Ātmabodha Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/atmabodha-upanishad`.
The [evidence report](source-checks/2026-12-27-atmabodha-upanishad-extent.md)
verifies the Ātmabodha section in the local Aiyar 1914 DJVU
text: listed 7th in the contents (Rgveda), opening with
prostrations to Nārāyaṇa wearing conch, discus, and mace,
running through the heart-Kamala and Brahmanya (Devakī's
son, Madhusūdana, Puṇḍarīkākṣa, Acyuta), and closing with
the recitation fruit before Skanda follows. No omissions or
duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 102; next assignment is
`extent/sa/atmabodha-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Ātmabodha Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/atmabodha-upanishad`.
The [evidence report](source-checks/2026-12-27-atmabodha-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 230213):
opening shloka `श्रीमन्नारायणाकारमष्टाक्षरमहाशयम्…` plus
invocation, प्रथमोऽद्यायः with verse 1, 31 numbered
verses, and the terminal verse 31 (`आनन्दत्वान्न मे
दुःखम… इत्युपनिषत् ॥ ३१॥`) with the invocation and
`'''इति आत्मबोधोपनिषत्समाप्ता'''`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 101; next assignment is
`extent/en/naradaparivrajaka-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nārada-parivrājaka Upaniṣad — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/naradaparivrajaka-upanishad`. The
[evidence report](source-checks/2026-12-27-naradaparivrajaka-upanishad-extent.md)
verifies the Nārada-parivrājaka section in the local Aiyar
1914 DJVU text: listed 21st in the contents
(Atharvanaveda), opening with Nārada roaming all worlds
and observing the Naimiṣa forest, running through
Śaunaka and others' twelve-year study, the five ascetic
kinds, the yoga instructions and the closing Brahmā
discussion, and closing "Thus is the Upanishad" before
Sandilya follows. No omissions or duplicates were found,
and no register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 100; next
assignment is `extent/sa/naradaparivrajaka-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Nārada-parivrājaka Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/naradaparivrajaka-upanishad`. The
[evidence report](source-checks/2026-12-27-naradaparivrajaka-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 316012):
opening shloka `पारिव्राज्यधर्मपूगालङ्कारा
यत्प्रबोधतः…` plus praśasti, nine upadeśas in sequence,
and the terminal ninth upadeśa (`इति नवमोपदेशः ॥ ९॥`)
with the praśasti and `॥ इति
नारदपरिव्राजकोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 99; next assignment is
`extent/sa/trisikhibrahmana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Triśikhi-brāhmaṇa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/trisikhibrahmana-upanishad`. The
[evidence report](source-checks/2026-12-27-trisikhibrahmana-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 404681):
pūrṇam prelude and śānti, `॥ ब्राह्मणम् - १॥` with
verse 1 (Triśikhi Brāhmaṇa going to the Āditya world
asking about body, soul, cause and ātman), 165 numbered
verses, and the terminal verse 165 with the pūrṇam
prelude and `इति त्रिशिखिब्राह्मणोपनिषत्समाप्ता`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 98; next
assignment is `extent/sa/sita-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sītā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sita-upanishad`.
The [evidence report](source-checks/2026-12-27-sita-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 330475):
praśasti and śānti, verse 1 (`देवाह वै प्रजापतिमब्रुवन्का
सीता किं रूपमिति ॥१॥`), the full devas–Prajāpati
dialogue, and the terminal praśasti, śānti and
`==इति सीतोपनिषत्समाप्ता==`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 97; next assignment is
`extent/en/yogacudamani-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Yogacūḍāmaṇi Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/yogacudamani-upanishad`.
The [evidence report](source-checks/2026-12-27-yogacudamani-upanishad-extent.md)
verifies the Yogacūḍāmaṇi section in the local Theosophist
July 1891 DJVU text: heading "YOGA-CHUDAMANI UPANISHAD OF
SAMA VEDA. (Translated by two Members of Kumbakonam T. S.)",
opening "NOW proceed to describe for the benefit of the
Yogis Yoga-Chudamani which gives the Siddhi of
emancipation…", the full chakra exposition through the
prāṇāyāma discussion, and the terminal "Thus is the
Upanishad" (OCR: "Tuus 1s tHE Upanishad") before the next
article follows. No omissions or duplicates were found,
and no register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 96; next
assignment is `extent/sa/yogacudamani-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Yogacūḍāmaṇi Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/yogacudamani-upanishad`.
The [evidence report](source-checks/2026-12-27-yogacudamani-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 404679):
pūrṇam prelude and śānti, opening `योगचूडामणिं वक्ष्ये
योगिनां हितकाम्यया…`, 121 numbered verses, and the
terminal verse 121 with the pūrṇam prelude and
`'''इति योगचूडामण्युपनिषत्समाप्ता'''`. No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 95; next assignment is
`extent/sa/nirvana-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Nirvāṇa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/nirvana-upanishad`.
The [evidence report](source-checks/2026-12-27-nirvana-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 58194):
opening shloka `निर्वाणोपनिषद्वेद्यं निर्वाणानन्दतुन्दिलम्…`
plus invocation and śānti, the full text through the
terminal verse 61 (`एतन्निर्वाणदर्शनं । शिष्यं पुत्रं
विना न देयमित्युपनिषत् ॥६१॥`) with the invocation and
`::इति निर्वाणोपनिषत्समाप्ता ।`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 94; next assignment is
`extent/en/mandalabrahmana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maṇḍala-brāhmaṇa Upaniṣad — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/mandalabrahmana-upanishad`. The
[evidence report](source-checks/2026-12-27-mandalabrahmana-upanishad-extent.md)
verifies the Maṇḍalabrāhmaṇa section in the local Aiyar
1914 DJVU text: listed 28th in the contents
(Śukla-Yajurveda), opening with Yājñavalkya going to
Ādityaloka and asking the Purusha to describe the
Ātma-tattva, running through all five Brāhmaṇas
(eight subservients, kumbhaka practices, regional
dhāraṇā), and closing "Thus ends the fifth Brahmana"
before Nādabindu follows. No omissions or duplicates
were found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 93; next assignment is
`extent/sa/mandalabrahmana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Maṇḍala-brāhmaṇa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/mandalabrahmana-upanishad`. The
[evidence report](source-checks/2026-12-27-mandalabrahmana-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 415193):
pūrṇam prelude and śānti, `॥प्रथमं ब्राह्मणम्॥` with
verse 1.1 (Yājñavalkya going to the Āditya world asking
for the Ātma-tattva), the full exposition through the
five brāhmaṇas, and the closing `इति
मण्डलब्राह्मणोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 92; next assignment is
`extent/en/daksinamurti-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Dakṣiṇāmūrti Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/daksinamurti-upanishad`.
The [evidence report](source-checks/2026-12-27-daksinamurti-upanishad-extent.md)
verifies the Mahadeva 1920 appendix from the local DJVU text:
contents lists "iii. Dakshinamurti- Upanishad. pp. 210",
the appendix body follows the introduction, and printed
p. 217 explicitly withholds five mantras of 24, 9, 18, 12
and 32 syllables with the numbered contemplation
descriptions, continuing past p. 218. The main text
(pp. 1–189) is not Dakṣiṇāmūrti material. No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 91; next assignment is
`extent/sa/daksinamurti-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Dakṣiṇāmūrti Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/daksinamurti-upanishad`.
The [evidence report](source-checks/2026-12-27-daksinamurti-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 232150):
invocation and śānti, verse 1 (Brahmāvarta,
Mahābhāṇḍīra-vṛkṣa-mūla, the great ṛṣis asking
Markaṇḍeya how he lives long and experiences bliss),
the full Dakṣiṇāmūrti teaching, and the closing śānti.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 90; next
assignment is `extent/en/sarabha-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śarabha Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/sarabha-upanishad`.
The [evidence report](source-checks/2026-12-27-sarabha-upanishad-extent.md)
verifies the Śarabha section in the local Siddhānta Dīpikā
Vol. XIII DJVU text: heading "SARABHA UPANISHAT", verse 1
(Paippalada addressing Brahmā: "Amongst Brahmā, Viṣṇu and
Rudra, O Lord, who is to be more meditated upon?"), the full
dialogue through 36 numbered verses including the Śarabha
form killing Nṛsiṃha, and the terminal "Thus says the Lord
Brahmā. Thus ends the Upanishat. R. A. SASTRY." before the
Poetry of St. Appar article follows. No omissions or
duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 89; next assignment is
`extent/sa/sarabha-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śarabha Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sarabha-upanishad`.
The [evidence report](source-checks/2026-12-27-sarabha-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 400744):
opening shloka `सर्वं सन्त्यज्य मुनयो यद्भजन्त्यात्मरूपतः…`
plus praśasti, the Paippalāda–Brahmā dialogue through the
Śarabha form killing Nṛsiṃha, and the terminal praśasti,
śānti and `इति शरभोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 88; next assignment is
`extent/en/skanda-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Skanda Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/skanda-upanishad`.
The [evidence report](source-checks/2026-12-27-skanda-upanishad-extent.md)
verifies the Skanda section in the local Aiyar 1914 DJVU
text: listed 8th in the contents (Kṛṣṇa-Yajurveda),
opening "Om. O Mahadeva (Lord of Devas), I am
indestructible through a small portion of Thy grace…",
running through the Achyuta/Jñāna discussion and the
Jīva–Śiva identity, and closing with the heart-of-Viṣṇu-
is-Śiva discussion before Paingala follows. No omissions
or duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 87; next assignment is
`extent/sa/skanda-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Skanda Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/skanda-upanishad`.
The [evidence report](source-checks/2026-12-27-skanda-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100461):
opening shloka `यत्रासंभवतां याति स्वातिरिक्तभिदाततिः…`
plus invocation, 15 numbered verses, and the terminal
verse 15 (`तद्विप्रासो विपन्यवो जागृवांसः…`) with
`॥ इति कृष्णयजुर्वेदीय स्कन्दोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 86; next
assignment is `extent/sa/tripadvibhuti-mahanarayana-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Tripādvibhūti-mahānārāyaṇa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/tripadvibhuti-mahanarayana-upanishad`. The
[evidence report](source-checks/2026-12-27-tripadvibhuti-mahanarayana-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 207959):
opening shloka `यत्रापह्नवतां याति स्वाविद्यापदविभ्रमः…`
plus śānti, the first adhyāya (Brahmā's thousand-year
penance), eight adhyāyas in sequence, and the terminal
eighth adhyāya with `इत्युत्तरकाण्डः समाप्तः ॥इत्याथर्वणीयत्रिपाद्विभूतिमहानारायणोपनिषत्समाप्ता
॥५४॥`. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 85; next assignment is
`extent/sa/advayataraka-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Advayatāraka Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/advayataraka-upanishad`.
The [evidence report](source-checks/2026-12-27-advayataraka-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 369791):
`॥ श्रीः ॥` and the commentary colophon headings
(Upaniṣad-Brahmayogin / Appayā Śivācārya bhāṣya), pūrṇam
prelude and śānti, the commentary opening on
Tāraka-yoga, and the closing colophons (`इति
श्रीमदीशाद्यष्टोत्तरशतोपनिषच्छास्त्रविवरणे
त्रिपञ्चाशत्सङ्ख्यापूरकं अद्वयतारकोपनिषद्विवरणण्
संपूर्णं । इति श्रीमत्सुन्दरेश्वरताताचार्यशिष्याप्पयशिवाचार्यकृतिषु
अद्वयतारकोपनिषद्भाष्यं समाप्तं`). No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 84; next assignment is
`extent/sa/ramarahasya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Rāmarahasya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/ramarahasya-upanishad`.
The [evidence report](source-checks/2026-12-27-ramarahasya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 408336):
opening shloka `कैवल्यश्रीस्वरूपेण राजमानं महोऽव्ययम्…`
plus praśasti, the full Rāma-worship exposition, and the
terminal `ॐ सत्यमित्युपनिषत् ॥` with the praśasti and
`इति श्रीरमरहस्योपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 83; next assignment is
`extent/sa/ramatapani-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Rāmatāpanī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/ramatapani-upanishad`.
The [evidence report](source-checks/2026-12-27-ramatapani-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 409976):
heading `==रामपूर्वतापिन्युपनिषद्==` with the praśasti,
प्रथमोपनिषद् opening (`ॐ चिन्मयेऽस्मिन्महाविष्णौ
जाते दशरथे हरौ…`), both Pūrva and Uttara divisions, and
the double closing colophon `इति
रामोत्तरतापिन्युपनिषत्समाप्ता ॥ इति
रामतापिन्युपनिषत्समाप्ता॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 82; next assignment is
`extent/en/vasudeva-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vāsudeva Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/vasudeva-upanishad`.
The [evidence report](source-checks/2026-12-27-vasudeva-upanishad-extent.md)
verifies the Vāsudeva section in the local Siddhānta Dīpikā
Vol. XII DJVU text: listed No. 56 in the contents, opening
with Nārada addressing the universal Lord Vāsudeva on the
Ūrdhva Puṇḍra rule, running through 27 numbered verses
(Gopīcandana paste, places, mantras, three vertical lines),
and closing "27. He who studies this also attains the same.
Thus Om, Truth. Thus ends the upanishat. R. A. S." No
omissions or duplicates were found, and no register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 81; next assignment is
`extent/sa/vasudeva-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Vāsudeva Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/vasudeva-upanishad`.
The [evidence report](source-checks/2026-12-27-vasudeva-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 161291):
opening shloka `यत्सर्वहृदयागारं यत्र सर्वं
प्रतिष्ठितम्…` plus pūrṇam prelude, the full Ūrdhva
Puṇḍra exposition, and the terminal `इति
वासुदेवोपनिषत्समाप्ता ।।`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 80; next assignment is
`extent/sa/mudgala-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Mudgala Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/mudgala-upanishad`.
The [evidence report](source-checks/2026-12-27-mudgala-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100468):
invocation, `==॥प्रथम: खण्ड:॥==` with the opening
`ॐ पुरुषसूक्तार्थनिर्णयं व्याख्यास्यामः`, the full
exposition through verse 12, and the terminal invocation
with `॥इति मुद्गलोपनिषत्समाप्ता॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 79; next assignment is
`extent/en/sandilya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śāṇḍilya Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/sandilya-upanishad`.
The [evidence report](source-checks/2026-12-27-sandilya-upanishad-extent.md)
verifies the Śāṇḍilya section in the local Aiyar 1914 DJVU
text: listed 22nd in the contents (Atharvanaveda), opening
with Śāṇḍilya questioning Atharvan about the eight aṅgas of
Yoga, running through yama, niyama, āsana, prāṇāyāma,
pratyāhāra, dhāraṇā, dhyāna, samādhi, the postures and the
Dattātreya discussion, and closing "Om Satyam (truth).
Thus ends the Upanishad" before Yogatattva follows. No
omissions or duplicates were found, and no register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 78; next assignment is
`extent/sa/sandilya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śāṇḍilya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sandilya-upanishad`.
The [evidence report](source-checks/2026-12-27-sandilya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 415393):
opening shloka `शाण्डिल्योपनिषत्प्रोक्तयमाद्यष्टाङ्गयोगिनः…`
plus praśasti, the full eight-aṅga exposition and
Dattātreya discussion, and the terminal praśasti, śānti
and `इति शाण्डिल्योपनिषत्समाप्ता ॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 77; next assignment is
`extent/en/paingala-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Paiṅgala Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/paingala-upanishad`.
The [evidence report](source-checks/2026-12-27-paingala-upanishad-extent.md)
verifies the Paiṅgala section in the local Aiyar 1914 DJVU
text: listed 9th in the contents (Śukla-Yajurveda), opening
"Om. Paingala, having served under Yajnavalkya for twelve
years, asked him to initiate him into the supreme mysteries
of Kaivalya", running through Māyā-prakṛti, the four states
(jāgrat, svapna, suṣupti, and trance) and the death-state
analysis, and closing "Om: This Upanishad is truth" before
Ādhyātma follows. No omissions or duplicates were found,
and no register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 76; next
assignment is `extent/sa/paingala-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Paiṅgala Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/paingala-upanishad`.
The [evidence report](source-checks/2026-12-27-paingala-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 242174):
opening shloka `पैङ्गलोपनिषद्वेद्यं परमानन्दविग्रहम्…`
plus pūrṇam prelude, opening `अथ ह पैङ्ग़लो
याज्ञवल्क्यमुपसमेत्य द्वादशवर्शशुश्रूषापूर्वकं
परमरहस्यकैवल्यमनुब्रूहीति पप्रच्छ`, the full exposition
through the four states and death-state analysis, and the
terminal `ॐ सत्यमित्युपनिषत् ॥ ॐ पूर्णामद इति शान्तिः ॥
इति पैङ्गलोपनिष्त्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 75; next assignment is
`extent/en/bhiksuka-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bhikṣuka Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/bhiksuka-upanishad`.
The [evidence report](source-checks/2026-12-27-bhiksuka-upanishad-extent.md)
verifies the Bhikṣuka section in the local Aiyar 1914 DJVU
text: listed 20th in the contents (Śukla-Yajurveda),
opening "Among bhikshus (religious mendicants) who long
for moksha (salvation), there are four kinds, viz.,
Kutichaka, Bahidaka, Hamsa, and Paramahamsa", running
through their practices, and closing "Such is the
Upanishad" before Nārada-parivrājaka follows. No
omissions or duplicates were found, and no register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 74; next assignment is
`extent/sa/bhiksuka-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bhikṣuka Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/bhiksuka-upanishad`.
The [evidence report](source-checks/2026-12-27-bhiksuka-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100471):
opening shloka `भिक्षूणां पटलं यत्र विश्रान्तिमगमत्सदा…`
plus pūrṇam prelude, opening `ॐ अथ भिक्षूणां
मोक्षार्थिनां कुटीचकबहूदकहंसपरमहंसाश्वेति चत्वारः`,
the full exposition through the four kinds' practices,
and the terminal pūrṇam prelude with `इति
भिक्षुकोपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 73; next assignment is
`extent/sa/mahat-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Mahat Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/mahat-upanishad`.
The [evidence report](source-checks/2026-12-27-mahat-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 103864):
opening shloka `यन्महोपनिषद्वेद्यं चिदाकाशतया
स्थितम्…` plus pūrṇam prelude, six adhyāyas in sequence,
and the terminal `इति षष्ठोऽध्यायः ॥ ६॥` with the
pūrṇam prelude and `इति महोपनिषत्समाप्ता॥`. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 72; next assignment
is `extent/en/sariraka-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śārīraka Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/sariraka-upanishad`.
The [evidence report](source-checks/2026-12-27-sariraka-upanishad-extent.md)
verifies the Śārīraka section in the local Aiyar 1914 DJVU
text: listed 15th in the contents (Kṛṣṇa-Yajurveda),
opening "Om. The body is a compound of prthivi (earth)
and other mahabhutas…", running through the five
elements, sense and action organs, the fourfold
antahkarana and the twenty-three tattvas plus Purusha,
and closing "Thus is the Upanishad" before Garbha
follows. No omissions or duplicates were found, and no
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 71; next
assignment is `extent/sa/sariraka-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Śārīraka Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sariraka-upanishad`.
The [evidence report](source-checks/2026-12-27-sariraka-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100477):
opening shloka `तत्त्वग्रामोपायसिद्धं परतत्त्वस्वरूपकम्…`
plus invocation, verse 1 (`ॐ अथातः पृथिव्यादिमहाभूतानां
समवायं शरीरम्`), 8 numbered verses, and the terminal
verse 8 (`त्रयोविंशतिरेतानि तत्त्वानि प्रकृतानि तु…`) with
the invocation and `॥ इति कृष्णयजुर्वेदीय
शारीरकोपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 70; next assignment is
`extent/sa/yogasikha-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Yogaśikhā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/yogasikha-upanishad`.
The [evidence report](source-checks/2026-12-27-yogasikha-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 404675):
opening shloka `योगज्ञाने यत्पदाप्तिसाधनत्वेन
विश्रुते…` plus invocation and śānti, verse 1.1
(`सर्वे जीवाः सुखैर्दुःखैर्मायाजालेन वेष्टिताः…`), six
adhyāyas in sequence, and the terminal verse 79
(`कर्णधारं गुरुं प्राप्य…`) with `इति योगशिखोपनिषदि
षष्ठोऽध्यायः ॥ ६॥` and `इति योगशिखोपनिषत्समाप्ता ॥`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 69; next
assignment is `extent/sa/turiyatitavadhuta-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Turīyātītāvadhūta Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/turiyatitavadhuta-upanishad`. The
[evidence report](source-checks/2026-12-27-turiyatitavadhuta-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100479):
opening shloka `ॐ तुरीयातीतोपनिषद्वेद्यं
यत्परमाक्शरम्…` plus pūrṇam prelude, opening `अथ
तुरीयातीतावधूतानां कोऽयं मार्गस्तेषां का
स्थितिरिति पितामहो भगवन्तं पितरमादि…`, the full
Avadhūta-stages dialogue, and the terminal
`…इत्युपनिषत् ॥ ॐ तत्सत् ॥` with the pūrṇam prelude
and `इति तुरीयातीतोपनिषत्समाप्ता ॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 68; next assignment is
`extent/sa/sannyasa-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Saṃnyāsa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sannyasa-upanishad`.
The [evidence report](source-checks/2026-12-27-sannyasa-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 403273):
opening shloka `संन्यासोपनिषद्वेद्यं संन्यासिपटलाश्रयम्…`
plus pūrṇam prelude, two adhyāyas in sequence, and the
terminal `इति द्वितीयोऽध्यायः ॥ २॥` with the pūrṇam
prelude and `इति संन्यासोपनिषत्समाप्ता ॥`. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 67; next assignment
is `extent/sa/paramahamsaparivrajaka-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Paramahaṃsaparivrājaka Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/paramahamsaparivrajaka-upanishad`. The
[evidence report](source-checks/2026-12-27-paramahamsaparivrajaka-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100826):
opening shloka `पारिव्राज्यधर्मवन्तो यज्ज्ञानाद्ब्रह्मतां
ययुः…` plus the `ॐ भद्रं कर्णेभिः श्ऱृणुयाम देवाः…`
invocation and śānti, the full exposition through the
Paramahaṃsa-parivrājaka qualifications and conduct,
and the terminal `इति परमहंसपरिव्राजकोपनिषत्समाप्ता
॥`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 66; next
assignment is `extent/sa/aksamalika-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Akṣamālikā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/aksamalika-upanishad`.
The [evidence report](source-checks/2026-12-27-aksamalika-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 362995):
opening shloka `अकारादिक्षकारान्तवर्णजातकलेवरम्…` plus
invocation and śānti, opening `हरिः ॐ । अथ
प्रजापतिर्गुहं पप्रच्छ भो ब्रह्मन्नक्षमालाभेदविधिं
ब्रूहीति`, the unnumbered akṣamālā prose, and the
terminal `…इत्युपनिषत् ॥` with `हरिः ॐ तत्सत् ॥`
and `इत्यक्षमालिकोपनिषत्समाप्ता ॥` inside the
`</poem>` block. A community wikitable of 34 varṇa
qualities appended after the body is recorded as a
separate mixed layer, not part of the body. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 65; next assignment
is `extent/sa/avyakta-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Avyakta Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/avyakta-upanishad`.
The [evidence report](source-checks/2026-12-27-avyakta-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100748):
opening shloka `स्वाज्ञानासुरराड्ग्रासस्वज्ञाननरकेसरी…`
plus pūrṇam prelude, opening `हरिः ॐ । पुरा
किलेदं न किंचन…`, the full three-states exposition,
and the terminal `इत्येषोपनिषत् ॥` with `हरिः ॐ
तत्सत् ॥` and `इत्यव्यक्तोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 64; next
assignment is `extent/sa/ekaksara-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Ekākṣara Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/ekaksara-upanishad`.
The [evidence report](source-checks/2026-12-27-ekaksara-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 400462):
opening shloka `एकाक्षरपदारूढं सर्वात्मकमखण्डितम्…` plus
invocation and śānti, verse 1 (`एकाक्षरं त्वक्षरेऽत्रास्ति
सोमे सुषुम्नायां चेह दृढी स एकः…`), 13 numbered verses,
and the terminal verse 13 (`य एवं नित्यं वेदयते
गुहाशयं प्रभुं पुराणं सर्वभूतं हिरण्मयम् ॥ १३॥`) with
`इत्युपनिषत् ॥` and `इत्येकाक्षरोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 171 → 63; next assignment is
`extent/sa/annapurna-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Annapūrṇā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/annapurna-upanishad`.
The [evidence report](source-checks/2026-12-27-annapurna-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 399924):
opening shloka `सर्वापह्नवसंसिद्धब्रह्ममात्रतयोज्ज्वलम्…`
plus the `ॐ भद्रं कर्णेभिः शृणुयाम देवाः…` invocation
and śānti, five adhyāyas in sequence, and the terminal
`इति पञ्चमोऽध्यायः ॥ 5॥` with the invocation and
`इत्यन्नपूर्णोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 62; next assignment is
`extent/sa/surya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Sūrya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/surya-upanishad`.
The [evidence report](source-checks/2026-12-27-surya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 403135):
heading `अथर्ववेदीय सामान्योपनिषत्` plus the opening
shloka and `ॐ भद्रं कर्णेभिः श्रुणुयाम देवाः…`
invocation and śānti, opening `हरिः ॐ अथ
सूर्याथर्वाण्गिरसं व्याख्यास्यामः`, the full
Sāvitrī-vidyā exposition, and the terminal
`…इत्युपनिषत् ॥` with `इति सूर्योपनिषत्समाप्ता ॥`
(position 2,870 of 10,640 characters). A complete Hindi
translation (7,747 characters) under `== हिन्दी-अनुवादम्
==` follows the body and is recorded as a separate mixed
translation layer, not merged into the body. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 61; next assignment
is `extent/sa/aksi-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Akṣi Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/aksi-upanishad`.
The [evidence report](source-checks/2026-12-27-aksi-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100752):
opening shloka `यत्सप्तभूमिकाविद्यावेद्यानन्दकलेवरम्…`
plus invocation and śānti, opening `हरिः ॐ ॥ अथ
ह सांकृतिर्भगवानादित्यलोकं जगाम`, 49 numbered
verses, and the terminal verse 49
(`प्रज्ञानघनमानन्दं ब्रह्मास्मीति विभावयेत् ॥ 49॥`)
with `इत्युपनिषत् ॥` and `इत्यलक्ष्युपनिषत् ॥` — the
closing colophon spells the title अलक्ष्युपनिषत्, a
variant preserved as it stands. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 60; next assignment is
`extent/en/adhyatma-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Adhyātma Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/adhyatma-upanishad`.
The [evidence report](source-checks/2026-12-27-adhyatma-upanishad-extent.md)
verifies the Adhyātma section in the local Aiyar 1914 DJVU
text: listed 10th in the contents (Śukla-Yajurveda),
opening "The One Aja (unborn) is ever located in the
cave (of the heart) within the body", running through
the elements, manas, buddhi, ahaṅkāra, citta, avyakta,
akṣara and mṛtyu as His body and the prārabdha
discussion, and closing "Thus ends the Upanishad"
before Subāla follows. No omissions or duplicates were
found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 59; next assignment is
`extent/sa/adhyatma-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Adhyātma Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/adhyatma-upanishad`.
The [evidence report](source-checks/2026-12-27-adhyatma-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 334287):
pūrṇam prelude, opening `अन्तःशरीरे निहितो
गुहायामज एको नित्यम…`, the full exposition through
the elements, manas, buddhi, ahaṅkāra, citta, avyakta,
akṣara and mṛtyu as His body and the prārabdha
discussion, and the terminal `…इत्युपनिषत् |` with
the pūrṇam prelude and `॥ इति अध्यात्मोपनिषत्समाप्ता
॥`. A `ref` annotation to a Raikva commentary site
sits inside the closing lines and is recorded as a
transcription annotation. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 58; next assignment is
`extent/sa/kundika-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kuṇḍikā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kundika-upanishad`.
The [evidence report](source-checks/2026-12-27-kundika-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100754):
opening shloka `कुण्डिकोपनिषत्ख्यातपरिव्राजकसंततिः…`
plus pūrṇam prelude, opening `हरिः ॐ ब्रह्मचर्याश्रमे
क्षीणे गुरुशुश्रूष…`, 28 numbered verses, and the
terminal verse 28 (`रामः सदा मुनिः ॥ २८॥`) with
`इत्युपनिषत् ॥` and `इति कुण्डिकोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 57; next
assignment is `extent/sa/savitri-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Sāvitrī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/savitri-upanishad`.
The [evidence report](source-checks/2026-12-27-savitri-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 418204):
opening shlokas `सावित्र्युपनिषद्वेद्यचित्सावित्रपदोज्ज्वलम्…`
plus pūrṇam prelude, 15 numbered verses, and the terminal
verse 15 (`या एव सलोकतां जयतीत्युपनिषत् ॥ १५॥`) with
the pūrṇam prelude and `इति सावित्र्युपनिषत्समाप्ता ॥`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 56; next
assignment is `extent/sa/atma-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Ātmā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/atma-upanishad`.
The [evidence report](source-checks/2026-12-27-atma-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100756):
opening shloka `यत्र नात्मप्रपञ्चोऽयमपह्नवपदं
गतः…` plus the `ॐ भद्रं कर्णेभिः श्रुणुयाम देवाः…`
invocation and śānti, opening `ॐ अथाङ्गिरास्त्रिविधः
पुरुषोऽजायतात्मान्तरात्मा परमात्मा चेति`, 31
numbered verses, and the terminal verse 31
(`न निरोधो न चोत्पत्तिर्न बद्धो न च साधकः…`) with
`इत्युपनिषत् ॥` and `॥ हरिः ॐ तत्सत् ॥` — the
witness carries no `इति आत्मोपनिषत्समाप्ता`
colophon, recorded as its own closing form. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 55; next assignment
is `extent/sa/pasupatabrahma-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses: 5,937
drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Pāśupatabrahma Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/pasupatabrahma-upanishad`. The
[evidence report](source-checks/2026-12-27-pasupatabrahma-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 140502):
opening shloka `पाशुपतब्रह्मविद्यासंवेद्यं
परमाक्षरम्…` plus the `ॐ भद्रं कर्णेभिः शृणुयाम
देवाः…` invocation and śānti, opening `हरिः ॐ ॥ अथ
ह वै स्…`, the full Pāśupata-Brahma exposition, and
the terminal `इति पाशुपतब्रह्मोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 54;
next assignment is `extent/sa/parabrahma-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Parabrahma Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/parabrahma-upanishad`.
The [evidence report](source-checks/2026-12-27-parabrahma-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100758):
opening shloka `परब्रह्मोपनिषदि वेद्याखण्डसुखाकृति…`
plus the `ॐ भद्रं कर्णेभिः शृणुयाम देवाः…` invocation
and śānti, opening `हरिः ॐ ॥ अथ हैनं महाशालः…`, the
full Parabrahma exposition, and the terminal `इति
परब्रह्मोपनिषत्समाप्ता॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 53; next assignment is
`extent/sa/avadhuta-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Avadhūta Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/avadhuta-upanishad`.
The [evidence report](source-checks/2026-12-27-avadhuta-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100759):
opening shloka `गौणमुख्यावधूतालिहृदयाम्बुजवर्ति
यत्…` plus invocation and śānti, opening `हरिः ॐ अथ
ह सांकृतिर्भगवन्तमवधूतं दत्तात्रेयं परिसमेत्य पप्रच्छ`,
32 numbered verses, and the terminal verse 32 with
`इत्यवधूतोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 52; next assignment is
`extent/sa/tripuratapini-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Tripurātāpinī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/tripuratapini-upanishad`. The
[evidence report](source-checks/2026-12-27-tripuratapini-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 267045):
opening shloka `त्रिपुरातापिनीविद्यावेद्यचिच्च्हक्तिविग्रहम्…`
plus the `ॐ भद्रं कर्णेभिः शृणुयाम देवाः…` invocation
and śānti, the full Tripurātāpinī exposition, and the
terminal `॥ इति श्रीत्रिपुरातापिन्युपनिषत्समाप्ता ॥`.
No register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 51; next
assignment is `extent/sa/devi-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Devī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/devi-upanishad`.
The [evidence report](source-checks/2026-12-27-devi-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100761):
heading `॥ अथ देव्युपनिषत् ॥ अथर्ववेदीय
शाक्तोपनिषत् ॥` plus the opening shloka and `ॐ भद्रं
कर्णेभिः शृणुयाम देवाः…` invocation, 32 numbered
verses, and the terminal verse 32 (`…इत्युपनिषत् ॥ ३२
॥`) with the invocation and `॥ इति
श्रीदेव्युपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 50; next assignment is
`extent/sa/tripura-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Tripurā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/tripura-upanishad`.
The [evidence report](source-checks/2026-12-27-tripura-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 330035):
opening shloka `त्रिपुरोपनिषद्वेद्यपारमैश्वर्यवैभवम्…`
plus the `ॐ वाण्मे मनसि प्रतिष्ठिता…` invocation and
śānti, opening `ॐ तिस्रः पुरास्त्रिपथाः…`, the full
three-cities exposition, and the terminal verse 16
(`ॐ ह्रीम् ॐ ह्रीमित्युपनिषत् ॥`) with the invocation
and `॥ इति त्रिपुरोपनिषत् ॥` — the witness carries no
`समाप्ता` word, recorded as its own closing form. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 49; next
assignment is `extent/sa/katharudra-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Kaṭharudra Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/katharudra-upanishad`.
The [evidence report](source-checks/2026-12-27-katharudra-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100763):
opening shloka `परिव्रज्याधर्मपूगालंकारा यत्पदं
ययुः…` plus invocation and śānti, opening `हरिः ॐ ॥
देवा ह वै भगवन्तमब्रुवन्नधीहि भगवन्ब्रह्मविद्याम्`,
42 numbered verses, and the terminal verse 42
(`स्वयं मृत्वा स्वयं भूत्वा स्वयमेवावशिष्यते ॥
इत्युपनिषत् ॥`) with the invocation and `इति
कठरुद्रोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 48; next assignment is
`extent/sa/bhavana-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bhāvanā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/bhavana-upanishad`.
The [evidence report](source-checks/2026-12-27-bhavana-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 413300):
heading `॥ अथ भावोपनिषत॥` plus the `ॐ भद्रं
कर्णेभिः शृणुयाम देवा…` invocation and śānti, opening
`आत्मानमखण्दमण्दलाकारमवृत्य सकलब्रह्मान्दमन्दलं
स्वप्रकाशं ध्यायेत्`, the full meditation exposition,
and the terminal `॥ इति भावोपनिषत् ॥` — the witness
carries no `समाप्ता` word, recorded as its own closing
form. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`; the
task moves to review). The ready list fell 171 → 47; next
assignment is `extent/en/rudrahrdaya-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Rudrahṛdaya Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/rudrahrdaya-upanishad`.
The [evidence report](source-checks/2026-12-27-rudrahrdaya-upanishad-extent.md)
verifies the Rudra-Hridayopanishat article in the local
Siddhānta Dīpikā Vol. XII DJVU text: contents list it
(R. A. Sastry) at printed p. 463, opening "Bowing down
by the head to the feet of Vyasa, Suka addressed him
thus" with verse 2 asking "Who is the Deity (proclaimed)
in the Vedas?", running through 30 numbered verses, and
closing "Thus the Upanishad ends. K. A. S." before
Nammalvar's Tiruviruttam. The article is outside the
volume's pp. 520–521 gap. No omissions or duplicates
were found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 46; next assignment is
`extent/sa/rudrahrdaya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Rudrahṛdaya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/rudrahrdaya-upanishad`.
The [evidence report](source-checks/2026-12-27-rudrahrdaya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100765):
opening shloka `यद्ब्रह्म रुद्रहृदयमहाविद्याप्रकाशितम्…`
plus invocation and śānti, verse 1
(`हृदयं कुण्डली भस्मरुद्राक्षगणदर्शनम्…`) and verse 2
(Śuka to Vyāsa), 52 numbered verses, and the terminal
verse 52 (`स यो ह वै तत्परमं ब्रह्म यो वेद वै
मुनिः…`) with `इत्युपनिषत् ॥` and `इति
रुद्रहृदयोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 45; next assignment is
`extent/en/yogakundalini-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Yogakuṇḍalinī Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/yogakundalini-upanishad`.
The [evidence report](source-checks/2026-12-27-yogakundalini-upanishad-extent.md)
verifies the Yogakundali section in the local Aiyar 1914
DJVU text: listed 30th in the contents (printed p. 260),
opening with the vajra posture and the kuṇḍalinī śakti
rising from the navel to the middle of the eyebrows,
Chapters I–III in sequence (Sarasvatī-chalana and prāṇa
restraint; śiro-bandha and khechari, Chapter II closing
"Thus ends the second chapter"; Melanamantra and final
contemplation), and closing "Thus ends the Upanishad"
before the index. No omissions or duplicates were found,
and no register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`;
the task moves to review). The ready list fell 171 → 44;
next assignment is `extent/sa/yogakundalini-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Yogakuṇḍalinī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/yogakundalini-upanishad`.
The [evidence report](source-checks/2026-12-27-yogakundalini-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 404680):
opening shloka `योगकुण्डल्युपनिषद्योगसिद्धिहृदासनम्…`
plus invocation and śānti, verse 1
(`हरिः ॐ ॥ हेतुद्वयं हि चित्तस्य वासना च
समीरणः…`), 35 numbered verses, and the terminal
verse 35 (`अशब्दमस्पर्शमरूपमव्ययं तथारसं
नित्यमगन्धवच्च यत्…`) with `इत्युपनिषत् ॥` and
`इति योगकुण्डल्युपनिषत्समाप्ता ॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 43; next assignment is
`extent/en/bhasmajabala-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Bhasmajābāla Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/bhasmajabala-upanishad`.
The [evidence report](source-checks/2026-12-27-bhasmajabala-upanishad-extent.md)
verifies the Bhasma Jabala article in the local Siddhānta
Dīpikā Vol. XII DJVU text: contents list it (R. A. Sastry)
at printed p. 513, Section 1 opening "Om. Next, Bhusunda
Jabala prostrated before the lord Siva who is residing at
the top of the Kailasa" (Tripundra/Bhasma rules), Section
II following (daily observances and Kasi worship), and the
article closing verse 44 with "Thus says the Upanishat.
R. A. S." before "A Loyal Acrostic". No omissions or
duplicates were found, and no register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 42; next assignment is
`extent/sa/bhasmajabala-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Bhasmajābāla Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/bhasmajabala-upanishad`.
The [evidence report](source-checks/2026-12-27-bhasmajabala-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100767):
opening shloka `यत्साम्यज्ञानकालाग्निस्वातिरिक्तास्तिताभ्रमम्…`
plus the `ॐ भद्रं कर्णेभिः शृणुयाम देवाः…` invocation
and śānti, the full Bhasma (Tripundra) exposition, and
the terminal `इति भस्मजाबालोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 41; next
assignment is `extent/en/rudraksajabala-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Rudrākṣajābāla Upaniṣad — English extent audit (submitted)

Ran the next ready assignment,
`extent/en/rudraksajabala-upanishad`. The
[evidence report](source-checks/2026-12-27-rudraksajabala-upanishad-extent.md)
verifies the Rudraksha Jabala article in the local
Siddhānta Dīpikā Vol. XII DJVU text: contents list it
(R. A. Sastry) at printed p. 323, opening "Om. Next
Bhusunda addressed Kalagni Rudra thus: 'How is the
origin of the Rudrakshas, and what is the effect
wearing them?'", running through 50 numbered verses,
and closing verse 50 with "Om, Truth! Thus says the
Upanishat. R. A. S." The article is outside the
volume's pp. 520–521 gap. No omissions or duplicates
were found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 40; next assignment is
`extent/sa/rudraksajabala-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Rudrākṣajābāla Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/rudraksajabala-upanishad`. The
[evidence report](source-checks/2026-12-27-rudraksajabala-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100768):
opening shloka `रुद्राक्षोपनिषद्वेद्यं महारुद्रतयोज्ज्वलम्…`
plus pūrṇam prelude, opening `हरिः ॐ ॥ अथ हैनं
कालाग्निरुद…`, the full Rudrākṣa exposition, and the
terminal `इति रुद्राक्षजाबालोपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 39; next
assignment is `extent/sa/ganapati-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Gaṇapati Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/ganapati-upanishad`.
The [evidence report](source-checks/2026-12-27-ganapati-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100769):
opening shloka `यं नत्वा मुनयः सर्वे निर्विघ्नं
यान्ति तत्पदम्…` plus the `ॐ भद्रं कर्णेभिः
शृणुयाम देवाः…` invocation (carrying the Latin-`x`
transcription artifacts already noted in the register)
and śānti, 14 numbered verses, and the terminal
verse 14 (`य एवं वेद । इत्युपनिषत् ॥ १४॥`) with
the invocation and `इति गणपत्युपनिषत्समाप्ता ॥`. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 38; next
assignment is `extent/sa/darsana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Darśana Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/darsana-upanishad`.
The [evidence report](source-checks/2026-12-27-darsana-upanishad-extent-sa.md)
verifies all ten khaṇḍa witnesses: khaṇḍa 1 (oldid
398071) opens with the shloka `यमाद्यष्टाङ्गयोगेद्धं
ब्रह्ममात्रप्रबोधतः…` plus pūrṇam prelude and closes
with verse 25 and `इति प्रथमः खण्डः ॥ १॥`; khaṇḍas
2–9 each close with their ordinal colophon (`इति
द्वितीयः खण्डः ॥ २॥` through `इति नवमः खण्डः ॥ ९॥`)
with sequentially linked headers; khaṇḍa 10 (oldid
398068) closes with the pūrṇam prelude and `इति
श्रीजाबालदर्शनोपनिषत्समाप्ता ॥`. No khaṇḍa is
missing. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 37; next assignment is
`extent/en/tarasara-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Tārasāra Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/tarasara-upanishad`.
The [evidence report](source-checks/2026-12-27-tarasara-upanishad-extent.md)
verifies the Tārasāra section in the local Aiyar 1914 DJVU
text: opening "Bṛhaspati asked Yājñavalkya: 'That which
is called Kurukṣetra is the place of the sacrifice of
the Devas…'", running through Avimukta, the Taraka
Brahman and the Om-namo-nārāyaṇāya analysis, and closing
"Thus is the Upanishad" before Nārāyaṇa follows. No
omissions or duplicates were found, and no register edit
was needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 36; next assignment is
`extent/sa/tarasara-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Tārasāra Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/tarasara-upanishad`.
The [evidence report](source-checks/2026-12-27-tarasara-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100770):
opening shloka `यन्नारायणतारार्थसत्यज्ञानसुखाकृति…`
plus pūrṇam prelude, opening `हरिः ॐ ॥ बृहस्पतिरुवाच
याज्ञवल्क्यं यदनु कुरुक्शेत्रं देवानां देवयजनं…`, the
full Avimukta/Taraka dialogue, and the terminal
`सामवेदस्तृतीयः पादः ॥ ३॥` with the pūrṇam prelude
and `इति तारसारोपनिषत्समाप्ता ॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 35; next assignment is
`extent/sa/mahavakya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Mahāvākya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/mahavakya-upanishad`.
The [evidence report](source-checks/2026-12-27-mahavakya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100771):
opening shloka `यन्महावाक्यसिद्धान्तमहाविद्याकलेवरम्…`
plus the `ॐ भद्रं कर्णेभिः श्रुणुयाम देवाः…` invocation
and śānti, opening `हरिः ॐ ॥ अथ होवाच भगवान्ब्रह्मापरोक्षानुभवपरोपनिषदं
व्याख्यास्यामः`, the full mahāvākya exposition, and the
terminal `इति महावाक्योपनिषत्समाप्ता ॥`. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves to
review). The ready list fell 171 → 34; next assignment is
`extent/en/pancabrahma-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Pañcabrahma Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/pancabrahma-upanishad`.
The [evidence report](source-checks/2026-12-27-pancabrahma-upanishad-extent.md)
verifies the Pancha Brahma article in the local
Siddhānta Dīpikā Vol. XIII DJVU text: opening "Om.
Next Paippalada addressed (Mahadeva) 'What is that
which came to exist at first?'" with the five Brahmas
(SaUjota, Aghora, Yamudeva, Tatjiurusla, Jñana),
running through 20 numbered verses, and closing "Thus
ends the upanishad. R. A. S." No omissions or duplicates
were found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 33; next assignment is
`extent/sa/pancabrahma-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Pañcabrahma Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/pancabrahma-upanishad`.
The [evidence report](source-checks/2026-12-27-pancabrahma-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100772):
opening shloka `ब्रह्मादिपञ्चब्रह्माणो यत्र
विश्रान्तिमाप्नुयुः…` plus invocation and śānti,
opening `हरिः ॐ ॥ अथ पैप्पलादो भगवान्भो किमादौ
किं जातमिति`, 36 numbered verses, and the terminal
verse 36 (`अयं हृदि स्थितः साक्षी सर्वेषामविशेषतः…`)
with `इत्युपनिषत् ॥` and `इति पञ्चब्रह्मोपनिषत्समाप्ता
॥`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`;
the task moves to review). The ready list fell 171 → 32;
next assignment is `extent/sa/pranagnihotra-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Prāṇāgnihotra Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/pranagnihotra-upanishad`.
The [evidence report](source-checks/2026-12-27-pranagnihotra-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 164412):
opening shloka `शरीरयज्ञसंशुद्धचित्तसंजातबोधतः…` plus
invocation and śānti, opening `हरिः ॐ ॥ अथातः
सर्वोपनिषत्सारं संसारज्ञानातीत मन्त्रसूक्तं
शारीरयज्ञं व्याख्यास्यामः`, the full bodily-sacrifice
exposition, and the terminal verse 3
(`…इत्युपनिषत् ॥ ३॥`) with the invocation and `इति
प्राणाग्निहोत्रोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 31; next assignment is
`extent/en/gopalatapani-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Gopālatāpanī Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/gopalatapani-upanishad`.
The [evidence report](source-checks/2026-12-27-gopalatapani-upanishad-extent.md)
verifies the Pūrva across both The Theosophist instalments:
the January 1899 instalment opens Part I with verse 1
("Om. The word Krish means Bhi (existence), and the
word Na means liberation (bliss)…") with Nārāyaṇa's
commentary interleaved; the February instalment resumes
"[Concluded from p. 219.]" at verse 15 and closes
"End of THE Purva Gopala Tapani UPANISHAD. R.
Ananthakrishna Sastri." The Uttara is absent in both,
matching the register's PARTIAL WORK note. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 30; next assignment
is `extent/sa/gopalatapani-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Gopālatāpanī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/gopalatapani-upanishad`.
The [evidence report](source-checks/2026-12-27-gopalatapani-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 352035):
opening shloka `श्रीमत्पञ्चपदागारं सविशेषतयोज्ज्वलम्…`
plus invocation and śānti, verse 1.1
(`गोपालतापनं कृष्णं याज्ञवल्क्यं वराहकम्…`), the
Pūrva division closing `इति गोपालपूर्वतापिन्युपनिषत्समाप्ता`
(position 6,315), and the Uttara division closing
`इति गोपालोत्तरतापिन्युपनिषत्समाप्ता ॥` (position
17,333). Both divisions are present and individually
closed. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 29; next assignment is
`extent/en/krsna-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Kṛṣṇa Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/krsna-upanishad`.
The [evidence report](source-checks/2026-12-27-krsna-upanishad-extent.md)
verifies the Krishnopanishad article in the local
The Theosophist June 1898 DJVU text: the article follows
Lilian Edger's unrelated article on printed page 555
and opens with the printed `Om.` and item 1, runs
through 33 printed article items (Krishna weapons and
attributes), and closes item 33 with the signature "R.
ANANTAKRISHNA SASTRI." before "Theosophy in all Lands"
on printed page 559. No omissions or duplicates were
found, and no register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 28; next assignment is
`extent/sa/krsna-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Kṛṣṇa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/krsna-upanishad`.
The [evidence report](source-checks/2026-12-27-krsna-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 351795):
heading `कृष्णोपनिषत् ॥ श्री गुरुभ्यो नमः हरिः ॐ
॥` plus the opening shloka `यो रामः कृष्णतामेत्य
सार्वात्म्यं प्राप्य लीलया…` and the `ॐ भद्रं
कर्णेभिः शृणुयाम देवाः…` invocation, the full
Krishna exposition, and the terminal `॥ इति
कृष्णोपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 27; next assignment is
`extent/sa/yajnavalkya-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Yājñavalkya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/yajnavalkya-upanishad`.
The [evidence report](source-checks/2026-12-27-yajnavalkya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 230217):
heading `॥ याज्ञवल्क्योपनिषत् ॥` plus pūrṇam prelude,
opening `अथ जनको ह वैदेहो याज्ञवल्क्यमुपसमेत्योवाच
भगवन्संन्यासमनुब्रूहीति`, 33 numbered verses, and the
terminal verse 33 (`यतीनां तदुपादेयं पारहंस्यं परं
पदम्… इत्युपनिषत् ॥ ३३ ॥`) with the pūrṇam prelude
and `॥ इति याज्ञवल्क्योपनिषत्समाप्ता ॥`. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 26; next assignment
is `extent/en/varaha-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Varāha Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/varaha-upanishad`.
The [evidence report](source-checks/2026-12-27-varaha-upanishad-extent.md)
verifies the Varāha section in the local Aiyar 1914 DJVU
text: listed 27th in the contents (Kṛṣṇa-Yajurveda),
Chapter I opening "The great sage Ṛbhu performed
penance for twelve deva (divine) years. At the end of
the time, the Lord appeared before him in the form of
a boar", Chapters I–III in sequence, and closing "Om,
thus is the Upanishad" before Mandalabrāhmaṇa follows.
No omissions or duplicates were found, and no register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 25; next assignment
is `extent/sa/varaha-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Varāha Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/varaha-upanishad`.
The [evidence report](source-checks/2026-12-27-varaha-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 351123):
opening shloka `श्रीमद्वाराहोपनिषद्वेद्याखण्डसुखाकृति…`
plus invocation and śānti, opening `हरिः ॐ ॥ अथ
ऋभुर्वै महामुनिर्देवमानेन द्वादशवत्सरं तपश्चचार`,
five adhyāyas in sequence, and the terminal
`इति पञ्चमोऽध्यायः ॥ ॥ ५॥` with the invocation and
`इति वराहोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 24; next assignment is
`extent/sa/satyayani-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Śāṭyāyanī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/satyayani-upanishad`.
The [evidence report](source-checks/2026-12-27-satyayani-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100778):
heading `॥ शाट्यायनीयोपनिषत् ॥` plus the opening
shloka and pūrṇam prelude, verse 1
(`मन एव मनुष्याणां कारणं बन्धमोक्षयोः…`), 37
numbered verses, and the terminal verse 37
(`यस्य देवे परा भक्तिर्यथा देवे तथा गुरौ…`) with
`इत्युपनिषत् ॥` and `इति शाट्यायनीयोपनिषत्समाप्ता
॥`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`;
the task moves to review). The ready list fell 171 → 23;
next assignment is `extent/sa/hayagriva-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Hayagrīva Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/hayagriva-upanishad`.
The [evidence report](source-checks/2026-12-27-hayagriva-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100779):
heading `॥ हयग्रीवोपनिषत् ॥` plus the opening
shloka `स्वज्ञोऽपि यत्प्रसादेन ज्ञानं तत्फलमाप्नुयात्…`
and the `ॐ भद्रं कर्णेभिः श्रुणुयाम देवाः…` invocation,
the full Hayagrīva exposition, and the terminal
`अथ हयग्रीवोपनिषत्समाप्ता ॥` — with अथ, not इति,
recorded as the witness's closing form. No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 22; next assignment
is `extent/sa/dattatreya-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Dattātreya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/dattatreya-upanishad`.
The [evidence report](source-checks/2026-12-27-dattatreya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 37912):
heading `॥ दत्तात्रेयोपनिषत् ॥` plus the opening
shloka `दत्तात्रेयीब्रह्मविद्यासंवेद्यानन्दविग्रहम्…`
and the `ॐ भद्रं कर्णेभिः श्रुणुयाम देवा…` invocation,
the full Dattātreya exposition, and the terminal
`इति दत्तात्रेयोपनिषत्समाप्ता ॥`. No register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 21; next assignment is
`extent/sa/garuda-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review count (0)
are unchanged. Build, source-plan check, source evaluation,
research cases, validator and all 17 tests passed;
`git diff --check` clean. Changes left local for review.

## 2026-12-27 · Gāruḍa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/garuda-upanishad`.
The [evidence report](source-checks/2026-12-27-garuda-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100780):
heading `॥ गरुडोपनिषत् ॥` plus the opening shloka
`विषं ब्रह्मातिरिक्तं स्यादमृतं ब्रह्ममात्रकम्…`
and the `ॐ भद्रं कर्णेभिः शृणुयाम देवाः…` invocation,
the full Gāruḍa exposition, and the terminal `इति
श्रीगारुडोपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 20; next assignment is
`extent/en/kalisantarana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Kalisantaraṇa Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/kalisantarana-upanishad`.
The [evidence report](source-checks/2026-12-27-kalisantarana-upanishad-extent.md)
verifies the Kalisantarana section in the local Aiyar
1914 DJVU text: listed 19th in the contents
(Kṛṣṇa-Yajurveda), opening "At the end of Dvapara
yuga, Narada went to Brahma and addressed him thus:
'O Lord, how shall I, roaming over the earth, be able
to cross Kali?'", running through the sixteen names
(Hari, Rama, Krishna) and the fruits of utterance, and
closing "That he is at once released from all bondage
is the Upanishad" before Bhikṣuka follows. No
omissions or duplicates were found, and no register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 19; next assignment is
`extent/sa/kalisantarana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Kalisantaraṇa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/kalisantarana-upanishad`.
The [evidence report](source-checks/2026-12-27-kalisantarana-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 348185):
opening shloka `यद्दिव्यनाम स्मरतां संसारो
गोष्पदायते…` plus invocation and śānti, opening
`हरिः ॐ । द्वापरान्ते नारदो ब्रह्माणं जगाम कथं
भगवन् गां पर्यटन् कलिं सन्तरेयमिति`, the full
sixteen-names dialogue, and the terminal verse 3
(`…इत्युपनिषत् ॥ ३ ॥`) with the invocation and
śānti — the witness carries no `इति
कलिसन्तरणोपनिषत्समाप्ता` colophon, recorded as its
own closing form. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 18; next assignment is
`extent/en/jabali-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Jābāli Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/jabali-upanishad`.
The [evidence report](source-checks/2026-12-27-jabali-upanishad-extent.md)
verifies the Jabali article in the local Siddhānta Dīpikā
Vol. XII DJVU text: opening verse 1 "Om. Next, Pippalada
addressed the holy Jabali: 'O Lord, instruct me in the
secret of the Supreme Reality…'", running through 26
numbered verses (the Paśupati–Paśu doctrine and Bhasma
application), and closing verse 26 with "Om, Truth. Thus
ends the Upanishad. R. A. S." Distinct from the Jābāla
and Bhasmajābāla articles; no sections were merged. No
omissions or duplicates were found, and no register edit
was needed. Outcome: **submitted** (one attempt appended
to `data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 17; next assignment is
`extent/sa/jabali-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Jābāli Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/jabali-upanishad`.
The [evidence report](source-checks/2026-12-27-jabali-upanishad-extent-sa.md)
verifies the explicitly headed section 108 in the
120-text compilation (oldid 142397): heading
`== जाबाल्युपनिषत् ॥१०८॥ ==` (position 53,084)
plus the opening shloka and pūrṇam prelude, opening
`अथ हैनं भगवन्तं जाबालिं पैप्पलादिः पप्रच्छ
भगवन्मे ब्रूहिपरमतत्त्वरहस्यम्`, the full
Paśupati–Paśu exposition, and the closing
`इति श्रीजाबाल्युपनिषत्समाप्ता ॥१०८॥` (position
55,337) before heading 109. Only section 108 is
assigned; neighbouring sections are not merged. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 16; next
assignment is `extent/sa/saubhagyalaksmi-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Saubhāgyalakṣmī Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/saubhagyalaksmi-upanishad`. The
[evidence report](source-checks/2026-12-27-saubhagyalaksmi-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 362783):
opening shloka `सौभाग्यलक्ष्मीकैवल्यविद्यावेद्यसुखाकृति…`
plus the `ॐ वाङ्मे मनसि प्रतिष्ठिता…` invocation and
śānti, opening `हरिः ॐ ॥ अथ भगवन्तं देवा
ऊचुर्हे भ…`, the full Saubhāgyalakṣmī exposition, and
the terminal `इति श्रीसौभाग्यलक्ष्म्युपनिषत्समाप्ता
॥`. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`;
the task moves to review). The ready list fell 171 → 15;
next assignment is `extent/sa/sarasvatirahasya-upanishad`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Sarasvatīrahasya Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/sarasvatirahasya-upanishad`. The
[evidence report](source-checks/2026-12-27-sarasvatirahasya-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 403764):
heading `॥ सरस्वतीरहस्योपनिषत् ॥` plus the opening
shloka `प्रतियोगिविनिर्मुक्तब्रह्मविद्यैकगोचरम्…`
and the `ॐ वाङ्मे मनसि प्रतिष्ठिता…` invocation, 33
numbered verses, and the terminal verse 33
(`इति यस्तु विजानाति स मुक्तो नात्र संशयः ॥ ३३
॥`) with the invocation and `॥ इति
सरस्वतीरहस्योपनिषत्समाप्ता ॥`. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 14; next assignment is
`extent/sa/bahvrca-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Bahvṛca Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/bahvrca-upanishad`.
The [evidence report](source-checks/2026-12-27-bahvrca-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 100784):
heading `॥ बह्वृच उपनिषत् ॥ ॥ अथ बह्वृचोपनिषत्
॥` plus the `ॐ वाङ्मे मनसि प्रतिष्ठिता…` invocation
and śānti, the opening shloka `बह्वृचाख्यब्रह्मविद्यामहाखण्डार्थवैभवम्…`,
9 numbered verses, and the terminal verse 9
(`इत्युपनिषत् ॥ ९ ॥`) with the invocation and
`॥ इति बह्वृचोपनिषत् ॥` — the witness carries no
`समाप्ता` word, recorded as its own closing form. No
register edit was needed. Outcome: **submitted** (one
attempt appended to `data/source-attempts.jsonl`; the task
moves to review). The ready list fell 171 → 13; next
assignment is `extent/en/muktika-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Muktikā Upaniṣad — English extent audit (submitted)

Ran the next ready assignment, `extent/en/muktika-upanishad`.
The [evidence report](source-checks/2026-12-27-muktika-upanishad-extent.md)
verifies the Muktikā section in the local Aiyar 1914 DJVU
text: listed 1st in the contents (Śukla-Yajurveda),
opening with Hanumān addressing Rāma at the end of His
Samādhi ("O Rama, Thou art Paramatma of the nature of
Sachchidananda…"), running through the vāsanā exposition
and the meditations on Rāma's reality, and closing
"Om-Tat-Sat is THE UPANISHAD" before Sarvasāra follows.
No omissions or duplicates were found, and no register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 12; next assignment
is `extent/sa/muktika-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Muktikā Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/muktika-upanishad`.
The [evidence report](source-checks/2026-12-27-muktika-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 333651):
opening shloka `ईशाद्यष्टोत्तरशतवेदान्तपटलाशयम्…`
plus pūrṇam prelude, verse 1
(`ॐ अयोध्यानगरे रम्ये रत्नमण्डपमध्यमे…`), 76
numbered verses, and the terminal verse 76 with
`ॐ सत्यमित्युपनिषत्` and `इति
मुक्तिकोपनिषत्समाप्ता ॥`. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 11; next assignment is
`extent/sa/rigveda-khilani` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Ṛgveda Khilāni — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/rigveda-khilani`.
The [evidence report](source-checks/2026-12-27-rigveda-khilani-extent-sa.md)
verifies the GRETIL TEI witness: header identifies the
Scheftelowitz edition (Tokunaga data entry, Grünendahl
TEI conversion), first verse line
`samaikṣiṣya.ūrdhva.mahasa.ādityena.sahiyasā./`, 1,314
`<l>` verse lines and 33 `<p>` prose elements across
seven top-level divisions (transliteration key,
Adhyāya/Anukramaṇī II–V, saṃhitā/araṇya closing,
Khila-Khila appendix), and the terminal colophon `iti
śrī ṛgvede śākalake śākhāyām daśama maṇḍale ṛgveda
khila sahitas saṃhitā araṇya sahitaś ca sampūrṇam
samāptam`. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 10; next assignment is
`extent/sa/sadvimsa-brahmana` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Ṣaḍviṃśa Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/sadvimsa-brahmana`.
The [evidence report](source-checks/2026-12-27-sadvimsa-brahmana-extent-sa.md)
verifies the Archive.org scan (0-based OBJECT indices):
OBJECT 0 opens with the Ṣaḍviṃśa Brāhmaṇa title, the
Śāyaṇa Vedaprakāśa reference, the invocation and the
first chapter; body OBJECTs 0–224 carry the Brāhmaṇa
with Śāyaṇa's commentary intermixed; OBJECT 224's tail
carries the completion markers (`षष्ठोऽध्यायः समातिः
॥ षटरात्राह्यण समाप्तम्‌ ॥`, one `समाप्तः`
occurrence, OCR-garbled but legible in outline), and
OBJECT 225 is a degraded OCR tail outside the selected
body. No register edit was needed. Outcome: **submitted**
(one attempt appended to `data/source-attempts.jsonl`;
the task moves to review). The ready list fell 171 → 9;
next assignment is `extent/sa/samavidhana-brahmana`
(priority 40). Reading checkpoint, packet inventory
(5,949 verses: 5,937 drafts, 12 evidence-backed first
passes) and independent-review count (0) are unchanged.
Build, source-plan check, source evaluation, research
cases, validator and all 17 tests passed; `git diff
--check` clean. Changes left local for review.

## 2026-12-27 · Sāmavidhāna Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/samavidhana-brahmana`.
The [evidence report](source-checks/2026-12-27-samavidhana-brahmana-extent-sa.md)
verifies the Burnell Vol. I scan (0-based OBJECT
indices): OBJECT 0 library cover, OBJECT 1 title page,
OBJECT 8–41 Introduction and manuscript notes, body
OBJECTs 42–143 opening `ATHA SAMAVIDHANABRAHMANAM.
Vāgīśī…` with the invocation and running Prathama
through Tritiya Adhyāya with Śāyaṇa's commentary in
Roman transliteration, OBJECT 143 closing colophon,
OBJECT 144–145 "CORRECTIONS AND ADDITIONS". No register
edit was needed. Outcome: **submitted** (one attempt
appended to `data/source-attempts.jsonl`; the task moves
to review). The ready list fell 171 → 8; next assignment
is `extent/sa/arseya-brahmana-kauthuma` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Ārṣeya Brāhmaṇa, Kauthuma — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/arseya-brahmana-kauthuma`. The
[evidence report](source-checks/2026-12-27-arseya-brahmana-kauthuma-extent-sa.md)
verifies the Tirupati 1967 scan (0-based OBJECT
indices): front matter OBJECTs 0–23, body OBJECT 24
opening with the Ārṣeya Brāhmaṇa title, the Śāyaṇa
Vedārthaprakāśa reference and the invocation, body
OBJECTs 24–291 (268 objects), OBJECT 291 carrying the
sixth chapter (`षष्ठोऽध्यायः`) with its colophon and
terminal commentary variants (`समाप्तम्‌` in the
tail), and OBJECT 292 beginning the critical-notes
back matter. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 7; next assignment is
`extent/sa/vamsa-brahmana` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Vaṃśa Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/vamsa-brahmana`.
The [evidence report](source-checks/2026-12-27-vamsa-brahmana-extent-sa.md)
verifies the two-OBJECT scan fragment (0-based indices):
OBJECT 0 opens with the namaskāra invocations and the
lineage list (Śarvadvatta, Śvadvatta, Rudrabhūti,
Trāta, Nigaḍa, Pāṇḍuvalki, Giriśmaṇa, Kāṭha,
Brahmavṛddhi, Mitracarṣaṇa, Supratīta, Bṛhaspati
Gupti, Bhavatrāta, Kṛsta, Śravaṇadatta…), OBJECT 1
continues (Vasiṣṭha, Samantra, Śaśa, Aruṇa, Dṛti,
Indrota, Vṛṣaśuṣma, Nikotthaka, Pratithi, Devatarā,
Śava, Agnibhu, Indrabhu, Mitrabhu…) ending mid-list at
item 24, with no legible colophon — a partial witness
as the register records. No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 6; next assignment is
`extent/sa/jaiminiya-arseya-brahmana` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Jaiminīya Ārṣeya Brāhmaṇa — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/jaiminiya-arseya-brahmana`. The
[evidence report](source-checks/2026-12-27-jaiminiya-arseya-brahmana-extent-sa.md)
verifies the Burnell 1878 scan (0-based OBJECT indices):
OBJECT 0 library cover, OBJECT 4 title page, OBJECT
8–13 Introduction (Burnell notes he had only the first
chapters of the Jaiminīya text), the body in Roman
transliteration through printed p. 30 (OBJECT 55)
including the appendix, OBJECT 55 closing
`Iti Arsheyam samaptam`, and OBJECT 56 "Corrections to
be made in the Text". No register edit was needed.
Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 5; next assignment is
`extent/sa/kathaka-brahmana-remnants` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Kāṭhaka Brāhmaṇa, remnants — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/kathaka-brahmana-remnants`. The
[evidence report](source-checks/2026-12-27-kathaka-brahmana-remnants-extent-sa.md)
verifies the ten-OBJECT scan fragment (0-based indices):
OBJECT 0 opens with `काठकब्राह्मणम्‌
श्राद्धाध्ययनब्राह्मणम्‌` and Gārgya Āruṇi's
prāṇāyaṇa (`ब्रह्मणे त्वा प्राणाय जष्टं
निवेदयामि…`), OBJECTs 0–9 carry the Śrāddha Brāhmaṇa
and Mekhalā Brāhmaṇa remnants, and OBJECT 9 ends with
the Mekhalā material and a garbled OCR footer, with no
legible terminal colophon — a partial witness as the
register records. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 4; next assignment is
`extent/sa/brahmabindu-upanishad` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Brahmabindu Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/brahmabindu-upanishad`.
The [evidence report](source-checks/2026-12-27-brahmabindu-upanishad-extent-sa.md)
verifies the GRETIL TEI witness: header identifies the
work as Brahmabindūpaniṣad, first verse line
`mana eva manuṣyāṇāṃ kāraṇaṃ bandhamokṣayoḥ /`,
22 verse markers `BrbUp_1` through `BrbUp_22` in
document order (45 `<l>` elements), and the terminal
verse `sarvānugrāhakatvena tad asmy ahaṃ vāsudeva //
BrbUp_22 //`. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 3; next assignment is
`extent/sa/sivasamkalpa-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Śivasaṃkalpa Upaniṣad — Sanskrit extent audit (submitted)

Ran the next ready assignment,
`extent/sa/sivasamkalpa-upanishad`. The
[evidence report](source-checks/2026-12-27-sivasamkalpa-upanishad-extent-sa.md)
verifies the GRETIL TEI witness: header identifies the
work as Śivasaṃkalpopaniṣad, stanza `ŚSU_1` opens with
`ye 'neda 'm bhūta 'm bhu 'vanaṃ bhaviṣya 't pa
'rigṛhītam amṛ 'tena sa 'rvam…`, 28 stanza divisions
`ŚSU_1` through `ŚSU_28` occur in document order (56
`<l>` elements, orig/reg choices preserved), and the
terminal stanza `ŚSU_28` closes with the Tryambaka
mantra. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 2; next assignment is
`extent/sa/mahanarayana-upanishad` (priority 40).
Reading checkpoint, packet inventory (5,949 verses:
5,937 drafts, 12 evidence-backed first passes) and
independent-review count (0) are unchanged. Build,
source-plan check, source evaluation, research cases,
validator and all 17 tests passed; `git diff --check`
clean. Changes left local for review.

## 2026-12-27 · Mahānārāyaṇa Upaniṣad, Taittirīya-associated witness — Sanskrit extent audit (submitted)

Ran the next ready assignment, `extent/sa/mahanarayana-upanishad`.
The [evidence report](source-checks/2026-12-27-mahanarayana-upanishad-extent-sa.md)
verifies the local Wikisource witness (oldid 400459):
opening `हरिः ॐ ॥ शं नो मित्रः शं वरुणः…
शं नो विष्णुरुरुक्रमः ॥` plus the invocation
(`नमो ब्रह्मणे । नमस्ते वायो । त्वमेव प्रत्यक्षं
ब्रह्मासि…`), the full Mahānārāyaṇa exposition, and
the terminal `इति महानारायणोपनिषत्समाप्ता ॥`.
Work identity kept separate from
Tripadvibhuti-Mahānārāyaṇa. No register edit was
needed. Outcome: **submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).
The ready list fell 171 → 1; next assignment is
`extent/sa/narayana-sukta` (priority 40). Reading
checkpoint, packet inventory (5,949 verses: 5,937 drafts,
12 evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check, source
evaluation, research cases, validator and all 17 tests
passed; `git diff --check` clean. Changes left local for
review.

## 2026-12-27 · Nārāyaṇa Sūkta — Sanskrit extent audit (submitted) — ready queue exhausted

Ran the final ready assignment,
`extent/sa/narayana-sukta`. The
[evidence report](source-checks/2026-12-27-narayana-sukta-extent-sa.md)
verifies the local Wikisource witness (oldid 37926):
opening verse 1 (`सहस्त्रशीर्षं देवं विश्वाक्षं
विश्वशंभुवम् । विश्वं नारायणं देवमक्षरं परमं
पदम् ॥१॥`), 12 numbered verses interleaved with
Marathi interpretation, and the terminal verse 12.
The page title "Narayanopanishad" is not evidence for
Muktikā member 18, per the register's identity
correction. No register edit was needed. Outcome:
**submitted** (one attempt appended to
`data/source-attempts.jsonl`; the task moves to review).

The ready queue is now exhausted: `source_plan.py
--check` reports `active: 148, missing_sa: 6,
missing_en: 76, ready: 0`, and `--next` returns
`{"queue": "supervisor_review"}`. All remaining work
awaits supervisor decisions on the submitted
defect/extent audits and the blocked sourcing tasks;
no further ready assignment exists. Reading checkpoint,
packet inventory (5,949 verses: 5,937 drafts, 12
evidence-backed first passes) and independent-review
count (0) are unchanged. Build, source-plan check,
source evaluation, research cases, validator and all 17
tests passed; `git diff --check` clean. Changes left
local for review.

## 2026-12-29 · Indra, sleep and review of 11ddf4e

[Study 8](../notes/research/008-indra-and-deep-sleep.md) follows Indra’s three returns, the qualification in 8.11.3 and the forgotten body in 8.12.3. The comparison includes Chāndogya 7, Bṛhadāraṇyaka 4.3 and Māṇḍūkya 5–7. Gauḍapāda’s answer is labelled separately. The evidence map adds one entity, five claims, 29 spans and five relations. No observation of a reader or independent review.

[Supervisor review](source-checks/2026-12-29-supervisor-review.md) holds the 308 attempts from Pi. Inspected all six register changes and selected reports. Restored the previous register and its generated coverage, flagged disputed evidence, retained the historical log and reopened only `extent/en/mandukya-upanishad`. The queue now shows 1 ready, 219 awaiting review and 88 blocked. Source presence remains 142 Sanskrit and 72 English across 148 identities. Reading inventory remains 5,949 with 5,937 drafts, 12 first passes and zero independent reviews.

Standalone build and validation passed including 501 vendor files. Plan, evaluation, cases, wrong-edition rejection and 22 unit tests passed. The five new tests cover Hume boundaries, Padapāṭha label placement, appendix and folio checks, Keith’s section opening and individual task links. These checks do not validate every report or interpretation.

## 2027-01-01 · Maitreyī and the knower

[Study 9](../notes/research/009-can-the-knower-be-known.md) compares Bṛhadāraṇyaka 2.4, 3.4, 4.3.23 and 30, and 4.5 in the Kāṇva witness. The Hume and Mādhavānanda readings of *na pretya saṃjñāsti* differ. The preceding verbs differ in the archived XML. No text or translation was silently changed. The new case adds one entity, five claims, 30 evidence spans and five relations. The passages on desire and departure in 4.4.1–7 supply the next test.

Source work remains separate. Pi’s Māṇḍūkya retry is open. The inventory remains 5,949 with 5,937 drafts, 12 first passes and zero independent reviews. No participant result or acquisition credit.

Standalone build and validation passed, including 501 source files and the local reader. The plan, source evaluation, generated cases, wrong-edition check, all 22 tests and the diff check passed.

## 2027-01-01 · Departure, karma and desire

[Study 10](../notes/research/010-what-follows-us.md) compares the cases in Bṛhadāraṇyaka 4.4 with the two tellings of Maitreyī’s conversation and selected passages in Kaṭha, Chāndogya and Muṇḍaka. Added one entity, six claims, 31 spans and seven relations. The external evidence discussion distinguishes resuscitation from personal survival and an information match from a demonstration of karma. The reported prior-life example is sourced to a secondary account.

No participant data or source imports. Pi’s separate retry remains open. The inventory remains 5,949 with 5,937 drafts, 12 first passes and zero independent reviews.

Standalone build and validation passed, including 501 vendor files. All 22 tests, source evaluation, plan, research cases, wrong-edition check and diff checks passed. All 523 local file references in the changed documents resolved.

## 2027-01-02 · Nachiketa’s choice

[Study 11](../notes/research/011-nachiketas-choice.md) compares the boy’s three requests and his refusal of substitutes with the distinction between the better and the pleasanter, the desire for immortality, and the release of desire. The reading of Kaṭha 4.1–2 as a progression is provisional. The question of who chooses in 2.23 remains open. Added one entity, six claims, 35 spans and six relations.

Pi’s Māṇḍūkya retry stays open. No source imports, personal observations or reading credit. The inventory remains 5,949 with 5,937 drafts, 12 first passes and zero independent reviews.

Standalone build and validation passed including 501 vendor files and the local reader. The plan, source evaluation, cases, wrong-edition check, 22 tests and diff checks passed. All 531 local file references in the changed documents resolved.
