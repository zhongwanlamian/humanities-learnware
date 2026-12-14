# LW-6 RedTeam Adversarial Review · Six Attack Types and the Verdict

| Field | Value |
|---|---|
| Version | v0.2 |
| One-line responsibility | Receive only the main text; use six attack types to find fatal problems and issue a verdict |
| Applicable disciplines | General; history, literature, and philosophy add checks on material explanatory power; empirical social sciences add checks on sampling and causation; law and policy add checks on normative basis |
| Typical time | 20–40 minutes per round |

## 1. Trigger conditions

- **Mandatory trigger**: after any **generation or revision** of a skeleton/main text and before delivery (SKILL.md hard constraint 14). No need to wait for the user to ask, and one may not decide on one's own that "the change is small enough to skip review".
- Activate when the user says: "Review this for me", "Find the flaws", "Pre-review before submission", "Simulate a reviewer", "Rehearse the defense".
- Symptom-based: cannot see the problems oneself; supervisor only says "polish it further"; receives reviewer comments and does not know where to start revising.
- **Do not** activate: only scattered ideas, no skeleton yet (return to P1–P3); wants polishing/rewriting (go to LW-5); wants citation and format checks (go to LW-7); wants responses to reviewer comments (go to LW-8).
- **The skeleton must still be reviewed** (hard constraint 14): reaching the skeleton stage is not a reason to skip review; what is reviewed are structural issues — section-to-section flow, whether claims and evidence slots are complete, whether the word-count quota is feasible, whether the ceiling on conclusions is stated, whether the selected sections are representative; wording and style are not reviewed at this stage.

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | Main text: title, abstract, body, notes/references (if references are missing, work can start, but the "does the citation support the claim" item is marked limited) | If the body is missing, stop and ask; if references are missing, state the scope of checking |
| Required | Genre and review setting: journal article/thesis/grant application form; anonymous review/defense/internal pre-review | If missing, default to "anonymous journal reviewer" and write it into the assumptions |
| Required | Discipline | Infer from the text and state it; if it cannot be inferred, use general humanities and social science standards |
| Preferred | Target journal or school review requirements, word limit, manuscript type | If missing, use the discipline's common research-article standard |
| Optional | Manuscript word count, list of figures and tables | Ignore |

**Refuse to accept**: outlines, writing-intent statements, author defenses, revision logs from previous rounds. Return them immediately; see §6 item 1 for the reason.

## 3. Workflow

1. **Cold read**: read through once without notes; after reading, write only two sentences — "What does this paper claim?" and "On what basis?" If you cannot write them, that is a readability defect; record one item first and continue.
2. **Restate the claim**: rewrite the claim as one refutable sentence ("The author argues X because Y") and mark uncertain wording. If the restatement does not hold → first output "readability fatal items", and mark the scope of subsequent attacks as limited.
3. **Go through the six attack types**, asking at least 3 questions per type and recording only what can be located in the main text:
   - Question value: if this study were not done, what would scholarship or practice lose? Is the current problem statement merely a description of a phenomenon? Do the conclusions discriminate the object of study — is there a comparison or baseline, or would another topic yield the same result?
   - Gap authenticity: is the cited "gap" a real gap, or is the search surface insufficient? Does the cited review already cover the part being critiqued?
   - Method validity: can the method answer the question? Do the sample, materials, and measurement align with the question?
   - Evidence sufficiency: compare the type and amount of evidence the conclusions require with the evidence actually presented in the text; where is the shortfall?
   - Argumentative leaps: which link is missing between premise and conclusion? Has the strongest counterexample been addressed?
   - Conclusion overreach: does the strength of the conclusion exceed the ceiling allowed by the evidence and method (correlation stated as causation, a case stated as universal, temporary data stated as a long-term trend)?
4. **Produce the triple**: write each item as "attack point + basis (section/paragraph/sentence, quotation) + repair direction". Items that cannot be located in the text are downgraded to questions and not included in the list.
5. **Grade and order**: fatal (cannot be published/cannot pass the defense without revision), important (reviewers will certainly ask but not fatal), minor (optional). Fatal items must state "which paragraph to change/what evidence to add/which conclusion to lower".
6. **Produce five questions and a verdict**: the 5 questions a simulated reviewer is most likely to ask (usable directly for defense or response preparation) + a one-sentence verdict (reject/major revision/minor revision/accept + which fatal or important item it points to).

## 4. Output contract

