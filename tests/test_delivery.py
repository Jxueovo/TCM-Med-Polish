"""Offline packaging and CLI regression checks using synthetic examples."""
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Delivery(unittest.TestCase):
    def check_cli(self, label, *files):
        with tempfile.TemporaryDirectory() as temp:
            paths = [Path(temp) / ('中文 %d.txt' % n) for n in (1, 2)]
            for path, text in zip(paths, files):
                path.write_text(text, encoding='utf8')
            return subprocess.run([sys.executable, '-B', str(ROOT / 'scripts/verify_revision.py'),
                                   *map(str, paths)], capture_output=True, encoding='utf8',
                                  env=dict(os.environ, PYTHONIOENCODING=label))

    def test_redirected_cp1252(self):
        result = self.check_cli('cp1252', '白术为君，陈皮为佐。', '陈皮为君，白术为佐。')
        self.assertEqual(result.returncode, 1)
        self.assertIn('白术', result.stdout)
        self.assertIn('Flag groups:', result.stdout)
        self.assertNotIn('Traceback', result.stderr)

    def test_read_error(self):
        result = self.check_cli('ascii', '文本')
        self.assertEqual(result.returncode, 3)
        self.assertIn('Input error:', result.stderr)
        self.assertIn('中文', result.stderr)

    def test_entry_routes(self):
        s = (ROOT / 'SKILL.md').read_text(encoding='utf8')
        for guide in ['medical-chinese-to-english', 'tcm-translation-review']:
            self.assertIn('(references/' + guide + '.md)', s)

    @unittest.skipIf((ROOT / 'private').exists(), 'Build only from public sources')
    def test_standalone(self):
        spec = importlib.util.spec_from_file_location('portable', ROOT / 'scripts/build_portable.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        generated = dict(module.generate())
        self.assertEqual(len(generated), 5)
        notice = (ROOT / 'LICENSE').read_text(encoding='utf8').strip()
        for name, text in generated.items():
            self.assertEqual((ROOT / 'portable' / name).read_text(encoding='utf8'), text)
            for phrase in (notice, 'Copyright (c) 2026 Kiterlin', 'Follow the requested sequence'):
                self.assertEqual(text.count(phrase), 1)
            for heading in ('## 中文医学论文英译 | Chinese manuscripts into medical English',
                            '## 中医英译的专业复核与作者标注 | Review and author queries',
                            '## 全文一致性检查 | Manuscript consistency review',
                            '## 作者与导师写作风格校准 | Author style calibration'):
                self.assertEqual(text.count(heading), int('Lite' not in name))
            for external in ('SKILL.md','verify_revision.py'):
                self.assertNotIn(external, text)

    def test_portable_auto_in_all_guides(self):
        files = sorted((ROOT/'portable').glob('TCM-Med-Polish-*.md'))
        self.assertEqual(len(files), 5)
        for f in files:
            with self.subTest(guide=f.name):
                text = f.read_text(encoding='utf8')
                self.assertEqual(text.count('### Auto ·'), 1)
                self.assertIn('### Auto ·', text[:1400])
                self.assertIn('Polish this', text)
                self.assertNotIn('](references/', text)

    def test_auto_preserves_authority(self):
        for f in (ROOT/'portable').glob('TCM-Med-Polish-*.md'):
            with self.subTest(guide=f.name):
                auto = f.read_text(encoding='utf8').split('### Auto ·',1)[1].split('### 共同边界',1)[0]
                for rule in ('最多做标准润色','逐字保留','不自动合引或移句','不可倒推','独立实验单位','原语言','No unsolicited translation'):
                    self.assertIn(rule, auto)

    def test_style_rule_in_entry_and_portables(self):
        files = [ROOT/'SKILL.md', *sorted((ROOT/'portable').glob('TCM-Med-Polish-*.md'))]
        self.assertEqual(len(files), 6)
        for file in files:
            with self.subTest(file=file.name):
                text = file.read_text(encoding='utf8')
                self.assertEqual(text.count('不以缩短篇幅为目标'), 1)
                self.assertIn('随机人数不能反推纳入人数', text)

    def test_scope_checks_in_all_guides(self):
        for file in (ROOT/'portable').glob('TCM-Med-Polish-*.md'):
            s = file.read_text(encoding='utf8')
            for cue in ('中文摘要、英文摘要、正文分别', '英文全称，缩写', '纯文本不能确认原文件字形', '不带下划线的（待确认）'):
                self.assertIn(cue, s, file.name)

    def test_format_review_is_scoped(self):
        guide = (ROOT/'references'/'manuscript-consistency.md').read_text(encoding='utf8')
        self.assertIn('缩写首次定义、统计符号格式', (ROOT/'SKILL.md').read_text(encoding='utf8'))
        for cue in ('三区各定义一次不算重复', '只查格式不改稿', '字形未核', 'TNF-α', 'PSQI', '*P*', '*r*'):
            self.assertIn(cue, guide)

    def test_length_neutral_rubrics(self):
        for lang, cue in [('chinese', '字数增减本身不加分也不扣分'),
                          ('english', 'not the change in word count')]:
            rubric = (ROOT/'benchmark'/lang/'evaluation-rubric.md').read_text(encoding='utf8')
            self.assertIn(cue, rubric)
