# Architecture Overview

Humanities Learnware (学件坞) is a DeepSeek Harness skill that turns humanities/social-science research writing into an orchestrated, auditable workflow.

## 1. Learnware model

A **learnware** = model + **specification**. Each specification states: triggers, input contract, workflow, output contract, quality gate, boundaries, known failure modes, handoff requirements, and evolution log. Ten learnwares are defined:

| ID | Name | Role |
|---|---|---|
| LW-0 | Dock | Task diagnosis and dispatch; task diagnosis card; start ≤4 learnwares; task-end process audit |
| LW-1 | Question | Turn interests/phenomena into researchable, falsifiable, deliverable questions |
| LW-2 | LitMap | Search protocol, literature matrix, debate map, gap statement, coverage statement |
| LW-3 | MethodFit | Align question–concept–evidence–method–conclusion strength; strongest counterexample; downgrade path |
| LW-4 | SourceCritic | Source reliability grading, provenance, three-layer statement (original/intent/inference), citation boundary |
| LW-5 | DraftSmith | Draft from argument skeleton; paragraph-level function labels; style calibration |
| LW-6 | RedTeam | Adversarial review with six attack classes; severity grading; verdict; dual-review |
| LW-7 | Proof | Citation ledger, two-way reconciliation, format and cross-reference checks |
| LW-8 | VenueFit | Venue matching, cover letter, reviewer-response table |
| LW-R | Router | Probe models and versions, map five tiers, smoke test, write routes.local.md |

## 2. Phases and gates

P0 diagnosis → P1 question → P2 literature → P3 design → P4 sources → P5 drafting → P6 review → P7 proofreading → P8 submission. Each phase has a decidable gate (G0–G8); a failed gate sends work back to the nearest upstream learnware that can fix the root cause. Single-point calls are allowed (e.g., review only) but still start with diagnosis.

## 3. Handoff and context isolation

Learnwares exchange information only through a handoff slip (inputs, settled conclusions, open issues, prohibitions, acceptance criteria). "Settled conclusions" are the only things downstream may treat as facts. Writing never goes online and never adds facts; extraction/verification never fabricates — unknown items are marked "pending verification (待核)" and cannot enter final prose.

## 4. Routing, tiers, and local guide

- Five tiers: reasoning, generation, extraction, verification, adversarial. Tiers may bind to the same model family; same-source relationships must be annotated with basis and isolation strategy.
- **LW-R** probes available routes and verifies real model versions (provider list → official docs → self-report), writes `routes.local.md` in the project directory. **Each self-check smoke-tests every potentially callable model** — base models plus all gateway-reachable candidates — with no sampling; coverage and results are recorded (`smoke_coverage`). Connectivity is decided by LW-R only (two channels: subagent allowlist + explicit `skill_gateway` provider/model smoke); a `not allowed for this Session` listing means only "not a sub-agent default provider".
- **Task guide is a recommended, optional tool (not mandatory)**: when the user wants a preference list, the skill reads the router's model list, searches official documentation, selects primary/backup models and temperatures for 14 task types, writes `推荐任务指南-<user>.md` into the project directory and asks the user to confirm. It never ships in the installer or appears in the manual; it does not participate in connectivity judgments; the skill runs without it.
- The guide has a certification lifecycle: comparative smoke tests (6 cases × 3 unlisted models + independent judge, six dimensions; the guide model must rank 1st or be within 3%), retry rules (switch to the best model, draw 2 more models, up to 3 retries), disclosure, 2-month validity, 1-month grace, and explicit exit conditions.

## 5. Response and truthfulness rules

- **Gateway entry & LW-0 model**: every conversation first enters through `skill_gateway` and is handed to LW-0 for task diagnosis/allocation (including concept questions and small talk); bypassing the gateway is forbidden. The LW-0 model can be chosen by the user in the DSH input-box model selector (`entry_model`); if not chosen, a default entry model is used; the user's choice takes precedence over the guide and routing defaults; the entry model is recorded in the route table, diagnosis card and running declaration.
- **Running declaration**: every answer starts with a single line listing learnwares, model and version, web/translation, and language.
- **Question list for uncertain/setting issues**: for *any* task type, when assumptions, uncertainty, or core issues must be discussed, the skill drafts a question list (question / why it matters / options / suggested value / consequence), runs a dedicated independent review for precision, coverage, speculation and answerability, outputs Word + PDF, and asks the user to confirm. Speculation is forbidden; unconfirmed defaults cannot be used for final delivery.
- **Task-end audit**: LW-0, as an independent sub-agent, audits process authenticity and compliance before delivery; a failed audit blocks delivery and must be re-audited after remediation.
- **File-state ledger**: project files are tracked (size, mtime, sha256, writer); every call re-checks and names external modifications; user edits are never overwritten with stale versions.
- **Avoid-list**: user-rejected phrasings are recorded verbatim; before delivery the draft is checked against the list, requiring zero hits.
- **Delivery format**: formal content (skeleton, body, abstract, references, appendices) is delivered as Word + PDF, same name, same folder, identical content.

## 6. Documentation map

- **Efficiency & programmatic checks (0.14)**: `references/efficiency.md` + `tools/hlw.ps1` (zero-LLM, read-only; text/cite/ledger/forms/deliver/assets/route/audit pack/meter/ruleslint); first-pass full audit + incremental re-audit; batched edits; step budgets; dynamic routing from `routes.local.md`.
- User manual (bilingual, at repository root): `USER-MANUAL-zh-v0.14.pdf` (Chinese, 27 pages) and `USER-MANUAL-en-v0.14.pdf` (English, 26 pages); DOCX copies in `docs/`. Revised on major releases only — non-major updates never modify it.
- Install guide: `docs/INSTALL.md` (English + Chinese)
- Rule base: Chinese, mirrored at `rules/` (open; see `rules/README.md`), same as the working skill
- Changelog: `CHANGELOG.md`
