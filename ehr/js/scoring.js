/* Answer key and scoring (Stage 6).

   Every charting task of a time point (tasksAt in charting.js) is compared with the scenario's answer-key
   entries for it (entries with "task", the primary nurse's charting). The student's entry for a task is the
   one charted for a time inside that time point (a late entry is one written at a later time point); for a
   medication, the entry for the same dose (row and due time).

   Points, per task: charted on time 1 point (late ½), plus 1 point for each check that matches the key
   (vital sign values, assessment findings, risk scale items, medication status, dose, time and the
   assessment before it, …). Checks with ok = null are shown side by side only (no points). An assessment
   finding the key lists under "avoid" costs a point if marked. Written work (notes, SBAR, care plans,
   teaching, handoff) also gets an instructor rating (Met / Partly met / Not met) in the review page.

   Key entries can carry "scoring": { expect: { system: ["finding|alternative", …] } or [findings],
   avoid: same shape, accept: [problems, disciplines or topics], acceptRegex, priority: [numbers],
   acceptStatus: ["Given", "Held"], learners: [...], methods: [any of] }.

   Scoring reads clock.scenario and work (the student in this browser, or a submission loaded in the
   instructor's review page: withSubmission). */

const LATE_CREDIT = 0.5;
const WRITTEN_TYPES = ['note', 'sbar', 'careplan', 'cp-eval', 'ipcp', 'teaching', 'handoff'];
const RATINGS = [['Met', 2], ['Partly met', 1], ['Not met', 0]];
const SCORE_CATEGORIES = [
  ['chart', 'Assessment and charting'],
  ['meds', 'Medications and orders'],
  ['plan', 'Communication and care planning'],
  ['checkpoint', 'Clinical judgment checkpoints'],
  ['written', 'Written work (instructor rating)']
];

function taskCategory(type) {
  const t = type.split(':')[0];
  if (t === 'mar' || t === 'ack' || t === 'transfusion') return 'meds';
  if (t === 'checkpoint') return 'checkpoint';
  if (WRITTEN_TYPES.includes(t)) return 'plan';
  return 'chart';
}

// The time point whose window (after the previous time point, up to this one) holds a chart time.
function windowOf(m) {
  const s = clock.scenario;
  for (let i = 0; i < s.timePoints.length; i++) if (m > previousMinutes(s, i) && m <= nowMinutes(s, i)) return i;
  return -1;
}

/* ---------- Entries in chart form (the same shape as the scenario's entries) ---------- */
function chartFormOf(e) {
  const base = clock.scenario;
  const s = { vitals: [], assessments: [], nursingNotes: [], riskScores: [], io: [], glucose: [], respiratory: [],
    lines: (base.lines || []).map(l => ({ ...l, checks: [] })), mar: (base.mar || []).map(r => ({ ...r, admin: [] })) };
  extKeyLists().forEach(k => { s[k] = []; });
  addToChart(s, e);
  for (const k of Object.keys(s)) {
    if (k === 'lines') { const l = s.lines.find(x => x.checks.length); if (l) return { ...l.checks[0], lineName: l.name }; continue; }
    if (k === 'mar') { const r = s.mar.find(x => x.admin.length); if (r) return { ...r.admin[0], row: r }; continue; }
    if (s[k].length) return s[k][0];
  }
  return null;
}

function vitalsText(o) {
  return [o.t != null && `T ${o.t}° C`, o.p != null && `P ${o.p} beats/min`, o.rr != null && `RR ${o.rr} breaths/min`,
    o.sbp != null && `BP ${o.sbp}/${o.dbp} mm Hg`, o.spo2 != null && `SpO₂ ${o.spo2}%`, o.o2, o.pain != null && `pain ${o.pain}/10`].filter(Boolean).join(', ');
}

function planProblem(id) {
  const raw = (clock.scenario.carePlans || []).find(p => p.id === id);
  if (raw) return raw.problem;
  const mine = work.entries.find(e => e.id === id && e.type === 'careplan');
  return mine ? mine.data.problem : 'Care plan';
}

