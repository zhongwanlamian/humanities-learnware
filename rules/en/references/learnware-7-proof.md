# LW-7 Proof Proofreading · Citation Checking and Final Format Inspection

| Field | Value |
|---|---|
| Version | v0.1 |
| One-line responsibility | Verify citation locatability and format consistency item by item; mark "pending verification" when it cannot be found |
| Applicable disciplines | General; history, literature, and philosophy emphasize note style; empirical social sciences emphasize data and units; law and policy emphasize citation of statutes and precedents |
| Typical time | 30–60 minutes for a full text |

## 1. Trigger conditions

- Activate when the user says: "Check it over before finalizing", "Check the references", "Match the format", "Last pass before submission".
- Symptom-based: in-text citations do not match entries at the end; two formats mixed in one text; figure/table numbering skips, and "see Table 3" cannot find Table 3.
- **Do not** activate: the main text is not final (revisions invalidate the ledger; return to P5/P6); needs more literature (return to P2); wants to judge the argument (go to LW-6).

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | Final main text: including end references/notes and the list of figures and tables | Stop and ask; if the main text is not final, return to P5 and do not start proofreading |
| Required | Target format standard: school or journal template first; if no template, specify one of GB/T 7714-2015, APA 7, Chicago | If missing, stop and ask; give only the default GB/T 7714-2015 and require user confirmation |
| Required | Version lock: file path, word count, modification time (freeze revisions during proofreading) | If missing, first have the user confirm the frozen version |
| Preferred | Database/search access, original PDFs or screenshots, previous proofreading records | Without access → do only internal consistency checks; mark external authenticity item by item as "pending verification (original not obtained)" |
| Preferred | School or journal style details (author-count limits, document-type identifiers) | Use the standard general rules and state assumptions in the handoff slip |
| Optional | Chinese–English terminology table, editorial style sheet | If no terminology table, build one and state its source |

## 3. Workflow

1. **Lock the version**: record file path, word count, modification time; if the modification time changes during proofreading, the ledger is void and the whole text is rerun.
2. **Build a citation ledger**: one row per in-text citation — location (section/paragraph/sentence) → author–year → end-entry number → locatable (yes/no/pending verification). Use a table, not memory.
3. **Two-way reconciliation**: in the text but not at the end (dangling citation); at the end but not cited in the text (redundant entry); same author and year need a/b disambiguation. List all three types item by item.
4. **Check content item by item**: name spelling, year, page numbers, volume/issue, DOI/URL resolvability; where the original can be opened, check whether the quotation is really on that page; what cannot be checked is marked "pending verification + what is missing" (missing original/missing database/missing page number).
5. **Check format**: by priority (school or journal template > specified standard), check entry order, punctuation, author count and abbreviation, document-type identifiers, consistency of translated terms, numbers and units, figure/table numbering and cross-reference closure.
6. **Produce the proofreading sheet**: pending verification list + sampling record (state clearly which 10% was sampled, i.e., which entries), delivered to P8 or the user.

## 4. Output contract

| Field | Meaning | Example |
|---|---|---|
| Version lock record | File path, word count, modification time, proofreading start time | …/main-text_v7.docx · 12,400 words · 12-11 14:02 |
| Citation ledger | Rows = in-text location; columns = author–year/end-entry number/locatable (yes/no/pending verification)/reason for pending verification | §2-3 · Author 2019 · [7] · Yes · — |
| Three-type reconciliation result | N dangling citations, N redundant entries, N same-year marking conflicts, listed item by item | 2 dangling: §4, §7 |
| Content check table | Entry number/name/year/page/volume-issue/DOI resolvable/conclusion | [12] · name matches, page missing · pending verification |
| Format check table | Check item/standard requirement/actual/conclusion (pass/changed/pending verification) | Author limit 3 · actual 5 · changed |
| Figure/table and cross-reference table | Figure/table number, in-text citation location, closed or not, skipped numbers | Figures 1–5 consecutive; Table 3 has no in-text citation |
| Terminology consistency table | Term/locations/different translations/unified solution | modernity: modernness/early-modern → unify as modernity |
| Pending verification list | Entry + what is missing + who can supply + handling if it cannot be supplied (delete entry/downgrade to secondary citation/keep and annotate) | [12] page missing; author to supply; if unavailable, downgrade to secondary citation |
| Sampling record | Which entries were sampled (list numbers) + four-item all-correct rate | Sampled [3][7][12][19]…; all-correct rate 80% |
| Handoff slip | from/to, input list, settled conclusions, open questions, prohibitions, acceptance criteria | See orchestration.md §2 |

