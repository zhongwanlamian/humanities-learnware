# 规则库（中文，开放）

本仓库的规则库已改回**中文**，与工作版 skill 的规则保持一致：`SKILL.md`、`references/`、`templates/`（36 个文件）直接从中文工作源同步而来，公开可读。此前发布的英文译本已从当前版本移除（仍可在 Git 提交历史中查看）。

> 说明：工作用 skill 与规则库均为中文；本仓库的说明文档（README、ARCHITECTURE、INSTALL、BUILDING、AUTOMATION）为英文（README 兼有中文）。

## 目录结构

```
rules/
├── README.md            # 本文件
├── SKILL.md             # 核心调度规则与 21 条硬约束（中文）
├── references/          # 10 个学件规约 + 编排、学科支路、规范、路由、指南创建、自检、规约模板
└── templates/           # 诊断卡、交接单、问题清单、运行声明、避雷清单、文件状态台账、项目参数卡等 19 个模板（中文文件名）
```

## 与工作版 skill 的关系

| | 仓库（`rules/`） | 工作版 skill（分发） |
|---|---|---|
| 语言 | 中文 | 中文 |
| 用途 | 阅读、审阅、评估 | 运行时规则 |
| 分发 | 本仓库 | Releases 安装包 / 便携 zip |
| 同步 | 由 `tools/sync-to-github.ps1` 从源目录镜像（源改动 → 暂存 → 2h 回滚窗口 → 推送） | 通过安装包/zip 分发 |

- 仓库 `rules/` 与工作版规则内容一致（同一来源；同步脚本按文件哈希更新）。
- 修改规则请改中文工作源 `humanities-learnware`，然后运行同步脚本；不要直接改仓库 `rules/`（会被覆盖）。
- 英文文档（README、ARCHITECTURE 等）用于 GitHub 展示；规则与手册正文为中文。

## 许可

见 [`../LICENSE`](../LICENSE)：GNU 宽通用公共许可证 v3.0（LGPL-3.0，含所并入的 GPL-3.0）。

## 相关文档

- 安装： [`../docs/INSTALL.md`](../docs/INSTALL.md)
- 架构： [`../docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md)
- 自动同步： [`../docs/AUTOMATION.md`](../docs/AUTOMATION.md)