// [label, text] lines that describe an entry (a key entry, or chartFormOf a student entry).
function entryLines(type, o) {
  if (!o) return [];
  const t = type.split(':')[0];
  const list = v => (Array.isArray(v) ? v.join(', ') : v || '');
  if (t === 'vitals') return [['Vital signs', vitalsText(o)]];
  if (t === 'assessment') return (o.systems || []).map(([sys, text]) => [sys, text]);
  if (t === 'note' || t === 'sbar') return [[o.title || 'Note', o.text]];
  if (t === 'io') return [[o.kind === 'intake' ? 'Intake' : 'Output', `${o.route} ${o.amount} mL${o.note ? ` (${o.note})` : ''}`]];
  if (t === 'glucose') return [['Glucose', `${o.value} mmol/L${o.note ? ` · ${o.note}` : ''}`]];
  if (t === 'line') return [[o.lineName || 'IV site', o.text]];
  if (t === 'respiratory') return [['Respiratory', o.text]];
  if (t.startsWith('risk-')) {
    const r = riskTotal(o);
    return [...o.items.map(it => [it[0], `${it[1]} (${it[2]})`]), ['Total', `${r.total} · ${r.band}`]];
  }
  if (t === 'mar') {
    const row = o.row && o.row.name ? o.row : null;
    return [['Medication', `${row ? `${row.name} (${/^\d/.test(row.dose) ? row.dose : row.dose.toLowerCase()}): ` : ''}${String(o.status || '').toLowerCase()}${o.for ? `, ${o.for} dose` : ''}`], ['Details', o.note || '']];
  }
  if (t === 'careplan') return [['Problem', `${o.problem} (priority ${o.priority})`], ['Related to', o.relatedTo], ['As evidenced by', o.evidence], ['Goal', o.goal],
    ...(o.interventions || []).map((iv, i) => [`Intervention ${i + 1}`, `${iv[0]} Rationale: ${iv[1]}`])];
  if (t === 'cp-eval') return [['Care plan', planProblem(o.plan)], ['Goal', o.status], ['Evidence', o.text], ['Next', o.next], ['Revision', o.revision]];
  if (t === 'ipcp') return [['Discipline', o.discipline], ['Communicated by', o.communication], ['Problem', o.problem], ['Shared goal', o.goal], ['Plan', o.plan]];
  if (t === 'teaching') return [['Topic', o.topic], ['Learners', list(o.learners)], ['Readiness', list(o.readiness)], ['Barriers', o.barriers], ['Methods', list(o.methods)],
    ['What was taught', o.content], ['Response', list(o.response)], ['Learner said or did', o.evaluation], ['Follow-up', o.followUp]];
  if (t === 'transfusion') return transfusionLines(o);
  if (t === 'newborn') return newbornLines(o);
  if (t === 'handoff') {
    const fmt = HANDOFF_FORMATS[reportFormat(o)];
    return [['Format', `${reportFormat(o)} · to the ${String(o.to || 'evening nurse').toLowerCase()}`], o.severity ? ['Illness severity', o.severity] : null,
      ...fmt.fields.map(([name, label]) => [label, o[name]]), ['Read-back', o.synthesis ? 'Yes' : 'Not recorded']].filter(Boolean);
  }
  return [];
}

/* ---------- Checks: one comparison per scored detail ---------- */
const norm = v => String(v == null ? '' : v).toLowerCase().replace(/[^a-z0-9.]+/g, ' ').trim();
const fmtVal = (v, unit) => (v == null || v === '' ? 'not charted' : `${v}${unit || ''}`);

function chipChecks(sc, chosen) {
  // chosen: { system: [findings] } (or { '': [findings] } for a flat list)
  const out = [];
  const asMap = v => (Array.isArray(v) ? { '': v } : v || {});
  Object.entries(asMap(sc.expect)).forEach(([sys, items]) => items.forEach(item => {
    const alts = item.split('|');
    const got = (chosen[sys] || []).filter(x => alts.includes(x));
    out.push({ label: `${sys ? `${sys}: ` : ''}${alts.join(' or ')}`, key: 'Found', mine: got.length ? 'Marked' : 'Not marked', ok: got.length > 0 });
  }));
  Object.entries(asMap(sc.avoid)).forEach(([sys, items]) => items.forEach(item => {
    if ((chosen[sys] || []).includes(item)) out.push({ label: `${sys ? `${sys}: ` : ''}${item}`, key: 'Not a finding now', mine: 'Marked', ok: false });
  }));
  return out;
}

function rawLatest(list, m) {
  const shownList = (list || []).filter(e => minutesOf(e) <= m).sort(byTime);
  return shownList[shownList.length - 1] || null;
}

