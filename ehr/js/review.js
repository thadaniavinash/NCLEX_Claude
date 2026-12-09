/* Review submitted files (Stage 6, ehr/?review=1): the instructor opens the students' submission PDFs (or
   backup files), and the page reads the data attached inside each one, scores it again against the answer key
   (scoring.js) and shows the class list, then each student's charting next to the key. The instructor rates
   the written work (Met / Partly met / Not met, with a comment) and downloads the results as a CSV file.

   Everything stays on the instructor's computer: the files are read in the browser, and the ratings are
   saved in this browser (localStorage EHR_REVIEW_KEY), keyed by each file's check code, so opening the same
   files again brings the ratings back. Nothing is sent anywhere. */

const EHR_REVIEW_KEY = 'cjl_ehr_review_v1';
const review = { subs: [], open: -1, scenarios: {} };

function readRatings() { try { return JSON.parse(localStorage.getItem(EHR_REVIEW_KEY) || '{}') || {}; } catch (e) { return {}; } }
function writeRatings(all) { try { localStorage.setItem(EHR_REVIEW_KEY, JSON.stringify(all)); } catch (e) {} }
function subStoreKey(d) { return `${d.scenarioId}|${d.submittedAt || d.savedAt}|${d.check || ''}|${(d.student && d.student.name) || ''}`; }
function subRatings(sub) { return readRatings()[sub.storeKey] || { ratings: {}, comments: {}, note: '' }; }

// Run fn with a submission loaded as "the student" (clock and work), then put everything back.
function withSubmission(sub, fn) {
  const saved = { scenario: clock.scenario, tp: clock.tp, mode: clock.mode, classCode: clock.classCode, entries: work.entries, checkpoints: work.checkpoints, student: work.student, submissions: work.submissions };
  clock.scenario = sub.scenario;
  clock.tp = Math.min(sub.data.tp || 0, sub.scenario.timePoints.length - 1);
  clock.mode = sub.data.mode || 'self';
  clock.classCode = sub.data.classCode || null;
  work.entries = (sub.data.entries || []).map(cleanEntry).filter(Boolean);
  work.checkpoints = sub.data.checkpoints || {};
  work.student = sub.data.student || null;
  work.submissions = [];
  work.rev += 1000;
  try { return fn(); } finally {
    Object.assign(clock, { scenario: saved.scenario, tp: saved.tp, mode: saved.mode, classCode: saved.classCode });
    Object.assign(work, { entries: saved.entries, checkpoints: saved.checkpoints, student: saved.student, submissions: saved.submissions });
    work.rev += 1000;
  }
}

async function scenarioFor(id) {
  if (!review.scenarios[id]) review.scenarios[id] = await loadScenario(id);
  return review.scenarios[id];
}

async function readSubmissionFile(file) {
  let data = null;
  if (/\.pdf$/i.test(file.name) || file.type === 'application/pdf') {
    const texts = await pdfEmbeddedTexts(await file.arrayBuffer());
    data = texts.map(t => { try { return JSON.parse(t); } catch (e) { return null; } }).find(d => d && d.app === 'clinical-judgment-lab-ehr') || null;
    if (!data) throw new Error('No simulated EHR data inside this PDF. Ask the student for the file made with “Make my submission file”.');
  } else {
    try { data = JSON.parse(await file.text()); } catch (e) { throw new Error('This file is not a submission or backup file.'); }
    if (!data || data.app !== 'clinical-judgment-lab-ehr') throw new Error('This file is not a submission or backup file.');
  }
  if (!Array.isArray(data.entries)) throw new Error('This file has no charting in it.');
  return data;
}

