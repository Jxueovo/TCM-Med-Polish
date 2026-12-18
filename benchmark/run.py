"""Offline paired editing benchmark. Python 3.9+, standard library only."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import secrets
from statistics import mean, stdev

HERE = Path(__file__).resolve().parent
LANG = {'zh': 'chinese', 'en': 'english'}
CAP = {'zh': (20, 20, 20, 15, 15, 10), 'en': (25, 20, 20, 15, 10, 10)}
STRATA = {'zh': [('TCM', 4), ('formulas', 4), ('integrative', 4), ('experimental', 4), ('synthesis_and_restraint', 4)],
          'en': [('intro', 3), ('methods', 2), ('results', 3), ('discussion', 4), ('review', 3), ('integrative', 3), ('restraint', 2)]}
IDS = tuple(f'{n:02}' for n in range(1, 21))
COLUMNS = ['run', 'round', 'id', 'choice'] + [f'v{i}_d{j}' for i in (1, 2) for j in range(1, 7)] + ['error1', 'error2', 'reason']


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding='utf-8-sig').strip()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='\n') as out:
        out.write(text)


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)


def inputs(lang):
    source = read(HERE / LANG[lang] / 'test-passages.md')
    briefs = re.findall(r'^> (.+)$', source, re.M)
    rows = re.findall(r'^## (\d\d) · [^\n]+\n\n([^\n]+)$', source, re.M)
    check(len(briefs) == 2 and tuple(k for k, _ in rows) == IDS, 'Check passage formatting')
    synth = range(17, 20) if lang == 'zh' else range(13, 16)
    return {k: (briefs[int(k) in synth] + '\n\n' + text, text) for k, text in rows}


def guides(lang, k):
    core = ['general-academic-writing', 'evidence-calibration']
    tcm = ['tcm-terminology', 'tcm-theoretical-writing']
    classic = tcm + ['tcm-classics-and-experience']
    link = ['tcm-modern-mechanisms']
    herbal = ['tcm-experimental-writing']
    review = ['review-and-thesis', 'evidence-synthesis', 'citation-guidelines']
    intro = ['introduction-and-conclusion']
    lab, clinic = ['basic-medical-research'], ['clinical-research']
    if lang == 'zh':
        core += ['chinese-medical-writing', 'chinese-cohesion']
        extra = ([tcm]*4 + [classic]*4 + [tcm+link]*4 + [lab+intro] + [lab]*3
                 + [lab+review+herbal, classic+review, lab+review, tcm])
    else:
        core += ['english-medical-writing', 'english-translationese', 'english-cohesion', 'english-medical-sections']
        extra = ([clinic+intro]*2 + [lab+intro] + [clinic]*2 + [lab] + [clinic]*3 + [lab]
                 + [clinic]*2 + [clinic+review, lab+review, clinic+review]
                 + [arm+tcm[:1]+link+(herbal if arm == lab else []) for arm in (clinic, lab, clinic)] + [clinic]*2)
    return ['SKILL.md'] + ['references/'+n+'.md' for n in core + extra[int(k)-1]]


def init(root, lang, skill):
    skill = skill.resolve()
    entry = read(skill / 'SKILL.md')
    check(not (skill / 'private').exists() and not re.search(r'\(private[/\\]', entry), 'Use a clean public skill directory')
    check(root != HERE and HERE not in root.parents, 'Keep generated files outside benchmark')
    check(root != skill and skill not in root.parents, 'Keep generated runs outside the skill directory')
    base = '你是一个中文助手。' if lang == 'zh' else 'You are a helpful assistant.'
    version = re.search(r'(?m)^\s*version:\s*(.+)$', entry)
    manifest = {'language': lang, 'skill_version': version[1].strip('"') if version else 'record manually',
                'run': 'run-'+secrets.token_hex(8), 'items': {}}
    prompts = inputs(lang)
    root.mkdir(parents=True, exist_ok=False)
    write(root/'system-A.txt', base)
    for k, (task, source) in prompts.items():
        paths = guides(lang, k)
        # Old snapshots retain their original inputs. Follow the public entry point.
        direct = 'references/anti-defensive-writing.md'
        if '(' + direct + ')' in entry and direct not in paths:
            paths.insert(3, direct)
        # Keep older public snapshots reproducible; include new guides only when routed.
        extra = ['academic-diagnosis'] if int(k) in (range(17,20) if lang=='zh' else range(13,16)) else []
        if lang=='en':
            extra += ['english-sentence-editing','medical-english-usage']
        for slug in extra:
            guide = 'references/'+slug+'.md'
            if '('+guide+')' in entry and guide not in paths:
                paths.append(guide)
        system = '\n\n'.join([base] + [read(skill / f) for f in paths])
        write(root/'system-B'/f'{k}.txt', system)
        write(root/'tasks'/f'{k}.txt', task)
        manifest['items'][k] = {'user': digest(task), 'source': digest(source), 'A': digest(base),
                                'B': digest(system), 'guides': paths}
    for arm in 'AB':
        (root / arm).mkdir()
    write(root/'manifest.json', dump(manifest))
    print('Prepared 20 tasks. Supply first complete edits as A/01.txt ... B/20.txt.')


def order_for(lang, seed):
    def rand(label):
        return digest(f'{seed}:{lang}:{label}')
    # Half the odd-sized strata get one extra B-first position.
    odd = sorted([s for s, n in STRATA[lang] if n % 2], key=rand)
    extra = odd[:len(odd)//2]
    first, start = {}, 0
    for s, n in STRATA[lang]:
        group = sorted(IDS[start:start+n], key=rand)
        for i, k in enumerate(group):
            first[k] = 'BA' if i < n//2 + (s in extra) else 'AB'
        start += n
    return first


def blind(root, seed=None):
    meta = json.loads(read(root/'manifest.json'))
    lang = meta['language']
    prompts = inputs(lang)
    seed = seed if seed is not None else secrets.token_hex(16)
    first = order_for(lang, seed)
    edits, hashes = {}, {}
    for k, (task, source) in prompts.items():
        m = meta['items'][k]
        check(digest(task) == digest(read(root/'tasks'/f'{k}.txt')) == m['user'] and digest(source) == m['source'], k+' task mismatch')
        edits[k] = {}
        for arm in 'AB':
            path = root/'system-A.txt' if arm == 'A' else root/'system-B'/f'{k}.txt'
            check(digest(read(path)) == m[arm], k+' system mismatch')
            text = read(root/arm/f'{k}.txt')
            check(text and '\ufffd' not in text, arm+k+' empty or unreadable')
            edits[k][arm] = text
            hashes[arm+k] = digest(text)
    out = root/'blind'
    out.mkdir(exist_ok=False)
    rubric = read(HERE/LANG[lang]/'evaluation-rubric.md')
    key = {'language': lang, 'run': meta['run'], 'seed': seed, 'first': first, 'edits': hashes,
           'manifest': digest(read(root/'manifest.json')), 'rubric': digest(rubric), 'packets': {}}
    for rnd in (1, 2):
        folder = out/f'round{rnd}'
        write(folder/'rubric.md', rubric+'\n')
        with (folder/'scores.csv').open('x', encoding='utf-8-sig', newline='') as f:
            sheet = csv.writer(f)
            sheet.writerow(COLUMNS)
            for k in IDS:
                sheet.writerow([meta['run'], rnd, k]+['']*(len(COLUMNS)-3))
                a,b = first[k][::1 if rnd == 1 else -1]
                title, version = ('原文','版本') if lang == 'zh' else ('Source','Version')
                text = (f'{k} · {title}\n{prompts[k][1]}\n\n{version} 1\n{edits[k][a]}'
                        f'\n\n{version} 2\n{edits[k][b]}\n')
                write(folder/f'{k}.txt', text)
                key['packets'][f'round{rnd}/{k}.txt'] = digest(text.strip())
    write(out/'organizer.json', dump(key))
    print('Send only one round folder at a time. Keep organizer.json and the rest of the run confidential.')


def ratings(path, key, rnd):
    lang = key['language']
    rows = {}
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        check(reader.fieldnames == COLUMNS, f'{path}: unexpected CSV header')
        for i,row in enumerate(reader, 2):
            tag = f'{path}:{i}'
            check(None not in row and all(x and x.strip() for x in row.values()), tag+' missing/extra fields')
            k = row['id'].strip().zfill(2)
            check(k in IDS and k not in rows, tag+' invalid/duplicate ID')
            check(row['run']==key['run'] and row['round']==str(rnd), tag+' wrong run/round')
            order = key['first'][k][::1 if rnd==1 else -1]
            choice = row['choice'].strip().upper()
            check(choice in ('1','2','T'), tag+' preference: 1/2/T')
            record = {'choice': 'T' if choice=='T' else order[int(choice)-1], 'position': choice}
            for v,arm in enumerate(order, 1):
                scores = []
                for j, cap in enumerate(CAP[lang],1):
                    x = float(row[f'v{v}_d{j}'])
                    check(0<=x<=cap and (x*(2 if lang=='zh' else 1)).is_integer(), tag+' invalid score')
                    scores.append(x)
                grade = row[f'error{v}'].strip().upper()
                check(grade in (('0','C','B','A') if lang=='zh' else ('0','A')),tag+' invalid error code')
                record[arm] = {'dims': scores, 'total': sum(scores), 'error':grade}
            rows[k]=record
    check(set(rows)==set(IDS),f'{path}: need 20 distinct complete pairs')
    return rows


def summarize(root, paths):
    key = json.loads(read(root/'blind/organizer.json'))
    lang = key['language']
    check(key['first']==order_for(lang,key['seed']), 'Order key changed')
    check(digest(read(root/'manifest.json'))==key['manifest'], 'Manifest changed')
    for rnd in (1,2):
        check(digest(read(root/'blind'/f'round{rnd}'/'rubric.md')) == key['rubric'], 'Rubric changed')
    for rel,h in key['packets'].items():
        check(digest(read(root/'blind'/rel)) == h, rel+' changed after blinding')
    for name,h in key['edits'].items():
        check(digest(read(root/name[0]/(name[1:]+'.txt')))==h, name+' changed after blinding')
    check(paths and len(paths)%2==0, 'Supply two files per judge, round 1 then round 2')
    check(len(set(p.resolve() for p in paths))==len(paths),'Repeated score file')
    rounds = [ratings(p,key,i%2+1) for i,p in enumerate(paths)]
    def counts(values,labels):
        return {label:values.count(label) for label in labels}
    def collect(group):
        per = {}
        for k in IDS:
            scores = [r[k] for r in group]
            a,b = [mean(s[arm]['total'] for s in scores) for arm in 'AB']
            per[k] = {'A':a, 'B':b, 'delta':b-a, 'preferences':counts([s['choice'] for s in scores],'BTA')}
        d = [p['delta'] for p in per.values()]
        half = 2.0930240544 * stdev(d)/math.sqrt(20)  # two-sided t(19), 95%
        cats, start = {},0
        for name,n in STRATA[lang]:
            cats[name]={'items':n, 'mean_delta':mean(d[start:start+n])}
            start+=n
        flat = [r[k] for r in group for k in IDS]
        agreement = [r1[k]['choice']==r2[k]['choice'] for r1,r2 in zip(group[::2],group[1::2]) for k in IDS]
        return {'n_items':20, 'pair_ratings':len(flat), 'mean_A':mean(p['A'] for p in per.values()),
                'mean_B':mean(p['B'] for p in per.values()), 'delta_B_minus_A':mean(d),
                'descriptive_t95':[mean(d)-half,mean(d)+half],
                'item_wins':counts(['B' if z>0 else 'A' if z<0 else 'T' for z in d],'BTA'),
                'preferences':counts([s['choice'] for s in flat],'BTA'),
                'position_by_round':[counts([r[k]['position'] for r in group[i::2] for k in IDS],'12T') for i in range(2)],
                'same_choice_after_swap_including_ties':[sum(agreement),len(agreement)],
                'error_flags':{a:counts([s[a]['error'] for s in flat],'0CBA') for a in 'AB'},
                'dimension_deltas':[mean(s['B']['dims'][j]-s['A']['dims'][j] for s in flat) for j in range(6)],
                'by_category':cats,'items':per}
    return {'language':lang,'run':key['run'],'all':collect(rounds),
            'csv_sha256':[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths],
            'by_judge':[collect(rounds[i:i+2]) for i in range(0,len(rounds),2)]}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest='command', required=True)
    init_cmd = sub.add_parser('init',help='Prepare separate system and user messages')
    init_cmd.add_argument('language',choices=LANG)
    init_cmd.add_argument('run',type=Path)
    init_cmd.add_argument('--skill',type=Path,default=HERE.parent)
    mask = sub.add_parser('blind',help='Build two anonymous rounds from completed edits')
    mask.add_argument('run',type=Path)
    mask.add_argument('--seed',help='Optional secret for reproducible orders')
    score = sub.add_parser('score',help='One language and judge type per report')
    score.add_argument('run',type=Path)
    score.add_argument('csv',nargs='+',type=Path)
    score.add_argument('--out',type=Path,required=True)
    args = cli.parse_args()
    try:
        root = args.run.resolve()
        if args.command == 'init':
            init(root,args.language,args.skill)
        elif args.command == 'blind':
            blind(root,args.seed)
        else:
            result = summarize(root,args.csv)
            write(args.out,dump(result)+'\n')
            print(dump({k:v for k,v in result['all'].items() if k not in ('items','by_category')}))
    except (OSError,ValueError,KeyError,csv.Error) as exc:
        cli.error(str(exc))


if __name__ == '__main__':
    main()
