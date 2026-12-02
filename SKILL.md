---
name: beginner-friendly-tech-doc
description: >-
  Comprehensive engineering and documentation skill: write and audit
  beginner-friendly technical documentation, research tutorials, experiment
  stage reports, mechanism-first PPT decks, modular+line-by-line annotated code,
  and Optical Acrylic interactive HTML demos; enforce theme-first exposition
  (what problem we solve & how), separation of abstract algorithm docs from
  in-source code explanations, universally portable Markdown (no blockquote-nested
  tables or Typora-specific syntax), zero-regression coding, global Git governance
  (pre-commit -> PR Squash & Merge), and China mirror-first downloading.
---

# Beginner-Friendly Tech Doc

## Overview

`beginner-friendly-tech-doc` enforces a **Theme-First, Mechanism-Driven, Code-In-Source** technical writing and engineering workflow. It prevents four common failures:
1. **Prose failure（术语与表达失效）**: dropping unexplained abbreviations, mode names, or math operators that force readers to guess or flip back and forth.
2. **Aimless structure & missing narrative thread（主线缺失与突兀切入失效）**: jumping straight into a random detail or module without first anchoring the reader in **"what overarching problem are we solving, where does this stage sit, and what abstract method solves it?"**
3. **Code-dumping in docs instead of annotating code（文档与代码职责倒置失效）**: stuffing dense function signatures, line-number tables, and raw code walks into Markdown prose—making the report dry and unreadable—while leaving the actual source files sparsely commented.
4. **Demo UI failure（交互演示失效）**: producing flat, generic SaaS-card AI templates with cramped SVG labels, broken state synchronization, unguarded slider constraints, or dark-only hardcoding.

