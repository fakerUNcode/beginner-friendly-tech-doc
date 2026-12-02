# beginner-friendly-tech-doc

一个面向科研教程、实验阶段报告、工程方案与交互式原理演示的 **Agent Skill**，彻底解决三类高频问题：
1. **术语难懂**：只甩专业名词或英文缩写不解释、公式直接跳步、易混尺度未澄清。
2. **原理与程序片段化**：即使名词解释无障碍了，报告仍只甩文件名、类名、方法代号（如未讲透的 `Proposed`）和冷冰冰的结果表，读者依然看不懂**科学原理的完整因果链**、**程序从入口到输出的真实执行流**以及**实验数字背后的代码归因**。
3. **演示网页粗糙**：套用扁平廉价的 AI 卡片模板、SVG 文字重叠或越界、暗色硬编码、缺少状态边界校验与运行时测试。

## 核心设计哲学（v2 全链路透彻理解升级）

1. **零前置假设与随文即时释义**：文首附集中术语对照表，且正文中**每一段话、独立列表条目与表格行**首次出现专业缩写时，均按 `缩写（英文全称，中文译名）` 展开；非日常中文技术词、状态名与数学算子必须紧跟大白话解释或生活类比。
2. **科学原理四步闭环（身份定位 → 痛点机理 → 完整推演 → 代价边界）**：任何提出的方案（如 `Proposed`）、损失函数、统计检验或仿真环境都不得只甩名字，必须讲清“它到底是什么、相对基线改了哪几块、为什么原方案在物理/统计上必然失效、完整算法怎么一步步运转、在什么边界下会付出代价或失效”。
3. **端到端程序执行流与数据走查（告别代码片段堆砌）**：所有工程与实验报告必须给出**脚本入口 → 类初始化 → 主循环/回调调用链**、**关键数据结构/张量维度/物理量纲契约表**、**单步具体数值走查实例**，以及**实验指标 → 代码分支 → 物理机理因果反推表**。
4. **公式“剥洋葱” + 易混边界显式纠偏**：物理含义 → 从内到外逐层拆解 → 具体数值代入速览表 → 生活类比 → 主动解答反直觉疑问；用不等式链与多维对照表主动区分易混尺度。
5. **光学厚磨砂亚克力与定向摄影棚光影（Optical Acrylic & Studio Lighting）交互演示**：
   - **深层空间背板（Depth Plane）**：坐标栅格 + 巨型出血工程字标 + 背光呼吸剪影 + 程序化磨砂微粒噪点层。
   - **135° 左上定向光源与正负深度分化**：悬浮石英侧边栏 + 铣削内凹槽（分段控制器/导轨/输入框）+ 实体亚克力面板 + 弹簧微动按键手感。
   - **双主题物理色盘与防 Bug 工程**：浅色光学磨砂 ↔ 深色烟熏黑曜石（自动跟随系统 + 手动切换）、`tabular-nums` 等宽数字、单状态源边界钳位、无碰撞 SVG 布局、零外链 CDN 依赖。
6. **自动化 + 真机运行时质检门禁**：内置零外部依赖 Python 质检脚本 `scripts/doc_audit.py`（支持 `--strict-jargon` 与 `--check-depth` 原理/程序深度检查），并支持联动 `chrome-devtools` MCP 在真实浏览器中完成交互与控制台零报错验收。
7. **算法机制导向 PPT 编写哲学**：制作技术或科研汇报 PPT 时遵循 `references/mechanism_first_ppt_philosophy.md`——**只展示核心问题与核心方法，讲明白机制与算法，严禁长篇大论讲系统架构与工程细枝末节**。
8. **全局零回归代码编程与 Git 仓库治理准则**：遵循 `references/engineering_and_git_guardrails.md`——任何 bug 修复和功能改动必须保证所有基础功能正常且已修 bug 绝不复发；所有仓库统一启用匿名 `*@users.noreply.github.com` 邮箱、敏感文件提交拦截（`pre-commit` 钩子）及 `main` 分支保护（`pre-push` 钩子强制 `pre-commit -> GitHub PR Squash & Merge`），可通过 `scripts/install_git_guardrails.py` 一键安装。
9. **中国境内镜像优先下载准则**：下载各类软件包、工具与模型权重时优先使用中国境内高速镜像（清华 TUNA / 阿里云 / 中科大 / `npmmirror` / `hf-mirror.com` / ModelScope 等）；当必须使用非镜像海外源时，**务必先向用户提问确认**，保障下载速度红利。

## 目录结构

```text
beginner-friendly-tech-doc/
├── SKILL.md                                    # Agent Skill 主指令文件（文档 + PPT + 工程/Git/镜像全面规范）
├── README.md                                   # 仓库说明
├── .gitignore
├── scripts/
│   ├── doc_audit.py                            # 零依赖 Python 质检 CLI 工具（含深度结构检查）
│   └── install_git_guardrails.py               # 一键安装匿名邮箱、敏感文件拦截与 main 保护钩子脚本
└── references/
    ├── writing_templates.md                    # 六大标准模板（公式/辨析/决策/方法定位/程序走查/因果归因）
    ├── adaptive_html_pattern.md                # 光学厚磨砂亚克力双主题 HTML 交互演示规范
    ├── mechanism_first_ppt_philosophy.md       # 算法机制导向科研/技术 PPT 编写哲学
    └── engineering_and_git_guardrails.md       # 零回归编程 + 全局 Git 治理 + 中国境内镜像优先下载准则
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
# 1. 审计 Markdown 文档术语展开、高危未解释名词及原理/程序讲解深度
python scripts/doc_audit.py audit-md path/to/doc.md --strict-jargon --check-depth --output audit_md.json

# 2. 审计交互式 HTML 演示页（光学亚克力双主题、正负深度、数值对齐、DOM/事件绑定与 JS 语法）
python scripts/doc_audit.py audit-html path/to/demo.html --output audit_html.json
```
