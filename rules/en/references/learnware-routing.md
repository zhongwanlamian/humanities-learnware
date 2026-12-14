# LW-R Router Learnware · Model Probing and Role Assignment

| Field | Value |
|---|---|
| Version | v0.1 |
| One-line responsibility | Probe available models, build the tier mapping, assign roles, and keep an audit trail |
| Applicable disciplines | General |
| Typical duration | 2–5 minutes on first run; 1 minute for rechecks |

## 1. Trigger Conditions

- **First use of this skill in a conversation → run once unconditionally** (even if the project directory already has `routes.local.md`). Before startup completes, no learnware may begin work; step 1 of the startup self-check is this learnware.
- First use after initial installation;
- `routes.local.md` is missing, or its `last_check` is more than 15 days old;
- The user adds or switches models, provider configuration changes, or the machine is migrated;
- `skill_gateway` or a subagent call returns an error (router unavailable).
- **Do not** activate: the route table is within 15 days and this task involves no model assignment (pure reading or pure writing can reuse the table directly).
- Also confirm **web capability**: whether the session has retrieval tools such as `web_search`/`web_fetch`; record this in the route table as well.

## 2. Input Contract

| Level | Content | What to do if missing |
|---|---|---|
| Required | Agent Teams are enabled in the session (team task board available) | If not enabled, this learnware does not start; refuse per the SKILL.md "Prerequisites": "Agent Teams are not enabled; cannot run" |
| Required | Router tools available in the current session (whether `list_subagent_models` and `skill_gateway` exist) | If no tools are available, record "default model only" and run with single-model tiers |
| Preferred | The user's model/cost preferences and whether calling external providers is allowed | Use default tiers and mark "default" in the table |
| Optional | Historical `routes.local.md`, failure records | Ignore; rebuild |

**Do not guess capabilities**: rely only on the model list in the configuration and one live smoke test; mark untested routes "pending live test".

## 3. Workflow

