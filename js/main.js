/* App start-up and view routing. Loaded last, after every other script has defined its functions. */

/* ================= INITIALIZATION & ROUTING ================= */
async function initApp() {
  // The editor's live preview loads this page in a frame: player only, content arrives by message.
  if (new URLSearchParams(window.location.search).get('preview') === '1') {
    initPreviewFrame();
    return;
  }
  // The simulated EHR's clinical judgment checkpoints (ehr/): player only, content arrives by message.
  if (new URLSearchParams(window.location.search).get('embed') === 'checkpoint') {
    initCheckpointFrame();
    return;
  }

  initTheme();
  initRouter();
  initAppShell();
  initAccount();

  const [, access] = await Promise.all([loadAllData(), Platform.load()]);
  studentPortalOpen = Platform.startPageOpen(access, 'nclex');
  initDashboardEvents();
  initSessionBuilder();
  initEditorEvents();
  initPlayerEvents();
  initResultsEvents();
  initExamTimer();
  initReportProblem();
  initAttemptSaving();
  initHome();
  initShareDialog();
  initProgressEvents();
  initOverviewEvents();
  initReviewPage();
  initQuestionSets();
  initContentChecks();
  initEhrStudioEvents();
  initStudentAccessEvents();
  initCalculator();
  makeCalculatorDraggable();
  
  await restoreAdminSession();
  applyAdminState();

  startRouting();
  // Back from a password-reset email (js/account.js).
  if (handlePasswordResetReturn()) return;

  // Check URL parameters for direct case study launch, exam/mode launches, or authoring
  const urlParams = new URLSearchParams(window.location.search);
  const directCaseId = urlParams.get('case') || urlParams.get('caseId') || urlParams.get('cases') || urlParams.get('id');
  const directStandaloneId = urlParams.get('standalone') || urlParams.get('question') || urlParams.get('q');
  const examMode = urlParams.get('mode');
  const examId = urlParams.get('exam');
  const isAuthorParam = isStudioAddress(urlParams);
  const codeParam = urlParams.get('code');

  // 1-2. A case study or question opened from a link the author shared (?case= / ?standalone=, with
  // &mode=test for exam conditions). Hidden items open too: the author decides who gets the link.
  const linkMode = (examMode === 'test' || examMode === 'exam') ? 'test' : 'review';
  const linkTime = examTimeParam(urlParams.get('time')); // &time=12: minutes allowed under exam conditions
  const findById = (list, id) => list.find(x => x.id === id || x.id.toLowerCase() === id.toLowerCase());
  if (directCaseId) {
    const targetCase = findById(caseStudies, directCaseId);
    if (targetCase) {
      markInitialLinkEntry();
      startLinkSession(targetCase, linkMode, linkTime);
      return;
    }
    console.warn(`Direct launch case ID "${directCaseId}" not found in bank.`);
    showToast('This case study link does not match any case study. Check the link with your instructor.', 'error');
  }
  if (directStandaloneId) {
    const targetQ = findById(standaloneQuestions, directStandaloneId);
    if (targetQ) {
      markInitialLinkEntry();
      startLinkSession(targetQ, linkMode, linkTime);
      return;
    }
    console.warn(`Direct launch question ID "${directStandaloneId}" not found in bank.`);
    showToast('This question link does not match any question. Check the link with your instructor.', 'error');
  }

  // ?code=C-7KD4M (a code in a link) opens like a code typed on Home.
  if (codeParam) {
    const req = parseOpenRequest(codeParam);
    if (req.items.length && !req.unknown.length) {
      if (req.set) { openSetPage(req.set, linkMode, linkTime); return; } // a question set has a page of its own
      markInitialLinkEntry();
      if (req.items.length === 1) startLinkSession(req.items[0], linkMode, linkTime);
      else startCompiledSession(req.items.filter(i => !isStandaloneItem(i)), req.items.filter(isStandaloneItem), linkMode, linkTime);
      return;
    }
    showToast('This code does not match any case study or question. Check it with your instructor.', 'error');
  }

  // 3. The page the address names (js/router.js: Home, My progress, Practise, the studio), or Practise in
  // exam mode for the old ?mode=test address.
  if (isAuthorParam) {
    switchView(viewFromUrl());
  } else if ((examMode === 'test' || examId) && studentPortalOpenForViewer()) {
    switchView('student');
    const testCard = document.getElementById('mode-card-test');
    if (testCard) testCard.click();
  } else if (urlParams.get('signin') === '1') {
    openSignIn('overview');
  } else {
    switchView(viewFromUrl());
  }
}

if (document.readyState === 'loading') {
  window.addEventListener('DOMContentLoaded', initApp);
} else {
  initApp();
}

// Screens inside the app frame (top bar + sidebar) and the area whose navigation they show.
// The exam player and the editor fill the whole window instead.
const SHELL_VIEWS = { home: 'student', student: 'student', progress: 'student', results: 'student', paused: 'student', set: 'student', sets: 'studio', overview: 'studio', review: 'studio', dashboard: 'studio', ehr: 'studio', ehredit: 'studio', access: 'studio', labs: 'studio', values: 'studio' };

