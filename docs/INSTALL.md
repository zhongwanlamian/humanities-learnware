# Installation Guide / 安装指南

## English

### Requirements

- Windows 10/11 x64 (installer path) or any OS running DeepSeek Harness can use the portable folder;
- DeepSeek Harness (DSH) installed and able to load skills;
- Agent Teams enabled in the session (team task board + sub-agent spawning) — the skill refuses to run without it.

### Option A — Installer (recommended, Windows)

1. Download `hl-skill-setup-0.13.20.exe` from the repository **Releases** page.
2. Double-click it. It installs per-user to `%USERPROFILE%\.dsh\skills\humanities-learnware` and includes an uninstaller.
3. If the installer reports `Error 5` while creating `is-*.tmp`, run the compatibility installer `安装skill-兼容模式.bat` included in the release (it installs via a scheduled task in the user session).
4. The installer and app are code-signed with a self-signed certificate (`CN=Humanities Learnware Studio`, valid to 2031) plus an RFC3161 timestamp. To remove SmartScreen prompts, run `trust-cert.bat` from the release.
5. Open a **new DSH session** so the skill is loaded.

Custom DSH home: choose `<DSH_HOME>\skills\humanities-learnware` in the installer wizard.

### Option B — Portable zip

Extract `humanities-learnware-v0.13.20.zip` and copy the `humanities-learnware` folder into `%USERPROFILE%\.dsh\skills\` (or `$DSH_HOME/skills/`).

### Option C — Read the rule base in the repository

`rules/` contains the Chinese rule base (SKILL.md, references/, templates/), mirrored from the working source for reading and review. Install the working skill from the Releases installer or portable zip; to build from source, use the portable zip's skill folder plus `build/installer-skill.iss` (see `docs/BUILDING.md`). Never commit API keys or private materials.

### Uninstall

- Windows Settings → Apps → "人文社科学件坞 skill" → Uninstall; or run `unins000.exe` in the install folder; or run `卸载skill-兼容模式.bat` in a restricted environment;
- Portable: delete `skills\humanities-learnware`.

### Verification

```powershell
Get-Content "$env:USERPROFILE\.dsh\skills\humanities-learnware\VERSION"   # -> 0.13.20
```

Then start a new DSH session; the first response should begin with a running declaration.

---

## 中文

### 环境要求

- Windows 10/11 x64（安装包方式）；其他系统可用便携版文件夹；
- 已安装 DeepSeek Harness（DSH）并可加载 skill；
- 会话须启用智能体团队（团队任务板 + 可派生子智能体），否则 skill 直接回绝。

### 方式 A — 安装包（Windows 推荐）

1. 从仓库 **Releases** 下载 `hl-skill-setup-0.13.20.exe`；
2. 双击安装，默认装到 `%USERPROFILE%\.dsh\skills\humanities-learnware`，用户级、含卸载器；
3. 若报 `Error 5 / is-*.tmp 拒绝访问`：用发布包里的 `安装skill-兼容模式.bat`（计划任务方式）；
4. 安装包与程序使用自签名证书（CN=Humanities Learnware Studio，有效期至 2031）＋时间戳；如需消除 SmartScreen 提示，运行发布包里的 `trust-cert.bat`；
5. 新开一个 DSH 会话生效。

自定义 DSH_HOME：安装向导中把目标改为 `<DSH_HOME>\skills\humanities-learnware`。

### 方式 B — 便携 zip

解压 `humanities-learnware-v0.13.20.zip`，把 `humanities-learnware` 文件夹复制到 `%USERPROFILE%\.dsh\skills\` 或 `$DSH_HOME/skills/`。

### 方式 C — 阅读规则库

`rules/` 为中文规则库（SKILL.md、references/、templates/，与工作版一致）；工作用 skill 请从 Releases 安装包或便携 zip 安装；如需从源码构建，使用便携 zip 的 skill 文件夹加 `build/installer-skill.iss`（见 `docs/BUILDING.md`）。切勿提交 API Key 或私密材料。

### 卸载

设置 → 应用 →「人文社科学件坞 skill」→ 卸载；或运行安装目录的 `unins000.exe`；受限环境用 `卸载skill-兼容模式.bat`；免安装版直接删除文件夹。

### 验证

`VERSION` 应为 `0.13.20`；新开会话后首次回答应以【运行声明】开头。
