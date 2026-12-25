/* The player inside the simulated EHR (ehr/, Stage 5: clinical judgment checkpoints).

   The EHR loads index.html?embed=checkpoint in a frame beside its chart and sends the checkpoint's
   questions as one item, with any answers saved earlier. The frame reports the answers back after every
   click, so nothing is lost if the student closes the panel, and says when the student finishes. Nothing
   is recorded by the practice site (source 'ehr'), and nothing is sent anywhere. Messages:
     EHR → frame  { cjlCheckpoint: true, item, mode: 'practice' | 'exam', review, saved: { answers, submitted, scores } }
     frame → EHR  { cjlCheckpointReady } · { cjlCheckpointState, state, done } · { cjlCheckpointClose } */

function checkpointState() {
  return { answers: playerAnswers, submitted: submittedAnswers, scores: playerScores, step: playerStepIndex };
}

function postCheckpoint(message) {
  window.parent.postMessage(JSON.parse(JSON.stringify(message)), window.location.origin);
}

function initCheckpointFrame() {
  document.body.classList.add('preview-frame', 'embed-frame');
  initPlayerEvents();
  initExamTimer(); // no time limit here, but the player's buttons are shared
  initCalculator();
  makeCalculatorDraggable();

  // Finishing the last question would open the results page: report to the EHR instead. Unanswered
  // questions score zero, as on the results page.
  loadResultsView = function () { // eslint-disable-line no-global-assign
    if (sessionConfig.isRemediation) { postCheckpoint({ cjlCheckpointClose: true }); return; }
    currentCase.screens.forEach((s, i) => {
      if (submittedAnswers[i]) return;
      submittedAnswers[i] = true;
      evaluateStepScore(i);
      if (!hasSelectedAnyAnswer(s.question, i)) playerScores[i].score = 0;
    });
    postCheckpoint({ cjlCheckpointState: true, state: checkpointState(), done: true });
  };

  // Every answer and submit is reported, after the player has handled the click.
  let timer = null;
  const report = () => { clearTimeout(timer); timer = setTimeout(() => { if (currentCase && !sessionConfig.isRemediation) postCheckpoint({ cjlCheckpointState: true, state: checkpointState(), done: false }); }, 60); };
  document.addEventListener('click', report);
  document.addEventListener('change', report);
  document.addEventListener('input', report);
  document.addEventListener('dragend', report);
  document.addEventListener('drop', report);

  window.addEventListener('message', e => {
    if (e.origin !== window.location.origin || !e.data || !e.data.cjlCheckpoint) return;
    const { item, mode, review, saved } = e.data;
    startPlayer(item, { mode: mode === 'exam' && !review ? 'test' : 'review', isRemediation: !!review, allowBacktrack: mode !== 'exam', source: 'ehr' });
    if (saved) {
      Object.assign(playerAnswers, saved.answers || {});
      if (!review) {
        Object.assign(submittedAnswers, saved.submitted || {});
        Object.assign(playerScores, saved.scores || {});
      }
    }
    if (review) item.screens.forEach((s, i) => evaluateStepScore(i));
    const first = review ? 0 : item.screens.findIndex((s, i) => !submittedAnswers[i]);
    renderPlayerStep(Math.max(0, first));
  });
  window.parent.postMessage({ cjlCheckpointReady: true }, window.location.origin);
}
