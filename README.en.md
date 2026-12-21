![TCM-Med-Polish · Chinese and English manuscript editing for integrative medicine](assets/banner.png)

# TCM-Med-Polish · Chinese and English manuscript editing for integrative medicine

[Chat guides (ZIP)](https://github.com/Jxueovo/TCM-Med-Polish/releases/download/v1.0.0/TCM-Med-Polish-v1.0.0-portable.zip) · [Full skill (ZIP)](https://github.com/Jxueovo/TCM-Med-Polish/releases/download/v1.0.0/TCM-Med-Polish-v1.0.0-full.zip)

Developed and maintained by [Jxueovo](https://github.com/Jxueovo)

[中文首页](README.md) · [Quick install](#quick-install) · [Quick start](#quick-start) · [25 bilingual prompts](#pick-a-task) · [Checker](#checker) · [Setup](docs/installation-en.md)

**v1.0.0**　Polish medical papers in Chinese or English, translate from Chinese into English, or review a bilingual draft. Designed for research that integrates traditional Chinese medicine (TCM) with modern clinical and biomedical science, the guides also support clinical, experimental and theoretical papers.

[Prompt 18](PROMPTS.md#p18) checks first use separately in each abstract and the main text. Plain text cannot confirm italics in Word.

**Start here:** [Lite for chat](portable/TCM-Med-Polish-Lite.md) · [Compare edits](#examples) · [Install the complete skill](docs/installation-en.md#full)

Attach Lite or one specialist guide to a chat that can read it in full. Paste a de-identified passage and ask “Polish this.” Auto uses applicable rules within that file, preserves the original language and normally returns only the revised text. Request synthesis or citation regrouping explicitly.

[Task-to-file guide (Chinese)](docs/routing.md) · [Routing evaluation](benchmark/routing.md) — the full skill selects references on demand; chat guides are preassembled.

<a id="quick-install"></a>
## Quick install

**Codex** · Paste this into Codex to install from the exact repository without searching by name.

```text
Use $skill-installer to install the full skill from https://github.com/Jxueovo/TCM-Med-Polish.
SKILL.md is at the repository root. Use these installer arguments:
--repo Jxueovo/TCM-Med-Polish --ref v1.0.0 --path . --name tcm-med-polish
If already installed, report the path instead of overwriting it. Check the version and references/ after installation.
```

**Claude Code / Cursor** · Open the target project in your tool and paste this prompt:

```text
Download https://github.com/Jxueovo/TCM-Med-Polish/releases/download/v1.0.0/TCM-Med-Polish-v1.0.0-full.zip
Extract the archive and copy the entire tcm-med-polish folder into this project's skill directory.
Use .claude/skills/ for Claude Code or .cursor/skills/ for Cursor. Install only for the current tool.
If the folder already exists, stop and report its path. Check that SKILL.md and references/ are siblings.
```

**Verify**: In Codex, look for `tcm-med-polish` in `/skills` or type `$tcm-med-polish` followed by your task. If the download fails or the skill is missing, see [manual setup and troubleshooting](docs/installation-en.md#full).

<a id="examples"></a>
## Examples

The passages, data and citation numbers below are fictional teaching examples. Each example links to the relevant editing task or guide.

### 01 · Integrative medicine: from a traditional rationale to a measurable outcome

> **Before**　According to the theory of traditional Chinese medicine, the formula is used for the purpose of strengthening the spleen and harmonizing the stomach. In order to assess gastric motor function, an investigation of gastric emptying was carried out in rats with delayed gastric emptying. It was found that the gastric emptying rate was higher in treated rats than in untreated model rats. There was no statistically significant difference in plasma motilin concentrations between groups. The involvement of motilin in this effect is still unclear.
>
> **After**　In traditional Chinese medicine, the formula is used to strengthen the spleen and harmonize the stomach. We assessed gastric motor function by measuring gastric emptying. In a rat model of delayed gastric emptying, the stomach emptied faster in treated rats than in untreated controls. Plasma motilin concentrations did not differ significantly between groups. Whether motilin contributed to the effect remains unclear.

> **Chinese · Before**　该方具有健脾和胃的功效。考虑到胃排空可以反映胃的运动功能，本研究对胃排空迟缓模型大鼠的胃排空情况进行了观察。结果发现，给药组大鼠的胃排空率高于未给药模型组，两组血浆胃动素浓度比较差异无统计学意义。目前尚不清楚胃动素是否参与这一作用。
>
> **Chinese · After**　该方功在健脾和胃。为考察其对胃运动功能的影响，本研究以胃排空率为观察指标。结果显示，在胃排空迟缓大鼠中，给药组胃排空率高于未给药模型组。两组血浆胃动素浓度差异无统计学意义，胃动素在这一过程中的作用尚待明确。

**Why this works.** Both versions explain why the researchers measured gastric emptying. They distinguish a change in gastric function from the unresolved role of motilin. [Edit an integrative discussion](PROMPTS.md#p08)

### 02 · TCM theory: distinguish the cause from the resulting condition

> **Before**　In this account, qi deficiency impairs blood circulation. Over time, this can result in blood stasis. Tonifying qi addresses the qi deficiency that caused the stasis. Promoting blood circulation addresses the stasis that has already developed.
>
> **After**　In this account, qi deficiency impairs circulation and can eventually lead to blood stasis. **Tonifying qi addresses the underlying cause, whereas promoting blood circulation targets the resulting stasis.**

The revision preserves the two therapeutic aims without claiming a measured pharmacological effect. [Work on a treatment rationale](PROMPTS.md#p06)

### 03 · Direct writing: retain the null result

> **Before**　It is important to note that despite the limitations of this study, participants in the intervention group reported shorter sleep latency than controls at week 4. Total sleep time did not differ significantly between groups (P = 0.32). These findings do not establish that the intervention improved every aspect of sleep.
>
> **After**　At week 4, participants in the intervention group **reported** shorter sleep latency than controls. **Total sleep time did not differ significantly between groups (P = 0.32).**

The source of the assessment and the null finding matter. The opening disclaimer adds no specific limitation. [Direct writing guide](references/anti-defensive-writing.md)

### 04 · Translation: separate the manuscript from the author query

> **Chinese**　肝郁日久，郁而化火，上扰心神，遂致不寐。故治疗以疏肝为主，兼以养心安神。方用自拟舒寐方。
>
> **English**　In traditional Chinese medicine, prolonged stagnation of liver qi generates fire. As the fire rises, it disturbs the mind, leading to insomnia. Treatment therefore focuses on soothing the liver, with the additional aim of nourishing the heart and calming the mind. The authors used their own preparation, Shumei Formula.

**Author query · Formula name**　“舒寐方”暂译为 *Shumei Formula*。请确认研究方案是否已有固定英文名，以便统一题名、摘要和正文。

The question asks whether the protocol specifies an English name. The translation preserves the sequence of events and the priority of the treatment aims. [Translate TCM prose](PROMPTS.md#p24) · [Review a translation](PROMPTS.md#p25)

### Two worked examples

<details>
<summary><strong>05 · Source-assisted editing: what changes after the author supplies a rationale?</strong></summary>

**Source**　The formula combines herbs that nourish blood with herbs that promote blood circulation. Both types are used together.

> **First edit**　The formula combines herbs that nourish blood with those that promote circulation.

**The author asks for a fuller rationale.** Which part of the formula commentary explains why the two approaches are combined? Please supply the relevant passage or your rationale. To look for background, try these combinations in CNKI or Wanfang:

- 养血＋活血＋配伍
- 血虚血瘀＋治法
- 养血活血＋方义

**The author supplies the missing context and authorizes revision.** In this account, prolonged illness results in blood deficiency, leaving the sinews undernourished. Blood stasis also obstructs the collaterals. The two approaches address these problems, respectively.

> **Second edit**　Prolonged illness has led to blood deficiency and impaired nourishment of the sinews. Blood stasis also obstructs the collaterals. Treatment therefore aims to nourish blood to support the sinews and to promote circulation to unblock the collaterals.

The added rationale comes from the author, not the search terms. When drawing on a published source, retain its attribution. [Revise with supplied sources](PROMPTS.md#p22)

</details>

<details>
<summary><strong>06 · Synthesizing studies: the follow-up window matters</strong></summary>

Fictional teaching example. Citation numbers are illustrative.

**Before**

> One trial found that pain scores were lower in the intervention group than in the control group at week 4 [1]. Another trial reported lower pain scores in the intervention group at week 4 [2]. At week 12, the second trial found no statistically significant difference between groups [2]. The first trial ended at week 4 [1].

**After**

> At week 4, pain scores were lower in the intervention group than in the control group in both trials [1,2]. Follow-up ended at week 4 in one trial [1]. In the other, the between-group difference at week 12 was not statistically significant [2].

**Why:** The shared contrast can carry both citations. The later measurement belongs to one trial. Lack of follow-up is not a null finding. Do not infer a change in effect over time without an appropriate comparison.

[More synthesis examples](examples/multi-study-synthesis.md)

</details>

## Quick start

**Using a chat assistant?** Download one raw Markdown file. Attach it in a new conversation that can read the full file, then add your task and passage. Choose by task:

- [Lite](portable/TCM-Med-Polish-Lite.md) — short passages, basic translation and fidelity checks. No full style profiles, glossary or manuscript-wide workflow.
- [Integrative writing](portable/TCM-Med-Polish-中西医结合版.md) — connect treatment rationale to findings while distinguishing predictions from measured effects.
- [TCM theory](portable/TCM-Med-Polish-中医理论版.md) — pathogenesis, formulas, clinical traditions and classical sources.
- [Medical studies](portable/TCM-Med-Polish-医学实验版.md) — trial and animal results, statistics and manuscript consistency.
- [English](portable/TCM-Med-Polish-English.md) — translation, medical English and section editing. Includes bilingual instructions.

All four specialist guides cover paragraph diagnosis, evidence synthesis, style learning and consistency checks within the material read. The integrative guide also includes English sentence editing and medical vocabulary. Prefer Lite for short contexts. Chat guides do not execute scripts, produce tracked Word edits or certify external terminology. Request saving and applying a profile separately.

[Journal card](templates/journal-style-profile.md) · [Author card](templates/author-style-profile.md) · [Glossary CSV](templates/terminology-glossary.csv) · [Usage](references/reusable-profiles.md)

**Using an agent?** [Copy the complete folder](docs/installation-en.md#full) into a Pi, Claude Code, Codex or Cursor project. `SKILL.md` alone lacks the specialist modules. Only the [optional checker](#checker) and benchmark utilities require Python.

[Check the attachment](docs/installation-en.md#chat) · [Test with fictional material](docs/installation-en.md#try) · [Editing scope](#choose-the-scope) · [FAQ](#faq)

Use only authorized, de-identified material. Each portable guide is a text-only subset. File handling varies by platform.

### Try a paragraph

Load the guide, send this request and add your passage on a new line. Or [choose a specific task](#pick-a-task).

```text
Edit the passage in its original language. Clarify the logic and wording. Keep
strong sentences, paragraph boundaries, data and citation placement. Return only
the edited prose.
```

## Choose the scope

Standard edits remove empty self-criticism, not null findings or genuine limits. Light edits retain whole sentences; faithful translations preserve the source. No additional skill installation is needed.

- **Light:** correct definite errors. Preserve the wording and sentence order wherever possible.
- **Standard (default):** improve phrasing and connections in place. Keep paragraph structure, citation placement and approximate length.
- **Deep:** explicitly request sentence reordering or evidence synthesis within each paragraph. Each distinct finding retains its source.
- **Restructure:** identify which paragraphs may be split, merged or reordered. Other sections stay untouched.

For advice alone, say **“Review only. Do not rewrite.”** [Consistency review](references/manuscript-consistency.md) and [style analysis](references/author-style-calibration.md) are opt-in. A style analysis alone does not authorize editing or saving a profile. Edits include a second pass for unsupported additions and omissions. File changes require a separate request.

## More examples

<details>
<summary><strong>Medical English · Why measure pain and sleep repeatedly?</strong></summary>

**Before**

> In recent years, increasing attention has been paid to the relationship between pain and sleep in patients with knee osteoarthritis. A number of studies have reported that patients who experience more severe pain also report poorer sleep [1,2]. However, in most of these studies, the assessment of pain and the assessment of sleep were carried out at the same visit. Whether a change in pain precedes a change in sleep in the same patient is still unclear. The purpose of this study was to investigate this question using weekly assessments over 12 weeks.

**After**

> Patients with knee osteoarthritis who report more severe pain also report poorer sleep [1,2]. Most studies assessed pain and sleep at the same visit, leaving it unclear whether changes in pain precede changes in sleep within individuals. We examined this temporal relationship using weekly assessments over 12 weeks.

A single visit can reveal an association. Weekly assessments address a different question: which change comes first **within the same patient**? [Edit an introduction](PROMPTS.md#p09)

</details>

<details>
<summary><strong>One sentence · Who assessed the pain?</strong></summary>

> **Before**　It was found that patients in the treatment group reported less pain than patients in the control group at week 4.
>
> **After**　At week 4, patients in the treatment group reported less pain than those in the control group.

The edit drops the opening filler but keeps **reported**. The reader still knows who assessed the pain, when, and against which comparator.

</details>

<details>
<summary><strong>A full paragraph: reporting an association</strong></summary>

Fictional example for editing practice.

**Before**

> In this cohort, we observed that patients who reported more fatigue at discharge were more likely to be readmitted within 30 days. This association was still present after we made adjustments for age and baseline disease severity. Information on support at home was not collected in this study. Support at home may have influenced both the level of fatigue reported and the likelihood of readmission.

**After**

> In this cohort, patients who reported greater fatigue at discharge were more likely to be readmitted within 30 days, even after adjustment for age and baseline disease severity. Support at home may have influenced both reported fatigue and readmission risk, but we did not measure it.

**What changed:** The first sentence reports the adjusted association, retaining the discharge assessment and the 30-day window. The second explains why an unmeasured factor matters without treating it as an established cause.

See the [Chinese landing page](README.md) for three more full paragraphs on TCM theory, herbal formula composition and experimental interpretation.

</details>

<details>
<summary><strong>Results · Keep the comparator visible</strong></summary>

**Before**

> At the time of the 8-week follow-up, there was a decrease in mean fatigue scores in both the rehabilitation group and the usual care group compared with baseline. After adjustment for baseline fatigue, the mean fatigue score in the rehabilitation group was lower than that in the usual care group by 2.4 points (95% CI 0.6 to 4.2; P = 0.009). With respect to the number of days missed from work during the 8 weeks, there was no statistically significant difference between the two groups (P = 0.31).

**After**

> Mean fatigue scores fell from baseline to week 8 in both groups. After adjustment for baseline fatigue, the mean score at that visit was 2.4 points lower in the rehabilitation group than in the usual care group (95% CI 0.6 to 4.2; P = 0.009). The number of workdays missed over the 8 weeks did not differ significantly between groups (P = 0.31).

**Why** · The adjusted estimate compares groups at week 8. It does not measure a difference in the amount of improvement. The time window and the null finding on work absence remain explicit.

</details>

<details>
<summary><strong>Integrative pharmacology · Match the verb to the evidence</strong></summary>

**Before**

> An analysis of plasma samples collected 2 h after oral administration of the herbal extract to rats was conducted, and compound X was detected. According to the results of the network analysis, receptor Y was identified as a potential target of compound X. In a separate experiment in mice, administration of the extract resulted in a reduction in the time spent awake relative to vehicle. Binding of compound X to receptor Y was not examined in this study.

**After**

> Compound X was detected in rat plasma 2 h after oral administration of the herbal extract. Network analysis identified receptor Y as a candidate target of compound X. In a separate experiment, mice given the extract spent less time awake than vehicle-treated mice. We did not test whether compound X binds to receptor Y.

**Why** · The administered extract and detected compound are distinct. Each sentence names its evidence source. No claim about brain exposure or receptor activation follows from these observations.

</details>

<details>
<summary><strong>What changes between Results and Discussion?</strong></summary>

In this fictional study, the authors use an animal model of delayed gastric emptying. The introduction explains that the formula is intended to strengthen the spleen and harmonize the stomach in traditional Chinese medicine (TCM).

**Results:** The gastric emptying rate was higher in the treatment group than in the model group.

**Discussion:** In TCM, the stomach is said to function harmoniously when stomach qi descends. The higher gastric emptying rate in the treatment group is consistent with the traditional rationale for using this formula to support that function.

The first passage reports a comparison. The second relates it to the reason for choosing the formula. Neither claims that a molecular mechanism was established or that patients benefited.

</details>

[Synthesis across paragraphs](examples/multi-study-synthesis.md) · [TCM terminology](references/tcm-terminology.md) · [Chinese TCM theory](examples/chinese-tcm-examples.md) · [Experimental reporting](examples/chinese-experimental-examples.md) · [Integrative discussion](examples/integrated-medicine-examples.md) · [Medical English](examples/english-medical-examples.md)

These are teaching examples, not study records. Explore the [26 modules](SKILL.md), including [citation selection](references/citation-guidelines.md) and [calibrating evidence](references/evidence-calibration.md). Recent evidence is preferred when equally relevant; original methods, foundational studies and classical sources retain their place.

## Pick a task

- **Polish a draft:** [Light copyedit](PROMPTS.md#p01) · [Chinese prose](PROMPTS.md#p02) · [Medical English](PROMPTS.md#p03) · [Introduction](PROMPTS.md#p09)
- **Report a study:** [Methods](PROMPTS.md#p10) · [Clinical results](PROMPTS.md#p11) · [Animal studies](PROMPTS.md#p12) · [Discussion](PROMPTS.md#p14)
- **Write about TCM:** [Pathogenesis](PROMPTS.md#p05) · [Herbal pairings](PROMPTS.md#p06) · [Clinical traditions](PROMPTS.md#p07) · [Integrative research](PROMPTS.md#p08) · [Network pharmacology](PROMPTS.md#p13)
- **Synthesize evidence:** [Within a paragraph](PROMPTS.md#p15) · [Across a thesis section](PROMPTS.md#p16)
- **Review before editing:** [Compare drafts](PROMPTS.md#p04) · [Check bilingual abstracts](PROMPTS.md#p17) · [Check an entire manuscript](PROMPTS.md#p18) · [Learn from revisions](PROMPTS.md#p19)
- **After peer review:** [Edit a point-by-point response](PROMPTS.md#p20)
- **Translation and evidence:** [Translate or check TCM prose](PROMPTS.md#p21) · [Revise with supplied sources](PROMPTS.md#p22) · [Terminology and translation examples](references/tcm-translation.md)
- **Chinese to English**: [Medical paper](PROMPTS.md#p23) · [TCM and author queries](PROMPTS.md#p24) · [Review without rewriting](PROMPTS.md#p25) · [Translation checks](benchmark/translation.md)

See the [translation workflow](references/medical-chinese-to-english.md) and [author queries](references/tcm-translation-review.md). Word comments require permission and a separate file editor.

## Checker

Local rules flag some Chinese ingredient roles, therapeutic priorities, conditional additions, phases and frequency qualifiers. Use them for same-language review, not to certify translation equivalence.

The optional script compares text in **two files**. For discrepancies between the abstract and tables in **one manuscript**, use the [consistency review prompt](PROMPTS.md#p18).

**Locate changes:** `python scripts/verify_revision.py before.txt after.txt --explain` optionally includes excerpts; keep reports private. Numbers refer to extracted lines or DOCX paragraph order, not pages. Unaligned blocks may appear together. Local cues do not contribute to global counts. Recognized markup such as revisions, comments, images or equations generates a separate coverage warning and exit 1 even with identical extracted text.

Checks include selected population, timing, group assignments, causal order, qualifiers, composite endpoints and unchanged claims reassigned to other citations. Typical P-value spacing is ignored; simple equivalent mass conversions, trailing percentage zeros and a narrow class of reversed but equivalent comparisons can receive INFO when isolated. Complex edits, number words, cross-row bindings and paraphrased references still require manual verification.

**Live checker example · A change of three points or a final score of three?** These are fictional inputs. The output below comes from the bundled script.

> **Source**　Thirty participants received drug A. Mean pain scores fell by 3 points (P = 0.01).
>
> **Faulty edit**　Thirty participants received drug A. Mean pain scores fell to 3 points (P = 0.10).

The edit changes the size of the decrease to a final score and changes the P value. The latter triggers both a numerical and a statistical flag. Three high-priority flags describe two changes.

<details>
<summary><strong>Show the exact checker output</strong></summary>

```console
[HIGH] change by/to {('by', '3'): 1} {('to', '3'): 1}
[HIGH] numbers {'0.01': 1} {'0.10': 1}
[HIGH] statistics {'P=0.01': 1} {'P=0.10': 1}
[INFO] anchor sequence review claim and value pairing
All levels: HIGH: 3 | REVIEW: 0 | INFO: 1
Flag groups: 4 | Manual evidence and context review required.
```

</details>

<details>
<summary><strong>Local commands, priorities and limitations</strong></summary>

English review flags cover a limited vocabulary for inference, summary measures, adjustment, experimental readouts, named groups and adjacent drug–dose pairs. They flag differences for inspection, not proven errors. Valid paraphrases or reordered clauses can trigger a review. Pronouns, complex regimens, table layouts and cross-sentence assignments may evade detection.

Optional: Python 3.9+ standard library. Run from the skill directory on trusted local files. Replace filenames with your own. For the second command, create a UTF-8 text file with one protected term, formula or reference per line.

```sh
python scripts/verify_revision.py original.docx edited.docx
python scripts/verify_revision.py original.docx edited.docx --keep terms.txt
python scripts/verify_revision.py original.docx edited.docx --mode synthesis
```

Strict mode is the default. Use the third command only for authorized citation regrouping. Synthesis mode expands numeric bracket references and simple `\cite{key}` forms, compares identifier sets and flags some nearby label changes. It relaxes some word-count checks. Use it only where bracketed integers are citations; arrays or integer intervals may be mistaken for sources. Check the original numbers, author–year references and attribution manually. Run both modes if uncertain.

**Priorities**: `HIGH` for possible changes to numerical findings, drug–dose pairings, endpoint priority, directions or significance; `REVIEW` for context, attribution and interpretation; `INFO` for possible wording or order changes. These are review priorities, not diagnoses. The checker recognizes some dose-first phrases, by/to contrasts, direct drug comparisons and primary/secondary endpoints. Complex constructions still need manual review. Add `--min-level REVIEW` or `--min-level HIGH` to filter the display. Counts and exit status always include hidden flags.

Supported: UTF-8 text, Markdown and unencrypted DOCX. Exit `0` means no differences flagged, `1` means review the flags, `2` indicates invalid arguments or empty input, and `3` indicates an input read failure. Read redirected CLI output as UTF-8. No files are edited. Output may contain confidential excerpts. Run the optional tests with `python -B -m unittest discover -s tests -v`.

This is a text check. It cannot establish that values belong to the right groups. DOCX extraction covers body and table text, not the rendered revision view. Inspect graphics, notes, field codes, equations and layout manually. The skill does not independently reproduce statistics, verify the literature or replace journal disclosure requirements.

</details>

## FAQ

**Can it keep my best sentences?** Yes. Neither a deep edit nor a restructure is permission to expand or add evidence. Request expansion separately with source material.

**Why did I get advice only?** “Review only” takes precedence. To receive both, ask for a verdict followed by an edit. File changes require an explicit request.

**How do I protect a dose?** Put the full drug–dose phrase on a separate line in the terms file. The checker can miss shared doses and table pairings. Verify them against the original record.

## Benchmarks and credits

[Bilingual benchmark: 40 exercises, blinded comparisons and scoring](benchmark/README.md) · [10 translation exercises](benchmark/translation.md)

### Acknowledgements

Our early workflow adapted [AIScientists-Dev/academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer). We drew on [Kentaro Matsui's humanizer_academic](https://github.com/matsuikentaro1/humanizer_academic) for medical English and [Siqi Chen's humanizer](https://github.com/blader/humanizer) for general editing. The guide to direct medical writing adapts [Kiterlin's anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing). We thank the authors and contributors. See Attribution for versions, scope and license notices.

[Changes](CHANGELOG.md) · [Attribution](ATTRIBUTION.md) · [MIT license](LICENSE)
