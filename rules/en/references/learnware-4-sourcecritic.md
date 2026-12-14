# LW-4 SourceCritic Source Criticism · Reliability Grading and Citation Boundaries

| Field | Value |
|---|---|
| Version | v0.2 |
| One-line responsibility | Judge material reliability and draw the line between what materials can and cannot support |
| Applicable disciplines | General (history, literature, and philosophy emphasize editions and context; empirical social sciences emphasize sources and representativeness) |
| Typical time | 30–60 minutes per batch (varies with material type and scale) |

## 1. Trigger conditions

- The user says: "I used a batch of archives/newspapers/interviews/data", "Can I cite this material?", "How do I judge whether this material is reliable?", "I cannot tell what the material says from what I infer."
- Symptom-based: quoting directly without checking the edition; material representativeness unclear; mixing "the material says" with "I infer"; citations going beyond what the material can support.
- The user asks "Is this batch of materials enough to write a chapter": first produce the grading and gap table; whether it is enough is for the user to decide under §6 — this learnware does not decide on the user's behalf.
- **Do not** activate: when the task is only checking citation format (route to LW-7 Proof); only deciding what method to use to handle materials (route to LW-3).

## 2. Input contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | Material list or files; LW-3's evidence checklist (what standard defines "qualified") | If the evidence checklist is missing, return to LW-3 first; otherwise there is no basis for judgment |
| Preferred | Material source/repository/access method, version information, comparable materials | Missing → mark "source unknown", treat as grade B or below, and add to pending verification |
| Preferred | Asset library/image/video list and versions (for large asset sets, produce an index first; see §11) | If absent, work with existing materials; **unregistered assets must not be used as evidence** |
| Optional | Existing source-criticism results, catalog indexes | Ignore; existing scholarship must be included in cross-verification and must not be accepted at face value |

**Do not treat "I have seen it" as evidence**: every judgment must point back to a specific location in the material.
**Register before judging**: materials not entered in the register are not graded for reliability; oral-recollection materials must be marked "recollection in nature".

## 3. Workflow

0. **Register asset library/image materials** (if any): first produce an index (file/type/count/dimensions/hash/edition/use), then sample visually; distinguish new/final/reference/old/process drafts; **do not treat the asset library as the final cut**, nor concept art as the new version; do not infer new vs. old, and do not decide the version for the user image by image (see §11).
1. **Register**: one row per material — ID, type (archive/newspaper/interview/data/image/object), repository or source, date and method of acquisition, version (original/photocopy/compiled edition/transcription).
2. **Establish the context of production**: write 1–2 sentences — who produced it, when and where, for whom, under what institutional/censorship/style constraints, and what could not possibly be true in it.
3. **Reliability grading**: A directly citable (original or authoritative compiled edition, complete source chain) / B requires cross-verification (transcription, secondary citation, partially missing source) / C background only (single isolated source, unknown source, obvious propaganda or retrospective reconstruction). Give grade + reason for each.
4. **Representativeness check**: what population these materials can represent and why or why not; whose voices are absent from the materials; mechanisms of absence (institutional silence/destruction/selective preservation/survivorship bias).
5. **Separate three layers of statement**: the material's text (quotation + location), the material's intent (what it explicitly says), my inference (what it is based on). List the three layers separately; do not merge them into one sentence.
6. **Draw citation boundaries**: for each key claim, mark "grade + highest supportable conclusion + situations where it must not be used" (e.g., "Grade C cannot be used to prove causation, only as background").

## 4. Output contract

Fields are fixed; a missing field counts as incomplete.

