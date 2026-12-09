/* Finishing the shift (Stage 6): the end-of-shift checklist, the submission file and the debrief.

   - Finish the shift (#/finish): every task of the time points reached, done / late / not done, with a way to
     chart what is missing (a late entry); orders not acknowledged; checkpoints not finished; forms not saved.
   - Submission file: a PDF of the student's charting (checklist, scores, every entry by time point, the
     checkpoint answers) with the same data attached inside it as JSON (ehr-submission.json), which the
     instructor's review page (review.js) reads and scores again. Nothing is sent anywhere: the student hands the
     file in as the instructor asks (for example, on the course site). The student's name is typed for the file
     only and kept in this browser with the work.
   - Debrief (#/debrief): after the file is made, the student's charting next to the primary nurse's (the
     answer key), with the scores, unless the scenario says debrief: 'never'. In exam conditions
     (checkpointMode 'exam') checkpoint answers and scores are not shown to the student.
   A check code (a hash of the data) shows whether the data was changed after the file was made; it stops casual
   edits only, as the answer key is in the public scenario file anyway. */

const SUBMISSION_FILE = 'ehr-submission.json';

function debriefAllowed() {
  return clock.scenario.debrief !== 'never' && work.submissions.length > 0;
}

function submissionCheck(d) {
  const text = JSON.stringify([d.scenarioId, d.scenarioVersion, d.tp, d.student, d.submittedAt, d.entries, d.checkpoints]);
  return hashString(`a|${text}`).toString(16).padStart(8, '0') + hashString(`b|${text}`).toString(16).padStart(8, '0');
}

function changedSinceSubmission() {
  const last = work.submissions[work.submissions.length - 1];
  if (!last) return false;
  return work.entries.some(e => (e.editedAt || e.savedAt) > last.at)
    || Object.values(work.checkpoints || {}).some(r => (r.doneAt || r.startedAt || '') > last.at);
}

/* ---------- The checklist ---------- */
function checklistData() {
  const result = scoreShift();
  const s = clock.scenario;
  const open = ackTargetsBetween(-Infinity, nowMin()).filter(t => !isAcknowledged(t.key));
  const drafts = Object.keys(work.drafts || {}).filter(t => CHART_TYPES[t]);
  const cps = checkpointsList().filter(cp => !checkpointDone(cp.id));
  return { result, s, open, drafts, cps };
}

function checklistHTML(c) {
  const { result, s } = c;
  const row = (t, tp) => {
    const sym = t.status === 'on-time' ? '✓' : t.status === 'late' ? '✓' : t.status === 'partial' ? '◐' : '';
    const fix = t.status === 'on-time' || t.status === 'late' ? ''
      : t.type.startsWith('checkpoint:') ? chartButton(t.type, 'Open')
      : t.type === 'ack' ? '<a class="btn btn-quiet" href="#/orders">Orders</a>'
      : t.type.startsWith('mar:') ? (tp.index === clock.tp ? chartButton(t.type, 'Give or hold') : '<span class="ehr-subtle">Missed dose</span>')
      : `<button type="button" class="btn btn-quiet" data-chart="${escapeHTML(t.type)}"${tp.index < clock.tp ? ` data-time="${escapeHTML(tp.tp.time)}"` : ''}>${tp.index < clock.tp ? 'Chart a late entry' : 'Chart'}</button>`;
    return `<li class="${t.status === 'on-time' || t.status === 'late' ? 'is-done' : ''}"><span class="task-check" aria-hidden="true">${sym}</span><span>${escapeHTML(t.label)}${t.status === 'late' ? ' <span class="ehr-subtle">(late entry)</span>' : ''}${t.status === 'partial' ? ' <span class="ehr-subtle">(partly done)</span>' : ''}</span>${fix}</li>`;
  };
  return result.tps.map(tp => `<h3 class="cl-time">${escapeHTML(tp.tp.time)} · ${escapeHTML(tp.tp.title)}</h3>
    ${tp.tasks.length ? `<ul class="task-list">${tp.tasks.map(t => row(t, tp)).join('')}</ul>` : '<p class="ehr-subtle">Nothing to chart.</p>'}`).join('')
    + (clock.tp < s.timePoints.length - 1 ? `<p class="ehr-subtle">Later time points (${s.timePoints.slice(clock.tp + 1).map(t => escapeHTML(t.time)).join(', ')}) add more.</p>` : '');
}

