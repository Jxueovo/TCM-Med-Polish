"""Local bilingual revision triage. UTF-8 text/Markdown or DOCX main body. No writes."""
import argparse, re, sys, zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET


def read(path, warnings=None):
    p = Path(path)
    if p.suffix.lower() != '.docx':
        return p.read_text(encoding='utf-8-sig')
    with zipfile.ZipFile(p) as z:
        root = ET.fromstring(z.read('word/document.xml'))
    w = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    for tag in ('commentRangeStart','commentReference','instrText','drawing','object','pict','txbxContent','del','ins','moveFrom','moveTo','fldChar','footnoteReference','endnoteReference'):
        if root.find('.//'+w+tag) is not None:
            if warnings is not None: warnings.append((p.name,tag))
            else: print('REVIEW DOCX: '+tag+' requires separate verification', file=sys.stderr)
    if any(el.tag.endswith(('}oMath','}oMathPara')) for el in root.iter()):
        if warnings is not None: warnings.append((p.name,'equation'))
        else: print('REVIEW DOCX: equation requires separate verification', file=sys.stderr)
    return '\n'.join(''.join(t.text or '' for t in para.iter(w+'t')) for para in root.iter(w+'p'))

num = r'[+−-]?(?:\d+(?:[.]\d+)*|\.\d+)(?:[eE][+-]?\d+)?[%％]?'
patterns = {
 'numbers': num,
 'statistics': r'(?<![A-Za-z])(?:[pPnNtTFrzZ]|χ[²2]|CI|OR|HR|RR)\s*(?:[<>=≤≥≠＜＞＝]+)\s*'+num,
 'references': r'[\[［]\s*\d+(?:\s*[,，;；–—~-]\s*\d+)*\s*[\]］]|\\cite\w*\{[^}]+\}',
 'identifiers': r'(?i)10\.\d{4,9}/[-A-Z0-9._;()/:]+[A-Z0-9)]|PMID\s*[:：]?\s*\d+',
 'figures': r'(?i)(?:附表|附图|表|图|fig(?:ure)?s?\.?|tables?)\s*[SB]?\d+(?:[-.]\d+)?[a-z]?',
 'terms': r'(?<![a-zA-Z])[A-ZΑ-Ω]{2,}[a-zA-Z0-9α-ω₀-₉-]*|Glu|Gln|mg|μg|kg|μmol|mmol|mL|[μµ]L',
 'direction': r'无统计学意义|有统计学意义|差异不显著|无显著|显著|[↑↓]|升高|降低|减少|增加|下降|改善|上调|下调|增强|减弱|(?i:\b(?:increas|decreas|reduc|elevat)\w*|\b(?:higher|lower|not|no|significant)\b)',
 'context': r'对照组|治疗组|试验组|模型组|低剂量|中剂量|高剂量|血清|血浆|海马|下丘脑|脑组织|蛋白|含量|功能|小鼠|大鼠|患者|预测|验证|证实|介导|(?i:\b(?:serum|plasma|hippocamp\w+|hypothalam\w+|protein|mRNA|mice|rats?|patients?|predicted|confirmed|mediated)\b)'
}


# Numeric citations and simple TeX keys only. Do not consume decimal intervals.
CITE = re.compile(r'[\[［]\s*[0-9]+(?:\s*[,，;；–—~－-]\s*[0-9]+)*\s*[\]］]|\\cite\w*\{[^{}]+\}')
SEP = re.compile('[,，;；]')
DASH = re.compile('[–—~－-]')
UNIT = (r'(?:nmol|[μµu]mol|mmol|mol|[μµu]g|ng|pg|mg|kg|g|[μµu]L|mL|dL|L|IU|U|mM|nM|[μµu]M|'
        r'mmHg|mm|cm|m|℃|°C|Hz|ms|min|sec|s|hr|h|d|wk|years?|months?|weeks?|days?|hours?|minutes?|seconds?)(?![A-Za-z])'
        r'|微克|毫克|千克|克|毫升|微升|小时|分钟|周|月|年|天|日|秒|次')
QUANTITY = r'(?:'+num+r')\s*(?:'+UNIT+r')(?:\s*/\s*(?:'+UNIT+r'))*'
DOSE = re.compile(r'([\u4e00-\u9fff]{2,10})\s*[:：]?\s*('+QUANTITY+r')')
patterns['references'] = CITE.pattern
patterns['quantities'] = QUANTITY
patterns['timing'] = (r'(?:治疗|干预|给药|造模|服药|用药|术|实验|手术|处理|刺激|入院|出院)(?:之)?[前后]|基线|末次随访|'
                      r'(?i:\b(?:before|after|baseline|pre-treatment|post-treatment)\b)')
