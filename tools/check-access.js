// Checks what students can see (js/platform.js, js/student-access.js) against a simulated Supabase that
// behaves like the real project after supabase/005_site_settings.sql: anyone reads, only a signed-in admin
// writes, rev + 1 on every update. Nothing leaves the machine.
//
// Usage: serve the repo (python3 -m http.server 8765), then
//   node tools/check-access.js [http://localhost:8765] [http://localhost:8766]
// The second address is optional: a folder holding the published layout (the files of thadaniavinash.github.io,
// with NCLEX_Claude/ and anatomy-physiology-virtual-labs/ in it). With it, the landing page, the code-only
// page, the labs and LabRef are checked too.

const { execSync } = require('child_process');
let playwright;
try { playwright = require('playwright'); } catch {
  playwright = require(execSync('npm root -g').toString().trim() + '/playwright');
}
const BASE = process.argv[2] || 'http://localhost:8765';
const ROOT = process.argv[3] || '';

const item = (id, title, standalone) => ({ id, title, course: 'NURS 1017', unit: 'Unit 1 (Introduction to Pathophysiology)', topic: 'Unit 1 (Introduction to Pathophysiology)',
  disorder: '', description: '', isStandalone: !!standalone,
  screens: [{ step: 1, leftContent: { intro: '', tabs: [] }, question: { type: 'multiple_choice', stem: `Which action is first for ${title}?`, explanation: 'R', options: [{ text: 'A', correct: true }, { text: 'B', correct: false }] } }] });
const LABS = [
  { id: 'chapter-19-lab-01', chapter: 19, short: 'The heart', topic: 'The heart', title: 'ECG Lab', description: 'Original wording.', chips: [], path: 'chapters/chapter-19/lab-01/', image: 'x.jpg', focus: 'center' },
  { id: 'chapter-22-lab-01', chapter: 22, short: 'Lungs', topic: 'Lungs', title: 'Spirometry Lab', description: 'Lungs.', chips: [], path: 'chapters/chapter-22/lab-01/', image: 'x.jpg', focus: 'center' }];

