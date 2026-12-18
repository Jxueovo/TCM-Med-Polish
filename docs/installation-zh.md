# 安装与第一次使用

[中文首页](../README.md) · [English](installation-en.md) · [25 组双语指令](../PROMPTS.md)

**用网页或手机聊天，选一个 `.md` 文件。用支持 Agent Skills 的项目工具，复制完整文件夹。** 两种方式选一种即可。润色、英译和对译审校需要能处理这些指令的 AI 助手，无需安装 Python。

先用下方虚构句子试用。稿件只提供经授权、已去标识的部分。即使文件保存在本地，所用助手仍可能将内容发送至远程模型。请遵循机构、作者和期刊对材料使用与 AI 披露的要求。

<a id="chat"></a>
## 1. 聊天版：上传一个文件

适合 ChatGPT、Claude 网页对话、DeepSeek、豆包、Kimi、千问等。附件支持取决于产品版本和账号；此处介绍对话用法，不是给账号永久安装插件。

1. 短段落先选 [Lite](../portable/TCM-Med-Polish-Lite.md)。需要专业规则时，改选以下一份：[中医理论](../portable/TCM-Med-Polish-中医理论版.md)侧重病机、医家和方义；[医学实验](../portable/TCM-Med-Polish-医学实验版.md)侧重临床、动物研究及全文一致性；[English](../portable/TCM-Med-Polish-English.md)侧重英文行文与章节；[中西医结合](../portable/TCM-Med-Polish-中西医结合版.md)适合理论与现代机制同段论述。四份均有英译及作者核对规则。English 指目标稿件语言，指南含中文。
2. 在 GitHub 的文件页选择 **Download raw file**（下载原始文件）；已下载完整包或便携合集则先解压，从 `portable/` 取出 `.md`。不要另存网页，也不要把整个 ZIP 当作指令上传。
3. 在新对话中添加该文件，发送：

   > 请先读我上传的指南。告诉我文件第一行的名称和版本，并概括末尾“交付复核”中的一项要求。若无法读取完整内容，请说明缺少哪部分。

   用本地文件核对回复。这能帮助发现截断，不能证明模型逐条执行。没有附件按钮时，可从文件复制“判断意图”、本任务的专题和“交付复核”到同一对话，注明只使用所贴内容。超出上下文就分段处理。新会话请重新提供指南。
4. 粘贴[试用题](#try)或从[提示词库](../PROMPTS.md)选择一种语言，再另起一行贴原文。只复制一条提示词不会加载整套规则。便携版不能执行本地脚本，也不能自动生成 Word 批注。

<a id="full"></a>
## 2. 完整版：复制一个文件夹

解压完整包。若下载的是整个代码仓库，先找到**直接含有** `SKILL.md`、`references/`、`scripts/` 的 `tcm-med-polish` 文件夹。只复制这个文件夹，不单独复制 `SKILL.md`。以下路径相对你打开的受信任项目根目录。用文件管理器创建缺少的父目录；名称以点开头的目录可能被隐藏。只选一个位置，避免同一工具发现多个副本。

### Pi

- 核对 `.pi/skills/tcm-med-polish/SKILL.md`。在该项目的 Pi 交互终端输入 `/reload`，然后使用 `/skill:tcm-med-polish`，后接任务。
- 若没有命令，检查项目是否受信任、技能命令是否启用。不要把 `/reload` 发给聊天机器人。[Pi 文档](https://pi.dev/docs/latest/skills)

### Claude Code

- 核对 `.claude/skills/tcm-med-polish/SKILL.md`。在项目会话中用 `/skills` 查看，输入 `/tcm-med-polish` 后接任务。未出现时重新打开项目会话，并检查是否有同名个人技能。[Claude Code 文档](https://code.claude.com/docs/en/skills)

### Codex CLI 与 IDE 扩展

- 核对 `.agents/skills/tcm-med-polish/SKILL.md`。在仓库内使用 `/skills`，或输入 `$` 选择 `$tcm-med-polish` 后接任务。更改未显示时重启客户端。[Codex 文档](https://developers.openai.com/codex/skills/)

### Cursor 项目中的 Agent 对话

- 核对 `.cursor/skills/tcm-med-polish/SKILL.md`。打开该项目，在 Agent 对话中输入 `/`，搜索并选择 `tcm-med-polish` 再输入任务。不同版本的界面可能不同；若找不到，先确认当前客户端支持该目录。[Agent Skills 文档](https://cursor.com/docs/context/skills)

以上说明面向项目目录。Pi 已用解压副本测试发现与加载；其余路径与调用方式参照官方说明，未对各客户端或网页端逐一实测。将文件夹放入项目不代表脚本会自动执行。

<a id="try"></a>
## 3. 用两句话自检

先调用技能或附上指南，再单独发送一题。以下均是虚构示例：

- **语言**：`仅修正主谓一致，直接返回原语言正文：Both estimates was lower than expected.` 预期：`Both estimates were lower than expected.`
- **语义**：`只审译，不改全文。原文：治疗以养血为主，辅以理气。现译：Treatment focused on regulating qi, with nourishing blood as a secondary aim.` 预期：指出养血与理气的主次被颠倒。若只改语法，请重新指定[对译审校](../PROMPTS.md#p25)。

想试脚本？请用完整包和 Python 3.9+，在含 `SKILL.md` 的目录按[本地核对说明](../README.md#checker)操作。脚本比较同语种文本，不能认证翻译等价；风险提示需要人工判断。

## 4. 更新、排错与移除

- **未发现技能**：检查文件名是否被保存为 `SKILL.md.txt`，有无 `tcm-med-polish/tcm-med-polish/` 双层目录。核对工具显示的来源路径和 `SKILL.md` 的版本。不要同时安装项目版与另一份同名副本。
- **更新**：先将旧目录完整备份到技能扫描路径之外，再放入新目录，重新加载并用试用题验证。不要将不同版本的文件夹合并。
- **回退与移除**：将该目录移出技能路径，按需放回旧版并重新加载。聊天版在新对话使用另一份指南即可。稿件、个人术语表和自定义材料请独立存放。