const SCORE_CHECKS = {
  vitals(key, e) {
    const d = e ? e.data : {};
    const out = [];
    const num = (label, k, unit, tol) => { if (key[k] != null) out.push({ label, key: fmtVal(key[k], unit), mine: fmtVal(d[k], unit), ok: d[k] != null && Math.abs(d[k] - key[k]) <= (tol || 0) }); };
    num('Temperature', 't', '° C', 0.1); num('Pulse', 'p', ' beats/min'); num('Respirations', 'rr', ' breaths/min');
    if (key.sbp != null) out.push({ label: 'Blood pressure', key: `${key.sbp}/${key.dbp} mm Hg`, mine: d.sbp != null ? `${d.sbp}/${d.dbp} mm Hg` : 'not charted', ok: d.sbp === key.sbp && d.dbp === key.dbp });
    num('SpO₂', 'spo2', '%');
    if (key.o2) out.push({ label: 'Oxygen', key: key.o2, mine: e ? d.o2 || 'Room air' : 'not charted', ok: !!e && norm(d.o2 || 'Room air') === norm(key.o2) });
    num('Pain', 'pain', '/10');
    return out;
  },
  assessment(key, e) {
    const chosen = {};
    ((e && e.data.systems) || []).forEach(x => { chosen[x.name] = x.findings || []; });
    return chipChecks(key.scoring || {}, chosen);
  },
  line(key, e) { return chipChecks(key.scoring || {}, { '': (e && e.data.findings) || [] }); },
  io(key, e) {
    const d = e ? e.data : {};
    return [
      { label: 'Kind', key: `${key.kind === 'intake' ? 'Intake' : 'Output'}: ${key.route}`, mine: e ? `${d.kind === 'intake' ? 'Intake' : 'Output'}: ${d.route}` : 'not charted', ok: !!e && d.kind === key.kind && d.route === key.route },
      { label: 'Amount', key: `${key.amount} mL`, mine: fmtVal(d.amount, ' mL'), ok: d.amount === key.amount },
      key.note ? { label: 'Description', key: key.note, mine: d.note || '—', ok: null } : null
    ].filter(Boolean);
  },
  glucose(key, e) {
    const d = e ? e.data : {};
    return [{ label: 'Glucose', key: `${key.value} mmol/L`, mine: fmtVal(d.value, ' mmol/L'), ok: d.value != null && Math.abs(d.value - key.value) < 0.05 }];
  },
  risk(key, e) {
    const tool = RISK_TOOLS[/morse/i.test(key.tool) ? 'morse' : 'braden'];
    const out = key.items.map((it, i) => {
      const c = e ? tool.items[i][1][e.data.choices[i]] : null;
      return { label: it[0], key: `${it[1]} (${it[2]})`, mine: c ? `${c[0]} (${c[1]})` : 'not scored', ok: !!c && c[1] === it[2] };
    });
    const kt = riskTotal(key);
    const mt = e ? riskTotal(chartFormOf(e)) : null;
    out.push({ label: 'Total', key: `${kt.total} · ${kt.band}`, mine: mt ? `${mt.total} · ${mt.band}` : 'not scored', ok: null });
    return out;
  },
  mar(key, e, row) {
    const d = e ? e.data : {};
    const sc = key.scoring || {};
    const accept = sc.acceptStatus || [key.status];
    const out = [{ label: 'Given or held', key: accept.join(' or '), mine: e ? d.status : 'not documented', ok: !!e && accept.includes(d.status) }];
    if (e && d.status === 'Given' && key.status === 'Given') {
      if (key.for) {
        const slot = minutesOf({ day: key.day, time: key.for });
        out.push({ label: 'Time', key: `within ${MAR_WINDOW_MIN} minutes of ${key.for}`, mine: e.time, ok: Math.abs(minutesOf(e) - slot) <= MAR_WINDOW_MIN });
      }
      const s = clock.scenario;
      if (row.scale) {
        const g = rawLatest(s.glucose, minutesOf(e));
        const units = g ? expectedUnits(row, g.value) : null;
        if (units != null) out.push({ label: 'Dose', key: `${units} units (glucose ${g.value} mmol/L)`, mine: d.dose || 'not recorded', ok: d.units === units });
      }
      const a = d.assess || {};
      (row.assess || []).forEach(k => {
        if (k === 'bp') { const v = rawLatest(s.vitals.filter(x => x.sbp != null), minutesOf(e)); if (v) out.push({ label: 'Blood pressure before the dose', key: `${v.sbp}/${v.dbp} mm Hg`, mine: a.sbp != null ? `${a.sbp}/${a.dbp} mm Hg` : 'not recorded', ok: a.sbp === v.sbp && a.dbp === v.dbp }); }
        if (k === 'glucose') { const g = rawLatest(s.glucose, minutesOf(e)); if (g) out.push({ label: 'Glucose before the dose', key: `${g.value} mmol/L`, mine: fmtVal(a.glucose, ' mmol/L'), ok: a.glucose != null && Math.abs(a.glucose - g.value) < 0.05 }); }
      });
      if (row.site === 'subcut') out.push({ label: 'Injection site', key: 'any subcutaneous site, recorded', mine: d.site || 'not recorded', ok: !!d.site });
      out.push({ label: 'Safety alerts', key: 'none overridden', mine: d.override ? `Overridden: ${d.override} (${(d.alerts || []).join(' ')})` : 'none overridden', ok: !d.override });
    }
    if (e && d.status === 'Held') out.push({ label: 'Hold reason', key: key.status === 'Held' ? key.note : '—', mine: `${d.reason || ''}${d.providerNotified ? '; provider notified' : ''}`, ok: null });
    return out;
  },
  careplan(key, e) {
    const d = e ? e.data : {};
    const sc = key.scoring || {};
    const accept = sc.accept || [key.problem];
    const pri = sc.priority || [key.priority];
    return [
      { label: 'Priority problem', key: accept.join(' or '), mine: d.problem || 'not written', ok: !!e && accept.some(p => norm(p) === norm(d.problem)) },
      { label: 'Priority', key: pri.join(' or '), mine: e ? String(d.priority) : '—', ok: !!e && pri.includes(Number(d.priority)) }
    ];
  },
  'cp-eval'(key, e) {
    const d = e ? e.data : {};
    const plan = (clock.scenario.carePlans || []).find(p => p.id === key.plan);
    const accept = (plan && plan.scoring && plan.scoring.accept) || [planProblem(key.plan)];
    return [
      { label: 'Plan evaluated', key: accept.join(' or '), mine: e ? planProblem(d.plan) : 'not written', ok: !!e && accept.some(p => norm(p) === norm(planProblem(d.plan))) },
      { label: 'Goal', key: key.status, mine: d.status || '—', ok: null },
      { label: 'Next', key: key.next, mine: d.next || '—', ok: null }
    ];
  },
  ipcp(key, e) {
    const d = e ? e.data : {};
    const accept = (key.scoring && key.scoring.accept) || [key.discipline];
    return [
      { label: 'Discipline', key: accept.join(' or '), mine: d.discipline || 'not written', ok: !!e && accept.includes(d.discipline) },
      { label: 'Communicated by', key: key.communication, mine: d.communication || '—', ok: null }
    ];
  },
  teaching(key, e) {
    const d = e ? e.data : {};
    const sc = key.scoring || {};
    const accept = sc.accept || [key.topic];
    const re = sc.acceptRegex ? new RegExp(sc.acceptRegex, 'i') : null;
    const learners = sc.learners || key.learners || [];
    const methods = sc.methods || [];
    const out = [{ label: 'Topic', key: key.topic, mine: d.topic || 'not written', ok: !!e && (accept.some(t => norm(t) === norm(d.topic)) || !!(re && re.test(d.topic || ''))) }];
    if (learners.length) out.push({ label: 'Learners', key: learners.join(' and '), mine: (d.learners || []).join(', ') || '—', ok: !!e && learners.every(x => (d.learners || []).includes(x)) });
    if (methods.length) out.push({ label: 'Checked understanding', key: methods.join(' or '), mine: (d.methods || []).join(', ') || '—', ok: !!e && methods.some(x => (d.methods || []).includes(x)) });
    out.push({ label: 'Response', key: (key.response || []).join(', '), mine: (d.response || []).join(', ') || '—', ok: null });
    return out;
  },
  transfusion(key, e) {
    const d = e ? e.data : {};
    const sc = key.scoring || {};
    const out = [{ label: 'Product', key: key.product, mine: d.product || 'not recorded', ok: !!e && d.product === key.product }];
    const vit = (label, k) => {
      const kv = key[k];
      if (!kv) return;
      const mv = d[k] || {};
      const ok = !!e && Object.keys(kv).every(x => mv[x] != null && Math.abs(mv[x] - kv[x]) <= (x === 't' ? 0.1 : 0));
      out.push({ label, key: txVitalsText(kv), mine: txVitalsText(d[k]) || 'not recorded', ok });
    };
    vit('Vital signs before', 'pre');
    vit('Vital signs at 15 minutes', 'at15');
    out.push(...chipChecks({ expect: { 'Checks': sc.checks || key.checks || [] } }, { 'Checks': d.checks || [] }));
    out.push({ label: 'Reaction', key: key.reaction, mine: d.reaction || 'not recorded', ok: !!e && d.reaction === key.reaction });
    if (key.reaction === 'Suspected reaction') {
      out.push(...chipChecks({ expect: { 'Signs': sc.signs || key.signs || [] }, avoid: { 'Signs': sc.avoidSigns || [] } }, { 'Signs': d.signs || [] }));
      out.push(...chipChecks({ expect: { 'Actions': sc.actions || key.actions || [] }, avoid: { 'Actions': sc.avoidActions || [] } }, { 'Actions': d.actions || [] }));
    }
    return out;
  },
  newborn(key, e) {
    const d = e ? e.data : {};
    const sc = key.scoring || {};
    const out = [];
    const exact = (label, k, unit) => { if (key[k] == null || key[k] === '') return; out.push({ label, key: `${key[k]}${unit}`, mine: d[k] != null && d[k] !== '' ? `${d[k]}${unit}` : 'not recorded', ok: !!e && String(d[k]) === String(key[k]) }); };
    exact('Weight', 'weight', ' g');
    exact('Feeding', 'feedMethod', '');
    exact('Wet diapers', 'voids', '');
    exact('Stools', 'stools', '');
    exact('Jaundice reaches', 'jaundice', '');
    const ex = sc.expect || {}, av = sc.avoid || {};
    const mine = { Feeding: d.feeding || [], Findings: d.findings || [], Phototherapy: d.photo || [] };
    out.push(...chipChecks({ expect: { Feeding: ex.Feeding || [], Findings: ex.Findings || [], Phototherapy: ex.Phototherapy || [] }, avoid: av }, mine));
    return out;
  },
  handoff(key, e) {
    const want = handoffFormat();
    return [{ label: 'Format', key: want, mine: e ? reportFormat(e.data) : 'not given', ok: !!e && reportFormat(e.data) === want }];
  }
};

