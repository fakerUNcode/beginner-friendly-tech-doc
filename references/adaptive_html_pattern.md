# Gaussian Blur + Tactile Texture Hybrid & Restrained Palette HTML Pattern

Every standalone interactive principle demo in `tech-orator` MUST adopt the **Gaussian Blur + Tactile Texture Hybrid（高斯模糊与质感视效混用）** design system and **strictly avoid Liquid Glass（严禁再使用液态玻璃风格）**—combining calm, editorial color restraint, subtle tactile depth, refined light/dark dual themes, and bug-free simulation engineering.

---

## 1. Visual Philosophy: Four Physical Pillars (No Liquid Glass)

Reject flat generic SaaS cards, dark-only neon themes, AND **Liquid Glass（液态玻璃，如过度流体高光折射、玻璃叠玻璃与浮夸镜面反光）**. Instead, freely mix **localized Gaussian blur（高斯模糊，`backdrop-filter: blur(...)`）** with **tactile matte/paper/stone textures（实色与微颗粒质感视效）** across four coordinated layers:

1. **Depth Plane（深层质感背板, `z-index: 0`）**:
   - Fixed full-viewport backdrop with subtle `64px × 64px` coordinate grid lines (`--bg-grid-line`).
   - Oversized quiet engineering watermark typography (`depth-watermark`, `font-family: var(--font-mono)`, `opacity ~0.04`).
   - Soft, low-saturation ambient washes drawn strictly from the chosen Tone-on-tone or Muted palette (never harsh neon gradients).
   - Subtle procedural SVG fractal-noise overlay (`frosted-grain-overlay`) imparting matte paper/stone tactile grain instead of glossy plastic.
2. **Material Hybrid: Gaussian Blur + Matte Tactile Surfaces（高斯模糊与质感视效混用）**:
   - **No Liquid Glass**: Never stack specular liquid-refraction rims or glossy wet-glass overlays everywhere.
   - Use **controlled Gaussian blur** (`backdrop-filter: blur(18px–28px)`) selectively on floating navigation rails, sticky bars, or accent panels, paired seamlessly with **matte/textured elevated slabs** (`--surface-card`, `--surface-elevated`) using restrained hairline borders (`--border-subtle`) and soft grounded shadows (`--shadow-card`, `--shadow-float`).
3. **Positive vs. Negative Depth Differentiation（重量与正负深度分化）**:
   - **Floating Navigation Dock（悬浮磨砂侧边栏）**: Fixed left rail (`232px`, subtle Gaussian blur `backdrop-filter: blur(24px)`, `border-radius: 22px`) with brand header, grouped navigation, and theme switcher; collapses cleanly to top bar at `max-width: 980px`.
   - **Elevated Matte/Textured Slabs（质感内容面板）**: `engine-deck`, `article-card`, and `gauge-card` sit crisply above the backdrop with matte grain and clean contrast.
   - **Milled Recessed Tracks（铣削内凹槽，负深度）**: Segmented-control wells (`subtab-segmented-control`), inputs, timeline/conveyor tracks, and playback speed pill boxes use sunken `--surface-recessed` + `--recess-inner-shadow` for unmistakable tactile affordance.
4. **Spring Tactile Micro-Switches（物理微动开关手感）**:
   - Use `--ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1)` for subtle hover lift (`translateY(-1.5px)`) and tactile press-down (`translateY(1px) scale(0.98)` switching to `--recess-inner-shadow`).
   - Respect `@media (prefers-reduced-motion: reduce)` by disabling ambient animations and spring bounce.

---

## 2. Mandatory Restrained Color Systems（配色不翻车准则）

Never mix high-saturation rainbow accents. Every interactive demo MUST pick **one** of the following two battle-tested color strategies:

### Option A — Tone-on-Tone Monochromatic Gradient（同色系渐变：只用一个色相，靠明度拉三档，最不容易翻车）

| 主题套系 | 深档（Primary / Ink / Accent） | 中档（Secondary / Muted Accent） | 浅档（Surface / Canvas Wash） | 适用气质 |
|---|---|---|---|---|
| **深蓝雾白系（Deep Navy → Mist）** | 深蓝 `#1F3A5F` | 雾蓝 `#6E8CA8` | 月白 `#DCE6EE` | 冷静、工程感、系统架构与算子微架构 |
| **墨绿奶绿系（Ink Forest → Sage）** | 墨绿 `#2E463B` | 鼠尾草 `#9CAF88` | 奶绿 `#E6EBE0` | 沉静、护眼、算法推导与长文阅读 |

### Option B — Muted Grey-Infused Morandi（低饱和掺灰配色：所有颜色里掺一点灰，彼此不抢戏，最稳的“温柔高级”）

| 主题套系 | 色板 1（主辅助 / 通道 A） | 色板 2（次辅助 / 通道 B） | 色板 3（平衡 / 通道 C） | 适用气质 |
|---|---|---|---|---|
| **雾霾藕粉豆沙系** | 雾霾蓝 `#A8B0B8` | 藕粉 `#C9B3B3` | 豆沙绿 `#A9B5A2` | 柔和多状态对照、三路数据流可视化 |
| **灰紫燕麦灰褐系** | 灰紫 `#B0A8B5` | 燕麦 `#CFC4B4` | 灰褐 `#B7B0A6` | 温润纸感、出版级科研图解与概念精讲 |

> **搭配纪律**：正文文字保持高对比度深灰/浅白（满足 WCAG AA ≥ 4.5:1），上述色板负责主视觉层级、按钮、图表序列与状态高亮；深色模式下按同色相降低明度并保持灰调融合，绝不突然跳回刺眼荧光色。

---

## 3. Dual-Theme Palette Tokens (Example: Deep Navy Tone-on-Tone + Matte/Blur Hybrid)

