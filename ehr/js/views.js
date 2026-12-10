/* Drawing the chart: the top bar with the shift clock, the patient banner, the menu and one page per
   chart section. Every page is drawn from the scenario at the current chart time (chart.js). */

// Section ids are the page addresses (#/<id>) and stay fixed; the labels are vendor-neutral EHR terms
// (user decision, Dec 2026: no look or wording taken from one product; see the "Same idea, other systems" page).
const SECTIONS = [
  ['assignment', 'Assignment'],
  ['worklist', 'Worklist'],
  ['summary', 'Summary'],
  ['orders', 'Orders'],
  ['data', 'Results'],
  ['provider', 'Provider notes'],
  ['history', 'Admission history'],
  ['bedside', 'At the bedside'],
  ['vitals', 'Vital signs and assessments'],
  ['tracking', 'Intake and output'],
  ['lines', 'Lines and drains'],
  ['nursing', 'Nursing notes'],
  ['mar', 'MAR'],
  ['careplan', 'Care plan'],
  ['teaching', 'Patient education'],
  ['handoff', 'Hand-off report'],
  ['finish', 'Submit my shift'],
  ['debrief', 'Debrief']
];
// Chart review: the pages the student reads, shown as tabs under one menu item.
const REVIEW_TABS = ['summary', 'orders', 'data', 'provider', 'history'];
// The menu, grouped by the shift. 'review' is the Chart review item; 'call-sbar' opens the SBAR form.
const NAV_GROUPS = [
  ['Start', ['assignment', 'worklist']],
  ['Review the chart', ['review', 'bedside']],
  ['Document care', ['vitals', 'tracking', 'lines', 'nursing', 'mar']],
  ['Plan and communicate', ['careplan', 'teaching', 'call-sbar', 'handoff']],
  ['End of shift', ['finish', 'debrief']]
];
const sectionLabel = id => (SECTIONS.find(x => x[0] === id) || SECTIONS[2])[1];

const view = { section: 'summary', providerNote: null, careTab: 'nursing' };

function nowMin() { return nowMinutes(clock.scenario, clock.tp); }
function nowDay() { return clock.scenario.timePoints[clock.tp].day; }
function when(e) { return escapeHTML(fmtWhen(e, nowDay())); }
function tpLabel(tp) { return `Day ${tp.day} · ${tp.time}`; }

function renderChartShell() {
  const s = clock.scenario;
  document.getElementById('app').innerHTML = `
    <a class="visually-hidden" href="#ehr-main">Skip to the chart</a>
    <header class="ehr-top">
      <a class="ehr-brand" href="./" aria-label="${EHR_APP_NAME}: all scenarios">
        <svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><rect x="1" y="1" width="24" height="24" rx="6" fill="#166da9"></rect><path d="M13 7v12M7 13h12" stroke="#fff" stroke-width="2.6" stroke-linecap="round"></path></svg>
        <span><span class="ehr-brand-name">${EHR_APP_NAME}</span><span class="ehr-brand-sub">Simulated EHR</span></span>
      </a>
      <div class="ehr-assignment">${escapeHTML(s.course)} · ${escapeHTML(s.title)} · ${escapeHTML(s.shift.label)}</div>
      <div class="ehr-clock" id="ehr-clock" aria-live="polite"></div>
    </header>
    <section class="ehr-banner" id="ehr-banner" aria-label="Patient"></section>
    <div class="ehr-body">
      <nav class="ehr-nav" id="ehr-nav" aria-label="Chart"></nav>
      <main class="ehr-main" id="ehr-main" tabindex="-1"></main>
    </div>
    <dialog id="ehr-dialog" aria-labelledby="ehr-dialog-title"></dialog>`;
  document.getElementById('ehr-clock').addEventListener('click', onClockClick);
  document.getElementById('ehr-main').addEventListener('click', onMainClick);
  document.getElementById('ehr-nav').addEventListener('click', e => { const b = e.target.closest('[data-chart]'); if (b) openChartForm(b.dataset.chart); });
  document.getElementById('ehr-main').addEventListener('change', onMainChange);
  document.getElementById('ehr-main').addEventListener('submit', onMainSubmit);
}

function renderChart() {
  renderClock();
  renderBanner();
  renderNav();
  renderSection();
}

/* ---------- Top bar clock ---------- */
function renderClock() {
  const s = clock.scenario;
  const tp = s.timePoints[clock.tp];
  const next = s.timePoints[clock.tp + 1];
  let control = '';
  if (clock.mode === 'self') {
    control = next
      ? `<button type="button" class="btn btn-light" data-clock="advance">Go to ${escapeHTML(next.time)} →</button>`
      : `<a class="btn btn-light" href="#/finish">Submit my shift</a>`;
  } else {
    const statusText = {
      idle: 'Connecting to the class clock…',
      ok: next ? `Your instructor moves the clock · next: ${escapeHTML(next.time)}` : 'Last time point reached',
      offline: 'Can’t reach the class clock. Ask for the code.',
      missing: 'This class code was not found.',
      mismatch: 'This class code is for another scenario.'
    }[clock.classStatus] || '';
    control = `<div class="ehr-clock-mode ${clock.classStatus === 'ok' || clock.classStatus === 'idle' ? '' : 'ehr-status-warn'}">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"></rect><path d="M8 11V8a4 4 0 0 1 8 0v3"></path></svg>
        <span>Class-paced · ${escapeHTML(clock.classCode)}<small>${statusText}</small></span></div>
      ${next ? '<button type="button" class="btn btn-on-dark" data-clock="code">Enter code</button>' : ''}`;
  }
  const saved = clock.savedAt
    ? `<span class="ehr-saved"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#7fd3a3" stroke-width="2.5" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg>${isAdminLoggedIn ? 'Author preview · not kept' : 'Saved on this device'}${work.entries.length ? ` · ${work.entries.filter(e => !e.error).length} ${work.entries.filter(e => !e.error).length === 1 ? 'entry' : 'entries'}` : ''}</span>`
    : '<span class="ehr-saved ehr-status-warn">Not saved: this browser blocks storage</span>';
  document.getElementById('ehr-clock').innerHTML = `
    <div class="ehr-clock-time"><span class="ehr-clock-label">Chart time</span><span class="ehr-clock-value">${escapeHTML(tpLabel(tp))}</span></div>
    ${control}${saved}`;
}

function onClockClick(e) {
  const btn = e.target.closest('[data-clock]');
  if (!btn) return;
  if (btn.dataset.clock === 'advance') confirmAdvance();
  if (btn.dataset.clock === 'code') askUnlockCode();
}