function checksFor(type, key, e, row) {
  const t = type.split(':')[0];
  if (t.startsWith('risk-')) return SCORE_CHECKS.risk(key, e);
  return SCORE_CHECKS[t] ? SCORE_CHECKS[t](key, e, row) : [];
}

/* ---------- Key entries and the student's entries for a task ---------- */
function keyEntriesFor(task, i) {
  const s = clock.scenario;
  const id = s.timePoints[i].id;
  const [type, rowId] = task.type.split(':');
  if (type === 'mar') { const row = marRowById(s, rowId); return row ? row.admin.filter(a => a.task === id && !a.optional) : []; }
  if (type === 'line') {
    const out = [];
    (s.lines || []).forEach((l, li) => (l.checks || []).forEach(c => { if (c.task === id && !c.optional) out.push({ ...c, line: li, lineName: l.name }); }));
    return out;
  }
  const out = [];
  [...KEY_LISTS, ...extKeyLists()].forEach(k => (s[k] || []).forEach(e => { if (e.task === id && !e.optional && taskTypeOf(k, e) === type) out.push(e); }));
  return out.sort(byTime);
}

function candidatesFor(task, i, key) {
  const [type, rowId] = task.type.split(':');
  return work.entries.filter(e => {
    if (e.error || e.type !== type) return false;
    if (type === 'mar') return e.data.row === rowId && (key && key.for ? e.data.for === key.for : windowOf(minutesOf(e)) === i);
    if (type === 'line' && key && e.data.line !== key.line) return false;
    return windowOf(minutesOf(e)) === i;
  });
}

