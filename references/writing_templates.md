# Writing Templates for Beginner-Friendly Technical Docs (v3)

> **Universal Portable Markdown Guardrail（通用兼容写法底线）**：所有模板均严格遵守最普适的 CommonMark + GFM + 标准 LaTeX 规范，确保 GitHub、VS Code、Obsidian、Typora、ColaMD、Pandoc 等主流编辑器渲染一致。**禁止**在引用块 `>` 中嵌套表格（`> | ... |`）或嵌套块级公式（`> $$...$$`）；**禁止**使用 `[TOC]`、`==高亮==`、`^上标^`、`~下标~` 等单一软件私有扩展语法（公式统一用 `$...$` 与独立行 `$$...$$`，上下标在正文用标准 HTML `<sup>`/`<sub>` 或置于 `$...$` 公式内）。

## 1. Onion-Peeling Formula Breakdown Template

Place immediately after any non-trivial equation (keep the summary callout concise, then close the blockquote before placing the top-level numerical table):

```markdown
> **零基础拆解**：`<LHS>` 的物理含义是用一句大白话说明最终算出来的数是什么、单位是什么、给谁用。

- **公式分层拆解**（从最里层到最外层）：
  1. **`<最内层表达式>`（名称）**：算的是什么。
  2. **`<中间层>`（名称）**：为什么做这个变换（如归一化、取幂、截断）。
  3. **`<最外层>`（名称）**：怎么还原成最终物理量。
- **数值速览**（代入一组典型具体数字）：

| 输入场景 | 中间结果 | 最终输出 | 工程直觉 |
| --- | ---: | ---: | --- |
| 典型场景 1 | ... | ... | 一句话解释为什么合理 |

- **常见疑问**：主动回答一个读者最容易想反的问题。
```

## 2. Confusion-Prevention Boundary Table Template

Use whenever two or more quantities share units, symbols, or containment hierarchy (place the standalone display formula and GFM table at the top level, outside the blockquote):

```markdown
> **易混辨析**：`<A>` 包含 `<B>`，而不是 `<B>` 包含 `<A>`。

$$
\text{最小单位} < \text{中间步长} \le \text{单侧半宽} < \text{总宽}
$$

| 概念 | 数学记号 | 物理含义 | 示例数值 | 生活类比 |
| --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... |
```

## 3. End-to-End Decision Table Template

Use whenever thresholds, modes, or hysteresis rules interact:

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

## 5. Theme-First Narrative Anchor & Concise Code Index Template (v3)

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

> 为保持本文档专注于“科学原理、抽象算法思想与实验洞察”的清晰演说，具体语法、数据结构与逐行实现细节已按**模块化 + 逐行“语法 / 释义 / 原理”三合一规范**完整注释在对应源码中，可按需对照阅读：

| 核心算法环节 | 对应源码文件 | 源码内重点模块导读 |
| --- | --- | --- |
| ... | [`module.py`](path/to/module.py) | 文件内“模块一 / 模块二”的逐行语法与公式原理注释 |
```

---

## 6. Causal Metric-to-Mechanism Attribution Table Template (v3)

Place immediately after major experimental tables or ablation tables to explain *why* each number moved in terms of **abstract algorithmic mechanisms and physical laws** (not dry line numbers):

```markdown
> **实验现象背后的科学因果**：逐项对照每个指标变动背后的核心算法机制与物理/统计规律。

| 观测到的实验现象（具体数字） | 背后的核心算法机制 | 底层物理 / 统计因果解释 | 诚实代价或适用边界 |
| --- | --- | --- | --- |
| 例如某指标下降 `31%` | 下置信保守容量折算 | 在信道快变滞后时主动留出抗噪安全裕度，避免初传译码失败引发重传 | 同时引入了约 `Y%` 的保护性资源开销 |
```
