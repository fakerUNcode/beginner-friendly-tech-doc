---
name: beginner-friendly-tech-doc
description: >-
  Write and audit beginner-friendly technical documentation, research tutorials,
  project plans, and companion interactive HTML demos with zero-assumption
  terminology expansion, onion-peeling formula breakdowns, explicit boundary
  disambiguation, Optical Acrylic studio-grade adaptive light/dark UI, and
  automated pre-delivery verification.
---

# Beginner-Friendly Tech Doc

## Overview

`beginner-friendly-tech-doc` enforces a zero-assumption technical writing and interactive demo engineering workflow. It prevents two common failures:
1. **Prose failure**: dropping unexplained abbreviations, mode names, or math operators that force readers to guess or flip back and forth.
2. **Demo UI failure**: producing flat, generic SaaS-card AI templates with cramped SVG labels, broken state synchronization, unguarded slider constraints, or dark-only hardcoding.

Core philosophy:
1. **Zero-Assumption & Inline Expansion**: Include a centralized glossary table at the top, AND expand the first occurrence of every domain abbreviation in **every** subsequent paragraph, list item, and table row as `ABBR（English Full Name, 中文译名）`. Never drop an unfamiliar Chinese technical term, system mode, or math operator without an immediate plain-language explanation or everyday analogy.
2. **Onion-Peeling Formula Breakdown + Dual Anchoring**: Break every non-trivial formula into physical meaning -> inner-to-outer layer dissection -> concrete numerical table -> everyday analogy -> proactive FAQ.
3. **Explicit Boundary Disambiguation**: Add comparison tables wherever quantities share units or scales (e.g., half-width $W$ vs. total width $2W$, period step $\Omega$ vs. single slot).
4. **Optical Acrylic & Studio Lighting Interactive Demos**: Build standalone HTML demos using the **Optical Acrylic & Studio Lighting（光学厚磨砂亚克力与定向摄影棚光影）** system in [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md)—featuring a layered Depth Plane (grid + watermark + backlight silhouettes + frosted grain), 135° directional rim lighting, positive/negative depth differentiation (floating quartz sidebar + milled recessed tracks + spring tactile switches), full light/dark dual themes, and zero-bug state-machine engineering.
5. **Automated & Runtime Pre-Delivery Gate**: Run `scripts/doc_audit.py` on Markdown and HTML files, AND verify live rendered interactions in a real browser (`chrome-devtools` MCP when available) before delivery.

## Dependencies

- **Python 3.8+** standard library only (`argparse`, `json`, `re`, `subprocess`, `sys`, `tempfile`, `pathlib`).
- **Node.js** (`node --check`, optional): used automatically by `audit-html` to syntax-check inline `<script>` blocks.
- **Referenced Skills (MUST reuse when applicable)**:
  - `frontend-design`: Use alongside [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) during the 2-pass visual & layout planning of any interactive HTML demo.
  - `chrome-devtools` (MCP): Use for live runtime verification of interactive HTML demos (zero `console.error`, responsive desktop/mobile layout, tab switching, slider/playback controls, SVG label legibility, and light/dark switching).
  - `generative_ui`: Use instead of standalone `.html` files only when the user specifically requests a compact (`<= 450px`) inline chat widget.

## Quick Start

1. Draft or revise Markdown following the 5-step workflow and [references/writing_templates.md](references/writing_templates.md).
2. Run Markdown audit:
   ```bash
   python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --output audit_md.json
   ```
3. Build any companion interactive HTML demo following [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) + `frontend-design`, then run HTML audit:
   ```bash
   python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
   ```
4. If `chrome-devtools` MCP is available, open the local HTML file in a real browser, exercise every control and theme toggle, and confirm zero console errors or overlapping labels.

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

### 5. Build Optical Acrylic Interactive Demos & Verify
Follow [references/adaptive_html_pattern.md](references/adaptive_html_pattern.md) strictly:
- **Layer 1 — Depth Plane & Grain**: Coordinate grid backdrop, oversized monospace bleeding watermark, soft backlight silhouettes, and procedural SVG frosted-noise overlay.
- **Layer 2 — Quartz Dock & Milled Console**: Floating frosted-quartz left sidebar (`floating-sidebar` + theme pill toggle), top view header with recessed segmented pill switcher (`subtab-segmented-control`), and recessed tracks (`--recess-inner-shadow`) contrasting with elevated acrylic cards and tactile micro-switches (`--ease-spring`).
- **Layer 3 — State-Machine & Chart Engineering**: Single source of truth `state`, clamped coupled parameters, clean `clearInterval` lifecycle, `tabular-nums` on all live readouts, collision-free SVG/Canvas labels, and `prefers-reduced-motion` support.
- **Layer 4 — Automated + Runtime Verification**: Run `doc_audit.py audit-html` and inspect live in `chrome-devtools` MCP across light/dark modes and desktop/mobile viewports.

## CLI Reference

### `audit-md`
Audits a Markdown document for unexpanded abbreviations and potentially unexplained technical terms/operators.
- `--output <path>` (**required**): Path to write the JSON audit report.
- `--terms <path>` (optional): JSON file containing a list of additional abbreviations to enforce.
- `--strict-jargon` (optional): Treat unexplained high-risk Chinese jargon warnings as exit-code-1 failures.

### `audit-html`
Audits a standalone HTML demo for:
- **Optical Acrylic & Dual-Theme System**: `color-scheme`, `prefers-color-scheme: dark`, `data-theme="dark"`, `matchMedia` live listener, `backdrop-filter`, `--recess-inner-shadow` (positive/negative depth), and `prefers-reduced-motion`.
- **Offline & Engineering Quality**: Zero `cdn.tailwindcss.com` dependency, `tabular-nums` numeric alignment, SVG `viewBox`, zero hardcoded dark hex colors in JS, `getElementById`/handler integrity, and `node --check` JS syntax check.
- `--output <path>` (**required**): Path to write the JSON audit report.

## Troubleshooting

- **False positive on an abbreviation inside a paper title or code**: Wrap literal identifiers/commands in backticks `` `...` `` or math in `$...$`; `audit-md` skips fenced code blocks, display math `$$...$$`, inline code, and inline math.
- **SVG text overlapping when bars are narrow**: Move value labels above bars with alternating vertical offsets or hover tooltips, abbreviate tick labels cleanly, and enforce minimum bar spacing inside `viewBox`.
- **Charts look blurry or clipped after switching tabs**: Never measure `getBoundingClientRect()` on a `display: none` tab; use fixed logical `viewBox` coordinates or re-render after removing the hidden class.
