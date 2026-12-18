"""Test the trace scorer and the mapping, not a particular model's decisions."""
import importlib.util
import json
from pathlib import Path
import re
import unittest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('route_eval', HERE/'routing.py')
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
CASES = json.loads((HERE/'routing-cases.json').read_text(encoding='utf8'))


class RouteCheck(unittest.TestCase):
    def test_index(self):
        self.assertEqual([row['id'] for row in CASES], list(range(1, 37)))
        keys = {k for row in CASES for k in row['required']}
        files = {p.stem for p in (HERE.parent/'references').glob('*.md')} - {'portable-essentials'}
        self.assertEqual(keys, files)
        entry = (HERE.parent/'SKILL.md').read_text(encoding='utf8')
        self.assertEqual(set(re.findall(r'\(references/([a-z-]+)\.md\)',entry)), files)
        for row in CASES:
            self.assertTrue(set(row['optional']) <= files)
            self.assertFalse(set(row['optional']) & set(row['required']))

    def test_stop(self):
        self.assertTrue(r.check(CASES[0],{'calls':[]})['matched'])
        self.assertFalse(r.check(CASES[0],{'calls':[['README.md']]})['matched'])

    def test_case_read(self):
        case = CASES[4]
        self.assertTrue(r.check(case,{'calls':[['references/revision-comparison.md']]})['matched'])
        self.assertFalse(r.check(case,{'calls':[]})['matched'])

    def test_repeated(self):
        self.assertTrue(r.check(CASES[4],{'calls':[['x'],['x']]})['repeated'])

    def test_budget(self):
        self.assertEqual(r.check(CASES[0],{'calls':[['x'],['y']]})['over_budget'],1)

    def test_missing_case(self):
        self.assertEqual(len(r.score(CASES,[dict(id=1,calls=[])])['untested']),35)

    def test_invalid(self):
        case = dict(id=1,calls=[])
        for bad in [[],[case,case],[dict(id=37,calls=[])],[dict(id=1,calls=['x'])],[dict(id=1,calls=[[]])]]:
            with self.assertRaises(ValueError):
                r.score(CASES,bad)
