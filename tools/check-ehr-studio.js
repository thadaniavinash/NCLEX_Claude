// Checks the studio's EHR scenarios pages (js/ehr-studio.js, js/ehr-scenario-editor.js) and the EHR site's
// loading of studio scenarios (ehr/js/main.js) against a simulated Supabase that behaves like the real
// project after supabase/004_ehr_scenarios.sql: anyone reads, only a signed-in admin writes, rev + 1 on
// every update. Nothing leaves the machine: every Supabase request is answered by the simulation.
//
// Usage: serve the repo (python3 -m http.server 8765), then node tools/check-ehr-studio.js

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
let playwright;
try { playwright = require('playwright'); } catch {
  playwright = require(execSync('npm root -g').toString().trim() + '/playwright');
}
const BASE = process.argv[2] || 'http://localhost:8765';
const ROOT = path.dirname(__dirname);
const PNEUMONIA = JSON.parse(fs.readFileSync(path.join(ROOT, 'ehr/scenarios/pneumonia-day-shift.json'), 'utf8'));

const ACCOUNTS = { 'admin@example.com': { password: 'right-password', token: 'admin-token', admin: true },
                   'student@example.com': { password: 'student-pass', token: 'student-token', admin: false } };

function bankItem(id, title) {
  return { id, title, course: 'NURS 1017', unit: 'Unit 1 (Introduction to Pathophysiology)', topic: 'Unit 1 (Introduction to Pathophysiology)',
    disorder: 'Unit 1 (Introduction to Pathophysiology)', description: '', isStandalone: id.startsWith('s'),
    screens: [{ step: 1, leftContent: { intro: '', tabs: [] },
      question: { type: 'multiple_choice', stem: `Which action is first for ${title}?`, explanation: 'R', options: [{ text: 'A', correct: true }, { text: 'B', correct: false }, { text: 'C', correct: false }, { text: 'D', correct: false }] } }] };
}

const db = { tableExists: true, rows: [], writes: 0 };

async function simulate(route) {
  const req = route.request();
  const url = new URL(req.url());
  const auth = (req.headers()['authorization'] || '').replace('Bearer ', '');
  const account = Object.values(ACCOUNTS).find(a => a.token === auth);
  const json = (status, body) => route.fulfill({ status, contentType: 'application/json', body: JSON.stringify(body) });
  const eq = name => (url.searchParams.get(name) || '').replace(/^eq\./, '');

  if (url.pathname === '/auth/v1/token') {
    const body = JSON.parse(req.postData() || '{}');
    if (url.searchParams.get('grant_type') === 'refresh_token') return json(400, { error: 'invalid' });
    const acct = ACCOUNTS[body.email];
    if (!acct || acct.password !== body.password) return json(400, { error_description: 'Invalid login credentials' });
    return json(200, { access_token: acct.token, refresh_token: 'r', expires_in: 3600, user: { email: body.email } });
  }
  if (url.pathname === '/auth/v1/logout') return route.fulfill({ status: 204, body: '' });
  if (url.pathname === '/rest/v1/rpc/is_nclex_admin') return json(200, !!(account && account.admin));
  if (url.pathname === '/rest/v1/nclex_data') {
    return json(200, [{ key: 'cases', data: [bankItem('c1', 'Case One')], version: 1 }, { key: 'standalone', data: [bankItem('s1', 'Fever question')], version: 1 }]);
  }
  if (url.pathname === '/rest/v1/ehr_class_sessions') return json(200, []);
  if (url.pathname === '/rest/v1/ehr_scenarios') {
    if (!db.tableExists) return json(404, { code: 'PGRST205', message: 'Could not find the table' });
    const id = eq('id');
    const copy = r => JSON.parse(JSON.stringify(r));
    if (req.method() === 'GET') return json(200, db.rows.filter(r => !id || r.id === id).map(copy));
    const admin = account && account.admin;
    const now = new Date().toISOString();
    if (req.method() === 'POST') {
      if (!admin) return json(403, { message: 'new row violates row-level security policy' });
      const body = JSON.parse(req.postData());
      if (db.rows.some(r => r.id === body.id)) return json(409, { code: '23505' });
      const row = { id: body.id, data: body.data, published: !!body.published, rev: 1, updated_at: now };
      db.rows.push(row);
      db.writes++;
      return json(201, [copy(row)]);
    }
    const rev = url.searchParams.get('rev');
    const row = db.rows.find(r => r.id === id && (!rev || r.rev === Number(rev.replace('eq.', ''))));
    if (req.method() === 'PATCH') {
      if (!admin || !row) return json(200, []);
      const body = JSON.parse(req.postData());
      Object.assign(row, body, { rev: row.rev + 1, updated_at: now });
      db.writes++;
      return json(200, [copy(row)]);
    }
    if (req.method() === 'DELETE') {
      if (!admin || !row) return json(200, []);
      db.rows = db.rows.filter(r => r !== row);
      db.writes++;
      return json(200, [copy(row)]);
    }
  }
  return route.abort();
}

