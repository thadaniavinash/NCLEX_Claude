/* Authoring studio: EHR scenarios (the simulated EHR in ehr/, Stage 7).

   Scenarios are kept apart from the question bank: each one is a row of the table ehr_scenarios
   (supabase/004_ehr_scenarios.sql; id, data, published, rev). The EHR site also has scenario files
   published with it (ehr/scenarios/<id>.json, listed in ehr/scenarios/index.json); a studio scenario
   with the same id replaces the file, so "Edit" on a file makes a studio copy with that id.

   Pages (js/router.js):  ./?studio&page=ehr             the list ("ehr")
                          ./?studio&page=ehr&edit=<id>   the scenario editor ("ehredit", js/ehr-scenario-editor.js)
   Saving needs the signed-in author (the table's row level security checks is_nclex_admin()). Every save
   sends the rev the editor loaded, so two open editors cannot overwrite each other. Unsaved edits are kept
   in this browser (EHR_DRAFTS_KEY) until they are saved or discarded. */

const EHR_SITE_DIR = 'ehr/';
const EHR_PREVIEW_KEY = 'cjl_ehr_studio_preview';      // read by ehr/js/main.js (STUDIO_PREVIEW_KEY)
const EHR_DRAFTS_KEY = 'cjl_ehr_studio_drafts_v1';
const EHR_ID_PATTERN = /^[a-z0-9][a-z0-9-]{1,63}$/;
const EHR_CJ_STEPS = ['Recognize findings', 'Analyze findings', 'Prioritize hypotheses', 'Generate solutions', 'Take action', 'Evaluate outcomes'];

const ehrStudio = {
  loaded: false,
  loading: null,
  rows: [],           // [{ id, data, published, rev, updated_at }] from the database
  files: [],          // [{ id, file, data }] published with the site
  tableMissing: false,
  unreachable: false,
  editId: null,       // the scenario the editor shows
  newScenario: null,  // an unsaved new scenario { data, published }
  creating: false     // the "New scenario" form is open
};

// escapeHTML (js/utils.js) for any value: numbers, null.
function ehrEsc(value) {
  return escapeHTML(value == null ? '' : String(value));
}

/* ---------- Database ---------- */

function ehrHeaders(token, extra) {
  return Object.assign({ apikey: SUPABASE_ANON_KEY, Authorization: `Bearer ${token || SUPABASE_ANON_KEY}`, 'Content-Type': 'application/json' }, extra || {});
}

function ehrLooksLikeScenario(s) {
  return !!(s && typeof s === 'object' && !Array.isArray(s) && s.id && Array.isArray(s.timePoints) && s.patient && s.shift);
}

