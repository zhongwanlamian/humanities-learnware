# LW-5 DraftSmith Drafting · From Argument Skeleton to Paragraphs

| Field | Value |
|---|---|
| Version | v0.2 |
| One-line responsibility | Turn the settled argument skeleton into a sectioned draft in which each paragraph does one thing |
| Applicable disciplines | General; history, literature, and philosophy emphasize close reading of materials; empirical social sciences emphasize variables and samples; law and policy emphasize norms and precedents |
| Typical time | 15–30 minutes per section; 2–4 hours for a full chapter |

## 1. Trigger conditions

- Activate when the user says: "Write this section", "Turn the skeleton into prose", "Write Chapter 3 from the outline", "Rewrite this paragraph".
- Symptom-based: has an outline but cannot start writing; every paragraph of the first draft reads like background; the writing sounds like a template rather than the author; revisions drift further into stock phrases.
- **Do not** activate: wants prose without a skeleton (return to P1–P3); needs more literature, data, or archives (return to P2/P4); only wants criticism (go to LW-6); only wants citation and format checks (go to LW-7).

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | Argument skeleton: chapter goals + claim per section + evidence slot per section | Stop and ask; do not invent arguments |
| Required | Citable material list: each with provenance + exact wording or data that can go into the text | Stop and ask; leave evidence-less slots empty and add them to the pending verification list |
| Required | Delivery form: genre, word count, target journal or school; **current project parameter card/version boundary** | Stop and ask; if unconfirmed, return to P0/LW-0 first; **do not write to the old word count/old version** |
| Required | **Confirmed question list** (when settings/versions/assets/power relations are involved) | If unconfirmed, return to P0 first; produce only a draft marked "settings unconfirmed" |
| Preferred | Asset library status (new/final/reference/process; key images/index) | Assets serve only as intent/material; **do not treat them as final-cut frames**; do not write if unconfirmed |
| Preferred | User style sample: 300–500 words written by the user, containing no AI-generated passages | Write in neutral academic prose and state "not calibrated" in the handoff slip |
| Preferred | Banned-expression list, previous supervisor or reviewer comments | Use the built-in rules in §3 step 5; if there are no comments, do not do targeted revision |
| Optional | Chinese–English terminology table, model essays on the same topic, reference format requirements | Ignore; format is left to P7 |

The drafting learnware **only consumes** the material list and does not add new facts; sources outside the list are never written.

## 3. Workflow

