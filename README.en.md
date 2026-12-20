# AI Paper Writing · Five-Dimension Scientific Narrative

**Turn AI and machine learning research into falsifiable, evidence-backed claims — an Agent Skill covering idea critique, paper framing, manuscript drafting, precision polishing, figure design, peer review, rebuttals, and double-blind LaTeX submission preflight.**

[![CI](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml/badge.svg)](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/github/license/wp-a/ai-paper-writing.svg)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/wp-a/ai-paper-writing?style=social)](https://github.com/wp-a/ai-paper-writing/stargazers)

[简体中文](README.md) · **English** · [Five-Dimension Template](assets/five-dimension-template.md) · [Installation](#quick-install) · [Workflows](#eight-routed-workflows) · [LaTeX Preflight](#double-blind--mechanical-latex-preflight) · [Companion Tools](#optional-companion-ecosystem)

---

## Core Framework: The Five-Dimension Scientific Narrative

Strong papers do not merely rename components or stretch narrow observations into sweeping claims. They answer two questions clearly: **What judgment should a reader change after reading this paper, and which piece of evidence justifies changing it?**

| Dimension | Core Move | Question the Paper Must Answer |
|---|---|---|
| **1. From Improvement to Questioning** | Challenge an implicit premise | What default assumption do prior workflows rely on, and under what condition does it become questionable? |
| **2. From Method to Problem** | Make the scientific problem the protagonist | Who or what decision fails when that assumption breaks down, and under what constraints? |
| **3. From Application to Principle** | Extract a transferable relationship | If you switch datasets, what relationship still holds? Which problem reappears if this design choice is removed? |
| **4. From Results to Explanation** | Pit competing explanations against each other | Which controlled comparison separates hypothesis $H$ from the strongest alternative $H'$? What outcome would falsify $H$? |
| **5. From Island to Connection** | Define scope, failure modes, and action | Where is the claim supported, falsified, or untested—and what concrete decision should practitioners update? |

- **Forward drafting (`1 → 5`)**: Question premise → Define problem → Derive principle → Separate competing explanations with evidence → State scope and implications.
- **Reverse verification (`5 → 1`)**: Before submission, trace the strongest conclusion backward to its table/theorem, competing explanation, design necessity, and original premise; narrow any claim that outruns the evidence.

---

## Eight Routed Workflows

The root [`SKILL.md`](SKILL.md) stays compact (**37 lines**) and loads only the reference needed for the task at hand—so local copy-editing never triggers unwanted full-paper audits:

| Intent | Trigger Scope | Behavior & Deliverable | Reference |
|---|---|---|---|
| `idea` | Novelty & framing | Strip method names and top scores; compare against closest prior work and simple baselines; design a decisive test | [evidence-review.md](references/evidence-review.md) |
| `story` | Thesis & outline | Draft a single-sentence claim supported by current evidence, fill the 5D spine, and surface evidence gaps | [five-dimension-template.md](assets/five-dimension-template.md) |
| `write` | Full/section drafting | Structure methods, theory, systems, datasets/benchmarks, or negative-result manuscripts end-to-end | [transfer.md](references/transfer.md) |
| `polish` | Editing & compression | Return drop-in replacement prose while preserving numbers, quantifiers, citations, LaTeX macros, and calibrated uncertainty | [SKILL.md](SKILL.md) |
| `figure` | Figures, tables & results | Match each research question to the right comparison plot, error unit, caption formula, and result paragraph | [presentation.md](references/presentation.md) |
| `review` | Simulated peer review | Critique technical correctness, confounded ablations, statistical units, and external validity (non-destructive by default) | [evidence-review.md](references/evidence-review.md) |
| `rebuttal` | Author response | Map reviewer objections to the 5D spine, cite exact manuscript locations or minimal new controls, and enforce word/promise discipline | [evidence-review.md](references/evidence-review.md) |
| `preflight` | Submission audit | Verify current venue rules, run `paper_preflight.py` mechanical & anonymity checks, and separate human/citation audit items | [preflight.md](references/preflight.md) |

---

## Quick Install

Compatible with **Codex CLI / Desktop**, **Claude Code**, **Antigravity**, **Cursor**, and any agent client supporting `SKILL.md`.

```bash
# Option 1: Install via skills CLI
npx skills add wp-a/ai-paper-writing

# Option 2: Clone into your shared or client skill directory
git clone https://github.com/wp-a/ai-paper-writing.git ~/.agents/skills/ai-paper-writing
# or for Claude Code:
git clone https://github.com/wp-a/ai-paper-writing.git ~/.claude/skills/ai-paper-writing
```

### Example Prompts

```text
Use $ai-paper-writing to re-examine our manuscript and experiment logs with the five-dimension narrative:
strip away module names to test true novelty, identify the strongest competing explanation (e.g., compute or data budget),
propose the single most informative control experiment, and outline the revised paper structure.
```

```text
Use $ai-paper-writing to draft an ICML/NeurIPS author response (rebuttal) from our manuscript and reviewer comments:
preserve reviewer/question IDs, separate misunderstandings resolved by existing tables from valid scope limitations,
and never promise unrun experiments.
```

---

## Double-Blind & Mechanical LaTeX Preflight

[`scripts/paper_preflight.py`](scripts/paper_preflight.py) (Python 3.9+ and Poppler `pdfinfo` / `pdffonts` / `pdftotext`) audits an existing LaTeX build **without compiling or executing TeX**:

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

- **TeX & Bibliography checks**: Resolves `\input`/`\include` safely inside the project root, parses `\section` titles with nested math/macros, blocks unresolved `TODO/FIXME/\todo` markers, and flags undefined, duplicate, or undated BibTeX keys.
- **PDF & Log build checks**: Detects stale PDFs older than source files, parses LaTeX errors and `Overfull \hbox` lines, checks page budgets, blocks unembedded fonts, and flags Type 3 fonts.
- **Double-blind anonymity scan (`--stage review`)**: Checks PDF `Author` metadata, acknowledgments/grant numbers, custom `--extra-blind-terms`, and scans both rendered text (`pdftotext`) and hidden PDF URI annotations (`pdfinfo -url`) for **GitHub / Hugging Face** links—recording only page numbers and hostnames so `preflight.json` itself never leaks author identities.

---

## Optional Companion Ecosystem

`ai-paper-writing` works standalone with zero required external services. Pair it with:

- 🔎 **[Academic Paper Search (`wp-a/nature-academic-search`)](https://github.com/wp-a/nature-academic-search)** — Multi-source literature discovery (CrossRef, PubMed/MeSH, arXiv, OpenAlex, Europe PMC, Semantic Scholar, ClinicalTrials.gov), field-level anti-hallucination citation verification, **Crossref Retraction Watch / PubMed retraction alerts**, and BibTeX/RIS export.
- 🚀 **[WPIRONMAN AI Gateway](https://api.wpironman.top) · [WPIRONMAN Chat](https://chat.wpironman.top)** — Optional OpenAI-compatible frontier reasoning and long-context model access for Codex, Claude Code, Cursor, and browser-based paper workflows.

## License

[MIT License](LICENSE) © 2026 [wp-a](https://github.com/wp-a)
