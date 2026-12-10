/* Clinical judgment checkpoints (Stage 5): NCLEX-style questions at points in the shift, answered in the
   real question player of the practice site (../index.html?embed=checkpoint, js/embed-checkpoint.js) in a
   panel beside the chart, so the student can look things up in the chart while answering.

   Scenario: checkpoints: [{ id, tp: '<time point id>', title, intro, questions: [{ step: 0–5, question }] }]
   (question = a question in the practice site's format) and checkpointMode: 'practice' (each answer is
   scored with its rationale shown right away; the default) or 'exam' (no feedback until the end).
   A checkpoint is a task of its time point; in self-paced mode the chart cannot leave that time point
   until it is finished. Answers are kept in work.checkpoints[id] = { answers, submitted, scores, step,
   done, startedAt, doneAt } in the same browser record as the charting, and in the backup file. */

const CJ_STEP_NAMES = ['Recognize findings', 'Analyze findings', 'Prioritize hypotheses', 'Generate solutions', 'Take action', 'Evaluate outcomes'];

const checkpointUI = { id: null, review: false, ready: false, frame: null, minimized: false };

function checkpointMode() { return clock.scenario.checkpointMode === 'exam' ? 'exam' : 'practice'; }

function checkpointById(id) { return (clock.scenario.checkpoints || []).find(c => c.id === id); }

function checkpointsAt(tpIndex) {
  const tp = clock.scenario.timePoints[tpIndex];
  return (clock.scenario.checkpoints || []).filter(c => tp && c.tp === tp.id);
}

function checkpointRecord(id) { return (work.checkpoints || {})[id] || null; }

function checkpointDone(id) { const r = checkpointRecord(id); return !!(r && r.done); }

function checkpointScore(id) {
  const r = checkpointRecord(id);
  const cp = checkpointById(id);
  if (!r || !cp) return null;
  let score = 0, max = 0;
  cp.questions.forEach((q, i) => { const sc = (r.scores || {})[i]; if (sc) { score += sc.score; max += sc.max; } });
  return { score, max };
}

function checkpointItem(cp) {
  return {
    id: `ehr_${clock.scenario.id}_${cp.id}`, title: cp.title, isStandalone: true, course: clock.scenario.course,
    screens: cp.questions.map(q => ({ step: q.step, leftContent: { intro: '', tabs: [] }, question: JSON.parse(JSON.stringify(q.question)) }))
  };
}

function checkpointStatusText(cp) {
  const r = checkpointRecord(cp.id);
  if (!r) return 'Not started';
  if (!r.done) {
    const n = Object.values(r.submitted || {}).filter(Boolean).length;
    return `${n} of ${cp.questions.length} answered`;
  }
  const sc = checkpointScore(cp.id);
  return checkpointMode() === 'practice' && sc ? `Finished · ${sc.score} of ${sc.max} points` : 'Finished';
}

/* ---------- The panel ---------- */
function ensureCheckpointPanel() {
  let panel = document.getElementById('ehr-checkpoint');
  if (panel) return panel;
  panel = document.createElement('aside');
  panel.id = 'ehr-checkpoint';
  panel.className = 'cp-panel';
  panel.hidden = true;
  panel.setAttribute('aria-labelledby', 'cp-panel-title');
  panel.innerHTML = `<div class="cp-panel-head">
      <div><span class="cp-panel-kicker">Clinical judgment checkpoint</span><h2 id="cp-panel-title"></h2><p class="cp-panel-intro"></p></div>
      <div class="cp-panel-actions">
        <button type="button" class="btn btn-quiet btn-small" data-cp="minimize" aria-label="Show the chart">Show the chart</button>
        <button type="button" class="btn btn-quiet btn-small" data-cp="close">Close</button>
      </div></div>
    <div class="cp-panel-body"><iframe title="Checkpoint questions" src="about:blank"></iframe></div>`;
  const pill = document.createElement('button');
  pill.type = 'button';
  pill.id = 'ehr-checkpoint-pill';
  pill.className = 'cp-pill';
  pill.hidden = true;
  pill.textContent = 'Back to the checkpoint';
  pill.addEventListener('click', () => setCheckpointMinimized(false));
  document.body.append(panel, pill);
  panel.addEventListener('click', e => {
    const b = e.target.closest('[data-cp]');
    if (!b) return;
    if (b.dataset.cp === 'close') closeCheckpoint();
    if (b.dataset.cp === 'minimize') setCheckpointMinimized(true);
  });
  checkpointUI.frame = panel.querySelector('iframe');
  window.addEventListener('message', onCheckpointMessage);
  return panel;
}