Support **both** `prefers-color-scheme` auto-detection and a manual switcher (`[data-theme="light"]` / `[data-theme="dark"]` persisted in `localStorage`, initialized synchronously in `<head>` before body paint):

```css
:root {
  color-scheme: light dark;
  /* Tone-on-tone Deep Navy -> Mist Blue -> Moon White */
  --tone-deep: #1F3A5F;
  --tone-mid: #6E8CA8;
  --tone-light: #DCE6EE;

  --bg-page: #DCE6EE;
  --bg-grid-line: rgba(31, 58, 95, 0.055);
  --bg-watermark: rgba(31, 58, 95, 0.045);

  --surface-blur: rgba(244, 248, 251, 0.76);
  --surface-card: #F5F8FB;
  --surface-elevated: #FFFFFF;
  --surface-recessed: rgba(110, 140, 168, 0.18);
  --border-subtle: rgba(31, 58, 95, 0.12);

  --shadow-card: 0 10px 28px -14px rgba(31, 58, 95, 0.16), 0 1px 3px rgba(31, 58, 95, 0.06);
  --shadow-float: 0 16px 36px -16px rgba(31, 58, 95, 0.20), 0 2px 6px rgba(31, 58, 95, 0.07);
  --recess-inner-shadow:
    inset 2px 3px 8px rgba(31, 58, 95, 0.11),
    inset -1px -1px 3px rgba(255, 255, 255, 0.72);

  --text-main: #182940;
  --text-sub: #3A506B;
  --text-muted: #5C728A;
  --accent-main: #1F3A5F;
  --accent-soft: rgba(31, 58, 95, 0.12);
  --sage-signal: #2E463B;
  --morandi-rose: #B08E8E;
  --morandi-oat: #B7B0A6;
  --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}

/* Automatic dark mode + explicit [data-theme="dark"] override */
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { /* same tokens as [data-theme="dark"] */ }
}
[data-theme="dark"] {
  --tone-deep: #DCE6EE;
  --tone-mid: #6E8CA8;
  --tone-light: #1F3A5F;

  --bg-page: #111B29;
  --bg-grid-line: rgba(220, 230, 238, 0.05);
  --bg-watermark: rgba(220, 230, 238, 0.04);

  --surface-blur: rgba(23, 35, 52, 0.78);
  --surface-card: #182538;
  --surface-elevated: #203149;
  --surface-recessed: rgba(9, 15, 24, 0.62);
  --border-subtle: rgba(220, 230, 238, 0.12);

  --shadow-card: 0 12px 30px -14px rgba(0, 0, 0, 0.52), 0 1px 4px rgba(0, 0, 0, 0.32);
  --shadow-float: 0 18px 40px -16px rgba(0, 0, 0, 0.62), 0 2px 8px rgba(0, 0, 0, 0.38);
  --recess-inner-shadow:
    inset 2px 3px 10px rgba(0, 0, 0, 0.62),
    inset -1px -1px 2px rgba(220, 230, 238, 0.07);

  --text-main: #EDF2F7;
  --text-sub: #BAC8D6;
  --text-muted: #8CA0B5;
  --accent-main: #8FAEC9;
  --accent-soft: rgba(110, 140, 168, 0.22);
  --sage-signal: #9CAF88;
  --morandi-rose: #C9B3B3;
  --morandi-oat: #CFC4B4;
}
```

---

## 4. Navigation & Simulation Console Architecture

Instead of dumping sliders and prose into plain 2-column boxes, structure rich interactive demos using:
- **Left Floating Quartz Sidebar** (`aside.floating-sidebar`): Module groups (`概念精讲` / `交互仿真实验室` / `对比评估`) + collapsible glossary trigger + theme switcher pill.
- **Top View Header Strip** (`view-header-strip`): Page `<h1>` + concise subtitle on the left, **milled segmented pill switcher** (`subtab-segmented-control`) on the right.
- **Interactive Simulation Deck** (`sim-action-bar` + `conveyor-box` + `engine-deck`):
  - Action controls with `▶ 自动推演 / ⏸ 暂停`, `+ 单步`, `↺ 重置`, `0.5x / 1x / 2x` speed pills in a recessed well, and step badge (`step-badge`).
  - Interactive clickable track / slots (`stream-block`, `flow-rail`) or synchronized SVG/Canvas stage.
  - Numeric discipline: apply `font-variant-numeric: tabular-nums` to all live readouts, counters, and badges.

---

## 5. Bug-Free Engineering & Pre-Delivery Verification

1. **Zero External Runtime Failures**: Never depend on `cdn.tailwindcss.com`. Self-contain all CSS.
2. **State & Timer Integrity**: Single source of truth `state` object; always `clearInterval` before starting/resetting timers; clamp coupled slider bounds (`qMinus < qPlus`, `wMin <= w <= wMax`); guard all divisions (`Math.max(1, ...)`).
3. **Collision-Free SVG/Canvas**: Never cram long Chinese labels inside narrow bars; read theme colors via `getComputedStyle(document.documentElement)` and repaint on theme/OS `matchMedia` change; never measure `clientWidth` inside hidden `display: none` tabs (use fixed logical `viewBox`).
4. **Automated + Browser Gate**:
   - Run `python scripts/doc_audit.py audit-html <file>.html --output audit_html.json` (must pass `node --check`, zero missing IDs/handlers, Gaussian blur + recessed tactile depth + adaptive theme checks, `tabular-nums`, `reduced-motion`, zero hardcoded dark hex in JS).
   - When `chrome-devtools` MCP is available, inspect desktop (`1280×800`) and mobile (`390×844`) viewports, test every tab/button/slider/theme switch, and confirm zero `console.error` or horizontal overflow.
