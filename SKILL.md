---
name: beginner-friendly-tech-doc
description: >-
  Write and audit beginner-friendly technical documentation, research tutorials,
  project plans, and companion interactive HTML demos with zero-assumption
  terminology expansion, onion-peeling formula breakdowns, explicit boundary
  disambiguation, studio-grade adaptive light/dark UI, and automated
  pre-delivery verification.
---

# Beginner-Friendly Tech Doc

## Overview

`beginner-friendly-tech-doc` enforces a zero-assumption technical writing and interactive demo engineering workflow. It prevents two common failures:
1. **Prose failure**: dropping unexplained abbreviations, mode names, or math operators that force readers to guess or flip back and forth.
2. **Demo UI failure**: producing cliché "SaaS-card" AI templates with cramped SVG labels, broken state synchronization, unguarded slider constraints, or dark-only hardcoding.

Core philosophy:
1. **Zero-Assumption & Inline Expansion**: Include a centralized glossary table at the top, AND expand the first occurrence of every domain abbreviation in **every** subsequent paragraph, list item, and table row as `ABBR（English Full Name, 中文译名）`. Never drop an unfamiliar Chinese technical term, system mode, or math operator without an immediate plain-language explanation or everyday analogy.
2. **Onion-Peeling Formula Breakdown + Dual Anchoring**: Break every non-trivial formula into physical meaning -> inner-to-outer layer dissection -> concrete numerical table -> everyday analogy -> proactive FAQ.
3. **Explicit Boundary Disambiguation**: Add comparison tables wherever quantities share units or scales (e.g., half-width $W$ vs. total width $2W$, period step $\Omega$ vs. single slot).
4. **Studio-Grade Adaptive Interactive Demos (Never Generic AI Templates)**: Design interactive HTML demos with intentional editorial/laboratory aesthetics, responsive typography, theme-aware vector/canvas charts, strict state-machine integrity, and live OS light/dark synchronization.
5. **Automated & Runtime Pre-Delivery Gate**: Run `scripts/doc_audit.py` on Markdown and HTML files, AND verify live rendered interactions in a real browser (using `chrome-devtools` MCP when available) before delivery.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `pathlib`).
- **Node.js** (`node --check`, optional): used automatically by `audit-html` to syntax-check inline `<script>` blocks.
- **Referenced Skills (MUST reuse when applicable)**:
  - `frontend-design`: Required during the 2-pass visual design planning of any standalone interactive HTML demo to avoid cliché AI-generated SaaS-card defaults and establish intentional palette, typography, and layout hierarchy.
  - `chrome-devtools` (MCP): Recommended for live runtime verification of interactive HTML demos (checking zero `console.error`/exceptions, responsive layout without horizontal overflow, SVG text overlap, tab switching, slider interactions, and light/dark theme switching).
  - `generative_ui`: Use instead of standalone `.html` files when the user specifically wants a compact (`<= 450px`) inline chat widget.

## Quick Start

1. Draft or revise Markdown following the 5-step workflow and [references/writing_templates.md](references/writing_templates.md).
2. Run Markdown audit:
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --output audit_md.json
   ```
3. Design any companion interactive HTML demo in **two passes** using `frontend-design` + [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md), then run HTML audit:
   ```bash
   python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
   ```
4. If `chrome-devtools` MCP is available, open the local HTML file in a real browser, click through every tab/control, toggle light/dark themes, and confirm zero console errors or overlapping SVG labels.

## Workflow

### 1. Establish the Centralized Glossary
- Place a `## 术语对照` table near the top of the document covering every domain abbreviation, protocol name, and key system concept (`缩写 / 术语 | 英文全称 | 中文译名`).

### 2. Write with Zero-Assumption Inline Expansion
- In **every** paragraph, standalone bullet, and table row after the glossary, expand the first occurrence of any domain abbreviation using `缩写（英文全称，中文译名）`.
- Whenever an unfamiliar Chinese technical term, state/mode name, or mathematical operator appears, immediately follow it with a one-sentence plain-language explanation or concrete analogy.

### 3. Dissect Formulas Using the Onion-Peeling Pattern
- Use the 5-part block from [references/writing_templates.md](references/writing_templates.md): physical meaning -> layer-by-layer inner-to-outer breakdown -> numerical table -> everyday analogy -> proactive FAQ.

### 4. Add Explicit Confusion-Prevention Tables
- Whenever two quantities share units or symbols, insert a containment inequality and a 4-column comparison table (`概念 | 数学记号 | 物理含义 | 生活类比`).

### 5. Design & Verify Interactive HTML Demos (Two-Pass + Bug-Free Engineering)
Follow [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) strictly:
- **Pass 1 — Visual & Information Architecture (with `frontend-design`)**:
  - Reject generic AI defaults (no identical gradient-washed SaaS cards everywhere, no middle-dot badge soup, no all-caps eyebrow clutter, no cramped labels).
  - Define 4–6 intentional light & dark semantic tokens, crisp editorial/scientific typography (`tabular-nums` for live numbers, `< 80ch` prose measure), and a clear visual focal point (the live simulation stage comes first, controls support it cleanly).
- **Pass 2 — State-Machine & Chart Engineering**:
  - Centralize state in one `state` object; clamp coupled parameters (e.g., `qMinus < qPlus`, `wMin <= w <= wMax`), clear timers cleanly (`clearInterval`), and re-render the active tab whenever theme or state changes.
  - Design SVG/Canvas charts with explicit margins, collision-free label placement (rotate, stagger, or place labels outside narrow bars; never cram long Chinese strings inside narrow `<rect>` bars), responsive `viewBox`, and crisp axis ticks + legends.
  - Support `prefers-color-scheme` + 3-way `auto / light / dark` switcher + `matchMedia` live repaint.
- **Pass 3 — Automated + Runtime Verification**:
  - Run `doc_audit.py audit-html` (must pass `node --check`, zero missing IDs/handlers, theme hooks, `tabular-nums`, and zero hardcoded dark-only JS SVG colors).
  - Verify live in `chrome-devtools` MCP (tab switch, slider drag, reset/auto-play, light/dark toggle, console error check, and visual inspection).

## CLI Reference

### `audit-md`
Audits a Markdown document for unexpanded abbreviations and potentially unexplained technical terms/operators.
- `--output <path>` (**required**): Path to write the JSON audit report.
- `--terms <path>` (optional): JSON file containing a list of additional abbreviations to enforce.
- `--strict-jargon` (optional): Treat unexplained high-risk Chinese jargon warnings as exit-code-1 failures.

### `audit-html`
Audits a standalone HTML demo for:
- Adaptive light/dark theme tokens (`color-scheme`, `prefers-color-scheme: dark`, `data-theme`, `matchMedia` live listener).
- Zero un-themed dark hex colors hardcoded in `<script>` SVG/Canvas drawing code.
- Zero external Tailwind CDN runtime dependency (`cdn.tailwindcss.com` breaks offline).
- `getElementById` / inline event-handler integrity and `node --check` JS syntax check.
- Presence of `tabular-nums` for numeric stability and explicit `aria-label` / keyboard focus styles.
- `--output <path>` (**required**): Path to write the JSON audit report.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **SVG text overlapping when bars are narrow**: Move value labels above bars with alternating vertical offsets or hover tooltips, abbreviate tick labels cleanly, and enforce minimum bar spacing inside `viewBox`.
- **Charts look blurry or clipped after switching tabs**: Never measure `getBoundingClientRect()` on a `display: none` tab; use fixed logical `viewBox` coordinates or re-render after removing the hidden class.
