// Checks that everything outside the exam player can be used with a keyboard and a screen reader:
//  - axe-core (WCAG 2.2 A and AA rules) finds nothing on each page and dialog, in light and dark;
//  - nothing that reacts to a click is out of reach of the Tab key;
//  - every control shows where the focus is;
//  - dialogs and menus take the focus, close with Esc and give the focus back.
// The exam player is left out on purpose: it imitates the NCLEX screen, which is answered with a mouse.
//
// Usage: serve the repo (python3 -m http.server 8765), npm install axe-core somewhere Node finds it, then
//   node tools/check-accessibility.js [http://localhost:8765] [http://localhost:8766]
// The second address is optional: the published layout with the front door (see check-access.js).
// AXE=<path to axe.min.js> names the file when Node cannot find it; ONLY=<text> runs the scenes whose name has it.

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const globalRoot = () => execSync('npm root -g').toString().trim();
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(globalRoot() + '/playwright'); }
const BASE = process.argv[2] || 'http://localhost:8765';
const ROOT = process.argv[3] || '';
const axeSource = fs.readFileSync(process.env.AXE || require.resolve('axe-core/axe.min.js'), 'utf8');
const only = process.env.ONLY || '';

// The bank, as the database would send it (cases-data.js).
const window = {};
new Function('window', fs.readFileSync(path.join(__dirname, '..', 'cases-data.js'), 'utf8'))(window);
// A part of it is enough here (every question type, items with and without a review note) and keeps the pages quick.
const typeOf = i => i.screens[0] && i.screens[0].question && i.screens[0].question.type;
const CASES = window.NCLEX_CASES.filter((i, n) => n < 12 || i.id === 'case_1786010000004');
const STANDALONE = window.NCLEX_STANDALONE.filter((i, n, all) => n < 12 || all.findIndex(x => typeOf(x) === typeOf(i)) === n);
const hasFigure = s => /files\/rationale\/[\w-]+\.svg/.test(s.question.explanation || '');
const figureCase = CASES.find(i => i.screens.some(hasFigure)), FIGURE = { id: figureCase.id, screen: figureCase.screens.findIndex(hasFigure) };
const CASE = 'case_1786010000004', EHR = 'pneumonia-day-shift';

let failures = 0, passed = 0;
const problems = new Map(); // problem → scenes it shows in
function problem(text, scene) {
  failures++;
  if (!problems.has(text)) problems.set(text, new Set());
  problems.get(text).add(scene);
}

const view = id => p => p.evaluate(v => switchView(v), id);
const press = async (p, selector) => { await p.waitForSelector(selector); await p.focus(selector); await p.waitForTimeout(150); await p.keyboard.press('Enter'); await p.waitForTimeout(300); };
const editor = id => async p => { await p.evaluate(i => startEditor(caseStudies.concat(standaloneQuestions).find(x => x.id === i)), id); await p.waitForTimeout(400); };
const allOf = {};
CASES.concat(STANDALONE).forEach(i => { const q = i.screens[0] && i.screens[0].question; if (i.isStandalone && q && q.type && !allOf[q.type]) allOf[q.type] = i.id; });
const ehr = (section, tp = 1) => async p => {
  await p.waitForSelector('#ehr-clock');
  await p.evaluate(n => { while (clock.tp < n) setTimePoint(clock.tp + 1, 'self'); }, tp);
  await p.evaluate(s => { location.hash = `#/${s}`; }, section);
  await p.waitForTimeout(250);
};
const EHR_URL = `/ehr/?case=${EHR}`;
const EHR_SECTIONS = ['assignment', 'worklist', 'summary', 'orders', 'data', 'provider', 'history', 'bedside', 'vitals', 'tracking', 'lines', 'nursing', 'mar', 'careplan', 'teaching', 'handoff', 'finish', 'debrief', 'systems'];
const EHR_FORMS = ['vitals', 'assessment', 'note', 'io', 'glucose', 'line', 'respiratory', 'risk-morse', 'risk-braden', 'careplan', 'ipcp', 'teaching', 'handoff', 'sbar'];

// [name, address, what to do first, { dialog, opener: checks focus and Esc, noDark: one theme only }]
// The first questions of the bank as a set (sets are in the questions themselves: js/question-sets.js).
const makeSet = () => { standaloneQuestions.slice(0, 5).forEach((q, i) => { q.set = { id: 'set_a11y', order: i + 1, outcome: i < 3 ? 'First outcome' : 'Second outcome' }; }); };

