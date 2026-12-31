/* The shift clock and the student's progress in this browser.

   Self-paced: the student moves to the next time point with "Go to …".
   Class-paced: the link carries a class code (?class=ABC123). The instructor's console saves the class
   session's current time point in Supabase (table ehr_class_sessions; supabase/003_ehr_class_sessions.sql),
   and each student's browser reads it every few seconds. Only the chart time is stored there; nothing
   about students is sent. When the room has no internet, the instructor reads out an unlock code for the
   next time point, worked out from the class code (classUnlockCode), so students can move on offline.

   Progress is kept in localStorage (EHR_STORAGE_KEY). While an author is signed in in this tab, it goes
   to sessionStorage instead, so the author's trying-out is never kept (as on the practice site). */

const clock = {
  scenario: null,
  mode: 'self',        // 'self' | 'class'
  classCode: null,
  tp: 0,               // index into scenario.timePoints
  classStatus: 'idle', // 'idle' | 'ok' | 'offline' | 'missing' | 'mismatch'
  lastSync: null,
  pollTimer: null,
  onChange: null
};

function ehrStorage() {
  return isAdminLoggedIn ? sessionStorage : localStorage;
}

function readProgress() {
  try { return JSON.parse(ehrStorage().getItem(EHR_STORAGE_KEY) || '{}') || {}; } catch (e) { return {}; }
}

function writeProgress(all) {
  try { ehrStorage().setItem(EHR_STORAGE_KEY, JSON.stringify(all)); return true; } catch (e) { return false; }
}

function attemptKey() {
  return clock.mode === 'class' ? `class:${clock.classCode}:${clock.scenario.id}` : `self:${clock.scenario.id}`;
}

function saveClock() {
  const all = readProgress();
  const key = attemptKey();
  const prev = all[key] || {};
  all[key] = { ...prev, tp: clock.tp, startedAt: prev.startedAt || new Date().toISOString(), updatedAt: new Date().toISOString(), version: clock.scenario.version || 1 };
  clock.savedAt = writeProgress(all) ? new Date() : null;
}

function loadClock(scenario, mode, classCode) {
  clock.scenario = scenario;
  clock.mode = mode;
  clock.classCode = classCode || null;
  const saved = readProgress()[attemptKey()];
  const sameVersion = saved && (saved.version || 1) === (scenario.version || 1);
  clock.tp = sameVersion ? Math.min(saved.tp || 0, scenario.timePoints.length - 1) : 0;
  clock.savedAt = sameVersion && saved.updatedAt ? new Date(saved.updatedAt) : null;
  if (!saved) saveClock();
  loadWork(); // the student's charting (charting.js); kept even if the scenario's version changed
}

function setTimePoint(index, reason) {
  const max = clock.scenario.timePoints.length - 1;
  const next = Math.max(0, Math.min(max, index));
  if (next === clock.tp) return false;
  clock.tp = next;
  saveClock();
  if (clock.onChange) clock.onChange(reason || 'move');
  return true;
}

function isLastTimePoint() {
  return clock.tp >= clock.scenario.timePoints.length - 1;
}

function startOver() {
  clock.tp = 0;
  saveClock();
  if (clock.onChange) clock.onChange('restart');
}