async function addReviewFiles(files) {
  const problems = [];
  for (const file of files) {
    try {
      const data = await readSubmissionFile(file);
      let scenario;
      try { scenario = await scenarioFor(data.scenarioId); } catch (e) { throw new Error(`The scenario “${data.scenarioTitle || data.scenarioId}” is not on this site.`); }
      const sub = { fileName: file.name, data, scenario, storeKey: subStoreKey(data), flags: [], same: JSON.stringify(data) };
      if (review.subs.some(x => x.same === sub.same)) { problems.push(`${file.name}: already in the list.`); continue; }
      if (data.kind !== 'submission') sub.flags.push('Backup file, not a submission: no student name or check code.');
      else if (submissionCheck(data) !== data.check) sub.flags.push('The data in this file was changed after the file was made (the check code does not match).');
      if ((data.scenarioVersion || 1) !== (scenario.version || 1)) sub.flags.push(`Made with version ${data.scenarioVersion || 1} of the scenario; this site has version ${scenario.version || 1}, so the answer key may differ.`);
      if (data.tp < scenario.timePoints.length - 1) sub.flags.push(`The chart reached ${data.tpTime || scenario.timePoints[data.tp].time}, not the end of the shift; later tasks are not scored.`);
      sub.result = withSubmission(sub, () => scoreShift());
      if (sub.result.overrides.length) sub.flags.push(`${sub.result.overrides.length} medication safety ${sub.result.overrides.length === 1 ? 'alert' : 'alerts'} overridden.`);
      review.subs.push(sub);
    } catch (e) {
      problems.push(`${file.name}: ${e.message}`);
    }
  }
  review.subs.sort((a, b) => studentName(a).localeCompare(studentName(b)));
  renderReview(problems);
}

function studentName(sub) {
  const st = sub.data.student;
  return st && st.name ? st.name : sub.fileName.replace(/\.(pdf|json)$/i, '');
}

function subScores(sub) {
  const r = subRatings(sub);
  applyRatings(sub.result, r.ratings);
  return { result: sub.result, overall: overallPct(sub.result), ratings: r };
}

/* ---------- The page ---------- */
function startReview() {
  document.title = `Review submissions · ${EHR_APP_NAME}`;
  renderReview([]);
}

function renderReview(problems) {
  const app = document.getElementById('app');
  app.innerHTML = `
    <header class="ehr-top">
      <a class="ehr-brand" href="./"><span><span class="ehr-brand-name">${EHR_APP_NAME}</span><span class="ehr-brand-sub">Simulated EHR · instructor</span></span></a>
      <div class="ehr-assignment">Review submissions</div>
      <span class="ehr-saved">Files stay on this computer</span>
    </header>
    <main class="page-wide" id="ehr-main" tabindex="-1">${review.open >= 0 && review.subs[review.open] ? reviewDetailHTML(review.subs[review.open]) : reviewListHTML(problems)}</main>`;
  const main = app.querySelector('#ehr-main');
  main.addEventListener('click', onReviewClick);
  main.addEventListener('change', onReviewChange);
  main.addEventListener('input', onReviewInput);
  const drop = main.querySelector('#review-drop');
  if (drop) {
    ['dragenter', 'dragover'].forEach(t => drop.addEventListener(t, e => { e.preventDefault(); drop.classList.add('is-over'); }));
    ['dragleave', 'drop'].forEach(t => drop.addEventListener(t, () => drop.classList.remove('is-over')));
    drop.addEventListener('drop', e => { e.preventDefault(); if (e.dataTransfer.files.length) addReviewFiles([...e.dataTransfer.files]); });
  }
}

