/* Question sets: stand-alone questions opened together with one code, such as the 25 select-all-that-apply
   questions of a unit (user request, Dec 2026).

   A set is not stored anywhere: each of its questions carries set: { id, order, outcome }, where outcome is the
   learning outcome it belongs to. The set's code is "S-" + five characters worked out from the set id
   (js/short-codes.js), so it never changes when questions are edited, added or moved. Each question keeps its own
   Q- code and appears in the Question bank like any other.

   Students: the code opens the set's page (view "set", address ?code=S-...): choose the learning outcomes and
   Practice or Exam conditions, then start. The attempt is saved as "set:<id>:<mode>" (js/attempts.js).
   Studio: Question sets (./?studio&page=sets): share, preview, order, and "Show in Practise", which removes or
   sets draft on every question of the set. A hidden set still opens with its code. */

const setPage = { id: null, mode: 'review', time: null, off: new Set() };
const setStudio = { busy: false, open: new Set() };

/* ---------- The sets in the bank ---------- */

// [{ id, title, name, course, unit, items, outcomes: [{ name, items }] }], in course and unit order.
function questionSets() {
  const byId = new Map();
  standaloneQuestions.forEach(q => {
    if (!q.set || !q.set.id) return;
    if (!byId.has(q.set.id)) byId.set(q.set.id, []);
    byId.get(q.set.id).push(q);
  });
  return [...byId].map(([id, items]) => {
    items.sort((a, b) => (a.set.order || 0) - (b.set.order || 0));
    const outcomes = [];
    items.forEach(q => {
      const name = q.set.outcome || 'Other questions';
      let o = outcomes.find(x => x.name === name);
      if (!o) outcomes.push(o = { name, items: [] });
      o.items.push(q);
    });
    const first = items[0];
    const { num, name } = unitParts(first.unit || first.topic);
    return { id, items, outcomes, course: first.course || 'Others', unit: first.unit, name: name || num,
      title: `${first.course && first.course !== 'Others' ? `${first.course} ` : ''}${num}: SATA questions` };
  }).sort((a, b) => `${a.course} ${a.unit}`.localeCompare(`${b.course} ${b.unit}`, undefined, { numeric: true }));
}

function findQuestionSet(id) {
  return questionSets().find(s => s.id === id) || null;
}

const setCode = set => `S-${shortCodeBody(set.id)}`;

