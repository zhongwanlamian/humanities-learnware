# Humanities Learnware (学件坞)

[English](#english) · [中文](#中文)

---

## English

**Humanities Learnware** is a DeepSeek Harness (DSH) skill for humanities and social-science research writing, built on the **learnware** paradigm proposed by Zhou Zhihua: a model plus a **specification** that states what problem it solves, what input it needs, what counts as good enough, and when it must not be used.

It turns the research workflow into **9 process learnwares + 1 routing learnware**. Work starts with a task diagnosis, then only the needed learnwares are dispatched, each with an isolated context; information crosses between them only through a handoff slip. Every stage has a decidable quality gate (G0–G8).

**Current version:** `0.13.17` (2026-12-14) · **Platform:** DeepSeek Harness (DSH) · **Status:** stable, actively evolving.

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
│   ├── USER-MANUAL-v0.13.17.pdf  # user manual (Chinese, 17 pages)
│   ├── USER-MANUAL-v0.13.17.docx
│   ├── user-manual.md             # manual source text (Chinese)
│   ├── INSTALL.md                # install guide (English + 中文)
│   └── ARCHITECTURE.md           # architecture overview (English)
└── rules/
    ├── README.md                 # rule-base notes (English, open)
    └── en/
        ├── SKILL.md              # English translation of the core rules
        ├── references/*.md       # English translation of the learnware specs
        └── templates/*.md        # English translation of the templates
```

**The rule base is open in English.** `SKILL.md`, `references/` and `templates/` are published under `rules/en/` as a faithful English translation for reading and evaluation on GitHub. The working skill remains Chinese and is distributed via the Releases installer/portable zip; the Chinese runtime rules are not committed to this repository. See [`rules/README.md`](rules/README.md).

### Installation

**Option A — installer (recommended).** Download `hl-skill-setup-0.13.17.exe` from the repository **Releases** page and run it. It installs to `%USERPROFILE%\.dsh\skills\humanities-learnware` (per-user, no admin), includes an uninstaller, and is code-signed (self-signed certificate; trust script included in the release).

**Option B — portable zip.** Extract `humanities-learnware-v0.13.17.zip` and copy the folder to `~/.dsh/skills/` (or `$DSH_HOME/skills/`).

**Option C — read the English rule base.** `rules/en/` contains the complete rule base translated into English for reading, review and evaluation. It is a reference translation; the working skill runs in Chinese and is installed from the Releases installer or portable zip. To build the working skill from source, obtain the Chinese working files from the maintainer.


### Usage

1. **Prerequisites** — the session must have Agent Teams enabled (team task board + sub-agent spawning); otherwise the skill refuses to run. The first use must start the LW-R router.
2. **First run** — after the router writes `routes.local.md` (available models, real versions, same-source mapping, web access), the skill creates a **personal task guide** in your project folder. The guide is *not* shipped with the package and is not shown in the manual: it is generated locally from your model list and official documentation.
3. **Then** — describe your task (goal, materials, deliverable, acceptance criteria). The skill diagnoses, dispatches learnwares, and enforces quality gates.
4. **Response format** — every answer starts with a running declaration, e.g.:
   `【运行声明】学件：LW-6 RedTeam ｜ 模型：<provider>/<model>（<version>） ｜ 联网：否 ｜ 翻译：无 ｜ 语言：中文`

See [`docs/USER-MANUAL-v0.13.17.pdf`](docs/USER-MANUAL-v0.13.17.pdf) for the full manual (Chinese) and [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the design overview (English).

### Versioning & maintenance

- Semantic-ish version scheme `0.13.x`; see [`CHANGELOG.md`](CHANGELOG.md).
- The local task guide is refreshed every 2 months; model versions are verified at initialization and on each periodic check (provider list → official docs → self-report, marked pending if unknown).
- The guide has explicit exit conditions: failed verification, or expiry (2 months + 1 month grace) without update and without the user's explicit permission to keep using it.

### Security & privacy

- The skill runs locally; it does not upload content anywhere except the model API you configure.
- The rule base is open in this repository in English translation (`rules/en/`); the working Chinese skill is distributed via Releases. Do not commit API keys or private materials.
- Please do not commit API keys, credentials, or private materials.

### License

Proprietary — All Rights Reserved. See [`LICENSE`](LICENSE). The documentation may be viewed for evaluation; the rule base may not be redistributed or published without written permission. For licensing or collaboration, please open an issue or contact the maintainer.

---

## 中文

**人文社科学件坞（Humanities Learnware）** 是一个面向人文社科科研写作的 DeepSeek Harness（DSH）skill，基于周志华提出的**学件（learnware）**范式：模型 + 规约（说清解决什么问题、需要什么输入、做到什么程度算合格、什么时候不该用）。

它把科研流程拆成 **9 个流程学件 + 1 个路由学件**：先做任务诊断，再按需分派学件，各学件上下文隔离，只经交接单传递信息；每个阶段都有可判定的质量门（G0–G8）。

**当前版本：** `0.13.17`（2026-12-14） ｜ **平台：** DeepSeek Harness（DSH） ｜ **状态：** 稳定、持续演进。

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

- **方式 A（推荐）**：从仓库 **Releases** 下载 `hl-skill-setup-0.13.17.exe`，安装到 `%USERPROFILE%\.dsh\skills\humanities-learnware`（用户级、含卸载器、已签名）；受限环境可用兼容模式安装脚本。
- **方式 B**：解压 `humanities-learnware-v0.13.17.zip` 复制到 `~/.dsh/skills/`。
- **方式 C（阅读英文规则库）**：`rules/en/` 为英文翻译版（仅供阅读/评估）；工作用中文 skill 请从 Releases 安装包或便携 zip 安装。

### 使用

1. 会话须启用**智能体团队**（团队任务板 + 可派生子智能体）；首次使用第一步先启动 LW-R 路由。
2. 路由完成后，skill 在项目目录生成**个人推荐任务指南**（不随包附带、手册不披露具体模型）。
3. 给出任务（目标/材料/交付形态/验收标准），skill 诊断、分派、过门。
4. 回答首行为运行声明：`【运行声明】学件：… ｜ 模型：<provider>/<model>（<版本>） ｜ 联网：… ｜ 翻译：… ｜ 语言：…`

完整说明见 [`docs/USER-MANUAL-v0.13.17.pdf`](docs/USER-MANUAL-v0.13.17.pdf)（中文）与 [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)（英文）。

### 许可

专有许可 — 保留所有权利；详见 [`LICENSE`](LICENSE)。文档与英文规则库可公开阅读/评估（个人与教学参考，注明出处）；工作用中文 skill 的再分发或商用需书面许可。合作/授权请通过 issue 或联系维护者。