/* ---------- Codes ---------- */
function hashString(text) {
  let h = 2166136261;
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function codeFromNumber(n, length) {
  let out = '';
  for (let i = 0; i < length; i++) {
    out += CODE_ALPHABET[n % CODE_ALPHABET.length];
    n = Math.floor(n / CODE_ALPHABET.length);
  }
  return out;
}

// The unlock code that moves a class to time point tpIndex (same on every device).
function classUnlockCode(classCode, scenarioId, tpIndex) {
  return codeFromNumber(hashString(`${classCode.toUpperCase()}|${scenarioId}|${tpIndex}|unlock`), 4);
}

// Never starts with C, Q, S, E or V: with those letters it would look like an item code (js/platform.js).
function newClassCode() {
  const bytes = new Uint32Array(1);
  let code;
  do {
    crypto.getRandomValues(bytes);
    code = codeFromNumber(bytes[0], 6);
  } while ('CQSEV'.includes(code[0]));
  return code;
}

function normaliseCode(text) {
  return String(text || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
}

// A code typed by a class-paced student: returns the time point it opens, or -1.
function tryUnlockCode(typed) {
  const code = normaliseCode(typed);
  for (let i = clock.tp + 1; i < clock.scenario.timePoints.length; i++) {
    if (classUnlockCode(clock.classCode, clock.scenario.id, i) === code) {
      setTimePoint(i, 'code');
      return i;
    }
  }
  return -1;
}

/* ---------- Class sessions in Supabase ---------- */
function restHeaders(token) {
  return {
    'apikey': SUPABASE_ANON_KEY,
    'Authorization': `Bearer ${token || SUPABASE_ANON_KEY}`,
    'Content-Type': 'application/json'
  };
}

async function fetchClassSession(code) {
  const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_class_sessions?code=eq.${encodeURIComponent(normaliseCode(code))}&select=code,scenario_id,time_point,updated_at`, { headers: restHeaders() });
  if (!res.ok) throw new Error(`class clock ${res.status}`);
  const rows = await res.json();
  return rows[0] || null;
}

async function pollClassClock() {
  if (clock.mode !== 'class') return;
  let status;
  try {
    const row = await fetchClassSession(clock.classCode);
    if (!row) status = 'missing';
    else if (row.scenario_id !== clock.scenario.id) status = 'mismatch';
    else {
      status = 'ok';
      clock.lastSync = new Date();
      // The chart never moves backwards: a student who typed an unlock code keeps it.
      if (row.time_point > clock.tp) {
        clock.classStatus = status; // set first: moving the clock redraws the chart
        if (setTimePoint(row.time_point, 'class')) return;
      }
    }
  } catch (e) {
    status = 'offline';
  }
  if (status !== clock.classStatus) {
    clock.classStatus = status;
    if (clock.onChange) clock.onChange('status');
  }
}

function startClassPolling() {
  stopClassPolling();
  pollClassClock();
  clock.pollTimer = setInterval(() => { if (!document.hidden) pollClassClock(); }, CLASS_POLL_MS);
  document.addEventListener('visibilitychange', onVisibleAgain);
}

function stopClassPolling() {
  clearInterval(clock.pollTimer);
  clock.pollTimer = null;
  document.removeEventListener('visibilitychange', onVisibleAgain);
}

function onVisibleAgain() {
  if (!document.hidden) pollClassClock();
}

// Instructor side (needs an author account; the table only lets authors write).
async function createClassSession(scenarioId, token) {
  for (let attempt = 0; attempt < 3; attempt++) {
    const code = newClassCode();
    const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_class_sessions`, {
      method: 'POST',
      headers: { ...restHeaders(token), 'Prefer': 'return=representation' },
      body: JSON.stringify({ code, scenario_id: scenarioId, time_point: 0 })
    });
    if (res.status === 409) continue; // code already taken: try another
    if (!res.ok) throw new Error(await describeRestError(res));
    return (await res.json())[0];
  }
  throw new Error('Could not find a free class code. Try again.');
}

async function setClassTimePoint(code, tpIndex, token) {
  const res = await fetch(`${SUPABASE_URL}/rest/v1/ehr_class_sessions?code=eq.${encodeURIComponent(code)}`, {
    method: 'PATCH',
    headers: { ...restHeaders(token), 'Prefer': 'return=representation' },
    body: JSON.stringify({ time_point: tpIndex, updated_at: new Date().toISOString() })
  });
  if (!res.ok) throw new Error(await describeRestError(res));
  const rows = await res.json();
  if (!rows.length) throw new Error('The class clock was not changed. Check that you are signed in with your author account.');
  return rows[0];
}

async function describeRestError(res) {
  const data = await res.json().catch(() => ({}));
  if (res.status === 404 || /relation .* does not exist|Could not find the table/i.test(data.message || '')) {
    return 'The class clock table is not set up yet. Run supabase/003_ehr_class_sessions.sql in Supabase (see the README).';
  }
  if (res.status === 401 || res.status === 403) return 'Only a signed-in author can run the class clock.';
  return data.message || `The class clock could not be saved (error ${res.status}).`;
}
