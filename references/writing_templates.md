# Writing Templates for Beginner-Friendly Technical Docs (v4)

> **Universal Portable Markdown Guardrail（通用兼容写法底线）**：所有模板均严格遵守最普适的 CommonMark + GFM + 标准 LaTeX 规范，确保 GitHub、VS Code、Obsidian、Typora、ColaMD、Pandoc 等主流编辑器渲染一致。**禁止**在引用块 `>` 中嵌套表格（`> | ... |`）或嵌套块级公式（`> $$...$$`）；**禁止**使用 `[TOC]`、`==高亮==`、`^上标^`、`~下标~` 等单一软件私有扩展语法（公式统一用 `$...$` 与独立行 `$$...$$`，上下标在正文用标准 HTML `<sup>`/`<sub>` 或置于 `$...$` 公式内）。

---

## Anti-Mechanical-Annotation Contrast（反面教材 vs 合格四问教学）

Never write hollow, mechanical one-liners that repeat the formula in Chinese without teaching *why* or *what breaks*. Compare these two treatments of $\hat{\mu}_c - k_\sigma \cdot \hat{\sigma}_c$:

**❌ 反面教材（机械注释，小白看完依然一头雾水）**：
> “风险扣减 $\hat{\mu}_c - k_\sigma \cdot \hat{\sigma}_c$：不确定度越大，安全扣减越深。再结合 $c_{\text{obs,safe}}$ 融合后下调档位，避免盲目乐观。”
> *(致命缺陷：没说清 $c_{\text{obs,safe}}$ 从哪来、没说清为什么要减而不是加、没说清 $k_\sigma=0$ 或 $k_\sigma=2$ 会发生什么灾难、也没有代入真实数字算给读者看！)*

**✅ 合格四问教学（真正让零基础读者看透本质）**：
1. **它是什么（零幽灵符号）**：逐个交代 $\hat{\mu}_c$（均值预测）、$\hat{\sigma}_c$（预测标准差/不把握度）、$k_\sigma = 0.35$（保守系数）与任何中间变量如 $c_{\text{obs,safe}}$ 的确切公式和单位。
2. **为什么这么设计 + 反面推演**：解释为什么用减号 `-`（防高估坠崖）而不是加号，如果设 $k_\sigma = 0$（盲目乐观 → 误块率飙至 ~20%）或 $k_\sigma = 2.0$（过度恐慌 → 带宽浪费翻倍）会分别怎样崩。
3. **解决什么具体问题**：精准消灭“过期高好感信号误导物理层选高档位导致整块解坏重传”的灾难。
4. **对比数值手算 + 生动类比**：代入“晴天低波动 $\hat{\sigma}_c = 10$”和“暴雨高波动 $\hat{\sigma}_c = 50$”两组完整算术，手把手算出实际多花几个资源块却省掉多少坏块重传。

---

## 1. Four-Question Vivid Formula Teaching Template（四问讲透 + 剥洋葱模板）

Place immediately after any non-trivial equation (close any brief summary blockquote BEFORE placing top-level bullet lists and GFM tables):

```markdown
> **四问讲透**：用一两句话点破这条公式在整个算法里扮演的“核心角色”和解决的痛点。

1. **它是什么（零幽灵符号清单）**：
   - `$<符号1>$`（单位）：用大白话说明它代表什么物理量、由谁算出来、正常范围多大。
   - `$<符号2>$`（单位）：把公式里出现的所有中间量/常数全部逐一交代清楚，绝不留未解释符号。
2. **为什么这么设计，如果不这么做会怎样？（反面推演）**：
   - **结构/符号为什么选它**：比如为什么用减号而不是加号、为什么设置下限保底或上限截断。
   - **反面推演**：如果把关键系数设成 `0`（或去掉这一项），系统在真实场景下会具体触发什么灾难？如果把系数拉到极端大，又会付出什么反噬代价？
3. **它到底解决了什么问题？**
   - 直接对应到具体的系统故障（如：避免高估信道档位导致误块率暴涨、避免跨业务平均拉偏单条流节奏等）。
4. **对比数值手算与生活类比**：
   - **生活类比**：用一句话把抽象数学映射成日常经验（如天气预报加减安全余量、存钱罐清仓对账等）。
   - **对比手算验证**（至少给出“温和正常场景” vs “恶劣极端场景”两组完整算术）：

| 对比场景 | 输入参数值 | 逐项代入计算过程 | 最终输出结果 | 工程直觉（为什么合理） |
| --- | --- | --- | --- | --- |
| 场景 A（温和/平稳） | ... | 写出完整加减乘除步骤 | ... | 不额外浪费资源 |
| 场景 B（恶劣/突发） | ... | 写出完整加减乘除步骤 | ... | 花小额安全垫避开大灾难 |
```

