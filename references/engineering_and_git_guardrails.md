# Engineering, Git Governance & Domestic Mirror Guardrails

This reference defines three mandatory global engineering standards unified under this skill for all Windows `workspace` and WSL `~/projects` repositories.

---

## 1. Global Zero-Regression Coding Criterion（全局零回归代码编程准则）

> **铁律**：任何 bug 修复和功能改动，必须保证**所有的基础功能**正常运行，且**之前修复的 bug 不会复发**。

### Mandatory Execution Loop
1. **Regression Test First**：每次修复 bug 时，必须补充或保留对应的自动化回归测试用例，精准复现该缺陷。
2. **Minimal Scoped Changes**：改动严格收敛在目标问题或需求范围内，不得对无关基线模块引入隐式行为漂移。
3. **Full Baseline + Regression Suite**：提交或交付前必须运行**完整的基础功能 + 历史回归测试套件**，严禁只测新增路径就宣告完成。
4. **Test Integrity**：严禁通过删除、跳过或弱化已有回归断言的方式“凑过”测试；若接口有意演进，须显式迁移测试并保持核心不变量不变。

---

## 2. Global Workspace Git & Repository Governance（全局仓库与提交流程准则）

### 2.1 Anonymous Identity & Secret Protection（`pre-commit` Hook）
- 本地仓库的 `user.email` **必须**使用 GitHub 匿名邮箱（匹配 `*@users.noreply.github.com`，如 `162013739+fakerUNcode@users.noreply.github.com`）。
- 自动拦截敏感凭证与私钥文件的暂存：`.env`、`.env.*`、`*.pem`、`*.key`、`*.p12`、`*.pfx`、`*id_rsa*`、`*id_ed25519*`、`*settings.local.json`。
- 通过 `.gitignore` 排除网盘同步临时文件（`*.baiduyun.*`）、Python 缓存（`__pycache__/`、`*.pyc`）、大型外部数据集与模型权重（`.hf_cache/`、`*.safetensors`、`*.pt`、`*.bin`）。

### 2.2 Protected `main` Branch（`pre-push` Hook）
- **禁止直接推送 `refs/heads/main`**（严禁使用 `--no-verify` 绕过钩子）。
- 标准提交流程：
  1. 在 `pre-commit` 分支提交改动；
  2. 推送至远程：`git push -u origin pre-commit`；
  3. 创建 GitHub Pull Request（`pre-commit -> main`）并执行 **Squash & Merge**；
  4. 本地切回 `main` 并 fast-forward 同步：`git checkout main && git pull --ff-only origin main`。

### 2.3 Workspace Hygiene & Evidence Traceability
- **目录职责分离**：清晰区分 `docs/`、`src/`（或 `code/`）、`configs/`、`data/`、`scripts/`、`tests/`、`outputs/` 与 `deliverables/`。
- **历史证据可溯源**：不得覆盖或删除已归档的历史实验数据与验证日志。
- **Windows 优先与 WSL 例外说明**：常规项目优先置于 Windows 工作区；需 Linux 专属栈或已配好 CUDA/PyTorch 环境时放入 WSL `~/projects/<repo>` 并在 `README.md` 说明原因。

### 2.4 One-Command Hook Bootstrap
```bash
python scripts/install_git_guardrails.py --repo /path/to/repo --name <github_username> --email <id>+<github_username>@users.noreply.github.com
```

---

## 3. China Mainland Mirror-First Download Criterion（中国境内镜像优先下载准则）

> **铁律**：下载各种软件包、依赖库、系统工具与模型权重时，**优先使用中国境内高速镜像服务器**；当且仅当境内镜像不可用、缺失版本或**必须使用非镜像海外官方源**时，**务必先向用户提问确认**，确保用户始终享受到离服务器更近的下载速度红利，不陷入无声卡顿或长时间超时。

### Recommended China Mainland Mirrors
- **Python (`pip` / `uv`)**：
  - 清华 TUNA：`https://pypi.tuna.tsinghua.edu.cn/simple`
  - 阿里云：`https://mirrors.aliyun.com/pypi/simple/`
  - 中科大 USTC：`https://pypi.mirrors.ustc.edu.cn/simple/`
  - `uv` 环境变量：`UV_DEFAULT_INDEX=https://pypi.tuna.tsinghua.edu.cn/simple`
- **PyTorch / Conda**：
  - 清华 TUNA / 南京大学 / 阿里云 PyTorch & Conda 镜像源（`mirrors.tuna.tsinghua.edu.cn`、`mirrors.nju.edu.cn`）
- **HuggingFace 模型与数据集**：
  - `HF_ENDPOINT=https://hf-mirror.com` 或 ModelScope（魔搭社区 `modelscope.cn`）
- **Node.js / npm / pnpm / yarn**：
  - 淘宝/阿里云镜像：`https://registry.npmmirror.com`
- **Linux / Ubuntu (`apt`) / Docker / Go / Rust / Homebrew**：
  - Ubuntu `apt`：清华 / 阿里云 / 中科大镜像
  - Go：`GOPROXY=https://goproxy.cn,direct`
  - Rust：`RSPROXY`（字节跳动 `https://rsproxy.cn`）或中科大镜像

### Mandatory Ask-Before-Non-Mirror Protocol
1. 执行任何包安装、工具拉取或权重下载前，优先显式指定或配置上述中国境内镜像源。
2. 若出现以下任一情况必须改用**非镜像源**（如海外直连 `huggingface.co`、`pypi.org`、`github.com` Release 或官方 PyTorch Nightly CUDA 12.8 源）：
   - 境内镜像尚未同步最新包/夜间版（如最新 Blackwell `cu128` 轮子）；
   - 境内镜像访问超时、证书异常或返回 404/403；
   - 该资源仅托管于特定海外官方源且无境内镜像。
3. **停止静默回退**：必须先向用户说明原因、预计体积与可选方案（例如：换另一个境内镜像 vs 确认走海外直连/代理），**征得用户同意后再执行非镜像下载**。
