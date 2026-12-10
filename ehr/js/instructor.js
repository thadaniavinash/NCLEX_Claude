/* "Run this assignment" (ehr/?case=<id>&run=1): the instructor chooses who moves the clock, shares the
   link, and in class-paced mode moves the whole class from time point to time point. Writing the class
   clock needs an author account (the same sign-in as the studio). */

const run = { scenario: null, session: null, error: '', busy: false, timer: null, timerMinutes: 20, timerOn: false, timerEndsAt: null };

function runModeKey() { return `cjl_ehr_run_mode_${run.scenario.id}`; }
function runSessionKey() { return `cjl_ehr_run_session_${run.scenario.id}`; }
function getRunMode() { try { return localStorage.getItem(runModeKey()) || 'class'; } catch (e) { return 'class'; } }
function setRunMode(mode) { try { localStorage.setItem(runModeKey(), mode); } catch (e) {} }
function storedSessionCode() { try { return localStorage.getItem(runSessionKey()); } catch (e) { return null; } }
function storeSessionCode(code) { try { code ? localStorage.setItem(runSessionKey(), code) : localStorage.removeItem(runSessionKey()); } catch (e) {} }

function studentBase() {
  return /github\.io$/.test(window.location.hostname) || isLocalhost()
    ? `${window.location.origin}${window.location.pathname}` : EHR_SITE_URL;
}

function studentLink(classCode) {
  return `${studentBase()}?case=${encodeURIComponent(run.scenario.id)}${classCode ? `&class=${classCode}` : ''}`;
}

async function startInstructor(scenario) {
  run.scenario = scenario;
  document.title = `Run this assignment · ${scenario.title} · ${EHR_APP_NAME}`;
  const code = storedSessionCode();
  if (code && getRunMode() === 'class') {
    try {
      const row = await fetchClassSession(code);
      run.session = row && row.scenario_id === scenario.id ? row : null;
      if (!run.session) storeSessionCode(null);
    } catch (e) {
      run.session = { code, scenario_id: scenario.id, time_point: 0, unsynced: true };
      run.error = 'The class clock can’t be reached right now. The codes below still work offline.';
    }
  }
  renderInstructor();
}

function canRunClass() {
  return isAdminLoggedIn || isLocalhost();
}

function renderInstructor() {
  const s = run.scenario;
  const mode = getRunMode();
  const app = document.getElementById('app');
  app.innerHTML = `
    <header class="ehr-top">
      <a class="ehr-brand" href="./"><span><span class="ehr-brand-name">${EHR_APP_NAME}</span><span class="ehr-brand-sub">Simulated EHR · instructor</span></span></a>
      <div class="ehr-assignment">${escapeHTML(s.course)} · ${escapeHTML(s.title)}</div>
      <span class="ehr-saved">${isAdminLoggedIn ? 'Signed in as an author' : isLocalhost() ? 'Local preview' : 'Not signed in'}</span>
    </header>
    <main class="page-narrow" id="ehr-main" tabindex="-1">
      <div class="ehr-page-head"><h1>Run this assignment</h1><span class="ehr-muted">${escapeHTML(s.summary || '')}</span></div>
      ${s.draft ? `<details class="notice notice-warn draft-note"><summary>This scenario is a draft${s.authorReview ? ' (notes to review)' : ''}</summary>${s.authorReview ? `<p>${escapeHTML(s.authorReview)}</p>` : ''}</details>` : ''}
      <section class="card">
        <h2>Who moves the clock?</h2>
        <div class="choice-grid" role="radiogroup" aria-label="Who moves the clock">
          <button type="button" class="choice" role="radio" aria-checked="${mode === 'class'}" data-run-mode="class"><strong>Class-paced</strong><span>You move everyone to the next time point from the front of the room. Best for working through the patient together, with discussion at each change.</span></button>
          <button type="button" class="choice" role="radio" aria-checked="${mode === 'self'}" data-run-mode="self"><strong>Self-paced</strong><span>Each student moves on when ready. Best for homework, lab time or catching up.</span></button>
        </div>
      </section>
      ${mode === 'self' ? selfPacedPanel() : classPacedPanel()}
      <section class="card"><h2>After the shift</h2><p>Students make a submission file (PDF) with “Finish the shift” and hand it in, for example on the course site. Open the files on the review page to score them against the answer key and rate the written work.</p>
        <div class="link-row"><a class="btn btn-quiet" href="?review=1">Review submissions</a></div></section>
      <section class="card"><h2>Time points</h2><ol class="new-list">${s.timePoints.map(tp => `<li><strong>${escapeHTML(tp.time)}</strong> · ${escapeHTML(tp.title)}: ${escapeHTML(tp.brief)}</li>`).join('')}</ol></section>
    </main>`;
  app.querySelector('#ehr-main').addEventListener('click', onRunClick);
  app.querySelector('#ehr-main').addEventListener('submit', onRunSubmit);
  app.querySelector('#ehr-main').addEventListener('change', onRunChange);
  drawQr();
}

