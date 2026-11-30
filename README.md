# beginner-friendly-tech-doc

一个面向科研教程、工程方案与技术文档编写的 **Agent Skill**，旨在彻底杜绝“只甩专业名词不解释、缩写只解释一次、公式跳步、演示页仅支持单一暗色主题”等初学者劝退问题。

## 核心文档编写哲学

1. **零前置假设与随文即时释义**：文首附集中术语对照表，且正文中**每一段话、独立列表条目与表格行**首次出现专业缩写时，均按 `缩写（英文全称，中文译名）` 展开；非日常中文技术词、状态名与数学算子必须紧跟大白话解释或生活类比。
2. **公式“剥洋葱” + 数值/生活双锚定**：物理含义 → 从内到外逐层拆解 → 具体数值代入速览表 → 生活类比 → 主动解答反直觉疑问。
3. **易混边界显式纠偏**：用不等式链与多维对照表主动区分易混尺度（如单时隙 vs 周期步长 $\Omega$ vs 半宽 $W$ vs 总宽 $2W$）。
4. **文档—代码—交互演示同源闭环**：配套零依赖最小可运行代码与深浅色自适应（`prefers-color-scheme` + 三态手动切换）单文件 HTML 交互演示。
5. **发布前自动化防呆质检**：内置零外部依赖的 Python 质检工具 `scripts/doc_audit.py`，一键审计 Markdown 术语合规性与 HTML 演示页主题/脚本完整性。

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
    └── adaptive_html_pattern.md      # 深浅色自适应 HTML + SVG 交互演示规范
```

## 快速安装与使用

### 作为 Agent Skill 安装（全局生效）

```bash
git clone https://github.com/fakerUNcode/beginner-friendly-tech-doc.git ~/.gemini/config/skills/beginner-friendly-tech-doc
```

### 单独使用质检脚本（Python 3.8+，零第三方依赖）

```bash
# 1. 审计 Markdown 文档术语展开与高危未解释名词
python scripts/doc_audit.py audit-md path/to/doc.md --output audit_md.json

# 2. 审计交互式 HTML 演示页（深浅色主题、DOM ID/事件绑定与 JS 语法）
python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
```
