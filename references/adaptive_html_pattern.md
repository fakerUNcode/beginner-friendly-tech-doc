# Optical Acrylic & Studio Lighting Interactive HTML Pattern

Every standalone interactive principle demo in `beginner-friendly-tech-doc` MUST adopt the **Optical Acrylic & Studio Lighting（光学厚磨砂亚克力与定向摄影棚光影）** design system—combining tactile physical depth, refined light/dark dual themes, and bug-free simulation engineering.

---

## 1. Visual Philosophy: Four Physical Pillars

Reject flat digital cards, generic Tailwind SaaS grids, and dark-only neon themes. Build physical depth through four coordinated layers:

1. **Depth Plane（深层空间背板, `z-index: 0`）**:
   - Fixed full-viewport backdrop with subtle `64px × 64px` coordinate grid lines (`--bg-grid-line`).
   - Oversized bleeding engineering watermark typography (`depth-watermark`, `font-family: var(--font-mono)`, `opacity ~0.045`) partially occluded and refracted behind foreground frosted glass.
   - Slow-breathing translucent backlight silhouettes (`radial-gradient` + `blur(55px)`) so frosted panels genuinely refract color behind them.
   - Subtle procedural SVG fractal-noise overlay (`frosted-grain-overlay`) eliminating flat plastic look.
2. **135° Directional Studio Lighting（左上定向高光 + 右下环境遮蔽）**:
   - Light comes from top-left (`135°`). Every elevated acrylic surface uses asymmetric borders:
     - Bright specular top & left rims (`--glass-rim-top`, `--glass-rim-left`)
     - Subtle ambient-occlusion right & bottom rims (`--glass-rim-right`, `--glass-rim-bottom`)
     - Inner refraction highlight (`--glass-inner-shadow`)
     - Directional bottom-right caustic shadow (`--shadow-liquid-card` / `--shadow-liquid-float`)
3. **Positive vs. Negative Depth Differentiation（重量与正负深度分化）**:
   - **Floating Monolithic Quartz Dock（悬浮石英侧边栏）**: Fixed left rail (`232px`, `backdrop-filter: blur(42px) saturate(190%)`, `border-radius: 28px`) with brand header, collapsible/grouped navigation tree, and bottom theme pill toggle; collapses cleanly to top bar at `max-width: 980px`.
   - **Elevated Acrylic Slabs（实体亚克力面板）**: `engine-deck`, `article-card`, `gauge-card`, and polished pucks float above the depth plane.
   - **Milled Recessed Tracks（铣削内凹槽，负深度）**: Segmented-control wells (`subtab-segmented-control`), inputs, timeline/conveyor tracks, and playback speed pill boxes use sunken `--glass-recessed` + `--recess-inner-shadow` with inverted rim borders (dark top-left, bright bottom-right).
4. **Spring Tactile Micro-Switches（物理微动开关手感）**:
   - Use `--ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1)` for hover lift (`translateY(-2px) scale(1.03)`) and tactile press-down (`translateY(1.5px) scale(0.97)` switching to `--recess-inner-shadow`).
   - Respect `@media (prefers-reduced-motion: reduce)` by disabling ambient breathing/sheen animations.

---

## 2. Dual-Theme Palette Tokens (Light Optical Acrylic & Dark Smoked Obsidian)

Support **both** `prefers-color-scheme` auto-detection and a manual 3-state/2-state switcher (`[data-theme="light"]` / `[data-theme="dark"]` persisted in `localStorage`, initialized synchronously in `<head>` before body paint):

