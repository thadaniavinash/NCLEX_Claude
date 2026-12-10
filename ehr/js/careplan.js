/* Care plans, teaching and handoff (Stage 4): four more kinds of student entries, built on the charting
   forms of charting.js (FORM_EXT). Each kind has a scenario list; entries in it with "task" are the answer
   key, as in charting.js.
   - careplan: a nursing care plan for one client problem (scenario list carePlans)
   - cp-eval:  an evaluation of a care plan's goal (carePlanEvaluations, "plan" = the plan's id)
   - ipcp:     an interprofessional care plan entry or referral (interprofessional)
   - teaching: a teaching record (teaching)
   - handoff:  the end-of-shift handoff report, ISBAR or I-PASS as the scenario's handoffFormat says (handoffs) */

const IV_ROWS = 6;

const DISCIPLINES = ['Nursing', 'Provider', 'Respiratory therapy', 'Pharmacy', 'Dietitian', 'Physiotherapy', 'Occupational therapy',
  'Diabetes nurse educator', 'Social work', 'Spiritual care', 'Infection prevention and control', 'Lactation consultant'];
const IP_COMMUNICATION = ['Referral sent', 'Discussed at interprofessional rounds', 'Discussed by telephone', 'Plan written only'];

const TEACH_LEARNERS = ['Client', 'Spouse or partner', 'Parent', 'Other family member'];
const TEACH_READINESS = ['Alert and able to focus', 'Asks questions', 'Wants to learn', 'Tired', 'Short of breath', 'In pain', 'Anxious', 'Not interested right now', 'Needs an interpreter'];
const TEACH_METHODS = ['Explanation', 'Demonstration', 'Return demonstration', 'Written handout', 'Video', 'Teach-back'];
const TEACH_RESPONSE = ['Teach-back correct', 'Return demonstration correct', 'Partly understood', 'Needs more teaching', 'Declined teaching'];

/* Handoff formats. The scenario chooses one (handoffFormat, default ISBAR); each report keeps the format it was
   written in, so reports stay readable if the scenario's format changes later. */
const HANDOFF_FORMATS = {
  ISBAR: {
    intro: 'ISBAR: identify, situation, background, assessment, recommendation. Then the receiving nurse repeats back the key points.',
    fields: [
      ['identify', 'I · Identify', 'Identify: yourself, the nurse you are reporting to, and the client (two identifiers)', 2],
      ['situation', 'S · Situation', 'Situation: why the client is here and how the client is right now', 3],
      ['background', 'B · Background', 'Background: history, what happened this shift, treatments and results', 4],
      ['assessment', 'A · Assessment', 'Assessment: your latest findings and what you think is going on', 3],
      ['recommendation', 'R · Recommendation', 'Recommendation: what the next nurse needs to do and watch for, with times (one per line)', 4]
    ],
    synthesis: 'The evening nurse repeated back the key points, and I answered the nurse’s questions.',
    guide: [
      ['I · Identify', 'Who you are, who you are reporting to, and the client, with two identifiers.'],
      ['S · Situation', 'The diagnosis and how the client is right now.'],
      ['B · Background', 'History, what happened during the shift, treatments and results.'],
      ['A · Assessment', 'Your latest findings and what you make of them.'],
      ['R · Recommendation', 'What is due and pending, with times, and what to watch for.'],
      ['Read-back', 'The receiving nurse repeats back the key points and asks questions.']
    ]
  },
  'I-PASS': {
    intro: 'I-PASS: illness severity, client summary, action list, situation awareness and contingency plans, synthesis by the receiver.',
    severity: true,
    fields: [
      ['summary', 'P · Client summary', 'P · Client summary: why the client is here, what happened this shift, the current assessment', 5],
      ['actions', 'A · Action list', 'A · Action list: what the next nurse must do, with times (one per line)', 4],
      ['awareness', 'S · Situation awareness', 'S · Situation awareness and contingency: what to watch for, and what to do if it happens', 3]
    ],
    synthesis: 'The evening nurse summarized the report back to me, and I answered the nurse’s questions.',
    guide: [
      ['I · Illness severity', 'Stable, watcher or unstable.'],
      ['P · Client summary', 'Diagnosis, what happened during the shift, the latest assessment and results.'],
      ['A · Action list', 'What is due and pending, with times: medications, results, reassessments, calls.'],
      ['S · Situation awareness', 'What could go wrong and what to do: “If …, then …”.'],
      ['S · Synthesis', 'The receiving nurse sums up and asks questions.']
    ]
  }
};
const handoffFormat = () => (HANDOFF_FORMATS[clock.scenario.handoffFormat] ? clock.scenario.handoffFormat : 'ISBAR');
const reportFormat = h => (HANDOFF_FORMATS[h.format] ? h.format : h.severity ? 'I-PASS' : 'ISBAR');
const LIST_FIELDS = ['actions', 'recommendation'];

