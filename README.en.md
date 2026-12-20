# AI Paper Writing · Five-Dimension Scientific Narrative

**Not another "polish my academic buzzwords" prompt — a falsifiable scientific narrative & double-blind submission audit engine that turns raw code and experiment logs into rigorous AI/ML papers (Agent Skill + LaTeX Preflight CLI).**

Strip acronym hype to expose real scientific problems · Pit hypotheses against rival explanations ($H$ vs $H'$) · Lock verbs to evidence tiers · Draft surgical rebuttals · Catch hidden double-blind PDF leaks before desk rejection

[![CI](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml/badge.svg)](https://github.com/wp-a/ai-paper-writing/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/github/license/wp-a/ai-paper-writing.svg)](LICENSE) [![Core: 37 Lines](https://img.shields.io/badge/SKILL.md-37--line_progressive_core-2563eb)](SKILL.md) [![GitHub stars](https://img.shields.io/github/stars/wp-a/ai-paper-writing?style=social)](https://github.com/wp-a/ai-paper-writing/stargazers)

[简体中文](README.md) · **English** · [3 Live Rescue Showcases](#-three-real-world-rescue-showcases-before-vs-after) · [5D Narrative & Verb Lock](#-core-engine-5d-narrative--evidence-locked-verbs) · [10-Second Install](#-10-second-install--copy-paste-prompts) · [8 Progressive Workflows](#-37-line-progressive-architecture-8-routed-workflows)

<p align="center">
  <img src="docs/assets/hero-narrative-showcase-en.svg" width="100%" alt="AI Paper Writing Five-Dimension Narrative Showcase: transforming formulaic module-stacking drafts, confounded ablations, overclaiming, and double-blind leaks into falsifiable ML research">
</p>

---

## 🔥 Three Real-World Rescue Showcases (Before vs After)

### Showcase 1: Turning an "Incremental A+B Module Draft" into a Field-Shifting Thesis

**Raw material**: In multi-document QA and key–value retrieval, accuracy is high when relevant evidence sits at the very start or end of a long prompt, but drops sharply in the middle.

| Aspect | ❌ Generic LLM Draft (Classic Reject Bait) | ✅ `ai-paper-writing` 5D Reframing |
|---|---|---|
| **Title** | *PosGateFormer: A Novel Position-Aware Framework for Long-Context Understanding* | *How Does Evidence Position Inside Long Inputs Reshape Multi-Document QA and Retrieval?* |
| **Opening Move** | "LLMs have achieved remarkable success, yet long-context understanding remains challenging..." | **① Question Premise**: "If a context window accepts 128K tokens, can the model reliably use evidence placed anywhere inside it?" |
| **Core Test** | "Experiments show our method significantly outperforms baselines, proving deep comprehension." | **③④ Separate $H$ vs $H'$**: Hold input length and distractors fixed while varying evidence position, ruling out raw length/compute degradation. |
| **Claim Scope** | Stretches two tasks into "solving long-context understanding in LLMs." | **⑤ Calibrated Boundary**: Narrows "LLMs cannot understand long text" ➔ **"Across tested QA/retrieval tasks, accuracy is position-sensitive; benchmarks should report position curves alongside max window size."** |

---

### Showcase 2: Defusing Reviewer #2's Toughest Attack with a Surgical Rebuttal

> **Reviewer #2**: *"Your +3.8% gain comes from training on filtered pairs with longer context—not your proposed objective! Also, claiming in Sec 1 that your method 'eliminates hallucination' is completely unsupported."*

Instead of groveling, promising impossible last-minute 100-GPU runs, or arguing defensively, `rebuttal` mode maps the critique to **Dimension ④ ($H$ vs $H'$) and Dimension ⑤ (Scope)**, citing exact iso-budget rows and narrowing the single overclaimed sentence:

```markdown
**R2-W1 (Isolating objective vs. context/data budget).**
Table 3 (Row 2 vs. Row 4) holds the filtered training set, token budget (64K), and step count (50k) identical, varying only the training objective (+2.4 percentage points on Exact Match). Comparing Row 1 to Row 4 changes both the objective and data pipeline (+3.8 pp); we will label Row 1→4 explicitly as a combined system comparison.

**R2-W2 (Scope of the hallucination claim in Sec. 1).**
Agreed. Our evaluation measures unsupported answer spans in passage-grounded QA rather than open-ended generation. We will revise Sec. 1 (L42) from "eliminates hallucination" to "reduces unsupported answer spans by 19% relative under passage-grounded QA."
```

---

### Showcase 3: Catching Invisible Double-Blind Desk-Reject Traps 5 Minutes Before Deadline

Writing `\href{https://github.com/zhangsan-lab/icml27}{Anonymous Repository}` looks anonymous on the page—until a reviewer hovers over the link and the hidden PDF URI annotation reveals your lab's identity.

[`scripts/paper_preflight.py`](scripts/paper_preflight.py) audits compiled LaTeX builds **without compiling or executing TeX**:

```bash
python3 scripts/paper_preflight.py audit \
  --paper-dir ./my_icml_paper --tex main.tex --pdf main.pdf \
  --stage review --page-scope body --max-pages 8 \
  --output ./my_icml_paper/preflight.json
```

| Check Layer | Hidden Submission Killer Caught | Verdict | Why It Saves Papers |
|---|---|---|---|
| **Hidden PDF URIs** | Visible text says `Anonymous Repo`, but `pdfinfo -url` detects a `github.com` / `huggingface.co` URI on Page 2 | 🟡 `ADVISORY` | Prevents hover leaks; **logs only page & hostname in `preflight.json` so the report never leaks author paths** |
| **PDF Metadata** | Embedded PDF `Author` field still contains real author names | 🔴 `FAIL (Blocker)` | Stops automated double-blind desk rejection |
| **Fonts & Stale Builds** | Unembedded or Type 3 bitmap fonts in figures; `.pdf` older than edited `.tex`/`.bib` | 🔴 `FAIL` / `INCOMPLETE` | Prevents broken camera-ready rendering and uploading stale PDFs |
| **TeX & Bib Integrity** | `\todo{}` left inside `\input{}` files, undefined `\cite{}` keys, nested math `\section{Bounds on $\mathcal{O}(n^2)$}` | 🔴 `FAIL (Blocker)` | Full static audit with comment stripping and path-traversal protection |

---

## 🧭 Core Engine: 5D Narrative & Evidence-Locked Verbs

### 1. Five Dimensions Forward (`1 → 5`), Five Checks Backward (`5 → 1`)

| Dimension | Core Move | Question Your Manuscript Must Answer |
|---|---|---|
| **1. Improvement → Questioning** | Challenge an implicit premise | What default assumption do prior workflows rely on, and when does it crack? |
| **2. Method → Problem** | Center the scientific conflict | Whose concrete decision fails when that assumption breaks under real constraints? |
| **3. Application → Principle** | Extract a transferable rule | **Remove your module name and top score**—what relationship still transfers, and what breaks if this step is deleted? |
| **4. Results → Explanation** | Pit $H$ against rival $H'$ | Which iso-budget control separates $H$ from $H'$ (extra compute/data/tuning)? **What outcome would falsify $H$?** |
| **5. Island → Connection** | Define boundaries & action | Where is the claim supported, falsified, or untested—and what step should practitioners change tomorrow? |

Full fillable worksheet and abstract sentence frames: **[Five-Dimension Scientific Narrative Template](assets/five-dimension-template.md)**.

### 2. Evidence-Locked Verb Discipline (Zero Overclaiming)

| Evidence in Hand | Calibrated Academic Verb | Hard Boundary Enforced |
|---|---|---|
| Intuition / planned run | `We hypothesize ...` / `We will test ...` | Never report planned experiments as completed results |
| Single run / case study | `In this run ...` / `We observed ...` | No stability or statistical significance claims without multi-run variance |
| Co-moving proxy & metric | `The pattern is consistent with ...` | Correlation between two metrics never proves causal mediation |
| Single controlled ablation | `Under [controls], changing X changed Y by ...` | Showing $X$ helps ≠ knowing *why* it helps or generalizing out-of-domain |
| Mechanistic control / counterexample | `This comparison favors H over H′ under ...` | State held-fixed controls and remaining unexcluded explanations |
| Formal theorem & proof | `Under [assumptions], we prove ...` | Holds strictly within stated quantifiers; experiments only illustrate instances |

---

## 🧩 37-Line Progressive Architecture: 8 Routed Workflows

Bloated 4,000-line writing skills derail local edits. [`SKILL.md`](SKILL.md) is **37 lines**, loading only the exact module needed:

| Workflow | Trigger Scope | Deliverable & Guardrails | Module |
|---|---|---|---|
| `idea` | Novelty & decisive tests | Strip buzzwords; compare against closest work & simple baselines; design lowest-cost decisive test | [evidence-review.md](references/evidence-review.md) |
| `story` | Thesis & 5D spine | Single-sentence claim backed by current data + 5D table + explicit evidence gaps | [five-dimension-template.md](assets/five-dimension-template.md) |
| `write` | Drafting & restructuring | Methods, theory, systems, datasets/benchmarks, vision/RecSys/multimodal, or negative results | [transfer.md](references/transfer.md) |
| `polish` | Precision editing & trimming | **Drop-in replacement text only**; preserves numbers, signs, quantifiers, citations & LaTeX macros | [SKILL.md](SKILL.md) |
| `figure` | Figures, tables & result prose | Question-driven plot choice, independent error-bar units, clean tables & self-contained captions | [presentation.md](references/presentation.md) |
| `review` | NeurIPS/ICML peer review | Equation-code parity, 2×2 ablation fairness, leakage & external validity audit (non-destructive) | [evidence-review.md](references/evidence-review.md) |
| `rebuttal` | Author response | Preserves reviewer IDs; resolves misreadings via existing tables; narrows overclaims; zero fake promises | [evidence-review.md](references/evidence-review.md) |
| `preflight` | Submission & citation audit | Current venue rule check + `paper_preflight.py` mechanical/anonymity scan + 3-tier citation verification | [preflight.md](references/preflight.md) |

---

## ⚡ 10-Second Install & Copy-Paste Prompts

Works with **Codex CLI / Desktop**, **Claude Code**, **Antigravity**, **Cursor**, and any `SKILL.md`-compatible agent.

```bash
# Option 1: Install via skills CLI (Recommended)
npx skills add wp-a/ai-paper-writing

# Option 2: Clone into your shared or client skill directory
git clone https://github.com/wp-a/ai-paper-writing.git ~/.agents/skills/ai-paper-writing
# or for Claude Code:
git clone https://github.com/wp-a/ai-paper-writing.git ~/.claude/skills/ai-paper-writing
```

### High-Impact Prompts

```text
Use $ai-paper-writing to re-architect our paper from our code and experiment results using the 5D narrative:
strip away module names to test true scientific novelty, identify the strongest rival explanation (compute/data budget),
propose the single most decisive control experiment, and give the complete section-by-section paper structure.
```

```text
Use $ai-paper-writing to tighten and trim this LaTeX paragraph by ~20%:
remove filler phrases (delve, paradigm shift, it is worth noting), preserve every number, citation key, quantifier,
and LaTeX macro, and output only the drop-in replacement LaTeX.
```

---

## 🔗 Optional Companion: Verified Literature & Retraction Audit

`ai-paper-writing` runs **100% standalone** with zero required external services. For automated bibliography verification and prior-work discovery, pair it with:

- 🔎 **[Academic Paper Search (`wp-a/nature-academic-search`)](https://github.com/wp-a/nature-academic-search)** — Queries CrossRef, PubMed/MeSH, arXiv, OpenAlex, Europe PMC, Semantic Scholar, and ClinicalTrials.gov to catch hallucinated DOIs/titles and **Crossref Retraction Watch / PubMed retracted papers** before you cite them.

## License

[MIT License](LICENSE) © 2026 [wp-a](https://github.com/wp-a)
