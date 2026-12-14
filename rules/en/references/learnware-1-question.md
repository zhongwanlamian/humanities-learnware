# LW-1 Question Question Refinement · From Interest/Phenomenon to a Researchable Question

| Field | Value |
|---|---|
| Version | v0.5 |
| One-line responsibility | Turn an interest or phenomenon into a researchable, falsifiable, deliverable question |
| Applicable disciplines | General (humanities emphasize interpretation; empirical social science emphasizes mechanisms and causality; law and policy emphasize normativity) |
| Typical time | 20–40 minutes per round; a proposal typically takes 2–3 rounds of rework |

## 1. Trigger conditions

- The user says: "I want to research...", "this phenomenon is interesting", "help me choose a proposal topic", "change the topic", "help me make the topic smaller."
- Symptom-based: the title has only a theme and no question; the answer is already implied in the question; strong interest but materials cannot be reached; the topic packs in two centuries and three disciplines.
- When the user brings a finished title and asks "can this be done": decompose it into three layers before answering; answering "yes/no" directly is forbidden.
- **Not triggered**: the question is already final and only a review is needed (go to LW-2); or the user only needs a judgment on whether the topic is worth pursuing (explicitly out of scope in §6).

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | The one-sentence account of the interest or phenomenon; disciplinary branch; delivery form (thesis / journal article / proposal report / course paper) | Stop and ask; do not invent an interest for the user |
| Preferred | List of accessible materials or data; target journal or school requirements; time budget | Use defaults (general, Chinese, 12 months) and note them in the handoff slip's "Assumptions" column |
| Optional | Advisor comments, literature already read, prior drafts | Ignore; if the user volunteers advisor comments, treat them as constraints, not evidence |

**Routine questions are capped at 2**: ask only what would change the shape of the question (delivery form, whether materials are already in hand); turn the rest into assumptions. **Setting/version/parameter questions are exempt from this cap** — issue a question list under hard constraint 20.
**Look at materials before fixing the question**: the type of material determines the shape of the question; do not fix the topic first and then look for materials, or rework is guaranteed.
**Scale follows degree level and project parameters**: undergraduate 2–3 cases or 20–40 texts; master's 4–6 cases; doctoral 6+ cases plus a history of theory. **Length follows the school/assignment brief/project parameter card**: commonly 8,000–15,000 characters, but creative statements, course papers, and short reports may be 4,000–5,500 characters; **do not carry over the old draft's 15,000 characters, and do not treat the old draft's scale as the default**. If the scope exceeds this, narrow it; do not rely on extending the deadline to force it through.
**Earlier ideas are not settings**: the user's earlier self-descriptions, old drafts, concept art, and earlier plans serve only as **hypotheses to be tested**; once the user says "new version..." or revises a setting, the new statement takes precedence, and the question list must ask whether the old ideas are still in use; **do not infer the new version backwards from old drafts/old concepts** (e.g., whether the "three chairs/Taiji platform" are still used — ask before writing).

## 3. Workflow

1. **Decompose into three layers**: topic (which field) → puzzle (what does not add up, which existing conclusion it conflicts with) → question (an interrogative sentence whose answer is not known in advance). Write the three layers on separate lines; merging them into one paragraph is forbidden.
2. **Define core concepts**: pick 1–3 concepts and for each write "this paper uses it this way / not that way" plus one operational criterion (e.g., "published before 1949"). The criterion must be specific enough for a third person to apply. For grand terms such as "paradigm / turn / reconstruction / paradigm shift", first give the criterion (who judges, how many elements count as establishing it); if the criterion cannot be operationalized, **downgrade the wording** to "pattern / trend / orientation" and downgrade the question statement accordingly; do not force it.
3. **Gather gap evidence**: check only the "conclusion / limitations / outlook" sections of the 3–5 most relevant works, and copy the gap sentence verbatim + source + page number. If the sentence cannot be obtained, write "gap pending LW-2 verification"; writing "little research exists" is forbidden.
4. **Falsifiability test**: write ≥2 statements of the form "if this evidence appears, I should abandon this judgment." If you cannot write them, the question is working for the answer.
5. **Feasibility test**: rate materials, language, methods, and time as pass / limited / infeasible; if any is infeasible → narrow the cases, shorten the time span, or change the texts; writing "try to overcome" is forbidden.
6. **Fix the contribution type and conclusion ceiling**: choose one of five — descriptive / explanatory / causal / normative / practical (a work or creative method, as in a creative statement report); then write one sentence on "how far this paper can go at most" (e.g., "mechanism explanation only, no causal estimation"; a creative statement report writes "reports only the editing method of this work, not generalized into a universal method").

