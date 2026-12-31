// Checks question sets (js/question-sets.js): the S- code, the students' set page, sessions and results by learning
// outcome, continuing later, and the studio page, against a simulated Supabase.
// Usage: serve the repo (python3 -m http.server 8765), then node tools/check-sets.js

const { execSync } = require('child_process');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(execSync('npm root -g').toString().trim() + '/playwright'); }
const BASE = process.argv[2] || 'http://localhost:8765';
let failures = 0;
const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${!ok && detail !== '' ? ` - ${detail}` : ''}`); if (!ok) failures++; };
const copy = v => JSON.parse(JSON.stringify(v));

const UNIT = 'Unit 1 (Blood Disorders)';
const q = (n, outcome) => ({ id: `standalone_${n}`, title: `Question ${n}`, course: 'NURS 1021', unit: UNIT, topic: UNIT, disorder: UNIT, description: '', isStandalone: true, updatedAt: '2026-12-31T00:00:00.000Z',
  ...(outcome ? { draft: true, set: { id: 'set_1', order: n, outcome } } : {}),
  screens: [{ step: 1, leftContent: { intro: '', tabs: [] }, question: { type: 'select_all', stem: `Stem ${n}?`, explanation: 'Because.', options: ['A', 'B', 'C'].map((text, i) => ({ text, correct: i < 2 })) } }] });
const one = { ...q(1), id: 'case_1', title: 'Case One' }; delete one.isStandalone;
const db = { version: 1, down: false, rows: [q(1, 'Hemophilia'), q(2, 'Hemophilia'), q(3, 'DIC'), q(4)] };
const inDb = n => db.rows.find(i => i.id === `standalone_${n}`);

async function simulate(route) {
  const req = route.request(), url = new URL(req.url());
  const json = (status, body) => route.fulfill({ status, contentType: 'application/json', body: JSON.stringify(body) });
  const admin = (req.headers().authorization || '') === 'Bearer admin-token';
  if (url.pathname === '/rest/v1/rpc/is_nclex_admin') return json(200, admin);
  if (url.pathname !== '/rest/v1/nclex_data') return json(200, []);
  const key = (url.searchParams.get('key') || '').replace('eq.', '');
  if (req.method() === 'GET') return json(200, [{ key: 'cases', data: [one], version: 1 }, { key: 'standalone', data: copy(db.rows), version: db.version }].filter(r => !key || r.key === key));
  if (db.down) return json(500, {});
  if (!admin || key !== 'standalone' || Number(url.searchParams.get('version').replace('eq.', '')) !== db.version) return json(200, []);
  db.rows = JSON.parse(req.postData()).data; db.version++;
  return json(200, [{ key, data: db.rows, version: db.version }]);
}

(async () => {
  const browser = await playwright.chromium.launch();
  const errors = [];
  const newPage = async () => {
    const context = await browser.newContext({ viewport: { width: 1360, height: 900 } });
    await context.route(/supabase\.co/, simulate);
    await context.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    context.setDefaultTimeout(8000);
    const page = await context.newPage();
    page.on('pageerror', e => errors.push(e.message));
    return page;
  };
  // Every page load behaves as a student's (localhost would count as the author trying things out).
  const page = await newPage();
  await page.addInitScript(() => document.addEventListener('DOMContentLoaded', () => { if (!sessionStorage.getItem('as-author')) window.isAuthorPreview = () => false; }));
  const ready = p => p.waitForFunction(() => typeof routerStarted !== 'undefined' && routerStarted);
  await page.goto(`${BASE}/index.html`); await ready(page);

  const code = await page.evaluate(() => setCode(questionSets()[0]));
  check('the set has one code', /^S-[2-9A-HJKMNP-Z]{5}$/.test(code) && await page.evaluate(() => questionSets().length) === 1, code);
  const resolved = await page.evaluate(async c => [(await Platform.resolve(c)).url, (await Platform.resolve(c.toLowerCase().replace('-', ' '))).url, (await Platform.resolve(`${c}, Q-22222`)).url], code);
  check('the landing page sends it here', resolved[0].endsWith(`/NCLEX_Claude/?code=${code}`) && resolved[1] === resolved[0] && /S-.*Q-/.test(resolved[2]), resolved.join(' '));
  const parsed = await page.evaluate(c => [c, c.toLowerCase().replace('-', ''), c.slice(2), `x ${c}`, `${c}, ${itemShortCode(caseStudies[0])}`].map(t => { const r = parseOpenRequest(t); return [!!r.set, r.items.length]; }), code);
  check('typed in any form', JSON.stringify(parsed.filter((x, i) => i !== 3)) === '[[true,3],[true,3],[true,3],[false,4]]', JSON.stringify(parsed));

  // The set's page
  await page.fill('#home-open-input', code); await page.press('#home-open-input', 'Enter');
  await page.waitForSelector('#set-view.active');
  check('its page, questions and address', /NURS 1021 Unit 1: SATA/.test(await page.textContent('#set-content h1')) && await page.textContent('#set-start-btn') === 'Start 3 questions' && page.url().includes(`code=${code}`), page.url());
  await page.reload(); await ready(page);
  check('reload stays on it', await page.isVisible('#set-view.active #set-start-btn'));
  await page.click('#set-all-btn');
  check('nothing chosen: cannot start', await page.isDisabled('#set-start-btn'));
  await page.check('[data-set-outcome="0"]');
  check('one outcome', await page.textContent('#set-start-btn') === 'Start 2 questions');
  await page.click('#set-all-btn');
  await page.click('#set-start-btn'); await page.waitForSelector('#player-view.active');
  check('the session has the set in order', await page.evaluate(() => currentCase.screens.map(s => s.itemId).join()) === 'standalone_1,standalone_2,standalone_3');
  await page.click('#player-view .exam-option-row >> nth=0');
  await page.click('#player-view .exam-option-row >> nth=1');
  await page.evaluate(() => handlePlayerSubmit());
  await page.evaluate(() => saveCurrentAttempt());
  check('saved in the browser', await page.evaluate(() => !!getAttempt('set:set_1:review')));

  await page.goto(`${BASE}/index.html?code=${code}`); await ready(page);
  check('the page offers to continue', /1 of 3 answered/.test(await page.textContent('#set-content')), await page.textContent('#set-content'));
  await page.evaluate(() => switchView('home'));
  check('Home offers it too', /Question set[\s\S]*NURS 1021 Unit 1: SATA/.test(await page.textContent('#home-continue')));
  await page.click('[data-home-resume]'); await page.waitForSelector('#player-view.active');
  check('continues with the answer', await page.evaluate(() => currentCase.setId === 'set_1' && submittedAnswers[0] === true && JSON.stringify(playerAnswers[0]) === '{"0":true,"1":true}'), await page.evaluate(() => JSON.stringify(playerAnswers)));
  await page.evaluate(() => { loadResultsView(); });
  await page.waitForSelector('#results-view.active');
  const rows = await page.$$eval('#results-outcomes tbody tr', t => t.map(r => r.innerText.replace(/\s+/g, ' ').trim()));
  check('results by learning outcome', rows.length === 2 && /Hemophilia 2 \/ 4/.test(rows[0]) && /DIC 0 \/ 2/.test(rows[1]), rows.join(' | '));
  check('recorded once, with the set’s name', await page.evaluate(() => { const s = loadProgress().sessions || loadProgress(); return JSON.stringify(s).includes('NURS 1021 Unit 1: SATA questions'); }));
  await page.evaluate(() => { const c = caseStudies[0]; startPlayer(c, { source: 'studio' }); loadResultsView(); });
  check('other results have no outcome table', !(await page.isVisible('#results-outcomes')));

  // Exam link with a time limit
  await page.goto(`${BASE}/index.html?code=${code}&mode=test&time=12`); await ready(page);
  check('exam link', await page.isChecked('[name=set-mode][value=test]') && page.url().includes('mode=test&time=12'), page.url());
  await page.click('#set-start-btn'); await page.waitForSelector('#exam-start-dialog[open]');
  check('its time limit is kept', /12 minutes/.test(await page.textContent('#exam-start-options')));
  // Hidden questions stay out of practice sessions
  check('hidden from practice sessions', await page.evaluate(() => standaloneQuestions.filter(isReadyForStudents).length) === 1);

  // Studio
  const studio = await newPage();
  const open = async () => { await studio.goto(`${BASE}/index.html?studio&page=sets`); await ready(studio); await studio.waitForSelector('#sets-content > *'); };
  await studio.goto(`${BASE}/index.html`); await ready(studio);
  await studio.evaluate(() => storeAuthSession({ access_token: 'admin-token', refresh_token: 'r', expires_at: Date.now() + 3600e3, email: 'admin@example.com' }));
  await open();
  const idle = () => studio.waitForFunction(() => !setStudio.busy);
  await studio.click('.set-details summary');
  await studio.click('[data-sets-act=down][data-id=standalone_1]'); await idle();
  check('order saved', inDb(1).set.order === 2 && inDb(2).set.order === 1, JSON.stringify(db.rows.map(r => r.set)));
  check('list stays open after a change', await studio.isVisible('.set-questions'));
  await studio.click('[data-sets-act=show]'); await idle();
  check('Show in Practise', [1, 2, 3].every(n => !('draft' in inDb(n))) && inDb(1).updatedAt === '2026-12-31T00:00:00.000Z' && await studio.getAttribute('[data-sets-act=show]', 'aria-checked') === 'true');
  await studio.click('[data-sets-act=show]'); await idle();
  check('and hidden again', [1, 2, 3].every(n => inDb(n).draft === true));
  db.down = true;
  await studio.click('[data-sets-act=show]'); await idle();
  check('a failed save changes nothing', await studio.evaluate(() => questionSets()[0].items.every(i => i.draft === true)) && await studio.getAttribute('[data-sets-act=show]', 'aria-checked') === 'false');
  db.down = false;
  await studio.click('[data-sets-act=share]'); await studio.waitForSelector('#share-dialog');
  check('Share: one code, two links', (await studio.textContent('#share-dialog')).includes(code) && (await studio.inputValue('#share-link-test')).endsWith(`?code=${code}&mode=test`));
  await studio.click('[data-share-time="6"]');
  check('Share: 2 minutes per question', (await studio.inputValue('#share-link-test')).endsWith('&time=6'));
  await studio.keyboard.press('Escape');
  await studio.evaluate(() => startEditor(findBankItem('standalone_1')));
  await studio.evaluate(() => { document.getElementById('case-title-input').value = 'New title'; });
  check('the editor keeps the set', await studio.evaluate(() => { const i = buildPreviewItem(); return i.set && i.set.id === 'set_1'; }));
  await browser.close();
  check('no page errors', errors.length === 0, errors.join(' | '));
  console.log(failures ? `${failures} failed` : 'All passed');
  process.exit(failures ? 1 : 0);
})();
