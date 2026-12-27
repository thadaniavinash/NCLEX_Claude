/* Student charting (Stage 2): the student charts what they find at the bedside, and the chart shows it.

   The student is a nursing student working with the client's primary nurse. Scenario entries that carry
   "task": "<time point id>" are the primary nurse's version of what the student charts at that time point:
   chartScenario() leaves them out of the chart (they are the answer key, compared in Stage 6) and puts
   the student's own entries in. Every page draws from chartScenario(), so totals, flags, the Summary
   tiles and the flowsheet all use the student's charting.

   Student work is saved in the same browser record as the clock (clock.js), on every save, with the
   unsaved form kept as a draft while typing. "Download a backup" writes it to a file; "Restore" reads it
   back. Nothing is sent anywhere. */

const YOU = 'You (student nurse)';

const work = { entries: [], drafts: {}, checkpoints: {}, student: null, submissions: [], rev: 0 };

/* ---------- Forms' building blocks (generic, not tied to one scenario) ---------- */
const ASSESSMENT_SYSTEMS = [
  ['Neurological', ['Alert', 'Oriented to person, place and time', 'Drowsy', 'Confused', 'Restless', 'Moves all limbs', 'Weakness', 'Speech clear', 'Headache', 'Dizziness', 'Paresthesia (numbness or tingling)']],
  ['Respiratory', ['Unlaboured', 'Laboured', 'Accessory muscle use', 'Breath sounds clear', 'Crackles', 'Wheezes', 'Diminished breath sounds', 'Bronchial breath sounds', 'Productive cough', 'Dry cough', 'Dyspnea', 'Oxygen in use']],
  ['Cardiovascular', ['Regular rhythm', 'Irregular rhythm', 'Tachycardic', 'Capillary refill under 3 seconds', 'Capillary refill 3 seconds or more', 'Peripheral pulses palpable', 'Peripheral pulses weak', 'No edema', 'Edema', 'Jugular venous distension', 'Fistula thrill and bruit present', 'Fistula thrill or bruit absent']],
  ['Gastrointestinal', ['Bowel sounds present', 'Abdomen soft, non-tender', 'Tolerating diet', 'Poor appetite', 'Nausea', 'Vomiting', 'Gingival bleeding', 'Glossitis (smooth, sore tongue)', 'Melena or hematochezia']],
  ['Genitourinary', ['Voiding', 'Urine pale yellow', 'Urine dark amber', 'Oliguria (decreased urine output)', 'Urinary catheter', 'Hematuria']],
  ['Musculoskeletal', ['Full range of motion', 'Limited range of motion', 'Joint swelling', 'Joint warm to touch', 'Muscle weakness', 'Steady gait', 'Unsteady gait', 'On bed rest']],
  ['Integumentary', ['Warm', 'Hot', 'Cool', 'Dry', 'Diaphoretic', 'Flushed', 'Pale', 'Mottled', 'Fingers or toes dusky', 'Jaundice', 'Ecchymosis', 'Petechiae', 'Oozing at puncture sites', 'Mucous membranes moist', 'Mucous membranes dry', 'Skin intact', 'IV site without erythema or edema']],
  ['Incision or wound', ['Incision edges approximated', 'Incision oozing', 'Dressing dry and intact', 'Dressing saturated', 'Drain in place', 'Drain output bloody']],
  ['Postpartum', ['Fundus firm, midline', 'Fundus boggy', 'Fundus above the umbilicus', 'Lochia light or moderate', 'Lochia heavy', 'Clots passed', 'Perineum intact']],
  ['Pain', ['No pain', 'Pain on deep breathing', 'Chest pain', 'Arthralgia (joint pain)', 'Bone or limb pain', 'Back pain', 'Abdominal pain', 'Groin pain', 'Pain relieved by medication']],
  ['Psychosocial', ['Calm', 'Anxious', 'Fatigued', 'Family at the bedside', 'Coping']]
];

const O2_DEVICES = [
  ['Room air', ''],
  ['Nasal cannula', 'NC'],
  ['Simple face mask', 'Face mask'],
  ['Non-rebreather mask', 'Non-rebreather'],
  ['High-flow nasal cannula', 'High-flow']
];

const IO_ROUTES = { intake: ['Oral', 'Tube feeding', 'IV (not on a pump)'], output: ['Urine', 'Emesis', 'Stool', 'Drain', 'Blood loss (weighed)', 'Dialysis (fluid removed)'] };