/* ---------- Scoring a task, a time point, the whole shift ---------- */
function scoreTask(task, i) {
  const s = clock.scenario;
  const tpId = s.timePoints[i].id;
  const type = task.type;
  const base = { key: `${tpId}|${type}`, tp: i, type, label: task.label, category: taskCategory(type), written: WRITTEN_TYPES.includes(type.split(':')[0]) };
  if (type === 'ack') {
    const targets = ackTargetsAt(i);
    const checks = targets.map(t => { const a = ackEntry(t.key); return { label: t.label, key: 'Acknowledged', mine: a ? (a.tp > i ? `Acknowledged late (${fmtWhen(a)})` : 'Acknowledged') : 'Not acknowledged', ok: !!a, late: !!a && a.tp > i }; });
    const earned = checks.reduce((n, c) => n + (c.ok ? (c.late ? LATE_CREDIT : 1) : 0), 0);
    const done = checks.filter(c => c.ok).length;
    return { ...base, status: done === 0 ? 'missing' : checks.some(c => c.late) ? 'late' : done < checks.length ? 'partial' : 'on-time', earned, possible: checks.length, items: [{ checks }] };
  }
  if (type.startsWith('checkpoint:')) {
    const id = type.slice(11);
    const sc = checkpointScore(id) || { score: 0, max: 0 };
    const cp = checkpointById(id);
    const max = sc.max || (cp ? cp.questions.length : 0);
    const rec = checkpointRecord(id);
    return { ...base, status: checkpointDone(id) ? 'on-time' : rec ? 'partial' : 'missing', earned: sc.score, possible: max || 1, items: [], checkpoint: id };
  }
  const keys = keyEntriesFor(task, i);
  const row = type.startsWith('mar:') ? marRowById(s, type.slice(4)) : null;
  const used = new Set();
  let earned = 0, possible = 0;
  const items = keys.map(key => {
    const cands = candidatesFor(task, i, key).filter(e => !used.has(e.id));
    const km = minutesOf(key);
    const pickScore = e => (type === 'io' && (e.data.kind !== key.kind || e.data.route !== key.route) ? 10000 : 0) + Math.abs(minutesOf(e) - km);
    const mine = cands.sort((a, b) => pickScore(a) - pickScore(b))[0] || null;
    if (mine) used.add(mine.id);
    const late = !!mine && (mine.tp > i);
    const checks = checksFor(type, key, mine, row);
    const scored = checks.filter(c => c.ok !== null);
    earned += (mine ? (late ? LATE_CREDIT : 1) : 0) + scored.filter(c => c.ok).length;
    possible += 1 + scored.length;
    return { keyEntry: key, mine, late, checks };
  });
  const found = items.filter(x => x.mine);
  const status = !items.length ? 'on-time' : !found.length ? 'missing' : found.length < items.length ? 'partial' : found.some(x => x.late) ? 'late' : 'on-time';
  return { ...base, status, earned, possible: possible || 1, items };
}

