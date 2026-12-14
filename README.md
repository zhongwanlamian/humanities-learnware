# Humanities Learnware (学件坞)

[English](#english) · [中文](#中文)

---

## English

**Humanities Learnware** is a DeepSeek Harness (DSH) skill for humanities and social-science research writing, built on the **learnware** paradigm proposed by Zhou Zhihua: a model plus a **specification** that states what problem it solves, what input it needs, what counts as good enough, and when it must not be used.

It turns the research workflow into **9 process learnwares + 1 routing learnware**. Work starts with a task diagnosis, then only the needed learnwares are dispatched, each with an isolated context; information crosses between them only through a handoff slip. Every stage has a decidable quality gate (G0–G8).

**Current version:** `0.13.18` (2026-12-15) · **Platform:** DeepSeek Harness (DSH) · **Status:** stable, actively evolving.

### Features

- **Diagnosis first**: Dock (LW-0) produces a task diagnosis card before any writing; at most 4 learnwares start together.
- **9 process learnwares**: question refinement (LW-1), literature mapping (LW-2), method alignment (LW-3), source criticism (LW-4), drafting (LW-5), red-team review (LW-6), proofreading/citation check (LW-7), venue fit & response letters (LW-8), plus routing (LW-R).
- **Quality gates G0–G8**: decidable pass/fail criteria per stage; failed gates send the work back to the right upstream learnware.
- **Multi-model routing**: five tiers (reasoning / generation / extraction / verification / adversarial) with same-source annotation; per-user guide generated locally at first run.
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
├── LICENSE
├── VERSION
├── CHANGELOG.md
├── docs/
│   ├── USER-MANUAL-v0.13.18.pdf  # user manual (Chinese, 17 pages)
│   ├── USER-MANUAL-v0.13.18.docx
│   ├── user-manual.md            # manual source text (Chinese)
│   ├── INSTALL.md                # install guide (English + 中文)
│   ├── BUILDING.md               # build & corresponding-source notes
│   ├── AUTOMATION.md             # auto sync-to-GitHub pipeline & credentials
│   ├── ARCHITECTURE.md           # architecture overview (English)
│   └── RELEASE-NOTES-v0.13.18.md # GitHub release notes (English + 中文)
├── build/
│   ├── installer-skill.iss       # Inno Setup build script
│   └── icon.ico
├── tools/
│   └── sync-to-github.ps1        # one-command sync / publish script
└── rules/
    ├── README.md                 # rule-base notes (English, open)
    └── en/
        ├── SKILL.md              # English translation of the core rules
        ├── references/*.md       # English translation of the learnware specs
        └── templates/*.md        # English translation of the templates
```

**The rule base is open in English.** `SKILL.md`, `references/` and `templates/` are published under `rules/en/` as a faithful English translation for reading and evaluation on GitHub. The working skill remains Chinese and is distributed via the Releases installer/portable zip; the Chinese runtime rules are not committed to this repository. See [`rules/README.md`](rules/README.md).

### Installation

**Option A — installer (recommended).** Download `hl-skill-setup-0.13.18.exe` from the repository **Releases** page and run it. It installs to `%USERPROFILE%\.dsh\skills\humanities-learnware` (per-user, no admin), includes an uninstaller, and is code-signed (self-signed certificate; trust script included in the release).

**Option B — portable zip.** Extract `humanities-learnware-v0.13.18.zip` and copy the folder to `~/.dsh/skills/` (or `$DSH_HOME/skills/`).

**Option C — read the English rule base.** `rules/en/` contains the complete rule base translated into English for reading, review and evaluation. It is a reference translation; the working skill runs in Chinese and is installed from the Releases installer or portable zip. To build the working skill from source, obtain the Chinese working files from the maintainer.


### Usage

1. **Prerequisites** — the session must have Agent Teams enabled (team task board + sub-agent spawning); otherwise the skill refuses to run. The first use must start the LW-R router.
2. **First run** — after the router writes `routes.local.md` (available models, real versions, same-source mapping, web access), the skill creates a **personal task guide** in your project folder. The guide is *not* shipped with the package and is not shown in the manual: it is generated locally from your model list and official documentation.
3. **Then** — describe your task (goal, materials, deliverable, acceptance criteria). The skill diagnoses, dispatches learnwares, and enforces quality gates.
4. **Response format** — every answer starts with a running declaration, e.g.:
   `【运行声明】学件：LW-6 RedTeam ｜ 模型：<provider>/<model>（<version>） ｜ 联网：否 ｜ 翻译：无 ｜ 语言：中文`

See [`docs/USER-MANUAL-v0.13.18.pdf`](docs/USER-MANUAL-v0.13.18.pdf) for the full manual (Chinese) and [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the design overview (English).

### Versioning & maintenance

- Semantic-ish version scheme `0.13.x`; see [`CHANGELOG.md`](CHANGELOG.md).
- The local task guide is refreshed every 2 months; model versions are verified at initialization and on each periodic check (provider list → official docs → self-report, marked pending if unknown).
- The guide has explicit exit conditions: failed verification, or expiry (2 months + 1 month grace) without update and without the user's explicit permission to keep using it.

### Security & privacy

- The skill runs locally; it does not upload content anywhere except the model API you configure.
- The rule base is open in this repository in English translation (`rules/en/`); the working Chinese skill is distributed via Releases. Do not commit API keys or private materials.
- Please do not commit API keys, credentials, or private materials.

### AI Usage Statement

We disclose AI involvement explicitly, in three distinct roles:

1. **Project development.** The skill's rules, templates and documentation — including the English translation in `rules/en/` — were developed and translated with the assistance of AI models and agents (DeepSeek Harness, including sub-agents). Design decisions, verification and maintenance remain the maintainer's responsibility. AI-generated content may contain errors; the English rule base is a reference translation, and the Chinese working rules are authoritative.
2. **Skill operation.** When you run the skill, your task inputs (texts, drafts, materials you provide) and relevant project files are sent to the LLM API(s) configured in your DSH environment. The skill orchestrates multiple AI models (reasoning, drafting, extraction, verification, adversarial review). When web retrieval is enabled, queries are sent to search tools. **Do not submit confidential, personal or unpublished materials unless permitted by your institution, funder or data agreement.**
3. **Research outputs.** The skill assists but does not replace the researcher. Outputs are AI-assisted drafts and may be wrong, incomplete or biased. Every citation, quotation, archival reference, number and factual claim must be verified against primary sources by the author before submission or publication. The skill enforces quality gates, "pending verification" marking, adversarial review and citation checks, but these reduce — not eliminate — the risk of error.
4. **Disclosure to your institution or venue.** Many universities, journals and funders require authors to disclose AI assistance. The skill can help you prepare an AI-use statement (tools/models used, scope, verification steps), but **compliance with the applicable policy is the author's responsibility**; disclose AI use according to your institution's and target venue's rules.
5. **No fabricated sources.** The skill's rules forbid fabricating references, data or versions; unverifiable items must be marked "pending verification" and cannot enter final prose. Verify before use.
6. **Human accountability.** The author is responsible for the integrity of the final work.

### License

**GNU Lesser General Public License v3.0 (LGPL-3.0).** Copyright (C) 2026 Humanities Learnware (学件坞) maintainers.

This project is free software: you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See [`LICENSE`](LICENSE) for the full text (LGPL-3.0 and the incorporated GPL-3.0).

LGPL-3.0 lets you use and link this work with other software, including non-free programs, while modifications to this work itself must remain under LGPL-3.0. Corresponding source for release binaries: the skill files are contained in `humanities-learnware-v0.13.18.zip` (portable); the installer script is in [`build/installer-skill.iss`](build/installer-skill.iss); see [`docs/BUILDING.md`](docs/BUILDING.md).

---

## 中文

**人文社科学件坞（Humanities Learnware）** 是一个面向人文社科科研写作的 DeepSeek Harness（DSH）skill，基于周志华提出的**学件（learnware）**范式：模型 + 规约（说清解决什么问题、需要什么输入、做到什么程度算合格、什么时候不该用）。

它把科研流程拆成 **9 个流程学件 + 1 个路由学件**：先做任务诊断，再按需分派学件，各学件上下文隔离，只经交接单传递信息；每个阶段都有可判定的质量门（G0–G8）。

**当前版本：** `0.13.18`（2026-12-14） ｜ **平台：** DeepSeek Harness（DSH） ｜ **状态：** 稳定、持续演进。

### 主要能力

- **先诊断再动手**：Dock（LW-0）先出任务诊断卡；起手学件不超过 4 个。
- **9 个流程学件**：问题打磨（LW-1）、文献测绘（LW-2）、方法论证（LW-3）、材料考据（LW-4）、写作（LW-5）、对抗审稿（LW-6）、校对（LW-7）、投稿与回应（LW-8），另有路由（LW-R）。
- **质量门 G0–G8**：每阶段可判定；不过门退回上游返工。
- **多模型路由**：推理/生成/抽取/核查/对抗五档，同源须标注；按用户本机环境在首次运行时生成个性化任务指南。
- **必要时联网检索**（检索类学件）并留痕：工具、检索式、日期、命中、链接、采信理由；写作学件不联网、不加事实。
- **海外模型**：先东海岸英文生成，再做一轮学术化翻译（专有名词/术语保留英文原词＋括号中译）。
- **真实性红线**：查不到标「待核」且不入正文；不编造文献、版本、价格。
- **运行声明**：每次回答首行报告学件、模型与版本、联网/翻译、语言。
- **问题清单**：涉及设定、不确定或核心待探讨的问题，先起草清单 → 专项审阅（精准性/覆盖性/无臆想）→ Word＋PDF 双份 → 用户确认；禁止臆想。
- **任务结束审计**：交付前由 LW-0 独立子智能体审流程真实性与合规性；不通过不得交付。
- **文件状态台账与避雷清单**：发现用户改动（不用旧版覆盖）；登记被否定的表达并在交付前验证命中为 0。

### 仓库结构

见上方 [Repository layout](#repository-layout)。**规则库已开放（英文）**：`rules/en/` 提供完整英文翻译，供阅读与评估；工作用 skill 仍为中文，通过 Releases 安装包/zip 分发；仓库不含中文规则正文。详见 [`rules/README.md`](rules/README.md)。

### 安装

- **方式 A（推荐）**：从仓库 **Releases** 下载 `hl-skill-setup-0.13.18.exe`，安装到 `%USERPROFILE%\.dsh\skills\humanities-learnware`（用户级、含卸载器、已签名）；受限环境可用兼容模式安装脚本。
- **方式 B**：解压 `humanities-learnware-v0.13.18.zip` 复制到 `~/.dsh/skills/`。
- **方式 C（阅读英文规则库）**：`rules/en/` 为英文翻译版（仅供阅读/评估）；工作用中文 skill 请从 Releases 安装包或便携 zip 安装。

### 使用

1. 会话须启用**智能体团队**（团队任务板 + 可派生子智能体）；首次使用第一步先启动 LW-R 路由。
2. 路由完成后，skill 在项目目录生成**个人推荐任务指南**（不随包附带、手册不披露具体模型）。
3. 给出任务（目标/材料/交付形态/验收标准），skill 诊断、分派、过门。
4. 回答首行为运行声明：`【运行声明】学件：… ｜ 模型：<provider>/<model>（<版本>） ｜ 联网：… ｜ 翻译：… ｜ 语言：…`

完整说明见 [`docs/USER-MANUAL-v0.13.18.pdf`](docs/USER-MANUAL-v0.13.18.pdf)（中文）与 [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)（英文）。

### AI 使用声明

本项目在三个层面上使用 AI，特此明确披露：

1. **项目开发**：本 skill 的规则、模板与文档——包括 `rules/en/` 的英文翻译——在开发与翻译过程中使用了 AI 模型与智能体辅助（DeepSeek Harness，含子智能体）。设计决策、核验与维护由维护者负责。AI 生成内容可能有误；英文规则库为参考译本，以中文工作规则为准。
2. **skill 运行**：运行本 skill 时，你提供的任务输入（文本、草稿、材料）及相关项目文件会发送到你在 DSH 环境中配置的大模型 API。本 skill 会编排多个 AI 模型（推理、写作、抽取、核查、对抗审稿）。启用联网检索时，检索词会发送给搜索工具。**未经所在机构、资助方或数据协议许可，请勿提交涉密、个人隐私或未公开材料。**
3. **研究成果**：本 skill 是辅助工具，不替代研究者。输出是 AI 辅助草稿，可能有误、不全或有偏差；所有引文、引语、档案出处、数字与事实性主张，在提交或发表前必须由作者对照一手材料核实。skill 的质量门、"待核"标记、对抗审稿与引文核对能降低但不能消除出错风险。
4. **向机构/期刊披露**：许多高校、期刊与资助方要求作者披露 AI 使用。本 skill 可协助你起草 AI 使用声明（所用工具/模型、使用范围、核验步骤），但**遵守相关规定是作者的责任**；请按所在机构与目标期刊的要求披露 AI 使用情况。
5. **不编造来源**：本 skill 的规则禁止编造文献、数据与版本；无法核实的条目须标「待核」，且不得进入正文。使用前仍请自行核对。
6. **人的责任**：最终成果的学术诚信由作者负责。

### 许可

**GNU 宽通用公共许可证 v3.0（LGPL-3.0）。** 版权所有 (C) 2026 Humanities Learnware（学件坞）维护者。

本项目是自由软件：你可以依据自由软件基金会发布的 GNU 宽通用公共许可证（第 3 版或你选择的任何更高版本）条款重新分发和/或修改它。分发是希望它有用，但不提供任何担保；甚至不提供适销性或特定用途适用性的默示担保。完整条款见 [`LICENSE`](LICENSE)（LGPL-3.0 及所并入的 GPL-3.0 全文）。

LGPL-3.0 允许将本作品与其他软件（包括非自由软件）结合使用或链接，但对本作品本身的修改须继续以 LGPL-3.0 发布。发布二进制对应的源码：skill 文件包含在便携版 `humanities-learnware-v0.13.18.zip` 中，安装脚本见 [`build/installer-skill.iss`](build/installer-skill.iss)，构建说明见 [`docs/BUILDING.md`](docs/BUILDING.md)。