// onSubmit(form, button value) runs for every button except Cancel/Close; returning false keeps the dialog open.
function openDialog(html, onSubmit, opts = {}) {
  const dlg = document.getElementById('ehr-dialog');
  dlg.classList.toggle('dialog-wide', !!opts.wide);
  dlg.innerHTML = `<form method="dialog" novalidate>${html}</form>`;
  const form = dlg.querySelector('form');
  form.addEventListener('submit', ev => {
    const action = ev.submitter && ev.submitter.value;
    if (action && action !== 'cancel' && onSubmit) {
      const keepOpen = onSubmit(form, action) === false;
      if (keepOpen) ev.preventDefault();
    }
  });
  if (!dlg.open) dlg.showModal();
  const first = dlg.querySelector('input:not([type="checkbox"]):not([type="radio"]), select, button[value="ok"]');
  if (first) first.focus();
}

function confirmAdvance() {
  const next = clock.scenario.timePoints[clock.tp + 1];
  const missing = unmetRequirements(clock.tp + 1);
  if (missing.length) {
    openDialog(`<div class="dialog-body"><h2 id="ehr-dialog-title">Before ${escapeHTML(next.time)}</h2>
        <p>The chart moves to ${escapeHTML(next.time)} after you ${missing.map(m => escapeHTML(m.label.charAt(0).toLowerCase() + m.label.slice(1))).join(' and ')}.</p></div>
      <div class="dialog-actions"><button class="btn btn-quiet" value="cancel">Not now</button><button class="btn btn-primary" value="ok">${escapeHTML(missing[0].label)}</button></div>`,
    () => { setTimeout(() => openChartForm(missing[0].type), 30); });
    return;
  }
  openDialog(`
    <div class="dialog-body">
      <h2 id="ehr-dialog-title">Move the chart to ${escapeHTML(next.time)}?</h2>
      <p>${escapeHTML(next.title)}. Everything in the chart stays; new information appears for ${escapeHTML(next.time)}.</p>
      ${openTasks(clock.tp).length ? `<p class="notice notice-warn">Not charted yet for ${escapeHTML(clock.scenario.timePoints[clock.tp].time)}: ${openTasks(clock.tp).map(t => escapeHTML(t.label)).join(', ')}. You can still chart them later as late entries.</p>` : ''}
      <p class="ehr-subtle">The chart cannot go back to ${escapeHTML(clock.scenario.timePoints[clock.tp].time)}.</p>
    </div>
    <div class="dialog-actions">
      <button class="btn btn-quiet" value="cancel">Not yet</button>
      <button class="btn btn-primary" value="ok">Go to ${escapeHTML(next.time)}</button>
    </div>`, () => { setTimePoint(clock.tp + 1, 'self'); });
}

function askUnlockCode() {
  openDialog(`
    <div class="dialog-body">
      <h2 id="ehr-dialog-title">Enter the code from your instructor</h2>
      <p>Use this when your instructor shows a code for the next time point (for example, when the class clock can’t be reached).</p>
      <label class="field"><span class="field-label">Code</span><input name="code" class="code-input" autocomplete="off" maxlength="8" required></label>
      <p class="ehr-subtle" id="code-error" role="alert"></p>
    </div>
    <div class="dialog-actions">
      <button class="btn btn-quiet" value="cancel" formnovalidate>Cancel</button>
      <button class="btn btn-primary" value="ok">Unlock</button>
    </div>`, form => {
    const opened = tryUnlockCode(form.code.value);
    if (opened < 0) {
      form.querySelector('#code-error').textContent = 'That code does not open a later time point. Check it and try again.';
      return false;
    }
    return true;
  });
}

/* ---------- Banner ---------- */
function renderBanner() {
  const p = bannerAt(clock.scenario, nowMin());
  const allergies = (p.allergies || []).map(a => `${a.agent} (${a.reaction})`).join(', ') || 'No known allergies';
  const hasAllergy = (p.allergies || []).length > 0;
  const field = (label, value, cls) => `<div><dt>${label}</dt><dd${cls ? ` class="${cls}"` : ''}>${escapeHTML(value)}</dd></div>`;
  const initials = p.initials.replace(/[^A-Z]/g, '');
  const isolated = p.isolation && !/^None/.test(p.isolation);
  const hw = [p.heightCm != null ? `${p.heightCm} cm` : '', p.weightKg != null ? (p.newborn ? `${Math.round(p.weightKg * 1000)} g` : `${p.weightKg} kg`) : ''].filter(Boolean).join(' · ') || '—';
  const banner = document.getElementById('ehr-banner');
  banner.classList.toggle('expanded', !!view.bannerOpen);
  banner.innerHTML = `
    <div class="ehr-patient">
      <div class="ehr-avatar" aria-hidden="true">${escapeHTML(initials)}</div>
      <div class="ehr-patient-id"><div class="ehr-patient-name">${escapeHTML(p.initials)}</div>
      <div class="ehr-patient-sub">${p.ageText ? `${escapeHTML(p.ageText)} · ` : p.age != null ? `${p.age} years · ` : ''}${escapeHTML(p.sex)} · MRN ${escapeHTML(p.mrn)}</div>
      <div class="ehr-banner-compact"><span${hasAllergy ? ' class="ehr-allergy"' : ''}>${escapeHTML(allergies)}</span>${escapeHTML(p.codeStatus ? ` · ${p.codeStatus}` : '')}${isolated ? ` · <span class="ehr-isolation">${escapeHTML(p.isolation)}</span>` : ''}</div></div>
      <button type="button" class="ehr-banner-toggle" aria-expanded="${!!view.bannerOpen}" aria-controls="ehr-banner-fields">${view.bannerOpen ? 'Less' : 'Details'}</button>
    </div>
    <dl class="ehr-banner-fields" id="ehr-banner-fields">
      ${field('Code status', p.codeStatus)}
      ${field('Allergies', allergies, hasAllergy ? 'ehr-allergy' : '')}
      ${field('Isolation', p.isolation, isolated ? 'ehr-isolation' : '')}
      ${field('Diet', p.diet)}
      ${field('Height · Weight', hw)}
      ${field('Room', p.room)}
      ${field('Admitted', fmtWhen(p.admitted))}
      ${field('Diagnosis', p.diagnosis)}
      ${field('Attending', p.attending)}
    </dl>`;
  banner.querySelector('.ehr-banner-toggle').onclick = () => { view.bannerOpen = !view.bannerOpen; renderBanner(); banner.querySelector('.ehr-banner-toggle').focus(); };
}

