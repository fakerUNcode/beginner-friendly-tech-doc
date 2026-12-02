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

---

## 4. Proposed Method / Scientific Mechanism Identity Card Template

Use whenever introducing a core method, model, or experimental scheme (especially labels like `Proposed`, `Baseline-X`, or composite algorithms) so the reader never sees an opaque name:

```markdown
> **方法全景定位：`<方法名>` 到底是什么？相对基线真正改了什么？**
>
> - **完整中文定义**：用一句话说清它不是某个孤立模块，而是由哪几步协作组成的完整系统。
> - **针对的科学痛点（Why）**：原基线在什么物理或统计条件下必然失效？失效的底层因果链是什么？
> - **相对基线的核心增量（Delta）**：
>
>   | 系统环节 | 原始基线做法 | 本方案（`<方法名>`）做法 | 带来的物理/统计改变 |
>   |---|---|---|---|
>   | 输入观测 | ... | ... | ... |
>   | 核心决策/预测 | ... | ... | ... |
>   | 风险保护/兜底 | ... | ... | ... |
>
> - **已知代价与适用边界（Trade-off & Boundary）**：明确说明它在哪些场景收益显著、付出什么额外资源/算力代价、以及在哪些边界条件下不应强行启用。
```

---

## 5. End-to-End Program Execution Flow & Data Contract Walkthrough Template

Use in every engineering, simulation, or experiment report to eliminate "bare filename / bare class name" fragments:

```markdown
### 程序执行全景：从脚本入口到最终产物的端到端调用链

```text
入口脚本 main()
  ├── 步骤 1：初始化配置与数据/环境对象（类名 -> 关键状态变量）
  ├── 步骤 2：核心主循环（按时隙 slot / 轮次 epoch 推进）
  │     ├── 子步 2.1：读取当前观测与历史状态（精确变量名与维度/单位）
  │     ├── 子步 2.2：调用决策/模型函数（输入形状 -> 内部变换 -> 输出形状）
  │     ├── 子步 2.3：执行动作并触发物理/环境反馈（含分支条件与异常兜底）
  │     └── 子步 2.4：记录状态回调与账本更新
  └── 步骤 3：汇总统计、守恒校验与落盘（CSV / JSON / 配图）
```

#### 关键数据结构、张量维度与函数契约表

| 文件与函数 / 类 | 输入参数（类型 / 形状 / 单位） | 内部核心逻辑（大白话） | 返回值或状态更新 |
|---|---|---|---|
| `module.py :: Class.method()` | `x: (1, S, F)`（归一化特征序列） | 做了哪三步计算，为什么这么做 | 返回 `(a, b, c)` 并更新 `self.state` |

#### 单步运行走查实例（把抽象代码变成具象数字）

> 选取一个真实运行时刻（如 `slot = 120` 或某条真实样本），按执行顺序写出每一步变量的实际数值：
> 1. **进入主循环**：当前队列/特征值为 `...`。
> 2. **触发模型/规则计算**：输入张量经由 `...` 输出 `...`。
> 3. **分支判决与执行**：因满足/不满足条件 `...`，走入分支 `...`，最终产生结果 `...`。
```

---

## 6. Causal Metric-to-Code Attribution Table Template

Place immediately after major experimental tables or ablation tables to tie every number back to its exact scientific mechanism and code branch:

```markdown
> **实验数字反推机理：每个指标变化究竟是哪段代码、哪条物理规律造成的？**
>
> | 观测到的实验现象（具体数字） | 对应触发的代码分支与函数 | 底层物理 / 统计因果解释 | 诚实代价或边界提示 |
> |---|---|---|---|
> | 例如指标 A 下降 `31%` | `file.py :: fn()` 第 X 行分支 | 因为降低了某风险，减少了连锁重传 | 同时引入了约 `Y%` 的保护性开销 |
```