patterns['polarity'] = (r'(?:并未|未见|尚未|并无|不能|不|未|无|有|存在)?(?:明显|显著)?'
                        r'(?:达到?统计学意义|统计学差异|显著性差异|差异|显著|升高|上升|下降|降低|提高|增高|减少|增加|'
                        r'改善|上调|下调|增强|减弱|优于|劣于|高于|低于|多于|少于|大于|小于|超过|等于|相关|有效)')
patterns['context'] += r'|给药组|干预组|安慰剂组|正常组|中剂量|体温|心率|血压|脾虚|气滞|气虚|血虚|湿热|肝郁|脾胃虚弱'


def expand(token):
    if token.startswith('\\'):
        keys = [x.strip() for x in token.split('{', 1)[1][:-1].split(',')]
        if any(not k for k in keys):
            raise ValueError('empty cite key')
        return {'key:'+k for k in keys}
    ids = set()
    for item in SEP.split(token[1:-1]):
        parts = DASH.split(item)
        if len(parts) > 2 or any(len(p.strip()) > 7 for p in parts):
            raise ValueError('ambiguous citation')
        lo, hi = int(parts[0]), int(parts[-1])
        if not 1 <= lo <= hi or hi-lo > 1000:
            raise ValueError('check citation range')
        ids.update(str(n) for n in range(lo, hi+1))
    return ids


def source_ids(text):
    ids = set()
    for match in CITE.finditer(text):
        ids.update(expand(match.group()))
    return ids


def citation_context(text, terms):
    """Nearby anchors are review prompts, not semantic evidence matching."""
    mapping = set()
    anchor = re.compile('|'.join('(?:'+patterns[k]+')' for k in ('context','polarity','direction','terms','quantities')))
    text = CITE.sub(lambda m: m[0].replace('，', ',').replace('；', ',').replace(';', ','), text)
    for clause in re.split(r'[。；;，！？\n]|(?<!\d)\.\s+', text):
        last, labels = 0, ()
        for m in CITE.finditer(clause):
            part = clause[last:m.start()].strip()
            if part:
                labels = tuple(anchor.findall(part)) + tuple(k for k in terms if k in part)
            for key in expand(m.group()):
                mapping.add((key, labels))
            last = m.end()
    return mapping


def compare(flags, name, x, y):
    if Counter(x) != Counter(y):
        flags.append((name, dict(Counter(x)-Counter(y)), dict(Counter(y)-Counter(x))))
    elif x != y:
        flags.append((name, 'order changed'))


# English signals are triage only. Group order is deliberately checked even
# in synthesis mode: a reordered comparison can reverse the reported result.
EN_SIGNALS = re.compile(
    r'\b(?:associat(?:ed|ion|ions)|correlat(?:ed|ion|ions)|caus(?:e[sd]?|al|ation|ing)|'
    r'mediat(?:e[sd]?|ion|ing)|predict(?:ed|s|ion)?|required for|may|might|could|'
    r'unadjusted|adjusted|crude|adjustment|mean|median|interquartile range|'
    r'odds ratio|hazard ratio|risk ratio|relative risk|percentage points?|'
    r'expression|activity|activities|locali[sz]ation|concentrations?|binding|'
    r'equivalen(?:ce|t)|non[- ]?inferior(?:ity)?|superior(?:ity)?|'
    r'non[- ]?significant(?:ly)?|significantly|neither|without|failed to)\b', re.I)
EN_GROUP = re.compile(
    r'\b(?i:group|arm)\s+[A-Z0-9]\b|'
    r'\b(?i:(?:[a-z][a-z0-9-]*\s+)(?:group|arm)(?!\s+(?-i:[A-Z0-9])\b)|placebo|controls?|vehicle|sham|'
    r'intervention|treatment|exercise|untreated|treated|(?:high|low|medium)[- ]dose)\b')
EN_DOSE = re.compile(
    r'\b((?i:drug|compound|formula|agent)\s+[a-zA-Z0-9-]+|[a-zA-Z][a-zA-Z0-9-]{2,})\b'
    r'\s*(?:[:(=]\s*|at\s+|,\s*)?(' + QUANTITY + r')')


def english_anchors(text):
    def clean(s):
        return ' '.join(s.casefold().split())
    signals = [clean(m[0]) for m in EN_SIGNALS.finditer(text)]
    groups = [clean(m[0]) for m in EN_GROUP.finditer(text)]
    doses = []
    for m in EN_DOSE.finditer(text):
        if clean(m[1]) in {'the','and','or','received','with','for','given','was','dose','daily','per','each','plus','versus','from','than','were','after','before'}:
            continue
        if re.search(r'(?:[μµunpmk]?g|[μµum]?L|IU)(?:/|$)',m[2]):
            doses.append((clean(m[1]),re.sub(r'\s+', '',m[2])))
    for m in DOSE_FIRST.finditer(text):
        if re.search(r'(?:[μµunpmk]?g|[μµum]?L|IU)(?:/|$)',m[1]):
            doses.append((clean(m[2]),re.sub(r'\s+', '',m[1])))
    return signals, groups, doses


