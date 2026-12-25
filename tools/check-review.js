// Checks the studio's To review page (js/review.js), the before/after comparison (js/compare.js) and the rule
// that keeps each item's "before" version (tools/review-baseline.js), against a simulated Supabase.
// Usage: serve the repo (python3 -m http.server 8765), then node tools/check-review.js

const { execSync } = require('child_process');
const { nextBaseline } = require('./review-baseline.js');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(execSync('npm root -g').toString().trim() + '/playwright'); }
const BASE = process.argv[2] || 'http://localhost:8765';

let failures = 0;
const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${detail ? ` - ${detail}` : ''}`); if (!ok) failures++; };
const copy = v => JSON.parse(JSON.stringify(v));

/* ---- Which version is kept as "before" ---- */
const note = (n, d) => ({ note: n, flaggedAt: d });
const v1 = { id: 'x', title: 'One' }, v2 = { id: 'x', title: 'Two' };
check('baseline: no note, nothing kept', nextBaseline(v1, v2, null) === null);
check('baseline: first note keeps the version before it', nextBaseline(v1, { ...v2, authorReview: note('a', '1') }, null).title === 'One');
check('baseline: more changes under the note keep it', nextBaseline({ ...v2, authorReview: note('a', '1') }, { ...v2, title: 'Three', authorReview: note('a\nb', '2') }, v1).title === 'One');
check('baseline: an item added with a note has none', nextBaseline(null, { ...v1, authorReview: note('new', '1') }, null) === null);
check('baseline: ... until it changes', nextBaseline({ ...v1, authorReview: note('new', '1') }, { ...v2, authorReview: note('new\nb', '2') }, null).title === 'One');
check('baseline: a new note after a review starts again', nextBaseline({ ...v2, authorReview: note('a', '1') }, { ...v2, title: 'Three', authorReview: note('b', '2') }, v1).title === 'Two');
check('baseline: reviewed, dropped', nextBaseline({ ...v2, authorReview: note('a', '1') }, v2, v1) === null);

/* ---- The page ---- */
const UNIT = 'Unit 1 (Introduction to Pathophysiology)';
const row = (t, x) => `<p class="nurse-note-row"><span class="nurse-note-time">${t}:</span><span class="nurse-note-text">${x}</span></p>`;
const screen = (n, notes, stem) => ({ step: n, leftContent: { intro: '', tabs: [{ id: 'nn', title: 'Nurses’ Notes', content: notes }] },
  question: { type: 'multiple_choice', stem, explanation: 'Because.', options: [{ text: 'A', correct: true }, { text: 'B', correct: false }] } });
const makeItem = (id, title, extra) => ({ id, title, course: 'NURS 1017', unit: UNIT, topic: UNIT, disorder: UNIT, description: '', updatedAt: '2026-10-01T00:00:00.000Z',
  screens: [screen(1, row('0800', 'Pulse 92 beats/min.') + row('0900', 'The client is resting.'), 'First?'), screen(2, row('0800', 'Pulse 92 beats/min.') + row('0900', 'The client is resting.') + row('1000', 'The client ate.'), 'Second?')], ...extra });
const N = { note: 'Changed by Claude:\nThe pulse changed.', flaggedAt: '2026-12-25' };
const cases = [makeItem('case_1', 'Case One', { authorReview: N }), makeItem('case_2', 'Case Two', { authorReview: N }), makeItem('case_3', 'Case Three', {})];
const singles = [makeItem('standalone_1', 'Question One', { isStandalone: true, authorReview: N })];
const before = makeItem('case_1', 'Case One', {});
before.screens.forEach(s => { s.leftContent.tabs[0].content = s.leftContent.tabs[0].content.replace('92', '120'); });
before.screens[1].question.options[0].correct = false;
before.screens[1].question.options[1].correct = true;
const db = { rows: { cases: { version: 5, data: cases }, standalone: { version: 2, data: singles } }, patches: 0, down: false };

async function simulate(route) {
  const req = route.request(), url = new URL(req.url());
  const json = (status, body) => route.fulfill({ status, contentType: 'application/json', body: JSON.stringify(body) });
  const admin = (req.headers().authorization || '') === 'Bearer admin-token';
  if (url.pathname === '/auth/v1/token') return json(200, { access_token: 'admin-token', refresh_token: 'r', expires_in: 3600, user: { email: 'admin@example.com' } });
  if (url.pathname === '/rest/v1/rpc/is_nclex_admin') return json(200, admin);
  if (url.pathname === '/rest/v1/nclex_data') {
    const key = (url.searchParams.get('key') || '').replace('eq.', '');
    if (req.method() === 'GET') return json(200, Object.entries(db.rows).filter(([k]) => !key || k === key).map(([k, r]) => ({ key: k, data: copy(r.data), version: r.version })));
    if (db.down) return json(500, {});
    const r = db.rows[key];
    if (!admin || Number(url.searchParams.get('version').replace('eq.', '')) !== r.version) return json(200, []);
    r.data = JSON.parse(req.postData()).data;
    r.version++;
    db.patches++;
    return json(200, [{ key, data: r.data, version: r.version }]);
  }
  return route.abort();
}

(async () => {
  const browser = await playwright.chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1360, height: 900 } });
  page.setDefaultTimeout(8000);
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.route(/supabase\.co/, simulate);
  await page.route('**/backup/before/*.json', r => (/case_1\.json/.test(r.request().url()) ? r.fulfill({ contentType: 'application/json', body: JSON.stringify(before) }) : r.fulfill({ status: 404, body: '' })));
  const open = async () => { await page.goto(`${BASE}/index.html?studio&page=review&x=${Date.now()}`); await page.waitForFunction(() => document.querySelector('#review-content > *')); };
  const inDb = id => [...db.rows.cases.data, ...db.rows.standalone.data].find(i => i.id === id);
  const saved = async () => { await page.waitForFunction(() => !reviewPage.busy); await page.waitForTimeout(50); };
  const count = () => page.$$eval('.rv-item', e => e.length);

  await page.goto(`${BASE}/index.html?studio&x=1`);
  await page.waitForFunction(() => typeof caseStudies !== 'undefined' && caseStudies.length === 3);
  await page.evaluate(() => storeAuthSession({ access_token: 'admin-token', refresh_token: 'r', expires_at: Date.now() + 3600e3 }));
  await open();
  check('lists the items with a note, with the count in the menu', await count() === 3 && await page.textContent('#nav-review-count') === '3', page.url());

  await page.click('[data-review-act="changes"][data-id="case_1"]');
  await page.waitForSelector('.cmp');
  const s = await page.evaluate(() => ({ del: [...document.querySelectorAll('.cmp del')].map(e => e.textContent), ins: [...document.querySelectorAll('.cmp ins')].map(e => e.textContent), text: document.querySelector('.cmp').textContent }));
  check('comparison marks the changed words', s.del.includes('120') && s.ins.includes('92'), JSON.stringify([s.del, s.ins]));
  check('a chart change repeated on screen 2 is shown once', s.del.filter(x => x === '120').length === 1 && /are on this screen too/.test(s.text));
  check('a changed answer key shows', s.del.includes('✓') || s.del.includes('○'));
  await page.click('[data-review-act="changes"][data-id="case_2"]');
  await page.waitForSelector('[data-review-id="case_2"] .cmp-empty');
  await page.waitForFunction(() => /no earlier version/.test(document.querySelector('[data-review-id="case_2"] .rv-changes').textContent));
  check('an item without an earlier version says so', true);

  // One item, then Undo.
  const original = copy(inDb('case_1'));
  await page.click('[data-review-act="done"][data-id="case_1"]');
  await saved();
  const { authorReview, ...rest } = original;
  check('one item: note removed, nothing else changed (edit date kept)', JSON.stringify(inDb('case_1')) === JSON.stringify(rest) && await count() === 2);
  await page.click('[data-review-act="undo"]');
  await saved();
  check('Undo puts the note back', JSON.stringify(inDb('case_1').authorReview) === JSON.stringify(N) && await count() === 3);

  // Filtered bulk marking leaves the ticked items that are not shown.
  await page.check('#review-all');
  await page.selectOption('#review-kind', 'cases');
  check('the button counts only what is shown', /Mark 2 as/.test(await page.textContent('[data-review-act="bulk"]')));
  // Meanwhile someone changes Case Two.
  inDb('case_2').description = 'Changed elsewhere';
  db.rows.cases.version++;
  await page.click('[data-review-act="bulk"]');
  await saved();
  check('bulk: marked, but an item changed elsewhere keeps its note and its new content', !inDb('case_1').authorReview && !!inDb('case_2').authorReview
    && inDb('case_2').description === 'Changed elsewhere' && !!inDb('standalone_1').authorReview);
  check('the page now has the newer content', await page.evaluate(() => findBankItem('case_2').description) === 'Changed elsewhere');

  // A failed save puts the note back on the page.
  db.down = true;
  await page.click('[data-review-act="done"][data-id="case_2"]');
  await saved();
  check('failed save: the item stays on the list', await page.isVisible('[data-review-id="case_2"]') && !!inDb('case_2').authorReview);
  db.down = false;

  // From the Question bank and from the editor.
  await page.click('[data-nav="dashboard"]');
  await page.click('[data-review-open="case_2"]');
  check('the Review tag opens the item on this page', await page.evaluate(() => currentShellView()) === 'review' && await page.getAttribute('[data-review-act="changes"][data-id="case_2"]', 'aria-expanded') === 'true');
  await page.click('[data-review-act="open"][data-id="case_2"]');
  await page.click('#editor-review-btn');
  await page.click('[data-review-action="changes"]');
  check('editor: See what changed opens the comparison', await page.isVisible('#compare-dialog'));
  await page.keyboard.press('Escape');
  check('Escape closes it', !(await page.isVisible('#compare-dialog')));

  check('no page errors', !errors.length, errors.join(' | '));
  await browser.close();
  console.log(failures ? `\n${failures} check(s) failed.` : '\nAll review checks passed.');
  process.exit(failures ? 1 : 0);
})();