## 4. Output contract

Fields are fixed; a missing field means the work is incomplete. Downstream consumes the output directly.

| Field | Meaning | Example |
|---|---|---|
| Question statement | One interrogative sentence, directly usable in a proposal report, ≤60 characters | "How did Shanghai newspapers and periodicals in the 1930s construct X as a public crisis?" |
| Three-layer decomposition | One line each for topic / puzzle / question | Topic: modern history of public opinion; Puzzle: existing research assumes X was spontaneous; Question: who organized it? |
| Core concept definitions | Per concept: this paper's usage + criterion + exclusions | "Crisis: three consecutive days of front-page coverage as the criterion; editorials excluded" |
| Gap evidence | Source + verbatim sentence + gap type (blank / contradiction / methodological shortfall / context transfer) | Author X 2019:12, "... has not yet been discussed" |
| Falsification conditions | ≥2 statements of "what result would overturn this judgment" | If the same wording is found in contemporaneous newspapers of the same trade, the construction was not specific |
| Feasibility judgment | Four items — materials / language / methods / time — each rated pass / limited / infeasible | Materials: limited (the 1932 portion is missing) |
| Contribution type | Choose one type from §3 + conclusion-strength ceiling | Explanatory; explains mechanism only, no causality |
| Candidate titles | 2–3 variants + the cost of each (narrowing scope / changing materials / extending time) | Backup 2: a single-newspaper case only; the cost is lower external validity |
| Material–evidence type match | What kind of evidence each material type can yield | Newspapers → discursive practice; interviews → subjective experience; statistics → correlation |
| Search anchors for LW-2 | 3–5 core concepts / key authors / names of debates | "public opinion mobilization", "the press and nationalism", "Shenbao studies" |
| Assumptions and pending confirmation | Declarative, ≤3 items | Assume the delivery form is a journal article |

## 5. Quality gate (releases G1)

- [ ] The question can be written as an interrogative, and the wording does not presuppose the answer
- [ ] The question statement is ≤60 characters and does not open with empty verbs such as "research", "explore", or "on"
- [ ] At least 2 falsification conditions, each pointing to an obtainable type of evidence
- [ ] Every core concept has a criterion for "does it count or not", not a tautology
- [ ] Gap evidence has a specific source and verbatim sentence; where no sentence exists, it is marked "pending LW-2 verification"
- [ ] All four feasibility items have a judgment; no "should be possible"
- [ ] A single contribution type; the conclusion ceiling does not exceed what the materials can support
- [ ] At least 2 candidate titles (for the final shortlisted question), each with its cost stated

**Conditional release**: when the literature is not yet fully read, the "gap evidence" item may be marked "pending LW-2 verification," but the verification method must be stated at the same time (which works to check, which part to read); otherwise it is not released. This gate blocks assertions of the "little research exists" type, not "not finished reading yet."

Gate not passed → rework within this learnware; if blocked by unavailable materials 2 times in a row, return to Dock to re-select the delivery form or change the topic.

## 6. Boundaries

