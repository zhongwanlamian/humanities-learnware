# LW-3 MethodFit Method Alignment · Aligning Question–Concept–Evidence–Method–Conclusion Strength

| Field | Value |
|---|---|
| Version | v0.1 |
| One-line responsibility | Show that the method matches the question and set a ceiling on conclusion strength |
| Applicable disciplines | General (the empirical branch works with data; the textual branch works with versions and interpretation; mixed-methods designs must state their connection) |
| Typical time | 40–90 minutes (both branches must be reviewed) |

## 1. Trigger conditions

- The user says: "help me design the research", "how do I write the method chapter of the proposal", "can this data show causality", "the reviewer says the method is inappropriate."
- Symptom-based: the method chapter is a textbook recitation; method and question are two separate layers; correlation is presented as causation; a single case is generalized to the whole country; data sources and measurement are not explained.
- If the user asks only "can this conclusion be written as causal": check §4's conclusion-strength ceiling and §5's overreach gate directly; do not unfold a full design.
- **Not triggered**: the user only wants statistical-software steps (this card does not cover the tool layer); or only material authenticity and reliability are to be judged (go to LW-4).

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | LW-1's question statement + contribution type + conclusion-strength ceiling; LW-2's gap type | If either is missing, return upstream first; a method cannot be aligned against thin air |
| Preferred | Material list (data/texts/archives/interviews), sample size or corpus scale, available tools | If material specifications are unclear → make a "minimum viable design" first, flag risks, and write them into open questions |
| Optional | Advisor's methodological preferences, methods used in comparable studies | Ignore; when methods in comparable studies are known, use them as a comparison, not as a basis |

**Both branches must be written**: the empirical branch and the textual branch. Even when only one is used, state why the other does not apply.
**Stronger methods are not automatically better**: a method is acceptable when it matches the question's width; over-design delays delivery and adds no credibility.

## 3. Workflow

1. **Draw the alignment table**: five rows — question, concept, evidence, method, conclusion strength; fill in each row, then check whether adjacent rows are "the same width" (can the evidence cover the concept? can the method produce that evidence? does the conclusion stay within what the method supports?). Mark the narrowest row.
2. **Choose branches**: empirical branch (data available; estimate a relationship or mechanism) / textual branch (texts or archives available; interpret meaning). For mixed-methods research, state which part belongs to which branch and at what point they connect.
3. **Five checks for the empirical branch**: sampling (population/sampling frame/bias), measurement (operational definitions/scales/coding rules), reliability and validity (consistency/construct validity), causal identification (counterfactual/identification strategy/confounders), reproducibility (can data, code, and steps be handed over). For each item write: done / not done / cannot be done + substitute.
4. **Five checks for the textual branch**: version (which edition, basis of collation), authenticity (author/date/whether forged or later supplemented), context (situation of writing, circulation, readers), interpretive framework (which theory is used to read it, what the competing interpretations are), counterexamples (texts or historical facts that could refute this interpretation). For each item, use the same three ratings as above.
5. **List the strongest counterexamples**: write 1–2 counterexamples such that "if they hold, the conclusions of this design do not hold," and give the handling: revise the design / lower the conclusion / list as a limitation.
6. **Set the conclusion-strength ceiling**: write one sentence that can directly constrain writing (e.g., "can support correlational and mechanism hypotheses, not causation; cannot be generalized to other regions"), for LW-5 and LW-6 to judge overreach.

## 4. Output contract

Fields are fixed; a missing field means the work is incomplete.

| Field | Meaning | Example |
|---|---|---|
| Alignment table | Five rows of content + adjacent-row width check + narrowest-row mark | Narrowest row: evidence (interviews only, no archives) |
| Branch choice | Empirical / textual / mixed + one-sentence rationale | Textual branch: the core materials are newspapers and periodicals; no systematic data |
| Empirical-branch five checks | Five items, each: done / not done / cannot be done + substitute | Causal identification: cannot be done; switch to mechanism description |
| Textual-branch five checks | Five items, each: done / not done / cannot be done + substitute | Version: use the 1980 edited edition; collation still to be supplemented |
| Strongest counterexample | ≥1 item + handling | If a rival newspaper from the same period uses the same wording → downgrade to descriptive |
| Competing explanations | How else the same evidence could be explained + how to rule it out | Competing explanation: selective reporting → rule out with a control group |
| Conclusion-strength ceiling | One sentence that can directly constrain writing | Supports correlation only, not causation |
| Downgrade path | Which weaker design to retreat to when materials are insufficient | No archives → triangulate newspapers + memoirs |
| Data/material acquisition schedule | When each piece of evidence arrives and where it is blocked | Archive retrieval takes 2 months; in place by 2027-02 |
| Evidence checklist for LW-4 | Which materials are needed and by what standard they are verified | Need scans of the 1932 original newspaper; verify edition and column |
| Writing constraints for LW-5 | 3–5 items the method chapter must state | Sampling method, measurement definitions, limits on causality |

