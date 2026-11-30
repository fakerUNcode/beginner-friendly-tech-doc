# Writing Templates for Beginner-Friendly Technical Docs

## 1. Onion-Peeling Formula Breakdown Template

Place immediately after any non-trivial equation:

```markdown
> **零基础拆解：`<LHS>` 代表什么？公式里的每一层在算什么？**
>
> - **`<LHS>` 的物理含义**：用一句大白话说明最终算出来的数是什么、单位是什么、给谁用。
> - **公式分层拆解**（从最里层到最外层）：
>   1. **`<最内层表达式>`（名称）**：算的是什么。
>   2. **`<中间层>`（名称）**：为什么做这个变换（如归一化、取幂、截断）。
>   3. **`<最外层>`（名称）**：怎么还原成最终物理量。
> - **数值速览**（代入一组典型具体数字）：
>
>   | 输入场景 | 中间结果 | 最终输出 | 工程直觉 |
>   |---|---:|---:|---|
>   | 典型场景 1 | ... | ... | 一句话解释为什么合理 |
>
> - **常见疑问**：主动回答一个读者最容易想反的问题。
```

## 2. Confusion-Prevention Boundary Table Template

Use whenever two or more quantities share units, symbols, or containment hierarchy:

```markdown
> **易混辨析：`<A>` 包含 `<B>`，而不是 `<B>` 包含 `<A>`**
>
> $$\text{最小单位} \;<\; \text{中间步长} \;\le\; \text{单侧半宽} \;<\; \text{总宽}$$
>
> | 概念 | 数学记号 | 物理含义 | 示例数值 | 生活类比 |
> |---|---|---|---|---|
> | ... | ... | ... | ... | ... |
```

## 3. End-to-End Decision Table Template

Use whenever thresholds, modes, or hysteresis rules interact:

```markdown
> **串联实例：一眼看懂“状态切换 + 参数调节”怎么配合工作**
>
> | 观测值 | 与模式红线比较 | 与调节双阈值比较 | 下一步系统动作 |
> |---:|---|---|---|
> | ... | ... | ... | ... |
```
