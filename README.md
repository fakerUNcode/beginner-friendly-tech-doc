# beginner-friendly-tech-doc

一个面向科研教程、工程方案与交互式原理演示的 **Agent Skill**，彻底解决两类高频问题：
1. **文档难懂**：只甩专业名词或英文缩写不解释、公式直接跳步、易混尺度未澄清。
2. **演示网页粗糙**：套用千篇一律的 AI 卡片模板、SVG 文字重叠或越界、暗色硬编码、缺少状态边界校验与运行时测试。

## 核心设计哲学

1. **零前置假设与随文即时释义**：文首附集中术语对照表，且正文中**每一段话、独立列表条目与表格行**首次出现专业缩写时，均按 `缩写（英文全称，中文译名）` 展开；非日常中文技术词、状态名与数学算子必须紧跟大白话解释或生活类比。
2. **公式“剥洋葱” + 数值/生活双锚定**：物理含义 → 从内到外逐层拆解 → 具体数值代入速览表 → 生活类比 → 主动解答反直觉疑问。
3. **易混边界显式纠偏**：用不等式链与多维对照表主动区分易混尺度（如单时隙 vs 周期步长 $\Omega$ vs 半宽 $W$ vs 总宽 $2W$）。
4. **工作室级深浅色自适应交互演示（拒绝模板化）**：配合 `frontend-design` 技能做两阶段设计规划——克制配色、等宽对齐数字（`tabular-nums`）、无碰撞 SVG 布局、单状态源防 Bug 控制、离线零 CDN 依赖与 `prefers-color-scheme` + 三态手动切换。
5. **自动化 + 真机运行时质检门禁**：内置零外部依赖 Python 质检脚本 `scripts/doc_audit.py`，并支持联动 `chrome-devtools` MCP 在真实浏览器中完成交互与控制台零报错验收。

## 目录结构

```text
beginner-friendly-tech-doc/
├── SKILL.md                          # Agent Skill 主指令文件
├── README.md                         # 仓库说明
├── .gitignore
├── scripts/
│   └── doc_audit.py                  # 零依赖 Python 质检 CLI 工具
└── references/
    ├── writing_templates.md          # 公式剥洋葱、易混辨析与串联实例标准模板
    └── adaptive_html_pattern.md      # 工作室级深浅色自适应 HTML + SVG 交互演示规范
```

## 快速安装与使用

### 作为 Agent Skill 安装（全局生效）

```bash
git clone https://github.com/fakerUNcode/beginner-friendly-tech-doc.git ~/.gemini/config/skills/beginner-friendly-tech-doc
```

若已安装需更新到最新版：

```bash
git -C ~/.gemini/config/skills/beginner-friendly-tech-doc pull
```

### 单独使用质检脚本（Python 3.8+，零第三方依赖）

```bash
# 1. 审计 Markdown 文档术语展开与高危未解释名词
python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --output audit_md.json

# 2. 审计交互式 HTML 演示页（主题自适应、离线可用性、数值对齐、DOM/事件绑定与 JS 语法）
python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
```
