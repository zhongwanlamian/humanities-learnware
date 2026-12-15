# Humanities Learnware v0.13.20

**Release date:** 2026-12-16 · **Tag:** `v0.13.20` · **Platform:** DeepSeek Harness (DSH) · **License:** LGPL-3.0 (see `LICENSE`)

A DeepSeek Harness skill for humanities and social-science research writing, built on the learnware paradigm (model + specification): 9 process learnwares + 1 routing learnware, quality gates G0–G8, multi-model routing, web retrieval with an audit trail, and adversarial review.

---

## English

### What is in this release

| Asset | Purpose |
|---|---|
| `hl-skill-setup-0.13.20.exe` | Windows installer (per-user, no admin; includes uninstaller; signed + timestamped) |
| `humanities-learnware-v0.13.20.zip` | Portable skill folder (copy into `~/.dsh/skills/`) |
| `USER-MANUAL-v0.13.20.pdf` / `.docx` | User manual (Chinese, 18 pages) |
| `INSTALL.md` | Install guide (English + Chinese) |
| `install-skill-compat.bat` / `install-skill-compat.ps1` | Compatibility installer for restricted environments (`Error 5 / is-*.tmp`) |
| `uninstall-skill-compat.bat` / `uninstall-skill-compat.ps1` | Compatibility uninstaller |
| `trust-cert.bat` / `trust-cert.ps1` / `hl-studio-codesign.cer` | Trust the self-signed code-signing certificate (optional) |
| `LICENSE` | LGPL-3.0 license text (with GPL-3.0 incorporated) |
| `SHA256SUMS.txt` | SHA-256 checksums for all release assets |
| `RELEASE-NOTES-v0.13.20.md` | This file |

### Highlights in this version (0.13.20)

- **LW-R dual-channel probing (hard constraint 23).** Available models must be verified through **two channels**: `list_subagent_models` (the sub-agent default provider allowlist) and a `skill_gateway` smoke call with explicit `provider` + `model`. A `not allowed for this Session` error from `list_subagent_models(provider=…)` only means the provider cannot be the session's default sub-agent provider — it does **not** mean the model is unavailable, and must not be written as a ban or used as evidence for "single model". A "single model / same-source" conclusion requires **both** channels to yield only one model; gateway-reachable models are recorded as `gateway-only` in `gateway_routes`. Smoke tests must target the candidate route (explicit provider/model + expected token); a default-route smoke cannot confirm or deny a candidate. Retest immediately when the user challenges a routing conclusion.
- **Single-model authorization → RedTeam gate (hard constraint 22).** When only one model is authorized, the skill must not enter LW-6 RedTeam directly; it first returns to LW-R to verify authorization (available models/families, whether a second model can be authorized; `authorized_models`, `redteam_gate`, `second_model_available`). If only one model remains, it must disclose and ask the user to choose: authorize a second model (recommended), accept single-model review in writing with the limitation noted, or defer RedTeam.
- **LW-R / LW-6 / orchestration updated:** dual-channel probe fields, quality gates, boundaries and failure modes; route-table template adds "dual-channel probe" and "single-model/authorization record" sections.

### Earlier highlights (0.13.19)

- **Parameter change & version boundaries (hard constraint 21).** At project start the skill writes a **project parameter card** (title, deliverable form, word counts, target, deadline, material/asset-library version, current and previous version) and reads it every round. When the user changes any parameter: record the source of confirmation → issue a new version → mark the old version "superseded" → sync **all active files** to the same figures; never keep two sets of word counts or versions across files. Version boundaries (new / old / finished film / asset library / reference / process draft) must not be inferred when unconfirmed; asset library ≠ finished film, concept art ≠ new version, early ideas = hypotheses to be tested.
- **Question list, fill-in edition.** The list is grouped into **Confirmed / Observed (statement only) / To be confirmed**, with question numbers, an **answer column** and priority (★); **version boundaries go first**; a fill-in PDF can be issued while the full edition keeps impact/options/suggestion/consequence; the independent review is never skipped. Question lists are formal confirmation documents and must be Word + PDF.
- **Asset library (LW-4 §11).** Registration, index, sampling, new/old labelling and "asset ≠ frame" for image/video libraries; G4 adds an asset-boundary check.
- **G0.5 settings-confirmation gate.** Parameter card read; question list (with version boundaries) confirmed or fill-in edition issued; parameter changes recorded and synced.
- **Question list workflow (0.13.17, hard constraint 20).** For *any* task type — not only creative-statement reports — when a task involves assumptions, uncertainty, or core issues that need discussion, the skill drafts a question list → runs a **dedicated independent review** (precision, coverage, no speculation, answerability) → outputs **Word + PDF** → asks the user to confirm. Speculation and unconfirmed defaults cannot be used for final delivery.
- **Task-end LW-0 audit (0.13.16, hard constraint 19).** Before delivery, an independent LW-0 sub-agent audits process authenticity and compliance; a failed audit blocks delivery and requires re-audit after remediation.
- **Local task guide (0.13.15, hard constraint 18).** The recommended task guide is generated per user at first run from the router's model list and official documentation — not shipped with the package and not disclosed in the manual.
- **File-state ledger (0.13.14), avoid-list (0.13.13), verify before revising (0.13.12), running declaration (0.13.8/12), mandatory review after every output (0.13.10), Word + PDF delivery (0.13.9).**

