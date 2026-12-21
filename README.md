![TCM-Med-Polish · 中西医结合研究的中英文论文润色与翻译](assets/banner.png)

# TCM-Med-Polish · 中西医结合研究的中英文论文润色与翻译

[下载便携版（网页对话）](https://github.com/Jxueovo/TCM-Med-Polish/releases/download/v1.0.0/TCM-Med-Polish-v1.0.0-portable.zip) · [下载完整版（Agent Skill）](https://github.com/Jxueovo/TCM-Med-Polish/releases/download/v1.0.0/TCM-Med-Polish-v1.0.0-full.zip)

项目开发与维护：[Jxueovo](https://github.com/Jxueovo)

[English](README.en.md) · [快速安装](#quick-install) · [快速使用](#start) · [25 组双语提示词](#prompts) · [专业核对工具](#checker) · [安装教程](docs/installation-zh.md)

**v1.0.0**　专为中西医结合研究设计，支持中文论文润色、英文 SCI 论文润色和医学中译英。写讨论时，把中医治法与临床或实验发现联系起来，分清哪些是观察结果，哪些是机制推断。也可单独处理临床医学、基础医学和中医理论稿件。

**第一次使用**：[Lite 单文件](portable/TCM-Med-Polish-Lite.md) · [看修改效果](#examples) · [安装完整包](docs/installation-zh.md#full)

上传 Lite 或一份专业指南，确认对话助手能读到全文。贴一段已去标识的原稿，只说“润色一下”。Auto 会根据原文选用文件内的相关规则，默认保留原语言，直接给改稿。需要合引时另说“允许在本段内合并同类证据，保留每项发现的出处”。

[按场景查阅模块](docs/routing.md) · [动态路由评测](benchmark/routing.md)　完整版按当前任务读取参考资料，便携版为预先选编的单文件。

<a id="quick-install"></a>
## 快速安装

**Codex**｜把下面这段复制到 Codex 对话框，直接指定仓库，无需搜索项目名。

```text
请用 $skill-installer 从 https://github.com/Jxueovo/TCM-Med-Polish 安装完整版。
SKILL.md 在仓库根目录。请使用以下安装参数：
--repo Jxueovo/TCM-Med-Polish --ref v1.0.0 --path . --name tcm-med-polish
如已安装同名技能，请先告诉我路径，不要覆盖。安装后核对版本和 references/ 目录。
```

**Claude Code / Cursor**｜在目标项目中打开对应工具，复制以下指令：

```text
请下载 https://github.com/Jxueovo/TCM-Med-Polish/releases/download/v1.0.0/TCM-Med-Polish-v1.0.0-full.zip
解压后，把整个 tcm-med-polish 文件夹放到当前项目的技能目录。
Claude Code 用 .claude/skills/，Cursor 用 .cursor/skills/，只安装到当前工具对应的位置。
若同名目录已存在，请停止并告知路径。完成后确认 SKILL.md 和 references/ 位于同一层。
```

**验证安装**：在 Codex 中用 `/skills` 查找 `tcm-med-polish`，或输入 `$tcm-med-polish` 后接任务。若下载失败或找不到技能，参见[手动安装与排错](docs/installation-zh.md#full)。

<a id="examples"></a>
**核对缩写与统计符号**：[提示词 18](PROMPTS.md#p18) 可分别检查中文摘要、英文摘要和正文中的首次定义。纯文本可核对用词和符号，不能确认 Word 的实际斜体。

## 润色前后

以下是原创教学示例，数据和引文编号均为模拟内容。每例附有相关指令或规则。

### 01　中西医结合｜从“健脾和胃”写到胃排空

> **中文原稿**　该方具有健脾和胃的功效。考虑到胃排空可以反映胃的运动功能，本研究对胃排空迟缓模型大鼠的胃排空情况进行了观察。结果发现，给药组大鼠的胃排空率高于未给药模型组，两组血浆胃动素浓度比较差异无统计学意义。目前尚不清楚胃动素是否参与这一作用。
>
> **中文润色**　该方功在健脾和胃。为考察其对胃运动功能的影响，本研究以胃排空率为观察指标。结果显示，在胃排空迟缓大鼠中，给药组胃排空率高于未给药模型组。两组血浆胃动素浓度差异无统计学意义，胃动素在这一过程中的作用尚待明确。

> **英文原稿**　According to the theory of traditional Chinese medicine, the formula is used for the purpose of strengthening the spleen and harmonizing the stomach. In order to assess gastric motor function, an investigation of gastric emptying was carried out in rats with delayed gastric emptying. It was found that the gastric emptying rate was higher in treated rats than in untreated model rats. There was no statistically significant difference in plasma motilin concentrations between groups. The involvement of motilin in this effect is still unclear.
>
> **英文润色**　In traditional Chinese medicine, the formula is used to strengthen the spleen and harmonize the stomach. We assessed gastric motor function by measuring gastric emptying. In a rat model of delayed gastric emptying, the stomach emptied faster in treated rats than in untreated controls. Plasma motilin concentrations did not differ significantly between groups. Whether motilin contributed to the effect remains unclear.

**为什么这样改？** 用胃运动功能说明选择胃排空指标的理由。英文保留中医治法的语境，中文和英文都写清胃排空的变化与胃动素的阴性结果。[试写中西医结合讨论](PROMPTS.md#p08)

### 02　英文 SCI 引言｜从已有发现引出研究问题

> **Before**　Several studies have reported that patients with knee osteoarthritis who report more severe pain also report poorer sleep [1,2]. In most of these studies, pain and sleep were assessed at the same visit. It is therefore unclear whether changes in pain occur before changes in sleep in the same patient. To address this question, we assessed both measures weekly for 12 weeks.
>
> **After**　Patients with knee osteoarthritis who report more severe pain also report poorer sleep [1,2]. Most studies assessed both at the same visit, leaving it unclear **whether changes in pain precede changes in sleep within individuals**. We examined this sequence using weekly assessments over 12 weeks.

同次测量能看出疼痛与睡眠的关联，却难以判断同一患者的两项变化孰先孰后。这也解释了研究为何采用每周评估。[试试英文引言](PROMPTS.md#p09)

### 03　去防御性写作｜删掉套话，留下阴性结果

> **原文**　需要指出的是，尽管本研究仍存在一定的局限性，但在第4周，干预组患者自述的入睡潜伏期较对照组短。两组总睡眠时间差异无统计学意义（P＝0.32），因而不能简单地认为干预改善了睡眠的所有方面。
>
> **润色后**　第4周，干预组患者自述的入睡潜伏期较对照组短，**两组总睡眠时间差异无统计学意义（P＝0.32）**。

保留时间、评价来源、对照和统计结果。原稿若明确说明了哪一项局限影响判断，也应保留。[查看直接立论规则](references/anti-defensive-writing.md)

### 04　中医理论英译｜正文与作者核对意见分开

> **原文**　肝郁日久，郁而化火，上扰心神，遂致不寐。故治疗以疏肝为主，兼以养心安神。方用自拟舒寐方。
>
> **英文译文**　In traditional Chinese medicine, prolonged stagnation of liver qi generates fire. As the fire rises, it disturbs the mind, leading to insomnia. Treatment therefore focuses on soothing the liver, with the additional aim of nourishing the heart and calming the mind. The authors used their own preparation, Shumei Formula.

**稿外核对 · 方名**　“舒寐方”暂译为 *Shumei Formula*。请确认研究方案是否已有固定英文名，以便统一题名、摘要和正文。

译文保留“郁久化火、上扰心神”的过程和治法主次。方名只问一次。[试试中医英译](PROMPTS.md#p24) · [只审现有译文](PROMPTS.md#p25)

### 展开查看：补充依据与整合文献

<details>
<summary><strong>05　文献辅助深化｜同一段方解，补充依据前后有何不同？</strong></summary>

**第一次润色**

> 原稿：方中既用养血药，也用活血药，两类药物共同使用。
>
> 改稿：方中养血、活血并用。

**作者希望再写深一层。** 现有材料只说明两类药同用。请提供说明两法各针对何种病机的方论原段，或简述组方时的考虑。查找一般方论时，可在知网、万方分别组合：

- 养血＋活血＋配伍
- 血虚血瘀＋治法
- 养血活血＋方义

**作者补充材料并同意据此深化**　病久血虚，筋脉得不到濡养，兼有瘀血阻络。养血为濡养筋脉，活血为疏通经络。

> **二次润色**　病久血虚，筋脉失养，兼有瘀血阻络。故治疗宜养血以濡筋脉，活血以通经络。

第二版新增的病机来自作者补充。检索词用于寻找文献，不作为论据。若使用论文原段，还需保留相应出处。[结合指定材料深化](PROMPTS.md#p22)

</details>

<details>
<summary><strong>06　多文献整合｜从四项研究中归纳炎症调控与屏障保护</strong></summary>

**模拟情境**　四项研究均以结肠炎模型小鼠为对象，考察同一成分。作者允许合并同类发现并调整引文位置。

**原文**

> 在结肠炎模型小鼠中，某成分可降低结肠组织中TNF-α、IL-6和IL-1β水平[1]。另有研究在同类模型中发现，该成分可降低结肠组织中TNF-α和IL-6水平，并抑制NF-κB活化[2]。另一项研究显示，该成分可上调结肠组织中ZO-1和Occludin的表达[3]。还有研究观察到ZO-1和Claudin-1表达上调，肠道通透性降低[4]。

**整合后**

> 在结肠炎模型小鼠中，该成分可降低结肠组织中促炎因子水平，并上调肠黏膜紧密连接蛋白的表达。在炎症调控方面，两项研究均观察到TNF-α和IL-6水平降低[1-2]。此外，一项研究发现IL-1β水平降低[1]，另一项则观察到NF-κB活化受抑[2]。在肠黏膜屏障保护方面，该成分可上调ZO-1和Occludin的表达[3]。另一项研究也发现ZO-1表达上调，同时观察到Claudin-1表达上调、肠道通透性降低[4]。

**取舍**　首句用“降低”和“上调”概括作用方向，下文依次展开炎症和屏障两层。降低肠道通透性的结果仅见于文献[4]，因此留在该研究的分句中。[试试段内整合](PROMPTS.md#p15)

</details>

<a id="start"></a>
## 快速使用

**用聊天助手？** 下载下面任意一份原始 `.md` 文件，上传到能读取全文的新对话，再发原文和要求。无需编程。选不准时按当前这一段的任务选：

- [Lite 通用轻量版](portable/TCM-Med-Polish-Lite.md)　短段落、基本英译与反向核对；不含完整的风格卡、术语台账或全文核查流程。
- [中西医结合版](portable/TCM-Med-Polish-中西医结合版.md)　衔接中医治法与实验发现，区分药效、预测和机制。
- [中医理论版](portable/TCM-Med-Polish-中医理论版.md)　病机推演、方义、医家经验、古籍及理论英译。
- [医学实验版](portable/TCM-Med-Polish-医学实验版.md)　临床及动物实验、统计结果、全文一致性。
- [English 版](portable/TCM-Med-Polish-English.md)　医学论文中译英、英文 SCI 润色、章节与论证。指南含中英文。

四个专业版都包含段落诊断、文献整合、稿内一致性与作者风格学习规则，限本次实际读到的材料。中西医结合版另含英文精修与医学搭配模块，适合长上下文。短对话优先用 Lite。便携文件不运行本地程序、不生成 Word 修订，也不能自动核实外部术语标准。下列空白模板可选用，保存与套用需分别指定：

[期刊卡](templates/journal-style-profile.md) · [作者卡](templates/author-style-profile.md) · [双语术语 CSV](templates/terminology-glossary.csv) · [使用规则](references/reusable-profiles.md)

**用项目工具？** 将完整的 `tcm-med-polish` 文件夹按[项目安装说明](docs/installation-zh.md#full)放入 Pi、Claude Code、Codex 或 Cursor 的技能目录。只复制 `SKILL.md` 会缺少专业模块。安装与试用无需 Python，只有[本地脚本](#checker)和评测工具需要。

[如何检查附件是否被截断](docs/installation-zh.md#chat) · [用虚构材料自检](docs/installation-zh.md#try) · [选择修改力度](#modes) · [常见问题](#faq)

只提供经授权、已去标识的内容。便携版是按任务选编的文字指南，不会执行脚本；各平台读取能力有差异。

### 可直接复制的指令

加载后发送下列指令，另起一行贴原文。也可[选择具体任务](#prompts)。

```text
请润色下面这段医学论文，保留原语言、段落、数据和引文位置。
理顺句间关系，写得好的原句不必改。
只返回正文。
```

<a id="modes"></a>
## 想改到什么程度？

- **轻度**：定稿只修语病、用词和标点，保留原句序。
- **标准（默认）**：改措辞、语序和衔接，保留原段结构、引文位置和大致篇幅。
- **深度**：明确要求后，可在每段内重排句子、整合同类发现，保留独有结果及出处。
- **结构重构**：指明哪些段落可以合并、拆分或移动。其他部分保持原样。

**标准润色默认检查防御性写作。** 去掉没有实际内容的自我辩护，保留会改变解读的条件、真实局限与阴性结果。轻度润色不删整句，忠实翻译不省略原意。无需另装插件。

文风可另选中医理论期刊、学位论文、现代医学期刊或英文 SCI，例如“标准润色，采用中医理论期刊文风”。选文风不会自动扩大改动范围。

只想听意见时直接说“**只评价，不重写**”。[全文核查](references/manuscript-consistency.md)和[风格学习](references/author-style-calibration.md)也要明确提出。单独要求分析风格时，只提炼所给样例的编辑特点，不另存个人档案。润色后会反向核对新增与遗漏；改写文件需另行指定。

<a id="more"></a>
## 更多示例

按任务展开对照，或直接进入[分类示例库](#library)。

<details>
<summary><strong>两则短改｜中文病机的反馈与英文结果的评价来源</strong></summary>

> **原文**　脾失健运，水湿内停，湿困中焦，脾运愈滞，患者脘闷纳呆。
>
> **润色**　脾失健运，水湿内停。湿困中焦，又可使脾运愈滞，故见脘闷纳呆。

“又可”点出湿困中焦反过来影响脾运，“故见”引出症状。四字短语保留，病机和表现也有了联系。

> **Before**　It was found that patients in the treatment group reported less pain than patients in the control group at week 4.
>
> **After**　At week 4, patients in the treatment group reported less pain than those in the control group.

删去多余的引出语，保留 **reported**，让读者知道疼痛程度由患者自述。

</details>

<details>
<summary><strong>中医病机：腹痛与泄泻的不同由来</strong></summary>

**材料说明**　前文已将腹痛归于气滞不通，将泄泻归于脾失健运、清浊不分。

**润色前**

> 中医学认为，肝主疏泄，脾主运化，肝脾两脏在生理和病理方面具有密切联系。由于现代社会生活节奏加快，工作压力增加，情志因素在肠易激综合征发病中的作用越来越受到重视。情志不遂可导致肝气郁结，肝失疏泄，横逆犯脾，脾失健运，水谷精微不能正常运化，从而出现腹痛、腹泻等症状。此外，脾虚也会影响肝的疏泄功能，使肝郁进一步加重。因此，肝郁脾虚是腹泻型肠易激综合征的重要病机，临床治疗应以疏肝健脾为主。

**润色后**

> 肝主疏泄，脾主运化，二者相互为用。随着生活节奏加快、工作压力增大，情志因素在肠易激综合征发病中的作用日益受到重视。情志不遂，肝失疏泄，气滞不通则痛；肝气横逆犯脾，清浊不分则泻。肝郁可碍脾运，脾虚又可加重肝郁，二者相互为患。故肝郁脾虚为腹泻型肠易激综合征的重要病机，治疗宜疏肝健脾。

**改在何处**　用分号分辨痛与泻的由来，再交代肝郁与脾虚如何相互影响。若缺少材料说明中的两层依据，就保留原稿对腹痛、泄泻的合述。

</details>

<details>
<summary><strong>英文引言：怎样说清研究空白？</strong></summary>

**Before**

> In recent years, increasing attention has been paid to the relationship between pain and sleep in patients with knee osteoarthritis. A number of studies have reported that patients who experience more severe pain also report poorer sleep [1,2]. However, in most of these studies, the assessment of pain and the assessment of sleep were carried out at the same visit. Whether a change in pain precedes a change in sleep in the same patient is still unclear. The purpose of this study was to investigate this question using weekly assessments over 12 weeks.

**After**

> Patients with knee osteoarthritis who report more severe pain also report poorer sleep [1,2]. Most studies assessed pain and sleep at the same visit, leaving it unclear whether changes in pain precede changes in sleep within individuals. We examined this temporal relationship using weekly assessments over 12 weeks.

**改在何处**　从疼痛与睡眠的关联写起，用“同一次就诊测量”解释为什么既往研究难以判断谁先变化。研究问题仍是同一患者的变化顺序。

</details>

<details>
<summary><strong>英文结果：组内变化与校正后的组间差异</strong></summary>

**Before**

> At the time of the 8-week follow-up, there was a decrease in mean fatigue scores in both the rehabilitation group and the usual care group compared with baseline. After adjustment for baseline fatigue, the mean fatigue score in the rehabilitation group was lower than that in the usual care group by 2.4 points (95% CI 0.6 to 4.2; P = 0.009). With respect to the number of days missed from work during the 8 weeks, there was no statistically significant difference between the two groups (P = 0.31).

**After**

> Mean fatigue scores fell from baseline to week 8 in both groups. After adjustment for baseline fatigue, the mean score at that visit was 2.4 points lower in the rehabilitation group than in the usual care group (95% CI 0.6 to 4.2; P = 0.009). The number of workdays missed over the 8 weeks did not differ significantly between groups (P = 0.31).

**改在何处**　分别交代两组随访时相对基线的变化和校正后的组间差异，同时保留缺勤天数的阴性结果。

</details>

<details>
<summary><strong>中医理论｜从两种治法中提炼配伍用意</strong></summary>

> **原文**　气虚时，推动血液运行的力量不足，时间长了就会形成血瘀。治疗时既要补气，也要活血。补气是针对引起血瘀的气虚，活血则是为了消除已经形成的瘀血。
>
> **润色后**　气虚则运血无力，血行迟滞，日久成瘀。故治疗宜补气活血。**补气以治血瘀之由，活血以祛已成之瘀。**

原文已有病因和治法，保留两者的对应关系，省去对补气和活血的反复解释。[试试病机提炼](PROMPTS.md#p05)

</details>

<details>
<summary><strong>多文献整合：四条材料归纳为两路辨治思路</strong></summary>

以下编号仅作演示。作者已同意调整段落结构和引文位置。

**原文**

> 有医家认为，情志不遂，肝失疏泄，横逆犯胃，气机阻滞，不通则痛，治宜疏肝理气、和胃止痛[1]。亦有医家从肝胃不和论治胃脘胀痛，主张疏肝和胃[2]。另有医家认为，脾胃素虚，运化失职，胃络失养，不荣则痛，应健脾益气[3]。还有医家指出，久病耗气，胃失濡养，胃痛易于反复，当重视补益脾胃[4]。

**整合后**

> 诸家论治胃脘痛，可归纳为“不通则痛”与“不荣则痛”两种思路。有医家认为，情志不遂，肝失疏泄，横逆犯胃，气机壅滞，故见胃脘胀痛，治宜疏肝理气、和胃止痛[1-2]。另有医家从脾胃虚弱立论，认为脾胃素虚或久病耗气，脾失健运，胃络失养，故胃痛易于反复，治当健脾益气[3-4]。

**取舍**　首句统领两种认识，转入另一种解释时再交代医家观点。若某一说法为医家独创，应保留其姓名和单独出处。只有两组文献分别支持各段时才这样合引。

</details>

<details>
<summary><strong>跨段重构：将三项研究归为疼痛与步行两个问题</strong></summary>

**授权示例**　“请把下列三段合成两段。先归纳共同发现，再解释结论受哪些观察条件限制。允许移动引文，保留所有来源。”普通润色不执行跨段操作。

**原文（三段）**

> 在接受运动训练的膝骨关节炎患者中，训练组第4周的膝痛评分低于常规护理组。研究还测定了步行距离，第4周两组步行距离的差异无统计学意义[1]。

> 另一项以常规护理为对照的膝骨关节炎研究发现，训练组第4周的膝痛评分较低，第12周的步行距离较长[2]。

> 第三项膝骨关节炎研究也比较了运动训练与常规护理。训练组第4周的膝痛评分较低，随访至第12周时，两组膝痛评分的差异无统计学意义[3]。

**重构后（两段）**

> 三项研究均显示，膝骨关节炎患者接受运动训练后，第4周的膝痛评分低于常规护理组[1-3]。其中一项研究随访至第12周，此时两组膝痛评分的差异无统计学意义[3]。

> 步行距离的比较则需结合评估时间。第4周，训练组与常规护理组步行距离的差异无统计学意义[1]；另有研究在第12周观察到训练组步行距离较长[2]。这两次评估来自不同研究，尚难据此判断步行能力何时开始改善。

**反向核对**　[1] 的两个第4周结局分别回到疼痛段和步行段；[2] 的步行随访仍为第12周；[3] 的第12周结果仅涉及疼痛。三项短期疼痛观察可以合引。末句是对观察时间的分析，不把两项独立研究写成同一批患者的变化轨迹。

</details>

<details>
<summary><strong>何时保留原句？</strong></summary>

**原句**　胁痛虽多从肝胆论治，然痛有虚实之分，治有疏养之别。

**过度压缩**　胁痛多从肝胆论治，应辨虚实。

**建议**　保留原句。“虽……然……”将论述从病位转到辨证，“疏养之别”又把辨证落到治法。删去后半句会丢掉这一层意思。无需另补背景。

</details>

<details>
<summary><strong>方剂配伍：从单味功效写到配伍用意</strong></summary>

**润色前**

> 痛泻要方主要由白术、白芍、陈皮、防风4味药物组成，具有补脾柔肝、祛湿止泻的功效。方中白术健脾燥湿，白芍养血柔肝、缓急止痛，陈皮理气健脾、燥湿化痰，防风具有疏肝理脾、升发清阳的作用。白术与白芍配伍能够同时调节肝脾功能，陈皮和防风能够调畅气机，4味药物共同发挥健脾疏肝、止痛止泻的作用，适用于肝郁脾虚所致的腹痛、腹泻。

**润色后**

> 痛泻要方由白术、白芍、陈皮、防风4味药组成，用于肝郁脾虚所致的腹痛、泄泻。方中白术健脾燥湿，白芍养血柔肝、缓急止痛，二药相伍，一补一柔，培土抑木；陈皮理气健脾、燥湿化痰，防风疏肝理脾、升发清阳，二者相配以调畅气机。4味药合用，肝脾同调，共奏补脾柔肝、祛湿止泻之功。

**改在何处**　沿用作者已确认的“培土抑木”方义。将配伍用意紧接在相应药物之后，避免先列完四味药再从头解释。

</details>

<details>
<summary><strong>实验讨论：把结果写实，把推断写准</strong></summary>

**润色前**

> 研究发现，内脏高敏感性是腹泻型肠易激综合征的重要发病机制。肥大细胞在内脏高敏感性中发挥着重要作用，肥大细胞活化后可以释放组胺等炎症介质，导致内脏敏感性升高。本研究发现，与模型组相比，给药组大鼠腹部撤回反射评分降低，结肠组织肥大细胞脱颗粒率降低，组胺含量降低。上述结果表明，该方可以改善模型大鼠的内脏高敏感性，其作用机制可能与抑制肥大细胞活化和减少组胺释放有关。

**润色后**

> 内脏高敏感性是腹泻型肠易激综合征的重要发病机制之一。肥大细胞活化后可释放组胺等炎症介质，增强内脏敏感性。本研究中，与模型组相比，给药组大鼠腹部撤回反射评分降低，结肠组织肥大细胞脱颗粒率及组胺含量亦降低。上述结果提示，该方改善模型大鼠内脏高敏感性的作用可能与抑制肥大细胞活化、减少组胺释放有关。

**改在何处**　合并方向相同的结果。实测的是组织组胺含量，释放量的变化仍属机制推测，故保留“可能”。

</details>

<details>
<summary><strong>英文医学：把观察结果与解释分开</strong></summary>

**润色前**

> In this cohort, we observed that patients who reported more fatigue at discharge were more likely to be readmitted within 30 days. This association was still present after we made adjustments for age and baseline disease severity. Information on support at home was not collected in this study. Support at home may have influenced both the level of fatigue reported and the likelihood of readmission.

**润色后**

> In this cohort, patients who reported greater fatigue at discharge were more likely to be readmitted within 30 days, even after adjustment for age and baseline disease severity. Support at home may have influenced both reported fatigue and readmission risk, but we did not measure it.

**改在何处**　保留出院时点、30天结局与调整因素。把未测量的家庭支持放在可能解释中，避免将关联改写成因果。

</details>

<details>
<summary>实验短句：如何交代比较对象，区分结果与讨论</summary>

### 医学实验：一句话说清比较对象

**原文**　检测发现，在第7天的时候，处理组12只动物中有3只出现异常，而对照组12只动物中有6只出现异常（图2）。

**润色**　第7天，处理组12只动物中有3只出现异常，对照组12只动物中有6只出现异常（图2）。

这里统计的是出现异常的动物只数。不能改成“损伤程度减轻”，也不能擅自加上“显著”。

### 中西医结合：同一项发现，结果和讨论怎么写？

假设某项动物研究采用胃排空延迟模型。作者在引言中已交代，该方以健脾和胃为治法，意在助胃气和降。

**结果段**　给药组动物的胃排空率高于模型组。

**讨论末段**　中医认为，胃以通降为和。本研究中，给药组动物的胃排空率高于模型组，这一结果与本方健脾和胃、助胃通降的立方思路相符。

结果段写明两组的差异，讨论段则解释这项观察与方义有何联系。遇到缺乏依据的机制判断，助手会把需要核实的问题列在正文之外，交由作者决定。

</details>

<a id="library"></a>
## 示例库与规则

- [中医理论与版本比较](examples/chinese-tcm-examples.md) · [中文实验](examples/chinese-experimental-examples.md) · [中西医结合](examples/integrated-medicine-examples.md) · [英文医学](examples/english-medical-examples.md)
- [全部 26 个模块](SKILL.md) · [中医术语保护](references/tcm-terminology.md) · [多文献整合](examples/multi-study-synthesis.md) · [引言与结语](references/introduction-and-conclusion.md) · [证据强度](references/evidence-calibration.md) · [参考文献](references/citation-guidelines.md)

文献选择优先考虑近五年内直接支持论点的研究，经典原著、原始方法及奠基性研究保留原出处。已有引文不会仅因年份较早就自动替换。

<a id="prompts"></a>
## 25 组双语提示词

点开任务即可复制中文或英文指令。

- **改一段文字**：[中文医学论文](PROMPTS.md#p02) · [英文 SCI 论文](PROMPTS.md#p03) · [导师定稿少改动](PROMPTS.md#p01)
- **改论文各章节**：[引言](PROMPTS.md#p09) · [方法与公式](PROMPTS.md#p10) · [讨论](PROMPTS.md#p14)
- **写清中医思路**：[病机推演](PROMPTS.md#p05) · [方解与药对](PROMPTS.md#p06) · [名医经验](PROMPTS.md#p07)
- **整理实验结果**：[临床比较](PROMPTS.md#p11) · [动物实验](PROMPTS.md#p12) · [入血成分及网络药理](PROMPTS.md#p13) · [中西医结合讨论](PROMPTS.md#p08)
- **整理文献**：[段内归纳](PROMPTS.md#p15) · [学位论文跨段重构](PROMPTS.md#p16)
- **先看再改**：[比较两版](PROMPTS.md#p04) · [学习导师修改习惯](PROMPTS.md#p19) · [中英文摘要对照](PROMPTS.md#p17) · [投稿前全文检查](PROMPTS.md#p18)
- **收到审稿意见**：[润色逐条回复](PROMPTS.md#p20)
- **中医翻译与补证**：[理论英译及校译](PROMPTS.md#p21) · [结合新文献二次润色](PROMPTS.md#p22) · [译名与整句示例](references/tcm-translation.md)
- **中译英**：[论文英译](PROMPTS.md#p23) · [中医英译与作者核对](PROMPTS.md#p24) · [只审现有译文](PROMPTS.md#p25) · [翻译自测](benchmark/translation.md)

译文交付方式见[英译流程](references/medical-chinese-to-english.md)与[作者核对及 Word 说明](references/tcm-translation-review.md)。批注文档需明确授权和外部文件编辑能力。

<a id="checker"></a>
## 可选：对照原稿与改稿

日常润色可跳过。这个脚本只比较两份文件的文字变化。要查同一份论文的摘要和表格是否矛盾，请选[全文核查](PROMPTS.md#p18)。

**定位改动**：`python scripts/verify_revision.py 原稿.txt 改稿.txt --explain`。可选输出含原文和改文，仅限本地私下核对。位置是文本行或 DOCX 提取的段落序号，不是页码；增删段落可能整块显示。分段线索与全稿计数独立。遇到修订、批注、图形、公式等可识别未覆盖标记时，另列 REVIEW 并返回 1，即使所读文字相同也需人工核实。

规则补充了部分人群、时点、组序、因果/先后、限定词、复合终点及原句与引文错挂检查。常见 P 值空格不报警；独立比较且其余文本一致时，有限的百分数精度变化、简单质量换算或明显等价的英文比较可降为 INFO。分母、上下文或其他词句同时变化时仍从严核对。复杂改写、数字拼写、表格跨行、未识别病机或引文改述仍可能误报或漏报。

**实测示例｜君臣佐使与样本量**　下列输入为虚构教学材料，输出直接来自随包脚本。

> **原稿**　白术为君，陈皮为佐。治疗组纳入28例患者。
>
> **误改**　陈皮为君，白术为佐。治疗组纳入29例患者。

`HIGH` 有两项：两味药的君佐关系对调，人数从 28 变成 29。脚本提示变化，哪份记录正确要回到原始材料确认。

<details>
<summary><strong>查看脚本原始输出</strong></summary>

```console
[HIGH] TCM reassigned formula role {('白术', '君'): 1, ('陈皮', '佐'): 1} {('陈皮', '君'): 1, ('白术', '佐'): 1}
[HIGH] numbers {'28': 1} {'29': 1}
[INFO] anchor sequence review claim and value pairing
All levels: HIGH: 2 | REVIEW: 0 | INFO: 1
Flag groups: 3 | Manual evidence and context review required.
```

</details>

<details>
<summary><strong>本地运行方法、提示级别与适用范围</strong></summary>

英文核对可提示部分关联与因果词、均数与中位数、校正状态、表达与活性、具名组别及英文药名与剂量的变化。它按词语和局部顺序筛查，不理解全部语义。组名改写或语序变化可误报，省略、代词、跨句配对或复杂表格也可漏报。请逐句检查提示，不自动改回原文。

如果已有两份本地文件，可用 Python 3.9 或更高版本运行只读脚本，无须安装第三方库。在技能目录打开终端，将示例文件名换成自己的路径：

```sh
python scripts/verify_revision.py 原稿.docx 改稿.docx
```

如需重点核对特定方名、专业术语或公式，新建 UTF-8 编码的 `保护词.txt`，每行写一项，再运行：

```sh
python scripts/verify_revision.py 原稿.docx 改稿.docx --keep 保护词.txt
```

上面的命令默认使用 `--mode strict`，逐项提示检测到的变化。若已授权合并引文，可另运行：

```sh
python scripts/verify_revision.py 原稿.docx 改稿.docx --mode synthesis
```

`--mode synthesis` 将 `[1][2][3]` 与 `[1-3]` 识别为同一组编号，同时提示部分相邻术语变化。支持方括号正整数编号及简单的 `\cite{key}`。按段使用，仅用于已确认括号表示引文的文字；整数区间、量表范围或数据数组可能被误当作引文。合引模式会放宽部分词频检查，务必另核实测数字和论点归属。作者年份制、Word 域或复杂引文需人工核对。若有疑问，同时运行严格模式。

中文规则还会提示部分君臣佐使、治法主次、分期用药、条件加减及症状频率的变化。适用于同语种局部句式，不核证中英翻译是否等价。

**分级提示**：`HIGH` 优先核对数字、剂量配对、方向、主要结局和显著性等可能影响结论的变化；`REVIEW` 复核来源、测量、比较对象及证据强度；`INFO` 提示可能等价的措辞、格式或顺序差异。分级表示复核优先度，不是错误判定。英文可识别部分 `5 mg of X`、`fell by/to`、`with X than with Y`、`primary/secondary outcome` 等局部结构；中文可提示“下降了／降至”“主要／次要终点”等变化。复杂并列、跨句和省略仍需人工核对。

默认显示所有级别，优先列出高风险项。追加 `--min-level REVIEW` 隐藏一般提示，或 `--min-level HIGH` 只看高风险项。过滤只改变显示，汇总和退出码仍按全部提示计算。只想对照某一结局，建议先单独提供相应段落。

脚本支持 UTF-8 文本、Markdown 和未加密 DOCX。退出码 `0` 表示未发现规则能识别的差异；`1` 表示有提示；`2` 请检查参数或空文本；`3` 表示读取输入失败。命令行报告重定向按 UTF-8 解读，Windows 也可用 `python -X utf8`。脚本不改写原稿，输出可能包含稿件片段。

**最后仍需作者复核。** 脚本只读取 Word 主体段落和表格文字，不呈现最终修订视图。请另核图像、批注、公式、脚注、域和排版。数字相同也可能归属不同；工具不代替统计复算、原始文献核查或期刊要求的 AI 使用披露。

</details>

<a id="faq"></a>
## 常见问题

**为什么只给意见，没有改稿？** “先评价”优先。想同时拿到修改稿，请说“先比较，再用乙版为底稿润色”。对话改稿不会自动改写文件。

**深度润色会不会把段落越改越长？** 默认保持大致篇幅。专业模块只为判断提供依据；病机、方解、机制和总结按段落任务选用。需要扩写请说明内容和依据。

**引文可以少一点吗？** 可以明确要求合并重复标记，保留所有来源。病机推演可连续成段；医家独有观点和具体数据仍就近标注。

**怎样避免药名与剂量错配？** 保护词文件可同时列出药名及完整药量对，例如 `白芍9 g`。脚本按文本线索提示差异，无法理解所有表格与共用剂量，请对照原始处方逐味确认。

## 测试与来源

[中英文配对测试：40 道原创题、盲评与评分工具](benchmark/README.md) · [10 道翻译练习](benchmark/translation.md)

### 致谢

本项目的早期工作流改编自 [AIScientists-Dev/academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer)。英文医学编辑参考了 [Kentaro Matsui 的 humanizer_academic](https://github.com/matsuikentaro1/humanizer_academic)，通用写作方法参考了 [Siqi Chen 的 humanizer](https://github.com/blader/humanizer)。医学直接写作指南改编自 [Kiterlin 的 anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing)。感谢各项目的作者与贡献者。各项目的适用范围、版本依据和许可原文见下方来源说明。

[版本记录](CHANGELOG.md) · [来源说明](ATTRIBUTION.md) · [MIT 许可](LICENSE)
