# Automated Sync to GitHub / 自动同步到 GitHub

How updates to the Chinese working skill are published to this repository. 本机中文工作版 skill 更新后如何同步发布到本 GitHub 仓库。

## Policy / 策略

- **Tool mirror**: `tools/` in the working skill is mirrored to `tools/hlw/` in the repository; `rules/` mirrors SKILL/references/templates (39 files).
- **Rule base is Chinese**: `rules/` is a mirror of the working rule base (SKILL.md, references/, templates/; 39 files); the sync script copies changed rule files mechanically. No translation step.
- **Two-phase publish (2-hour rollback window)**: an update is first **staged locally** (commit + release bundle + state `pending`); it is pushed to GitHub only after **2 hours** if the source and artifacts are unchanged. If you roll back or change the source/artifacts within the window, the upload is **cancelled** and nothing is pushed. 更新先暂存；满 2 小时且源与产物未变才推送；2 小时内回滚或改动则取消上传。
- **Manual content / release notes** are AI-assisted updates done before staging (when a new version adds rules); the script copies them and refreshes checksums. **README and release notes are bilingual with Chinese first, English second** (from v0.14.21 onward).
- **Entry rule (0.13.21)**: every conversation first enters via `skill_gateway` → LW-0 for task allocation; the LW-0 model is selected by the user in the DSH input-box model selector (`entry_model`); non-base models are called via gateway; each LW-R self-check smoke-tests all potentially callable models.
- **Manual policy: major releases only, bilingual, frozen on non-major updates.** The user manual is versioned by major.minor (v0.14) and exists in Chinese and English: PDFs sit at the repository root (first-level listing) as `USER-MANUAL-zh-v0.14.pdf` / `USER-MANUAL-en-v0.14.pdf`; DOCX copies are in `docs/`. It is revised only on major releases (0.14 → 0.15) or when the user explicitly asks; **non-major updates never modify the manual** — the sync script detects an existing root manual for the same major.minor, reuses it, ignores changed files in `分发` (prints `NON_MAJOR_MANUAL_IGNORED`), and does not include manual hashes in the artifact fingerprint. Release assets include both languages (PDF + DOCX).
- Remote: `https://github.com/zhongwanlamian/humanities-learnware.git`; credentials via Git Credential Manager (HTTPS); push retries built in (GitHub connectivity can be flaky).

## Pipeline / 流程

```
D:\DS专用工作区\humanities-learnware        (source of truth, Chinese)
        │  version bumped, rules/doc updated, artifacts rebuilt in 分发\
        ▼
tools\sync-to-github.ps1                     (stage: mirror rules + docs + release bundle + commit)
  • rules/ ← source SKILL.md, references/, templates/   (Chinese; stale files removed)
  • VERSION / CHANGELOG / manual / release notes → repo docs
  • version strings in README/docs updated; release-vX + SHA256SUMS refreshed
  • git add/commit; state .sync-state.json = pending, publish_after = now + 2h
        │
        │  2h window (rollback/change cancels; checked immediately)
        ▼
tools\sync-to-github.ps1 -Push -Tag          (publish: fingerprint unchanged → push main + tag)
        │  optional: GITHUB_TOKEN + -RepoSlug → create GitHub Release + upload assets
        ▼
GitHub repository + Releases
```

State file: `D:\DS专用工作区\github\.sync-state.json` (outside the repository): `version`, `source_fingerprint` (VERSION/CHANGELOG/使用说明书/SKILL/references/templates hashes), `artifacts_fingerprint` (installer/zip/manual hashes), `staged_at`, `publish_after`, `status` (`pending` / `published` / `cancelled`).

## Commands / 命令

