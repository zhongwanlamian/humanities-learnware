# Orchestration Manual: Stages, Quality Gates, Handoff Slips

## 1. Stage Table

| Stage | Required learnware | Release gate (Gate) | What to do if it fails |
|---|---|---|---|
| P-1 Startup | Router LW-R | G-1: Agent Teams enabled (`team_task_*` available) + route table persisted | Not enabled → refuse: "Agent Teams are not enabled; cannot run"; route table missing → create it |
| P0 Diagnosis | Dock | G0: diagnosis card fields complete; starting set ≤4 learnwares | Complete the diagnosis |
| P1 Question | Question | G1: the question is refutable, actionable, and the materials are obtainable | Return to P1 to reframe the question |
| P2 Literature | LitMap | G2: ≥3 positions; citations verifiable; gap is evidenced | Expand the search or narrow the question |
| P3 Design | MethodFit | G3: question–concept–evidence–method–conclusion strength aligned; strongest counterexample listed | Return to P3 to revise the design |
| P4 Materials | SourceCritic | G4: key claims are supported by materials; primary/secondary and inference distinguished | Add materials or downgrade conclusions |
| P5 Writing | DraftSmith | G5: every paragraph has an argumentative function; no "pending verification" in the main text; **one round of LW-6 adversarial review passed (fatal issues cleared or accepted in writing by the user)** | Return to P5 to rewrite the section, then re-review |
| P6 Review | RedTeam | G6: fatal issues cleared or explicitly accepted | Return to P5 to revise |
| P7 Proofreading | Proof | G7: zero dangling citations; 10% format spot-check passes | Return to P7 to fix |
| P8 Submission | VenueFit | G8: every review comment has a response; changes are locatable | Return to P7/P5 |

**Single-point invocation**: You do not have to run the whole chain. If the user only wants "review" → Dock diagnosis + RedTeam + handoff slip is enough.
**Serial vs. parallel**: P2 and P3 may proceed in small parallel steps (searching literature while aligning method), but P3 cannot be finalized until P2's gap conclusion is in hand; P6 and P7 are serial.

**G0.5 Setting Confirmation Gate (from 0.13.18)**: After P0 diagnosis, if there are ambiguities in **settings, version boundaries, parameters, or old vs. new asset libraries**, first issue the "question list" (LW-0 §12) and ask the user to confirm; before confirmation, produce drafts only — do not move into final drafting in P1/P5, and do not rewrite existing skeletons or main text. When the user says "don't speculate / list the questions", freeze the related rewrites immediately. **Parameter changes** (length/title/delivery form/deadline/material version) follow LW-0 §13 to produce a parameter card and a new version; mark the old version "Superseded" and sync all active files.

## 2. Handoff Slip (the only channel between learnwares)

```
from / to:
Input list: which materials and which conclusions were used (citable, ≤5 items)
Settled conclusions: ≤3 items that downstream may cite directly
Open questions: list explicitly; downstream must not fill them in by guessing
Prohibitions: what downstream must not do
Acceptance criteria: what counts as done downstream
```