function finishPage() {
  const c = checklistData();
  const { result, s } = c;
  const n = result.counts;
  const done = n.onTime + n.late;
  const last = isLastTimePoint();
  const st = work.student || {};
  const subs = work.submissions;
  const lastSub = subs[subs.length - 1];
  const more = [];
  if (c.open.length) more.push(`<li><span class="task-check" aria-hidden="true"></span><span>${c.open.length} ${c.open.length === 1 ? 'order' : 'orders'} not acknowledged</span><a class="btn btn-quiet" href="#/orders">Orders</a></li>`);
  c.drafts.forEach(t => more.push(`<li><span class="task-check" aria-hidden="true"></span><span>Unsaved form: ${escapeHTML(CHART_TYPES[t].label)} (not in the chart until you save it)</span>${chartButton(t, 'Open')}</li>`));
  return `${pageHead('Finish the shift', 'End-of-shift checklist and your submission file')}
    ${last ? '' : `<div class="notice notice-warn">The shift runs until ${escapeHTML(s.timePoints[s.timePoints.length - 1].time)}; the chart is at ${escapeHTML(s.timePoints[clock.tp].time)}. ${clock.mode === 'class' ? 'Your instructor moves the class on. Make your file when your instructor asks for it.' : 'You can make your file now, but it will not have the rest of the shift.'}</div>`}
    <section class="card"><div class="card-head"><h2>Checklist</h2><span class="ehr-subtle">${done} of ${n.total} tasks done${n.late ? ` · ${n.late} late` : ''}</span></div>
      ${checklistHTML(c)}
      ${more.length ? `<h3 class="cl-time">Also</h3><ul class="task-list">${more.join('')}</ul>` : ''}
      <p class="ehr-subtle">A late entry is charted for the time it happened (the time field), and the chart shows it as a late entry. A missed medication dose cannot be given afterwards.</p></section>
    <section class="card"><div class="card-head"><h2>Your submission file</h2></div>
      <p>The file is a PDF of your charting, with your work also stored inside it for your instructor’s review page. Nothing is sent anywhere: hand the file in as your instructor asks (for example, on the course site).</p>
      ${lastSub ? `<p class="notice${changedSinceSubmission() ? ' notice-warn' : ''}">You made a file at ${escapeHTML(new Date(lastSub.at).toLocaleString())} (${escapeHTML(lastSub.file)}).${changedSinceSubmission() ? ' You changed your charting after that: make a new file and hand that one in.' : ''}</p>` : ''}
      <form id="submit-form" class="form-grid form-grid-wide" novalidate>
        <label class="field"><span class="field-label">Your name (as your instructor knows you)</span><input name="name" type="text" autocomplete="name" required value="${escapeHTML(st.name || '')}"></label>
        <label class="field"><span class="field-label">Student number (optional)</span><input name="number" type="text" autocomplete="off" value="${escapeHTML(st.number || '')}"></label>
        <label class="field"><span class="field-label">Course section or group (optional)</span><input name="section" type="text" autocomplete="off" value="${escapeHTML(st.section || '')}"></label>
        <label class="check"><input type="checkbox" name="own" value="yes"${st.own ? ' checked' : ''}><span>This is my own work.</span></label>
        <p class="form-error" role="alert" hidden></p>
        <div class="link-row"><button class="btn btn-primary" type="submit">${lastSub ? 'Make a new submission file (PDF)' : 'Make my submission file (PDF)'}</button>
          <button class="btn btn-quiet" type="button" data-action="backup">Download a backup</button></div>
      </form>
      <p class="ehr-subtle">Your name goes into the file only; it stays in this browser with your work.</p></section>
    ${debriefAllowed() ? `<section class="card"><div class="card-head"><h2>Debrief</h2></div><p>Compare your charting with the primary nurse’s, task by task, with your scores.</p><div class="link-row"><a class="btn btn-primary" href="#/debrief">Open the debrief</a></div></section>` : ''}`;
}