(async () => {
  const browser = await playwright.chromium.launch();
  const context = await browser.newContext({ acceptDownloads: true });
  const page = await context.newPage();
  const errors = [];
  let failures = 0;
  const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${detail ? ` - ${detail}` : ''}`); if (!ok) failures++; };
  await context.route(/wgnrcopjkylviiyllsgz\.supabase\.co/, simulate);
  await context.route(/taprukpiubqsckahocaz/, r => { errors.push('contacted the original database'); r.abort(); });
  context.on('page', p => p.on('pageerror', e => errors.push(`${p.url()}: ${e.message}`)));
  page.on('pageerror', e => errors.push(e.message));

  const openList = async () => {
    await page.goto(`${BASE}/index.html?studio&page=ehr&x=${Date.now()}`);
    await page.waitForSelector('#ehr-content .ehrs-toolbar', { timeout: 15000 });
    await page.waitForFunction(() => ehrStudio.loaded);
  };
  const editorData = () => page.evaluate(() => JSON.parse(JSON.stringify(ehrEd.data)));
  const lastToast = () => page.evaluate(() => [...document.querySelectorAll('.toast')].map(t => t.textContent.trim()).pop() || '');
  const tab = async id => { await page.click(`[data-ehr-tab="${id}"]`); await page.waitForTimeout(80); };
  const save = async () => { await page.click('[data-ehr-ed="save"]'); await page.waitForTimeout(300); };

  // 1. Before the SQL is run: the built-in file is listed, saving is off.
  db.tableExists = false;
  await openList();
  let text = await page.textContent('#ehr-content');
  check('table missing: built-in file listed, notice shown', /Pneumonia, day shift/.test(text) && /004_ehr_scenarios\.sql/.test(text), text.slice(0, 120));
  db.tableExists = true;

  // 2. Vocabulary in the scoring editor = the EHR's forms.
  const ehrPage = await context.newPage();
  await ehrPage.goto(`${BASE}/ehr/?case=pneumonia-day-shift`);
  await ehrPage.waitForFunction(() => typeof ASSESSMENT_SYSTEMS !== 'undefined' && typeof DISCIPLINES !== 'undefined');
  const ehrVocab = await ehrPage.evaluate(() => JSON.stringify([ASSESSMENT_SYSTEMS, LINE_FINDINGS, DISCIPLINES, TEACH_LEARNERS, TEACH_METHODS]));
  const studioVocab = await page.evaluate(() => JSON.stringify([EHR_ASSESSMENT_CHIPS, EHR_LINE_FINDINGS, EHR_DISCIPLINES, EHR_TEACH_LEARNERS, EHR_TEACH_METHODS]));
  check('studio finding lists match the EHR forms', ehrVocab === studioVocab);

  // 3. Signed out on the local server: read only.
  await openList();
  await page.click('#ehr-content .app-btn[data-ehr-action="edit"][data-id="pneumonia-day-shift"]');
  await page.waitForSelector('.ehrs-tabs');
  check('editor address names the scenario', /page=ehr&edit=pneumonia-day-shift/.test(page.url()), page.url());
  check('signed out: Save disabled', await page.isDisabled('[data-ehr-ed="save"]'));

  // 4. Opening every tab and the forms changes nothing.
  for (const t of ['client', 'timepoints', 'chart', 'key', 'checkpoints', 'check', 'json', 'settings']) await tab(t);
  await tab('chart');
  const sections = await page.$$eval('[data-ehr-section]', els => els.map(e => e.dataset.ehrSection));
  for (const sec of sections) {
    await page.click(`[data-ehr-section="${sec}"]`);
    const heads = await page.$$('[data-ehr-ed="toggle-entry"]');
    if (heads.length) await heads[0].click();
  }
  check('opening every tab and entry form changes nothing', JSON.stringify(await editorData()) === JSON.stringify(PNEUMONIA));
  const problems = await page.evaluate(() => ehrScenarioProblems(ehrEd.data));
  check('pneumonia scenario: no problems in Check', problems.length === 0, problems.map(p => p.text).join(' | '));

  // 5. Sign in, edit, save (a studio copy of the built-in file).
  await page.click('#account-btn');
  await page.click('#account-menu [data-account-action="signin"]');
  await page.fill('#signin-email', 'admin@example.com');
  await page.fill('#signin-password', 'right-password');
  await page.click('#signin-form button[type="submit"]');
  await page.waitForFunction(() => isAdminLoggedIn);
  await page.goto(`${BASE}/index.html?studio&page=ehr&edit=pneumonia-day-shift`);
  await page.waitForSelector('.ehrs-tabs');
  check('admin: Save enabled', !(await page.isDisabled('[data-ehr-ed="save"]')));
  await page.fill('[data-path=\'["title"]\']', 'Pneumonia, day shift (studio)');
  check('typing marks unsaved changes', /Unsaved|not in the studio/.test(await page.textContent('#ehrs-status')));
  await page.keyboard.press('Control+s');
  await page.waitForTimeout(300);
  check('Ctrl+S saves a studio copy with the same id, shown to students', db.rows.length === 1 && db.rows[0].id === 'pneumonia-day-shift'
    && db.rows[0].data.title === 'Pneumonia, day shift (studio)' && db.rows[0].published === true, JSON.stringify(db.rows.map(r => [r.id, r.rev])));
  check('status says saved', /^Saved/.test(await page.textContent('#ehrs-status')), await page.textContent('#ehrs-status'));

  // 6. The EHR loads the studio version.
  await ehrPage.goto(`${BASE}/ehr/?case=pneumonia-day-shift&x=1`);
  await ehrPage.waitForFunction(() => typeof clock !== 'undefined' && clock.scenario);
  check('EHR opens the studio version', await ehrPage.evaluate(() => clock.scenario.title) === 'Pneumonia, day shift (studio)');
  await ehrPage.goto(`${BASE}/ehr/`);
  await ehrPage.waitForSelector('.scenario-card');
  const pnCards = await ehrPage.$$eval('.scenario-card', els => els.map(e => e.textContent).filter(t => /Pneumonia/.test(t)));
  check('EHR start page lists it once', pnCards.length === 1 && /\(studio\)/.test(pnCards[0]), JSON.stringify(pnCards));

  // 7. Scoring editor: a chip cycles expect → avoid → not scored.
  await tab('key');
  const chip = page.locator('.ehrs-chip[data-item="Restless"]').first();
  await chip.click();
  let sc = (await editorData()).assessments.find(a => a.task === 'tp1').scoring;
  const afterOne = sc.expect.Neurological.includes('Restless');
  await page.locator('.ehrs-chip[data-item="Restless"]').first().click();
  sc = (await editorData()).assessments.find(a => a.task === 'tp1').scoring;
  const afterTwo = sc.avoid.Neurological.includes('Restless') && !sc.expect.Neurological.includes('Restless');
  await page.locator('.ehrs-chip[data-item="Restless"]').first().click();
  sc = (await editorData()).assessments.find(a => a.task === 'tp1').scoring;
  check('assessment chip: expect → avoid → not scored', afterOne && afterTwo && !sc.avoid.Neurological.includes('Restless') && !sc.expect.Neurological.includes('Restless'));
  check('after the cycle the scenario equals the saved one again', JSON.stringify(await editorData()) === JSON.stringify(db.rows[0].data));

  // 8. Unsaved edits survive a reload (kept in this browser).
  await tab('settings');
  await page.fill('[data-path=\'["topic"]\']', 'Draft topic');
  await page.waitForTimeout(400);
  await page.reload();
  await page.waitForSelector('.ehrs-tabs');
  check('reload offers the unsaved changes', await page.isVisible('[data-ehr-ed="restore-draft"]'));
  await page.click('[data-ehr-ed="restore-draft"]');
  check('restored', (await editorData()).topic === 'Draft topic');

  // 9. Someone else saves in the meantime: conflict, then "Save mine anyway".
  db.rows[0].data = { ...db.rows[0].data, summary: 'Changed elsewhere' };
  db.rows[0].rev += 1;
  await save();
  check('conflict detected, nothing overwritten', await page.isVisible('[data-ehr-ed="conflict-overwrite"]') && db.rows[0].data.summary === 'Changed elsewhere');
  await page.click('[data-ehr-ed="conflict-overwrite"]');
  await page.waitForTimeout(300);
  check('"Save mine anyway" saves', db.rows[0].data.topic === 'Draft topic' && !(await page.isVisible('[data-ehr-ed="conflict-overwrite"]')));

  // 10. Changing a time point's time raises the version on save.
  await tab('timepoints');
  const before = (await editorData()).version;
  await page.fill('[data-path=\'["timePoints",1,"time"]\']', '1105');
  await save();
  check('new timeline: version raised', db.rows[0].data.version === before + 1, `${before} → ${db.rows[0].data.version}`);
  await page.fill('[data-path=\'["timePoints",1,"time"]\']', '1100');
  await save();

  // 11. An error blocks saving and opens Check.
  await tab('settings');
  await page.fill('[data-path=\'["title"]\']', '');
  const writes = db.writes;
  await save();
  check('missing title: not saved, Check tab opened', db.writes === writes && await page.getAttribute('[data-ehr-tab="check"]', 'aria-selected') === 'true');
  await tab('settings');
  await page.fill('[data-path=\'["title"]\']', 'Pneumonia, day shift (studio)');
  await save();

  // 12. A new blank scenario: create, add a checkpoint question from the bank, save, open in the EHR.
  await page.goto(`${BASE}/index.html?studio&page=ehr`);
  await page.waitForSelector('#ehr-content .ehrs-table');
  await page.click('[data-ehr-action="new"]');
  await page.fill('#ehr-new-form [name=title]', 'Heart failure, evening');
  await page.click('#ehr-new-form button.primary');
  await page.waitForSelector('.ehrs-tabs');
  check('new scenario gets an id from its title', (await editorData()).id === 'heart-failure-evening');
  await tab('client');
  await page.fill('[data-path=\'["patient","initials"]\']', 'A. B.');
  await page.fill('[data-path=\'["patient","age"]\']', '74');
  await tab('chart');
  await page.click('[data-ehr-section="vitals"]');
  await page.click('[data-ehr-ed="add-entry"][data-key-entry="1"]');
  for (const [k, v] of [['t', '37.9'], ['p', '104'], ['rr', '24'], ['sbp', '150'], ['dbp', '92'], ['spo2', '90'], ['pain', '0']]) await page.fill(`[data-path='["vitals",0,"${k}"]']`, v);
  await tab('checkpoints');
  await page.click('[data-ehr-ed="add-checkpoint"]');
  await page.click('[data-ehr-ed="bank-pick"]');
  await page.fill('#ehrs-bank-search', 'fever');
  await page.click('[data-ehr-ed="bank-copy"]');
  const fresh = await editorData();
  check('vital signs key entry and copied question', fresh.vitals[0].task === 'tp1' && fresh.vitals[0].p === 104 && fresh.checkpoints[0].questions.length === 1
    && fresh.checkpoints[0].questions[0].question.stem.includes('Fever question'));
  await save();
  const row = db.rows.find(r => r.id === 'heart-failure-evening');
  check('new scenario saved, hidden from students', !!row && row.published === false, await lastToast());
  await ehrPage.goto(`${BASE}/ehr/?case=heart-failure-evening`);
  await ehrPage.waitForFunction(() => typeof clock !== 'undefined' && clock.scenario);
  for (const sec of ['assignment', 'summary', 'bedside', 'provider', 'nursing', 'vitals', 'orders', 'mar', 'tracking', 'data', 'careplan', 'teaching', 'handoff', 'finish']) {
    await ehrPage.evaluate(s => { window.location.hash = `#/${s}`; }, sec);
    await ehrPage.waitForTimeout(60);
  }
  check('the new scenario opens in the EHR (every page)', !errors.some(e => /heart-failure/.test(e)), errors.filter(e => /heart-failure/.test(e)).join(' | '));
  await ehrPage.goto(`${BASE}/ehr/?x=2`);
  await ehrPage.waitForSelector('.scenario-card');
  check('hidden scenario: on the start page only for the author (localhost)', /Hidden from students/.test(await ehrPage.textContent('#ehr-main')));

  // 13. Preview of unsaved changes.
  await page.goto(`${BASE}/index.html?studio&page=ehr&edit=heart-failure-evening`);
  await page.waitForSelector('.ehrs-tabs');
  await page.fill('[data-path=\'["title"]\']', 'Heart failure, evening (unsaved)');
  const [preview] = await Promise.all([context.waitForEvent('page'), page.click('[data-ehr-ed="preview"]')]);
  await preview.waitForFunction(() => typeof clock !== 'undefined' && clock.scenario);
  check('Preview opens the unsaved version', await preview.evaluate(() => clock.scenario.title) === 'Heart failure, evening (unsaved)');
  await preview.close();
  await page.click('[data-ehr-ed="discard"]').catch(() => {});

  // 14. Delete (two clicks; a copy is downloaded first).
  await page.goto(`${BASE}/index.html?studio&page=ehr`);
  await page.waitForSelector('#ehr-content .ehrs-table');
  const del = '[data-ehr-action="delete"][data-id="heart-failure-evening"]';
  await page.click(`details.ehrs-more:has(${del}) > summary`);
  await page.click(del);
  check('first click only asks', db.rows.some(r => r.id === 'heart-failure-evening'));
  const [download] = await Promise.all([page.waitForEvent('download'), page.click(del)]);
  await page.waitForTimeout(300);
  check('second click: copy downloaded, row deleted', /heart-failure-evening/.test(download.suggestedFilename()) && !db.rows.some(r => r.id === 'heart-failure-evening'));

  // 14b. A studio copy older than the built-in scenario: notice, comparison, keep, replace.
  const pn = db.rows.find(r => r.id === 'pneumonia-day-shift');
  check('a studio copy remembers the built-in version it came from', pn.data.builtInVersion === PNEUMONIA.version, String(pn.data.builtInVersion));
  await openList();
  check('up-to-date copy: no notice', !(await page.isVisible('[data-ehr-action="use-built-in"]')));
  pn.data.builtInVersion = PNEUMONIA.version - 1;
  pn.rev += 1;
  await openList();
  check('older copy: notice shown', /studio copy is out of date/.test(await page.textContent('#ehr-content')));
  await page.click('[data-ehr-action="compare"]');
  const diff = await page.textContent('#compare-dialog');
  check('the comparison shows the changed title and topic', /\(studio\)/.test(diff) && /Draft topic/.test(diff) && !/builtInVersion/.test(diff));
  await page.click('[data-compare-close]');
  await page.click('[data-ehr-action="keep-copy"]');
  await page.waitForTimeout(300);
  check('"Keep my copy": content kept, notice gone', /\(studio\)/.test(pn.data.title) && pn.data.builtInVersion === PNEUMONIA.version && !(await page.isVisible('[data-ehr-action="keep-copy"]')));
  pn.data.builtInVersion = PNEUMONIA.version - 1;
  pn.rev += 1;
  const usedVersion = pn.data.version;
  await openList();
  await page.click('[data-ehr-action="use-built-in"]');
  check('"Use the built-in version": first click only asks', /\(studio\)/.test(pn.data.title));
  const [oldCopy] = await Promise.all([page.waitForEvent('download'), page.click('[data-ehr-action="use-built-in"]')]);
  await page.waitForTimeout(300);
  check('second click: old copy downloaded, built-in content saved with a higher version', /pneumonia/.test(oldCopy.suggestedFilename())
    && JSON.stringify({ ...pn.data, version: 0, builtInVersion: 0 }) === JSON.stringify({ ...PNEUMONIA, version: 0, builtInVersion: 0 })
    && pn.data.version === usedVersion + 1 && !(await page.isVisible('[data-ehr-action="use-built-in"]')));

  // 15. A non-admin token cannot write.
  const res = await page.evaluate(async () => {
    storeAuthSession({ access_token: 'student-token', refresh_token: 'r', expires_at: Date.now() + 3600e3 });
    return saveEhrScenarioRow({ id: 'pneumonia-day-shift', data: ehrStudio.rows[0].data, published: true, rev: ehrStudio.rows[0].rev });
  });
  check('non-admin: save refused', !res.ok && res.reason === 'denied', JSON.stringify(res));

  check('no page errors', errors.length === 0, errors.join(' | '));
  await browser.close();
  console.log(failures ? `\n${failures} check(s) failed.` : '\nAll EHR studio checks passed.');
  process.exit(failures ? 1 : 0);
})();
