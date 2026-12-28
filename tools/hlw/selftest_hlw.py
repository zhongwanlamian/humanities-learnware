#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hlw selftest: build tiny fixtures in a temp dir, run every command, assert JSON + exit semantics."""
import json, os, subprocess, sys, tempfile, hashlib, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
HLW = HERE / "hlw.py"
PY = sys.executable
results = []


def run(*args, expect=None):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
    p = subprocess.run([PY, str(HLW), *args], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    try:
        data = json.loads(p.stdout)
    except Exception:
        data = {"_raw": p.stdout[:500], "_err": p.stderr[:500]}
    if expect is not None and p.returncode != expect:
        results.append((False, f"{' '.join(args[:2])} rc={p.returncode} expected {expect}; {str(data)[:300]}"))
    else:
        results.append((True, f"{' '.join(args[:2])} rc={p.returncode}"))
    return p.returncode, data


def statuses(data):
    return {r["check_id"]: r["status"] for r in data.get("results", [])}


def make_docx(path, text, cite=False, refs=None, with_ref_field=False):
    import docx
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    d = docx.Document()
    p = d.add_paragraph()
    p.add_run("本文测试")
    if cite:
        r = p.add_run("[1]")
        r.font.superscript = True
        p.add_run("论点。")
    else:
        p.add_run(text)
    if with_ref_field:
        # complex field: begin / instrText REF / separate / result / end
        r1 = p.add_run(); fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "begin"); r1._r.append(fc)
        r2 = p.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = " REF _Ref1 \\r \\h "; r2._r.append(it)
        r3 = p.add_run(); fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "separate"); r3._r.append(fc)
        p.add_run("1")
        r5 = p.add_run(); fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "end"); r5._r.append(fc)
        bm = OxmlElement("w:bookmarkStart"); bm.set(qn("w:id"), "1"); bm.set(qn("w:name"), "_Ref1"); p._p.append(bm)
    if refs is not None:
        d.add_paragraph("参考文献")
        for i, ref in enumerate(refs, 1):
            d.add_paragraph(f"[{i}] {ref}")
    d.save(str(path))


def make_pdf(path, text):
    import fitz
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Test PDF", fontsize=12)
    doc.save(str(path))
    doc.close()


