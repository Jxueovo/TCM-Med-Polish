# TCM-Med-Polish · 双语提示词库 / Prompt library

[中文首页](README.md) · [English guide](README.en.md) · [中文使用方法](README.md#start) · [Setup in English](README.en.md#quick-start)

**每个任务选一个语言版本即可。** 先加载技能，复制一段指令，另起一行粘贴已去标识的材料。中英文指令用途相同，按需要指定输出语言。例如，要用中文提出要求、只收英文改稿，直接选 [03](#p03)。

**Choose one language per task.** Load the skill, copy one block and append your authorized, de-identified material. Specify the output language if needed. A request for text does not authorize changing files. A text prompt on its own does not load the skill.

- 拿不准改多少？先试 [01 轻度](#p01)。需要评价而不改稿，用 [04](#p04)。
- 请标清甲、乙两版或中、英文。核查全文时，附上图表与图注。
- Unsure how much to change? Start with [01](#p01). For a verdict without rewriting, use [04](#p04).
- For side-by-side checks, label the two inputs (A/B or Chinese/English). For a full review, supply the figures and legends as well as the text.
- 如需应用已确认偏好，可在编辑指令前加一句：“只将我确认的写作偏好用于下文。”
- To apply a previous review: “Apply only the preferences I confirmed to the following passage.”

<a id="index"></a>
## 按任务选择 / Find a task

**常用操作 · Everyday edits**

- [01　只修定稿语病 · Light copyedit](#p01)
- [02　中文医学论文 · Chinese medical prose](#p02)
- [03　英文医学论文 · Academic English](#p03)
- [04　修改前后比较 · Compare two versions](#p04)

**中医药与中西医结合 · TCM and integrative writing**

- [05　中医病机推演 · TCM pathogenesis](#p05)
- [06　方解与药对 · Herbal formulas and pairings](#p06)
- [07　名医经验与医家观点 · Clinical traditions and attribution](#p07)
- [08　中药或针灸实验讨论 · Herbal and acupuncture studies](#p08)

**研究论文 · Research articles**

- [09　引言的研究问题 · Introduction and research gap](#p09)
- [10　方法与计算公式 · Methods and formulas](#p10)
- [11　临床研究结果 · Clinical results](#p11)
- [12　动物实验结果 · Preclinical results](#p12)
- [13　入血成分与网络药理 · Circulating compounds and network pharmacology](#p13)
- [14　讨论：解释研究结果 · Discussion and interpretation](#p14)

**综述与学位论文 · Reviews and theses**

- [15　综述：整合多项研究 · Synthesize studies](#p15)
- [16　学位论文：跨段重构 · Restructure a thesis section](#p16)

**核查、风格与投稿 · Checks, style and submission**

- [17　中英文摘要对照 · Check bilingual abstracts](#p17)
- [18　投稿前全文核查 · Manuscript consistency review](#p18)
- [19　学习作者或导师的修订 · Learn from editorial samples](#p19)
- [20　回复审稿意见 · Edit a reviewer response](#p20)

**翻译与文献辅助 · Translation and evidence**

- [21　中医理论英译及校译 · Translate or check TCM prose](#p21)
- [22　结合指定文献二次润色 · Revise with supplied evidence](#p22)
- [23　中文医学论文英译 · Medical manuscript translation](#p23)
- [24　中医理论英译与作者标注 · TCM translation with author queries](#p24)
- [25　中英译文逐段审校 · Source–translation audit](#p25)

## 常用操作 · Everyday edits

<a id="p01"></a>
### 01　只修定稿语病 · Light copyedit

```text
请轻度润色下文，保留原语言。
只修明确的语病、拼写、搭配和标点错误，保留句序、分段、术语、数据和引文。
已通顺的句子原样保留。
只返回正文。
```

```text
Lightly copyedit the passage in its original language. Correct definite errors in
grammar, spelling, word choice and punctuation. Keep sentence order, paragraphs,
terminology, data and citations intact. Leave clear sentences alone. Return only
the edited text.
```

[回到目录 / Back to index](#index)

<a id="p02"></a>
### 02　中文医学论文 · Chinese medical prose

```text
请用中文标准润色下文。
保留段落、主要观点、专业术语、数据、引文位置及大致篇幅。
理顺主语、比较对象和句间关系，必要时根据上下文补足衔接。
只返回修改后的正文。
```

```text
Edit this passage in Chinese for a medical journal. Keep the paragraphs, claims,
terminology, data, citation placement and approximate length. Clarify who did what,
what was compared and how the sentences connect. Return only the edited Chinese
text.
```

[回到目录 / Back to index](#index)

<a id="p03"></a>
### 03　英文医学论文 · Academic English

```text
请用自然的医学英语润色以下英文段落，减少直译和冗长的名词结构。
理清指代，保留原有证据强度、报告者、测量来源、数据、阴性结果及引文位置。
只返回英文正文。
```

```text
Edit this passage in idiomatic medical English. Replace awkward literal
translations and noun strings with clear verbs. Resolve ambiguous references where
the text permits. Retain who reported each outcome, how it was measured, claim
strength, data, null findings and citation placement. Return English prose only.
```

[回到目录 / Back to index](#index)

<a id="p04"></a>
### 04　修改前后比较 · Compare two versions

```text
甲为原文，乙为改稿。
请先判断哪个版本更适合投稿，若各有所长可分项判断。
各举短例说明乙版的改进、甲版值得保留的表达及两版共同的问题。
区分科学偏差和个人语感，只评价，不重写。
```

```text
A is the original and B is the revision. Which is more suitable for submission? If
the strengths differ, say where. Quote short examples of improvements in B, wording
worth keeping from A and problems shared by both. Separate changes in scientific
meaning from stylistic preference. Do not rewrite.
```

[回到目录 / Back to index](#index)

## 中医药与中西医结合 · TCM and integrative writing

<a id="p05"></a>
### 05　中医病机推演 · TCM pathogenesis

```text
请润色这段中医理论文字，保留原意、条件、古籍原句和引文归属。用陈述句点明原文已有的辨证依据，
精简重复解释，行文自然。无须强作对偶或另立新说。先给改稿。若关键判断缺依据，
另指出缺哪一层。若可由文献补足，请给3～6组知网、万方检索词，并说明希望我提供哪段原文。
```

```text
Polish this passage in Chinese. Bring out the distinction already supported by the
text. Use declarative prose and trim repetition. Retain clinical qualifiers,
classical quotations and attribution. Do not invent a theory or force parallelism.
Give the edit first. If a central inference lacks support, ask separately for the
specific passage or observation needed. For a literature gap, suggest 3–6 Chinese
keyword combinations for CNKI or Wanfang. Do not run the searches.
```

[回到目录 / Back to index](#index)

<a id="p06"></a>
### 06　方解与药对 · Herbal formulas and pairings

```text
请按原文语言润色方解，保留药名、炮制品、剂量、单位、君臣佐使和治法主次。
把已有的配伍用意写清，避免逐味重复功效。不要仅凭用量推断立法或药物角色。
先给改稿。药名、剂量有疑问时另列；若缺少可查的配伍依据，请给3～6组方论、药对或配伍检索词。
若缺的是作者本人的组方考虑，请直接向我询问。
```

```text
Edit this formula rationale in the original language. Explain documented pairings
without repeating a list of actions. Keep names, processing, doses, units, roles
and priorities. Do not infer intent or rank from dose alone. Give the edit first.
Flag uncertain names or doses separately. If the rationale is missing and matters,
suggest 3–6 targeted keyword combinations for formula commentaries or pairings.
If what is missing is the author's own intent, ask for it directly instead.
```

[回到目录 / Back to index](#index)

<a id="p07"></a>
### 07　名医经验与医家观点 · Clinical traditions and attribution

```text
请深度润色这段名医经验，按原有辨证依据串联症状、病机与治法，在段内归纳相近观点。
区分医家原话、作者归纳与个案记录，保留各自出处和用药条件。
不得把“酌情调整”具体化为停药或减量。
先给改稿，归属不清处单列。
```

```text
Deep-edit this paragraph on clinical experience. Organize the supplied reasoning
about signs, patterns and treatment within the paragraph. Distinguish each
clinician’s views from case observations and the author’s synthesis. Preserve
sources and conditions for changes in treatment. Do not turn “adjust as
appropriate” into stopping or reducing a dose. Flag uncertain attribution after the
edit.
```

[回到目录 / Back to index](#index)

<a id="p08"></a>
### 08　中药或针灸实验讨论 · Herbal and acupuncture studies

```text
只润色讨论末段。
依据所附引言中的方义或取穴依据，解释实测变化与治法的联系，保留物种、模型、对照、原有推断强度及未见差异的指标。
引言仅供参考。
先给改稿，证据不足的机制判断另列。
```

```text
Edit only the final Discussion paragraph. Use the supplied Introduction as context
for the formula or point selection. Relate the measured changes to that rationale.
Preserve species, model, comparator, uncertainty and null results. Leave the
Introduction unchanged. List mechanistic claims needing support after the edit.
```

[回到目录 / Back to index](#index)

## 研究论文 · Research articles

<a id="p09"></a>
### 09　引言的研究问题 · Introduction and research gap

```text
请润色这段引言，利用原文已有信息说明已知发现、尚未解决的具体问题和本研究目的，保留现有论证顺序及引文位置。
不要添加“首次发现”等优先权判断。
先给改稿，若依据不足，另指出最需要补充的证据。
```

```text
Edit this Introduction in place. Use the supplied findings to clarify the
unresolved question and why the study addresses it. Preserve the line of argument
and citation placement. Add no claims of priority. Give the edited text first and
identify the most important evidence gap separately if needed.
```

[回到目录 / Back to index](#index)

<a id="p10"></a>
### 10　方法与计算公式 · Methods and formulas

```text
请润色以下方法段，保留分组、时点、样本分配、操作顺序、试剂参数、单位及计算口径。
只有分子、分母和换算方式唯一明确时，才可将文字改为等价公式。
只报告实际提供的随机化和盲法信息。
先给改稿，再列影响复现的缺项。
```

```text
Edit this Methods passage. Preserve groups, timing, sample allocation, procedure
order, assay conditions, units and calculation rules. Express a calculation as a
formula only if the numerator, denominator and scaling are unambiguous. Include
only documented randomization and blinding. Follow the edit with any omissions
affecting reproducibility.
```

[回到目录 / Back to index](#index)

<a id="p11"></a>
### 11　临床研究结果 · Clinical results

```text
请润色这段临床结果。
区分组内变化与组间差异、变化量与最终值、主要与次要结局。
保持分析集、分母、效应量、置信区间、校正状态、显著性措辞及 P 值。
先给改稿，数字冲突单列，不猜测正确值。
```

```text
Edit these clinical results. Distinguish within-group changes from between-group
differences, changes from final values, and primary from secondary outcomes.
Preserve analysis sets, denominators, estimates, intervals, adjustment,
significance statements and P values. Give the edit first; flag conflicting numbers
separately without guessing which is correct.
```

[回到目录 / Back to index](#index)

<a id="p12"></a>
### 12　动物实验结果 · Preclinical results

```text
请在本段内按时点或指标重新组织动物实验结果。
每个比较均保留动物种属、组别、样本量、组织、变化方向、统计量、阴性结果及图表引用。
区分动物数与技术重复。
只写结果，不补机制解释；归属有疑问时另列。
```

```text
Reorder the results within this paragraph by time or endpoint. Keep each contrast
tied to its species, group, sample size, tissue, direction, statistics and figure
or table. Preserve null results and distinguish animals from technical replicates.
Report findings without adding mechanisms. Flag unclear assignments separately.
```

[回到目录 / Back to index](#index)

<a id="p13"></a>
### 13　入血成分与网络药理 · Circulating compounds and network pharmacology

```text
请润色以下药理学段落，分别写清提取物中鉴定、血中检出、靶点预测与药效实验的对象和证据。
保留给药物质、物种、样本、时点、数量及引文。
不要将血中检出写成入脑，也不要把预测写成直接结合。
先给改稿，过强的原有论断另列待确认。
```

```text
Edit this pharmacology passage. Distinguish constituents identified in the extract,
compounds detected in blood, predicted targets and observed treatment effects.
Preserve the administered material, species, specimen, time, counts and citations.
Do not infer brain exposure or direct binding. Flag existing overclaims separately
after the edit.
```

[回到目录 / Back to index](#index)

<a id="p14"></a>
### 14　讨论：解释研究结果 · Discussion and interpretation

```text
请深度润色这段讨论，可在段内调整句序。
围绕主要发现解释与既往研究的联系或差异，保留反例、阴性结果及必要限定。
分清实测结果、可能解释和因果验证。
合并重复评价，不补写原文没有的机制。
先给改稿，再列需要作者确认的判断。
```

```text
Deep-edit this Discussion paragraph. You may move sentences within it. Explain how
the main finding relates to prior work using only the supplied evidence. Keep
contrary and null findings and essential qualifications. Distinguish observation,
interpretation and causal testing. Remove repetitive commentary. Flag judgments
needing author confirmation after the edit.
```

[回到目录 / Back to index](#index)

## 综述与学位论文 · Reviews and theses

<a id="p15"></a>
### 15　综述：整合多项研究 · Synthesize studies

```text
请在本段内按观点整合多项研究，允许合引共同发现。
首句概括有依据的作用方向，区分药效表型与机制指标，再按机制、模型或人群展开。
保留各研究独有的结局、时点、分歧和出处。
先给改稿，再列合引编号及各自支持的发现。
```

```text
Synthesize these studies within this paragraph. You may group citations for
genuinely shared findings. Open with the supported direction of effect. Separate
outcomes from mechanistic measures, then organize by mechanism, model or
population. Keep study-specific endpoints, timing, disagreements and sources. After
the revision, map grouped citations to their findings.
```

[回到目录 / Back to index](#index)

<a id="p16"></a>
### 16　学位论文：跨段重构 · Restructure a thesis section

```text
请把下面三段改为两段。
第一段归纳共同发现，第二段比较研究设计和结论分歧。
允许引文随论点移动，保留所有独有结果和出处。
只处理这三段，不改相邻章节。
若材料不支持这种分法，先说明原因，暂不重写。
```

```text
Restructure only the next three paragraphs into two. Summarize shared findings
first, then compare study designs and conflicting findings. Move citations with
their claims and keep every distinct result and source. Leave adjacent sections
untouched. If the material does not support this split, explain why and stop before
rewriting.
```

[回到目录 / Back to index](#index)

## 核查、风格与投稿 · Checks, style and submission

<a id="p17"></a>
### 17　中英文摘要对照 · Check bilingual abstracts

```text
请逐句对照所附中英文摘要，检查研究对象、样本量、干预与剂量、时点、主要结局、效应方向、统计量和结论强度。
按“中文原句、英文对应句、差异、需确认事项”列出问题。
缺失内容单列，不假定哪版正确，暂不改稿。
```

```text
Compare the Chinese and English abstracts claim by claim for population, sample
size, treatment, dose, timing, primary endpoint, effect direction, statistics and
strength of conclusions. Quote both passages, identify each discrepancy and say
what to verify. List omissions separately. Do not choose a source of truth or edit
either abstract.
```

[回到目录 / Back to index](#index)

<a id="p18"></a>
### 18　投稿前全文核查 · Manuscript consistency review

```text
请只核查这份定稿，逐项比对题目、摘要、方法、结果、表格、图及图注、讨论、结论和文内引用。
先列影响结论的问题，注明两处位置、冲突内容、影响及最小修正建议。
区别合理的分母差异、舍入与真正冲突。
分别检查中文摘要、英文摘要和正文中缩写的首次定义。按目标期刊核对统计符号的大小写与斜体，纯文本无法判断的字形标为未核。
未提供或看不清的部分标为未核，暂不改稿。
```

```text
Review only the supplied manuscript. Cross-check the title, abstracts, methods,
results, tables, figures, legends, discussion, conclusions and in-text references.
Prioritize discrepancies affecting the conclusions. Give both locations,
conflicting content, impact and the smallest fix. Distinguish valid denominator
differences and rounding. Check abbreviations independently in each abstract and the main text.
Check statistical notation against journal style; mark unavailable typography as unchecked. Identify unavailable or unreadable material. Do not edit.
```

[回到目录 / Back to index](#index)

<a id="p19"></a>
### 19　学习作者或导师的修订 · Learn from editorial samples

```text
请比较以下已获授权的原稿与修订稿，只总结写作偏好。
用“特征、材料位置或短例、适用条件、不宜照搬之处”说明。
区分反复出现的习惯、单次改动、期刊格式和科学纠错。
不要模仿个人身份、改写正文或保存风格档案。
```

```text
Compare these authorized original and revised samples. Describe editorial
preferences only. For each, give a location or brief example, when it applies and
what should not be generalized. Separate recurring patterns from isolated edits,
journal conventions and scientific corrections. Do not impersonate the writer, edit
the manuscript or save a profile.
```

[回到目录 / Back to index](#index)

<a id="p20"></a>
### 20　回复审稿意见 · Edit a reviewer response

```text
请润色以下回复草稿，按原编号保留审稿意见，先回应问题，再说明实际完成的修改及已核实的页码或行号。
保留有依据的不同意见。
区分计划修改与已完成修改，不编造补实验或定位信息。
先给回复，再列需核实之处。
```

```text
Edit only the draft responses. Keep reviewer comments and numbering unchanged.
Answer each point directly, then report completed changes and verified page or line
references. Retain reasoned disagreements. Distinguish planned work from completed
work. Do not invent analyses or locations. List anything requiring confirmation
after the response.
```

[回到目录 / Back to index](#index)

## 翻译与文献辅助 · Translation and evidence

<a id="p21"></a>
### 21　中医理论英译及校译 · Translate or check TCM prose

```text
请把下文译成适合英文医学期刊的自然英文。区分症状、证候、病机、治法及实测疗效。
保留脏腑理论语境、药名剂型、限定条件、医家归属和引文，按我提供的术语表统一译名。
若另附现有译文，请先核对含义，再给修订译文。实质性译名歧义另列，勿擅补现代机制。
```

```text
Translate the passage into idiomatic medical English, or check and revise the supplied translation.
Use my glossary where provided. Distinguish symptoms, patterns, pathogenesis, treatment intent
and observed effects. Preserve traditional concepts, formulations, conditions, attribution and
citations. Flag material ambiguities separately. Do not invent biomedical mechanisms.
```

[回到目录 / Back to index](#index)

<a id="p22"></a>
### 22　结合指定文献二次润色 · Revise with supplied evidence

```text
以下是原段、需要解释的观点及标有出处的文献。仅在本段内用标为“论据”的材料深化该观点，
允许就近使用所给引用键，保留原有引文。标为“范文”的只学写法。不得把不同研究串成因果链。
先给改稿，再简列所用原段的页码或章节及仍缺的依据。没有直接证据时说明原因，不硬加内容。
```

```text
Use the supplied evidence only to develop the specified point within this paragraph. Keep existing
citations and add supplied source keys next to the claims they support. Use style samples only for
writing guidance. Keep independent studies distinct. Give the revision, then briefly identify the
supporting pages or sections and remaining gaps. Do not invent support or fill gaps by conjecture.
```

[回到目录 / Back to index](#index)

<a id="p23"></a>
### 23　中文医学论文英译 · Medical manuscript translation

```text
请把以下中文[章节]译为适合[期刊或读者]的自然学术英文。按给定术语表和目标刊要求处理。
保留人群、物种、方法、比较、时点、统计、否定、推断强度及引文归属。先给英文，再用中文
只列影响判断的疑点；若须猜测研究事实才能翻译，先问我。无疑点时只给英文。
```

```text
Translate the Chinese [section] for [journal or readers] using my glossary and journal instructions.
Preserve populations, species, procedures, comparisons, timing, statistics, negation, certainty and citations.
Give the English first, then only material questions in Chinese. Ask before guessing a study fact.
If no questions remain, return only the English.
```

[回到目录 / Back to index](#index)

<a id="p24"></a>
### 24　中医理论英译与作者标注 · TCM translation with author queries

可选：如需行内核对稿，将下方稿外标注要求替换为“只给存疑译词加下划线，紧接（待确认），括注不加下划线”。 / For inline review instead of a list, underline only the uncertain term and follow it with an unlined （待确认）.

```text
请翻译下列中医理论段落，面向[读者]。保留病机全部环节、方义主次、条件和古籍引文边界。
可核实时参照WHO术语的类别和定义。稿外按“位置｜原词与暂译｜请确认的具体问题”标注，
同一问题只列一次。可自行判定的译法直接使用；影响核心立意的歧义先问我。不要改动文件。
```

```text
Translate this TCM passage for [audience]. Preserve every step of the pathogenesis, therapeutic priorities,
conditions and quotation boundaries. Consult the category and definition of WHO terms where verifiable.
List only material issues separately in Chinese: location, source and provisional rendering, specific question.
Resolve clear choices silently. Ask first if the central claim is ambiguous. Do not change files.
```

[回到目录 / Back to index](#index)

<a id="p25"></a>
### 25　中英译文逐段审校 · Source–translation audit

```text
以下为中文原稿和对应英译，仅审校，不重写。逐段检查漏译、增译、概念范围、逻辑方向、
证型、治疗主次、药名剂量、统计与引文配对。列出有问题的位置、原词、现译、修改理由和
最小修正。区分明确错误和需我确认的事项，避免仅因个人文风偏好判错。
```

```text
Review the paired Chinese and English passages without rewriting. Check for losses, additions, shifts in
scope or direction, TCM patterns, treatment priorities, drug–dose pairs, statistics and citation alignment.
For each issue give the location, source phrase, existing translation, reason and minimal correction.
Separate errors from author decisions. Do not flag stylistic preferences as errors.
```

[回到目录 / Back to index](#index)

## 跨次复用（可选） / Optional reusable outputs

以下三种指令分别使用。可用完整版的 [模板和操作规则](references/reusable-profiles.md)；若无法写文件，给我可复制的文本。导出不代表授权修改论文。

- 请从这些去标识的同栏目范文生成 journal-style-profile.md。逐项列出独立样本、反例与适用章节，区分刊物硬性要求和一般特征。仅生成卡片。 / Build a journal style card from these de-identified examples. Distinguish verified requirements from observed tendencies and counterexamples. Do not edit the manuscript.
- 请从这些已确认的修订归纳 author-style-profile.md，不保留原句、姓名或批注，只记录适用条件、匿名位置及确认程度。 / Export an anonymous author profile from these accepted edits. Retain context and confidence, not names, comments or quotations.
- 请以所给中英稿及我确认的译名生成 terminology-glossary.csv，来源与作者确认状态分列，有冲突先列明，不改正文。 / Build a glossary from the supplied bilingual text. Separate source verification from author decisions. Flag conflicts without changing the draft.