See `CHANGELOG.md` in the repository for the complete history (0.1 → 0.13.20).

### Installation

**Installer (recommended):**

1. Download `hl-skill-setup-0.13.20.exe` and run it. Default path: `%USERPROFILE%\.dsh\skills\humanities-learnware` (per-user, uninstaller included).
2. If setup fails with `Error 5` while creating `is-*.tmp`, run `install-skill-compat.bat` instead (installs via a scheduled task in the user session).
3. Open a **new DSH session**.

**Portable:** extract `humanities-learnware-v0.13.20.zip` and copy the `humanities-learnware` folder into `%USERPROFILE%\.dsh\skills\` (or `$DSH_HOME/skills/`).

**Requirements:** DeepSeek Harness; **Agent Teams enabled** (team task board + sub-agent spawning) — the skill refuses to run without it; a web search tool if you use retrieval-type learnwares.

### Verify downloads

```powershell
Get-FileHash .\hl-skill-setup-0.13.20.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```

Expected values are in `SHA256SUMS.txt`. The installer is signed with a self-signed certificate (`CN=Humanities Learnware Studio`, valid to 2031) and an RFC 3161 timestamp; run `trust-cert.bat` to trust it locally if desired.

### Repository vs. working skill

- The repository's `rules/` contains the rule base **in Chinese** (36 files, content at 0.13.20), mirrored from the working source.
- The working skill installed from these assets and the manual are **Chinese**; the English documentation (README, ARCHITECTURE, INSTALL, BUILDING, AUTOMATION) is for the GitHub presentation. An earlier English rule-base translation is superseded.
- The recommended task guide is **not** in this package: it is generated locally on first run.

### Known limitations

- Windows installer path is Windows x64 only; use the portable folder on other platforms.
- The first run requires Agent Teams; the skill will refuse to run when the session lacks it.
- Model versions are verified via provider lists/official docs and may change; the local task guide records versions and must be refreshed every 2 months.
- Retrieval-type learnwares need a web search tool in the session; without it, provide literature lists/links/PDFs yourself.

### License & source

This release is distributed under **LGPL-3.0** (see `LICENSE`). Corresponding source: the skill files are in `humanities-learnware-v0.13.20.zip`; the installer script is in the repository at `build/installer-skill.iss` (see `docs/BUILDING.md`).

### Links

- Repository: this GitHub repository (README, Chinese `rules/`, docs, architecture)
- Changelog: `CHANGELOG.md` in the repository
- Issues: use the repository Issues page for questions or feedback

---

## 中文

### 本版内容

| 资产 | 用途 |
|---|---|
| `hl-skill-setup-0.13.20.exe` | Windows 安装包（用户级、免管理员、含卸载器、已签名＋时间戳） |
| `humanities-learnware-v0.13.20.zip` | 便携版 skill 文件夹（复制到 `~/.dsh/skills/`） |
| `USER-MANUAL-v0.13.20.pdf` / `.docx` | 使用手册（中文，18 页） |
| `INSTALL.md` | 安装指南（English + 中文） |
| `install-skill-compat.bat` / `.ps1` | 受限环境兼容安装（`Error 5 / is-*.tmp`） |
| `uninstall-skill-compat.bat` / `.ps1` | 兼容卸载 |
| `trust-cert.bat` / `.ps1` / `hl-studio-codesign.cer` | 信任自签名证书（可选） |
| `LICENSE` | LGPL-3.0 许可全文（含所并入的 GPL-3.0） |
| `SHA256SUMS.txt` | 所有资产 SHA-256 校验和 |
| `RELEASE-NOTES-v0.13.20.md` | 本发布说明 |

### 本版要点（0.13.20）

- **LW-R 双通道探测（硬约束 23）**：可用模型须同时经两条通道核实——① `list_subagent_models`（子智能体默认 provider 白名单）；② `skill_gateway` 显式 `provider + model` 冒烟。`list_subagent_models(provider=…)` 报 `not allowed for this Session` 只表示**该 provider 不能作本会话子智能体默认 provider**，**不等于模型不可用**，不得写成禁止事项或当作"单模型"证据。只有两条通道都只得到 1 个模型时才可写"单模型/五档同源"；`skill_gateway` 可调用的模型记为 `gateway-only`（`gateway_routes`）。冒烟必须命中候选路由（带 provider/model + 断言 token）；被用户质疑时立即重测。
- **单模型授权 → RedTeam 前置（硬约束 22）**：只有 1 个模型获授权时不得直接进入 LW-6 RedTeam；先回 LW-R 核实授权（可用模型数/家族、能否授权第二模型；`authorized_models`、`redteam_gate`、`second_model_available`）；仍单模型须披露并请用户选择：授权第二模型（推荐）／书面接受单模型局限／暂缓 RedTeam。
- **LW-R / LW-6 / orchestration 同步更新**：双通道字段、质量门、边界与失败模式；路由记录表模板增「双通道探测」「单模型/授权记录」。

### 更早版本要点（0.13.19）

- **参数变更与版本边界（硬约束 21）**：启动写**项目参数卡**（标题/交付形态/字数/目标/截止/材料与资产库版本/当前与上一版），每轮先读。用户改任一项 → 记录确认来源 → 出新版 → 旧版标「已被取代」→ 所有 active 文件同步同一口径。版本边界（新版/旧版/成片/资产库/参考/过程稿）未确认不得推断；资产库≠成片、概念图≠新版、前期思路=待检验假设。
- **设定清单填写版**：清单分「已确认／观察到（仅陈述）／待确认」，问题编号＋回答栏＋优先级（★）；版本边界放首部；可出填写版 PDF；独立审阅不省；设定问题清单必须 Word＋PDF。
- **资产库（LW-4 §11）**：登记、索引、抽样、新旧标注、资产≠帧；G4 加资产边界检查。
- **G0.5 设定确认门**：参数卡已读；设定清单（含版本边界）已确认或填写版已出；改参数已记录来源并同步。
- **问题清单（0.13.17）**、**任务结束 LW-0 审计（0.13.16）**、**本地任务指南（0.13.15）**、**文件状态台账（0.13.14）**、**避雷清单（0.13.13）**、**质询先核后改（0.13.12）**、**运行声明（0.13.8/12）**、**每次产出必审（0.13.10）**、**Word＋PDF 双份交付（0.13.9）**：详见仓库 `CHANGELOG.md`。

### 安装

1. 下载并运行 `hl-skill-setup-0.13.20.exe`（默认 `%USERPROFILE%\.dsh\skills\humanities-learnware`）；
2. 若报 `Error 5 / is-*.tmp`，改用 `install-skill-compat.bat`；
3. 新开 DSH 会话生效。

便携版：解压 `humanities-learnware-v0.13.20.zip`，复制到 `skills\` 目录。

**要求**：DeepSeek Harness；会话启用**智能体团队**（未启用即回绝）；检索类学件需要联网工具。

### 说明

- 仓库 `rules/` 为**中文规则库**（36 个文件，内容为 0.13.20，与工作版一致）；本分发包中的工作用 skill 与手册为**中文**；早期英文译本已回退为中文。
- 推荐任务指南**不在包内**，首次运行时本地生成。
- 校验：`Get-FileHash .\hl-skill-setup-0.13.20.exe -Algorithm SHA256` 对照 `SHA256SUMS.txt`。

### 许可与源码

本发布以 **LGPL-3.0** 分发（见 `LICENSE`）。对应源码：skill 文件在 `humanities-learnware-v0.13.20.zip`；安装脚本见仓库 `build/installer-skill.iss`（另见 `docs/BUILDING.md`）。