# Local lexical cues, not a drug dictionary or a parser for clinical evidence.
# Same digits can belong to different drugs, endpoints or contrasts.
LEVELS = ('HIGH', 'REVIEW', 'INFO')
NAME = r'(?:(?i:drug|agent|compound|formula)\s+[a-zA-Z0-9-]+|[a-zA-Z][a-zA-Z0-9-]*)'
DOSE_FIRST = re.compile(r'(?<![\w.])(' + QUANTITY + r')\s+(?i:of)\s+(' + NAME + r')\b')
ENDPOINT = re.compile(
    r'\b(primary|secondary|exploratory)\s+(?:efficacy\s+|safety\s+)?(?:outcomes?|end[ -]?points?|measures?)\b'
    r'|(主要|次要|探索性)(?:疗效|安全性)?(?:终点|结局|评价指标|观察指标|指标)', re.I)
CHANGE = re.compile(
    r'\b(?:fell|fallen|fall|rose|risen|rise|declined?|dropped|drop|increased?|decreased?|reduced?|changed?|improved?)'
    r'\s+(?:(?:significantly|markedly)\s+)?(?P<en>by|to)\s+'
    r'|(?:下降|降低|升高|上升|减少|增加|降|升|减)(?P<zh>至|到|了)?\s*(?=[+−.\d-])', re.I)
DIRECT = re.compile(
    r'\b(?:with|on|for|in|receiving|taking)\s+(?:the\s+)?(' + NAME + r')'
    r'(?:\s+(?:group|arm))?\s+(?:than|vs\.?|versus|compared (?:with|to))\s+'
    r'(?:(?:with|on|for|in|receiving|taking)\s+)?(?:the\s+)?(' + NAME + r')\b', re.I)
DIRECTION = re.compile(
    r'\b(?:increase[ds]?|increasing|higher|more|greater|rose|rises?|elevated|decrease[ds]?|decreasing|'
    r'lower|less|fewer|fell|fall|reduced|reductions?|declined?|dropped)\b|升高|上升|增加|高于|下降|降低|减少|低于|↑|↓', re.I)
UP = re.compile(r'increas|higher|more|greater|rose|rise|elevated|升高|上升|增加|高于|↑', re.I)
NEGATION = re.compile(r'\b(?:no|not|neither|without|failed to|non[- ]?significant(?:ly)?)\b|'
                      r'(?:未见|未达|未|不|无)(?:明显|显著|统计学意义|差异|升高|降低|变化|改善|增加|减少)', re.I)


SIGNIFICANCE = re.compile(r'\b(?:non[- ]?)?significant(?:ly)?\b|显著|统计学意义',re.I)
ROLE_VALUE = re.compile(r'\b(primary|secondary)\s+(?:outcome|end[ -]?point)\s+(?:was|is|:)\s+([a-z][a-z0-9-]*)\b|'
                        r'(主要|次要)(?:终点|结局)(?:为|是|：)([一-龥a-z0-9-]{1,18})',re.I)


def local_cues(text):
    roles = [(m[1] or m[2]).casefold() for m in ENDPOINT.finditer(text)]
    changes = []
    for m in CHANGE.finditer(text):
        amount = re.match(num, text[m.end():m.end()+50])
        if amount:
            kind = 'to' if (m['en'] or '').lower() == 'to' or m['zh'] in ('至','到') else 'by'
            changes.append((kind, amount[0]))
    pairs = [(a.casefold(),b.casefold()) for a,b in DIRECT.findall(text)]
    directions = ['up' if UP.match(m[0]) else 'down' for m in DIRECTION.finditer(text)]
    return [roles, changes, pairs, directions, len(NEGATION.findall(text))]


