// Checks the editable figures and tables of the rationales:
//  - js/figure-kit.js draws every flow chart and timeline exactly as drafts/rationales/figkit.py did;
//  - every drawing opens in "Edit text", nothing changes when nothing is edited, and a change ends up in the picture;
//  - tables in the rationale: inserting one, adding a row, and what the student sees.
// Usage: serve the repo (python3 -m http.server 8765), then node tools/check-figures.js
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(execSync('npm root -g').toString().trim() + '/playwright'); }
const BASE = process.argv[2] || 'http://localhost:8765';
const DIR = path.join(__dirname, '..', 'files', 'rationale');
const files = fs.readdirSync(DIR).filter(f => f.endsWith('.svg')).map(f => [f, fs.readFileSync(path.join(DIR, f), 'utf8')]);
let failed = 0;
const check = (name, ok, more = '') => { if (!ok) failed++; console.log(`${ok ? 'ok   ' : 'FAIL '} ${name}${!ok && more ? `: ${more}` : ''}`); };

(async () => {
  const browser = await playwright.chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 950 } });
  await page.route(/supabase\.co/, r => r.abort());
  const errors = []; page.on('pageerror', e => errors.push(e.message));
  await page.goto(BASE + '/?studio'); await page.waitForFunction(() => typeof FigureEditor !== 'undefined' && window.NCLEX_CASES);

  const drawn = await page.evaluate(list => {
    const clean = s => s.replace(/<metadata[\s\S]*?<\/metadata>/g, '').replace(/ data-field="[^"]*"/g, '').replace(/&quot;/g, '"').replace(/&#x27;/g, "'");
    const parts = s => { const nums = []; return [clean(s).replace(/-?\d+(\.\d+)?/g, n => { nums.push(+n); return '#'; }), nums]; };
    let n = 0; const bad = [];
    list.forEach(([f, svg]) => {
      const spec = FigureEditor.specOf(svg); if (!spec) return;
      n++; const [a, x] = parts(svg), [b, y] = parts(FigureKit.draw(spec));
      const k = a === b && x.length === y.length ? x.findIndex((v, i) => Math.abs(v - y[i]) > 1.05) : 0;
      if (a !== b || k >= 0) bad.push(f);
    });
    return { n, bad };
  }, files);
  check(`${drawn.n} flow charts and timelines are drawn the same way in the studio`, drawn.n > 70 && !drawn.bad.length, drawn.bad.join(', '));

  const labels = await page.evaluate(list => {
    const none = [], moved = []; let n = 0, k = 0;
    list.forEach(([f, svg]) => {
      if (FigureEditor.specOf(svg)) return;
      n++; const d = FigureEditor.labelDrawing(svg); k += d.labels.length;
      if (!d.labels.length) none.push(f);
      const before = d.svg.outerHTML; d.labels.forEach((l, i) => d.set(i, l.text)); if (d.svg.outerHTML !== before) moved.push(f);
      d.close();
    });
    return { n, k, none, moved };
  }, files);
  check(`${labels.n} other drawings: ${labels.k} labels can be edited`, !labels.none.length, labels.none.join(', '));
  check('writing the same text again leaves a drawing as it was', !labels.moved.length, labels.moved.join(', '));

  // Painted illustrations are embedded in the drawing: they stay when a label is edited; a picture that would be fetched does not.
  const painted = await page.evaluate(() => {
    const jpg = 'data:image/jpeg;base64,/9j/4AAQSkZJRg==';
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 200" width="600" height="200"><rect width="600" height="200" fill="#fff"/><image x="0" y="0" width="200" height="150" href="${jpg}"/><image x="0" y="0" width="9" height="9" href="https://example.com/a.png"/><text x="300" y="60" font-size="15">Pannus</text></svg>`;
    const d = FigureEditor.labelDrawing(svg); d.set(0, 'Synovium'); const out = d.toString(); d.close();
    return { kept: out.includes(jpg), fetched: out.includes('example.com'), text: out.includes('>Synovium<'), again: FigureEditor.labelDrawing(out).svg.querySelectorAll('image').length };
  });
  check('an illustration inside a drawing stays when its labels are edited, and nothing is fetched', painted.kept && !painted.fetched && painted.text && painted.again === 1, JSON.stringify(painted));

  // A longer label stays inside its box in every drawing: nothing runs out of the picture.
  const out = await page.evaluate(list => {
    const bad = [];
    list.forEach(([f, svg]) => {
      if (FigureEditor.specOf(svg)) return;
      const d = FigureEditor.labelDrawing(svg);
      d.labels.forEach((l, i) => {
        d.set(i, `${l.text} and more`);
        const vb = d.svg.viewBox.baseVal, b = d.boundsOf(i), was = l.bounds;
        if (b.x < Math.min(-1, was.x - 1) || b.x + b.width > Math.max(vb.width + 1, was.x + was.width + 1)) bad.push(`${f}: ${l.text.slice(0, 30)}`);
        d.set(i, l.text);
      });
      d.close();
    });
    return bad;
  }, files);
  check('a longer label stays inside the picture', !out.length, `${out.length}: ${out.slice(0, 6).join(' | ')}`);

  // In the editor: a flow chart, a drawing and a table of a real case study.
  const find = await page.evaluate(() => {
    const hit = re => { for (const c of window.NCLEX_CASES) for (let i = 0; i < c.screens.length; i++) if (re.test(c.screens[i].question.explanation || '')) return [c.id, i]; };
    return { flow: hit(/u1c1-response\.svg/), label: hit(/b12-body\.svg/), table: hit(/class="rationale-table"/) };
  });
  const open = async ([id, i]) => {
    await page.evaluate(([id, i]) => { startEditor(structuredClone(window.NCLEX_CASES.find(c => c.id === id))); if (i) renderEditorStep(i); }, [id, i]);
    await page.waitForTimeout(300);
  };
  const rationale = () => page.evaluate(() => document.getElementById('question-explanation-input').innerHTML);

  await open(find.flow);
  let before = await rationale();
  await page.click('.explanation-group .figure-text-btn'); await page.waitForSelector('#figure-editor[open] textarea');
  await page.click('#figure-editor [data-fe="done"]');
  check('closing without a change keeps the rationale as it was', await rationale() === before);
  await page.click('.explanation-group .figure-text-btn'); await page.waitForSelector('#figure-editor[open] textarea');
  const boxes = await page.locator('#figure-editor textarea[data-key="0.0.head"]').count();
  await page.fill('#figure-editor textarea[data-key="0.0.head"]', '1. Recognize the outbreak early'); 
  await page.click('#figure-editor [data-fe="add"] >> nth=0');
  await page.click('#figure-editor [data-fe="done"]');
  let after = await page.evaluate(() => { const i = document.querySelector('#question-explanation-input figure img[data-original]'); return i && { t: FigureEditor.decode(i.src), h: i.closest('a').getAttribute('href') }; });
  check('a changed flow chart is stored in the rationale', boxes === 1 && after && /Recognize the outbreak early/.test(after.t) && after.h === '#figure');
  check('an edited figure survives saving and loading', await page.evaluate(() => { const h = document.getElementById('question-explanation-input').innerHTML; return sanitizeRichText(h) === h; }));
  check('the unsaved-changes marker is on', await page.evaluate(() => editorDirty));
  await page.click('.explanation-group .figure-text-btn'); await page.waitForSelector('#figure-editor[open] textarea');
  check('the changed text is there when it is opened again', await page.inputValue('#figure-editor textarea[data-key="0.0.head"]') === '1. Recognize the outbreak early');
  await page.click('#figure-editor [data-fe="original"]'); await page.click('#figure-editor [data-fe="done"]');
  check('Restore the original brings the first version back', await rationale() === before);

  await open(find.label);
  await page.click('.explanation-group .figure-text-btn'); await page.waitForSelector('#figure-editor[open] textarea');
  const last = page.locator('#figure-editor textarea[data-label]').nth(2); const word = await last.inputValue();
  await last.fill(word + ' TEST'); await page.click('#figure-editor [data-fe="done"]');
  after = await page.evaluate(() => { const i = document.querySelector('#question-explanation-input figure img[data-original]'); return i ? FigureEditor.decode(i.src) : ''; });
  check('a changed label of a drawing is stored', /TEST/.test(after));

  await open(find.table);
  const rows = await page.evaluate(() => { const t = document.querySelector('#question-explanation-input table.rationale-table'); document.getElementById('question-explanation-input').focus(); placeCaretInCell(t.rows[1].cells[0]); return t.rows.length; });
  await page.waitForSelector('#table-tools-bar:not(.hidden)');
  await page.click('[data-table-action="row-below"]'); await page.keyboard.type('New row');
  const t = await page.evaluate(() => { const t = document.querySelector('#question-explanation-input table.rationale-table'); return [t.rows.length, t.rows[2].textContent, t.rows[2].cells[0].getAttribute('style') === t.rows[1].cells[0].getAttribute('style')]; });
  check('a row added to a rationale table keeps its look', t[0] === rows + 1 && t[1] === 'New row' && t[2], JSON.stringify(t));
  await page.evaluate(() => { const e = document.getElementById('question-explanation-input'); e.focus(); const r = document.createRange(); r.selectNodeContents(e); r.collapse(false); getSelection().removeAllRanges(); getSelection().addRange(r); });
  const tables = await page.locator('#question-explanation-input table').count();
  // With the button at the very bottom of the window, the pop-up still fits in it.
  await page.evaluate(() => document.querySelector('.explanation-group .table-insert-btn').scrollIntoView({ block: 'end' }));
  await page.click('.explanation-group .table-insert-btn');
  const box = await page.evaluate(() => { const r = document.getElementById('table-size-picker').getBoundingClientRect(); return [r.top, r.bottom, innerHeight]; });
  check('the table pop-up stays inside the window', box[0] >= 0 && box[1] <= box[2], JSON.stringify(box));
  await page.click('#table-size-picker button[data-r="2"][data-c="3"]');
  check('Insert table works in the rationale', await page.locator('#question-explanation-input table').count() === tables + 1);

  // The student: the picture opens larger, also an edited one.
  const s = await browser.newPage({ viewport: { width: 1200, height: 900 } }); await s.route(/supabase\.co/, r => r.abort());
  s.on('pageerror', e => errors.push(e.message));
  await s.goto(`${BASE}/?case=${find.flow[0]}`); await s.waitForSelector('#player-view:not(.hidden)');
  await s.evaluate(i => { playerScores[i] = { score: 1, max: 1 }; currentPlayerStepIndex = i; renderPlayerStep(i); displayPlayerFeedback(i); document.getElementById('player-feedback-card').classList.remove('hidden'); }, find.flow[1]);
  await s.click('.feedback-explanation figure a'); await s.waitForSelector('#figure-viewer[open] img');
  check('a picture opens larger for the student', true);
  await s.keyboard.press('Escape'); check('Esc closes it', await s.locator('#figure-viewer[open]').count() === 0);
  check('no page errors', !errors.length, errors.join(' | '));
  await browser.close();
  console.log(failed ? `\n${failed} check(s) failed.` : '\nAll figure checks passed.');
  process.exit(failed ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