async function loadEhrScenarios(force) {
  if (ehrStudio.loaded && !force) return;
  if (ehrStudio.loading && !force) return ehrStudio.loading;
  ehrStudio.loading = (async () => {
    const files = [];
    try {
      const res = await fetch(`${EHR_SITE_DIR}scenarios/index.json`, { cache: 'no-cache' });
      const index = res.ok ? await res.json() : [];
      const read = await Promise.all(index.map(async entry => {
        try {
          const r = await fetch(`${EHR_SITE_DIR}scenarios/${entry.file}`, { cache: 'no-cache' });
          return r.ok ? { id: entry.id, file: entry.file, data: await r.json() } : null;
        } catch (e) { return null; } // a missing file is left out
      }));
      files.push(...read.filter(Boolean));
    } catch (e) { /* no index */ }
    ehrStudio.files = files;
    ehrStudio.tableMissing = false;
    ehrStudio.unreachable = false;
    try {
      const token = await getAdminAccessToken();
      const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_scenarios?select=id,data,published,rev,updated_at&order=id`, { headers: ehrHeaders(token) });
      if (res.ok) {
        ehrStudio.rows = (await res.json()).filter(r => ehrLooksLikeScenario(r.data));
      } else {
        ehrStudio.rows = [];
        if (res.status === 404 || res.status === 400) ehrStudio.tableMissing = true;
        else ehrStudio.unreachable = true;
      }
    } catch (e) {
      ehrStudio.rows = [];
      ehrStudio.unreachable = true;
    }
    ehrStudio.loaded = true;
    ehrStudio.loading = null;
  })();
  return ehrStudio.loading;
}

// Every scenario the studio knows: studio rows first, then files no row replaces.
// { id, data, source: 'db'|'file'|'new', published, rev, updatedAt, replacesFile }
function ehrScenarioEntries() {
  const list = ehrStudio.rows.map(r => ({ id: r.id, data: r.data, source: 'db', published: !!r.published, rev: r.rev, updatedAt: r.updated_at,
    replacesFile: ehrStudio.files.some(f => f.id === r.id) }));
  ehrStudio.files.forEach(f => {
    if (!list.some(x => x.id === f.id)) list.push({ id: f.id, data: f.data, source: 'file', published: true, rev: null, updatedAt: null, replacesFile: false });
  });
  return list.sort((a, b) => String(a.data.title || a.id).localeCompare(String(b.data.title || b.id)));
}

// A studio copy hides the built-in file with the same id. When the file has been updated since the copy was
// made, returns { from, file } (the version the copy started from, the newer file).
function ehrOutdatedCopy(entry) {
  if (entry.source !== 'db') return null;
  const file = ehrStudio.files.find(f => f.id === entry.id);
  if (!file) return null;
  const from = entry.data.builtInVersion || entry.data.version || 1;
  return (file.data.version || 1) > from ? { from, file: file.data } : null;
}

function ehrEntryById(id) {
  if (ehrStudio.newScenario && ehrStudio.newScenario.data.id === id) {
    return { id, data: ehrStudio.newScenario.data, source: 'new', published: ehrStudio.newScenario.published, rev: null, updatedAt: null, replacesFile: false };
  }
  return ehrScenarioEntries().find(e => e.id === id) || null;
}

function canSaveEhrScenarios() {
  return isAdminLoggedIn && !ehrStudio.tableMissing && !ehrStudio.unreachable;
}

function ehrReadOnlyReason() {
  if (ehrStudio.tableMissing) return 'The scenarios table is not set up yet: run supabase/004_ehr_scenarios.sql in the Supabase SQL editor. Until then you can open, preview and download scenarios, but not save them.';
  if (ehrStudio.unreachable) return 'The database can’t be reached right now, so scenarios can’t be saved. You can still open, preview and download them.';
  if (!isAdminLoggedIn) return 'Read only: sign in as the author to save scenarios. You can still open, preview and download them.';
  return '';
}

// Saves one scenario. Returns { ok, row } or { ok: false, reason: 'signed-out'|'conflict'|'exists'|'denied'|'failed', latest }.
// `rev` is the rev the editor loaded (null for a scenario not in the database yet); `force` overwrites a newer rev.
async function saveEhrScenarioRow({ id, data, published, rev, force }) {
  const token = await getAdminAccessToken();
  if (!token) return { ok: false, reason: 'signed-out' };
  const headers = ehrHeaders(token, { Prefer: 'return=representation' });
  const body = JSON.stringify({ id, data, published: !!published });
  try {
    if (rev == null) {
      const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_scenarios`, { method: 'POST', headers, body });
      if (res.status === 409) return { ok: false, reason: 'exists' };
      if (!res.ok) return { ok: false, reason: res.status === 401 || res.status === 403 ? 'denied' : 'failed', status: res.status };
      const rows = await res.json();
      return rows && rows[0] ? { ok: true, row: rows[0] } : { ok: false, reason: 'denied' };
    }
    const revFilter = force ? '' : `&rev=eq.${encodeURIComponent(rev)}`;
    const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_scenarios?id=eq.${encodeURIComponent(id)}${revFilter}`, {
      method: 'PATCH', headers, body: JSON.stringify({ data, published: !!published })
    });
    if (!res.ok) return { ok: false, reason: res.status === 401 || res.status === 403 ? 'denied' : 'failed', status: res.status };
    const rows = await res.json();
    if (rows && rows[0]) return { ok: true, row: rows[0] };
    // Nothing changed: either someone saved a newer version, or this account may not write.
    const check = await fetch(`${SUPABASE_URL}/rest/v1/ehr_scenarios?id=eq.${encodeURIComponent(id)}&select=id,data,published,rev,updated_at`, { headers: ehrHeaders(token) });
    const latest = check.ok ? (await check.json())[0] : null;
    if (latest && latest.rev !== rev) return { ok: false, reason: 'conflict', latest };
    if (!latest) return { ok: false, reason: 'failed' };
    return { ok: false, reason: 'denied' };
  } catch (e) {
    return { ok: false, reason: 'failed' };
  }
}

async function deleteEhrScenarioRow(id) {
  const token = await getAdminAccessToken();
  if (!token) return { ok: false, reason: 'signed-out' };
  try {
    const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_scenarios?id=eq.${encodeURIComponent(id)}`, { method: 'DELETE', headers: ehrHeaders(token, { Prefer: 'return=representation' }) });
    if (!res.ok) return { ok: false, reason: 'failed' };
    const rows = await res.json();
    return rows && rows.length ? { ok: true } : { ok: false, reason: 'denied' };
  } catch (e) {
    return { ok: false, reason: 'failed' };
  }
}