def risk_checks(a, b, flags, mode):
    def dedup(text):
        # Mirror the existing exception for repeated identical, nonnumeric
        # clauses after citation masking; do not collapse distinct findings.
        if mode != 'synthesis':
            return text
        kept=[]
        for part in re.split(r'[。；;！？\n]|(?<!\d)\.\s+', text):
            part=part.strip()
            if part and (not kept or kept[-1]!=part or re.search(r'\d',part)):
                kept.append(part)
        return '\n'.join(kept)
    a,b=dedup(a),dedup(b)
    x,y=local_cues(a),local_cues(b)
    new_pairs=set(y[2])
    for label, u, v in zip(('endpoint priority','change by/to','direct comparison','direction cue'),x[:4],y[:4]):
        if label == 'direct comparison' and any((right,left) in new_pairs for left,right in set(u)-new_pairs if left!=right):
            flags.append(('reversed comparator',u,v))
        elif label == 'direction cue':
            if u != v and u and v and len(u)==len(v):
                flags.append(('opposite direction',u,v))
            elif u != v:
                compare(flags,label,u,v)
        else:
            compare(flags,label,u,v)
    def role_map(text):
        return [((i or k).lower(), (j or l).lower()) for i,j,k,l in ROLE_VALUE.findall(text)]
    left, right = role_map(a), role_map(b)
    if left and right and Counter(left)!=Counter(right):
        same_terms = Counter(m for _,m in left)==Counter(m for _,m in right)
        compare(flags, 'endpoint assignment' if same_terms else 'endpoint wording',left,right)
    if len(SIGNIFICANCE.findall(a))!=len(SIGNIFICANCE.findall(b)):
        flags.append(('significance cue',len(SIGNIFICANCE.findall(a)),len(SIGNIFICANCE.findall(b))))
    if x[4]!=y[4]:
        flags.append(('negation cue',x[4],y[4]))


# Conservative Chinese editing cues. Compare local assignments, not translations.
# No diagnostic inference or prescription interpretation is performed.
_TCM_ROLE = re.compile(r'([一-龥、]{1,24}?)(?:共|同|皆|均)?(?:为|作|任)(君|臣|佐|使)(?:药)?(?=$|[，,。；;、：:\s])')
_TCM_WEIGHT = re.compile(r'([一-龥]{1,16}?)为(主|辅|次)(?=$|[，,。；;、：:\s])')
_TCM_STAGE = re.compile(r'(发作时|发作期|缓解期|间歇期|急性期|恢复期|初期|后期)[，,]?(?:治疗)?(?:重在|注重|以|宜|当|侧重|重用|用)([一-龥]{2,12})')
_TCM_ADD = re.compile(r'(?:酌情|酌|另|可)?(?:加用|加服|加|配伍)([一-龥]{2,7})(?=$|[，,。；;、：:\s\d])')
_TCM_IF = re.compile(r'(?:若(?:兼见|兼|见)?|如兼|如见|兼见|伴有|伴见)([一-龥]{1,10}?)(?:者)?[，,]?(?:则|宜|可|予|酌情|酌)*$')
_TCM_FREQ = re.compile(r'(偶有|偶见|偶尔出现|时有|常见|常有|频发|多见)([一-龥]{2,10})(?=$|[，,。；;、：:\s])')


def tcm_cues(text):
    text = re.sub(r"\[\d+(?:[,，–-]\d+)*\]", "", text)
    entries = [Counter() for _ in range(5)]
    role, priority, phase, conditional, freq = entries
    for line in re.split(r'[；;。！？\n]', text):
        line = re.sub(r'[ \t　]', '', line)
        for m in _TCM_ROLE.finditer(line):
            term = re.sub(r'^(?:本方中|方中|方内|以|用|取|重用|配伍)+', '', m[1])
            for herb in term.split('、'):
                if 2 <= len(herb) <= 9:
                    role[herb, m[2]] += 1
        for m in _TCM_WEIGHT.finditer(line):
            label = re.sub(r'^(?:故|治疗|治法|治当|本方|本证|当|应|宜|以|兼以|辅以|而)+', '', m[1])
            if 2 <= len(label) <= 9:
                priority[label, m[2]] += 1
        for m in _TCM_STAGE.finditer(line):
            phase[re.sub('为[主辅次]$', '', m[2]), m[1]] += 1
        for m in _TCM_ADD.finditer(line):
            before = line[max(0, m.start()-20):m.start()]
            cond = _TCM_IF.search(before)
            if cond:
                conditional[m[1],cond[1]] += 1
        for m in _TCM_FREQ.finditer(line):
            cue = '偶' if m[1].startswith('偶') else m[1]
            freq[m[2],cue] += 1
    return entries


