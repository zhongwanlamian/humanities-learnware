# LW-2 LitMap Literature Mapping · Search, Matrix, Debate Map, and Gap

| Field | Value |
|---|---|
| Version | v0.1 |
| One-line responsibility | Use search and a matrix to cluster the literature into debates and locate a defensible gap |
| Applicable disciplines | General (humanities emphasize editions and interpretive disputes; empirical social science emphasizes methodological and evidential disputes) |
| Typical time | 60–120 minutes per round (including search, matrix, and map) |

## 1. Trigger conditions

- The user says: "help me write a review", "find research gaps", "is there still room for novelty in this topic", "my advisor says the literature is insufficient."
- Symptom-based: the review is a chronological ledger; it lists works without debating them; gaps rest on "little research exists, further study is needed"; heavy reliance on second-hand citations; the literature does not connect to this question.
- If the user says "see whether there is still a gap in this direction": ask for the question statement first; without one, go to LW-1; no mapping without a target.
- **Not triggered**: the user only needs to verify the exact source of a citation (go to LW-7 Proof); or only a single work is to be read (read it directly; no mapping).

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | Question statement + search anchors (core concepts, key authors, names of debates) delivered by LW-1; disciplinary branch | Without a question statement, return to LW-1; no mapping without a target |
| Preferred | Database access (CNKI, Web of Science, JSTOR, Google Scholar), language coverage, year bounds, list of core journals or works | No access → use public search and state the coverage ceiling in the handoff slip (e.g., "Chinese only, after 2010") |
| Optional | Advisor's required-reading list, existing key literature | Ignore; required readings must enter the matrix and must not be omitted |

**Do not treat "I have read a lot" as input**: only entries with a source and a search record count.
**Search records precede reading**: reading without recorded search strings and hit counts is only a personal impression, not mapping.

## 3. Workflow

1. **Write search strings**: break the anchors into concept blocks (A AND B); list 2–3 synonyms/variant spellings per concept; run Chinese-language and foreign-language databases separately; for each string record database + search string + execution date + hit count.
2. **Three-stage screening**: title/abstract screen → full-text skim screen → citation tracking (backward references + forward citations); record how many remain at each stage, with exclusion reasons classified as "off-topic / unusable method / duplicate / inaccessible."
3. **Build the literature matrix**: one row per work, fixed columns: author-year, question, case or corpus, method, core claim, answer to this paper's question, limitations. 10–30 rows; if over 30 rows, split into batches rather than compressing columns.
4. **Cluster into debates**: cluster by whether claims oppose each other, forming 3–5 positions (not themes); for each position write: representative works, core claim, strongest evidence, and who refutes it and how.
5. **Label the gap type**: choose one of four + evidence — blank (no one has studied this question/object), contradiction (two camps conflict and both hold up), methodological shortfall (existing methods cannot answer), context transfer (the conclusion is validated only in its original context). Mark each gap's strength as strong/medium/weak.
6. **Write a review skeleton organized by debate**: each section title is framed as "around a particular debate"; within a section the order is "claim — refutation — shared untested premise — this paper's entry point"; time information is reduced to inline parentheticals.

## 4. Output contract

Fields are fixed; a missing field means the work is incomplete.

