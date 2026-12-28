#!/usr/bin/env node
/**
 * hlw meter — 按角色/会话统计 DSH 会话日志的 token 与步数（只读；不调用模型；不折算金额）
 * Usage: node hlw_meter.mjs [--sessions DIR] [--since YYYY-MM-DD] [--until YYYY-MM-DD]
 *                            [--top N] [--warn-steps N] [--warn-tokens N] [--out FILE]
 * Default sessions: %USERPROFILE%\.dsh\sessions
 * Role attribution: subagent descriptor label starting with LW-<n|R>; otherwise "unlabeled".
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import zlib from 'node:zlib';

function arg(name, def) {
  const i = process.argv.indexOf('--' + name);
  if (i >= 0 && i + 1 < process.argv.length) return process.argv[i + 1];
  return def;
}
const SESSIONS = arg('sessions', path.join(os.homedir(), '.dsh', 'sessions'));
const SINCE = arg('since', null);
const UNTIL = arg('until', null);
const TOP = parseInt(arg('top', '15'), 10);
const WARN_STEPS = parseInt(arg('warn-steps', '40'), 10);
const WARN_TOKENS = parseInt(arg('warn-tokens', '5000000'), 10);
const OUT = arg('out', null);

function listSessionFiles(root) {
  const out = [];
  if (!fs.existsSync(root)) return out;
  for (const group of fs.readdirSync(root, { withFileTypes: true })) {
    if (!group.isDirectory()) continue;
    const gdir = path.join(root, group.name);
    let subs = [];
    try { subs = fs.readdirSync(gdir, { withFileTypes: true }); } catch { continue; }
    for (const s of subs) {
      if (!s.isDirectory()) continue;
      for (const v of ['session.v4.jsonl.zstd', 'session.v5.jsonl.zstd', 'session.v3.jsonl.zstd']) {
        const f = path.join(gdir, s.name, v);
        if (fs.existsSync(f)) { out.push({ id: s.name, group: group.name, file: f }); break; }
      }
    }
  }
  return out;
}

const files = listSessionFiles(SESSIONS);
const rows = [];
let skipped = 0;
let totalAll = { n: 0, steps: 0, turns: 0, totalTokens: 0, input: 0, output: 0, cacheRead: 0, cacheWrite: 0 };
const ZMAGIC = Buffer.from([0x28, 0xb5, 0x2f, 0xfd]);
function decompressSession(file) {
  // DSH appends one zstd frame per flush → concatenated frames; zstdDecompressSync only decodes the first frame.
  if (typeof zlib.zstdDecompressSync !== 'function') throw new Error('当前 Node 不支持 zstd（需 Node 22.15+/23+）');
  const buf = fs.readFileSync(file);
  const offs = [];
  let pos = 0;
  while ((pos = buf.indexOf(ZMAGIC, pos)) >= 0) { offs.push(pos); pos += 4; }
  if (offs.length === 0) throw new Error('未找到 zstd 帧');
  let out = '';
  for (let k = 0; k < offs.length; k++) {
    const end = k + 1 < offs.length ? offs[k + 1] : buf.length;
    try { out += zlib.zstdDecompressSync(buf.subarray(offs[k], end)).toString('utf8'); } catch { /* 伪 magic 或坏帧：跳过，下次重试 */ }
  }
  if (!out) throw new Error('zstd 帧解码为空');
  return out;
}
for (const { id, group, file } of files) {
  let text;
  try {
    text = decompressSession(file);
  } catch (e) { skipped++; continue; }
  const row = { id, group, createdAt: null, parent: null, label: null, model: null, provider: null,
    nSteps: 0, nTurns: 0, totalInput: 0, totalOutput: 0, totalCacheRead: 0, totalCacheWrite: 0, totalTokens: 0 };
  let taskText = '';
  let fallbackText = '';
  for (const ln of text.split(/\r?\n/)) {
    if (!ln) continue;
    let o; try { o = JSON.parse(ln); } catch { continue; }
    // role inference inputs (same spirit as the reference report; only for statistics)
    if (o.type === 'user/message' && o.data && Array.isArray(o.data.content)) {
      for (const part of o.data.content) {
        if (part && part.type === 'text' && part.text && !part.text.startsWith('<system-reminder>') && !part.text.startsWith('The following')) {
          const t = part.text.replace(/^Agent lead sent a message:\s*/i, '');
          if (t.length > taskText.length) taskText = t;
        }
      }
    }
    if (o.type === 'agent/inbox/spliced' && o.data && Array.isArray(o.data.inserted)) {
      for (const m of o.data.inserted) {
        if (m && m.role === 'user' && Array.isArray(m.content)) {
          for (const p of m.content) {
            if (p && p.type === 'text' && p.text) {
              const t = p.text.replace(/^Agent lead sent a message:\s*/i, '');
              if (t.length > taskText.length && !t.startsWith('Agent lead sent a message:') && !t.includes('<skill_content')) taskText = t;
              if (!fallbackText && !p.text.includes('<skill_content') && !p.text.startsWith('The following') && !p.text.startsWith('Your final answer') && !p.text.startsWith('Agent lead sent a message:') && p.text.trim().length > 20) fallbackText = p.text;
            }
          }
        }
      }
    }
    if (o.type === 'session') {
      row.createdAt = o.createdAt || null; row.parent = o.parentSession || null;
    } else if (o.type === 'subagent/descriptor') {
      row.label = o.data && o.data.label || null;
    } else if (o.type === 'model/selection') {
      row.model = o.data && o.data.model || null; row.provider = o.data && o.data.provider || null;
    } else if (o.type === 'turn/start') { row.nTurns++; }
    else if (o.type === 'step/start') { row.nSteps++; }
    else {
      const u = o.data && o.data.usage;
      if (u) {
        row.totalInput += u.inputTokens || 0; row.totalOutput += u.outputTokens || 0;
        row.totalCacheRead += u.cacheReadTokens || 0; row.totalCacheWrite += u.cacheWriteTokens || 0;
        row.totalTokens += u.totalTokens || 0;
      }
      if (o.type === 'assistant/message') {
        const src = o.data && o.data.message && o.data.message.source;
        if (src) { if (!row.model && src.model) row.model = src.model; if (!row.provider && src.provider) row.provider = src.provider; }
      }
    }
  }
  let role = roleOf(row.label);
  let roleBasis = role ? 'label' : '';
  if (!role) {
    let taskPart = '';
    const gt = taskText.lastIndexOf('<gateway_task>');
    if (gt >= 0) taskPart = taskText.slice(gt);
    else if (/^\s*(你是学件坞的|角色[：:])/.test(taskText)) taskPart = taskText;
    else taskPart = fallbackText || taskText;
    if (taskPart) {
      let m = taskPart.match(/(?:角色[：:]\s*|你是学件坞的\s*)(LW-(?:\d+|R))/i);
      if (!m) m = taskPart.match(/(LW-(?:\d+|R))\s*[A-Za-z]*\s*(?:角色|MethodFit|DraftSmith|RedTeam|Proof|VenueFit|LitMap|SourceCritic|Question|Dock)/);
      if (m && /学件坞|角色|gateway_task/.test(taskPart)) { role = m[1].toUpperCase(); roleBasis = 'inferred'; }
    }
  }
  row.role = role || null;
  row.role_basis = roleBasis || 'unlabeled';
  const day = row.createdAt ? new Date(row.createdAt).toISOString().slice(0, 10) : null;
  if (SINCE && (!day || day < SINCE)) continue;
  if (UNTIL && (!day || day > UNTIL)) continue;
  rows.push(row);
  totalAll.n++; totalAll.steps += row.nSteps; totalAll.turns += row.nTurns; totalAll.totalTokens += row.totalTokens;
  totalAll.input += row.totalInput; totalAll.output += row.totalOutput; totalAll.cacheRead += row.totalCacheRead; totalAll.cacheWrite += row.totalCacheWrite;
}