def check_tcm(a,b,flags):
    if not re.search('[一-龥]',a) or not re.search('[一-龥]',b):
        return
    names = ['formula role','priority','phase','conditional addition','frequency']
    for i,(x,y) in enumerate(zip(tcm_cues(a),tcm_cues(b))):
        if x == y:
            continue
        lost, gained = x-y, y-x
        same_subject = {k for k,_ in lost} & {k for k,_ in gained}
        if i in (0,1,2):
            # A known label now has a different role or treatment phase.
            if same_subject:
                tag = 'TCM reassigned '+names[i]
            elif i==0 or (i==2 and x and y) or (i==1 and any(v in ('辅','次') for _,v in x+y)):
                tag = 'TCM review '+names[i]
            else:
                continue
        elif i==3:
            # If the wording moved or the condition is rephrased, ask for review.
            bare = {m[1] for m in re.finditer(r'(?:^|[。；;\n])(?:加用|加服|加|配伍)([一-龥]{2,7})(?=$|[，,。；;、：:\s\d])',b)}
            tag = 'TCM condition removed' if any(k in bare and c not in b for k,c in lost) else 'TCM review '+names[i]
        else:
            # Restrict frequency hints to retained subjects with changed qualifiers.
            if not (any(k in b for k,v in lost) or any(k in a for k,v in gained)):
                continue
            tag = 'TCM review '+names[i]
        flags.append((tag,dict(lost),dict(gained)))


# Contrast checks use local textual evidence, not semantic equivalence or source validation.
FIELD = {
    'population': r'绝经[前后]|妊娠期|产后|围绝经期|儿童|成人|老年人|成年女性|成年男性|\b(?:pre|post|peri)[- ]?menopausal\b',
    'visit': r'(?:入组|入院|出院|术毕|末次给药|随访结束|治疗结束)(?:时|当日|当天)?|\b(?:on admission|at enrollment|at discharge|at follow-up)\b',
    'scope qualifier': r'\b(?:only|solely|exclusively|at least|at most|except|unless)\b|仅限|仅在|仅有|仅纳入|至少|至多',
}
REL = re.compile(r'([一-龥]{2,14})(?:导致|引起|致使|造成|引发)([一-龥]{2,14})')
SEQUENCE = re.compile(r'先(?:予|行|用)?([一-龥]{2,10})[，,、；; ]*(?:然后|后|再)(?:予|行|用)?([一-龥]{2,10})')
GROUP = r'(?:[甲乙丙丁戊己A-Z]|治疗|试验|对照|干预|模型|安慰剂|给药|正常|低剂量|高剂量|中剂量)组'
PAIR = re.compile('('+GROUP+r')\s*(?:为|有|纳入|共|[:：])?\s*('+num+r')\s*(例|人|分|只|名|%)?')
ORDER = re.compile(r'([甲乙丙丁戊己A-Z])组?\s*[、和与及]\s*([甲乙丙丁戊己A-Z])(?:两|二)?组[^。；\n]{0,22}?分别(?:是|为|有)?\s*('+num+r')\s*(例|人|分|只|名)?\s*[、和与及，,]\s*('+num+r')')
END_LOGIC = re.compile(r'(?:\b(?:endpoint|outcome|composite|end point)s?\b|复合终点|复合结局)[^。.;；\n]{0,100}', re.I)

NAMED_PAIR = re.compile('('+GROUP+r')\s*[、和与及]\s*('+GROUP+r')[^。；\n]{0,24}?分别(?:是|为|有)?\s*('+num+r')\s*(?:例|人|分|只|名)?\s*[、和与及，,]\s*('+num+r')')


def grouped(text):
    pairs=[(m[1],m[2]) for m in PAIR.finditer(text)]
    for m in ORDER.finditer(text):
        pairs.extend([(m[1]+'组',m[3]),(m[2]+'组',m[5])])
    for m in NAMED_PAIR.finditer(text):
        if not ORDER.fullmatch(m[0]):
            pairs.extend([(m[1],m[3]),(m[2],m[4])])
    return Counter(pairs)

