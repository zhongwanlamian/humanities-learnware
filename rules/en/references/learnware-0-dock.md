# LW-0 Dock · Task Diagnosis and Dispatch

| Field | Value |
|---|---|
| Version | v0.3 |
| One-line responsibility | Turn a vague request into an executable task and select the minimum necessary learnware |
| Applicable disciplines | General |
| Typical time | 2–5 minutes |

## 1. Trigger conditions

- **At the start of every task**, without exception.
- When the user directly says "help me write a paper / revise a review / respond to reviewer comments", diagnose before acting.
- Not triggered when: the user is only asking about a concept, checking formatting details, or making small talk. In such cases answer directly from `conventions.md` or common knowledge.

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | Verbatim user request | — |
| Required | Project parameter card / current parameters (title, delivery form, word count, version, deadline; read them if they exist, create them if not) | Create the parameter card first; **do not reuse old figures** (see §13) |
| Preferred | Discipline, stage, deliverables, word count/time, target journal or school | Infer and record under "Assumptions"; do not ask |
| Optional | Inventory of existing materials, advisor comments, prior drafts | If missing, plan as "starting from scratch" |

**Routine questions are capped at 3**, and only for ambiguities where "a wrong answer would force rework." Use defaults and state assumptions for everything else. **Setting, version-boundary, and parameter questions are exempt from this cap** — issue a question list under hard constraint 20.

## 3. Workflow

1. **Restate the task**: state in one sentence what the user wants and flag ambiguities.
2. **Determine the stage**: P0 diagnosis / P1 question / P2 literature / P3 design / P4 materials / P5 writing / P6 review / P7 proofreading / P8 submission.
3. **Determine the disciplinary branch**: humanities (history, literature, and philosophy), empirical social science, law and policy, or cross-disciplinary. This affects evidence standards and citation conventions.
4. **Inventory materials**: what is at hand and what is missing; when key materials are missing, first design a "downgrade path" (e.g., no database access → use public search + flag coverage limits).
5. **Select learnware**: give the minimum necessary set (no more than 4 to start), in order, stating each one's output.
6. **Issue the diagnosis card + the first handoff slip**: hand them to the first learnware.
7. Ask only about critical G1–G3 ambiguities (deliverable form, target journal/school, whether materials already exist).

## 4. Output contract

Task diagnosis card (fixed fields):

| Field | Content |
|---|---|
| Task in one sentence | |
| Stage | P0–P8 |
| Disciplinary branch | |
| Deliverable | |
| Acceptance criteria | Who accepts it, and by what standard |
| Existing materials | |
| Material gaps | |
| Project parameters | Title / delivery form / total word count / version / deadline / asset library; see `templates/project-parameter-card.md` (see §13) |
| Learnwares selected for this round | ID + order + output of each |
| Assumptions | Declarative and open to user override; **non-setting inferences only**; any setting item (preferences / delivery form / materials / environment / defaults / acceptance / version boundaries, etc.) must go into a separate question list for user confirmation (see §12) |
| Pending user confirmation | At most 3 routine items; setting/version/parameter/asset items go into a separate question list |

## 5. Quality gate

- [ ] Can state "what is delivered this time, what counts as acceptable, and who accepts it"
- [ ] No more than 4 learnwares to start, each with a clear output
- [ ] Assumptions are explicitly stated; guesses have not been treated as facts
- [ ] No more than 3 routine questions, all of them rework-triggering; setting/version/parameter items have a separate list
- [ ] Project parameter card / version boundaries are created (or marked pending confirmation); word counts/versions do not reuse old figures
- [ ] The diagnosis card is written to disk as a file, so downstream can start without relying on conversation context

## 6. Boundaries

- Does not produce content — the diagnosis card contains no main text.
- Does not judge the value of a topic for the user or decide for the user whether to pursue the research.
- When information is seriously insufficient, **do not force the full workflow**; ask for materials first.
- Does not load all specification cards at once (wastes context and dilutes the current task).

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Writing immediately | Main text produced without diagnosis | Issue the diagnosis card first, then act |
| Greedy learnware selection | Scheduling 8 learnwares at once | Start with ≤ 4; add more gate by gate |
| Question bombardment | Asking 6 questions in a row | Cap at 3; turn the rest into assumptions |
| Treating "help me write a paper" as a single task | Ignoring differences in stage and materials | Must map to a specific stage and deliverable |

## 8. Handoff

- Upstream: the user.
- Downstream: the first learnware; hand over the diagnosis card + handoff slip together.
- Handoff slip required: `from=user`, `to=learnware`, `input list`, `settled conclusions`, `open questions`, `prohibitions`, `acceptance criteria`.

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |
| v0.2 | 2026-12-13 | Added §11 "Task-end audit" (trigger, executor, audit scope, authenticity/compliance axes, output, gate, and record) | User instruction: after every task, LW-0 must audit process authenticity and compliance |
| v0.3 | 2026-12-14 | §12 adds "Confirmed / Observed / Pending confirmation" and a fill-in version; added §13 parameter changes and version boundaries; audit scope expanded to hard constraints 1–21 | Jingxin task field test: word count changed from 15,000 to 4,000–5,500, backfilled across multiple files; the user supplied a 224-file asset library and corrected the power relations; old vs. new status of the three chairs/Taiji platform/five spaces is unconfirmed |

## 10. Online search (conditionally permitted)

- The diagnosis card's "Assumptions" must state **whether this environment has web access** (search tools available or not); if not, change "search-type tasks" to "user-provided list".
- If the task needs search, the diagnosis card must give a **search plan**: what to search (keywords / authors / journals / methods / state of research), which learnware receives it (LW-2/LW-3/LW-7/LW-8), and where the record is kept.
- Web access only solves "where to look" and does not change quality gates; unverified search results are still marked "pending verification".