```css
:root {
  color-scheme: light dark;
  --bg-page: #e8eef5;
  --bg-grid-line: rgba(15, 23, 42, 0.045);
  --bg-watermark: rgba(15, 23, 42, 0.042);

  --glass-surface: rgba(255, 255, 255, 0.54);
  --glass-surface-elevated: rgba(255, 255, 255, 0.78);
  --glass-surface-subtle: rgba(255, 255, 255, 0.36);
  --glass-slab-heavy: rgba(248, 250, 252, 0.68);
  --glass-recessed: rgba(216, 226, 238, 0.55);

  --glass-rim-top: rgba(255, 255, 255, 0.96);
  --glass-rim-left: rgba(255, 255, 255, 0.82);
  --glass-rim-right: rgba(15, 23, 42, 0.08);
  --glass-rim-bottom: rgba(15, 23, 42, 0.14);
  --glass-border-subtle: rgba(15, 23, 42, 0.08);

  --glass-inner-shadow:
    inset 1.5px 2px 2px 0 rgba(255, 255, 255, 0.92),
    inset -1.5px -2px 3px 0 rgba(15, 23, 42, 0.06),
    inset 0 0 28px rgba(255, 255, 255, 0.18);
  --recess-inner-shadow:
    inset 2px 4px 10px rgba(15, 23, 42, 0.11),
    inset -1px -2px 4px rgba(255, 255, 255, 0.75);

  --text-main: #0f172a;
  --text-sub: #334155;
  --text-muted: #64748b;
  --blue-main: #2563eb;
  --emerald-main: #059669;
  --rose-main: #e11d48;
  --amber-main: #d97706;
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}

/* Automatic dark mode + explicit [data-theme="dark"] override */
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { /* same tokens as [data-theme="dark"] */ }
}
[data-theme="dark"] {
  --bg-page: #05080f;
  --bg-grid-line: rgba(148, 163, 184, 0.055);
  --bg-watermark: rgba(148, 163, 184, 0.045);

  --glass-surface: rgba(15, 23, 38, 0.58);
  --glass-surface-elevated: rgba(24, 36, 58, 0.76);
  --glass-surface-subtle: rgba(10, 16, 28, 0.46);
  --glass-slab-heavy: rgba(12, 19, 32, 0.74);
  --glass-recessed: rgba(4, 7, 14, 0.65);

  --glass-rim-top: rgba(255, 255, 255, 0.30);
  --glass-rim-left: rgba(255, 255, 255, 0.19);
  --glass-rim-right: rgba(0, 0, 0, 0.48);
  --glass-rim-bottom: rgba(0, 0, 0, 0.75);
  --glass-border-subtle: rgba(255, 255, 255, 0.08);

  --glass-inner-shadow:
    inset 1.5px 2px 2px 0 rgba(255, 255, 255, 0.22),
    inset -1.5px -2px 3px 0 rgba(0, 0, 0, 0.60),
    inset 0 0 28px rgba(59, 130, 246, 0.09);
  --recess-inner-shadow:
    inset 2px 4px 12px rgba(0, 0, 0, 0.75),
    inset -1px -1px 2px rgba(255, 255, 255, 0.08);

  --text-main: #f8fafc;
  --text-sub: #94a3b8;
  --text-muted: #64748b;
  --blue-main: #3b82f6;
  --emerald-main: #10b981;
  --rose-main: #f43f5e;
  --amber-main: #f59e0b;
}
```

---

## 3. Navigation & Simulation Console Architecture

Instead of dumping sliders and prose into plain 2-column boxes, structure rich interactive demos using:
- **Left Floating Quartz Sidebar** (`aside.floating-sidebar`): Module groups (`概念精讲` / `交互仿真实验室` / `对比评估`) + collapsible glossary trigger + theme switcher pill.
- **Top View Header Strip** (`view-header-strip`): Page `<h1>` + concise subtitle on the left, **milled segmented pill switcher** (`subtab-segmented-control`) on the right.
- **Interactive Simulation Deck** (`sim-action-bar` + `conveyor-box` + `engine-deck`):
  - Action controls with `▶ 自动推演 / ⏸ 暂停`, `+ 单步`, `↺ 重置`, `0.5x / 1x / 2x` speed pills in a recessed well, and step badge (`step-badge`).
  - Interactive clickable track / slots (`stream-block`, `flow-rail`) or synchronized SVG/Canvas stage.
  - Numeric discipline: apply `font-variant-numeric: tabular-nums` to all live readouts, counters, and badges.

---

## 4. Bug-Free Engineering & Pre-Delivery Verification

1. **Zero External Runtime Failures**: Never depend on `cdn.tailwindcss.com`. Self-contain all CSS.
2. **State & Timer Integrity**: Single source of truth `state` object; always `clearInterval` before starting/resetting timers; clamp coupled slider bounds (`qMinus < qPlus`, `wMin <= w <= wMax`); guard all divisions (`Math.max(1, ...)`).
3. **Collision-Free SVG/Canvas**: Never cram long Chinese labels inside narrow bars; read theme colors via `getComputedStyle(document.documentElement)` and repaint on theme/OS `matchMedia` change; never measure `clientWidth` inside hidden `display: none` tabs (use fixed logical `viewBox`).
4. **Automated + Browser Gate**:
   - Run `python scripts/doc_audit.py audit-html <file>.html --output audit_html.json` (must pass `node --check`, zero missing IDs/handlers, Optical Acrylic + adaptive theme checks, `tabular-nums`, `reduced-motion`, zero hardcoded dark hex in JS).
   - When `chrome-devtools` MCP is available, inspect desktop (`1280×800`) and mobile (`390×844`) viewports, test every tab/button/slider/theme switch, and confirm zero `console.error` or horizontal overflow.
