# File-State Ledger (prevent user hand edits from being overwritten)

> Rule source: SKILL.md hard constraint 17. Purpose: **users edit files themselves**; verify before every invocation, and never overwrite files that were changed.

## 1. Ledger file

- Location: project working directory; filename `file-state-ledger.json` (machine-readable).
- Fields (one record per managed file):

```json
{
  "path": "thesis-body_tang-yifan/chapter-01-main-text-20261213.md",
  "size": 4173,
  "mtime": "2026-12-13 01:02:29",
  "sha256": "…",
  "writer": "assistant | user | unknown",
  "recorded_at": "2026-12-13 02:30:00"
}
```

## 2. Required on every invocation (three steps)

1. **Recompute**: recompute size/mtime/sha256 for each file in the ledger; also list any new files that appear in the directory but are not in the ledger.
2. **Compare**:
   - Hash matches → unchanged; normal operation allowed;
   - Hash differs or mtime is newer → judge as **user-modified**; set `writer` to `user`;
   - File missing → mark `deleted`; do not recreate without authorization.
3. **Report and handle**:
   - In the reply, explicitly state "which files were modified externally" (list filenames and the judgment); **do not stay silent**;
   - For user-modified files: **read first, then judge, then act**; do not overwrite with your old copy;
   - To overwrite, first state "I will replace your changes with the new version"; proceed after confirmation, and set `writer` back to `assistant`.

## 3. When to refresh the ledger

- Refresh the record immediately after you write a file;
- After each verification, refresh `recorded_at` but do not change `writer` (unless a write actually occurred);
- Do not register the ledger itself (self-reference would cause infinite updates).

## 4. Relationship with hard constraint 15

- Hard constraint 15 governs "user raises comments → verify before revising";
- Hard constraint 17 governs "user edits directly → verify first, then act";
- When both apply: verify first (17), then follow the verify-before-revising procedure (15).

## 5. Checklist

- [ ] All ledger files recomputed in this invocation
- [ ] External changes named in the reply
- [ ] User-modified files not overwritten by the old version
- [ ] Added/deleted files recorded in the ledger or explained in the reply
