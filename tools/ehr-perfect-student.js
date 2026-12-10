// Used by tools/check-ehr.js: chart the answer key as the student at the current time point (runs in the page).
module.exports.perfectAtTp = function () {
  const s = clock.scenario, i = clock.tp, tp = s.timePoints[i];
  const now = nowMinutes(s, i), from = previousMinutes(s, i);
  const whenFor = key => { const m = minutesOf(key); return m > from && m <= now ? { day: key.day, time: key.time } : { day: tp.day, time: tp.time }; };
  tasksAt(i).forEach(task => {
    const [type, rowId] = task.type.split(':');
    if (type === 'ack') { acknowledge(ackTargetsAt(i)); return; }
    if (type === 'checkpoint') { const cp = checkpointById(rowId); work.checkpoints[rowId] = { answers: {}, submitted: {}, done: true, scores: Object.fromEntries(cp.questions.map((q, k) => [k, { score: 2, max: 2 }])) }; saveWork(); return; }
    keyEntriesFor(task, i).forEach(key => {
      let d;
      if (type === 'vitals') { const m = /^(\w+) ([\d.]+) L/.exec(key.o2 || ''); d = { t: key.t, p: key.p, rr: key.rr, sbp: key.sbp, dbp: key.dbp, spo2: key.spo2, pain: key.pain, o2device: m ? 'Nasal cannula' : 'Room air', o2flow: m ? Number(m[2]) : null, o2: key.o2 || 'Room air' }; }
      if (type === 'assessment') { const ex = (key.scoring || {}).expect || {}; d = { title: key.title, systems: ASSESSMENT_SYSTEMS.map(([name]) => ({ name, findings: (ex[name] || []).map(x => x.split('|')[0]), comment: '' })) }; }
      if (type === 'note') d = { format: 'Narrative', title: key.title || '', text: key.text };
      if (type === 'sbar') { const g = k => ((new RegExp(k + ': ([^\\n]*?)(?= (Background|Assessment|Recommendation):|$)')).exec(key.text) || [])[1] || 'x'; d = { to: 'Provider', situation: g('Situation'), background: g('Background'), assessment: g('Assessment'), recommendation: g('Recommendation') }; }
      if (type === 'io') d = { kind: key.kind, route: key.route, amount: key.amount, note: key.note || '' };
      if (type === 'glucose') d = { value: key.value, note: key.note || '' };
      if (type === 'line') d = { line: key.line, findings: key.scoring.expect, comment: '' };
      if (type.startsWith('risk-')) { const tool = RISK_TOOLS[type.slice(5)]; d = { choices: key.items.map((it, k) => tool.items[k][1].findIndex(o => o[1] === it[2])) }; }
      if (type === 'mar') {
        const row = marRowById(s, rowId);
        const when = { day: tp.day, time: tp.time };
        const m = minutesOf(when);
        const assess = {};
        (row.assess || []).forEach(k => { if (k === 'bp') { const v = s.vitals.filter(x => x.sbp != null && minutesOf(x) <= m).sort(byTime).pop(); assess.sbp = v.sbp; assess.dbp = v.dbp; } if (k === 'glucose') assess.glucose = s.glucose.filter(x => minutesOf(x) <= m).sort(byTime).pop().value; });
        d = { row: rowId, status: key.status, for: key.for || '', note: '', assess };
        if (row.scale) { d.units = expectedUnits(row, assess.glucose); d.dose = `${d.units} units`; } else d.dose = row.dose;
        if (row.site === 'subcut') d.site = 'Left abdomen';
        d.alerts = []; d.override = '';
        saveEntry('mar', d, when); return;
      }
      if (type === 'careplan') d = { problem: key.problem, priority: key.priority, relatedTo: key.relatedTo, evidence: key.evidence, goal: key.goal, interventions: key.interventions };
      if (type === 'cp-eval') { const plan = s.carePlans.find(p => p.id === key.plan); const mine = work.entries.find(e => e.type === 'careplan' && !e.error && e.data.problem === plan.problem); d = { plan: mine ? mine.id : key.plan, status: key.status, text: key.text, next: key.next, revision: key.revision || '' }; }
      if (['ipcp', 'teaching', 'handoff', 'transfusion', 'newborn'].includes(type)) { d = { ...key }; ['day', 'time', 'by', 'role', 'task', 'scoring'].forEach(k => delete d[k]); }
      saveEntry(type, d, whenFor(key));
    });
  });
};
