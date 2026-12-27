# Zourney review, 27 December 2026

> This review describes commit `4b152c7` before repairs. See the [session log](session-log.md) for fixes and the [current work list](TODO.md) for the next passage. Code line references apply to the reviewed revision.

**Keep the archive. Pause bulk Rigveda interpretation and checkpoint advancement.** At commit `4b152c7` the collection supports finding and checking texts. The reading pipeline also accepts untranslated Sanskrit, incorrect grammar and unfinished English as completed first passes. Using those entries to teach Sanskrit or infer connections between texts would spread the errors.

This is an AI audit of the repository and its checks. The counts cover every existing Rigveda packet. Linguistic judgments come from selected passages, the preserved witnesses, historical translations and the references linked below. No passage has gained independent human review. There is no defensible corpus-wide translation accuracy percentage or measurement of an individual learner's progress here.

## What the numbers mean

I rebuilt in a temporary copy and ran `scripts/validate.py`, `scripts/collate_reading_sources.py` and `scripts/audit_gretil_rigveda_witnesses.py` with Python 3.14. All passed. Validation checked 475 vendor files, 53,205 structured records and the offline reader and HTTP API. The regenerated data matched the checked-in data. I also checked the 5,829 verse IDs against the start of the normalized Rigveda and compared their stored Padapāṭha units with a fresh extraction using the project parser. The IDs and unit sequences agree. A shared parser can share an error.

The packets cover 602 of 1,028 hymns and 5,829 of 10,552 verse positions (55.2%). They map 95,190 teaching entries to 95,186 source units. Treat `rv.07.087.01` as the **next unprocessed address**. The record of completed readings needs reassessment.

| Maṇḍala | Packet verses | Same tokens as Sanskrit | Same tokens as ordered glosses | Translation with ellipsis | Verses flagged by any check |
|---|---:|---:|---:|---:|---:|
| 1 | 2,006 | 586 | 0 | 0 | 1,610 |
| 2 | 429 | 429 | 0 | 0 | 429 |
| 3 | 617 | 617 | 0 | 0 | 617 |
| 4 | 589 | 589 | 0 | 0 | 589 |
| 5 | 727 | 0 | 262 | 0 | 264 |
| 6 | 765 | 0 | 360 | 0 | 381 |
| 7 through 7.86 | 696 | 0 | 384 | 305 | 541 |
| **Total** | **5,829** | **2,221** | **1,006** | **305** | **4,431** |

Reproduce the table and get a per-verse repair queue with [the read-only audit](../scripts/audit_reading_quality.py).

```sh
python3 scripts/audit_reading_quality.py
python3 scripts/audit_reading_quality.py --queue
```

- The comparison uses ordered Unicode word tokens after case-folding and NFC normalization. It ignores punctuation and separators while retaining letters and diacritics. The gloss comparison also removes the literal labels `(uncertain)` and `(attached gloss retained)`.
- **2,221 translations (38.1%) simply repeat the Sanskrit tokens**, including every entry in books 2–4. The first match is RV 1.34.6. Even a useful word ledger cannot substitute for the missing English.
- The three translation checks together flag 3,364 distinct verses. Of the 305 with ellipses, 168 also match the gloss sequence. All 63 verses in the last ten hymns, RV 7.77–86, contain ellipses. A literal translation can follow source order. Ellipses and gloss matches warrant inspection.
- The last column also includes 770 blank glosses, 18,000 glosses containing only “uncertain”, 906 glosses with ellipses, and the pronoun tests below. These are entry counts. The combined queue contains **4,431 distinct verses in 552 hymns**. Honest uncertainty is valuable. The queue measures review workload, and unflagged verses have no presumption of correctness.

## What a learner would actually learn

