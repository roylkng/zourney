"""Source and argument checks must leave the distinction between layers intact."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from research_cases import render
from source_evaluation import use, route_check
from source_plan import make_plan
from validate_knowledge import validate_relation


def data(name):
    return json.loads((ROOT/"data"/name).read_text(encoding="utf-8"))


class ResearchChecks(unittest.TestCase):
    def test_captured_references_are_not_primary(self):
        sources = {s["id"]: s for s in data("source-register.json")["sources"]}
        for sid, role in (("ia-burnell-vamsa-1873", "Commentary only"),
                          ("ia-griffith-rigveda-1896-v1-defective", "Defective dump"),
                          ("wikisource-darsana", "Index"), ("dcs", "Discovery"),
                          ("gretil-rigveda-padapatha", "Collation")):
            self.assertEqual(use(sources[sid], [0, 0, 0])[0], role)

    def test_context_is_not_an_english_lead(self):
        routes = data("source-routes.json")
        for t in make_plan()[1]:
            if t["operation"] == "find" and t["language"] == "en" and not t.get("candidate"):
                self.assertEqual(t["links"], routes["en"][t["work_id"]][1:])
        self.assertEqual(route_check({"links": [], "catalogue_context": ["an index"]})[0], "Search only")
        task = {"candidate": {"spans": [{"credit_as_ocr": None}]}}
        self.assertIn("missing", route_check(task)[0])

    def test_unrelated_or_negative_evidence_cannot_be_support(self):
        def claim(key, role="supports", status="provisional"):
            return dict(evidence=[dict(id=key, relationship=role)], status=status)
        claims = {"a": claim("A"), "b": claim("B"), "c": claim("C")}
        link = dict(from_id="a", to_id="b", relation="supported_by", rationale="test", evidence_ids=["B"])
        validate_relation(link, claims)
        for bad in ([], ["C"], ["A"]):
            with self.assertRaises(AssertionError):
                validate_relation(dict(link, evidence_ids=bad), claims)
        for target in (claim("B", "challenges"), claim("B", status="rejected")):
            with self.assertRaises(AssertionError):
                validate_relation(link, dict(claims, b=target))

    def test_case_links_and_changes_are_visible(self):
        q = data("research/questions.json")[0]
        a = {x["id"]: x for x in map(json.loads, (ROOT/"data/knowledge/assertions.jsonl").read_text().splitlines())}
        with self.assertRaisesRegex(ValueError, "Missing assertion"):
            render([q], {}, [], set())
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            render([dict(q, alternative="")], a, [], set())
        with self.assertRaisesRegex(ValueError, "revision"):
            render([dict(q, revises=q['id'], reason="test")], a, [], set())
        a[next(iter(q["claims"]))]["status"] = "superseded"
        self.assertIn("Reassess", render([q], a, [], set()))