const SCENES = [
  ['Home', '/', view('home')],
  ['Practise', '/', view('student')],
  ['My progress, empty', '/', view('progress')],
  ['My progress', '/', async p => { await p.evaluate(id => { startPlayer(caseStudies.find(x => x.id === id)); submittedAnswers[0] = true; loadResultsView(); }, CASE); await view('progress')(p); }],
  ['Sign in', '/?signin=1', p => p.waitForSelector('#signin-view.active')],
  ['Forgot password', '/?signin=1', async p => { await p.waitForSelector('#signin-view.active'); await p.evaluate(() => showSignInMode('forgot')); }],
  ['Results', '/', async p => { await p.evaluate(id => { startPlayer(caseStudies.find(x => x.id === id)); loadResultsView(); }, CASE); await p.waitForSelector('#results-view.active'); }],
  ['Paused', '/', view('paused')],
  ['Account menu', '/', p => press(p, '#account-btn'), { dialog: '#account-menu', opener: '#account-btn' }],
  ['Overview', '/?studio', view('overview')],
  ['Question bank', '/?studio', view('dashboard')],
  ['Question bank: stand-alone', '/?studio', async p => { await view('dashboard')(p); await p.evaluate(() => switchAuthorTab('standalone')); }],
  ['Question bank: row menu', '/?studio', async p => { await view('dashboard')(p); await press(p, '.btn-author-more'); }, { dialog: '#author-row-menu', opener: '.btn-author-more' }],
  ['To review', '/?studio', view('review')],
  ['Question sets', '/?studio', async p => { await p.evaluate(makeSet); await view('sets')(p); await p.click('.set-details summary'); }],
  ['Question set (students)', '/', async p => { await p.evaluate(makeSet); await p.evaluate(() => openSetPage(questionSets()[0])); }],
  ['EHR scenarios', '/?studio', async p => { await view('ehr')(p); await p.waitForTimeout(400); }],
  ...['settings', 'client', 'timepoints', 'chart', 'key', 'checkpoints', 'check', 'json'].map((tab, i) => [`EHR scenario editor: ${tab}`, '/?studio', async p => {
    await view('ehr')(p); await p.waitForTimeout(300); await p.evaluate(id => openEhrEditor(id), EHR); await p.waitForTimeout(500);
    await p.evaluate(n => { const b = document.querySelectorAll('#ehredit-view [role="tab"], #ehredit-view [data-ehre-tab]')[n]; if (b) b.click(); }, i);
  }]),
  ['Student access', '/?studio', view('access')],
  ['Virtual labs', '/?studio', async p => { await view('labs')(p); await p.waitForTimeout(400); }],
  ['Lab values', '/?studio', view('values')],
  ['Share dialog', '/?studio', async p => { await view('dashboard')(p); await press(p, '.btn-author-share'); }, { dialog: '#share-dialog', opener: '.btn-author-share' }],
  ['Editor: case study', '/?studio', editor(CASE)],
  ...Object.entries(allOf).map(([type, id]) => [`Editor: ${type}`, '/?studio', editor(id)]),
  ['Editor: preview', '/?studio', async p => { await editor(CASE)(p); await p.evaluate(() => togglePreview(true)); await p.waitForTimeout(500); }],
  ['Editor: description', '/?studio', async p => { await editor(CASE)(p); await press(p, '#editor-desc-btn'); }, { dialog: '#editor-desc-modal', opener: '#editor-desc-btn' }],
  ['Editor: shortcuts', '/?studio', async p => { await editor(CASE)(p); await press(p, '#editor-more-btn'); await press(p, '#editor-shortcuts-btn'); }, { dialog: '#editor-shortcuts-modal', opener: '#editor-more-btn' }],
  ['Editor: figure text', '/?studio', async p => { await editor(FIGURE.id)(p); await p.evaluate(i => renderEditorStep(i), FIGURE.screen); await press(p, '.figure-text-btn'); await p.waitForSelector('#figure-editor[open] textarea'); }, { dialog: '#figure-editor', opener: '.figure-text-btn' }],
  ['Editor: more menu', '/?studio', async p => { await editor(CASE)(p); await press(p, '#editor-more-btn'); }, { dialog: '#editor-more-menu', opener: '#editor-more-btn' }],
  ['Editor: readiness', '/?studio', async p => { await editor(CASE)(p); await press(p, '#editor-ready-btn'); }, { dialog: '#editor-ready-pop', opener: '#editor-ready-btn' }],
  ['Editor: review note', '/?studio', async p => { await editor(CASE)(p); await press(p, '#editor-review-btn'); }, { dialog: '#editor-review-pop', opener: '#editor-review-btn' }],
  ['Exam start', `/?case=${CASE}&mode=test`, p => p.waitForSelector('#exam-start-dialog[open]'), { noDark: true, only: '#exam-start-dialog' }],
  ['Report a problem', `/?case=${CASE}`, async p => { await p.waitForSelector('#player-view.active'); await p.evaluate(() => { submittedAnswers[0] = true; renderPlayerStep(0); openReportDialog(); }); }, { noDark: true, only: '#report-dialog' }],
  ['EHR start page', '/ehr/', p => p.waitForTimeout(400)],
  ['EHR walkthrough', '/ehr/tutorial/', p => p.waitForTimeout(300)],
  ['EHR instructor', `${EHR_URL}&run=1`, p => p.waitForTimeout(400)],
  ['EHR submissions review', '/ehr/?review=1', p => p.waitForTimeout(400)],
  ...EHR_SECTIONS.map(s => [`EHR: ${s}`, EHR_URL, ehr(s)]),
  ...EHR_FORMS.map(f => [`EHR form: ${f}`, EHR_URL, async p => { await ehr('summary')(p); await p.evaluate(x => openChartForm(x), f); await p.waitForTimeout(150); }, { dialog: '#ehr-dialog' }]),
  ['EHR form: MAR', EHR_URL, async p => { await ehr('mar')(p); await press(p, '#ehr-main [data-chart^="mar:"]'); }, { dialog: '#ehr-dialog' }],
  ['EHR: checkpoint panel', EHR_URL, async p => { await ehr('summary', 0)(p); await p.evaluate(() => openCheckpoint(checkpointsAt(clock.tp)[0].id)); await p.waitForTimeout(600); }],
  ['EHR: newborn', '/ehr/?case=hdn-abo-phototherapy', ehr('tracking')],
  ['EHR: transfusion', '/ehr/?case=thalassemia-transfusion-day', ehr('mar', 2)],
];
if (ROOT) SCENES.push(
  ['Landing page', `${ROOT}/`, p => p.waitForTimeout(600)],
  ['Code-only page', `${ROOT}/open/`, p => p.waitForTimeout(400)],
  ['Page not found', `${ROOT}/404.html`, p => p.waitForTimeout(400)],
);