// "s-7kd4m", "S7KD4M", "7kd4m" -> the set, or null.
function findSetByCode(text) {
  let s = String(text || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
  if (s.length === SHORT_CODE_LENGTH + 1 && s[0] === 'S') s = s.slice(1);
  if (s.length !== SHORT_CODE_LENGTH) return null;
  return questionSets().find(q => shortCodeBody(q.id) === s) || null;
}

/* ---------- Sessions ---------- */

const setAttemptKey = (id, mode) => `set:${id}:${mode === 'test' ? 'test' : 'review'}`;

function playSet(set, items, mode, extra) {
  const session = buildCompiledSession([], items, mode);
  session.title = set.title;
  session.setId = set.id;
  session.screens.forEach(s => { const q = findBankItem(s.itemId); s.outcome = q && q.set ? q.set.outcome : ''; });
  startPlayer(session, Object.assign({ mode, isRemediation: false, allowBacktrack: mode !== 'test' }, extra));
}

function startSetSession(set, items, mode, time) {
  const key = setAttemptKey(set.id, mode);
  clearAttempt(key);
  playSet(set, items, mode, { source: 'set', attemptKey: key, examTime: time, attemptItems: items.map(i => ({ id: i.id, fp: itemFingerprint(i) })) });
  askExamTime();
}

// Called by resumeSavedAttempt for a "set:" key, with the items the attempt refers to.
function resumeSet(saved, items) {
  const set = findQuestionSet((items[0].set || {}).id);
  if (!set) return false;
  setPage.id = set.id;
  playSet(set, items, saved.mode === 'test' ? 'test' : 'review', { source: 'set', attemptKey: saved.key, attemptItems: saved.items });
  return true;
}

/* ---------- The set's page (students) ---------- */

function openSetPage(set, mode, time) {
  Object.assign(setPage, { id: set.id, mode: mode === 'test' ? 'test' : 'review', time: time == null ? null : time, off: new Set() });
  switchView('set');
}

function renderSetPage() {
  const box = document.getElementById('set-content');
  const set = findQuestionSet(setPage.id);
  if (!set) {
    box.innerHTML = '<div class="app-page-head"><h1>Question set</h1><p>This set is no longer available. Check the code with your instructor.</p></div><button type="button" class="app-btn" data-nav-to="home">Home</button>';
    return;
  }
  const saved = ['review', 'test'].map(m => getAttempt(setAttemptKey(set.id, m))).filter(a => a && attemptStarted(a) && attemptBankItems(a))
    .sort((a, b) => String(b.savedAt).localeCompare(String(a.savedAt)));
  let n = 0;
  box.innerHTML = `
    <div class="app-page-head">
      <h1>${escapeHTML(set.title)}</h1>
      <p>${escapeHTML(set.name)}. ${set.items.length} select-all-that-apply questions, in the order of the learning outcomes.</p>
    </div>
    <div class="app-page-body">
      ${saved.map(a => `<section class="app-card set-resume">
        <div class="access-main"><strong>Continue your ${a.mode === 'test' ? 'exam' : 'practice'} session</strong>
          <span>${answeredCount(a)} of ${a.total} answered · saved ${escapeHTML(relativeTime(a.savedAt))}</span></div>
        <button type="button" class="app-btn primary" data-set-resume="${escapeHTML(a.key)}">Continue</button>
      </section>`).join('')}
      <section class="app-card" aria-labelledby="set-outcomes-title">
        <div class="set-card-head">
          <h2 class="app-card-title" id="set-outcomes-title">Learning outcomes</h2>
          <button type="button" class="app-btn small" id="set-all-btn"></button>
        </div>
        <div class="set-outcomes">
          ${set.outcomes.map((o, i) => {
            const from = n + 1; n += o.items.length;
            return `<label class="set-outcome"><input type="checkbox" data-set-outcome="${i}" ${setPage.off.has(o.name) ? '' : 'checked'}>
              <span class="set-outcome-name">${escapeHTML(o.name)}</span>
              <span class="set-outcome-count">${o.items.length === 1 ? `Question ${from}` : `Questions ${from} to ${n}`}</span></label>`;
          }).join('')}
        </div>
      </section>
      <section class="app-card" aria-labelledby="set-mode-title">
        <h2 class="app-card-title" id="set-mode-title">How to answer</h2>
        <div class="home-mode" role="radiogroup" aria-labelledby="set-mode-title">
          <label><input type="radio" name="set-mode" value="review" ${setPage.mode === 'review' ? 'checked' : ''}><span><strong>Practice</strong> Rationale after each question</span></label>
          <label><input type="radio" name="set-mode" value="test" ${setPage.mode === 'test' ? 'checked' : ''}><span><strong>Exam conditions</strong> No going back, results at the end</span></label>
        </div>
        <div class="app-actions set-start"><button type="button" class="app-btn primary" id="set-start-btn"></button></div>
      </section>
    </div>`;
  refreshSetStart();
}

function chosenSetItems(set) {
  return set.outcomes.filter(o => !setPage.off.has(o.name)).flatMap(o => o.items);
}

function refreshSetStart() {
  const set = findQuestionSet(setPage.id);
  const btn = document.getElementById('set-start-btn');
  if (!set || !btn) return;
  const n = chosenSetItems(set).length;
  btn.disabled = !n;
  btn.textContent = n ? `Start ${n} question${n === 1 ? '' : 's'}` : 'Choose at least one learning outcome';
  document.getElementById('set-all-btn').textContent = setPage.off.size ? 'Select all' : 'Clear all';
}

/* ---------- Results: score by learning outcome ---------- */

function renderSetResults() {
  const box = document.getElementById('results-outcomes');
  if (!box) return;
  const rows = [];
  if (currentCase.setId) currentCase.screens.forEach((s, i) => {
    let r = rows.find(x => x.name === s.outcome);
    if (!r) rows.push(r = { name: s.outcome, score: 0, max: 0 });
    const sc = playerScores[i] || { score: 0, max: 1 };
    r.score += sc.score; r.max += sc.max;
  });
  box.classList.toggle('hidden', !rows.length);
  box.innerHTML = rows.length ? `<h3>Score by learning outcome</h3>
    <table class="meter-table"><thead><tr><th scope="col">Learning outcome</th><th scope="col"><span class="visually-hidden">Bar</span></th><th scope="col" class="num">Points</th></tr></thead>
    <tbody>${rows.map(r => `<tr><th scope="row">${escapeHTML(r.name)}</th><td class="bar">${progressMeter(r.score, r.max, r.name)}</td><td class="num">${r.score} / ${r.max}</td></tr>`).join('')}</tbody></table>` : '';
}

/* ---------- Studio: Question sets ---------- */

function renderSetsStudio() {
  const box = document.getElementById('sets-content');
  if (!box) return;
  const sets = questionSets();
  const editable = canEditBank() && !setStudio.busy;
  box.innerHTML = `
    ${canEditBank() ? '' : `<div class="ehrs-notice" role="note">${escapeHTML(isDatabaseUnavailable ? 'The database can’t be reached, so nothing can be changed right now.' : 'Sign in as the author to change the sets.')}</div>`}
    ${sets.map(set => {
      const shown = set.items.filter(q => q.draft !== true).length;
      const all = shown === set.items.length;
      const id = escapeHTML(set.id);
      const review = set.items.filter(authorReviewNote).length;
      return `<section class="app-card" aria-label="${escapeHTML(set.title)}">
        <div class="set-card-head">
          <div class="access-main"><h2 class="app-card-title">${escapeHTML(set.title)}</h2>
            <span>${escapeHTML(set.name)} · ${set.items.length} questions${review ? ` · ${review} to review` : ''} · code <strong class="access-code">${setCode(set)}</strong></span></div>
          <button type="button" class="app-btn" data-sets-act="preview" data-id="${id}">Preview</button>
          <button type="button" class="app-btn primary" data-sets-act="share" data-id="${id}">Share with Students</button>
        </div>
        <div class="access-row">
          <button type="button" class="access-switch" role="switch" aria-checked="${all}" aria-label="Show in Practise: ${escapeHTML(set.title)}" data-sets-act="show" data-id="${id}" ${editable ? '' : 'disabled'}><span></span></button>
          <div class="access-main"><strong>Show in Practise</strong><span>${all ? 'The questions are also in the practice sessions students build.' : shown ? `${shown} of ${set.items.length} questions are in practice sessions.` : 'Hidden: only students with the code can open the set.'}</span></div>
        </div>
        <details class="set-details" data-set="${id}" ${setStudio.open.has(set.id) ? 'open' : ''}>
          <summary>Questions by learning outcome</summary>
          ${set.outcomes.map(o => `<h3>${escapeHTML(o.name)}</h3><ol class="set-questions">
            ${o.items.map((q, i) => { const t = escapeHTML(q.title || 'Untitled'), qid = escapeHTML(q.id); return `<li>
              <div class="access-main"><strong>${t}</strong><span>${itemShortCode(q)}${authorReviewNote(q) ? ' · to review' : ''}</span></div>
              <button type="button" class="access-move" data-sets-act="up" data-id="${qid}" aria-label="Move up: ${t}" ${editable && i ? '' : 'disabled'}>↑</button>
              <button type="button" class="access-move" data-sets-act="down" data-id="${qid}" aria-label="Move down: ${t}" ${editable && i < o.items.length - 1 ? '' : 'disabled'}>↓</button>
              <button type="button" class="app-btn small" data-sets-act="open" data-id="${qid}" aria-label="${canEditBank() ? 'Edit' : 'Preview'}: ${t}">${canEditBank() ? 'Edit' : 'Preview'}</button>
            </li>`; }).join('')}</ol>`).join('')}
        </details>
      </section>`;
    }).join('') || '<section class="app-card"><p class="app-card-sub">No question sets yet.</p></section>'}`;
}

// Applies `change` to the questions and saves; a failed save puts them back as they were.
async function saveSetChange(items, change) {
  if (setStudio.busy || !canEditBank()) return;
  setStudio.busy = true;
  const before = items.map(q => ({ q, draft: q.draft, set: q.set }));
  change();
  await saveBankToStorage('standalone');
  if (lastSaveOutcome && !lastSaveOutcome.ok) before.forEach(b => {
    const q = findBankItem(b.q.id);
    if (!q) return;
    q.set = b.set;
    if (b.draft === undefined) delete q.draft; else q.draft = b.draft;
  });
  setStudio.busy = false;
  renderSetsStudio();
}

function onSetsStudioClick(e) {
  const btn = e.target.closest('[data-sets-act]');
  if (!btn) return;
  const { setsAct: act, id } = btn.dataset;
  if (act === 'open') {
    const q = findBankItem(id);
    if (q) { if (canEditBank()) startEditor(q); else startPlayer(q, { source: 'studio' }); }
    return;
  }
  if (act === 'up' || act === 'down') {
    const q = findBankItem(id);
    const set = q && findQuestionSet(q.set.id);
    const o = set && set.outcomes.find(x => x.items.some(i => i.id === id));
    if (!o) return;
    const at = o.items.findIndex(i => i.id === id);
    const other = o.items[at + (act === 'up' ? -1 : 1)];
    if (!other) return;
    const [a, b] = [q.set.order, other.set.order];
    saveSetChange([q, other], () => { q.set = { ...q.set, order: b }; other.set = { ...other.set, order: a }; });
    return;
  }
  const set = findQuestionSet(id);
  if (!set) return;
  if (act === 'preview') openSetPage(set, 'review');
  else if (act === 'share') openShareDialog(null, { set });
  else if (act === 'show') {
    const hide = btn.getAttribute('aria-checked') === 'true';
    saveSetChange(set.items, () => set.items.forEach(q => { if (hide) q.draft = true; else delete q.draft; }));
  }
}

function initQuestionSets() {
  const page = document.getElementById('set-content');
  page.addEventListener('change', e => {
    if (e.target.name === 'set-mode') { setPage.mode = e.target.value; return; }
    const set = findQuestionSet(setPage.id);
    if (!set || e.target.dataset.setOutcome === undefined) return;
    const { name } = set.outcomes[Number(e.target.dataset.setOutcome)];
    if (e.target.checked) setPage.off.delete(name); else setPage.off.add(name);
    refreshSetStart();
  });
  page.addEventListener('click', e => {
    const set = findQuestionSet(setPage.id);
    if (!set) return;
    const resume = e.target.closest('[data-set-resume]');
    if (resume) {
      const saved = getAttempt(resume.dataset.setResume);
      if (!saved || !resumeSavedAttempt(saved)) renderSetPage();
    } else if (e.target.closest('#set-all-btn')) {
      setPage.off = setPage.off.size ? new Set() : new Set(set.outcomes.map(o => o.name));
      page.querySelectorAll('[data-set-outcome]').forEach(c => { c.checked = !setPage.off.size; });
      refreshSetStart();
    } else if (e.target.closest('#set-start-btn')) {
      startSetSession(set, chosenSetItems(set), setPage.mode, setPage.mode === 'test' ? setPage.time : null);
    }
  });
  const studio = document.getElementById('sets-content');
  studio.addEventListener('click', onSetsStudioClick);
  studio.addEventListener('toggle', e => {
    if (!e.target.dataset.set) return;
    if (e.target.open) setStudio.open.add(e.target.dataset.set); else setStudio.open.delete(e.target.dataset.set);
  }, true);
}
