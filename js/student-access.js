/* Authoring studio: what students can see (js/platform.js explains the settings).

     Student access (./?studio&page=access)   a switch per app, their order, the addresses to give students
     Virtual labs   (./?studio&page=labs)     show or hide each lab, its title and description, share
     Lab values     (./?studio&page=values)   share the whole reference list, or one test

   Every change is saved at once: the newest settings are read, the one change is made to them, and they
   are written back only if nobody saved in between (rev), so two open studios keep each other's changes. */

const accessState = {
  loaded: false,
  loading: null,
  status: null,       // 'saved' | 'defaults' (nothing saved yet) | 'missing' (no table) | 'unreachable'
  settings: Platform.normalise(null),
  rev: null,
  labs: null,         // labs.json, or null when it can't be read
  saving: false,
  message: '',        // the "Saved" / "Not saved" line
  editingLab: null,
  valueSearch: 'Potassium'
};

/* ---------- Database ---------- */

async function readSettingsRow() {
  const token = await getAdminAccessToken();
  const key = token || SUPABASE_ANON_KEY;
  const res = await fetch(`${SUPABASE_URL}/rest/v1/site_settings?key=eq.platform&select=value,rev`, {
    headers: { apikey: SUPABASE_ANON_KEY, Authorization: `Bearer ${key}` }, cache: 'no-store'
  });
  if (res.status === 404) return { status: 'missing', settings: Platform.normalise(null), rev: null };
  if (!res.ok) throw new Error(`settings ${res.status}`);
  const row = (await res.json())[0];
  return row ? { status: 'saved', settings: Platform.normalise(row.value), rev: row.rev }
    : { status: 'defaults', settings: Platform.normalise(null), rev: null };
}

async function loadAccessSettings(force) {
  if (accessState.loaded && !force) return;
  if (accessState.loading) return accessState.loading;
  accessState.loading = (async () => {
    try { Object.assign(accessState, await readSettingsRow()); }
    catch (e) { Object.assign(accessState, { status: 'unreachable', settings: Platform.normalise(null), rev: null }); }
    accessState.loaded = true;
    accessState.loading = null;
  })();
  return accessState.loading;
}

// The list of labs comes from the labs site, so only the pages that show it wait for it.
async function loadAccessLabs() {
  if (!accessState.labs) { try { accessState.labs = await Platform.loadLabs(); } catch (e) { accessState.labs = null; } }
  accessState.labsAsked = true;
}

function canSaveAccess() {
  return isAdminLoggedIn && (accessState.status === 'saved' || accessState.status === 'defaults') && !accessState.saving;
}

function accessReadOnlyReason() {
  if (accessState.status === 'missing') return 'The settings table is not set up yet: run supabase/005_site_settings.sql in the Supabase SQL editor, then reload this page. Until then the switches can’t be saved.';
  if (accessState.status === 'unreachable') return 'The database can’t be reached right now, so nothing can be changed here. While it is unreachable, students see only the code box.';
  if (!isAdminLoggedIn) return 'Read only: sign in as the author to change what students see.';
  return '';
}

