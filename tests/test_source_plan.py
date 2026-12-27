"""Queue changes cannot manufacture a witness or scholarly approval."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from source_plan import check_leads, make_plan, schedule


class SourcePlan(unittest.TestCase):
    def test_scope_and_routes(self):
        rows, tasks = make_plan()
        index = {t['id']: t for t in tasks}
        scope = json.loads((ROOT / 'data/study-progress.json').read_text())
        self.assertEqual({r['work_id'] for r in rows}, set(scope['active_work_ids']))
        for row in rows:
            for lang in ('sa', 'en'):
                key = lang + '/' + row['work_id']
                self.assertIn('extent/' + key, index)
                if not row[lang]:
                    self.assertIn('find/' + key, index)
                    self.assertEqual(index['extent/'+key]['queue'], 'waiting')
                    self.assertNotEqual(index['find/'+key]['queue'], 'captured')

    def test_lead_is_not_a_capture(self):
        leads = json.loads((ROOT / 'data/english-upanishad-leads.json').read_text())
        check_leads(leads, leads['leads'].keys())
        sample = next(iter(leads['leads'].values()))
        sample['spans'][0]['closing_line'] = 0
        with self.assertRaisesRegex(ValueError, "locator"):
            check_leads(leads, leads['leads'].keys())

    def test_attempt_requires_evidence_and_cannot_approve_itself(self):
        task = dict(id='find/en/example', operation='find', sources=[], priority=1, order=1)
        event = dict(task=task['id'], date='2026-12-27', outcome='blocked',
                     finding='Only a catalogue record', next_step='Inspect another copy',
                     evidence='docs/source-checks/example.md')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaisesRegex(ValueError, "evidence"):
                schedule([task], [event], root)
            note = root / event['evidence']
            note.parent.mkdir(parents=True)
            note.write_text(task['id'])
            def dispatch(*events):
                return schedule([copy.deepcopy(task)], events, root)[0]
            self.assertEqual(dispatch(event)['queue'], 'blocked')
            self.assertEqual(dispatch(event, dict(event, outcome='retry'))['queue'], 'ready')
            with self.assertRaisesRegex(ValueError, 'no registered capture'):
                dispatch(dict(event, outcome='submitted'))
            with self.assertRaisesRegex(ValueError, 'review'):
                dispatch(dict(event, outcome='reviewed', reviewer='worker'))
            task['sources'] = ['edition']
            self.assertEqual(dispatch(dict(event, outcome='submitted'))['queue'], 'review')
            self.assertEqual(dispatch()['queue'], 'captured')
