# Automated Sync to GitHub / 自动同步到 GitHub

This document explains how updates to the Chinese working skill are published to this repository automatically (or with one command). 本文说明：本机中文工作版 skill 更新后，如何自动（或一条命令）同步发布到本 GitHub 仓库。

## Architecture / 流程

```
D:\DS专用工作区\humanities-learnware        (source of truth, Chinese)
        │
        │ 1. update rules / manual content (AI-assisted in DSH)
        ▼
translate changed rule files → rules/en/      (English, no CJK)
        │ 2. build artifacts: 分发\hl-skill-setup-vX.exe, humanities-learnware-vX.zip, manual pdf/docx
        ▼
tools\sync-to-github.ps1                     (mechanical sync)
  • compare rules/en/manifest.json against source rule hashes → list files needing translation (exit 2)
  • check artifacts exist (exit 3)
  • copy VERSION / CHANGELOG / manual / release notes; bump version strings in docs
  • rebuild github\release-vX\ + SHA256SUMS.txt; archive old release folder
  • git add / commit
  • git push (with -Push); optional tag; optional GitHub Release via REST API (GITHUB_TOKEN + -RepoSlug)
        ▼
GitHub repository + Releases
```

- **English rule base**: the repository only publishes the English translation (`rules/en/`); the working skill remains Chinese and is distributed through Releases.
- **Translation is AI-assisted**: when source rule files change, a DSH agent translates the changed files (same structure, zero CJK, same filenames via the template map), then the manifest is re-baselined with `-AcceptTranslations`.
- **Manual / release notes**: the user manual (`docs/USER-MANUAL-vX.pdf`) and the release notes are AI-assisted content updates; the script copies them and refreshes checksums.

## One-time setup / 一次性配置

### 1. Create a GitHub repository

Create an empty repository (e.g. `humanities-learnware`) on GitHub. Do **not** initialize it with a README if you want a simple first push (or `git pull --rebase` first if it has one).

### 2. Add the remote

```powershell
cd D:\DS专用工作区\github\humanities-learnware
git remote add origin https://github.com/<you>/<repo>.git
```

Or with SSH:

```powershell
git remote add origin git@github.com:<you>/<repo>.git
```

### 3. Configure credentials (non-interactive push)

**Option A — HTTPS + Git Credential Manager (already installed, 2.9.1)**

```powershell
git config --global credential.helper manager
git push -u origin main      # first time: browser login; token is stored in Windows Credential Manager
```

After this, `git push` works without prompts. A Personal Access Token (PAT) is asked for as the password; classic PAT scope `repo`, or fine-grained `Contents: Read and write`.

**Option B — SSH key (recommended for headless/automated use)**

```powershell
ssh-keygen -t ed25519 -C "you@example.com"     # accept defaults; passphrase optional
Get-Content $env:USERPROFILE\.ssh\id_ed25519.pub   # copy to GitHub → Settings → SSH and GPG keys
ssh -T git@github.com                           # expect: "Hi <you>! You've successfully authenticated"
git remote set-url origin git@github.com:<you>/<repo>.git
git push -u origin main
```

**Option C — token in environment (for scripts / release API)**

```powershell
$env:GITHUB_TOKEN = '<fine-grained PAT with Contents: Read and write>'
```

Never write the token into a file or commit it; `.gitignore` ignores `.env`, keys and decrypted copies.

### 4. First push

```powershell
cd D:\DS专用工作区\github\humanities-learnware
git push -u origin main
# if the remote already has commits:
git pull --rebase origin main
git push -u origin main
```

## Two-phase publish: 2-hour rollback window / 两阶段发布：2 小时回滚窗口

Policy: every update is **staged locally first** (commit + release bundle, no push). It is pushed to GitHub only after **2 hours**, and only if the source and artifacts are unchanged. If you roll back (revert the skill version/rules) or change the source/artifacts within the window, the pending upload is **cancelled** and nothing is pushed.

规则：更新先在本机暂存（commit + 更新文档/Release 资产，不推送）；**满 2 小时**且源与产物未变才推送；2 小时内回滚或改动，上传自动取消。

State is tracked in `github\.sync-state.json` (outside the repository): `version`, `source_fingerprint` (VERSION/CHANGELOG/使用说明书/SKILL/references/templates hashes), `artifacts_fingerprint` (installer/zip/manual hashes), `staged_at`, `publish_after`, `status` (`pending` / `published` / `cancelled`).

### Commands / 命令

```powershell
# 1) Stage: sync docs + release bundle, commit locally, start the 2h window (no push)
pwsh -ExecutionPolicy Bypass -File tools/sync-to-github.ps1 -AcceptTranslations

# 2) After the window: verify source/artifacts unchanged, then push (+tag)
pwsh -ExecutionPolicy Bypass -File tools/sync-to-github.ps1 -Push -Tag

# 3) Publish immediately (skip the window; manual override)
pwsh -ExecutionPolicy Bypass -File tools/sync-to-github.ps1 -Force -Tag
```

- Running the script **without** `-Push`/`-Force` = stage only (default). If there is nothing ahead of `origin/main`, it reports `UP_TO_DATE`.
- `-Push`: `NOT_DUE` (exit 6) before the window ends; `ROLLBACK_OR_CHANGE_DETECTED` (exit 7, pending upload cancelled) if fingerprints differ; `NO_PENDING_STAGE` (exit 8) if nothing was staged.
- **Rollback** within the window: revert the source (restore the previous VERSION/rules, or edit back). The next `-Push` (or scheduled check) detects the fingerprint mismatch, marks the state `cancelled`, and pushes nothing. Optionally run `git reset --hard origin/main` to discard the local staged commit.
- `-Force`: publish immediately (manual override; skips the 2h wait).
- Exit codes: `0` ok · `2` rules need translation · `3` artifacts missing · `4` no remote · `5` push/tag failed · `6` not due yet · `7` rollback/change detected (cancelled) · `8` nothing staged.

