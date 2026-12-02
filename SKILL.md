---
name: beginner-friendly-tech-doc
description: >-
  Comprehensive engineering and documentation skill: write and audit
  beginner-friendly technical documentation, research tutorials, experiment
  stage reports, mechanism-first PPT decks, and Optical Acrylic interactive HTML
  demos; AND enforce global zero-regression coding discipline, workspace Git
  governance (noreply commits, secret blocking, protected main via pre-commit ->
  GitHub PR Squash & Merge), and China mainland mirror-first package/tool
  downloading (always ask the user before falling back to non-mirror upstreams).
---

# Beginner-Friendly Tech Doc

## Overview

`beginner-friendly-tech-doc` enforces a zero-assumption technical writing, code-to-science walkthrough, and interactive demo engineering workflow. It prevents three common failures:
1. **Prose failure（术语与表达失效）**: dropping unexplained abbreviations, mode names, or math operators that force readers to guess or flip back and forth.
2. **Mechanism & code-fragment failure（科学原理与程序片段化失效）**: explaining vocabulary clearly while still throwing bare module names, class names, or opaque labels (such as an unexplained `Proposed` method) at the reader—without walking through *why the scientific mechanism works mathematically/physically*, *how the program actually executes end-to-end*, or *which code branch produced each experimental number*.
3. **Demo UI failure（交互演示失效）**: producing flat, generic SaaS-card AI templates with cramped SVG labels, broken state synchronization, unguarded slider constraints, or dark-only hardcoding.

Core philosophy:
1. **Zero-Assumption & Inline Expansion（零前置假设与随文即时释义）**: Include a centralized glossary table at the top, AND expand the first occurrence of every domain abbreviation in **every** subsequent paragraph, list item, and table row as `ABBR（English Full Name，中文译名）`. Never drop an unfamiliar Chinese technical term, system mode, or math operator without an immediate plain-language explanation or everyday analogy.
2. **Scientific Principle Closed-Loop（科学原理四步闭环）**: Never leave any proposed method, loss function, statistical test, or baseline as an unexplained name. Always close the 4-step loop: **(a) Identity & Naming（它到底叫什么、解决什么问题、相对基线改了哪几块）→ (b) First-Principles Motivation（原方案在物理/统计上为什么必然失效）→ (c) Full Mathematical & Algorithmic Mechanism（完整输入→变换→输出推演）→ (d) Trade-off & Failure Boundary（收益条件、资源代价与负结果边界）**.
3. **End-to-End Program Execution Walkthrough（端到端程序执行流与数据走查）**: Never stop at citing filenames or class names (`foo.py`, `BarScheduler`). Every engineering or experiment report MUST trace the real executable program from entry script to final output: **(a) Call Graph & Runtime Pipeline（脚本入口 → 类初始化 → 主循环/回调调用顺序）**, **(b) Data Contract & State Anatomy（关键数据结构、张量维度、物理量纲与归一化常数）**, **(c) Single-Step Concrete Trace（拿一条真实样本/一个真实时隙逐分支走完代码逻辑）**, and **(d) Causal Result Attribution（把实验表里的每个数字变化反推到具体公式与代码分支）**.
4. **Onion-Peeling Formula Breakdown + Explicit Boundary Disambiguation（公式剥洋葱 + 易混边界显式纠偏）**: Break every non-trivial formula into physical meaning → inner-to-outer layer dissection → concrete numerical table → everyday analogy → proactive FAQ; add containment inequalities and comparison tables wherever quantities share units, symbols, or conceptual overlap.
5. **Optical Acrylic & Studio Lighting Interactive Demos（光学厚磨砂亚克力交互演示）**: Build standalone HTML demos using the **Optical Acrylic & Studio Lighting（光学厚磨砂亚克力与定向摄影棚光影）** system in [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md)—featuring a layered Depth Plane (grid + watermark + backlight silhouettes + frosted grain), 135° directional rim lighting, positive/negative depth differentiation (floating quartz sidebar + milled recessed tracks + spring tactile switches), full light/dark dual themes, and zero-bug state-machine engineering.
6. **Automated & Runtime Pre-Delivery Gate（自动化与真机运行时质检门禁）**: Run `scripts/doc_audit.py` on Markdown (including `--strict-jargon` and `--check-depth` for engineering/experiment reports) and HTML files, AND verify live rendered interactions in a real browser (`chrome-devtools` MCP when available) before delivery.
7. **Mechanism-First PPT Philosophy（算法机制导向 PPT 编写哲学）**: When building technical or research PPT decks, follow [references/mechanism_first_ppt_philosophy.md](references/mechanism_first_ppt_philosophy.md)—showcase **only the core problem and core method**, making the **mechanism and algorithm** crystal clear, and **never write bloated system/architecture/engineering walkthroughs**.
8. **Zero-Regression Coding & Global Git Governance（零回归编程与全局 Git 治理准则）**: Follow [references/engineering_and_git_guardrails.md](references/engineering_and_git_guardrails.md) on every code change and repository—guarantee all baseline functionality and previously fixed bugs never regress (regression-first full test verification), enforce anonymous `*@users.noreply.github.com` commits & secret blocking (`pre-commit` hook), protect `main` via `pre-commit -> GitHub PR (Squash & Merge)` (`pre-push` hook), and bootstrap any new repo via `scripts/install_git_guardrails.py`.
9. **China Mainland Mirror-First Download Rule（中国境内镜像优先下载准则）**: Follow [references/engineering_and_git_guardrails.md](references/engineering_and_git_guardrails.md) whenever downloading software packages, tools, or model weights—always prefer China mainland mirrors (Tsinghua TUNA, Aliyun, USTC, `npmmirror`, `hf-mirror.com`, ModelScope, `goproxy.cn`, `rsproxy.cn`). Whenever a non-mirror upstream server MUST be used, **always ask the user first** before downloading so the user retains proximity-speed advantages.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `pathlib`).
- **Node.js** (`node --check`, optional): used automatically by `audit-html` to syntax-check inline `<script>` blocks.
- **Referenced Skills (MUST reuse when applicable)**:
  - `frontend-design`: Use alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) during the 2-pass visual & layout planning of any interactive HTML demo.
  - `chrome-devtools` (MCP): Use for live runtime verification of interactive HTML demos (zero `console.error`, responsive desktop/mobile layout, tab switching, slider/playback controls, SVG label legibility, and light/dark switching).
  - `generative_ui`: Use instead of standalone `.html` files only when the user specifically requests a compact (`<= 450px`) inline chat widget.