function ehrSaveFailureText(result) {
  return {
    'signed-out': 'Not saved: sign in as the author first.',
    exists: 'Not saved: a scenario with this id is already in the database. Change the id (Settings).',
    denied: 'Not saved: this account may not change scenarios (only the author can).',
    conflict: 'Not saved: the scenario was changed somewhere else since you opened it.',
    failed: 'Not saved: the database could not be reached. Your changes are kept in this browser; try again.'
  }[result.reason] || 'Not saved.';
}

// Replace (or add) a row in the studio's list after a save.
function rememberEhrRow(row) {
  const i = ehrStudio.rows.findIndex(r => r.id === row.id);
  if (i >= 0) ehrStudio.rows[i] = row; else ehrStudio.rows.push(row);
}

/* ---------- Unsaved edits kept in this browser ---------- */

function readEhrDrafts() {
  try { return JSON.parse(localStorage.getItem(EHR_DRAFTS_KEY) || '{}') || {}; } catch (e) { return {}; }
}

function writeEhrDraft(id, draft) {
  const all = readEhrDrafts();
  if (draft) all[id] = draft; else delete all[id];
  try { localStorage.setItem(EHR_DRAFTS_KEY, JSON.stringify(all)); } catch (e) { /* storage full: the editor still holds the edits */ }
}

/* ---------- Helpers ---------- */

function ehrSlug(text) {
  return String(text || '').toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 48) || 'scenario';
}

function ehrUniqueId(base) {
  const taken = new Set(ehrScenarioEntries().map(e => e.id));
  let id = ehrSlug(base);
  if (id.length < 2) id = `${id}-scenario`;
  let n = 2;
  const stem = id;
  while (taken.has(id)) id = `${stem}-${n++}`;
  return id;
}

function ehrCopy(value) {
  return JSON.parse(JSON.stringify(value));
}

function ehrSiteUrl(id, extra) {
  return `${EHR_SITE_DIR}?case=${encodeURIComponent(id)}${extra || ''}`;
}