| Field | Meaning | Example |
|---|---|---|
| Material register | 6 fields, one row per item | M03 / newspaper / a newspaper office / 2026-11-20 photocopy / microfilm of original |
| Asset library index | If there is an asset library: file/type/count/dimensions/hash/edition/use/new-old status | 224 files; 217 PNG/4 JPG/2 MP4/1 TXT; `Mengpo.png`, `image node 5–8` |
| Reliability grading | A/B/C + reason per item | M03 = B: photocopy legible but the supplement is missing |
| Context of production | 1–2 sentences per item, including institutional constraints | Official gazette, subject to review, carries no negative coverage |
| Representativeness statement | Can represent / cannot represent + mechanisms of absence | Can represent official statements, cannot represent popular sentiment |
| Material relationship map | Which materials corroborate/contradict/share a source (same base text) | M03 and M07 are same-source, count as one piece of evidence |
| Three-layer statement table | Three columns: text / intent / inference | Text: "..."; intent: proclaim; inference: fiscal strain |
| Citation boundaries | Claim → grade → highest conclusion → not usable for | This claim is grade B; at most "this statement exists"; not usable as causation |
| Citation location list | Which material and page each key claim cites | Chapter 3, Section 2 → M03, 4th edition, page 2 |
| Pending verification list | Items needing version/source/comparison | M07 needs the original issue edition |
| Downgrading suggestions | How to rewrite claims that do not reach A | Change "proves" to "shows that the official made this statement" |

## 5. Quality gate (releases G4)

- [ ] Every key claim can be located in a specific material position (page/archive number/item/interview ID)
- [ ] Every material has an A/B/C grade and reason, with no vague judgments such as "basically reliable"
- [ ] The context of production identifies at least one institutional or situational constraint
- [ ] The representativeness section answers "whose voices are missing, and why"
- [ ] Same-source materials have been identified; the same base text has not been counted as two independent pieces of evidence
- [ ] The three-layer statement table has no merged rows; every row in the inference column has a basis
- [ ] Citation boundaries cover all key claims; "not usable for" states concrete situations
- [ ] Every "not usable for" corresponds to a conclusion this paper actually intends to draw
- [ ] No "pending verification" item enters grade A or a key claim in the main text
- [ ] If there is an asset library: an index has been registered; new/final/reference/old/process versions confirmed; **assets/concept art/old versions are not treated as final-cut frames**; items whose new/old status is unconfirmed are marked "to be confirmed"

If the gate fails → add materials or rewrite the conclusions per §4 "Downgrading suggestions"; if it cannot be downgraded, return to LW-3 to revise the design.

## 6. Boundaries

- Do not fill gaps — if it cannot be found, mark "pending verification"; do not speculate about material content or fabricate page numbers or archive numbers.
- Do not make historical judgments — you may judge version authenticity and source reliability, not historical significance; significance argument belongs to LW-5.
- Do not judge the literary/artistic value of materials — that is a question of interpretation and evaluation, belonging to LW-5; this card only governs usability and boundaries.
- Do not decide for the user whether the materials are enough — only give grades and gaps; the choice belongs to the user and upstream.
- Do not write grade C material as a key claim — grade C is background only; writing it into a key claim in the main text violates the SKILL hard constraints.
- **Do not treat the asset library as the final cut** — assets are settings/process/reference; only final-cut frames are evidence for the final cut; concept art, old versions, and work screenshots must not fill in for the new version.
- **Do not decide asset new/old status for the user** — before "new/old/final/reference/process" is confirmed, mark only "to be confirmed"; do not infer; do not arbitrarily designate `image node 5–8` as the new version.
- **Do not copy large libraries** — for asset libraries, register only paths, lists, samples, and hashes; copy key images into the project only when needed; do not move 1GB-scale material in bulk.

## 7. Known failure modes and remedies

| Failure mode | Manifestation | Remedy |
|---|---|---|
| Not checking the edition | Citing a photocopy/compiled edition without checking collation and edition | Force the edition field in the register; grade B requires cross-verification |
| The material speaks for me | The text records only one fact, yet the conclusion says "the Qing court was no longer able to control..." | Split the three-layer statement; the inference column must state its basis |
| Representativeness illusion | Extrapolating from one memorial to the whole country | Write "can represent/cannot represent" and look for counter-evidence |
| Invisible absence | Listing only groups for whom materials exist | Force the question "whose voices are absent" and the mechanisms of absence |
| Grade inflation | Grading a transcription as A | The grading rationale must state the completeness of the source chain |
| Single-source citation | One piece of material supports a key claim | Mark as isolated source, downgrade, or add triangulation |
| Same-source counted as independent | Counting a transcription and the original publication as two pieces of evidence | Mark same-source in the relationship map and count as one |
| Temporal mismatch | Using later recollection as evidence of a contemporaneous state of mind | Mark "retrospective reconstruction", downgrade, and require contemporaneous materials |
| Mixing asset new/old versions | Treating old concept art/old versions as the new version; treating the asset library as the final cut | Confirm version boundaries first; assets/concept/old versions serve only as intent; do not infer new/old; mark unconfirmed as "to be confirmed" |
| Large-library loss of control | Moving 224 files/1GB in bulk, blindly viewing image by image, or using them directly as evidence | Index first + visual sampling; copy key images; keep the full list as an appendix; do not pre-fill |
| Inferring from an image | Writing "new-version setting" because "Data Office" appears, or "power relations" because "Qin Zijun" appears | State only what is seen; put roles/new-old/version/location into the question list and wait for user confirmation |
| Missing version boundaries | Mixing new/old/final cut/asset library/reference/process drafts | The question list must begin with version boundaries; do not write before confirmation |