## Quick Start

1. Draft or revise Markdown following the 7-step workflow and [references/writing_templates.md](references/writing_templates.md).
2. Run Markdown audit (add `--check-depth` for experiment/engineering reports):
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --check-depth --output audit_md.json
   ```
3. Build any companion interactive HTML demo following [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) + `frontend-design`, then run HTML audit:
   ```bash
   python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
   ```
4. If `chrome-devtools` MCP is available, open the local HTML file in a real browser, exercise every control and theme toggle, and confirm zero console errors or overlapping labels.

## Workflow

### 1. Establish the Centralized Glossary
- Place a `## 术语对照` (or `## 集中专业术语与缩写对照表`) table near the top of the document covering every domain abbreviation, protocol name, and key system concept (`缩写 / 术语 | 英文全称 | 中文译名`), terminated by `---`.

### 2. Write with Zero-Assumption Inline Expansion
- In **every** paragraph, standalone bullet, and table row after the glossary, expand the first occurrence of any domain abbreviation using `缩写（英文全称，中文译名）`.
- Whenever an unfamiliar Chinese technical term, state/mode name, or mathematical operator appears, immediately follow it with a one-sentence plain-language explanation or concrete analogy.

### 3. Close the Scientific Principle Loop (Identity → Why → How → Boundary)
- Whenever introducing a proposed algorithm (especially labels like `Proposed`), statistical detector, loss function, or simulator model, use **Template 4** from [references/writing_templates.md](references/writing_templates.md) to define:
  - What exact system it refers to (full name + architectural delta over baselines);
  - Why naive approaches fail physically/statistically;
  - The full mathematical & control mechanism;
  - Quantified trade-offs, negative results, and operating boundaries.

### 4. Dissect Formulas & Disambiguate Confusable Quantities
- For every non-trivial equation, apply the 5-part **Onion-Peeling Formula Breakdown** (**Template 1**): physical meaning → inner-to-outer dissection → concrete numerical table → everyday analogy → proactive FAQ.
- Wherever two quantities share units, symbols, or conceptual overlap, insert a **Confusion-Prevention Boundary Table** (**Template 2**).

