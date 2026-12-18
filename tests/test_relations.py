"""Small synthetic fixtures, not evidence of general detection performance."""
import csv
import sys
import tempfile
import subprocess
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import verify_revision as vr


class Signals(unittest.TestCase):
    def test_exact_term_priority(self):
        self.assertEqual(vr.graded_audit('P=0.05','P = 0.05',keep=['P=0.05'])[0][0],'HIGH')

    def test_treatment_move(self):
        self.assertNotIn('group assignment',str(vr.graded_audit('甲组8人，乙组5人','乙组5人，甲组8人')))

    def test_citation_move(self):
        a,b='头痛减轻[3]，腹痛减轻[4]。','腹痛减轻[4]，头痛减轻[3]。'
        self.assertNotIn('claim attachment',str(vr.graded_audit(a,b,mode='synthesis')))

    def test_bilingual_profile_template(self):
        with (ROOT/'templates/terminology-glossary.csv').open(encoding='utf8') as stream:
            head=next(csv.reader(stream))
        self.assertIn('author_status',head)
        self.assertIn('source_status',head)

    def test_local_report(self):
        with tempfile.TemporaryDirectory() as d:
            a,b=Path(d)/'a.txt',Path(d)/'b.txt'
            a.write_text('第一行\n入组时评分为5分。',encoding='utf8')
            b.write_text('第一行\n出院时评分为5分。',encoding='utf8')
            p=subprocess.run([sys.executable,str(ROOT/'scripts/verify_revision.py'),str(a),str(b),'--explain'],capture_output=True)
            self.assertEqual(p.returncode,1)
            for key in ('原稿第2行','评价时点','出院时评分'):
                self.assertIn(key,p.stdout.decode('utf8'))

    def test_docx_incomplete(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'tracked.docx'
            with zipfile.ZipFile(p,'w') as z:
                z.writestr('word/document.xml','<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:ins><w:r><w:t>word</w:t></w:r></w:ins></w:p></w:body></w:document>')
            r=subprocess.run([sys.executable,str(ROOT/'scripts/verify_revision.py'),str(p),str(p),'--min-level','HIGH'],capture_output=True)
            self.assertEqual(r.returncode,1)
            self.assertIn(b'incomplete coverage',r.stdout)
            self.assertIn(b'REVIEW: 1',r.stdout)


def test_pair(a,b,expected):
    def test(self):
        for mode in ['strict','synthesis']:
            f=vr.graded_audit(a,b,mode=mode)
            self.assertEqual(f[0][0] if f else None,expected,(mode,f))
    return test


pairs=[
 ('纳入绝经前女性。','纳入绝经后女性。','HIGH'),
 ('We enrolled postmenopausal women.', 'We enrolled premenopausal women.', 'HIGH'),
 ('乙、甲两组评分分别为5分和8分。','甲、乙两组评分分别为5分和8分。','HIGH'),
 ('甲组12人，乙组6人','乙组12人，甲组6人','HIGH'),
 ('治疗组和对照组分别为13分和7分。','对照组和治疗组分别为13分和7分。','HIGH'),
 ('脾虚导致湿困。','湿困导致脾虚。','HIGH'),
 ('血虚引起头晕。','头晕导致血虚。','HIGH'),
 ('先祛邪，后扶正。','先扶正，后祛邪。','HIGH'),
 ('先补脾再清热','先清热再补脾','HIGH'),
 ('研究发现腹痛减轻[1]，腹胀减轻[2]。','研究发现腹胀减轻[1]，腹痛减轻[2]。','HIGH'),
 ('Pain resolved[1]. Cough resolved[2].','Cough resolved[1]. Pain resolved[2].','HIGH'),
 ('入组时评分为5分。','出院时评分为5分。','HIGH'),
 ('The benefit occurred only in women.', 'The benefit occurred in women.', 'REVIEW'),
 ('The endpoint was stroke or death.', 'The endpoint was stroke and death.', 'HIGH'),
 ('复合结局包括卒中或死亡。','复合结局包括卒中及死亡。','HIGH'),
 ('P=0.03','P = 0.03',None), ('P=0.03','P < 0.03','HIGH'),
 ('50%','50.0%','INFO'),('0.5 g','500 mg','INFO'),('服用2.50 mg','服用2500 μg','INFO'),
 ('0.5 g','500 g','HIGH'), ('0.5 g/kg','500 mg','HIGH'),('0.5 g','500 mg/kg','HIGH'),
 ('0.5 g/日','500 mg/次','HIGH'),('A 0.5 g','B 500 mg','HIGH'),
 ('Group A had higher scores than group B.', 'Group B had lower scores than group A.', 'INFO'),
 ('Group A had higher scores than group B.', 'Group B had higher scores than group A.', 'HIGH')]
for ix,item in enumerate(pairs):
    setattr(Signals,'test_relation_%02d'%ix,test_pair(*item))
