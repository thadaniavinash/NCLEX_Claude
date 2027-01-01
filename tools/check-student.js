// Checks what students meet in the player: the exam timer (js/exam-timer.js), feedback on highlight questions
// (js/scoring.js, js/player.js, the reasons in js/highlight-editor.js) and "Report a problem" (js/report-problem.js).
// The bank comes from cases-data.js; Supabase is blocked. Time is simulated.
// Usage: serve the repo (python3 -m http.server 8765), then node tools/check-student.js [base] [folder for screenshots]

const { execSync } = require('child_process');
let playwright;
try { playwright = require('playwright'); } catch { playwright = require(execSync('npm root -g').toString().trim() + '/playwright'); }
const BASE = process.argv[2] || 'http://localhost:8765';
const SHOTS = process.argv[3] || '';
const CASE = 'case_1786010000004'; // 6 screens; screen 6 is a highlight question
let failures = 0;
const check = (name, ok, detail = '') => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}${ok || detail === '' ? '' : ` - ${JSON.stringify(detail)}`}`); if (!ok) failures++; };

(async () => {
  const browser = await playwright.chromium.launch();
  const errors = [];
  const open = async (path, opts = {}) => {
    const ctx = await browser.newContext({ viewport: opts.phone ? { width: 390, height: 844 } : { width: 1360, height: 820 }, permissions: ['clipboard-read', 'clipboard-write'] });
    await ctx.route(/supabase\.co/, r => r.abort());
    const page = await ctx.newPage();
    page.setDefaultTimeout(8000);
    page.on('pageerror', e => errors.push(e.message));
    if (opts.clock) await page.clock.install({ time: new Date('2026-12-25T10:00:00Z') });
    await page.goto(`${BASE}/${path}`);
    await page.waitForFunction(() => document.querySelector('.view.active') && typeof caseStudies !== 'undefined' && caseStudies.length);
    return page;
  };
  const shot = async (page, name) => { if (SHOTS) await page.screenshot({ path: `${SHOTS}/${name}.png` }); };
  const isOpen = (page, id) => page.evaluate(i => document.getElementById(i).open, id);
  const clock = page => page.locator('#player-timer-value').textContent();
  const active = page => page.evaluate(() => document.querySelector('.view.active').id);
  // Fills the key of the screen on show and submits it, as a student under exam conditions would.
  const answer = page => page.evaluate(() => {
    const q = currentCase.screens[playerStepIndex].question;
    fillAnswerKeyForTest(q, playerStepIndex);
    document.getElementById('player-next-btn').click();
    document.getElementById('test-submit-confirm-btn').click();
  });
  const helper = page => page.evaluate(() => {
    window.fillAnswerKeyForTest = (q, i) => {
      const map = list => Object.fromEntries(list.map((x, k) => [k, x.correct === true]).filter(e => e[1]));
      playerAnswers[i] = /^highlight/.test(q.type) ? map(highlightPhrases(q)) : q.options && q.options.some(o => o.correct) ? map(q.options)
        : q.matrix ? Object.fromEntries(q.matrix.rows.map((r, k) => [k, r.correctIndices || r.correctIndex])) : { 0: 0, 1: 0 };
    };
  });

  /* ---- Exam timer ---- */
  let p = await open(`?case=${CASE}&mode=test`, { clock: true });
  await helper(p);
  check('exam link asks for a time before the clock starts', await isOpen(p, 'exam-start-dialog') && await p.locator('#player-timer').isHidden());
  check('2 minutes per question, time and a half, or none', JSON.stringify(await p.locator('.player-dialog-choice strong').allTextContents()) === '["12 minutes","18 minutes","No time limit"]');
  await shot(p, 't1-start');
  await p.click('#exam-start-go');
  await p.clock.runFor(60000);
  check('the clock counts down', /^1(1:0|0:5)\d$/.test(await clock(p)), await clock(p));
  await p.click('#player-timer-toggle');
  check('the time can be hidden', await p.locator('#player-timer-text').isHidden() && await p.locator('#player-timer-toggle').textContent() === 'Show time');
  await answer(p);
  check('the next question keeps the clock', await p.evaluate(() => playerStepIndex) === 1 && await p.locator('#player-timer').isVisible());
  await p.clock.runFor(365000);
  check('it comes back with 5 minutes left', await p.locator('#player-timer-text').isVisible() && /5 minutes remaining. The time is shown again./.test(await p.locator('#player-time-warning').textContent()) && await p.locator('#player-time-warning').isVisible());
  await shot(p, 't2-warning');
  const left = await p.evaluate(() => sessionConfig.timer.left);
  p.once('dialog', d => d.accept());
  await p.click('#player-quit-btn');
  check('quitting pauses the session', await active(p) === 'paused-view');
  await p.clock.runFor(100000);
  await p.click('#paused-continue-btn');
  check('the clock stood still while away', Math.abs(await p.evaluate(() => sessionConfig.timer.left) - left) < 3 && await p.locator('#player-timer').isVisible());
  await p.reload();
  await p.waitForSelector('#resume-modal:not(.hidden)');
  await helper(p);
  check('a reload offers to continue, with the time left', /remaining\./.test(await p.locator('#resume-modal-text').textContent()) && !await isOpen(p, 'exam-start-dialog'));
  await p.click('#resume-modal-continue-btn');
  check('... and goes on from there', Math.abs(await p.evaluate(() => sessionConfig.timer.left) - left) < 5 && await p.evaluate(() => playerStepIndex) === 1);
  await p.clock.fastForward(3600000);
  await p.clock.runFor(2000);
  check('time asleep does not count', await p.evaluate(() => sessionConfig.timer.left) > left - 10);
  await answer(p);
  await p.click('#player-next-btn'); // the "leave this question unanswered?" question is open when time runs out
  await p.clock.runFor(300000);
  check('time is up: a decision, over everything else', await isOpen(p, 'time-up-dialog') && await p.evaluate(() => document.getElementById('skip-question-modal').classList.contains('hidden')));
  check('it counts the answered questions', /answered 2 of 6 questions in 12 minutes/.test(await p.locator('#time-up-text').textContent()), await p.locator('#time-up-text').textContent());
  await shot(p, 't3-up');
  await p.keyboard.press('Escape');
  await p.keyboard.press('Escape');
  check('Esc does not skip the decision', await isOpen(p, 'time-up-dialog'));
  await p.click('#time-up-continue');
  check('finishing without the clock', await p.locator('#player-timer').isHidden() && await active(p) === 'player-view');
  for (let i = 0; i < 4; i++) await answer(p);
  check('the results say what was answered after time', await active(p) === 'results-view' && /Time ran out after 12 minutes\. 4 questions were answered after time\./.test(await p.locator('#results-time').textContent())
    && await p.locator('.breakdown-late').count() === 4, await p.locator('#results-time').textContent());
  await shot(p, 't4-results');
  await p.click('#results-review-answers-btn');
  check('no clock while reviewing answers', await p.locator('#player-timer').isHidden());
  await p.evaluate(() => loadResultsView());
  await p.click('#results-retry-btn');
  check('trying again asks for a time again', await isOpen(p, 'exam-start-dialog'));
  await p.keyboard.press('Escape');
  check('Cancel leaves without starting', await active(p) === 'paused-view' && !await isOpen(p, 'exam-start-dialog'));
  await p.click('#paused-continue-btn');
  check('... and the time is still asked later', await isOpen(p, 'exam-start-dialog'));
  await p.evaluate(() => switchView('home'));
  check('dialogs close when the page changes', !await isOpen(p, 'exam-start-dialog'));
  await p.evaluate(() => switchView('player'));
  check('... and come back with the player', await isOpen(p, 'exam-start-dialog'));
  await p.check('input[name="exam-time"][value="0"]');
  check('no limit: the button says Start', await p.locator('#exam-start-go').textContent() === 'Start');
  await p.click('#exam-start-go');
  check('no limit: no clock', await p.locator('#player-timer').isHidden());
  await p.context().close();

  p = await open(`?case=${CASE}&mode=test`, { clock: true, phone: true });
  await p.click('#exam-start-go');
  await p.clock.runFor(1000);
  check('phone: the clock fits in the header', await p.evaluate(() => {
    const bar = document.querySelector('.player-dark-bar').getBoundingClientRect();
    return [...document.querySelectorAll('.player-dark-bar button, .player-dark-bar span')].filter(x => x.getClientRects().length).every(x => { const r = x.getBoundingClientRect(); return r.right <= innerWidth && r.bottom <= bar.bottom + 1 && r.top >= bar.top - 1; });
  }));
  await shot(p, 't5-phone');
  await p.context().close();

  p = await open(`?case=${CASE}&mode=test&time=2`, { clock: true });
  await helper(p);
  check('a time set in the link leaves no choice', /set 2 minutes/.test(await p.locator('#exam-start-options').textContent()) && !await p.locator('.player-dialog-choice').count());
  await p.click('#exam-start-go');
  await p.evaluate(() => fillAnswerKeyForTest(currentCase.screens[0].question, 0));
  await p.clock.runFor(121000);
  check('an answer not yet submitted counts', /answered 1 of 6/.test(await p.locator('#time-up-text').textContent()));
  await p.click('#time-up-results');
  check('results straight from time up', await active(p) === 'results-view' && await p.evaluate(() => playerScores[0].score > 0 && playerScores[1].score === 0));
  await p.context().close();

  p = await open(`?case=${CASE}&mode=test&time=0`);
  check('&time=0: exam conditions without a question or a clock', !await isOpen(p, 'exam-start-dialog') && await p.locator('#player-timer').isHidden());
  await p.context().close();
  p = await open(`?case=${CASE}`);
  check('practice has no clock', !await isOpen(p, 'exam-start-dialog') && await p.locator('#player-timer').isHidden());
  check('nothing to report before feedback', await p.locator('#report-problem-btn').isHidden());
  const links = await p.evaluate(async id => {
    const code = itemShortCode(findBankItem(id));
    const req = parseOpenRequest(`https://thadaniavinash.github.io/?code=${code}&mode=test&time=18`);
    return [Platform.shareUrl(code, 'test', 12), Platform.shareUrl(code, 'test', ''), Platform.shareUrl(code, 'review', 12), (await Platform.resolve(code, 'test', '0')).url,
      (await Platform.resolve(Platform.shareUrl(code, 'test', 18))).url, (await Platform.resolve(code, 'test', '9x')).url, `${req.items.length} ${req.mode} ${req.time} ${req.unknown.length}`];
  }, CASE);
  check('links carry the time', links[0].endsWith('&mode=test&time=12') && links[1].endsWith('&mode=test') && !/mode|time/.test(links[2]) && links[3].endsWith('&mode=test&time=0')
    && links[4].endsWith('&mode=test&time=18') && links[5].endsWith('&mode=test'), links);
  check('a pasted front-door link opens from Home', links[6] === '1 test 18 0', links[6]);

  /* ---- Share dialog ---- */
  await p.evaluate(id => { switchView('home'); openShareDialog(findBankItem(id)); }, CASE);
  check('Share offers a time limit for the exam link', JSON.stringify(await p.locator('[data-share-time]').allTextContents()) === '["Student chooses","12 minutes","18 minutes","No limit"]');
  await p.click('[data-share-time="18"]');
  await p.click('[data-share-qr="test"]');
  await p.waitForSelector('#share-qr-code svg');
  check('... and puts it in the link', (await p.inputValue('#share-link-test')).endsWith('&mode=test&time=18') && !/time/.test(await p.inputValue('#share-link-review')));
  await p.click('[data-share-time="12"]');
  await p.waitForFunction(() => /time=12/.test(document.querySelector('#share-qr-code title')?.textContent || ''));
  check('the QR code follows', true);
  await shot(p, 's1-share');
  await p.context().close();

  /* ---- Highlight questions ---- */
  for (const phone of [false, true]) {
    p = await open(`?case=${CASE}`, { phone });
    await p.evaluate(() => { currentCase.screens[5].question.highlightReasons = currentCase.screens[5].question.highlightReasons || [{ phrase: 'The client no longer craves ice.', reason: 'Pica resolves as iron is replaced.' }]; renderPlayerStep(5); });
    const spans = p.locator('#player-view .highlight-span');
    for (const i of [0, 1, 2, 4, 5, 6, 7]) await spans.nth(i).click();
    if (!phone) {
      check('the count follows the highlights', await p.locator('.highlight-count').textContent() === '7 highlighted');
      await spans.nth(0).click();
      check('... both ways', await p.locator('.highlight-count').textContent() === '6 highlighted');
      await spans.nth(0).click();
      await shot(p, 'h1-answering');
    }
    await p.click('#player-submit-btn');
    const f = await p.evaluate(() => ({ heads: [...document.querySelectorAll('#feedback-findings h4')].map(h => h.textContent),
      nums: [...document.querySelectorAll('.highlight-span .hl-num')].map(n => n.textContent), list: [...document.querySelectorAll('#feedback-findings section .hl-num')].map(n => n.textContent).sort(),
      right: document.getElementById('player-findings-pane').contains(document.getElementById('player-feedback-card')),
      wide: document.getElementById('player-view').scrollWidth > innerWidth, badge: document.getElementById('feedback-result-badge').textContent, text: document.getElementById('feedback-findings').textContent }));
    check(`${phone ? 'phone: ' : ''}findings are grouped, missed first`, JSON.stringify(f.heads) === '["You missed 1","Not an answer, but you highlighted it","You found 6 of 7"]', f.heads);
    check(`${phone ? 'phone: ' : ''}numbers match the passage`, f.nums.length === 8 && JSON.stringify(f.nums.slice().sort()) === JSON.stringify(f.list), f);
    check(`${phone ? 'phone: ' : ''}feedback fills the right panel, reasons shown`, f.right && !f.wide && /Pica resolves/.test(f.text) && f.badge === 'Partially correct', f);
    await p.waitForTimeout(500); // smooth scrolling
    if (phone) check('phone: the result comes into view after Submit', await p.evaluate(() => { const r = document.querySelector('.feedback-header').getBoundingClientRect(); return r.top > 0 && r.bottom < innerHeight; }));
    await shot(p, phone ? 'h3-phone' : 'h2-feedback');
    if (phone) {
      const box = await p.locator('#report-problem-btn').boundingBox();
      check('phone: the list can be scrolled to its end', await p.evaluate(() => { document.getElementById('report-problem-btn').scrollIntoView(); const r = document.getElementById('report-problem-btn').getBoundingClientRect(); return r.bottom <= innerHeight && r.top > 0; }), box);
      await shot(p, 'h4-phone-end');
    } else {
      await p.evaluate(() => { submittedAnswers[4] = true; evaluateStepScore(4); renderPlayerStep(4); });
      check('the attribution line is under the feedback', /assisted by Claude.*ChatGPT.*guidance of the instructor\./.test(await p.textContent('#feedback-attribution')), await p.textContent('#feedback-attribution'));
      check('other questions keep feedback below the question', await p.evaluate(() => !document.getElementById('player-findings-pane').children.length && document.getElementById('feedback-findings').classList.contains('hidden') && document.getElementById('player-feedback-card').getClientRects().length > 0));
      await p.evaluate(() => renderPlayerStep(5));

      /* ---- Report a problem ---- */
      await p.click('#report-problem-btn');
      await p.click('#report-copy');
      check('a report needs a kind', /Choose what/.test(await p.locator('#report-status').textContent()));
      await p.check('input[name="report-kind"] >> nth=0');
      await p.fill('#report-text', 'Should the nails <count>?');
      await shot(p, 'r1-report');
      await p.click('#report-copy');
      await p.waitForFunction(() => document.getElementById('report-copy').textContent === 'Copied');
      const code = await p.evaluate(id => itemShortCode(findBankItem(id)), CASE);
      const copied = await p.evaluate(() => navigator.clipboard.readText());
      check('the copied message names the item, screen and problem', copied === `${code}, screen 6: The answer or rationale looks wrong. Should the nails <count>?`, copied);
      await p.click('#report-close');
      check('closing returns to the question', !await isOpen(p, 'report-dialog') && await active(p) === 'player-view');
    }
    await p.context().close();
  }
  // The limit message is shown in the page, and a stand-alone question has no screen number in its report.
  p = await open('');
  await p.evaluate(() => startLinkSession(standaloneQuestions.find(q => q.screens[0].question.type === 'highlight' && q.screens[0].question.maxCorrectSelections === 4), 'review'));
  for (let i = 0; i < 5; i++) await p.locator('#player-view .highlight-span').nth(i).click();
  check('too many: a message in the page', await p.locator('.highlight-count').textContent() === '4 of 4 highlighted' && /You can highlight 4/.test(await p.locator('#player-notice').textContent()) && await p.locator('#player-notice').isVisible());
  await p.click('.highlight-clear');
  check('Clear removes every highlight', await p.locator('.highlight-span.selected').count() === 0 && await p.locator('.highlight-count').textContent() === '0 of 4 highlighted' && await p.locator('.highlight-clear').isDisabled());
  await p.locator('#player-view .highlight-span').nth(0).click();
  await p.click('#player-submit-btn');
  await p.click('#report-problem-btn');
  check('a stand-alone report has no screen number', /^Q-[A-Z0-9]{5}: /.test(await p.locator('#report-message').textContent()));
  await p.click('#report-close');

  /* ---- Reasons in the editor ---- */
  await p.evaluate(id => { document.querySelectorAll('.toast').forEach(t => t.remove()); startEditor(findBankItem(id)); }, CASE);
  await p.evaluate(() => { document.querySelectorAll('.step-nav-item')[5].click(); });
  await p.waitForSelector('#highlight-reasons summary');
  await p.click('#highlight-reasons summary');
  check('the editor lists a reason field per phrase', await p.locator('[data-hl-reason]').count() === 10);
  await p.locator('[data-hl-reason]').nth(3).fill('A new reason.');
  check('a typed reason is stored with its phrase', await p.evaluate(() => { const q = highlightEditorState.q; return highlightReasonFor(q, highlightPhrases(q)[3].text); }) === 'A new reason.');
  await shot(p, 'e1-editor');
  await p.evaluate(() => { document.activeElement.blur(); const m = document.querySelectorAll('#highlight-tab-text-input mark')[3]; m.textContent = 'Menstrual periods are still heavy.'; highlightEdited(); });
  check('rewording a phrase keeps its reason', await p.evaluate(() => { const q = highlightEditorState.q; return highlightReasonFor(q, 'Menstrual periods are still heavy.'); }) === 'A new reason.');
  await p.context().close();

  /* ---- Bow-tie tiles: the whole text shows, in the lists and in the diagram ---- */
  for (const phone of [false, true]) {
    p = await open('index.html', { phone });
    const cut = await p.evaluate(() => {
      const bad = [];
      const spills = el => {
        const range = document.createRange();
        range.selectNodeContents(el);
        const text = range.getBoundingClientRect();
        const box = el.closest('.bowtie-target-zone, .bowtie-home-slot').getBoundingClientRect();
        return text.top < box.top - 0.5 || text.bottom > box.bottom + 0.5 || text.left < box.left - 0.5 || text.right > box.right + 0.5;
      };
      const box = document.createElement('div');
      box.className = 'theme-locked-light';
      box.style.cssText = `position:absolute; top:0; left:0; width:${innerWidth > 768 ? 440 : innerWidth - 32}px`;
      document.body.appendChild(box);
      let tiles = 0;
      [...caseStudies, ...standaloneQuestions].forEach(item => item.screens.forEach((s, i) => {
        const q = s.question;
        if (q.type !== 'bowtie') return;
        const longest = list => list.map(x => x.text).sort((x, y) => y.length - x.length);
        const a = longest(q.bowtieActions), m = longest(q.bowtieParams);
        [{}, { action0: a[0], action1: a[1], condition: longest(q.bowtieConditions)[0], param0: m[0], param1: m[1] }].forEach(answers => {
          box.innerHTML = '';
          renderPlayerBowtie(q, 0, box, false, answers);
          box.querySelectorAll('.bowtie-drag-item').forEach(el => { tiles++; if (spills(el)) bad.push(`${item.id} screen ${i + 1}: ${el.textContent}`); });
        });
      }));
      box.remove();
      return { tiles, bad };
    });
    check(`no bow-tie tile cuts off its text (${phone ? 'phone' : 'narrow window'}, ${cut.tiles} tiles)`, cut.tiles > 0 && !cut.bad.length, cut.bad.slice(0, 5));
    await p.context().close();
  }

  /* ---- Chart tabs: every tab of every case can be reached on a laptop ---- */
  p = await open(`index.html?case=${CASE}`);
  await p.waitForSelector('#player-view.active');
  for (const width of [1280, 1440]) {
    await p.setViewportSize({ width, height: 800 });
    const hidden = await p.evaluate(() => caseStudies.flatMap(item => item.screens.flatMap((s, i) => {
      renderPlayerTabs(s.leftContent.tabs);
      const bar = document.getElementById('player-chart-tabs');
      const edge = bar.getBoundingClientRect().right + 1;
      return bar.offsetWidth && [...bar.children].every(b => b.getBoundingClientRect().right <= edge) ? [] : [`${item.title} screen ${i + 1}`];
    })));
    check(`every chart tab can be reached at ${width} px`, !hidden.length, hidden.slice(0, 5));
  }
  await p.context().close();

  /* ---- Every item sits in a unit or NCLEX topic that the lists offer ---- */
  p = await open('index.html');
  const lost = await p.evaluate(() => {
    const box = document.createElement('select');
    const offered = course => { box.innerHTML = unitOptionsHTML(course); return [...box.options].map(o => o.value); };
    return [...caseStudies, ...standaloneQuestions].filter(i => !offered(i.course || 'Others').includes(i.unit)).map(i => `${i.title}: ${i.course} / ${i.unit}`);
  });
  check('every item is in a listed unit or NCLEX topic', !lost.length, lost.slice(0, 5));
  await p.context().close();

  check('no page errors', !errors.length, errors);
  await browser.close();
  console.log(failures ? `\n${failures} failed` : '\nAll passed');
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