// The whole shift (time points 0..last reached), with category averages.
function scoreShift(lastTp) {
  const s = clock.scenario;
  const upTo = lastTp == null ? clock.tp : lastTp;
  const tps = s.timePoints.slice(0, upTo + 1).map((tp, i) => ({ tp, index: i, tasks: tasksAt(i).map(t => scoreTask(t, i)) }));
  const all = tps.flatMap(x => x.tasks);
  const cats = {};
  SCORE_CATEGORIES.forEach(([id]) => { cats[id] = { list: [], pct: null }; });
  all.forEach(t => cats[t.category].list.push(t.earned / t.possible));
  Object.values(cats).forEach(c => { if (c.list.length) c.pct = c.list.reduce((a, b) => a + b, 0) / c.list.length; });
  const counts = { total: all.length, onTime: all.filter(t => t.status === 'on-time').length, late: all.filter(t => t.status === 'late').length,
    partial: all.filter(t => t.status === 'partial').length, missing: all.filter(t => t.status === 'missing').length };
  const overrides = work.entries.filter(e => !e.error && e.type === 'mar' && e.data.override);
  return { tps, all, cats, counts, overrides, errors: work.entries.filter(e => e.error).length, lateEntries: work.entries.filter(e => !e.error && e.late).length, reached: upTo };
}

// Written-work ratings (instructor): { taskKey: 0|1|2 } → category percentage.
function applyRatings(result, ratings) {
  const written = result.all.filter(t => t.written);
  const rated = written.filter(t => ratings && ratings[t.key] != null);
  result.cats.written = { list: rated.map(t => ratings[t.key] / 2), pct: rated.length ? rated.reduce((a, t) => a + ratings[t.key] / 2, 0) / rated.length : null, rated: rated.length, of: written.length };
  return result;
}

