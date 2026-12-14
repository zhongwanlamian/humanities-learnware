# Question List (Template)

> Rules: see SKILL.md hard constraints 20 and 21. **Applies to all task types** (not limited to creative statement reports): whenever a matter involves settings, uncertainty, version boundaries, parameters, or core issues to be explored, list it first.
> **Do not write into the skeleton/body before confirmation; when the user says "do not speculate / list the questions", immediately freeze the relevant rewriting.**

## 1. Scope (when it must be used)

- **Settings**: user preferences (cost/language/whether overseas models are allowed/compliance), project type and delivery form, material and data availability, environment capabilities (web access/Agent Teams/models), guide selection, default-value trade-offs, scope and acceptance criteria;
- **Version/parameter**: new version / old version / finished film / asset library / reference / process draft; title, word count, target, deadline, material version; old vs. new asset library;
- **Uncertainty**: whether evidence is sufficient, case/sample scope, timing and workload, cost ceiling;
- **Core issues to be explored**: definition of core concepts, methodological route, theoretical framework, comparison objects, ceiling on claim strength, focus of the work's interpretation (arts), power relations/character positions, etc.;
- When information is incomplete, rules do not cover the case, or later delivery or cost would be affected, it always applies; **do not skip it on the grounds that "this kind of task does not need it"**.

## 2. List structure (mandatory)

### 0. Version boundaries (at the top)

| Item | Value (confirmed / to be confirmed) | Basis |
|---|---|---|
| Report subject | Existing finished film / new-version finished film / new-version asset library / side-by-side | User's exact words/date |
| "New version" = | To be confirmed | — |
| Old version / early concept | Still in use? For early comparison only? | To be confirmed |
| Asset library | New-version final assets / reference / old version / process drafts | To be confirmed |
| Finished film vs. assets | Assets ≠ finished film; concept art ≠ new version | Rule |

### 1. Confirmed (user's exact words; do not write suggestions)

- User's exact words 1 + date:
- User's exact words 2 + date:

### 2. Observed (statement only; no inference)

- Files/materials: count, type, path, filenames;
- Image/text: what was seen (e.g., "Underworld Data Office", "Pending review: 127", "Qin Zijun" nameplate);
- **Do not write**: "this is the new version", "this is the power relation", "the character must be X"; put these in §3.

### 3. Questions to be confirmed (number + answer column + priority ★)

| No. | Question (with options to make answering easier) | Your answer |
|---|---|---|
| A1★ | What does "new version" refer to? Existing finished film / new-version finished film / asset library? | |
| B1★ | Are the "judges" exactly the three protagonists? Or is there an additional level? | |
| C1★ | Is the spatial system "five spaces", or "Data Office / Records Office / Judgment", or do they coexist? | |

- It is recommended to also keep a **complete version** (§4, with impact/options/recommendation/consequences) for internal use and review;
- Externally, a **fill-in version** (§0–§3) may be delivered, but it must not omit the version boundaries, the confirmed/observed distinction, or the answer column;
- Question IDs use A/B/C… + number; ★ marks priority; unanswered questions get "TBD"; if not applicable, write "not applicable".

### 4. Full analysis (internal/appendix; fill in each item)

| # | Question (setting item) | Why it affects the result | Options | Recommended value (recommendation only, not decided) | Consequence if unconfirmed |
|---|---|---|---|---|---|
| 1 | Delivery form? | Affects word count/structure/review criteria | Thesis / journal article / proposal report | Recommendation: thesis | Writing in the wrong form causes rework |
| 2 | Are overseas models allowed? | Affects language/translation workflow and cost | Allowed / domestic only / specified route | Recommendation: domestic only | May violate compliance or exceed budget |
| 3 | Which asset-library items are new-version final? | Affects evidence and conclusions in 3.4/4.2 | New / old / reference / process | Recommendation: write only after user confirmation | Mistaking the old version for the new leads to misjudgment |