## 8. Handoff

- Upstream: LW-3 MethodFit, which delivers the evidence checklist and material specification requirements.
- Downstream: LW-5 DraftSmith (grade A direct quotation, grade B after cross-verification, grade C background only), LW-6 RedTeam (uses citation boundaries to judge overreach).
- Required fields in the handoff slip (field definitions in `orchestration.md` §2):
  - `from`: LW-4; `to`: LW-5
  - Input list: material register, reliability grading, three-layer statement table, citation boundaries (≤5 citable items)
  - Settled conclusions (≤3): grade and highest conclusion for each key claim
  - Open questions: pending verification items + where to verify (which archive/database/who knows)
  - Prohibitions: grade C must not be used as key evidence; inferences must not be written as the material's own words
  - Acceptance criteria: LW-5 can allocate citation methods by grade without looking back
- Save to disk: `handoff-P4-<date>.md`; include the paths of the register and grading table.

## 9. Evolution record

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |
| v0.2 | 2026-12-14 | Added §11 asset libraries and image materials; added asset boundaries to G4; added new/old and asset-library items to failure modes/boundaries | "Jingxin" task field test: 224 files, 1.13GB asset library; user corrected the new-version power relations; new/old status of the old three chairs/Taiji platform/five spaces unconfirmed |

## 10. Online search (conditionally permitted)

- Online verification of **material provenance and metadata** is allowed: archive catalogs, database entries, edition information, author/institution identity; used to fill register fields and judge reliability.
- Record links and access dates in the register notes; "metadata retrieved" does not equal "original seen"; the grading rationale must state the evidence chain clearly.
- Downloading or copying copyrighted/restricted content is prohibited; record only the metadata and location needed for citation.

## 11. Asset libraries and image materials (since 0.13.18)

- **Trigger**: the user provides large amounts of images/videos/character settings/scene nodes/concept art (e.g., "these are all the image assets"), or the asset library is used for a creative statement report. An asset library **is not the final cut**; it is setting/generation/process/reference material.
- **Index first, sample later**: do not blindly view image by image, and do not move 1GB-scale material into the project in bulk. Output an index: file/type/count/dimensions/hash/edition/use/source; visually sample key images; then copy key images into the project, leaving the rest in the list and paths.
- **Version boundaries**: separate new/old/final assets/reference/process drafts/work screenshots; **do not infer new/old before confirmation, and do not arbitrarily designate something like `image node 5–8` as the new version**; when the user says "new version", first ask about the new/old boundary (see LW-0 §13).
- **State only what is seen**: text in images (e.g., "Data Office", "Pending review: 127", "Qin Zijun"), characters, queues, desks/chairs/platforms, colours, filenames; these are **observations**, not conclusions about "new-version setting" or "power relations"; list role correspondences, who reviews/waits/is reviewed, whether the three chairs/Taiji platform are still used, in the question list.
- **Assets ≠ final cut**: "shown in the final cut" in the report must have a final-cut frame/timecode; asset-library images may only be labelled "asset library/new-version setting/preliminary concept/reference" and must not masquerade as final-cut frames; concept art/old versions must not fill in for the new version.
- **Uses of the asset library index**: 3.4 (creative path/assets), Appendix A (list), 4.2/4.6 (key assets/evidence boundaries); the full index goes in the appendix or a separate file; the main text selects only representatives.
- **Prohibited**: treating the asset library as the final cut; treating old concepts as the new version; treating working drafts/screenshots as final; deciding new/old for the user image by image; writing "viewing the image" as "user setting".
