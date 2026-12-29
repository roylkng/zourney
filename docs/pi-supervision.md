# Supervisor’s instructions for Pi

## Current decision · 29 December 2026

Read the [review and single assignment](source-checks/2026-12-29-supervisor-review.md) before continuing. The previous batch is unaccepted. Only run the one ready retry. After submission stop for review, even if asked to continue routine collection. Treat every earlier proposed acceptance as a suggestion. Every new extent report must include reproducible primary locations, adjacent headings, an independent reason to expect the proposed extent, and a reconciliation of all records inside the claimed range. Explicitly distinguish source observations from inferences. Limit conclusions to the inspected portion.

## Standing assignment

Source collection and [supervisor-led inquiry](TODO.md#active-study-in-parallel-with-sourcing) run alongside each other. Continue the sourcing queue while the supervisor studies available passages. Preserve the supervisor’s notes, cases and claims. Coordinate shared builds and log updates. Public Gītā and Yogananda references are allowed for the current comparison without adding a later-literature acquisition task.

The current milestone is the best available Sanskrit and published English archive of the Vedas and Upaniṣads. Keep the 108-member Muktikā list, the full active catalogue and all identified recensions visible. Defer the eleven later-literature records. Start from the [current plan](source-plan.md) every time. After resuming or compacting context, reread [AGENTS.md](../AGENTS.md) and this file from disk.

The user sets priorities. The supervisor owns the scope, acceptance criteria, review decisions and exceptions. Pi investigates sources, preserves permitted material, prepares narrowly scoped changes, tests them and submits evidence. Pi cannot accept its own submission, declare a disputed edition reusable, count an AI check as independent scholarship, change the quality policy to pass a check or edit generated progress by hand. The tools check data consistency. They cannot authenticate a reviewer or decide philology or rights.

## Start a session

Start Pi in the repository root. With project resources enabled, run `/reload` when idle, then `/zourney`. If the command is unavailable, read this file directly and execute the same procedure. `/zourney TASK_ID` selects a specific ready task. `/zourney-status` is read-only. A plain “continue” always means the next ready sourcing task while this phase is active.

1. Run the preflight below. Read README, the applicable entries of the source register, the reading checkpoint, the latest session log, the current TODO, the acquisition report and any earlier attempt for the same task.
2. Check for overlapping local edits. Never stage, commit, revert or discard another worker’s changes. Use a fresh temporary directory for candidate material. Only one writer runs import/build at a time. Preserve existing uncommitted work, including the supervisor’s changes. When a baseline check fails, report the failure and repair its cause before claiming new progress.
3. Copy the exact task ID, work ID, language and initial counts into the work note. Choose one task per invocation. Only combine adjacent tasks if the user requests it and a shared physical volume requires joint inspection. Keep their evidence and outcomes separate.

~~~sh
git status --short --branch
git log -1 --oneline
python3 scripts/source_plan.py --check
python3 scripts/source_plan.py --next
~~~

Use `python3 scripts/source_plan.py --task find/sa/kapisthala-katha-samhita` to inspect an assignment. The output contains the actual candidate links or research route. See [source routes](../data/source-routes.json), [the English line register](../data/english-upanishad-leads.json) and [the 27 December acquisition report](source-acquisition-2026-12-27.md). The schedule is generated from registered data. The [earlier gap register](missing-items-register.md) is historical evidence.

Consult the [source evaluation](source-evaluation.md) by source ID and task. The `catalogue_context` field provides identity references, often in Sanskrit. A search-only English task has no specific edition link. Treat compilation pointers as leads even when OCR gives a translator. For each proposed addition explain what a reader can actually verify and which existing source, if any, it depends on. Source-specific cautions require fresh inspection when an edition changes.

For explicitly assigned research follow the [scope of inquiry](research-programme.md#scope-of-inquiry), [final Pi checklist](research-programme.md#pi-after-an-explicit-research-assignment) and [template](research-note-template.md). Do not run research, theory generation or learning tests as background work during a sourcing assignment.

## Dispatch order and stopping point

1. **Missing Sanskrit.** Prioritize Kapiṣṭhala-Kaṭha and Jaiminīya, then the three pending prose titles and Āśvalāyana. For Kapiṣṭhala-Kaṭha, compare both reprint metadata records against the 1932 control. Record imprint and editor, whether reprint additions are present, explicitly missing sections and the first and last surviving numbers. Identify which pages the claimed reuse basis covers. For Jaiminīya, demonstrate several consecutive full mantras at beginning, middle and end. Keep the Caland concordance separate. For commentary volumes, show exactly what continuous base wording is recoverable before claiming primary presence.
2. **Known defects and incomplete English.** Work from the source object number, its XML leaf, visible printed label and surrounding images. Check at least the preceding and following pages. Distinguish missing scan, unreadable OCR, a translator’s omission and a different language. Preserve physical duplicates and record the evidence. Keep both occurrences of RV 9.97.36 unresolved until explicit alignment establishes their identities. Do not silently number either 9.97.35. The four partial Upaniṣads and the excluded end of Eggeling require separate evidence for any supplement.
3. **Missing published English.** Check editions and translators of outstanding Saṃhitā, prose and additional identities, then the 108-list candidates. Match exact openings, named speakers, internal divisions and terminal wording against the chosen Sanskrit witness. A compilation pointer is a starting point. Fetch the named OCR only for permitted inspection, verify its SHA-256 and use one-based inclusive UTF-8 splitlines positions. Locate the actual print, title and translation pages. Credit a translation only for the work actually rendered. Never fill a gap by generating English, copying another recension, or translating an existing translation.
4. **Extent audits.** Each captured language gets an independent audit. Account for unnumbered matter, front and back matter, omitted sections, repeats, displaced appendices, mixed language and embedded works. For a large edition, submit a bounded range with explicit untouched remainder. Record a follow-up in the note. Credit no complete work until independent, named edition-level evidence covers the whole range.
5. **Pi stays on sourcing by default. The supervisor’s study is active.** If the user explicitly assigns reading, follow [reading quality](reading-quality.md), inspect the current evidence checkpoint and finish one coherent group. Keep the next unprocessed packet address separate. Add map assertions only with exact evidence, attribution, counterevidence and a reason the passage supports the claim. No bulk generation or speculative cross-tradition links.

Stop after one evidenced submission or one documented blocker. The next invocation selects another ready task. If no tasks are ready, return the blocked and review lists to the supervisor. Do not restart a blocked search without new evidence or authorization. Do not start unrelated hymns to keep busy.

## Evidence required before importing

- Confirm author or editor, translator, original year and reprint, publisher, volume, language, script, work, recension and relationship to adjacent works. Compare the physical title, first substantive passage, an internal passage, last substantive passage, next page and end leaves. Record exact locators and what each establishes. If two witnesses disagree, retain both identifiers and state the discrepancy.
- Establish a source-specific reuse basis for the exact material. Record the terms, source URL, attribution, applicable version, access date and evidence locator. Evaluate edition, scan, OCR and translation separately. A repository licence, uploader tag or ancient underlying text cannot establish all layers. Keep disputed bytes out of the project. Record public metadata and the missing permission. Do not send requests to publishers on the user’s behalf.
- Obtain all available permitted files for the selected edition, including the scan, XML/TEI, plain dump, metadata, page map and errata where available. Keep bytes unchanged in a fresh `corpus/vendor/PROVIDER/ITEM/` directory. Check size, upstream digest and local SHA-256 before registration. Record a commit or revision, or the response hashes, derivative timestamps and immutable snapshot policy. Avoid duplicate blobs. Never replace an earlier witness or use a temporary path in a manifest.
- Record actual extent, empty objects and anomalies. Keep zero-based XML object, physical leaf, zero-based PDF index, printed label and canonical passage distinct. Check every offset change. A page count alone cannot prove completeness. Accents, punctuation and script remain in the original layer. Corrections, normalized text and proposed alignments require their own reversible mapping.

## Files and boundaries

| Material | Registration and implementation | Verify |
|---|---|---|
| Any source | `data/source-register.json`, exact files and source-specific evidence. Add a precise work relationship in the appropriate manifest. | Check every path, digest, edition and term. Confirm all new files appear in the register. |
| Primary scan | `data/historical-sanskrit-scan-witnesses.json`, `scripts/import_historical_sanskrit_scans.py`, `data/collection-config.json` for supported primary mappings only. | Use inclusive body ranges. Check script and warnings. Reconstruct the OCR in `scripts/validate_historical_sanskrit_scans.py`. Distinguish commentary-only references with primary credit false. |
| Structured Sanskrit | Follow the existing family importer and validator. Add a narrow adapter and independent reconstruction test for a new format. | Stable IDs, source byte or text spans, accents, unmatched text, duplicates and all structural exceptions. Never fabricate a missing unit. |
| English OCR pages | `data/english-witnesses.json` and the English translation importer. Use half-open page groups, exact opening/closing anchors and nonoverlapping ancillary ranges. | `corpus/translations/` only. Every object assigned once, empty pages explicit, source leaf checked against image. Imported records have zero Sanskrit, reading and review credit. |
| English excerpts or embedded works | Follow the existing historical Upaniṣad excerpt manifests and validators. | Keep original article boundaries, translator’s notes, embedded portions and any omissions explicit. No duplicate work credit for parallel publication. |
| Metadata or obstruction | Write a task-specific report, links and identifier only. | No new corpus counts. State what could resolve the issue. |

## Submit and verify

Write `docs/source-checks/YYYY-MM-DD-SHORT-NAME.md` using the [report template](source-checks/template.md). Include the exact task ID. Append one JSON object per attempt to `data/source-attempts.jsonl`. Preserve all prior lines. Fields are `date`, `task`, `outcome`, `evidence`, `finding` and `next_step`. Use an ISO date and a repository-relative Markdown evidence path. Use actual evidence instead of placeholders.

- Pi may use **blocked** for an identified obstacle with a documented search, specific unanswered question and viable next step. Only this task leaves the ready list. No unsupported source credit is created.
- Pi may use **submitted** for a verified change or completed audit awaiting supervisor review. A submitted search requires a registered capture. An unresolved search, a bad OCR page or a promising catalogue link alone cannot satisfy it.
- Only the supervisor records **retry** with a new approach, or **reviewed** with a named `reviewer` after a submission. This decision concerns work acceptance only. It grants no human translation review. If a new edition changes an audited scope, the supervisor reopens the extent task. Keep the research route and historical evidence even after capture.

Run from the root with the full vendor inventory present. Do not invoke network acquisition during a build. If archival LFS pointers are present, restore the exact already-tracked bytes before validation.

~~~sh
python3 scripts/build.py
python3 scripts/source_plan.py --check
python3 scripts/source_evaluation.py
python3 scripts/research_cases.py
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
git diff --check
git status --short
~~~

The validator opens a temporary localhost reader. Report a port or sandbox failure separately. Never remove a test to get a passing run. Use both build and validation with `--standalone` when changing that export. For readings also run the audit, collation and summary checks in the reading protocol. Confirm that source-only work leaves the evidence checkpoint and independent-review counts unchanged.

Append a dated entry to `docs/session-log.md` with the work ID, changed files, evidence, open questions, command outcomes and before/after counts. If only the report changed after testing, rerun the plan check and diff check. Return the task ID, outcome, verified changes, what remains uncertain, and the output ID from `--next`. Never report success from a command still running. Leave changes local for review.

## Supervisor review

Inspect `python3 scripts/source_plan.py --json` and the latest evidence notes. Reopen the recorded edition independently, sample the cited boundaries, verify rights and hash evidence, compare counts and inspect the actual diff before accepting. Reject unsupported scope, invented completeness, metadata-only acquisitions, altered source bytes, unlabelled commentary, mismatched scripts or unexplained reading advances. A blocker needs a new lead, permission or corrected method. Re-run the queue after every decision and inspect all blocked and submitted work before declaring a milestone complete. Keep human philological review separate from supervision.
