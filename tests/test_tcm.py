"""Synthetic Chinese relation checks, not clinical examples."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import verify_revision as vr


class Relations(unittest.TestCase):
    def check(self,a,b,expected,mode='strict'):
        matches=[p for p,item in vr.graded_audit(a,b,mode=mode) if item[0].startswith('TCM ')]
        if expected:
            self.assertIn(expected,matches)
        else:
            self.assertEqual(matches,[])

    def test_role(self):
        self.check('白术为君，陈皮为佐。','陈皮为君，白术为佐。','HIGH')
    def test_joint(self):
        self.check('白术、茯苓共为臣药。','白术为臣，茯苓为佐。','HIGH')
    def test_slot(self):
        self.check('方中以白术为君药。','白术为臣。','HIGH')
    def test_role_lost(self):
        self.check('陈皮为佐。','配伍陈皮。','REVIEW')
    def test_reorder(self):
        self.check('白术为君，陈皮为佐。','陈皮为佐药，白术为君药。',None)
    def test_priority(self):
        self.check('治疗宜以养阴为主，清热为辅。','治疗宜以清热为主，养阴为辅。','HIGH')
    def test_secondary(self):
        self.check('肝郁为主，脾虚为次。','脾虚为主，肝郁为次。','HIGH')
    def test_reorder_priority(self):
        self.check('治疗宜以养阴为主，清热为辅。','清热为辅，养阴为主。',None)
    def test_phase(self):
        self.check('发作时以疏肝为主，缓解期注重养血。','发作时注重养血，缓解期以疏肝为主。','HIGH')
    def test_phase_reorder(self):
        self.check('发作时以疏肝为主，缓解期注重养血。','缓解期注重养血，发作时以疏肝为主。',None)
    def test_condition(self):
        self.check('若兼口苦，可酌加黄芩。','加黄芩。','HIGH')
    def test_condition_changed(self):
        self.check('若兼口苦，可酌加黄芩。','若兼口干，可酌加黄芩。','REVIEW')
    def test_condition_reworded(self):
        self.check('若兼口苦，可酌加黄芩。','若见口苦，酌加黄芩。',None)
    def test_freq(self):
        self.check('患者入睡困难，偶有早醒。','患者早醒，偶有入睡困难。','REVIEW')
    def test_freq_change(self):
        self.check('患者偶有早醒。','患者早醒。','REVIEW')
    def test_synonyms(self):
        self.check('患者偶有早醒。','患者偶见早醒。',None)
    def test_synthesis(self):
        self.check('白术为君[1]。','白术为佐[1]。','HIGH','synthesis')
    def test_plain(self):
        self.check('本研究以比较为主要目的。','本研究主要比较。',None)
    def test_english(self):
        self.check('The score was unchanged.','Scores did not change.',None)
    def test_cited_role(self):
        self.check('白术为君[1]。','白术为佐[1]。','HIGH')
    def test_retains_non_tcm(self):
        self.check('研究以睡眠时间为主要指标。','睡眠时间为主要指标。',None)