function reviewListHTML(problems) {
  const rows = review.subs.map((sub, i) => {
    const { result, overall } = subScores(sub);
    const n = result.counts;
    const cp = result.all.filter(t => t.category === 'checkpoint');
    const cat = id => pctText(result.cats[id].pct);
    return `<tr><th scope="row"><button type="button" class="link-btn" data-open="${i}">${escapeHTML(studentName(sub))}</button>${sub.data.student && sub.data.student.number ? `<span class="range">${escapeHTML(sub.data.student.number)}</span>` : ''}</th>
      <td>${escapeHTML(sub.scenario.title)}<span class="range">${sub.data.submittedAt ? escapeHTML(new Date(sub.data.submittedAt).toLocaleString()) : 'Backup'}</span></td>
      <td class="num">${escapeHTML(sub.data.tpTime || '')}</td>
      <td class="num">${n.onTime + n.late} of ${n.total}${n.late ? `<span class="range">${n.late} late</span>` : ''}</td>
      <td class="num">${cat('chart')}</td><td class="num">${cat('meds')}</td><td class="num">${cat('plan')}</td>
      <td class="num">${cp.length ? `${cp.reduce((a, t) => a + t.earned, 0)}/${cp.reduce((a, t) => a + t.possible, 0)}` : '—'}</td>
      <td class="num">${result.cats.written.of ? `${pctText(result.cats.written.pct)}<span class="range">${result.cats.written.rated} of ${result.cats.written.of} rated</span>` : '—'}</td>
      <td class="num"><strong>${pctText(overall)}</strong></td>
      <td>${sub.flags.length ? `<span class="status-chip status-hold" title="${escapeHTML(sub.flags.join(' '))}">${sub.flags.length} ${sub.flags.length === 1 ? 'note' : 'notes'}</span>` : ''}</td></tr>`;
  }).join('');
  return `<div class="ehr-page-head"><div><h1>Review submissions</h1><span class="ehr-muted">Open your students’ submission files to score them against the answer key</span></div>
      ${review.subs.length ? `<div class="page-actions"><button type="button" class="btn btn-primary" data-review="csv">Download results (CSV)</button><button type="button" class="btn btn-quiet" data-review="clear">Clear the list</button></div>` : ''}</div>
    <section class="card review-drop" id="review-drop">
      <p><strong>Drop submission files here</strong>, or choose them. Students make them with “Finish the shift”; backup files (.json) work too.</p>
      <label class="btn btn-primary file-btn">Choose files<input type="file" multiple accept=".pdf,application/pdf,.json,application/json" data-review="files"></label>
      <p class="ehr-subtle">The files are read in this browser and never uploaded. Your ratings are saved in this browser, so opening the same files again brings them back.</p>
      ${problems && problems.length ? `<div class="notice notice-warn" role="alert">${problems.map(escapeHTML).join('<br>')}</div>` : ''}
    </section>
    ${review.subs.length ? `<section class="card"><div class="card-head"><h2>Students</h2><span class="ehr-subtle">${review.subs.length} ${review.subs.length === 1 ? 'file' : 'files'}</span></div>
      <div class="table-wrap"><table class="ehr-table review-table"><thead><tr><th scope="col">Student</th><th scope="col">Scenario · file made</th><th scope="col">Chart reached</th><th scope="col">Tasks done</th>
        <th scope="col">Charting</th><th scope="col">Medications and orders</th><th scope="col">Communication and care planning</th><th scope="col">Checkpoints</th><th scope="col">Written work</th><th scope="col">Overall</th><th scope="col">Notes</th></tr></thead>
        <tbody>${rows}</tbody></table></div>
      <p class="ehr-subtle">Overall = the average of the category scores (written work once rated). Each task: 1 point for charting it on time (½ if late), plus 1 point for each detail that matches the answer key.</p></section>` : ''}`;
}

