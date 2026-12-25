/* Start-up and addresses.
   ./                          the list of scenarios and "Join a class"
   ./?case=<id>                a scenario, self-paced
   ./?code=E-<code>            the same, from the short code the author shares (js/platform.js)
   ./?case=<id>&class=<code>   a scenario, class-paced (the class code alone also works: ./?class=<code>)
   ./?case=<id>&run=1          the instructor's "Run this assignment" page
   ./?review=1                 the instructor's "Review submissions" page (students' submission files)
   #/<section>                 the chart page (summary, orders, mar, …), so Back moves between pages */

let builtInList = null;

// The scenario files published with the site: [{ id, file }].
async function builtInScenarios() {
  if (!builtInList) {
    try {
      const res = await fetch(BUILT_IN_INDEX, { cache: 'no-cache' });
      builtInList = res.ok ? (await res.json()).map(e => ({ id: e.id, file: `scenarios/${e.file}` })) : [];
    } catch (e) {
      builtInList = [];
    }
  }
  return builtInList;
}

function looksLikeScenario(s) {
  return !!(s && typeof s === 'object' && s.id && Array.isArray(s.timePoints) && s.timePoints.length && s.patient && s.shift);
}

// Scenarios written in the studio: rows { id, data, published }, or null when the table can't be read
// (not set up yet, offline). `id` limits the answer to one scenario.
async function fetchStudioScenarios(id) {
  const ctrl = typeof AbortController === 'function' ? new AbortController() : null;
  const timer = ctrl ? setTimeout(() => ctrl.abort(), 6000) : null;
  try {
    const filter = id ? `&id=eq.${encodeURIComponent(id)}` : '';
    const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_scenarios?select=id,data,published${filter}`, { headers: restHeaders(), signal: ctrl ? ctrl.signal : undefined });
    if (!res.ok) return null;
    const rows = await res.json();
    return Array.isArray(rows) ? rows.filter(r => looksLikeScenario(r.data)) : null;
  } catch (e) {
    return null;
  } finally {
    if (timer) clearTimeout(timer);
  }
}

// The studio's preview of unsaved changes (?case=<id>&preview=1), or null.
function studioPreviewScenario(id) {
  if (new URLSearchParams(window.location.search).get('preview') !== '1') return null;
  try {
    const saved = JSON.parse(localStorage.getItem(STUDIO_PREVIEW_KEY) || 'null');
    return saved && saved.id === id && looksLikeScenario(saved.data) ? saved.data : null;
  } catch (e) {
    return null;
  }
}

async function loadScenario(id) {
  const preview = studioPreviewScenario(id);
  if (preview) { window.ehrStudioPreview = true; return preview; }
  const rows = await fetchStudioScenarios(id);
  if (rows && rows.length) return rows[0].data;
  const entry = (await builtInScenarios()).find(s => s.id === id);
  if (!entry) throw new Error('not-found');
  const res = await fetch(entry.file, { cache: 'no-cache' });
  if (!res.ok) throw new Error(`load-failed ${res.status}`);
  return res.json();
}

// The start page's list: published studio scenarios (all of them, marked, for the author), then the
// files that no studio scenario replaces.
async function scenarioList() {
  const author = isAdminLoggedIn || isLocalhost();
  const [studio, access] = await Promise.all([fetchStudioScenarios(), Platform.load()]);
  const rows = studio || [];
  const open = Platform.startPageOpen(access, 'ehr');
  if (!open && !author) return { open, list: [] };
  const hiddenFiles = access.settings.ehrHidden;
  const list = rows.filter(r => r.published || author).map(r => ({ scenario: r.data, hidden: !r.published }));
  const files = await builtInScenarios();
  const loaded = await Promise.all(files.filter(f => !rows.some(r => r.id === f.id) && (author || !hiddenFiles.includes(f.id))).map(async f => {
    try {
      const res = await fetch(f.file, { cache: 'no-cache' });
      return res.ok ? { scenario: await res.json(), hidden: hiddenFiles.includes(f.id) } : null;
    } catch (e) {
      return null;
    }
  }));
  return { open, list: list.concat(loaded.filter(Boolean)).sort((a, b) => String(a.scenario.title).localeCompare(String(b.scenario.title))) };
}

// "E-7KD4M" -> the scenario's id, or null.
async function scenarioIdFromCode(text) {
  const code = Platform.parseCode(text);
  if (!code || code.letter !== 'E') return null;
  const [files, rows] = await Promise.all([builtInScenarios(), fetchStudioScenarios()]);
  const found = files.concat(rows || []).find(s => Platform.codeBody(s.id) === code.body);
  return found ? found.id : null;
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
  if (window.ResizeObserver) new ResizeObserver(() => A11y.scrollBoxes('#ehr-main .table-wrap')).observe(document.getElementById('ehr-main'));
  if (mode === 'class') startClassPolling();
}

async function renderLanding() {
  document.title = `Simulated EHR · ${EHR_APP_NAME}`;
  const author = isAdminLoggedIn || isLocalhost();
  const { open, list } = await scenarioList();
  const cards = list.map(({ scenario: s, hidden }) => `<section class="card scenario-card"><div><h2>${escapeHTML(s.title)}${hidden ? ' <span class="mine-tag">Hidden from students</span>' : ''}</h2><p class="ehr-muted">${escapeHTML(s.course || '')} · ${escapeHTML(s.summary || '')}</p></div>
        <div class="link-row"><a class="btn btn-primary" href="?case=${encodeURIComponent(s.id)}">Open</a>${author ? `<a class="btn btn-quiet" href="?case=${encodeURIComponent(s.id)}&run=1">Run this assignment</a>` : ''}</div></section>`);
  document.getElementById('app').innerHTML = `
    <header class="ehr-top"><span class="ehr-brand"><span><span class="ehr-brand-name">${EHR_APP_NAME}</span><span class="ehr-brand-sub">Simulated EHR</span></span></span></header>
    <main class="page-narrow" id="ehr-main">
      <h1>Simulated EHR</h1>
      <section class="card"><h2>New here? Watch how it works</h2><p>A narrated walkthrough of one full shift: reading the chart, charting, medications, the call to the provider, the checkpoints and finishing the shift (about 20 minutes, with speed controls and chapters).</p>
        <div class="link-row"><a class="btn btn-quiet" href="tutorial/">Watch the walkthrough</a></div></section>
      <section class="card"><h2>Open with a code</h2><p>Type the class code or the scenario code your instructor gave you.</p>
        <form class="link-row" id="join-form"><input name="code" class="code-input" aria-label="Class code or scenario code" autocomplete="off" maxlength="12" required style="flex:0 1 200px;padding:9px 10px;border:1px solid var(--border);border-radius:8px"><button class="btn btn-primary">Open</button></form>
        <p class="ehr-subtle" id="join-error" role="alert"></p></section>
      ${open ? '<h2>Scenarios</h2>' : author ? '<h2>Scenarios</h2><p class="ehr-muted">Students do not see this list: Simulated EHR is switched off in Student access.</p>' : ''}
      ${open || author ? cards.join('') || '<p>No scenarios yet.</p>' : ''}
      ${isAdminLoggedIn || isLocalhost() ? '<section class="card"><h2>Instructor</h2><p>Open your students’ submission files, score them against the answer key and rate the written work.</p><div class="link-row"><a class="btn btn-quiet" href="?review=1">Review submissions</a></div></section>' : ''}
    </main>`;
  document.getElementById('join-form').addEventListener('submit', e => {
    e.preventDefault();
    const code = normaliseCode(e.target.code.value);
    if (!code) return;
    window.location.search = Platform.parseCode(code) ? `?code=${code}` : `?class=${code}`;
  });
}

async function initEhr() {
  try { await restoreAdminSession(); } catch (e) { isAdminLoggedIn = false; }
  const params = new URLSearchParams(window.location.search);
  let caseId = params.get('case');
  if (!caseId && params.get('code')) {
    const typed = Platform.parseCode(params.get('code'));
    if (typed && typed.letter !== 'E') { // a code of another app
      const r = await Platform.resolve(params.get('code'));
      if (r.url) { window.location.replace(r.url); return; }
    }
    caseId = await scenarioIdFromCode(params.get('code'));
    if (!caseId) return showProblem('Scenario not found', `No scenario has the code ${params.get('code')}. Check it with your instructor.`);
    history.replaceState(null, '', `?case=${encodeURIComponent(caseId)}${window.location.hash}`);
  }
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
  if (window.ehrStudioPreview) setTimeout(() => toast('Preview from the studio: the scenario as it is in the editor, saved or not.'), 400);
  return startChart(scenario, classCode ? 'class' : 'self', classCode);
}

document.addEventListener('DOMContentLoaded', initEhr);