/* ---------- Menu ---------- */
function newItems() {
  return newSince(chartScenario(), previousMinutes(clock.scenario, clock.tp), nowMin());
}

function newCounts() {
  const counts = {};
  newItems().forEach(n => { counts[n.section] = (counts[n.section] || 0) + 1; });
  return counts;
}

function renderNav() {
  const counts = newCounts();
  const badge = n => n ? `<span class="ehr-badge" aria-label="${n} new">${n} new</span>` : '';
  const link = (id, label, current, extra) => `<a href="#/${id}"${current ? ' aria-current="page"' : ''}><span>${label}</span>${extra || ''}</a>`;
  const item = id => {
    if (id === 'review') return link('summary', 'Chart review', REVIEW_TABS.includes(view.section), badge(REVIEW_TABS.reduce((n, t) => n + (t === 'summary' ? 0 : counts[t] || 0), 0)));
    if (id === 'call-sbar') return `<button type="button" class="ehr-nav-btn" data-chart="sbar"><span>Call the provider (SBAR)</span></button>`;
    if (id === 'debrief' && !debriefAllowed() && view.section !== 'debrief') return '';
    if (id === 'worklist') { const n = worklistOpenCount(); return link(id, 'Worklist', view.section === id, n ? `<span class="ehr-badge ehr-badge-todo" aria-label="${n} to do">${n} to do</span>` : ''); }
    return link(id, sectionLabel(id), view.section === id, badge(counts[id] || 0));
  };
  document.getElementById('ehr-nav').innerHTML = NAV_GROUPS.map(([title, ids]) =>
    `<div class="ehr-nav-group" role="group" aria-label="${title}"><div class="ehr-nav-title">${title}</div>${ids.map(item).join('')}</div>`).join('');
}

// The tabs above the pages of Chart review.
function reviewTabs() {
  const counts = newCounts();
  return `<nav class="review-tabs" aria-label="Chart review">${REVIEW_TABS.map(id => {
    const n = id === 'summary' ? 0 : counts[id] || 0;
    return `<a href="#/${id}"${view.section === id ? ' aria-current="page"' : ''}>${sectionLabel(id)}${n ? ` <span class="ehr-badge" aria-label="${n} new">${n}</span>` : ''}</a>`;
  }).join('')}</nav>`;
}

/* ---------- Pages ---------- */
function renderSection() {
  const main = document.getElementById('ehr-main');
  const render = PAGE_RENDERERS[view.section] || PAGE_RENDERERS.summary;
  main.innerHTML = (REVIEW_TABS.includes(view.section) ? reviewTabs() : '') + render();
  document.title = `${sectionLabel(view.section)} · ${clock.scenario.title} · ${EHR_APP_NAME}`;
}

function pageHead(title, sub, actions) {
  return `<div class="ehr-page-head"><div><h1>${title}</h1>${sub ? `<span class="ehr-muted">${sub}</span>` : ''}</div>${actions ? `<div class="page-actions">${actions}</div>` : ''}</div>`;
}

function chartButton(type, label, primary) {
  return `<button type="button" class="btn ${primary ? 'btn-primary' : 'btn-quiet'}" data-chart="${type}">${label}</button>`;
}

// "Charted by": the student's own entries get a mark and an Edit button.
function byHTML(e) {
  if (!e.mine) return escapeHTML(e.by);
  return `<span class="mine-tag">You${e.late ? ' · late entry' : ''}</span> <button type="button" class="link-btn" data-edit="${escapeHTML(e.entryId)}">Edit</button>`;
}

function emptyNote(text) { return `<p class="ehr-subtle">${text}</p>`; }

/* ---------- Worklist: what to chart, give and answer at each time point ---------- */
// The button that does a task: chart it, give the dose, open the checkpoint, or chart it late.
function taskAction(t, i) {
  const late = i < clock.tp;
  if (t.type.startsWith('checkpoint:')) return chartButton(t.type, checkpointRecord(t.type.slice(11)) ? 'Continue' : 'Start', !late);
  if (t.type === 'ack') return '<a class="btn btn-quiet" href="#/orders">Orders</a>';
  if (t.type.startsWith('mar:')) return late ? '<span class="ehr-subtle">Missed dose</span>' : chartButton(t.type, 'Give or hold');
  return `<button type="button" class="btn btn-quiet" data-chart="${escapeHTML(t.type)}"${late ? ` data-time="${escapeHTML(clock.scenario.timePoints[i].time)}"` : ''}>${late ? 'Chart a late entry' : 'Chart'}</button>`;
}

function taskRow(t, i) {
  if (taskDone(t, i)) return `<li class="is-done"><span class="task-check" aria-hidden="true">✓</span><span>${escapeHTML(t.label)}</span><span class="ehr-subtle">${t.type.startsWith('checkpoint:') ? 'Finished' : t.type.startsWith('mar:') ? 'Documented' : 'Charted'}</span></li>`;
  return `<li><span class="task-check" aria-hidden="true"></span><span>${escapeHTML(t.label)}</span>${taskAction(t, i)}</li>`;
}

// Tasks still open: those of earlier time points (late) and of the current one.
function worklistOpenCount() {
  let n = 0;
  for (let i = 0; i <= clock.tp; i++) n += openTasks(i).length;
  return n;
}

// The Worklist card on the Summary: this time point's tasks.
function tasksCard() {
  const tasks = tasksAt(clock.tp);
  if (!tasks.length) return '';
  const tp = clock.scenario.timePoints[clock.tp];
  const done = tasks.filter(t => taskDone(t, clock.tp)).length;
  let late = 0;
  for (let i = 0; i < clock.tp; i++) late += openTasks(i).length;
  return `<section class="card"><div class="card-head"><h2>Worklist · due at ${escapeHTML(tp.time)}</h2><span class="ehr-subtle">${done} of ${tasks.length} done · <a href="#/worklist">Open the Worklist</a></span></div>
    ${late ? `<div class="notice notice-warn">${late} ${late === 1 ? 'task' : 'tasks'} from earlier ${late === 1 ? 'is' : 'are'} still open. <a href="#/worklist">See the Worklist</a></div>` : ''}
    <ul class="task-list">${tasks.map(t => taskRow(t, clock.tp)).join('')}</ul>
    <p class="ehr-subtle">Use what you find at the bedside. Your entries appear in the chart signed “You”.</p>
    ${isLastTimePoint() ? '<div class="link-row"><a class="btn btn-primary" href="#/finish">Submit my shift</a></div>' : ''}</section>`;
}