function reviewDetailHTML(sub) {
  const { result, ratings } = subScores(sub);
  const d = sub.data;
  const st = d.student || {};
  return withSubmission(sub, () => `
    <div class="ehr-page-head"><div><h1>${escapeHTML(studentName(sub))}</h1><span class="ehr-muted">${escapeHTML(sub.scenario.title)} · ${escapeHTML(sub.fileName)}</span></div>
      <div class="page-actions"><button type="button" class="btn btn-quiet" data-review="back">All students</button>
        ${review.open > 0 ? '<button type="button" class="btn btn-quiet" data-review="prev">← Previous</button>' : ''}${review.open < review.subs.length - 1 ? '<button type="button" class="btn btn-quiet" data-review="next">Next →</button>' : ''}</div></div>
    ${sub.flags.map(f => `<div class="notice notice-warn">${escapeHTML(f)}</div>`).join('')}
    <section class="card"><dl class="kv">
      ${[['Student number', st.number], ['Section or group', st.section], ['File made', d.submittedAt ? new Date(d.submittedAt).toLocaleString() : ''], ['Pacing', d.mode === 'class' ? `Class-paced (${d.classCode})` : 'Self-paced'],
        ['Chart reached', d.tpTime], ['Check code', d.check], ['Entries', `${(d.entries || []).filter(e => !e.error).length} in the chart, ${result.errors} marked as entered in error, ${result.lateEntries} late`]]
        .filter(x => x[1]).map(([k, v]) => `<dt>${escapeHTML(k)}</dt><dd>${escapeHTML(v)}</dd>`).join('')}</dl></section>
    <section class="card" id="review-tiles"><div class="card-head"><h2>Scores</h2></div>${scoreTilesHTML(result, { instructor: true })}</section>
    ${result.overrides.length ? `<section class="card"><div class="card-head"><h2>Medication safety alerts overridden</h2></div><ul class="new-list">${result.overrides.map(e => `<li>${escapeHTML(e.time)} · ${escapeHTML(marSummary(e.data))}: ${escapeHTML((e.data.alerts || []).join(' '))} <span class="ehr-subtle">Reason given: ${escapeHTML(e.data.override)}</span></li>`).join('')}</ul></section>` : ''}
    ${result.tps.map(tp => `<h2 class="rv-tp">${escapeHTML(tp.tp.time)} · ${escapeHTML(tp.tp.title)}</h2>${tp.tasks.map(t => taskReviewHTML(t, { instructor: true, ratings: ratings.ratings, comments: ratings.comments })).join('') || emptyNote('Nothing to chart.')}`).join('')}
    ${otherEntriesHTML(result)}
    <section class="card"><div class="card-head"><h2>Your notes on this submission</h2></div>
      <label class="field"><span class="field-label">Notes (saved in this browser)</span><textarea rows="3" data-note>${escapeHTML(ratings.note || '')}</textarea></label></section>`);
}

// Entries that no task asked for (extra charting), so the instructor sees everything.
function otherEntriesHTML(result) {
  const used = new Set();
  result.all.forEach(t => (t.items || []).forEach(it => { if (it.mine) used.add(it.mine.id); }));
  const extra = work.entries.filter(e => !e.error && e.type !== 'ack' && !used.has(e.id)).sort(byTime);
  if (!extra.length) return '';
  return `<h2 class="rv-tp">Other charting</h2><section class="card"><p class="ehr-subtle">Entries that are not compared with the answer key (more than the tasks asked for).</p>
    ${extra.map(e => { const o = chartFormOf(e); return `<div class="rv-extra"><p><strong>${escapeHTML(fmtWhen(e))} · ${escapeHTML(e.type === 'mar' && o && o.row ? `${o.row.name} ${o.row.dose}` : CHART_TYPES[e.type].label)}</strong>${e.late ? ' <span class="ehr-subtle">late entry</span>' : ''}</p>${kvHTML(entryLines(e.type, o))}</div>`; }).join('')}</section>`;
}

function saveSubRatings(sub, change) {
  const all = readRatings();
  const r = all[sub.storeKey] || { ratings: {}, comments: {}, note: '' };
  change(r);
  r.student = studentName(sub);
  r.updatedAt = new Date().toISOString();
  all[sub.storeKey] = r;
  writeRatings(all);
}

function refreshTiles(sub) {
  const box = document.getElementById('review-tiles');
  if (!box) return;
  const { result } = subScores(sub);
  box.innerHTML = `<div class="card-head"><h2>Scores</h2></div>${scoreTilesHTML(result, { instructor: true })}`;
}