Rules:
- Anything not written under "Settled conclusions" **must not be used as fact by downstream**.
- Each open question must name "who knows the answer" or in which learnware it will be resolved.
- Persist the handoff slip to the workspace (the user's project directory), with a filename such as `handoff-P2-20261211.md` (use the P-number for the stage and YYYYMMDD for the date).

## 3. Subagent Assignment (skill_gateway + context isolation)

**With a gateway (preferred)**: one `skill_gateway` call per role, specifying the model according to the `SKILL.md` route table:

| Role | Route (primary → backup) |
|---|---|
| Dock / Question / MethodFit | `qianwen/qwen4-max` → `decision-model-preview` |
| DraftSmith | `qianwen/kimi-k3.1-pro` → `qwen4-max` |
| LitMap / SourceCritic | `qianwen/qwen-flash-2025-07-28` → `qwen4-35b-a3b` |
| Proof / VenueFit | `qianwen/qwen4-35b-a3b` → `qwen-flash` |
| RedTeam | `qianwen/glm-5.4` (cross-source) → `kimi-k3.1-pro` |

The task must contain five items: (1) which specification card to read (path); (2) the handoff slip (path or pasted); (3) material paths; (4) prohibitions; (5) output format.
**Do not** paste the previous role's reasoning process, drafts, or the author's justifications; RedTeam is the strictest exception — give it only the manuscript's main text and the discipline/target journal.

**Persistence requirement**: the gateway returns only the subagent's closing message; intermediate steps stay in the child session. Therefore each role's deliverable and handoff slip must be written into the project directory, and downstream reads them from files. Files are the only reliable transmission medium.

**Without a gateway (fallback)**: isolation rests on input rather than model — start an independent subagent for each role, with a prompt containing only the specification card summary, handoff slip, material paths, and prohibitions; passing process information is likewise forbidden.

**RedTeam dual review**: run the same draft twice — (1) a same-source model reviews internal consistency (definitions/sampling/coding/conclusions self-consistent, rules executable); (2) a cross-source model reviews premises and external validity (whether the gap proves itself, whether there is a control baseline, whether the conclusion is meaningful). When merging, items flagged by both sides are mandatory fixes; items flagged by only one side are fixed after judgement or written into limitations. Experimental basis: in the 2026-12-11 controlled experiment, the same-source model caught 4 internal contradictions, while the cross-source model caught "gap self-proof" and "missing control group", two fatal/important items not raised by the same-source model; the two are complementary, not substitutes.

**Re-review**: after revision, a cross-source model re-reviews once; the task must attach the previous round's review file and require an item-by-item "resolved / partially resolved / unresolved" checklist — otherwise it is easy to mistake "renaming" for "resolving". If the re-review still fails the gate and two rounds of rework have already been done: stop and ask the user whether to narrow the scope, change materials, or adjust the delivery standard (no endless rework). When the re-review gives "ready to proceed / conditional pass", the conditions must be written into the handoff slip's acceptance criteria and must not be assumed satisfied by default.

**General rules**:

- After subagents return, the Dock merges them into one answer for the user; do not let two roles debate in front of the user (this dilutes the conclusion).
- **The first line of the merged draft must be the "Running declaration"**: list all learnwares (roles) invoked this time and each one's model (route + actual version; mark unverified ones as pending verification) + web/translation + language; writing only "Done" is prohibited.
- When two consecutive calls to the same role give inconsistent results, take the one whose "evidence can be mapped to a location in the main text", and record the disagreement.
- When routing is unavailable (no API or no authorization), immediately fall back to deepseek-account/deepseek-flash; do not fail silently.

## 4. General Quality-Gate Principles

- A gate must be **decidable**; it cannot be "well written".
- When a gate fails, state clearly "which item it is stuck on", not vaguely "needs improvement".
- **Conditional release** is allowed: state clearly "with what risk we enter the next stage", and record it in the handoff slip.

## 5. Three Retrospective Questions (at the end of every task)

1. Which specification failed to do its job this round? (Was the input contract incomplete? Was the quality gate too loose?)
2. Which gate let a bad result through? Which decidable condition specifically failed?
3. Next time, revise the **specification** or the **prompt**? Default: revise the specification — specifications can be read, reused, and checked by others.

Output a one-line record and write it into the corresponding specification card's "Evolution log" and `CHANGELOG.md`.

## 6. Failure Fallback Rules

- Fall back to **the nearest learnware that can fix the root cause**, not blindly to P1.
- If the same stage fails the gate after two consecutive rounds of rework → stop and ask the user: narrow the scope, change materials, or adjust the delivery standard.
- If the user insists on "get a draft out first" → allow it, but mark the top of the deliverable "G3/G6 not passed; risk borne by the user", and write the risk into the handoff slip.