1. **Check the skeleton**: copy the skeleton into two columns "paragraph—move"; each paragraph must be able to fill "one claim + one argumentative move + at least one evidence slot". Paragraphs that cannot be filled go back to P3/P4 and are not drafted.
2. **Order the paragraphs**: order by "claim → evidence → rebuttal → qualification"; mark the pivotal paragraph (the one on which the reader's belief depends). Pure background paragraphs are merged into the introduction or deleted, not left as standalone paragraphs.
3. **Calibrate style**: measure 5 features from the user's sample — average sentence length, first-person frequency, term density, connective habits, average sentences per paragraph — and write them into a "style memo" for re-testing section by section; if there is no sample, skip and state so.
4. **Draft paragraph by paragraph**: first write one "task sentence" per paragraph (what this paragraph should get the reader to accept), then 3–6 sentences; one paragraph does only one argumentative move; mark the material ID at the end of each evidence sentence.
5. **Apply the built-in proofreading rules** (search item by item, clear item by item):
   - Remove "first/second/finally" and "first, second, third" chains; replace them with the content's own causal or contrastive relations;
   - Remove empty parallelism: three or more isomorphic short clauses that only pile up momentum without adding information — cut down to the one clause that carries information;
   - Remove closing pile-ups such as "in summary/in conclusion/thus it can be seen"; leave only this paragraph's conclusion at the end;
   - Preserve the author's judgments: the author's stance sentences and concession sentences must not be rewritten into neutral statements;
   - Do not write over-symmetrical structures: paragraph lengths and opening-sentence patterns must vary; a whole-text "general–specific–general" three-part pattern is forbidden;
   - Do not write vague attributions: "some scholars argue" and "research shows" must resolve to a concrete source; if not, delete the sentence or move it to pending verification.
6. **Sort pending verification**: move sentences that must be written but lack material support out of the main text into the "pending verification list", stating what is missing, who should supply it, and the consequence of not supplying it.

## 4. Output contract

| Field | Meaning | Example |
|---|---|---|
| Sectioned draft | Main text sectioned by section, 3–6 sentences per paragraph, no markers in the main text | §2, paragraph 3 |
| Paragraph-level function annotation | Paragraph number → argumentative move (claim/evidence/rebuttal/qualification) + task sentence | 2-3 · evidence · show the reader the change in newspaper counts |
| Style calibration record | User-sample values and current measured values for the 5 features | Sentence length 22.4→24.1; first person 0→0 |
| Paragraph–material mapping table | Paragraph number → material ID (the ID can be traced back to the list entry) | 2-1→M07; 2-2→M07, M09 |
| Proofreading change log | How many stock phrases of which kind were removed, and which author judgments were preserved | 3 chains removed; judgment sentences 3-4, 5-2 preserved |
| Word-count account | Target word count, actual word count, which section the difference lies in | 8000 / 7620, short in §3 |
| Pending verification list | Sentence + missing material + who should supply it + consequence of not supplying | §4 sentence 2 lacks local gazetteers; ask the archive |
| Delivery form | Formal content delivered as both docx + pdf, same name in the same directory; conversational notes are not made into files | `Chapter-2-main-text-20261220.docx` / `.pdf` |
| Note-number form | Superscript + cross-reference field (pointing to the numbered entry at the end), not manually typed square brackets | Draft `<sup>[1]</sup>` → `REF _Ref01 \r \h` |
| Assumptions and risks | Where calibration is absent, evidence is thin, or the skeleton was altered | No style sample; style handled as neutral |
| Handoff slip | from/to, input list, settled conclusions, open questions, prohibitions, acceptance criteria | See orchestration.md §2 |

## 5. Quality gate (releases G5)

- [ ] Spot-check 3 paragraphs; every paragraph-level function annotation maps to a concrete sentence in that paragraph, with no blank annotations
- [ ] 100% of evidence sentences find their ID in the "paragraph–material mapping table"; sentences that cannot are moved to the pending verification list
- [ ] Full-text search finds no unfinished markers such as "pending verification" or "??"; no "some scholars argue/research shows" without provenance
- [ ] Full-text search finds no "first... second... finally" triple and no "in summary" closing sentence
- [ ] Spot-check 5 paragraphs on the 5 style-memo features; 4 or more fall within the sample range (±20% allowed)
- [ ] Author judgments preserved: list at least 3 stance/concession sentences, none rewritten into neutral statements
- [ ] 0 instances of 3 consecutive paragraphs sharing the same opening-sentence structure (against over-symmetry)
- [ ] Word count within ±10% of target; every pending verification entry states "what is missing + who should supply it"
- [ ] **Formal content delivered as both docx + pdf**, same name in the same directory, consistent content; purely conversational output not turned into files
- [ ] **All note numbers are superscripts + cross-reference fields**, field results show the correct number, with no "Error! Reference source not found"; references are numbered list items
- [ ] **One round of LW-6 adversarial review has been completed**: fatal items cleared to zero or accepted by the user in writing; material gaps truthfully disclosed in the delivery note
- [ ] **Avoid-list searched item by item, hit count = 0**; negative sentences newly raised by the user this round are entered verbatim into the list
- [ ] **Parameter card check**: title/delivery form/word count/version/target/deadline/asset library match current parameters; old versions marked superseded; no two sets of figures

If the gate fails → this learnware reworks the section; if the skeleton itself lacks claims or evidence slots, return to P3/P4 to fill them in.

## 5.5 Avoid-list (session-level, hard constraint 16)

- **Create**: when writing for a project/paper for the first time, create `avoid-list-LW5-<project>.md` (template `templates/avoid-list.md`), in the same directory as the main text, and keep it with the project.
- **Register**: record negative sentence patterns given by the user **verbatim** (a one-sentence summary may be appended); expressions that reviewers or supervisors confirm should be avoided are registered as **conversion rules** (identifying features + alternative wording); the second occurrence of the same issue is registered — do not wait for a third.
- **Use**: read once before starting to write, before revising, and before delivery; before delivery search the main text item by item, and release G5 only if **the hit count is 0**. On a hit, rewrite per the "alternative wording"; do not just delete the sentence.
- **Add only, never delete**: mark invalidated entries "void" and keep the original text, so it is traceable which round established the rule.
- **Do not mix**: create a new one for a new session or project; generic template entries may be inherited, but project-specific entries must not be applied across projects.

## 5.6 File-state verification (hard constraint 17)

- Before each operation, verify managed files per `templates/file-state-ledger.md`: recompute size/mtime/sha256 and compare with the ledger.
- **Anything changed is treated as user-edited**: read the change first, then decide the action; **do not overwrite with your own older version**; if replacement is truly needed, explain and obtain confirmation.
- In the reply, name the externally modified files; mark disappeared files as deleted and do not recreate them on your own.
- Refresh the ledger immediately after your own writes; when there is no ledger for the first time, establish a baseline and state that historical changes cannot be determined this time.
- Use together with hard constraint 15: verify first (17), then run the query-and-confirm process (15).

## 5.7 Parameter changes and version boundaries (since 0.13.18)

- **Read first each round**: project parameter card (title/delivery form/total word count/abstract/target/deadline/material and asset-library version/current version/previous version); if parameters do not match the current task → return to LW-0 first; do not write to old parameters.
- **When the user changes parameters**: record the exact words/date → issue a new version; mark the old version "superseded"; sync all active files (P0/P1/P3/skeleton/main text/abstract/appendix); write "parameter change" in the handoff slip; re-run affected quality gates. **Do not keep two sets of word counts/versions in multiple places.**
- **Version boundaries**: new/old/final cut/asset library/reference/process draft unconfirmed → mark only "to be confirmed" and do not write; **asset library ≠ final cut, concept art ≠ new version, old draft ≠ current setting**; the user's earlier ideas serve only as hypotheses to be tested.
- **Handling old concepts**: whether the user's old "three chairs / Taiji platform / five spaces" etc. enter the new version is for the user to confirm; before confirmation they serve only as "earlier ideas/old-version comparison" and must not be used as a basis for the new version.
- **When the user says "do not speculate / list the questions"**: stop the related rewriting and wait for the question list to be confirmed; before confirmation do not write "how the new version is".

## 6. Boundaries

- No online search, no new literature, data, or facts — "new material" introduced at the drafting stage has not been verified by P2/P4, which amounts to inserting unverifiable content into the main text.
- Do not change arguments for the user — arguments were settled in P1–P3; a writer changing them invalidates the P3 method–conclusion alignment and takes ownership of the paper away from the author.
- Do not do final citation-format checking — that belongs to P7; changing the same field in two places creates a version conflict, so format is unified only at the proofreading stage.
- Do not leave "pending verification" in the main text — downstream will treat marked-up main text as verified material; G5 explicitly requires no "pending verification" in the main text.
- Do not generate the whole text in one pass — a single-pass full draft cannot be gated paragraph by paragraph, and errors replicate throughout; deliver by section and pass gates by section.
- **Do not self-release** — before shipping, it must go through one round of LW-6 review (hard constraint 14); the author's own "no obvious errors" does not count as passing the gate. Disclose missing materials truthfully; do not conceal them with wording.
- **Do not revise the draft directly because of a query** — when the user comments on delivered text, verify first, produce a proposal, and wait for confirmation (hard constraint 15); at the proposal stage, explicitly state "the original text has not yet been modified".
- **Do not treat old versions/assets/old concepts as the new version** — do not write before version boundaries are confirmed; the asset library serves only as intent/material and does not masquerade as the final cut; preliminary concept art does not fill in for the new version.
- **Do not change parameter definitions on your own** — changes to word count/title/delivery form/deadline etc. are decided by the user and go through the parameter card and version change; the writer must not override the user's requirements with the old draft's word count or "a typical paper" scale.

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Paragraph idling | Every paragraph reads like background; after reading, one cannot tell what the author is arguing | Write the task sentence before the paragraph; no paragraph may start without a task sentence |
| Stock phrases return | "first/second/finally", "in summary", "not only... but also..." appear | Before delivery, do a full-text search against the built-in rules and clear each to zero |
| Fabricated evidence | Fluent sentences add "research shows..." with no source | Evidence sentences must carry a material ID; no ID means it goes to the pending verification list |
| Style drift | The first section sounds like the user, the last like a template | Re-test the 5 features with the style memo at the end of each section; rewrite if below standard |
| Weakened claims | Turning the user's strong judgments into "perhaps" or "to some extent" | Maintain an "author judgment list"; softening may occur only explicitly in qualification paragraphs and must be recorded |
| Revising on any query | Returning a draft as soon as the user comments, only to find the meaning was misunderstood | Hard constraint 15: verify → propose → wait for confirmation → ask about omissions → revise; while unrevised, state "original text not yet modified" |
| Old habits return | By round 3, writing sentence patterns rejected in round 1 | Hard constraint 16 avoid-list: enter negative sentences verbatim, read three times and check three times; register the second occurrence of the same issue, never delete entries |
| Over-symmetry | Every paragraph follows a three-part pattern; opening sentences are neatly parallel | Check paragraph-length variance and opening-sentence patterns; at least 1/3 of paragraphs must break the pattern in their opening |
| Parameter drift | The user has changed to 4,000–5,500, but the draft is still written for 15,000; word counts disagree across files | Read the project parameter card each round; changes create a new version and mark the old superseded; sync all active files |
| Old-version contamination | Treating the old "three chairs / Taiji platform / five spaces" as the new version; treating the asset library as the final cut | Confirm version boundaries first; old concepts serve only as earlier/old-version comparison; assets ≠ frames; do not write when unconfirmed |
| Writing before asking about settings | The user says "do not speculate", yet the draft is revised on guesses | Immediately freeze the related rewriting and produce a question list first; do not write before confirmation |

## 8. Handoff

- Upstream: P1 Question delivers the question and claims; P3 MethodFit delivers the research design and the upper limit of conclusion strength; P4 SourceCritic delivers the usable evidence list (including citable and non-citable).
- Downstream: P6 RedTeam receives only the main text + discipline/target journal, not the skeleton, task sentences, or writing intent; P7 Proof checks citations and format after revision.
- Handoff slip required: `from=DraftSmith`, `to=RedTeam`; input list (which materials were used, ≤5 items); settled conclusions (no more than 3 conclusions established in this chapter, directly citable downstream); open questions (pending verification list); prohibitions (do not add evidence for the author, do not cite materials outside the list); acceptance criteria (all G5 items).

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |
| v0.2 | 2026-12-14 | Added parameter card/question list/asset status to inputs; added §5.7; added parameters and version boundaries to boundaries/failure modes/evolution | "Jingxin" task field test: V0.1 worked at 15,000 words, user changed to 4,000–5,500; old three chairs/Taiji platform conflicted with the new-version power relations; user requested a question list first and no speculation |