const HANDOFF_SEVERITY = [['Stable', 'expected to stay stable'], ['Watcher', 'could get worse; watch closely'], ['Unstable', 'getting worse or needs action now']];

const EVAL_STATUS = ['Met', 'Partly met', 'Not met'];
const EVAL_NEXT = ['Continue the plan', 'Revise the plan', 'Problem resolved'];

const cpLines = t => String(t || '').split('\n').map(x => x.trim()).filter(Boolean);
const cpVal = (f, name) => String(f.get(name) || '').trim();

/* The care plans in the chart now, newest first, with their latest evaluation. */
function carePlansNow(s) {
  const now = nowMin();
  const evals = shown(s.carePlanEvaluations, now);
  return shown(s.carePlans, now).reverse().map(p => {
    const mine = evals.filter(e => e.plan === p.id);
    return { plan: p, evals: mine, last: mine[mine.length - 1] };
  });
}

function planLabel(p) {
  return `${p.problem}${p.mine ? ' (yours)' : ` (${p.by})`}`;
}

Object.assign(CHART_TYPES, {
  careplan: { label: 'Nursing care plan', section: 'careplan',
    intro: 'One plan per client problem. Write the goal so it can be measured, with a time, and give a reason for each intervention.' },
  'cp-eval': { label: 'Care plan evaluation', section: 'careplan',
    intro: 'Compare what you find now with the goal: is it met, partly met or not met? Then decide what happens to the plan.' },
  ipcp: { label: 'Interprofessional care plan', section: 'careplan',
    intro: 'Add what the team does for one problem, or refer the client to another discipline and say why.' },
  teaching: { label: 'Teaching record', section: 'teaching',
    intro: 'Record what you taught, to whom, how, and how you know it was understood.' },
  handoff: { label: 'Hand-off report', section: 'handoff' }
});

