# First-Install Self-Check and Update Check

> This skill does not run in the background. "Automatic" means: **perform one check each time this skill is loaded or used**, and recheck if more than 15 days have passed.
> If you need scheduled reminders outside the conversation, create a separate scheduled task (see §6).

## 1. When to Run

- First task after initial installation (mandatory);
- `last_check` or `last_update_check` in `routes.local.md` is more than **15 days** old;
- Model/provider change, machine migration, or a VERSION change;
- The user says "self-check", "check for updates", or "the routing is wrong".

## 2. First Installation (three steps, about 3 minutes)

1. **Read the version**: open `VERSION` and note the version number and source path.
2. **Run routing**: follow `references/learnware-routing.md` to probe models, **verify actual model versions**, assign tiers, and smoke-test; write `routes.local.md` to the user's project directory; also record web capability (`web_access: yes/no` + tool names).
3. **Smoke failure → report immediately**: if any step fails, generate a report per `templates/error-report.md`; do not continue silently.

When done, write both dates, `last_check` and `last_update_check`, at the top of `routes.local.md`.

## 3. 15-Day Update Check

Criterion: `last_update_check` is more than 15 days old.

Steps:

1. Read the local `VERSION`;
2. Read the update-source version: by default `<workspace>\humanities-learnware\VERSION` (the local primary copy; `<workspace>` is a placeholder for the user's local workspace root); the user may specify another path or repository;
3. Compare:
   - Source version is newer → report the version difference + sync command (`Copy-Item -Recurse -Force`), and refresh `last_update_check` after syncing;
   - Same or source unavailable → refresh only `last_update_check` and record "no update found / source unavailable";
4. Write the update-check result back to `routes.local.md`.

**Do not** claim that an automatic download update has been completed: this skill can only compare versions and prompt for synchronization.

## 4. Report Errors First

In the following four cases, issue a report per `templates/error-report.md` first, then discuss fixing:

1. The first self-check or smoke test fails;
2. A learnware quality gate cannot be decided (not "failed" but "undecidable");
3. Routing is unavailable (model does not exist, no permission, gateway error);
4. The user reports an abnormal result.

Save the report as `error-report-YYYYMMDD-HHMM.md` in the user's project directory, and paste its content back into the conversation or send it to the maintainer.

**Report language**: if the route is an overseas model (OpenAI, Anthropic, Google, Meta, Mistral, etc.) → use English, East Coast American English (direct, active voice, short sentences, no ornate phrasing); domestic routes → Chinese. Keep model names and error text verbatim.

## 5. `routes.local.md` Header Format

```yaml
skill: humanities-learnware
skill_version: 0.13.2
last_check: 2026-12-11
last_update_check: 2026-12-11
update_source: <workspace>\humanities-learnware  # <workspace> = placeholder for the user's local workspace root
web_access: yes   # whether the session provides web retrieval tools
agent_teams: yes  # whether the session has Agent Teams enabled (team task board available); if not enabled, do not start this skill
model_versions:   # actual model versions (model list first; then official docs; if neither, self-report and mark pending verification)
  deepseek-account/deepseek-flash: DeepSeek-V4.1-Flash
  qianwen/qwen4-max: pending verification
```

## 6. True Scheduling (Optional)

If you want periodic reminders outside the conversation, you can create a DSH scheduled task that delivers a self-check prompt every 15 days; the task only sends the reminder, and the actual check still follows this file.

## 7. Quality Gate

- [ ] `last_check` has a value and is no more than 15 days old
- [ ] The smoke test has a result
- [ ] The update check has a conclusion (new version available / no update / source unavailable)
- [ ] If a problem occurred, a report file path exists
- [ ] "Prompt to sync" has not been described as "auto-updated"
- [ ] The route table records web capability (yes/no + tool names)
- [ ] The route table records `agent_teams` (yes/no); if no, this skill should not start in this session
- [ ] The route table records the actual model version of each bound route (or "pending verification" and the reason)
- [ ] Version compared with the last record: if changed, the smoke test has been rerun
