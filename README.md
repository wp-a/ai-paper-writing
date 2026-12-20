# AI Paper Writing · 五维科研叙事

**不是帮你“堆砌高级词汇”的润色模板，而是把一份代码与实验记录锤炼成顶会级可证伪论文的科研叙事与双盲投稿审计引擎（Agent Skill + LaTeX 预检 CLI）**

剥离包装缩写直击科学真问题 · 正面击穿竞争性解释 ($H$ vs $H'$) · 证据等级锁死英文谓词 · 审稿回复 (Rebuttal) 精准拆招 · 零编译穿透扫描 PDF 双盲泄密死角

[![CI](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml/badge.svg)](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/github/license/wp-a/ai-paper-writing.svg)](LICENSE) [![Core: 37 Lines](https://img.shields.io/badge/SKILL.md-37--line_progressive_core-2563eb)](SKILL.md) [![GitHub stars](https://img.shields.io/github/stars/wp-a/ai-paper-writing?style=social)](https://github.com/wp-a/ai-paper-writing/stargazers)

**简体中文** · [English](README.en.md) · [三大真实救命现场](#-三大真实科研救命现场before-vs-after) · [五维科研叙事体系](#-核心引擎五维科研叙事--证据动词锁) · [10 秒安装与黄金指令](#-10-秒快速安装与复制即用指令) · [八大自动路由](#-37-行按需加载架构八大工作模式) · [LaTeX 双盲预检](#-latex-双盲与机械投稿预检)

<p align="center">
  <img src="docs/assets/hero-narrative-showcase.svg" width="100%" alt="AI Paper Writing 五维科研叙事看板：从拼模块八股初稿、混淆消融、因果过度声称与双盲隐藏链接泄密，蜕变为顶会级可证伪证据链">
</p>

---

## 🔥 三大真实科研救命现场（Before vs After）

为什么很多实验结果明明不错，写出来却总被审稿人批 ***"Incremental A+B"***、***"Overclaiming"*** 或直接 **Desk Reject**？直接看同一份实验材料在普通大模型与 `ai-paper-writing` 下的真实差距：

### 现场一：同一份实验记录，从“平庸拼模块水文”蜕变为“改变领域判断的主线”

**手头材料**：在多文档问答和键值检索实验中，你发现当关键证据出现在长上下文首尾时准确率高，落在中间时准确率大幅下降。

| 对比维度 | ❌ 普通大模型润色直出（典型拒稿味） | ✅ `ai-paper-writing` 五维叙事重构（顶会立意） |
|---|---|---|
| **标题立意** | *PosGateFormer: A Novel Position-Aware Framework for Long-Context Understanding*（自造新词 + 空泛大词） | *How Does Evidence Position Inside Long Inputs Reshape Multi-Document QA and Retrieval?*（直指可检验规律） |
| **开篇切入** | “近年来大模型取得了巨大成功，但长文本理解仍然面临挑战，为此我们提出了……”（万能八股废话） | **① 质疑默认前提**：“模型窗口能塞进 128K token，是否等于它能可靠利用其中任意位置的证据？” |
| **核心论证** | “实验表明我们的方法取得了显著提升（significantly outperforms baselines），证明模型具备理解能力。” | **③④ 隔离替代解释 ($H$ vs $H'$)**：固定总长度与干扰信息仅移动证据位置，排除“文本过长导致算力退化”的干扰，锁定 U 型位置敏感性。 |
| **边界克制** | 把两类检索实验直接吹成“揭示并解决了大模型长文本理解瓶颈” | **⑤ 锁死证据边界**：“模型无法理解长文本” ➔ 降维校准为 **“在所测两类任务中，表现对证据位置敏感；建议评测长窗口系统时同步报告全位置覆盖表现”**。 |

<details>
<summary><strong>👉 点击展开：五维重构直接生成的克制、高说服力英文摘要（零空话模板词）</strong></summary>

> A model’s context window tells us how much text it accepts. Does it also tell us how reliably the model can use evidence anywhere in that text? We examine this question by varying the position of relevant information while holding input length and distractors comparable across multi-document question answering and key–value retrieval. In the settings studied, models consistently performed worse when key evidence appeared in the middle than near either end—challenging the assumption that fitting documents into the window guarantees uniform utilization. These findings motivate reporting performance across evidence positions alongside maximum context length, while leaving internal mechanistic causes open for targeted intervention.

</details>

---

### 现场二：面对 Reviewer #2 最毒辣的灵魂拷问，输出不卑不亢的 Rebuttal

投稿 NeurIPS / ICML 后收到最棘手的审稿攻击：
> **Reviewer #2 (Weakness 1 & 2)**: *"Your +3.8% gain comes from training on filtered pairs with longer context—not your proposed objective! Also, claiming in Sec 1 that your method 'eliminates hallucination' is completely unsupported."*

- ❌ **常见翻车回复**：要么卑微连连道歉并盲目承诺“我们会在终稿补跑全量百卡消融”（根本跑不完且自认原稿无效）；要么硬刚狡辩惹怒 AC。
- ✅ **`ai-paper-writing` (`rebuttal` 模式) 拆招逻辑**：内部自动将质疑映射至 **第 ④ 维（竞争性解释 $H'$ 未剥离）** 与 **第 ⑤ 维（主张越界）**，只用已有表内证据定点澄清，并对越界句做最小精确收敛，**绝不捏造结果或替作者乱许诺未做实验**：

```markdown
**R2-W1 (Isolating objective vs. context/data budget).**
Table 3 (Row 2 vs. Row 4) holds the filtered training set, token budget (64K), and step count (50k) identical, varying only the training objective (+2.4 percentage points on Exact Match). By contrast, comparing Row 1 to Row 4 changes both the objective and the data pipeline (+3.8 pp); we agree that this combined gap reflects the full configuration rather than the objective alone, and we will label Row 1→4 explicitly as a system-level comparison.

**R2-W2 (Scope of the hallucination claim in Sec. 1).**
Agreed. Our evaluation measures unsupported span rate on closed-book QA with provided passages, not open-ended generation. We will replace "eliminates hallucination" (Sec. 1, L42) with "reduces unsupported answer spans by 19% relative under passage-grounded QA."
```

---

### 现场三：截稿前最后 5 分钟，`paper_preflight.py` 拦下肉眼看不见的 Desk Reject 死刑项

很多作者以为双盲审稿把正文名字删了、链接文字改成 `\href{https://github.com/zhangsan-lab/icml27}{Anonymous Repository}` 就安全了——**殊不知审稿人鼠标一悬停，PDF 底层的 URI 注释直接暴露实验室实名！**

运行内置零副作用预检脚本（不编译、不执行任意宏、不改原稿）：

```bash
python3 scripts/paper_preflight.py audit \
  --paper-dir ./my_icml_paper --tex main.tex --pdf main.pdf \
  --stage review --page-scope body --max-pages 8 \
  --output ./my_icml_paper/preflight.json
```

**一秒输出的机械与双盲排雷清单：**

| 检测维度 | 捕获的隐蔽致命隐患 | 预检判定 | 防护价值 |
|---|---|---|---|
| **双盲底层隐藏链接** | 正文文字写着 `Anonymous Repo`，但 `pdfinfo -url` 从第 2 页底层 URI 注释扫出 `github.com` / `huggingface.co` 地址 | 🟡 `ADVISORY` | 防点击泄密；且 `preflight.json` **只记页码与域名，绝不写入实名路径防二次泄密** |
| **PDF 元数据实名残留** | Word / LaTeX 导出的 PDF 属性 `Author: San Zhang` 未匿名化 | 🔴 `FAIL (Blocker)` | 100% 规避双盲自动脚本直接 Desk Reject |
| **字体与排版硬伤** | Matplotlib 导出的插图含 **未嵌入字体** 或 **Type 3 位图字体**；`.pdf` 时间戳早于刚改完的 `.tex` | 🔴 `FAIL` / `INCOMPLETE` | 避免 Camera-Ready 或审稿系统PDF渲染乱码与旧稿误交 |
| **悬空引用与草稿残留** | 子文件 `\input{sec/method}` 中残留 `\todo{fix}` 或 `\cite{missing2026}` 未在 `.bib` 定义 | 🔴 `FAIL (Blocker)` | 支持含嵌套数学公式章节 `\section{Bounds on $\mathcal{O}(n^2)$}` 精准定位 |

---

## 🧭 核心引擎：五维科研叙事 + 证据动词锁

### 1. 一条主线，五次推进（顺向成稿 `①→⑤`，交稿逆向核验 `⑤→①`）

| 维度 | 核心动作 | 写进论文前必须回答的灵魂拷问 |
|---|---|---|
| **① 从改进到质疑** | **挑战隐含前提** | 现有主流做法默认把什么当成理所当然？哪条反常现象让它值得重查？ |
| **② 从方法到问题** | **让科学矛盾做主角** | 这个默认前提一旦失灵，会误导谁的什么具体决策？现实约束是什么？ |
| **③ 从应用到原理** | **提炼可迁移关系** | **去掉你的模块名字和最高分**，换个数据集仍值得检验的关系是什么？删掉这一步哪个问题会重现？ |
| **④ 从结果到解释** | **竞争性解释正面对决** | 若最强替代解释 $H'$（如算力更大、数据更多、调参更细）成立会预测什么？哪组同预算对照能区分 $H$ 与 $H'$？**出现什么结果你就撤回自己的核心假设？** |
| **⑤ 从孤岛到连接** | **界定边界与下一步行动** | 哪些范围已证实、哪些已见失败、哪些尚未测试？读者明天做选型或实验时具体该改哪一步？ |

👉 配套可直接复制填空的 **[《五维科研叙事｜AI 论文通用模板》（含英文摘要句架与完整教学示范）](assets/five-dimension-template.md)**。

### 2. 拒绝学术吹水：证据等级 ↔ 英文动词强制锁死表

Skill 在撰写、润色与审稿时强制对齐“手头证据”与“允许使用的英文谓词”，**绝不把合理的不确定性润色成过度承诺**：

| 你手头的真实材料 | 允许使用的精准学术表达 | 严禁跨越的红线（审稿人必抓痛点） |
|---|---|---|
| 选题直觉 / 拟做计划 | `We hypothesize ...` / `We will test whether ...` | 严禁把待补实验写成已发生的结果 |
| 单次运行 / 局部个例 | `In this run ...` / `We observed ...` | 无多次随机种子或分布依据，禁止声称稳定性或统计显著 |
| 中间指标随主指标同向变化 | `The pattern is consistent with ...` | 两个量一起涨 ≠ 证明了内部因果中介机制 |
| 单变量受控消融 | `Under [controls], changing X changed Y by ...` | 证明 $X$ 有效 ≠ 知道为何有效，更不能外推到未测分布 |
| 机制干预 / 区分性反例 | `This comparison favors H over H′ under ...` | 必须交代控制条件与仍未完全排除的剩余解释 |
| 形式化定理与完整证明 | `Under [assumptions], we prove ...` | 仅在显式假设与量词覆盖的范围内成立，实验仅作实例说明 |

---

## 🧩 37 行按需加载架构：八大工作模式

市面上许多写作提示词动辄三四千行，导致你只想润色两句英文，大模型却失控吐出整套大纲表格。本仓库主入口 [`SKILL.md`](SKILL.md) **仅 37 行**，识别意图后按需点对点读取子模块：

| 你想做什么 | 自动路由模式 | 执行纪律与交付标准 | 按需加载模块 |
|---|---|---|---|
| **看选题够不够硬** | `idea` | 剥离花哨缩写与 SOTA 宣传词，对比最近邻工作与最强简单基线，设计最低成本的决定性区分实验 | [evidence-review.md](references/evidence-review.md) |
| **搭论文主线与骨架** | `story` | 输出当前证据能支撑的一句话最强主张、五维逻辑链与待补证据缺口 | [five-dimension-template.md](assets/five-dimension-template.md) |
| **写整稿或重构章节** | `write` | 按贡献类型（**方法系统 / 理论证明 / 数据基准 / 视觉推荐多模态 / 负结果论文**）贯通各章 | [transfer.md](references/transfer.md) |
| **改语法、降重、压篇幅** | `polish` | **直接给可替换文本**；100% 保护数值、不等号方向、量词、引用键与 LaTeX 宏，绝不启动整稿审计 | [SKILL.md](SKILL.md) |
| **画图、排表与写实验段** | `figure` | 先定“读者要比哪两项”再选图型，统一误差条独立单位、三线表同口径分组与自包含图注 | [presentation.md](references/presentation.md) |
| **投稿前模拟狠毒审稿** | `review` | 按 NeurIPS / ICML 标准审查公式代码一致性、2×2 消融公平性与外部有效性，默认不破坏原稿 | [evidence-review.md](references/evidence-review.md) |
| **写 Author Response** | `rebuttal` | 保留审稿人题号，定位原稿图表化解误解，对合理质疑给出精确收敛后的改写句，严守字数上限 | [evidence-review.md](references/evidence-review.md) |
| **终稿 LaTeX 与引文体检** | `preflight` | 核实当届会议页数/双盲规则，运行 `paper_preflight.py` 机械扫描，并分层核查引文真实性与撤稿状态 | [preflight.md](references/preflight.md) |

---

## ⚡ 10 秒快速安装与复制即用指令

兼容 **Codex CLI / Desktop**、**Claude Code**、**Antigravity**、**Cursor** 等所有支持 `SKILL.md` 的 AI 编程与科研客户端。

### 一键安装

```bash
# 方式一：通过 skills CLI 一键安装（推荐）
npx skills add wp-a/ai-paper-writing

# 方式二：直接克隆到全局通用 Skills 目录
git clone https://github.com/wp-a/ai-paper-writing.git ~/.agents/skills/ai-paper-writing

# （或克隆到 Claude Code 技能目录）
git clone https://github.com/wp-a/ai-paper-writing.git ~/.claude/skills/ai-paper-writing
```

### 三条高频王牌唤醒词（直接复制使用）

**① 从代码和实验日志重塑整篇论文立意：**
```text
使用 $ai-paper-writing，基于我的代码和实验结果，按照五维科研叙事重新审视这篇论文：
先拿掉方法名称判断真实科学贡献，指出最有竞争力的替代解释（如算力或数据量差异），
给出最有说服力的叙事主线、完整章节结构，以及最需要补充的一项区分性对照实验。
```

**② 局部无损精修 LaTeX 段落（压字数 + 去 AI 味套话）：**
```text
使用 $ai-paper-writing 精修并压缩下面这段 LaTeX 引言/实验文字（压掉约 20% 冗余铺垫）：
消除 delve / paradigm shift / it is worth noting 等空话，严格保留所有数值、引用键、公式宏与限定范围，直接给我替换后的 LaTeX 代码。
```

**③ 顶会 Rebuttal 逐条精准回复：**
```text
使用 $ai-paper-writing，结合我们的论文原稿和下方审稿意见起草 Author Response：
保留 R1-Q1 等编号，区分原稿已有表格能直接澄清的误解与需要缩小主张边界的合理批评，严禁编造或承诺未完成的实验。
```

---

## 🔗 可选黄金搭档：真实文献检索与撤稿防雷

`ai-paper-writing` **零强制外部依赖**，单装即可完整运行。如果你希望在**选题找最近邻工作、写 Related Work、以及投稿前核查 `.bib` 参考文献真伪**时实现自动化权威回查，推荐搭配同系列开源 MCP 工具：

- 🔎 **[Academic Paper Search (`wp-a/nature-academic-search`)](https://github.com/wp-a/nature-academic-search)**：直连 CrossRef、PubMed/MeSH、arXiv、OpenAlex、Europe PMC、Semantic Scholar、ClinicalTrials.gov 七大官方接口，逐字段拦截 AI 编造的“真 DOI 配假标题”幻觉引用与 **Crossref Retraction Watch / PubMed 已撤稿论文**。两者同时安装时，`ai-paper-writing` 会在文献核验环节自动协同调用（详见 [三层文献核验规程](references/evidence-review.md#文献核验)）。

---

## 📂 仓库结构与方法论溯源

```text
ai-paper-writing/
├── SKILL.md                           # 37 行高密度主路由与证据红线（极低上下文开销）
├── agents/openai.yaml                 # 客户端技能面板元数据与默认唤醒提示词
├── assets/five-dimension-template.md  # 五维科研叙事通用填空模板、英文摘要句架与完整拆解示范
├── references/
│   ├── evidence-review.md             # 创新性剥离、三层文献核验、证据动词锁、模拟审稿与 Rebuttal
│   ├── presentation.md                # 结果段落递进、问题驱动选图、误差口径与三线表规范
│   ├── transfer.md                    # 跨领域五维迁移（推荐评测、视觉泛化、多模态、理论与负结果）
│   └── preflight.md                   # LaTeX 双盲投稿预检流程与人工复核边界
├── scripts/paper_preflight.py         # 零编译副作用的 LaTeX / BibTeX / PDF 双盲隐藏链接与字体审计脚本
└── tests/test_paper_preflight.py      # 嵌套公式章节、双盲链接扫描与技能完整性回归测试
```

融合与致敬：[CARS 引言空间模型](https://owl.purdue.edu/owl/graduate_writing/introduction_to_writing/documents/drafting-your-document/creating-a-research-space.pdf) · [PLOS 科研论文十条结构原则](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005619) · [MIT Comm Lab 期刊摘要指南](https://mitcommlab.mit.edu/broad/commkit/journal-article-abstract/) · [NeurIPS 审稿指南与论文清单](https://neurips.cc/Conferences/2026/ReviewerGuidelines) · [ICML 审稿标准](https://icml.cc/Conferences/2026/ReviewerInstructions)。

## License

[MIT License](LICENSE) © 2026 [wp-a](https://github.com/wp-a)