function openCheckpoint(id, opts = {}) {
  const cp = checkpointById(id);
  if (!cp) return;
  const panel = ensureCheckpointPanel();
  const done = checkpointDone(id);
  checkpointUI.id = id;
  checkpointUI.review = done;
  panel.querySelector('#cp-panel-title').textContent = cp.title;
  panel.querySelector('.cp-panel-intro').textContent = done
    ? (checkpointMode() === 'practice' ? `Your answers, with the rationales. ${checkpointStatusText(cp)}.` : 'Your answers are submitted.')
    : (cp.intro || 'Use the chart to answer. Your answers are saved as you go.');
  panel.hidden = false;
  document.body.classList.add('cp-open');
  setCheckpointMinimized(false);
  if (done && checkpointMode() === 'exam' && !opts.force) {
    checkpointUI.frame.src = 'about:blank';
    panel.querySelector('.cp-panel-body').classList.add('cp-locked');
    return;
  }
  panel.querySelector('.cp-panel-body').classList.remove('cp-locked');
  if (!work.checkpoints[id]) { work.checkpoints[id] = { answers: {}, submitted: {}, scores: {}, step: 0, done: false, startedAt: new Date().toISOString() }; saveWork(); renderChart(); }
  if (checkpointUI.ready && checkpointUI.frame.contentWindow) sendCheckpoint();
  else {
    checkpointUI.ready = false;
    checkpointUI.frame.src = '../index.html?embed=checkpoint';
  }
}

function sendCheckpoint() {
  const cp = checkpointById(checkpointUI.id);
  if (!cp || !checkpointUI.frame.contentWindow) return;
  const r = checkpointRecord(cp.id) || {};
  checkpointUI.frame.contentWindow.postMessage({ cjlCheckpoint: true, item: checkpointItem(cp), mode: checkpointMode(), review: checkpointUI.review,
    saved: { answers: r.answers || {}, submitted: r.submitted || {}, scores: r.scores || {} } }, window.location.origin);
}

function closeCheckpoint() {
  const panel = document.getElementById('ehr-checkpoint');
  if (panel) panel.hidden = true;
  const pill = document.getElementById('ehr-checkpoint-pill');
  if (pill) pill.hidden = true;
  document.body.classList.remove('cp-open', 'cp-minimized');
  checkpointUI.id = null;
  renderChart();
}

function setCheckpointMinimized(min) {
  checkpointUI.minimized = min;
  document.body.classList.toggle('cp-minimized', min);
  const pill = document.getElementById('ehr-checkpoint-pill');
  if (pill) pill.hidden = !min;
}

function onCheckpointMessage(e) {
  if (e.origin !== window.location.origin || !e.data || e.source !== (checkpointUI.frame && checkpointUI.frame.contentWindow)) return;
  if (e.data.cjlCheckpointReady) { checkpointUI.ready = true; sendCheckpoint(); return; }
  if (e.data.cjlCheckpointClose) { closeCheckpoint(); return; }
  if (!e.data.cjlCheckpointState || !checkpointUI.id || checkpointUI.review) return;
  const id = checkpointUI.id;
  const rec = work.checkpoints[id] || (work.checkpoints[id] = { startedAt: new Date().toISOString() });
  const st = e.data.state || {};
  const before = checkpointStatusText(checkpointById(id));
  Object.assign(rec, { answers: st.answers || {}, submitted: st.submitted || {}, scores: st.scores || {}, step: st.step || 0 });
  if (e.data.done && !rec.done) {
    rec.done = true;
    rec.doneAt = new Date().toISOString();
    rec.tp = clock.tp;
    saveWork();
    const cp = checkpointById(id);
    toast(`Checkpoint finished: ${cp.title}.`);
    renderChart();
    if (checkpointMode() === 'practice') openCheckpoint(id); // show the answers with rationales
    else closeCheckpoint();
    return;
  }
  saveWork();
  if (checkpointStatusText(checkpointById(id)) !== before) renderChart(); // "2 of 3 answered" on the Summary
}

/* ---------- On the pages ---------- */
function checkpointCards() {
  const list = checkpointsAt(clock.tp);
  if (!list.length) return '';
  return list.map(cp => {
    const done = checkpointDone(cp.id);
    const steps = [...new Set(cp.questions.map(q => CJ_STEP_NAMES[q.step]).filter(Boolean))];
    return `<section class="card cp-card${done ? '' : ' cp-card-open'}"><div class="card-head"><h2>Clinical judgment checkpoint: ${escapeHTML(cp.title)}</h2><span class="ehr-subtle">${escapeHTML(checkpointStatusText(cp))}</span></div>
      <p>${escapeHTML(cp.intro || '')}</p>
      <p class="ehr-subtle">${cp.questions.length} ${cp.questions.length === 1 ? 'question' : 'questions'} · ${escapeHTML(steps.join(', '))}</p>
      <div class="link-row">${chartButton(`checkpoint:${cp.id}`, done ? (checkpointMode() === 'practice' ? 'Review answers' : 'Submitted') : checkpointRecord(cp.id) ? 'Continue' : 'Start', !done)}</div></section>`;
  }).join('');
}

function checkpointsList() {
  const all = (clock.scenario.checkpoints || []).filter(cp => {
    const i = clock.scenario.timePoints.findIndex(t => t.id === cp.tp);
    return i >= 0 && i <= clock.tp;
  });
  return all;
}
