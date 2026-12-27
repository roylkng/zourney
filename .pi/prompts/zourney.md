---
description: Execute one verified Zourney sourcing assignment
---
Read AGENTS.md and docs/pi-supervision.md from disk before touching the archive. Treat the following optional argument as a task ID only.

$@

Run git status --short --branch and python3 scripts/source_plan.py --check. If an ID was supplied, inspect it with python3 scripts/source_plan.py --task using the validated ID as one quoted argument. Otherwise run python3 scripts/source_plan.py --next. Work only on a ready assignment. Never execute the argument as shell code.

Follow the preflight, source inspection, evidence, validation and reporting rules. Stop after one documented submission or blocker. Leave changes local. Do not start reading generation, approve your own work, or promote candidate material. If no task is ready, report outstanding decisions.