/* ---- What runs inside the page ---- */

// Things that look or act clickable but cannot be reached with the keyboard, and unlabelled or wrongly labelled parts.
function mouseOnly(root) {
  const FOCUSABLE = 'a[href], button, input, select, textarea, summary, label, [tabindex], [contenteditable="true"], audio, video, iframe';
  const out = new Set();
  (root ? document.querySelector(root) : document.body).querySelectorAll('*').forEach(el => {
    if (el.closest('#player-view') && !root) return;
    if (!el.getClientRects().length) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.cursor !== 'pointer') return;
    if (el.parentElement && getComputedStyle(el.parentElement).cursor === 'pointer') return; // the outermost one counts
    if (el.closest(FOCUSABLE) || el.matches(':disabled')) return;
    out.add(`mouse only: <${el.tagName.toLowerCase()}${el.id ? ` id=${el.id}` : ''} class="${el.getAttribute('class') || ''}">`);
  });
  return [...out];
}

// Moves the focus to every control in turn and reports those that look the same with and without it.
function noFocusMark(root) {
  const out = new Set();
  const look = el => { const c = getComputedStyle(el); return [c.outlineStyle === 'none' || c.outlineWidth === '0px' ? '' : c.outlineStyle + c.outlineWidth + c.outlineColor, c.boxShadow, c.borderColor, c.backgroundColor, c.textDecorationLine].join('|'); };
  const seen = new Set();
  const els = [...(root ? document.querySelector(root) : document.body).querySelectorAll('a[href], button, input, select, textarea, summary, [tabindex="0"], [contenteditable="true"]')]
    .filter(el => el.getClientRects().length && !el.disabled && !(el.closest('#player-view') && !root));
  const style = document.createElement('style');
  style.textContent = '* { transition: none !important; animation: none !important; }';
  document.head.appendChild(style);
  for (const el of els) {
    const kind = `${el.tagName}.${el.getAttribute('class') || ''}.${el.type || ''}`;
    if (seen.has(kind)) continue;
    seen.add(kind);
    if (document.activeElement) document.activeElement.blur();
    const holders = [el, el.parentElement, el.nextElementSibling, el.closest('label')].filter(Boolean);
    const before = holders.map(look).join('~');
    el.focus({ preventScroll: true, focusVisible: true });
    if (document.activeElement !== el) continue;
    if (holders.map(look).join('~') === before) out.add(`no focus mark: <${el.tagName.toLowerCase()}${el.id ? ` id=${el.id}` : ''} class="${el.getAttribute('class') || ''}">`);
  }
  style.remove();
  return [...out];
}

