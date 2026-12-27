# Active work

<!-- reading-summary -->
Packet inventory includes 5,949 verses. Of these, 5,937 are drafts and 12 have evidence-backed first passes. Independent human reviews total 0.

Next reading to check is `rv.01.002.04`. The first address without a packet is `rv.07.104.01` (inventory only).
<!-- /reading-summary -->

## Current assignment for Pi

Follow [the supervision guide](pi-supervision.md) and [the generated plan](source-plan.md). Run `python3 scripts/source_plan.py --next` from the project root. Complete one ready sourcing task per session. The reading address above is a checkpoint for explicitly assigned reading.

- Keep unresolved rights and unavailable editions on the record. The [latest acquisitions](source-acquisition-2026-12-27.md) include two primary scan selections, two commentary references and one English translation.
- Use [the English candidate locators](../data/english-upanishad-leads.json) and [research routes](../data/source-routes.json). Check each lead against the actual Sanskrit and published edition. Reassess the [Sāmaveda leads](samaveda-prose-candidates.md) in light of the Burnell imports.
- Record outcomes in [the attempt log](../data/source-attempts.jsonl) with [evidence](source-checks/template.md). Check the supervisor review list before repeating a search.

## Active study in parallel with sourcing

[Study 1](../notes/research/001-after-stillness.md) and [the sleep comparison](sleep-and-self-inquiry.md) are ready to read. The working interpretation and the strongest objection are in [the cases](research-cases.md). The seven-day reflection is optional and private. No observations have been collected.

[Study 2 · What do we owe someone who is hungry?](../notes/research/002-hunger-and-friendship.md) compares Ṛgveda 10.117 and Taittirīya 1.11, 2.2 and 3.6–10. Revisit the identity of the second giver in 10.117.4 when an independent rendering and a Vedic lexicon are available. The shift from making a friend to denying the name survives both English readings. The promise of prosperity occurs four times, which weakens its force as evidence for a distinctive consequence of bliss.

**Next supervisor study · What can we honestly say we know?** Read all seven verses of [Ṛgveda 10.129](../corpus/normalized/rigveda.jsonl#L10240-L10246) before interpreting its final questions. Mark each speaker, what is asserted, what is asked and who could know. Compare [Kena 2.1–3](../corpus/normalized/kena-upanishad.jsonl#L10-L12) in the context of the whole dialogue. Test the strongest objection to treating both as simple declarations of ignorance. Check the Sanskrit against named renderings, preserve meaningful disagreements and give an example where suspending judgment would be a mistake. Keep the reading checkpoint and acquisition queue separate.

## Supervisor review

Use the [source evaluation](source-evaluation.md) for current limitations. Track the Mahānārāyaṇa reader gap, unresolved scan terms and the need for independent controls in the [research programme](research-programme.md). The supervisor leads synthesis. Pi continues one source assignment per invocation unless explicitly assigned a study.

## Reading backlog

Bulk generation remains paused. See [the review](repository-review-2026-12-27.md) and [the reading protocol](reading-quality.md). Keep both occurrences of Padapāṭha 9.97.36 blocked pending explicit alignment. Preserve older Aufrecht comparisons as historical records until checked directly against GRETIL. Draft lexical edges remain research leads.

## Previous work

Historical milestones and superseded instructions are available at Git revision `084c756:docs/TODO.md`. For current totals use [coverage](coverage.md). The exact Ārṣeya scan is tracked via Git LFS. Run `git lfs pull` on a new clone with pointer files.
