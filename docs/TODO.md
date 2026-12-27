# Active work

<!-- reading-summary -->
Packet inventory includes 5,939 verses. Of these, 5,927 are drafts and 12 have evidence-backed first passes. Independent human reviews total 0.

Next reading to check is `rv.01.002.04`. The first address without a packet is `rv.07.103.01` (inventory only).
<!-- /reading-summary -->

## Current assignment for Pi

Follow [the supervision guide](pi-supervision.md) and [the generated plan](source-plan.md). Run `python3 scripts/source_plan.py --next` from the project root. Complete one ready sourcing task per session. The reading address above is a checkpoint for explicitly assigned reading.

- Keep unresolved rights and unavailable editions on the record. The [latest acquisitions](source-acquisition-2026-12-27.md) include two primary scan selections, two commentary references and one English translation.
- Use [the English candidate locators](../data/english-upanishad-leads.json) and [research routes](../data/source-routes.json). Check each lead against the actual Sanskrit and published edition. Reassess the [Sāmaveda leads](samaveda-prose-candidates.md) in light of the Burnell imports.
- Record outcomes in [the attempt log](../data/source-attempts.jsonl) with [evidence](source-checks/template.md). Check the supervisor review list before repeating a search.

## Supervisor review and later research

Use the [source evaluation](source-evaluation.md) for current limitations. Track the Mahānārāyaṇa reader gap, unresolved scan terms and the need for independent controls in the [research programme](research-programme.md). When synthesis is explicitly authorized, begin with [the Māṇḍūkya question](research-cases.md). No change to sourcing priority.

## Reading backlog

Bulk generation remains paused. See [the review](repository-review-2026-12-27.md) and [the reading protocol](reading-quality.md). Keep both occurrences of Padapāṭha 9.97.36 blocked pending explicit alignment. Preserve older Aufrecht comparisons as historical records until checked directly against GRETIL. Draft lexical edges remain research leads.

## Previous work

Historical milestones and superseded instructions are available at Git revision `084c756:docs/TODO.md`. For current totals use [coverage](coverage.md). The exact Ārṣeya scan is tracked via Git LFS. Run `git lfs pull` on a new clone with pointer files.
