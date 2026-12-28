# 首次安装自检与更新检查

> 本 skill 不常驻后台。所谓"自动"指：**每次加载或使用本 skill 时先做一次检查**，超过 15 天就重检。
> 若需要脱离对话的定时提醒，另建调度任务（见 §6）。

## 1. 何时执行

- 首次安装后的第一次任务（必做）；
- `routes.local.md` 里的 `last_check` 或 `last_update_check` 距今超过 **15 天**；
- 更换模型 / provider、迁移机器、VERSION 变化；
- 用户说"自检""检查更新""路由不对"。

## 2. 首次安装（三步，约 3 分钟）

1. **读版本**：打开 `VERSION`，记下版本号与来源路径。
2. **跑路由**：按 `references/learnware-routing.md` 探测模型、**核实实际模型版本**、分档、冒烟，写 `routes.local.md` 到用户项目目录；同时记录联网能力（`web_access: yes/no` + 工具名）。
3. **冒烟失败即报文**：任一步失败，按 `templates/错误报文.md` 生成报文，不要静默继续。

完成后在 `routes.local.md` 头部写 `last_check` 与 `last_update_check` 两个日期。

## 3. 15 天更新检查

判据：`last_update_check` 距今 > 15 天。

步骤：

1. 读本地 `VERSION`；
2. 读更新源版本：默认 `D:\DS专用工作区\humanities-learnware\VERSION`（本机主副本）；用户可指定别的路径或仓库；
3. 比较：
   - 源版本更新 → 提示版本差异 + 同步命令（`Copy-Item -Recurse -Force`），同步后把 `last_update_check` 刷新；
   - 相同或源不可用 → 只刷新 `last_update_check`，并记"未发现更新 / 源不可用"；
4. 更新检查结果写回 `routes.local.md`。

**不要**声称已完成自动下载更新：本 skill 只能比较版本并提示同步。

## 4. 出错先报文

以下四种情况，先按 `templates/错误报文.md` 出报文，再谈修复：

1. 首次自检或冒烟失败；
2. 某学件质量门无法判定（不是"不过"，是"判不了"）；
3. 路由不可用（模型不存在、无权限、网关报错）；
4. 用户报告异常结果。

报文保存为 `错误报文-YYYYMMDD-HHMM.md`，放用户项目目录，并把内容贴回对话或发维护者。

**报文语言**：路线属海外模型（OpenAI／Anthropic／Google／Meta／Mistral 等）→ 用英文，East Coast American English（direct, active voice, short sentences, no ornate phrasing）；国内路线 → 中文。模型名与报错原文保留原样。

## 5. `routes.local.md` 头部格式

```yaml
skill: humanities-learnware
skill_version: 0.14.0
last_check: 2026-12-11
last_update_check: 2026-12-11
update_source: D:\DS专用工作区\humanities-learnware
web_access: yes   # 会话是否提供联网检索工具
agent_teams: yes  # 会话是否启用智能体团队（团队任务板可用）；未启用则不启动本 skill
model_versions:   # 实际模型版本（清单优先；其次官方文档；无则自报并标待核）
  deepseek-account/deepseek-flash: DeepSeek-V4.1-Flash
  qianwen/qwen4-max: 待核
```

## 6. 真·定时（可选）

若希望不经对话也定期提醒，可建 DSH 调度任务，每 15 天投递一次自检提示；任务只负责提醒，实际检查仍按本文件执行。

## 7. 质量门

- [ ] `last_check` 有值且不超过 15 天
- [ ] 冒烟有结果
- [ ] 更新检查有结论（有新版 / 无更新 / 源不可用）
- [ ] 出现问题时存在报文文件路径
- [ ] 没有把"提示同步"说成"已自动更新"
- [ ] 路由表已记录联网能力（有/无 + 工具名）
- [ ] 路由表已记录 `agent_teams`（有/无）；为 no 时本次会话不应启动本 skill
- [ ] 路由表已记录每个绑定路线的实际模型版本（或「待核」及原因）
- [ ] 版本与上次记录比较：变化则已重跑冒烟

## 8. 工具自检（0.14.0）

- **工具**：`tools/hlw.ps1`（本地确定性检核器；见 `tools/README.md`）；**自测**：`python tools/selftest_hlw.py`（在临时目录生成 fixture，校验各命令输出与 fail-closed；不联网、不调用模型）。
- **规则一致性**：`powershell -NoProfile -ExecutionPolicy Bypass -File tools/hlw.ps1 ruleslint`（硬约束编号/范围、引用路径、过期表述、VERSION/CHANGELOG、审计范围）；发版前必须 PASS。
- **用量基线**：`tools/hlw.ps1 meter --out _hlw/usage.json`（角色/会话 steps/tokens；多帧 zstd 日志；按 label 或任务文本推断角色，推断失败归 unlabeled）；试点目标 tokens −20–30%，质量/致命项/引文/审计/留痕不降。
- **工具不可用**：缺 Python/Node/依赖 → 记 `unknown`、披露并回退手工检查；不得假装跑过；不得修改检查器或检查结果。
- **每次检查**：把 `tools/hlw.ps1 route check --file <项目>\routes.local.md` 作为路由表状态快速核对（只读；不替代 LW-R 探测）。
