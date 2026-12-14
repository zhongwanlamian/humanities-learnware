# Rule Base (English, open)

This repository publishes the Humanities Learnware rule base in **English** under `rules/en/` so that the rules can be read, reviewed and evaluated on GitHub. **The working skill remains Chinese**; the English files here are a reference translation and are not the runtime rule files.

## Layout

```
rules/
├── README.md            # this file
└── en/
    ├── SKILL.md         # core dispatch rules and hard constraints (English)
    ├── references/      # 10 learnware specs + orchestration, disciplines, conventions, routing, guide creation, selftest, spec template
    └── templates/       # diagnosis card, handoff slip, question list, running declaration, avoid-list, file-state ledger, ...
```

English filenames for templates are used (e.g., `templates/question-list.md`, `templates/running-declaration.md`, `templates/avoid-list.md`, `templates/file-state-ledger.md`).

## Relationship to the working skill

| | Repository (`rules/en/`) | Working skill (distributed) |
|---|---|---|
| Language | English | Chinese |
| Purpose | Reading, review, evaluation | Runtime rules used by the skill |
| Distribution | This repository | Installer / portable zip via Releases |

- The English version is a **faithful translation** of the Chinese rule base at version `0.13.18`: same sections, tables, IDs and field names; only the language differs.
- The working Chinese rule base is **not** committed to this repository.
- If the English translation and the working Chinese rules ever diverge, the Chinese working version is authoritative.
- Suggested wording for issues/PRs: quote section numbers and learnware IDs (e.g., "LW-5 §5.5", "hard constraint 20") to make cross-language discussion unambiguous.

## Translation notes

- IDs (`LW-0`–`LW-8`, `LW-R`), phases (`P0`–`P8`), gates (`G0`–`G8`), file paths, JSON/YAML keys, route names and script names are kept unchanged.
- Examples and sample sentences were translated into English equivalents; they illustrate the format and are not literal Chinese content.
- The English translation was produced with AI assistance and reviewed for structure, terminology and cross-references; the Chinese working rules remain authoritative (see the AI Usage Statement in the root README).
- Template filenames were translated to English for readability in this repository; the working skill keeps the Chinese filenames.

## Install

See [`../docs/INSTALL.md`](../docs/INSTALL.md). The installer and portable zip are provided on the Releases page; the English rule base here is for reading only.

## License

See [`../LICENSE`](../LICENSE). This project is licensed under the GNU Lesser General Public License v3.0 (LGPL-3.0); the LGPL-3.0 incorporates GPL-3.0. You may use, modify and redistribute the work under its terms.