- Does not decide for the user whether to pursue the research — topic value involves personal cost, career plans, and preferences, which a specification cannot judge.
- Does not produce a literature review or a full gap argument — here it only provides "verifiable leads"; systematic mapping belongs to LW-2.
- Does not write the "research gaps" section of the review for the user — that section needs support from the literature matrix and belongs to LW-2; here it provides only leads and sources.
- Does not design methods or write a research plan — that belongs to LW-3; this learnware provides only a preliminary "question–evidence type" match.
- Does not promise novelty — novelty is judged by peer review; this learnware only states "which debate it engages and what the contribution type is."

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Title is not a question | Noun phrases such as "On the Impact of X" | Force a rewrite as an interrogative; if "what is being asked" cannot be produced, send it back |
| Answer precedes evidence | The question embeds a conclusion ("why does X necessarily lead to Y") | Use the falsifiability test to extract the presupposition and demote it to a hypothesis to be tested |
| Concept drift | Throughout the text, X sometimes means an institution and sometimes an idea | Add a criterion for each concept; LW-5 rechecks paragraph by paragraph during drafting |
| Grand and empty | Three disciplines, five countries, two hundred years | Shrink by material availability to "one case / one period / one text" |
| Gap by gut feeling | "Little research exists in this area" with no source | Must carry a source and verbatim sentence, or go to LW-2 for verification |
| Feasibility as a formality | Writing "the materials should be findable" | Rate all four items pass/limited/infeasible; for "limited", state substitute materials |
| Question and materials in reverse | Fix the topic first, look for materials second, and end up saying the materials are insufficient | List the materials first, then fix the shape of the question |
| Changing the topic but not the concepts | Only the research object changes; concepts and criteria stay the same | Changing the topic requires redoing the concept definitions in §3 step 2 |
| Grand terms idling | Using "paradigm / reconstruction / turn" without a criterion | Give the identifying elements first; if they cannot be operationalized, downgrade to "pattern" |

## 8. Handoff

- Upstream: LW-0 Dock, which delivers the task diagnosis card (stage P1, delivery form, disciplinary branch, existing materials).
- Downstream: LW-2 LitMap (verify the gap, build the matrix), LW-3 MethodFit (question–evidence alignment), LW-5 DraftSmith (the question statement in the introduction).
- Required fields in the handoff slip (field definitions in `orchestration.md` §2):
  - `from`: LW-1; `to`: LW-2 or LW-3
  - Input list: question statement, three-layer decomposition, concept definitions, falsification conditions (≤5 items)
  - Settled conclusions (≤3): e.g., "question statement finalized", "contribution type = explanatory"
  - Open questions: whether the gap holds (resolved by LW-2); how to fill the material gaps (user confirmation)
  - Prohibitions: do not rewrite the question statement; do not treat a gap pending verification as an established fact
  - Acceptance criteria: downstream can start directly from the question statement and search anchors without guessing intent
- Save to disk: `handoff-P1-<date>.md`, written into the user's project directory.

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |
| v0.2 | 2026-12-11 | Gap evidence may be conditionally released; added the grand-term downgrade rule and the "grand terms idling" failure mode | Thesis proposal trial run: the G1 gap item had no downgrade path, and "paradigm" was not operationalized |
| v0.3 | 2026-12-11 | §2 adds "scale by degree level" (undergraduate 2–3 cases or 20–40 texts, 8,000–15,000 characters; master's 4–6; doctoral 6+) | Undergraduate proposal trial run: the original specification had no scale mapping, so candidate questions came out at master's scale |
| v0.4 | 2026-12-11 | Added "practical" to contribution types (a work / creative method), for creative statement reports | Arts creative report: the original four types (descriptive/explanatory/causal/normative) could not describe the "creative practice + interpretation" contribution |
| v0.5 | 2026-12-14 | Length follows project parameters (a short creative statement may be 4,000–5,500; do not carry over 15,000); earlier ideas/concept art = hypotheses to be tested, new instructions from the user take precedence | Jingxin task field test: V0.1 worked at 15,000, the user changed it to 4,000–5,500; the user revised the new-version power relations, and whether the old "three chairs/Taiji platform" are still used is unconfirmed |

## 10. Online search (conditionally permitted)

- Web search may be used for a **preliminary check of the state of research**: core concepts, key authors, names of debates, synonyms/English equivalents, to source "gap leads"; results must be marked "preliminary check, pending LW-2 systematic search."
- Preliminary-check records (tool/search string/date/link) go into the handoff slip; a preliminary check must not be entered under "gap evidence" as verified.
- If nothing is found, write only "not found (coverage: tools/languages/years)"; do not write "no research exists."