function overallPct(result, opts = {}) {
  const vals = SCORE_CATEGORIES.map(([id]) => id).filter(id => !(opts.hideCheckpoints && id === 'checkpoint')).map(id => result.cats[id] && result.cats[id].pct).filter(v => v != null);
  return vals.length ? vals.reduce((a, b) => a + b, 0) / vals.length : null;
}

const pctText = v => (v == null ? '—' : `${Math.round(v * 100)}%`);
const STATUS_TEXT = { 'on-time': 'Done', late: 'Late', partial: 'Partly done', missing: 'Not done' };

/* ---------- Checkpoint answers in words ---------- */
function plainText(html) {
  return String(html || '').replace(/<br\s*\/?>/gi, '\n').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, '’').replace(/&amp;/g, '&').trim();
}

function describeAnswer(q, a) {
  a = a || {};
  if (['select_all', 'multiple_choice', 'select_n', 'trend'].includes(q.type)) {
    const picked = (q.options || []).filter((o, i) => a[i] === true).map(o => o.text);
    const correct = (q.options || []).filter(o => o.correct).map(o => o.text);
    return { mine: picked.length ? picked : ['No answer'], key: correct };
  }
  if (q.type === 'matrix_mc' || q.type === 'matrix_mr') {
    const cols = q.matrix.columns || [];
    const rows = q.matrix.rows || [];
    const val = (r, i) => (q.type === 'matrix_mc' ? (a[i] != null ? cols[a[i]] : 'no answer') : ((a[i] || []).map(c => cols[c]).join(', ') || 'no answer'));
    const keyVal = r => (q.type === 'matrix_mc' ? cols[r.correctIndex] : (r.correctIndices || []).map(c => cols[c]).join(', '));
    return { mine: rows.map((r, i) => `${r.text}: ${val(r, i)}`), key: rows.map(r => `${r.text}: ${keyVal(r)}`) };
  }
  if (['dropdown_cloze', 'dyad', 'triad'].includes(q.type) && q.cloze) {
    const dds = q.cloze.dropdowns || [];
    return { mine: dds.map((d, i) => (a[i] != null && d.options[a[i]] ? d.options[a[i]].text : 'no answer')), key: dds.map(d => (d.options.find(o => o.correct) || {}).text || '') };
  }
  return { mine: ['See the answers in the player'], key: [] };
}

/* ---------- Small helpers shared by the debrief and the review page ---------- */
function checkIcon(ok) {
  return ok === true ? '<span class="ck ck-ok" aria-label="matches">✓</span>' : ok === false ? '<span class="ck ck-no" aria-label="does not match">✗</span>' : '<span class="ck ck-info" aria-label="compare">·</span>';
}

function kvHTML(lines) {
  const list = lines.filter(l => l && l[1] != null && l[1] !== '');
  return list.length ? `<dl class="kv">${list.map(([k, v]) => `<dt>${escapeHTML(k)}</dt><dd>${escapeHTML(v)}</dd>`).join('')}</dl>` : '<p class="ehr-subtle">Nothing charted.</p>';
}