## Publishing an update / 更新后发布

### Step 1 — update the source and rebuild artifacts

In DSH: update the skill source, bump `VERSION`/`CHANGELOG.md`, update the manual content, then rebuild in `D:\DS专用工作区\分发\`:

- `hl-skill-setup-<ver>.exe` (signed)
- `humanities-learnware-v<ver>.zip`
- `学件坞使用手册-v<ver>.pdf` / `.docx`

### Step 2 — translate changed rules (if any)

```powershell
pwsh -File tools/sync-to-github.ps1            # prints NEED_TRANSLATION + list, exit 2
```

Translate the listed source files into `rules/en/` (keep structure; no CJK; use the canonical English template filenames — see `rules/en/manifest.json` mapping in the script). Then:

```powershell
pwsh -File tools/sync-to-github.ps1 -AcceptTranslations
```

`-AcceptTranslations` verifies every English mirror exists, contains no CJK characters, and updates `rules/en/manifest.json` to the new source hashes.

### Step 3 — run the sync

```powershell
# stage (local commit + release bundle; starts the 2h rollback window; no push)
pwsh -File tools/sync-to-github.ps1 -AcceptTranslations

# after the window (or via the scheduled task): publish
pwsh -File tools/sync-to-github.ps1 -Push -Tag

# publish immediately, skipping the window (manual override)
pwsh -File tools/sync-to-github.ps1 -Force -Tag

# publish + create GitHub Release with all assets (needs token + slug)
$env:GITHUB_TOKEN = '<token>'
pwsh -File tools/sync-to-github.ps1 -Push -Tag -RepoSlug <you>/<repo>
```

If the repository has no remote yet, pass it once: `-RepoUrl https://github.com/<you>/<repo>.git`.

Exit codes: `0` ok · `2` rules need translation · `3` build artifacts missing · `4` no remote · `5` push/tag failed · `6` not due yet · `7` rollback/change detected (cancelled) · `8` nothing staged.

## Fully automatic / 全自动

### A. DSH scheduled task (recommended — covers translation + rebuild + push)

A scheduled task runs in this DSH session **every hour** (at minute 0):

1. read `github\.sync-state.json`:
   - `pending` and window not reached → report remaining time; do nothing;
   - `pending` and window reached → run `tools/sync-to-github.ps1 -Push -Tag`; if exit 7 (rollback/change detected) report the cancellation; if exit 0 report commit/tag/push; if `GITHUB_TOKEN` + `-RepoSlug` are available, a GitHub Release is created automatically;
2. if no pending state: compare source `VERSION` with repo `VERSION`; if equal and repo clean → report "up to date", stop;
3. if source changed → translate changed rule files (sub-agent), update manual/release notes, rebuild installer/zip/manual, then run `tools/sync-to-github.ps1 -AcceptTranslations` **to stage** (no push) — the 2h window starts at the staging time;
4. report version, translation, commit, staged/publish time; on failure report the exit code/reason.

Prerequisite: remote + credentials configured (above). Rollback within the 2h window cancels the upload automatically.

### B. Windows Task Scheduler (mechanical only)

If translation and artifacts are already prepared, a plain Windows scheduled task can run the script every N minutes:

```powershell
schtasks /Create /TN "HL GitHub Sync" /SC MINUTE /MO 15 /TR "powershell -NoProfile -ExecutionPolicy Bypass -File D:\DS专用工作区\github\humanities-learnware\tools\sync-to-github.ps1 -Push"
```

This only handles docs/artifacts/release-bundle/commit/push; it exits 2 when rule files changed and need translation.

### C. Source repository hook (optional)

If you also want the Chinese source versioned privately, initialise a private repo in `D:\DS专用工作区\humanities-learnware`, add a `post-commit` hook that pushes (`git push`), and treat it as a backup channel. The public repository still receives the English-translated docs/releases through the pipeline above.

## Troubleshooting / 排错

| Symptom | Cause / fix |
|---|---|
| `PUSH_SKIPPED` (exit 4) | No remote. `git remote add origin <url>` or pass `-RepoUrl`. |
| `PUSH_FAILED` (exit 5) | Credentials/network. Re-run `git push` manually to see the prompt; for HTTPS use GCM/PAT, for SSH check `ssh -T git@github.com`. |
| `NEED_TRANSLATION` (exit 2) | Source rules changed. Translate listed files, then `-AcceptTranslations`. |
| `MISSING_ARTIFACTS` (exit 3) | Rebuild installer/zip/manual in `分发\` first. |
| Non-fast-forward rejected | `git pull --rebase origin main` then push again. |
| Release API 401/403 | Token missing scope (`Contents: Read and write`) or `-RepoSlug` wrong. |
| Wrong version in docs | Check `VERSION`; the script only replaces the previous repo version string. Re-run after fixing. |

## Security / 安全

- Never commit tokens, passphrases or private keys.
- `rules/en/` is intentionally public; the Chinese working rule base is **not** committed.
- The installer/portable zip contain the Chinese working skill (by design) and are attached to Releases under LGPL-3.0.