function downloadEhrScenarioJSON(data) {
  const blob = new Blob([JSON.stringify(data, null, 2) + '\n'], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `ehr-scenario-${data.id || 'untitled'}.json`;
  document.body.appendChild(a);
  a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
}

// A new, empty scenario that the EHR can open: one day shift with two time points.
function blankEhrScenario(id, title, course) {
  return {
    id, version: 1, title, course: course || 'NURS 1021', topic: '', draft: true,
    summary: '',
    handoffFormat: 'ISBAR', checkpointMode: 'practice',
    shift: { day: 2, start: '0700', end: '1900', label: 'Day 2, 0700–1900' },
    brief: ['You are a nursing student caring for the client with the client’s primary nurse.'],
    timePoints: [
      { id: 'tp1', day: 2, time: '0800', title: 'Start of shift', brief: 'You have received the shift report and are in the room for your first assessment.' },
      { id: 'tp2', day: 2, time: '1845', title: 'End of shift', brief: 'Finish your charting and give the handoff report.' }
    ],
    patient: { initials: '', age: null, sex: '', mrn: '', codeStatus: 'Full code', allergies: [], isolation: 'None', diet: '', heightCm: null, weightKg: null, room: '', admitted: { day: 1, time: '1900' }, diagnosis: '', attending: '' },
    bannerChanges: [], bedside: [], providerNotes: [], nursingNotes: [], assessments: [], vitals: [], orders: [], mar: [],
    labs: [], imaging: [], micro: [], infusions: [], io: [], glucose: [], weights: [], lines: [], respiratory: [], riskScores: [],
    carePlanProblems: [], teachingTopics: [], carePlans: [], carePlanEvaluations: [], interprofessional: [], teaching: [], handoffs: [], transfusions: [], newbornCare: [],
    checkpoints: []
  };
}

/* ---------- List page ---------- */

// Listed on the EHR's start page: studio scenarios by their own `published`, built-in files unless the author
// hid them (site settings, js/platform.js).
function ehrEntryShown(entry) {
  return entry.source === 'file' ? !accessState.settings.ehrHidden.includes(entry.id) : entry.published;
}

function canToggleEhrEntry(entry) {
  return entry.source === 'file' ? canSaveAccess() : canSaveEhrScenarios();
}

function ehrStatusTag(entry) {
  return ehrEntryShown(entry) ? '<span class="ehrs-tag ok">Shown to students</span>' : '<span class="ehrs-tag warn">Hidden from students</span>';
}

async function renderEhrScenarios() {
  const box = document.getElementById('ehr-content');
  if (!box) return;
  if (!ehrStudio.loaded) {
    box.innerHTML = '<p class="app-card-sub">Loading scenarios…</p>';
    await Promise.all([loadEhrScenarios(), loadAccessSettings()]);
  } else if (!accessState.loaded) {
    await loadAccessSettings();
  }
  const entries = ehrScenarioEntries();
  const reason = ehrReadOnlyReason();
  const drafts = readEhrDrafts();
  const rows = entries.map(e => {
    const s = e.data;
    const tps = (s.timePoints || []).length;
    const cps = (s.checkpoints || []).length;
    const keyCount = ehrKeyEntries(s).length;
    const edited = e.updatedAt ? `edited ${ehrEsc(relativeTime(e.updatedAt))}` : (e.source === 'file' ? 'Built-in file' : '');
    const draftNote = drafts[e.id] ? '<span class="ehrs-tag warn">Unsaved changes in this browser</span>' : '';
    return `<tr>
      <th scope="row"><button type="button" class="ehrs-title-btn" data-ehr-action="edit" data-id="${ehrEsc(e.id)}">${ehrEsc(s.title || e.id)}</button>
        <span class="ehrs-sub">${ehrEsc(s.course || '')}${s.topic ? ` · ${ehrEsc(s.topic)}` : ''}</span>
        <span class="ehrs-sub">${ehrEsc(s.summary || '')}</span></th>
      <td>${tps} time point${tps === 1 ? '' : 's'}<span class="ehrs-sub">${keyCount} answer-key entr${keyCount === 1 ? 'y' : 'ies'} · ${cps} checkpoint${cps === 1 ? '' : 's'}</span></td>
      <td>${accessSwitch('ehr', e.id, ehrEntryShown(e), `Show ${s.title || e.id} to students`, canToggleEhrEntry(e))}</td>
      <td>${ehrStatusTag(e)} ${draftNote}${e.replacesFile ? '<span class="ehrs-sub">Replaces the built-in file</span>' : ''}<span class="ehrs-sub">${edited}</span></td>
      <td class="ehrs-actions">
        <button type="button" class="app-btn small primary" data-ehr-action="edit" data-id="${ehrEsc(e.id)}">Edit</button>
        <button type="button" class="app-btn small" data-ehr-action="share" data-id="${ehrEsc(e.id)}">Share with Students</button>
        <details class="ehrs-more"><summary class="app-btn small" aria-label="More actions for ${ehrEsc(s.title || e.id)}">⋯</summary>
          <div class="ehrs-menu" role="menu">
            <a role="menuitem" href="${ehrEsc(ehrSiteUrl(e.id))}" target="_blank" rel="noopener">Open in the EHR</a>
            <a role="menuitem" href="${ehrEsc(ehrSiteUrl(e.id, '&run=1'))}" target="_blank" rel="noopener">Run with a class</a>
            <button type="button" role="menuitem" data-ehr-action="duplicate" data-id="${ehrEsc(e.id)}">Duplicate</button>
            <button type="button" role="menuitem" data-ehr-action="download" data-id="${ehrEsc(e.id)}">Download JSON</button>
            ${e.source === 'db' ? `<button type="button" role="menuitem" class="danger" data-ehr-action="delete" data-id="${ehrEsc(e.id)}" ${canSaveEhrScenarios() ? '' : 'disabled'}>Delete…</button>` : ''}
          </div></details>
      </td></tr>`;
  }).join('');

  const outdated = entries.map(e => ({ e, old: ehrOutdatedCopy(e) })).filter(x => x.old).map(({ e, old }) => {
    const off = canSaveEhrScenarios() ? '' : 'disabled';
    const act = (action, label) => `<button type="button" class="app-btn small" data-ehr-action="${action}" data-id="${ehrEsc(e.id)}" ${action === 'compare' ? '' : off}>${label}</button>`;
    return `<div class="ehrs-notice" role="note"><strong>${ehrEsc(e.data.title || e.id)}: your studio copy is out of date.</strong>
      It was made from version ${ehrEsc(old.from)} of the built-in scenario, which is now at version ${ehrEsc(old.file.version)}. ${ehrEntryShown(e) ? 'Students still get your copy.' : 'Links and codes still open your copy.'}
      <span class="ehrs-row ehrs-outdated">${act('compare', 'See the differences')}${act('use-built-in', 'Use the built-in version')}${act('keep-copy', 'Keep my copy')}</span></div>`;
  }).join('');

  const courses = Object.keys(CURRICULUM_COURSES).concat(['Others']);
  const copyChoices = entries.map(e => `<option value="${ehrEsc(e.id)}">Copy of “${ehrEsc(e.data.title || e.id)}”</option>`).join('');
  box.innerHTML = `
    ${reason ? `<div class="ehrs-notice" role="note">${ehrEsc(reason)}</div>` : ''}
    ${outdated}
    <div class="ehrs-toolbar">
      <button type="button" class="app-btn primary" data-ehr-action="new">New scenario</button>
      <label class="app-btn" for="ehr-import-input">Import JSON</label>
      <input type="file" id="ehr-import-input" accept=".json,application/json" class="visually-hidden">
      <a class="app-btn" href="${EHR_SITE_DIR}" target="_blank" rel="noopener">Open the EHR site</a>
      <a class="app-btn" href="${EHR_SITE_DIR}?review=1" target="_blank" rel="noopener">Review submissions</a>
    </div>
    ${ehrStudio.creating ? `
    <section class="app-card ehrs-new" aria-labelledby="ehr-new-title">
      <h2 class="app-card-title" id="ehr-new-title">New scenario</h2>
      <form id="ehr-new-form" class="ehrs-form-grid">
        <label class="ehrs-field wide"><span>Title</span><input name="title" required autocomplete="off" placeholder="for example, Heart failure, evening shift"></label>
        <label class="ehrs-field"><span>Course</span><select name="course">${courses.map(c => `<option${c === 'NURS 1021' ? ' selected' : ''}>${ehrEsc(c)}</option>`).join('')}</select></label>
        <label class="ehrs-field"><span>Start from</span><select name="from"><option value="">A blank scenario</option>${copyChoices}</select></label>
        <p class="ehrs-help wide">A copy keeps everything (chart, answer key, checkpoints) so you can change the client and the story. Either way it starts hidden from students and is saved only when you press Save.</p>
        <div class="ehrs-row wide"><button class="app-btn primary">Create</button><button type="button" class="app-btn" data-ehr-action="cancel-new">Cancel</button></div>
      </form>
    </section>` : ''}
    <section class="app-card">
      ${entries.length ? `<table class="ehrs-table">
        <thead><tr><th scope="col">Scenario</th><th scope="col">Content</th><th scope="col">Shown</th><th scope="col">Status</th><th scope="col"><span class="visually-hidden">Actions</span></th></tr></thead>
        <tbody>${rows}</tbody></table>` : '<p class="app-card-sub">No scenarios yet. Start with “New scenario”.</p>'}
    </section>
    <p class="ehrs-help">Students open scenarios at the EHR site (…/ehr/): from its start page (scenarios shown to students), from a link (any scenario, shown or hidden), or with a class code when you run it with a class. Their work stays in their own browser. Built-in files come with the site; “Edit” on one makes a studio copy, which then replaces the file. Whether the list is open at all is set in <button type="button" class="ehrs-link" data-nav-to="access">Student access</button>.</p>`;
  if (ehrStudio.creating) { const t = box.querySelector('#ehr-new-form [name=title]'); if (t) t.focus(); }
}

function closeEhrMenus(except) {
  document.querySelectorAll('#ehr-view details.ehrs-more[open]').forEach(d => { if (d !== except) d.open = false; });
}

// The switch in the list. A built-in file is hidden in the site settings; a studio scenario has its own column.
async function toggleEhrShown(id) {
  const entry = ehrEntryById(id);
  if (!entry || !canToggleEhrEntry(entry)) return;
  const show = !ehrEntryShown(entry);
  let saved;
  if (entry.source === 'file') {
    saved = await saveAccessChange(s => { s.ehrHidden = s.ehrHidden.filter(x => x !== id).concat(show ? [] : [id]); });
  } else {
    const result = await saveEhrScenarioRow({ id, data: entry.data, published: show, rev: entry.rev });
    saved = result.ok;
    if (saved) rememberEhrRow(result.row); else showToast(ehrSaveFailureText(result), 'error');
  }
  if (saved) showToast(show ? 'Shown to students in the list of scenarios.' : 'Hidden from the list of scenarios (codes and links still open it).');
  await renderEhrScenarios();
  const again = document.querySelector(`#ehr-view [data-access="ehr"][data-id="${CSS.escape(id)}"]`);
  if (again) again.focus();
}

async function onEhrListClick(e) {
  const sw = e.target.closest('[data-access="ehr"]');
  if (sw) { sw.disabled = true; toggleEhrShown(sw.dataset.id); return; }
  const btn = e.target.closest('[data-ehr-action]');
  const more = e.target.closest('details.ehrs-more');
  closeEhrMenus(more);
  if (!btn) return;
  const id = btn.dataset.id;
  const action = btn.dataset.ehrAction;
  if (action === 'new') { ehrStudio.creating = true; renderEhrScenarios(); return; }
  if (action === 'cancel-new') { ehrStudio.creating = false; renderEhrScenarios(); return; }
  if (action === 'edit') { openEhrEditor(id); return; }
  const entry = ehrEntryById(id);
  if (!entry) return;
  if (action === 'download') { downloadEhrScenarioJSON(entry.data); return; }
  if (action === 'duplicate') {
    const data = ehrCopy(entry.data);
    data.id = ehrUniqueId(`${entry.id}-copy`);
    data.title = `${entry.data.title || entry.id} (copy)`;
    data.version = 1;
    delete data.builtInVersion;
    startNewEhrScenario(data);
    return;
  }
  if (action === 'share') {
    openShareDialog(null, { title: entry.data.title || id, kind: 'EHR scenario', code: Platform.code('E', id),
      note: `${ehrEntryShown(entry) ? 'Also in the list of scenarios.' : 'Hidden from the list of scenarios. Only students with the code or link can open it.'} Each student moves through the shift at their own pace; to move the class together, use “Run with a class” in the ⋯ menu.` });
    return;
  }
  if (action === 'compare') {
    const old = ehrOutdatedCopy(entry);
    if (old) openCompareDialog(entry.data.title || id, compareHTML(compareScenarios(entry.data, old.file), ['Your studio copy', `Built-in version ${old.file.version}`]),
      'What the built-in scenario has that your copy does not, and the other way round.');
    return;
  }
  if (action === 'use-built-in' || action === 'keep-copy') {
    const old = ehrOutdatedCopy(entry);
    if (!old) return;
    if (action === 'use-built-in' && btn.dataset.confirm !== '1') {
      btn.dataset.confirm = '1';
      btn.textContent = 'Replace my copy: click again (it is downloaded first)';
      return;
    }
    const data = ehrCopy(action === 'use-built-in' ? old.file : entry.data);
    data.builtInVersion = old.file.version || 1;
    if (action === 'use-built-in') {
      if (readEhrDrafts()[id]) { showToast('This scenario has unsaved changes in this browser. Open it and save or discard them first.', 'error'); return; }
      downloadEhrScenarioJSON(entry.data);
      // Students' saved work belongs to a version number: never go back to one the copy has used.
      data.version = Math.max(old.file.version || 1, (entry.data.version || 1) + 1);
    }
    btn.disabled = true;
    const result = await saveEhrScenarioRow({ id, data, published: entry.published, rev: entry.rev });
    if (result.ok) {
      rememberEhrRow(result.row);
      showToast(action === 'use-built-in' ? 'Your copy now matches the built-in scenario. The old copy was downloaded to your computer.' : 'Kept. You will be told again when the built-in scenario changes next.');
    } else {
      showToast(ehrSaveFailureText(result), 'error');
    }
    renderEhrScenarios();
    return;
  }
  if (action === 'delete') {
    if (btn.dataset.confirm !== '1') {
      btn.dataset.confirm = '1';
      btn.textContent = 'Delete: click again (a copy is downloaded first)';
      return;
    }
    downloadEhrScenarioJSON(entry.data);
    const result = await deleteEhrScenarioRow(id);
    if (result.ok) {
      ehrStudio.rows = ehrStudio.rows.filter(r => r.id !== id);
      writeEhrDraft(id, null);
      showToast(entry.replacesFile ? 'Deleted. The built-in file is used again.' : 'Deleted. A copy was downloaded to your computer.');
    } else {
      showToast(ehrSaveFailureText(result), 'error');
    }
    renderEhrScenarios();
  }
}

function startNewEhrScenario(data) {
  ehrStudio.newScenario = { data, published: false };
  ehrStudio.creating = false;
  openEhrEditor(data.id);
}

function onEhrNewSubmit(e) {
  if (e.target.id !== 'ehr-new-form') return;
  e.preventDefault();
  const form = e.target;
  const title = form.title.value.trim();
  if (!title) return;
  const from = form.from.value && ehrEntryById(form.from.value);
  let data;
  if (from) {
    data = ehrCopy(from.data);
    data.title = title;
    data.course = form.course.value;
    data.version = 1;
    delete data.builtInVersion;
  } else {
    data = blankEhrScenario(null, title, form.course.value);
  }
  data.id = ehrUniqueId(title);
  startNewEhrScenario(data);
}

function onEhrImport(e) {
  if (e.target.id !== 'ehr-import-input') return;
  const file = e.target.files && e.target.files[0];
  e.target.value = '';
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    let data;
    try { data = JSON.parse(reader.result); } catch (err) { showToast('This file is not JSON.', 'error'); return; }
    if (data && data.data && ehrLooksLikeScenario(data.data)) data = data.data; // a backup/ehr file
    if (!ehrLooksLikeScenario(data)) { showToast('This file is not an EHR scenario (it needs id, shift, patient and timePoints).', 'error'); return; }
    if (ehrScenarioEntries().some(x => x.id === data.id)) {
      const old = data.id;
      data.id = ehrUniqueId(`${data.id}-imported`);
      showToast(`A scenario with the id “${old}” exists; the import gets the id “${data.id}”.`);
    }
    startNewEhrScenario(data);
  };
  reader.readAsText(file);
}

