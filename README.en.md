# AI Paper Writing

[![CI](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml/badge.svg)](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml) [![MIT License](https://img.shields.io/badge/license-MIT-19765f)](LICENSE)　[简体中文](README.md) · **English** · [Quick start](#quick-start) · [Five dimensions](#five-dimensions) · [LaTeX preflight](#latex-preflight)

**Turn experiment logs into a claim you can defend.** An agent skill for framing AI research, checking ablations, drafting papers and answering reviewers. Includes a standalone LaTeX preflight CLI.

> [!TIP]
> **🚀 [WPIRONMAN AI Gateway · Get an API key](https://api.wpironman.top)　｜　[WPIRONMAN Chat · Open the workspace](https://chat.wpironman.top)**
>
> Use the gateway to work with code and LaTeX in your editor, or open Chat to try the example with just a results table. Optional for both workflows. [Setup and writing prompts →](#write-with-wpironman)

![Illustrative ablation: the baseline rises from 70.0% to 71.4% on the new training set. The new method scores 73.8% on that same set. The full system gains 3.8 points; the matched comparison shows 2.4.](docs/assets/hero-narrative-showcase-en.svg)

**One row changes the abstract.** Run B pairs the old method with the new training set. If all other settings match, you can now report two distinct comparisons.

> **Draft**　Our method improves exact match by 3.8 percentage points.
>
> **Revision**　The full system gained 3.8 percentage points in exact match. On the same training data, the new method scored 73.8% versus 71.4% for the baseline.

**What if you only ran A and C?** Report the difference between the two systems. If you have the budget for one more run, try the baseline on the new training set.

## Quick start

Install with the [skills CLI](https://github.com/vercel-labs/skills) for a compatible agent:

```bash
npx skills add wp-a/ai-paper-writing
```

<details>
<summary>Install manually with Git</summary>

Clone the repository into a directory your agent reads. For example, to use the shared skills directory:

```bash
git clone https://github.com/wp-a/ai-paper-writing.git ~/.agents/skills/ai-paper-writing
```

For a personal Claude Code installation, use `~/.claude/skills/ai-paper-writing` as the destination instead. The writing workflows do not require LaTeX or Poppler.

</details>

**Try it with two rows.** Paste this prompt into your agent, or substitute your own results:

```text
Use $ai-paper-writing to check this claim:
“Our method improves exact match by 3.8 percentage points.”

A: baseline, original training set, 70.0%.
C: new method, new training set, 73.8%.
Both use the same test set. All other settings match.

Give me one sentence for the abstract, the strongest alternative
explanation a reviewer could raise, and the one control to run next.
```

Still planning your study? Start with the research question and the test that could change your mind. The [fillable worksheet](assets/five-dimension-template.md) has Chinese guidance and English abstract examples.

### Why is the method hard to follow?

Hide the module names. “Multi-granularity consistency calibration” gives readers little reason to care. “The 250 ml and 500 ml bottles look almost identical, so an image search can rank the wrong size first” explains why the model might need the size in the product title. [See the worked example in Chinese with an English method overview](references/clarity.md).

```text
Use $ai-paper-writing to read this paper as a colleague new to the project.
Discuss only; do not edit files. Quote the passages where the argument skips
a step and explain what is missing. What information does each module use,
what decision does it change, and which experiment answers the opening question?
```

For a rewrite, specify the section and language: “Rewrite only the English method overview. Explain the problem and each module’s role. Keep the official names and leave equations in the detailed sections.”

## Write with WPIRONMAN

Choose a workspace based on where you keep your evidence.

| Your materials | Starting point | How to use it |
| --- | --- | --- |
| Code, logs and LaTeX in a project | **[WPIRONMAN AI Gateway](https://api.wpironman.top)** | Create an API key, select an available model and configure a compatible client. Install this skill and point the agent at the relevant files to trace a number in the abstract back to a table row and a run configuration. |
| A PDF, screenshot or reviewer comment | **[WPIRONMAN Chat](https://chat.wpironman.top)** | Choose a model that supports your file type. Upload the material or paste the text, then use the same conversation to refine the claim and draft a response. [Illustrated guide](https://www.wpironman.top/2026/07/wpironman-chat-launch-guide/) |

**API setup.** In a client that supports custom OpenAI-compatible endpoints, set the base URL to `https://api.wpironman.top/v1`. Enter an API key from the console and an available model ID. Choose a protocol supported by both. Keep the key in the client. Neither the skill nor the local preflight script needs a gateway key.

**Browser example.** Paste these prompts into [WPIRONMAN Chat](https://chat.wpironman.top) one at a time, starting with a results table. This uses the material you supply and requires no skill installation. Use a local agent for repository access.

```text
1. Write the strongest sentence this table supports. Identify the rows,
controls and difference. Flag any comparison that changes both method and data.

2. Give me a rival explanation that also fits the results. With one extra run,
what should I hold fixed and what should I change?

3. Draft an 80-word reply to the reviewer using only the available evidence.
Do not promise experiments we haven't run.
```

You can also keep your current model provider. To check prior work, use [Academic Paper Search](https://github.com/wp-a/nature-academic-search) to identify and verify references, then bring the supporting passages back to your writing task.

## Five dimensions

**If the answer fits in the context window, can the model use it anywhere in that window?** Here is how five questions turn an observation into a paper, illustrated with [a study of long-context models](https://aclanthology.org/2024.tacl-1.9/).

| Dimension | How it shapes the paper |
| --- | --- |
| ① Question the premise | Does context length tell us how reliably a model uses evidence? |
| ② Define the problem | The answer is already in the input. Does reordering the documents change what the model gets right? |
| ③ Find a testable principle | Separate capacity from use. Move the evidence while keeping input length comparable. |
| ④ Explain the result | In the tasks studied, performance was often worse with evidence in the middle. This establishes a pattern, but leaves the mechanism open. |
| ⑤ Connect to a decision | When choosing a model, compare performance across evidence positions alongside maximum context length. |

Draft from question to conclusion. **Review in reverse.** If a rival explanation fits the same observations, which sentence should change? Which comparison would tell the explanations apart?

[Worksheet and sample abstract](assets/five-dimension-template.md) · [Examples across research areas](references/transfer.md) · [Matching verbs to evidence](references/evidence-review.md#证据能承担哪些动词)

### How much can you say with the evidence you have?

| Evidence | Sentence for the paper | What remains open |
| --- | --- | --- |
| Only A and C | *The full configuration gained 3.8 percentage points.* | Both data and method changed. Their individual contributions are unclear. |
| B and C, with everything except the method held fixed | *On the new training set, changing the method raised exact match by 2.4 points.* | Does the effect transfer to the original data? Run the new method on that set. |
| Suppose retrieval hits also increased | *The gain is consistent with improved retrieval.* | Two metrics moving together cannot establish the mechanism. |

An abstract that only reports the largest gain can hide the strongest comparison. Lead with the result that answers the reader’s objection.

## Eight ways to use it

Ask for the deliverable you need. The [skill](SKILL.md) selects the relevant guide. A request to trim one paragraph stays a paragraph edit.

| Ask the agent | What you get |
| --- | --- |
| `idea` What’s new once I remove the method name? | The closest alternative, a serious objection and a decisive test |
| `story` Connect my experiments. | A one-sentence claim, a five-part outline and gaps in the evidence |
| `write` Rewrite the abstract and introduction from this table. | Draft prose tied to specific results |
| `polish` Shorten this LaTeX paragraph. Return only the revision. | Replacement text that preserves numbers, qualifiers, equations and citations |
| `figure` The mean improved but one subgroup lost ground. How do I show it? | [A comparison, plot design and standalone caption](references/presentation.md) |
| `review` Which objection most threatens my conclusion? | Prioritized issues with locations and focused fixes |
| `rebuttal` Answer R2 in 60 words using the table. | [A response keyed to the reviewer’s comments](references/evidence-review.md#作者回复) |
| `preflight` Check my anonymous submission. | A report separating automated checks, manual review and unresolved items |

### Answering Reviewer 2 with the same ablation

> **R2.** Could the gain come entirely from the change in training data?

**With run B**, point to the matched comparison:

> **R2.** The 3.8-point gain compares two full configurations (A vs. C). With the training set held fixed (B vs. C), exact match rose from 71.4% to 73.8%. The difference persists when only the method changes.

**Without run B**, state what remains unresolved:

> **R2.** A and C differ in both method and training data. The 3.8-point gain describes the full configuration. This comparison alone cannot rule out the change in training data as the sole explanation.

## LaTeX preflight

A link labeled **Anonymous Repository** can point straight to a lab’s GitHub account. Review mode checks both visible text and PDF link annotations. Here is an example from the PDF audit:

```json
{
  "hosted_links": [
    { "page": 2, "host": "github.com" }
  ]
}
```

The `pdf_audit.hosted_links` field records only page numbers and hostnames. A link might cite third-party work, so the tool flags the page for inspection rather than inferring authorship.

### Run the CLI

Requires Python 3.9+ and Poppler (`pdfinfo`, `pdffonts`, `pdftotext`). Build the paper first so the PDF and matching log are current. Run the following from the repository root. Replace the example eight-page body limit with the rule for your venue and year.

```bash
python3 scripts/paper_preflight.py audit \
  --paper-dir ./paper --tex main.tex --pdf main.pdf \
  --stage review --page-scope body --max-pages 8 \
  --output ./paper/preflight.json
```

| Status | Next step |
| --- | --- |
| `PASS` · 0 | Mechanical checks passed. Read advisories about hosted links, Type 3 fonts or layout warnings. |
| `FAIL` · 1 | Resolve blockers such as a TODO in an included file, a missing citation, an unembedded font or identifying PDF author metadata. |
| `INCOMPLETE` · 2 | Supply missing tools or files, rebuild stale outputs, or verify the last page of body text. |

If only the body counts and the PDF exceeds the limit, confirm the body length and add `--body-pages N`. Use `--page-scope total` when all pages count. For a named final version, `--stage camera-ready` skips anonymity checks.

[Preflight guide](references/preflight.md) · [Python script](scripts/paper_preflight.py) · [Tests](tests/test_paper_preflight.py)

**A valid citation key does not verify a claim.** The local CLI runs offline and never executes TeX. For literature checks, optionally use [Academic Paper Search](https://github.com/wp-a/nature-academic-search) and [verify three things separately](references/evidence-review.md#文献核验): bibliographic identity, support for the cited statement, and any corrections or retractions.

**WPIRONMAN** · [API console](https://api.wpironman.top) · [Chat workspace](https://chat.wpironman.top) · [Research tools and skills](https://www.wpironman.top/skills/)

---

[MIT License](LICENSE) · [Writing template](assets/five-dimension-template.md) · [简体中文](README.md)