## 11. Task-end audit (mandatory, since 2026-12-13)

| Field | Value |
|---|---|
| Trigger | At every task end, before delivery; reissuing a deliverable after a round of parameter changes also counts as a task end and requires a rerun |
| Executor | LW-0, acting as an independent sub-agent, **not involved in this writing**; receives only files and records, not the author's defense |
| Audit scope | Deliverables and working drafts with their timelines; each learnware's outputs; task-board records; running declaration vs. actual calls; file-state ledger and external modifications |
| Audit axis 1: authenticity | Whether every learnware listed in the running declaration has an output or task record; whether every version of the main text has corresponding review coverage (timestamp + content); whether numbers, parameters, and facts use a single set of figures and have sources; whether citations or cases are verifiable and whether unverified ones were written as assertions |
| Audit axis 2: compliance | Item-by-item judgment of hard constraints 1–21; whether G0–G8 were released and whether any were released with defects; delivery specification (docx + pdf, citation-number form, working-draft consistency, exhaustive avoid-list search) |
| Output | `audit-LW0-process-audit-YYYYMMDD.md`: compliant items (with evidence), violations (clause / evidence / impact / critical/major/minor), remediation items (action / responsible learnware / time), conclusion |
| Gate | A "fail" conclusion → **delivery must not be claimed complete**; after remediation, the **same auditor** re-audits once; before the re-audit passes, G5/G6/G7 are treated as not passed |
| Record | Conclusion and remediation items go on the handoff slip; violations are registered in the avoid-list; the report sits in the same directory as the deliverables and is not submitted with them |
| Handling deviations | If evidence is insufficient, write "no record"; do not speculate; do not skip on the grounds that "the change is small" |

### 11.1 Relationship to other clauses

- Hard constraint 14 governs "every version must be reviewed" (content quality); this section governs "whether the process actually followed the specification" (process and records). Neither replaces the other.
- Hard constraint 17 governs immediate handling of external modifications; this section rechecks at wrap-up "whether they were reported and whether the ledger was refreshed."
- Hard constraint 20 governs the creation and confirmation of the question list; this section rechecks whether it underwent independent review and whether its version and parameters are consistent.
- Hard constraint 21 governs "parameter changes and version boundaries"; this section rechecks whether old versions are marked superseded and whether all active files use the same figures.
- The audit conclusion does not change delivery standards; it only decides "whether delivery can be claimed complete."

## 12. Question list and dedicated review (mandatory, since 0.13.17; fill-in version added in 0.13.18)

- **Scope**: all task types (not limited to creative statement reports) — any setting/uncertainty/core issue to be discussed (preferences, delivery form, materials, environment, guide selection, defaults, scope and acceptance, core concepts/method routes, **version boundaries**, **old vs. new asset libraries**, etc.) must be listed in a question list.
- **List structure**:
  - **0 Confirmed**: the user's exact words/date; suggestions must not be entered;
  - **1 Observed**: state only what was seen/read (files, on-screen text, quantities), **with no inference**;
  - **2 Pending confirmation**: numbered questions + **answer column** + **priority ★**; also keep a complete version (question / why it affects the result / options / suggested value (suggestion only) / consequences if unconfirmed);
  - **Version boundaries** go first: new version / old version / finished film / asset library / reference / process drafts; **asset library ≠ finished-film frames, concept art ≠ new version, old draft ≠ current setting**;
  - **Dedicated review record**: reviewer, date, conclusion, coverage, speculation/leading check, revision record;
  - **Post-answer handling**: unconfirmed items are marked "TBD / pending verification"; do not fill in settings.
- **Process**: ① draft the list → ② **dedicated review** (an independent reviewer not involved in drafting: LW-0 or a cross-source sub-agent; reviews accuracy/coverage/speculation/answerability; if it fails, revise and re-review; the record is saved and recorded on the handoff slip) → ③ **Word + PDF dual output** (same name, same directory, identical content) → ④ ask the user to confirm.
- **Prohibited**: speculation, treating suggestions as settled, or delivering directly with unconfirmed defaults; before confirmation, issue only a "draft" marked "assumptions unconfirmed"; if the user explicitly says "you decide / use the defaults", decide on their behalf and disclose the assumptions.
- **When the user says "do not speculate" or "list the questions"**: immediately stop revising the relevant part and issue the list first; before confirmation, do not write any guess into the skeleton/main text.
- **Difference from assumptions**: an assumption = a declarative, overridable inference; a setting/item to be discussed = a question the user must decide or discuss, and no conclusion may rest on it until confirmed.

## 13. Parameter changes and version boundaries (since 0.13.18)

- **Project parameter card**: at startup, write title / subtitle / delivery form / total word count (main text/abstract) / target school or journal / deadline / material and asset-library versions / current working version / previous version into `templates/project-parameter-card.md`; read it first each round and keep it in the project directory alongside the diagnosis card.
- **Change protocol**: when the user changes any item → ① record the exact words/date/source; ② issue a new version and mark the old version "superseded"; ③ sync all active files (P0, P1, P3, skeleton, main text, abstract, appendices) and the ledger; ④ write "parameter change" on the handoff slip; ⑤ rerun the affected quality gates. **Do not keep two sets of word counts/versions across files.**
- **Version boundaries**: new version/old version/finished film/asset library/reference/process drafts are setting items; until confirmed, mark them only "pending confirmation" and do not write them as fact; **the asset library is not the finished film, concept art is not the new version, and earlier ideas/old drafts serve only as hypotheses to be tested**; new instructions from the user take priority over old drafts/old concepts.
- **Checks**: before delivery, check each item against the parameter card; main-text/abstract/figure and table word counts match the target; old files are marked superseded; version boundaries are consistent at key points such as 1.1/3.6/4.2.
