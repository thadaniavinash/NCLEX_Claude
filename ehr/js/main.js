/* Start-up and addresses.
   ./                          the list of scenarios and "Join a class"
   ./?case=<id>                a scenario, self-paced
   ./?case=<id>&class=<code>   a scenario, class-paced (the class code alone also works: ./?class=<code>)
   ./?case=<id>&run=1          the instructor's "Run this assignment" page
   ./?review=1                 the instructor's "Review submissions" page (students' submission files)
   #/<section>                 the chart page (summary, orders, mar, …), so Back moves between pages */

async function loadScenario(id) {
  const entry = EHR_SCENARIOS.find(s => s.id === id);
  if (!entry) throw new Error('not-found');
  const res = await fetch(entry.file, { cache: 'no-cache' });
  if (!res.ok) throw new Error(`load-failed ${res.status}`);
  return res.json();
}

function showProblem(title, text) {
  document.getElementById('app').innerHTML = `<main class="page-narrow" id="ehr-main"><h1>${escapeHTML(title)}</h1><p>${escapeHTML(text)}</p><p><a href="./">See all scenarios</a></p></main>`;
}

function sectionFromHash() {
  const id = window.location.hash.replace(/^#\/?/, '');
  return SECTIONS.some(s => s[0] === id) ? id : 'summary';
}

function onHashChange() {
  if (!clock.scenario) return;
  view.section = sectionFromHash();
  renderNav();
  renderSection();
  const main = document.getElementById('ehr-main');
  if (main) main.focus({ preventScroll: true });
  window.scrollTo(0, 0);
}

function onClockChange(reason) {
  renderChart();
  if (reason === 'status') return;
  const tp = clock.scenario.timePoints[clock.tp];
  if (reason === 'restart') { toast('The chart is back at the start.'); return; }
  toast(`Chart time is now ${tp.time}: ${tp.title}.`);
  if (reason !== 'self' && reason !== 'code') return;
  if (view.section !== 'summary') window.location.hash = '#/summary';
}

async function startChart(scenario, mode, classCode) {
  loadClock(scenario, mode, classCode);
  clock.onChange = onClockChange;
  view.section = sectionFromHash();
  renderChartShell();
  renderChart();
  window.addEventListener('hashchange', onHashChange);
  if (mode === 'class') startClassPolling();
}

async function renderLanding() {
  document.title = `Simulated EHR · ${EHR_APP_NAME}`;
  const cards = await Promise.all(EHR_SCENARIOS.map(async e => {
    try {
      const s = await loadScenario(e.id);
      return `<section class="card scenario-card"><div><h2>${escapeHTML(s.title)}</h2><p class="ehr-muted">${escapeHTML(s.course)} · ${escapeHTML(s.summary || '')}</p></div>
        <div class="link-row"><a class="btn btn-primary" href="?case=${encodeURIComponent(s.id)}">Open</a>${isAdminLoggedIn || isLocalhost() ? `<a class="btn btn-quiet" href="?case=${encodeURIComponent(s.id)}&run=1">Run this assignment</a>` : ''}</div></section>`;
    } catch (err) {
      return '';
    }
  }));
  document.getElementById('app').innerHTML = `
    <header class="ehr-top"><span class="ehr-brand"><span><span class="ehr-brand-name">${EHR_APP_NAME}</span><span class="ehr-brand-sub">Simulated EHR</span></span></span></header>
    <main class="page-narrow" id="ehr-main">
      <h1>Simulated EHR</h1>
      <section class="card"><h2>Join a class</h2><p>Type the class code your instructor shows.</p>
        <form class="link-row" id="join-form"><input name="code" class="code-input" aria-label="Class code" autocomplete="off" maxlength="8" required style="flex:0 1 200px;padding:9px 10px;border:1px solid var(--border);border-radius:8px"><button class="btn btn-primary">Join</button></form>
        <p class="ehr-subtle" id="join-error" role="alert"></p></section>
      <h2>Scenarios</h2>
      ${cards.join('') || '<p>No scenarios yet.</p>'}
      ${isAdminLoggedIn || isLocalhost() ? '<section class="card"><h2>Instructor</h2><p>Open your students’ submission files, score them against the answer key and rate the written work.</p><div class="link-row"><a class="btn btn-quiet" href="?review=1">Review submissions</a></div></section>' : ''}
    </main>`;
  document.getElementById('join-form').addEventListener('submit', e => {
    e.preventDefault();
    const code = normaliseCode(e.target.code.value);
    if (code) window.location.search = `?class=${code}`;
  });
}

async function initEhr() {
  try { await restoreAdminSession(); } catch (e) { isAdminLoggedIn = false; }
  const params = new URLSearchParams(window.location.search);
  let caseId = params.get('case');
  const classCode = normaliseCode(params.get('class'));
  if (!caseId && classCode) {
    try {
      const row = await fetchClassSession(classCode);
      if (!row) return showProblem('Class not found', `There is no class session with the code ${classCode}. Check the code with your instructor.`);
      caseId = row.scenario_id;
      history.replaceState(null, '', `?case=${encodeURIComponent(caseId)}&class=${classCode}${window.location.hash}`);
    } catch (e) {
      return showProblem('Can’t reach the class', 'The class clock can’t be reached. Check your connection, or open the full class link from your instructor.');
    }
  }
  if (params.get('review')) return startReview();
  if (!caseId) return renderLanding();
  let scenario;
  try {
    scenario = await loadScenario(caseId);
  } catch (e) {
    return showProblem('Scenario not found', 'This link does not open a scenario. Check the link with your instructor.');
  }
  if (params.get('run')) return startInstructor(scenario);
  return startChart(scenario, classCode ? 'class' : 'self', classCode);
}

document.addEventListener('DOMContentLoaded', initEhr);