async function scan(page, scene, root, colourOnly) {
  const res = await page.evaluate(async ([sel, colour]) => {
    const r = await axe.run(sel ? document.querySelector(sel) : { exclude: [['#player-view'], ['iframe']] }, {
      runOnly: colour ? ['color-contrast'] : ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'],
      iframes: false, resultTypes: ['violations']
    });
    // "Ω▾", "T+" and the like are pictures of what the button does, not its words.
    const words = n => { const el = document.querySelector(n.target[0]); if (!el) return true; const name = (el.getAttribute('aria-label') || '').toLowerCase(); return /[a-z]{3}/i.test(el.textContent) && ![...el.childNodes].some(c => c.textContent.trim().length > 2 && name.includes(c.textContent.trim().toLowerCase())); };
    return r.violations.flatMap(v => v.nodes.filter(n => v.id !== 'label-content-name-mismatch' || words(n)).map(n => `${v.id}: ${n.target.join(' ')}  ${(n.any.concat(n.all, n.none)[0] || {}).message || ''}`));
  }, [root || null, colourOnly]);
  res.forEach(t => problem(t.replace(/\d{13}/g, '#').slice(0, 260), scene));
  return res.length;
}

async function runScene(browser, [name, address, prepare, opts = {}], theme) {
  const scene = `${name}${theme === 'dark' ? ' (dark)' : ''}`;
  const context = await browser.newContext({ viewport: { width: 1400, height: 900 }, bypassCSP: true });
  context.setDefaultTimeout(9000);
  await context.route(/fonts\.(googleapis|gstatic)\.com|^https:\/\/thadaniavinash/, r => /labs\.json/.test(r.request().url())
    ? r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify([{ id: 'chapter-19-lab-01', chapter: 19, short: 'The heart', topic: 'The heart', title: 'ECG Lab', description: 'The heart.', chips: [], path: 'x/', image: 'x.jpg', focus: 'center' }]) }) : r.abort());
  await context.route(/cases-data\.js|walkthrough\.mp4/, r => r.abort()); // large, and the bank comes from the simulated database
  await context.route(/supabase\.co/, r => {
    const url = new URL(r.request().url());
    const send = body => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(body) });
    if (r.request().method() !== 'GET') return r.abort();
    if (url.pathname.endsWith('/nclex_data')) return send([{ key: 'cases', data: CASES, version: 1 }, { key: 'standalone', data: STANDALONE, version: 1 }]);
    if (url.pathname.endsWith('/site_settings')) return send([{ key: 'platform', rev: 1, value: { apps: ['nclex', 'labs', 'ehr', 'values'].map(id => ({ id, on: true })), labs: {}, ehrHidden: [] } }]);
    return send([]);
  });
  await context.addInitScript(t => { ['nclex_color_theme'].forEach(k => localStorage.setItem(k, t)); }, theme);
  const page = await context.newPage();
  page.on('pageerror', e => problem(`page error: ${e.message}`, scene));
  const before = failures, started = Date.now();
  try {
    await page.emulateMedia({ colorScheme: theme, reducedMotion: 'reduce' });
    await page.goto((address.startsWith('http') ? '' : BASE) + address);
    if (/^\/(\?|$)/.test(address)) await page.waitForFunction(() => typeof caseStudies !== 'undefined' && caseStudies.length > 0 && !!document.querySelector('.view.active')); // the start page is up
    await prepare(page);
    await page.waitForTimeout(150);
    if (opts.journey) { await context.close(); if (failures === before) { passed++; if (!process.env.QUIET) console.log(`ok    ${scene}`); } return; }
    await page.addScriptTag({ content: axeSource });
    if (process.env.SHOTS) await page.screenshot({ path: path.join(process.env.SHOTS, `${scene.replace(/[^\w]+/g, '-')}.png`) });
    // A tall, wide window for the scan: axe cannot judge the colours of text that is scrolled away or partly covered.
    if (!opts.dialog) await page.setViewportSize({ width: 1700, height: 3000 }); // (a menu closes when the window changes)
    await page.waitForTimeout(100);
    await scan(page, scene, opts.only, theme === 'dark'); // only the colours differ in dark
    if (!opts.dialog) await page.setViewportSize({ width: 1400, height: 900 });
    if (theme === 'light') {
      if (opts.dialog) await dialogBehaviour(page, scene, opts);
      else {
        (await page.evaluate(mouseOnly, opts.only || null)).forEach(t => problem(t, scene));
        (await page.evaluate(noFocusMark, opts.only || null)).forEach(t => problem(t, scene));
      }
    }
  } catch (e) { problem(`could not check: ${e.message.split('\n')[0]}`, scene); }
  if (process.env.TIMES) console.log(`${Date.now() - started} ms  ${scene}`);
  await context.close();
  if (failures === before) { passed++; if (!process.env.QUIET) console.log(`ok    ${scene}`); }
}