## 3. Generation workflow (fixed)

1. **Draft the list**: fill in per §2; each question must point to a single setting; avoid open-ended, empty questions;
2. **Dedicated review (mandatory before generation)**: an independent reviewer not involved in drafting (LW-0 or a cross-source sub-agent) reviews each item:
   - Is it **precise** (points to a single setting, unambiguous)?
   - Does it **cover all pending items** (no omitted settings, no hidden assumptions)?
   - Is there any **speculation / leading / repetition / irrelevance**?
   - **Can the user answer it** (provide options; avoid open-ended, empty questions)?
   - Are the version boundaries / old-vs-new asset status at the top?
   - Fail → revise → re-review; record the review conclusion and revision log in §4, save with the list, and include them in the handoff slip;
3. **Output both Word + PDF**: `question-list-<project>-<date>.docx` and a `.pdf` of the same name, in the same directory with identical content; both the fill-in and the complete version must be provided in both formats;
4. **Ask the user to confirm**; before confirmation, deliver only a "draft" marked "settings unconfirmed".

## 4. Dedicated review record (must be filled)

| Item | Content |
|---|---|
| Reviewer | <LW-0 / cross-source sub-agent; note that they were not involved in drafting> |
| Review date | YYYY-MM-DD |
| Review conclusion | Pass / pass after revision / fail (a fail must not be output) |
| Question precision | <item-by-item check result> |
| Coverage completeness | <any omitted setting/version/parameter/asset items> |
| Speculation/leading check | <whether present and how corrected> |
| Revision log | <which questions were revised> |

## 5. Rules

1. Recommended values **may only be labeled "recommendation"**, not written as fixed defaults;
2. **No speculation**: settings without basis must not be written as facts; do not package guesses as "usually / in general";
3. **Version boundaries**: until new/old version, finished film, asset library, reference, and process draft are confirmed, mark only "to be confirmed"; asset library ≠ finished film, concept art ≠ new version, old draft ≠ current setting;
4. **Early ideas**: the user's earlier statements, old drafts, and concept art are hypotheses awaiting testing; the user's newer statements take priority; do not reverse-infer the new version from old drafts;
5. **Asset library**: index/sample first; do not decide old vs. new for the user image by image; do not treat asset images as finished-film frames; do not copy large libraries;
6. If the user explicitly says "you decide / use defaults" → you may decide on their behalf, but must **disclose the settings used** in the running declaration and at the top of the deliverable;
7. If work must proceed before confirmation → deliver only a **draft** marked "settings unconfirmed"; it must not be delivered as final;
8. Mark confirmed items "confirmed"; keep unconfirmed items in the list; state the reason for any item omitted;
9. A question list that failed review **must not** be output to the user;
10. **If the user changes a parameter** (word count/title/delivery form/version, etc.) → produce a parameter card and a new version per hard constraint 21; mark the old version superseded.

## 6. Checklist

- [ ] Applies to all task types (not skipped on the grounds that "this kind of task does not need it")
- [ ] All settings/version/parameter/asset/core-to-explore items are in the list (no omissions, no hidden assumptions)
- [ ] §0 version boundaries listed; §1 confirmed items are the user's exact words; §2 observations are not written as facts; §3 has numbers/answer column/★
- [ ] Each item in the complete version has "question/impact/options/recommended value/consequence if unconfirmed"; the fill-in version does not omit version boundaries or the answer column
- [ ] **Dedicated review** completed before generation and review record filled; failed items revised and re-reviewed
- [ ] **Word + PDF** both output (same name, same directory, identical content)
- [ ] Recommended values all labeled "recommendation"; unconfirmed items not treated as facts; draft marked "settings unconfirmed"
- [ ] User-confirmed items labeled "confirmed"; delegated decisions disclosed
- [ ] Rewriting frozen when the user says "do not speculate"; skeleton/body not changed before confirmation