Object.assign(FORM_EXT, {
  careplan: {
    section: 'carePlans',
    form() {
      const sugg = (clock.scenario.carePlanProblems || []).map(p => `<option value="${escapeHTML(p)}"></option>`).join('');
      return `<div class="form-grid form-grid-wide">
          <label class="field"><span class="field-label">Client problem (nursing diagnosis)</span><input name="problem" type="text" list="cp-problems" autocomplete="off" required><datalist id="cp-problems">${sugg}</datalist></label>
          <label class="field"><span class="field-label">Priority</span><select name="priority"><option value="1">1 (highest)</option><option value="2">2</option><option value="3">3</option><option value="4">4</option><option value="5">5</option></select></label>
        </div>
        ${area('relatedTo', 'Related to (or, for a risk problem, the risk factors)', 2, 'required')}
        ${area('evidence', 'As evidenced by: the findings that show the problem (leave empty for a risk problem)', 3)}
        ${area('goal', 'Goal: what the client will achieve, measurable, and by when', 2, 'required')}
        <fieldset class="system"><legend>Interventions and rationales</legend>
          <div class="iv-grid"><span class="field-label">Nursing intervention</span><span class="field-label">Rationale</span>
          ${Array.from({ length: IV_ROWS }, (_, i) => `<textarea name="iv${i}" rows="2" aria-label="Intervention ${i + 1}"></textarea><textarea name="rt${i}" rows="2" aria-label="Rationale ${i + 1}"></textarea>`).join('')}</div>
        </fieldset>`;
    },
    read(f, errors) {
      const d = { problem: cpVal(f, 'problem'), priority: Number(f.get('priority') || 1), relatedTo: cpVal(f, 'relatedTo'), evidence: cpVal(f, 'evidence'), goal: cpVal(f, 'goal'),
        interventions: Array.from({ length: IV_ROWS }, (_, i) => [cpVal(f, `iv${i}`), cpVal(f, `rt${i}`)]).filter(r => r[0] || r[1]) };
      if (!d.problem) errors.push('Name the client problem.');
      if (!d.relatedTo) errors.push('Say what the problem is related to (or its risk factors).');
      if (!d.goal) errors.push('Write the goal.');
      if (d.interventions.length < 3) errors.push('Write at least three interventions.');
      if (d.interventions.some(r => r[0] && !r[1])) errors.push('Give a rationale for each intervention.');
      if (d.interventions.some(r => r[1] && !r[0])) errors.push('Each rationale needs its intervention.');
      return d;
    },
    fill(form, d, set) {
      ['problem', 'priority', 'relatedTo', 'evidence', 'goal'].forEach(k => set(k, d[k]));
      (d.interventions || []).slice(0, IV_ROWS).forEach((r, i) => { set(`iv${i}`, r[0]); set(`rt${i}`, r[1]); });
    },
    add(s, e, base) {
      (s.carePlans = s.carePlans || []).push({ ...base, id: e.id, problem: e.data.problem, priority: e.data.priority, relatedTo: e.data.relatedTo,
        evidence: e.data.evidence, goal: e.data.goal, interventions: e.data.interventions || [] });
    },
    summary: d => `${d.problem} (priority ${d.priority})`
  },

  'cp-eval': {
    section: 'carePlanEvaluations',
    form() {
      const plans = carePlansNow(chartScenario());
      return `<label class="field"><span class="field-label">Care plan</span><select name="plan" required>${plans.map(x => `<option value="${escapeHTML(x.plan.id)}">${escapeHTML(planLabel(x.plan))}</option>`).join('')}</select></label>
        <p class="ehr-subtle" data-out="goal"></p>
        <fieldset class="system"><legend>Goal</legend><div class="chips">${EVAL_STATUS.map(v => `<label class="chip"><input type="radio" name="status" value="${v}" required><span>${v}</span></label>`).join('')}</div></fieldset>
        ${area('text', 'Evidence: what you found, compared with the goal', 3, 'required')}
        <fieldset class="system"><legend>Next</legend><div class="chips">${EVAL_NEXT.map(v => `<label class="chip"><input type="radio" name="next" value="${v}" required><span>${v}</span></label>`).join('')}</div></fieldset>
        ${area('revision', 'Changes to the plan (if you revise it)', 2)}`;
    },
    read(f, errors) {
      const d = { plan: cpVal(f, 'plan'), status: cpVal(f, 'status'), text: cpVal(f, 'text'), next: cpVal(f, 'next'), revision: cpVal(f, 'revision') };
      if (!d.plan) errors.push('Choose the care plan.');
      if (!d.status) errors.push('Is the goal met, partly met or not met?');
      if (!d.text) errors.push('Write the evidence for your evaluation.');
      if (!d.next) errors.push('Choose what happens to the plan next.');
      if (d.next === 'Revise the plan' && !d.revision) errors.push('Write how you revise the plan.');
      return d;
    },
    fill(form, d, set, check) { set('plan', d.plan); check('status', [d.status]); set('text', d.text); check('next', [d.next]); set('revision', d.revision); },
    update(form) {
      const p = (chartScenario().carePlans || []).find(x => x.id === form.elements.plan.value);
      form.querySelector('[data-out="goal"]').textContent = p ? `Goal: ${p.goal}` : 'There is no care plan to evaluate yet.';
    },
    add(s, e, base) { (s.carePlanEvaluations = s.carePlanEvaluations || []).push({ ...base, ...e.data }); },
    summary(d) {
      const p = (chartScenario().carePlans || []).find(x => x.id === d.plan);
      return `${p ? p.problem : 'Care plan'}: ${String(d.status || '').toLowerCase()}`;
    }
  },

  ipcp: {
    section: 'interprofessional',
    form() {
      return `<div class="form-grid form-grid-wide">
          <label class="field"><span class="field-label">Discipline</span><select name="discipline" required><option value="">Choose…</option>${DISCIPLINES.map(x => `<option>${x}</option>`).join('')}</select></label>
          <label class="field"><span class="field-label">Communicated by</span><select name="communication">${IP_COMMUNICATION.map(x => `<option>${x}</option>`).join('')}</select></label>
        </div>
        ${area('problem', 'Problem or reason (the findings that show the need)', 2, 'required')}
        ${area('goal', 'Shared goal', 2, 'required')}
        ${area('plan', 'Plan: what this discipline will do, or what you are asking for', 3, 'required')}`;
    },
    read(f, errors) {
      const d = { discipline: cpVal(f, 'discipline'), communication: cpVal(f, 'communication'), problem: cpVal(f, 'problem'), goal: cpVal(f, 'goal'), plan: cpVal(f, 'plan') };
      if (!d.discipline) errors.push('Choose the discipline.');
      if (!d.problem || !d.goal || !d.plan) errors.push('Fill in the problem, the goal and the plan.');
      return d;
    },
    fill(form, d, set) { ['discipline', 'communication', 'problem', 'goal', 'plan'].forEach(k => set(k, d[k])); },
    add(s, e, base) { (s.interprofessional = s.interprofessional || []).push({ ...base, ...e.data }); },
    summary: d => `${d.discipline}: ${String(d.plan || '').slice(0, 70)}`
  },

  teaching: {
    section: 'teaching',
    form() {
      const sugg = (clock.scenario.teachingTopics || []).map(p => `<option value="${escapeHTML(p)}"></option>`).join('');
      return `<label class="field"><span class="field-label">Topic</span><input name="topic" type="text" list="teach-topics" autocomplete="off" required><datalist id="teach-topics">${sugg}</datalist></label>
        <fieldset class="system"><legend>Learners</legend>${chips('learners', TEACH_LEARNERS)}</fieldset>
        <fieldset class="system"><legend>Readiness to learn</legend>${chips('readiness', TEACH_READINESS)}${text('barriers', 'Barriers and how you adapted (optional)', 'autocomplete="off"')}</fieldset>
        <fieldset class="system"><legend>Methods</legend>${chips('methods', TEACH_METHODS)}</fieldset>
        ${area('content', 'What you taught', 3, 'required')}
        <fieldset class="system"><legend>Response</legend>${chips('response', TEACH_RESPONSE)}${text('evaluation', 'What the learner said or did', 'autocomplete="off" required')}</fieldset>
        ${text('followUp', 'Follow-up (optional)', 'autocomplete="off"')}`;
    },
    read(f, errors) {
      const d = { topic: cpVal(f, 'topic'), learners: f.getAll('learners').map(String), readiness: f.getAll('readiness').map(String), barriers: cpVal(f, 'barriers'),
        methods: f.getAll('methods').map(String), content: cpVal(f, 'content'), response: f.getAll('response').map(String), evaluation: cpVal(f, 'evaluation'), followUp: cpVal(f, 'followUp') };
      if (!d.topic) errors.push('Name the topic.');
      if (!d.learners.length) errors.push('Choose who you taught.');
      if (!d.methods.length) errors.push('Choose at least one method.');
      if (!d.content) errors.push('Write what you taught.');
      if (!d.response.length || !d.evaluation) errors.push('Record the learner’s response: choose one and write what the learner said or did.');
      return d;
    },
    fill(form, d, set, check) {
      ['topic', 'barriers', 'content', 'evaluation', 'followUp'].forEach(k => set(k, d[k]));
      ['learners', 'readiness', 'methods', 'response'].forEach(k => check(k, d[k] || []));
    },
    add(s, e, base) { (s.teaching = s.teaching || []).push({ ...base, ...e.data }); },
    summary: d => `${d.topic} (${(d.learners || []).join(', ').toLowerCase()})`
  },

  handoff: {
    section: 'handoffs',
    form(preset, editing) {
      const key = editing ? reportFormat(editing.data) : handoffFormat();
      const fmt = HANDOFF_FORMATS[key];
      return `<p class="ehr-subtle">${fmt.intro}</p><input type="hidden" name="format" value="${key}">
        <label class="field"><span class="field-label">Report to</span><select name="to"><option>Evening nurse</option></select></label>
        ${fmt.severity ? `<fieldset class="system"><legend>I · Illness severity</legend><div class="chips">${HANDOFF_SEVERITY.map(([v, h]) => `<label class="chip"><input type="radio" name="severity" value="${v}" required><span>${v} <small>${h}</small></span></label>`).join('')}</div></fieldset>` : ''}
        ${fmt.fields.map(([name, , label, rows]) => area(name, label, rows, 'required')).join('')}
        <fieldset class="system"><legend>${key === 'ISBAR' ? 'Read-back' : 'S · Synthesis by the receiver'}</legend>
          <label class="check"><input type="checkbox" name="synthesis" value="yes"><span>${fmt.synthesis}</span></label></fieldset>`;
    },
    read(f, errors) {
      const format = HANDOFF_FORMATS[cpVal(f, 'format')] ? cpVal(f, 'format') : handoffFormat();
      const fmt = HANDOFF_FORMATS[format];
      const d = { format, to: cpVal(f, 'to') || 'Evening nurse', synthesis: f.get('synthesis') === 'yes' };
      fmt.fields.forEach(([name]) => { d[name] = cpVal(f, name); });
      if (fmt.severity) { d.severity = cpVal(f, 'severity'); if (!d.severity) errors.push('Choose the illness severity.'); }
      const missing = fmt.fields.filter(([name]) => !d[name]).map(x => x[1].split(' · ')[1].toLowerCase());
      if (missing.length) errors.push(`Fill in: ${missing.join(', ')}.`);
      if (!d.synthesis) errors.push(format === 'ISBAR' ? 'Check that the evening nurse repeated back the key points.' : 'Check that the evening nurse summarized the report back.');
      return d;
    },
    fill(form, d, set, check) {
      const fmt = HANDOFF_FORMATS[reportFormat(d)];
      ['to', ...fmt.fields.map(x => x[0])].forEach(k => set(k, d[k]));
      if (fmt.severity) check('severity', [d.severity]);
      if (form.elements.synthesis) form.elements.synthesis.checked = !!d.synthesis;
    },
    add(s, e, base) { (s.handoffs = s.handoffs || []).push({ ...base, ...e.data }); },
    summary: d => `${reportFormat(d)}${d.severity ? ` · ${d.severity}` : ''} · to the ${String(d.to || 'evening nurse').toLowerCase()}`
  }
});

