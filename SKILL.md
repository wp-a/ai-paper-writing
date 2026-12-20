---
name: ai-paper-writing
description: >-
  Use when developing or revising AI and machine learning research papers: paper framing, related work, ablation critique, peer review, rebuttal, author response and LaTeX preflight. 适用于五维科研叙事、论文主线、创新性判断、实验论证、图表、学术英文润色、模拟审稿、审稿回复与投稿预检。Excludes general copywriting.
---

# AI 论文写作 · 五维科研叙事

把一项工作写成读者能判断真假的主张。先确定用户要交付的内容、手头的证据和稿件语言。用用户的语言交流，保持目标稿件的语言、符号与格式。用户给出范围时，只处理该范围。信息缺口仅在会改变关键判断时询问；其余注明假设，先交付可用稿。

## 共用主线

**质疑前提 → 界定问题 → 提炼原理 → 用证据解释结果 → 说明边界与启示。** 三问起笔：任务和约束是什么？哪一步判断可能失灵？什么证据会改变判断？

讲故事时顺向写；核验时从证据倒推。只有现象就写现象，待检验的机制留作假设。五维是推理工具，不限定段落、模块、图表或实验数量。局部编辑时在相关句子里应用即可。

## 按请求选入口

无需用户指定模式。只读相关材料。混合任务沿用同一份主张与证据，交付用户要求的成品，不重复输出过程表格。

| 请求 | 处理与交付 |
|---|---|
| 选题、创新性 `idea` | 用[五维模板](assets/five-dimension-template.md)的选题句，按[论证与审稿](references/evidence-review.md)比较最接近的解释，给出有依据的贡献和最能区分它们的验证。 |
| 五维、主线、框架 `story` | 用[五维模板](assets/five-dimension-template.md)填出一句话主张、五维及关键证据缺口。只要空表时给第一节，不附范例。 |
| 撰写、重构 `write` | 按[五维模板](assets/five-dimension-template.md)贯通章节。按材料选择方法、理论、系统、资源或负结果写法。需迁移实例时看[跨领域拆解](references/transfer.md)。返回稿件。 |
| 润色、翻译、压缩 `polish` | 直接给替换文本；保留数值、方向、限定词、引用、公式和 LaTeX 命令。消除空话，保留合理的不确定性。仅当允许时另注实质歧义；不启动整稿审计。 |
| 图表 `figure` | 用[图表与段落](references/presentation.md)把一个研究问题落实到比较、图形和图注。 |
| 模拟审稿 `review` | 按[论证与审稿](references/evidence-review.md)报告影响结论的具体位置、异议、依据、最小修正。审阅时默认不改原稿。 |
| 作者回复 `rebuttal` | 用[逐条回应](references/evidence-review.md#作者回复)从作者视角回应真实评语，保留编号，定位证据，核对字数和承诺。 |
| 投稿检查 `preflight` | 按[预检说明](references/preflight.md)核实当届规则，运行机械检查，另报人工复核项。 |

## 证据底线

- 区分给定材料、独立核验、推断、拟做实验。示例只借结构。缺失结果不补数，不把拟做写成已做；正文需要时缩小论断，将待补项移到稿外。
- 改写前核对基线、单位、数据划分、预算、运行次数和误差定义。多因素同变只报告组合差异；“首次”“最优”“显著”“零开销”各需相应证据。
- 判断新颖性、增补相关工作或核验引文时，按[文献核验](references/evidence-review.md#文献核验)查原文；可选用 `nature-academic-search`，无此工具仍能独立使用。局部润色不自动检索。勿虚构引用、标识符或 BibTeX。
- 完稿前从标题和摘要逐项回查图表、证明或可追溯记录，连同反例与范围一起核对。只声明实际做过的检查。