// One task, compared with the key. opts: { instructor, ratings, comments, hideCheckpoint }
function taskReviewHTML(t, opts = {}) {
  const pct = t.earned / t.possible;
  const head = `<div class="rv-head"><h3>${escapeHTML(t.label)}</h3><span class="status-chip ${t.status === 'on-time' ? 'status-active' : t.status === 'missing' ? 'status-hold' : 'status-new'}">${STATUS_TEXT[t.status]}</span>
    ${t.checkpoint && opts.hideCheckpoint ? '' : `<span class="rv-score">${Math.round(t.earned * 10) / 10} of ${t.possible} points · ${pctText(pct)}</span>`}</div>`;
  let body = '';
  if (t.checkpoint) {
    const cp = checkpointById(t.checkpoint);
    const rec = checkpointRecord(t.checkpoint) || {};
    body = opts.hideCheckpoint ? '<p class="ehr-subtle">Your instructor reviews the checkpoint answers (exam conditions).</p>' : cp.questions.map((q, qi) => {
      const sc = (rec.scores || {})[qi];
      const d = describeAnswer(q.question, (rec.answers || {})[qi]);
      return `<div class="rv-q"><p><strong>Question ${qi + 1}</strong> · ${escapeHTML(CJ_STEP_NAMES[q.step] || '')}${sc ? ` · ${sc.score} of ${sc.max} points` : ' · not answered'}</p>
        <p class="ehr-subtle">${escapeHTML(plainText(q.question.stem)).slice(0, 400)}</p>
        <div class="rv-cols"><div><span class="rv-col-head">${opts.instructor ? 'Student' : 'Your answer'}</span><ul>${d.mine.map(x => `<li>${escapeHTML(x)}</li>`).join('')}</ul></div>
        <div><span class="rv-col-head">Answer key</span><ul>${d.key.map(x => `<li>${escapeHTML(x)}</li>`).join('')}</ul></div></div></div>`;
    }).join('');
  } else if (t.type === 'ack') {
    body = `<div class="table-wrap"><table class="ehr-table rv-checks"><tbody>${t.items[0].checks.map(c => `<tr><td>${escapeHTML(c.label)}</td><td>${escapeHTML(c.mine)}</td><td>${checkIcon(c.ok)}</td></tr>`).join('')}</tbody></table></div>`;
  } else {
    body = t.items.map(it => {
      const mineLines = it.mine ? entryLines(t.type, chartFormOf(it.mine)) : null;
      const keyLines = entryLines(t.type, t.type.startsWith('mar:') ? { ...it.keyEntry, row: marRowById(clock.scenario, t.type.slice(4)) } : it.keyEntry);
      const table = list => `<div class="table-wrap"><table class="ehr-table rv-checks"><thead><tr><th scope="col">Check</th><th scope="col">${opts.instructor ? 'Student' : 'You'}</th><th scope="col">Answer key</th><th scope="col"><span class="visually-hidden">Match</span></th></tr></thead>
        <tbody>${list.map(c => `<tr><td>${escapeHTML(c.label)}</td><td>${escapeHTML(c.mine)}</td><td>${escapeHTML(c.key)}</td><td>${checkIcon(c.ok)}</td></tr>`).join('')}</tbody></table></div>`;
      // Long lists (an assessment): what does not match first, the matching details folded away.
      const okList = it.checks.filter(c => c.ok === true);
      const rest = it.checks.filter(c => c.ok !== true);
      const checks = !it.checks.length ? '' : it.checks.length <= 8 || !okList.length ? table(it.checks)
        : `${rest.length ? table(rest) : ''}<details class="rv-more"${rest.length ? '' : ' open'}><summary>${okList.length} ${okList.length === 1 ? 'detail matches' : 'details match'} the answer key</summary>${table(okList)}</details>`;
      return `${checks}<div class="rv-cols">
        <div><span class="rv-col-head">${opts.instructor ? 'Student' : 'You'}${it.mine ? ` · ${escapeHTML(fmtWhen(it.mine))}${it.late ? ' · late entry' : ''}` : ''}</span>${mineLines ? kvHTML(mineLines) : '<p class="ehr-subtle">Not charted.</p>'}</div>
        <div><span class="rv-col-head">Primary nurse (answer key) · ${escapeHTML(fmtWhen(it.keyEntry))}</span>${kvHTML(keyLines)}</div></div>`;
    }).join('') || '<p class="ehr-subtle">No answer-key entry.</p>';
  }
  let rating = '';
  if (t.written) {
    if (opts.instructor) {
      const r = opts.ratings ? opts.ratings[t.key] : null;
      rating = `<div class="rv-rate" role="group" aria-label="Rating for ${escapeHTML(t.label)}"><span class="field-label">Your rating of the written work</span>
        <div class="chips">${RATINGS.map(([label, v]) => `<label class="chip"><input type="radio" name="rate-${escapeHTML(t.key)}" value="${v}" data-rate="${escapeHTML(t.key)}"${r === v ? ' checked' : ''}><span>${label}</span></label>`).join('')}
        <button type="button" class="link-btn" data-rate-clear="${escapeHTML(t.key)}">Clear</button></div>
        <label class="field"><span class="field-label">Comment for the student (optional)</span><input type="text" data-comment="${escapeHTML(t.key)}" value="${escapeHTML((opts.comments || {})[t.key] || '')}" autocomplete="off"></label></div>`;
    } else rating = '<p class="ehr-subtle">Your instructor also rates the written part (clear, complete, accurate, professional).</p>';
  }
  return `<article class="card rv-task">${head}${body}${rating}</article>`;
}
