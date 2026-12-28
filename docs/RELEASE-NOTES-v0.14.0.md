# Humanities Learnware v0.14.0

**发布日期：** 2026-12-28 · **标签：** `v0.14.0` · **平台：** DeepSeek Harness（DSH）· **许可：** LGPL-3.0（见 `LICENSE`）

---

## 中文

### 本版内容

| 资产 | 用途 |
|---|---|
| `hl-skill-setup-0.14.0.exe` | Windows 安装包（用户级、含卸载器、已签名＋时间戳；skill 含 `tools/`） |
| `humanities-learnware-v0.14.0.zip` | 便携版 skill 文件夹（复制到 `~/.dsh/skills/`） |
| `USER-MANUAL-zh-v0.14.pdf` / `.docx` | 使用手册·中文（27 页；含 §4.11 效率与程序化检核、§9.8 FAQ） |
| `USER-MANUAL-en-v0.14.pdf` / `.docx` | User Manual · English（26 页；v0.14） |
| `INSTALL.md` | 安装指南（English + 中文） |
| `install-skill-compat.bat` / `.ps1` | 受限环境兼容安装（`Error 5 / is-*.tmp`） |
| `uninstall-skill-compat.bat` / `.ps1` | 兼容卸载 |
| `trust-cert.bat` / `.ps1` / `hl-studio-codesign.cer` | 信任自签名证书（可选） |
| `LICENSE` | LGPL-3.0 许可全文（含所并入的 GPL-3.0） |
| `SHA256SUMS.txt` | 所有资产 SHA-256 校验和 |
| `RELEASE-NOTES-v0.14.0.md` | 本文件 |

### 本版要点（0.14.0）

> 依据：本机 467 会话中 73 次 LW 角色子会话 / 3.636 亿 tokens 实测（2026-12-28 快照）：cacheRead 96.41%、output 1.10%；LW-0 审计/复审 49.20%；edit 主步 11.67%；`team_task_*` 7.17%；84/148 次 write 为一次性 .py。**只优化过程，不降低质量门、盲审独立性、引文核验、独立审计与留痕。**

