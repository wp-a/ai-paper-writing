# AI Paper Writing · 五维科研叙事

**把一项 AI / 机器学习研究写成读者能判断真假的主张 —— 贯通选题论证、五维构思、全稿撰写、局部润色、图表设计、模拟审稿、Author Response (Rebuttal) 与 LaTeX 双盲投稿预检的 Agent Skill**

[![CI](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml/badge.svg)](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/github/license/wp-a/ai-paper-writing.svg)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/wp-a/ai-paper-writing?style=social)](https://github.com/wp-a/ai-paper-writing/stargazers)

**简体中文** · [English](README.en.md) · [五维通用模板](assets/five-dimension-template.md) · [快速安装](#快速安装) · [八大工作模式](#八大工作模式自动路由) · [LaTeX 投稿预检](#latex-双盲与机械投稿预检) · [科研检索联动](#科研全流程联动生态可选)

---

## 核心理念：五维科研叙事体系

写论文不是堆砌模块术语或把局部观察包装成通用突破，而是围绕**“读完这篇论文，读者会改变哪个判断？哪条证据让他们改变判断？”**建立可证伪的证据链：

| 维度 | 核心动作 | 必须回答的问题 |
|---|---|---|
| **① 从改进到质疑** | 挑战隐含前提 | 现有做法在什么条件下默认什么推断成立？哪条现象让它值得重查？ |
| **② 从方法到问题** | 让科学问题做主角 | 这个前提失灵会具体影响谁的什么决策？如何在现实约束下检验或解决矛盾？ |
| **③ 从应用到原理** | 提炼可迁移规律 | 换个数据集仍值得检验的关系是什么？删除这一设计后，哪个问题会重新出现？ |
| **④ 从结果到解释** | 竞争性解释对决 | 哪项受控比较能区分本解释 $H$ 与最强替代解释 $H'$？出现什么反证就撤回主张？ |
| **⑤ 从孤岛到连接** | 界定适用边界与行动 | 已支持、已见失败、尚未测试的范围各在哪里？读者下一步该改哪一步决策？ |

> **一句话主线检验**：如果拿掉方法名、缩写、修饰词和最高分，仍然能说清楚读者学到了什么新判断，这条论文主线才具备独立学术价值。
>
> - **顺向成稿**：① 质疑前提 → ② 界定问题 → ③ 提炼原理 → ④ 用证据区分解释 → ⑤ 说明边界与启示
> - **逆向核验**（交稿前自检）：从结论最强的一句按 **⑤ → ④ → ③ → ② → ①** 逐级回溯证据位置；任一环无法对齐，缩小主张或补充对照。

完整填空框架、英文摘要句架、跨章节展开指南与教学拆解见 **[五维科研叙事通用模板](assets/five-dimension-template.md)**。

---

## 为什么需要专门的科研写作 Skill？

| 常见科研写作翻车点 | 普通大模型直出提示词 | `ai-paper-writing` 的约束机制 |
|---|---|---|
| **过度声称（Overclaiming）** | 把单次观察或指标相关性直接润色成“证明了内部因果机制” | 内置**[证据动词分级表](references/evidence-review.md#证据能承担哪些动词)**，按证据类型严格区分 `observed` / `consistent with` / `favors H over H'` |
| **混淆消融（Confounded Ablation）** | 同时改模型、数据量与训练预算，却把收益全归因于新模块 | 强制列出**竞争性解释 $H'$**（算力/上下文/数据规模），未拆开的组合改动只允许报告联合差异 |
| **局部润色串台啰嗦** | 只想改一段英文语法，结果输出几千字大纲表格，还篡改数值符号 | **37 行精简主入口按需加载**：局部 `polish` 直接给替换文本，严格保护数值、量词、引用与 LaTeX 命令 |
| **引文失真与双盲泄密** | 凭记忆编造 BibTeX，或双盲审稿 PDF 残留作者元数据与实名代码链接 | 三层**[文献核验规程](references/evidence-review.md#文献核验)**（可选联动 `nature-academic-search` 排查假 DOI 与撤稿）+ 本地 **`paper_preflight.py`** 扫描双盲实名链接 |

覆盖研究类型：**方法与系统、理论证明、数据集与评测基准、跨领域泛化（视觉 / 推荐 / 大模型 / 多模态）以及复现与负结果论文**。

---

## 八大工作模式（自动路由）

无需手动指定模式名称，直接用自然语言描述需求，Skill 会按需只加载对应参考模块：

| 场景 | 触发意图 | 处理方式与核心交付物 | 参考模块 |
|---|---|---|---|
| **选题与创新性审查** | `idea` | 剥离包装词，对比最接近工作与最强简单方案，给出有依据的增量与决定性区分实验 | [evidence-review.md](references/evidence-review.md) |
| **五维主线与大纲** | `story` | 产出一句话最强可支撑主张、五维展开表及当前关键证据缺口 | [five-dimension-template.md](assets/five-dimension-template.md) |
| **整稿撰写与重构** | `write` | 按贡献类型（方法/理论/数据/负结果）贯通标题、摘要、引言、方法、实验与结论 | [transfer.md](references/transfer.md) |
| **润色、翻译与压缩** | `polish` | 直接返回可替换文本；保留数值、方向、限定词、LaTeX 宏与合理不确定性，不启动整稿审计 | [SKILL.md](SKILL.md) |
| **图表与结果段落** | `figure` | 先选读者要比较的对象再选图型，统一结果段落、误差定义、表格口径与独立图注 | [presentation.md](references/presentation.md) |
| **模拟审稿** | `review` | 从 ICML / NeurIPS 审稿视角按影响程度定位异议、受影响结论及最小修正方案（默认不改原稿） | [evidence-review.md](references/evidence-review.md) |
| **作者回复（Rebuttal）** | `rebuttal` | 保留审稿人编号，内部映射质疑所属维度，用原稿定位或最小补充对照精准回应，严控字数与承诺边界 | [evidence-review.md#作者回复](references/evidence-review.md#作者回复) |
| **LaTeX 投稿预检** | `preflight` | 核实目标会议当届规则，运行 `paper_preflight.py` 机械与双盲检查，并单列人工与外部文献核验项 | [preflight.md](references/preflight.md) |

---

## 快速安装

兼容 **Codex CLI / Desktop**、**Claude Code**、**Antigravity**、**Cursor** 等支持 `SKILL.md` 规范的 AI 客户端。

### 方式一：通过 `skills` CLI 一键安装

```bash
npx skills add wp-a/ai-paper-writing
```

### 方式二：克隆安装到全局 Skills 目录

```bash
# 跨客户端通用目录（Codex / Antigravity 等自动识别）
git clone https://github.com/wp-a/ai-paper-writing.git ~/.agents/skills/ai-paper-writing

# 或安装到 Claude Code 个人技能目录
git clone https://github.com/wp-a/ai-paper-writing.git ~/.claude/skills/ai-paper-writing
```

### 常用唤醒示例

**1. 从代码与实验记录提炼论文主线：**
```text
使用 $ai-paper-writing，基于我的代码和实验结果，按照五维科研叙事重新审视这篇论文。
先提炼核心科学问题，拿掉方法名判断真实创新性，指出最有竞争力的替代解释，
最后给出完整论文结构与最需要补充的一项区分性实验。
```

**2. 撰写顶会 Rebuttal / Author Response：**
```text
使用 $ai-paper-writing，根据我们的论文原稿和下面三位审稿人的评语起草 Author Response：
保留 R1-Q1 等编号，区分已有表内证据能直接澄清的误解与需要缩小主张的合理质疑，不虚构未完成的实验。
```

---

## LaTeX 双盲与机械投稿预检

内置 [`scripts/paper_preflight.py`](scripts/paper_preflight.py)（要求 Python 3.9+ 与 Poppler `pdfinfo` / `pdffonts` / `pdftotext`），**绝不执行任意 TeX 编译或修改原稿**，对已构建的 LaTeX 工程执行静态与 PDF 产物审计：

```bash
python3 scripts/paper_preflight.py audit \
  --paper-dir /path/to/paper \
  --tex main.tex \
  --pdf main.pdf \
  --stage review \
  --page-scope body \
  --max-pages 9 \
  --output /path/to/paper/preflight.json
```

检查项涵盖：
- **源码与题录完整性**：递归扫描 `\input` / `\include`（防目录越界与循环引用）、支持含嵌套数学公式的 `\section` 标题解析、拦截未消解 `TODO/FIXME/\todo`、核对未定义/重复/缺年份的 BibTeX 引用键。
- **构建产物一致性**：比对 `.tex`/`.bib` 与 `.pdf`/`.log` 修改时间戳（防未重编旧稿）、解析 LaTeX Error 与 `Overfull \hbox`、检查正文/总页数上限、拦截未嵌入字体并提示 Type 3 字体。
- **双盲匿名防泄密（`--stage review`）**：检查 PDF `Author` 元数据、致谢与基金号残留、自定义敏感词（`--extra-blind-terms`），并同时通过 `pdftotext` 与 `pdfinfo -url` 扫描正文及底层隐藏超链接注释中的 **GitHub / Hugging Face** 地址（报告仅记录页码与域名，避免预检 JSON 二次泄密）。

---

## 科研全流程联动生态（可选）

`ai-paper-writing` 无任何强制外部服务依赖，可 100% 独立运行；若需打通“真实文献检索 + 防幻觉引用审计”，可搭配同系列开源工具：

- 🔎 **[Academic Paper Search (`wp-a/nature-academic-search`)](https://github.com/wp-a/nature-academic-search)**：跨 CrossRef、PubMed/MeSH、arXiv、OpenAlex、Europe PMC、Semantic Scholar、ClinicalTrials.gov 七大权威源检索，支持逐字段防幻觉核验、**Crossref Retraction Watch / PubMed 撤稿论文红牌拦截**与 Zotero / Overleaf (`.bib` / `.ris`) 导出。安装后，`ai-paper-writing` 在做选题近邻对比、增补 Related Work 与投稿引文审校时可无缝调用。
- 🚀 **配套科研模型服务（可选）：[WPIRONMAN AI 中转](https://api.wpironman.top) · [WPIRONMAN Chat 在线工作台](https://chat.wpironman.top)**：在 Codex / Claude Code / Cursor 中统一接入主流前沿推理与长上下文大模型，适合长篇论文重构、模拟审稿与多轮 Rebuttal 打磨。

---

## 目录结构与设计参考

```text
ai-paper-writing/
├── SKILL.md                           # 37 行高密度主路由与证据底线
├── agents/
│   └── openai.yaml                    # 客户端展示元数据与默认唤醒词
├── assets/
│   └── five-dimension-template.md     # 五维科研叙事通用填空模板、英文句架与完整拆解示范
├── references/
│   ├── evidence-review.md             # 创新性剥离、三层文献核验、证据动词分级、模拟审稿与作者回复
│   ├── presentation.md                # 结果段落组织、问题驱动选图、图注公式与表格规范
│   ├── transfer.md                    # 跨领域五维迁移实例（推荐评测、视觉泛化、多模态、理论与负结果）
│   └── preflight.md                   # LaTeX 投稿预检规程与人工复核边界
└── scripts/
    └── paper_preflight.py             # 零编译副作用的 LaTeX / BibTeX / PDF 双盲与版式预检脚本
```

方法论融合参考：[CARS 引言模型](https://owl.purdue.edu/owl/graduate_writing/introduction_to_writing/documents/drafting-your-document/creating-a-research-space.pdf)、[PLOS 科研论文十条结构原则](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005619)、[MIT Comm Lab 摘要指南](https://mitcommlab.mit.edu/broad/commkit/journal-article-abstract/)、[NeurIPS 审稿指南与论文清单](https://neurips.cc/Conferences/2026/ReviewerGuidelines) 及 [ICML 审稿标准](https://icml.cc/Conferences/2026/ReviewerInstructions)。

## License

[MIT License](LICENSE) © 2026 [wp-a](https://github.com/wp-a)
