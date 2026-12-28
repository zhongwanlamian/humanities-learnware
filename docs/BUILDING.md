# Building from Source

This project is licensed under **LGPL-3.0**; this file describes how the release binaries relate to the source in this repository.

## What the release binaries contain

- `humanities-learnware-v0.14.0.zip` — the complete **working skill folder** (`SKILL.md`, `references/`, `templates/`, `tools/`, `VERSION`, `CHANGELOG.md`, `使用说明书.md`, `README.md`). It runs in Chinese.
- `hl-skill-setup-0.14.0.exe` — the same skill folder packaged by Inno Setup, plus an uninstaller.

## Corresponding source

- **Skill files**: fully contained in the portable zip above (plain text Markdown, JSON, etc.); the zip is effectively a source archive of the working skill.
- **Installer script**: [`build/installer-skill.iss`](installer-skill.iss) with [`build/icon.ico`](icon.ico).
- **Repository content**: the rule base under `rules/` is the Chinese working rule base, mirrored from the source (see `rules/README.md`); English documentation and build scripts are in this repository.

## Build the installer (Windows)

Requirements: Inno Setup 6 (`ISCC.exe`), Windows.

```powershell
# 1. Prepare the working skill folder (from the portable zip or maintainer source):
#    <work>\humanities-learnware\   (must contain SKILL.md)
# 2. Build:
ISCC.exe /DSource=<work> /DOutDir=<out> build\installer-skill.iss
# 3. Optional: sign with signtool + RFC3161 timestamp:
signtool sign /fd SHA256 /tr http://timestamp.digicert.com /td SHA256 <out>\hl-skill-setup-0.14.0.exe
```

## Build the portable zip

```powershell
Compress-Archive -Path <work>\humanities-learnware -DestinationPath humanities-learnware-v0.14.0.zip -CompressionLevel Optimal
```

## Notes

- The repository's `rules/` is the Chinese rule base (same as the working skill); to reproduce a release exactly, use the portable zip's skill folder as `<work>\humanities-learnware`.
- Model routes and per-user task guides are generated locally at runtime and are not part of the build.