function linkBlock(url, label) {
  return `<div class="field"><span class="field-label">${label}</span>
    <div class="link-row"><input readonly value="${escapeHTML(url)}" aria-label="${label}"><button type="button" class="btn" data-copy="${escapeHTML(url)}">Copy</button><a class="btn btn-quiet" href="${escapeHTML(url)}" target="_blank" rel="noopener">Open</a></div></div>
    <div class="qr-box" data-qr="${escapeHTML(url)}" aria-label="QR code for the link"></div>`;
}

function selfPacedPanel() {
  return `<section class="card"><h2>Self-paced link</h2>
    <p>Share this link (or the QR code). Each student moves the chart time with “Go to …” when they are ready; their place is kept in their own browser.</p>
    ${linkBlock(studentLink(null), 'Student link')}</section>`;
}

function signInPanel() {
  return `<section class="card"><h2>Sign in to run the class clock</h2>
    <p>Moving the class clock needs your author account (the same as the studio).</p>
    <form class="dialog-body" style="padding:0" data-form="signin">
      <label class="field"><span class="field-label">Email</span><input name="email" type="email" autocomplete="username" required></label>
      <label class="field"><span class="field-label">Password</span><input name="password" type="password" autocomplete="current-password" required></label>
      <p class="ehr-subtle" role="alert">${escapeHTML(run.error)}</p>
      <div><button class="btn btn-primary" ${run.busy ? 'disabled' : ''}>Sign in</button></div>
    </form></section>`;
}

function classPacedPanel() {
  if (!canRunClass()) return signInPanel();
  const s = run.scenario;
  if (!run.session) {
    return `<section class="card"><h2>Start a class session</h2>
      <p>A class session gets its own code. Students open its link at the start of class and their charts follow your clock.</p>
      ${run.error ? `<div class="notice notice-warn" role="alert">${escapeHTML(run.error)}</div>` : ''}
      <div><button type="button" class="btn btn-primary" data-run="create" ${run.busy ? 'disabled' : ''}>Start a class session</button></div></section>`;
  }
  const tp = run.session.time_point;
  const now = s.timePoints[tp];
  const next = s.timePoints[tp + 1];
  const code = run.session.code;
  const timerText = run.timerOn && run.timerEndsAt ? ` (next move at ${new Date(run.timerEndsAt).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })})` : '';
  return `<section class="class-clock" id="class-clock">
      <div class="card-head">
        <div><span class="ehr-clock-label">Class chart time · session ${escapeHTML(code)}</span><div class="class-clock-now">Day ${now.day} · ${escapeHTML(now.time)}</div></div>
        <div class="link-row">
          ${next ? `<button type="button" class="btn btn-light" data-run="advance" ${run.busy ? 'disabled' : ''}>Move class to ${escapeHTML(next.time)} →</button>` : '<span class="ehr-clock-mode">Last time point</span>'}
          <button type="button" class="btn btn-on-dark" data-run="projector">Projector view</button>
        </div>
      </div>
      ${run.error ? `<div class="notice notice-warn" role="alert">${escapeHTML(run.error)}</div>` : ''}
      <div class="class-steps">${s.timePoints.map((p, i) => `<div class="class-step ${i < tp ? 'is-done' : i === tp ? 'is-now' : ''}"><strong>${escapeHTML(p.time)}</strong><span>${escapeHTML(p.title)}</span><span>${i < tp ? 'Done' : i === tp ? 'Now' : 'Locked'}</span></div>`).join('')}</div>
      ${next ? `<div><span class="ehr-clock-label">No internet in the room? Students choose “Enter code” and type</span><div class="big-code">${classUnlockCode(code, s.id, tp + 1)}</div><span class="ehr-clock-label">to move to ${escapeHTML(next.time)}.</span></div>` : ''}
      <div class="class-notes">
        <div><b>How students join.</b> They open the class link below or scan its QR code. Their screens follow your clock within about ${Math.round(CLASS_POLL_MS / 1000)} seconds.</div>
        <div><b>What is sent.</b> Only this session’s chart time is saved online. Nothing about any student is sent or stored, so this screen can’t show who has finished: ask for a show of hands, or use the timer.</div>
      </div>
      <div class="class-timer">
        <label><input type="checkbox" data-run-timer ${run.timerOn ? 'checked' : ''}> Move the class automatically every</label>
        <input type="number" min="1" max="120" value="${run.timerMinutes}" data-run-minutes aria-label="Minutes per time point">
        <span>minutes${escapeHTML(timerText)}</span>
      </div>
    </section>
    <section class="card"><h2>Class link</h2>
      ${linkBlock(studentLink(code), 'Class link')}
      <div><button type="button" class="btn btn-quiet" data-run="new-session">End this session and start a new one</button></div>
    </section>`;
}

