# Humanities Learnware v0.13.21

**发布日期：** 2026-12-16 · **标签：** `v0.13.21` · **平台：** DeepSeek Harness（DSH）· **许可：** LGPL-3.0（见 `LICENSE`）

---

## 中文

### 本版内容

| 资产 | 用途 |
|---|---|
| `hl-skill-setup-0.13.21.exe` | Windows 安装包（用户级、含卸载器、已签名＋时间戳） |
| `humanities-learnware-v0.13.21.zip` | 便携版 skill 文件夹（复制到 `~/.dsh/skills/`） |
| `USER-MANUAL-zh-v0.13.pdf` / `.docx` | 使用手册·中文（25 页；v0.13；仓库根目录 PDF） |
| `USER-MANUAL-en-v0.13.pdf` / `.docx` | User Manual · English（24 页；v0.13；仓库根目录 PDF） |
| `INSTALL.md` | 安装指南（English + 中文） |
| `install-skill-compat.bat` / `.ps1` | 受限环境兼容安装（`Error 5 / is-*.tmp`） |
| `uninstall-skill-compat.bat` / `.ps1` | 兼容卸载 |
| `trust-cert.bat` / `.ps1` / `hl-studio-codesign.cer` | 信任自签名证书（可选） |
| `LICENSE` | LGPL-3.0 许可全文（含所并入的 GPL-3.0） |
| `SHA256SUMS.txt` | 所有资产 SHA-256 校验和 |
| `RELEASE-NOTES-v0.13.21.md` | 本文件 |

### 本版要点（0.13.21）

- **双语使用手册置顶**：仓库**第一级（根目录）**提供中文版 `USER-MANUAL-zh-v0.13.pdf`（25 页）与英文版 `USER-MANUAL-en-v0.13.pdf`（24 页）；DOCX 在 `docs/`；Release 同时附中英 PDF/DOCX；手册尾部含 35 条 FAQ 附录。**非大版本更新一律不修改手册**（0.13.x 复用同一手册；版本号只显示 0.13）。

- **网关入口与 LW-0 模型选择（硬约束 26）**：所有对话（含概念问答/格式细节/闲聊）先经 `skill_gateway` 接入 → 交 **LW-0** 做任务诊断与分配；**禁止绕过网关直接开工或直接回答**；**允许用户在 DSH 输入框的模型选择器中选择 LW-0 模型**（`entry_model`；未选默认入口/基座；选择优先于指南与路由默认）；入口模型写入路由表、任务诊断卡与运行声明；各角色仍经 gateway 调用。

- **取消指南强制性：指南只是推荐性可选工具**：推荐任务指南不生成、不加载、不使用都不影响运行，不是运行前提；需要选型参考时再按需生成；不随包、手册不披露具体模型；不参与连通性判断。
- **LW-R 每次自检全量冒烟**：对全部可能调用的模型（基座 + 网关可达全部候选）逐一冒烟，**不得抽样、不得跳过**；覆盖率 `smoke_coverage` 与结果写入路由表；未跑通不列入可用路线。
- **使用手册大版本制**：手册版本号只显示 `0.13`（两位），仅在 0.13→0.14 等大版本更新时修订；0.13.x 小版本不单独修订；手册 PDF 已修复 Markdown 残留（`**`、反引号等不再显示为文本）。

- **指南只是优先调用清单（硬约束 24）**：推荐任务指南只回答“先试谁”（14 类任务的主选/备选/温度），**不参与连通性、授权或能力判断**；某模型是否可接通、是否获授权，只以 **LW-R 双通道探测与路由表**为准。指南模型须取自路由表**已核实可用**的路线；未核实/未连通标「未连通/待核」，不得写成主选；指南与路由表冲突时以路由表为准并更新指南。
- **基座外模型一律经 gateway**：基座（会话默认 provider）之外的一切模型经 `skill_gateway` 调用；其**探测**也必须经 gateway 显式 `provider/model` 冒烟——**发现与调用同一条通道**；`list_subagent_models` 只覆盖基座/默认白名单，不作为其他模型可用性的依据。
- **LW-R 连通性判断三不**：不采信推荐任务指南、不采信历史结论、不采信模型名/档位映射；加“以指南/历史代替实测”失败模式；指南/历史与路由冲突时以实测为准。
- **指南创建与模板同步**：`guide-creation.md` 增定位段与质量门/禁止事项/失败模式；`templates/推荐任务指南模板.md`、`使用说明书.md` 同步。
- **保留 0.13.20 / 0.13.19 规则**：双通道探测（`subagent_routes` / `gateway_routes`、`not allowed` 语义、冒烟命中候选、被质疑即重测）；单模型授权 → RedTeam 前置（硬约束 22）。