function onReviewClick(e) {
  const open = e.target.closest('[data-open]');
  if (open) { review.open = Number(open.dataset.open); renderReview([]); window.scrollTo(0, 0); return; }
  const clear = e.target.closest('[data-rate-clear]');
  if (clear) {
    const sub = review.subs[review.open];
    saveSubRatings(sub, r => { delete r.ratings[clear.dataset.rateClear]; });
    document.querySelectorAll(`[data-rate="${CSS.escape(clear.dataset.rateClear)}"]`).forEach(x => { x.checked = false; });
    refreshTiles(sub);
    return;
  }
  const btn = e.target.closest('[data-review]');
  if (!btn || btn.tagName === 'INPUT') return;
  const act = btn.dataset.review;
  if (act === 'back') { review.open = -1; renderReview([]); }
  if (act === 'prev' || act === 'next') { review.open += act === 'next' ? 1 : -1; renderReview([]); window.scrollTo(0, 0); }
  if (act === 'clear') { review.subs = []; review.open = -1; renderReview([]); }
  if (act === 'csv') downloadReviewCsv();
}

function onReviewChange(e) {
  const files = e.target.closest('input[data-review="files"]');
  if (files && files.files.length) { addReviewFiles([...files.files]); return; }
  const rate = e.target.closest('[data-rate]');
  if (rate) {
    const sub = review.subs[review.open];
    saveSubRatings(sub, r => { r.ratings[rate.dataset.rate] = Number(rate.value); });
    refreshTiles(sub);
  }
}

function onReviewInput(e) {
  const sub = review.subs[review.open];
  if (!sub) return;
  const c = e.target.closest('[data-comment]');
  if (c) saveSubRatings(sub, r => { r.comments[c.dataset.comment] = c.value; });
  if (e.target.matches('[data-note]')) saveSubRatings(sub, r => { r.note = e.target.value; });
}

function csvCell(v) {
  const t = v == null ? '' : String(v);
  return /[",\n;]/.test(t) ? `"${t.replace(/"/g, '""')}"` : t;
}

function downloadReviewCsv() {
  const pct = v => (v == null ? '' : Math.round(v * 100));
  const head = ['Student', 'Student number', 'Section or group', 'Scenario', 'Scenario version', 'File made', 'Chart reached', 'Tasks', 'Done on time', 'Late', 'Partly done', 'Not done',
    'Assessment and charting %', 'Medications and orders %', 'Communication and care planning %', 'Checkpoint points', 'Checkpoint maximum', 'Checkpoints %', 'Written work %', 'Written tasks rated', 'Overall %', 'Notes', 'Your notes'];
  const lines = [head.map(csvCell).join(',')];
  review.subs.forEach(sub => {
    const { result, overall, ratings } = subScores(sub);
    const n = result.counts;
    const cp = result.all.filter(t => t.category === 'checkpoint');
    const st = sub.data.student || {};
    lines.push([studentName(sub), st.number, st.section, sub.scenario.title, sub.data.scenarioVersion, sub.data.submittedAt, sub.data.tpTime, n.total, n.onTime, n.late, n.partial, n.missing,
      pct(result.cats.chart.pct), pct(result.cats.meds.pct), pct(result.cats.plan.pct), cp.reduce((a, t) => a + t.earned, 0), cp.reduce((a, t) => a + t.possible, 0), pct(result.cats.checkpoint.pct),
      pct(result.cats.written.pct), `${result.cats.written.rated} of ${result.cats.written.of}`, pct(overall), sub.flags.join(' '), ratings.note].map(csvCell).join(','));
  });
  const bytes = new TextEncoder().encode('﻿' + lines.join('\r\n') + '\r\n');
  downloadBytes(bytes, `ehr-results-${new Date().toISOString().slice(0, 10)}.csv`, 'text/csv');
}
