# Handoff Slip

> The **only channel** between learnwares. Persist as `handoff-<stage>-<YYYYMMDD>.md`.
> Anything not written under "Settled conclusions" must not be used as fact by downstream.

## Basic Fields

```
from / to: LW-x (learnware name) → LW-y (learnware name)
Input list: which materials and which conclusions were used (≤5 items, citable)
Settled conclusions: ≤3 items that downstream may cite directly
Open questions: list each one + who / in which learnware it will be resolved
Material-gap disclosure: what material is missing, which claim it affects, the consequence of not filling the gap (write "none" even if there is no gap)
Prohibitions: what downstream must not do
Acceptance criteria: what counts as done downstream
```

> **Material-gap disclosure is required** (SKILL.md hard constraint 14): any material still missing after review must be stated here and reported to the user as is; leaving it blank or writing "none" when material is actually missing counts as an incomplete handoff.

## Example

```
from / to: LW-2 LitMap → LW-3 MethodFit
Input list:
  1. Literature matrix (23 entries; see literature-matrix-20261211.md)
  2. 3 search strings, covering 2019–2026
Settled conclusions:
  1. The gap is a "method gap": existing studies mostly use cross-sectional data and lack longitudinal designs
  2. The core debate is "whether the effect is caused by selection or by institutions"; both sides have empirical evidence
  3. Only 2 public datasets are available, and both lack the key variable X
Open questions:
  1. Can variable X be replaced by a proxy indicator? → Resolve in LW-3 method alignment
  2. Is there grey literature that was not retrieved? → Return to LW-2 for another round
Prohibitions:
  - Do not write "correlation" as "causation"
  - Do not introduce citations outside the literature matrix
Acceptance criteria:
  - The design table is aligned across all six layers; the strongest counterexample is written into the limitations
```

## Self-Check

- [ ] Every settled conclusion can be cited (has a source)
- [ ] Every open question has an assigned resolver
- [ ] Prohibitions are specific to "what action is forbidden", not attitudes
