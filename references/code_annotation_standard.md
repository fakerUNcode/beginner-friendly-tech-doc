# Modular + Line-by-Line Code Annotation Standard

> **Core Principle（核心思想）**：把“代码怎么写、语法是什么、这一行对应哪条公式”的解释**彻底转嫁到源码内部**，让技术文档回归清晰的“演说、知识与抽象算法思想”，同时让读者打开源码就像阅读一本带旁白的精注教科书。

---

## 1. Two-Layer Annotation Architecture（双层立体注释结构）

Every Python / C / TypeScript source file in a research or engineering repository MUST carry two coordinated layers of Chinese annotations:

### Layer 1: Modular Architectural Headers（模块化导读注释）
1. **File-Level Header Docstring（文件级全景导读）**：
   - **我们在解决什么问题**：该文件在整个系统/课题中承担什么角色，承接上游什么输入、为下游提供什么输出。
   - **核心算法思想**：用 3–5 句大白话概述本文件的抽象算法逻辑与核心数学机制。
   - **模块结构地图**：列出文件内主要类、函数与常量块的职责分工。
2. **Section / Class / Function Block Headers（分块模块注释）**：
   - 使用醒目的分隔横幅（如 `# =========================================================================`）按职责切分逻辑块（如“归一化常数”、“特征工程”、“网络前向传播”、“损失函数”、“在线微调”）。
   - 每个类或函数顶部使用三段式中文文档字符串：**目标（解决什么） / 输入输出（物理含义与维度） / 核心原理（抽象步骤）**。

### Layer 2: Line-by-Line Tri-Partite Comments（逐行“语法 + 释义 + 原理”三合一注释）
For every non-trivial statement or algorithmic line, annotate concisely with three dimensions (merged naturally when short, explicitly labeled when dense):
1. **【语法】Syntax Explanation**：解释 Python / NumPy / PyTorch / ONNX 等语言与库特性（如 `@dataclass(frozen=True)`、`deque(maxlen=...)`、`np.clip`、`torch.clamp`、`x[:, -1, :]`、`rcond=None`、`with torch.no_grad():`），默认读者并非该库专家。
2. **【释义】Plain-Language Meaning**：用一句话说清这行代码把什么数据算成了什么结果、单位是什么。
3. **【原理】Algorithm / Domain Rationale**：说明**为什么**必须这样写，它对应哪条数学公式、哪条通信/物理定律或工程边界（如为何对数标准差必须截断防除零、为何乘以 $\sqrt{1-\rho^2}$ 保持方差守恒）。

---

## 2. Good Example（标准示范）

```python
# =========================================================================
# 模块二：信道预测不确定度下置信保守折算（解决陈旧 CSI 高估导致的误块暴涨）
# =========================================================================

# 【语法】max(a, b) 取两数较大值，防止极端大方差下容量被扣成负数或过小导致除零/资源爆炸
# 【释义】从神经网络预测的单 PRB 容量均值中，扣除 k_sigma 倍标准差，得到保守可用容量（单位：字节/PRB）
# 【原理】对应下置信边界公式 c_nn_safe = max(25.0, mu_c - k_sigma * sigma_c)：
#         信道越抖动或滞后越严重，模型自报 sigma_c 越大，系统自动留出越厚的安全冗余
c_nn_safe = max(25.0, self.last_pred_bprb_mu - self.k_sigma * self.last_pred_bprb_std)
```

---

## 3. Zero-Regression Verification Rule（注释零逻辑改动铁律）

When adding or upgrading annotations on existing working code:
1. **NEVER** alter variable names, mathematical expressions, control flow, random seeds, or return values.
2. **ALWAYS** verify zero runtime logic drift via:
   - `python3 -m py_compile <file>.py`（语法零报错）；
   - **AST Equivalence Check（抽象语法树逻辑等价检验）**：剥离文档字符串与注释后，比对修改前后的 `ast.dump()`，确保可执行语法树 **100% 字节级一致**；
   - Run existing unit/smoke tests where runtime dependencies are available.
