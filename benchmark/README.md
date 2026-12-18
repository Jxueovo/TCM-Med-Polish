# TCM-Med-Polish Benchmark · 中英文医学论文配对盲评

[中文题库](chinese/test-passages.md) · [中文评分](chinese/evaluation-rubric.md) · [English passages](english/test-passages.md) · [English rubric](english/evaluation-rubric.md) · [方法与报告 / Protocol](evaluation-method.md) · [English quick start](#english)

同一模型、同一段原文、同一条用户指令。比较未加载技能（A）与预置公开技能及相关模块（B）的输出。适合检查一次修改对哪类文章有帮助，或定位哪类科学信息最容易在改写中丢失。

**全部 40 题均为原创模拟编辑材料。** 题中的数据、病例、引文和研究结论不能用于诊疗、研究或论文举证。两种语言分别评估。这是公开练习集，已用于早期版本的内部开发，不能当作未见过的独立验证集。包内没有标准改稿、模型排名或既往评委答案。

**另测路由**：[36 道按需读取场景与记录核查](routing.md)。本页的固定模块对照不检验自动选读。 / [Routing traces](routing.md) are scored separately from preloaded editing tasks.

## 先试一题，不用代码

1. 打开[中文题库](chinese/test-passages.md)第 15 题或[英文题库](english/test-passages.md)第 07 题。复制对应指令和原文，不附标题、其他题目或评分标准。
2. 同一模型开两个空白对话，分别关闭、启用技能，其他设置一致。各保留第一份完整输出，不挑稿。如果无法控制系统提示或历史记录，记作体验测试。
3. 请另一人随机安排版本顺序。评委只看原文、两版和对应评分标准；换位后再评一次。检查数字、阴性结果、比较对象、时点和引文归属。单题只能用来练习，不能推断总体增益。

## 完整测试：每种语言 20 题

下载**完整公开项目**。为保护私人资料，`init` 遇到含私人目录的增强版会停止；请切换至纯公开版。在含 `SKILL.md` 的目录中使用 Python 3.9+，无需安装依赖。下方命令同时适用于 Windows 与 macOS/Linux；如有需要，将 `python` 换成 `py -3` 或 `python3`。脚本离线运行，不调用模型、不收集凭据、不上传文字。**生成改稿和给分需要你另行安排。**

### 1 · 准备输入

```sh
python benchmark/run.py init zh ../trial-zh
```

英文另建目录：`python benchmark/run.py init en ../trial-en`。生成的目录请保留在仓库外。每次实验使用新目录，程序拒绝覆盖既有运行。

- 两组使用相同的 `tasks/01.txt` 作为用户消息。A 的系统消息用 `system-A.txt`，B 用 `system-B/01.txt`。按相同方法处理 02–20 题。每个请求独立，无对话记忆、其他技能、联网或工具。
- 分别保存首份完整改稿至 `A/01.txt`、`B/01.txt`，依题号放满两组各 20 个文件。只放正文，使用 UTF-8。不要附带模型名、版本名、说明或评分。保留原始响应供组织者核对，勿向评委展示。
- `manifest.json` 记录题目、系统输入摘要和模块顺序。另填[实验记录](evaluation-method.md#record)，写明模型版本、设置、失败次数和独立评委来源。

### 2 · 制作匿名评审包

```sh
python benchmark/run.py blind ../trial-zh
```

检查每个文件是否确为对应改稿。脚本按题型平衡顺序，每轮每组各有 10 题排在前面，第二轮逐题对调。**一次只给评委一个文件夹**：先给 `blind/round1/`，回收评分后用新会话或间隔复评 `blind/round2/`。两轮均含 20 份题面、评分规则和空白 CSV。不要发送整个 `blind/`、`organizer.json`、生成输入、输出目录或种子。

### 3 · 汇总两轮评分

每位评委复制自己的两份 `scores.csv`，第一位分别另存为 `../trial-zh/j1-1.csv` 和 `../trial-zh/j1-2.csv`。使用逗号分隔的 UTF-8 CSV，保留前三列，六维逐格填写，不手填总分。核对评语与分项，未评不要填零。

```sh
python benchmark/run.py score ../trial-zh ../trial-zh/j1-1.csv ../trial-zh/j1-2.csv --out ../trial-zh/report.json
```

同类评委可继续按“评委 2 第一轮、第二轮”追加文件对。人工与 AI 分开汇总。缺题、重复、轮次错误、超出上限或有空白字段时，工具停止并提示。每个报告用新文件名。

查看 `all` 里的 `delta_B_minus_A`、`descriptive_t95`、`item_wins`、`preferences` 和 `by_category`。正差值表示 B 平均分更高。`by_judge` 按输入顺序列出每位评委的结果。无论有几位评委，完整单语分析的样本单位都是 **20 道原题**。

<a id="english"></a>
## English quick start

Compare one model with a neutral system message (A) against that same model with the public skill and predefined modules (B). The two sets contain 20 original synthetic passages each, not clinical evidence. They have been used for development; use fresh held-out material to assess generalization. No answer key for preferred prose or historical ratings is included.

**Without code:** open the [English set](english/test-passages.md), choose one prompt and passage, generate both edits in isolated sessions, randomize the order and supply the [rubric](english/evaluation-rubric.md) to an independent judge. Repeat in reverse order. If system context cannot be isolated, describe the result as a demonstration.

**Full offline workflow:** from the public skill directory, use standard Python 3.9+. Use a public copy without personal modules. The tool prepares inputs, blinds outputs and calculates scores. It does not run a model or grade prose. Use new directories outside the project.

```sh
python benchmark/run.py init en ../trial-en
```

Use `system-A.txt` or `system-B/01.txt` as the system message with the identical `tasks/01.txt` user message. Start fresh for every arm and item. Save only the first complete edit to `A/01.txt` or `B/01.txt` in UTF-8. Repeat through 20. Keep raw responses and settings separate. Review files for missing text or identity clues before blinding.

```sh
python benchmark/run.py blind ../trial-en
```

Send only `blind/round1/` to each judge. Collect scores, then use `blind/round2/` for the independent reversal. Never share `organizer.json`, the seed or either set of generator inputs. Keep a separate CSV for each judge and order. Preserve the first three columns. Enter scores according to the enclosed rubric. Save each CSV with UTF-8 encoding and comma delimiters.

```sh
python benchmark/run.py score ../trial-en ../trial-en/j1-1.csv ../trial-en/j1-2.csv --out ../trial-en/report.json
```

Append another two CSV files per additional judge of the same type, in round order. Analyze human and AI panels separately. The tool requires complete, distinct records and new output paths. `all` summarizes the panel and `by_judge` follows the order of CSV pairs. A positive delta favors B. The denominator is 20 passages, not the number of ratings. Read the [protocol](evaluation-method.md) for design details, report fields, missing data and limitations.

**Self-test / 离线自测**：`python -B -m unittest discover -s benchmark -p test_runner.py` uses temporary synthetic fixtures, not model performance data. [Runner](run.py) · [Tests](test_runner.py)

[独立翻译练习 / Separate translation practice](translation.md) · 不纳入既有 40 题的润色评分。Not part of the 40 editing tasks.