// The focus is inside, Tab stays inside a dialog, Esc closes it and the focus goes back to the button that opened it.
async function dialogBehaviour(page, scene, { dialog, opener }) {
  const inside = () => page.evaluate(s => { const d = document.querySelector(s); return !!d && d.contains(document.activeElement); }, dialog);
  if (!await inside()) problem('the focus does not move into it when it opens', scene);
  if (await page.evaluate(s => { const d = document.querySelector(s); return !!d && (d.matches('dialog, [aria-modal="true"]') || !!d.querySelector('[aria-modal="true"]')); }, dialog)) {
    for (let i = 0; i < 60; i++) {
      await page.keyboard.press('Tab');
      if (!await page.evaluate(s => { const a = document.activeElement; return a === document.body || document.querySelector(s).contains(a); }, dialog)) { problem('Tab leaves the dialog while it is open', scene); break; }
    }
  }
  await page.evaluate(s => { const d = document.querySelector(s); if (d && !d.contains(document.activeElement)) { const f = d.querySelector('button'); if (f) f.focus(); } }, dialog);
  await page.keyboard.press('Escape');
  await page.waitForTimeout(150);
  const open = await page.evaluate(s => { const d = document.querySelector(s); return !!d && d.getClientRects().length > 0 && (d.tagName !== 'DIALOG' || d.open); }, dialog);
  if (open) problem('Esc does not close it', scene);
  else if (opener && !await page.evaluate(s => !!document.activeElement && document.activeElement.matches(s), opener)) problem('the focus does not go back to the button that opened it', scene);
}