// The page's name in the browser tab (Home keeps the site's name and tagline).
const VIEW_TITLES = { student: 'Practise', progress: 'My progress', results: 'Results', overview: 'Overview', review: 'To review', dashboard: 'Question bank', set: 'Question set', sets: 'Question sets', ehr: 'EHR scenarios', ehredit: 'Edit an EHR scenario', access: 'Student access', labs: 'Virtual labs', values: 'Lab values', editor: 'Edit' };

// Whether this visitor may use the Practise page (see studentPortalOpen in js/state.js).
function studentPortalOpenForViewer() {
  return studentPortalOpen || isAdminLoggedIn || isLocalServerHost();
}

function switchView(viewId) {
  // Practise (the session builder) is closed to students for now: they stay on Home.
  if (viewId === 'student' && !studentPortalOpenForViewer()) viewId = 'home';
  // The studio needs the author signed in (except on the local server): show the sign-in page.
  if (SHELL_VIEWS[viewId] === 'studio' && studioNeedsSignIn()) {
    signinReturnView = viewId;
    if (currentShellView() !== 'signin') { openSignIn(viewId); return; }
    viewId = 'signin';
  }
  if (typeof setAccountMenuOpen === 'function') setAccountMenuOpen(false);
  document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
  const targetView = document.getElementById(`${viewId}-view`);
  if (targetView) targetView.classList.add('active');

  const shell = document.getElementById('app-shell');
  const area = SHELL_VIEWS[viewId];
  if (shell) {
    shell.classList.toggle('hidden', !area);
    if (area) shell.dataset.area = area;
    const navId = ['results', 'paused', 'set'].includes(viewId) ? 'home' : viewId === 'ehredit' ? 'ehr' : viewId;
    shell.querySelectorAll('[data-nav]').forEach(b => {
      if (b.dataset.nav === navId) b.setAttribute('aria-current', 'page');
      else b.removeAttribute('aria-current');
    });
    if (targetView && area) targetView.scrollTop = 0;
  }
  if (typeof renderAccountButton === 'function') renderAccountButton();
  if (area) renderAppsMenu();
  if (viewId !== 'signin') document.title = `${VIEW_TITLES[viewId] ? `${VIEW_TITLES[viewId]} · ` : ''}${area === 'studio' || viewId === 'editor' ? 'Authoring studio' : 'NCLEX® prep'} · ${APP_NAME}`;
  recordViewInHistory(viewId);
  examTimerOnView(viewId);
  if (area === 'studio') refreshReviewCount();

  if (viewId === 'dashboard') {
    renderDashboard();
  } else if (viewId === 'student') {
    renderStudentPortal();
  } else if (viewId === 'home') {
    renderHomeView();
  } else if (viewId === 'progress') {
    renderAuthorPreviewNote(document.getElementById('progress-preview-note'));
    renderProgressView();
  } else if (viewId === 'overview') {
    renderOverview();
  } else if (viewId === 'review') {
    renderReviewPage();
  } else if (viewId === 'set') {
    renderSetPage();
  } else if (viewId === 'sets') {
    renderSetsStudio();
  } else if (viewId === 'ehr') {
    renderEhrScenarios();
  } else if (viewId === 'ehredit') {
    renderEhrEditorPage();
  } else if (viewId === 'access') {
    renderAccessPage();
  } else if (viewId === 'labs') {
    renderLabsPage();
  } else if (viewId === 'values') {
    renderValuesPage();
  }
  A11y.pageShown(viewId, targetView, VIEW_TITLES[viewId]);
}

function initAppShell() {
  document.getElementById('skip-link').addEventListener('click', () => {
    const view = document.querySelector('.view.active');
    const heading = view && (view.querySelector('h1') || view);
    if (heading) { heading.tabIndex = -1; heading.focus(); }
  });
  // Buttons and links that open another page of the app (data-nav-to="progress", "overview", ...).
  document.addEventListener('click', e => {
    const nav = e.target.closest('[data-nav-to]');
    if (nav) { e.preventDefault(); switchView(nav.dataset.navTo); }
  });
  document.querySelectorAll('#app-shell [data-nav]').forEach(btn => {
    btn.addEventListener('click', () => switchView(btn.dataset.nav));
  });
}

function renderStudentPortal() {
  renderPractiseNavState();
  renderAuthorPreviewNote(document.getElementById('portal-preview-note'));
  renderPortalResume();
  renderSessionTopicsList();
  renderManualSelectionLists();
  updateSessionCountsAndBounds();
}

// Table toolbar, cell navigation and template hints in the authoring text boxes (js/table-tools.js)
if (document.readyState === 'loading') {
  window.addEventListener('DOMContentLoaded', initTableTools);
} else {
  initTableTools();
}
