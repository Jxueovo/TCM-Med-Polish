"""Synthetic fixtures only. No language model, network or historical scores."""
import contextlib
import csv
import io
import json
import sys
import re
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent))
import run as r


class PairedTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)/'trial'
        self.skill = r.HERE.parent
        self.paths = [self.root/f'judge-{i}.csv' for i in (1,2)]

    def prepare(self,lang='en',seed='test'):
        with contextlib.redirect_stdout(io.StringIO()):
            r.init(self.root,lang,self.skill)
            for k in r.IDS:
                for arm in 'AB':
                    r.write(self.root/arm/(k+'.txt'), f'{arm} synthetic sample {k}')
            r.blind(self.root,seed)
        self.key = json.loads(r.read(self.root/'blind/organizer.json'))

    def fill(self,lang='en',gain=1):
        for rnd,path in enumerate(self.paths,1):
            directory = self.root/f'blind/round{rnd}'
            with (directory/'scores.csv').open(encoding='utf-8-sig',newline='') as f:
                data=list(csv.DictReader(f))
            for row in data:
                k=row['id']
                packet=r.read(directory/f'{k}.txt')
                first='A' if packet.index('A synthetic')<packet.index('B synthetic') else 'B'
                order=first+('B' if first=='A' else 'A')
                row.update(choice=str(order.index('B')+1),reason='synthetic fixture')
                for v,arm in enumerate(order,1):
                    for i,cap in enumerate(r.CAP[lang],1):
                        z=cap-2+(gain if arm=='B' and i==1 else 0)
                        row[f'v{v}_d{i}']=str(z)
                    row[f'error{v}']='A' if k=='04' and arm=='A' else '0'
            with path.open('w',encoding='utf-8',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=r.COLUMNS)
                writer.writeheader()
                writer.writerows(data)

    def test_briefs(self):
        for lang,which,tag in [('zh',[17,18,19],'允许调整'),('en',[13,14,15],'You may reorganize')]:
            self.assertEqual([int(k) for k,(u,t) in r.inputs(lang).items() if tag in u],which)

    def test_balance(self):
        for lang in r.LANG:
            for i in range(30):
                key=r.order_for(lang,str(i))
                self.assertEqual(key,r.order_for(lang,str(i)))
                self.assertEqual(list(key.values()).count('BA'),10)
                start=0
                for group,n in r.STRATA[lang]:
                    self.assertLessEqual(abs(sum(1 if key[k]=='BA' else -1 for k in r.IDS[start:start+n])),1)
                    start+=n

    def test_every_swap_is_exact(self):
        self.prepare()
        for k in r.IDS:
            def parts(j):
                return re.split('Version [12]\\n',r.read(self.root/f'blind/round{j}/{k}.txt'))
            src,x,y=parts(1)
            s,a,b=parts(2)
            self.assertEqual((src,x.strip(),y.strip()),(s,b.strip(),a.strip()))
            self.assertEqual(len(list((self.root/'blind/round1').iterdir())),22)

    def test_en(self):
        self.prepare();self.fill()
        out=r.summarize(self.root,self.paths)['all']
        self.assertEqual(out['descriptive_t95'],[1,1])
        self.assertEqual(out['item_wins'],dict(B=20,A=0,T=0))
        self.assertEqual(out['error_flags']['A']['A'],2)
        self.assertEqual(out['same_choice_after_swap_including_ties'],[20,20])
        self.assertEqual(out['preferences']['B'],40)

    def test_zh_half_points(self):
        self.prepare('zh');self.fill('zh',0.5)
        self.assertEqual(r.summarize(self.root,self.paths)['all']['delta_B_minus_A'],0.5)

    def test_equal_weight_not_pseudoreplication(self):
        self.prepare();self.fill()
        other=[p.with_name('other-'+p.name) for p in self.paths]
        for a,b in zip(self.paths,other):
            b.write_text(a.read_text(encoding='utf-8').replace(',24,',',22,'),encoding='utf-8')
        result=r.summarize(self.root,self.paths+other)['all']
        self.assertEqual(result['n_items'],20)
        self.assertEqual(result['pair_ratings'],80)
        self.assertEqual(result['item_wins']['T'],20)
        self.assertEqual(result['preferences']['B'],80)

    def test_reject_invalid_values(self):
        self.prepare();self.fill()
        path=self.paths[0];text=path.read_text(encoding='utf-8');lines=text.splitlines()
        for bad in [text.replace(',24,',',25.5,'),text.replace(',24,',',23.5,'),text.replace(',24,',',nan,'),
                    text.replace(',24,',',,'),text.replace('synthetic fixture',''),text.replace(',0,0,',',C,0,'),
                    '\n'.join(lines[:-1]),text+lines[-1]+'\n',text.replace('choice','selection')]:
            path.write_text(bad,encoding='utf8')
            with self.assertRaises(ValueError):r.summarize(self.root,self.paths)

    def test_reject_round_mismatch(self):
        self.prepare();self.fill()
        for paths in (self.paths[:1], self.paths[::-1], self.paths*2):
            with self.assertRaises(ValueError):r.summarize(self.root,paths)

    def test_no_overwrite(self):
        self.prepare()
        with self.assertRaises(FileExistsError):r.blind(self.root,'again')
        with self.assertRaises(FileExistsError):r.init(self.root,'zh',self.skill)

    def test_stale_edits(self):
        self.prepare();self.fill()
        (self.root/'B/05.txt').write_text('changed',encoding='utf8')
        with self.assertRaises(ValueError):r.summarize(self.root,self.paths)

    def test_modified_packet(self):
        self.prepare();self.fill()
        (self.root/'blind/round2/07.txt').write_text('changed',encoding='utf8')
        with self.assertRaises(ValueError):r.summarize(self.root,self.paths)


if __name__ == '__main__':
    unittest.main()