1. **Probe**: If `list_subagent_models` is available, query providers and models in turn, and **record the actual version from the model description** (e.g., `deepseek-account/deepseek-flash` → `DeepSeek-V4.1-Flash`); if the list gives no version, **check official APIs/documentation**, and only fall back to self-report if that fails; if none is available, record `deepseek-account/deepseek-flash` and note "not probed". **Note**: the probing tool may list only the default provider; if `skill_gateway` can still specify other providers, go by the smoke-test result and note "not listed by probe, smoke test passed" in the table.
2. **Tiering**: Group available models into five tiers — reasoning / generation / extraction / verification / adversarial (based on model names and configuration descriptions; mark uncertain ones "pending live test").
3. **Smoke test**: Run one minimal task through `skill_gateway` (for example, ask an installed skill to report only its name) to confirm the route actually runs; on failure, record "unavailable + reason".
4. **Persist**: Write `routes.local.md` (in the user's project directory, not the skill directory), covering probe date, route list, tier mapping, smoke-test results, confidence, and validity.
5. **Assign**: Invoke according to the SKILL.md route table; prefix the result with `route=provider/model`. **If the target route is an overseas model** (OpenAI, Anthropic, Google, Meta, Mistral, or other non-Chinese providers), switch the task and the report to English — East Coast American English: direct statements, active voice, short sentences, minimal ornamentation, avoiding Chinglish and pleasantries. **Output from an overseas model must also go through one round of scholarly translation before it is returned** (keep proper nouns and academic terms in their original English, with the standard Chinese rendering in parentheses; see SKILL.md hard constraint 10).
6. **Expiry**: If `last_check` is more than 15 days old → rerun steps 1–3; if a model in the table returns "does not exist / no permission", immediately mark it unavailable and fall back, and trigger an error report at the same time.

## 4. Output Contract

| Field | Meaning | Example |
|---|---|---|
| Probe date | Time of this check | 2026-12-11 |
| Probing tool | Which tool was used | `list_subagent_models` |
| Actual model version | Version of each bound route (or "pending verification") and its source | `deepseek-flash → DeepSeek-V4.1-Flash` (model list); `qwen4-max → pending verification (not reported in the list)` |
| Available routes | provider/model list | `qianwen/qwen4-max`, `qianwen/glm-5.4` |
| Tier mapping | Five tiers → specific routes | Adversarial tier: `qianwen/glm-5.4` |
| Same-source annotation | Which two tiers point to the same model, what the evidence is, and what the alternative isolation is (all three required) | `Reasoning tier = extraction tier: qwen4-max (evidence: smoke-test self-report); isolation now rests on "handoff slip only"` |
| Smoke-test result | Pass / fail + reason | Passed (kimi reported the skill name) |
| Confidence | Configuration declaration / live test | Live test |
| Valid until | last_check + 15 days | 2026-12-26 |
| Running declaration | First line of the first answer: learnware + model (route + version) + web/translation + language | [Running declaration] Learnware: LW-0, LW-1; Model: qianwen/qwen4-max (Qwen4-Max); Web access: No; Language: Chinese |
| Web capability | Yes/no + tool names | Yes (web_search/web_fetch) |

## 5. Quality Gate

- [ ] The route table is non-empty and contains at least one available route
- [ ] All five role tiers are bound, or explicitly marked "fall back to default"
- [ ] `last_check` is within 15 days
- [ ] The smoke test has a result (pass, or failure reason)
- [ ] **The actual model version of every bound route has been verified and recorded** (model-list description first → official documentation check → self-report marked "pending verification")
- [ ] Compared with the last record, any version change has triggered a rerun of the smoke test and is documented
- [ ] Where two tiers point to the same model, "same-source" is marked, with the basis for the judgement and the alternative isolation stated
- [ ] "Different tier names" has not been treated as "different models"
- [ ] "Present in the configuration" has not been written as "verified working"
- [ ] The route table has been persisted as a file so it can be read directly next time
- [ ] The route table records web capability (yes/no + tool names), and retrieval-type tasks are arranged accordingly
- [ ] The first line of the answer contains the "Running declaration": learnware (function) + model and version + web/translation + language

## 6. Boundaries

- Do not install, enable, or configure any provider — that requires user authorization and keys;
- Do not infer capabilities from model names; tier only by the list and smoke-test results;
- Do not treat a routing failure as a skill content error: a routing failure produces an error report; only content failures revise the specification;
- Do not write keys, tokens, or accounts into the route table.

## 7. Known Failure Modes and Remedies

| Failure mode | Symptom | Remedy |
|---|---|---|
| Stale route table | Calling a retired model | 15-day recheck + mark unavailable on failure |
| Capability mismatch | A reasoning model used in the extraction tier, slow and expensive | Align tiers with model character; verify by smoke test |
| Silent fallback | Switching to the default model after a failure without reporting it | Annotate the result with route and fallback reason |
| Record not persisted | Re-probing every time | Force writing `routes.local.md` |
| Perfunctory smoke test | Only checking configuration without a real run | The smoke test must make a real call |
| Incomplete probing | The tool reports only the default provider, so other models are assumed absent | Use `skill_gateway` smoke tests as a fallback; mark "not listed by probe / smoke test passed" in the table |
| Missing declaration | The answer goes straight into the main text, and the user does not know which learnwares/models were used | Force a "Running declaration" on the first line; the merged draft lists all roles and model versions |
| Version drift | The route name stays the same while the underlying model is upgraded, yet old smoke-test conclusions are reused | Record actual versions at every recheck; on version change, rerun the smoke test and update the route table |
| Same-source tiering | Two tiers are actually the same model, so writer and reviewer are same-source, yet isolation is still claimed to come from switching models | Mark "same-source" + evidence + alternative isolation in the route table; use a cross-source route for the adversarial tier, or enforce "main text only" |
| Skipping the router | The first use in a session starts writing or dispatching roles without starting the router | Enforce as step 1 of the startup self-check; do not run Dock or dispatch before the route table is persisted |
| Register mismatch | Chinese prompts or Chinglish used with an overseas model | Rewrite the task in English East Coast written style and recheck the self-check/report language |

## 8. Handoff

- Upstream: installation process / user / session configuration changes.
- Downstream: assignment to all learnwares.
- Required handoff slip fields (field definitions in `orchestration.md` §2):
  - `from`: LW-R; `to`: target learnware
  - Input list: route table path, routes bound in this round, material paths
  - Settled conclusions (≤3): the tier for this role, smoke-test result, validity period
  - Open questions: untested routes, a provider suspected unavailable
  - Prohibitions: do not run the adversarial tier on smoke-untested routes; do not write keys/tokens into the table
  - Acceptance criteria: results are annotated with route; failures have a fallback reason or error report
- Persist: write `routes.local.md` into the user's project directory.

## 9. Evolution Log

| Version | Date | What changed | Trigger |
|---|---|---|---|
| v0.1 | 2026-12-11 | Initial version | The user asked that the first installation read the route table, that updates be checked every 15 days, and that routing be merged into this skill |
| v0.2 | 2026-12-13 | Added "same-source annotation" to the output contract (three elements: which two tiers / evidence / alternative isolation); added two quality-gate items; added "same-source tiering" to failure modes | Report 2026-12-12: a request for `qwen-flash` actually returned `qwen4-max`, exposing that "different tier names ≠ different models", while the old table had no way to record same-source |