---

## 2. Confusion-Prevention Boundary Table Template

Use whenever two or more quantities share units, symbols, or containment hierarchy (place the standalone display formula and GFM table at the top level, outside blockquotes):

```markdown
> **易混辨析**：`<A>` 包含 `<B>`，而不是 `<B>` 包含 `<A>`。

$$
\text{最小单位} < \text{中间步长} \le \text{单侧半宽} < \text{总宽}
$$

| 概念 | 数学记号 | 物理含义 | 示例数值 | 生活类比 |
| --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... |
```

---

## 3. End-to-End Decision Table Template

Use whenever thresholds, modes, or hysteresis rules interact (top-level GFM table):

```markdown
> **串联实例**：一眼看懂“状态切换 + 参数调节”怎么配合工作。

| 观测值 | 与模式红线比较 | 与调节双阈值比较 | 下一步系统动作 |
| ---: | --- | --- | --- |
| ... | ... | ... | ... |
```

---

## 4. Proposed Method / Scientific Mechanism Identity Card Template

Use whenever introducing a core method, model, or experimental scheme (especially labels like `Proposed` or baseline families) so the reader never sees an opaque name:

```markdown
> **方法全景定位**：`<方法名>` 是一套由若干核心算法思想协作组成的完整闭环，而非孤立模块。

- **针对的科学痛点（Why）**：原基线在什么物理或统计条件下必然失效？失效的底层因果链是什么？
- **相对基线的核心增量（Delta）**：

| 核心设计维度 | 原始基线做法 | 本方案（`<方法名>`）做法 | 带来的物理 / 统计改变 |
| --- | --- | --- | --- |
| 感知与输入 | ... | ... | ... |
| 核心算法决策 | ... | ... | ... |
| 风险保护与兜底 | ... | ... | ... |

- **已知代价与适用边界（Trade-off & Boundary）**：明确说明它在哪些场景收益显著、付出什么额外代价、以及在哪些边界条件下不应强行启用。
```

---

## 5. Theme-First Narrative Anchor & Concise Code Index Template

Place the **Narrative Anchor** at the very opening of every stage report (immediately after the glossary) so the reader ALWAYS knows *what problem we are solving and what method solves it*, and place the **Concise Code Index** near the end so Markdown stays focused on exposition & abstract algorithms while delegating line-level code details to annotated source files:

```markdown
## 一、 全局主线定位：我们在解决什么问题？本阶段用什么方法解决？

- **课题总目标（终极问题）**：用一两句话锚定整个研究要攻克的核心矛盾。
- **承接上一阶段的卡点（为什么必须做这一步）**：如果没有本阶段的工作，后续实验或算法会踩什么致命坑？
- **本阶段的核心方法思想（一句话讲透策略）**：不丢代码细节，直接讲清本阶段采用什么抽象思路、分哪几个逻辑环节破局。
- **本阶段完成后，主线推进到哪里（启下）**：本阶段的产出将怎样直接喂给下一阶段。
```

```markdown
## 源码导航索引（逐行语法与原理注释已下沉至编程文件）

> 为保持本文档专注于“科学原理、抽象算法思想与实验洞察”的清晰演说，具体语法、数据结构与逐行实现细节已按**模块化 + 逐行“语法 / 释义 / 原理”三合一规范**完整注释在对应源码中，可按需对照查阅：

| 核心算法环节 | 对应源码文件 | 源码内重点模块导读 |
| --- | --- | --- |
| ... | [`module.py`](path/to/module.py) | 文件内“模块一 / 模块二”的逐行语法与公式原理注释 |
```

---

## 6. Causal Metric-to-Mechanism Attribution Table Template

Place immediately after major experimental tables or ablation tables to explain *why* each number moved in terms of **abstract algorithmic mechanisms and physical laws** (top-level GFM table):

```markdown
> **实验现象背后的科学因果**：逐项对照每个指标变动背后的核心算法机制与物理/统计规律。

| 观测到的实验现象（具体数字） | 背后的核心算法机制 | 底层物理 / 统计因果解释 | 诚实代价或适用边界 |
| --- | --- | --- | --- |
| 例如某指标下降 `31%` | 下置信保守容量折算 | 在信道快变滞后时主动留出抗噪安全裕度，避免初传译码失败引发重传 | 同时引入了约 `Y%` 的保护性资源开销 |
```