Core philosophy (v3):
1. **Theme-First Narrative Spine（全文主线贯穿：我们在解决什么？用什么方法解决？）**: Every document and every section MUST stay anchored to the overarching research/engineering goal. Open by stating **(a) Global Goal（全局总目标）→ (b) Bottleneck Inherited from Previous Stage（上阶段遗留的核心难题）→ (c) This Stage's Core Question & Abstract Solution（本阶段要解决什么、用什么思想解决）**, connect every section with explicit causal transitions, and close by answering the opening question and bridging to the next stage.
2. **Exposition & Abstract Algorithm First in Docs（文档以演说、知识与抽象算法思想为主）**: Write Markdown reports like a master lecturer explaining **scientific principles, physical/statistical intuition, abstract algorithmic ideas, mathematical trade-offs, and causal interpretation of experimental evidence**. Do **NOT** bloat Markdown reports with sprawling code walkthroughs, raw function/variable contract dumps, or line-by-line code recitals—keep only a concise **Module-Level Code Navigation Index** pointing to the heavily annotated source files.
3. **Shift Code Explanation Into Source Files（代码解释转嫁到编程部分：模块化 + 逐行语法/释义/原理注释）**: Follow [references/code_annotation_standard.md](references/code_annotation_standard.md) to place all code-level explanations directly inside the source files—combining **module/section architectural headers** with **line-by-line tri-partite comments (【语法】Syntax + 【释义】Plain Meaning + 【原理】Algorithm/Physical Rationale)**, verified via AST equivalence for zero regression.
4. **Zero-Assumption & Inline Expansion（零前置假设与随文即时释义）**: Include a centralized glossary table at the top, AND expand the first occurrence of every domain abbreviation in **every** subsequent paragraph, list item, and table row as `ABBR（English Full Name，中文译名）`. Never drop an unfamiliar Chinese technical term, system mode, or math operator without an immediate plain-language explanation or everyday analogy.
5. **Scientific Principle Closed-Loop & Onion-Peeling Formulas（科学原理闭环 + 公式剥洋葱 + 易混边界辨析）**: Never leave any proposed method (like `Proposed`), loss function, or baseline as an unexplained label. Close **Identity → Why It Breaks → Abstract Algorithm & Onion-Peeling Formula → Trade-off & Failure Boundary**, and insert explicit confusion-prevention tables wherever scales or concepts overlap.
6. **Optical Acrylic & Studio Lighting Interactive Demos（光学厚磨砂亚克力交互演示）**: Build standalone HTML demos using [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md)—layered Depth Plane, 135° studio lighting, positive/negative depth differentiation, light/dark dual themes, and zero-bug state-machine engineering.
7. **Automated & Runtime Pre-Delivery Gate（自动化与真机运行时质检门禁）**: Run `scripts/doc_audit.py` on Markdown (`--strict-jargon --check-depth`), HTML demos (`audit-html`), and annotated source code (`audit-code`), AND verify live interactive HTML in `chrome-devtools` MCP when available.
8. **Mechanism-First PPT Philosophy（算法机制导向 PPT 编写哲学）**: Follow [references/mechanism_first_ppt_philosophy.md](references/mechanism_first_ppt_philosophy.md)—showcase only core problem, core mechanism, and primary evidence with zero system bloat.
9. **Zero-Regression Coding, Git Governance & China Mirror-First Rule（零回归编程、Git 治理与境内镜像优先）**: Follow [references/engineering_and_git_guardrails.md](references/engineering_and_git_guardrails.md)—regression-first verification, anonymous `*@users.noreply.github.com` commits, secret blocking, protected `main` via `pre-commit -> GitHub PR (Squash & Merge)`, and China mainland mirror-first package downloads (ask before non-mirror fallback).
10. **Universal Portable Markdown & Anti-Fragile-Nesting Rule（通用兼容 Markdown 与禁止非常规嵌套准则）**: Every generated Markdown document MUST use **maximally portable CommonMark + GFM + standard KaTeX/LaTeX syntax** so it renders cleanly across GitHub, VS Code, Obsidian, Typora, ColaMD, Pandoc, and other mainstream editors:
    - **Avoid blockquote-nested tables & fragile block nesting（禁止引用嵌套表格等非常规表达）**: Do **NOT** put GFM tables (`> | ... |`), display math blocks (`> $$...$$`), or complex multi-block structures inside blockquotes (`>`). Close the blockquote first, add a blank line, and place standard top-level GFM tables and standalone `$$...$$` display math blocks directly below it.
    - **Portable math & inline syntax only（仅用普适公式与标准格式，拒绝软件私有写法）**: Use standard inline math `$...$` (no space immediately inside `$`, no `\(...\)` or `\[...\]` unless required by a target platform) and standalone-line `$$` fenced display blocks (never `> $$` or bare `\begin{equation}` without `$$`). Do **NOT** use Typora-proprietary or editor-specific extensions such as `[TOC]`, `==highlight==`, `^sup^`, `~sub~`, or custom callout directives; use standard `**bold**`, `*italic*`, `` `code` ``, fenced ` ```lang `, standard GFM tables, and standard HTML `<sup>`/`<sub>` when superscript/subscript is needed outside LaTeX math.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `ast`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `pathlib`).
- **Node.js** (`node --check`, optional): used automatically by `audit-html` to syntax-check inline `<script>` blocks.
- **Referenced Skills (MUST reuse when applicable)**:
  - `frontend-design`: Use alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) for interactive HTML demos.
  - `chrome-devtools` (MCP): Use for live runtime verification of interactive HTML demos.
  - `generative_ui`: Use instead of standalone `.html` files only when the user specifically requests a compact (`<= 450px`) inline chat widget.

## Quick Start

1. Annotate source code following [references/code_annotation_standard.md](references/code_annotation_standard.md) and audit:
   ```bash
   python scripts/doc_audit.py audit-code path/to/module.py --output audit_code.json
   ```
2. Draft or revise Markdown following the Theme-First Exposition workflow and [references/writing_templates.md](references/writing_templates.md), then audit:
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --check-depth --output audit_md.json
   ```
3. Build any companion interactive HTML demo following [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) + `frontend-design`, then audit:
   ```bash
   python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
   ```

## Workflow

### 1. Anchor the Overarching Theme First (What Problem & What Method?)
- Never jump cold into a subsystem detail. Open every document with **Template 5 (Theme-First Narrative Anchor)**: Global Mission → Previous-Stage Gap → This Stage's Core Problem & Abstract Method. Ensure every subsequent section opens with a causal link back to this central question.