### 5. Walk Through the Complete Program Execution Flow (No Bare Code Fragments!)
- For every engineering/experiment report, use **Template 5** from [references/writing_templates.md](references/writing_templates.md):
  - Draw the end-to-end **Module Call Graph & Execution Pipeline** (`entry script → initialization → slot/epoch loop → hooks/callbacks → artifact output`);
  - Document the **Data Contract & State Anatomy** (exact tensor shapes, units, normalization constants, key class fields, and I/O types verified against real source code);
  - Walk through a **Single-Step / Single-Packet Concrete Execution Trace** showing actual variable values across branches.

### 6. Attribute Experimental Numbers Back to Code Branches & Physical Causes
- Never dump result tables with only superficial commentary ("X improved by 30%"). Use **Template 6** from [references/writing_templates.md](references/writing_templates.md) to trace each key experimental number—including costs and negative results—back to the exact equation, physical law, and code branch that produced it.

### 7. Build Optical Acrylic Interactive Demos & Verify
Follow [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) strictly:
- **Layer 1 — Depth Plane & Grain**: Coordinate grid backdrop, oversized monospace bleeding watermark, soft backlight silhouettes, and procedural SVG frosted-noise overlay.
- **Layer 2 — Quartz Dock & Milled Console**: Floating frosted-quartz left sidebar (`floating-sidebar` + theme pill toggle), top view header with recessed segmented pill switcher (`subtab-segmented-control`), and recessed tracks (`--recess-inner-shadow`) contrasting with elevated acrylic cards and tactile micro-switches (`--ease-spring`).
- **Layer 3 — State-Machine & Chart Engineering**: Single source of truth `state`, clamped coupled parameters, clean `clearInterval` lifecycle, `tabular-nums` on all live readouts, collision-free SVG/Canvas labels, and `prefers-reduced-motion` support.
- **Layer 4 — Automated + Runtime Verification**: Run `doc_audit.py audit-html` and inspect live in `chrome-devtools` MCP across light/dark modes and desktop/mobile viewports.

## CLI Reference

### `audit-md`
Audits a Markdown document for unexpanded abbreviations, potentially unexplained technical terms/operators, and (optionally) scientific/programmatic explanation depth.
- `--output <path>` (**required**): Path to write the JSON audit report.
- `--terms <path>` (optional): JSON file containing a list of additional abbreviations to enforce.
- `--strict-jargon` (optional): Treat unexplained high-risk Chinese jargon warnings as exit-code-1 failures.
- `--check-depth` (optional): Enforce structural depth checks for engineering/experiment reports—verifying presence of (1) scientific principle / formula breakdown, (2) end-to-end program execution flow / call graph, (3) data contract / concrete trace, and (4) trade-off / failure boundary & causal attribution.

### `audit-html`
Audits a standalone HTML demo for:
- **Optical Acrylic & Dual-Theme System**: `color-scheme`, `prefers-color-scheme: dark`, `data-theme="dark"`, `matchMedia` live listener, `backdrop-filter`, `--recess-inner-shadow` (positive/negative depth), and `prefers-reduced-motion`.
- **Offline & Engineering Quality**: Zero `cdn.tailwindcss.com` dependency, `tabular-nums` numeric alignment, SVG `viewBox`, zero hardcoded dark hex colors in JS, `getElementById`/handler integrity, and `node --check` JS syntax check.
- `--output <path>` (**required**): Path to write the JSON audit report.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **Report reads like a glossary + result dump**: Apply Templates 4, 5, and 6 and run `audit-md --strict-jargon --check-depth` to guarantee every algorithm name and code file is unpacked into an end-to-end scientific and programmatic walkthrough.
- **SVG text overlapping when bars are narrow**: Move value labels above bars with alternating vertical offsets or hover tooltips, abbreviate tick labels cleanly, and enforce minimum bar spacing inside `viewBox`.
- **Charts look blurry or clipped after switching tabs**: Never measure `getBoundingClientRect()` on a `display: none` tab; use fixed logical `viewBox` coordinates or re-render after removing the hidden class.