async function drawQr() {
  const boxes = document.querySelectorAll('[data-qr]');
  if (!boxes.length) return;
  try {
    await loadQr();
    boxes.forEach(box => {
      const qr = qrcode(0, 'M');
      qr.addData(box.dataset.qr);
      qr.make();
      box.innerHTML = qr.createSvgTag({ cellSize: 4, margin: 8, scalable: false, title: 'QR code for the student link' });
    });
  } catch (e) {
    boxes.forEach(box => { box.textContent = 'The QR code could not be made. Share the link instead.'; });
  }
}

function loadQr() {
  if (typeof qrcode === 'function') return Promise.resolve();
  return new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = '../js/vendor/qrcode.js';
    script.onload = resolve;
    script.onerror = reject;
    document.head.appendChild(script);
  });
}

async function onRunClick(e) {
  const modeBtn = e.target.closest('[data-run-mode]');
  if (modeBtn) { setRunMode(modeBtn.dataset.runMode); run.error = ''; renderInstructor(); return; }
  const copy = e.target.closest('[data-copy]');
  if (copy) {
    try { await navigator.clipboard.writeText(copy.dataset.copy); toast('Link copied.'); } catch (err) { toast('Select the link and copy it.'); }
    return;
  }
  const btn = e.target.closest('[data-run]');
  if (!btn) return;
  const action = btn.dataset.run;
  if (action === 'create') await createSession();
  if (action === 'advance') await advanceClass();
  if (action === 'projector') toggleProjector();
  if (action === 'new-session') {
    stopRunTimer();
    storeSessionCode(null);
    run.session = null;
    await createSession();
  }
}

function onRunChange(e) {
  if (e.target.matches('[data-run-minutes]')) {
    run.timerMinutes = Math.max(1, Math.min(120, parseInt(e.target.value, 10) || 20));
    if (run.timerOn) startRunTimer();
  }
  if (e.target.matches('[data-run-timer]')) {
    if (e.target.checked) startRunTimer(); else stopRunTimer();
    renderInstructor();
  }
}

async function onRunSubmit(e) {
  if (e.target.dataset.form !== 'signin') return;
  e.preventDefault();
  run.busy = true;
  run.error = '';
  renderInstructor();
  const form = e.target;
  const result = await signInAdmin(form.email.value.trim(), form.password.value);
  run.busy = false;
  run.error = result.ok ? '' : result.message;
  renderInstructor();
}

async function authToken() {
  if (isAdminLoggedIn) return getAdminAccessToken();
  return null; // local preview: the anonymous key (the database refuses unless set up for it)
}

async function createSession() {
  run.busy = true;
  run.error = '';
  renderInstructor();
  try {
    run.session = await createClassSession(run.scenario.id, await authToken());
    storeSessionCode(run.session.code);
  } catch (err) {
    run.error = err.message;
  }
  run.busy = false;
  renderInstructor();
}

async function advanceClass() {
  if (!run.session) return;
  const next = run.session.time_point + 1;
  if (next >= run.scenario.timePoints.length) return;
  run.busy = true;
  renderInstructor();
  try {
    run.session = await setClassTimePoint(run.session.code, next, await authToken());
    run.error = '';
  } catch (err) {
    // Move on screen anyway, so the unlock code for the following time point is shown.
    run.session = { ...run.session, time_point: next, unsynced: true };
    run.error = `${err.message} Students can still move with the code.`;
  }
  run.busy = false;
  if (run.timerOn) {
    if (run.session.time_point >= run.scenario.timePoints.length - 1) stopRunTimer(); else startRunTimer();
  }
  renderInstructor();
  toast(`Class moved to ${run.scenario.timePoints[run.session.time_point].time}.`);
}

function startRunTimer() {
  clearTimeout(run.timer);
  run.timerOn = true;
  run.timerEndsAt = Date.now() + run.timerMinutes * 60000;
  run.timer = setTimeout(() => advanceClass(), run.timerMinutes * 60000);
}

function stopRunTimer() {
  clearTimeout(run.timer);
  run.timerOn = false;
  run.timerEndsAt = null;
}

function toggleProjector() {
  const on = !document.body.classList.contains('projector');
  document.body.classList.toggle('projector', on);
  const panel = document.getElementById('class-clock');
  if (on && panel && panel.requestFullscreen) panel.requestFullscreen().catch(() => {});
  if (!on && document.fullscreenElement) document.exitFullscreen().catch(() => {});
}

document.addEventListener('fullscreenchange', () => {
  if (!document.fullscreenElement) document.body.classList.remove('projector');
});