def relationships(a,b,flags):
    if a==b:return
    for label,rx in FIELD.items():
        x,y=(Counter(t.casefold() for t in re.findall(rx,s,re.I)) for s in (a,b))
        if set(x)!=set(y):
            flags.append((label,sorted(x),sorted(y)))
    for label,rx in [('causal reversal',REL),('treatment order',SEQUENCE)]:
        x,y=(Counter(rx.findall(t)) for t in (a,b))
        for first,last in x-y:
            if first!=last and (last,first) in y-x:
                flags.append((label,(first,last),(last,first)))
    x,y=grouped(a),grouped(b)
    if x!=y and x and y and Counter(v for (_,v) in x.elements())==Counter(v for (_,v) in y.elements()):
        # Ignore whole-pair moves. A changed binding matters even if the values coincide globally.
        flags.append(('group assignment',dict(x-y),dict(y-x)))
    def operations(t):
        return [tuple(re.findall(r'\b(?:and/or|or|and)\b|或者|以及|或|及|且',m[0].casefold())) for m in END_LOGIC.finditer(t)]
    x,y=operations(a),operations(b)
    if x and y and x!=y and (any(x) or any(y)):
        flags.append(('endpoint logic',x,y))
    def attached(t):
        pairs=set()
        for clause in re.split(r'[。；;，！？\n]|(?<!\d)\.\s+',t):
            p=0;claim=''
            for m in CITE.finditer(clause):
                frag=re.sub(r'\s+',' ',clause[p:m.start()].strip()).casefold()
                frag=re.sub(r'^(?:研究发现|研究显示|结果显示|结果发现|本研究发现|结果提示)[：:]?','',frag)
                if frag:claim=frag
                if claim:
                    for key in expand(m[0]):pairs.add((claim,key))
                p=m.end()
        return pairs
    try:
        x,y=attached(a),attached(b)
    except ValueError:
        return
    # Require reused verbatim claim text and disjoint source sets, not just regrouping.
    left,right={},{}
    for store,pairs in ((left,x),(right,y)):
        for claim,ref in pairs:store.setdefault(claim,set()).add(ref)
    for claim in sorted(left.keys() & right.keys()):
        if left[claim].isdisjoint(right[claim]):
            flags.append(('claim attachment',claim,sorted(left[claim]),sorted(right[claim])))


# Narrow equivalences only. Never alter the inputs, an identifier, a protected
# term, an operator or the precision actually printed in an author manuscript.
STAT_SPACE = re.compile(r'(?<![A-Za-z0-9])([Pp])[ \t]*([<>=≤≥＜＞＝]+)[ \t]*(?=\d|\.\d)')
PCT_ZERO = re.compile(r'(?<![\d.])(\d+)\.0+([%％])')
MASS = re.compile(r'(?<![A-Za-z0-9_.+\-−/])([0-9]{1,10}(?:\.[0-9]{1,9})?)\s*(kg|mg|g|µg|μg)(?![A-Za-z0-9/])')

def equivalence(a,b):
    if a==b:return None
    if PCT_ZERO.sub(r'\1\2',a)==PCT_ZERO.sub(r'\1\2',b):return 'percent precision'
    if not any(re.search(r'[/／]|\bper\b|每公斤|每千克|每毫升|每升|·|⋅',t,re.I) for t in (a,b)):
        from decimal import Decimal
        def norm(m):
            mag={'kg':9,'g':6,'mg':3,'µg':0,'μg':0}[m[2]]
            return '<mass:'+str((Decimal(m[1])*(10**mag)).normalize())+'>'
        if MASS.search(a) and MASS.search(b) and MASS.sub(norm,a)==MASS.sub(norm,b):
            return 'mass conversion'
    # Both subject order AND direction must reverse within this entire clause.
    comp=re.compile(r'Group ([A-Z]) had (higher|lower) ([A-Za-z -]{1,45}) than group ([A-Z])\.?',re.I)
    u,v=comp.fullmatch(a.strip()),comp.fullmatch(b.strip())
    if (u and v and u[1]==v[4] and u[4]==v[1] and u[3]==v[3] and
            u[2].lower()!=v[2].lower() and u[1]!=u[4]):return 'equivalent contrast'
    return None

LABELS = {
 'population':'研究人群或生理阶段','visit':'评价时点','scope qualifier':'范围限定',
 'causal reversal':'病机或因果方向','treatment order':'治法先后',
 'group assignment':'组别与数据配对','endpoint logic':'复合终点逻辑',
 'claim attachment':'论点与引文对应','numbers':'数值或人数','statistics':'统计量',
 'quantities':'计量单位或数量','percent precision':'百分数精度','mass conversion':'等值质量换算',
 'equivalent contrast':'比较方向与主语同时互换','protected':'保护词','document coverage':'文档覆盖范围',
 'TCM reassigned formula role':'君臣佐使归属','TCM condition removed':'随证条件',
 'anchor sequence':'信息出现顺序','label and quantity':'名称与用量','significance cue':'显著性措辞',
 'opposite direction':'变化方向','timing':'时间','polarity':'判断方向','context':'研究语境',
 'change by/to':'变化量与最终值','negation cue':'否定词','references':'引文标记'}


