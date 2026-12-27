"""Run with python3 -m unittest discover -s tests."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_gretil_rigveda_witnesses import fold, read_samhita, read_padapatha
from reading_quality import reading_status, source_for
from audit_reading_quality import screen


def hymn(name):
    return json.loads((ROOT / f"data/readings/rv-{name}.json").read_text(encoding="utf-8"))["verses"]


class ReadingQuality(unittest.TestCase):
    def setUp(self):
        self.verse = hymn("01-001")[0]

    def test_seed_and_split_mapping(self):
        for v in hymn("01-001"):
            self.assertEqual(reading_status(v), "first_pass")

    def test_legacy_is_draft_and_new_claim_needs_evidence(self):
        self.verse.pop("first_pass_evidence")
        self.assertEqual(reading_status(self.verse), "draft")
        self.verse["id"] = "rv.07.087.01"
        with self.assertRaisesRegex(ValueError, "missing first_pass_evidence"):
            reading_status(self.verse)

    def test_bad_renderings(self):
        v = self.verse
        for translation in ("", "Agni", "He ...", v["padapatha_reference"].upper().replace("|", ","),
                            v["samhita_unaccented_reference"], ", ".join(w["gloss"] for w in v["words"])):
            with self.subTest(translation=translation), self.assertRaises(ValueError):
                reading_status(dict(v, translation=translation))

    def test_published_evidence(self):
        for field in ("translation_id", "quote"):
            v = copy.deepcopy(self.verse)
            v["first_pass_evidence"][field] = "missing source"
            with self.assertRaisesRegex(ValueError, "published comparison"):
                reading_status(v)

    def test_review_must_be_human(self):
        with self.assertRaisesRegex(ValueError, "human reviewer"):
            reading_status(dict(self.verse, status="independently_reviewed", reviewer="AI"))

    def test_incomplete_or_unexplained_words(self):
        for gloss in ("", "uncertain", "the ..."):
            v = copy.deepcopy(self.verse)
            v["words"][0]["gloss"] = gloss
            with self.assertRaises(ValueError):
                reading_status(v)
        word = self.verse["words"][0]
        word["status"] = "uncertain"
        with self.assertRaisesRegex(ValueError, "explain uncertainty"):
            reading_status(self.verse)
        word["uncertainty_reason"] = "Test fixture for an explicitly documented alternative."
        self.assertEqual(reading_status(self.verse), "first_pass")

    def test_number(self):
        for surface, gloss in (("tvam", "you two"), ("yūyam", "you two men"), ("vayam", "we two")):
            self.verse["words"][0].update(surface=surface, gloss=gloss)
            self.assertEqual(screen(self.verse)[1]["dual_gloss_for_" + surface], [1])

    def test_false_absence(self):
        with self.assertRaisesRegex(ValueError, "Saṃhitā"):
            reading_status(dict(self.verse, samhita_reference_absent=True))
        for book, count in ((1, 61), (7, 29)):
            lines = read_samhita(book)
            self.assertEqual(sum(item["label"] == "whole" for rows in lines.values() for item in rows), count)
        self.assertTrue(source_for("rv.07.017.01")[1][0]["text"].startswith("agne bhava"))

    def test_duplicate_label_and_iti(self):
        self.assertEqual(fold("aditiḥ", padapatha=True), "aditiḥ")
        self.assertEqual(fold("vāyo iti", padapatha=True), "vāyo")
        pada, locations, _ = read_padapatha(9)
        self.assertEqual(locations["097.36"], [1638, 1642])
        self.assertFalse(pada["097.36"])
        with self.assertRaises(ValueError):
            source_for("rv.09.097.36")

    def test_swapped_authored_entries_cannot_be_relabelled(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.json"
            # Use a real one-to-one packet and swap complete word objects.
            verses = {v["id"].split(".")[-1]: v for v in hymn("07-086")}
            words = verses["01"]["words"]
            words[0], words[1] = words[1], words[0]
            path.write_text(json.dumps({"verses": verses}), encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT/"scripts/assemble_rigveda_packet.py"),
                                     "--mandala", "7", "--hymn", "86", "--authored", str(path),
                                     "--out", tmp], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("authored unit 1", result.stdout)
            self.assertFalse((Path(tmp)/"rv-07-086.json").exists())