function initEhrStudioEvents() {
  const view = document.getElementById('ehr-view');
  if (!view) return;
  view.addEventListener('click', onEhrListClick);
  view.addEventListener('submit', onEhrNewSubmit);
  view.addEventListener('change', onEhrImport);
  document.addEventListener('click', e => { if (!e.target.closest('details.ehrs-more')) closeEhrMenus(null); });
  if (typeof initEhrEditorEvents === 'function') initEhrEditorEvents();
}

function openEhrEditor(id) {
  ehrStudio.editId = id;
  switchView('ehredit');
}

/* ---------- Answer key (shared with the editor) ---------- */

// Lists whose entries can be answer-key entries (task: "<time point id>"), as in ehr/js/charting.js
// (KEY_LISTS + FORM_EXT sections); MAR administrations and IV-site checks are nested.
const EHR_KEY_LISTS = ['vitals', 'assessments', 'nursingNotes', 'riskScores', 'io', 'glucose', 'respiratory',
  'carePlans', 'carePlanEvaluations', 'interprofessional', 'teaching', 'handoffs', 'transfusions', 'newbornCare'];

// [{ section, index, sub, subIndex, entry, label }] for every entry with a task.
function ehrKeyEntries(s) {
  const out = [];
  EHR_KEY_LISTS.forEach(section => (s[section] || []).forEach((entry, index) => {
    if (entry && entry.task) out.push({ section, index, entry });
  }));
  (s.mar || []).forEach((row, index) => (row.admin || []).forEach((a, subIndex) => {
    if (a && a.task) out.push({ section: 'mar', index, sub: 'admin', subIndex, entry: a, row });
  }));
  (s.lines || []).forEach((line, index) => (line.checks || []).forEach((c, subIndex) => {
    if (c && c.task) out.push({ section: 'lines', index, sub: 'checks', subIndex, entry: c, row: line });
  }));
  return out;
}
