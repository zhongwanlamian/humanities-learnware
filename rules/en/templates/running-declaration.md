# Running Declaration Template (mandatory, first line of every answer)

> Rules: see SKILL.md hard constraint 12: the first line of the answer must report the functions invoked (learnwares), the model, and the **skill version**; do not begin with the body text.

> **Brevity requests do not exempt it**: even if the user asks for "only one sentence" or "nothing else", the running declaration must still be on the first line; the declaration does not count as body text.
>
> Fixed single line; do not spread the declaration across multiple paragraphs of commentary.

## Standard format

```
[Running declaration] Learnware: <LW-x name, LW-y name…> | Model: <provider/model (actual version; mark pending verification if unverified)> | skill: humanities-learnware <version> (<release date>) | Web access: <yes/no> | Translation: <yes/no (overseas model)> | Language: <Chinese/English>
```

## Examples

Single learnware:
```
[Running declaration] Learnware: LW-6 RedTeam | Model: qianwen/glm-5.4 (GLM-5.4) | skill: humanities-learnware 0.13.12 (2026-12-13) | Web access: no | Translation: none | Language: Chinese
```

Multiple learnwares (combined draft):
```
[Running declaration] Learnware: LW-0 Dock, LW-1 Question, LW-2 LitMap | Model: qianwen/qwen4-max (Qwen4-Max), qianwen/kimi-k3.1-pro (Kimi K3.1 Pro) | skill: humanities-learnware 0.13.12 (2026-12-13) | Web access: yes (web_search) | Translation: none | Language: Chinese
```

No learnware invoked (conceptual Q&A only):
```
[Running declaration] Learnware: none (conceptual Q&A) | Model: none | skill: humanities-learnware 0.13.12 (2026-12-13) | Web access: no | Translation: none | Language: Chinese
```

## Where to get the version number and date

- Version number: read the first line of `VERSION`; date: read the second line (the version release date, not today).
- If the version number or date cannot be read, write `version pending verification`; do not fill it in from memory.
- After the skill is updated mid-session, use the new version number **from the next answer onward**; do not retroactively revise answers already given under the old version.

## Checklist

- [ ] First line is the running declaration; the body follows
- [ ] All learnware IDs and names present (list every role in a combined draft)
- [ ] Write the model route and give the actual version (mark "pending verification" if unverified)
- [ ] **Skill version number and release date present**, taken from the `VERSION` file
- [ ] Web access, academic translation, and language are all explicit