function onSubmitForm(form) {
  const f = new FormData(form);
  const student = { name: String(f.get('name') || '').trim(), number: String(f.get('number') || '').trim(), section: String(f.get('section') || '').trim(), own: f.get('own') === 'yes' };
  const errors = [];
  if (!student.name) errors.push('Type your name, so your instructor knows whose file it is.');
  if (!student.own) errors.push('Confirm that this is your own work.');
  const box = form.querySelector('.form-error');
  if (errors.length) { box.innerHTML = errors.map(escapeHTML).join('<br>'); box.hidden = false; return; }
  box.hidden = true;
  work.student = student;
  const payload = submissionPayload(student);
  const bytes = buildSubmissionPdf(payload);
  const file = submissionFileName(student);
  downloadBytes(bytes, file, 'application/pdf');
  work.submissions.push({ at: payload.submittedAt, file, check: payload.check, tp: clock.tp });
  saveWork();
  toast('Your submission file is downloaded. Hand it in as your instructor asks.');
  renderChart();
}

function submissionFileName(student) {
  const slug = String(student.name).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'student';
  const d = new Date();
  const stamp = `${d.getFullYear()}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}-${String(d.getHours()).padStart(2, '0')}${String(d.getMinutes()).padStart(2, '0')}`;
  return `EHR-${clock.scenario.id}-${slug}-${stamp}.pdf`;
}

function downloadBytes(bytes, name, type) {
  const blob = new Blob([bytes], { type });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}

function submissionPayload(student) {
  const s = clock.scenario;
  const d = {
    app: 'clinical-judgment-lab-ehr', kind: 'submission', format: 1,
    scenarioId: s.id, scenarioVersion: s.version || 1, scenarioTitle: s.title, course: s.course,
    mode: clock.mode, classCode: clock.classCode, tp: clock.tp, tpTime: s.timePoints[clock.tp].time,
    student, submittedAt: new Date().toISOString(),
    entries: work.entries, checkpoints: work.checkpoints
  };
  d.check = submissionCheck(d);
  return d;
}

