"""Render research questions from live assertion evidence, outside study counts."""
import json
import re
from datetime import date
from source_plan import ROOT, require


def render(questions, assertions, relations, first_pass):
    lines = ["# Working research questions", "",
             "Generated from [research questions](../data/research/questions.json), "
             "[claims and exact offsets](../data/knowledge/assertions.jsonl) and "
             "[relations](../data/knowledge/relations.jsonl). See [research protocol](research-programme.md).",
             "", "These are project proposals. Each quoted span inherits its source and claim limits. "
             "Several claims can use the same words. Count the underlying passages once. "
             "A challenge or a rejected hypothesis cannot serve as positive support. "
             "The proposed tests have no recorded result here.", ""]
    seen = set()
    for q in questions:
        qid = q["id"]
        require(re.fullmatch("[a-z0-9-]+", qid) and qid not in seen, f"Duplicate or invalid question {qid}")
        date.fromisoformat(q["date"])
        prior = q.get("revises")
        if prior:
            require(prior in seen and q.get("reason", "").strip(), f"Unexplained revision {qid}")
        seen.add(qid)
        fields = {"working_answer": "Working answer", "alternative": "Rival explanation",
                  "difficulty": "What complicates it", "discriminator": "What could change the answer",
                  "next_test": "Next test", "limit": "Limits"}
        require(all(isinstance(q.get(k), str) and q[k].strip() for k in (*fields, "question", "author"))
                and isinstance(q.get("claims"), dict) and q["claims"], f"Incomplete question {qid}")
        lines += [f"## {q['question']}", "", f"`{qid}` · {q['author']} · {q['date']}", ""]
        if prior:
            lines += [f"Revises `{prior}` · {q['reason']}", ""]
        lines += [q["working_answer"], ""]
        for aid, expected in q["claims"].items():
            require(aid in assertions, f"Missing assertion {aid}")
            claim = assertions[aid]
            status = claim["status"]
            lines += [f"- `{aid}` · {claim['assertion_type'].replace('_', ' ')} · **{status.replace('_', ' ')}**"]
            if status != expected:
                lines.append(f"  - **Reassess this answer.** Claim status changed from `{expected}`.")
            for e in claim["evidence"]:
                pid = e["passage_id"]
                tag = " · no credited RV first pass" if pid.startswith("rv.") and pid not in first_pass else ""
                lines.append(f"  - {e['relationship']} · `{pid}` · `{e['source_id']}` · `{e['id']}`{tag} · *{e['quote']}*")
        for r in relations:
            if {r["from_id"], r["to_id"]} <= q["claims"].keys():
                lines.append(f"- `{r['from_id']}` {r['relation'].replace('_',' ')} `{r['to_id']}` ({r['status']})")
        lines.append("")
        for k, title in fields.items():
            if k != "working_answer":
                lines += [f"**{title}**", "", q[k], ""]
    return "\n".join(lines)


def update(root=ROOT, write=False):
    def read(path):
        return (root/"data"/path).read_text(encoding="utf-8")
    assertions = {a["id"]: a for a in map(json.loads, read("knowledge/assertions.jsonl").splitlines())}
    result = render(json.loads(read("research/questions.json")), assertions,
                    list(map(json.loads, read("knowledge/relations.jsonl").splitlines())),
                    set(json.loads(read("reading-checkpoint.json"))["completed_first_pass"]))
    path = root/"docs/research-cases.md"
    if write:
        path.write_text(result, encoding="utf-8")
    else:
        require(path.read_text(encoding="utf-8") == result, "Stale research cases. Rebuild.")


if __name__ == "__main__":
    update()
    print("Research cases verified")
