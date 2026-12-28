# 学件坞本地检核器（hlw）v0.14.0

> **零 LLM、只读、确定性**：只给事实与定位（`pass / fail / warn / unknown`），不替学件作语义判断、质量门判决、审稿取舍或审计结论。
> 规则来源：`SKILL.md` 硬约束 27、`references/efficiency.md` §7。

## 1. 运行方式（Windows PowerShell 5.1+ / PowerShell 7）

工具位于本 skill 安装目录的 `tools\`（默认 `%USERPROFILE%\.dsh\skills\humanities-learnware\tools\`）：

```powershell
$hlw = "$env:USERPROFILE\.dsh\skills\humanities-learnware\tools\hlw.ps1"
powershell -NoProfile -ExecutionPolicy Bypass -File $hlw text stats "D:\项目\论文正文.docx"
powershell -NoProfile -ExecutionPolicy Bypass -File $hlw audit pack "D:\项目" --out "D:\项目\_hlw"
```

- 启动器自动找 Python（`$env:HLW_PYTHON` → PATH `python` → DSH 自带运行时）与 Node（仅 `meter`，`$env:HLW_NODE`）；找不到时返回 exit 2，不假装成功。
- 输出 UTF-8 JSON；可加 `--out <file>` 写文件（推荐；审计/报告引用文件路径）。中文乱码时以 `--out` 文件为准（UTF-8）。
- 依赖：`python-docx`、`lxml`（DSH Python 已带）；PDF 抽取优先 `pymupdf`，回退 `pypdf`；缺依赖 → `unknown`（fail-closed），不伪装 pass。

## 2. 命令

| 命令 | 输入 | 输出/用途 |
|---|---|---|
| `text stats <file>` | `.docx/.md/.txt` | 字数（去空白/汉字/英文词）、段数、句数、句长、人称次数；只计数不判质量 |
| `text scan <file> [--avoid 避雷清单.md]` | 同上 | 待核/??、模糊归因、连接词、过度断言（必然/首次/填补空白/彻底/证明了/…；不含易误报的"完全/唯一"）、避雷识别特征候选（启发式 warn，需学件判断） |
| `cite reconcile <file>` | `.docx`（含表格）/.md | 正文上标引文 ↔ 文末参考文献：悬空、冗余、重复、手打方括号；纯文献表/无参考文献区 → warn/unknown |
| `cite fields <file>` | 同上 | 上标引文、手打方括号、REF 域数量、`_Ref` 书签；有引文无 REF 域 → fail（硬约束 13） |
| `ledger check <project> [--scan-new]` | `文件状态台账.json`（根目录缺失时自动发现唯一的嵌套台账；支持 list / `{"files":…}` / 文件名→元数据 mapping） | 重算 sha256：未变/用户改（fail）/删除（fail）/台账外新文件（warn） |
| `forms check <project>` | 诊断卡/参数卡/交接单 | 必填字段是否齐全（支持表格、`key：value`、`## 标题` 段、`**粗体标签**` 段；字段别名如 当前版本/当前工作版本、字数口径/总字数、待核与未决/未决问题）；缺失 → warn（审计须核） |
| `deliver check <project> [--file f.docx]` | 项目目录（自动跳过 `_work/_archive/_tmp/_build/_extract` 等中间目录） | docx 与同名 PDF 成对、`%PDF-` 头、页数、文本相似度（去空白后字符 bigram Dice）；**≥0.95 pass；0.80–0.95 warn；<0.80 fail**；docx 合并单元格只计一次、按文档顺序取段落（含表格） |
| `assets index <dir> [--out]` | 资产目录 | 文件数、字节数、sha256、重复组（同哈希=同源） |
| `route check [--file routes.local.md]` | 路由表 | `last_check/last_update_check` 年龄（>15 天 warn）、`entry_model`、`smoke_coverage`、已知失败 |
| `audit pack <project> [--routes f] [--out DIR]` | 项目目录 | 生成 `files_manifest.json`、`audit_evidence.json`、`audit_facts.md`、`audit_pack_report.json`（默认 `<project>\_hlw\`）；文本/引文扫描主文档＝**最新活跃 docx**（跳过附件/审稿/中间产物；无 docx 时取最新 md）；路由证据向上找 3 层（项目/上级/指南），按 last_check 取最新，**多份不一致 → audit.routes warn 列陈旧/冲突**；表格式 `smoke_coverage` 可识别；交付摘要拆分"无同名 PDF / 相似度提示"；**审计任务单/审计事实/审计证据不计入"审计报告"留痕** |
| `meter [--sessions DIR] [--since D] [--until D] [--top N] [--out f]` | DSH 会话日志 | 逐会话 steps/turns/tokens/cacheRead；按角色（label 优先，其次任务文本推断；失败归 unlabeled）汇总；预算预警 |
| `ruleslint [--skill DIR]` | skill 目录 | 硬约束编号/范围、引用路径、过期表述、VERSION/CHANGELOG、工具引用、审计范围一致性 |

## 3. 输出与退出码

- 每条结果：`check_id / status(pass|fail|warn|unknown) / message / evidence`；外层含 `summary` 计数。
- 退出码（除 `audit pack`/`assets index`/`meter`）：`0` 无 fail/unknown；`1` 有 fail；`2` 有 unknown 或工具错误。**`unknown` 不得当 `pass`。**
- `audit pack` 生成成功后 exit 0（摘要内仍可能有 fail/unknown/warn，须审计者复核）；生成失败 exit 2。
- `audit pack` 只写 `_hlw/`（项目内），不改正文；`deliver/ledger/forms/text/cite/route` 默认不写文件（只 stdout；`--out` 另存）。

## 4. 已知边界（必须披露）

- **程序不判语义**：论证跳跃、创新性、方法适配、审稿意见取舍、质量门最终判决、审计结论 → 学件/独立审计者。
- `cite`：识别 `[n]` 上标/域与编号型参考文献（docx 含表格合并单元格，只计一次）；作者-年份制、脚注/尾注、参考文献在另文档时可能无法对账 → `unknown/warn`，须人工核对，不得当作"无问题"（真实案例：附件1/附件3 正文 11 个上标＋11 个 REF 域，但参考文献列表在另文档 → reconcile=unknown；`cite fields`=pass）。
- `deliver`：PDF 文本抽取受字体/页眉/页脚/表格影响；0.80–0.95 为 warn 需抽核；阈值 0.95/0.80 为真实案例标定后的经验值（非绝对）；跳过的中间目录见命令表。**真实案例（2026-12-28）曾暴露 docx 合并单元格重复计数导致 30 个假 fail，已修复并加回归自测**（`selftest_hlw.py` 15 项）。
- `forms`：字段名启发式（表格/标题/`key：value`），模板示例值可能存在空值；缺失只报 warn；审计须核对真实填写。
- `ledger`：`--scan-new` 会把未登记的新文件列 warn（不代表违规）；台账缺 sha256 → unknown。
- `meter`：只统计日志 `usage`；按子会话 label 或任务文本推断角色（`role_basis` = label/inferred/unlabeled）；**推断可能错**；无角色归属的根会话不计入 by_role；不折算金额；日志可能被压缩/裁剪，数字是观测不是账单。
- `route check`：只读状态，不探测模型；`smoke_coverage` 若只写在正文表格里，yaml 字段可能 warn。`audit pack` 向上查 3 层路由（项目/上级/指南），多份状态不一致时主用最新 `last_check` 并 warn 列陈旧/冲突；单跑 `route check --file` 只检查指定文件。
- **使用样例（2026-12-28，合成）**：`校验\hlw使用样例-0.14.0-20261228\` 有干净样例项目＋8 个反例，可复跑全部命令（正例全 pass；`audit pack` 11 pass/0 warn；反例覆盖 fail/warn/unknown 与 exit 1/0/2）。样例不调用模型，不代表真实学件运行。
- **真实案例（2026-12-28 第二次，`28分图鉴_文献`）边界**：①引用用 `R01–R25` 检索编号而非 `[n]` 上标 → `cite` 只识别为"参考文献列表（24 条）"、不识别正文 R 编号（warn）；②`deliver` 对长期项目会报很多"docx 无同名 PDF"（历史草稿），当前 12-28 交付成对 0.985 通过；③嵌套台账只在根无台账且**唯一**时自动发现（多个须 `--file`）；④最新交付子目录内无留痕/台账时仍报 warn/unknown（由审计判断是否应在本目录留痕）。
- 平台层（工具白名单、gateway 按角色注入简报、运行时硬步数）不在本工具内；属 DSH 能力，见 `references/efficiency.md` §8。

## 5. 自测

```powershell
python tools\selftest_hlw.py
```

自测在临时目录生成小型 docx/md fixture（含 `<sup>[n]</sup>`、引文、台账、表单、交付 docx/pdf 可选），校验每个命令的 JSON 结构与 fail-closed 行为；不联网、不调用模型。
