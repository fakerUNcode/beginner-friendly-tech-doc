---
name: beginner-friendly-tech-doc
description: >-
  Write and audit beginner-friendly technical documentation, research tutorials,
  project plans, and companion interactive HTML demos with zero-assumption
  terminology expansion, onion-peeling formula breakdowns, explicit boundary
  disambiguation, adaptive light/dark UI, and automated pre-delivery checks.
---

# Beginner-Friendly Tech Doc

## Overview

`beginner-friendly-tech-doc` enforces a zero-assumption technical writing workflow distilled from real-world iterative doc reviews. It prevents a common failure mode in technical writing: dropping unexplained abbreviations, mode names, or mathematical operators that force readers to guess or flip back and forth.

Core writing philosophy:
1. **Zero-Assumption & Inline Expansion**: Include a centralized glossary table at the top, AND expand the first occurrence of every domain abbreviation in **every** subsequent paragraph, list item, and table row as `ABBR（English Full Name, 中文译名）`. Never drop an unfamiliar Chinese technical term, system mode, or math operator (e.g., `单一模式阈值`, `集合基数`, `裂项相消`, `双阈值迟滞`, `在线更新`) without an immediate plain-language explanation or everyday analogy.
2. **Onion-Peeling Formula Breakdown + Dual Anchoring**: Break every non-trivial formula into: physical meaning -> layer-by-layer inner-to-outer dissection -> concrete numerical example table -> everyday analogy -> proactive FAQ for counter-intuitive points.
3. **Explicit Boundary Disambiguation**: Proactively add comparison tables where readers confuse scales or concepts (e.g., half-width $W$ vs. total width $2W$, period step $\Omega$ vs. single slot, single-threshold mode switch vs. dual-threshold hysteresis).
4. **Co-located Runnable Code & Adaptive HTML Demos**: Pair derivations with zero-dependency runnable snippets and, when dynamic behavior matters, self-contained HTML demos supporting OS-adaptive light/dark themes (`prefers-color-scheme` + 3-way toggle).
5. **Automated Pre-Delivery Gate**: Run `scripts/doc_audit.py` before delivering any Markdown doc or HTML demo.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `pathlib`). No third-party packages required.
- **Node.js** (`node --check`, optional): used automatically by `audit-html` when available to syntax-check inline `<script>` blocks.

## Quick Start

1. Draft or revise your Markdown document following the 5-step workflow below and the templates in [references/writing_templates.md](references/writing_templates.md).
2. Run the Markdown audit before finishing:
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --output audit_md.json
   ```
3. If the document includes an interactive HTML demo (built with [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md)), run the HTML audit:
   ```bash
   python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
   ```

## Workflow

### 1. Establish the Centralized Glossary
- Place a `## 术语对照` table near the top of the document covering every domain abbreviation, protocol name, and key system concept (`缩写 / 术语 | 英文全称 | 中文译名`).

### 2. Write with Zero-Assumption Inline Expansion
- In **every** paragraph, standalone bullet, and table row after the glossary, expand the first occurrence of any domain abbreviation using `缩写（英文全称，中文译名）`.
- Whenever an unfamiliar Chinese technical term, state/mode name, or mathematical operator appears, immediately follow it with a one-sentence plain-language explanation or concrete analogy.

### 3. Dissect Formulas Using the Onion-Peeling Pattern
- Use the 5-part block from [references/writing_templates.md](references/writing_templates.md):
  1. One-sentence physical meaning of the left-hand side.
  2. Layer-by-layer breakdown from innermost expression to outermost operator.
  3. Concrete numerical table plugging in representative values.
  4. Everyday analogy.
  5. Proactive FAQ addressing counter-intuitive behavior.

### 4. Add Explicit Confusion-Prevention Tables
- Whenever two quantities share units or symbols (e.g., single slot vs. period step $\Omega$ vs. half-width $W$ vs. full width $2W$), insert a compact inequality showing containment order and a 4-column comparison table (`概念 | 数学记号 | 物理含义 | 生活类比`).

### 5. Build Adaptive Companion Demos & Run Automated Audits
- For interactive HTML demos, follow [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) (CSS variables for light/dark, `prefers-color-scheme: dark`, `[data-theme]` toggle, `matchMedia` listener repainting SVGs).
- Run `doc_audit.py audit-md` and `doc_audit.py audit-html`, inspect the JSON reports, and fix all reported issues until exit code is `0`.

## CLI Reference

### `audit-md`
Audits a Markdown document for unexpanded abbreviations (auto-extracted from the document's glossary table plus optional `--terms` JSON) and flags potentially unexplained technical terms/operators.
- `--output <path>` (**required**): Path to write the JSON audit report.
- `--terms <path>` (optional): JSON file containing a list of additional abbreviations to enforce.
- `--strict-jargon` (optional): Treat unexplained high-risk Chinese jargon warnings as exit-code-1 failures as well.

### `audit-html`
Audits a standalone HTML demo for adaptive light/dark theme support, `getElementById`/handler consistency, and inline JS syntax (`node --check` if available).
- `--output <path>` (**required**): Path to write the JSON audit report.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **Abbreviation not checked**: Ensure it is listed in the document's `术语对照` table or passed via `--terms`.
- **`node` not found during `audit-html`**: The script records `"node_check": "skipped (node not found)"` in the JSON report while still completing theme and DOM/handler consistency checks.