// Saves one change. `change(settings)` edits a copy of the newest settings. Returns true when saved.
async function saveAccessChange(change, done) {
  if (!canSaveAccess()) return false;
  accessState.saving = true;
  accessState.message = 'Saving…';
  showAccessMessage();
  let problem = 'the database could not be reached. Try again.';
  try {
    for (let attempt = 0; attempt < 4; attempt++) {
      const latest = await readSettingsRow();
      const settings = JSON.parse(JSON.stringify(latest.settings));
      change(settings);
      const { apps, appsChosen, labs, ehrHidden } = settings;
      const value = Object.assign(appsChosen ? { apps } : {}, { labs, ehrHidden });
      const token = await getAdminAccessToken();
      if (!token) { problem = 'sign in as the author first.'; break; }
      const res = await fetch(`${SUPABASE_URL}/rest/v1/site_settings${latest.rev == null ? '' : `?key=eq.platform&rev=eq.${latest.rev}`}`, {
        method: latest.rev == null ? 'POST' : 'PATCH',
        headers: { apikey: SUPABASE_ANON_KEY, Authorization: `Bearer ${token}`, 'Content-Type': 'application/json', Prefer: 'return=representation' },
        body: JSON.stringify(latest.rev == null ? { key: 'platform', value } : { value })
      });
      if (res.status === 409) continue; // another studio made the first save
      if (res.status === 401 || res.status === 403) { problem = 'this account may not change what students see.'; break; }
      if (!res.ok) break;
      const row = (await res.json())[0];
      if (!row) { problem = 'someone else is saving at the same time, or this account may not change this. Try again.'; continue; }
      Object.assign(accessState, { status: 'saved', settings: Platform.normalise(row.value), rev: row.rev, saving: false, message: done || 'Saved' });
      return true;
    }
  } catch (e) { /* unreachable: said below */ }
  accessState.saving = false;
  accessState.message = '';
  showToast(`Not saved: ${problem}`, 'error');
  return false;
}

function showAccessMessage() {
  document.querySelectorAll('.access-saved').forEach(el => { el.textContent = accessState.message; });
}

/* ---------- Shared pieces ---------- */

function accessSwitch(action, id, on, label, enabled) {
  return `<button type="button" class="access-switch" role="switch" aria-checked="${on}" aria-label="${escapeHTML(label)}" data-access="${action}" data-id="${escapeHTML(id)}" ${enabled ? '' : 'disabled'}><span></span></button>`;
}

function accessNotice() {
  const reason = accessReadOnlyReason();
  return reason ? `<div class="ehrs-notice" role="note">${escapeHTML(reason)}</div>` : '';
}

const accessSavedLine = () => `<p class="access-saved" role="status">${escapeHTML(accessState.message)}</p>`;

function accessLabs() {
  return accessState.labs ? Platform.applyLabSettings(accessState.labs, accessState.settings) : [];
}

// "12 of 13 scenarios shown", per app.
function accessAppNote(id) {
  if (id === 'nclex') return `Practice sessions from the question bank: ${studentCaseStudies().length} case studies, ${studentStandaloneQuestions().length} questions`;
  if (id === 'labs') {
    if (!accessState.labs) return 'The list of labs can’t be read right now';
    const labs = accessLabs();
    return `${labs.filter(l => !l.hidden).length} of ${labs.length} labs shown`;
  }
  if (id === 'ehr') {
    const all = ehrScenarioEntries();
    return `${all.filter(ehrEntryShown).length} of ${all.length} scenarios shown`;
  }
  return 'The whole reference list';
}

/* ---------- Student access ---------- */