function worklistPage() {
  const s = clock.scenario;
  const tp = s.timePoints[clock.tp];
  const now = tasksAt(clock.tp);
  const open = now.filter(t => !taskDone(t, clock.tp));
  const earlier = [];
  const done = [];
  for (let i = 0; i <= clock.tp; i++) tasksAt(i).forEach(t => {
    if (taskDone(t, i)) done.push([t, i]);
    else if (i < clock.tp) earlier.push([t, i]);
  });
  const list = rows => `<ul class="task-list">${rows.map(([t, i]) => taskRow(t, i).replace('<span>', `<span class="wl-time">${escapeHTML(s.timePoints[i].time)}</span><span>`)).join('')}</ul>`;
  return `${pageHead('Worklist', `Chart time ${escapeHTML(tpLabel(tp))} · what to chart, give and answer`)}
    <section class="card"><div class="card-head"><h2>Due now · ${escapeHTML(tp.time)}</h2><span class="ehr-subtle">${now.length - open.length} of ${now.length} done</span></div>
      ${open.length ? `<ul class="task-list">${open.map(t => taskRow(t, clock.tp)).join('')}</ul>` : emptyNote(now.length ? 'Everything due now is done.' : 'Nothing is due at this time point.')}
      ${isLastTimePoint() && !open.length ? '<div class="link-row"><a class="btn btn-primary" href="#/finish">Submit my shift</a></div>' : ''}</section>
    ${earlier.length ? `<section class="card"><div class="card-head"><h2>Still open from earlier</h2><span class="ehr-subtle">${earlier.length}</span></div>
      <p class="ehr-subtle">Chart these as late entries, for the time you did them. A missed dose stays missed: tell the primary nurse.</p>${list(earlier)}</section>` : ''}
    ${done.length ? `<section class="card"><details><summary><h2 class="inline-h2">Done</h2> <span class="ehr-subtle">${done.length}</span></summary>${list(done)}</details></section>` : ''}
    <p class="ehr-subtle">Later time points add more tasks. Check the Worklist each time the chart time moves.</p>`;
}

function workCard() {
  const list = work.entries.slice().sort((a, b) => byTime(b, a) || (b.savedAt > a.savedAt ? 1 : -1));
  const nowDay = clock.scenario.timePoints[clock.tp].day;
  return `<section class="card"><div class="card-head"><h2>Your charting</h2><span class="ehr-subtle">${list.filter(e => !e.error).length} in the chart</span></div>
    <p>Saved in this browser as you go. Nothing is sent anywhere. Download a backup now and then, and keep it until your work is submitted.</p>
    <div class="link-row"><button type="button" class="btn btn-primary" data-action="backup">Download a backup</button>
      <label class="btn btn-quiet file-btn">Restore from a backup<input type="file" accept=".json,application/json,.pdf,application/pdf" data-action="restore"></label></div>
    ${list.length ? `<div class="table-wrap"><table class="ehr-table"><thead><tr><th scope="col">Time</th><th scope="col">Entry</th><th scope="col">Saved</th><th scope="col"></th></tr></thead><tbody>
      ${list.map(e => `<tr class="${e.error ? 'entry-error' : ''}"><td class="num">${escapeHTML(fmtWhen(e, nowDay))}</td>
        <td><strong>${escapeHTML(CHART_TYPES[e.type].label)}</strong><span class="range">${escapeHTML(entrySummary(e))}</span>${e.error ? `<span class="range">Entered in error</span>` : ''}</td>
        <td><span class="range">${escapeHTML(new Date(e.savedAt).toLocaleString([], { hour: '2-digit', minute: '2-digit', month: 'short', day: 'numeric' }))}${e.editedAt && !e.error ? ' · edited' : ''}${e.late ? ' · late entry' : ''}</span></td>
        <td>${e.error || e.type === 'ack' ? '' : `<button type="button" class="link-btn" data-edit="${escapeHTML(e.id)}">Edit</button>`}</td></tr>`).join('')}</tbody></table></div>` : emptyNote('Nothing charted yet.')}
  </section>`;
}

