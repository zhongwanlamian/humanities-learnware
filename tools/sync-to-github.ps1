#requires -Version 5.1
<#
.SYNOPSIS
  Sync an updated Humanities Learnware skill from the Chinese working source to the GitHub repository.

.DESCRIPTION
  Mechanical part of the release pipeline:
    1. Compare the source rule files against rules/en/manifest.json. If rules changed,
       exit 2 and list the files that need English translation (or -AcceptTranslations after
       you have translated them).
    2. Copy VERSION / CHANGELOG / manual / release notes into the repository, update version
       strings in README/docs, refresh the release asset folder and SHA256SUMS.
    3. Commit; optionally push (needs a configured remote + credentials).

  Translation and manual content updates are AI-assisted and happen before this script
  (or via the scheduled DSH sync task).

.EXAMPLE
  pwsh -File tools/sync-to-github.ps1 -Push -RepoUrl https://github.com/you/humanities-learnware.git
.EXAMPLE
  pwsh -File tools/sync-to-github.ps1 -AcceptTranslations            # stage (2h rollback window)
  pwsh -File tools/sync-to-github.ps1 -Push -Tag                          # publish after window (source unchanged)
  pwsh -File tools/sync-to-github.ps1 -AcceptTranslations -Force -Tag     # publish immediately (skip window)
#>
param(
  [string]$Source = 'D:\DS专用工作区\humanities-learnware',
  [string]$Repo   = 'D:\DS专用工作区\github\humanities-learnware',
  [string]$Dist   = 'D:\DS专用工作区\分发',
  [string]$RepoUrl = '',
  [string]$RepoSlug = '',
  [switch]$Push,
  [switch]$Force,
  [switch]$Tag,
  [int]$DelayHours = 2,
  [switch]$AcceptTranslations,
  [switch]$DryRun,
  [switch]$SkipCommit
)
$ErrorActionPreference = 'Stop'