/* ---------- Pages ---------- */
function careplanPage() {
  const s = chartScenario();
  const now = nowMin();
  const tabs = [['nursing', 'Nursing care plan'], ['team', 'Interprofessional']];
  let body;
  if (view.careTab !== 'team') {
    const plans = carePlansNow(s).sort((a, b) => (a.plan.priority || 9) - (b.plan.priority || 9));
    body = plans.map(({ plan: p, evals, last }) => `<section class="card care-plan">
        <div class="card-head"><h2><span class="priority" title="Priority">${escapeHTML(String(p.priority || ''))}</span> ${escapeHTML(p.problem)}</h2>
          <span class="ehr-subtle">${when(p)} · ${byHTML(p)}</span></div>
        <dl class="cp-fields">
          <dt>Related to</dt><dd>${escapeHTML(p.relatedTo)}</dd>
          ${p.evidence ? `<dt>As evidenced by</dt><dd>${escapeHTML(p.evidence)}</dd>` : ''}
          <dt>Goal</dt><dd>${escapeHTML(p.goal)}${last ? ` <span class="status-chip ${last.status === 'Met' ? 'status-active' : last.status === 'Not met' ? 'status-new' : 'status-hold'}">${escapeHTML(last.status)} at ${when(last)}</span>` : ''}</dd>
        </dl>
        <div class="table-wrap"><table class="ehr-table"><thead><tr><th scope="col" style="width:50%">Nursing intervention</th><th scope="col">Rationale</th></tr></thead>
          <tbody>${(p.interventions || []).map(([iv, rt]) => `<tr><td>${escapeHTML(iv)}</td><td>${escapeHTML(rt)}</td></tr>`).join('')}</tbody></table></div>
        ${evals.length ? `<h3 class="cp-sub">Evaluation</h3><ul class="new-list">${evals.slice().reverse().map(e => `<li><strong>${escapeHTML(e.status)}</strong> · ${escapeHTML(e.text)}${e.next ? ` <em>${escapeHTML(e.next)}.</em>` : ''}${e.revision ? ` ${escapeHTML(e.revision)}` : ''} <span class="ehr-subtle">${when(e)} · ${byHTML(e)}</span></li>`).join('')}</ul>` : ''}
        <div class="link-row">${chartButton(`cp-eval:${p.id}`, 'Evaluate')}</div>
      </section>`).join('') || emptyNote('No care plans yet.');
  } else {
    const team = shown(s.interprofessional, now).reverse();
    body = team.length ? `<div class="table-wrap"><table class="ehr-table"><thead><tr><th scope="col" style="width:15%">Discipline</th><th scope="col" style="width:24%">Problem or reason</th><th scope="col" style="width:20%">Shared goal</th><th scope="col">Plan</th></tr></thead>
      <tbody>${team.map(t => `<tr${t.mine ? ' class="row-mine"' : ''}><th scope="row">${escapeHTML(t.discipline)}<span class="range">${when(t)} · ${byHTML(t)}</span>${t.communication ? `<span class="range">${escapeHTML(t.communication)}</span>` : ''}</th><td>${escapeHTML(t.problem)}</td><td>${escapeHTML(t.goal)}</td><td>${escapeHTML(t.plan)}</td></tr>`).join('')}</tbody></table></div>`
      : emptyNote('No interprofessional entries yet.');
  }
  const act = view.careTab === 'team' ? chartButton('ipcp', 'Add to the team plan', true) : chartButton('careplan', 'Add a care plan', true);
  return `${pageHead('Care plan', view.careTab === 'team' ? 'What each discipline does for the client' : 'Highest priority first', act)}
    <div class="link-row" role="group" aria-label="Care plan">${tabs.map(([id, label]) => `<button type="button" class="btn ${(view.careTab === 'team') === (id === 'team') ? 'btn-primary' : 'btn-quiet'}" data-care-tab="${id}" aria-pressed="${(view.careTab === 'team') === (id === 'team')}">${label}</button>`).join('')}</div>
    ${body}`;
}

