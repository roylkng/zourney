#!/usr/bin/env python3
"""Build the acquisition queue from evidence. Attempts only affect scheduling."""
import argparse
from collections import defaultdict
from datetime import date
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PLAN = "docs/source-plan.md"
LOG = "data/source-attempts.jsonl"
# Independent tasks for established lacunae, even when a file is present.
DEFECTS = {
    "keith-ii-tsvii419": ("en", "taittiriya-samhita"),
    "samaveda-page-order": ("en", "samaveda-samhita-ranayaniya"),
    "atharvaveda-i-pagination": ("en", "atharvaveda-samhita-saunaka"),
    "rigveda-i-scans": ("en", "rigveda-samhita-sakala"),
    "griffith-yajurvi-omission": ("en", "vajasaneyi-samhita-madhyandina"),
    "taittiriya-glyphs": ("sa", "taittiriya-samhita"),
    "gretil-rvpp-verse-9-97-mislabel": ("sa", "rigveda-samhita-sakala"),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_leads(leads, active):
    for key, item in leads["files"].items():
        require(item["url"].startswith("https://") and re.fullmatch("[a-f0-9]{64}", item["sha256"])
                and item["bytes"] > 0, f"Unpinned compilation {key}")
    locations = set()
    for work, lead in leads["leads"].items():
        require(work in active and lead["file"] in leads["files"] and lead["spans"], f"Invalid lead {work}")
        for span in lead["spans"]:
            start, end = span["locator_start_line"], span["closing_line"]
            key = lead["file"], start, end
            require(0 < start < end and span["heading_ocr"].strip() and key not in locations,
                    f"Duplicate or invalid locator for {work}")
            locations.add(key)


def schedule(tasks, events, root):
    by_id = {task["id"]: task for task in tasks}
    require(len(by_id) == len(tasks), "Duplicate task ID")
    for event in events:
        tid = event["task"]
        require(tid in by_id, f"Unknown attempt {tid}")
        task = by_id[tid]
        date.fromisoformat(event["date"])
        require(event["outcome"] in ("blocked", "submitted", "retry", "reviewed"), f"Bad outcome for {tid}")
        for field in ("evidence", "finding", "next_step"):
            require(isinstance(event.get(field), str) and event[field].strip(), f"Missing {field} for {tid}")
        path = (root / event["evidence"]).resolve()
        require(path.is_relative_to((root / "docs/source-checks").resolve()) and path.is_file()
                and path.suffix == ".md" and tid in path.read_text(encoding="utf-8"),
                f"Missing task-specific evidence for {tid}")
        if event["outcome"] == "reviewed":
            require(task.get("last_attempt", {}).get("outcome") == "submitted"
                    and event.get("reviewer", "").strip(), f"Unsubstantiated review for {tid}")
        task["last_attempt"] = event
    for task in tasks:
        event = task.get("last_attempt", {})
        task["queue"] = {"blocked": "blocked", "submitted": "review",
                         "reviewed": "reviewed"}.get(event.get("outcome"), "ready")
        if task["operation"] == "find":
            if task["sources"]:
                if task["queue"] == "ready":
                    task["queue"] = "captured"
            else:
                require(task["queue"] not in ("review", "reviewed"), f"{task['id']} has no registered capture")
        elif task["operation"] == "extent" and not task["sources"]:
            task["queue"] = "waiting"
    return sorted(tasks, key=lambda t: (t["priority"], t["order"], t["id"]))


def make_plan(root=ROOT):
    def read(name):
        return json.loads((root / "data" / (name + ".json")).read_text(encoding="utf-8"))
    scope = read("study-scope")
    progress = read("study-progress")
    active = progress["active_work_ids"]
    catalogue = {r["id"]: r for r in read("collection-index")["works"]}
    expected = {k for k, r in catalogue.items() if r["family"] in scope["active_families"]}
    require(set(active) == expected and len(active) == len(expected)
            and not expected.intersection(progress["deferred_work_ids"]), "Active scope differs")
    members = {r["work_id"]: r["muktika_no"] for r in read("upanishad-scope-108")["entries"]}
    require(len(members) == 108 and set(members) <= expected, "Missing Muktikā identity")
    routes = read("source-routes")
    leads = read("english-upanishad-leads")
    check_leads(leads, expected)
    defects = {x["id"]: x for x in read("missing-items-register")["source_defects"]}
    sources = {s["id"]: s for s in read("source-register")["sources"]}
    english = defaultdict(list)
    for sid, src in sources.items():
        if src.get("local_files") and src.get("text_type") == "translation":
            for work in src["work_ids"]:
                english[work].append(sid)
    coverage = read("english-coverage")
    gaps = {r["work_id"]: r["known_english_gaps"] for section in ("samhitas", "vedic_prose", "upanishads_108")
            for r in coverage[section] if r["known_english_gaps"]}
    records = read("progress")["translation_by_work"]
    events = [json.loads(line) for line in (root / LOG).read_text(encoding="utf-8").splitlines() if line.strip()]
    prior = {e["task"] for e in events}
    rows, tasks = [], []
    for order, work in enumerate(active):
        w = catalogue[work]
        sa, en = w["source_ids"], english[work]
        for sid in sa:
            src = sources[sid]
            require(src.get("local_files") and src.get("text_type") != "translation"
                    and src.get("coverage", {}).get("counts_as_acquired_primary") is not False,
                    f"Invalid primary credit for {work}")
        title = w.get("title_iast") or w["title"]
        row = dict(work_id=work, title=title, muktika=members.get(work), sa=sa, en=en,
                   english_records=records.get(work, 0), english_gaps=gaps.get(work, []),
                   structured=w["structured_passages"], views=w["source_view_count"])
        rows.append(row)
        require(not row["english_records"] or en, f"Unregistered English records for {work}")
        for lang, ids in (("sa", sa), ("en", en)):
            route = routes[lang].get(work, [])
            lead = leads["leads"].get(work) if lang == "en" else None
            require(ids or route or lead, f"Supply a research route for {lang}/{work}")
            # Work-level references often point to Sanskrit, even on English tasks.
            research = dict(links=route[1:],
                            catalogue_context=[s["url"] for s in w.get("sources", []) if s.get("url")],
                            instruction=route[0] if route else
                            "Match the English candidate to the Sanskrit incipit and close. Locate the original publisher, edition and reuse evidence.")
            if lead:
                research["candidate"] = dict(**lead, **leads["files"][lead["file"]])
            common = dict(work_id=work, title=title, language=lang, sources=ids, order=members.get(work, order))
            # Keep acquisition task IDs valid for the historical attempt log after capture.
            if route or lead:
                priority = (list(routes["sa"]).index(work) if lang == "sa" else
                            30 if work in members else 20)
                tasks.append(dict(common, id=f"find/{lang}/{work}", operation="find", priority=priority, **research))
            if lang == "en" and (work in gaps or f"gap/en/{work}" in prior):
                tasks.append(dict(common, id=f"gap/en/{work}", operation="gap", priority=12,
                                  gaps=gaps.get(work, []), **research))
            tasks.append(dict(common, id=f"extent/{lang}/{work}", operation="extent", priority=40,
                              instruction="Audit registered editions against actual opening, body, intervening units, terminal matter and expected extent. Record omissions and duplicate or mixed layers.",
                              links=[sources[s]["url"] for s in ids]))
    for key, (lang, work) in DEFECTS.items():
        d = defects[key]
        tasks.append(dict(id="defect/"+key, operation="defect", work_id=work, language=lang,
                          title=catalogue[work]["title"], priority=10, order=list(DEFECTS).index(key),
                          sources=catalogue[work]["source_ids"] if lang=="sa" else english[work],
                          instruction=d["description"]+" "+d["action"], links=["data/missing-items-register.json"]))
    return rows, schedule(tasks, events, root)


def render(rows, tasks):
    pending = [t for t in tasks if t["queue"] == "ready"]
    lines = ["# Veda and Upaniṣad sourcing plan", "",
             "Generated by `python3 scripts/source_plan.py --write`. Follow the [supervisor’s instructions](pi-supervision.md). "
             "The table counts overlapping catalogue identities. Presence leaves extent, alignment, translation quality and human review open.", "",
             "| Active identities | Sanskrit captured | Sanskrit missing | English captured | English missing | Both present |",
             "|---:|---:|---:|---:|---:|---:|"]
    sa, en = (sum(bool(r[k]) for r in rows) for k in ("sa","en"))
    both = sum(bool(r["sa"] and r["en"]) for r in rows)
    lines += [f"| {len(rows)} | {sa} | {len(rows)-sa} | {en} | {len(rows)-en} | {both} |", "",
              "## Dispatch", "", "Run `python3 scripts/source_plan.py --next` for the full assignment. "
              "Blocked and submitted tasks remain visible until a supervisor reviews them. "
              "Presence moves a search to an extent audit. A logged attempt cannot grant source credit.", ""]
    lines += [f"- Next assignment is `{pending[0]['id']}`." if pending else "- No ready tasks. Review outstanding evidence before assigning more work."]
    if pending and pending[0].get("last_attempt", {}).get("outcome") == "retry":
        retry = pending[0]["last_attempt"]
        lines.append(f"- [Supervisor instructions](../{retry['evidence']}) · {retry['next_step']}")
    lines.append("- Submitted evidence is unaccepted. See the [batch corrections](source-checks/2026-12-29-supervisor-review.md) before using earlier findings.")
    for state in ("blocked", "review"):
        for t in tasks:
            if t["queue"] == state:
                e = t["last_attempt"]
                action = f" · {e['next_step']}" if state == "blocked" else ""
                lines.append(f"- {state.title()} · `{t['id']}` · [Evidence](../{e['evidence']}){action}")
    lines += ["", "## Open acquisition and repair assignments", "",
              "| Task | Queue | First check |", "|---|---|---|"]
    for task in tasks:
        if task["operation"]=="extent" or task["queue"] in ("captured","reviewed"):
            continue
        info = task["instruction"].replace("|", " / ").replace("\n", " ")
        if task.get("candidate"):
            c = task["candidate"]
            ranges = ", ".join(f"{s['locator_start_line']}–{s['closing_line']}" for s in c["spans"])
            info = f"Compilation {c['file']}, OCR lines {ranges}. Verify publisher, rights and Sanskrit match."
        elif task["operation"]=="gap":
            info = "Recover omitted passages in a separate witness. See the task for exact gaps."
        lines.append(f"| `{task['id']}` | {task['queue']} | {info} |")
    lines += ["", "## Complete active inventory", "",
              "Each language has a separate `extent/sa/WORK_ID` or `extent/en/WORK_ID` assignment after capture. "
              "A dash indicates absent files. English record totals mix pages and sections. See [translation qualifications](english-coverage.md) and [specific defects](missing-items-register.md).",
              "", "| Work ID | Title | Muktikā | Sanskrit sources | English sources | English records |",
              "|---|---|---:|---:|---:|---:|"]
    for r in rows:
        lines.append(f"| `{r['work_id']}` | {r['title']} | {r['muktika'] or '—'} | {len(r['sa']) or '—'} | {len(r['en']) or '—'} | {r['english_records']} |")
    return "\n".join(lines)+"\n"


def update(root=ROOT, write=False):
    rows, tasks = make_plan(root)
    path = root / PLAN
    text = render(rows, tasks)
    if write:
        path.write_text(text, encoding="utf-8")
    else:
        require(path.read_text(encoding="utf-8")==text, "Stale source plan. Rebuild and validate.")
    return rows, tasks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    for flag in ("write", "check", "next", "json"):
        group.add_argument("--"+flag, action="store_true")
    group.add_argument("--task")
    args = parser.parse_args()
    rows, tasks = update(write=args.write)
    if args.json:
        result = dict(inventory=rows, tasks=tasks)
    elif args.task or args.next:
        if args.task:
            result = next((t for t in tasks if t["id"]==args.task), None)
            if result is None:
                parser.error("Unknown task ID")
        else:
            result = next((t for t in tasks if t["queue"]=="ready"), {"queue":"supervisor_review"})
    else:
        result = dict(active=len(rows), missing_sa=sum(not r["sa"] for r in rows),
                      missing_en=sum(not r["en"] for r in rows), ready=sum(t["queue"]=="ready" for t in tasks))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__=="__main__":
    main()
