#!/usr/bin/env node
/* Checks for the simulated EHR (ehr/). Serve the repo first: python3 -m http.server 8765
   Supabase is never contacted: the class clock is simulated in the browser.
   Run: node tools/check-ehr.js [base URL, default http://localhost:8765] */
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const BASE = (process.argv[2] || 'http://localhost:8765').replace(/\/$/, '');
const ROOT = path.join(__dirname, '..');
const SECTIONS = ['assignment', 'summary', 'bedside', 'provider', 'nursing', 'vitals', 'orders', 'mar', 'tracking', 'data'];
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
  const config = fs.readFileSync(path.join(ROOT, 'ehr', 'js', 'config.js'), 'utf8');
  const files = [...config.matchAll(/file:\s*'([^']+)'/g)].map(m => m[1]);
  check(files.length > 0, 'config lists scenarios');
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
  const context = await browser.newContext({ viewport: opts.viewport || { width: 1440, height: 900 } });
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
    for (let tp = 0; tp < scenario.timePoints.length; tp++) {
      check((await text(page, '#ehr-clock')).includes(scenario.timePoints[tp].time), `clock shows ${scenario.timePoints[tp].time}`);
      for (const s of SECTIONS) {
        await go(page, s);
        const t = await text(page, '#ehr-main');
        check(t.length > 100, `${s} at time point ${tp} has content`);
        // The chart only grows. Notes, vital signs and bedside findings never change once shown;
        // in the other sections an entry can change (an order's status, a lab row gains a column)
        // but the number of entries never goes down. The Summary shows only what is new.
        if (['summary', 'assignment'].includes(s)) continue;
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

    /* Phone width: no sideways scrolling */
    page = await newPage(browser, { viewport: { width: 390, height: 844 } });
    await page.goto(`${BASE}/ehr/?case=pneumonia-day-shift`);
    await page.waitForSelector('#ehr-clock');
    for (const s of SECTIONS) {
      await go(page, s);
      const wide = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      check(wide <= 1, `${s} fits a phone screen`, `${wide}px too wide`);
    }
    await page.context().close();
  } finally {
    await browser.close();
  }
  console.log(`${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