/* ---- Doing things with the keyboard only ---- */
const active = p => p.evaluate(() => { const a = document.activeElement; return !a || a === document.body ? '' : `${a.tagName.toLowerCase()}#${a.id}.${a.className}|${(a.getAttribute('aria-label') || a.textContent || '').trim().slice(0, 60)}`; });
const expect = (name, ok, got) => { if (!ok) problem(`${name}${got === undefined ? '' : ` (focus: ${got || 'nowhere'})`}`, 'keyboard only'); };
const JOURNEYS = [
  ['keyboard: menu and headings', '/', async p => {
    await p.keyboard.press('Tab');
    expect('the first Tab reaches "Skip to the page"', /Skip to the page/.test(await active(p)), await active(p));
    await p.keyboard.press('Enter');
    expect('it moves to the heading', /^h1/.test(await active(p)), await active(p));
    await press(p, '#app-shell .student-only [data-nav="progress"], #app-shell [data-nav="progress"]');
    expect('opening a page moves to its heading', /My progress/.test(await active(p)), await active(p));
    expect('the browser tab names the page', /^My progress/.test(await p.title()));
  }],
  ['keyboard: account menu', '/', async p => {
    await press(p, '#account-btn');
    const first = await active(p);
    await p.keyboard.press('ArrowDown');
    expect('arrow keys move in the menu', await active(p) !== first, await active(p));
  }],
  ['keyboard: question bank', '/?studio', async p => {
    await view('dashboard')(p); await press(p, '#author-tab-standalone');
    expect('the chosen list is announced', await p.getAttribute('#author-tab-standalone', 'aria-pressed') === 'true');
    await press(p, '#author-tab-cases'); await press(p, '.btn-author-more'); await p.keyboard.press('ArrowDown'); await p.keyboard.press('Escape');
    expect('Esc in a row menu goes back to its button', /btn-author-more/.test(await active(p)), await active(p));
    await press(p, '.btn-author-more'); await p.keyboard.press('Enter');
    expect('Share opens from the row menu', !!await p.$('#share-dialog'));
    await p.keyboard.press('Escape');
    expect('closing it goes back to the row', /btn-author-more/.test(await active(p)), await active(p));
  }],
  ['keyboard: editor', '/?studio', async p => {
    await editor(CASE)(p);
    await p.focus('.step-nav-text[data-step="2"]'); await p.keyboard.press('Enter'); await p.waitForTimeout(500);
    expect('Enter opens another screen', await p.evaluate(() => currentStepIndex) === 2);
    expect('the focus stays on that screen in the list', /step-nav-text/.test(await active(p)), await active(p));
    await p.focus('#editor-tabs-list .tab-editor-item:nth-child(2) span'); await p.keyboard.press('Enter'); await p.waitForTimeout(100);
    expect('Enter opens another chart tab', await p.evaluate(() => document.querySelectorAll('#editor-tabs-list .tab-editor-item')[1].classList.contains('active')));
    expect('the focus stays on the tab', await p.evaluate(() => !!document.activeElement.closest('.tab-editor-item.active')), await active(p));
    const wide = await p.getAttribute('#editor-pane-divider', 'aria-valuenow');
    await p.focus('#editor-pane-divider'); await p.keyboard.press('ArrowRight');
    expect('arrow keys move the divider', await p.getAttribute('#editor-pane-divider', 'aria-valuenow') !== wide);
  }],
  ['keyboard: charting in the EHR', EHR_URL, async p => {
    await ehr('vitals')(p);
    const form = '#ehr-main [data-chart="glucose"]';
    await press(p, form); await p.keyboard.press('Escape'); await p.waitForTimeout(100);
    expect('Esc in a form goes back to its button', /button/.test(await active(p)), await active(p));
    await press(p, form);
    await p.evaluate(() => { document.querySelectorAll('#ehr-dialog input[type="number"], #ehr-dialog input[inputmode]').forEach(i => { if (!i.value) i.value = '6'; }); document.querySelector('#ehr-dialog button[value="ok"], #ehr-dialog .btn-primary').focus(); });
    await p.keyboard.press('Enter'); await p.waitForTimeout(600);
    expect('the entry is saved', await p.evaluate(() => work.entries.length) > 0);
    expect('the focus is not lost after saving', !!await active(p), await active(p));
    await p.focus('#ehr-nav a[href="#/orders"], #ehr-nav a[href="#/mar"]'); await p.keyboard.press('Enter'); await p.waitForTimeout(150);
    expect('opening a chart page moves to its content', /ehr-main/.test(await active(p)), await active(p));
    await p.focus('#ehr-skip'); await p.keyboard.press('Enter');
    expect('"Skip to the chart" works', /ehr-main/.test(await active(p)), await active(p));
  }],
];
SCENES.push(...JOURNEYS.map(([n, a, f]) => [n, a, f, { noDark: true, journey: true }]));

(async () => {
  const browser = await playwright.chromium.launch();
  const jobs = SCENES.filter(s => s[0].includes(only)).flatMap(s => (s[3] && s[3].noDark ? ['light'] : ['light', 'dark']).map(t => [s, t]));
  await Promise.all(Array.from({ length: 8 }, async () => { for (let j; (j = jobs.shift());) await runScene(browser, j[0], j[1]); }));
  await browser.close();
  [...problems].sort((a, b) => b[1].size - a[1].size).forEach(([text, scenes]) => console.log(`FAIL  ${text}\n      in ${scenes.size}: ${[...scenes].slice(0, 4).join(', ')}`));
  console.log(problems.size ? `\n${problems.size} different problem(s)` : `\nAll passed (${passed} pages and dialogs)`);
  process.exit(problems.size ? 1 : 0);
})();