## 5. Quality gate (releases G3)

- [ ] All five rows of the alignment table are filled, and for each adjacent pair one can say "why they are the same width"
- [ ] The narrowest row has handling: change the method, lower the question, or write it into limitations
- [ ] Every one of the five empirical items and five textual items has a judgment; no "it depends"
- [ ] When only one branch is used, the reason the other does not apply is stated
- [ ] At least 1 strongest counterexample, with explicit handling
- [ ] At least 1 competing explanation, with a stated way to rule it out
- [ ] The conclusion-strength ceiling is one sentence; LW-6 can use it directly to judge overreach
- [ ] Reproducibility item: at least one of data/code/steps can be handed over, or it is stated why it cannot

Gate not passed → revise the design in this learnware; failing 2 times in a row → release with risk recorded in the handoff slip, or narrow the question and return to LW-1.

## 6. Boundaries

- Does not teach statistical software operation or give specific model parameters — these belong to the tool layer; the specification governs only "alignment" and cannot govern implementation details.
- Does not replace LW-4 source criticism — what materials a method can handle depends on LW-4's judgment of their reliability.
- Does not guarantee that conclusions are correct — only that "conclusion strength does not exceed what the method can support."
- Does not choose a theoretical school for the user — the interpretive framework carries scholarly positions and value orientations and must be confirmed by the user.
- Does not provide an operations manual for data cleaning and coding — that is the implementation layer; this card only judges whether the design is aligned.

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Method chapter = textbook | Reciting definitions such as "interview methods are divided into semi-structured..." | Every paragraph must answer "why this paper uses it and which row of the alignment table it serves" |
| Two separate layers | The question asks about mechanism, but the method only does descriptive statistics | Check the width of the alignment table row by row; if it is narrow, revise the design or lower the question |
| Conclusion overreach | Inferring "Chinese society generally..." from case interviews | Put the conclusion-strength ceiling sentence up front; check it paragraph by paragraph |
| Missing counterexamples | Only supporting evidence is listed | Force the strongest counterexample + handling |
| Stitched-together mixed research | Quantitative and qualitative halves written separately, with no connection | State the connection point: which branch's output the other branch interprets |
| Non-reproducibility not disclosed | Data "cannot be made public" yet the work claims "reproducible" | State the restricted items and substitutes; mark them in limitations |
| Alignment table filled only at both ends | Question and method are written, but the middle concepts/evidence are blank | Missing any of the five rows fails; for a blank row write "temporarily missing + remedy" |
| Sample–population mismatch | Generalizing from a convenience sample to a whole school or the whole country | The sampling item must state the population and the sampling frame |

## 8. Handoff

- Upstream: LW-1 (question statement, contribution type, conclusion-strength ceiling), LW-2 (gap type).
- Downstream: LW-4 SourceCritic (verify materials against the evidence checklist), LW-5 DraftSmith (method chapter + writing constraints), LW-6 RedTeam (judge overreach against the ceiling).
- Required fields in the handoff slip (field definitions in `orchestration.md` §2):
  - `from`: LW-3; `to`: LW-4 or LW-5
  - Input list: alignment table, branch choice, five-check conclusions (≤5 citable items)
  - Settled conclusions (≤3): branch, conclusion-strength ceiling, strongest counterexample
  - Open questions: which items "cannot be done" and whether the substitute holds (who verifies)
  - Prohibitions: LW-5 must not exceed the conclusion-strength ceiling; do not write a substitute as already completed
  - Acceptance criteria: LW-4 can verify evidence against the checklist; LW-5 can write the method chapter under the constraints
- Save to disk: `handoff-P3-<date>.md`; include the alignment table path.

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |

## 10. Online search (conditionally permitted)

- Web search is allowed for **methods in comparable studies**, conditions for applying a method, and methodological discussions, to judge "whether the method is common, whether it is feasible, and how the field handles comparable data."
- Search results serve only as a basis for judgment and must record source and date; they do not replace LW-2's systematic literature mapping, and a single methods article must not be taken as disciplinary consensus.
- The rationale for method fit must stand on its own without the search; web search fills in only "how others do it", not "why this paper does it this way."