def main():
    tmp = Path(tempfile.mkdtemp(prefix="hlw_selftest_"))
    proj = tmp / "proj"
    proj.mkdir()
    # 1) markdown fixture
    md = proj / "paper.md"
    md.write_text("本文测试<sup>[1]</sup>论点。研究表明该问题重要。待核内容。\n\n## 参考文献\n\n[1] 张三. 测试文献. 2024.\n", encoding="utf-8")
    rc, d = run("cite", "reconcile", str(md), expect=0)
    assert statuses(d).get("cite.reconcile") == "pass", statuses(d)
    rc, d = run("cite", "fields", str(md), expect=0)
    rc, d = run("text", "stats", str(md), expect=0)
    assert d["summary"]["pass"] >= 1
    rc, d = run("text", "scan", str(md), expect=0)
    assert statuses(d).get("text.scan") == "warn", statuses(d)
    # 1b) merged cells must be counted once (regression: GC-unsafe id() dedupe dropped cells)
    import docx as _docx
    mx = proj / "merged.docx"
    md_ = _docx.Document(); md_.add_paragraph("正文")
    tb = md_.add_table(rows=2, cols=2)
    tb.cell(0, 0).text = "合并单元格测试"; tb.cell(1, 0).merge(tb.cell(0, 0))
    tb.cell(0, 1).text = "右侧"; tb.cell(1, 1).text = "底部"
    md_.save(str(mx))
    rc, d = run("text", "stats", str(mx), expect=0)
    han = d["results"][0]["evidence"][0]["han_chars"]
    assert han == 13, f"merged-cell han={han} (expected 13: 正文2+合并单元格测试7+右侧2+底部2)"
    # 2) docx with superscript + REF field + references
    dx = proj / "paper.docx"
    make_docx(dx, "", cite=True, refs=["李四. 测试文献. 2025."], with_ref_field=True)
    rc, d = run("cite", "reconcile", str(dx), expect=0)
    assert statuses(d).get("cite.reconcile") == "pass", statuses(d)
    rc, d = run("cite", "fields", str(dx), expect=0)
    assert statuses(d).get("cite.ref_fields") == "pass", statuses(d)
    make_pdf(dx.with_suffix(".pdf"), "x")
    # 3) deliver: docx+pdf pair (text may differ; just ensure command runs & structured)
    rc, d = run("deliver", "check", str(proj), expect=None)
    assert isinstance(d.get("results"), list)
    # 4) ledger
    (proj / "a.txt").write_text("alpha", encoding="utf-8")
    (proj / "b.txt").write_text("beta", encoding="utf-8")
    def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
    led = [{"path": "a.txt", "size": 5, "sha256": sha(proj / "a.txt"), "writer": "assistant"},
           {"path": "b.txt", "size": 4, "sha256": sha(proj / "b.txt"), "writer": "assistant"}]
    (proj / "文件状态台账.json").write_text(json.dumps(led, ensure_ascii=False), encoding="utf-8")
    rc, d = run("ledger", "check", str(proj), "--scan-new", expect=0)
    assert d["summary"]["fail"] == 0, statuses(d)
    (proj / "b.txt").write_text("beta-changed", encoding="utf-8")
    rc, d = run("ledger", "check", str(proj), expect=1)
    assert d["summary"]["fail"] >= 1
    # 4b) nested ledger auto-discovery (ledger in a subdirectory, mapping format)
    nested = tmp / "nested"
    (nested / "sub").mkdir(parents=True)
    (nested / "sub" / "x.txt").write_text("nested", encoding="utf-8")
    (nested / "sub" / "文件状态台账.json").write_text(json.dumps({"x.txt": {"size": 6, "sha256": sha(nested / "sub" / "x.txt")}}), encoding="utf-8")
    rc, d = run("ledger", "check", str(nested), expect=0)
    assert d["summary"]["fail"] == 0 and any(r["check_id"] == "ledger.exists" and r["status"] == "pass" for r in d["results"]), d["summary"]
    # 5) forms
    (proj / "任务诊断卡-P0.md").write_text("# 任务诊断卡\n\n| 字段 | 内容 |\n|---|---|\n| 任务一句话 | 测试任务 |\n| 阶段 | P5 |\n| 学科支路 | 社科实证 |\n| 交付物 | 测试稿 |\n| 验收标准 | 通过 |\n| 本轮机选学件 | LW-5 |\n", encoding="utf-8")
    (proj / "交接单-P5.md").write_text("# 交接单\n\n```\nfrom / to：LW-5 → LW-6\n```\n\n## 输入清单\n\n- 正文\n\n## 已定结论\n\n- 结论\n\n## 未决问题\n\n- 无\n\n## 材料缺口披露\n\n- 无\n\n## 禁止事项\n\n- 无\n\n## 验收标准\n\n- 通过\n", encoding="utf-8")
    (proj / "交接单-P6.md").write_text("# 交接单\n\n```\nfrom / to：LW-5 → LW-6\n```\n\n**输入清单**\n\n- 正文\n\n**已定结论（≤3 条）**\n\n- 结论\n\n**未决问题（由谁解决）**\n\n- 无\n\n**材料缺口披露**\n\n- 无\n\n**禁止事项**\n\n- 无\n\n**验收标准**\n\n- 通过\n", encoding="utf-8")
    (proj / "交接单-P7.md").write_text("# 交接单 · P7 审稿（LW-5 → LW-6）\n\n方向：LW-5 DraftSmith → LW-6 RedTeam\n\n**输入清单**\n\n- 正文\n\n**已定结论（≤3 条）**\n\n- 结论\n\n**未决问题（逐条指派）**\n\n- 无\n\n**材料缺口披露**\n\n- 无\n\n**禁止事项**\n\n- 无\n\n**验收标准**\n\n- 通过\n", encoding="utf-8")
    rc, d = run("forms", "check", str(proj), expect=0)
    st = statuses(d)
    assert any(k.startswith("forms.diagnosis") and v == "pass" for k, v in st.items()), st
    assert any(k.startswith("forms.handoff") and v == "pass" for k, v in st.items()), st
    assert st.get("forms.handoff.交接单-P6.md") == "pass", st
    assert st.get("forms.handoff.交接单-P7.md") == "pass", st
    # 6) assets
    rc, d = run("assets", "index", str(proj), expect=0)
    assert d.get("file_count", 0) >= 3
    # 6b) 审计任务单 must not be counted as an audit report trail
    (proj / "审计任务单-20261228.md").write_text("# 审计任务单\n\n占位样例。\n", encoding="utf-8")
    # 7) route
    rt = proj / "routes.local.md"
    rt.write_text("# routes\n\n```yaml\nskill_version: 0.14.0\nlast_check: 2026-12-28\nlast_update_check: 2026-12-28\nentry_model: qianwen/qwen4-max\nweb_access: yes\nagent_teams: yes\n```\n\n| 字段 | 值 |\n|---|---|\n| smoke_coverage | **9/9**（通过 8，失败 1） |\n\n- 可用路线 8 条\n", encoding="utf-8")
    rc, d = run("route", "check", "--file", str(rt), expect=0)
    assert d["summary"]["unknown"] == 0 and d["summary"]["warn"] == 0, statuses(d)
    # 8) audit pack
    outdir = proj / "_hlw"
    rc, d = run("audit", "pack", str(proj), "--out", str(outdir), expect=0)
    for name in ("audit_evidence.json", "audit_facts.md", "files_manifest.json"):
        assert (outdir / name).exists(), name
    ev = json.loads((outdir / "audit_evidence.json").read_text(encoding="utf-8"))
    assert ev["routes"]["has_smoke_coverage"] is True and ev["routes"]["fields"].get("smoke_coverage") == "9/9", ev["routes"]
    assert ev["trails"]["审计报告"] == [], ev["trails"]["审计报告"]
    assert ev["deliver_breakdown"]["no_pdf"] >= 1
    # 8b) stale project-local route table must be flagged as conflict while newer root/guide route is primary
    (proj / "指南").mkdir(exist_ok=True)
    (proj / "指南" / "routes.local.md").write_text("# stale copy\n\n```yaml\nskill_version: 0.13.21\nlast_check: 2026-12-01\nlast_update_check: 2026-12-01\nentry_model: old/model\n```\n", encoding="utf-8")
    rc, d = run("audit", "pack", str(proj), "--out", str(outdir), expect=0)
    ev = json.loads((outdir / "audit_evidence.json").read_text(encoding="utf-8"))
    assert ev["routes"]["fields"].get("smoke_coverage") == "9/9", ev["routes"]
    assert len(ev["routes"]["candidates"]) >= 2 and len(ev["routes"]["conflicts"]) == 1, ev["routes"].get("conflicts")
    assert any(r["check_id"] == "audit.routes" and r["status"] == "warn" for r in d["results"]), [r["check_id"] + ":" + r["status"] for r in d["results"]]
    # 9) ruleslint on this skill
    rc, d = run("ruleslint", "--skill", str(HERE.parent), expect=None)
    lint_rc = rc
    ok = sum(1 for x, _ in results if x)
    for good, msg in results:
        print(("PASS " if good else "FAIL ") + msg)
    print(f"selftest: {ok}/{len(results)} checks passed; ruleslint rc={lint_rc}")
    if any(not good for good, _ in results):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