/* ---------- The PDF ---------- */
function buildSubmissionPdf(payload) {
  const s = clock.scenario;
  const st = payload.student;
  const showResults = s.debrief !== 'never';
  const hideCp = checkpointMode() === 'exam';
  const result = scoreShift();
  const doc = new PdfDoc({ title: `${s.title} · ${st.name}`, footer: `${EHR_APP_NAME} · Simulated EHR · ${st.name} · ${s.title}` });
  doc.text(`${EHR_APP_NAME} · Simulated EHR`, { size: 9, color: [0.39, 0.45, 0.55], after: 2 });
  doc.heading('Shift submission', 1);
  doc.pairs([
    ['Student', st.name], ['Student number', st.number], ['Section or group', st.section],
    ['Scenario', `${s.title} (${s.course})`], ['Shift', s.shift.label],
    ['Pacing', payload.mode === 'class' ? `Class-paced (class code ${payload.classCode})` : 'Self-paced'],
    ['Chart reached', `${payload.tpTime} (time point ${payload.tp + 1} of ${s.timePoints.length})`],
    ['File made', new Date(payload.submittedAt).toLocaleString()], ['Check code', payload.check]
  ]);
  doc.text('This file holds the student’s charting from the simulated EHR. The same data is attached inside the file (ehr-submission.json); the instructor’s review page reads it and compares it with the answer key. The check code shows whether the data was changed after the file was made.', { size: 9, color: [0.28, 0.33, 0.41], after: 8 });

  doc.heading('End-of-shift checklist', 2);
  const rows = [];
  result.tps.forEach(tp => tp.tasks.forEach(t => rows.push([`${tp.tp.time}`, t.label, STATUS_TEXT[t.status] + (showResults && !(t.checkpoint && hideCp) ? ` · ${pctText(t.earned / t.possible)}` : '')])));
  doc.table([{ title: 'Time', width: 0.1 }, { title: 'Task', width: 0.62 }, { title: showResults ? 'Status · score' : 'Status', width: 0.28 }], rows);
  const n = result.counts;
  doc.text(`${n.onTime + n.late} of ${n.total} tasks done (${n.late} late, ${n.partial} partly done, ${n.missing} not done). Entries marked as entered in error: ${result.errors}.${result.overrides.length ? ` Medication safety alerts overridden: ${result.overrides.length}.` : ''}`, { size: 9 });

  if (showResults) {
    doc.heading('Scores worked out by the app', 2);
    const catRows = SCORE_CATEGORIES.filter(([id]) => id !== 'written').map(([id, label]) => {
      if (id === 'checkpoint' && hideCp) return [label, 'Reviewed by the instructor'];
      return [label, pctText(result.cats[id].pct)];
    });
    catRows.push(['Written work', 'Rated by the instructor']);
    doc.table([{ title: 'Category', width: 0.6 }, { title: 'Score', width: 0.4 }], catRows);
    doc.text('Each task: 1 point for charting it on time (½ if late), plus 1 point for each detail that matches the answer key. A category’s score is the average of its tasks.', { size: 9, color: [0.28, 0.33, 0.41] });
  }

  doc.heading('Charting', 2);
  const live = work.entries.filter(e => !e.error && e.type !== 'ack').sort((a, b) => byTime(a, b) || (a.savedAt > b.savedAt ? 1 : -1));
  s.timePoints.slice(0, clock.tp + 1).forEach((tp, i) => {
    const list = live.filter(e => windowOf(minutesOf(e)) === i);
    const acks = work.entries.filter(e => !e.error && e.type === 'ack' && e.tp === i);
    if (!list.length && !acks.length) return;
    doc.heading(`${tp.time} · ${tp.title}`, 3);
    list.forEach(e => {
      const o = chartFormOf(e);
      const label = e.type === 'mar' && o && o.row ? `${o.row.name} ${o.row.dose}` : CHART_TYPES[e.type].label;
      doc.text(`${e.time} · ${label}${e.late ? ` · late entry, written at ${s.timePoints[e.tp] ? s.timePoints[e.tp].time : ''}` : ''}${e.editedAt ? ' · edited' : ''}`, { bold: true, size: 10, after: 1 });
      doc.pairs(entryLines(e.type, o), { size: 9, labelWidth: 120, after: 4 });
    });
    if (acks.length) {
      doc.text('Orders acknowledged', { bold: true, size: 10, after: 1 });
      acks.forEach(a => doc.text(`${a.time} · ${a.data.readBack ? 'Read back: ' : ''}${a.data.label || ''}`, { size: 9, indent: 12, after: 1 }));
      doc.space(4);
    }
  });
  const errs = work.entries.filter(e => e.error);
  if (errs.length) {
    doc.heading('Entries marked as entered in error', 3);
    errs.forEach(e => doc.text(`${e.time} · ${CHART_TYPES[e.type].label}: ${entrySummary(e)} (${e.errorReason || 'entered in error'})`, { size: 9, after: 1 }));
  }

  const cps = checkpointsList();
  if (cps.length) {
    doc.heading('Clinical judgment checkpoints', 2);
    cps.forEach(cp => {
      const rec = checkpointRecord(cp.id) || {};
      const sc = checkpointScore(cp.id);
      doc.heading(`${cp.title}${showResults && !hideCp && sc ? ` · ${sc.score} of ${sc.max} points` : ''}${rec.done ? '' : ' · not finished'}`, 3);
      cp.questions.forEach((q, qi) => {
        const d = describeAnswer(q.question, (rec.answers || {})[qi]);
        const qs = (rec.scores || {})[qi];
        doc.text(`Question ${qi + 1} · ${CJ_STEP_NAMES[q.step] || ''}${showResults && !hideCp && qs ? ` · ${qs.score} of ${qs.max}` : ''}`, { bold: true, size: 9, after: 1 });
        doc.text(plainText(q.question.stem), { size: 9, after: 2, color: [0.28, 0.33, 0.41] });
        doc.pairs([['Answer', d.mine.join('\n')], showResults && !hideCp ? ['Answer key', d.key.join('\n')] : null].filter(Boolean), { size: 9, labelWidth: 80, after: 4 });
      });
    });
  }
  doc.attach(SUBMISSION_FILE, JSON.stringify(payload), 'application/json', 'Simulated EHR submission data');
  return doc.output();
}