const PAGE_RENDERERS = {
  worklist: () => worklistPage(),
  careplan: () => careplanPage(),   // careplan.js
  teaching: () => teachingPage(),
  handoff: () => handoffPage(),
  finish: () => finishPage(),       // submit.js
  debrief: () => debriefPage(),

  assignment() {
    const s = chartScenario();
    const steps = s.timePoints.map((tp, i) => `<li><strong>${escapeHTML(tp.time)}</strong> · ${escapeHTML(tp.title)}${i === clock.tp ? ' <span class="status-chip status-active">Now</span>' : i < clock.tp ? ' <span class="status-chip">Done</span>' : ''}</li>`).join('');
    const modeText = clock.mode === 'class'
      ? `Your instructor moves the chart time for the whole class (class code ${escapeHTML(clock.classCode)}).`
      : 'You move the chart time yourself with “Go to …” in the top bar, when you are ready.';
    return `${pageHead('Assignment', `${escapeHTML(s.course)} · ${escapeHTML(s.topic || '')}`)}
      <section class="card">${s.brief.map(p => `<p>${escapeHTML(p)}</p>`).join('')}</section>
      <section class="card"><div class="card-head"><h2>What to chart</h2></div>
        <ul class="task-list">${s.timePoints.slice(0, clock.tp + 1).map((tp, i) => {
          const tasks = tasksAt(i);
          return tasks.length ? `<li><strong>${escapeHTML(tp.time)}</strong> · ${tasks.map(t => `${taskDone(t, i) ? '✓ ' : ''}${escapeHTML(t.label)}`).join(', ')}</li>` : '';
        }).join('')}</ul>
        <p class="ehr-subtle">Later time points add more. ✓ = charted.</p></section>
      <section class="card"><div class="card-head"><h2>Time points</h2></div><ol class="new-list">${steps}</ol><p class="ehr-subtle">${modeText}</p></section>
      ${workCard()}
      <section class="card"><div class="card-head"><h2>This device</h2></div>
        <div class="link-row">${clock.mode === 'self' ? '<button type="button" class="btn btn-quiet" data-action="start-over">Start over from the beginning</button>' : ''}
        <button type="button" class="btn btn-quiet" data-action="theme">Switch light / dark theme</button></div></section>`;
  },

  summary() {
    const s = chartScenario();
    const now = nowMin();
    const tp = s.timePoints[clock.tp];
    const items = newItems();
    const v = key => latestVital(s, now, key);
    const tile = (label, row, value, unit, flagged, sub) => row
      ? `<div class="tile"><span class="tile-label">${label} · ${when(row)}</span><span class="tile-value${flagged ? ' flag-abn' : ''}">${value}${unit ? ` <small>${unit}</small>` : ''}</span><span class="tile-sub">${sub || ''}</span></div>` : '';
    const t = v('t'), p = v('p'), rr = v('rr'), bp = v('bp'), sp = v('spo2');
    const io = ioPeriod(s, shiftStartMinutes(s), now);
    const hours = Math.max(io.hours, 0.5);
    const ukgh = io.urine / hours / weightAt(s, now);
    const glucose = shown(s.glucose, now);
    const g = glucose[glucose.length - 1];
    const due = (s.mar || []).filter(r => { const o = orderById(s, r.order); return o && minutesOf(o) <= now; })
      .map(r => ({ r, st: marState(s, r, now) })).filter(x => /Due|Overdue|STAT/.test(x.st.label));
    return `${pageHead('Summary', `Chart time ${escapeHTML(tpLabel(tp))}`)}
      <section class="bedside"><span class="bedside-time">${escapeHTML(tp.time)} · ${escapeHTML(tp.title)}</span><p>${escapeHTML(tp.brief)}</p>
        ${shown(s.bedside, now).some(b => minutesOf(b) > previousMinutes(s, clock.tp)) ? '<a href="#/bedside">See what you find at the bedside</a>' : ''}</section>
      ${checkpointCards()}
      ${tasksCard()}
      <section class="card"><div class="card-head"><h2>New in the chart since ${clock.tp ? escapeHTML(s.timePoints[clock.tp - 1].time) : 'the start of the shift'}</h2><span class="ehr-subtle">${items.length} ${items.length === 1 ? 'entry' : 'entries'}</span></div>
        ${items.length ? `<ul class="new-list">${items.map(n => `<li><a href="#/${n.section === 'summary' ? 'summary' : n.section}">${escapeHTML(n.text)}</a> <span class="ehr-subtle">${when(n.when)}</span></li>`).join('')}</ul>` : emptyNote('Nothing new.')}</section>
      ${due.length ? `<section class="card"><div class="card-head"><h2>Medications due</h2><a href="#/mar">Open the MAR</a></div><ul class="task-list">${due.map(x => `<li><span class="task-check" aria-hidden="true"></span><span>${escapeHTML(x.r.name)} ${escapeHTML(x.r.dose)} ${escapeHTML(x.r.route)} <span class="status-chip ${x.st.cls}">${escapeHTML(x.st.label)}</span></span>${marActionable(s, x.r, now) ? chartButton(`mar:${x.r.id}`, 'Give or hold') : ''}</li>`).join('')}</ul></section>` : ''}
      <section class="card"><div class="card-head"><h2>Latest vital signs</h2><a href="#/vitals">Flowsheet</a></div>
        <div class="grid-tiles">
          ${tile('Temperature', t, t && `${t.t}° C`, '', t && vitalFlag('t', t.t))}
          ${tile('Pulse', p, p && p.p, 'beats/min', p && vitalFlag('p', p.p))}
          ${tile('Respirations', rr, rr && rr.rr, 'breaths/min', rr && vitalFlag('rr', rr.rr))}
          ${tile('Blood pressure', bp, bp && `${bp.sbp}/${bp.dbp}`, 'mm Hg', bp && (vitalFlag('sbp', bp.sbp) || vitalFlag('dbp', bp.dbp)), bp ? `MAP ${mapOf(bp)}` : '')}
          ${tile('SpO₂', sp, sp && `${sp.spo2}%`, '', sp && vitalFlag('spo2', sp.spo2), sp ? escapeHTML(sp.o2 || '') : '')}
        </div></section>
      <section class="card"><div class="card-head"><h2>This shift so far</h2><a href="#/tracking">Intake and output</a></div>
        <div class="grid-tiles">
          <div class="tile"><span class="tile-label">Intake since ${escapeHTML(s.shift.start)}</span><span class="tile-value">${io.intake} <small>mL</small></span></div>
          <div class="tile"><span class="tile-label">Output since ${escapeHTML(s.shift.start)}</span><span class="tile-value">${io.output} <small>mL</small></span><span class="tile-sub">Urine ${ukgh.toFixed(2)} mL/kg/h</span></div>
          ${g ? `<div class="tile"><span class="tile-label">Glucose · ${when(g)}</span><span class="tile-value${g.value > 10 || g.value < 4 ? ' flag-abn' : ''}">${g.value} <small>mmol/L</small></span></div>` : ''}
        </div></section>`;
  },

  bedside() {
    const s = chartScenario();
    const list = shown(s.bedside, nowMin()).reverse();
    return `${pageHead('At the bedside', 'What you see, hear and are told when you assess the client')}
      ${list.length ? list.map(b => `<section class="bedside"><span class="bedside-time">${when(b)}</span>${b.text.map(t => `<p>${escapeHTML(t)}</p>`).join('')}</section>`).join('') : emptyNote('No bedside findings yet.')}`;
  },

  provider() {
    const s = chartScenario();
    const notes = shown(s.providerNotes, nowMin()).reverse();
    if (!notes.length) return pageHead('Provider notes') + emptyNote('No provider documents yet.');
    const sel = notes.find(n => n.id === view.providerNote) || notes[0];
    return `${pageHead('Provider notes', 'Read only')}
      <div class="split">
        <div class="doc-list">${notes.map(n => `<button type="button" class="doc-pick" data-note="${escapeHTML(n.id)}" aria-pressed="${n === sel}"><strong>${escapeHTML(n.type)}</strong><span>${when(n)} · ${escapeHTML(n.author)}</span></button>`).join('')}</div>
        <article class="card doc"><div class="card-head"><h2>${escapeHTML(sel.type)}</h2><span class="ehr-subtle">${when(sel)} · ${escapeHTML(sel.author)}</span></div>
          ${sel.sections.map(([h, t]) => `<p><strong>${escapeHTML(h)}:</strong> ${escapeHTML(t)}</p>`).join('')}</article>
      </div>`;
  },

  nursing() {
    const notes = shown(chartScenario().nursingNotes, nowMin()).reverse();
    return `${pageHead('Nursing notes', 'Newest first', `${chartButton('note', 'Write a note', true)}${chartButton('sbar', 'Call the provider (SBAR)')}`)}
      <section class="card"><div class="note-list">${notes.map(n => `<div class="note${n.mine ? ' note-mine' : ''}"><span class="note-time">${when(n)}</span><div>${n.title ? `<strong>${escapeHTML(n.title)}</strong><br>` : ''}<span class="note-text">${escapeHTML(n.text)}</span><div class="note-by">${byHTML(n)}</div></div></div>`).join('') || emptyNote('No notes yet.')}</div></section>`;
  },

  history() {
    const s = chartScenario();
    const h = s.admissionHistory;
    return `${pageHead('Admission history', 'Nursing admission history · read only')}
      ${h && minutesOf(h) <= nowMin() ? `<section class="card doc"><div class="card-head"><h2>Nursing admission history</h2><span class="ehr-subtle">${when(h)} · ${escapeHTML(h.by)}</span></div>
        ${h.sections.map(([k, t]) => `<p><strong>${escapeHTML(k)}:</strong> ${escapeHTML(t)}</p>`).join('')}</section>` : emptyNote('Not yet documented.')}`;
  },

  vitals() {
    const s = chartScenario();
    const rows = shown(s.vitals, nowMin());
    const cell = (key, value, text) => `<td class="num${vitalFlag(key, value) ? ' flag-abn' : ''}">${value == null ? '' : escapeHTML(text != null ? text : value)}</td>`;
    const now = nowMin();
    const nb = 'newbornCare' in clock.scenario || work.entries.some(e => e.type === 'newborn');
    const assessments = shown(s.assessments, now).reverse();
    const glucose = shown(s.glucose, now).reverse();
    const scores = shown(s.riskScores, now).reverse();
    const resp = shown(s.respiratory, now).reverse();
    return `${pageHead('Vital signs and assessments', '', `${chartButton('vitals', 'Chart vital signs', true)}${chartButton('assessment', 'Chart an assessment')}${chartButton('glucose', 'Glucose')}${chartButton('respiratory', 'Respiratory')}${nb ? '' : `${chartButton('risk-morse', 'Fall risk')}${chartButton('risk-braden', 'Braden')}`}`)}
      <section class="card"><div class="card-head"><h2>Vital signs</h2><span class="ehr-subtle">Flowsheet · red values are outside the ${nb ? 'newborn' : 'adult'} range</span></div>
      <div class="table-wrap"><table class="ehr-table">
        <thead><tr><th scope="col">Time</th><th scope="col">T (° C)</th><th scope="col">P (beats/min)</th><th scope="col">RR (breaths/min)</th><th scope="col">BP (mm Hg)</th><th scope="col">MAP</th><th scope="col">SpO₂ (%)</th><th scope="col">Oxygen</th><th scope="col">Pain /10</th><th scope="col">Charted by</th></tr></thead>
        <tbody>${rows.map(v => {
          const m = mapOf(v);
          const bpFlag = vitalFlag('sbp', v.sbp) || vitalFlag('dbp', v.dbp);
          return `<tr><th scope="row" class="num">${when(v)}</th>${cell('t', v.t)}${cell('p', v.p)}${cell('rr', v.rr)}<td class="num${bpFlag ? ' flag-abn' : ''}">${v.sbp ? `${v.sbp}/${v.dbp}` : ''}</td>${cell('map', m)}${cell('spo2', v.spo2)}<td>${escapeHTML(v.o2 || '')}</td><td class="num">${v.pain == null ? '' : v.pain}</td><td>${byHTML(v)}</td></tr>`;
        }).join('')}</tbody></table></div>
      <p class="ehr-subtle">MAP (mean arterial pressure) = (systolic + 2 × diastolic) ÷ 3, worked out by the chart.</p></section>
      ${assessments.map(a => `<section class="card"><div class="card-head"><h2>${escapeHTML(a.title)}</h2><span class="ehr-subtle">${when(a)} · ${byHTML(a)}</span></div>
        <div class="table-wrap"><table class="ehr-table"><thead><tr><th scope="col" style="width:22%">System</th><th scope="col">Findings</th></tr></thead><tbody>
        ${a.systems.map(([sys, f]) => `<tr><th scope="row">${escapeHTML(sys)}</th><td>${escapeHTML(f)}</td></tr>`).join('')}</tbody></table></div></section>`).join('') || `<section class="card"><div class="card-head"><h2>Assessments</h2></div>${emptyNote('No assessments yet.')}</section>`}
      <section class="card"><div class="card-head"><h2>Point-of-care glucose</h2></div>
        ${glucose.length ? `<div class="table-wrap"><table class="ehr-table"><thead><tr><th scope="col">Time</th><th scope="col">mmol/L</th><th scope="col">Note</th><th scope="col">Charted by</th></tr></thead><tbody>${glucose.map(g => `<tr><td class="num">${when(g)}</td><td class="num${g.value > 10 || g.value < 4 ? ' flag-abn' : ''}">${g.value}</td><td>${escapeHTML(g.note || '')}</td><td>${byHTML(g)}</td></tr>`).join('')}</tbody></table></div>` : emptyNote('None yet.')}</section>
      ${resp.length ? `<section class="card"><div class="card-head"><h2>Respiratory</h2></div><ul class="new-list">${resp.map(r => `<li>${when(r)} · ${escapeHTML(r.text)} <span class="ehr-subtle">${byHTML(r)}</span></li>`).join('')}</ul></section>` : ''}
      ${scores.length ? `<div class="grid-2">${scores.map(sc => {
        const r = riskTotal(sc);
        return `<section class="card"><div class="card-head"><h2>${escapeHTML(sc.tool)}</h2><span class="ehr-subtle">${when(sc)} · ${byHTML(sc)}</span></div>
          <div class="table-wrap"><table class="ehr-table"><thead><tr><th scope="col">Item</th><th scope="col">Score</th></tr></thead>
          <tbody>${sc.items.map(it => `<tr><td>${escapeHTML(it[0])}: ${escapeHTML(it[1])}</td><td class="num">${it[2]}</td></tr>`).join('')}</tbody>
          <tfoot><tr><th scope="row">Total · ${escapeHTML(r.band)}</th><td class="num">${r.total}</td></tr></tfoot></table></div></section>`;
      }).join('')}</div>` : ''}`;
  },

  orders() {
    const s = chartScenario();
    const now = nowMin();
    const list = shown(s.orders, now).reverse();
    const targets = ackTargetsBetween(-Infinity, now);
    const open = targets.filter(t => !isAcknowledged(t.key));
    const ackCell = o => targets.filter(t => t.order.id === o.id).map(t => {
      const a = ackEntry(t.key);
      const what = t.key === o.id ? 'New order' : t.label.split(':')[0];
      return a ? `<span class="ack-done">✓ ${escapeHTML(what)} acknowledged ${escapeHTML(fmtWhen(a, nowDay()))}${a.data.readBack ? ' (read back)' : ''}</span>`
        : `<button type="button" class="btn btn-quiet btn-small" data-ack="${escapeHTML(t.key)}">Acknowledge ${escapeHTML(what.toLowerCase())}</button>`;
    }).join('');
    return `${pageHead('Orders', open.length ? `Newest first · ${open.length} to acknowledge` : 'Newest first', open.length > 1 ? `<button type="button" class="btn btn-primary" data-ack-all>Acknowledge all (${open.length})</button>` : '')}
      <div class="table-wrap"><table class="ehr-table">
        <thead><tr><th scope="col" style="width:12%">Ordered</th><th scope="col">Order</th><th scope="col" style="width:10%">Type</th><th scope="col" style="width:17%">Status</th><th scope="col" style="width:19%">Acknowledged</th></tr></thead>
        <tbody>${list.map(o => {
          const st = orderStatus(o, now);
          const needs = targets.some(t => t.order.id === o.id && !isAcknowledged(t.key));
          return `<tr${needs ? ' class="row-new"' : ''}><td class="num">${when(o)}</td><td>${escapeHTML(o.text)}<span class="range">${escapeHTML(o.by || s.patient.attending)}${o.mode ? ` · ${escapeHTML(o.mode)}` : ''}</span></td><td>${escapeHTML(o.type)}</td>
            <td><span class="status-chip ${st.cls}">${escapeHTML(st.status)}${st.at ? ` ${escapeHTML(fmtWhen(st.at, nowDay()))}` : ''}</span>${st.note ? `<span class="range">${escapeHTML(st.note)}</span>` : ''}</td><td>${ackCell(o)}</td></tr>`;
        }).join('')}</tbody></table></div>
      <p class="ehr-subtle">Orders written or changed during your shift need your acknowledgement: read them, then act on them.</p>`;
  },

  mar() {
    const s = chartScenario();
    const now = nowMin();
    const rows = (s.mar || []).filter(r => { const o = orderById(s, r.order); return o && minutesOf(o) <= now; });
    return `${pageHead('Medication administration record', `Chart time ${escapeHTML(tpLabel(s.timePoints[clock.tp]))}`)}
      <div class="table-wrap"><table class="ehr-table">
        <thead><tr><th scope="col" style="width:24%">Medication</th><th scope="col" style="width:15%">Route · schedule</th><th scope="col" style="width:28%">Last documented</th><th scope="col" style="width:20%">Status</th><th scope="col" style="width:13%"><span class="visually-hidden">Action</span></th></tr></thead>
        <tbody>${rows.map(r => {
          const st = marState(s, r, now);
          const sched = r.kind === 'scheduled' ? r.times.join(', ') : r.kind === 'prn' ? `every ${r.everyHours} h as needed` : r.kind === 'continuous' ? 'continuous' : 'once';
          const admins = shown(r.admin, now).reverse();
          const last = admins[0];
          return `<tr><th scope="row">${escapeHTML(r.name)} <span style="font-weight:400">${escapeHTML(r.dose)}</span></th><td>${escapeHTML(r.route)}<span class="range">${escapeHTML(sched)}</span></td>
            <td>${last ? `${when(last)} · ${escapeHTML(last.status)}${last.note ? `<span class="range">${escapeHTML(last.note)}</span>` : ''}<span class="range">${byHTML(last)}</span>` : '<span class="ehr-subtle">Nothing yet</span>'}
              ${admins.length > 1 ? `<details><summary class="ehr-subtle">Earlier (${admins.length - 1})</summary>${admins.slice(1).map(a => `<div class="range">${when(a)} · ${escapeHTML(a.status)}${a.note ? ` · ${escapeHTML(a.note)}` : ''} · ${escapeHTML(a.by)}</div>`).join('')}</details>` : ''}</td>
            <td><span class="status-chip ${st.cls}">${escapeHTML(st.label)}</span>${st.detail ? `<span class="range">${escapeHTML(st.detail)}</span>` : ''}</td>
            <td>${!marActionable(s, r, now) ? '' : /Due|Overdue|On hold/.test(st.label) && r.kind === 'scheduled' && marOpenSlot(s, r, now) ? chartButton(`mar:${r.id}`, 'Give or hold', true) : r.kind === 'prn' ? chartButton(`mar:${r.id}`, 'Give') : ''}</td></tr>`;
        }).join('')}</tbody></table></div>
      <p class="ehr-subtle">Due times, “not before” times and 24-hour totals are worked out from the orders.</p>
      ${'transfusions' in clock.scenario || work.entries.some(e => e.type === 'transfusion') ? transfusionsCard() : ''}`;
  },

  tracking() {
    const s = chartScenario();
    const now = nowMin();
    const start = shiftStartMinutes(s);
    const io = ioPeriod(s, start, now);
    const prev = ioPeriod(s, start - 720, start);
    const w = weightAt(s, now);
    const ukgh = io.urine / Math.max(io.hours, 0.5) / w;
    const nb = 'newbornCare' in clock.scenario || work.entries.some(e => e.type === 'newborn');
    return `${pageHead('Intake and output', '', `${nb ? chartButton('newborn', 'Newborn care', true) : ''}${chartButton('io', 'Intake or output', !nb)}`)}
      ${nb ? newbornCard() : ''}
      <section class="card"><div class="card-head"><h2>Intake and output · this shift (from ${escapeHTML(s.shift.start)})</h2></div>
        <div class="table-wrap"><table class="ehr-table">
          <thead><tr><th scope="col" style="width:14%">Time</th><th scope="col">Entry</th><th scope="col" style="width:14%">Intake (mL)</th><th scope="col" style="width:14%">Output (mL)</th><th scope="col" style="width:18%">Charted by</th></tr></thead>
          <tbody>${io.entries.map(e => `<tr><td class="num">${when(e)}</td><td>${escapeHTML(e.route)}${e.note ? ` · ${escapeHTML(e.note)}` : ''}</td><td class="num">${e.kind === 'intake' ? e.amount : ''}</td><td class="num">${e.kind === 'output' ? e.amount : ''}</td><td>${byHTML(e)}</td></tr>`).join('')}
          ${io.iv.map(x => `<tr><td class="num">${escapeHTML(s.shift.start)}–${escapeHTML(s.timePoints[clock.tp].time)}</td><td>${escapeHTML(x.name)} <span class="range">From the pump rate</span></td><td class="num">${x.amount}</td><td></td><td>Worked out</td></tr>`).join('')}</tbody>
          <tfoot><tr><th scope="row">Totals</th><td>Balance ${io.balance >= 0 ? '+' : ''}${io.balance} mL · urine ${Math.round(io.urine / Math.max(io.hours, 0.5))} mL/h = <span class="${ukgh < 0.5 ? 'flag-abn' : ''}">${ukgh.toFixed(2)} mL/kg/h</span></td><td class="num">${io.intake}</td><td class="num">${io.output}</td><td></td></tr></tfoot>
        </table></div>
        <p class="ehr-subtle">Previous 12 hours: intake ${prev.intake} mL, output ${prev.output} mL (balance ${prev.balance >= 0 ? '+' : ''}${prev.balance} mL). Weight used: ${w} kg.</p></section>
      <section class="card"><div class="card-head"><h2>Weight</h2></div>
        ${shown(s.weights, now).reverse().map(x => `<p><strong>${x.kg} kg</strong> · ${when(x)}${x.note ? ` · ${escapeHTML(x.note)}` : ''}</p>`).join('') || emptyNote('None yet.')}</section>`;
  },

  lines() {
    const s = chartScenario();
    const now = nowMin();
    const lines = (s.lines || []).filter(l => minutesOf(l.inserted) <= now);
    return `${pageHead('Lines and drains', 'Insertion and site checks', chartButton('line', 'Check an IV site', true))}
      <section class="card"><div class="card-head"><h2>Lines</h2></div>
        ${lines.map(l => `<p><strong>${escapeHTML(l.name)}</strong> · inserted ${when(l.inserted)} (${escapeHTML(l.insertedBy)})</p>
          <ul class="new-list">${shown(l.checks, now).reverse().map(c => `<li>${when(c)} · ${escapeHTML(c.text)} <span class="ehr-subtle">${byHTML(c)}</span></li>`).join('')}</ul>`).join('') || emptyNote('No lines or drains.')}</section>`;
  },

  data() {
    const s = chartScenario();
    const now = nowMin();
    const cols = labColumns(s, now);
    const rows = labRows(s, now);
    const micro = microShown(s, now);
    const imaging = shown(s.imaging, now).reverse();
    return `${pageHead('Results', 'Laboratory · imaging · microbiology')}
      <section class="card"><div class="card-head"><h2>Laboratory</h2><span class="ehr-subtle">H high · L low</span></div>
        <div class="table-wrap"><table class="ehr-table">
          <thead><tr><th scope="col">Test and reference range</th>${cols.map(c => `<th scope="col">${when(c)}</th>`).join('')}</tr></thead>
          <tbody>${rows.map(t => `<tr><th scope="row">${escapeHTML(t.name)}<span class="range">${escapeHTML(t.range)}</span></th>${cols.map(c => {
            const r = t.shownResults.find(x => minutesOf(x) === minutesOf(c));
            return `<td class="num${r && r.flag ? ' flag-abn' : ''}">${r ? `${escapeHTML(r.value)}${r.flag ? ` ${r.flag}` : ''}` : ''}</td>`;
          }).join('')}</tr>`).join('')}</tbody></table></div></section>
      <div class="grid-2">
        <section class="card"><div class="card-head"><h2>Imaging</h2></div>
          ${imaging.map(i => `<div class="doc"><p><strong>${escapeHTML(i.title)}</strong> · ${when(i)}</p><p><strong>Findings:</strong> ${escapeHTML(i.findings)}</p><p><strong>Impression:</strong> ${escapeHTML(i.impression)}</p></div>`).join('') || emptyNote('None.')}</section>
        <section class="card"><div class="card-head"><h2>Microbiology</h2></div>
          ${micro.map(m => `<div class="doc"><p><strong>${escapeHTML(m.title)}</strong> · collected ${when(m.collected)}</p>
            ${m.shownResults.length ? m.shownResults.slice().reverse().map(r => `<p${r.flag ? ' class="flag-abn"' : ''}>${when(r)}: ${escapeHTML(r.text)}</p>`).join('') : '<p class="ehr-subtle">Pending</p>'}</div>`).join('') || emptyNote('None.')}</section>
      </div>`;
  }
};

