# How to repair a Rigveda reading

Read the whole hymn in the selected witness before changing a verse. Start with `next_passage` in [the checkpoint](../data/reading-checkpoint.json). Its separate `next_unprocessed_passage` only describes inventory. The [December review](repository-review-2026-12-27.md) explains the reset.

## For Pi

Start Pi in the repository root. The [supervision guide](pi-supervision.md) assigns sourcing by default. Run `/reload` when idle. Use this reading protocol only for explicitly assigned reading. The project prompt template is optional and requires project resource loading. Root [AGENTS.md](../AGENTS.md) supplies standing instructions. [Pi configuration](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/configuration.md) explains context and trust. A running turn can retain older instructions.

## Acceptance example

Use [the nine passages in RV 1.1](../data/readings/rv-01-001.json) as examples. Keep every source spelling and accent in the vendor layer. Work from the Sanskrit first, then compare a located published rendering. Never pass a published translation off as the project's work.

1. Check both VedaWeb versions, the GRETIL Padapāṭha and the actual GRETIL Saṃhitā for that ID. Replace any old Aufrecht copy in the reading aid with the actual GRETIL reference and rederive the differences. Preserve the original witness files. In older drafts the stored comparison may have used Aufrecht on both sides. The reader and direct collation now fetch GRETIL independently.
2. Review each entry in context. Verify the lemma, inflection and sense, including number, vocalic length, negation, particles and compounds. Verify each word against its position and source unit. Explain genuine uncertainty with a provisional analysis, `status: uncertain`, `uncertainty_reason` and a concrete open question. If no supported reading is possible, retain a draft.
3. Write a coherent English rendering and verse notes. Identify the speakers, functions of the clauses, what the verse contributes to the hymn, the plausible alternatives and what evidence could distinguish them.
4. Provide a verse-level `first_pass_evidence` object with all six fields below. Check hymn and verse correspondence by wording, including edition differences. Do not match by line number or assume identical numbering. A substring match alone cannot verify alignment.

| Field | Required content |
|---|---|
| `syntax` | Show how specific Sanskrit forms produce the proposed construction |
| `context` | Explain the verse's place in the hymn, ritual or dialogue |
| `grammar_reference` | Cite an identifiable grammar, dictionary or scholarly passage with a precise locator for the analysis |
| `translation_id` | Exact published English record ID from `corpus/translations/` |
| `quote` | Short exact excerpt from the relevant verse in that record's text |
| `comparison` | Identify a consequential agreement or difference and justify the project choice |

5. Set only the repaired verse to `first_pass`. A draft is `draft`. The reader treats historical `first_pass` records through RV 7.86.8 without evidence as drafts. New unevidenced first-pass claims fail. Never change a sound historical draft simply to meet a quota. Fix a source problem in a separate documented layer.
6. For existing packets, edit just the supported verses and reconcile any corresponding authored input. Preserve split teaching mappings like RV 1.1.9. For future whole-hymn assembly, supply each verse's full `id`, each word's exact `surface` and one-based `source_pada_unit_position`, plus the fields above. Assemble to a fresh staging directory with `--out`. Review the diff before integration. The assembler supports one teaching entry per source unit. Leave ambiguous source labels blocked until aligned.
7. Run the checks below. Append a dated session entry with passages, previous and revised interpretations, sources, reasons, open questions and results. Report actual counts from generated data.

```sh
python3 -m unittest discover -s tests
python3 scripts/audit_reading_quality.py
python3 scripts/collate_reading_sources.py > /tmp/zourney-collation.json
python3 scripts/build.py
python3 scripts/validate.py
python3 scripts/sync_docs_from_readings.py --write
git diff --check
```

Use `python3 scripts/audit_reading_quality.py --queue` for specific warning positions. Flags overlap. The absence of a warning does not establish correctness. Collation reports source differences separately from whether packet declarations replay. The generated lexical graph includes draft analyses for discovery only. Cite the underlying passage and check its effective status before using a claim.

Human review is a separate event. Only record `independently_reviewed` with `reviewer_type` set to `human`, the named `reviewer`, and a traceable `review_reference` to the actual review. Automated checks cannot verify scholarly judgment or reviewer identity. Keep AI checks separate.
