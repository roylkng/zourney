# Active work

<!-- reading-summary -->
Packet inventory includes 5,949 verses. Of these, 5,937 are drafts and 12 have evidence-backed first passes. Independent human reviews total 0.

Next reading to check is `rv.01.002.04`. The first address without a packet is `rv.07.104.01` (inventory only).
<!-- /reading-summary -->

## Current assignment for Pi

Read the [corrections to Pi’s batch](source-checks/2026-12-29-supervisor-review.md). Recheck only `extent/en/mandukya-upanishad` as specified there. Stop after the report for supervisor review. No other assignment is ready.

Follow [the supervision guide](pi-supervision.md) and [the generated plan](source-plan.md). Run `python3 scripts/source_plan.py --next` from the project root. Complete one ready sourcing task per session. The reading address above is a checkpoint for explicitly assigned reading.

- Keep unresolved rights and unavailable editions on the record. The [latest acquisitions](source-acquisition-2026-12-27.md) include two primary scan selections, two commentary references and one English translation.
- Use [the English candidate locators](../data/english-upanishad-leads.json) and [research routes](../data/source-routes.json). Check each lead against the actual Sanskrit and published edition. Reassess the [Sāmaveda leads](samaveda-prose-candidates.md) in light of the Burnell imports.
- Record outcomes in [the attempt log](../data/source-attempts.jsonl) with [evidence](source-checks/template.md). Check the supervisor review list before repeating a search.

## Active study in parallel with sourcing

[Study 1](../notes/research/001-after-stillness.md) and [the sleep comparison](sleep-and-self-inquiry.md) are ready to read. The working interpretation and the strongest objection are in [the cases](research-cases.md). The seven-day reflection is optional and private. No observations have been collected.

[Study 2 · What do we owe someone who is hungry?](../notes/research/002-hunger-and-friendship.md) compares Ṛgveda 10.117 and Taittirīya 1.11, 2.2 and 3.6–10. Revisit the identity of the second giver in 10.117.4 when an independent rendering and a Vedic lexicon are available. The shift from making a friend to denying the name survives both English readings. The promise of prosperity occurs four times, which weakens its force as evidence for a distinctive consequence of bliss.

[Study 3 · What can we honestly say we know?](../notes/research/003-what-can-we-know.md) compares the seven verses of Ṛgveda 10.129 with the Kena. Before treating the standalone Kena and Jaiminīya Upaniṣad Brāhmaṇa as equivalent, check the different endings at Kena 2.1 and 2.3 against a critical apparatus. Keep the captured texts intact. The shorter wording is already in the Sanskrit Library input at `/lines/2923`.

[Study 4 · Can something come from nothing?](../notes/research/004-being-and-nonbeing.md) compares Chāndogya 3.19 and 6.1–3 with Taittirīya 2.6–8 and Ṛgveda 10.72 and 10.129. The rival positions differ over the beginning. Whether *asat* denotes absolute absence is harder to establish. Keep Hume’s cross-references and Śaṅkara’s reconciliation separate from the passages.

[Study 5 · What can the seed and salt tell us about ourselves?](../notes/research/005-seed-and-salt.md) distinguishes what Śvetaketu can check from his father’s claim about the self. The note records a proposed reading at 6.13.2 and two translations of the refrain. The archived spelling is intact.

[Study 6 · When should we trust a teacher?](../notes/research/006-trusting-a-teacher.md) considers Chāndogya 6.14–16. The bedside question recurs in 8.6.4, and the closing formula also ends 6.7. Neither tells us which argument persuaded the student. The interpretation of release in the commentary has a distinct role from the primary dialogue.

[Study 7 · What was missing from Nārada’s learning?](../notes/research/007-what-narada-knew.md) follows the request to cross sorrow in 7.1.3 to the closing description in 7.26.2. The study records a change in our interpretation of hospitality and offers a private reflection. We have no observation of a change in conduct.

[Study 8 · Why did Indra come back after the lesson on deep sleep?](../notes/research/008-indra-and-deep-sleep.md) separates recall, failure to recognize oneself, and the absence of a second object. Keep Gauḍapāda’s account of sleep in seed form distinct from Māṇḍūkya 5–7.

[Study 9 · Can the knower be known?](../notes/research/009-can-the-knower-be-known.md) compares Maitreyī’s two dialogues with Uṣasta’s challenge and the two reasons given for seeing without an object. Preserve the verb difference between Bṛhadāraṇyaka 2.4.12 and 4.5.13 pending an edition check.

[Study 10 · What follows us when we die?](../notes/research/010-what-follows-us.md) distinguishes the departing self, its companions and the different outcome for the person free of desire. Keep the commentary on prior impressions distinct from autobiographical memory. The external reports concern separate empirical questions.

[Study 11 · Can the desire for freedom help end desire?](../notes/research/011-nachiketas-choice.md) tests the role of aspiration against Kaṭha 2.1–4, 4.1–2 and 6.14–18. The shift from wanting to knowing is a possible reading, with no claim that the same person appears in both verses.

**Next supervisor study · Who chooses whom?** Compare [Kaṭha 2.23–24](../corpus/normalized/katha-upanishad.jsonl#L52-L53) with [Muṇḍaka 3.2.2–4](../corpus/normalized/mundaka-upanishad.jsonl#L55-L57). Trace the pronouns in *yam evaiṣa vṛṇute* and the following line before consulting the translations. State the strongest case for each direction of choice and explain what remains for the seeker to do. Keep editorial insertions, the commentator’s interpretation and the primary wording distinct.

## Supervisor review

Use the [source evaluation](source-evaluation.md) for current limitations. Track the Mahānārāyaṇa reader gap, unresolved scan terms and the need for independent controls in the [research programme](research-programme.md). The supervisor leads synthesis. Pi continues one source assignment per invocation unless explicitly assigned a study.

## Reading backlog

Bulk generation remains paused. See [the review](repository-review-2026-12-27.md) and [the reading protocol](reading-quality.md). Keep both occurrences of Padapāṭha 9.97.36 blocked pending explicit alignment. Preserve older Aufrecht comparisons as historical records until checked directly against GRETIL. Draft lexical edges remain research leads.

## Previous work

Historical milestones and superseded instructions are available at Git revision `084c756:docs/TODO.md`. For current totals use [coverage](coverage.md). The exact Ārṣeya scan is tracked via Git LFS. Run `git lfs pull` on a new clone with pointer files.
