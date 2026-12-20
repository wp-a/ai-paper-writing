# AI Paper Writing

[![CI](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml/badge.svg)](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml) [![MIT License](https://img.shields.io/badge/license-MIT-19765f)](LICENSE)　**简体中文** · [English](README.en.md) · [快速开始](#快速开始) · [五维模板](assets/five-dimension-template.md) · [投稿预检](#投稿预检)

**让 AI 说人话，把整篇论文讲清楚。**

试着遮住论文里所有的模块名。第一次读你论文的同学，还能说清**原来的方法错在哪、你改了哪一步、哪组实验说明这一步有用**吗？

如果英文已经很通顺，组会上却还得靠你从头解释一遍，试试 `ai-paper-writing`。它用[五维科研叙事](#五维科研叙事)帮你把零散的笔记和实验表写成一篇有主线的论文。已有常用的润色工具？可以在逐句润色之前，先用它检查**引言提出的问题，实验到底回答了没有**。

## 为什么选这个 Skill？

看一个虚构的商品检索例子。作者做了两处改动，初稿里只剩下一句听起来很专业的话：

> **初稿**　我们通过属性感知的难例挖掘与多粒度一致性校准，提升了跨模态检索性能。
>
> **讲清楚之后**　用户搜的是 500 毫升装，排在第一的却是 250 毫升装。同款洗发水的大小瓶在照片里看起来几乎一样。我们从商品标题里读出容量，训练时让模型练习区分同款大小瓶，检索时把容量不符合用户要求的商品往后排。

读到这里，审稿人很自然会问：**如果检索时已经能按容量调整排名，还需要专门训练吗？** 这个问题决定了整篇论文怎么写。

| 章节 | 同一条主线如何展开 |
| --- | --- |
| 标题与摘要 | **区分相似商品，应该改训练还是改排序？** 摘要直接给出两种做法的对比结果。 |
| 引言与相关工作 | 图片难以区分两种规格，商品标题却写着容量。已有方法在哪一步利用了这条信息？ |
| 方法 | 同一份容量信息有两种用途：训练时挑选难例；检索时调整排序，但只对指定了容量的查询生效。 |
| 实验 | 同一测试集上，正确商品排第一的比例：原系统 70%，只改训练 71%，只改排序 76%，两者都改 76%。 |
| 结论 | 只改排序就得到了全部 6 个百分点的提升。在此基础上加入训练难例，这次评测没有观察到额外收益。 |

英文摘要就可以用这个发现收尾：

> Reranking by size alone raised top-1 accuracy from 70% to 76%. Adding hard negatives during training left accuracy at 76%.

[查看中英文写作示例](references/clarity.md) · [从研究问题写到结论](assets/five-dimension-template.md) · [让图表回答同一个问题](references/presentation.md)

## 快速开始

在支持 [Agent Skills](https://github.com/vercel-labs/skills) 的客户端中安装：

```bash
npx skills add wp-a/ai-paper-writing
```

**拿自己的论文试一次。** 把下面这段话和引言、方法概述、主结果表一起发给 Agent：

```text
使用 $ai-paper-writing，先只讨论，不改文件。
像给第一次参加组会的同学讲解一样，先不用模块缩写，用三句话讲清我的工作。
然后指出最难跟上的地方。引用原句，说清中间缺了哪一步解释。
对照实验表：每个设计回答了引言里的哪个问题？哪些结论还缺证据？
```

再让它成稿：“沿着这条主线重写英文摘要和方法概述。先讲每一步为什么需要，再引入正式名称。保留关键对照和不利结果。”

还没写初稿？从[五维科研叙事模板](assets/five-dimension-template.md)开始。只想润色一段？指定“只给替换稿”，保留数值、公式和引用键。

**可选接入**　[WPIRONMAN AI 中转站](https://api.wpironman.top) · [WPIRONMAN Chat 在线试写](https://chat.wpironman.top) · [接入说明](#用-wpironman-写论文)

<details>
<summary>也可以用 Git 手动安装</summary>

把仓库克隆到客户端读取的技能目录。例如，使用共享目录：

```bash
git clone https://github.com/wp-a/ai-paper-writing.git ~/.agents/skills/ai-paper-writing
```

如需安装到 Claude Code 的个人目录，将目标路径换成 `~/.claude/skills/ai-paper-writing`。写作部分无需安装 LaTeX 或 Poppler。

</details>

## 用 WPIRONMAN 写论文

**论文写到一半，最费时间的是把代码、实验表和审稿意见重新讲一遍。** 根据材料放在哪里，选一个工作方式：

| 你的场景 | 推荐入口 | 具体怎么用 |
| --- | --- | --- |
| 代码、实验日志和 LaTeX 在同一个项目里 | **[WPIRONMAN AI 中转站](https://api.wpironman.top)** | 在控制台创建 API Key，选择可用模型，在支持自定义模型服务的客户端配置连接。安装本 Skill 后，指定要比对的文件，让 Agent 从摘要数字追到表格和实验配置。 |
| 手里只有 PDF、截图或一段审稿意见 | **[WPIRONMAN Chat 在线工作台](https://chat.wpironman.top)** | 选择支持相应文件的模型，上传材料或粘贴原文。在同一对话里先找证据，再调整论点，最后压缩成限字回复。[图文教程](https://www.wpironman.top/2026/07/wpironman-chat-launch-guide/) |

**接入 API：** 在兼容 OpenAI 接口的客户端中，将 Base URL 填为 `https://api.wpironman.top/v1`，API Key 填控制台创建的密钥，Model 填当前可用的模型 ID。具体协议按客户端和模型选择。密钥保存在客户端；Skill 和本地预检脚本都不读取你的中转密钥。

**用浏览器试写：** 无需在网页中安装 Skill。把下面的中文指令和一张实验表一起发给 [WPIRONMAN Chat](https://chat.wpironman.top)，再接着追问。网页使用你提供的材料，读取本地项目请用已配置的 Agent。

```text
第一轮：只看这张表，写出最强的一句英文结论。列出它依赖的行号、
对照条件和差值。只要两组同时改了数据和算法，就明确指出来。

第二轮：站在审稿人角度，提出另一种同样能解释结果的原因。
如果预算只够补一组实验，具体固定什么，改变什么？

第三轮：把现有证据写成 80 词以内的英文回复。
把未验证的推测留在正文之外，不要承诺还没做的实验。
```

已有模型服务也可以直接使用本 Skill。搭配 [Academic Paper Search](https://github.com/wp-a/nature-academic-search) 时，先查最接近的工作、核对题录，再把原文证据带回写作任务。

## 五维科研叙事

**答案明明在上下文里，为什么换个位置就答错了？** 以[长上下文研究](https://aclanthology.org/2024.tacl-1.9/)为例，看看一个观察如何展开成论文主线。

| 维度 | 这篇论文要回答什么 |
| --- | --- |
| ① 从改进到质疑 | 上下文窗口的长度，能代表模型利用证据的能力吗？ |
| ② 从方法到问题 | 答案已经放进窗口，换个文档顺序，模型还能答对吗？ |
| ③ 从应用到原理 | 把“放得下”和“用得好”分开测。长度相近时，移动证据的位置。 |
| ④ 从结果到解释 | 在所测任务中，证据放在中间时表现往往更差。这说明位置很重要，原因仍待检验。 |
| ⑤ 从孤岛到连接 | 选长文本模型时，除了看最大窗口，也要看证据放在不同位置时的表现。 |

写作时从问题推到结论，交稿前**从结论倒查证据**：如果另一种解释也能得到同样的结果，哪句话要改，哪组对照最值得补？

[填写模板与英文摘要示范](assets/five-dimension-template.md) · [推荐系统、视觉、多模态与负结果案例](references/transfer.md) · [证据能支撑哪些英文动词](references/evidence-review.md#证据能承担哪些动词)

### 写清楚以后，再看证据够不够

换一个例子。训练数据和方法一起改了，摘要里该报哪个数字？

![消融示例：旧方法换训练集后从 70.0% 升至 71.4%，在同一新训练集上换方法后达到 73.8%。总差距为 3.8 个百分点，同数据比较为 2.4 个百分点。](docs/assets/hero-narrative-showcase.svg)

**B 组改变了摘要的写法。** 它用了新训练集，却保留了旧方法。假设其他条件相同，A 和 C 比的是整套系统，B 和 C 才能单独比较方法。

> **初稿**　Our method improves exact match by 3.8 percentage points.
>
> **改写**　The full system gained 3.8 percentage points in exact match. On the same training data, the new method scored 73.8% versus 71.4% for the baseline.

**如果你手里只有 A 和 C 呢？** 这时能报告的是整套配置的变化。最值得补的一组实验，就是让旧方法在新训练集上也跑一次。

| 已有材料 | 适合写进论文的句子 | 还缺什么 |
| --- | --- | --- |
| 只有 A、C 两行 | *The full configuration gained 3.8 percentage points.* | 同时换了方法和数据，不能拆分贡献。 |
| 有 B、C，同一训练集且其余条件相同 | *On the new training set, changing the method raised exact match by 2.4 points.* | 原训练集上是否也有效？还缺“新方法＋原训练集”。 |
| 另发现检索命中率也上升 | *The gain is consistent with improved retrieval.* | 两个指标同向变化，仍需检验中间机制。 |

把第一行写成第三行，读者会追问机制；把第二行只写成第一行，又埋没了你已经做过的对照。五维叙事的作用就是把最能回答质疑的那一条证据放进摘要。

## 八种用法

直接说你要的结果即可。[技能入口](SKILL.md)会按任务选用参考材料。只润色一段时，直接返回替换文本。

| 你可以这样问 | 你会得到 |
| --- | --- |
| `idea`　去掉方法名，我的贡献还剩什么？ | 与最接近工作的差别、最强反驳和验证方案 |
| `story`　把这些零散实验串成一条主线。 | 一句话主张、五维提纲、证据缺口 |
| `write`　根据这张表重写摘要和引言。 | 能在结果中逐项找到依据的稿件 |
| `polish`　压缩这段 LaTeX，只给替换稿。 | 保留数值、限定条件、公式和引用键的段落 |
| `figure`　平均分提高，但一个子群变差，怎么画？ | [比较方式、图表设计和可独立阅读的图注](references/presentation.md) |
| `review`　哪条审稿意见最可能动摇结论？ | 按影响排序的异议、原稿位置和最小修正 |
| `rebuttal`　用表里的数据回复 R2，限 60 词。 | [按编号回应的英文草稿](references/evidence-review.md#作者回复) |
| `preflight`　检查匿名稿、页数与引用。 | 脚本报告、需人工核对的项目和未完成项 |

### 同一组消融数据，如何回复 Reviewer 2？

> **R2.** Could the gain come entirely from the change in training data?

**有 B 组时**，能明确指出对照在哪里：

> **R2.** The 3.8-point gain compares two full configurations (A vs. C). With the training set held fixed (B vs. C), exact match rose from 71.4% to 73.8%. The difference persists when only the method changes.

**缺 B 组时**，保留已有发现，准确说明无法区分的因素：

> **R2.** A and C differ in both method and training data. The 3.8-point gain describes the full configuration. This comparison alone cannot rule out the change in training data as the sole explanation.

## 投稿预检

PDF 上写着 **Anonymous Repository**，点进去却是带团队名的 GitHub 仓库。审稿模式同时检查可见文字和 PDF 链接注释。下面是报告中该字段的示例：

```json
{
  "hosted_links": [
    { "page": 2, "host": "github.com" }
  ]
}
```

`pdf_audit.hosted_links` 只记页码和域名。第三方仓库也可能命中，因此提示你回到原页判断，不会仅凭域名判定泄露身份。

### 运行 CLI

需要 Python 3.9+ 和 Poppler（`pdfinfo`、`pdffonts`、`pdftotext`）。先用论文项目自己的方式编译，确保 PDF 与同名日志是最新的。以下命令从本仓库根目录执行，示例正文上限为 8 页，请按当届规则调整。

```bash
python3 scripts/paper_preflight.py audit \
  --paper-dir ./paper --tex main.tex --pdf main.pdf \
  --stage review --page-scope body --max-pages 8 \
  --output ./paper/preflight.json
```

| 状态 | 如何处理 |
| --- | --- |
| `PASS` · 0 | 已执行的机械检查通过。仍需看建议项，例如公开链接、Type 3 字体和排版警告。 |
| `FAIL` · 1 | 修复阻断项，例如子文件里的 TODO、缺失引用、未嵌入字体或匿名稿作者元数据。 |
| `INCOMPLETE` · 2 | 补齐缺失的工具或构建产物，重新编译旧稿，或核实正文结束页。 |

仅正文计页且 PDF 总页数超限时，人工确认后加 `--body-pages N`。按整份 PDF 计页用 `--page-scope total`。具名终稿用 `--stage camera-ready` 跳过匿名检查。

[查看预检说明](references/preflight.md) · [阅读脚本](scripts/paper_preflight.py) · [查看测试](tests/test_paper_preflight.py)

**引用键存在，论文就引用对了吗？** 本地脚本只做静态检查，不编译、不联网。需要查文献时，可搭配 [Academic Paper Search](https://github.com/wp-a/nature-academic-search)，分别核对[条目信息、原文是否支持论点、是否有更正或撤稿通知](references/evidence-review.md#文献核验)。

**继续使用 WPIRONMAN**　[中转站控制台](https://api.wpironman.top) · [在线工作台](https://chat.wpironman.top) · [科研工具与 Skills](https://www.wpironman.top/skills/)

---

[MIT License](LICENSE) · [写作模板](assets/five-dimension-template.md) · [English](README.en.md)
