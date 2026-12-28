# Humanities Learnware (学件坞)

[中文](#中文) · [English](#english)

---

## 中文

**人文社科学件坞（Humanities Learnware）** 是一个面向人文社科科研写作的 DeepSeek Harness（DSH）skill，基于周志华提出的**学件（learnware）**范式：模型 + 规约（说清解决什么问题、需要什么输入、做到什么程度算合格、什么时候不该用）。

它把科研流程拆成 **9 个流程学件 + 1 个路由学件**：先做任务诊断，再按需分派学件，各学件上下文隔离，只经交接单传递信息；每个阶段都有可判定的质量门（G0–G8）。

**当前版本：** `0.14.0`（2026-12-28） ｜ **平台：** DeepSeek Harness（DSH） ｜ **状态：** 稳定、持续演进。

### 主要能力

- **先诊断再动手**：Dock（LW-0）先出任务诊断卡；起手学件不超过 4 个。
- **效率与程序化检核（0.14）**：首轮全审＋增量复审；批处理编辑；步数预算与熔断；`tools/hlw.ps1` 本地检核器（零 LLM、只读、只给事实）；模型路由动态化（以 `routes.local.md` 为准）。
- **9 个流程学件**：问题打磨（LW-1）、文献测绘（LW-2）、方法论证（LW-3）、材料考据（LW-4）、写作（LW-5）、对抗审稿（LW-6）、校对（LW-7）、投稿与回应（LW-8），另有路由（LW-R）。
- **质量门 G0–G8**：每阶段可判定；不过门退回上游返工；
- **网关入口与 LW-0 模型选择**：所有对话先经 `skill_gateway` → LW-0 任务分配；LW-0 模型可在 DSH 输入框的模型选择器中选择（`entry_model`）；LW-R 每次自检全量冒烟所有可能调用的模型。
- **双语使用手册**：仓库根目录提供中文版与英文版使用手册（`USER-MANUAL-zh-v0.14.pdf`、`USER-MANUAL-en-v0.14.pdf`），可直接下载；非大版本更新一律不改动手册；
- **多模型路由**：推理/生成/抽取/核查/对抗五档，同源须标注；推荐任务指南为**推荐性可选工具**（按需生成，不强制）。
- **必要时联网检索**（检索类学件）并留痕：工具、检索式、日期、命中、链接、采信理由；写作学件不联网、不加事实。
- **海外模型**：先东海岸英文生成，再做一轮学术化翻译（专有名词/术语保留英文原词＋括号中译）。
- **真实性红线**：查不到标「待核」且不入正文；不编造文献、版本、价格。
- **运行声明**：每次回答首行报告学件、模型与版本、联网/翻译、语言。
- **问题清单**：涉及设定、不确定或核心待探讨的问题，先起草清单 → 专项审阅（精准性/覆盖性/无臆想）→ Word＋PDF 双份 → 用户确认；禁止臆想。
- **任务结束审计**：交付前由 LW-0 独立子智能体审流程真实性与合规性；不通过不得交付。
- **文件状态台账与避雷清单**：发现用户改动（不用旧版覆盖）；登记被否定的表达并在交付前验证命中为 0。

### 仓库结构

见上方 [Repository layout](#repository-layout)。**规则库已开放（中文）**：`rules/` 为中文规则库镜像（39 个文件）；`tools/hlw/` 为 skill 内 `tools/` 的代码镜像（SKILL.md、references/、templates/，39 个文件，与工作版一致），供阅读与评估；早期英文译本已回退为中文。详见 [`rules/README.md`](rules/README.md)。

### 安装

- **方式 A（推荐）**：从仓库 **Releases** 下载 `hl-skill-setup-0.14.0.exe`，安装到 `%USERPROFILE%\.dsh\skills\humanities-learnware`（用户级、含卸载器、已签名）；受限环境可用兼容模式安装脚本。
- **方式 B**：解压 `humanities-learnware-v0.14.0.zip` 复制到 `~/.dsh/skills/`。
- **方式 C（阅读规则库）**：`rules/` 为中文规则库（与工作版一致，39 个文件）；工作用 skill 请从 Releases 安装包或便携 zip 安装。

### 使用

1. 会话须启用**智能体团队**（团队任务板 + 可派生子智能体）。
2. **网关入口 → LW-0**：所有对话（含概念问答、格式细节、闲聊）先经 `skill_gateway` 接入，交 **LW-0** 做任务诊断与分配；**LW-0 模型可在 DSH 输入框的模型选择器中选择**（`entry_model`），未选择时用默认入口；不得绕过网关直接开工或直接回答。
3. 需要给执行角色分派时先启动 LW-R 路由核实（双通道 + 全量冒烟）。
4. **可选**：需要选型参考时，skill 可在项目目录生成**推荐任务指南**（推荐性可选工具，不强制、不随包附带、手册不披露具体模型）；不生成不影响使用。
5. 给出任务（目标/材料/交付形态/验收标准），skill 诊断、分派、过门。
6. 回答首行为运行声明：`【运行声明】学件：… ｜ 模型：<provider>/<model>（<版本>） ｜ 联网：… ｜ 翻译：… ｜ 语言：…`

完整说明见仓库根目录（第一级列表）：**中文版** [`USER-MANUAL-zh-v0.14.pdf`](USER-MANUAL-zh-v0.14.pdf)（27 页，含尾部附录「常见问题清单（FAQ）与解决办法）」与 **English** [`USER-MANUAL-en-v0.14.pdf`](USER-MANUAL-en-v0.14.pdf)（26 页）；`docs/` 下有对应 DOCX。**手册版本号只显示 0.13 两位**；仅在 0.13→0.14 等大版本更新时修订，**非大版本更新一律不改动手册**（0.14.x 小版本复用同一手册，详见 CHANGELOG）与 [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)（英文）。

### AI 使用声明

本项目在三个层面上使用 AI，特此明确披露：

1. **项目开发**：本 skill 的规则、模板与文档——以及英文说明文档和此前的英文规则译本——在开发与翻译过程中使用了 AI 模型与智能体辅助（DeepSeek Harness，含子智能体）。设计决策、核验与维护由维护者负责。AI 生成内容可能有误；以中文工作规则为准。
2. **skill 运行**：运行本 skill 时，你提供的任务输入（文本、草稿、材料）及相关项目文件会发送到你在 DSH 环境中配置的大模型 API。本 skill 会编排多个 AI 模型（推理、写作、抽取、核查、对抗审稿）。启用联网检索时，检索词会发送给搜索工具。**未经所在机构、资助方或数据协议许可，请勿提交涉密、个人隐私或未公开材料。**
3. **研究成果**：本 skill 是辅助工具，不替代研究者。输出是 AI 辅助草稿，可能有误、不全或有偏差；所有引文、引语、档案出处、数字与事实性主张，在提交或发表前必须由作者对照一手材料核实。skill 的质量门、"待核"标记、对抗审稿与引文核对能降低但不能消除出错风险。
4. **向机构/期刊披露**：许多高校、期刊与资助方要求作者披露 AI 使用。本 skill 可协助你起草 AI 使用声明（所用工具/模型、使用范围、核验步骤），但**遵守相关规定是作者的责任**；请按所在机构与目标期刊的要求披露 AI 使用情况。
5. **不编造来源**：本 skill 的规则禁止编造文献、数据与版本；无法核实的条目须标「待核」，且不得进入正文。使用前仍请自行核对。
6. **人的责任**：最终成果的学术诚信由作者负责。

### 许可

**GNU 宽通用公共许可证 v3.0（LGPL-3.0）。** 版权所有 (C) 2026 Humanities Learnware（学件坞）维护者。

本项目是自由软件：你可以依据自由软件基金会发布的 GNU 宽通用公共许可证（第 3 版或你选择的任何更高版本）条款重新分发和/或修改它。分发是希望它有用，但不提供任何担保；甚至不提供适销性或特定用途适用性的默示担保。完整条款见 [`LICENSE`](LICENSE)（LGPL-3.0 及所并入的 GPL-3.0 全文）。

LGPL-3.0 允许将本作品与其他软件（包括非自由软件）结合使用或链接，但对本作品本身的修改须继续以 LGPL-3.0 发布。发布二进制对应的源码：skill 文件包含在便携版 `humanities-learnware-v0.14.0.zip` 中，安装脚本见 [`build/installer-skill.iss`](build/installer-skill.iss)，构建说明见 [`docs/BUILDING.md`](docs/BUILDING.md)。

---

## English

**Humanities Learnware** is a DeepSeek Harness (DSH) skill for humanities and social-science research writing, built on the **learnware** paradigm proposed by Zhou Zhihua: a model plus a **specification** that states what problem it solves, what input it needs, what counts as good enough, and when it must not be used.

It turns the research workflow into **9 process learnwares + 1 routing learnware**. Work starts with a task diagnosis, then only the needed learnwares are dispatched, each with an isolated context; information crosses between them only through a handoff slip. Every stage has a decidable quality gate (G0–G8).

**Current version:** `0.14.0` (2026-12-28) · **Platform:** DeepSeek Harness (DSH) · **Status:** stable, actively evolving.

### Features

- **Diagnosis first**: Dock (LW-0) produces a task diagnosis card before any writing; at most 4 learnwares start together.
- **Efficiency & programmatic checks (0.14)**: full first-pass audit + incremental re-audit; batched edits; step budgets and loop breakers; local `tools/hlw.ps1` checker (zero-LLM, read-only, facts only); dynamic routing driven by `routes.local.md`.
- **9 process learnwares**: question refinement (LW-1), literature mapping (LW-2), method alignment (LW-3), source criticism (LW-4), drafting (LW-5), red-team review (LW-6), proofreading/citation check (LW-7), venue fit & response letters (LW-8), plus routing (LW-R).
- **Quality gates G0–G8**: decidable pass/fail criteria per stage; failed gates send the work back to the right upstream learnware.
- **Bilingual manual at the repository root**: Chinese and English editions (`USER-MANUAL-zh-v0.14.pdf`, `USER-MANUAL-en-v0.14.pdf`); non-major releases never modify the manual;
- **Gateway entry & LW-0 model choice**: every conversation first goes through `skill_gateway` to LW-0 for task allocation; the LW-0 model can be selected in the DSH input-box model selector (`entry_model`); each LW-R self-check smoke-tests all potentially callable models (no sampling).
- **Multi-model routing**: five tiers (reasoning / generation / extraction / verification / adversarial) with same-source annotation; the task guide is a recommended, optional tool generated locally on demand (not mandatory).
- **Web retrieval when needed** (search-type learnwares), with an audit trail: tool, query, date, hits, links, adoption reason. Writing still never goes online and never adds facts.
- **Overseas models**: generation in East Coast American English, then one pass of academic translation into Chinese (proper nouns and terms keep the English original and add a Chinese gloss in parentheses).
- **Truthfulness rules**: unverifiable content must be marked "pending verification (待核)" and never enters the final text; no fabricated references, versions, or prices.
- **Running declaration**: every response starts with a single-line declaration of learnwares called, model and version, retrieval/translation, and language.
- **Question list for uncertain/setting issues**: when a task involves assumptions, uncertainty, or core issues to discuss, the skill drafts a question list, runs a dedicated review (precision, coverage, no speculation), outputs it as Word + PDF, and asks the user to confirm — speculation is forbidden.
- **Task-end audit**: LW-0 audits process authenticity and compliance before delivery; a failed audit blocks delivery.
- **File-state ledger & avoid-list**: detects user edits to project files (never overwrites them with stale versions); records user-rejected phrasings and verifies zero hits before delivery.

### Repository layout

```
.
├── README.md                     # bilingual overview (this file)
├── USER-MANUAL-zh-v0.14.pdf      # 使用手册·中文（27 页；仓库根目录/第一级）
├── USER-MANUAL-en-v0.14.pdf      # User manual · English (26 pages; repo root)
├── LICENSE
├── VERSION
├── CHANGELOG.md
├── tools/
│   └── hlw/                       # hlw 本地确定性检核器（skill 内 tools/ 的仓库镜像）
│       ├── hlw.ps1 / hlw.py       # text/cite/ledger/forms/deliver/assets/route/audit pack/ruleslint
│       ├── hlw_meter.mjs          # 角色/会话 steps/tokens 计量
│       ├── selftest_hlw.py        # 自检
│       └── README.md
├── docs/
│   ├── USER-MANUAL-zh-v0.14.docx # 使用手册·中文 DOCX
│   ├── USER-MANUAL-en-v0.14.docx # User manual · English DOCX
│   ├── user-manual.md            # manual source text (Chinese)
│   ├── INSTALL.md                # install guide (English + 中文)
│   ├── BUILDING.md               # build & corresponding-source notes
│   ├── AUTOMATION.md             # auto sync-to-GitHub pipeline & credentials
│   ├── ARCHITECTURE.md           # architecture overview (English)
│   └── RELEASE-NOTES-v0.14.0.md # GitHub release notes (中文在前、English after)
├── build/
│   ├── installer-skill.iss       # Inno Setup build script
│   └── icon.ico
├── tools/
│   └── sync-to-github.ps1        # one-command sync / publish script
└── rules/
    ├── README.md                 # rule-base notes (Chinese, open)
    ├── SKILL.md                  # core dispatch rules and hard constraints (Chinese)
    ├── references/*.md           # learnware specs (Chinese)
    └── templates/*.md            # templates (Chinese filenames)
```

**The rule base is published in Chinese.** `SKILL.md`, `references/` and `templates/` are mirrored from the Chinese working source into `rules/` (39 files); the local checker is mirrored into `tools/hlw/` for reading and evaluation on GitHub. The working skill and the manual are Chinese as well, distributed via the Releases installer/portable zip. An English translation was published earlier and is superseded by the Chinese rule base. See [`rules/README.md`](rules/README.md).

### Installation

**Option A — installer (recommended).** Download `hl-skill-setup-0.14.0.exe` from the repository **Releases** page and run it. It installs to `%USERPROFILE%\.dsh\skills\humanities-learnware` (per-user, no admin), includes an uninstaller, and is code-signed (self-signed certificate; trust script included in the release).

**Option B — portable zip.** Extract `humanities-learnware-v0.14.0.zip` and copy the folder to `~/.dsh/skills/` (or `$DSH_HOME/skills/`).

**Option C — read the rule base in the repository.** `rules/` contains the Chinese rule base (SKILL.md, references/, templates/, 39 files) mirrored from the working source, for reading and review. Install the working skill from the Releases installer or portable zip; to build from source, use the portable zip's skill folder plus `build/installer-skill.iss` (see `docs/BUILDING.md`).


### Usage

1. **Prerequisites** — the session must have Agent Teams enabled (team task board + sub-agent spawning); otherwise the skill refuses to run.
2. **Gateway entry → LW-0** — every conversation (including concept questions, format details and small talk) first enters through `skill_gateway` and is handed to **LW-0** for task diagnosis and allocation; **the LW-0 model can be chosen in the DSH input-box model selector** (`entry_model`); if not chosen, a default entry model is used; bypassing the gateway to start work or answer directly is forbidden.
3. **LW-R routing check** — before dispatching execution roles, start LW-R (two-channel probe + full smoke test of all potentially callable models).
4. **Optional guide** — when you want a preference list for model selection, the skill *can* create a **personal task guide**. The guide is a **recommended, optional tool** — not a prerequisite; not shipped with the package and not shown in the manual.
5. **Then** — describe your task (goal, materials, deliverable, acceptance criteria). The skill diagnoses, dispatches learnwares, and enforces quality gates.
6. **Response format** — every answer starts with a running declaration, e.g.:
   `【运行声明】学件：LW-6 RedTeam ｜ 模型：<provider>/<model>（<version>） ｜ 联网：否 ｜ 翻译：无 ｜ 语言：中文`

See the manuals at the repository root (first-level listing): Chinese [`USER-MANUAL-zh-v0.14.pdf`](USER-MANUAL-zh-v0.14.pdf) (27 pages, with the FAQ appendix) and English [`USER-MANUAL-en-v0.14.pdf`](USER-MANUAL-en-v0.14.pdf) (26 pages); DOCX copies are in `docs/`. The manual version shows only major.minor `0.13`; it is revised only on major releases — **non-major updates never modify the manual** (0.14.x patches reuse it; see CHANGELOG). Design overview: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

### Versioning & maintenance

- Semantic-ish version scheme `0.13.x`; see [`CHANGELOG.md`](CHANGELOG.md).
- The user manual is versioned by major.minor (`v0.14`), lives at the repository root in Chinese and English (DOCX in `docs/`), and is **never modified on non-major updates**; only major releases revise it. Release assets include both languages.
- If you use the optional local task guide, it is refreshed every 2 months; model versions are verified at initialization and on each periodic check (provider list → official docs → self-report, marked pending if unknown).
- The optional guide has explicit exit conditions: failed verification, or expiry (2 months + 1 month grace) without update and without the user's explicit permission to keep using it.

### Security & privacy

- The skill runs locally; it does not upload content anywhere except the model API you configure.
- The rule base is open in this repository in Chinese (`rules/`), mirrored from the working skill. Do not commit API keys or private materials.
- Please do not commit API keys, credentials, or private materials.

### AI Usage Statement

We disclose AI involvement explicitly, in three distinct roles:

1. **Project development.** The skill's rules, templates and documentation — and the English documentation and the earlier English rule-base translation — were developed and translated with the assistance of AI models and agents (DeepSeek Harness, including sub-agents). Design decisions, verification and maintenance remain the maintainer's responsibility. AI-generated content may contain errors; the Chinese working rules are authoritative.
2. **Skill operation.** When you run the skill, your task inputs (texts, drafts, materials you provide) and relevant project files are sent to the LLM API(s) configured in your DSH environment. The skill orchestrates multiple AI models (reasoning, drafting, extraction, verification, adversarial review). When web retrieval is enabled, queries are sent to search tools. **Do not submit confidential, personal or unpublished materials unless permitted by your institution, funder or data agreement.**
3. **Research outputs.** The skill assists but does not replace the researcher. Outputs are AI-assisted drafts and may be wrong, incomplete or biased. Every citation, quotation, archival reference, number and factual claim must be verified against primary sources by the author before submission or publication. The skill enforces quality gates, "pending verification" marking, adversarial review and citation checks, but these reduce — not eliminate — the risk of error.
4. **Disclosure to your institution or venue.** Many universities, journals and funders require authors to disclose AI assistance. The skill can help you prepare an AI-use statement (tools/models used, scope, verification steps), but **compliance with the applicable policy is the author's responsibility**; disclose AI use according to your institution's and target venue's rules.
5. **No fabricated sources.** The skill's rules forbid fabricating references, data or versions; unverifiable items must be marked "pending verification" and cannot enter final prose. Verify before use.
6. **Human accountability.** The author is responsible for the integrity of the final work.

### License

**GNU Lesser General Public License v3.0 (LGPL-3.0).** Copyright (C) 2026 Humanities Learnware (学件坞) maintainers.

This project is free software: you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See [`LICENSE`](LICENSE) for the full text (LGPL-3.0 and the incorporated GPL-3.0).

LGPL-3.0 lets you use and link this work with other software, including non-free programs, while modifications to this work itself must remain under LGPL-3.0. Corresponding source for release binaries: the skill files are contained in `humanities-learnware-v0.14.0.zip` (portable); the installer script is in [`build/installer-skill.iss`](build/installer-skill.iss); see [`docs/BUILDING.md`](docs/BUILDING.md).
