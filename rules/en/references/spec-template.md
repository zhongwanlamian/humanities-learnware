# Specification Card Template (specification)

> A learnware = model + specification. This template is the skeleton of the "specification".
> Three principles for filling it in: someone who has not read this skill can understand it; it can be **checked** (a quality gate can decide it); it can be revised as failure cases emerge.

## 0. Metadata

| Field | Value |
|---|---|
| Learnware ID | LW-x |
| Name | |
| Version | v0.1 |
| One-line responsibility | Starts with a verb; no more than 30 characters |
| Applicable disciplines | General / Humanities (literature, history, philosophy) / Empirical social sciences / Law and policy |
| Typical duration | |

## 1. Trigger Conditions

- Enable when the user says things like: ...
- Symptom-style descriptions: ...
- When **not** to enable: ...

## 2. Input Contract

| Level | Content | If missing |
|---|---|---|
| Required | | Stop and ask; do not fill in from imagination |
| Preferred | | Use defaults and state the assumptions on the handoff slip |
| Optional | | Ignore |

## 3. Workflow

1. ...
2. ...

3–6 steps, one action per step; each step can be judged right or wrong when done.

## 4. Output Contract

Field names are fixed so downstream consumers can use them directly.

| Field | Meaning | Example |
|---|---|---|
| | | |

## 5. Quality Gate (release conditions)

- [ ] Condition one (decidable)
- [ ] Condition two

Gate fails → this learnware reworks, or the work goes back upstream.

## 6. Boundaries (what this learnware does not do)

- Does not do A — reason
- Does not do B — reason

## 7. Known Failure Modes and Remedies

| Failure mode | Symptom | Remedy |
|---|---|---|
| | | |

## 8. Handoff

- Upstream: ... what it hands over
- Downstream: ... what it needs
- Required handoff-slip fields: see `templates/handoff-slip.md`

## 9. Evolution Log

| Version | Date | What changed | Trigger (which bad case) |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | — |
