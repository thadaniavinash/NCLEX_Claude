/* Time limit for sessions under exam conditions (mode 'test').

   Before the first question the student picks a time (2 minutes per question, time and a half, or no
   limit), unless the shared link sets one (&time=12 minutes, &time=0 none; js/share-link.js). The clock
   sits beside the question number, can be hidden, and comes back near the end. It runs only while the
   player is on screen, so quitting or closing the page stops it; the time left is saved with the answers
   (js/attempts.js). When time is up the student sees the results or finishes without the clock, and the
   results show which questions were answered after time. Practice sessions and EHR checkpoints have none.

   sessionConfig.examTime: minutes from the link, 0 = no limit, null = the student chooses.
   sessionConfig.timer: { limit, left (seconds), hidden, warned, off, upStep, upAnswer, done }. */

const EXAM_SECONDS_PER_QUESTION = 120;
const EXAM_SLEEP_MS = 120000; // a longer gap between ticks means the device was asleep: not counted

let examTickTimer = null;
let examLastTick = 0;
let examTicksSinceSave = 0;
let examWarningTimer = null;

// "12" -> 12, "0" -> 0, anything else -> null (the student chooses).
function examTimeParam(value) {
  return /^\d{1,3}$/.test(String(value == null ? '' : value).trim()) ? Number(value) : null;
}

// The two suggested limits, in minutes, for a number of questions.
function examMinutes(questions) {
  const standard = Math.max(1, Math.round(questions * EXAM_SECONDS_PER_QUESTION / 60));
  return { standard, extra: Math.ceil(standard * 1.5) };
}

function minutesText(n) {
  return `${n} minute${n === 1 ? '' : 's'}`;
}

function examClockText(seconds) {
  const s = Math.max(0, Math.ceil(seconds));
  const h = Math.floor(s / 3600);
  const m = Math.floor(s % 3600 / 60);
  const two = n => String(n).padStart(2, '0');
  return h ? `${h}:${two(m)}:${two(s % 60)}` : `${m}:${two(s % 60)}`;
}

function examClockRunning() {
  const t = sessionConfig && sessionConfig.timer;
  return !!(t && !t.off && !t.done && t.left > 0 && sessionConfig.mode === 'test' && !sessionConfig.isRemediation);
}

/* ---- Before the exam ---- */

function askExamTime() {
  if (sessionConfig.mode !== 'test' || sessionConfig.isRemediation) return;
  if (sessionConfig.examTime === 0) return;
  sessionConfig.awaitingTime = true;
  const count = currentCase.screens.length;
  const fixed = sessionConfig.examTime;
  const { standard, extra } = examMinutes(count);
  document.getElementById('exam-start-text').textContent =
    `${currentCase.title || 'Exam'} · ${count} question${count === 1 ? '' : 's'}. No feedback until the end.`;
  const option = (value, title, text, checked) => `
    <label class="player-dialog-choice"><input type="radio" name="exam-time" value="${value}"${checked ? ' checked' : ''}>
      <span><strong>${title}</strong><small>${text}</small></span></label>`;
  document.getElementById('exam-start-options').innerHTML = fixed
    ? `<p>Your instructor set <strong>${minutesText(fixed)}</strong>. The clock starts when you press the button.</p>`
    : `<fieldset><legend>Time</legend>
        ${option(standard, minutesText(standard), '2 minutes per question, close to the NCLEX® pace', true)}
        ${option(extra, minutesText(extra), 'Extra time (one and a half times)', false)}
        ${option(0, 'No time limit', 'Exam conditions without a clock', false)}
      </fieldset>`;
  updateExamStartButton();
  const dialog = document.getElementById('exam-start-dialog');
  if (!dialog.open) dialog.showModal();
}

function chosenExamMinutes() {
  if (sessionConfig.examTime) return sessionConfig.examTime;
  const checked = document.querySelector('input[name="exam-time"]:checked');
  return checked ? Number(checked.value) : 0;
}

function updateExamStartButton() {
  document.getElementById('exam-start-go').textContent = chosenExamMinutes() ? 'Start the clock' : 'Start';
}

function beginExam() {
  const minutes = chosenExamMinutes();
  sessionConfig.awaitingTime = false;
  document.getElementById('exam-start-dialog').close();
  sessionConfig.timer = minutes ? { limit: minutes * 60, left: minutes * 60 } : { limit: 0, left: 0, off: true };
  runExamClock();
  saveCurrentAttempt();
}

function cancelExamStart() {
  document.getElementById('exam-start-dialog').close();
  leaveSession();
}

/* ---- The clock ---- */

// Continues a saved exam. Exams saved before there was a clock go on without one.
function restoreExamTimer(attempt) {
  sessionConfig.awaitingTime = false;
  const dialog = document.getElementById('exam-start-dialog');
  if (dialog.open) dialog.close();
  if (sessionConfig.mode !== 'test') return;
  if (attempt.timer) {
    sessionConfig.timer = Object.assign({}, attempt.timer);
    runExamClock();
  } else if (!answeredCount(attempt) && !attempt.step) {
    askExamTime();
  }
}

function runExamClock() {
  clearInterval(examTickTimer);
  examLastTick = Date.now();
  examTicksSinceSave = 0;
  renderExamClock();
  if (examClockRunning()) examTickTimer = setInterval(examTick, 1000);
  else if (examTimeIsUp()) showTimeUp();
}

function examTimeIsUp() {
  const t = sessionConfig && sessionConfig.timer;
  return !!(t && t.limit && t.left <= 0 && !t.off && !t.done && !sessionConfig.isRemediation);
}

function examTick() {
  const now = Date.now();
  const gap = now - examLastTick;
  examLastTick = now;
  if (!examClockRunning()) { clearInterval(examTickTimer); renderExamClock(); return; }
  if (!document.getElementById('player-view').classList.contains('active')) return; // the student left the exam
  if (gap <= 0 || gap > EXAM_SLEEP_MS) return;
  const t = sessionConfig.timer;
  t.left = Math.max(0, t.left - gap / 1000);
  const warnAt = t.limit >= 600 ? 300 : t.limit >= 180 ? 60 : 30;
  if (!t.warned && t.left > 0 && t.left <= warnAt) {
    t.warned = true;
    const again = t.hidden ? ' The time is shown again.' : '';
    t.hidden = false;
    showExamWarning(`${warnAt >= 60 ? minutesText(warnAt / 60) : `${warnAt} seconds`} remaining.${again}`);
  }
  renderExamClock();
  if (++examTicksSinceSave >= 10) { examTicksSinceSave = 0; saveCurrentAttempt(); }
  if (t.left <= 0) { clearInterval(examTickTimer); showTimeUp(); }
}

function renderExamClock() {
  const box = document.getElementById('player-timer');
  const t = sessionConfig && sessionConfig.timer;
  const show = !!(t && t.limit && !t.off && !t.done && !sessionConfig.isRemediation);
  box.classList.toggle('hidden', !show);
  if (!show) { hideExamWarning(); return; }
  document.getElementById('player-timer-text').classList.toggle('hidden', !!t.hidden);
  document.getElementById('player-timer-value').textContent = examClockText(t.left);
  document.getElementById('player-timer-toggle').textContent = t.hidden ? 'Show time' : 'Hide time';
}

function showExamWarning(text) {
  const bar = document.getElementById('player-time-warning');
  bar.textContent = text;
  bar.classList.remove('hidden');
  clearTimeout(examWarningTimer);
  examWarningTimer = setTimeout(hideExamWarning, 20000);
}

function hideExamWarning() {
  clearTimeout(examWarningTimer);
  document.getElementById('player-time-warning').classList.add('hidden');
}

/* ---- Time is up ---- */

function examAnswerText(idx) {
  return JSON.stringify(playerAnswers[idx] || null);
}