async function renderAccessPage() {
  const box = document.getElementById('access-content');
  if (!accessState.loaded || !ehrStudio.loaded || !accessState.labs) {
    box.innerHTML = '<p class="app-card-sub">Loading…</p>';
    await Promise.all([loadAccessSettings(), loadAccessLabs(), loadEhrScenarios()]);
  }
  const apps = accessState.settings.apps;
  const nameOf = id => Platform.APPS.find(a => a.id === id).name;
  const can = canSaveAccess();
  const on = apps.filter(a => a.on);
  box.innerHTML = `
    ${accessNotice()}
    <div class="app-grid-2 wide-left">
      <div class="access-col">
        <section class="app-card" aria-label="Apps">
          ${apps.map((a, i) => `<div class="access-row">
            ${accessSwitch('app', a.id, a.on, `Show ${nameOf(a.id)}`, can)}
            <div class="access-main"><strong>${nameOf(a.id)}</strong><span>${escapeHTML(accessAppNote(a.id))}</span></div>
            <button type="button" class="access-move" data-access="up" data-id="${a.id}" aria-label="Move ${nameOf(a.id)} up" ${can && i ? '' : 'disabled'}>↑</button>
            <button type="button" class="access-move" data-access="down" data-id="${a.id}" aria-label="Move ${nameOf(a.id)} down" ${can && i < apps.length - 1 ? '' : 'disabled'}>↓</button>
          </div>`).join('')}
          ${accessSavedLine()}
        </section>
        <section class="app-card">
          <h2 class="app-card-title">Addresses to give students</h2>
          ${[['Landing page', '', 'The apps you switched on, and the code box'], ['Code-only page', 'open/', 'Only the code box, whatever is switched on'],
            ...apps.map(a => [nameOf(a.id), Platform.SHORT[a.id].slice(Platform.PUBLIC_HOME.length), a.on ? 'Opens this app' : 'Off for students: asks for a code'])].map(([name, path, text]) => `
          <div class="access-row">
            <div class="access-main"><strong>${name}</strong><span>${text}</span><span class="access-address">${escapeHTML((Platform.PUBLIC_HOME + path).replace(/^https:\/\/|\/$/g, ''))}</span></div>
            <button type="button" class="app-btn small" data-access="copy" data-id="${escapeHTML(Platform.PUBLIC_HOME + path)}" aria-label="Copy the address: ${name}">Copy</button>
            <button type="button" class="app-btn small" data-access="qr" data-id="${escapeHTML(Platform.PUBLIC_HOME + path)}" data-name="${name}" aria-label="QR code: ${name}">QR code</button>
          </div>`).join('')}
        </section>
      </div>
      <section aria-labelledby="access-preview-title">
        <h2 class="app-card-title" id="access-preview-title">What students see now</h2>
        <div class="access-preview">
          <strong>${escapeHTML(APP_NAME)}</strong>
          <span class="access-preview-code">Code or link from your instructor<i></i></span>
          ${accessState.status === 'unreachable' ? '<p>Only the code box.</p>' : on.length ? `<div>${on.map((a, i) => `<span class="${i ? '' : 'first'}">${nameOf(a.id)}</span>`).join('')}</div>` : '<p>No app is on, so students see only the code box.</p>'}
        </div>
        <p class="ehrs-help access-preview-help"><a href="${escapeHTML(Platform.PUBLIC_HOME)}" target="_blank" rel="noopener">Open the landing page</a>. A change shows the next time a student opens or reloads a page. Off means hidden, not locked: anyone who already has an address can still open it.</p>
      </section>
    </div>`;
}

async function onAccessClick(e) {
  const btn = e.target.closest('[data-access]');
  if (!btn || btn.disabled) return;
  const { access: action, id } = btn.dataset;
  const again = () => { const b = document.querySelector(`.view.active [data-access="${action}"][data-id="${CSS.escape(id || '')}"]`); if (b && !b.disabled) b.focus(); };

  if (action === 'copy') { copyText(id, btn); return; }
  if (action === 'qr') { openShareDialog(null, { address: id, name: btn.dataset.name }); return; }
  if (action === 'app') {
    await saveAccessChange(s => { s.appsChosen = true; const a = s.apps.find(x => x.id === id); a.on = !(btn.getAttribute('aria-checked') === 'true'); });
    if (currentShellView() === 'overview') drawAppsPanel(); else await renderAccessPage();
    again(); return;
  }
  if (action === 'app-share') { shareApp(id); return; }
  if (action === 'up' || action === 'down') {
    await saveAccessChange(s => {
      s.appsChosen = true;
      const i = s.apps.findIndex(x => x.id === id);
      const j = action === 'up' ? i - 1 : i + 1;
      if (s.apps[j]) [s.apps[i], s.apps[j]] = [s.apps[j], s.apps[i]];
    });
    await renderAccessPage(); again(); return;
  }

  if (action === 'lab') {
    const hide = btn.getAttribute('aria-checked') === 'true';
    await saveAccessChange(s => { s.labs[id] = Object.assign({}, s.labs[id], { hidden: hide }); });
    renderLabsPage(); again(); return;
  }
  if (action === 'lab-edit') { accessState.editingLab = id; accessState.message = ''; renderLabsPage(); document.getElementById('lab-edit-title').focus(); return; }
  if (action === 'lab-cancel') { accessState.editingLab = null; renderLabsPage(); return; }
  if (action === 'lab-share') {
    const lab = accessLabs().find(l => l.id === id);
    openShareDialog(null, { title: lab.title, kind: `Virtual lab, chapter ${lab.chapter}`, code: Platform.code('L', id),
      note: lab.hidden ? 'Hidden from the list of labs. Only students with the code or link can open it.' : 'Also in the list of labs.' });
    return;
  }
  if (action === 'value-share') {
    const all = id === Platform.VALUES_LIST_ID;
    const ref = LAB_REFERENCE_RANGES.find(r => r.labref === id);
    openShareDialog(null, { title: all ? 'Lab values, the whole list' : ref.name, kind: 'Lab values', code: Platform.code('V', id) });
  }
}