- **硬约束 19 改写：首轮全审＋增量复审**：复审只带未决项＋变更文件（sha256/mtime）＋未变部分抽查；同一审计者、同一标准；哈希不符/证据缺失/新增关键文件 → 回全审；审计范围 **硬约束 1—27**。
- **新增硬约束 27：程序化检核**：关键节点运行 `tools/hlw.ps1`；`fail` 不得宣称通过、`unknown` 不得当 `pass`；只给事实，不替代语义审稿/G 门判决/独立审计；工具不可用 → 披露并回退手工。
- **新增 `references/efficiency.md`**：审计增量、批处理编辑（《修改单》）、步数预算与熔断、任务板里程碑、交接单最小化、动态路由、工具与护栏、试点验收；新增模板 `修改单.md`、`审计任务单.md`。
- **新增 `tools/`（hlw 0.14.0，零 LLM、只读、fail-closed）**：`hlw.ps1`＋`hlw.py`（text stats/scan、cite reconcile/fields、ledger check、forms check、deliver check、assets index、route check、audit pack、ruleslint）＋`hlw_meter.mjs`（多帧 zstd 日志；角色 label/任务文本推断；steps/tokens/cacheRead；预算预警）＋`selftest_hlw.py`＋`README.md`。
- **硬约束 6 改写：动态选路**：规则只定档位/温度/同源；route 以 `routes.local.md` 已核实路线为准（指南只作可选建议）；移除失效 `decision-model-preview` 备选；纯连通冒烟用轻量 skill＋最小断言。
- **修复漂移**：LW-0 审计范围 1—21→1—27；guide-creation「强制流程」→可选；硬约束按 1—27 重排；orchestration 硬编码路由表改为档位示例。
- **发布前真实案例测试（2026-12-28）**：在「境心创作阐述」（137 文件）与「十年水流东_开题报告」（353 文件）实跑 `audit pack` 等，发现并修复：① docx 合并单元格重复计数导致附件文本膨胀、deliver 假 fail 30 个 → 改为按 XML 元素身份去重，文本相似度恢复 0.95–1.0；② deliver 阈值调为 ≥0.95 pass / 0.80–0.95 warn / <0.80 fail，并跳过 `_work/_archive` 等中间目录（复测：境心 8 pass/0 fail/1 warn；开题 26 pass/0 fail/4 warn）；③ forms 支持 `**粗体标签**` 段与字段别名（开题 4 pass/5 warn → 8 pass/1 warn）；④ route/audit pack 识别表格式 `smoke_coverage`（9/9），主文档优先活跃 docx（跳过附件/审稿/中间稿）；`selftest_hlw.py` 扩到 15 项回归。
- **第二个真实案例测试（2026-12-28，`28分图鉴_文献`，958 活跃文件）**：在"多交付版本＋旧留痕在子目录＋项目内旧路由"的长期项目上再抓并修复：① 嵌套台账自动发现（`论文正文_汤轶帆\文件状态台账.json` 32 条一致，原 unknown）；② 路由向上查 3 层、取最新 last_check，多份冲突 → `audit.routes` warn（主用根表 0.14.0/9-9，标出旧表 0.13.12）；③ 主文档改取最新活跃 docx（12-09 旧报告 → 12-28 融合版报告）；④ forms 识别 `方向：A → B` 的 from/to；⑤ text scan 去掉"完全/唯一"误报词（28分 0 命中）；⑥ 交付摘要拆分无 PDF/相似度提示（整案 13 pass/0 fail/47 warn 均为历史稿无 PDF；融合版 1/1 成对 0.985）；`selftest` 17 项。**案例层真实发现**：12-28 最新交付无对应留痕/审计、本地旧路由过期、台账 925 个新文件未登记 → 已写入测试报告，交用户/独立审计处理。
- **使用样例测试（2026-12-28，发布前，合成样例）**：按 README 典型开口 #1「从零开始一篇论文」制作**干净样例项目**（15 个文件，含带 2 个 REF 引文的 docx＋PDF、完整留痕、台账、路由表）＋8 个反例；正例 14 条命令全部按文档输出（`audit pack` 11 pass/0 warn；表单 3 pass；台账 15 条一致；交付 0.976；路由 10 pass；引文 2/2；`ruleslint` 14 pass；`selftest` 17/17）；反例验证 fail/warn/unknown 与 exit 1/0/2。发现并修复：①`审计任务单-*.md` 被误计入"审计报告"留痕（2→1，加 selftest 回归）；②`forms` 对带括号的可选项名（入口模型（entry_model））误报未填（改为去括号匹配）。样例不调用模型、不代表真实学件运行；报告见 `校验\hlw使用样例-0.14.0-20261228\使用样例测试报告-0.14.0.md`。
- **使用手册**：因 0.13→0.14 大版本，中英双语手册更新为 v0.14（中文 27 页 / English 26 页；仅在大版本更新时修订；0.14.x 小版本不修改手册）。
- **平台层（需 DSH 支持，未改运行时）**：角色级工具白名单、gateway 按角色注入简报、运行时硬步数/工具锁定——当前以软规则＋任务提示＋工具＋流程纪律落地（见 `efficiency.md` §8）。

### 安装

1. 下载并运行 `hl-skill-setup-0.14.0.exe`（默认 `%USERPROFILE%\.dsh\skills\humanities-learnware`）；受限环境用 `install-skill-compat.bat`。
2. 新开 DSH 会话生效。
3. 工具自测（可选）：`python tools\selftest_hlw.py`；规则自检：`tools\hlw.ps1 ruleslint`。

