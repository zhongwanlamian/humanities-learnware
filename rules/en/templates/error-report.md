# Error Report

> Purpose: when a problem occurs during distribution testing or daily use, generate a report with this template and send it back to the maintainer as the basis for a fix.
> Principle: **reproducible, locatable, redact first**. Do not just write "it doesn't work well".

## 1. When to Issue a Report

- First self-check / smoke test fails;
- A learnware quality gate is "undecidable" (not "failed" but impossible to judge);
- Routing is unavailable (model does not exist, no permission, gateway error, silent fallback);
- The user reports an abnormal result (e.g., wrong citation, conclusion exceeding its support, missing output field).

## 2. Saving and Returning the Report

1. File name: `error-report-YYYYMMDD-HHMM.md`, placed in the user's project directory;
2. Paste the content back into the conversation, or send it as agreed with the distributor (email / repository issue);
3. If unpublished materials are involved, redact before sending.
4. **Language**: if the problem occurs on an overseas model route (OpenAI, Anthropic, Google, Meta, Mistral, etc.), write the body in English, East Coast American English: direct, active voice, short sentences, no ornate phrasing; keep model names and error text verbatim.

## 3. Template

```markdown
---
report_version: 1
skill: humanities-learnware
skill_version:
date:
severity: blocker | major | minor
learnware: LW-0 ~ LW-8 / LW-R / global
gate: G0 ~ G8 / none
route: provider/model (write none if unassigned)
tool: skill_gateway / subagent / none
os: Windows 10/11
---

## Symptom
State what happened in one sentence (do not write "it feels wrong").

## Steps to Reproduce
1. What was input (paste the redacted original text or file path)
2. Which learnware and which specification card were invoked
3. Expected output vs. actual output (paste the key excerpt of each)

## Impact
- Is it blocking (completely unusable) or bypassable?
- Which learnwares/stages are affected?

## What Was Tried
Which alternatives were tried, and what happened.

## Related Files
Paths to the project directory, handoff slip, shot list, etc. (do not paste full texts).

## Suggested Fix (Optional)
Whether you think the problem lies in the specification, the gate, or the router.
```

## 4. Redaction Rules

- Remove unpublished archives, verbatim interview material, and personal information; use `[REDACTED]` as a placeholder;
- Do not write API keys, tokens, or accounts;
- For work materials, give only timecodes and content descriptions; do not attach original screenshots;
- Keep model names, version numbers, and error text (these are required for the fix).

## 5. Maintainer Fix Loop

1. **Locate**: use the `learnware` and `gate` fields to find the corresponding specification card;
2. **Reproduce**: run the minimal task from the report once;
3. **Revise the specification**: edit the corresponding card under `references/` (do not stack ad-hoc prompts), adding a quality gate or failure mode where needed;
4. **Bump the version**: `VERSION` +0.0.1, and add one line to `CHANGELOG.md` (what changed, the date of the triggering report);
5. **Report back**: tell the reporter what was fixed and which learnwares are affected, and ask them to retest;
6. **Archive**: keep the report and fix record on file as a bad case for the next retrospective.

## 6. Report Quality Gate

- [ ] Has a version number and route
- [ ] Has minimal reproduction steps
- [ ] Expected/actual comparison
- [ ] Redacted
- [ ] Can be traced to a specific learnware or gate (write "global" if not)