def explain(a,b,keep,mode,threshold):
    from difflib import SequenceMatcher
    # A text line is not a rendered page; DOCX tables are flattened in XML order.
    rows=[t.split('\n') for t in (a,b)]
    print('位置对照 / Changed lines (DOCX: extracted paragraph order; manual review)')
    for op,i,j,k,l in SequenceMatcher(None,*rows,autojunk=False).get_opcodes():
        if op=='equal':continue
        def span(start,end):return '—' if start==end else str(start+1) if end==start+1 else f'{start+1}–{end}'
        for m in (range(j-i) if j-i==l-k else [None]):
            left,right=(i+m,i+m+1) if m is not None else (i,j)
            start,end=(k+m,k+m+1) if m is not None else (k,l)
            x,y='\n'.join(rows[0][left:right]),'\n'.join(rows[1][start:end])
            phrases=[s for s in keep if s.strip() and (s in x or s in y)]
            local=graded_audit(x,y,phrases,mode)
            names=list(dict.fromkeys(LABELS.get(v[0],v[0]) for p,v in local if LEVELS.index(p)<=LEVELS.index(threshold)))
            if not names:continue
            print('['+local[0][0]+'] 请核对对应材料 / Check source and attribution')
            print('原稿第'+span(left,right)+'行 → 改稿第'+span(start,end)+'行（局部线索）｜'+'、'.join(names))
            print('  原稿：',x or '〔空〕');print('  改稿：',y or '〔空〕')
    print('核对相应原始记录与引文。跨段移动、增删或未对齐的段落按整块显示；局部线索不计入全篇统计。')
def level(flag):
    """Rank an individual difference. HIGH is a review priority, not a verdict."""
    tag = flag[0]
    if tag in ('population','visit','group assignment','causal reversal','treatment order','claim attachment','endpoint logic'):
        return 'HIGH'
    if tag in ('mass conversion','percent precision','equivalent contrast'):return 'INFO' 
    if tag.startswith("TCM reassigned ") or tag=="TCM condition removed":
        return "HIGH"
    order = len(flag) == 2 and flag[1] == 'order changed'
    if tag in ('endpoint priority','endpoint assignment','change by/to','opposite direction',
               'reversed comparator','negation cue','significance cue','protected') or tag.startswith('value for '):
        return 'HIGH'
    if tag in ('label and quantity','English label and dose'):
        return 'HIGH' if not order and flag[1] and flag[2] else 'REVIEW'
    if tag in ('numbers','quantities','statistics'):
        return 'REVIEW' if order else 'HIGH'
    if tag == 'English group order' and order:
        return 'HIGH'
    if tag in ('polarity','direction') and not order:
        tokens = list(flag[1])+list(flag[2])
        if tag=='direction' and all(DIRECTION.fullmatch(t) for t in tokens):
            return 'INFO'
        if any(re.search(r'显著|统计学意义',t) for t in tokens):
            return 'HIGH'
    if tag=='anchor sequence' or (order and tag not in ('polarity','direction','context','terms','references')):
        return 'INFO'
    return 'REVIEW'


def graded_audit(a, b, keep=(), mode='strict'):
    """Sort the original flags, retaining low-priority changes for inspection."""
    flags = audit(a,b,keep,mode)
    ranked = []
    for item in flags:
        priority = level(item)
        tag = item[0]
        # Repetition can change in synthesis. A lost occurrence still needs review.
        if tag in ('numbers','quantities') and priority=='HIGH':
            left,right = (set(re.findall(patterns[tag],CITE.sub(' ',t) if mode=='synthesis' else t)) for t in (a,b))
            if left == right:
                priority = 'REVIEW'
        if tag == 'direction' and len(item)==3:
            changed=list(item[1])+list(item[2])
            if all(s.lower() in ('no','not','significant') for s in changed):
                priority='INFO' if Counter(k.lower() for k in Counter(item[1]).elements())==Counter(k.lower() for k in Counter(item[2]).elements()) else 'REVIEW'
        ranked.append((priority,item))
    return sorted(ranked,key=lambda x: LEVELS.index(x[0]))