$TemplateMap = @{
  '避雷清单.md'='avoid-list.md'; '错误报文.md'='error-report.md'; '检索记录表.md'='search-log.md';
  '交付规范.md'='delivery-spec.md'; '交接单.md'='handoff-slip.md'; '开题报告骨架.md'='proposal-skeleton.md';
  '路由记录表.md'='route-table.md'; '论文结构模板.md'='paper-structure.md'; '任务诊断卡.md'='task-diagnosis-card.md';
  '设定问题清单.md'='question-list.md'; '申报书骨架.md'='application-skeleton.md';
  '审稿意见回应表.md'='reviewer-response-table.md'; '推荐任务指南模板.md'='task-guide-template.md';
  '文件状态台账.md'='file-state-ledger.md'; '文献矩阵.md'='literature-matrix.md';
  '项目参数卡.md'='project-parameter-card.md'; '研究设计对齐表.md'='research-design-alignment.md';
  '影视镜头分析流程.md'='film-shot-analysis-workflow.md'; '运行声明.md'='running-declaration.md'
}
function Get-EnRel([string]$rel) {
  $r = $rel -replace '\\','/'
  if ($r.StartsWith('templates/')) {
    $base = $r.Substring(10)
    if ($TemplateMap.ContainsKey($base)) { return 'rules/en/templates/' + $TemplateMap[$base] }
    return 'rules/en/templates/' + $base
  }
  return 'rules/en/' + $r
}
function Get-Sha([string]$path) {
  return (Get-FileHash -Algorithm SHA256 -Path $path).Hash.ToLower()
}
function Read-Text([string]$path) {
  return [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8)
}
function Write-Text([string]$path, [string]$text) {
  $dir = Split-Path -Parent $path
  if ($dir -and -not (Test-Path $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
  [System.IO.File]::WriteAllText($path, $text, (New-Object System.Text.UTF8Encoding($false)))
}
function Invoke-GitCli([string[]]$gitArgs) {
  $out = & git.exe -C $Repo @gitArgs 2>&1
  if ($LASTEXITCODE -ne 0) { throw ("git " + ($gitArgs -join ' ') + " failed: " + ($out -join ' ')) }
  return $out
}

Write-Host "== Humanities Learnware: sync source -> GitHub repo =="
if (-not (Test-Path (Join-Path $Source 'VERSION'))) { throw "Source not found: $Source" }
if (-not (Test-Path (Join-Path $Repo 'VERSION'))) { throw "Repo not found: $Repo" }
$ver = ((Get-Content (Join-Path $Source 'VERSION') -TotalCount 1) -replace '\s','')
$verDate = ((Get-Content (Join-Path $Source 'VERSION') -TotalCount 2)[1] -replace '\s','')
$repoVer = ((Get-Content (Join-Path $Repo 'VERSION') -TotalCount 1) -replace '\s','')
Write-Host "source version: $ver ($verDate) | repo version: $repoVer"

# ---------- 0) pending-sync state (2h rollback window) ----------
$ghRoot = Split-Path -Parent $Repo
$statePath = Join-Path $ghRoot '.sync-state.json'
function Get-TextHash([string]$text) {
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $bytes = [System.Text.Encoding]::UTF8.GetBytes($text)
  $h = $sha.ComputeHash($bytes); $sha.Dispose()
  return (($h | ForEach-Object { $_.ToString('x2') }) -join '')
}
function Get-SourceFingerprint {
  $parts = @()
  foreach ($rel in @('VERSION','CHANGELOG.md','使用说明书.md','SKILL.md')) {
    $p = Join-Path $Source $rel
    if (Test-Path $p) { $parts += ($rel + '=' + (Get-Sha $p)) }
  }
  foreach ($d in @('references','templates')) {
    foreach ($f in (Get-ChildItem (Join-Path $Source $d) -Filter '*.md' | Sort-Object Name)) {
      $parts += ($d + '/' + $f.Name + '=' + (Get-Sha $f.FullName))
    }
  }
  return Get-TextHash ($parts -join "`n")
}
function Get-ArtifactsFingerprint([string]$v) {
  $parts = @()
  foreach ($n in @("hl-skill-setup-$v.exe", "humanities-learnware-v$v.zip", "学件坞使用手册-v$v.pdf", "学件坞使用手册-v$v.docx")) {
    $p = Join-Path $Dist $n
    if (Test-Path $p) { $parts += ($n + '=' + (Get-Sha $p)) } else { $parts += ($n + '=MISSING') }
  }
  return Get-TextHash ($parts -join "`n")
}
$state = $null
if (Test-Path $statePath) { try { $state = (Read-Text $statePath) | ConvertFrom-Json } catch { $state = $null } }
if ($Push -and -not $Force) {
  if (-not $state -or $state.status -ne 'pending') {
    Write-Host "NO_PENDING_STAGE: nothing staged for publishing. Run without -Push to stage (2h window), or -Force to publish now."
    exit 8
  }
  $now = Get-Date
  # rollback/change is detected immediately, even before the window ends
  $curSrc = Get-SourceFingerprint
  $curArt = Get-ArtifactsFingerprint $ver
  if ($state.source_fingerprint -ne $curSrc -or $state.artifacts_fingerprint -ne $curArt) {
    $cancelled = @{ version = $state.version; status = 'cancelled'; cancelled_at = $now.ToString('o'); reason = 'source or artifacts changed within the 2h window (rollback or new change)'; staged_at = $state.staged_at }
    Write-Text $statePath (($cancelled | ConvertTo-Json) + "`n")
    Write-Host "ROLLBACK_OR_CHANGE_DETECTED: pending upload cancelled (source/artifacts differ from the staged snapshot)."
    exit 7
  }
  $publishAfter = [datetime]::Parse($state.publish_after)
  if ($now -lt $publishAfter) {
    Write-Host ("NOT_DUE: staged v{0} at {1}; publish window opens at {2} (remaining {3:N1} h)." -f $state.version, ([datetime]::Parse($state.staged_at)).ToString('yyyy-MM-dd HH:mm'), $publishAfter.ToString('yyyy-MM-dd HH:mm'), ($publishAfter - $now).TotalHours)
    exit 6
  }
  Write-Host "publish window OK (staged $($state.staged_at)); source unchanged."
}

# ---------- 1) rule manifest check ----------
$manifestPath = Join-Path $Repo 'rules\en\manifest.json'
if (-not (Test-Path $manifestPath)) { throw "Missing $manifestPath" }
$manifest = Read-Text $manifestPath | ConvertFrom-Json
$mf = @{}
foreach ($p in $manifest.files.PSObject.Properties) { $mf[$p.Name] = $p.Value }
$cur = @{}
$cur['SKILL.md'] = Get-Sha (Join-Path $Source 'SKILL.md')
foreach ($d in @('references','templates')) {
  foreach ($f in (Get-ChildItem (Join-Path $Source $d) -Filter '*.md')) {
    $cur[$d + '/' + $f.Name] = Get-Sha $f.FullName
  }
}
$needTr = @()
foreach ($k in ($cur.Keys | Sort-Object)) {
  if (-not $mf.ContainsKey($k)) { $needTr += "NEW  $k" }
  elseif ($mf[$k] -ne $cur[$k]) { $needTr += "CHANGED  $k" }
}
foreach ($k in ($mf.Keys | Sort-Object)) {
  if (-not $cur.ContainsKey($k)) { $needTr += "REMOVED  $k" }
}
if ($needTr.Count -gt 0) {
  Write-Host "Rules changed since last translation sync:"
  $needTr | ForEach-Object { Write-Host "  $_" }
  if (-not $AcceptTranslations) {
    Write-Host "`nNEED_TRANSLATION: translate these source files into the matching rules/en files, then re-run with -AcceptTranslations."
    exit 2
  }
  # verify English mirrors exist and contain no CJK before accepting
  $bad = @()
  foreach ($k in ($cur.Keys | Sort-Object)) {
    $ep = Join-Path $Repo ((Get-EnRel $k) -replace '/','\')
    if (-not (Test-Path $ep)) { $bad += "missing English mirror for $k"; continue }
    if ([regex]::IsMatch((Read-Text $ep), '[\u4e00-\u9fff]')) { $bad += "CJK remains in $ep" }
  }
  if ($bad.Count -gt 0) {
    Write-Host "Cannot accept translations:"
    $bad | ForEach-Object { Write-Host "  $_" }
    exit 2
  }
  $newManifest = @{ source_version = $ver; updated_at = (Get-Date -Format 'yyyy-MM-dd');
    note = 'sha256 of the Chinese working rule files at the last translation sync; English mirrors live under rules/en/. If a source hash changes, re-translate the corresponding English file, then run tools/sync-to-github.ps1 -AcceptTranslations.';
    files = $cur }
  Write-Text $manifestPath (($newManifest | ConvertTo-Json -Depth 6) + "`n")
  Write-Host "manifest updated (translation accepted: 36-check passed)."
}

# ---------- 2) artifacts check ----------
$setupName = "hl-skill-setup-$ver.exe"
$zipName   = "humanities-learnware-v$ver.zip"
$manualPdf = "学件坞使用手册-v$ver.pdf"
$manualDocx= "学件坞使用手册-v$ver.docx"
$assets = @{
  setup = (Join-Path $Dist $setupName); zip = (Join-Path $Dist $zipName);
  pdf = (Join-Path $Dist $manualPdf); docx = (Join-Path $Dist $manualDocx)
}
$missing = @()
foreach ($k in $assets.Keys) { if (-not (Test-Path $assets[$k])) { $missing += "$k -> $($assets[$k])" } }
if ($missing.Count -gt 0) {
  Write-Host "MISSING_ARTIFACTS: build the installer/zip/manual first:"
  $missing | ForEach-Object { Write-Host "  $_" }
  exit 3
}

if ($DryRun) { Write-Host "DRY RUN: checks passed; would sync version $ver. No changes written."; exit 0 }

# ---------- 3) mechanical text sync ----------
$changedFiles = @()
function Copy-IfChanged([string]$from, [string]$to) {
  $same = (Test-Path $to) -and ((Get-Sha $from) -eq (Get-Sha $to))
  if (-not $same) {
    if ($DryRun) { return }
    $dir = Split-Path -Parent $to
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
    Copy-Item $from $to -Force
    $script:changedFiles += $to
  }
}
Copy-IfChanged (Join-Path $Source 'VERSION') (Join-Path $Repo 'VERSION')
Copy-IfChanged (Join-Path $Source 'CHANGELOG.md') (Join-Path $Repo 'CHANGELOG.md')
Copy-IfChanged (Join-Path $Source '使用说明书.md') (Join-Path $Repo 'docs\user-manual.md')
Copy-IfChanged $assets.pdf (Join-Path $Repo "docs\USER-MANUAL-v$ver.pdf")
Copy-IfChanged $assets.docx (Join-Path $Repo "docs\USER-MANUAL-v$ver.docx")

# remove older manuals
foreach ($f in (Get-ChildItem (Join-Path $Repo 'docs') -Filter 'USER-MANUAL-v*' -File | Where-Object { $_.Name -notmatch ([regex]::Escape("v$ver.")) })) {
  if (-not $DryRun) { Remove-Item $f.FullName -Force }
}

# version strings in docs
if ($repoVer -and ($repoVer -ne $ver)) {
  $verFiles = @('README.md','docs\INSTALL.md','docs\BUILDING.md','docs\ARCHITECTURE.md','rules\README.md','build\installer-skill.iss')
  foreach ($vf in $verFiles) {
    $fp = Join-Path $Repo $vf
    if (Test-Path $fp) {
      $t = Read-Text $fp
      if ($t.Contains($repoVer)) {
        if (-not $DryRun) { Write-Text $fp ($t.Replace($repoVer, $ver)) }
        $changedFiles += $fp
      }
    }
  }
  $ar = Join-Path $Repo 'docs\ARCHITECTURE.md'
  if (Test-Path $ar) {
    $t = Read-Text $ar
    $docx = "docs\USER-MANUAL-v$ver.docx"
    if (Test-Path (Join-Path $Repo $docx)) {
      # best-effort page count from docx app.xml is not available; leave page number text untouched
    }
  }
}

# release notes: generate a minimal bilingual skeleton if missing
$notesPath = Join-Path $Repo "docs\RELEASE-NOTES-v$ver.md"
$notesCreated = $false
if (-not (Test-Path $notesPath)) {
  $notes = @"
# Humanities Learnware v$ver

**Release date:** $verDate · **Tag:** ``v$ver`` · **Platform:** DeepSeek Harness (DSH) · **License:** LGPL-3.0 (see ``LICENSE``)

## English

### What is in this release

| Asset | Purpose |
|---|---|
| ``hl-skill-setup-$ver.exe`` | Windows installer (per-user, includes uninstaller; signed + timestamped) |
| ``humanities-learnware-v$ver.zip`` | Portable skill folder |
| ``USER-MANUAL-v$ver.pdf`` / ``.docx`` | User manual (Chinese) |
| ``INSTALL.md`` | Install guide (English + Chinese) |
| ``LICENSE`` | LGPL-3.0 license text (with GPL-3.0 incorporated) |
| ``SHA256SUMS.txt`` | SHA-256 checksums for all release assets |

### Highlights

See ``CHANGELOG.md`` in the repository for the full list of changes in $ver.

---

## 中文

### 本版内容

安装包 ``hl-skill-setup-$ver.exe``、便携版 ``humanities-learnware-v$ver.zip``、使用手册 ``USER-MANUAL-v$ver.pdf/.docx``；变更详见仓库 ``CHANGELOG.md``。

### 许可与源码

本发布以 **LGPL-3.0** 分发（见 ``LICENSE``）。对应源码：skill 文件在 ``humanities-learnware-v$ver.zip``；安装脚本见仓库 ``build/installer-skill.iss``。
"@
  if (-not $DryRun) { Write-Text $notesPath $notes; $notesCreated = $true }
}

# ---------- 4) release asset folder ----------
$ghRoot = Split-Path -Parent $Repo
$relDir = Join-Path $ghRoot "release-v$ver"
if (-not $DryRun) {
  New-Item -ItemType Directory -Force -Path $relDir | Out-Null
  Copy-Item $assets.setup (Join-Path $relDir $setupName) -Force
  Copy-Item $assets.zip (Join-Path $relDir $zipName) -Force
  Copy-Item $assets.pdf (Join-Path $relDir "USER-MANUAL-v$ver.pdf") -Force
  Copy-Item $assets.docx (Join-Path $relDir "USER-MANUAL-v$ver.docx") -Force
  Copy-Item (Join-Path $Repo 'docs\INSTALL.md') (Join-Path $relDir 'INSTALL.md') -Force
  Copy-Item (Join-Path $Repo 'LICENSE') (Join-Path $relDir 'LICENSE') -Force
  if (Test-Path $notesPath) { Copy-Item $notesPath (Join-Path $relDir "RELEASE-NOTES-v$ver.md") -Force }
  foreach ($f in @('install-skill-compat.ps1','uninstall-skill-compat.ps1','trust-cert.bat','trust-cert.ps1','hl-studio-codesign.cer')) {
    $p = Join-Path $Dist $f; if (Test-Path $p) { Copy-Item $p (Join-Path $relDir $f) -Force }
  }
  if (Test-Path (Join-Path $Dist '安装skill-兼容模式.bat')) { Copy-Item (Join-Path $Dist '安装skill-兼容模式.bat') (Join-Path $relDir 'install-skill-compat.bat') -Force }
  if (Test-Path (Join-Path $Dist '卸载skill-兼容模式.bat')) { Copy-Item (Join-Path $Dist '卸载skill-兼容模式.bat') (Join-Path $relDir 'uninstall-skill-compat.bat') -Force }
  $pg = @"
# Publish Guide — GitHub Release v$ver

Upload the assets in this folder from ``$relDir`` to the GitHub Release ``v$ver``.

- Tag: ``v$ver`` — Title: ``Humanities Learnware v$ver`` — Body: ``RELEASE-NOTES-v$ver.md``
- Assets: $setupName, $zipName, USER-MANUAL-v$ver.pdf, USER-MANUAL-v$ver.docx, INSTALL.md, LICENSE, RELEASE-NOTES-v$ver.md, SHA256SUMS.txt, install-skill-compat.bat/.ps1, uninstall-skill-compat.bat/.ps1, trust-cert.bat/.ps1, hl-studio-codesign.cer
- With GitHub CLI: ``gh release create v$ver <assets> --title "Humanities Learnware v$ver" --notes-file RELEASE-NOTES-v$ver.md``
- Do not upload PUBLISH-GUIDE.md. Do not attach the working Chinese rule base.
"@
  Write-Text (Join-Path $relDir 'PUBLISH-GUIDE.md') $pg
  $names = @($setupName,$zipName,"USER-MANUAL-v$ver.pdf","USER-MANUAL-v$ver.docx",'INSTALL.md','LICENSE',"RELEASE-NOTES-v$ver.md",'install-skill-compat.bat','install-skill-compat.ps1','uninstall-skill-compat.bat','uninstall-skill-compat.ps1','trust-cert.bat','trust-cert.ps1','hl-studio-codesign.cer')
  $sums = @()
  foreach ($n in $names) {
    $p = Join-Path $relDir $n
    if (Test-Path $p) { $sums += ((Get-Sha $p) + '  ' + $n) }
  }
  Write-Text (Join-Path $relDir 'SHA256SUMS.txt') (($sums -join "`n") + "`n")
  # archive superseded release folders
  $archRoot = Join-Path (Split-Path -Parent $ghRoot) '归档'
  foreach ($d in (Get-ChildItem $ghRoot -Directory -Filter 'release-v*' | Where-Object { $_.Name -ne "release-v$ver" })) {
    $dest = Join-Path $archRoot ($d.Name + '-superseded')
    if (-not (Test-Path $dest)) { New-Item -ItemType Directory -Force -Path $dest | Out-Null; Move-Item $d.FullName (Join-Path $dest $d.Name) -Force }
  }
  Write-Host "release folder refreshed: $relDir"
}

# ---------- 5) git commit / push ----------
$ErrorActionPreference = 'Continue'  # native git warnings must not abort the script
if (-not $SkipCommit) {
  $status = & git.exe -C $Repo status --porcelain 2>$null
  if ($status) {
    & git.exe -C $Repo add -A 2>&1 | Out-Null
    $msg = "Sync to v$ver" + $(if ($notesCreated) { ' (auto release notes)' } else { '' })
    & git.exe -C $Repo commit -m $msg 2>&1 | Out-Null
    Write-Host "committed: $msg"
  } else {
    Write-Host "no repository changes to commit"
  }
}

$shouldPush = $Push -or $Force
if ($shouldPush) {
  $origin = & git.exe -C $Repo remote get-url origin 2>$null
  if ($RepoUrl) {
    if ($origin) { & git.exe -C $Repo remote set-url origin $RepoUrl 2>&1 | Out-Null }
    else { & git.exe -C $Repo remote add origin $RepoUrl 2>&1 | Out-Null }
    $origin = $RepoUrl
  }
  if (-not $origin) {
    Write-Host "PUSH_SKIPPED: no git remote configured. Run: git -C `"$Repo`" remote add origin <url>  (or pass -RepoUrl)."
    exit 4
  }
  Write-Host "pushing to $origin ..."
  $pushed = $false
  for ($attempt = 1; $attempt -le 4; $attempt++) {
    & git.exe -C $Repo push -u origin main 2>&1 | ForEach-Object { Write-Host $_ }
    if ($LASTEXITCODE -eq 0) { $pushed = $true; break }
    Write-Host "push attempt $attempt failed; retrying in 8s ..."
    Start-Sleep -Seconds 8
  }
  if (-not $pushed) { Write-Host "PUSH_FAILED: check credentials/network."; exit 5 }
  if ($Tag) {
    $t = "v$ver"
    $existing = & git.exe -C $Repo tag -l $t
    if (-not $existing) { & git.exe -C $Repo tag -a $t -m "v$ver" 2>&1 | Out-Null }
    $tagPushed = $false
    for ($attempt = 1; $attempt -le 4; $attempt++) {
      & git.exe -C $Repo push origin $t 2>&1 | ForEach-Object { Write-Host $_ }
      if ($LASTEXITCODE -eq 0) { $tagPushed = $true; break }
      Write-Host "tag push attempt $attempt failed; retrying in 8s ..."
      Start-Sleep -Seconds 8
    }
    if (-not $tagPushed) { Write-Host "TAG_PUSH_FAILED (main already pushed)."; exit 5 }
  }
  $now = Get-Date
  $pub = @{ version = $ver; source_fingerprint = (Get-SourceFingerprint); artifacts_fingerprint = (Get-ArtifactsFingerprint $ver);
            staged_at = $(if ($state -and $state.staged_at) { $state.staged_at } else { $now.ToString('o') });
            publish_after = $(if ($state -and $state.publish_after) { $state.publish_after } else { $now.ToString('o') });
            pushed_at = $now.ToString('o'); status = 'published'; forced = [bool]$Force }
  Write-Text $statePath (($pub | ConvertTo-Json) + "`n")
  Write-Host "push done."
} else {
  # stage only: commit locally, start the 2h rollback window, do not push
  $ahead = 0
  $aheadRaw = & git.exe -C $Repo rev-list --count origin/main..main 2>$null
  if ($aheadRaw) { $ahead = [int]($aheadRaw | Select-Object -First 1) }
  if ($ahead -gt 0 -or ($repoVer -and $repoVer -ne $ver)) {
    $now = Get-Date
    $st = @{ version = $ver; source_fingerprint = (Get-SourceFingerprint); artifacts_fingerprint = (Get-ArtifactsFingerprint $ver);
             staged_at = $now.ToString('o'); publish_after = $now.AddHours($DelayHours).ToString('o'); status = 'pending';
             delay_hours = $DelayHours; note = 'publish with -Push after the window if source unchanged; rollback or changes cancel' }
    Write-Text $statePath (($st | ConvertTo-Json) + "`n")
    Write-Host ("STAGED: v{0} committed locally; publish window opens at {1} (+{2}h). Run -Push after that; rollback/changes within the window cancel the upload." -f $ver, $now.AddHours($DelayHours).ToString('yyyy-MM-dd HH:mm'), $DelayHours)
    Write-Host "PUSH_NOT_REQUESTED: 2h rollback window started; not pushed yet."
  } else {
    Write-Host "UP_TO_DATE: nothing new to stage (repo matches origin and source)."
  }
  exit 0
}

# ---------- 6) optional GitHub Release via REST API ----------# ---------- 6) optional GitHub Release via REST API ----------
if ($env:GITHUB_TOKEN -and $RepoSlug -and $shouldPush) {
  Write-Host "creating GitHub release v$ver via API ..."
  $api = "https://api.github.com/repos/$RepoSlug/releases"
  $hdr = @{ Authorization = "Bearer $($env:GITHUB_TOKEN)"; 'User-Agent' = 'humanities-learnware-sync' }
  $notes = if (Test-Path $notesPath) { Read-Text $notesPath } else { "v$ver" }
  try {
    $body = @{ tag_name = "v$ver"; name = "Humanities Learnware v$ver"; body = $notes; draft = $false } | ConvertTo-Json -Depth 5
    $relResp = Invoke-RestMethod -Method Post -Uri $api -Headers $hdr -ContentType 'application/json; charset=utf-8' -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
    Write-Host "release created: $($relResp.html_url)"
    $uploadUrl = ($relResp.upload_url -replace '\{.*$','')
    foreach ($a in (Get-ChildItem $relDir -File | Where-Object { $_.Name -notin @('SHA256SUMS.txt','PUBLISH-GUIDE.md') })) {
      $u = $uploadUrl + '?name=' + [uri]::EscapeDataString($a.Name)
      Invoke-RestMethod -Method Post -Uri $u -Headers $hdr -ContentType 'application/octet-stream' -InFile $a.FullName | Out-Null
    }
    Write-Host "release assets uploaded."
  } catch {
    Write-Host ("RELEASE_API_FAILED: " + $_.Exception.Message)
  }
}

Write-Host "SYNC_OK v$ver"
