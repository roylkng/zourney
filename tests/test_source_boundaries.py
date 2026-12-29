"""Boundary controls for the disputed sourcing reports in 11ddf4e."""
import json
from pathlib import Path
import re
import sys
import unittest
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from source_plan import make_plan, render


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def records(source):
    return list(map(json.loads, read(f"corpus/translations/{source}.jsonl").splitlines()))


class SourceBoundaries(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = {s["id"]: s for s in json.loads(read("data/source-register.json"))["sources"]}

    def objects(self, source, indices):
        path, = (f["path"] for f in self.sources[source]["local_files"]
                 if f["path"].endswith("_djvu.xml"))
        pages = {}
        with (ROOT / path).open("rb") as stream:
            objects = (node for _, node in ElementTree.iterparse(stream) if node.tag == "OBJECT")
            for i, node in enumerate(objects):
                if i in indices:
                    pages[i] = " ".join(" ".join(node.itertext()).split())
                node.clear()
                if i == max(indices):
                    break
        self.assertEqual(set(pages), set(indices))
        return pages

    def test_dispatch_matches_latest_evidence_once_per_task(self):
        rows, tasks = make_plan()
        plan = render(rows, tasks)
        actual = [s for s in plan.splitlines() if s.startswith(("- Review ·", "- Blocked ·"))]
        expected = [f"- {t['queue'].title()} · `{t['id']}` · [Evidence](../{t['last_attempt']['evidence']})"
                    for t in tasks if t["queue"] in ("blocked", "review")]
        self.assertCountEqual([s.split(")")[0] + ")" for s in actual], expected)

    def test_hume_work_boundaries(self):
        source = "ia-hume-thirteen-upanishads-1921"
        rows = records(source)
        pages = self.objects(source, [314, 315, 319, 411, 412, 413, 414, 415])
        for index, title in [(314, "TAITTIRIYA"), (315, "AITAREYA"), (319, "AITAREYA"),
                             (411, "PRASNA"), (412, "MANDUKYA"), (413, "MANDUKYA"),
                             (414, "MANDUKYA"), (415, "SVETASVATARA")]:
            self.assertIn(title + " UPANISHAD", pages[index][:60])
            row, = (r for r in rows if r["source_selector"]["object_index"] == index)
            self.assertEqual(row["work_id"], title.lower() + "-upanishad")
        self.assertRegex(pages[319], r"they call.{0,6}Indra")
        self.assertIn("12. The fourth", pages[414])
        self.assertEqual([r["printed_page"] for r in rows if r["work_id"] == "mandukya-upanishad"],
                         [391, 392, 393])

    def test_rigveda_labels_follow_text(self):
        text = read("corpus/vendor/gretil/rigveda/rvpp_09u.htm")
        matches = re.findall(r"^([^\s|]+).*? // RV_9,97\.(\d+) //", text, re.M)
        self.assertEqual([int(n) for _, n in matches], [*range(1, 35), 36, *range(36, 59)])
        self.assertEqual([matches[i-1][0] for i in (1, 35, 36, 37, 58)],
                         ["asya", "somam", "eva", "ā", "tvayā"])

    def test_appendix_and_folios(self):
        source = "ia-griffith-rigveda-1897-v2"
        pages = self.objects(source, [618, 619])
        for index, roman, number in [(618, "CLXII", 162), (619, "CLXIII", 163), (619, "CLXXXIV", 184)]:
            self.assertIn(f"Hymn {roman}.", pages[index])
            self.assertIn(f"10.{number}", " ".join(self.sources[source]["notes"]))
        last = records("ia-wilson-rigveda-1854-v2")[-1]
        self.assertEqual((last["source_selector"]["object_index"], last["source_leaf"], last["printed_page"]),
                         (369, 374, 336))
        labels = json.loads(read("corpus/vendor/internet-archive/rigvedasanhitc02wils/rigvedasanhitc02wils_page_numbers.json"))
        self.assertEqual([p["pageNumber"] for p in labels["pages"] if p["leafNum"] == 374], ["336"])

    def test_keith_section_starts_on_previous_page(self):
        source = "ia-keith-taittiriya-1914-v1"
        self.assertIn("iii. 5. 11. a Bring", self.objects(source, [464])[464])
        self.assertIn("iii.5.11", " ".join(self.sources[source]["notes"]))
