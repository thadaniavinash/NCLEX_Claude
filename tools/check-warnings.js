// Checks the studio's content warnings (js/content-checks.js): each rule on sample text, similar questions,
// "Not a problem", the Question bank filter; then lists the warnings the bank has now (for information).
// Usage: serve the repo (python3 -m http.server 8765), then node tools/check-warnings.js

const { execSync } = require('child_process');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(execSync('npm root -g').toString().trim() + '/playwright'); }
const BASE = process.argv[2] || 'http://localhost:8765';
let failures = 0;
const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${detail ? ` - ${detail}` : ''}`); if (!ok) failures++; };

// [text, number of warnings expected]
const UNITS = [['glucose 180 mg/dL', 1], ['Hb 7.2 g/dL', 1], ['potassium 5.1 mEq/L', 1], ['WBC 8,400 /mm3', 1], ['weighs 154 lb', 1], ['a fever of 101.1° F', 1], ['gained 2-3 lbs', 1],
  ['T 38.4° C (101.1° F)', 1], ['T 101.1° F (38.4° C)', 1], ['T 38.4° C', 0], ['weight 70 kg (154 lb)', 0], ['weight 154 lb (70 kg)', 1], ['height 175 cm (5 ft 9 in)', 0], ['a 3.6-kg (8-lb) gain', 0], ['an 8-lb gain', 1], ['12 in (30 cm)', 1], ['pain 5/10 in the leg', 0], ['2 in the morning', 0], ['3 miles (4.8 km)', 1], ['lifting (> 4.5 kg [10 lb])', 0], ['10 pounds [4.5 kg]', 1], ['BP 120/80 mm Hg', 0], ['BNP 640 pg/mL', 0],
  ['glucose 10 mmol/L (180 mg/dL)', 1], ['500 mg orally', 0], ['WBC 9 × 10⁹/L', 0], ['walked 20 feeders', 0], ['ALT 30 U/L', 0]];
const PAIRS = [['38.4° C (101.1° F)', 0], ['38.4° C (103.1° F)', 1], ['T 103.4° F (39.7° C)', 0], ['100° F (37.8° C)', 0], ['70 kg (154 lb)', 0], ['70 kg (145 lb)', 1], ['4.5 kg [10 lb]', 0],
  ['10 pounds [4.5 kg]', 0], ['175.3 cm (69 in)', 0], ['165 cm (69 in)', 1], ['73.5 kg (162 lb)', 0]];
const TIMES = [[['0930: Blood work was drawn at 1015.'], 1], [['0930: Blood work was drawn at 0900.'], 0], [['0930: Surgery is scheduled for 1100.', 'The next dose is due at 1300.'], 0],
  [['0600: Pain since 2200.'], 0], [['Day 2 0614: Drowsy at 0630.'], 1], [['0800: Assessed.', 'The client vomited at 0900.'], 1], [['0800: Given 1000 mL IV and about 1200 mL orally.'], 0], [['POD 2: Walked at 1000.'], 0]];

(async () => {
  const browser = await playwright.chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1360, height: 900 } });
  page.setDefaultTimeout(8000);
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.route(/supabase\.co/, r => r.abort());
  await page.goto(`${BASE}/index.html?studio`);
  await page.waitForFunction(() => typeof caseStudies !== 'undefined' && caseStudies.length > 0);

  const run = (fn, list) => page.evaluate(([fn, list]) => list.map(x => ({ checkUnits, checkPairs, checkLaterTimes })[fn](x[0]).length), [fn, list]);
  for (const [name, fn, list] of [['units', 'checkUnits', UNITS], ['conversions', 'checkPairs', PAIRS], ['later times', 'checkLaterTimes', TIMES]]) {
    const got = await run(fn, list);
    const wrong = list.filter((x, i) => got[i] !== x[1]).map(x => x[0]);
    check(`${name}: ${list.length} samples`, !wrong.length, wrong.join(' | '));
  }

  const bank = await page.evaluate(() => { resetContentChecks(); return caseStudies.concat(standaloneQuestions).flatMap(i => itemWarnings(i).map(w => `${i.title}${w.screen ? `, screen ${w.screen + 1}` : ''}: ${w.text}`)); });

  // A copy with small edits is reported; the original bank has no similar questions with this rule.
  const twin = await page.evaluate(() => {
    const src = standaloneQuestions.find(q => q.screens[0].question.type === 'select_all' && checkShingles(q.screens[0].question).size > 30);
    const copy = JSON.parse(JSON.stringify(src));
    copy.id = 'standalone_9999999999999';
    copy.title = 'Copy';
    copy.checksOk = undefined;
    copy.screens[0].question.options.reverse();
    copy.screens[0].question.stem += ' Select every answer.';
    copy.screens[0].question.explanation = 'The client weighs 70 kg (145 lb).';
    standaloneQuestions.push(copy);
    resetContentChecks();
    return { of: src.id, list: itemWarnings(copy).map(w => [w.kind, w.other]), back: itemWarnings(src).some(w => w.other === copy.id) };
  });
  check('a reworded copy is reported on both sides', twin.list.some(w => w[0] === 'twin' && w[1] === twin.of) && twin.back, JSON.stringify(twin.list));

  // Studio: filter, tag, popover, "Not a problem".
  await page.evaluate(() => { isDatabaseUnavailable = false; switchView('dashboard'); switchAuthorTab('standalone'); });
  await page.selectOption('#author-status-filter', 'checks');
  await page.waitForSelector('[data-checks-open="standalone_9999999999999"]');
  const shown = await page.$$eval('.author-standalone-row', rows => rows.filter(r => r.style.display !== 'none').every(r => r.querySelector('.check-item')));
  check('Question bank: the filter shows only items with something to check', shown);
  await page.click('[data-checks-open="standalone_9999999999999"]');
  const n = await page.$$eval('#editor-checks-pop li', l => l.length);
  check('the tag opens the editor with the list', n === 2, await page.textContent('#editor-checks-pop'));
  await page.click('[data-check-ok="0"]');
  const after = await page.evaluate(() => ({ ok: currentCase.checksOk.length, left: editorWarnings.length, dirty: editorDirty }));
  check('"Not a problem": one fewer, kept in the item, to be saved', after.ok === 1 && after.left === n - 1 && after.dirty);
  await page.click('[data-check-reset]');
  check('"Show again" brings it back', await page.$$eval('#editor-checks-pop li', l => l.length) === n);
  await page.keyboard.press('Escape');
  await page.evaluate(() => { const el = document.getElementById('question-explanation-input'); el.innerHTML = 'The client weighs 70 kg (154 lb).'; el.dispatchEvent(new Event('input', { bubbles: true })); });
  await page.waitForTimeout(600);
  check('correcting the text removes its warning (before saving)', await page.evaluate(() => !editorWarnings.some(w => w.kind === 'convert') && editorWarnings.length === 1));
  check('students never see it', await page.evaluate(() => { startPlayer(currentCase); return !/to check|Not a problem/.test(document.getElementById('player-view').textContent); }));

  check('no page errors', !errors.length, errors.join(' | '));
  await browser.close();
  console.log(`\nIn the bank now: ${bank.length} thing(s) to check.\n${bank.map(b => `  ${b}`).join('\n')}`);
  console.log(failures ? `\n${failures} check(s) failed.` : '\nAll content warning checks passed.');
  process.exit(failures ? 1 : 0);
})();