// The address of one app, whether or not it is switched on.
function shareApp(id) {
  const name = Platform.APPS.find(a => a.id === id).name;
  const a = accessState.settings.apps.find(x => x.id === id);
  openShareDialog(null, { name, address: Platform.SHORT[id],
    note: a.on ? '' : `${name} is off for students. Until you switch it on, this address asks them for a code from you.` });
}

/* ---------- Virtual labs ---------- */

async function renderLabsPage() {
  const box = document.getElementById('labs-content');
  if (!accessState.loaded || !accessState.labs) { box.innerHTML = '<p class="app-card-sub">Loading…</p>'; await Promise.all([loadAccessSettings(), loadAccessLabs()]); }
  if (!accessState.labs) {
    box.innerHTML = `${accessNotice()}<div class="ehrs-notice" role="note">The list of labs can’t be read from the labs site right now. Check your connection and reload this page.</div>`;
    return;
  }
  const can = canSaveAccess();
  box.innerHTML = `
    ${accessNotice()}
    <section class="app-card">
      <table class="ehrs-table access-labs">
        <thead><tr><th scope="col">Chapter</th><th scope="col">Lab</th><th scope="col">Code</th><th scope="col">Shown</th><th scope="col"><span class="visually-hidden">Actions</span></th></tr></thead>
        <tbody>${accessLabs().map(l => accessState.editingLab === l.id ? labEditRow(l) : `<tr>
          <td>${escapeHTML(String(l.chapter))}</td>
          <th scope="row"><strong>${escapeHTML(l.title)}</strong><span class="ehrs-sub">${escapeHTML(l.description)}</span></th>
          <td class="access-code">${Platform.code('L', l.id)}</td>
          <td>${accessSwitch('lab', l.id, !l.hidden, `Show ${l.title}`, can)}</td>
          <td class="ehrs-actions"><a class="app-btn small" href="${escapeHTML(Platform.LABS_SITE + l.path)}" target="_blank" rel="noopener">Open</a>
            <button type="button" class="app-btn small" data-access="lab-edit" data-id="${escapeHTML(l.id)}" ${can ? '' : 'disabled'}>Edit</button>
            <button type="button" class="app-btn small primary" data-access="lab-share" data-id="${escapeHTML(l.id)}">Share with Students</button></td>
        </tr>`).join('')}</tbody>
      </table>
      ${accessSavedLine()}
    </section>`;
}

function labEditRow(lab) {
  const original = accessState.labs.find(l => l.id === lab.id);
  return `<tr><td>${escapeHTML(String(lab.chapter))}</td><td colspan="4">
    <form id="lab-edit-form" class="access-lab-form" data-id="${escapeHTML(lab.id)}">
      <label class="ehrs-field"><span>Title</span><input id="lab-edit-title" name="title" maxlength="120" value="${escapeHTML(lab.title)}" placeholder="${escapeHTML(original.title)}"></label>
      <label class="ehrs-field"><span>Description</span><textarea name="description" rows="3" maxlength="400" placeholder="${escapeHTML(original.description)}">${escapeHTML(lab.description)}</textarea></label>
      <p class="ehrs-help">Shown in the lists of labs. The lab’s own page keeps its heading. Leave a box empty to go back to the original wording.</p>
      <div class="ehrs-row"><button class="app-btn small primary">Save</button><button type="button" class="app-btn small" data-access="lab-cancel">Cancel</button></div>
    </form></td></tr>`;
}

