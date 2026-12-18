"""Synthetic triage fixtures: review priority, not semantic truth."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import verify_revision as vr


class PriorityTests(unittest.TestCase):
    def test_original_audit_is_preserved(self):
        a,b='The mean score fell by 3 points.', 'The median score fell to 3 points.'
        graded=vr.graded_audit(a,b)
        self.assertCountEqual(vr.audit(a,b), [item for _,item in graded])
        self.assertEqual(graded[0][0],'HIGH')
        self.assertIn('REVIEW',[k for k,_ in graded])

    def test_repeated_phrase_synthesis(self):
        self.assertFalse(vr.graded_audit('差异无统计学意义[1]。差异无统计学意义[2]。',
                                         '差异无统计学意义[1-2]。',mode='synthesis'))

    def test_keep_always_wins(self):
        self.assertEqual(vr.graded_audit('Pain decreased.', 'Pain fell.',keep=['Pain decreased.'])[0][0],'HIGH')

    def test_filter_is_display_only(self):
        with tempfile.TemporaryDirectory() as td:
            x,y=Path(td)/'a.txt',Path(td)/'b.txt'
            x.write_text('There was a reduction in pain.',encoding='utf8')
            y.write_text('Pain decreased.',encoding='utf8')
            def run(*args):
                return subprocess.run([sys.executable,'-B',str(ROOT/'scripts/verify_revision.py'),str(x),str(y),*args],capture_output=True)
            first=run(); quiet=run('--min-level','review')
            self.assertEqual((first.returncode,quiet.returncode),(1,1))
            self.assertIn(b'[INFO]',first.stdout)
            self.assertNotIn(b'[INFO]',quiet.stdout)
            self.assertIn(b'INFO:',quiet.stdout)
            self.assertEqual(run('--min-level','other').returncode,2)
            y.write_text('There was an increase in pain.',encoding='utf8')
            self.assertIn(b'[HIGH]',run('--min-level','HIGH').stdout)
            self.assertEqual(x.read_text(encoding='utf8'),'There was a reduction in pain.')


def sample(a,b,expected):
    def test(self):
        for mode in ('strict','synthesis'):
            for left,right in ((a,b),(b,a)):
                with self.subTest(mode=mode,source=left):
                    ranked=vr.graded_audit(left,right,mode=mode)
                    self.assertEqual(ranked[0][0] if ranked else None,expected,ranked)
                    self.assertFalse(vr.graded_audit(left,left,mode=mode))
    return test


pairs=[
    ('Patients received 5 mg of melatonin and 10 mg of zolpidem.', 'Patients received 5 mg of zolpidem and 10 mg of melatonin.', 'HIGH'),
    ('The score fell by 3 points.', 'The score fell to 3 points.', 'HIGH'),
    ('Hospitalization was less frequent with aspirin than with clopidogrel.', 'Hospitalization was less frequent with clopidogrel than with aspirin.', 'HIGH'),
    ('The primary outcome was pain severity.', 'The secondary outcome was pain severity.', 'HIGH'),
    ('There was a reduction in pain.', 'Pain decreased.', 'INFO'),
    ('The primary end point was fatigue. The secondary end point was pain.', 'The primary end point was pain. The secondary end point was fatigue.', 'HIGH'),
    ('主要结局为疼痛，次要结局为乏力。','主要结局为乏力，次要结局为疼痛。','HIGH'),
    ('主要疗效指标是睡眠时长。','次要疗效指标是睡眠时长。','HIGH'),
    ('Scores rose by 2.5 points.','Scores rose to 2.5 points.','HIGH'),
    ('The risk decreased by 12%.','The risk decreased to 12%.','HIGH'),
    ('评分下降了3分。','评分下降至3分。','HIGH'),
    ('升高2.5分','升高到2.5分','HIGH'),
    ('The dose was 3 mg/kg of drug X.', 'The dose was 3 mg/kg of drug Y.', 'HIGH'),
    ('3 mg of drug X', 'Drug X 3 mg', None),
    ('5 mg of aspirin', 'aspirin (5 mg)', None),
    ('The primary endpoint was pain.', 'The primary end point was pain.', None),
    ('Pain was lower with drug A than with drug B.', 'Pain was lower with drug B than with drug A.', 'HIGH'),
    ('Pain was higher in the exercise group than in the control group.', 'Pain was higher in the control group than in the exercise group.', 'HIGH'),
    ('Pain fell.', 'Pain rose.', 'HIGH'),
    ('Pain did not decrease.', 'Pain decreased.', 'HIGH'),
    ('P = 0.015','P = 0.15','HIGH'),
    ('The effect was significant.', 'The effect was not significant.', 'HIGH'),
    ('差异无统计学意义','差异有统计学意义','HIGH'),
    ('白芍9 g、白术6 g','白术9 g、白芍6 g','HIGH'),
    ('BDNF expression increased.', 'BDNF activity increased.', 'REVIEW'),
    ('A was associated with B.', 'A caused B.', 'REVIEW'),
    ('The adjusted odds ratio was 0.71.', 'The unadjusted odds ratio was 0.71.', 'REVIEW'),
    ('The median was 4.', 'The mean was 4.', 'REVIEW'),
    ('Pain was lower in the evening.', 'Pain was lower in the evening.', None),
    ('The score fell by 2 points.', 'The score decreased by 2 points.', 'INFO'),
    ('No difference was found.', 'There was no difference.', 'INFO'),
]
for i,case in enumerate(pairs):
    setattr(PriorityTests, f'test_priority_{i:02d}', sample(*case))