def audit(a, b, keep=(), mode='strict'):
    if mode not in ('strict','synthesis'):
        raise ValueError('unknown comparison mode')
    flags = []
    terms = sorted({k.strip() for k in keep if k.strip()}, key=lambda k: (-len(k), k))
    for term in terms:
        if not a.count(term) or a.count(term) != b.count(term):
            flags.append(('protected',term,a.count(term),b.count(term)))
    a,b=(STAT_SPACE.sub(r'\1\2',s) for s in (a,b))
    eq=equivalence(a,b)
    if eq:
        flags.append((eq,'check precision, unit and context'))
        return flags
    relationships(a,b,flags)
    if mode == 'synthesis':
        try:
            x, y = source_ids(a), source_ids(b)
            if x != y:
                flags.append(('source IDs removed/added', sorted(x-y), sorted(y-x)))
            elif citation_context(a, terms) != citation_context(b, terms):
                flags.append(('citation context','review changed claim-to-source anchors'))
        except ValueError as exc:
            flags.append(('citation syntax',str(exc)))
        else:
            # Only mask recognized citation spans. Preserve all remaining numeric data.
            a, b = (CITE.sub(' ', t) for t in (a,b))
    risk_checks(a,b,flags,mode)
    check_tcm(a,b,flags)
    relaxed = {'context','terms','polarity','direction','timing'}
    for name, rx in patterns.items():
        x, y = (re.findall(rx, text) for text in (a,b))
        if mode == 'synthesis' and name in relaxed:
            x, y = sorted(set(x)), sorted(set(y))
        compare(flags,name,x,y)
    left, right = english_anchors(a), english_anchors(b)
    for label, before, after in zip(('English evidence or measure', 'English group order', 'English label and dose'), left, right):
        compare(flags, label, before, after)
    # The nearest Chinese label is only a candidate, not a prescription parser.
    def doses(text):
        pairs = []
        for m in DOSE.finditer(text):
            # Time is already checked; avoid treating a preceding sentence as a drug.
            if not re.search(r'(?:[μµunpmk]?g|[μµum]?L|克|升)(?:/|$)',m[2]):
                continue
            label = re.sub(r'^(?:另予|给予|予以|加入|方中|每剂|取|用|予)', '', m[1])
            pairs.append((label,m[2]))
        return pairs
    compare(flags,'label and quantity',doses(a),doses(b))
    keys = ['statistics','quantities','context','polarity','direction','terms','timing','numbers']
    if mode == 'strict':
        keys.insert(0,'references')
    labels = [re.escape(k) for k in terms]
    anchor = re.compile('|'.join(labels + ['(?:'+patterns[k]+')' for k in keys]))
    def sequence(text):
        if mode == 'strict':
            return anchor.findall(text)
        result, previous = [], None
        for clause in re.split(r'[。；;！？\n]|(?<!\d)\.\s+', text):
            clause = clause.strip()
            if clause != previous or re.search(r'\d', clause):
                result.extend(anchor.findall(clause))
            previous = clause
        return result
    if sequence(a) != sequence(b):
        flags.append(('anchor sequence','review claim and value pairing'))
    # Check each protected label separately even if a longer token swallowed it.
    if terms:
        for term in terms:
            nearby = re.compile(re.escape(term)+r'\s*(?:为|[:：=])?\s*('+QUANTITY+'|'+num+')')
            compare(flags,'value for '+term,nearby.findall(a),nearby.findall(b))
    return flags


if __name__ == '__main__':
    # Windows pipes can default to a legacy code page. Keep reports UTF-8.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            if stream.isatty():
                stream.reconfigure(errors='backslashreplace')
            else:
                stream.reconfigure(encoding='utf-8', errors='backslashreplace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('original')
    parser.add_argument('revision')
    parser.add_argument('--mode',choices=('strict','synthesis'),default='strict',
                        help='strict (default) or synthesis for authorized citation regrouping')
    parser.add_argument('--keep',help='UTF-8 literal terms, one per line')
    parser.add_argument('--min-level', type=str.upper, choices=LEVELS, default='INFO',
                        help='Display threshold only. Exit status includes hidden flags.')
    parser.add_argument('--explain',action='store_true',help='Include local source and revision excerpts; keep the report private.')
    args = parser.parse_args()
    warnings=[]
    try:
        a,b = read(args.original,warnings),read(args.revision,warnings)
        keep = read(args.keep).splitlines() if args.keep else ()
    except (OSError,UnicodeError,zipfile.BadZipFile,KeyError,ET.ParseError,RuntimeError) as exc:
        print('Input error:',exc,file=sys.stderr)
        sys.exit(3)
    if not a.strip() or not b.strip():
        parser.error('Missing text; check source format')
    if args.mode == 'synthesis':
        try:
            x,y = source_ids(a),source_ids(b)
            print('Source IDs:', ('same set' if x==y else 'changed') if x or y else 'none recognized',len(x),'->',len(y))
        except ValueError:
            print('Source IDs: check syntax')
        print('Review all citation attachments, including repeated claims and numeric brackets.')
    flags = graded_audit(a,b,keep,mode=args.mode)
    if warnings:
        flags.append(('REVIEW',('document coverage', warnings)))
        print('REVIEW DOCX: 部分内容未覆盖，需另核 / incomplete coverage:', warnings)
    counts = Counter(priority for priority,_ in flags)
    for priority,item in flags:
        if LEVELS.index(priority)<=LEVELS.index(args.min_level):
            print('['+priority+']',*item)
    print('All levels:', ' | '.join(f'{name}: {counts[name]}' for name in LEVELS))
    print('Flag groups:',len(flags),'| Manual evidence and context review required.')
    if args.explain:
        explain(a,b,keep,args.mode,args.min_level)
    sys.exit(int(bool(flags)))