function showTimeUp() {
  const t = sessionConfig.timer;
  if (t.upStep === undefined) {
    t.upStep = playerStepIndex;
    t.upAnswer = examAnswerText(playerStepIndex);
  }
  renderExamClock();
  saveCurrentAttempt();
  closeTestSubmitModal();
  closeSkipQuestionModal();
  const total = currentCase.screens.length;
  const answered = currentCase.screens.filter((s, i) => (submittedAnswers[i] || i === playerStepIndex) && hasSelectedAnyAnswer(s.question, i)).length;
  document.getElementById('time-up-text').innerHTML =
    `You answered <strong>${answered} of ${total} question${total === 1 ? '' : 's'}</strong> in ${minutesText(Math.round(t.limit / 60))}. Your answers are saved.`;
  const dialog = document.getElementById('time-up-dialog');
  if (!dialog.open) dialog.showModal();
}

// The answer on screen counts, even though it was not submitted.
function finishAtTimeUp() {
  document.getElementById('time-up-dialog').close();
  const step = currentCase.screens[playerStepIndex];
  if (!submittedAnswers[playerStepIndex] && hasSelectedAnyAnswer(step.question, playerStepIndex)) {
    submittedAnswers[playerStepIndex] = true;
    evaluateStepScore(playerStepIndex);
  }
  loadResultsView();
}

function continueWithoutClock() {
  document.getElementById('time-up-dialog').close();
  sessionConfig.timer.off = true;
  renderExamClock();
  saveCurrentAttempt();
}

// Exams never go back, so everything answered from the question on screen onwards came after time
// (the question itself only if its answer changed).
function answeredAfterTime(idx) {
  const t = sessionConfig.timer;
  if (!t || t.upStep === undefined || !hasSelectedAnyAnswer(currentCase.screens[idx].question, idx)) return false;
  return idx > t.upStep || (idx === t.upStep && examAnswerText(idx) !== t.upAnswer);
}

// The line under the score on the results page ('' when the session had no limit).
function examTimeSummary() {
  const t = sessionConfig.timer;
  if (!t || !t.limit || sessionConfig.mode !== 'test') return '';
  if (t.upStep === undefined) return `Time used: ${examClockText(t.limit - t.left)} of ${examClockText(t.limit)}`;
  const late = currentCase.screens.filter((s, i) => answeredAfterTime(i)).length;
  return `Time ran out after ${minutesText(Math.round(t.limit / 60))}.` + (late ? ` ${late} question${late === 1 ? ' was' : 's were'} answered after time.` : '');
}

/* ---- Wiring ---- */

// Called by switchView: dialogs never stay open over another page; coming back shows them again.
function examTimerOnView(viewId) {
  if (viewId !== 'player') {
    document.querySelectorAll('dialog.player-dialog[open]').forEach(d => d.close());
    return;
  }
  if (sessionConfig && sessionConfig.awaitingTime) askExamTime();
  else if (examTimeIsUp()) showTimeUp();
}

function initExamTimer() {
  document.getElementById('exam-start-options').addEventListener('change', updateExamStartButton);
  document.getElementById('exam-start-go').addEventListener('click', beginExam);
  document.getElementById('exam-start-cancel').addEventListener('click', cancelExamStart);
  document.getElementById('exam-start-dialog').addEventListener('cancel', e => { e.preventDefault(); cancelExamStart(); });
  // Esc must not leave an exam whose time is up without a decision.
  const timeUp = document.getElementById('time-up-dialog');
  timeUp.addEventListener('cancel', e => e.preventDefault());
  timeUp.addEventListener('keydown', e => { if (e.key === 'Escape') e.preventDefault(); });
  document.getElementById('time-up-results').addEventListener('click', finishAtTimeUp);
  document.getElementById('time-up-continue').addEventListener('click', continueWithoutClock);
  document.getElementById('player-timer-toggle').addEventListener('click', () => {
    sessionConfig.timer.hidden = !sessionConfig.timer.hidden;
    renderExamClock();
  });
}