## 5. Quality gate (releases G7)

- [ ] Every in-text citation finds a corresponding end entry (0 dangling); exceptions state the reason item by item
- [ ] Every end entry is cited in the text (0 redundant); entries that must be kept (e.g., "further reading") are listed separately and explained
- [ ] Sample 10% of entries for four content items (name/year/page/volume-issue); all-correct rate ≥90%; if lower, recheck the whole batch
- [ ] Every "pending verification" states what is missing and who can supply it; none says only "uncertain"
- [ ] Only one format standard is used throughout (school or journal template first); 0 places with mixed use
- [ ] **Note-number form compliant**: all superscripts + cross-reference fields (`REF _Ref… \r \h`), no manually typed square brackets; spot-check with Alt+F9, field results contain no "Error! Reference source not found"
- [ ] **References are numbered items**, numbers correspond one-to-one with in-text note numbers; after adding/deleting entries and refreshing (F9), closure still holds
- [ ] Figure/table numbers are consecutive; all in-text cross-references close; every cited number exists
- [ ] The same term is translated consistently throughout; differences are listed with a unified solution
- [ ] File modification time during proofreading is not later than the proofreading start time (otherwise rerun)

If the gate fails → this learnware reworks; if the main text was touched, return to P5 to finalize and then rerun.

## 6. Boundaries

- Do not guess — mark anything not found as "pending verification"; guessing a page number or year lets an error enter the final draft with confidence, which is worse than leaving a blank.
- Do not add literature or change arguments — adding entries requires returning to P2/P4; adding evidence at the finalization stage bypasses review and verification.
- Do not choose the format standard for the user — school or journal template > general standard; when there is no basis, state the default and ask the user to confirm, to avoid reworking the whole text under the wrong standard.
- Do not start when the main text is not final — revisions invalidate the entire ledger and waste the work.
- Do not delete "pending verification" entries to make the report look clean — deleting the problem removes the problem but leaves the risk; only mark the handling (delete entry/downgrade to secondary citation/keep and annotate).
- Do not change the author's substantive statements — change only determinable format and inconsistency items; semantic changes go back to P5.

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Sampling instead of full checking | Looking at only the first few entries and saying "format is fine" | Reconciliation 100% passed, content sampling ≥10%, both recorded |
| Guessing to fill gaps | Filling a page number from impression when it is missing | Mark exactly what is missing; "pending verification" must carry the missing item |
| Mixed formats | Mixing GB/T 7714-2015 and APA 7 in one text | Set the single standard first, check item by item, and clear mixed-use count to zero |
| False pass | Signing off without checking figure/table cross-references | Build a figure/table numbering table and check each reference back |
| Version drift | The author changes another version midway through proofreading | Lock the version; rerun if the modification time changes |
| Silent pending verification | Pending verification list not handed downstream and mixed into the main text | Pending items must not enter the main text; list them separately in the handoff slip |

## 8. Handoff

- Upstream: P5 DraftSmith final main text + P6 RedTeam revised version; the format standard is provided by the user, school, or journal.
- Downstream: P8 VenueFit (the last step before submission) or direct delivery to the user; the pending verification list goes to the author.
- Handoff slip required: `from=Proof`, `to=VenueFit/user`; input list (version lock record, standards used); settled conclusions (reconciliation results, sampling pass rate); open questions (pending verification list, each with its missing item); prohibitions (downstream must not cite pending entries or alter verified entries); acceptance criteria (G7: zero dangling citations, 10% format sampling passes).

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |

## 10. Online search (conditionally permitted)

- Online verification of entry **locatability** is allowed: DOI resolution, database/library catalogs, journal website volume/issue/page numbers; record links and access dates for what is found; mark "pending verification + what is missing" for what is not.
- Strictly distinguish "metadata retrieved" from "original read": the former supports only the existence of the entry, not "the content of the quotation is true".
- Do not download copyrighted literature in full or bulk-crawl; for paywalls, record metadata only.
