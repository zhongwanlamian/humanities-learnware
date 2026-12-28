#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hlw — 学件坞本地确定性检核器（zero-LLM；只给事实与定位，不代作语义判断）。

Commands:
  hlw.py text stats <file> [--json]
  hlw.py text scan <file> [--avoid FILE]
  hlw.py cite reconcile <file>
  hlw.py cite fields <file>
  hlw.py ledger check <project> [--file 文件状态台账.json]
  hlw.py forms check <project>
  hlw.py deliver check <project> [--file FILE]
  hlw.py assets index <dir> [--out FILE]
  hlw.py route check [--file routes.local.md]
  hlw.py ruleslint [--skill DIR]
  hlw.py audit pack <project> [--routes FILE] [--out DIR]

Exit codes: 0 = no fail/unknown; 1 = at least one fail; 2 = at least one unknown/tool error.
Every result: check_id / status(pass|fail|warn|unknown) / message / evidence.
fail-closed: missing files or parse errors are unknown, never pass.
"""
import argparse
import datetime as _dt
import hashlib
import io
import json
import os
import re
import sys
import traceback
from pathlib import Path

HLW_VERSION = "0.14.0"
SKIP_DIRS = {"_hlw", "__pycache__", ".git", "node_modules", "归档", ".obsidian"}


# ----------------------------------------------------------------------------- helpers
def now_iso():
    return _dt.datetime.now().astimezone().isoformat(timespec="seconds")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _docx_all_paragraphs(d):
    """Body + table-cell paragraphs in document order; dedupe merged cells by XML element identity.

    NOTE: keep the element objects in `seen` (do not use id(proxy)) — proxy objects can be GC'd and
    ids reused, which silently drops cells (found by the 2026-12-28 real-case test).
    """
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    from docx.oxml.ns import qn
    out = []
    for ch in d.element.body.iterchildren():
        if ch.tag == qn("w:p"):
            out.append(Paragraph(ch, d))
        elif ch.tag == qn("w:tbl"):
            tb = Table(ch, d)
            seen = set()
            for row in tb.rows:
                for c in row.cells:
                    if c._tc in seen:
                        continue
                    seen.add(c._tc)
                    out.extend(c.paragraphs)
    return out


def read_text(path):
    """Return (text, paragraphs, kind). Supports .docx/.md/.txt."""
    p = Path(path)
    if p.suffix.lower() == ".docx":
        import docx  # python-docx
        d = docx.Document(str(p))
        paras = [x.text for x in _docx_all_paragraphs(d)]
        return "\n".join(paras), paras, "docx"
    raw = p.read_text(encoding="utf-8-sig", errors="replace")
    return raw, raw.splitlines(), "md"


class Report:
    def __init__(self, command, target):
        self.command = command
        self.target = str(target) if target is not None else ""
        self.results = []

    def add(self, check_id, status, message, evidence=None):
        assert status in ("pass", "fail", "warn", "unknown"), status
        self.results.append({
            "check_id": check_id,
            "status": status,
            "message": message,
            "evidence": evidence or [],
        })

    def counts(self):
        c = {"pass": 0, "fail": 0, "warn": 0, "unknown": 0}
        for r in self.results:
            c[r["status"]] += 1
        return c

    def payload(self, extra=None):
        c = self.counts()
        out = {
            "tool": "hlw", "tool_version": HLW_VERSION, "command": self.command,
            "target": self.target, "generated_at": now_iso(),
            "summary": c, "results": self.results,
        }
        if extra:
            out.update(extra)
        return out

    def emit(self, out_path=None, extra=None, exit_by_summary=True):
        data = self.payload(extra)
        text = json.dumps(data, ensure_ascii=False, indent=2)
        if out_path:
            op = Path(out_path)
            op.parent.mkdir(parents=True, exist_ok=True)
            op.write_text(text + "\n", encoding="utf-8")
        print(text)
        if not exit_by_summary:
            return 0
        c = data["summary"]
        if c["fail"] > 0:
            return 1
        if c["unknown"] > 0:
            return 2
        return 0


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def norm_ws(s):
    return re.sub(r"\s+", "", s or "")


def split_md_tables(text):
    """Return rows (list of list of cells) from all markdown tables."""
    rows, cur = [], []
    for ln in text.splitlines():
        if ln.strip().startswith("|") and ln.count("|") >= 3:
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c.strip()) for c in cells if c.strip()):
                continue
            cur.append(cells)
        else:
            if cur:
                rows.extend(cur); cur = []
    if cur:
        rows.extend(cur)
    return rows


def fields_from_md(text):
    """Heuristic key->value extraction from markdown tables + 'key：value' lines."""
    fields = {}
    for cells in split_md_tables(text):
        if len(cells) >= 2:
            k = re.sub(r"\*\*|`|（.*?）|\(.*?\)", "", cells[0]).strip()
            if k and k not in ("字段", "项", "#", "编号", "检查项", "维度", "术语", "路径", "症状", "规则", "工具"):
                fields.setdefault(k, cells[1].strip())
    for ln in text.splitlines():
        m = re.match(r"^\s*([A-Za-z\u4e00-\u9fff_ /／-]{1,30}?)\s*[：:]\s*(.*)$", ln)
        if m and not ln.strip().startswith(("|", "#", ">", "-", "*")):
            k = m.group(1).strip()
            if k not in fields:
                fields[k] = m.group(2).strip()
    # heading-based sections: "## 输入清单" + body until next heading
    cur = None
    buf = []
    for ln in text.splitlines():
        hm = re.match(r"^\s{0,3}#{2,4}\s+(.+?)\s*$", ln)
        if hm:
            if cur is not None and cur not in fields:
                fields[cur] = "\n".join(buf).strip()
            cur = re.sub(r"[：:]\s*$", "", hm.group(1)).strip()
            buf = []
        elif cur is not None:
            buf.append(ln)
    if cur is not None and cur not in fields:
        fields[cur] = "\n".join(buf).strip()
    # bold-label sections: "**输入清单**" / "**已定结论（≤3 条）**" + following body until next heading/label
    cur = None
    buf = []
    for ln in text.splitlines():
        bm = re.match(r"^\s*\*\*([^*]+?)\*\*\s*(?:[（(][^）)]*[）)])?\s*[：:]?\s*$", ln)
        hm = re.match(r"^\s{0,3}#{2,4}\s+", ln)
        if bm or hm:
            if cur is not None and cur not in fields:
                fields[cur] = "\n".join(buf).strip()
            cur = re.sub(r"[（(].*?[）)]", "", bm.group(1)).strip() if bm else None
            buf = []
        elif cur is not None:
            buf.append(ln)
    if cur is not None and cur not in fields:
        fields[cur] = "\n".join(buf).strip()
    # alternate from/to forms: "方向：LW-0 Dock → LW-5 DraftSmith" or title "（LW-0 → LW-5）"
    if "from" not in fields or "to" not in fields:
        m = re.search(r"(?:方向|from\s*/\s*to)\s*[：:]\s*([^\n→]+?)\s*(?:→|->)\s*([^\n]+)", text)
        if not m:
            m = re.search(r"[（(]\s*([^（()）\n→]{1,24}?)\s*(?:→|->)\s*([^（()）\n]{1,24}?)\s*[）)]", text.splitlines()[0] if text.splitlines() else "")
        if m:
            fields.setdefault("from", m.group(1).strip())
            fields.setdefault("to", m.group(2).strip())
    return fields


# ----------------------------------------------------------------------------- text
SCAN_PATTERNS = {
    "pending": r"待核|\?\?|TODO|待补|待证",
    "vague_attribution": r"有学者认为|有研究指出|有研究者认为|研究表明|普遍认为|众所周知|业内认为|不少学者认为|一般认为",
    "connectives": r"综上所述|由此可见|总而言之|值得注意的是|首先.*?其次.*?最后",
    "overclaim": r"必然|首次|填补空白|彻底|证明了|放之四海而皆准|毫无疑问|毋庸置疑",
}


def cmd_text(args):
    rep = Report(f"text {args.text_cmd}", args.file)
    try:
        text, paras, kind = read_text(args.file)
    except Exception as e:
        rep.add("text.read", "unknown", f"无法读取文件：{e}")
        return rep.emit(None if getattr(args, "out", None) is None else args.out)
    nonempty = [p.strip() for p in paras if p.strip()]
    if args.text_cmd == "stats":
        chars = len(norm_ws(text))
        han = len(re.findall(r"[\u4e00-\u9fff]", text))
        en_words = len(re.findall(r"[A-Za-z]+", text))
        sents = [s.strip() for s in re.split(r"[。！？!?\.]+", text) if s.strip()]
        para_lens = [len(norm_ws(p)) for p in nonempty]
        first_person = len(re.findall(r"我们|笔者|本文|本人|我(?![们])", text))
        rep.add("text.stats", "pass", "统计完成（仅计数，不判质量）", [{
            "file": str(args.file), "kind": kind, "chars_no_ws": chars, "han_chars": han,
            "english_words": en_words, "paragraphs": len(nonempty), "sentences": len(sents),
            "avg_sentence_len": round(sum(len(norm_ws(s)) for s in sents) / max(1, len(sents)), 1),
            "avg_paragraph_len": round(sum(para_lens) / max(1, len(para_lens)), 1),
            "max_paragraph_len": max(para_lens) if para_lens else 0,
            "first_person_occurrences": first_person,
        }])
        return rep.emit(getattr(args, "out", None))
    # scan
    hits = []
    for ln_no, p in enumerate(paras, 1):
        if not p.strip():
            continue
        for name, pat in SCAN_PATTERNS.items():
            for m in re.finditer(pat, p):
                s = max(0, m.start() - 18); e = min(len(p), m.end() + 24)
                hits.append({"category": name, "paragraph": ln_no, "match": m.group(0), "snippet": p[s:e]})
    avoid_terms = []
    if args.avoid:
        try:
            at = Path(args.avoid).read_text(encoding="utf-8-sig", errors="replace")
            for cells in split_md_tables(at):
                if len(cells) >= 3 and cells[0].strip() not in ("#", "编号"):
                    feature = cells[2]
                    for term in re.split(r"[、；;，,]", feature):
                        t = re.sub(r"出现|一句之内|或|及|和", "", term).strip(" 「」『』“”\"'`")
                        if 2 <= len(t) <= 24 and not re.search(r"[（(]", t):
                            avoid_terms.append(t)
            avoid_terms = sorted(set(avoid_terms))
        except Exception as e:
            rep.add("text.avoid_read", "unknown", f"--avoid 读取/解析失败：{e}")
    for t in avoid_terms:
        for ln_no, p in enumerate(paras, 1):
            if t and t in p:
                s = max(0, p.find(t) - 18)
                hits.append({"category": "avoid_list", "paragraph": ln_no, "match": t, "snippet": p[s:s + len(t) + 36]})
    cats = {}
    for h in hits:
        cats[h["category"]] = cats.get(h["category"], 0) + 1
    if hits:
        rep.add("text.scan", "warn", "发现候选命中（启发式；需学件判断，不能直接当结论）", hits[:80])
    else:
        rep.add("text.scan", "pass", "未发现规则/关键词命中（不替代语义审稿）")
    if avoid_terms:
        rep.add("text.avoid_terms", "pass", f"避雷识别特征提取 {len(avoid_terms)} 条（自动提取有误差，命中须人工核）", avoid_terms[:30])
    return rep.emit(getattr(args, "out", None))


# ----------------------------------------------------------------------------- citation
def _expand_cite(inner):
    out = []
    for part in re.split(r"[,，]\s*", inner):
        m = re.fullmatch(r"(\d+)\s*[-–—~]\s*(\d+)", part.strip())
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if a <= b and b - a <= 200:
                out.extend(range(a, b + 1))
        elif part.strip().isdigit():
            out.append(int(part.strip()))
    return out


def _docx_cite_scan(path):
    import docx
    d = docx.Document(str(path))
    paras = _docx_all_paragraphs(d)
    body_cites, plain_cites = [], []
    first_text = next((p.text.strip() for p in paras if p.text.strip()), "")
    ref_only = Path(path).stem.startswith("参考文献") or first_text.startswith("参考文献")
    refs_start = 0 if ref_only else None
    if not ref_only:
        for i, p in enumerate(paras):
            if re.match(r"^\s*(参考文献|References|References Cited|Bibliography)(\s*[（(].*?[）)])?\s*[:：]?\s*$", p.text.strip(), re.I):
                refs_start = i
                break
    if refs_start is None:
        # fallback: first run of >=3 reference-like paragraphs near the end
        pat = re.compile(r"^\s*\[(\d+)\]|^\s*(\d+)[\.、)]\s+\S")
        run = 0
        for i, p in enumerate(paras):
            if pat.match(p.text.strip()):
                run += 1
                if run >= 3 and i > len(paras) * 0.5:
                    refs_start = i - 2
                    break
            else:
                run = 0
    end = 0 if ref_only else (refs_start if refs_start is not None else len(paras))
    for i, p in enumerate(paras[:end]):
        for r in p.runs:
            if r.font.superscript and r.text:
                for m in re.finditer(r"\[([0-9,，\-–—~\s]+)\]", r.text):
                    for n in _expand_cite(m.group(1)):
                        body_cites.append({"num": n, "paragraph": i + 1, "snippet": p.text.strip()[:120]})
        # plain brackets: strip superscript text then look for [n]
        plain_txt = "".join(r.text for r in p.runs if not r.font.superscript)
        for m in re.finditer(r"\[(\d+(?:\s*[,，\-–—~]\s*\d+)*)\]", plain_txt):
            plain_cites.append({"text": m.group(0), "paragraph": i + 1, "snippet": p.text.strip()[:120]})
    # fields
    xml = d.element.xml
    instr = re.findall(r"<w:instrText[^>]*>([^<]*)</w:instrText>", xml)
    ref_fields = [x for x in instr if re.search(r"\bREF\b", x)]
    bookmarks = re.findall(r'<w:bookmarkStart[^>]*w:name="([^"]+)"', xml)
    # references
    listed = []
    if refs_start is not None:
        scan_paras = paras if ref_only else paras[refs_start + 1:]
        for p in scan_paras:
            t = p.text.strip()
            if not t:
                continue
            m = re.match(r"^\[(\d+)\]|^(\d+)[\.、)]\s+", t)
            if m:
                n = int(m.group(1) or m.group(2))
                listed.append({"num": n, "text": t[:120]})
            elif listed and not re.match(r"^(致谢|附录|作者|导师|声明|Acknowledg)", t):
                listed[-1]["text"] += " " + t[:80]
    return {"kind": "docx", "cites": body_cites, "plain": plain_cites, "listed": listed,
            "ref_fields": len(ref_fields), "bookmarks": len([b for b in bookmarks if b.startswith("_Ref")]),
            "has_ref_section": refs_start is not None, "n_paragraphs": len(paras)}


def _md_cite_scan(path):
    text = Path(path).read_text(encoding="utf-8-sig", errors="replace")
    m = re.search(r"^##?\s*(参考文献|References)\s*$", text, re.M | re.I)
    body_text = text[:m.start()] if m else text
    body = re.sub(r"<sup>\s*\[[^\]]+\]\s*</sup>", "", body_text, flags=re.I)
    cites = []
    for mm in re.finditer(r"<sup>\s*\[([0-9,，\-–—~\s]+)\]\s*</sup>", body_text, re.I):
        for n in _expand_cite(mm.group(1)):
            cites.append({"num": n, "paragraph": body_text[:mm.start()].count("\n") + 1})
    plain = [{"text": mm.group(0), "paragraph": body[:mm.start()].count("\n") + 1}
             for mm in re.finditer(r"\[(\d+(?:\s*[,，\-–—~]\s*\d+)*)\]", body)]
    listed = []
    if m:
        for ln in text[m.end():].splitlines():
            mm = re.match(r"^\s*\[(\d+)\]|^\s*(\d+)[\.、)]\s+", ln)
            if mm:
                listed.append({"num": int(mm.group(1) or mm.group(2)), "text": ln.strip()[:120]})
    return {"kind": "md", "cites": cites, "plain": plain, "listed": listed,
            "ref_fields": 0, "bookmarks": 0, "has_ref_section": bool(m)}


def _cite_scan(path):
    if Path(path).suffix.lower() == ".docx":
        return _docx_cite_scan(path)
    return _md_cite_scan(path)


def cmd_cite(args):
    rep = Report(f"cite {args.cite_cmd}", args.file)
    try:
        sc = _cite_scan(args.file)
    except Exception as e:
        rep.add("cite.read", "unknown", f"无法解析文件：{e}")
        return rep.emit(getattr(args, "out", None))
    cited = sorted({c["num"] for c in sc["cites"]})
    listed = sorted({c["num"] for c in sc["listed"]})
    has_any = bool(sc["cites"] or sc["plain"] or sc["listed"])
    if args.cite_cmd == "reconcile":
        if not has_any:
            rep.add("cite.reconcile", "unknown", "未发现引文/参考文献（不适用或无法识别）")
            return rep.emit(getattr(args, "out", None))
        if sc["plain"]:
            rep.add("cite.plain_brackets", "fail", "发现非上标/手打方括号引文（违反硬约束 13）", sc["plain"][:20])
        if (cited or sc["plain"]) and not listed:
            rep.add("cite.reconcile", "unknown",
                    f"发现正文引文（上标 {len(cited)} 个 / 手打 {len(sc['plain'])} 处），但未识别到参考文献列表；可能为脚注/尾注/另附文档，请人工核对",
                    [{"cited": cited, "plain": len(sc["plain"])}])
            return rep.emit(getattr(args, "out", None))
        if listed and not cited and not sc["plain"]:
            rep.add("cite.reconcile", "warn", f"仅识别到参考文献列表（{len(listed)} 条），未发现正文引文（可能是纯文献表或结构不同）")
            return rep.emit(getattr(args, "out", None))
        missing = sorted(set(cited) - set(listed))
        unused = sorted(set(listed) - set(cited))
        dup = sorted({n for n in listed if listed.count(n) > 1})
        if missing:
            rep.add("cite.missing_refs", "fail", "正文引用在文末参考文献中无对应条目", [{"nums": missing}])
        if unused:
            rep.add("cite.unused_refs", "warn", "文末参考文献未被正文引用", [{"nums": unused}])
        if dup:
            rep.add("cite.duplicate_refs", "fail", "参考文献编号重复", [{"nums": dup}])
        if not missing and not dup and not sc["plain"]:
            rep.add("cite.reconcile", "pass", f"核对通过：正文引用 {len(cited)} 个、参考文献 {len(listed)} 条；未发现悬空/重复", [{
                "cited": cited, "listed": listed, "unused": unused}])
        return rep.emit(getattr(args, "out", None))
    # fields
    if not has_any:
        rep.add("cite.fields", "unknown", "未发现引文/参考文献（不适用或无法识别）")
        return rep.emit(getattr(args, "out", None))
    if sc["kind"] == "docx":
        if sc["plain"]:
            rep.add("cite.plain_brackets", "fail", "发现非上标方括号引文", sc["plain"][:20])
        if cited and sc["ref_fields"] == 0:
            rep.add("cite.ref_fields", "fail", "正文有上标引文但未发现 REF 交叉引用域（疑似静态文本；硬约束 13 要求域）")
        elif cited:
            rep.add("cite.ref_fields", "pass", f"发现 REF 域 {sc['ref_fields']} 个、_Ref 书签 {sc['bookmarks']} 个；正文上标引文 {len(sc['cites'])} 处")
        else:
            rep.add("cite.ref_fields", "warn", "未识别到正文上标引文（可能为无引文文档或结构不同）")
    else:
        rep.add("cite.fields", "warn", "Markdown 底稿：仅检查 <sup>[n]</sup> 与手打方括号；REF 域须在生成 docx 后检查", [{
            "superscript_cites": len(sc["cites"]), "plain": len(sc["plain"])}])
    return rep.emit(getattr(args, "out", None))


# ----------------------------------------------------------------------------- ledger
def _find(project, patterns):
    hits = []
    for pat in patterns:
        hits.extend(sorted(Path(project).glob(pat)))
    return hits


def _ledger_entries(raw, ledger_dir):
    entries = []
    if isinstance(raw, list):
        entries = raw
    elif isinstance(raw, dict):
        if isinstance(raw.get("files"), list):
            entries = raw["files"]
        elif isinstance(raw.get("files"), dict):
            entries = [dict(v, path=k) for k, v in raw["files"].items()]
        else:
            for k, v in raw.items():
                if isinstance(v, dict) and (("sha256" in v) or ("size" in v)):
                    entries.append(dict(v, path=k))
    out = []
    for e in entries:
        if not isinstance(e, dict) or "path" not in e:
            continue
        p = Path(e["path"])
        if not p.is_absolute():
            p = ledger_dir / p
        out.append({**e, "rel": e["path"], "path": str(p)})
    return out


def cmd_ledger(args):
    proj = Path(args.project)
    rep = Report("ledger check", proj)
    ledger = Path(args.file) if args.file else proj / "文件状态台账.json"
    if not ledger.exists() and not args.file:
        cands = [p for p in proj.rglob("文件状态台账.json")
                 if not any(part in SKIP_DIRS or part.startswith(".") for part in p.parts)]
        if len(cands) == 1:
            ledger = cands[0]
        elif len(cands) > 1:
            rep.add("ledger.exists", "unknown", f"根目录无台账；发现 {len(cands)} 个嵌套台账，请用 --file 指定",
                    [str(c.relative_to(proj)) for c in cands[:10]])
            return rep.emit(getattr(args, "out", None))
    if not ledger.exists():
        rep.add("ledger.exists", "unknown", f"未找到台账文件：{ledger}")
        return rep.emit(getattr(args, "out", None))
    try:
        raw = load_json(ledger)
        entries = _ledger_entries(raw, ledger.parent)
    except Exception as e:
        rep.add("ledger.parse", "unknown", f"台账解析失败：{e}")
        return rep.emit(getattr(args, "out", None))
    if not entries:
        rep.add("ledger.parse", "unknown", "台账中没有可识别的条目（path/sha256）")
        return rep.emit(getattr(args, "out", None))
    unchanged, modified, deleted, errors = [], [], [], []
    for e in entries:
        p = Path(e["path"])
        if not p.exists():
            deleted.append(e["rel"]); continue
        try:
            actual = sha256(p)
            exp_sha = (e.get("sha256") or "").strip()
            if exp_sha and exp_sha == actual:
                unchanged.append(e["rel"])
            elif exp_sha:
                modified.append({"path": e["rel"], "expected": exp_sha, "actual": actual})
            else:
                errors.append({"path": e["rel"], "why": "台账条目缺 sha256"})
        except Exception as ex:
            errors.append({"path": e["rel"], "why": str(ex)})
    if modified:
        rep.add("ledger.user_modified", "fail", "发现哈希不一致（疑似用户/外部修改；先读再动，禁止旧版覆盖）", modified[:50])
    if deleted:
        rep.add("ledger.deleted", "fail", "台账内文件缺失（不得擅自重建，先确认）", deleted[:50])
    if errors:
        rep.add("ledger.errors", "unknown", "部分条目无法核对", errors[:30])
    if not modified and not deleted and not errors:
        rep.add("ledger.exists", "pass", f"台账内 {len(entries)} 个文件全部与记录一致")
    # scan for new files
    if args.scan_new:
        tracked = {str(Path(e["path"]).resolve()) for e in entries}
        new = []
        for root, dirs, files in os.walk(proj):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
            for f in files:
                if f in ("文件状态台账.json",) or f.startswith("~$"):
                    continue
                fp = Path(root) / f
                if str(fp.resolve()) not in tracked:
                    new.append(str(fp.relative_to(proj)))
        if new:
            rep.add("ledger.new_files", "warn", f"台账外新文件 {len(new)} 个（可能正常；请确认是否登记）", new[:40])
        else:
            rep.add("ledger.new_files", "pass", "未发现台账外新文件")
    if unchanged:
        rep.add("ledger.unchanged", "pass", f"{len(unchanged)} 个文件未变", unchanged[:30])
    return rep.emit(getattr(args, "out", None))


# ----------------------------------------------------------------------------- forms
FORM_SPECS = {
    "diagnosis": {
        "patterns": ["*任务诊断卡*.md", "*诊断卡*.md"],
        "required": ["任务一句话", "阶段", "学科支路", "交付物", "验收标准", "本轮机选学件"],
        "optional": ["入口模型（entry_model）", "材料缺口", "假设"],
        "aliases": {"本轮机选学件": ["本轮机选学件", "本轮机选"]},
    },
    "params": {
        "patterns": ["*项目参数卡*.md", "*参数卡*.md"],
        "required": ["项目名", "题目", "交付形态", "总字数", "当前工作版本"],
        "optional": ["正文目标字数", "目标／截止日期", "材料版本（剧本／分镜／画册等）", "资产库／图像版本"],
        "aliases": {
            "项目名": ["项目名", "项目", "题目"],
            "题目": ["题目", "项目名"],
            "交付形态": ["交付形态", "交付形式"],
            "总字数": ["总字数", "字数口径", "字数目标", "字数"],
            "当前工作版本": ["当前工作版本", "当前版本", "工作版本"],
            "正文目标字数": ["正文目标字数", "正文", "字数"],
            "目标／截止日期": ["目标／截止日期", "截止"],
            "材料版本（剧本／分镜／画册等）": ["材料版本", "材料"],
            "资产库／图像版本": ["资产库", "资产"],
        },
    },
    "handoff": {
        "patterns": ["交接单-*.md", "交接单*.md"],
        "required": ["from", "to", "输入清单", "已定结论", "未决问题", "材料缺口披露", "禁止事项", "验收标准"],
        "optional": [],
        "aliases": {
            "from": ["from", "from / to"],
            "to": ["to", "from / to"],
            "输入清单": ["输入清单", "输入"],
            "已定结论": ["已定结论", "结论"],
            "未决问题": ["未决问题", "未定问题", "待核与未决"],
            "材料缺口披露": ["材料缺口披露", "材料缺口", "缺口披露"],
            "禁止事项": ["禁止事项", "禁止"],
            "验收标准": ["验收标准", "验收"],
        },
    },
}


def _empty_val(v):
    v = (v or "").strip()
    return v == "" or v in ("—", "-", "（空）", "待填", "例：") or bool(re.fullmatch(r"[—\-/／\s]+", v))


def cmd_forms(args):
    proj = Path(args.project)
    rep = Report("forms check", proj)
    any_file = False
    for kind, spec in FORM_SPECS.items():
        files = []
        for pat in spec["patterns"]:
            files.extend(sorted(proj.rglob(pat)))
        files = [f for f in files if not any(part in SKIP_DIRS for part in f.parts)]
        # de-dup & skip templates copied path
        seen, uniq = set(), []
        for f in files:
            s = str(f.resolve())
            if s not in seen and "templates" not in f.parts:
                seen.add(s); uniq.append(f)
        files = uniq
        if not files:
            rep.add(f"forms.{kind}", "warn", f"未找到{kind}表单文件（若本任务不适用可忽略；收尾审计需核对）")
            continue
        any_file = True
        for f in files[:20]:
            try:
                txt = f.read_text(encoding="utf-8-sig", errors="replace")
            except Exception as e:
                rep.add(f"forms.{kind}.{f.name}", "unknown", f"读取失败：{e}")
                continue
            fields = fields_from_md(txt)
            aliases = spec.get("aliases", {})
            # match by aliases against key substring; prefer first non-empty value
            def find_val(req):
                names = aliases.get(req, [req])
                names = [re.sub(r"[（(].*?[）)]", "", a).strip() or a for a in names]
                first = None
                for k, v in fields.items():
                    kk = re.sub(r"[（(].*?[）)]", "", k).strip()
                    if any(a.lower() in kk.lower() or a.lower() in k.lower() for a in names):
                        if not _empty_val(v):
                            return v
                        if first is None:
                            first = v
                return first
            missing = [r for r in spec["required"] if find_val(r) is None or _empty_val(find_val(r))]
            # fill-by-example template values are not deficits; only presence matters; report missing
            if missing:
                rep.add(f"forms.{kind}.{f.name}", "warn", f"字段缺失/为空：{missing}（模板可能有空值待填；请确认）", [{"file": str(f.relative_to(proj)), "missing": missing}])
            else:
                opt_missing = [r for r in spec["optional"] if find_val(r) is None or _empty_val(find_val(r))]
                rep.add(f"forms.{kind}.{f.name}", "pass", f"必填字段齐全" + (f"；可选项未填：{opt_missing}" if opt_missing else ""), [{"file": str(f.relative_to(proj))}])
    if not any_file:
        rep.add("forms.any", "warn", "项目目录未发现诊断卡/参数卡/交接单；若已交付请确认文件位置")
    return rep.emit(getattr(args, "out", None))


# ----------------------------------------------------------------------------- deliver
def _pdf_text(path):
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(str(path))
        return "\n".join(page.get_text() for page in doc), doc.page_count
    except Exception:
        try:
            from pypdf import PdfReader
            r = PdfReader(str(path))
            return "\n".join((pg.extract_text() or "") for pg in r.pages), len(r.pages)
        except Exception as e:
            raise RuntimeError(f"无可用 PDF 文本抽取器：{e}")


def _docx_text(path):
    text, _, _ = read_text(path)
    return text


def _similarity(a, b):
    """Character-bigram Dice similarity on normalized text."""
    a, b = norm_ws(a), norm_ws(b)
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    A = [a[i:i + 2] for i in range(max(0, len(a) - 1))]
    B = [b[i:i + 2] for i in range(max(0, len(b) - 1))]
    from collections import Counter
    ca, cb = Counter(A), Counter(B)
    inter = sum((ca & cb).values())
    return 2.0 * inter / max(1, len(A) + len(B))


DELIVER_SKIP = SKIP_DIRS | {"_work", "_work2", "_archive", "_backup", "_tmp", "_build", "_build2", "_extract", "_incoming", "_提交包"}


def cmd_deliver(args):
    proj = Path(args.project)
    rep = Report("deliver check", proj)
    if args.file:
        docxs = [Path(args.file)]
    else:
        docxs = []
        for root, dirs, files in os.walk(proj):
            dirs[:] = [d for d in dirs if d not in DELIVER_SKIP and not d.startswith(".")]
            for f in files:
                if f.lower().endswith(".docx") and not f.startswith("~$"):
                    docxs.append(Path(root) / f)
        docxs = sorted(docxs)
    if not docxs:
        rep.add("deliver.pairs", "warn", "未发现 .docx 交付件（若本任务无正式文件可忽略）")
        return rep.emit(getattr(args, "out", None))
    ok = 0
    for dx in docxs:
        pdf = dx.with_suffix(".pdf")
        rel = str(dx.relative_to(proj)) if str(dx).startswith(str(proj)) else dx.name
        if not pdf.exists():
            rep.add(f"deliver.pair.{rel}", "warn", "docx 存在但同目录无同名 PDF（未交付或非正式件？）")
            continue
        try:
            head = pdf.read_bytes()[:5]
            if head != b"%PDF-":
                rep.add(f"deliver.pair.{rel}", "fail", "同名 PDF 文件头不是 %PDF-")
                continue
            dtext = _docx_text(dx)
            ptext, pages = _pdf_text(pdf)
            sim = _similarity(dtext, ptext)
            if sim >= 0.95:
                rep.add(f"deliver.pair.{rel}", "pass", f"Word＋PDF 成对；PDF {pages} 页；文本相似度 {sim:.3f}")
                ok += 1
            elif sim >= 0.80:
                rep.add(f"deliver.pair.{rel}", "warn", f"Word＋PDF 文本相似度 {sim:.3f}（0.80–0.95，可能页眉/脚注/抽取差异或小版本差异；请人工抽核）", [{"similarity": round(sim, 3), "pages": pages}])
            else:
                rep.add(f"deliver.pair.{rel}", "fail", f"Word＋PDF 文本不一致（相似度 {sim:.3f}）", [{"similarity": round(sim, 3), "pages": pages}])
        except Exception as e:
            rep.add(f"deliver.pair.{rel}", "unknown", f"无法核对：{e}")
    if ok:
        rep.add("deliver.summary", "pass", f"{ok}/{len(docxs)} 个 docx 找到同名 PDF 且文本一致")
    return rep.emit(getattr(args, "out", None))


# ----------------------------------------------------------------------------- assets
def cmd_assets(args):
    target = Path(args.dir)
    if not target.exists():
        print(json.dumps({"error": f"不存在：{target}"}, ensure_ascii=False)); return 2
    rows, dups = [], {}
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for f in files:
            fp = Path(root) / f
            try:
                sz = fp.stat().st_size
                h = sha256(fp)
                dups.setdefault(h, []).append(str(fp.relative_to(target)))
                rows.append({"path": str(fp.relative_to(target)), "size": sz, "sha256": h})
            except Exception:
                continue
    dup_groups = [{"sha256": k, "files": v} for k, v in dups.items() if len(v) > 1]
    out = {"tool": "hlw", "command": "assets index", "target": str(target),
           "generated_at": now_iso(), "file_count": len(rows), "total_bytes": sum(r["size"] for r in rows),
           "duplicate_groups": dup_groups, "files": rows}
    text = json.dumps(out, ensure_ascii=False, indent=2)
    if args.out:
        op = Path(args.out); op.parent.mkdir(parents=True, exist_ok=True); op.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


# ----------------------------------------------------------------------------- route
def _parse_routes(path):
    text = Path(path).read_text(encoding="utf-8-sig", errors="replace")
    kv = {}
    for m in re.finditer(r"^\s*([A-Za-z_][\w]*)\s*:\s*(.+?)\s*$", text, re.M):
        kv.setdefault(m.group(1), m.group(2).strip("`\"' "))
    return text, kv


def cmd_route(args):
    rep = Report("route check", args.file)
    p = Path(args.file)
    if not p.exists():
        rep.add("route.exists", "unknown", f"路由表不存在：{p}")
        return rep.emit(getattr(args, "out", None))
    try:
        text, kv = _parse_routes(p)
        # table-form fields (real route tables: | smoke_coverage | **9/9**（通过 8，失败 1） | ...)
        for cells in split_md_tables(text):
            if len(cells) >= 2:
                k0 = cells[0].strip()
                v0 = re.sub(r"\*\*|`", "", cells[1]).strip()
                if "smoke_coverage" in k0 or k0 == "冒烟覆盖":
                    kv.setdefault("smoke_coverage", v0)
                if "entry_model" in k0:
                    kv.setdefault("entry_model", v0)
                if k0.lower() in ("skill_version", "skill version", "skill 版本"):
                    kv.setdefault("skill_version", v0)
    except Exception as e:
        rep.add("route.parse", "unknown", f"解析失败：{e}")
        return rep.emit(getattr(args, "out", None))
    today = _dt.date.today()
    for key in ("last_check", "last_update_check"):
        v = kv.get(key)
        if not v:
            rep.add(f"route.{key}", "unknown", f"缺 {key}")
            continue
        try:
            d = _dt.date.fromisoformat(v[:10])
            age = (today - d).days
            st = "warn" if age > 15 else "pass"
            rep.add(f"route.{key}", st, f"{key}={v}（{age} 天）" + ("；超过 15 天 → 须重跑 LW-R 全量冒烟" if age > 15 else ""))
        except Exception:
            rep.add(f"route.{key}", "unknown", f"日期无法解析：{v}")
    for key in ("entry_model", "smoke_coverage", "web_access", "agent_teams", "skill_version"):
        if kv.get(key):
            rep.add(f"route.{key}", "pass", f"{key}: {kv[key][:120]}")
        else:
            rep.add(f"route.{key}", "warn", f"未在 yaml 块中找到 {key}（可能写在正文；请人工确认）")
    m = re.search(r"smoke_coverage\s*(?:[：:]|\|)?\s*\**\s*(\d+)\s*/\s*(\d+)", text)
    if m:
        rep.add("route.coverage", "pass" if m.group(1) == m.group(2) else "warn", f"smoke_coverage={m.group(1)}/{m.group(2)}")
    if re.search(r"decision-model-preview", text) and re.search(r"失败", text):
        rep.add("route.known_failure", "pass", "已记录 decision-model-preview 冒烟失败（不可用）")
    n = re.search(r"可用路线\s*(\d+)\s*条", text)
    if n:
        rep.add("route.available", "pass", f"可用路线 {n.group(1)} 条")
    return rep.emit(getattr(args, "out", None))


# ----------------------------------------------------------------------------- ruleslint
def cmd_ruleslint(args):
    skill = Path(args.skill) if args.skill else Path(__file__).resolve().parent.parent
    rep = Report("ruleslint", skill)
    skillmd = skill / "SKILL.md"
    if not skillmd.exists():
        rep.add("lint.skillmd", "unknown", "未找到 SKILL.md")
        return rep.emit(getattr(args, "out", None))
    s = skillmd.read_text(encoding="utf-8")
    m = re.search(r"^##\s*硬约束\s*$(.*?)^##\s", s, re.M | re.S)
    nums = []
    if m:
        nums = [int(x) for x in re.findall(r"^(\d+)\.\s", m.group(1), re.M)]
    if nums:
        if nums == list(range(1, max(nums) + 1)):
            rep.add("lint.constraints_order", "pass", f"硬约束 1–{max(nums)} 连续且升序（共 {len(nums)} 条）")
        else:
            rep.add("lint.constraints_order", "fail", "硬约束编号缺失或乱序", [{"nums": nums}])
        maxn = max(nums)
    else:
        rep.add("lint.constraints_order", "unknown", "未能解析硬约束列表")
        maxn = 99
    # required files
    for rel in ["tools/hlw.ps1", "tools/hlw.py", "tools/hlw_meter.mjs", "tools/README.md",
                "references/efficiency.md", "templates/修改单.md", "templates/审计任务单.md"]:
        rep.add("lint.file." + rel, "pass" if (skill / rel).exists() else "fail", f"{rel} {'存在' if (skill / rel).exists() else '缺失'}")
    # range references
    all_text = ""
    for p in [skillmd] + sorted((skill / "references").glob("*.md")) + sorted((skill / "templates").glob("*.md")):
        all_text += "\n" + p.read_text(encoding="utf-8", errors="replace")
    bad_ranges = []
    for mm in re.finditer(r"硬约束\s*(\d+)\s*[—–\-~至]\s*(\d+)", all_text):
        if int(mm.group(2)) > maxn:
            bad_ranges.append(mm.group(0))
    if bad_ranges:
        rep.add("lint.constraint_ranges", "fail", "存在超出当前硬约束编号的范围引用", sorted(set(bad_ranges)))
    else:
        rep.add("lint.constraint_ranges", "pass", f"硬约束范围引用均不超过 {maxn}")
    # refs/templates exist
    missing = set()
    for mm in re.finditer(r"`((?:references|templates)/[^`\s]+?\.md)`", all_text):
        rel = mm.group(1)
        if "*" in rel:
            continue
        if not (skill / rel).exists():
            missing.add(rel)
    rep.add("lint.paths", "pass" if not missing else "fail", "引用路径存在" if not missing else f"缺失引用：{sorted(missing)}")
    # stale phrases
    stale = []
    if "当前环境只有一个底座模型" in s:
        stale.append("SKILL 硬约束 6：当前环境只有一个底座模型")
    if "decision-model-preview" in s:
        stale.append("SKILL 仍含 decision-model-preview（已冒烟失败）")
    orch = (skill / "references" / "orchestration.md").read_text(encoding="utf-8")
    if "decision-model-preview" in orch:
        stale.append("orchestration 仍含 decision-model-preview（已冒烟失败）")
    gc = (skill / "references" / "guide-creation.md").read_text(encoding="utf-8")
    if "强制流程" in gc:
        stale.append("guide-creation 仍称「强制流程」（0.13.21 起可选）")
    if "硬约束 1—21" in all_text or "硬约束 1-21" in all_text:
        stale.append("仍引用旧范围 1—21")
    rep.add("lint.stale", "pass" if not stale else "fail", "未发现已知过期表述" if not stale else "发现过期表述", stale)
    # version consistency
    ver = (skill / "VERSION").read_text(encoding="utf-8").splitlines()[0].strip() if (skill / "VERSION").exists() else "?"
    ch = (skill / "CHANGELOG.md").read_text(encoding="utf-8") if (skill / "CHANGELOG.md").exists() else ""
    rep.add("lint.version", "pass" if (f"## v{ver}" in ch) else "warn", f"VERSION={ver}；CHANGELOG {'含' if f'## v{ver}' in ch else '未含'}该版本")
    # tools referenced in SKILL
    rep.add("lint.tools_ref", "pass" if ("tools/hlw.ps1" in s and "efficiency.md" in s) else "fail",
            "SKILL 已引用 tools/hlw.ps1 与 efficiency.md" if ("tools/hlw.ps1" in s and "efficiency.md" in s) else "SKILL 未引用工具/效率卡")
    # audit range includes all constraints
    dock = (skill / "references" / "learnware-0-dock.md").read_text(encoding="utf-8")
    mm = re.search(r"硬约束\s*\**\s*1\s*[—–\-]\s*(\d+)\s*\**\s*逐条判定", dock)
    rep.add("lint.audit_range", "pass" if (mm and int(mm.group(1)) == maxn) else "fail",
            f"LW-0 审计范围 1—{mm.group(1) if mm else '?'}；当前硬约束 1–{maxn}")
    return rep.emit(getattr(args, "out", None))


# ----------------------------------------------------------------------------- audit pack
def cmd_audit(args):
    proj = Path(args.project)
    outdir = Path(args.out) if args.out else proj / "_hlw"
    outdir.mkdir(parents=True, exist_ok=True)
    sub = Report("audit pack", proj)
    # files inventory
    inv = []
    for root, dirs, files in os.walk(proj):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for f in files:
            if f.startswith("~$"):
                continue
            fp = Path(root) / f
            try:
                st = fp.stat()
                inv.append({"path": str(fp.relative_to(proj)), "size": st.st_size,
                            "mtime": _dt.datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds"),
                            "sha256": sha256(fp)})
            except Exception:
                pass
    inv.sort(key=lambda x: x["path"])
    (outdir / "files_manifest.json").write_text(json.dumps(inv, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sub.add("audit.files", "pass", f"文件清单 {len(inv)} 个 → {outdir / 'files_manifest.json'}")
    # trails
    trail_pats = {
        "任务诊断卡": ["*任务诊断卡*.md", "*诊断卡*.md"],
        "项目参数卡": ["*项目参数卡*.md", "*参数卡*.md"],
        "交接单": ["交接单-*.md", "交接单*.md"],
        "审计报告": ["审计_LW0*.md", "审计*.md"],
        "避雷清单": ["避雷清单*.md"],
        "设定问题清单": ["设定问题清单*.md", "*问题清单*.md"],
        "文件状态台账": ["文件状态台账.json"],
        "运行声明": ["运行声明*.md"],
    }
    trails = {}
    for k, pats in trail_pats.items():
        found = []
        for pat in pats:
            for fp in proj.rglob(pat):
                if any(part in SKIP_DIRS for part in fp.parts):
                    continue
                if "templates" in fp.parts:
                    continue
                found.append(str(fp.relative_to(proj)))
        found = sorted(set(found))
        if k == "审计报告":
            # 审计任务单/审计事实包不是审计报告，不能计入"审计报告"留痕
            found = [x for x in found if not Path(x).name.startswith(("审计任务单", "审计事实", "审计证据"))]
        trails[k] = found
        sub.add(f"audit.trail.{k}", "pass" if trails[k] else "warn", f"{k}：{len(trails[k])} 个", trails[k][:20])
    # evidence: run checks quietly into files
    def run_quiet(func, argv):
        old = sys.stdout
        sys.stdout = io.StringIO()
        try:
            rc = func(argv)
        except Exception as e:
            rc = -1; print(f"ERR {e}", file=sys.stderr)
        finally:
            captured = sys.stdout.getvalue()
            sys.stdout = old
        return rc, captured

    # ledger
    rc, cap = run_quiet(cmd_ledger, argparse.Namespace(project=str(proj), file=None, out=None, scan_new=True))
    ledger_data = json.loads(cap) if cap.strip().startswith("{") else {"error": "ledger output parse failed"}
    # forms
    rc2, cap2 = run_quiet(cmd_forms, argparse.Namespace(project=str(proj), out=None))
    forms_data = json.loads(cap2) if cap2.strip().startswith("{") else {"error": "forms output parse failed"}
    # deliver
    rc3, cap3 = run_quiet(cmd_deliver, argparse.Namespace(project=str(proj), file=None, out=None))
    deliver_data = json.loads(cap3) if cap3.strip().startswith("{") else {"error": "deliver output parse failed"}
    # main doc for text/cite: prefer active drafts (not 附件/_work/_archive), then largest
    docs = [x for x in inv if x["path"].lower().endswith((".docx", ".md")) and not any(s in x["path"] for s in ("交接单", "任务诊断卡", "项目参数卡", "审计", "避雷", "设定问题清单", "修改单"))]
    def _main_rank(x):
        p = x["path"]
        bad = any(seg in p for seg in ("附件", "_work", "_archive", "_backup", "_tmp", "_build", "_extract", "_incoming", "审稿", "审查", "评审", "评分", "检查", "审阅", "回执"))
        return (1 if bad else 0, 0 if p.lower().endswith(".docx") else 1)
    # newest first, then preference (active docx before md / attachments / intermediate / review docs)
    docs.sort(key=lambda x: x.get("mtime", ""), reverse=True)
    docs.sort(key=_main_rank)
    text_scan = None; cite_data = None; maindoc = None
    if docs:
        maindoc = docs[0]["path"]
        rc4, cap4 = run_quiet(cmd_text, argparse.Namespace(file=str(proj / maindoc), text_cmd="scan", avoid=None, out=None))
        try: text_scan = json.loads(cap4)
        except Exception: text_scan = None
        rc5, cap5 = run_quiet(cmd_cite, argparse.Namespace(file=str(proj / maindoc), cite_cmd="reconcile", out=None))
        try: cite_data = json.loads(cap5)
        except Exception: cite_data = None
    # routes evidence: consider project-local, parent/root, and guide copies; prefer newest last_check; flag stale/conflicting copies
    cands = [Path(args.routes)] if args.routes else []
    bases = [proj] + list(proj.parents)[:3]
    for b in bases:
        for c in (b / "routes.local.md", b / "指南" / "routes.local.md"):
            if c not in cands:
                cands.append(c)
    route_cands = []
    seen_r = set()
    for c in cands:
        if not c.exists():
            continue
        rp = str(c.resolve())
        if rp in seen_r:
            continue
        seen_r.add(rp)
        try:
            t, kv = _parse_routes(c)
            sm = re.search(r"smoke_coverage\s*(?:[：:]|\|)?\s*\**\s*(\d+)\s*/\s*(\d+)", t)
            kv2 = dict(kv)
            if sm:
                kv2["smoke_coverage"] = f"{sm.group(1)}/{sm.group(2)}"
            route_cands.append({
                "file": str(c), "mtime": _dt.datetime.fromtimestamp(c.stat().st_mtime).isoformat(timespec="seconds"),
                "fields": {k: kv2.get(k) for k in ("skill_version", "last_check", "last_update_check", "entry_model", "smoke_coverage", "web_access", "agent_teams")},
                "has_smoke_coverage": bool(sm), "has_entry_model": "entry_model" in t,
                "has_failure_note": bool(re.search(r"decision-model-preview", t) and re.search(r"失败", t)),
            })
        except Exception:
            pass
    route_cands.sort(key=lambda rc: ((rc["fields"].get("last_check") or ""), rc["mtime"]), reverse=True)
    if route_cands:
        routes_info = dict(route_cands[0])
        routes_info["candidates"] = [{"file": r["file"], "last_check": r["fields"].get("last_check"), "skill_version": r["fields"].get("skill_version"),
                                      "smoke_coverage": r["fields"].get("smoke_coverage"), "has_smoke_coverage": r["has_smoke_coverage"],
                                      "has_entry_model": r["has_entry_model"]} for r in route_cands]
        conflicts = [r for r in route_cands[1:] if (r["fields"].get("last_check") != routes_info["fields"].get("last_check")
                                                    or r["fields"].get("skill_version") != routes_info["fields"].get("skill_version")
                                                    or r["has_smoke_coverage"] != routes_info["has_smoke_coverage"])]
        routes_info["conflicts"] = [r["file"] for r in conflicts]
        if conflicts:
            sub.add("audit.routes", "warn", f"发现 {len(route_cands)} 份路由表且状态不一致：主用 {routes_info['file']}（last_check={routes_info['fields'].get('last_check')}, skill={routes_info['fields'].get('skill_version')}, smoke={routes_info['fields'].get('smoke_coverage')}）；另见陈旧/冲突：" + "；".join(f"{r['file']}（last_check={r['fields'].get('last_check')}, skill={r['fields'].get('skill_version')}, smoke={r['fields'].get('smoke_coverage')}）" for r in conflicts) + "。请审计确认以哪份为准、旧表是否应作废", [{"primary": routes_info["file"], "conflicts": routes_info["conflicts"]}])
        else:
            sub.add("audit.routes", "pass", f"路由表 {len(route_cands)} 份，状态一致；主用 {routes_info['file']}（smoke={routes_info['fields'].get('smoke_coverage')}）")
    else:
        routes_info = {"file": None, "fields": {}, "has_smoke_coverage": False, "has_entry_model": False, "candidates": [], "conflicts": []}
        sub.add("audit.routes", "unknown", "未找到路由表（项目/上级/指南）")
    # evidence composite
    def _dbreak(d):
        rs = d.get("results", []) if isinstance(d, dict) else []
        return {"no_pdf": sum(r.get("status") == "warn" and "无同名 PDF" in r.get("message", "") for r in rs),
                "similarity_warn": sum(r.get("status") == "warn" and "相似度" in r.get("message", "") for r in rs)}
    db = _dbreak(deliver_data)
    ev = {"generated_at": now_iso(), "project": str(proj), "files": inv, "trails": trails,
          "ledger": ledger_data, "forms": forms_data, "deliver": deliver_data, "deliver_breakdown": db,
          "main_doc": maindoc, "text_scan": text_scan, "cite": cite_data, "routes": routes_info}
    (outdir / "audit_evidence.json").write_text(json.dumps(ev, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # human fact sheet
    def st(d):
        if not isinstance(d, dict): return "unknown"
        s = d.get("summary", {})
        return f"pass {s.get('pass',0)} / fail {s.get('fail',0)} / warn {s.get('warn',0)} / unknown {s.get('unknown',0)}"
    rt_line = (f"- 路由表：主用 {routes_info.get('file') or '未找到'}；last_check={(routes_info.get('fields') or {}).get('last_check')}；"
               f"skill={(routes_info.get('fields') or {}).get('skill_version')}；smoke_coverage={'有' if routes_info.get('has_smoke_coverage') else '无'}"
               f"（{((routes_info.get('fields') or {}).get('smoke_coverage') or '—')}）；entry_model={'有' if routes_info.get('has_entry_model') else '无'}")
    if routes_info.get("candidates") and len(routes_info["candidates"]) > 1:
        rt_line += f"；共 {len(routes_info['candidates'])} 份路由表"
        if routes_info.get("conflicts"):
            rt_line += "；**冲突/陈旧**：" + "；".join(f"`{Path(x).relative_to(proj.parent) if str(x).startswith(str(proj.parent)) else x}`" for x in routes_info["conflicts"])
    lines = ["# 审计事实表（程序生成；只列事实与定位，不代作审计结论）", "",
             f"- 生成时间：{now_iso()}", f"- 项目：`{proj}`", f"- 文件清单：{len(inv)} 个（见 `files_manifest.json`）",
             f"- 留痕文件：任务诊断卡 {len(trails['任务诊断卡'])}｜项目参数卡 {len(trails['项目参数卡'])}｜交接单 {len(trails['交接单'])}｜审计报告 {len(trails['审计报告'])}｜避雷清单 {len(trails['避雷清单'])}｜台账 {len(trails['文件状态台账'])}",
             "", "## 各检查摘要", "",
             f"- 文件状态台账：{st(ledger_data)}", f"- 表单：{st(forms_data)}",
             f"- 交付（Word/PDF）：{st(deliver_data)}（无同名 PDF {db['no_pdf']}；相似度提示 {db['similarity_warn']}）",
             f"- 文本扫描（{maindoc or '—'}）：{st(text_scan) if text_scan else '未执行'}", f"- 引文对账（{maindoc or '—'}）：{st(cite_data) if cite_data else '未执行'}",
             rt_line,
             "", "## 留痕清单", ""]
    for k, v in trails.items():
        lines.append(f"- {k}（{len(v)}）：" + ("；".join(f"`{x}`" for x in v[:8]) if v else "**无记录**"))
    lines += ["", "## 使用边界", "",
              "- 本表是**事实包**：供 LW-0 独立审计者引用；程序不判断合规结论、不替代 G 门与语义审稿。",
              "- fail/unknown 项须由审计者复核；文件清单含 sha256，可作版本—审稿覆盖与外部改动比对基线。", ""]
    (outdir / "audit_facts.md").write_text("\n".join(lines), encoding="utf-8")
    sub.add("audit.outputs", "pass", f"证据包已写：{outdir / 'audit_evidence.json'}；事实表：{outdir / 'audit_facts.md'}", [{"main_doc": maindoc, "routes": routes_info.get("file")}])
    return sub.emit(outdir / "audit_pack_report.json", {"audit_out": str(outdir)}, exit_by_summary=False)


# ----------------------------------------------------------------------------- main
def main(argv=None):
    ap = argparse.ArgumentParser(prog="hlw.py", description="学件坞本地确定性检核器（zero-LLM；只给事实）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    # text
    p = sub.add_parser("text"); tsub = p.add_subparsers(dest="text_cmd", required=True)
    ps = tsub.add_parser("stats"); ps.add_argument("file"); ps.add_argument("--out")
    ps = tsub.add_parser("scan"); ps.add_argument("file"); ps.add_argument("--avoid"); ps.add_argument("--out")
    # cite
    p = sub.add_parser("cite"); csub = p.add_subparsers(dest="cite_cmd", required=True)
    for name in ("reconcile", "fields"):
        ps = csub.add_parser(name); ps.add_argument("file"); ps.add_argument("--out")
    # ledger
    p = sub.add_parser("ledger"); lsub = p.add_subparsers(dest="ledger_cmd", required=True)
    ps = lsub.add_parser("check"); ps.add_argument("project"); ps.add_argument("--file"); ps.add_argument("--scan-new", action="store_true"); ps.add_argument("--out")
    # forms
    p = sub.add_parser("forms"); fsub = p.add_subparsers(dest="forms_cmd", required=True)
    ps = fsub.add_parser("check"); ps.add_argument("project"); ps.add_argument("--out")
    # deliver
    p = sub.add_parser("deliver"); dsub = p.add_subparsers(dest="deliver_cmd", required=True)
    ps = dsub.add_parser("check"); ps.add_argument("project"); ps.add_argument("--file"); ps.add_argument("--out")
    # assets
    p = sub.add_parser("assets"); asub = p.add_subparsers(dest="assets_cmd", required=True)
    ps = asub.add_parser("index"); ps.add_argument("dir"); ps.add_argument("--out")
    # route
    p = sub.add_parser("route"); rsub = p.add_subparsers(dest="route_cmd", required=True)
    ps = rsub.add_parser("check"); ps.add_argument("--file", default="routes.local.md"); ps.add_argument("--out")
    # ruleslint
    p = sub.add_parser("ruleslint"); p.add_argument("--skill"); p.add_argument("--out")
    # audit
    p = sub.add_parser("audit"); asub2 = p.add_subparsers(dest="audit_cmd", required=True)
    ps = asub2.add_parser("pack"); ps.add_argument("project"); ps.add_argument("--routes"); ps.add_argument("--out")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "text":
            return cmd_text(args)
        if args.cmd == "cite":
            return cmd_cite(args)
        if args.cmd == "ledger":
            return cmd_ledger(args)
        if args.cmd == "forms":
            return cmd_forms(args)
        if args.cmd == "deliver":
            return cmd_deliver(args)
        if args.cmd == "assets":
            return cmd_assets(args)
        if args.cmd == "route":
            return cmd_route(args)
        if args.cmd == "ruleslint":
            return cmd_ruleslint(args)
        if args.cmd == "audit":
            return cmd_audit(args)
    except Exception as e:
        print(json.dumps({"tool": "hlw", "command": args.cmd, "error": str(e),
                          "trace": traceback.format_exc(limit=3)}, ensure_ascii=False, indent=2))
        return 2
    return 2


if __name__ == "__main__":
    sys.exit(main())
