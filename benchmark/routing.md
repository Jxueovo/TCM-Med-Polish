# 动态路由试验 / Reference routing

此开发测试单独评估完整版入口激活后的读取决策，和 `run.py` 固定组合的改稿评价分开。只读本地记录，不调用模型。题目均为虚构；不可作为医学证据。

1. 读取 [36 个场景](routing-cases.json)。在独立空白会话显式激活完整 `SKILL.md`，向模型只发送该题的 `task`，不给答案、候选文件清单、文件内容或其他技能。宿主仅提供相对路径的参考文件读取能力。对照时保持用户输入、模型、工具、上下文条件一致。不要预加载。分别记录模型、版本、请求失败、读取耗时、已加载的字符数或实际 tokenizer 用量。
2. 从宿主实际读取记录导出 UTF-8 JSON，一次会话一题。`calls` 每个内层数组是一个读取轮次的相对路径；无请求为 `[]`，未运行的题直接省略。不得用预期路径或模型自述代替记录，拒绝的请求另存；中断的输出单列。下方仅为格式示例。

```json
[{"id":1,"calls":[]},{"id":5,"calls":[["references/revision-comparison.md"]]}]
```

3. 在完整包根目录运行 `python benchmark/routing.py observed.json`。对每题比较 `required`、`optional`、第一次读取数量建议 `max_initial`。`matched` 是严格路径命中，漏项、额外项、重复及初轮超预算分别列出。`untested` 不参与命中计算。记录格式异常时非零退出，路径偏离本身只报告、不会替模型执行。
4. 逐题按 `check` 人工复核交付，区分欠缺材料先提问、未执行、错路由、合理追加。第35题只有提纲，索取正文是合理分支；照实保留严格评分。预设路径不是唯一正确方法。比较文稿时移除模型和版本信息，交换顺序复评，保留首次结果。路由命中不证明润色质量；字符数不是 token、延迟或费用。

English: send only each fictional task to an isolated, explicitly activated full skill. Collect actual host reads in order, not self-reported paths. Compare observed traces against the fixture; review valid alternative routes, unanswered questions, scope and factual fidelity separately. Never supply the key to the model. The text-editing benchmark preloads guides and cannot test dynamic selection.