### 2. Establish Centralized Glossary & Zero-Assumption Inline Expansion
- Place a `## 术语对照` (or `## 集中专业术语与缩写对照表`) table near the top, terminated by `---`.
- In **every** subsequent paragraph, bullet, and table row, expand the first occurrence of every glossary abbreviation as `缩写（英文全称，中文译名）`, and immediately explain unfamiliar Chinese technical terms or math operators in plain language.

### 3. Deliver Lecture-Style Exposition of Principles & Abstract Algorithms
- Use **Template 4** whenever introducing a proposed scheme (e.g., `Proposed`) or baseline family so its identity, motivation, delta, and boundary are unmistakable.
- Apply **Template 1 (Onion-Peeling Formula Breakdown)**, **Template 2 (Confusion-Prevention Boundary Table)**, and **Template 3 (Decision / Mechanism Table)** to illuminate mathematical and algorithmic ideas intuitively.
- Keep Markdown syntax **100% universally portable**: never nest tables (`> | ... |`) or display math (`> $$...$$`) inside blockquotes, and never rely on Typora-proprietary syntax (`[TOC]`, `==highlight==`, `^sup^`, `~sub~`). Place tables and `$$...$$` display equations as standalone top-level blocks with blank lines around them.
- Keep prose focused on **knowledge and abstract algorithms**—do NOT dump function-by-function code specs or raw variable traces into Markdown.

### 4. Attribute Experimental Evidence to Abstract Mechanisms & Honest Boundaries
- Use **Template 6 (Causal Metric-to-Mechanism Attribution Table)** to connect every key metric gain, cost, and negative result directly to the underlying **algorithmic mechanism and physical law**, and close with a crisp bridge to the next stage plus a compact **Module-Level Code Navigation Index**.

### 5. Put Code Explanations Where They Belong: Modular + Line-by-Line Source Comments
- Follow [references/code_annotation_standard.md](references/code_annotation_standard.md) inside the actual `.py` / source files: file-level problem & algorithm overview + modular section headers + line-by-line `【语法】/【释义】/【原理】` comments, verified with `py_compile` + AST equivalence (zero logic change).

### 6. Build Optical Acrylic Interactive Demos & Run Pre-Delivery Gates
- Follow [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) for any HTML demo.
- Run `doc_audit.py` (`audit-md --strict-jargon --check-depth`, `audit-code`, `audit-html`) and fix all issues until `passed: true`.

## CLI Reference

### `audit-md`
Audits a Markdown document for inline abbreviation expansion, unexplained jargon, and (with `--check-depth`) Theme-First exposition completeness:
- `--output <path>` (**required**): Output JSON report path.
- `--terms <path>` (optional): JSON list of extra abbreviations to enforce.
- `--strict-jargon` (optional): Fail if unexplained high-risk Chinese jargon warnings exist.
- `--strict-portability` (optional): Fail if non-portable Markdown patterns exist (blockquote-nested tables `> | ... |`, blockquote-nested `$$`, Typora-proprietary `[TOC]` / `==...==` / `^sup^` / `~sub~`, or non-standard `\(...\)` / `\[...\]`).
- `--check-depth` (optional): Verify (1) overarching problem & method theme spine, (2) scientific principle / abstract algorithm / formula dissection, (3) causal attribution & trade-off/failure boundaries, and (4) concise module-level source navigation index.

### `audit-code`
Audits a Python source file for syntax validity (`py_compile`), module-level architectural docstring, modular section headers, and line-by-line tri-partite explanatory comment coverage (`--min-comment-ratio`, default `0.15`).
- `--output <path>` (**required**): Output JSON report path.

### `audit-html`
Audits a standalone HTML demo for Optical Acrylic & dual-theme tokens, offline quality, SVG `viewBox`, DOM/handler integrity, and `node --check` JS syntax.
- `--output <path>` (**required**): Output JSON report path.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **Document feels bloated with code details or starts abruptly**: Move all syntax/variable/line-level explanation into the source file using [references/code_annotation_standard.md](references/code_annotation_standard.md), rewrite the opening around "What are we solving & how?", and keep only abstract algorithm flow + a short source index in Markdown.
- **SVG text overlapping when bars are narrow**: Move value labels above bars with alternating offsets or tooltips and enforce minimum bar spacing inside `viewBox`.
