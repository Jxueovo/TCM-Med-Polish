"""Build self-contained, text-only chat guides from the public distribution."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CORE = ['portable-essentials','academic-diagnosis','evidence-synthesis','medical-chinese-to-english',
        'manuscript-consistency','author-style-calibration','reusable-profiles']
ZH = ['chinese-medical-writing','chinese-cohesion']
TCM = ['tcm-terminology','tcm-theoretical-writing','tcm-translation','tcm-translation-review']
LAB = ['basic-medical-research','clinical-research','tcm-experimental-writing']
EN = ['english-medical-writing','english-translationese','english-cohesion','english-medical-sections',
      'english-sentence-editing','medical-english-usage']
SETS = {
    'Lite': [],
    '中医理论版': ZH + TCM + ['tcm-classics-and-experience'],
    '医学实验版': ZH + LAB + ['medical-english-usage','tcm-terminology','tcm-translation-review'],
    'English': EN + LAB[:2] + ['tcm-terminology','tcm-translation','tcm-translation-review'],
    '中西医结合版': ZH + TCM + LAB + ['tcm-modern-mechanisms'] + EN,
}
DESCRIPTIONS = {
    'Lite': '短段落、基础英译与保真复核。无完整的风格学习、术语台账、全文审查或专业英译流程。',
    '中医理论版': '中文病机、方义、医家经验与理论英译；英文精修或实验审查请换相应指南。',
    '医学实验版': '临床、动物及药理实验，含医学英语辨析；复杂中医理论或英文结构精修请换专题指南。',
    'English': 'English editing and translation, including clinical and laboratory prose. Instructions include Chinese. For full TCM argument development use a specialist guide.',
    '中西医结合版': '双语讨论、中西医论证、方药与实验。古籍与名医专题用中医理论版。',
}


def flatten(text):
    text = re.sub(r'\[([^\]\n]+)\]\((?!https?://)[^)]*\)', r'\1', text)
    text = text.replace('in SKILL.md','in this guide')
    return re.sub(r'^(#+) ',r'#\1 ',text,flags=re.M)


def generate():
    entry = (ROOT/'SKILL.md').read_text(encoding='utf-8-sig')
    if (ROOT/'private').exists():
        raise ValueError('Build from the unmodified public package only')
    version = re.search(r'(?m)^  version: "([0-9]+\.[0-9]+\.[0-9]+(?:-rc\.[0-9]+)?)"',entry)[1]
    kiterlin = (ROOT/'references/anti-defensive-writing.md').read_text(encoding='utf8').split('```')[1].strip()
    if 'Copyright (c) 2026 Kiterlin' not in kiterlin:
        raise ValueError('Missing direct-writing notice')
    notice = (ROOT/'LICENSE').read_text(encoding='utf-8').strip()
    credits = (ROOT/'ATTRIBUTION.md').read_text(encoding='utf-8')
    heading = '## 其他上游来源与许可原文 | Further upstream credits and license texts'
    if credits.count(heading) != 1:
        raise ValueError('Check upstream notices before building standalone guides')
    additional = credits[credits.index(heading):].strip()
    for label,names in SETS.items():
        filename='TCM-Med-Polish-'+label+'.md'
        lead = ('Use this guide for the passage below. Polish this.' if label=='English' else '请按本指南润色以下文字。')
        intro = f'''# TCM-Med-Polish · {label} · {version}

上传本文件后，可发送 / After attaching this file, try:

> {lead}

本文件是单独使用的文字指南，按任务选读下列相关段落。无需查找其他模块。限聊天文本；如涉及 Word 标注，仅返回文字定位及批注建议，不执行代码、不自动检索、不声称调用本地脚本或查看未提供的材料。用户只提供获准分享的去标识材料。文内术语编号见 WHO (2022) 术语标准，整句示例为教学示例。完整包另有工具和更多专题。

Self-contained subset for text editing. Use the relevant sections below. No automatic retrieval, file operations or program execution. Ignore references to unavailable modules or scripts. Use de-identified material only. Respect the user's language, authorization and output constraints.
'''
        blocks=[intro, DESCRIPTIONS[label]]
        if label != 'Lite':
            blocks.append('只在对话中按需分析已给文字；不声称已见全文、执行脚本或保存文件。以下卡片和术语表仅按要求输出可复制文本。\n\nProfiles: material ID, section, trait, observations/eligible samples, exceptions, confidence, author decision. Glossary: concept ID, Chinese, English, context, source and location, verification, author decision, first use.')
        for key in (['portable-essentials'] if label=='Lite' else CORE + names):
            src=ROOT/'references'/(key+'.md')
            if src.is_symlink() or src.resolve().parent != ROOT/'references':
                raise ValueError('Unexpected module path')
            blocks.append(flatten(src.read_text(encoding='utf-8-sig')))
        blocks.append('## 交付复核 / Final review\nFollow the requested sequence. 对照原稿检查新增与遗漏，保持数据、术语、否定、引文归属、来源和推断强度。Auto 默认只给原语言正文，保留好句；有实质歧义先确认。Chinese manuscripts into medical English: preserve every relation. Review and author queries: ask only about material uncertainty. Never guess key facts.')
        blocks.append('Direct-writing credit: Kiterlin / anti-defensive-writing\n\n```text\n'+kiterlin+'\n```')
        blocks.append('## Project license / 项目许可\n\n```\n'+notice+'\n```')
        blocks.append('项目开发与维护 / Developed and maintained by Jxueovo. '
                      'Direct-writing guidance adapted from Kiterlin (notice above). '
                      'WHO (2022): https://www.who.int/publications/i/item/9789240042322 '
                      '(terminology reference only; CC BY-NC-SA 3.0 IGO).')
        blocks.append(additional)
        yield filename, '\n\n'.join(t.strip() for t in blocks)+'\n'


if __name__ == '__main__':
    out=ROOT/'portable'
    out.mkdir(exist_ok=True)
    for filename,text in generate():
        with (out/filename).open('x',encoding='utf-8',newline='\n') as dst:
            dst.write(text)