| Field | Meaning | Example |
|---|---|---|
| Search string list | Database + search string + date + hit count; reproducible | CNKI: (A OR A') AND (B), 37 records, 2026-12-11 |
| Screening log | How many remain at each of the three stages + exclusion-reason categories | 137 → 41 → 18 |
| Literature matrix | Fixed 7 columns, 10–30 rows | See §3 step 3 |
| Debate map | 3–5 positions, each with representative works / claim / evidence / refutation | Position 1: X was spontaneous; Position 2: X was organized mobilization |
| Gap statement | 200 characters, usable directly in the paper; includes gap type + strength | "Blank: no comparative study yet takes a certain type of newspaper as its object..." (strong) |
| Review skeleton | 4–6 sections arranged by debate; each section states the question it answers | Section 1: Where the debate lies |
| Coverage statement | Databases, languages, years, uncovered areas | "Only two Chinese and two foreign databases; Japanese-language literature not covered" |
| Required-reading coverage | Whether all required readings given by the advisor/journal are in the matrix | 12 required readings, 12 entered |
| Item-by-item locator index | Matrix row number ↔ original page numbers, for LW-5 to locate citations | Row 7 → Author X 2019:88–90 |
| Pending-verification list | Second-hand citations, items without the original text, items that cannot be confirmed | Author X 2018, cited in Author Y 2003, pending verification |

## 5. Quality gate (releases G2)

- [ ] Search strings are reproducible: someone copying the same string into the same database on the same date gets the same batch of works
- [ ] Matrix has ≥10 rows, and every row's "answer to this paper's question" column is non-empty
- [ ] For every work in the matrix, the abstract and conclusion have been read; items not read in full are marked "abstract only"
- [ ] At least 3 positions in the debate, each with ≥2 representative works
- [ ] The gap statement can be located to specific matrix rows and specific sentences/page numbers
- [ ] The review skeleton is organized by debate and has no "chronological listing" sections
- [ ] Every citation has a verifiable source; second-hand citations are marked "cited in"; items without the original are marked "pending verification" and do not enter the main text
- [ ] Required readings are 100% entered in the matrix, none omitted

Gate not passed → expand the search (different synonyms, more databases, wider years) or narrow the question (return to LW-1).

## 6. Boundaries

- Does not fill in missing literature — if it cannot be found, write "pending verification"; fabricating entries or inventing volume/issue/page numbers from memory is forbidden.
- Does not read full texts thoroughly for the user — the extraction tier takes only verifiable information; items needing close reading are marked "pending user confirmation"; do not pretend to have read them.
- Does not produce the review body — only the skeleton and material list; writing the full text belongs to LW-5.
- Does not promise "this is all the literature" — every search has a coverage ceiling, which must be stated in writing.
- Does not judge for the user "whether my research is novel" — only provides gaps and interlocutors; novelty judgment belongs to peer review and LW-6.

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Chronological review ledger | Writing "in year X, so-and-so proposed..." by year | Force reorganization by debate; reduce time to parentheticals |
| Gap by gut feeling | "Little research exists", "needs further study" | The gap must fall into one of the four types + have a matrix location |
| Padding the matrix | Enough rows, but "answer to this paper's question" is empty | Delete rows where that column is empty; they do not count toward ≥10 |
| Irreproducible search | Writing only "searched CNKI" | The triad: search string + date + hit count |
| Position written as theme | Treating "media studies" as a position | A position must make clear "who refutes whom, and what the dispute is about" |
| Second-hand citation treated as original | Citing a view without having seen the source | Mark "cited in" and add to the pending-verification list |
| Synonym misses | Searching one translation only and missing another rendering | List 2–3 synonyms/variant spellings per concept before running |
| No version awareness in the matrix | Mixing page numbers from different versions of the same work | Mark the version (edition/translation) in the matrix; cite consistently |

## 8. Handoff

- Upstream: LW-1 Question, which delivers the question statement, concept definitions, search anchors, and gaps to be verified.
- Downstream: LW-3 MethodFit (gap type determines method choice), LW-5 DraftSmith (review skeleton), and backfill to LW-1 (whether the gap holds).
- Required fields in the handoff slip (field definitions in `orchestration.md` §2):
  - `from`: LW-2; `to`: LW-3 or LW-5
  - Input list: search string list, literature matrix, debate map (≤5 citable conclusions)
  - Settled conclusions (≤3): gap statement, gap type and strength
  - Open questions: which gap's evidence is weak; which works are inaccessible (who knows the answer)
  - Prohibitions: do not cite pending-verification items; do not rewrite the gap statement
  - Acceptance criteria: LW-3 can choose methods from the gap type; LW-5 can draft directly from the skeleton
- Save to disk: `handoff-P2-<date>.md`; include the matrix file path.

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |

## 10. Online search (conditionally permitted)

- Supplementary web search is allowed: synonyms/English equivalents of keywords, author and journal identification, the state of research and debate leads, open-access metadata; when database access is unavailable, use web search to fill coverage and state the coverage ceiling.
- Keep records per the "Web Search Log" section of `templates/search-log.md`: tool, search string, date, hits, link, reasons for accepting/rejecting; add a "source type (database / web search / user-provided)" field to the search string list.
- Prohibited: treating search snippets or second-hand summaries as the original read; fabricating entries or volume/issue/page numbers from search results; claiming "the literature has been exhausted."