const db = { mode: 'ok', row: null }; // mode: ok | missing | down
let failures = 0;
function check(name, ok, detail) {
  if (!ok) failures++;
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}${ok || !detail ? '' : `  (${detail})`}`);
}

async function simulate(route) {
  const req = route.request();
  const url = new URL(req.url());
  const admin = (req.headers().authorization || '') === 'Bearer admin-token';
  const json = (status, body) => route.fulfill({ status, contentType: 'application/json', body: JSON.stringify(body) });
  if (url.pathname === '/auth/v1/token') return json(200, { access_token: 'admin-token', refresh_token: 'r', expires_in: 3600, user: { email: 'admin@example.com' } });
  if (url.pathname === '/rest/v1/rpc/is_nclex_admin') return json(200, admin);
  if (url.pathname === '/rest/v1/nclex_data') return json(200, [{ key: 'cases', data: [item('case_1', 'Case One')], version: 1 }, { key: 'standalone', data: [item('standalone_1', 'Question One', true)], version: 1 }]);
  if (url.pathname !== '/rest/v1/site_settings') return json(200, []);
  if (db.mode === 'down') return route.abort();
  if (db.mode === 'missing') return json(404, { code: 'PGRST205' });
  if (req.method() === 'GET') return json(200, db.row ? [db.row] : []);
  if (!admin) return req.method() === 'POST' ? json(403, {}) : json(200, []);
  const body = JSON.parse(req.postData());
  if (req.method() === 'POST') {
    if (db.row) return json(409, {});
    db.row = { key: 'platform', value: body.value, rev: 1 };
    return json(201, [db.row]);
  }
  if (!db.row || url.searchParams.get('rev') !== `eq.${db.row.rev}`) return json(200, []);
  db.row = { key: 'platform', value: body.value, rev: db.row.rev + 1 };
  return json(200, [db.row]);
}

const ALL_ON = { apps: ['nclex', 'labs', 'ehr', 'values'].map(id => ({ id, on: true })), labs: {}, ehrHidden: [] };
const settings = change => { db.mode = 'ok'; const v = JSON.parse(JSON.stringify(ALL_ON)); change(v); db.row = { key: 'platform', value: v, rev: (db.row ? db.row.rev : 0) + 1 }; };
const off = (...ids) => v => v.apps.forEach(a => { if (ids.includes(a.id)) a.on = false; });

(async () => {
  const browser = await playwright.chromium.launch();
  const errors = [];
  async function newPage(options) {
    const context = await browser.newContext(options);
    await context.route(/supabase\.co/, simulate);
    await context.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    await context.route(/^https:\/\/thadaniavinash\.github\.io/, r => /labs\.json/.test(r.request().url())
      ? r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify(LABS) }) : r.abort());
    context.setDefaultTimeout(9000);
    const page = await context.newPage();
    page.on('pageerror', e => errors.push(`${page.url()}: ${e.message}`));
    return page;
  }
  const page = await newPage({ viewport: { width: 1400, height: 900 } });
  const ready = () => page.waitForFunction(() => typeof routerStarted !== 'undefined' && routerStarted);

  /* ---------- Rules and codes ---------- */
  await page.goto(`${BASE}/index.html`);
  await ready();
  const rules = await page.evaluate(() => {
    const P = Platform, n = P.normalise;
    const all = caseStudies.concat(standaloneQuestions);
    return {
      sameCodes: all.every(i => itemShortCode(i).slice(2) === P.codeBody(i.id)),
      junk: [null, 3, 'x', [], { apps: 'no', labs: [1], ehrHidden: [2, {}] }, { apps: [{ id: 'evil', on: true }, null, { id: 'labs', on: 'yes' }, { id: 'labs', on: true }] }].map(v => n(v)).every(s => s.apps.length === 4 && s.ehrHidden.length === 0),
      onlyTrue: n({ apps: [{ id: 'labs', on: 'yes' }] }).apps[0].on === false,
      down: P.visibleApps({ status: 'unreachable', settings: n({ apps: [{ id: 'labs', on: true }] }) }).length
    };
  });
  check('codes match js/short-codes.js', rules.sameCodes);
  check('damaged settings are read safely', rules.junk && rules.onlyTrue && rules.down === 0, JSON.stringify(rules));
  const resolved = await page.evaluate(async () => {
    const out = {};
    for (const t of ['C-7KD4M', 'c 7kd4m', 'c7kd4m, Q-22222', '7KD4M', 's 7kd4m', 'L-8T8KX', 'l 8t8kx', 'E-7KD4M', 'V-VXQUT', 'H7KD4M', 'L-22222', 'C-7KD4M L-8T8KX', 'hello', '',
      'https://thadaniavinash.github.io/?code=C-7KD4M&mode=test', 'thadaniavinash.github.io/NCLEX_Claude/?case=case_1', 'https://evil.example/?code=C-7KD4M', 'javascript:alert(1)']) {
      const r = await Platform.resolve(t); out[t] = r.url ? r.url.replace(Platform.HOME, '/') : 'error';
    }
    return out;
  });
  const want = { 'C-7KD4M': '/NCLEX_Claude/?code=C-7KD4M', 'c 7kd4m': '/NCLEX_Claude/?code=C-7KD4M', 'c7kd4m, Q-22222': '/NCLEX_Claude/?code=C-7KD4M,Q-22222', '7KD4M': '/NCLEX_Claude/?code=7KD4M', 's 7kd4m': '/NCLEX_Claude/?code=S-7KD4M',
    'L-8T8KX': '/anatomy-physiology-virtual-labs/chapters/chapter-19/lab-01/', 'l 8t8kx': '/anatomy-physiology-virtual-labs/chapters/chapter-19/lab-01/', 'E-7KD4M': '/NCLEX_Claude/ehr/?code=E-7KD4M',
    'V-VXQUT': '/anatomy-physiology-virtual-labs/lab-values/?code=V-VXQUT', 'H7KD4M': '/NCLEX_Claude/ehr/?class=H7KD4M', 'L-22222': 'error', 'C-7KD4M L-8T8KX': 'error', 'hello': 'error', '': 'error',
    'https://thadaniavinash.github.io/?code=C-7KD4M&mode=test': '/NCLEX_Claude/?code=C-7KD4M&mode=test', 'thadaniavinash.github.io/NCLEX_Claude/?case=case_1': '/NCLEX_Claude/?case=case_1',
    'https://evil.example/?code=C-7KD4M': 'error', 'javascript:alert(1)': 'error' };
  for (const [k, v] of Object.entries(want)) check(`typed “${k}”`, resolved[k] === v, resolved[k]);

  /* ---------- Studio ---------- */
  const signIn = () => page.evaluate(() => { storeAuthSession({ access_token: 'admin-token', refresh_token: 'r', expires_at: Date.now() + 3600e3, email: 'admin@example.com' }); });
  const open = async name => { await page.goto(`${BASE}/index.html?studio&page=${name}`); await ready(); await page.waitForSelector(`#${name}-content > *:not(.app-card-sub)`); };
  const sw = (action, id) => `.view.active [data-access="${action}"][data-id="${id}"]`;
  const saved = async rev => { for (let i = 0; i < 40 && !(db.row && db.row.rev >= rev); i++) await page.waitForTimeout(50); await page.waitForTimeout(80); };

  await open('access');
  check('signed out: switches are read only', await page.isDisabled(sw('app', 'labs')) && /sign in/i.test(await page.textContent('#access-content')));
  await signIn();
  db.mode = 'missing';
  await open('access');
  check('no table yet: says which SQL to run', /005_site_settings\.sql/.test(await page.textContent('#access-content')) && await page.isDisabled(sw('app', 'labs')));
  db.mode = 'ok';
  await open('labs');
  await page.click(sw('lab', 'chapter-22-lab-01'));
  await saved(1);
  check('hiding a lab is saved, and leaves the app switches unset', db.row && db.row.value.labs['chapter-22-lab-01'].hidden === true && !db.row.value.apps, JSON.stringify(db.row));
  await page.click(sw('lab-edit', 'chapter-19-lab-01'));
  await page.fill('#lab-edit-title', 'ECG <b>practice</b>');
  await page.click('#lab-edit-form button:has-text("Save")');
  await saved(2);
  check('a lab title is changed; unchanged wording is not stored', db.row.value.labs['chapter-19-lab-01'].title === 'ECG <b>practice</b>' && !('description' in db.row.value.labs['chapter-19-lab-01']), JSON.stringify(db.row.value.labs));
  check('typed text is shown as text', /ECG <b>practice<\/b>/.test(await page.textContent('#labs-content')));
  await page.click(sw('lab-share', 'chapter-19-lab-01'));
  check('share dialog: lab code and link', await page.textContent('#share-code-value') === 'L-8T8KX' && await page.inputValue('#share-link-link') === 'https://thadaniavinash.github.io/?code=L-8T8KX');
  await page.click('[data-share-qr="link"]');
  await page.waitForSelector('#share-qr-code svg');
  check('share dialog: QR code', true);
  await page.keyboard.press('Escape');

  await open('access');
  await page.click(sw('app', 'ehr'));
  await saved(3);
  check('switching an app on is saved', db.row.value.apps.find(a => a.id === 'ehr').on === true);
  db.row = { ...db.row, rev: db.row.rev + 1, value: { ...db.row.value, ehrHidden: ['saved-elsewhere'] } }; // another open studio
  await page.click(sw('up', 'labs'));
  await saved(5);
  check('order saved, keeping what another open studio saved', db.row.value.apps[0].id === 'labs' && db.row.value.ehrHidden[0] === 'saved-elsewhere', JSON.stringify(db.row.value));
  check('the preview follows', await page.textContent('.access-preview .first') === 'Virtual labs');
  await page.click('[data-access="qr"]');
  await page.waitForSelector('#share-qr-code svg');
  check('an address opens as a QR code, without a code', !(await page.$('.share-code')));
  await page.keyboard.press('Escape');
  await open('ehr');
  await page.click(sw('ehr', 'pneumonia-day-shift'));
  await saved(6);
  check('a built-in EHR scenario can be hidden', db.row.value.ehrHidden.includes('pneumonia-day-shift'));
  await page.click('[data-ehr-action="share"][data-id="pneumonia-day-shift"]');
  const eCode = await page.textContent('#share-code-value');
  check('EHR scenario has a code', /^E-[2-9A-Z]{5}$/.test(eCode), eCode);
  await page.keyboard.press('Escape');
  await open('values');
  check('lab values: finds a test and its code', /V-VXQUT/.test(await page.textContent('#value-results')));
  await page.click(sw('value-share', 'lab-values'));
  check('lab values: the whole list has a code', /^V-/.test(await page.textContent('#share-code-value')));
  await page.keyboard.press('Escape');
  const codes = await page.evaluate(() => {
    const ids = [...new Set(LAB_REFERENCE_RANGES.map(r => r.labref).filter(Boolean)), Platform.VALUES_LIST_ID];
    const e = ehrScenarioEntries().map(x => x.id);
    return [ids, e].every(l => new Set(l.map(Platform.codeBody)).size === l.length);
  });
  check('no two lab values or scenarios share a code', codes);
  await page.goto(`${BASE}/index.html?studio&page=bank`);
  await ready();
  await page.evaluate(() => openShareDialog(caseStudies[0]));
  const caseLink = await page.inputValue('#share-link-test');
  check('a case study is shared through the landing page', /^https:\/\/thadaniavinash\.github\.io\/\?code=C-[2-9A-Z]{5}&mode=test$/.test(caseLink), caseLink);
  const caseCode = await page.textContent('#share-code-value');

  /* ---------- Students: NCLEX practice site and EHR ---------- */
  // The app treats localhost as the author's computer; for a student's view, say it is not.
  const student = await newPage({ viewport: { width: 1300, height: 900 } });
  const notLocal = where => where.route(/js\/(session-builder|data|dashboard|auth|main|state|utils|progress|account|config)\.js/, async r => {
    const res = await r.fetch();
    const body = (await res.text()).replace(/(function (?:isLocalServerHost|isLocalhost)\(\) \{)/, '$1 return false;');
    await r.fulfill({ response: res, body });
  });
  await notLocal(student);
  const nclexOpen = async () => { await student.goto(`${BASE}/index.html?page=practise&t=${Math.random()}`); await student.waitForFunction(() => typeof routerStarted !== 'undefined' && routerStarted && document.querySelector('.view.active')); return student.evaluate(() => document.querySelector('.view.active').id); };
  settings(() => {});
  check('NCLEX prep on: Practise is open', await nclexOpen() === 'student-view');
  settings(off('nclex'));
  check('NCLEX prep off: Practise is closed', await nclexOpen() === 'home-view');
  db.mode = 'down';
  check('database unreachable: Practise is closed', await nclexOpen() === 'home-view');
  settings(off('nclex'));
  await student.goto(`${BASE}/index.html?code=${caseCode}`);
  await student.waitForSelector('#player-view.active');
  check('NCLEX prep off: a code still opens its case study', true);

  const ehrStart = async () => { await student.goto(`${BASE}/ehr/?t=${Math.random()}`); await student.waitForSelector('#join-form'); return student.$$eval('.scenario-card h2', l => l.map(x => x.textContent)); };
  settings(() => {});
  const total = (await ehrStart()).length;
  settings(v => { v.ehrHidden = ['pneumonia-day-shift']; });
  const fewer = await ehrStart();
  check('EHR: a hidden scenario is not listed', total > 1 && fewer.length === total - 1, `${fewer.length} of ${total}`);
  settings(off('ehr'));
  check('EHR off: no list, only the code box', (await ehrStart()).length === 0);
  await student.fill('#join-form [name=code]', eCode);
  await student.click('#join-form button');
  await student.waitForFunction(() => typeof clock !== 'undefined' && clock.scenario);
  check('EHR off: a scenario code still opens it', await student.evaluate(() => clock.scenario.id) === 'pneumonia-day-shift' && /case=pneumonia-day-shift/.test(student.url()));
  db.row = null;
  check('nothing saved yet: the EHR start page stays open', (await ehrStart()).length === total);
  settings(v => { delete v.apps; v.labs = { x: { hidden: true } }; });
  check('only a lab hidden: the EHR start page stays open', (await ehrStart()).length === total);
  const classCodes = await student.evaluate(() => Array.from({ length: 400 }, newClassCode).filter(c => /^[CQSLEV]/.test(c) || c.length !== 6));
  check('class codes never look like item codes', classCodes.length === 0);

  /* ---------- Students: landing page, labs, LabRef ---------- */
  if (ROOT) {
    const tabs = async () => { await student.waitForTimeout(700); return student.$$eval('.tab', l => l.map(t => t.dataset.app + (t.getAttribute('aria-selected') === 'true' ? '*' : ''))); };
    settings(() => {});
    await student.goto(`${ROOT}/`);
    check('landing: every app, NCLEX prep first', (await tabs()).join() === 'nclex*,labs,ehr,values');
    await student.click('#tab-labs');
    check('landing: labs by chapter', (await student.$$('.lab')).length >= 7 && await student.isHidden('#panel-nclex'));
    const broken = await student.$$eval('#panel-labs a', l => l.map(a => a.href));
    for (const u of broken) { const r = await student.request.get(u); if (!r.ok()) check(`landing link ${u}`, false); }
    const pics = await student.$$eval('#panel-labs img', l => Promise.all(l.map(i => {
      i.loading = 'eager';
      return i.complete || new Promise(done => { i.onload = i.onerror = done; setTimeout(done, 8000); });
    })).then(() => l.every(i => i.complete && i.naturalWidth > 0)));
    check('landing: every lab link and picture works', pics);
    await student.reload();
    check('landing: the open tab survives Back and reload', (await tabs()).includes('labs*'));
    settings(v => { off('nclex', 'values')(v); v.apps.reverse(); v.labs['chapter-19-lab-01'] = { hidden: true }; v.labs['chapter-22-lab-01'] = { title: 'Breathing <i>lab</i>' }; });
    await student.goto(`${ROOT}/`);
    check('landing: switched-off apps are gone, the author’s order is kept', (await tabs()).join() === 'ehr*,labs');
    const text = await student.textContent('#panel-labs');
    check('landing: hidden lab left out, new title shown as text', !/ECG Lab/.test(text) && /Breathing <i>lab<\/i>/.test(text));
    check('landing: NCLEX notice only when it is shown', await student.isHidden('#credits [data-for=nclex]'));
    for (const [name, set] of [['all apps off', () => settings(off('nclex', 'labs', 'ehr', 'values'))], ['database unreachable', () => { db.mode = 'down'; }]]) {
      set();
      await student.goto(`${ROOT}/`);
      check(`landing, ${name}: the code box only`, (await tabs()).length === 0 && await student.isVisible('#code') && await student.isHidden('#apps'));
    }
    settings(() => {});
    for (const [short, query, to] of [['/nclex/', '?code=C-7KD4M', '/NCLEX_Claude/'], ['/ehr/', '?class=AB2345', '/NCLEX_Claude/ehr/'],
      ['/labs/', '', '/anatomy-physiology-virtual-labs/labs/'], ['/lab-values/', '?test=potassium-k-blood', '/anatomy-physiology-virtual-labs/lab-values/'], ['/404.html', '', '/404.html']]) {
      const seen = [];
      const note = r => { if (r.isNavigationRequest()) seen.push(r.url().slice(ROOT.length)); };
      student.on('request', note);
      await student.goto(`${ROOT}${short}${query}`, { waitUntil: 'load' });
      await student.waitForTimeout(500);
      student.off('request', note);
      check(`short address ${short}${query} opens the app and keeps the rest`, seen.includes(to + query), seen.join(' '));
    }
    await student.route('**/EHR/*', async r => r.fulfill({ status: 404, contentType: 'text/html', body: await (await student.request.get(`${ROOT}/404.html`)).text() }));
    await student.goto(`${ROOT}/EHR/?class=AB2345`);
    await student.waitForURL(/NCLEX_Claude\/ehr\//);
    check('a short address in capitals opens too', true);
    await student.goto(`${ROOT}/open/`);
    check('code-only page: no menu, no links', (await tabs()).length === 0 && (await student.$$('a')).length === 0);
    await student.fill('#code', 'nope');
    await student.keyboard.press('Enter');
    check('code-only page: a wrong code is explained', await student.isVisible('#code-msg'));

    settings(off('nclex', 'labs', 'ehr', 'values'));
    const go = async (from, code, re) => {
      await student.goto(`${ROOT}${from}`);
      await student.fill('#code', code);
      await student.click('#code-form button');
      await student.waitForURL(re, { timeout: 8000 }).catch(() => {});
      check(`everything off: ${code} typed on ${from} opens`, re.test(student.url()), student.url());
    };
    await go('/open/', 'L-8T8KX', /chapter-19\/lab-01/);
    await go('/', eCode, /ehr\/\?case=pneumonia-day-shift/);
    await go('/', 'V-VXQUT', /lab-values\/\?code=V-VXQUT/);
    check('LabRef opens at that test', /Potassium/.test(await student.textContent('body')) && await student.isVisible('#q'));
    await student.goto(`${ROOT}/?code=${caseCode}&mode=test`);
    await student.waitForSelector('#player-view.active');
    check('a shared exam link opens the case study', /mode=test/.test(student.url()));
    await student.goto(`${ROOT}/?code=L-22222`);
    await student.waitForSelector('#code-msg:not([hidden])');
    check('a shared link with a wrong code is explained', /No lab has the code/.test(await student.textContent('#code-msg')));

    const LAB = `${ROOT}/anatomy-physiology-virtual-labs`;
    await student.goto(`${LAB}/labs/index.html`);
    await student.waitForSelector('#code-input');
    check('labs off: the labs page shows only a code box', (await student.$$('.pl-chapter')).length === 0);
    await student.goto(`${LAB}/lab-values/`);
    await student.waitForSelector('#code-input');
    check('lab values off: LabRef shows only a code box', !(await student.$('#q')));
    for (const q of ['?test=potassium-k-blood', '?q=potassium', `?code=${await student.evaluate(() => Platform.code('V', Platform.VALUES_LIST_ID))}`]) {
      await student.goto(`${LAB}/lab-values/${q}`);
      await student.waitForTimeout(500);
      check(`lab values off: ${q.slice(0, 6)} link still works`, await student.isVisible('#q'));
    }
    settings(off('nclex'));
    await student.goto(`${LAB}/labs/index.html`);
    await student.waitForSelector('.pl-chapter');
    check('labs on: seven labs; the menu lists only switched-on apps', (await student.$$('.pl-lab-name')).length >= 7 && await student.isHidden('[data-app=nclex]') && await student.isVisible('[data-app=ehr]'));
    await student.goto(`${LAB}/`);
    await student.waitForURL(`${ROOT}/**`);
    await student.waitForSelector('#code');
    check('the old labs home page leads to the landing page', new URL(student.url()).pathname === '/');
  }

  /* ---------- One sign-in, and the Apps menu (js/site-bar.js) ---------- */
  settings(off('values', 'ehr'));
  const menuOf = async p => { await p.waitForTimeout(700); return p.$$eval('.sb-menu a span:first-child', l => l.map(x => x.firstChild.textContent)).then(l => l.join()); };
  await student.goto(`${BASE}/index.html?t=menu`);
  check('student: the Apps menu lists the apps switched on, and no studio', await menuOf(student) === 'Home,NCLEX® prep,Virtual labs', await menuOf(student));
  check('student: nothing about a sign-in is stored', await student.evaluate(() => !localStorage.getItem('cjl_author_here') && !sessionStorage.getItem('nclex_admin_session')));
  settings(off('labs', 'values', 'ehr'));
  await student.goto(`${BASE}/index.html?t=menu2`);
  check('student: no menu when there is nothing to choose', await menuOf(student) === '' && !(await student.$('.sb')));

  const studio = await newPage({ viewport: { width: 1300, height: 900 } });
  const ctx = studio.context();
  await notLocal(ctx);
  const tab = async url => { const p = await ctx.newPage(); p.on('pageerror', x => errors.push(`${p.url()}: ${x.message}`)); await p.goto(url); await p.waitForTimeout(900); return p; };
  const waitingTab = await tab(`${BASE}/index.html?studio`);
  check('studio signed out: the sign-in page', await waitingTab.isVisible('#signin-form'));
  await studio.goto(`${BASE}/index.html?studio`);
  await studio.fill('#signin-email', 'admin@example.com');
  await studio.fill('#signin-password', 'secret');
  await studio.click('#signin-form button[type=submit]');
  await studio.waitForSelector('#overview-view.active');
  check('signing in once also signs in the other open tab', await waitingTab.waitForSelector('#overview-view.active').then(() => true, () => false));
  check('studio: the menu lists every app, and marks those switched off', (await studio.$$('.sb-menu a')).length === 6 && (await studio.$$('.sb-off')).length === 3);
  /* The studio's Overview: one card per app; and the grouped menu */
  const card = name => studio.locator(`.overview-app[aria-label="${name}"]`);
  await studio.waitForFunction(() => document.querySelectorAll('.overview-app').length === 4 && !/Counting/.test(document.getElementById('overview-apps').textContent));
  check('Overview: a card per app, with its state and counts', /On for students/.test(await card('NCLEX® prep').textContent()) && /Off for students/.test(await card('Virtual labs').textContent()) && /2 of 2 labs/.test(await card('Virtual labs').textContent()) && /scenarios shown/.test(await card('Simulated EHR').textContent()));
  await card('Virtual labs').getByRole('switch').click();
  await studio.waitForFunction(() => /Saved/.test(document.querySelector('#overview-apps .access-saved').textContent));
  check('Overview: the switch saves, and only that app changes', db.row.value.apps.filter(a => a.on).map(a => a.id).join() === 'nclex,labs' && /On for students/.test(await card('Virtual labs').textContent()));
  await card('Simulated EHR').getByRole('button', { name: 'Share with Students: Simulated EHR' }).click();
  const shared = await studio.textContent('#share-dialog');
  check('Overview: Share gives the public address, and says when the app is off', shared.includes('thadaniavinash.github.io/ehr') && /off for students/.test(shared), shared.slice(0, 200));
  await studio.keyboard.press('Escape');
  check('Overview: Open leads to the app', (await card('Simulated EHR').getByRole('link').getAttribute('href')).endsWith('/ehr/'));
  await card('Simulated EHR').getByRole('button', { name: 'Manage Simulated EHR' }).click();
  check('Overview: the last button opens the app\'s studio page', await studio.isVisible('#ehr-view.active'));
  check('menu: three named groups', (await studio.$$eval('.app-nav-heading', l => l.map(x => x.textContent).join())) === 'Content,Classroom,Students');
  check('menu: EHR submissions opens the review page', await studio.getAttribute('.app-nav-group a', 'href') === 'ehr/?review=1');
  await studio.click('[data-nav=overview]');
  const ehrTab = await tab(`${BASE}/ehr/`);
  check('a new tab of another app is signed in', await ehrTab.evaluate(() => isAdminLoggedIn) && /Back to studio/.test(await ehrTab.textContent('#site-top-actions')));
  check('no tokens outside the tabs', await ehrTab.evaluate(() => !Object.values({ ...localStorage }).some(v => v.includes('admin-token'))));
  const renewed = await studio.evaluate(async () => { authSession.expires_at = Date.now() - 1; return !!(await getAdminAccessToken()); });
  await studio.waitForTimeout(200);
  check('a renewed sign-in reaches the other tabs', renewed && await ehrTab.evaluate(() => authSession.expires_at) === await studio.evaluate(() => authSession.expires_at));
  settings(off('labs', 'values', 'ehr'));
  if (ROOT) {
    const rootStudio = await tab(`${ROOT}/NCLEX_Claude/index.html?studio`);
    await rootStudio.fill('#signin-email', 'admin@example.com');
    await rootStudio.fill('#signin-password', 'secret');
    await rootStudio.click('#signin-form button[type=submit]');
    await rootStudio.waitForSelector('#overview-view.active');
    for (const [path, page] of [['/', 'access'], ['/anatomy-physiology-virtual-labs/labs/index.html', 'labs'], ['/anatomy-physiology-virtual-labs/chapters/chapter-19/lab-01/', 'labs'], ['/anatomy-physiology-virtual-labs/lab-values/', 'values']]) {
      const p = await tab(`${ROOT}${path}`);
      const href = await p.getAttribute('.sb a:has-text("Back to studio")', 'href').catch(() => '');
      check(`author on ${path}: back to the studio's ${page} page`, href && href.endsWith(`?studio&page=${page}`), href);
      if (/labs\/index/.test(path)) check('author: the list of labs shows although it is switched off', (await p.$$('.pl-chapter')).length > 0 && /Only you see this/.test(await p.textContent('main')));
      if (/values/.test(path)) check('author: lab values show although they are switched off', await p.isVisible('#q'));
      await p.close();
    }
    const jump = await tab(`${ROOT}/NCLEX_Claude/ehr/`);
    await jump.click('.sb a:has-text("Back to studio")');
    await jump.waitForSelector('#ehr-view.active');
    check('Back to studio opens the EHR page of the studio, signed in', true);
    await jump.click('[data-student-view]');
    await jump.waitForSelector('#join-form');
    check('View as student goes back to the EHR, still signed in', await jump.evaluate(() => isAdminLoggedIn));
    await jump.close();
    await student.goto(`${ROOT}/anatomy-physiology-virtual-labs/chapters/chapter-19/lab-01/`);
    await student.waitForTimeout(700);
    check('student in a lab: no studio link; the logo leads to the landing page', !/studio/i.test(await student.textContent('.pl-topbar')) && await student.getAttribute('.pl-brand', 'href') === '/');
  }
  await studio.click('#account-btn');
  await studio.click('[data-account-action="signout"]');
  await waitingTab.waitForSelector('#signin-view.active');
  await ehrTab.waitForTimeout(900);
  check('signing out signs out every tab', !(await ehrTab.evaluate(() => isAdminLoggedIn)) && !(await ehrTab.$('.sb a:has-text("Back to studio")')));

  check('no page errors', errors.length === 0, errors.join(' | '));
  await browser.close();
  console.log(failures ? `\n${failures} check(s) failed.` : '\nAll student access checks passed.');
  process.exit(failures ? 1 : 0);
})();
