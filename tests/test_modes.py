"""Regression fixtures, synthetic strings only."""
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import verify_revision as vr


class Modes(unittest.TestCase):
    def test_keep_order(self):
        self.assertTrue(vr.audit('白芍9 g，白术6 g', '白术9 g，白芍6 g', ['白芍','白术']))

    def test_label_pairs(self):
        self.assertTrue(vr.audit('甲项4，乙项6', '乙项4，甲项6', ['甲项','乙项']))
        self.assertTrue(vr.audit('甲项4，乙项6', '乙项4，甲项6', ['甲项','乙项'],mode='synthesis'))

    def test_citation_reassignment(self):
        self.assertTrue(vr.audit('脾虚[1]，气滞[2]', '气滞[1]，脾虚[2]',mode='synthesis'))

    def test_time_is_not_a_drug(self):
        self.assertEqual(vr.audit('模型组大鼠给药第3周','模型组大鼠在给药第3周'),[])
        self.assertEqual(vr.audit('在治疗后6 h取材','治疗后6 h取材'),[])

    def test_dose_intro(self):
        self.assertEqual(vr.audit('白术9 g','给予白术9 g'),[])

    def test_ranges(self):
        self.assertEqual(vr.source_ids('见[1,3–5]［7，9］。'),{'1','3','4','5','7','9'})
        self.assertEqual(vr.source_ids(r'\cite{a,b}'),{'key:a','key:b'})

    def test_strict_default(self):
        self.assertTrue(vr.audit('疗效[1][2][3]', '疗效[1-3]'))
        self.assertEqual(vr.audit('疗效[1][2][3]', '疗效[1-3]', mode='synthesis'),[])

    def test_same_claim(self):
        self.assertEqual(vr.audit('给药后降低[1]。给药后降低[2]。','给药后降低[1-2]。',mode='synthesis'),[])

    def test_order_or_style(self):
        self.assertEqual(vr.audit('见[3,1,2]', '见［1－3］',mode='synthesis'),[])
        self.assertEqual(vr.audit(r'疗效\cite{a}\cite{b}', r'疗效\cite{a,b}',mode='synthesis'),[])

    def test_synthesis_issues(self):
        for a,b in [('疗效[1,3]','疗效[1-3]'),('甲[1-3]','甲[2,3]'),('甲[2]','甲[3-2]'),('甲[1]','甲[1-99999999]'),('甲[1]','甲[0]'),('甲[2]','甲[2] [0.4,1.2]'),('4 mg[1]','5 mg[1]'),('4 mg[1]','4 g[1]'),('血清下降[1]','血浆下降[1]'),('疗效不显著[1]','疗效显著[1]'),('升高[1]。下降[2]','下降[1]。升高[2]')]:
            with self.subTest(a=a,b=b): self.assertTrue(vr.audit(a,b,mode='synthesis'))

    def test_cli_synthesis(self):
        with tempfile.TemporaryDirectory() as td:
            a,b=[Path(td)/n for n in ('a.txt','b.txt')]
            a.write_text('有效[1][2]',encoding='utf8')
            for t,rc in [('有效[1-2]',0),('有效[1]',1)]:
                b.write_text(t,encoding='utf8')
                p=subprocess.run([sys.executable,str(ROOT/'scripts/verify_revision.py'),str(a),str(b),'--mode','synthesis'],capture_output=True)
                self.assertEqual(p.returncode,rc,p.stderr)
                self.assertIn(b'Source IDs',p.stdout)


def regression(a,b):
    def test(self):
        self.assertTrue(vr.audit(a,b),(a,b))
    return test


for n,pair in enumerate([
    ('疗效不显著','疗效显著'),('未升高','升高'),('无差异','有差异'),('差异未达统计学意义','差异达到统计学意义'),
    ('给药组高于对照组','给药组低于对照组'),('治疗前','治疗后'),('6 h','6 d'),('3 ng','3 g'),
    ('白芍9 g，白术6 g','白术9 g，白芍6 g'),('脾虚[1]，气滞[2]','气滞[1]，脾虚[2]'),
    ('未见统计学差异','存在统计学差异'),('有效率未提高','有效率提高'),('不优于','优于'),('低于','不低于'),
    ('干预前','干预后'),('4周','4天'),('5 min','5 s'),('2 µg','2 mg'),('治疗组优于对照组','治疗组劣于对照组'),
    ('白芍 9 g、白术 6 g','白术 9 g、白芍 6 g'),('白芍9克，白术6克','白术9克，白芍6克'),
    ('体温为38 ℃，心率为98次/min','心率为38 ℃，体温为98次/min'),('未显著降低','显著降低'),('P=0.04','P=0.4'),
    ('1.5 μmol/L','1.5 mmol/L'),('before treatment','after treatment'),('4 weeks','4 months'),('GABA 3，Glu 2','Glu 3，GABA 2'),
]):
    setattr(Modes,f'test_medical_{n:02d}',regression(*pair))