```powershell
cd D:\DS专用工作区\github\humanities-learnware

# 1) Stage: mirror rules/docs, refresh release bundle, commit locally, start 2h window (no push)
pwsh -ExecutionPolicy Bypass -File tools\sync-to-github.ps1

# 2) After the window (source unchanged): publish + tag
pwsh -ExecutionPolicy Bypass -File tools\sync-to-github.ps1 -Push -Tag

# 3) Publish immediately (skip window; manual override)
pwsh -ExecutionPolicy Bypass -File tools\sync-to-github.ps1 -Force -Tag

# 4) Publish + create GitHub Release with all assets (needs token + slug)
$env:GITHUB_TOKEN = '<fine-grained PAT: Contents Read and write>'
pwsh -ExecutionPolicy Bypass -File tools\sync-to-github.ps1 -Push -Tag -RepoSlug zhongwanlamian/humanities-learnware
```

`-AcceptTranslations` is deprecated and ignored (rule base is Chinese; kept only for compatibility with older commands).
`-DryRun` checks artifacts and prints what would happen without writing.

### Exit codes / 退出码

| Code | Meaning |
|---|---|
| 0 | ok (staged or published) |
| 3 | build artifacts missing in `分发\` |
| 4 | push skipped (no remote) |
| 5 | push/tag failed after retries |
| 6 | not due yet (inside the 2h window; prints remaining time) |
| 7 | rollback/change detected → pending upload cancelled |
| 8 | nothing staged for publishing (`-Push` without a pending state) |

## Rollback / 回滚

Revert the source within the 2h window (restore previous VERSION/rules, or edit back). The next `-Push` (or hourly check) reports `ROLLBACK_OR_CHANGE_DETECTED` (exit 7), marks the state `cancelled`, and pushes nothing. Optionally discard the local staged commit with `git reset --hard origin/main`.

## Fully automatic / 全自动

A DSH scheduled task runs **every hour at :00**:

1. read `.sync-state.json`:
   - `pending` + before `publish_after` → report remaining time; do nothing;
   - `pending` + window reached → run `-Push -Tag`; exit 0 → report commit/tag/push (and Release if `GITHUB_TOKEN` + `-RepoSlug`); exit 6 → not due; exit 7 → cancel reported; exit 5 → network retry later;
2. no pending state: compare source `VERSION` with repo `VERSION` and `git status`:
   - equal and clean → report "up to date";
   - source changed → update release notes / README version; rebuild `分发\` artifacts (installer/zip; manual only for a major release or user request); then run the script **without `-Push`** to stage; report `STAGED` + `publish_after`;
3. rollback within the window cancels the upload; do not use `-Force` unless the user explicitly asks to publish immediately.

## Setup notes / 配置记录

- Remote `origin` = `https://github.com/zhongwanlamian/humanities-learnware.git`; HTTPS credentials stored by Git Credential Manager (`manager`), non-interactive push verified.
- Repository object format is **SHA-256** (matching the GitHub repository); local repo was re-initialised as SHA-256 on top of the remote history.
- Optional manual pub: upload `github\release-vX\` assets to a GitHub Release using `RELEASE-NOTES-vX.md` and `PUBLISH-GUIDE.md`.

## Troubleshooting / 排错

| Symptom | Fix |
|---|---|
| `NOT_DUE` (exit 6) | Wait until `publish_after`; do not force unless intended. |
| `ROLLBACK_OR_CHANGE_DETECTED` (exit 7) | Source/artifacts changed since staging; upload cancelled. Re-stage when ready. |
| `NO_PENDING_STAGE` (exit 8) | Run without `-Push` first (stage), or `-Force` to publish now. |
| `PUSH_SKIPPED` (exit 4) | No remote: `git remote add origin <url>` or pass `-RepoUrl`. |
| `PUSH_FAILED` (exit 5) | Retry; check network/credentials (`git push` manually to see the prompt). |
| `MISSING_ARTIFACTS` (exit 3) | Rebuild installer/zip/manual in `分发\` first. |
| Non-fast-forward | `git pull --rebase origin main`, then push. |
| Release API 401/403 | Check PAT scope (`Contents: Read and write`) and `-RepoSlug`. |

## Security / 安全

- Never commit tokens or private keys.
- `rules/` is intentionally public (Chinese rule base, same as the working skill). The working skill's installer/portable zip are attached to Releases under LGPL-3.0.