function roleOf(label) {
  if (!label) return null;
  const m = label.match(/^LW-(\d+|R)/i);
  return m ? 'LW-' + m[1].toUpperCase() : null;
}
const roles = {};
const lw = rows.filter(r => r.role);
for (const r of lw) {
  const role = r.role;
  const a = roles[role] || (roles[role] = { role, n: 0, steps: 0, turns: 0, totalTokens: 0, input: 0, output: 0, cacheRead: 0, cacheWrite: 0 });
  a.n++; a.steps += r.nSteps; a.turns += r.nTurns; a.totalTokens += r.totalTokens;
  a.input += r.totalInput; a.output += r.totalOutput; a.cacheRead += r.totalCacheRead; a.cacheWrite += r.totalCacheWrite;
}
const roleList = Object.values(roles).sort((a, b) => b.totalTokens - a.totalTokens);
const roleBasis = { label: rows.filter(r => r.role_basis === 'label').length, inferred: rows.filter(r => r.role_basis === 'inferred').length, unlabeled: rows.filter(r => r.role_basis === 'unlabeled').length };
const warn = rows.filter(r => (r.role || r.role_basis !== 'unlabeled') && (r.nSteps > WARN_STEPS || r.totalTokens > WARN_TOKENS))
  .map(r => ({ id: r.id, label: r.label || '(unlabeled)', role: r.role, steps: r.nSteps, totalTokens: r.totalTokens, model: r.model, createdAt: r.createdAt }));
const top = rows.slice().sort((a, b) => b.totalTokens - a.totalTokens).slice(0, TOP).map(r => ({
  id: r.id, label: r.label || '(unlabeled)', role: r.role, role_basis: r.role_basis, steps: r.nSteps, turns: r.nTurns,
  totalTokens: r.totalTokens, output: r.totalOutput, cacheRead: r.totalCacheRead, model: r.model, createdAt: r.createdAt,
}));
const out = {
  tool: 'hlw', command: 'meter', generated_at: new Date().toISOString(),
  sessions_root: SESSIONS, since: SINCE, until: UNTIL, session_files: files.length, scanned: rows.length, skipped,
  totals_all: totalAll, lw_totals: { n: lw.length, steps: lw.reduce((s, r) => s + r.nSteps, 0), totalTokens: lw.reduce((s, r) => s + r.totalTokens, 0),
    output: lw.reduce((s, r) => s + r.totalOutput, 0), cacheRead: lw.reduce((s, r) => s + r.totalCacheRead, 0) },
  by_role: roleList, role_basis: roleBasis, top_sessions: top, budget_warnings: { thresholds: { steps: WARN_STEPS, totalTokens: WARN_TOKENS }, items: warn },
  note: '只统计日志 usage（多帧 zstd 逐帧解码）；角色优先按 label（LW-*），否则从任务文本推断（role_basis=inferred）；推断失败归 unlabeled、不计入 by_role；不折算金额。',
};
const text = JSON.stringify(out, null, 2);
if (OUT) { fs.mkdirSync(path.dirname(path.resolve(OUT)), { recursive: true }); fs.writeFileSync(OUT, text + '\n', 'utf8'); }
process.stdout.write(text + '\n');