async function onLabEditSubmit(e) {
  if (e.target.id !== 'lab-edit-form') return;
  e.preventDefault();
  const id = e.target.dataset.id;
  const original = accessState.labs.find(l => l.id === id);
  const typed = { title: e.target.title.value.trim(), description: e.target.description.value.trim() };
  const saved = await saveAccessChange(s => {
    const o = { hidden: !!(s.labs[id] && s.labs[id].hidden) };
    ['title', 'description'].forEach(k => { if (typed[k] && typed[k] !== original[k]) o[k] = typed[k]; });
    s.labs[id] = o;
  });
  if (!saved) return; // the form keeps what was typed
  accessState.editingLab = null;
  renderLabsPage();
}

/* ---------- Lab values ---------- */

function matchingLabValues(text) {
  const words = normalizeLabName(text).split(' ').filter(Boolean);
  const seen = new Set();
  return !words.length ? [] : LAB_REFERENCE_RANGES.filter(r => {
    if (!r.labref || seen.has(r.labref)) return false;
    const hay = [r.name, ...(r.aliases || [])].map(normalizeLabName).join(' ');
    if (!words.every(w => hay.includes(w))) return false;
    seen.add(r.labref);
    return true;
  });
}

function renderValueResults() {
  const found = matchingLabValues(accessState.valueSearch);
  document.getElementById('value-results').innerHTML = found.slice(0, 8).map(r => `<div class="access-row">
      <div class="access-main"><strong>${escapeHTML(r.name)}</strong><span>Code ${Platform.code('V', r.labref)}</span></div>
      <a class="app-btn small" href="${escapeHTML(`${Platform.VALUES}?test=${r.labref}`)}" target="_blank" rel="noopener">Open</a>
      <button type="button" class="app-btn small primary" data-access="value-share" data-id="${escapeHTML(r.labref)}">Share with Students</button>
    </div>`).join('')
    + (found.length > 8 ? `<p class="app-card-sub">And ${found.length - 8} more. Type more of the name.</p>` : '')
    || `<p class="app-card-sub">${accessState.valueSearch.trim() ? 'No test matches.' : 'Type the name of a test.'}</p>`;
}

function renderValuesPage() {
  document.getElementById('values-content').innerHTML = `
    <section class="app-card access-row">
      <div class="access-main"><strong>Whole list</strong><span>Show or hide it on the landing page in <button type="button" class="ehrs-link" data-nav-to="access">Student access</button>.</span></div>
      <a class="app-btn small" href="${escapeHTML(Platform.VALUES)}" target="_blank" rel="noopener">Open</a>
      <button type="button" class="app-btn small primary" data-access="value-share" data-id="${Platform.VALUES_LIST_ID}">Share with Students</button>
    </section>
    <section class="app-card">
      <h2 class="app-card-title">One test</h2>
      <label class="ehrs-field access-search"><span>Find a test</span><input type="search" id="value-search" autocomplete="off" value="${escapeHTML(accessState.valueSearch)}"></label>
      <div id="value-results"></div>
    </section>`;
  renderValueResults();
}

function initStudentAccessEvents() {
  ['overview-view', 'access-view', 'labs-view', 'values-view'].forEach(id => document.getElementById(id).addEventListener('click', onAccessClick));
  document.getElementById('labs-view').addEventListener('submit', onLabEditSubmit);
  document.getElementById('values-view').addEventListener('input', e => {
    if (e.target.id === 'value-search') { accessState.valueSearch = e.target.value; renderValueResults(); }
  });
}
