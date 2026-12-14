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
# local commit only (no push):
pwsh -File tools/sync-to-github.ps1 -AcceptTranslations

# full publish: sync + commit + push
pwsh -File tools/sync-to-github.ps1 -AcceptTranslations -Push

# also create a git tag
pwsh -File tools/sync-to-github.ps1 -AcceptTranslations -Push -Tag

# push + create GitHub Release with all assets (needs token + slug)
$env:GITHUB_TOKEN = '<token>'
pwsh -File tools/sync-to-github.ps1 -AcceptTranslations -Push -Tag -RepoSlug <you>/<repo>
```

If the repository has no remote yet, pass it once: `-RepoUrl https://github.com/<you>/<repo>.git`.

Exit codes: `0` ok · `2` rules need translation / translation check failed · `3` build artifacts missing · `4` push skipped (no remote) · `5` push failed.

## Fully automatic / 全自动

### A. DSH scheduled task (recommended — covers translation + rebuild + push)

A scheduled task runs in this DSH session at **09:00 / 15:00 / 21:00** daily:

1. compare source `VERSION` with repo `VERSION`; if equal → report "up to date" and stop;
2. if changed → translate changed rule files (sub-agent), update manual/release notes, rebuild installer/zip/manual, run `tools/sync-to-github.ps1 -AcceptTranslations -Push` (and tag/release if `GITHUB_TOKEN` is set);
3. report version, translation, release, commit hash, push result; on failure report the exact exit code/reason.

Prerequisite: remote + credentials configured (above). Without a remote, the task still commits locally and reports `PUSH_SKIPPED`.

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
