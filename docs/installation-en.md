# Installation and first use

[Home](../README.en.md) · [中文](installation-zh.md) · [25 bilingual prompts](../PROMPTS.md)

**In a chat app, attach one Markdown file. In an Agent Skills project, copy one complete folder.** Choose one route. Ordinary editing and translation require an AI assistant, not Python.

Start with the fictional examples below. Share only authorized, de-identified material. A local project does not guarantee local model processing. Check institutional privacy rules and journal disclosure policies.

<a id="chat"></a>
## 1. Attach one file in chat

For ChatGPT, Claude web chat, DeepSeek, Doubao, Kimi or Qwen, use the following method if the current account and interface can read the file. This provides context for a conversation, not a permanent installation.

1. For short passages start with [Lite](../portable/TCM-Med-Polish-Lite.md). For specialist tasks choose [TCM theory](../portable/TCM-Med-Polish-中医理论版.md) for pathogenesis and formulas, [medical studies](../portable/TCM-Med-Polish-医学实验版.md) for clinical, animal and consistency checks, [English](../portable/TCM-Med-Polish-English.md) for medical English and section editing, or [integrative writing](../portable/TCM-Med-Polish-中西医结合版.md) for traditional concepts alongside experimental findings. All four cover translation and author queries. English refers to the target prose; the guides include Chinese instructions.
2. On GitHub use **Download raw file**. With a ZIP, extract it and select a `.md` file in `portable/`. Do not save the rendered web page or upload the entire archive as a prompt.
3. Attach the file in a fresh conversation and ask:

   > Read the attached guide. Report its title and version from the first line, then summarize one instruction from “Final review” near the end. If text is missing, tell me which part.

   Compare the answer with your copy. This can reveal truncation, not prove compliance. Without file support, paste the task boundaries, relevant section and final review together. Specify that only the pasted subset applies. Work in sections when space is limited. Provide the guide again in a new conversation.
4. Try a [sample](#try) or choose a [prompt](../PROMPTS.md), then paste the source passage. A prompt alone does not load the guide. Portable files cannot run the checker or annotate Word files.

<a id="full"></a>
## 2. Install the complete folder

Extract the full package. If you downloaded a repository, locate the `tcm-med-polish` folder directly containing `SKILL.md`, `references/` and `scripts/`. Copy the whole folder, not just the entry file. The paths below start at your trusted project root. Create missing parent folders. Dot directories may be hidden. Use one location to avoid duplicate discovery.

### Pi

Check `.pi/skills/tcm-med-polish/SKILL.md`. In the interactive Pi terminal for this project, run `/reload`, then `/skill:tcm-med-polish` followed by the request. If the command is absent, check project trust and skill command settings. Run `/reload` in Pi, not in an external chat. [Pi documentation](https://pi.dev/docs/latest/skills)

### Claude Code

Check `.claude/skills/tcm-med-polish/SKILL.md`. Look in `/skills` in the project session. Invoke `/tcm-med-polish` with the request. If absent, reopen the session and check for a personal skill of the same name. [Claude Code documentation](https://code.claude.com/docs/en/skills)

### Codex CLI and IDE extension

Check `.agents/skills/tcm-med-polish/SKILL.md`. Within the repository use `/skills`, or type `$` and select `$tcm-med-polish`. Add your task. If changes are missing, restart the client. [Codex documentation](https://developers.openai.com/codex/skills/)

### Cursor project agent chat

Check `.cursor/skills/tcm-med-polish/SKILL.md`. In the project agent chat type `/`, search for `tcm-med-polish` and choose it before entering the task. Check your version’s support for this directory if the name is missing. [Agent Skills documentation](https://cursor.com/docs/context/skills)

Pi discovery was checked with an extracted copy. The other project paths and commands follow platform documentation; individual clients and web apps have not all been tested. Copying a folder does not execute any scripts.

<a id="try"></a>
## 3. Try two fictional examples

After invoking the skill or attaching a guide, send one request at a time:

- **Language**: `Fix subject–verb agreement only. Return the sentence: Both estimates was lower than expected.` Expect `Both estimates were lower than expected.`
- **Meaning**: `Review only. Chinese: 治疗以养血为主，辅以理气。 English: Treatment focused on regulating qi, with nourishing blood as a secondary aim.` Expect the assistant to identify the reversal of primary and supporting treatments. If it only edits grammar, specify a [translation audit](../PROMPTS.md#p25).

For optional same-language checks, use the complete package, Python 3.9+ and the [checker instructions](../README.en.md#checker) from the folder containing `SKILL.md`. Review flags manually. The checker cannot certify cross-language equivalence.

## 4. Troubleshooting and updates

- **Missing skill**: rule out `SKILL.md.txt` or a nested `tcm-med-polish/tcm-med-polish/`. Check the discovered path and version in `SKILL.md`. Avoid duplicate copies.
- **Update**: back up the old folder outside discovery paths. Copy in the new folder, reload and try the samples. Never merge files across versions.
- **Roll back or uninstall**: move the installed folder outside the search paths, restore a backup if needed and reload. For chat, start a new conversation with the preferred file. Keep drafts and personal glossaries outside the installation.