const LINE_FINDINGS = ['No erythema', 'No edema', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact', 'Erythema', 'Edema', 'Pain at the site', 'Leaking', 'Dressing loose or wet'];

// Risk tools: items with [option text, score]. Bands as in the scenario's own scores.
const RISK_TOOLS = {
  morse: {
    name: 'Morse fall scale',
    bands: [[0, 24, 'Low risk'], [25, 44, 'Moderate risk'], [45, 125, 'High risk']],
    items: [
      ['History of falling', [['No', 0], ['Yes, in the past 3 months', 25]]],
      ['Secondary diagnosis', [['No', 0], ['Yes', 15]]],
      ['Ambulatory aid', [['None, bed rest or nurse assists', 0], ['Crutches, cane or walker', 15], ['Holds on to furniture', 30]]],
      ['IV or heparin lock', [['No', 0], ['Yes', 20]]],
      ['Gait', [['Normal, bed rest or wheelchair', 0], ['Weak', 10], ['Impaired', 20]]],
      ['Mental status', [['Knows own limits', 0], ['Overestimates or forgets limits', 15]]]
    ]
  },
  braden: {
    name: 'Braden scale',
    lowIsRisk: true,
    bands: [[6, 9, 'Very high risk'], [10, 12, 'High risk'], [13, 14, 'Moderate risk'], [15, 18, 'Mild risk'], [19, 23, 'No risk']],
    items: [
      ['Sensory perception', [['Completely limited', 1], ['Very limited', 2], ['Slightly limited', 3], ['No impairment', 4]]],
      ['Moisture', [['Constantly moist', 1], ['Very moist', 2], ['Occasionally moist', 3], ['Rarely moist', 4]]],
      ['Activity', [['Bedfast', 1], ['Chairfast', 2], ['Walks occasionally', 3], ['Walks frequently', 4]]],
      ['Mobility', [['Completely immobile', 1], ['Very limited', 2], ['Slightly limited', 3], ['No limitation', 4]]],
      ['Nutrition', [['Very poor', 1], ['Probably inadequate', 2], ['Adequate', 3], ['Excellent', 4]]],
      ['Friction and shear', [['Problem', 1], ['Potential problem', 2], ['No apparent problem', 3]]]
    ]
  }
};

// Each kind of entry: its name, the chart page it shows on, and its form.
const CHART_TYPES = {
  vitals: { label: 'Vital signs', section: 'vitals' },
  assessment: { label: 'Assessment', section: 'vitals' },
  note: { label: 'Nursing note', section: 'nursing' },
  io: { label: 'Intake or output', section: 'tracking' },
  glucose: { label: 'Point-of-care glucose', section: 'vitals' },
  line: { label: 'IV site check', section: 'lines' },
  respiratory: { label: 'Respiratory care', section: 'vitals' },
  'risk-morse': { label: 'Fall risk (Morse)', section: 'vitals' },
  'risk-braden': { label: 'Pressure injury risk (Braden)', section: 'vitals' },
  sbar: { label: 'SBAR call to the provider', section: 'nursing' },
  mar: { label: 'Medication', section: 'mar', noForm: true },      // meds.js
  ack: { label: 'Order acknowledged', section: 'orders', noForm: true } // meds.js
};

/* Kinds of entries added by later files (careplan.js): CHART_TYPES[type] plus FORM_EXT[type] =
   { section (scenario list), form(preset), read(f, errors), fill(form, data, set, check), add(s, e, base),
     summary(d), update(form) }. */
const FORM_EXT = {};
const KEY_LISTS = ['vitals', 'assessments', 'nursingNotes', 'riskScores', 'io', 'glucose', 'respiratory'];
const extKeyLists = () => Object.values(FORM_EXT).map(x => x.section);

/* ---------- Storage ---------- */
function loadWork() {
  const rec = readProgress()[attemptKey()] || {};
  const saved = rec.work || {};
  work.entries = Array.isArray(saved.entries) ? saved.entries.map(cleanEntry).filter(Boolean) : [];
  work.drafts = saved.drafts && typeof saved.drafts === 'object' ? saved.drafts : {};
  work.checkpoints = saved.checkpoints && typeof saved.checkpoints === 'object' ? saved.checkpoints : {};
  work.student = saved.student && typeof saved.student === 'object' ? saved.student : null;
  work.submissions = Array.isArray(saved.submissions) ? saved.submissions : [];
  work.rev++;
}

function saveWork() {
  work.rev++;
  const all = readProgress();
  const key = attemptKey();
  all[key] = { ...(all[key] || {}), tp: clock.tp, version: clock.scenario.version || 1, updatedAt: new Date().toISOString(), work: { entries: work.entries, drafts: work.drafts, checkpoints: work.checkpoints, student: work.student, submissions: work.submissions } };
  clock.savedAt = writeProgress(all) ? new Date() : null;
}

function newEntryId() {
  return 'e' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
}

// Keep only what an entry should hold (used for saved work and restored backups).
function cleanEntry(e) {
  if (!e || typeof e !== 'object' || !CHART_TYPES[e.type]) return null;
  if (!Number.isInteger(e.day) || !/^([01]\d|2[0-3])[0-5]\d$/.test(String(e.time))) return null;
  return {
    id: String(e.id || newEntryId()), type: e.type, day: e.day, time: String(e.time),
    tp: Number.isInteger(e.tp) ? e.tp : 0, late: !!e.late, error: !!e.error, errorReason: e.errorReason ? String(e.errorReason) : '',
    savedAt: String(e.savedAt || ''), editedAt: e.editedAt ? String(e.editedAt) : '',
    data: e.data && typeof e.data === 'object' ? e.data : {}, history: Array.isArray(e.history) ? e.history : []
  };
}

/* ---------- The chart with the student's charting in it ---------- */
let mergedCache = null;

function chartScenario() {
  if (mergedCache && mergedCache.rev === work.rev && mergedCache.base === clock.scenario) return mergedCache.s;
  const s = JSON.parse(JSON.stringify(clock.scenario));
  const notKey = list => (list || []).filter(e => !e.task);
  [...KEY_LISTS, ...extKeyLists()].forEach(k => { s[k] = notKey(s[k]); });
  (s.lines || []).forEach(l => { l.checks = notKey(l.checks); });
  (s.mar || []).forEach(r => { r.admin = notKey(r.admin); });
  work.entries.filter(e => !e.error).forEach(e => addToChart(s, e));
  mergedCache = { rev: work.rev, base: clock.scenario, s };
  return s;
}

function addToChart(s, e) {
  const d = e.data;
  const base = { day: e.day, time: e.time, by: YOU, mine: true, entryId: e.id, late: e.late };
  if (FORM_EXT[e.type]) { FORM_EXT[e.type].add(s, e, base); return; }
  if (e.type === 'vitals') s.vitals.push({ ...base, t: d.t, p: d.p, rr: d.rr, sbp: d.sbp, dbp: d.dbp, spo2: d.spo2, o2: d.o2, pain: d.pain });
  if (e.type === 'assessment') s.assessments.push({ ...base, title: d.title || 'Assessment', systems: (d.systems || []).filter(x => (x.findings || []).length || x.comment).map(x => [x.name, systemText(x)]) });
  if (e.type === 'sbar') s.nursingNotes.push({ ...base, kind: 'sbar', title: `SBAR call to the provider (${d.to || 'provider'})`, text: sbarText(d) });
  if (e.type === 'mar') { const row = (s.mar || []).find(r => r.id === d.row); if (row) row.admin.push({ ...base, status: d.status, for: d.for || undefined, note: marNote(d) }); }
  if (e.type === 'note') s.nursingNotes.push({ ...base, title: d.format === 'DAR' ? `Focus: ${d.focus}` : (d.title || ''), text: noteText(d) });
  if (e.type === 'io') s.io.push({ ...base, kind: d.kind, route: d.route, amount: d.amount, note: d.note || '' });
  if (e.type === 'glucose') s.glucose.push({ ...base, value: d.value, note: d.note || '' });
  if (e.type === 'line' && s.lines && s.lines[d.line]) s.lines[d.line].checks.push({ ...base, text: lineText(d) });
  if (e.type === 'respiratory') (s.respiratory = s.respiratory || []).push({ ...base, text: respiratoryText(d) });
  if (e.type.startsWith('risk-')) {
    const tool = RISK_TOOLS[e.type.slice(5)];
    s.riskScores.push({ ...base, tool: tool.name, bands: tool.bands, lowIsRisk: tool.lowIsRisk, items: tool.items.map((it, i) => { const o = it[1][d.choices[i]] || it[1][0]; return [it[0], o[0], o[1]]; }) });
  }
}

function sentence(text) {
  const t = String(text || '').trim();
  return t && !/[.!?”"]$/.test(t) ? `${t}.` : t;
}

function systemText(x) {
  return [...(x.findings || []).map(sentence), sentence(x.comment)].filter(Boolean).join(' ');
}

function noteText(d) {
  if (d.format === 'DAR') return `Data: ${String(d.data || '').trim()}\nAction: ${String(d.action || '').trim()}\nResponse: ${String(d.response || '').trim()}`;
  return String(d.text || '').trim();
}

function sbarText(d) {
  return ['Situation', 'Background', 'Assessment', 'Recommendation'].map(k => `${k}: ${String(d[k.toLowerCase()] || '').trim()}`).join('\n');
}

function lineText(d) {
  return [...(d.findings || []).map(f => sentence(f)), sentence(d.comment)].filter(Boolean).join(' ');
}

function respiratoryText(d) {
  return [d.spirometer ? `Incentive spirometer ${d.spirometer} mL.` : '', sentence(d.comment)].filter(Boolean).join(' ');
}

function entrySummary(e) {
  const d = e.data;
  if (FORM_EXT[e.type]) return FORM_EXT[e.type].summary(d);
  if (e.type === 'vitals') return [d.t != null && `T ${d.t}° C`, d.p != null && `P ${d.p}`, d.rr != null && `RR ${d.rr}`, d.sbp != null && `BP ${d.sbp}/${d.dbp}`, d.spo2 != null && `SpO₂ ${d.spo2}%`, d.o2, d.pain != null && `pain ${d.pain}/10`].filter(Boolean).join(', ');
  if (e.type === 'assessment') {
    const n = (d.systems || []).filter(x => (x.findings || []).length || x.comment).length;
    return `${d.title || 'Assessment'} (${n} ${n === 1 ? 'system' : 'systems'})`;
  }
  if (e.type === 'note') return (d.format === 'DAR' ? `Focus: ${d.focus}` : (d.title || noteText(d))).slice(0, 90);
  if (e.type === 'io') return `${d.route} ${d.amount} mL`;
  if (e.type === 'sbar') return String(d.situation || '').slice(0, 90);
  if (e.type === 'mar') return marSummary(d);
  if (e.type === 'ack') return `${d.readBack ? 'Read back: ' : ''}${d.label || ''}`.slice(0, 110);
  if (e.type === 'glucose') return `${d.value} mmol/L`;
  if (e.type === 'line') return lineText(d).slice(0, 90);
  if (e.type === 'respiratory') return respiratoryText(d).slice(0, 90);
  if (e.type.startsWith('risk-')) {
    const tool = RISK_TOOLS[e.type.slice(5)];
    return `${tool.name} ${tool.items.reduce((sum, it, i) => sum + ((it[1][d.choices[i]] || [0, 0])[1]), 0)}`;
  }
  return '';
}

/* ---------- Tasks: what to chart at each time point ---------- */
function taskTypeOf(section, e) {
  if (section === 'nursingNotes' && e.kind === 'sbar') return 'sbar';
  if (section === 'riskScores') return /morse/i.test(e.tool) ? 'risk-morse' : 'risk-braden';
  const ext = Object.keys(FORM_EXT).find(t => FORM_EXT[t].section === section);
  if (ext) return ext;
  return { vitals: 'vitals', assessments: 'assessment', nursingNotes: 'note', io: 'io', glucose: 'glucose', lines: 'line', respiratory: 'respiratory' }[section];
}

// [{ type, label }] for one time point, from the scenario's answer-key entries.
function tasksAt(tpIndex) {
  const s = clock.scenario;
  const id = s.timePoints[tpIndex].id;
  const out = [];
  const add = (section, e) => {
    if (e.task !== id || e.optional) return;
    const type = taskTypeOf(section, e);
    if (!type || out.some(t => t.type === type)) return;
    out.push({ type, label: type === 'assessment' ? (e.title || 'Assessment') : CHART_TYPES[type].label });
  };
  [...KEY_LISTS, ...extKeyLists()].forEach(k => (s[k] || []).forEach(e => add(k, e)));
  (s.lines || []).forEach(l => (l.checks || []).forEach(c => add('lines', c)));
  (s.mar || []).forEach(r => (r.admin || []).forEach(a => {
    if (a.task === id && !a.optional && !out.some(t => t.type === `mar:${r.id}`)) out.push({ type: `mar:${r.id}`, slot: a.for || '', label: `${r.name} ${/^\d/.test(r.dose) ? r.dose : `(${r.dose.toLowerCase()})`}: give or hold` });
  }));
  checkpointsAt(tpIndex).forEach(cp => out.push({ type: `checkpoint:${cp.id}`, label: `Checkpoint: ${cp.title}` }));
  const acks = ackTargetsAt(tpIndex);
  if (acks.length) out.push({ type: 'ack', label: `Acknowledge new orders (${acks.length})` });
  const rank = t => { const i = ['ack', 'vitals', 'assessment', 'risk-morse', 'risk-braden', 'line', 'io', 'glucose', 'newborn', 'mar', 'transfusion', 'checkpoint', 'sbar', 'respiratory', 'note', 'careplan', 'cp-eval', 'ipcp', 'teaching', 'handoff'].indexOf(t.type.split(':')[0]); return i < 0 ? 99 : i; };
  return out.sort((a, b) => rank(a) - rank(b));
}

// Done when the student charted that kind of entry for a chart time inside this time point (after the
// previous time point, up to this one; written then or later as a late entry). A medication task is done
// when the dose it names (its due time) is documented as given or held, whenever that was charted.
function taskDone(task, tpIndex) {
  const s = clock.scenario;
  const from = previousMinutes(s, tpIndex);
  const to = nowMinutes(s, tpIndex);
  if (task.type === 'ack') return ackTargetsAt(tpIndex).every(t => isAcknowledged(t.key));
  if (task.type.startsWith('checkpoint:')) return checkpointDone(task.type.slice(11));
  const [type, row] = task.type.split(':');
  if (type === 'mar' && task.slot) return work.entries.some(e => !e.error && e.type === 'mar' && e.data.row === row && e.data.for === task.slot);
  return work.entries.some(e => !e.error && e.type === type && (!row || e.data.row === row) && minutesOf(e) > from && minutesOf(e) <= to);
}

function openTasks(tpIndex) {
  return tasksAt(tpIndex).filter(t => !taskDone(t, tpIndex));
}

/* ---------- Saving an entry ---------- */
function saveEntry(type, data, when, editId) {
  const now = new Date().toISOString();
  const late = minutesOf(when) <= previousMinutes(clock.scenario, clock.tp);
  if (editId) {
    const e = work.entries.find(x => x.id === editId);
    e.history.push({ savedAt: e.editedAt || e.savedAt, day: e.day, time: e.time, data: e.data });
    Object.assign(e, { day: when.day, time: when.time, data, editedAt: now });
  } else {
    work.entries.push({ id: newEntryId(), type, day: when.day, time: when.time, tp: clock.tp, late, error: false, errorReason: '', savedAt: now, editedAt: '', data, history: [] });
    delete work.drafts[type];
  }
  saveWork();
  return editId || work.entries[work.entries.length - 1].id;
}

function markEntryError(id, reason) {
  const e = work.entries.find(x => x.id === id);
  if (!e) return;
  e.error = true;
  e.errorReason = reason || 'Entered in error';
  e.editedAt = new Date().toISOString();
  saveWork();
}

/* ---------- Forms ---------- */
const num = (name, label, attrs, unit) => `<label class="field"><span class="field-label">${label}${unit ? ` <span class="ehr-subtle">(${unit})</span>` : ''}</span><input name="${name}" type="number" inputmode="decimal" ${attrs}></label>`;
const text = (name, label, attrs = '') => `<label class="field"><span class="field-label">${label}</span><input name="${name}" type="text" ${attrs}></label>`;
const area = (name, label, rows = 4, attrs = '') => `<label class="field"><span class="field-label">${label}</span><textarea name="${name}" rows="${rows}" ${attrs}></textarea></label>`;
const chips = (name, options) => `<div class="chips">${options.map(o => `<label class="chip"><input type="checkbox" name="${name}" value="${escapeHTML(o)}"><span>${escapeHTML(o)}</span></label>`).join('')}</div>`;

function timeField() {
  const s = clock.scenario;
  const tp = s.timePoints[clock.tp];
  return `<label class="field field-time"><span class="field-label">Time charted for</span>
    <input name="time" type="text" inputmode="numeric" maxlength="4" pattern="([01][0-9]|2[0-3])[0-5][0-9]" value="${escapeHTML(tp.time)}" required aria-describedby="time-hint">
    <span class="ehr-subtle" id="time-hint">24-hour time, ${escapeHTML(s.shift.start)}–${escapeHTML(tp.time)} (chart time now ${escapeHTML(tp.time)})</span></label>`;
}

const FORMS = {
  vitals() {
    return `<div class="form-grid">
      ${num('t', 'Temperature', 'step="0.1" min="30" max="43.5"', '° C')}
      ${num('p', 'Pulse', 'step="1" min="20" max="250"', 'beats/min')}
      ${num('rr', 'Respirations', 'step="1" min="4" max="70"', 'breaths/min')}
      <div class="field"${isNewborn() ? ' hidden' : ''}><span class="field-label">Blood pressure <span class="ehr-subtle">(mm Hg)</span></span>
        <div class="bp-pair"><input name="sbp" type="number" inputmode="numeric" min="40" max="280" aria-label="Systolic"><span>/</span><input name="dbp" type="number" inputmode="numeric" min="20" max="180" aria-label="Diastolic"></div>
        <span class="ehr-subtle" data-out="map"></span></div>
      ${num('spo2', 'SpO₂', 'step="1" min="50" max="100"', '%')}
      ${isNewborn() ? '' : num('pain', 'Pain', 'step="1" min="0" max="10"', '0–10')}
      <label class="field"><span class="field-label">Oxygen</span><select name="o2device">${O2_DEVICES.map(d => `<option>${d[0]}</option>`).join('')}</select></label>
      ${num('o2flow', 'Oxygen flow', 'step="0.5" min="0.5" max="60"', 'L/min')}
    </div>`;
  },
  assessment() {
    return `<label class="field"><span class="field-label">Kind of assessment</span><select name="title"><option>Shift assessment</option><option>Focused assessment</option></select></label>
      <p class="ehr-subtle">Mark what you found and add details (location, amount, what the client says). Leave a system empty if you did not assess it.</p>
      ${ASSESSMENT_SYSTEMS.map(([sys, opts], i) => `<fieldset class="system"><legend>${sys}</legend>${chips(`sys${i}`, opts)}${text(`sys${i}c`, 'Details', 'autocomplete="off"')}</fieldset>`).join('')}`;
  },
  sbar() {
    const s = clock.scenario;
    return `<label class="field"><span class="field-label">Calling</span><select name="to"><option>${escapeHTML(s.patient.attending)} (on call)</option></select></label>
      <p class="ehr-subtle">Say who you are and where you are calling from, then give the report in order. Be brief and specific: the provider needs the facts to decide.</p>
      ${area('situation', 'Situation: what is happening now', 3, 'required')}
      ${area('background', 'Background: what the provider needs to know about the client', 3, 'required')}
      ${area('assessment', 'Assessment: your findings and what you think the problem is', 3, 'required')}
      ${area('recommendation', 'Recommendation: what you are asking for', 3, 'required')}`;
  },
  note() {
    return `<fieldset class="system"><legend>Format</legend><div class="chips">
        <label class="chip"><input type="radio" name="format" value="Narrative" checked><span>Narrative</span></label>
        <label class="chip"><input type="radio" name="format" value="DAR"><span>Focus: data, action, response</span></label></div></fieldset>
      <div data-format="Narrative">${text('title', 'Title (optional)', 'autocomplete="off"')}${area('text', 'Note', 6)}</div>
      <div data-format="DAR" hidden>${text('focus', 'Focus', 'autocomplete="off" placeholder="for example, Breathing"')}${area('data', 'Data', 3)}${area('action', 'Action', 3)}${area('response', 'Response', 3)}</div>
      <p class="ehr-subtle">Write complete, professional sentences about the client (“The client reports …”). Do not use names.</p>`;
  },
  io() {
    return `<div class="form-grid">
      <label class="field"><span class="field-label">Intake or output</span><select name="route" required><option value="">Choose…</option>
        ${Object.entries(IO_ROUTES).map(([kind, list]) => `<optgroup label="${kind === 'intake' ? 'Intake' : 'Output'}">${list.map(r => `<option value="${kind}|${r}">${r}</option>`).join('')}</optgroup>`).join('')}</select></label>
      ${num('amount', 'Amount', 'step="1" min="0" max="5000" required', 'mL')}
      </div>${text('note', 'Description (optional)', 'autocomplete="off" placeholder="for example, dark amber"')}`;
  },
  glucose() {
    return `<div class="form-grid">${num('value', 'Glucose', 'step="0.1" min="0.5" max="40" required', 'mmol/L')}</div>${text('note', 'Note (optional)', 'autocomplete="off"')}`;
  },
  line() {
    const lines = (clock.scenario.lines || []).map((l, i) => ({ l, i })).filter(x => minutesOf(x.l.inserted) <= nowMin());
    return `<label class="field"><span class="field-label">Line</span><select name="line">${lines.map(x => `<option value="${x.i}">${escapeHTML(x.l.name)}</option>`).join('')}</select></label>
      <fieldset class="system"><legend>Findings</legend>${chips('findings', LINE_FINDINGS)}</fieldset>${text('comment', 'Details (optional)', 'autocomplete="off"')}`;
  },
  respiratory() {
    return `<div class="form-grid">${num('spirometer', 'Incentive spirometer', 'step="50" min="0" max="5000"', 'mL')}</div>${area('comment', 'Comment', 3)}`;
  },
  risk(toolKey) {
    const tool = RISK_TOOLS[toolKey];
    return `${tool.items.map(([label, opts], i) => `<fieldset class="system"><legend>${label}</legend><div class="chips">${opts.map((o, j) => `<label class="chip"><input type="radio" name="item${i}" value="${j}" required><span>${escapeHTML(o[0])} <b>${o[1]}</b></span></label>`).join('')}</div></fieldset>`).join('')}
      <p class="risk-total" data-out="risk">Total: choose an option for every item.</p>`;
  }
};

// Read a form into an entry's data; returns { data, errors }.
function readForm(type, form) {
  const f = new FormData(form);
  const errors = [];
  const n = (name, label, min, max, int) => {
    const raw = String(f.get(name) || '').trim();
    if (!raw) return null;
    const v = Number(raw);
    if (!Number.isFinite(v) || v < min || v > max || (int && !Number.isInteger(v))) { errors.push(`${label}: enter ${int ? 'a whole number' : 'a number'} from ${min} to ${max}.`); return null; }
    return v;
  };
  let data = {};
  if (FORM_EXT[type]) data = FORM_EXT[type].read(f, errors, n);
  else if (type === 'vitals') {
    data = { t: n('t', 'Temperature', 30, 43.5), p: n('p', 'Pulse', 20, 250, true), rr: n('rr', 'Respirations', 4, 70, true), sbp: n('sbp', 'Systolic pressure', 40, 280, true), dbp: n('dbp', 'Diastolic pressure', 20, 180, true), spo2: n('spo2', 'SpO₂', 50, 100, true), pain: n('pain', 'Pain', 0, 10, true) };
    if ((data.sbp == null) !== (data.dbp == null)) errors.push('Blood pressure: enter both the systolic and the diastolic value.');
    if (data.sbp != null && data.dbp != null && data.dbp >= data.sbp) errors.push('Blood pressure: the diastolic value must be lower than the systolic value.');
    const device = String(f.get('o2device') || 'Room air');
    const flow = n('o2flow', 'Oxygen flow', 0.5, 60);
    const short = (O2_DEVICES.find(d => d[0] === device) || O2_DEVICES[0])[1];
    if (device !== 'Room air' && flow == null) errors.push('Oxygen: enter the flow in L/min, or choose Room air.');
    data.o2device = device; data.o2flow = device === 'Room air' ? null : flow;
    data.o2 = device === 'Room air' ? 'Room air' : `${short} ${flow} L/min`;
    if (['t', 'p', 'rr', 'sbp', 'spo2', 'pain'].every(k => data[k] == null)) errors.push('Enter at least one vital sign.');
  } else if (type === 'assessment') {
    data = { title: String(f.get('title') || 'Assessment'), systems: ASSESSMENT_SYSTEMS.map(([name], i) => ({ name, findings: f.getAll(`sys${i}`).map(String), comment: String(f.get(`sys${i}c`) || '').trim() })) };
    if (!data.systems.some(x => x.findings.length || x.comment)) errors.push('Mark at least one finding.');
  } else if (type === 'note') {
    data = { format: f.get('format') === 'DAR' ? 'DAR' : 'Narrative', title: String(f.get('title') || '').trim(), text: String(f.get('text') || '').trim(), focus: String(f.get('focus') || '').trim(), data: String(f.get('data') || '').trim(), action: String(f.get('action') || '').trim(), response: String(f.get('response') || '').trim() };
    if (data.format === 'Narrative' && !data.text) errors.push('Write the note.');
    if (data.format === 'DAR' && (!data.focus || !data.data || !data.action || !data.response)) errors.push('Fill in the focus, data, action and response.');
  } else if (type === 'sbar') {
    data = { to: String(f.get('to') || ''), situation: String(f.get('situation') || '').trim(), background: String(f.get('background') || '').trim(), assessment: String(f.get('assessment') || '').trim(), recommendation: String(f.get('recommendation') || '').trim() };
    if (!data.situation || !data.background || !data.assessment || !data.recommendation) errors.push('Fill in all four parts of the SBAR.');
  } else if (type === 'io') {
    const [kind, route] = String(f.get('route') || '').split('|');
    data = { kind, route, amount: n('amount', 'Amount', 0, 5000, true), note: String(f.get('note') || '').trim() };
    if (!route) errors.push('Choose the kind of intake or output.');
    if (data.amount == null && !errors.some(x => x.startsWith('Amount'))) errors.push('Enter the amount in mL.');
  } else if (type === 'glucose') {
    data = { value: n('value', 'Glucose', 0.5, 40), note: String(f.get('note') || '').trim() };
    if (data.value == null && !errors.length) errors.push('Enter the glucose in mmol/L.');
  } else if (type === 'line') {
    data = { line: Number(f.get('line') || 0), findings: f.getAll('findings').map(String), comment: String(f.get('comment') || '').trim() };
    if (!data.findings.length && !data.comment) errors.push('Mark at least one finding.');
  } else if (type === 'respiratory') {
    data = { spirometer: n('spirometer', 'Incentive spirometer', 0, 5000, true), comment: String(f.get('comment') || '').trim() };
    if (data.spirometer == null && !data.comment) errors.push('Enter the incentive spirometer volume or a comment.');
  } else if (type.startsWith('risk-')) {
    const tool = RISK_TOOLS[type.slice(5)];
    data = { choices: tool.items.map((_, i) => (f.get(`item${i}`) == null ? null : Number(f.get(`item${i}`)))) };
    if (data.choices.some(c => c == null)) errors.push('Choose an option for every item.');
  }
  return { data, errors };
}

// Put saved data (an entry being edited, or a draft) back into the form.
function fillForm(type, form, data) {
  if (!data) return;
  const set = (name, value) => { const el = form.elements[name]; if (el && value != null && !(el instanceof RadioNodeList)) el.value = value; };
  const check = (name, values) => form.querySelectorAll(`[name="${name}"]`).forEach(el => { el.checked = values.map(String).includes(el.value); });
  if (FORM_EXT[type]) FORM_EXT[type].fill(form, data, set, check);
  else if (type === 'vitals') { ['t', 'p', 'rr', 'sbp', 'dbp', 'spo2', 'pain', 'o2device', 'o2flow'].forEach(k => set(k, data[k])); }
  else if (type === 'assessment') { set('title', data.title); (data.systems || []).forEach((x, i) => { check(`sys${i}`, x.findings || []); set(`sys${i}c`, x.comment); }); }
  else if (type === 'sbar') { ['to', 'situation', 'background', 'assessment', 'recommendation'].forEach(k => set(k, data[k])); }
  else if (type === 'note') { check('format', [data.format || 'Narrative']); ['title', 'text', 'focus', 'data', 'action', 'response'].forEach(k => set(k, data[k])); }
  else if (type === 'io') { set('route', data.kind && data.route ? `${data.kind}|${data.route}` : ''); set('amount', data.amount); set('note', data.note); }
  else if (type === 'glucose') { set('value', data.value); set('note', data.note); }
  else if (type === 'line') { set('line', data.line); check('findings', data.findings || []); set('comment', data.comment); }
  else if (type === 'respiratory') { set('spirometer', data.spirometer); set('comment', data.comment); }
  else if (type.startsWith('risk-')) (data.choices || []).forEach((c, i) => { if (c != null) check(`item${i}`, [c]); });
}

function readTime(form) {
  const raw = String(form.elements.time.value || '').trim().replace(':', '');
  const s = clock.scenario;
  const day = s.timePoints[clock.tp].day;
  if (!/^([01]\d|2[0-3])[0-5]\d$/.test(raw)) return { error: 'Time: enter a 24-hour time such as 0815.' };
  const when = { day, time: raw };
  const m = minutesOf(when);
  if (m > nowMin()) return { error: `Time: you can’t chart for later than the chart time (${s.timePoints[clock.tp].time}).` };
  if (m < shiftStartMinutes(s)) return { error: `Time: this shift started at ${s.shift.start}.` };
  return { when };
}

// Live parts of a form: MAP, the risk total, the note format, the draft.
function wireForm(type, form, editId) {
  const update = () => {
    if (FORM_EXT[type] && FORM_EXT[type].update) FORM_EXT[type].update(form);
    if (type === 'vitals') {
      const sbp = Number(form.elements.sbp.value), dbp = Number(form.elements.dbp.value);
      form.querySelector('[data-out="map"]').textContent = sbp && dbp && dbp < sbp ? `MAP ${mapOf({ sbp, dbp })} (worked out)` : '';
      form.elements.o2flow.disabled = form.elements.o2device.value === 'Room air';
    }
    if (type === 'note') {
      const fmt = form.querySelector('[name="format"]:checked').value;
      form.querySelectorAll('[data-format]').forEach(el => { el.hidden = el.dataset.format !== fmt; });
    }
    if (type.startsWith('risk-')) {
      const tool = RISK_TOOLS[type.slice(5)];
      const picks = tool.items.map((_, i) => form.querySelector(`[name="item${i}"]:checked`));
      const out = form.querySelector('[data-out="risk"]');
      if (picks.every(Boolean)) {
        const total = picks.reduce((sum, el, i) => sum + tool.items[i][1][Number(el.value)][1], 0);
        const band = tool.bands.find(b => total >= b[0] && total <= b[1]);
        out.textContent = `Total ${total} · ${band ? band[2] : ''}`;
      } else out.textContent = `Total: ${picks.filter(Boolean).length} of ${tool.items.length} items scored.`;
    }
  };
  // The unsaved entry is kept as a draft while typing and when the dialog closes without saving.
  let timer = null;
  let touched = false;
  const ctl = { saved: false };
  const flush = () => {
    clearTimeout(timer);
    if (editId || ctl.saved || !touched) return;
    const { data } = readForm(type, form);
    work.drafts[type] = { data, time: form.elements.time.value, at: new Date().toISOString() };
    saveWork();
  };
  const keepDraft = () => { touched = true; clearTimeout(timer); timer = setTimeout(flush, 400); };
  form.addEventListener('input', () => { update(); keepDraft(); });
  form.addEventListener('change', () => { update(); keepDraft(); });
  document.getElementById('ehr-dialog').addEventListener('close', flush, { once: true });
  update();
  return ctl;
}

function openChartForm(type, editId, opts = {}) {
  if (type.startsWith('mar:')) { openMarDialog(type.slice(4), editId); return; }
  if (type === 'ack') { window.location.hash = '#/orders'; return; }
  if (type.startsWith('checkpoint:')) { openCheckpoint(type.slice(11)); return; }
  let preset = null;
  if (type.includes(':')) [type, preset] = [type.slice(0, type.indexOf(':')), type.slice(type.indexOf(':') + 1)];
  const def = CHART_TYPES[type];
  if (!def || def.noForm) return;
  const editing = editId ? work.entries.find(e => e.id === editId) : null;
  const draft = !editing && work.drafts[type];
  const body = FORM_EXT[type] ? FORM_EXT[type].form(preset, editing) : type.startsWith('risk-') ? FORMS.risk(type.slice(5)) : FORMS[type]();
  openDialog(`
    <div class="dialog-body">
      <h2 id="ehr-dialog-title">${editing ? 'Edit: ' : ''}${escapeHTML(type === 'assessment' ? 'Assessment' : def.label)}</h2>
      ${def.intro ? `<p class="ehr-subtle">${def.intro}</p>` : ''}
      ${draft ? `<p class="notice">Your unfinished entry from earlier is back. <button type="button" class="link-btn" data-draft="discard">Discard it</button></p>` : ''}
      ${editing ? `<p class="ehr-subtle">First saved ${escapeHTML(new Date(editing.savedAt).toLocaleString())}. Your change is kept with the earlier version.</p>` : ''}
      ${timeField()}
      ${body}
      <p class="form-error" role="alert" hidden></p>
    </div>
    <div class="dialog-actions">
      ${editing ? '<button class="btn btn-quiet btn-danger" value="error" formnovalidate>Mark as entered in error</button><span class="dialog-spacer"></span>' : ''}
      <button class="btn btn-quiet" value="cancel" formnovalidate>${editing ? 'Cancel' : 'Close'}</button>
      <button class="btn btn-primary" value="ok">${editing ? 'Save the change' : 'Save to the chart'}</button>
    </div>`, (form, action) => {
    if (action === 'error') {
      ctl.saved = true;
      markEntryError(editId);
      toast(`${def.label} marked as entered in error.`);
      afterCharting();
      return true;
    }
    const t = readTime(form);
    const { data, errors } = readForm(type, form);
    if (t.error) errors.unshift(t.error);
    if (errors.length) {
      const box = form.querySelector('.form-error');
      box.innerHTML = errors.map(escapeHTML).join('<br>');
      box.hidden = false;
      box.scrollIntoView({ block: 'nearest' });
      return false;
    }
    ctl.saved = true;
    saveEntry(type, data, t.when, editId);
    toast(editing ? `${def.label}: change saved.` : `${def.label} saved to the chart at ${t.when.time}.`);
    afterCharting();
    if (type === 'sbar' && !editing) setTimeout(openSbarResponse, 50);
    return true;
  }, { wide: true });
  const form = document.querySelector('#ehr-dialog form');
  if (editing) { fillForm(type, form, editing.data); form.elements.time.value = editing.time; }
  else if (draft) { fillForm(type, form, draft.data); if (draft.time) form.elements.time.value = draft.time; }
  if (opts.time && !editing) form.elements.time.value = opts.time;
  if (preset && form.elements.plan) form.elements.plan.value = preset;
  const ctl = wireForm(type, form, editId);
  const discard = form.querySelector('[data-draft="discard"]');
  if (discard) discard.addEventListener('click', () => { ctl.saved = true; delete work.drafts[type]; saveWork(); openChartForm(type); });
}

function afterCharting() {
  renderChart();
}

/* ---------- Backup file ---------- */
function backupPayload() {
  return {
    app: 'clinical-judgment-lab-ehr', kind: 'backup', format: 1,
    scenarioId: clock.scenario.id, scenarioVersion: clock.scenario.version || 1, scenarioTitle: clock.scenario.title,
    mode: clock.mode, classCode: clock.classCode, tp: clock.tp,
    savedAt: new Date().toISOString(), entries: work.entries, checkpoints: work.checkpoints, student: work.student, submissions: work.submissions
  };
}

function downloadBackup() {
  const blob = new Blob([JSON.stringify(backupPayload(), null, 1)], { type: 'application/json' });
  const a = document.createElement('a');
  const stamp = new Date().toISOString().slice(0, 16).replace(/[-:]/g, '').replace('T', '-');
  a.href = URL.createObjectURL(blob);
  a.download = `ehr-backup-${clock.scenario.id}-${stamp}.json`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  toast('Backup downloaded. Keep the file until your work is submitted.');
}

async function restoreBackup(file) {
  let data;
  try {
    if (/\.pdf$/i.test(file.name) || file.type === 'application/pdf') { // a submission file holds the same data
      const texts = await pdfEmbeddedTexts(await file.arrayBuffer());
      data = texts.map(t => { try { return JSON.parse(t); } catch (e) { return null; } }).find(d => d && d.app === 'clinical-judgment-lab-ehr');
    } else data = JSON.parse(await file.text());
  } catch (e) { toast('That file is not an EHR backup.'); return; }
  if (!data || data.app !== 'clinical-judgment-lab-ehr' || !Array.isArray(data.entries)) { toast('That file is not an EHR backup.'); return; }
  if (data.scenarioId !== clock.scenario.id) { toast(`That backup is for another scenario (${data.scenarioTitle || data.scenarioId}).`); return; }
  const entries = data.entries.map(cleanEntry).filter(Boolean);
  openDialog(`<div class="dialog-body"><h2 id="ehr-dialog-title">Restore this backup?</h2>
      <p>The backup from ${escapeHTML(new Date(data.savedAt).toLocaleString())} has ${entries.length} ${entries.length === 1 ? 'entry' : 'entries'}. It replaces the ${work.entries.length} ${work.entries.length === 1 ? 'entry' : 'entries'} now in this browser.</p></div>
    <div class="dialog-actions"><button class="btn btn-quiet" value="cancel">Cancel</button><button class="btn btn-primary" value="ok">Restore</button></div>`, () => {
    work.entries = entries;
    work.checkpoints = data.checkpoints && typeof data.checkpoints === 'object' ? data.checkpoints : {};
    if (data.student && typeof data.student === 'object') work.student = data.student;
    if (Array.isArray(data.submissions)) work.submissions = data.submissions;
    if (clock.mode === 'self' && Number.isInteger(data.tp) && data.tp > clock.tp) clock.tp = Math.min(data.tp, clock.scenario.timePoints.length - 1);
    saveWork();
    toast(`Backup restored: ${entries.length} ${entries.length === 1 ? 'entry' : 'entries'}.`);
    renderChart();
  });
}

function clearWork() {
  work.entries = [];
  work.drafts = {};
  work.checkpoints = {};
  work.submissions = [];
  saveWork();
}
