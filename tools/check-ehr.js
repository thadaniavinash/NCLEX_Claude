#!/usr/bin/env node
/* Checks for the simulated EHR (ehr/). Serve the repo first: python3 -m http.server 8765
   Supabase is never contacted: the class clock is simulated in the browser.
   Run: node tools/check-ehr.js [base URL, default http://localhost:8765] */
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const BASE = (process.argv[2] || 'http://localhost:8765').replace(/\/$/, '');
const ROOT = path.join(__dirname, '..');
const SECTIONS = ['assignment', 'worklist', 'summary', 'bedside', 'provider', 'history', 'nursing', 'vitals', 'orders', 'mar', 'tracking', 'lines', 'data', 'careplan', 'teaching', 'handoff', 'finish', 'debrief', 'systems'];
const { perfectAtTp } = require('./ehr-perfect-student.js');
let failures = 0;
let passes = 0;
function check(ok, label, detail) {
  if (ok) { passes++; return; }
  failures++;
  console.log(`FAIL ${label}${detail ? `: ${detail}` : ''}`);
}

/* ---------- 1. Static checks ---------- */
function tokenBlock(css) {
  const start = css.indexOf(':root');
  const end = css.indexOf('/* ---------- EHR');
  return css.slice(start, end > 0 ? end : undefined);
}
(function staticChecks() {
  const style = fs.readFileSync(path.join(ROOT, 'style.css'), 'utf8');
  const ehr = fs.readFileSync(path.join(ROOT, 'ehr', 'ehr.css'), 'utf8');
  // Every token the EHR declares must have the same value as in style.css (light and dark).
  const decl = text => {
    const out = {};
    let scope = 'light';
    text.split('\n').forEach(line => {
      if (/data-theme="dark"/.test(line)) scope = 'dark';
      else if (/^:root|data-theme="light"/.test(line)) scope = 'light';
      const m = line.match(/^\s*(--[\w-]+)\s*:\s*([^;]+);/);
      if (m) out[`${scope} ${m[1]}`] = m[2].trim();
    });
    return out;
  };
  const a = decl(style), b = decl(tokenBlock(ehr));
  const keys = Object.keys(b);
  check(keys.length > 50, 'ehr.css declares the design tokens', `${keys.length} found`);
  keys.forEach(k => check(a[k] === b[k], `token ${k} matches style.css`, `${b[k]} vs ${a[k]}`));

  // Scenario files: structure and time order.
  const index = JSON.parse(fs.readFileSync(path.join(ROOT, 'ehr', 'scenarios', 'index.json'), 'utf8'));
  const files = index.map(e => `scenarios/${e.file}`);
  check(files.length > 0, 'ehr/scenarios/index.json lists scenarios');
  index.forEach(e => check(JSON.parse(fs.readFileSync(path.join(ROOT, 'ehr', 'scenarios', e.file), 'utf8')).id === e.id, `index entry ${e.id} matches its file's id`));
  files.forEach(f => {
    const s = JSON.parse(fs.readFileSync(path.join(ROOT, 'ehr', f), 'utf8'));
    const label = `scenario ${s.id}`;
    ['id', 'title', 'patient', 'timePoints', 'orders', 'mar', 'vitals'].forEach(k => check(s[k] != null, `${label} has ${k}`));
    const mins = e => e.day * 1440 + Number(e.time.slice(0, 2)) * 60 + Number(e.time.slice(2));
    const tps = s.timePoints.map(mins);
    check(tps.every((m, i) => i === 0 || m > tps[i - 1]), `${label} time points in order`);
    const ids = new Set();
    s.orders.forEach(o => { check(!ids.has(o.id), `${label} order id ${o.id} unique`); ids.add(o.id); });
    s.mar.forEach(r => check(!r.order || ids.has(r.order), `${label} MAR ${r.id} names an order`, r.order));
    const timed = [];
    const walk = (v, where) => {
      if (Array.isArray(v)) v.forEach((x, i) => walk(x, `${where}[${i}]`));
      else if (v && typeof v === 'object') {
        if ('day' in v && 'time' in v) timed.push([where, v]);
        Object.entries(v).forEach(([k, x]) => walk(x, `${where}.${k}`));
      }
    };
    walk(s, label);
    timed.forEach(([where, e]) => check(/^\d{4}$/.test(e.time) && Number(e.time.slice(0, 2)) < 24 && Number(e.time.slice(2)) < 60 && Number.isInteger(e.day), `${where} has a valid day and time`, JSON.stringify({ day: e.day, time: e.time })));
    const json = JSON.stringify(s);
    check(!/\bcues?\b/i.test(json), `${label} avoids the word "cues"`);
    check(!/\b(he|she|his|her|him)\b/i.test(json.replace(/"(?:by|author)":"[^"]*"/g, '')), `${label} avoids he/she for the client`);
  });
})();

/* ---------- 2. In the browser ---------- */
async function newPage(browser, opts = {}) {
  const context = await browser.newContext({ viewport: opts.viewport || { width: 1440, height: 900 }, acceptDownloads: true });
  const page = await context.newPage();
  page.errors = [];
  page.on('pageerror', e => page.errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error' && !/ERR_FAILED|Failed to load resource/.test(m.text())) page.errors.push(m.text()); });
  await page.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
  // Simulated class clock: { CODE: { code, scenario_id, time_point } }
  page.db = {};
  page.requests = [];
  await page.route(/supabase\.co/, async route => {
    const req = route.request();
    const url = new URL(req.url());
    page.requests.push(`${req.method()} ${url.pathname}`);
    if (!url.pathname.endsWith('/ehr_class_sessions')) return route.abort();
    const code = (url.searchParams.get('code') || '').replace(/^eq\./, '');
    const json = (status, body) => route.fulfill({ status, contentType: 'application/json', body: JSON.stringify(body) });
    if (req.method() === 'GET') return json(200, page.db[code] ? [page.db[code]] : []);
    if (req.method() === 'POST') {
      const row = { ...JSON.parse(req.postData()), updated_at: new Date().toISOString() };
      page.db[row.code] = row;
      return json(201, [row]);
    }
    if (req.method() === 'PATCH') {
      if (!page.db[code]) return json(200, []);
      Object.assign(page.db[code], JSON.parse(req.postData()));
      return json(200, [page.db[code]]);
    }
    return route.abort();
  });
  return page;
}
const text = async (page, sel) => (await page.textContent(sel) || '').replace(/\s+/g, ' ').trim();
async function go(page, section) {
  await page.evaluate(s => { location.hash = `#/${s}`; }, section);
  await page.waitForTimeout(80);
}
async function advanceSelf(page) {
  // A time point that waits for the SBAR call: make the call in the chart first.
  await page.evaluate(() => {
    checkpointsAt(clock.tp).forEach(cp => { work.checkpoints[cp.id] = { answers: {}, submitted: {}, scores: {}, done: true }; });
    if (unmetRequirements(clock.tp + 1).some(r => r.type === 'sbar')) saveEntry('sbar', { to: 'Provider', situation: 'Test call.', background: '', assessment: '', recommendation: '' }, { day: clock.scenario.timePoints[clock.tp].day, time: clock.scenario.timePoints[clock.tp].time });
  });
  await page.click('#ehr-clock button:has-text("Go to")');
  await page.click('#ehr-dialog button[value="ok"]');
  await page.waitForTimeout(120);
}

(async () => {
  const browser = await chromium.launch();
  try {
    /* Landing page */
    let page = await newPage(browser);
    await page.goto(`${BASE}/ehr/`);
    await page.waitForSelector('.scenario-card');
    check((await page.$$('.scenario-card')).length >= 1, 'landing lists scenarios');
    check(page.errors.length === 0, 'landing has no errors', page.errors.join(' | '));
    await page.context().close();

    /* Self-paced: every section at every time point; the chart only grows */
    page = await newPage(browser);
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift`);
    await page.waitForSelector('#ehr-clock');
    const scenario = await page.evaluate(() => clock.scenario);
    const seen = {};
    check(await page.$$eval('#ehr-nav .doc-menu [data-chart]', b => b.length) >= 8, 'the + Document menu lists the charting forms');
    for (let tp = 0; tp < scenario.timePoints.length; tp++) {
      check((await text(page, '#ehr-clock')).includes(scenario.timePoints[tp].time), `clock shows ${scenario.timePoints[tp].time}`);
      for (const s of SECTIONS) {
        await go(page, s);
        const t = await text(page, '#ehr-main');
        check(t.length > 100, `${s} at time point ${tp} has content`);
        // The chart only grows. Notes, vital signs and bedside findings never change once shown;
        // in the other sections an entry can change (an order's status, a lab row gains a column)
        // but the number of entries never goes down. The Summary shows only what is new.
        if (s === 'worklist' && tp > 0) check(/Still open from earlier/.test(t) && /Chart a late entry/.test(t), `worklist lists the open tasks of earlier time points at time point ${tp}`);
        if (s === 'summary') check(/Vital signs/.test(t) && /Lab results/.test(t) && /Problems this admission/.test(t), `summary shows the vital signs, lab and problem cards at time point ${tp}`);
        if (tp === 0 && s === 'assignment') check(await page.$('#ehr-main a[href="tutorial/"][target="_blank"]') !== null, 'the Assignment page links to the walkthrough video');
        if (tp === 0 && s === 'vitals') check(/Learning tip/.test(t), 'pages show a learning tip while tips are on');
        if (tp === 0 && s === 'systems') check(/MEDITECH Expanse/.test(t) && /Oracle Health/.test(t), 'the other-systems page lists the other EHRs');
        if (['summary', 'assignment', 'worklist', 'systems'].includes(s)) continue;
        const lines = await page.$$eval('#ehr-main tr, #ehr-main li, #ehr-main .note, #ehr-main .doc-pick', els => els.map(e => e.textContent.replace(/\s+/g, ' ').trim()).filter(Boolean));
        const prev = seen[s];
        if (prev) {
          check(lines.length >= prev.length, `${s}: no entries disappear at time point ${tp}`, `${prev.length} → ${lines.length}`);
          if (['nursing', 'vitals', 'bedside'].includes(s)) {
            const now = new Set(lines);
            const lost = prev.filter(l => !now.has(l));
            check(lost.length === 0, `${s}: entries are unchanged at time point ${tp}`, lost.slice(0, 2).join(' / '));
          }
        }
        seen[s] = lines;
      }
      if (tp < scenario.timePoints.length - 1) await advanceSelf(page);
    }
    check(!(await page.$('#ehr-clock button:has-text("Go to")')), 'no advance button at the last time point');
    // Progress is kept on reload.
    await page.reload();
    await page.waitForSelector('#ehr-clock');
    check((await page.evaluate(() => clock.tp)) === scenario.timePoints.length - 1, 'self-paced progress survives a reload');
    // Start over.
    await go(page, 'assignment');
    await page.click('[data-action="start-over"]');
    const dlg = await page.$('#ehr-dialog[open] button[value="ok"]');
    if (dlg) await dlg.click();
    await page.waitForTimeout(150);
    check((await page.evaluate(() => clock.tp)) === 0, 'start over goes back to the first time point');
    check(page.errors.length === 0, 'self-paced run has no errors', page.errors.join(' | '));
    await page.context().close();

    /* Class-paced: the clock follows the database, never goes back, unlock codes work */
    page = await newPage(browser);
    await page.goto(`${BASE}/ehr/`);
    page.db.K7M2QP = { code: 'K7M2QP', scenario_id: 'pneumonia-day-shift', time_point: 0, updated_at: new Date().toISOString() };
    await page.goto(`${BASE}/ehr/?class=k7m2qp`);
    await page.waitForSelector('#ehr-clock');
    check((await page.evaluate(() => clock.mode)) === 'class', 'class link opens in class-paced mode');
    check(!(await page.$('#ehr-clock button:has-text("Go to")')), 'class-paced students cannot move the clock themselves');
    page.db.K7M2QP.time_point = 2;
    await page.evaluate(() => pollClassClock());
    await page.waitForTimeout(150);
    check((await page.evaluate(() => clock.tp)) === 2, 'class clock moves students forward');
    page.db.K7M2QP.time_point = 1;
    await page.evaluate(() => pollClassClock());
    check((await page.evaluate(() => clock.tp)) === 2, 'class clock never moves students back');
    const code = await page.evaluate(() => classUnlockCode('K7M2QP', 'pneumonia-day-shift', 3));
    await page.click('#ehr-clock [data-clock="code"]');
    await page.fill('#ehr-dialog input[name="code"]', 'XXXX');
    await page.click('#ehr-dialog button[value="ok"]');
    check(await page.$('#ehr-dialog[open]'), 'a wrong unlock code keeps the dialog open');
    await page.fill('#ehr-dialog input[name="code"]', code.toLowerCase());
    await page.click('#ehr-dialog button[value="ok"]');
    await page.waitForTimeout(150);
    check((await page.evaluate(() => clock.tp)) === 3, 'unlock code opens the next time point');
    // Database out of reach: status says so and nothing breaks.
    await page.unroute(/supabase\.co/);
    await page.route(/supabase\.co/, r => r.abort());
    await page.evaluate(() => pollClassClock());
    await page.waitForTimeout(100);
    check((await page.evaluate(() => clock.classStatus)) === 'offline', 'class clock reports offline');
    check(page.errors.length === 0, 'class-paced run has no errors', page.errors.join(' | '));
    await page.context().close();

    /* Instructor page (localhost counts as the author) */
    page = await newPage(browser);
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift&run=1`);
    await page.waitForSelector('[data-run-mode]');
    await page.click('[data-run-mode="self"]');
    const links = await page.$$eval('#app input, #app a', els => els.map(e => e.value || e.href || '').join(' '));
    check(links.includes('?case=pneumonia-day-shift'), 'self-paced panel shows the student link');
    await page.click('[data-run-mode="class"]');
    await page.click('[data-run="create"]');
    await page.waitForSelector('[data-run="advance"]');
    const created = Object.keys(page.db)[0];
    check(/^[2-9A-HJKMNP-Z]{6}$/.test(created || ''), 'class session created with a valid code', created);
    check((await text(page, '#app')).includes(created), 'instructor sees the class code');
    const unlock = await page.evaluate(c => classUnlockCode(c, 'pneumonia-day-shift', 1), created);
    check((await text(page, '#app')).includes(unlock), 'instructor sees the unlock code for the next time point');
    await page.click('[data-run="advance"]');
    await page.waitForTimeout(200);
    check(page.db[created].time_point === 1, 'Move class writes the new time point');
    check(page.errors.length === 0, 'instructor page has no errors', page.errors.join(' | '));
    await page.context().close();

    /* Student charting (Stage 2) */
    page = await newPage(browser);
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift#/summary`);
    await page.waitForSelector('#ehr-clock');
    const openForm = async type => { await page.click(`#ehr-main [data-chart="${type}"]`); await page.waitForSelector('#ehr-dialog[open] form'); };
    const saveForm = async () => { await page.click('#ehr-dialog button[value="ok"]'); await page.waitForTimeout(80); return !(await page.$('#ehr-dialog[open]')); };
    const fill = async values => { for (const [k, v] of Object.entries(values)) await page.fill(`#ehr-dialog [name="${k}"]`, String(v)); };
    const pick = async (name, value) => page.check(`#ehr-dialog input[name="${name}"][value="${value}"]`, { force: true });
    check((await page.evaluate(() => chartScenario().vitals.some(v => v.task))) === false, 'answer-key entries are hidden from the chart');
    check((await page.evaluate(() => tasksAt(0).length)) === 11, 'time point 1 lists 11 tasks', String(await page.evaluate(() => tasksAt(0).map(t => t.type))));
    // Vital signs: validation, then a good entry.
    await openForm('vitals');
    await fill({ t: '38.4', p: '106', rr: '24', sbp: '70', dbp: '118', spo2: '92', pain: '3' });
    check(!(await saveForm()), 'diastolic above systolic is refused');
    await fill({ sbp: '118', dbp: '70', time: '0900' });
    check(!(await saveForm()), 'a time after the chart time is refused');
    await fill({ time: '0800' });
    await page.selectOption('#ehr-dialog [name="o2device"]', 'Nasal cannula');
    await fill({ o2flow: '2' });
    check(await saveForm(), 'vital signs save');
    await go(page, 'vitals');
    const vitRow = await text(page, '#ehr-main tbody tr:last-child');
    check(/0800/.test(vitRow) && /118\/70/.test(vitRow) && /You/.test(vitRow) && /NC 2 L\/min/.test(vitRow), 'the flowsheet shows the student’s vital signs', vitRow);
    check(/1 entry/.test(await text(page, '#ehr-clock')), 'the top bar counts saved entries');
    // Every other kind of entry.
    await go(page, 'summary');
    await openForm('assessment');
    await pick('sys1', 'Crackles'); await pick('sys1', 'Productive cough'); await fill({ sys1c: 'Right lower lobe' });
    await page.click('#ehr-dialog button[value="cancel"]');
    await openForm('assessment');
    check(await page.isChecked('#ehr-dialog input[name="sys1"][value="Crackles"]'), 'an unsaved form comes back as a draft');
    check(await saveForm(), 'assessment saves');
    await openForm('risk-morse');
    for (const [i, j] of [[0, 0], [1, 1], [2, 0], [3, 1], [4, 1], [5, 0]]) await pick(`item${i}`, j);
    check(/Total 45 · High risk/.test(await text(page, '#ehr-dialog [data-out="risk"]')), 'Morse total and band are worked out');
    check(await saveForm(), 'Morse score saves');
    await openForm('risk-braden');
    check(!(await saveForm()), 'an incomplete Braden score is refused');
    for (const [i, j] of [[0, 3], [1, 2], [2, 2], [3, 2], [4, 1], [5, 2]]) await pick(`item${i}`, j);
    check(await saveForm(), 'Braden score saves');
    await openForm('line');
    await pick('findings', 'No erythema'); await pick('findings', 'Flushes easily');
    check(await saveForm(), 'IV site check saves');
    await openForm('io');
    await page.selectOption('#ehr-dialog [name="route"]', 'output|Urine');
    await fill({ amount: '120', note: 'Dark amber', time: '0730' });
    check(await saveForm(), 'urine output saves');
    await openForm('note');
    await pick('format', 'DAR');
    await fill({ focus: 'Breathing', data: 'The client reports feeling worn out.', action: 'Encouraged fluids.', response: 'The client drank 240 mL.' });
    check(await saveForm(), 'focus (DAR) note saves');
    check((await page.evaluate(() => openTasks(0).filter(t => !t.type.startsWith('mar:') && !t.type.startsWith('checkpoint:') && t.type !== 'careplan').length)) === 0, 'all time point 1 tasks are done', JSON.stringify(await page.evaluate(() => openTasks(0))));
    await go(page, 'tracking');
    check(/120/.test(await text(page, '#ehr-main tfoot')), 'student’s urine output counts in the totals');
    await go(page, 'nursing');
    check(/Focus: Breathing/.test(await text(page, '#ehr-main')), 'the note shows in the nursing notes');
    // Saved across a reload.
    await page.reload();
    await page.waitForSelector('#ehr-clock');
    check((await page.evaluate(() => work.entries.length)) === 7, 'charting survives a reload', String(await page.evaluate(() => work.entries.length)));
    // Edit, then mark as entered in error.
    await go(page, 'vitals');
    await page.click('#ehr-main tbody tr:last-child [data-edit]');
    await fill({ p: '108' });
    check(await saveForm(), 'an edit saves');
    check((await page.evaluate(() => work.entries.find(e => e.type === 'vitals').history.length)) === 1, 'an edit keeps the earlier version');
    await page.click('#ehr-main tbody tr:last-child [data-edit]');
    await page.click('#ehr-dialog button[value="error"]');
    await page.waitForTimeout(80);
    check(!/You/.test(await text(page, '#ehr-main tbody')), 'an entry marked in error leaves the flowsheet');
    check((await page.evaluate(() => openTasks(0).filter(t => !t.type.startsWith('mar:') && !t.type.startsWith('checkpoint:') && t.type !== 'careplan').map(t => t.type).join())) === 'vitals', 'its task opens again');
    // Advancing with open tasks warns; a late entry is marked late.
    await page.evaluate(() => { work.checkpoints.cj1 = { answers: {}, submitted: {}, scores: {}, done: true }; saveWork(); });
    await page.click('#ehr-clock button:has-text("Go to")');
    check(/Not charted yet for 0800: Vital signs/.test(await text(page, '#ehr-dialog')), 'moving on lists what is not charted');
    await page.click('#ehr-dialog button[value="ok"]');
    await page.waitForTimeout(100);
    await go(page, 'vitals');
    await openForm('vitals');
    await fill({ t: '38.4', p: '106', time: '0800' });
    check(await saveForm(), 'a late entry saves');
    check(await page.evaluate(() => work.entries.some(e => e.type === 'vitals' && !e.error && e.late)), 'it is marked as a late entry');
    check((await page.evaluate(() => openTasks(0).filter(t => !t.type.startsWith('mar:') && !t.type.startsWith('checkpoint:') && t.type !== 'careplan').length)) === 0, 'a late entry completes the earlier task');
    // Backup: download, start over, restore.
    await go(page, 'assignment');
    const [download] = await Promise.all([page.waitForEvent('download'), page.click('[data-action="backup"]')]);
    const file = await download.path();
    const backup = JSON.parse(fs.readFileSync(file, 'utf8'));
    check(backup.app === 'clinical-judgment-lab-ehr' && backup.entries.length === 8, 'backup file holds the charting', String(backup.entries.length));
    await page.click('[data-action="start-over"]');
    await page.click('#ehr-dialog button[value="ok"]');
    await page.waitForTimeout(100);
    check((await page.evaluate(() => work.entries.length)) === 0, 'start over erases the charting');
    await go(page, 'assignment');
    await page.setInputFiles('input[data-action="restore"]', file);
    await page.waitForSelector('#ehr-dialog[open]');
    await page.click('#ehr-dialog button[value="ok"]');
    await page.waitForTimeout(100);
    check((await page.evaluate(() => work.entries.length)) === 8, 'a backup restores the charting');
    check((await page.evaluate(() => clock.tp)) === 1, 'restoring a self-paced backup restores the time point');
    check(page.errors.length === 0, 'charting has no errors', page.errors.join(' | '));
    await page.context().close();

    /* Orders and MAR in action (Stage 3) */
    page = await newPage(browser);
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift#/mar`);
    await page.waitForSelector('#ehr-clock');
    {
      const openForm = async type => { await page.click(`#ehr-main [data-chart="${type}"]`); await page.waitForSelector('#ehr-dialog[open] form'); };
      const ok = async () => { await page.click('#ehr-dialog button[value="ok"]'); await page.waitForTimeout(80); return !(await page.$('#ehr-dialog[open]')); };
      const fill = async values => { for (const [k, v] of Object.entries(values)) await page.fill(`#ehr-dialog [name="${k}"]`, String(v)); };
      const rights = async () => { for (const n of ['r-id', 'r-allergy', 'r-order']) await page.check(`#ehr-dialog [name="${n}"]`); };
      const alertText = async () => (await page.$('#ehr-dialog .alert-box:not([hidden])')) ? text(page, '#ehr-dialog .alert-box ul') : '';
      check((await page.evaluate(() => chartScenario().mar.some(r => r.admin.some(a => a.task)))) === false, 'medication answer key is hidden');
      // Lisinopril: low BP raises the hold-parameter alert; hold it instead.
      await openForm('mar:m-lisinopril');
      check(!(await ok()), 'giving needs the three rights checks');
      await rights(); await fill({ sbp: '96', dbp: '60' });
      check(!(await ok()) && /Hold parameter/.test(await alertText()), 'SBP below the hold parameter raises an alert');
      await page.check('#ehr-dialog [name="status"][value="Held"]', { force: true });
      check(!(await ok()), 'holding needs a reason');
      await page.selectOption('#ehr-dialog [name="holdReason"]', 'Hold parameter met');
      check(await ok(), 'lisinopril held');
      check(/Held: Hold parameter met/.test(await text(page, '#ehr-main')), 'the MAR shows the hold');
      // Enoxaparin: the site is required.
      await openForm('mar:m-enox');
      await rights();
      check(!(await ok()), 'an injection needs a site');
      await page.selectOption('#ehr-dialog [name="site"]', 'Left abdomen');
      check(await ok(), 'enoxaparin given');
      check((await page.evaluate(() => openTasks(0).filter(t => t.type.startsWith('mar:')).length)) === 0, 'medication tasks are done');
      // Acetaminophen: the fever reason needs a temperature above 38.5; too soon the second time.
      await openForm('mar:m-apap');
      await rights(); await fill({ t: '38.4', pain: '3' });
      await page.selectOption('#ehr-dialog [name="reason"]', 'Temperature above 38.5° C');
      check(!(await ok()) && /temperature above 38.5/.test(await alertText()), 'a PRN reason that does not fit raises an alert');
      await page.selectOption('#ehr-dialog [name="reason"]', 'Mild pain');
      check(await ok(), 'acetaminophen given for pain');
      await openForm('mar:m-apap');
      await rights(); await fill({ t: '38.4', pain: '3' });
      await page.selectOption('#ehr-dialog [name="reason"]', 'Mild pain');
      check(!(await ok()) && /Too soon/.test(await alertText()), 'a second PRN dose too soon raises an alert');
      await page.click('#ehr-dialog button[value="cancel"]');
      // 1100: the 1130 time point opens only after the SBAR call (and the 1100 checkpoint).
      await page.evaluate(() => { work.checkpoints.cj1 = { answers: {}, submitted: {}, scores: {}, done: true }; saveWork(); });
      await page.click('#ehr-clock button:has-text("Go to")');
      await page.click('#ehr-dialog button[value="ok"]');
      await page.waitForTimeout(100);
      await page.evaluate(() => { work.checkpoints.cj2 = { answers: {}, submitted: {}, scores: {}, done: true }; saveWork(); });
      await page.click('#ehr-clock button:has-text("Go to")');
      check(/Before 1130/.test(await text(page, '#ehr-dialog')), '1130 waits for the SBAR call');
      await page.click('#ehr-dialog button[value="ok"]');
      await page.waitForSelector('#ehr-dialog[open] [name="situation"]');
      await fill({ situation: 'BP 94/58 mm Hg and P 118 beats/min.', background: 'Pneumonia, day 1 of antibiotics.', assessment: 'Possible sepsis.', recommendation: 'Please assess the client.' });
      await page.click('#ehr-dialog button[value="ok"]');
      await page.waitForSelector('#ehr-dialog[open] .readback');
      check(/bolus/.test(await text(page, '#ehr-dialog')), 'the provider answers with telephone orders');
      check(!(await ok()), 'every order must be read back');
      for (const el of await page.$$('#ehr-dialog .readback input')) await el.check();
      check(await ok(), 'telephone orders read back');
      check((await page.evaluate(() => work.entries.filter(e => e.type === 'ack' && e.data.readBack).length)) === 5, 'read-back orders are acknowledged');
      await page.click('#ehr-clock button:has-text("Go to")');
      await page.click('#ehr-dialog button[value="ok"]');
      await page.waitForTimeout(100);
      check((await page.evaluate(() => clock.tp)) === 2, 'after the call the chart moves to 1130');
      // Orders to acknowledge at 1130: the two order changes are left.
      check((await page.evaluate(() => ackTargetsAt(2).filter(t => !isAcknowledged(t.key)).length)) === 2, 'two order changes are left to acknowledge');
      await go(page, 'orders');
      await page.click('[data-ack-all]');
      await page.waitForTimeout(80);
      check((await page.evaluate(() => taskDone({ type: 'ack' }, 2))), 'acknowledging completes the task');
      check(/acknowledged/.test(await text(page, '#ehr-main')), 'the Orders page shows the acknowledgement');
      // Insulin: glucose first, then the dose from the scale.
      await go(page, 'vitals');
      await openForm('glucose');
      await fill({ value: '13.6' });
      check(await ok(), 'glucose charted');
      await go(page, 'mar');
      await openForm('mar:m-lispro');
      await rights(); await fill({ glucose: '13.6', units: '4' });
      await page.selectOption('#ehr-dialog [name="site"]', 'Right abdomen');
      check(!(await ok()) && /scale gives 6 units/.test(await alertText()), 'a dose that does not match the scale raises an alert');
      await fill({ units: '6' });
      check(await ok(), 'correction insulin given');
      check((await page.evaluate(() => openTasks(2).filter(t => !t.type.startsWith('checkpoint:')).length)) === 0, 'all 1130 charting tasks are done', JSON.stringify(await page.evaluate(() => openTasks(2))));
      // Lisinopril is on hold now: no dose to give.
      check(/On hold/.test(await text(page, '#ehr-main')), 'the MAR shows lisinopril on hold');
      check(page.errors.length === 0, 'Stage 3 run has no errors', page.errors.join(' | '));
    }
    await page.context().close();

    /* Care plans, teaching and handoff (Stage 4) */
    page = await newPage(browser);
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift#/careplan`);
    await page.waitForSelector('#ehr-clock');
    {
      const openForm = async type => { await page.click(`#ehr-main [data-chart="${type}"]`); await page.waitForSelector('#ehr-dialog[open] form'); };
      const ok = async () => { await page.click('#ehr-dialog button[value="ok"]'); await page.waitForTimeout(80); return !(await page.$('#ehr-dialog[open]')); };
      const fill = async values => { for (const [k, v] of Object.entries(values)) await page.fill(`#ehr-dialog [name="${k}"]`, String(v)); };
      const errorText = async () => text(page, '#ehr-dialog .form-error');
      check(/Acute pain/.test(await text(page, '#ehr-main')), 'the admission care plan is shown');
      check(!/Impaired gas exchange/.test(await text(page, '#ehr-main')), 'the answer-key care plan is hidden');
      await openForm('careplan');
      await fill({ problem: 'Impaired gas exchange', relatedTo: 'Consolidation of the right lower lobe.', evidence: 'SpO₂ 92% on 2 L/min, RR 24 breaths/min, crackles.', goal: 'SpO₂ 92–96% on 2 L/min or less by 1900.', iv0: 'Monitor SpO₂', rt0: 'Detects hypoxemia' });
      check(!(await ok()) && /three interventions/.test(await errorText()), 'a care plan needs three interventions');
      await fill({ iv1: 'Head of the bed 30–45°', iv2: 'Incentive spirometer 10 times an hour', rt2: 'Opens alveoli' });
      check(!(await ok()) && /rationale/.test(await errorText()), 'each intervention needs a rationale');
      await fill({ rt1: 'Improves lung expansion' });
      check(await ok(), 'care plan saved');
      check(/Impaired gas exchange/.test(await text(page, '#ehr-main')) && (await page.evaluate(() => taskDone({ type: 'careplan' }, 0))), 'the care plan is shown and its task is done');
      const planId = await page.evaluate(() => work.entries.find(e => e.type === 'careplan').id);
      await page.click(`#ehr-main [data-chart="cp-eval:${planId}"]`);
      await page.waitForSelector('#ehr-dialog[open] form');
      check((await page.$eval('#ehr-dialog [name="plan"]', el => el.value)) === planId, 'Evaluate opens with that plan chosen');
      check(/Goal: SpO₂ 92–96%/.test(await text(page, '#ehr-dialog')), 'the evaluation shows the goal');
      await page.check('#ehr-dialog [name="status"][value="Partly met"]', { force: true });
      await page.check('#ehr-dialog [name="next"][value="Revise the plan"]', { force: true });
      await fill({ text: 'SpO₂ 95% on 3 L/min.' });
      check(!(await ok()) && /revise/.test(await errorText()), 'revising the plan needs the change');
      await fill({ revision: 'Wean oxygen by 1 L/min while SpO₂ stays above 92%.' });
      check(await ok(), 'evaluation saved');
      check(/Partly met/.test(await text(page, '#ehr-main .care-plan')), 'the goal status is shown on the plan');
      // Interprofessional
      await page.click('[data-care-tab="team"]');
      await openForm('ipcp');
      await page.selectOption('#ehr-dialog [name="discipline"]', 'Diabetes nurse educator');
      await fill({ problem: 'No diabetes teaching in 9 years.', goal: 'Describes sick-day management.', plan: 'Referral for teaching.' });
      check(await ok(), 'interprofessional entry saved');
      check(/Diabetes nurse educator/.test(await text(page, '#ehr-main')), 'the team plan shows the entry');
      // Jump to the end of the shift (self-paced): the 1845 tasks.
      await page.evaluate(() => { saveEntry('sbar', { to: 'Provider', situation: 'Test.', background: '', assessment: '', recommendation: '' }, { day: 2, time: '0800' }); setTimePoint(4); });
      await page.waitForTimeout(150);
      const tp5 = await page.evaluate(() => tasksAt(4).map(t => t.type));
      check(['io', 'mar:m-ceftriaxone', 'cp-eval', 'ipcp', 'teaching', 'handoff'].every(t => tp5.includes(t)), 'the 1845 tasks include the evaluation, team plan, teaching and handoff', tp5.join());
      await go(page, 'careplan');
      check(/Physiotherapy/.test(await text(page, '#ehr-main')) || (await page.click('[data-care-tab="team"]'), /Physiotherapy/.test(await text(page, '#ehr-main'))), 'team entries from the afternoon are shown');
      check((await page.evaluate(() => newItems().some(n => n.section === 'careplan'))), 'new team entries are listed as new');
      // Teaching
      await go(page, 'teaching');
      await openForm('teaching');
      await fill({ topic: 'Incentive spirometer', content: 'Slow deep breath, hold 3 seconds, 10 times an hour.' });
      await page.check('#ehr-dialog [name="learners"][value="Client"]', { force: true });
      check(!(await ok()) && /method/.test(await errorText()), 'teaching needs a method');
      await page.check('#ehr-dialog [name="methods"][value="Return demonstration"]', { force: true });
      check(!(await ok()) && /response/.test(await errorText()), 'teaching needs the learner’s response');
      await page.check('#ehr-dialog [name="response"][value="Return demonstration correct"]', { force: true });
      await fill({ evaluation: 'Reached 1000 mL.', time: '1520' });
      check(await ok(), 'teaching saved');
      check(/Incentive spirometer/.test(await text(page, '#ehr-main')) && (await page.evaluate(() => taskDone({ type: 'teaching' }, 4))), 'the teaching record is shown and its task is done');
      // Handoff: ISBAR (the scenario's format), and I-PASS when a scenario chooses it.
      await go(page, 'handoff');
      check(/report format: ISBAR/.test(await text(page, '#ehr-main')), 'the handoff page names the format');
      await openForm('handoff');
      check(!(await page.$('#ehr-dialog [name="severity"]')) && !!(await page.$('#ehr-dialog [name="identify"]')), 'the ISBAR form has Identify and no illness severity');
      await fill({ identify: 'Student nurse to the evening nurse; R. T., MRN 0048 2916.', situation: 'Pneumonia, sepsis this morning, better now.', background: 'Bolus given; lactate 3.4 → 2.2.' });
      check(!(await ok()) && /assessment, recommendation/.test(await errorText()), 'every ISBAR part is required');
      await fill({ assessment: 'Stable vital signs.', recommendation: 'Azithromycin at 1900\nVital signs at 2030' });
      check(!(await ok()) && /repeated back/.test(await errorText()), 'the handoff needs the read-back');
      await page.check('#ehr-dialog [name="synthesis"]');
      check(await ok(), 'ISBAR handoff saved');
      let ho = await text(page, '#ehr-main');
      check(/ISBAR handoff to the evening nurse/.test(ho) && /Vital signs at 2030/.test(ho) && /Report received at the start of the shift/.test(ho), 'the handoff page shows the report and the one received');
      await page.evaluate(() => { clock.scenario.handoffFormat = 'I-PASS'; renderChart(); });
      await go(page, 'handoff');
      check(/report format: I-PASS/.test(await text(page, '#ehr-main')) && /ISBAR handoff to the evening nurse/.test(await text(page, '#ehr-main')), 'an earlier ISBAR report still shows as ISBAR');
      await openForm('handoff');
      await page.check('#ehr-dialog [name="severity"][value="Watcher"]', { force: true });
      await fill({ summary: 'Pneumonia with sepsis this morning, better now.', actions: 'Azithromycin at 1900\nVital signs at 2030', awareness: 'If SBP below 90, call the provider.' });
      await page.check('#ehr-dialog [name="synthesis"]');
      check(await ok(), 'I-PASS handoff saved');
      ho = await text(page, '#ehr-main');
      check(/I-PASS handoff/.test(ho) && /Watcher/.test(ho), 'the I-PASS report shows its illness severity');
      await page.evaluate(() => { clock.scenario.handoffFormat = 'ISBAR'; work.entries = work.entries.filter((e, i, all) => e.type !== 'handoff' || all.findIndex(x => x.type === 'handoff') === i); saveWork(); renderChart(); });
      // Backup round trip keeps the new entries.
      check((await page.evaluate(() => backupPayload().entries.map(e => e.type).filter(t => ['careplan', 'cp-eval', 'ipcp', 'teaching', 'handoff'].includes(t)).length)) === 5, 'the backup holds the new entries');
      check(page.errors.length === 0, 'Stage 4 run has no errors', page.errors.join(' | '));
    }
    await page.context().close();

    /* Clinical judgment checkpoints (Stage 5) */
    page = await newPage(browser);
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift#/summary`);
    await page.waitForSelector('#ehr-clock');
    {
      const frame = () => page.frames().find(f => f.url().includes('embed=checkpoint'));
      check(/Clinical judgment checkpoint: Start of shift/.test(await text(page, '#ehr-main')), 'the Summary shows the checkpoint');
      check((await page.evaluate(() => tasksAt(0).map(t => t.type))).includes('checkpoint:cj1'), 'the checkpoint is a task');
      await page.click('#ehr-main [data-chart="checkpoint:cj1"]');
      await page.waitForFunction(() => { const f = document.querySelector('#ehr-checkpoint iframe'); return f && f.contentDocument && f.contentDocument.querySelectorAll('.question-card input[type=checkbox]').length > 0; });
      const fr = frame();
      check(/require follow-up/.test(await fr.textContent('#player-question-stem')), 'the player in the panel shows the question');
      const correct = await page.evaluate(() => checkpointById('cj1').questions[0].question.options.map(o => o.correct));
      const boxes = await fr.$$('.question-card input[type=checkbox]');
      for (let i = 0; i < boxes.length; i++) if (correct[i]) await boxes[i].click();
      await page.waitForTimeout(200);
      check((await page.evaluate(() => Object.keys(work.checkpoints.cj1.answers[0] || {}).length)) === correct.filter(Boolean).length, 'answers are saved in the EHR as they are chosen');
      // Closing and reopening keeps the answers.
      await page.click('#ehr-checkpoint [data-cp="close"]');
      await page.click('#ehr-main [data-chart="checkpoint:cj1"]');
      await page.waitForTimeout(400);
      check((await frame().$$eval('.question-card input[type=checkbox]:checked', els => els.length)) === correct.filter(Boolean).length, 'reopening the checkpoint restores the answers');
      await frame().click('#player-submit-btn');
      await page.waitForTimeout(200);
      check(/rationale|Rationale|follow-up/.test(await frame().textContent('#player-feedback-card')), 'practice mode shows the rationale after Submit');
      await frame().click('#player-next-btn');
      await page.waitForTimeout(500);
      check(await page.evaluate(() => checkpointDone('cj1')), 'finishing marks the checkpoint done');
      const sc = await page.evaluate(() => checkpointScore('cj1'));
      check(sc.max > 0 && sc.score === sc.max, 'the answer key scores full marks', JSON.stringify(sc));
      check(/Finished · 6 of 6 points/.test(await text(page, '#ehr-main')), 'the Summary shows the score');
      check(await page.evaluate(() => taskDone({ type: 'checkpoint:cj1' }, 0)), 'the checkpoint task is done');
      check(!(await page.$('#ehr-checkpoint[hidden]')) && /Your answers, with the rationales/.test(await text(page, '#ehr-checkpoint')), 'practice mode shows the answers for review');
      await page.click('#ehr-checkpoint [data-cp="close"]');
      // Every checkpoint question scores full marks with its answer key (scored by the real player).
      await page.evaluate(() => setTimePoint(1));
      await page.waitForTimeout(150);
      const tpWith = { cj2: 1, cj3: 2, cj4: 4 };
      for (const [id, tp] of Object.entries(tpWith)) {
        await page.evaluate(([id, tp]) => { if (clock.tp !== tp) setTimePoint(tp); openCheckpoint(id); }, [id, tp]);
        await page.waitForFunction(id => { const f = document.querySelector('#ehr-checkpoint iframe'); try { const cid = f && f.contentWindow && f.contentWindow.eval('currentCase && currentCase.id'); return !!cid && cid.endsWith(id); } catch (e) { return false; } }, id);
        if (id === 'cj2') {
          // 1100: the chart cannot move on before the checkpoint is finished.
          check((await page.evaluate(() => unmetRequirements(2).map(r => r.type))).includes('checkpoint:cj2'), '1130 waits for the 1100 checkpoint');
        }
        const n = await frame().evaluate(() => {
          currentCase.screens.forEach((s, i) => { playerAnswers[i] = previewAnswerKey(s.question); playerStepIndex = i; handlePlayerSubmit(); });
          loadResultsView();
          return currentCase.screens.length;
        });
        await page.waitForTimeout(300);
        const r = await page.evaluate(id => ({ done: checkpointDone(id), sc: checkpointScore(id) }), id);
        check(r.done && r.sc.score === r.sc.max && r.sc.max > 0, `${id}: ${n} question(s) score full marks with the answer key`, JSON.stringify(r));
        await page.click('#ehr-checkpoint [data-cp="close"]');
        if (id === 'cj2') {
          await page.evaluate(() => saveEntry('sbar', { to: 'Provider', situation: 'x', background: 'x', assessment: 'x', recommendation: 'x' }, { day: 2, time: '1100' }));
          check((await page.evaluate(() => unmetRequirements(2).length)) === 0, 'after the checkpoint and the call, 1130 opens');
        }
      }
      // Exam mode: no feedback, and the finished checkpoint stays closed.
      await page.evaluate(() => { clock.scenario.checkpointMode = 'exam'; delete work.checkpoints.cj4; openCheckpoint('cj4'); });
      await page.waitForTimeout(600);
      check(await frame().evaluate(() => sessionConfig.mode === 'test'), 'exam mode opens the player under exam conditions');
      await frame().evaluate(() => { currentCase.screens.forEach((s, i) => { playerAnswers[i] = previewAnswerKey(s.question); }); loadResultsView(); });
      await page.waitForTimeout(300);
      check(await page.evaluate(() => checkpointDone('cj4')) && /Finished$|Finished /.test(await page.evaluate(() => checkpointStatusText(checkpointById('cj4')))) && !/points/.test(await page.evaluate(() => checkpointStatusText(checkpointById('cj4')))), 'exam mode does not show the score');
      await page.evaluate(() => openCheckpoint('cj4'));
      check(await page.$('#ehr-checkpoint .cp-locked'), 'a finished exam checkpoint cannot be reopened');
      await page.evaluate(() => { clock.scenario.checkpointMode = 'practice'; closeCheckpoint(); });
      check((await page.evaluate(() => backupPayload().checkpoints.cj1.done)) === true, 'the backup holds the checkpoint answers');
      check(page.errors.length === 0, 'Stage 5 run has no errors', page.errors.join(' | '));
    }
    await page.context().close();

    /* Answer key, scoring, submission file, review (Stage 6) */
    {
      page = await newPage(browser);
      await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift#/summary`);
      await page.waitForSelector('#ehr-clock');
      const nTp = await page.evaluate(() => clock.scenario.timePoints.length);
      // Every task has an answer-key entry (or is an acknowledgement or a checkpoint).
      const noKey = await page.evaluate(() => clock.scenario.timePoints.flatMap((tp, i) => tasksAt(i).filter(t => t.type !== 'ack' && !t.type.startsWith('checkpoint:') && !keyEntriesFor(t, i).length).map(t => `${tp.time} ${t.label}`)));
      check(noKey.length === 0, 'every charting task has an answer-key entry', noKey.join(', '));
      // A student who charts exactly the answer key scores full marks.
      for (let i = 0; i < nTp; i++) {
        await page.evaluate(`(${perfectAtTp.toString()})()`);
        const open = await page.evaluate(() => openTasks(clock.tp).map(t => t.label));
        check(open.length === 0, `answer key charted at time point ${i + 1}: no open tasks`, open.join(', '));
        if (i < nTp - 1) await page.evaluate(() => setTimePoint(clock.tp + 1, 'self'));
      }
      const perfect = await page.evaluate(() => { const r = scoreShift(); return { cats: Object.fromEntries(Object.entries(r.cats).map(([k, v]) => [k, v.pct])), counts: r.counts, low: r.all.filter(t => t.earned < t.possible).map(t => t.key) }; });
      ['chart', 'meds', 'plan', 'checkpoint'].forEach(c => check(perfect.cats[c] === 1, `the answer key scores 100% in ${c}`, JSON.stringify(perfect.low)));
      check(perfect.counts.total > 25 && perfect.counts.onTime === perfect.counts.total, 'every task done on time', JSON.stringify(perfect.counts));

      // Checks against the key: a wrong value, a contradicting finding, a late entry, a missing task.
      const imperfect = await page.evaluate(() => {
        const backup = JSON.stringify(work.entries);
        const at = (type, tpIndex) => work.entries.find(e => e.type === type && !e.error && windowOf(minutesOf(e)) === tpIndex);
        const v = at('vitals', 0); v.data = { ...v.data, p: 110 };
        const a = at('assessment', 0); a.data = JSON.parse(JSON.stringify(a.data)); a.data.systems.find(x => x.name === 'Respiratory').findings.push('Unlaboured');
        const io = at('io', 1); io.tp = 2; // charted later, for 1045
        const g = at('glucose', 2); g.error = true; // the glucose task is now missing
        const lis = work.entries.find(e => e.type === 'mar' && e.data.row === 'm-lisinopril'); lis.data = { row: 'm-lisinopril', status: 'Held', for: '0900', reason: 'Client condition: provider to be notified', providerNotified: true, note: '' };
        work.rev++;
        const find = key => scoreShift().all.find(t => t.key === key);
        const r = {
          vit: find('tp1|vitals').items[0].checks.find(c => c.label === 'Pulse').ok,
          vitPct: find('tp1|vitals').earned / find('tp1|vitals').possible,
          avoid: find('tp1|assessment').items[0].checks.some(c => /Unlaboured/.test(c.label) && c.ok === false),
          late: find('tp2|io').status, lateEarned: find('tp2|io').earned, ioPossible: find('tp2|io').possible,
          missing: find('tp3|glucose').status, missingEarned: find('tp3|glucose').earned,
          held: find('tp1|mar:m-lisinopril').earned === find('tp1|mar:m-lisinopril').possible,
          done: taskDone(tasksAt(2).find(t => t.type === 'glucose'), 2)
        };
        work.entries = JSON.parse(backup); work.rev++;
        return r;
      });
      check(imperfect.vit === false && imperfect.vitPct < 1, 'a wrong pulse fails its check', JSON.stringify(imperfect));
      check(imperfect.avoid, 'a finding the bedside does not support costs a point');
      check(imperfect.late === 'late' && imperfect.lateEarned === imperfect.ioPossible - 0.5, 'a late entry is marked late and gets half the charting point', JSON.stringify(imperfect));
      check(imperfect.missing === 'missing' && imperfect.missingEarned === 0 && !imperfect.done, 'a task with no entry scores 0 and stays open');
      check(imperfect.held, 'lisinopril held with the provider told is accepted');
      // A medication task is done by the dose it names, whenever it was charted.
      check(await page.evaluate(() => { const t = tasksAt(0).find(x => x.type === 'mar:m-lisinopril'); return !!t.slot && taskDone(t, 0); }), 'a medication task is done by its due time');

      // Finish the shift: checklist, then the submission file.
      await go(page, 'finish');
      check(/33 of 33 tasks done|(\d+) of \1 tasks done/.test(await text(page, '#ehr-main')), 'the checklist counts every task done');
      check(!(await page.$('#ehr-nav a[href="#/debrief"]')), 'no debrief before the file is made');
      await page.click('#submit-form button[type=submit]');
      check(/Type your name/.test(await text(page, '#submit-form .form-error')), 'the file needs the student’s name');
      await page.fill('#submit-form [name=name]', 'Test Student');
      await page.fill('#submit-form [name=number]', 'A123');
      await page.check('#submit-form [name=own]');
      const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#submit-form button[type=submit]')]);
      const pdfPath = path.join(require('os').tmpdir(), `ehr-check-${process.pid}.pdf`);
      await dl.saveAs(pdfPath);
      const pdfText = fs.readFileSync(pdfPath, 'latin1');
      check(/^%PDF-1\.7/.test(pdfText) && /%%EOF\s*$/.test(pdfText), 'the submission file is a PDF');
      check(/EHR-pneumonia-day-shift-Test-Student-\d{8}-\d{4}\.pdf/.test(dl.suggestedFilename()), 'the file is named after the scenario and the student', dl.suggestedFilename());
      const embedded = await page.evaluate(async b64 => { const bin = atob(b64); const bytes = Uint8Array.from(bin, c => c.charCodeAt(0)); return pdfEmbeddedTexts(bytes.buffer); }, fs.readFileSync(pdfPath).toString('base64'));
      const sub = JSON.parse(embedded[0] || '{}');
      check(sub.kind === 'submission' && sub.student.name === 'Test Student' && sub.entries.length > 30, 'the PDF holds the submission data');
      check(await page.evaluate(d => submissionCheck(d) === d.check, sub), 'the check code matches the data');
      check(await page.$('#ehr-nav a[href="#/debrief"]'), 'the debrief opens after the file is made');
      await go(page, 'debrief');
      check((await page.$$('.rv-task')).length === perfect.counts.total, 'the debrief shows every task');
      check((await page.$$('.ck-no')).length === 0 && (await page.$$('.ck-ok')).length > 50, 'the answer key shows every check as matching');
      // Exam conditions: the debrief does not show the checkpoint answers.
      await page.evaluate(() => { clock.scenario.checkpointMode = 'exam'; renderChart(); });
      check(/Reviewed by your instructor/.test(await text(page, '#ehr-main')) && !(await page.$('.rv-q')), 'exam conditions: no checkpoint answers in the debrief');
      await page.evaluate(() => { clock.scenario.checkpointMode = 'practice'; clock.scenario.debrief = 'never'; renderChart(); });
      check(!(await page.$('#ehr-nav a[href="#/debrief"]')) || /goes over the answer key/.test(await text(page, '#ehr-main')), 'debrief: never hides the debrief');
      await page.evaluate(() => { delete clock.scenario.debrief; });
      // A change after the file was made is pointed out.
      await page.evaluate(() => { saveEntry('note', { format: 'Narrative', title: '', text: 'Later note.' }, { day: 2, time: '1845' }); });
      await go(page, 'finish');
      check(/make a new file/i.test(await text(page, '#ehr-main')), 'the checklist asks for a new file after a change');
      // The PDF restores the work like a backup.
      await page.evaluate(() => { work.entries = []; work.rev++; saveWork(); });
      await go(page, 'assignment');
      await page.setInputFiles('input[data-action="restore"]', pdfPath);
      await page.waitForSelector('#ehr-dialog[open]');
      await page.click('#ehr-dialog button[value="ok"]');
      await page.waitForTimeout(150);
      check((await page.evaluate(() => work.entries.length)) === sub.entries.length, 'a submission PDF restores the work');
      check(page.errors.length === 0, 'Stage 6 student run has no errors', page.errors.join(' | '));

      // The instructor's review page.
      const tampered = path.join(require('os').tmpdir(), `ehr-check-${process.pid}-changed.json`);
      const changed = JSON.parse(JSON.stringify(sub));
      changed.student.name = 'Changed Student';
      changed.entries.find(e => e.type === 'vitals').data.p = 80;
      fs.writeFileSync(tampered, JSON.stringify(changed));
      const rp = await newPage(browser);
      await rp.goto(`${BASE}/ehr/?review=1`);
      await rp.waitForSelector('#review-drop');
      await rp.setInputFiles('input[data-review="files"]', [pdfPath, tampered]);
      await rp.waitForSelector('.review-table');
      const rows = await rp.$$eval('.review-table tbody tr', trs => trs.map(tr => tr.textContent.replace(/\s+/g, ' ').trim()));
      check(rows.length === 2, 'the review page lists both files', rows.join(' / '));
      const mine = rows.find(r => r.startsWith('Test Student')) || '';
      check(/100%\s*$|100%$/.test(mine.replace(/\s*\d+ notes?$/, '')) || / 100% /.test(` ${mine} `), 'the perfect submission scores 100% overall', mine);
      check(/Changed Student/.test(rows.join(' ')) && /note/.test(rows.find(r => /Changed/.test(r)) || ''), 'a changed file is flagged');
      const ti = rows.findIndex(r => r.startsWith('Test Student'));
      await rp.click(`[data-open="${ti}"]`);
      await rp.waitForSelector('.rv-task');
      check((await rp.$$('.rv-rate')).length === 10, 'every written task can be rated', String((await rp.$$('.rv-rate')).length));
      await rp.check('.rv-rate input[value="1"]');
      await rp.waitForTimeout(80);
      check(/50%/.test(await text(rp, '#review-tiles')) && /1 of 10 rated/.test(await text(rp, '#review-tiles')), 'rating a written task updates the scores', await text(rp, '#review-tiles'));
      await rp.fill('[data-note]', 'Good work.');
      await rp.click('[data-review="back"]');
      const [csv] = await Promise.all([rp.waitForEvent('download'), rp.click('[data-review="csv"]')]);
      const csvText = fs.readFileSync(await csv.path(), 'utf8');
      check(/Test Student,A123,/.test(csvText) && /Good work\./.test(csvText) && csvText.split('\r\n').length >= 4, 'the results download as CSV', csvText.slice(0, 200));
      // Ratings come back when the same file is opened again.
      await rp.reload();
      await rp.waitForSelector('#review-drop');
      await rp.setInputFiles('input[data-review="files"]', pdfPath);
      await rp.waitForSelector('.review-table');
      check(/1 of 10 rated/.test(await text(rp, '.review-table')), 'ratings are kept for the same file');
      check(rp.errors.length === 0, 'review page has no errors', rp.errors.join(' | '));
      // Phone width.
      await rp.setViewportSize({ width: 390, height: 844 });
      await rp.click('[data-open="0"]');
      await rp.waitForSelector('.rv-task');
      const wide = await rp.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      check(wide <= 1, 'the review page fits a phone screen', `${wide}px too wide`);
      await rp.context().close();
      fs.unlinkSync(pdfPath); fs.unlinkSync(tampered);
    }
    await page.context().close();

    /* Every scenario: each page draws at each time point, the answer key scores 100%, and every checkpoint
       question scores full marks with its answer key in the real player. */
    for (const entry of JSON.parse(fs.readFileSync(path.join(ROOT, 'ehr', 'scenarios', 'index.json'), 'utf8'))) {
      const id = entry.id;
      page = await newPage(browser);
      await page.goto(`${BASE}/ehr/?case=${id}#/summary`);
      await page.waitForSelector('#ehr-clock');
      const nTp = await page.evaluate(() => clock.scenario.timePoints.length);
      const noKey = await page.evaluate(() => clock.scenario.timePoints.flatMap((tp, i) => tasksAt(i).filter(t => t.type !== 'ack' && !t.type.startsWith('checkpoint:') && !keyEntriesFor(t, i).length).map(t => `${tp.time} ${t.label}`)));
      check(noKey.length === 0, `${id}: every charting task has an answer-key entry`, noKey.join(', '));
      const frame = () => page.frames().find(f => f.url().includes('embed=checkpoint'));
      for (let i = 0; i < nTp; i++) {
        for (const s of SECTIONS) await go(page, s);
        const empty = await page.evaluate(() => !document.querySelector('#ehr-main').textContent.trim());
        check(!empty, `${id}: pages draw at time point ${i + 1}`);
        await go(page, 'summary');
        for (const cp of await page.evaluate(() => checkpointsAt(clock.tp).map(c => c.id))) {
          await page.evaluate(cid => openCheckpoint(cid), cp);
          await page.waitForFunction(cid => { const f = document.querySelector('#ehr-checkpoint iframe'); try { const c = f && f.contentWindow && f.contentWindow.eval('currentCase && currentCase.id'); return !!c && c.endsWith(cid); } catch (e) { return false; } }, cp);
          const n = await frame().evaluate(() => {
            currentCase.screens.forEach((s, k) => { playerAnswers[k] = previewAnswerKey(s.question); playerStepIndex = k; handlePlayerSubmit(); });
            loadResultsView();
            return currentCase.screens.length;
          });
          await page.waitForTimeout(300);
          const r = await page.evaluate(cid => ({ done: checkpointDone(cid), sc: checkpointScore(cid) }), cp);
          check(r.done && r.sc.score === r.sc.max && r.sc.max > 0, `${id} ${cp}: ${n} question(s) score full marks with the answer key`, JSON.stringify(r));
          await page.click('#ehr-checkpoint [data-cp="close"]');
        }
        await page.evaluate(`(${perfectAtTp.toString()})()`);
        const open = await page.evaluate(() => openTasks(clock.tp).map(t => t.label));
        check(open.length === 0, `${id}: answer key charted at time point ${i + 1}: no open tasks`, open.join(', '));
        if (i < nTp - 1) await page.evaluate(() => setTimePoint(clock.tp + 1, 'self'));
      }
      const perfect = await page.evaluate(() => { const r = scoreShift(); return { cats: Object.fromEntries(Object.entries(r.cats).map(([k, v]) => [k, v.pct])), counts: r.counts, low: r.all.filter(t => t.earned < t.possible).map(t => t.key) }; });
      ['chart', 'meds', 'plan', 'checkpoint'].forEach(c => check(perfect.cats[c] === 1, `${id}: the answer key scores 100% in ${c}`, JSON.stringify(perfect.low)));
      check(perfect.counts.onTime === perfect.counts.total, `${id}: every task done on time`, JSON.stringify(perfect.counts));
      check(page.errors.length === 0, `${id}: no page errors`, page.errors.join(' | '));
      await page.context().close();
    }

    /* Phone width: no sideways scrolling */
    page = await newPage(browser, { viewport: { width: 390, height: 844 } });
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift`);
    await page.waitForSelector('#ehr-clock');
    for (const s of SECTIONS) {
      await go(page, s);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      check(wide <= 1, `${s} fits a phone screen`, `${wide}px too wide`);
    }
    await go(page, 'summary');
    await page.click('#ehr-main [data-chart="assessment"]');
    await page.waitForSelector('#ehr-dialog[open]');
    const box = await page.evaluate(() => { const r = document.getElementById('ehr-dialog').getBoundingClientRect(); return r.right <= window.innerWidth + 1 && r.bottom <= window.innerHeight + 1; });
    check(box, 'a charting form fits a phone screen');
    await page.context().close();
  } finally {
    await browser.close();
  }
  console.log(`${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