| Passage | Finding and consequence |
|---|---|
| [RV 1.1.1](../notes/rigveda/01.001.md) | A useful model. The study identifies the speaker through *īḷe*, relates the accusative descriptions to Agni and explains competing attachments of *yajñasya*. The reader can test the English against the sentence. Compare [Macdonell, A Vedic Reader, Agni](https://peachf.org/images/Dharmic/HinVedicReaderMacdonell.pdf#page=33). |
| [RV 1.7.1](../data/readings/rv-01-007.json) | A fluent-looking miss outside the automatic queue. “Seek with their rays” and “follow” need rechecking. The repeated *indram*, singers and reciters support praise. The stored Griffith rendering and [Wilson with commentary](https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc828932.html) support that reading. Revisit *arkebhiḥ* and *anūṣata* before building on this hymn. |
| [RV 1.164.46](../data/readings/rv-01-164.json) | The note declares “A statement about the one god.” The glosses for *sat* and *vadanti* are empty, *ekam* is “uncertain”, and the translation repeats Sanskrit. Explain who speaks, what is called one and what the several names do. Compare 1.164.45–47 before proposing a theological reading. |
| [RV 3.62.10](../data/readings/rv-03-062.json) | The Gāyatrī entry repeats the Padapāṭha. Both *bhargaḥ* and *pra-codayāt* receive “uncertain”. The generic note fails to explain Savitṛ or the relation between the two clauses. [Translating the Gāyatrī-Mantra](https://orca.cardiff.ac.uk/id/eprint/157746/1/63fe0d551bfab.pdf) shows why alternative readings deserve an argument. |
| [RV 5.1.1](../data/readings/rv-05-001.json) | “Awake, O Agni” makes an imperative and a vocative out of *abodhi agniḥ*. In this witness Agni is the subject who has awakened or been kindled. The vocative would be *agne*. This changes the opening scene. Compare [Wilson, 5.1.1](https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc832865.html) and the archived Griffith hymn. |
| [RV 6.60.1](../data/readings/rv-06-060.json) | “He-protected, the-obstacle” reverses the action of *śnathad vṛtram*. Compare the interpretation of overcoming the adversary in [Griffith, 6.60.1](https://indike.org/pramana/in.veda.samhita.rg%2Avnh.6.60). The choice of English for *vṛtra* can remain open while correcting the verb. |
| [RV 7.86.4](../data/readings/rv-07-086.json) | The packet gives *āgaḥ* as “you have come” and *jighāṃsasi* as “he longs for”. The first is an offence here. The second is a second-person desiderative of √han. A provisional sense of the opening is “Varuṇa, what was my gravest offence, that you wish to kill your singer, your friend?” This connects the enquiry in verse 3 to the plea for release in verse 5. See [Macdonell, p. 138](https://peachf.org/images/Dharmic/HinVedicReaderMacdonell.pdf#page=168) and [Wilson, 7.86.4](https://www.wisdomlib.org/hinduism/book/rig-veda-english-translation/d/doc835297.html). |

The same grammatical error recurs widely. The ledger renders *tvam* (singular) as “you two” 57 times, *yūyam* (plural) as “you two” or “you two men” 72 times, and *vayam* (plural) as “we two” 15 times. The RV 7.86.8 entry even labels *yūyam* plural while giving a dual gloss. Compare [Whitney's personal pronoun tables](https://en.wikisource.org/wiki/Sanskrit_Grammar_%28Whitney%29/Chapter_VII). Use these 144 entries as regression cases.

**A better model for understanding already exists.** [Māṇḍūkya 5 and 7](../notes/upanishads/mandukya.md) put *prajñānaghana* in the description of deep sleep and negate it in the description of the fourth. The [assertion records](../data/knowledge/assertions.jsonl) preserve evidence against equating ordinary dreamless blankness with the fourth. That is a specific conclusion a reader can examine and revise. The whole claim layer still has four entities, nine assertions, sixteen evidence spans and six relations, last changed in `d8281fa`. Meanwhile 35,591 of 35,771 entries in books 5–7 use the surface form as the lemma. Some matches are legitimate. Treat the generated lemma graph as a draft index until inflected forms have been checked.

## Why the checks pass

1. **Completion follows field presence.** [build.py](../scripts/build.py#L368) counts a truthy translation, then [sets the checkpoint](../scripts/build.py#L423) from every reading ID. [validate.py](../scripts/validate.py#L258) checks positions and mapping against each packet's own reference. Its [generated-data check](../scripts/validate.py#L431) accepts any nonempty rendering for completion. The [reader](../web/library/app.js#L296) labels it “Original project translation”. In 94,676 entries the link called “Lexical / grammatical reference” matches the verse's Padapāṭha URL, which establishes the supplied form alone.
2. **The assembler overstates its checks.** In a disposable RV 7.86 input I swapped the first two word objects, cleared the verse notes and reduced the translation to one Sanskrit word. [The assembler](../scripts/assemble_rigveda_packet.py#L185) attached the analysis of *tu* to *dhīrā*, emitted the claim that no content had been invented, and wrote the packet. Segmental collation passed on that test packet. It checks source text. The production files were untouched. Validate the authored identifier, source form and position before merging, and report only checks actually performed.
3. **The 90 “missing” Saṃhitā verses exist.** Both [acquisition](../scripts/acquire_gretil_rigveda.py#L51) and [audit](../scripts/audit_gretil_rigveda_witnesses.py#L35) require a trailing segment letter. Full lines without that suffix occur 61 times in book 1 and 29 times in book 7. See [RV 1.65.1](../corpus/vendor/gretil/rigveda/rv_hn01u.htm#L1657) and [RV 7.17.1](../corpus/vendor/gretil/rigveda/rv_hn07u.htm#L394). All 29 affected book 7 verses claim absence from all three witnesses even though both VedaWeb versions also have text. [Collation](../scripts/collate_reading_sources.py#L142) skips those IDs, so its pass covers 5,800 verses and 11,600 comparisons. The [assembler](../scripts/assemble_rigveda_packet.py#L205) also looks up a verse suffix instead of the full key for segment labels, leaving the list empty even on 2,159 newer verses with reference text.
4. **The older comparison is partly circular.** All 3,581 reference strings from RV 1.7 through 4.58 exactly equal the joined accented VedaWeb Aufrecht segments, despite the GRETIL label. In 745 cases they differ from the stored unaccented GRETIL witness even after the project's `continuous()` normalization. Compare [GRETIL 1.8.5](../corpus/vendor/gretil/rigveda/rv_hn01u.htm#L258) and [Aufrecht](../corpus/vendor/vedaweb/rigveda/versions/aufrecht.csv#L149). This includes notation differences. It establishes a provenance problem, not 745 substantive textual variants. Derive each side from the indicated vendor bytes.
5. **Other audit labels need correction.** The [audit](../scripts/audit_gretil_rigveda_witnesses.py#L257) treats internal *iti* as a separator even in *aditiḥ* (89 instances) and *aditim* (33). Its `exact_matches` counts similarity at or above 0.80. Keep the threshold for triage and separately measure equality. The two [RV 9.97.36 markers](../corpus/vendor/gretil/rigveda/rvpp_09u.htm#L1638) really do occur. The parser appends them under one key. Preserve both occurrences and block assembly there until the missing 35 and duplicated 36 have an explicit alignment.

To reproduce the Saṃhitā findings from the repository root, this diagnostic accepts an optional segment letter in memory and leaves the archive unchanged.

```python
import json, re, sys
from pathlib import Path
sys.path.insert(0, "scripts")
import audit_gretil_rigveda_witnesses as audit
import collate_reading_sources as col

audit.SAMHITA_LABEL = re.compile(r"RV_(\d+),(\d{3})\.(\d{2})([a-z]?)\b")
texts = {f"rv.{m:02d}.{k}": rows for m in range(1, 11)
         for k, rows in audit.read_samhita(m).items()}
with open("corpus/normalized/rigveda.jsonl", encoding="utf-8") as source:
    assert set(texts) == {json.loads(line)["id"] for line in source}
print(len(texts), sum(not row["label"] for rows in texts.values() for row in rows))
versions, _ = col.read_sources()
same = different = present = 0
for path in Path("data/readings").glob("rv-*.json"):
    for verse in json.loads(path.read_text(encoding="utf-8"))["verses"]:
        key = verse["id"]
        ref = verse["samhita_unaccented_reference"]
        raw = " ".join(row["text"].rstrip("|").strip() for row in texts[key])
        if "rv.01.007.01" <= key < "rv.05.":
            same += ref == " ".join(row["text"] for row in versions["aufrecht"][key])
            different += col.continuous(ref) != col.continuous(raw)
        if verse.get("samhita_reference_absent"):
            present += bool(raw and all(any(row["text"].strip() for row in edition[key])
                                        for edition in versions.values()))
print(same, different, present)
```

Expected output at the reviewed commit is `10552 90` followed by `3581 745 29`. Identifier coverage alone cannot certify readings.

## Collection and direction

- **Keep collecting and verifying sources.** [Scope](../data/study-scope.json) and [working instructions](../AGENTS.md) prioritize acquisition. [TODO](TODO.md) records a later choice to finish the Rigveda in depth. Respect that reading order while assigning source work separately. The last change under `corpus/translations/` was `3343d78` on 14 December. The dominant subsequent activity was packet production.
- **Use the historical English as attributed comparisons.** [Coverage](english-coverage.md) gives Sanskrit presence for 10/12 named Saṃhitā targets and English for 5/12. All 108 Muktikā names have some Sanskrit, 22 have structured passages, and 61 have some English, including four known partial cases. All 13 principal selections have English material. Among 7,910 English records, 6,730 are OCR pages. [Hume's Māṇḍūkya](../corpus/translations/ia-hume-thirteen-upanishads-1921.jsonl), record ending `page0413`, has “thiid” and distorted Sanskrit. Preserve OCR and record corrections against scans separately. [Griffith](../corpus/translations/rigveda-griffith-wikisource.jsonl) provides a useful cross-check for the hymns above. His omission at 1.179, the distinct Wilson supplement and the book 8 numbering issue illustrate why every comparison needs a verified locator.
- **Reconcile five prose identities.** The [bilingual register](../data/english-coverage.json) reports 13/23 Sanskrit presences and 5/23 English. Seven later primary scans have work IDs in the source register but lack [source-to-work mappings](../data/collection-config.json). Five otherwise unmapped targets have 543 source views between them in [current coverage](current-vedic-coverage.md) — Ārṣeya, Ṣaḍviṃśa, Chāndogya, Vaṃśa and Kāṭhaka remnants. Review the fragment identifications before counting them or searching for them again.
- **Restore a reliable handoff.** HEAD's message claims 6,369 verses. The files contain 5,829. README gives RV 5.3 as next and the checked-in validation and collation snapshots cover 60 verses. The exact Ārṣeya PDF is now tracked through Git LFS despite the open TODO. A fresh remote download was not tested. Commit `000e73b` removed 9,540 lines from the session log and replaced much of it with TODO text. Recover the useful history from its parent, preserve subsequent corrections and keep future session entries separate from generated totals.

## Recommended next assignment

> Pause new Rigveda packets at the present address. Preserve all source bytes, existing drafts and revision history. Separate extracted text, draft glosses, contextual translation, cited comparison and named human review in the reader and progress reports. Test the checks against copied Sanskrit, a swapped word, an ellipsis, a false witness gap and a legitimate unresolved reading. Recheck RV 1.1 as a baseline, then repair 1.7 in sequence. Use 1.164.46, 3.62.10, 5.1.1, 6.60.1 and 7.86.3–6 as test cases across the archive. Return the before/after evidence and outstanding questions before producing more hymns.

For each pilot verse, require a readable rendering, a clause-by-clause explanation of who does what, evidence for consequential grammar, a located published comparison and a reason for disagreements. Mark a missing answer explicitly. Keep genuine ambiguities visible. Ask a qualified Vedic Sanskrit reader to assess a sample before scaling. A second AI pass can challenge the analysis without increasing the human review count.

In parallel, prioritize the 47 absent and four partial English Upaniṣad witnesses, document the Jaiminīya and Kapiṣṭhala-Kaṭha access and extent limits, and verify scan defects. Measure progress by newly verified source spans, corrected readings, resolved questions with evidence and reviewed samples. Resume sequential reading in small batches once known failures stop receiving completion credit.