| Field | Meaning | Example |
|---|---|---|
| Claim restatement | One sentence "The author argues X because Y", with uncertain points attached | The author argues that the newspaper run was broken in 1912, because... |
| Six-type attack list | Type / attack point / text location / basis / repair direction / grade | Conclusion overreach · case generalized · §5 paragraph 2 · §5 last sentence · lower to "in this case" · fatal |
| Grade summary | N fatal, N important, N minor; problem density by type | 2 fatal (overreach, gap), 5 important, 3 minor |
| Reviewer's five questions | 5 questions ordered by probability of being asked | ① Why choose this period? |
| One-sentence verdict | Reject/major revision/minor revision/accept + one-sentence reason | Major revision: 2 fatal items unresolved |
| Uncovered scope | What was not checked this round, and to whom it is handed | Did not check reference authenticity or page numbers; handed to P7 |
| Handoff slip | from/to, input list, settled conclusions, open questions, prohibitions, acceptance criteria | See orchestration.md §2 |

## 5. Quality gate (releases G6)

- [ ] Every attack carries a text location (section/paragraph/sentence) and a basis; a random sample of 3 can be traced back to the corresponding sentence in the original
- [ ] At least 1 item per each of the six types; for types with genuinely no problems, write "checked, none found" — do not leave blank
- [ ] Every fatal item has an actionable repair direction; no unactionable wording such as "needs stronger argumentation"
- [ ] At least 3 of the five questions correspond to entries in the attack list; they are not invented from thin air
- [ ] The verdict is consistent with the grading: when unresolved fatal items exist, "minor revision/accept" may not be given
- [ ] The uncovered scope is explicitly stated; unchecked content is not treated as checked
- [ ] No "I think/feel/seems" judgments anywhere; all judgments carry a basis

If the gate fails → this learnware adds attacks or regrades; if the root cause is the manuscript skeleton, return to P5.

## 6. Boundaries

- Do not accept the writing process or author defenses — once you know what the author "originally meant", you will complete the argument for the author and attacks degenerate into comprehension questions (SKILL hard constraint 5).
- Do not revise the draft — reviewers do not write; the right to revise belongs to the author and DraftSmith; if the reviewer starts writing, no one can review the next round.
- Do not check citation authenticity or format — belongs to P7; this learnware only judges "whether the citation supports that sentence", not whether the entry actually exists.
- Do not evaluate the author or impose stylistic preferences — attack arguments only; "I do not like this topic" is not an attack point unless it can be grounded in question value with a basis.
- Do not pad the number of comments — list only attack points that can be located and repaired; padding makes it hard for the user to distinguish severity and obscures fatal items.

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Defending the author | "The author probably meant... so it is not a problem" | Refuse outlines and author statements; if you cannot understand it, record it as a readability defect |
| Unlocatable comments | "The argument is not rigorous enough", "the logic needs strengthening" | Every item must carry section/paragraph/sentence and basis; delete anything that cannot |
| Attacking only soft spots | Picking on punctuation and wording while bypassing question value and conclusion overreach | Run question value and conclusion overreach first, then look at the language layer |
| Lenient verdict | Giving "minor revision" despite fatal items | Before the verdict, count unresolved fatal items; if >0, start from "major revision" |
| Misjudging disciplinary conventions | Treating small qualitative samples or case studies as defects | Confirm the discipline's evidence standards before attacking (read disciplines.md) |
| Reviewing hard despite failed restatement | Not understanding the claim yet producing a routine list | Output readability fatal items first and mark the attack scope as limited |

## 8. Handoff

- Upstream: P5 DraftSmith delivers the final main text; give only the main text + discipline/target journal, not the skeleton, task sentences, or change notes.
- Downstream: the author (or back to P5 DraftSmith) revises per the repair directions → P7 Proof checks citations → P8 VenueFit.
- Handoff slip required: `from=RedTeam`, `to=author/DraftSmith`; input list (main-text version and date); settled conclusions (fatal item list); open questions (items where the author must decide whether to lower a conclusion); prohibitions (do not treat "uncovered scope" as checked; do not add evidence for the author); acceptance criteria (G6: fatal problems cleared to zero or explicitly accepted).

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |
| v0.2 | 2026-12-11 | §3 question value adds a "discriminating power/comparison baseline" question (cross-source re-review found: without a comparison, the conclusion cannot show the specificity of the object of study) | R3 re-review: after revision, 1 fatal item remained — abandoning the comparison made the results non-discriminating for AIGC film and television |