便携版：解压 `humanities-learnware-v0.14.0.zip`，复制到 `skills\` 目录。

**要求**：DeepSeek Harness；会话启用智能体团队；检索类学件需要联网工具；`tools/` 需 Python（DSH 自带即可）与 Node（仅 `meter`）。

### 校验

```powershell
Get-FileHash .\hl-skill-setup-0.14.0.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```

### 仓库与工作版

- 仓库 `rules/` 为**中文规则库**（39 个文件：SKILL.md、references/、templates/，含 `efficiency.md`、`修改单.md`、`审计任务单.md`）；`tools/hlw/` 为 skill 内 `tools/` 的代码镜像。
- 使用手册：**v0.14**，仅在大版本更新时修订。
- 推荐任务指南**不在包内、可选**：推荐性可选工具，需要选型参考时本地生成（不参与连通性判断）。

### 许可与源码

本发布以 **LGPL-3.0** 分发（见 `LICENSE`）。对应源码：skill 文件（含 `tools/`）在 `humanities-learnware-v0.14.0.zip`；安装脚本见仓库 `build/installer-skill.iss`（另见 `docs/BUILDING.md`）。

### 链接

- 仓库：本 GitHub 仓库（README、中文 `rules/`、`tools/hlw/`、docs）
- 变更记录：`CHANGELOG.md`
- 问题反馈：仓库 Issues

---

## English

### What is in this release

| Asset | Purpose |
|---|---|
| `hl-skill-setup-0.14.0.exe` | Windows installer (per-user, includes uninstaller; signed + timestamped; skill includes `tools/`) |
| `humanities-learnware-v0.14.0.zip` | Portable skill folder (copy into `~/.dsh/skills/`) |
| `USER-MANUAL-zh-v0.14.pdf` / `.docx` | User manual · Chinese (27 pages; §4.11 efficiency & programmatic checks, §9.8 FAQ) |
| `USER-MANUAL-en-v0.14.pdf` / `.docx` | User manual · English (26 pages; v0.14) |
| `INSTALL.md` | Install guide (English + Chinese) |
| `install-skill-compat.bat` / `.ps1` | Compatibility installer for restricted environments (`Error 5 / is-*.tmp`) |
| `uninstall-skill-compat.bat` / `.ps1` | Compatibility uninstaller |
| `trust-cert.bat` / `.ps1` / `hl-studio-codesign.cer` | Trust the self-signed code-signing certificate (optional) |
| `LICENSE` | LGPL-3.0 license text (with GPL-3.0 incorporated) |
| `SHA256SUMS.txt` | SHA-256 checksums for all release assets |
| `RELEASE-NOTES-v0.14.0.md` | This file |

### Highlights (0.14.0)

> Evidence: 73 LW role sub-sessions / 363.6M tokens measured across 467 local sessions (2026-12-28 snapshot): cacheRead 96.41%, output 1.10%; LW-0 audit/re-audit 49.20%; edit-main steps 11.67%; `team_task_*` 7.17%; 84/148 writes were one-off .py scripts. **Process optimizations only — quality gates, blind review independence, citation verification, independent audit and audit trail are not reduced.**

- **Hard constraint 19 rewritten: full first-pass audit + incremental re-audit**: re-audit carries open items + changed files (sha256/mtime) + unchanged sampling; same auditor, same standard; hash mismatch / missing evidence / new key files → full re-audit; audit scope **hard constraints 1–27**.
- **New hard constraint 27: programmatic checks**: run `tools/hlw.ps1` at key gates; `fail` never passes, `unknown` never counts as `pass`; programs provide facts only — no semantic review, gate verdict, or audit conclusion; if unavailable, disclose and fall back to manual checks.
- **New `references/efficiency.md`**: incremental audit, batched edits (change list), step budgets and loop breakers, milestone task-board updates, minimal handoffs, dynamic routing, tools & guardrails, pilot acceptance; new templates `修改单.md`, `审计任务单.md`.
- **New `tools/` (hlw 0.14.0, zero-LLM, read-only, fail-closed)**: `hlw.ps1` + `hlw.py` (text stats/scan, cite reconcile/fields, ledger check, forms check, deliver check, assets index, route check, audit pack, ruleslint) + `hlw_meter.mjs` (multi-frame zstd logs; role inference from label/task text; steps/tokens/cacheRead; budget warnings) + `selftest_hlw.py` + `README.md`.
- **Hard constraint 6 rewritten: dynamic routing**: rules define tiers/temperature/same-source only; routes come from verified routes in `routes.local.md` (guide is an optional suggestion); failed `decision-model-preview` backup removed; pure connectivity smoke uses a lightweight skill + minimal assertion.
- **Drift fixes**: LW-0 audit scope 1–21 → 1–27; guide-creation "mandatory" wording corrected; hard constraints reordered 1–27; hard-coded routing tables replaced by tier examples.
- **Pre-release real-case test (2026-12-28)**: ran `audit pack` etc. on `境心创作阐述` (137 files) and `十年水流东_开题报告` (353 files). Found and fixed: ① merged docx table cells were double-counted, inflating attachment text and causing 30 false deliver failures → dedupe by XML element identity; text similarity restored to 0.95–1.0; ② deliver thresholds now ≥0.95 pass / 0.80–0.95 warn / <0.80 fail, skipping `_work/_archive` intermediates (retest: 8 pass/0 fail/1 warn; 26 pass/0 fail/4 warn); ③ forms now handles `**bold-label**` sections and field aliases (4 pass/5 warn → 8 pass/1 warn); ④ route/audit pack read table-form `smoke_coverage` (9/9); main doc prefers active docx over attachments/reviews; `selftest_hlw.py` expanded to 15 regression checks.
- **Second real-case test (2026-12-28, `28分图鉴_文献`, 958 active files)**: on a long-lived project (multiple deliverable versions + legacy trail in a subfolder + stale project-local route table) found and fixed: ① nested ledger auto-discovery (`论文正文_汤轶帆\文件状态台账.json`, 32 entries matched; previously unknown); ② routes searched up 3 levels, newest `last_check` wins, conflicting copies → `audit.routes` warn (root 0.14.0/9-9 primary; stale local 0.13.12 flagged); ③ main doc = newest active docx (old 12-09 report → 12-28 fusion report); ④ forms infer from/to from `方向：A → B`; ⑤ text scan drops noisy "完全/唯一" overclaim tokens (28分: 0 hits); ⑥ deliver breakdown separates missing-PDF vs similarity warnings (whole project 13 pass/0 fail/47 warn all legacy missing PDFs; fusion 1/1 paired at 0.985); selftest now 17 checks. **Case-level findings**: the 12-28 deliverables have no matching trail/audit, the local route table is stale, and 925 files are unregistered in the ledger → reported for the user/independent auditor.
- **Usage-sample test (2026-12-28, pre-release, synthetic)**: built a clean sample project per README opening #1 ("start a paper from scratch"; 15 files: diagnosis card, parameter card, handoff, avoid-list, change list, audit task sheet, LW-0 audit report, running statement, ledger, route table, docx+PDF with 2 REF-field citations, duplicate attachment, setting-question list) plus 8 negative cases. All 14 positive commands matched the documented behaviour (`audit pack` 11 pass/0 warn; forms 3 pass; ledger 15 unchanged; deliver 0.976; route 10 pass; citations 2/2; `ruleslint` 14 pass; `selftest` 17/17); negatives confirmed fail/warn/unknown with exit 1/0/2. Fixed: ① `审计任务单-*.md` was miscounted as an audit-report trail (2→1; regression added); ② `forms` falsely reported optional fields with parentheses (e.g. 入口模型（entry_model）) as missing. The sample does not call models and is not a real learnware run; report at `校验\hlw使用样例-0.14.0-20261228\使用样例测试报告-0.14.0.md`.
- **User manual**: v0.14 (Chinese 27 pages / English 26 pages) because this is a major release (0.13→0.14); revised on major releases only — 0.14.x minor releases do not modify the manual.
- **Platform layer (requires DSH support; runtime unchanged)**: per-role tool allowlists, gateway role-brief injection, runtime step caps — currently implemented as soft rules + task prompts + tools + process discipline (see `efficiency.md` §8).

### Installation

1. Run `hl-skill-setup-0.14.0.exe` (default `%USERPROFILE%\.dsh\skills\humanities-learnware`); in restricted environments use `install-skill-compat.bat`.
2. Open a new DSH session.
3. Optional: `python tools\selftest_hlw.py`; rule lint: `tools\hlw.ps1 ruleslint`.

Portable: extract `humanities-learnware-v0.14.0.zip` and copy the folder into `%USERPROFILE%\.dsh\skills\` (or `$DSH_HOME/skills/`).

**Requirements:** DeepSeek Harness; Agent Teams enabled; a web search tool for retrieval tasks; `tools/` needs Python (bundled with DSH) and Node (for `meter` only).

### Verify downloads

```powershell
Get-FileHash .\hl-skill-setup-0.14.0.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```

### Repository vs. working skill

- The repository's `rules/` is the **Chinese** rule base (39 files: SKILL.md, references/, templates/, including `efficiency.md`, `修改单.md`, `审计任务单.md`); `tools/hlw/` mirrors the skill's `tools/` code.
- The user manual is **v0.14**, revised only on major releases.
- The recommended task guide is **not** in this package and is **optional**: a recommended tool generated locally when needed (not a connectivity basis).

### License & source

This release is distributed under **LGPL-3.0** (see `LICENSE`). Corresponding source: the skill files (including `tools/`) are in `humanities-learnware-v0.14.0.zip`; the installer script is in the repository at `build/installer-skill.iss` (see `docs/BUILDING.md`).

### Links

- Repository: this GitHub repository (README, Chinese `rules/`, `tools/hlw/`, docs)
- Changelog: `CHANGELOG.md`
- Issues: the repository Issues page