function teachingPage() {
  const s = chartScenario();
  const list = shown(s.teaching, nowMin()).reverse();
  const row = (k, v) => v && v.length ? `<dt>${k}</dt><dd>${escapeHTML(Array.isArray(v) ? v.join(', ') : v)}</dd>` : '';
  return `${pageHead('Patient education', 'What the client and family have been taught', chartButton('teaching', 'Record teaching', true))}
    <section class="card"><div class="card-head"><h2>A teaching record</h2></div>
      <dl class="cp-fields">
        <dt>Learners and readiness</dt><dd>Who you taught, and whether they could learn then (alert, in pain, tired, worried, language).</dd>
        <dt>Methods</dt><dd>Explain, show, let the learner try, give a handout.</dd>
        <dt>Response</dt><dd>How you know it was understood: teach-back in the learner’s own words, or a correct return demonstration.</dd>
        <dt>Follow-up</dt><dd>What needs reinforcing, and when.</dd>
      </dl></section>
    ${list.map(t => `<section class="card"><div class="card-head"><h2>${escapeHTML(t.topic)}</h2><span class="ehr-subtle">${when(t)} · ${byHTML(t)}</span></div>
      <dl class="cp-fields">${row('Learners', t.learners)}${row('Readiness', t.readiness)}${row('Barriers', t.barriers)}${row('Methods', t.methods)}${row('Taught', t.content)}${row('Response', t.response)}${row('Learner', t.evaluation)}${row('Follow-up', t.followUp)}</dl></section>`).join('') || emptyNote('No teaching recorded yet.')}`;
}

