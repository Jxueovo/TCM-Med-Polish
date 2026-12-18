"""Fictional strings only; no manuscript or network access."""
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import verify_revision as vr


class CheckEdits(unittest.TestCase):
    def test_protected(self):
        self.assertFalse(vr.audit('健脾为主', '以健脾为主', ['健脾']))
        self.assertTrue(vr.audit('健脾为主', '以和胃为主', ['健脾']))
        self.assertTrue(vr.audit('甲', '甲', ['乙']))

    def test_docx_body_table(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'sample.docx'
            with zipfile.ZipFile(p, 'w') as z:
                z.writestr('word/document.xml', '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>A</w:t><w:t>B</w:t></w:r></w:p><w:tbl><w:tr><w:tc><w:p><w:r><w:t>10</w:t></w:r></w:p></w:tc></w:tr></w:tbl></w:body></w:document>')
            self.assertEqual(vr.read(p), 'AB\n10')

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, terms = (Path(d) / name for name in ['甲.txt','b.md','terms.txt'])
            a.write_text('A n=3', encoding='utf-8-sig')
            terms.write_text('A', encoding='utf-8')
            for text, status in [('A n=3',0),('A n=4',1),('B n=3',1),('',2)]:
                b.write_text(text, encoding='utf-8')
                result = subprocess.run([sys.executable, str(ROOT/'scripts'/'verify_revision.py'),str(a),str(b),'--keep',str(terms)], capture_output=True)
                self.assertEqual(result.returncode, status, result.stderr)
                self.assertEqual(b.read_text(encoding='utf-8'), text)

    def test_unflagged_edits(self):
        for before, after in [('脾失健运，水湿内停','若脾失健运，则水湿内停'),('At day 4, n=9.','On day 4, n=9.'),('组间差异无统计学意义','两组间差异无统计学意义')]:
            self.assertEqual(vr.audit(before,after),[])


def changed(pair):
    def test(self):
        self.assertTrue(vr.audit(*pair),pair)
    return test


for k, pair in enumerate([
    ('P<0.05','P<0.01'), ('P<0.05','P>0.05'), ('血清','血浆'), ('治疗组','对照组'),
    ('升高','降低'), ('有统计学意义','无统计学意义'), ('小鼠','患者'), ('预测','验证'),
    ('图3','图4'), ('表2','表4'), ('[2,3]','[2]'), ('PMID:123','PMID:124'),
    ('10.1000/abc','10.1000/xyz'), ('3 mg','3 μg'), ('n=3 n=3','n=3'),
    ('血清3血浆4','血浆3血清4'), ('SD','SEM'), ('increased','decreased'),
    ('4.2%','−4.2%'), ('Fig. 3A','Fig. 3B'), ('mRNA','蛋白'), ('CI 2–4','CI 4–2'),
    (r'\cite{refA}',r'\cite{refB}'), ('5 mL','5 μL'), ('P≤0.05','P≥0.05')
]):
    setattr(CheckEdits, f'test_difference_{k:02d}', changed(pair))

if __name__ == '__main__':
    unittest.main()
