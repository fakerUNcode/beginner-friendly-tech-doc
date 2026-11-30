# Adaptive Light/Dark Interactive HTML Pattern

Every companion HTML principle demo must follow these rules so it works cleanly offline in both light and dark OS themes:

1. **Declare `color-scheme` and Semantic CSS Variables**:
   - Include `<meta name="color-scheme" content="light dark" />`.
   - Define `:root` with light-mode palette (`--bg-page`, `--bg-card`, `--bg-sub`, `--bg-svg`, `--border`, `--text-main`, `--text-body`, `--text-muted`, plus `--svg-*` colors).
   - Override variables inside `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { ... } }` and `html[data-theme="dark"] { ... }`.
   - Avoid Tailwind CDN or hardcoded dark-only classes (`bg-slate-900`, `text-white` on light surfaces).

2. **Provide a 3-State Theme Switcher (`auto` / `light` / `dark`)**:
   - Store preference in `localStorage` (`try/catch` guarded).
   - Apply `data-theme` in an inline `<head>` script before body paint to prevent flash of wrong theme.
   - Listen to `window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', ...)` and repaint all SVG charts when OS theme changes in `auto` mode.

3. **Theme-Aware SVG Rendering**:
   - Read computed CSS variables via `getComputedStyle(document.documentElement).getPropertyValue(name).trim()`.
   - Never hardcode `#e2e8f0` or `#1e293b` inside JS SVG builders.

4. **Beginner-Friendly Terminology in UI**:
   - Include a collapsible `<details>` glossary near the top.
   - Expand domain abbreviations as `缩写（英文全称，中文译名）` inside headers, slider labels, and explanation boxes.