/* ---------- Debrief ---------- */
function scoreTilesHTML(result, opts = {}) {
  const tile = (label, value, sub) => `<div class="tile"><span class="tile-label">${escapeHTML(label)}</span><span class="tile-value">${value}</span><span class="tile-sub">${sub || ''}</span></div>`;
  const tiles = SCORE_CATEGORIES.map(([id, label]) => {
    const c = result.cats[id] || {};
    if (id === 'checkpoint' && opts.hideCheckpoint) return tile(label, '—', 'Reviewed by your instructor');
    if (id === 'written') return opts.instructor ? tile(label, pctText(c.pct), c.of ? `${c.rated} of ${c.of} rated` : 'No written tasks') : tile(label, '—', 'Rated by your instructor');
    if (id === 'checkpoint') {
      const cpTasks = result.all.filter(t => t.category === 'checkpoint');
      return tile(label, pctText(c.pct), cpTasks.length ? `${cpTasks.reduce((a, t) => a + t.earned, 0)} of ${cpTasks.reduce((a, t) => a + t.possible, 0)} points` : 'None');
    }
    return tile(label, pctText(c.pct), c.list && c.list.length ? `${c.list.length} ${c.list.length === 1 ? 'task' : 'tasks'}` : 'No tasks');
  });
  const overall = overallPct(result, { hideCheckpoints: opts.hideCheckpoint });
  tiles.unshift(tile(opts.instructor ? 'Overall' : 'Score worked out by the app', `<strong>${pctText(overall)}</strong>`, opts.instructor ? 'Average of the categories with a score' : 'Average of the categories above that have a score'));
  return `<div class="grid-tiles score-tiles">${tiles.join('')}</div>`;
}

function debriefPage() {
  if (!debriefAllowed()) {
    return `${pageHead('Debrief', 'Your charting next to the primary nurse’s (the answer key)')}<section class="card"><p>${clock.scenario.debrief === 'never' ? 'Your instructor goes over the answer key with you after the shift.' : 'The debrief compares your charting with the primary nurse’s charting (the answer key), task by task, with your scores. It opens after you make your submission file in Finish the shift.'}</p><div class="link-row"><a class="btn btn-primary" href="#/finish">Finish the shift</a></div></section>`;
  }
  const result = scoreShift();
  const hideCp = checkpointMode() === 'exam';
  const n = result.counts;
  return `${pageHead('Debrief', 'Your charting next to the primary nurse’s (the answer key)')}
    ${changedSinceSubmission() ? '<div class="notice notice-warn">You changed your charting after making your file. The debrief shows your charting now; make a new file in Finish the shift.</div>' : ''}
    <section class="card"><div class="card-head"><h2>Your scores</h2><span class="ehr-subtle">${n.onTime + n.late} of ${n.total} tasks done${n.late ? ` · ${n.late} late` : ''}</span></div>
      ${scoreTilesHTML(result, { hideCheckpoint: hideCp })}
      <p class="ehr-subtle">Each task: 1 point for charting it on time (½ if late), plus 1 point for each detail that matches the answer key (✓). A detail marked · is for comparing only. A marked assessment finding that the bedside does not support costs a point (✗).</p></section>
    ${result.overrides.length ? `<section class="card"><div class="card-head"><h2>Medication safety alerts you overrode</h2></div><ul class="new-list">${result.overrides.map(e => `<li>${escapeHTML(e.time)} · ${escapeHTML(marSummary(e.data))}: ${escapeHTML((e.data.alerts || []).join(' '))} <span class="ehr-subtle">Your reason: ${escapeHTML(e.data.override)}</span></li>`).join('')}</ul></section>` : ''}
    ${result.tps.map(tp => `<h2 class="rv-tp">${escapeHTML(tp.tp.time)} · ${escapeHTML(tp.tp.title)}</h2>${tp.tasks.map(t => taskReviewHTML(t, { hideCheckpoint: hideCp })).join('') || emptyNote('Nothing to chart.')}`).join('')}`;
}