### 安装

1. 下载并运行 `hl-skill-setup-0.13.21.exe`（默认 `%USERPROFILE%\.dsh\skills\humanities-learnware`）；
2. 若报 `Error 5 / is-*.tmp`，改用 `install-skill-compat.bat`；
3. 新开 DSH 会话生效。

便携版：解压 `humanities-learnware-v0.13.21.zip`，复制到 `skills\` 目录。

**要求**：DeepSeek Harness；会话启用**智能体团队**（未启用即回绝）；检索类学件需要联网工具。

### 校验

```powershell
Get-FileHash .\hl-skill-setup-0.13.21.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```

安装包使用自签名证书（`CN=Humanities Learnware Studio`，有效期至 2031）＋ RFC 3161 时间戳；可运行 `trust-cert.bat` 在本机信任。

### 仓库与工作版

- 仓库 `rules/` 为**中文规则库**（36 个文件，与工作版一致；内容 0.13.21），由同步脚本自动镜像。
- 工作版 skill 与手册均为**中文**；英文文档（README、ARCHITECTURE、INSTALL、BUILDING、AUTOMATION）用于 GitHub 展示。
- 使用手册版本 v0.13（仅大版本更新）；0.13.x 小版本不单独修订手册。
- 推荐任务指南**不在包内、非强制**：推荐性可选工具，需要选型参考时本地生成。

### 许可与源码

本发布以 **LGPL-3.0** 分发（见 `LICENSE`）。对应源码：skill 文件在 `humanities-learnware-v0.13.21.zip`；安装脚本见仓库 `build/installer-skill.iss`（另见 `docs/BUILDING.md`）。

### 链接

- 仓库：本 GitHub 仓库（README、中文 `rules/`、docs、架构）
- 变更记录：`CHANGELOG.md`
- 问题反馈：仓库 Issues

---

## English

### What is in this release

| Asset | Purpose |
|---|---|
| `hl-skill-setup-0.13.21.exe` | Windows installer (per-user, includes uninstaller; signed + timestamped) |
| `humanities-learnware-v0.13.21.zip` | Portable skill folder (copy into `~/.dsh/skills/`) |
| `USER-MANUAL-zh-v0.13.pdf` / `.docx` | User manual · Chinese (25 pages; v0.13; PDF at repo root) |
| `USER-MANUAL-en-v0.13.pdf` / `.docx` | User manual · English (24 pages; v0.13; PDF at repo root) |
| `INSTALL.md` | Install guide (English + Chinese) |
| `install-skill-compat.bat` / `.ps1` | Compatibility installer for restricted environments (`Error 5 / is-*.tmp`) |
| `uninstall-skill-compat.bat` / `.ps1` | Compatibility uninstaller |
| `trust-cert.bat` / `.ps1` / `hl-studio-codesign.cer` | Trust the self-signed code-signing certificate (optional) |
| `LICENSE` | LGPL-3.0 license text (with GPL-3.0 incorporated) |
| `SHA256SUMS.txt` | SHA-256 checksums for all release assets |
| `RELEASE-NOTES-v0.13.21.md` | This file |

### Highlights (0.13.21)

- **Bilingual manuals at the repository root (first-level listing)**: Chinese `USER-MANUAL-zh-v0.13.pdf` (25 pages) and English `USER-MANUAL-en-v0.13.pdf` (24 pages); DOCX in `docs/`; the release ships both languages; the manual ends with a 35-item FAQ appendix. **Non-major updates never modify the manual** (0.13.x reuses it; version shows only `0.13`).

- **Gateway entry & LW-0 model choice (hard constraint 26)**: every conversation (including concept questions, format details and small talk) first enters through `skill_gateway` → **LW-0** for task diagnosis and allocation; bypassing the gateway to start work or answer directly is forbidden; **the user may choose the LW-0 model in the DSH input-box model selector** (`entry_model`; default entry if unset; choice takes precedence over guide and routing defaults); the entry model is recorded in the route table, diagnosis card and running declaration; roles are still called via gateway.

- **Guide is optional**: the recommended task guide is a recommended, optional tool — not required; the skill runs without generating/loading/using it; it never participates in connectivity judgments.
- **LW-R full smoke per self-check**: every self-check smoke-tests all potentially callable models (base + all gateway-reachable candidates) with no sampling; coverage (`smoke_coverage`) and results go into the route table; failed routes are not listed as available.
- **Manual policy**: the manual version shows only `0.13` (major.minor), revised only on major releases; 0.13.x patches do not revise it; the PDF no longer shows raw Markdown markers.

- **The guide is only a preferred-call list (hard constraint 24).** The recommended task guide answers only "try whom first" (14 task types' primary/backup/temperature); it does **not** participate in connectivity, authorization or capability judgments. Whether a model is reachable or authorized is determined only by **LW-R dual-channel probing and the route table**. Models in the guide must come from **verified** routes in the route table; unverified/unconnected models are marked "not connected / pending verification" and must not be listed as primary; conflicts are resolved in favor of the route table and the guide is updated.
- **Non-base models go through the gateway.** All models other than the base model (session default provider) are called via `skill_gateway`; their **probing** must also use an explicit gateway `provider/model` smoke — **discovery and invocation use the same channel**. `list_subagent_models` covers only the base/default allowlist and must not be used as evidence about other models.
- **LW-R "three nevers" for connectivity**: never trust the task guide, historical conclusions, or model names/tier mappings; added the failure mode "using guide/history instead of a live probe"; conflicts resolve to live probing.
- **Guide creation & template updated**: `guide-creation.md` position/quality-gate/prohibitions/failure modes; `templates/推荐任务指南模板.md`, `使用说明书.md`.
- **Retains 0.13.20 / 0.13.19 rules**: dual-channel probing (`subagent_routes` / `gateway_routes`, `not allowed` semantics, candidate-route smoke, retest on challenge); single-model authorization → RedTeam gate (hard constraint 22).

### Installation

1. Download and run `hl-skill-setup-0.13.21.exe` (default: `%USERPROFILE%\.dsh\skills\humanities-learnware`).
2. If setup fails with `Error 5 / is-*.tmp`, run `install-skill-compat.bat`.
3. Open a **new DSH session**.

Portable: extract `humanities-learnware-v0.13.21.zip` and copy the folder into `%USERPROFILE%\.dsh\skills\` (or `$DSH_HOME/skills/`).

**Requirements:** DeepSeek Harness; **Agent Teams enabled**; a web search tool for retrieval-type learnwares.

### Verify downloads

```powershell
Get-FileHash .\hl-skill-setup-0.13.21.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```

The installer is signed with a self-signed certificate (`CN=Humanities Learnware Studio`, valid to 2031) and an RFC 3161 timestamp; run `trust-cert.bat` to trust it locally if desired.

### Repository vs. working skill

- The repository's `rules/` is the **Chinese** rule base (36 files, same as the working skill; content at 0.13.21), mirrored by the sync script.
- The working skill and manual are **Chinese**; English documentation (README, ARCHITECTURE, INSTALL, BUILDING, AUTOMATION) is for the GitHub presentation.
- User manual version v0.13 (major releases only); 0.13.x patches do not revise the manual.
- The recommended task guide is **not** in this package and is **optional**: a recommended tool generated locally when needed.

### License & source

This release is distributed under **LGPL-3.0** (see `LICENSE`). Corresponding source: the skill files are in `humanities-learnware-v0.13.21.zip`; the installer script is in the repository at `build/installer-skill.iss` (see `docs/BUILDING.md`).

### Links

- Repository: this GitHub repository (README, Chinese `rules/`, docs, architecture)
- Changelog: `CHANGELOG.md`
- Issues: the repository Issues page
