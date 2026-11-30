# Studio-Grade Adaptive Interactive HTML Pattern

Every companion HTML principle demo MUST be both **visually refined** (following the `frontend-design` skill) and **structurally bug-free** (state integrity, collision-free charts, zero runtime errors).

---

## 1. Visual Aesthetic Rules (Anti-Template Checklist)

Avoid the telltale traits of generic AI-generated pages:
- **No "SaaS-card soup"**: Do NOT wrap every small metric, glossary item, and tip in identical rounded boxes with heavy drop shadows and `radial-gradient` backgrounds. Use clean typographic hierarchy, hairline rules (`1px solid var(--border)`), and generous whitespace so the **interactive simulation canvas** is the undisputed hero.
- **No decorative chrome**: Avoid middle-dot metadata chains (`A · B · C`), tracked-out ALL-CAPS eyebrows above every title, or gratuitous emoji clutter in technical labels.
- **Intentional Palette (4–6 Tokens Max)**:
  - **Light Mode (Editorial / Lab Paper)**: Warm off-white or crisp paper surface (`#fafaf9` / `#ffffff`), deep ink text (`#18181b`), muted slate secondary (`#52525b`), subtle hairline border (`#e4e4e7`), and **one primary semantic accent** (e.g., cobalt `#1d4ed8` or teal `#0f766e`) plus restrained status hues (emerald/amber/rose) used strictly to encode data meaning.
  - **Dark Mode (Instrument Console)**: Deep neutral charcoal/slate (`#09090b` / `#111318`, never pure `#000` or neon acid-green), crisp off-white text (`#f4f4f5`), muted `#a1a1aa`, hairline `#27272a`, and desaturated luminous data accents that pass WCAG AA contrast.
- **Typography & Numeric Discipline**:
  - Limit prose measure to `< 72ch` (`max-width: 68ch`).
  - Use `font-variant-numeric: tabular-nums` on **every** live slider readout, KPI number, table cell, and simulation log so numbers never jitter horizontally while dragging sliders.
  - Minimum readable UI font size `12px` (`13px–15px` for body/controls).

---

## 2. Adaptive Light/Dark Theme Architecture (Offline-First)

1. **Zero Fragile CDN Dependencies**: Never rely on `cdn.tailwindcss.com` for standalone local HTML files (fails offline and slows first paint). Write clean, semantic CSS with CSS Grid / Flexbox.
2. **Pre-Paint Theme Initialization**:
   - Include `<meta name="color-scheme" content="light dark" />`.
   - Read `localStorage.getItem('...')` in a tiny synchronous `<head>` script before body render to set `data-theme="light" | "dark"` (or omit for `auto`) to eliminate flash of wrong theme.
3. **Dual-Layer CSS Token Overrides**:
   - `:root` defines light tokens.
   - `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { ... } }` defines automatic dark tokens.
   - `html[data-theme="dark"] { ... }` enforces manual dark mode.
4. **Live OS Sync & Chart Repaint**:
   - Listen to `window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', ...)` and immediately re-render active SVG/Canvas charts using `getComputedStyle(document.documentElement).getPropertyValue(varName)`.
   - Never hardcode `#e2e8f0`, `#1e293b`, `#ffffff` (for backgrounds/lines) inside JS chart builders unless it's white text inside a guaranteed dark solid pill.

---

## 3. Bug-Free Interactive Engineering Rules

1. **Single Source of Truth State & Parameter Clamping**:
   - Keep simulation state in an explicit object (`const state = { ... }`).
   - Enforce invariants whenever a slider changes (e.g., if `qMinus >= qPlus`, clamp and sync both DOM `.value` and displayed readout).
   - Never divide by zero (`Math.max(1, ...)`), never produce `NaN` or negative resource allocations.
2. **Timer & Lifecycle Safety**:
   - Always `clearInterval` before starting a new timer or resetting state.
   - Disable or clearly toggle button state (`▶ 运行` ↔ `⏸ 暂停`) with `aria-pressed`.
3. **Tab Switching & Hidden Container Pitfall**:
   - When switching tabs, reveal the target panel **first**, then call that tab's `render()` and `MathJax.typesetPromise([panel])` (scoped to the visible panel, not the whole document) so layout and formulas never glitch.
   - Use fixed logical `viewBox` coordinates in `<svg>` rather than measuring `clientWidth` on hidden elements.
4. **Collision-Free Chart & SVG Layout**:
   - **Never cram long labels inside narrow bars**: if a bar's pixel width `< labelWidth`, render the label cleanly to the right of the bar, above the bar with a leader line, or in a legend/tooltip.
   - **Explicit Plot Margins & Axis Ticks**: Reserve generous top/bottom/left/right padding inside `viewBox` (`padLeft >= 90` for horizontal labels, `padBottom >= 48` for X-axis ticks + dimension brackets).
   - **Interactive Hover Readout / Inspection**: When helpful, add lightweight `title` or hover crosshairs/readout bar so users can inspect exact slot values without visual clutter.
5. **Accessibility & Keyboard Usability**:
   - Visible `:focus-visible` outline on buttons, tabs, sliders, and `<details>`.
   - Associate `<label for="...">` with every `<input>`.
   - Respect `@media (prefers-reduced-motion: reduce)`.

---

## 4. Mandatory Pre-Delivery Verification

1. Run `python scripts/doc_audit.py audit-html <file>.html --output audit_html.json` and confirm `passed: true`.
2. If `chrome-devtools` MCP is available, inspect the rendered page in a real browser:
   - Check desktop (`1280×800`) and mobile (`390×844`) viewports for zero horizontal overflow (`document.documentElement.scrollWidth <= window.innerWidth`).
   - Switch every tab, drag key sliders to extremes (`min` and `max`), toggle `浅色 / 深色 / 跟随系统`, and verify `list_console_messages` has **zero errors**.