function handoffPage() {
  const s = chartScenario();
  const now = nowMin();
  const list = shown(s.handoffs, now).reverse();
  const received = shown(s.nursingNotes, now).filter(n => /shift report/i.test(n.title || ''));
  const key = handoffFormat();
  const report = h => {
    const k = reportFormat(h);
    const fmt = HANDOFF_FORMATS[k];
    return `<section class="card"><div class="card-head"><h2>${k} handoff to the ${escapeHTML(String(h.to || 'evening nurse').toLowerCase())}</h2><span class="ehr-subtle">${when(h)} · ${byHTML(h)}</span></div>
      <dl class="cp-fields">
        ${fmt.severity ? `<dt>Illness severity</dt><dd><span class="status-chip ${h.severity === 'Unstable' ? 'status-new' : h.severity === 'Watcher' ? 'status-hold' : 'status-active'}">${escapeHTML(h.severity || '')}</span></dd>` : ''}
        ${fmt.fields.map(([name, title]) => `<dt>${escapeHTML(title)}</dt>${LIST_FIELDS.includes(name) && cpLines(h[name]).length > 1
          ? `<dd><ul>${cpLines(h[name]).map(a => `<li>${escapeHTML(a)}</li>`).join('')}</ul></dd>` : `<dd class="pre">${escapeHTML(h[name] || '')}</dd>`}`).join('')}
        <dt>${k === 'ISBAR' ? 'Read-back' : 'Synthesis'}</dt><dd>${h.synthesis ? (k === 'ISBAR' ? 'The receiving nurse repeated back the key points.' : 'The receiving nurse summarized the report back.') : '<span class="flag-abn">Not confirmed</span>'}</dd>
      </dl></section>`;
  };
  return `${pageHead('Hand-off report', `The shift ends at ${escapeHTML(s.shift.end)} · report format: ${key}`, chartButton('handoff', 'Give the hand-off report', true))}
    <section class="card"><div class="card-head"><h2>${key}</h2></div>
      <dl class="cp-fields">${HANDOFF_FORMATS[key].guide.map(([t, d]) => `<dt>${escapeHTML(t)}</dt><dd>${escapeHTML(d)}</dd>`).join('')}</dl></section>
    ${list.map(report).join('')}
    ${received.map(n => `<section class="card"><div class="card-head"><h2>Report received at the start of the shift</h2><span class="ehr-subtle">${when(n)} · ${escapeHTML(n.by)}</span></div><p class="pre">${escapeHTML(n.text)}</p></section>`).join('')}`;
}