function onMainClick(e) {
  const note = e.target.closest('[data-note]');
  if (note) { view.providerNote = note.dataset.note; renderSection(); return; }
  const careTab = e.target.closest('[data-care-tab]');
  if (careTab) { view.careTab = careTab.dataset.careTab; renderSection(); return; }
  const ack = e.target.closest('[data-ack]');
  if (ack) { const t = ackTargetsBetween(-Infinity, nowMin()).find(x => x.key === ack.dataset.ack); if (t) { acknowledge([t]); toast('Order acknowledged.'); renderChart(); } return; }
  if (e.target.closest('[data-ack-all]')) { const open = ackTargetsBetween(-Infinity, nowMin()).filter(t => !isAcknowledged(t.key)); acknowledge(open); toast(`${open.length} orders acknowledged.`); renderChart(); return; }
  const chart = e.target.closest('[data-chart]');
  if (chart) { openChartForm(chart.dataset.chart, null, chart.dataset.time ? { time: chart.dataset.time } : {}); return; }
  const edit = e.target.closest('[data-edit]');
  if (edit) { const en = work.entries.find(x => x.id === edit.dataset.edit); if (en) openChartForm(en.type === 'mar' ? `mar:${en.data.row}` : en.type, en.id); return; }
  const action = e.target.closest('[data-action]');
  if (!action || action.tagName === 'INPUT') return;
  if (action.dataset.action === 'theme') toggleTheme();
  if (action.dataset.action === 'backup') downloadBackup();
  if (action.dataset.action === 'start-over') {
    openDialog(`<div class="dialog-body"><h2 id="ehr-dialog-title">Start over?</h2><p>The chart goes back to ${escapeHTML(clock.scenario.timePoints[0].time)}${work.entries.length ? ` and your charting (${work.entries.length} ${work.entries.length === 1 ? 'entry' : 'entries'}) is erased from this browser. Download a backup first if you may want it` : ''}.</p></div>
      <div class="dialog-actions"><button class="btn btn-quiet" value="cancel">Cancel</button><button class="btn btn-primary" value="ok">Start over</button></div>`, () => { if (checkpointUI.id) closeCheckpoint(); clearWork(); startOver(); });
  }
}

function onMainSubmit(e) {
  if (e.target.id === 'submit-form') { e.preventDefault(); onSubmitForm(e.target); }
}

function onMainChange(e) {
  const input = e.target.closest('input[data-action="restore"]');
  if (input && input.files && input.files[0]) { restoreBackup(input.files[0]); input.value = ''; }
}
