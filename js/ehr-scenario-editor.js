/* Authoring studio: the EHR scenario editor (page "ehredit", ./?studio&page=ehr&edit=<id>; js/ehr-studio.js
   holds the list, the database calls and ehrKeyEntries).

   Tabs: Settings · Client · Time points · Chart · Answer key · Checkpoints · Check · JSON.
   Every field carries data-path (a JSON array: the path inside the scenario) and data-kind (how its value is
   read); one input handler writes it into ehrEd.data. Chart entries are edited with forms built from the entry
   itself (strings, numbers, lists of lines, [label, text] pairs, nested lists such as MAR administrations), so
   every field the EHR reads can be changed, and "Edit as JSON" covers the rest.
   An entry with task: "<time point id>" is the answer key (the primary nurse's charting the student's own is
   scored against; hidden from students). Its scoring details are edited on the Answer key tab with the same
   finding lists, disciplines and teaching choices as the EHR's forms (kept in step by tools/check-ehr.js).
   Unsaved edits are kept in this browser (writeEhrDraft) until saved or discarded. */

// The same choices as the EHR's forms (ehr/js/charting.js, careplan.js); tools/check-ehr.js fails if they differ.
const EHR_ASSESSMENT_CHIPS = [
  ['Neurological', ['Alert', 'Oriented to person, place and time', 'Drowsy', 'Confused', 'Restless', 'Moves all limbs', 'Weakness', 'Speech clear', 'Headache', 'Dizziness', 'Paresthesia (numbness or tingling)']],
  ['Respiratory', ['Unlaboured', 'Laboured', 'Accessory muscle use', 'Breath sounds clear', 'Crackles', 'Wheezes', 'Diminished breath sounds', 'Bronchial breath sounds', 'Productive cough', 'Dry cough', 'Dyspnea', 'Oxygen in use']],
  ['Cardiovascular', ['Regular rhythm', 'Irregular rhythm', 'Tachycardic', 'Capillary refill under 3 seconds', 'Capillary refill 3 seconds or more', 'Peripheral pulses palpable', 'Peripheral pulses weak', 'No edema', 'Edema', 'Jugular venous distension', 'Fistula thrill and bruit present', 'Fistula thrill or bruit absent']],
  ['Gastrointestinal', ['Bowel sounds present', 'Abdomen soft, non-tender', 'Tolerating diet', 'Poor appetite', 'Nausea', 'Vomiting', 'Gingival bleeding', 'Glossitis (smooth, sore tongue)', 'Melena or hematochezia']],
  ['Genitourinary', ['Voiding', 'Urine pale yellow', 'Urine dark amber', 'Oliguria (decreased urine output)', 'Urinary catheter', 'Hematuria']],
  ['Musculoskeletal', ['Full range of motion', 'Limited range of motion', 'Joint swelling', 'Joint warm to touch', 'Muscle weakness', 'Steady gait', 'Unsteady gait', 'On bed rest']],
  ['Integumentary', ['Warm', 'Hot', 'Cool', 'Dry', 'Diaphoretic', 'Flushed', 'Pale', 'Mottled', 'Fingers or toes dusky', 'Jaundice', 'Ecchymosis', 'Petechiae', 'Oozing at puncture sites', 'Mucous membranes moist', 'Mucous membranes dry', 'Skin intact', 'IV site without erythema or edema']],
  ['Incision or wound', ['Incision edges approximated', 'Incision oozing', 'Dressing dry and intact', 'Dressing saturated', 'Drain in place', 'Drain output bloody']],
  ['Postpartum', ['Fundus firm, midline', 'Fundus boggy', 'Fundus above the umbilicus', 'Lochia light or moderate', 'Lochia heavy', 'Clots passed', 'Perineum intact']],
  ['Pain', ['No pain', 'Pain on deep breathing', 'Chest pain', 'Arthralgia (joint pain)', 'Bone or limb pain', 'Back pain', 'Abdominal pain', 'Groin pain', 'Pain relieved by medication']],
  ['Psychosocial', ['Calm', 'Anxious', 'Fatigued', 'Family at the bedside', 'Coping']]
];
const EHR_LINE_FINDINGS = ['No erythema', 'No edema', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact', 'Erythema', 'Edema', 'Pain at the site', 'Leaking', 'Dressing loose or wet'];
const EHR_DISCIPLINES = ['Nursing', 'Provider', 'Respiratory therapy', 'Pharmacy', 'Dietitian', 'Physiotherapy', 'Occupational therapy',
  'Diabetes nurse educator', 'Social work', 'Spiritual care', 'Infection prevention and control', 'Lactation consultant'];
const EHR_TEACH_LEARNERS = ['Client', 'Spouse or partner', 'Parent', 'Other family member'];
const EHR_TEACH_METHODS = ['Explanation', 'Demonstration', 'Return demonstration', 'Written handout', 'Video', 'Teach-back'];

// Chart sections: [key, label, what it is].
const EHR_SECTIONS = [
  ['bedside', 'At the bedside', 'What the student sees and hears in the room (one paragraph per line). Give every value the student needs to chart.'],
  ['providerNotes', 'Provider notes', 'History and physical, progress notes, consults: headed sections.'],
  ['nursingNotes', 'Nursing notes', 'Notes by other nurses, and the primary nurse’s notes (answer key when they have a time point).'],
  ['assessments', 'Assessments', 'Head-to-toe assessments by body system.'],
  ['vitals', 'Vital signs', 'T in ° C, P, RR, BP (sbp/dbp), SpO₂, oxygen (for example “NC 2 L/min”) and pain /10.'],
  ['io', 'Intake and output', 'kind “intake” or “output”; route as in the EHR’s form (Oral, Urine, …); amount in mL.'],
  ['glucose', 'Glucose', 'Capillary blood glucose in mmol/L.'],
  ['weights', 'Weights', 'Weight in kg.'],
  ['lines', 'Lines and drains', 'IV lines with their site checks (a check with a time point is an answer key).'],
  ['respiratory', 'Respiratory', 'Respiratory treatments and incentive spirometer readings.'],
  ['riskScores', 'Risk scores', 'Morse fall scale or Braden scale: items [item, choice, points] and the score bands.'],
  ['orders', 'Orders', 'Provider orders; changes (On hold, Changed, Discontinued, Completed, Resulted) are shown from their time.'],
  ['mar', 'MAR', 'Medication rows (kind once, continuous, scheduled or prn) and their administrations. An administration with a time point is an answer key.'],
  ['infusions', 'Infusions', 'IV infusions and their rates (mL/h) from each time; used for the intake totals.'],
  ['labs', 'Laboratory results', 'One row per test with its reference range and timed results (flag H or L).'],
  ['micro', 'Microbiology', 'Cultures: when collected and timed results.'],
  ['imaging', 'Imaging', 'Reports with findings and impression.'],
  ['carePlans', 'Nursing care plans', 'Problem, priority, related to, evidence, goal and interventions [intervention, rationale].'],
  ['carePlanEvaluations', 'Care plan evaluations', 'plan = the care plan’s id; status Met, Partly met or Not met.'],
  ['interprofessional', 'Interprofessional plan', 'Entries by other disciplines, and referrals.'],
  ['teaching', 'Patient education', 'Teaching records: topic, learners, readiness, methods, content, response.'],
  ['transfusions', 'Blood transfusions', 'Transfusion records: product, checks, vital signs before and at 15 minutes (pre, at15), reaction, signs, actions.'],
  ['newbornCare', 'Newborn care', 'Newborn records (patient.newborn: true): weight in grams, feeding, wet diapers and stools, jaundice, findings, phototherapy checks.'],
  ['handoffs', 'Hand-off reports', 'ISBAR or I-PASS reports; the end-of-shift report is usually an answer key.'],
  ['bannerChanges', 'Banner changes', 'Changes to the client banner from a time (field: isolation, codeStatus, diet, …).']
];

// What a new entry of each section starts with.
const EHR_TEMPLATES = {
  bedside: { text: [''] },
  providerNotes: { id: '', type: 'Progress note', author: 'Hospitalist service', sections: [['Assessment', ''], ['Plan', '']] },
  nursingNotes: { by: 'Primary nurse', text: '' },
  assessments: { by: 'Primary nurse', title: 'Shift assessment', systems: EHR_ASSESSMENT_CHIPS.slice(0, 7).map(s => [s[0], '']) },
  vitals: { by: 'Primary nurse', t: null, p: null, rr: null, sbp: null, dbp: null, spo2: null, o2: 'Room air', pain: null },
  io: { by: 'Primary nurse', kind: 'intake', route: 'Oral', amount: null, note: '' },
  glucose: { by: 'Primary nurse', value: null, note: '' },
  weights: { by: 'Primary nurse', kg: null, note: '' },
  lines: { name: 'Peripheral IV, 20 G, left forearm', inserted: { day: 1, time: '1800' }, insertedBy: '', checks: [] },
  respiratory: { by: 'Primary nurse', text: '' },
  riskScores: { by: 'Primary nurse', tool: 'Morse fall scale', bands: [[0, 24, 'Low risk'], [25, 44, 'Moderate risk'], [45, 125, 'High risk']],
    items: [['History of falling', 'No', 0], ['Secondary diagnosis', 'No', 0], ['Ambulatory aid', 'None, bed rest, nurse assists', 0], ['IV or heparin lock', 'No', 0], ['Gait', 'Normal, bed rest, wheelchair', 0], ['Mental status', 'Knows own limits', 0]] },
  orders: { id: '', type: 'Medication', text: '', changes: [] },
  mar: { id: '', order: '', name: '', dose: '', route: 'PO', kind: 'scheduled', times: ['0900'], admin: [] },
  infusions: { name: '', rates: [{ day: 2, time: '0700', rate: 75 }] },
  labs: { name: '', range: '', results: [{ value: '', flag: '' }] },
  micro: { title: '', collected: { day: 1, time: '1800' }, results: [] },
  imaging: { title: '', findings: '', impression: '' },
  carePlans: { id: '', by: 'Primary nurse', problem: '', priority: 1, relatedTo: '', evidence: '', goal: '', interventions: [['', '']] },
  carePlanEvaluations: { plan: '', by: 'Primary nurse', status: 'Partly met', text: '', next: 'Continue the plan', revision: '' },
  interprofessional: { by: 'Primary nurse', discipline: 'Dietitian', communication: 'Referral sent', problem: '', goal: '', plan: '' },
  teaching: { by: 'Primary nurse', topic: '', learners: ['Client'], readiness: [], barriers: '', methods: ['Explanation', 'Teach-back'], content: '', response: [], evaluation: '', followUp: '' },
  handoffs: { by: 'Primary nurse', format: 'ISBAR', to: 'Evening nurse', identify: '', situation: '', background: '', assessment: '', recommendation: '' },
  transfusions: { by: 'Primary nurse', product: 'Packed red blood cells', unitNo: '', checks: [], start: '', pre: { t: null, p: null, rr: null, sbp: null, dbp: null, spo2: null }, at15: null, rate: '', volume: null, reaction: 'No reaction', signs: [], actions: [], comment: '' },
  newbornCare: { by: 'Primary nurse', weight: null, feedMethod: 'Breastfeeding', feedMinutes: null, feedMl: null, feeding: [], voids: null, stools: null, stoolColour: '', jaundice: '', findings: [], photo: [], comment: '' },
  bannerChanges: { field: 'isolation', value: '' }
};
// Nested lists: what a new item starts with.
const EHR_SUB_TEMPLATES = {
  admin: { by: 'Primary nurse', status: 'Given', note: '' },
  checks: { by: 'Primary nurse', text: '' },
  changes: { status: 'Changed', note: '' },
  results: { value: '', flag: '' },
  rates: { rate: 75 }
};
// Sections whose entries have their own id (made unique on add / duplicate).
const EHR_ID_PREFIX = { providerNotes: 'pn', orders: 'o', mar: 'm', carePlans: 'cp' };
const EHR_TIMED = new Set(['bedside', 'providerNotes', 'nursingNotes', 'assessments', 'vitals', 'io', 'glucose', 'weights', 'respiratory',
  'riskScores', 'orders', 'imaging', 'carePlans', 'carePlanEvaluations', 'interprofessional', 'teaching', 'handoffs', 'transfusions', 'newbornCare', 'bannerChanges']);

const EHR_FIELD_LABELS = {
  by: 'Charted by', role: 'Who', task: 'Answer key', text: 'Text', title: 'Title', t: 'Temperature (° C)', p: 'Pulse (beats/min)',
  rr: 'Respirations (breaths/min)', sbp: 'Systolic BP (mm Hg)', dbp: 'Diastolic BP (mm Hg)', spo2: 'SpO₂ (%)', o2: 'Oxygen', pain: 'Pain (/10)',
  amount: 'Amount (mL)', kg: 'Weight (kg)', value: 'Value', range: 'Reference range', flag: 'Flag', systems: 'Body systems',
  sections: 'Sections', relatedTo: 'Related to / risk factors', followUp: 'Follow-up', insertedBy: 'Inserted by', prnReasons: 'PRN reasons',
  everyHours: 'Every (hours)', maxMgPerDay: 'Maximum mg per 24 h', mgPerDose: 'mg per dose', doseUnit: 'Dose unit', showLab: 'Lab shown in the give/hold dialog',
  assess: 'Assessment before giving (bp, t, pain, glucose)', hold: 'Hold parameter', scale: 'Correction scale [from, to, units]', site: 'Injection site', for: 'Dose due at (HHMM)',
  optional: 'Optional (not a task)', codeStatus: 'Code status', heightCm: 'Height (cm)', weightKg: 'Weight (kg)', mrn: 'MRN', sbpBelow: 'Hold if systolic below',
  identify: 'Identify', situation: 'Situation', background: 'Background', assessment: 'Assessment', recommendation: 'Recommendation',
  illness: 'Illness severity', summary: 'Patient summary', actions: 'Action list', awareness: 'Situation awareness', synthesis: 'Synthesis by receiver'
};
const EHR_LONG_TEXT = new Set(['text', 'findings', 'impression', 'relatedTo', 'evidence', 'goal', 'content', 'evaluation', 'barriers', 'followUp', 'brief',
  'summary', 'problem', 'plan', 'identify', 'situation', 'background', 'assessment', 'recommendation', 'says', 'intro', 'note', 'revision', 'authorReview']);

const ehrEd = {
  id: null, data: null, base: '', published: false, basePublished: false, rev: null, source: null,
  tab: 'settings', section: 'nursingNotes', open: null, jsonMode: new Set(), pendingDraft: null, status: null, saving: false, conflict: null,
  bankPick: null
};

/* ---------- Paths ---------- */

function ehrGet(obj, path) {
  return path.reduce((o, k) => (o == null ? undefined : o[k]), obj);
}

function ehrSet(obj, path, value) {
  let o = obj;
  for (let i = 0; i < path.length - 1; i++) {
    if (o[path[i]] == null || typeof o[path[i]] !== 'object') o[path[i]] = typeof path[i + 1] === 'number' ? [] : {};
    o = o[path[i]];
  }
  const last = path[path.length - 1];
  if (value === undefined) {
    if (Array.isArray(o)) o.splice(last, 1); else delete o[last];
  } else {
    o[last] = value;
  }
}

function ehrPathAttr(path) {
  return ehrEsc(JSON.stringify(path));
}

/* ---------- Time ---------- */

function ehrValidTime(t) {
  return typeof t === 'string' && /^([01]\d|2[0-3])[0-5]\d$/.test(t);
}

function ehrMinutes(e) {
  if (!e || !ehrValidTime(e.time)) return null;
  return (Number(e.day) || 0) * 1440 + Number(e.time.slice(0, 2)) * 60 + Number(e.time.slice(2));
}

function ehrTimeLabel(e) {
  if (!e || e.time == null) return '';
  return `${e.day != null ? `Day ${e.day} ` : ''}${e.time}`;
}

/* ---------- Opening ---------- */

function loadIntoEhrEditor(id) {
  const entry = ehrEntryById(id);
  if (!entry) { ehrEd.id = id; ehrEd.data = null; return; }
  ehrEd.id = id;
  ehrEd.data = ehrCopy(entry.data);
  ehrEd.base = entry.source === 'db' ? JSON.stringify(entry.data) : '';
  ehrEd.published = entry.published && entry.source === 'db';
  ehrEd.basePublished = ehrEd.published;
  ehrEd.rev = entry.source === 'db' ? entry.rev : null;
  ehrEd.source = entry.source;
  ehrEd.tab = 'settings';
  ehrEd.open = null;
  ehrEd.jsonMode = new Set();
  ehrEd.status = null;
  ehrEd.conflict = null;
  ehrEd.bankPick = null;
  const draft = readEhrDrafts()[id];
  ehrEd.pendingDraft = draft && JSON.stringify(draft.data) !== JSON.stringify(ehrEd.data) ? draft : null;
  if (entry.source === 'file') {
    // A copy of a built-in file: it starts shown (the file is already on the site).
    ehrEd.published = true;
  }
}

async function renderEhrEditorPage() {
  const box = document.getElementById('ehredit-content');
  if (!box) return;
  if (!ehrStudio.loaded) {
    box.innerHTML = '<p class="app-card-sub">Loading…</p>';
    await loadEhrScenarios();
  }
  if (ehrEd.id !== ehrStudio.editId || !ehrEd.data) loadIntoEhrEditor(ehrStudio.editId);
  if (!ehrEd.data) {
    box.innerHTML = `<div class="app-card"><h2 class="app-card-title">Scenario not found</h2><p class="app-card-sub">There is no scenario with the id “${ehrEsc(ehrStudio.editId || '')}”.</p><button type="button" class="app-btn" data-nav-to="ehr">Back to EHR scenarios</button></div>`;
    return;
  }
  renderEhrEditor();
}

function ehrIsDirty() {
  return JSON.stringify(ehrEd.data) !== ehrEd.base || ehrEd.published !== ehrEd.basePublished;
}

/* ---------- Page ---------- */

const EHR_TABS = [['settings', 'Settings'], ['client', 'Client'], ['timepoints', 'Time points'], ['chart', 'Chart'], ['key', 'Answer key'],
  ['checkpoints', 'Checkpoints'], ['check', 'Check'], ['json', 'JSON']];

function ehrStatusText() {
  if (ehrEd.saving) return ['Saving…', ''];
  if (ehrEd.status && ehrEd.status.error) return [ehrEd.status.text, 'error'];
  if (ehrEd.source !== 'db' && !ehrEd.base) return [ehrEd.source === 'file' ? 'Built-in file · not in the studio yet' : 'New · not saved yet', 'warn'];
  if (ehrIsDirty()) return ['Unsaved changes (kept in this browser)', 'warn'];
  const row = ehrStudio.rows.find(r => r.id === ehrEd.id);
  return [row && row.updated_at ? `Saved · ${relativeTime(row.updated_at)}` : 'Saved', ''];
}

function renderEhrEditor() {
  const box = document.getElementById('ehredit-content');
  const s = ehrEd.data;
  const problems = ehrScenarioProblems(s);
  const errors = problems.filter(p => p.level === 'error').length;
  const [statusText, tone] = ehrStatusText();
  const reason = ehrReadOnlyReason();
  box.innerHTML = `
    <div class="ehrs-ed-head">
      <div class="ehrs-ed-title">
        <nav class="ehrs-crumb" aria-label="Breadcrumb"><button type="button" class="ehrs-link" data-nav-to="ehr">EHR scenarios</button> <span aria-hidden="true">/</span></nav>
        <h1 id="ehrs-ed-h1">${ehrEsc(s.title || 'Untitled scenario')}</h1>
        <p class="ehrs-sub">${ehrEsc(s.id)} · version ${ehrEsc(s.version || 1)} · ${ehrEd.published ? 'shown to students' : 'hidden from students'}</p>
      </div>
      <div class="ehrs-ed-actions">
        <span class="ehrs-status ${tone}" id="ehrs-status" role="status" aria-live="polite">${ehrEsc(statusText)}</span>
        <button type="button" class="app-btn" data-ehr-ed="preview" title="Open the scenario as it is now, saved or not, in the EHR">Preview</button>
        <details class="ehrs-more"><summary class="app-btn" aria-label="More">⋯</summary><div class="ehrs-menu" role="menu">
          <button type="button" role="menuitem" data-ehr-ed="download">Download JSON</button>
          <a role="menuitem" href="${ehrEsc(ehrSiteUrl(s.id, '&run=1'))}" target="_blank" rel="noopener">Run with a class (saved version)</a>
          <a role="menuitem" href="${ehrEsc(ehrSiteUrl(s.id))}" target="_blank" rel="noopener">Open in the EHR (saved version)</a>
          ${ehrIsDirty() && ehrEd.base ? '<button type="button" role="menuitem" class="danger" data-ehr-ed="discard">Discard unsaved changes</button>' : ''}
        </div></details>
        <button type="button" class="app-btn primary" data-ehr-ed="save" ${canSaveEhrScenarios() ? '' : 'disabled'} title="${canSaveEhrScenarios() ? 'Save (Ctrl+S)' : ehrEsc(reason)}">Save</button>
      </div>
    </div>
    ${reason ? `<div class="ehrs-notice" role="note">${ehrEsc(reason)}</div>` : ''}
    ${ehrEd.source === 'file' && !ehrEd.base ? '<div class="ehrs-notice info" role="note">This scenario is a built-in file of the EHR site. Saving it here makes a studio copy with the same id, which then replaces the file for students (the file stays in the repository).</div>' : ''}
    ${ehrEd.pendingDraft ? `<div class="ehrs-notice" role="note">This browser has unsaved changes to this scenario from ${ehrEsc(relativeTime(ehrEd.pendingDraft.at))}. <button type="button" class="app-btn small" data-ehr-ed="restore-draft">Restore them</button> <button type="button" class="app-btn small" data-ehr-ed="drop-draft">Discard them</button></div>` : ''}
    ${ehrEd.conflict ? `<div class="ehrs-notice error" role="alert">Someone saved this scenario (another tab or computer) after you opened it. <button type="button" class="app-btn small" data-ehr-ed="conflict-overwrite">Save mine anyway</button> <button type="button" class="app-btn small" data-ehr-ed="conflict-load">Load theirs (mine is downloaded first)</button></div>` : ''}
    <div class="ehrs-tabs" role="tablist" aria-label="Scenario parts">${EHR_TABS.map(([id, label]) => {
      const badge = id === 'check' && problems.length ? ` <span class="ehrs-count${errors ? ' error' : ''}">${problems.length}</span>` : '';
      return `<button type="button" role="tab" id="ehrs-tab-${id}" aria-selected="${ehrEd.tab === id}" aria-controls="ehrs-panel" data-ehr-tab="${id}">${label}${badge}</button>`;
    }).join('')}</div>
    <div class="ehrs-panel" id="ehrs-panel" role="tabpanel" aria-labelledby="ehrs-tab-${ehrEd.tab}">${ehrTabHTML(ehrEd.tab, problems)}</div>`;
}

// Re-draws the editor where it was: same scroll position, and focus back on the same control.
function ehrRefreshPanel() {
  const panel = document.getElementById('ehrs-panel');
  if (!panel) return renderEhrEditor();
  const y = window.scrollY;
  const main = document.querySelector('#ehredit-view');
  const mainY = main ? main.scrollTop : 0;
  const active = document.activeElement;
  const attrs = ['data-ehr-ed', 'data-path', 'data-item', 'data-key', 'data-section', 'data-index', 'data-ehr-section', 'data-kind', 'value'];
  const sel = active && main && main.contains(active)
    ? attrs.filter(a => active.hasAttribute(a) && a !== 'value' || (a === 'value' && active.type === 'checkbox')).map(a => `[${a}="${CSS.escape(active.getAttribute(a))}"]`).join('') : '';
  renderEhrEditor();
  window.scrollTo(0, y);
  if (main) main.scrollTop = mainY;
  if (sel) { const again = main.querySelector(`${active.tagName.toLowerCase()}${sel}`); if (again) again.focus({ preventScroll: true }); }
}

function ehrUpdateStatus() {
  const el = document.getElementById('ehrs-status');
  if (!el) return;
  const [text, tone] = ehrStatusText();
  el.textContent = text;
  el.className = `ehrs-status ${tone}`;
  const h1 = document.getElementById('ehrs-ed-h1');
  if (h1) h1.textContent = ehrEd.data.title || 'Untitled scenario';
}

function ehrTabHTML(tab, problems) {
  if (tab === 'client') return ehrClientTab();
  if (tab === 'timepoints') return ehrTimePointsTab();
  if (tab === 'chart') return ehrChartTab();
  if (tab === 'key') return ehrKeyTab();
  if (tab === 'checkpoints') return ehrCheckpointsTab();
  if (tab === 'check') return ehrCheckTab(problems);
  if (tab === 'json') return ehrJsonTab();
  return ehrSettingsTab();
}

/* ---------- Fields ---------- */

function ehrHumanize(key) {
  if (EHR_FIELD_LABELS[key]) return EHR_FIELD_LABELS[key];
  const words = String(key).replace(/([a-z0-9])([A-Z])/g, '$1 $2').toLowerCase();
  return words.charAt(0).toUpperCase() + words.slice(1);
}

function ehrInput(path, kind, value, attrs) {
  const v = value == null ? '' : value;
  if (kind === 'num') return `<input type="number" step="any" data-path="${ehrPathAttr(path)}" data-kind="num" value="${ehrEsc(v)}" ${attrs || ''}>`;
  if (kind === 'time') return `<input type="text" inputmode="numeric" maxlength="4" pattern="[0-2][0-9][0-5][0-9]" placeholder="HHMM" class="ehrs-time" data-path="${ehrPathAttr(path)}" data-kind="text" value="${ehrEsc(v)}" ${attrs || ''}>`;
  return `<input type="text" data-path="${ehrPathAttr(path)}" data-kind="text" value="${ehrEsc(v)}" autocomplete="off" ${attrs || ''}>`;
}

function ehrTextarea(path, kind, value, rows, attrs) {
  const text = kind.startsWith('lines') ? (value || []).join('\n') : kind === 'json' ? ehrJsonText(value) : (value == null ? '' : value);
  return `<textarea data-path="${ehrPathAttr(path)}" data-kind="${kind}" rows="${rows || 3}" ${attrs || ''}>${ehrEsc(text)}</textarea>`;
}

function ehrJsonText(value) {
  if (Array.isArray(value) && value.length && value.every(x => Array.isArray(x) || (x && typeof x === 'object'))) {
    return `[\n${value.map(x => `  ${JSON.stringify(x)}`).join(',\n')}\n]`;
  }
  return JSON.stringify(value, null, 2);
}

function ehrField(label, control, help, wide) {
  return `<label class="ehrs-field${wide ? ' wide' : ''}"><span>${ehrEsc(label)}</span>${control}${help ? `<small>${help}</small>` : ''}</label>`;
}

function ehrTpOptions(selected, none) {
  const tps = ehrEd.data.timePoints || [];
  return `${none ? `<option value="">${ehrEsc(none)}</option>` : ''}${tps.map(tp => `<option value="${ehrEsc(tp.id)}"${tp.id === selected ? ' selected' : ''}>${ehrEsc(`${tp.time} · ${tp.title || tp.id}`)}</option>`).join('')}`;
}

function ehrRadioGroup(name, path, value, choices, help) {
  return `<fieldset class="ehrs-field wide ehrs-radios"><legend>${ehrEsc(name)}</legend>${choices.map(([v, label, sub]) => `
    <label class="ehrs-choice"><input type="radio" name="${ehrEsc(path.join('-'))}" data-path="${ehrPathAttr(path)}" data-kind="radio" value="${ehrEsc(v)}"${(value || choices[0][0]) === v ? ' checked' : ''}>
      <span><strong>${ehrEsc(label)}</strong>${sub ? `<small>${ehrEsc(sub)}</small>` : ''}</span></label>`).join('')}
    ${help ? `<small>${help}</small>` : ''}</fieldset>`;
}

function ehrIsPairList(v) {
  return Array.isArray(v) && v.length > 0 && v.every(x => Array.isArray(x) && x.length === 2 && typeof x[0] === 'string' && typeof x[1] === 'string');
}

function ehrIsStringList(v) {
  return Array.isArray(v) && v.every(x => typeof x === 'string');
}

function ehrIsObjectList(v) {
  return Array.isArray(v) && v.length > 0 && v.every(x => x && typeof x === 'object' && !Array.isArray(x));
}

// A form for one object (a chart entry, or an item of a nested list), built from its own fields.
function ehrObjectForm(obj, path, depth) {
  const parts = [];
  const timeKeys = [];
  Object.keys(obj).forEach(key => {
    const value = obj[key];
    const p = path.concat(key);
    const label = ehrHumanize(key);
    if (key === 'day' || key === 'time') { timeKeys.push(key); return; }
    if (key === 'task') {
      parts.push(ehrField('Answer key for', `<select data-path="${ehrPathAttr(p)}" data-kind="task">${ehrTpOptions(value, 'Not an answer key (shown in the chart)')}</select>`, 'An answer-key entry is hidden from students and is what their charting at that time point is scored against.'));
      return;
    }
    if (key === 'role') {
      parts.push(ehrField('Who', `<select data-path="${ehrPathAttr(p)}" data-kind="text"><option value="student"${value === 'student' ? ' selected' : ''}>The primary nurse the student works with</option><option value=""${value !== 'student' ? ' selected' : ''}>Someone else (another nurse, the provider, …)</option></select>`));
      return;
    }
    if (key === 'scoring') {
      parts.push(`<p class="ehrs-help wide">Scoring details: on the <button type="button" class="ehrs-link" data-ehr-tab="key">Answer key</button> tab.</p>`);
      return;
    }
    if (key === 'optional' || typeof value === 'boolean') {
      parts.push(`<label class="ehrs-check wide"><input type="checkbox" data-path="${ehrPathAttr(p)}" data-kind="flag"${value ? ' checked' : ''}> ${ehrEsc(label)}</label>`);
      return;
    }
    if (typeof value === 'number' || value === null) {
      parts.push(ehrField(label, ehrInput(p, 'num', value)));
      return;
    }
    if (typeof value === 'string') {
      if (EHR_LONG_TEXT.has(key) || value.length > 70) parts.push(ehrField(label, ehrTextarea(p, 'text', value, Math.min(8, Math.max(2, Math.ceil(value.length / 90)))), '', true));
      else parts.push(ehrField(label, ehrInput(p, 'text', value)));
      return;
    }
    if (ehrIsPairList(value) && depth < 3) {
      parts.push(`<fieldset class="ehrs-field wide ehrs-pairs"><legend>${ehrEsc(label)}</legend>${value.map((pair, i) => `
        <div class="ehrs-pair"><input type="text" data-path="${ehrPathAttr(p.concat(i, 0))}" data-kind="text" value="${ehrEsc(pair[0])}" aria-label="${ehrEsc(label)} ${i + 1}: heading">
          <textarea data-path="${ehrPathAttr(p.concat(i, 1))}" data-kind="text" rows="${Math.min(6, Math.max(1, Math.ceil(pair[1].length / 80)))}" aria-label="${ehrEsc(label)} ${i + 1}: text">${ehrEsc(pair[1])}</textarea>
          <button type="button" class="ehrs-x" data-ehr-ed="remove-item" data-path="${ehrPathAttr(p.concat(i))}" aria-label="Remove ${ehrEsc(pair[0] || `row ${i + 1}`)}">×</button></div>`).join('')}
        <button type="button" class="app-btn small" data-ehr-ed="add-pair" data-path="${ehrPathAttr(p)}">+ Add row</button></fieldset>`);
      return;
    }
    if (ehrIsStringList(value)) {
      parts.push(ehrField(`${label} (one per line)`, ehrTextarea(p, 'lines', value, Math.min(10, Math.max(2, value.length + 1))), '', true));
      return;
    }
    if (ehrIsObjectList(value) && depth < 2 || (Array.isArray(value) && !value.length && EHR_SUB_TEMPLATES[key])) {
      parts.push(`<fieldset class="ehrs-field wide ehrs-sublist"><legend>${ehrEsc(label)}</legend>${value.map((item, i) => `
        <div class="ehrs-subitem${item.task ? ' is-key' : ''}"><div class="ehrs-subitem-head"><strong>${ehrEsc(ehrTimeLabel(item) || `${label} ${i + 1}`)}</strong>${item.task ? `<span class="ehrs-tag key">Answer key · ${ehrEsc(ehrTpLabel(item.task))}</span>` : ''}
          <button type="button" class="ehrs-x" data-ehr-ed="remove-item" data-path="${ehrPathAttr(p.concat(i))}" aria-label="Remove ${ehrEsc(label)} ${i + 1}">×</button></div>
          <div class="ehrs-form-grid">${ehrObjectForm(item, p.concat(i), depth + 1)}</div></div>`).join('')}
        <button type="button" class="app-btn small" data-ehr-ed="add-sub" data-path="${ehrPathAttr(p)}" data-key="${ehrEsc(key)}">+ Add</button></fieldset>`);
      return;
    }
    if (value && typeof value === 'object' && !Array.isArray(value) && depth < 3 && Object.values(value).every(v => v == null || typeof v !== 'object')) {
      parts.push(`<fieldset class="ehrs-field wide ehrs-subobject"><legend>${ehrEsc(label)}</legend><div class="ehrs-form-grid">${ehrObjectForm(value, p, depth + 1)}</div></fieldset>`);
      return;
    }
    parts.push(ehrField(`${label} (JSON)`, ehrTextarea(p, 'json', value, Math.min(12, ehrJsonText(value).split('\n').length + 1), 'spellcheck="false" class="ehrs-code"'), '', true));
  });
  if (timeKeys.length) {
    parts.unshift(`<div class="ehrs-daytime">${timeKeys.includes('day') ? ehrField('Day', ehrInput(path.concat('day'), 'num', obj.day, 'min="0" max="30"')) : ''}${timeKeys.includes('time') ? ehrField('Time', ehrInput(path.concat('time'), 'time', obj.time)) : ''}</div>`);
  }
  return parts.join('');
}

function ehrTpLabel(id) {
  const tp = (ehrEd.data.timePoints || []).find(t => t.id === id);
  return tp ? `${tp.time} ${tp.title || ''}`.trim() : `${id} (missing time point)`;
}

/* ---------- Settings ---------- */

function ehrSettingsTab() {
  const s = ehrEd.data;
  const courses = Object.keys(CURRICULUM_COURSES).concat(['Others']);
  const idEditable = !ehrEd.base && ehrEd.source !== 'file';
  return `
    <section class="app-card"><h2 class="app-card-title">Scenario</h2><div class="ehrs-form-grid">
      ${ehrField('Title', ehrInput(['title'], 'text', s.title), '', true)}
      ${ehrField('Id (in links)', idEditable ? ehrInput(['id'], 'text', s.id, 'pattern="[a-z0-9][a-z0-9-]{1,63}"') : `<input type="text" value="${ehrEsc(s.id)}" readonly>`, idEditable ? 'Lower-case letters, digits and hyphens. It can’t be changed after the first save (links use it).' : 'Links use it, so it stays.')}
      ${ehrField('Course', `<select data-path='["course"]' data-kind="text">${courses.map(c => `<option${c === s.course ? ' selected' : ''}>${ehrEsc(c)}</option>`).join('')}${courses.includes(s.course) ? '' : `<option selected>${ehrEsc(s.course || '')}</option>`}</select>`)}
      ${ehrField('Topic', ehrInput(['topic'], 'text', s.topic))}
      ${ehrField('Summary (on the start page)', ehrTextarea(['summary'], 'text', s.summary, 2), '', true)}
      ${ehrField('Assignment brief (one paragraph per line)', ehrTextarea(['brief'], 'lines', s.brief, Math.min(14, 2 + (s.brief || []).reduce((n, x) => n + Math.ceil(x.length / 120), 0))), 'Shown on the Assignment page. Students are nursing students working with the client’s primary nurse.', true)}
      <label class="ehrs-check wide"><input type="checkbox" data-kind="published" ${ehrEd.published ? 'checked' : ''}> Show to students on the EHR’s start page <small>(a hidden scenario still opens from its link and with a class code)</small></label>
    </div></section>
    <section class="app-card"><h2 class="app-card-title">Shift</h2><div class="ehrs-form-grid">
      ${ehrField('Day of the stay', ehrInput(['shift', 'day'], 'num', s.shift && s.shift.day, 'min="0" max="30"'))}
      ${ehrField('Starts', ehrInput(['shift', 'start'], 'time', s.shift && s.shift.start))}
      ${ehrField('Ends', ehrInput(['shift', 'end'], 'time', s.shift && s.shift.end))}
      ${ehrField('Label', ehrInput(['shift', 'label'], 'text', s.shift && s.shift.label), 'for example “Day 2, 0700–1900”')}
      ${ehrField('Version', ehrInput(['version'], 'num', s.version || 1, 'min="1" step="1"'), 'Students’ saved work belongs to one version: raising it starts everyone again. It is raised for you when a save changes the time points.')}
    </div></section>
    <section class="app-card"><h2 class="app-card-title">How students work</h2><div class="ehrs-form-grid">
      ${ehrRadioGroup('Hand-off report format', ['handoffFormat'], s.handoffFormat, [['ISBAR', 'ISBAR', 'Identify, Situation, Background, Assessment, Recommendation: the same structure as the SBAR call; best for novice students.'], ['I-PASS', 'I-PASS', 'Illness severity, Patient summary, Action list, Situation awareness, Synthesis by receiver.']], 'Switch between runs so students meet both. Reports already written keep their own format.')}
      ${ehrRadioGroup('Clinical judgment checkpoints', ['checkpointMode'], s.checkpointMode, [['practice', 'Practice', 'Submit shows the score, the answer key and the rationale.'], ['exam', 'Exam conditions', 'No score or answers shown; locked once finished. You see the results in Review submissions.']])}
      ${ehrRadioGroup('Debrief after submitting', ['debrief'], s.debrief || 'after-submit', [['after-submit', 'Show the debrief', 'After the first submission file, students see their scores and every task beside the answer key.'], ['never', 'No debrief', 'Students see nothing of the answer key (for example while other sections still have to do the scenario).']])}
    </div></section>
    <section class="app-card"><h2 class="app-card-title">Suggestions in the students’ forms</h2><div class="ehrs-form-grid">
      ${ehrField('Care plan problems (one per line)', ehrTextarea(['carePlanProblems'], 'lines', s.carePlanProblems || [], 6), 'Offered in the care plan form; include the right ones and plausible wrong ones.', true)}
      ${ehrField('Teaching topics (one per line)', ehrTextarea(['teachingTopics'], 'lines', s.teachingTopics || [], 5), '', true)}
    </div></section>
    <section class="app-card"><h2 class="app-card-title">Note to yourself</h2><div class="ehrs-form-grid">
      ${ehrField('Needs review', ehrTextarea(['authorReview'], 'text', s.authorReview || '', 3), 'What still needs checking (clinician review, values, timeline). Students never see it.', true)}
    </div></section>`;
}

/* ---------- Client ---------- */

const EHR_PATIENT_FIELDS = [['initials', 'Initials'], ['age', 'Age'], ['sex', 'Sex'], ['mrn', 'MRN'], ['room', 'Room'], ['codeStatus', 'Code status'],
  ['isolation', 'Isolation'], ['diet', 'Diet'], ['heightCm', 'Height (cm)'], ['weightKg', 'Weight (kg)'], ['diagnosis', 'Diagnosis'], ['attending', 'Attending']];

function ehrClientTab() {
  const s = ehrEd.data;
  const p = s.patient || {};
  const allergies = Array.isArray(p.allergies) ? p.allergies : [];
  const others = Object.keys(p).filter(k => !EHR_PATIENT_FIELDS.some(f => f[0] === k) && !['allergies', 'admitted'].includes(k));
  return `
    <section class="app-card"><h2 class="app-card-title">Client banner</h2>
      <p class="ehrs-help">No names: initials only (the chart calls the client “the client”).</p>
      <div class="ehrs-form-grid">
      ${EHR_PATIENT_FIELDS.map(([k, label]) => ehrField(label, ehrInput(['patient', k], ['age', 'heightCm', 'weightKg'].includes(k) ? 'num' : 'text', p[k]), '', k === 'diagnosis')).join('')}
      <div class="ehrs-daytime">${ehrField('Admitted: day', ehrInput(['patient', 'admitted', 'day'], 'num', p.admitted && p.admitted.day))}${ehrField('Time', ehrInput(['patient', 'admitted', 'time'], 'time', p.admitted && p.admitted.time))}</div>
      ${others.length ? ehrObjectForm(Object.fromEntries(others.map(k => [k, p[k]])), ['patient'], 1) : ''}
      </div>
      <fieldset class="ehrs-field wide ehrs-sublist"><legend>Allergies</legend>
        ${allergies.length ? allergies.map((a, i) => `<div class="ehrs-pair"><input type="text" data-path="${ehrPathAttr(['patient', 'allergies', i, 'agent'])}" data-kind="text" value="${ehrEsc(a.agent)}" aria-label="Allergy ${i + 1}: agent" placeholder="Agent">
          <input type="text" data-path="${ehrPathAttr(['patient', 'allergies', i, 'reaction'])}" data-kind="text" value="${ehrEsc(a.reaction)}" aria-label="Allergy ${i + 1}: reaction" placeholder="Reaction">
          <button type="button" class="ehrs-x" data-ehr-ed="remove-item" data-path="${ehrPathAttr(['patient', 'allergies', i])}" aria-label="Remove allergy ${i + 1}">×</button></div>`).join('') : '<p class="ehrs-help">No known allergies.</p>'}
        <button type="button" class="app-btn small" data-ehr-ed="add-allergy">+ Add allergy</button></fieldset>
    </section>
    <section class="app-card"><h2 class="app-card-title">Admission history (nursing)</h2>
      ${s.admissionHistory ? `<div class="ehrs-form-grid">${ehrObjectForm(s.admissionHistory, ['admissionHistory'], 1)}</div><button type="button" class="app-btn small danger" data-ehr-ed="remove-item" data-path='["admissionHistory"]'>Remove the admission history</button>`
        : '<button type="button" class="app-btn small" data-ehr-ed="add-admission-history">+ Add an admission history</button>'}
    </section>`;
}

/* ---------- Time points ---------- */

function ehrTimePointsTab() {
  const s = ehrEd.data;
  const tps = s.timePoints || [];
  const sbar = s.sbarResponse;
  return `
    <section class="app-card"><h2 class="app-card-title">Time points</h2>
      <p class="ehrs-help">The stops of the shift clock. The chart shows every entry whose time has been reached, so it only grows. Charting done for a time after the previous time point, up to this one, counts for this time point.</p>
      ${tps.map((tp, i) => `
      <div class="ehrs-tp">
        <div class="ehrs-tp-head"><strong>${i + 1}.</strong>
          ${ehrField('Id', ehrInput(['timePoints', i, 'id'], 'text', tp.id, 'class="ehrs-short"'))}
          ${ehrField('Day', ehrInput(['timePoints', i, 'day'], 'num', tp.day, 'class="ehrs-short"'))}
          ${ehrField('Time', ehrInput(['timePoints', i, 'time'], 'time', tp.time))}
          ${ehrField('Title', ehrInput(['timePoints', i, 'title'], 'text', tp.title))}
          <span class="ehrs-tp-tools">
            <button type="button" class="ehrs-x" data-ehr-ed="move" data-path="${ehrPathAttr(['timePoints', i])}" data-dir="-1" ${i === 0 ? 'disabled' : ''} aria-label="Move up">↑</button>
            <button type="button" class="ehrs-x" data-ehr-ed="move" data-path="${ehrPathAttr(['timePoints', i])}" data-dir="1" ${i === tps.length - 1 ? 'disabled' : ''} aria-label="Move down">↓</button>
            <button type="button" class="ehrs-x" data-ehr-ed="remove-tp" data-index="${i}" aria-label="Remove time point ${ehrEsc(tp.time)}">×</button></span></div>
        <div class="ehrs-form-grid">
          ${ehrField('What the student is told', ehrTextarea(['timePoints', i, 'brief'], 'text', tp.brief, 2), '', true)}
          <label class="ehrs-check wide"><input type="checkbox" data-kind="requires-sbar" data-index="${i}"${(tp.requires || []).includes('sbar') ? ' checked' : ''}> Self-paced students reach this time point only after calling the provider (SBAR) <small>(class-paced runs are never blocked)</small></label>
        </div>
        <p class="ehrs-sub">${ehrKeyEntries(s).filter(k => k.entry.task === tp.id).length} answer-key entries · ${(s.checkpoints || []).filter(c => c.tp === tp.id).length} checkpoint(s)</p>
      </div>`).join('')}
      <button type="button" class="app-btn" data-ehr-ed="add-tp">+ Add a time point</button>
    </section>
    <section class="app-card"><h2 class="app-card-title">The provider’s answer to the SBAR call</h2>
      <p class="ehrs-help">Shown when the student saves an SBAR note. The orders listed (order ids) become telephone orders the student must read back.</p>
      ${sbar ? `<div class="ehrs-form-grid">
        ${ehrField('Provider', ehrInput(['sbarResponse', 'provider'], 'text', sbar.provider))}
        ${ehrField('What the provider says', ehrTextarea(['sbarResponse', 'says'], 'text', sbar.says, 4), '', true)}
        ${ehrField('Orders given (order ids, one per line)', ehrTextarea(['sbarResponse', 'orders'], 'lines', sbar.orders || [], 4), `Order ids in this scenario: ${ehrEsc((s.orders || []).map(o => o.id).join(', ') || 'none yet')}`, true)}
      </div>` : '<button type="button" class="app-btn small" data-ehr-ed="add-sbar">+ Add the provider’s answer</button>'}
    </section>`;
}

/* ---------- Chart ---------- */

function ehrEntrySummary(section, e) {
  const plain = v => String(v == null ? '' : v).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  const pick = {
    bedside: () => (e.text || []).join(' '), providerNotes: () => `${e.type || ''} (${e.author || ''})`, nursingNotes: () => e.title || e.text,
    assessments: () => e.title, vitals: () => [e.t != null ? `T ${e.t}` : '', e.p != null ? `P ${e.p}` : '', e.rr != null ? `RR ${e.rr}` : '', e.sbp != null ? `BP ${e.sbp}/${e.dbp}` : '', e.spo2 != null ? `SpO₂ ${e.spo2}%` : '', e.o2 || ''].filter(Boolean).join(', '),
    io: () => `${e.kind || ''} ${e.route || ''} ${e.amount != null ? `${e.amount} mL` : ''}`, glucose: () => `${e.value} mmol/L`, weights: () => `${e.kg} kg`,
    lines: () => `${e.name} · ${(e.checks || []).length} checks`, respiratory: () => e.text, riskScores: () => e.tool,
    orders: () => `${e.id ? `${e.id}: ` : ''}${e.text}`, mar: () => `${e.name} ${e.dose} ${e.route} (${e.kind}) · ${(e.admin || []).length} administrations`,
    infusions: () => e.name, labs: () => `${e.name} · ${(e.results || []).map(r => r.value).join(', ')}`, micro: () => e.title, imaging: () => e.title,
    carePlans: () => `${e.problem} (priority ${e.priority})`, carePlanEvaluations: () => `${e.plan}: ${e.status}`, interprofessional: () => `${e.discipline}: ${e.problem || ''}`,
    teaching: () => e.topic, transfusions: () => `${e.product}${e.reaction === 'Suspected reaction' ? ': suspected reaction' : ''}`, handoffs: () => `${e.format || 'ISBAR'} to ${e.to || ''}`, newbornCare: () => [e.feedMethod, e.jaundice && `jaundice to ${e.jaundice}`].filter(Boolean).join(' · '), bannerChanges: () => `${e.field}: ${e.value}`
  }[section];
  const text = plain(pick ? pick() : '');
  return text.length > 140 ? `${text.slice(0, 137)}…` : text;
}

function ehrEntryTime(section, e) {
  if (section === 'lines') return e.inserted ? ehrTimeLabel(e.inserted) : '';
  if (section === 'micro') return e.collected ? ehrTimeLabel(e.collected) : '';
  return ehrTimeLabel(e);
}

function ehrChartTab() {
  const s = ehrEd.data;
  const section = ehrEd.section;
  const meta = EHR_SECTIONS.find(x => x[0] === section) || EHR_SECTIONS[0];
  const list = s[section] || [];
  const order = list.map((e, i) => i).sort((a, b) => {
    const ma = ehrMinutes(list[a]), mb = ehrMinutes(list[b]);
    return ma == null || mb == null ? a - b : ma - mb || a - b;
  });
  const nav = EHR_SECTIONS.map(([key, label]) => {
    const n = (s[key] || []).length;
    const keys = ehrKeyEntries(s).filter(k => k.section === key).length;
    return `<button type="button" class="ehrs-secnav${key === section ? ' active' : ''}" data-ehr-section="${key}" aria-current="${key === section}">${ehrEsc(label)}<span>${n}${keys ? ` · ${keys} key` : ''}</span></button>`;
  }).join('');
  const items = order.map(i => {
    const e = list[i];
    const open = ehrEd.open === `${section}:${i}`;
    const nestedKeys = section === 'mar' ? (e.admin || []).filter(a => a.task).length : section === 'lines' ? (e.checks || []).filter(c => c.task).length : 0;
    const tags = [
      e.task ? `<span class="ehrs-tag key">Answer key · ${ehrEsc(ehrTpLabel(e.task))}</span>` : '',
      nestedKeys ? `<span class="ehrs-tag key">${nestedKeys} answer-key ${section === 'mar' ? 'administration' : 'check'}${nestedKeys === 1 ? '' : 's'}</span>` : '',
      e.role === 'student' && !e.task ? '<span class="ehrs-tag">Primary nurse</span>' : '',
      e.optional ? '<span class="ehrs-tag">Optional</span>' : ''
    ].join('');
    const jsonMode = ehrEd.jsonMode.has(`${section}:${i}`);
    return `<li class="ehrs-entry${open ? ' open' : ''}${e.task ? ' is-key' : ''}">
      <button type="button" class="ehrs-entry-head" data-ehr-ed="toggle-entry" data-key="${section}:${i}" aria-expanded="${open}">
        <span class="ehrs-entry-time">${ehrEsc(ehrEntryTime(section, e) || '—')}</span>
        <span class="ehrs-entry-text">${ehrEsc(ehrEntrySummary(section, e) || '(empty)')}</span>${tags}</button>
      ${open ? `<div class="ehrs-entry-body">
        ${jsonMode ? `${ehrField('Entry (JSON)', ehrTextarea([section, i], 'json', e, Math.min(30, ehrJsonText(e).split('\n').length + 1), 'spellcheck="false" class="ehrs-code"'), 'Changes apply when the JSON is valid.', true)}`
          : `<div class="ehrs-form-grid">${ehrObjectForm(e, [section, i], 0)}</div>`}
        <div class="ehrs-row">
          <button type="button" class="app-btn small" data-ehr-ed="json-toggle" data-key="${section}:${i}">${jsonMode ? 'Back to the form' : 'Edit as JSON'}</button>
          <button type="button" class="app-btn small" data-ehr-ed="duplicate-entry" data-section="${section}" data-index="${i}">Duplicate</button>
          <button type="button" class="app-btn small danger" data-ehr-ed="delete-entry" data-section="${section}" data-index="${i}">Delete</button>
        </div></div>` : ''}
    </li>`;
  }).join('');
  return `<div class="ehrs-chart">
    <nav class="ehrs-secnav-list" aria-label="Chart sections">${nav}</nav>
    <section class="app-card ehrs-chart-main"><div class="app-card-head"><div><h2 class="app-card-title">${ehrEsc(meta[1])}</h2><p class="app-card-sub">${ehrEsc(meta[2])}</p></div>
      <div class="ehrs-row"><button type="button" class="app-btn small primary" data-ehr-ed="add-entry" data-section="${section}">+ Add</button>
      ${EHR_KEY_LISTS.includes(section) ? `<button type="button" class="app-btn small" data-ehr-ed="add-entry" data-section="${section}" data-key-entry="1">+ Add an answer-key entry</button>` : ''}</div></div>
      ${list.length ? `<ul class="ehrs-entries">${items}</ul>` : '<p class="app-card-sub">Nothing here yet.</p>'}
    </section></div>`;
}

function ehrNewEntry(section, asKey) {
  const s = ehrEd.data;
  const entry = ehrCopy(EHR_TEMPLATES[section] || {});
  const tps = s.timePoints || [];
  const tp = tps[0];
  if (EHR_TIMED.has(section)) {
    entry.day = tp ? tp.day : (s.shift ? s.shift.day : 1);
    entry.time = tp ? tp.time : (s.shift ? s.shift.start : '0800');
  }
  if (section === 'labs') entry.results.forEach(r => { r.day = entry.day || (s.shift && s.shift.day) || 1; r.time = '0600'; });
  if (section === 'infusions') entry.rates.forEach(r => { r.day = (s.shift && s.shift.day) || 1; });
  if (EHR_ID_PREFIX[section]) entry.id = ehrNextId(section);
  if (asKey && tp) {
    entry.role = 'student';
    entry.by = 'Primary nurse';
    entry.task = tp.id;
  }
  // Order the keys as the EHR's entries are written: day, time first.
  const ordered = {};
  ['id', 'day', 'time'].forEach(k => { if (k in entry) ordered[k] = entry[k]; });
  Object.keys(entry).forEach(k => { if (!(k in ordered)) ordered[k] = entry[k]; });
  return ordered;
}

function ehrNextId(section) {
  const prefix = EHR_ID_PREFIX[section];
  const used = new Set((ehrEd.data[section] || []).map(e => e.id));
  let n = (ehrEd.data[section] || []).length + 1;
  while (used.has(`${prefix}${section === 'orders' ? '' : '-'}${n}`)) n++;
  return `${prefix}${section === 'orders' ? '' : '-'}${n}`;
}

/* ---------- Answer key ---------- */

function ehrSectionLabel(section) {
  const m = EHR_SECTIONS.find(x => x[0] === section);
  return m ? m[1] : section;
}

function ehrKeyTab() {
  const s = ehrEd.data;
  const tps = s.timePoints || [];
  const keys = ehrKeyEntries(s);
  const orphan = keys.filter(k => !tps.some(tp => tp.id === k.entry.task));
  const cards = tps.map((tp, i) => {
    const prev = i > 0 ? tps[i - 1] : null;
    const mine = keys.filter(k => k.entry.task === tp.id);
    const cps = (s.checkpoints || []).filter(c => c.tp === tp.id);
    return `<section class="app-card ehrs-keytp"><div class="app-card-head"><div>
        <h2 class="app-card-title">${ehrEsc(tp.time)} · ${ehrEsc(tp.title || tp.id)}</h2>
        <p class="app-card-sub">Students’ charting for a time after ${ehrEsc(prev ? prev.time : (s.shift && s.shift.start) || 'the shift start')} up to ${ehrEsc(tp.time)} counts here; charted later, it is a late entry (½ point).${(tp.requires || []).includes('sbar') ? ' Reached only after the SBAR call (self-paced).' : ''}</p></div>
        <label class="ehrs-inline">Add an answer-key entry: <select data-ehr-add-key="${ehrEsc(tp.id)}"><option value="">Choose…</option>${EHR_KEY_LISTS.map(k => `<option value="${k}">${ehrEsc(ehrSectionLabel(k))}</option>`).join('')}<option value="mar">MAR administration</option><option value="lines">IV site check</option></select></label></div>
      ${mine.length ? mine.map(k => ehrKeyItemHTML(k)).join('') : '<p class="app-card-sub">No answer-key entries: students have no charting tasks at this time point (only orders to acknowledge and checkpoints).</p>'}
      ${cps.length ? `<p class="ehrs-sub">Checkpoint${cps.length === 1 ? '' : 's'} here: ${cps.map(c => ehrEsc(c.title || c.id)).join(', ')} (Checkpoints tab).</p>` : ''}
    </section>`;
  }).join('');
  return `<p class="ehrs-help">The answer key is the primary nurse’s charting: entries with a time point. Students do not see them; each becomes a task of that time point, scored 1 point when charted on time (½ if late) plus 1 point per matching detail. Mark an entry “Optional” to keep it in the key without making it a task. Written work (notes, SBAR, care plans, teaching, handoff) also gets your rating in Review submissions.</p>
    ${orphan.length ? `<div class="ehrs-notice error" role="alert">${orphan.length} answer-key entr${orphan.length === 1 ? 'y points' : 'ies point'} to a time point that does not exist: ${orphan.map(k => `${ehrEsc(ehrSectionLabel(k.section))} ${ehrEsc(ehrTimeLabel(k.entry))} (${ehrEsc(k.entry.task)})`).join(', ')}.</div>` : ''}
    ${cards}`;
}

function ehrKeyPath(k) {
  return k.sub ? [k.section, k.index, k.sub, k.subIndex] : [k.section, k.index];
}

function ehrKeyItemHTML(k) {
  const e = k.entry;
  const path = ehrKeyPath(k);
  const title = k.section === 'mar' ? `${k.row.name} ${k.row.dose}${e.for ? ` (${e.for} dose)` : ''}: ${e.status || ''}`
    : k.section === 'lines' ? `IV site check: ${k.row.name}` : `${ehrSectionLabel(k.section)}: ${ehrEntrySummary(k.section, e)}`;
  return `<div class="ehrs-keyitem${e.optional ? ' optional' : ''}">
    <div class="ehrs-keyitem-head"><span class="ehrs-entry-time">${ehrEsc(ehrTimeLabel(e))}</span><strong>${ehrEsc(title)}</strong>
      <span class="ehrs-row">
        <label class="ehrs-check"><input type="checkbox" data-path="${ehrPathAttr(path.concat('optional'))}" data-kind="flag"${e.optional ? ' checked' : ''}> Optional</label>
        <select data-path="${ehrPathAttr(path.concat('task'))}" data-kind="task" aria-label="Time point">${ehrTpOptions(e.task, 'Not an answer key')}</select>
        <button type="button" class="app-btn small" data-ehr-ed="goto-entry" data-section="${k.section}" data-index="${k.index}">Edit the entry</button></span></div>
    <div class="ehrs-scoring">${ehrScoringHTML(k)}</div></div>`;
}

function ehrChipStateList(path, items, expect, avoid, label) {
  return `<div class="ehrs-chips" role="group" aria-label="${ehrEsc(label)}">${items.map(item => {
    const state = (expect || []).includes(item) ? 'expect' : (avoid || []).includes(item) ? 'avoid' : '';
    const text = state === 'expect' ? 'Should mark' : state === 'avoid' ? 'Should not mark' : 'Not scored';
    return `<button type="button" class="ehrs-chip ${state}" data-ehr-ed="chip" data-path="${ehrPathAttr(path)}" data-item="${ehrEsc(item)}" aria-label="${ehrEsc(item)}: ${text}" title="${text} (click to change)">${state === 'expect' ? '✓ ' : state === 'avoid' ? '✗ ' : ''}${ehrEsc(item)}</button>`;
  }).join('')}</div>`;
}

function ehrChoiceList(path, choices, value, label) {
  const list = Array.isArray(value) ? value : [];
  const extra = list.filter(v => !choices.includes(v));
  return `<fieldset class="ehrs-choices"><legend>${ehrEsc(label)}</legend>${choices.concat(extra).map(c => `<label class="ehrs-check"><input type="checkbox" data-path="${ehrPathAttr(path)}" data-kind="member" value="${ehrEsc(c)}"${list.includes(c) ? ' checked' : ''}> ${ehrEsc(c)}</label>`).join('')}</fieldset>`;
}

// The scoring details of one answer-key entry, by kind. Paths point at the entry's "scoring".
function ehrScoringHTML(k) {
  const e = k.entry;
  const sc = e.scoring || {};
  const p = ehrKeyPath(k).concat('scoring');
  if (k.section === 'assessments') {
    const systems = EHR_ASSESSMENT_CHIPS.filter(([name]) => (e.systems || []).some(x => x[0] === name) || (sc.expect && sc.expect[name]) || (sc.avoid && sc.avoid[name]));
    const others = name => [].concat(((sc.expect || {})[name] || []), ((sc.avoid || {})[name] || [])).filter(x => !EHR_ASSESSMENT_CHIPS.find(c => c[0] === name)[1].includes(x));
    return `<p class="ehrs-help">Click a finding: ✓ the student should mark it (1 point), ✗ marking it costs a point, plain = not scored. For “either of two”, write it below as “A|B”.</p>
      ${systems.map(([name, chips]) => `<div class="ehrs-system"><strong>${ehrEsc(name)}</strong>${ehrChipStateList(p.concat([['@sys', name]]), chips, (sc.expect || {})[name], (sc.avoid || {})[name], name)}
        ${(() => { const either = others(name).filter(x => ((sc.expect || {})[name] || []).includes(x)); return `<details class="ehrs-either"${either.length ? ' open' : ''}><summary>Either-or findings${either.length ? ` (${either.length})` : ''}</summary>${ehrField('One per line, written “A|B”: marking either scores', ehrTextarea(p.concat('expect', name), 'lines-either', either, Math.max(1, either.length)), '', true)}</details>`; })()}</div>`).join('')}
      ${systems.length < EHR_ASSESSMENT_CHIPS.length ? `<p class="ehrs-sub">Systems not in this assessment are not scored: ${EHR_ASSESSMENT_CHIPS.filter(c => !systems.includes(c)).map(c => ehrEsc(c[0])).join(', ')}.</p>` : ''}`;
  }
  if (k.section === 'lines') {
    return `<p class="ehrs-help">✓ should mark, ✗ marking it costs a point.</p>${ehrChipStateList(p.concat([['@flat']]), EHR_LINE_FINDINGS, sc.expect, sc.avoid, 'IV site findings')}`;
  }
  if (k.section === 'carePlans') {
    const problems = ehrEd.data.carePlanProblems || [];
    return `<div class="ehrs-form-grid">
      ${ehrChoiceList(p.concat('accept'), problems.length ? problems : [e.problem], sc.accept || [e.problem], 'Problems accepted (from the suggestions in Settings)')}
      ${ehrField('Priorities accepted (for example 1 or 1, 2)', `<input type="text" data-path="${ehrPathAttr(p.concat('priority'))}" data-kind="numbers" value="${ehrEsc((sc.priority || [e.priority]).join(', '))}">`)}
    </div><p class="ehrs-sub">Without a choice, only “${ehrEsc(e.problem)}” at priority ${ehrEsc(e.priority)} scores.</p>`;
  }
  if (k.section === 'carePlanEvaluations') return '<p class="ehrs-sub">Scored: the plan evaluated (the problems its care plan accepts). Goal status and next step are shown beside the key, not scored.</p>';
  if (k.section === 'interprofessional') {
    return `${ehrChoiceList(p.concat('accept'), EHR_DISCIPLINES, sc.accept || [e.discipline], 'Disciplines accepted')}<p class="ehrs-sub">How it was communicated is shown, not scored.</p>`;
  }
  if (k.section === 'teaching') {
    const topics = ehrEd.data.teachingTopics || [];
    return `<div class="ehrs-form-grid">
      ${ehrChoiceList(p.concat('accept'), topics.length ? topics : [e.topic], sc.accept || [e.topic], 'Topics accepted')}
      ${ehrField('Or a topic that matches (regular expression, not case-sensitive)', `<input type="text" data-path="${ehrPathAttr(p.concat('acceptRegex'))}" data-kind="text-or-delete" value="${ehrEsc(sc.acceptRegex || '')}" placeholder="for example spiromet|deep breath" spellcheck="false">`)}
      ${ehrChoiceList(p.concat('learners'), EHR_TEACH_LEARNERS, sc.learners || e.learners, 'Learners who must be included')}
      ${ehrChoiceList(p.concat('methods'), EHR_TEACH_METHODS, sc.methods || [], 'Checked understanding with any of')}
    </div>`;
  }
  if (k.section === 'mar') {
    const statuses = ['Given', 'Held'].concat(e.status && !['Given', 'Held'].includes(e.status) ? [e.status] : []);
    const row = k.row;
    const checks = ['given or held'];
    if (e.status === 'Given') {
      if (e.for) checks.push(`time within 60 minutes of ${e.for}`);
      if (row.scale) checks.push('dose from the correction scale');
      (row.assess || []).forEach(a => checks.push({ bp: 'blood pressure before the dose', glucose: 'glucose before the dose', t: 'temperature', pain: 'pain' }[a] || a));
      if (row.site === 'subcut') checks.push('injection site recorded');
      checks.push('no safety alert overridden');
    }
    return `${ehrChoiceList(p.concat('acceptStatus'), statuses, sc.acceptStatus || [e.status], 'Accepted decisions')}
      <p class="ehrs-sub">Scored: ${ehrEsc(checks.join(', '))}.${e.for ? '' : ' Give the dose’s due time (“Dose due at”) so the student’s entry is matched to this dose.'}</p>`;
  }
  const auto = {
    vitals: 'every value in the key (temperature ± 0.1, pulse, respirations, blood pressure, SpO₂, oxygen, pain)',
    io: 'kind and route, and the amount; the description is shown',
    glucose: 'the value',
    riskScores: 'each item’s choice; the total is shown',
    nursingNotes: 'charted on time; the text is rated by you (Met / Partly met / Not met)',
    respiratory: 'charted on time',
    handoffs: `the report format (${ehrEd.data.handoffFormat || 'ISBAR'}); the content is rated by you`
  }[k.section];
  return `<p class="ehrs-sub">Scored automatically: ${ehrEsc(auto || 'charted on time')}.</p>`;
}

/* ---------- Checkpoints ---------- */

function ehrQuestionTypeLabel(type) {
  return (typeof getQuestionTypeLabel === 'function' && getQuestionTypeLabel(type)) || type;
}

function ehrQuestionProblems(q) {
  if (typeof screenProblem !== 'function') return [];
  const p = screenProblem(q);
  return p ? [p] : [];
}

function ehrCheckpointsTab() {
  const s = ehrEd.data;
  const cps = s.checkpoints || [];
  return `<p class="ehrs-help">A checkpoint opens at its time point with questions in the question bank’s format, answered in the real exam player beside the chart. Self-paced students can’t move on until it is finished. Write the questions in the Question bank (for example as a hidden stand-alone question), then copy them here.</p>
    <section class="app-card">${ehrRadioGroup('Mode', ['checkpointMode'], s.checkpointMode, [['practice', 'Practice', 'Score, answers and rationale after Submit.'], ['exam', 'Exam conditions', 'Nothing shown; locked once finished.']])}</section>
    ${cps.map((cp, ci) => `
    <section class="app-card ehrs-cp">
      <div class="app-card-head"><h2 class="app-card-title">${ehrEsc(cp.title || cp.id)}</h2>
        <span class="ehrs-row"><button type="button" class="ehrs-x" data-ehr-ed="move" data-path="${ehrPathAttr(['checkpoints', ci])}" data-dir="-1" ${ci === 0 ? 'disabled' : ''} aria-label="Move up">↑</button>
        <button type="button" class="ehrs-x" data-ehr-ed="move" data-path="${ehrPathAttr(['checkpoints', ci])}" data-dir="1" ${ci === cps.length - 1 ? 'disabled' : ''} aria-label="Move down">↓</button>
        <button type="button" class="app-btn small danger" data-ehr-ed="remove-item" data-path="${ehrPathAttr(['checkpoints', ci])}" data-confirm-text="Delete this checkpoint?">Delete</button></span></div>
      <div class="ehrs-form-grid">
        ${ehrField('Id', ehrInput(['checkpoints', ci, 'id'], 'text', cp.id))}
        ${ehrField('Time point', `<select data-path="${ehrPathAttr(['checkpoints', ci, 'tp'])}" data-kind="text">${ehrTpOptions(cp.tp, (s.timePoints || []).some(t => t.id === cp.tp) ? '' : 'Choose a time point')}</select>`)}
        ${ehrField('Title', ehrInput(['checkpoints', ci, 'title'], 'text', cp.title))}
        ${ehrField('Introduction', ehrTextarea(['checkpoints', ci, 'intro'], 'text', cp.intro, 2), '', true)}
      </div>
      <ol class="ehrs-questions">${(cp.questions || []).map((q, qi) => {
        const question = q.question || {};
        const probs = ehrQuestionProblems(question);
        const jsonKey = `cp:${ci}:${qi}`;
        const stem = String(question.stem || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
        return `<li class="ehrs-question">
          <div class="ehrs-question-head">
            <select data-path="${ehrPathAttr(['checkpoints', ci, 'questions', qi, 'step'])}" data-kind="num-select" aria-label="Clinical judgment step">${EHR_CJ_STEPS.map((n, i) => `<option value="${i}"${Number(q.step) === i ? ' selected' : ''}>${ehrEsc(n)}</option>`).join('')}</select>
            <span class="ehrs-tag">${ehrEsc(ehrQuestionTypeLabel(question.type))}</span>
            ${probs.length ? `<span class="ehrs-tag warn">${ehrEsc(probs.join('; '))}</span>` : '<span class="ehrs-tag ok">Answer key complete</span>'}
            <span class="ehrs-row">
              <button type="button" class="ehrs-x" data-ehr-ed="move" data-path="${ehrPathAttr(['checkpoints', ci, 'questions', qi])}" data-dir="-1" ${qi === 0 ? 'disabled' : ''} aria-label="Move up">↑</button>
              <button type="button" class="ehrs-x" data-ehr-ed="move" data-path="${ehrPathAttr(['checkpoints', ci, 'questions', qi])}" data-dir="1" ${qi === cp.questions.length - 1 ? 'disabled' : ''} aria-label="Move down">↓</button>
              <button type="button" class="app-btn small" data-ehr-ed="json-toggle" data-key="${jsonKey}">${ehrEd.jsonMode.has(jsonKey) ? 'Close JSON' : 'Edit as JSON'}</button>
              <button type="button" class="app-btn small danger" data-ehr-ed="remove-item" data-path="${ehrPathAttr(['checkpoints', ci, 'questions', qi])}">Remove</button></span></div>
          <p class="ehrs-stem">${ehrEsc(stem.length > 220 ? `${stem.slice(0, 217)}…` : stem || '(no question text)')}</p>
          ${ehrEd.jsonMode.has(jsonKey) ? ehrField('Question (JSON, the question bank’s format)', ehrTextarea(['checkpoints', ci, 'questions', qi, 'question'], 'json', question, 14, 'spellcheck="false" class="ehrs-code"'), 'Changes apply when the JSON is valid.', true) : ''}
        </li>`;
      }).join('')}</ol>
      ${ehrBankPickerHTML(ci)}
    </section>`).join('')}
    <button type="button" class="app-btn" data-ehr-ed="add-checkpoint">+ Add a checkpoint</button>`;
}

// Questions of the question bank to copy into a checkpoint: stand-alone questions and case study screens.
function ehrBankQuestions() {
  const out = [];
  (typeof standaloneQuestions !== 'undefined' ? standaloneQuestions : []).forEach(item => (item.screens || []).forEach((sc, i) => {
    if (sc.question && sc.question.type) out.push({ key: `${item.id}#${i}`, label: `${item.title || item.id}${item.screens.length > 1 ? ` · screen ${i + 1}` : ''}`, group: 'Stand-alone questions', step: sc.step, question: sc.question });
  }));
  (typeof caseStudies !== 'undefined' ? caseStudies : []).forEach(item => (item.screens || []).forEach((sc, i) => {
    if (sc.question && sc.question.type) out.push({ key: `${item.id}#${i}`, label: `${item.title || item.id} · screen ${i + 1}`, group: 'Case study screens', step: sc.step, question: sc.question });
  }));
  return out;
}

function ehrBankPickerHTML(ci) {
  if (ehrEd.bankPick == null || ehrEd.bankPick.ci !== ci) {
    return `<div class="ehrs-row"><button type="button" class="app-btn small" data-ehr-ed="bank-pick" data-index="${ci}">+ Copy a question from the question bank</button>
      <button type="button" class="app-btn small" data-ehr-ed="add-question-json" data-index="${ci}">+ Paste a question (JSON)</button></div>`;
  }
  const q = ehrEd.bankPick.query.trim().toLowerCase();
  const matches = ehrBankQuestions().filter(x => !q || x.label.toLowerCase().includes(q) || String(x.question.stem || '').toLowerCase().includes(q)).slice(0, 40);
  return `<div class="ehrs-bankpick">
    <label class="ehrs-field wide"><span>Find a question (title or question text)</span><input type="search" id="ehrs-bank-search" value="${ehrEsc(ehrEd.bankPick.query)}" autocomplete="off"></label>
    <ul class="ehrs-banklist">${matches.map(x => `<li><button type="button" data-ehr-ed="bank-copy" data-index="${ci}" data-key="${ehrEsc(x.key)}">
      <strong>${ehrEsc(x.label)}</strong><span class="ehrs-sub">${ehrEsc(ehrQuestionTypeLabel(x.question.type))} · ${ehrEsc(String(x.question.stem || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 140))}</span></button></li>`).join('') || '<li class="ehrs-sub">No question matches.</li>'}</ul>
    <button type="button" class="app-btn small" data-ehr-ed="bank-cancel">Close</button></div>`;
}

/* ---------- Check ---------- */

// Problems: { level: 'error' (blocks saving) | 'warn', text, tab }.
function ehrScenarioProblems(s) {
  const out = [];
  const err = (text, tab) => out.push({ level: 'error', text, tab });
  const warn = (text, tab) => out.push({ level: 'warn', text, tab });
  if (!EHR_ID_PATTERN.test(String(s.id || ''))) err('The id must be 2–64 lower-case letters, digits or hyphens.', 'settings');
  if (!String(s.title || '').trim()) err('The scenario needs a title.', 'settings');
  if (!s.shift || !ehrValidTime(s.shift.start) || !ehrValidTime(s.shift.end) || s.shift.day == null) err('The shift needs a day, a start and an end (HHMM).', 'settings');
  if (!['ISBAR', 'I-PASS', undefined].includes(s.handoffFormat)) err('The handoff format must be ISBAR or I-PASS.', 'settings');
  const tps = s.timePoints || [];
  if (!tps.length) err('The scenario needs at least one time point.', 'timepoints');
  const ids = new Set();
  let prevM = s.shift ? ehrMinutes({ day: s.shift.day, time: s.shift.start }) : null;
  tps.forEach((tp, i) => {
    if (!tp.id) err(`Time point ${i + 1} needs an id.`, 'timepoints');
    else if (ids.has(tp.id)) err(`Two time points have the id “${tp.id}”.`, 'timepoints');
    ids.add(tp.id);
    const m = ehrMinutes(tp);
    if (m == null || tp.day == null) { err(`Time point ${i + 1} needs a day and a time (HHMM).`, 'timepoints'); return; }
    if (prevM != null && m <= prevM) warn(`Time point ${tp.time} is not later than the one before it (or the shift start).`, 'timepoints');
    prevM = m;
    if (!String(tp.title || '').trim()) warn(`Time point ${tp.time} has no title.`, 'timepoints');
    if ((tp.requires || []).includes('sbar') && !s.sbarResponse) warn(`Time point ${tp.time} needs the SBAR call, but there is no provider’s answer.`, 'timepoints');
  });
  if (s.shift && tps.length) {
    const end = ehrMinutes({ day: s.shift.day, time: s.shift.end });
    const last = ehrMinutes(tps[tps.length - 1]);
    if (end != null && last != null && end > ehrMinutes({ day: s.shift.day, time: s.shift.start }) && last > end) warn('The last time point is after the end of the shift.', 'timepoints');
  }
  // Entries
  EHR_SECTIONS.forEach(([key, label]) => (s[key] || []).forEach((e, i) => {
    if (EHR_TIMED.has(key) && (ehrMinutes(e) == null || e.day == null)) err(`${label}: entry ${i + 1} needs a day and a time (HHMM).`, 'chart');
    Object.entries(e || {}).forEach(([f, v]) => { if (v === null) warn(`${label} ${ehrTimeLabel(e) || i + 1}: “${ehrHumanize(f)}” is empty.`, 'chart'); });
  }));
  const orderIds = (s.orders || []).map(o => o.id);
  if (new Set(orderIds).size !== orderIds.length) err('Two orders share an id.', 'chart');
  const marIds = (s.mar || []).map(r => r.id);
  if (new Set(marIds).size !== marIds.length) err('Two MAR rows share an id.', 'chart');
  (s.mar || []).forEach(r => {
    if (r.order && !orderIds.includes(r.order)) warn(`MAR ${r.name}: order “${r.order}” is not in the orders.`, 'chart');
    if (!['once', 'continuous', 'scheduled', 'prn'].includes(r.kind)) err(`MAR ${r.name}: kind must be once, continuous, scheduled or prn.`, 'chart');
    (r.times || []).forEach(t => { if (!ehrValidTime(t)) err(`MAR ${r.name}: “${t}” is not a time (HHMM).`, 'chart'); });
  });
  (s.sbarResponse && s.sbarResponse.orders || []).forEach(id => { if (!orderIds.includes(id)) warn(`The provider’s answer lists order “${id}”, which is not in the orders.`, 'timepoints'); });
  const planIds = (s.carePlans || []).map(p => p.id);
  (s.carePlanEvaluations || []).forEach(ev => { if (!planIds.includes(ev.plan)) warn(`Care plan evaluation ${ehrTimeLabel(ev)}: plan “${ev.plan}” is not a care plan id.`, 'chart'); });
  // Answer key
  const keys = ehrKeyEntries(s);
  keys.forEach(k => {
    const i = tps.findIndex(tp => tp.id === k.entry.task);
    const where = `${ehrSectionLabel(k.section)} ${ehrTimeLabel(k.entry)}`;
    if (i < 0) { err(`${where}: answer key for “${k.entry.task}”, which is not a time point.`, 'key'); return; }
    const m = ehrMinutes(k.entry);
    const from = i > 0 ? ehrMinutes(tps[i - 1]) : (s.shift ? ehrMinutes({ day: s.shift.day, time: s.shift.start }) - 1 : null);
    const to = i < tps.length - 1 ? ehrMinutes(tps[i + 1]) : Infinity;
    if (m != null && from != null && (m <= from || m > to)) warn(`${where}: the primary nurse charts it at ${k.entry.time}, outside time point ${tps[i].time} (after ${i > 0 ? tps[i - 1].time : 'the shift start'}, before the next time point).`, 'key');
    if (k.section === 'mar' && k.row.kind === 'scheduled' && !k.entry.for) warn(`${where}: give the dose’s due time (“Dose due at”).`, 'key');
    if (k.section === 'assessments' && !(k.entry.scoring && k.entry.scoring.expect)) warn(`${where}: no findings marked to expect, so only “charted on time” scores.`, 'key');
    const sc = k.entry.scoring || {};
    if (k.section === 'assessments') ['expect', 'avoid'].forEach(kind => Object.entries(sc[kind] || {}).forEach(([sys, items]) => {
      const chips = (EHR_ASSESSMENT_CHIPS.find(c => c[0] === sys) || [null, []])[1];
      if (!chips.length) warn(`${where}: “${sys}” is not a body system of the assessment form.`, 'key');
      items.forEach(item => item.split('|').forEach(x => { if (chips.length && !chips.includes(x)) warn(`${where}: “${x}” (${sys}) is not a finding in the assessment form, so no student can mark it.`, 'key'); }));
    }));
    if (sc.acceptRegex) { try { new RegExp(sc.acceptRegex, 'i'); } catch (e) { err(`${where}: the topic pattern is not a valid regular expression.`, 'key'); } }
  });
  tps.forEach(tp => {
    if (!keys.some(k => k.entry.task === tp.id && !k.entry.optional) && !(s.checkpoints || []).some(c => c.tp === tp.id)) warn(`Time point ${tp.time}: no tasks (no answer-key entries and no checkpoint).`, 'key');
  });
  // Checkpoints
  const cpIds = new Set();
  (s.checkpoints || []).forEach((cp, ci) => {
    const name = `Checkpoint “${cp.title || cp.id || ci + 1}”`;
    if (!cp.id) err(`${name} needs an id.`, 'checkpoints');
    else if (cpIds.has(cp.id)) err(`Two checkpoints have the id “${cp.id}”.`, 'checkpoints');
    cpIds.add(cp.id);
    if (!tps.some(tp => tp.id === cp.tp)) err(`${name}: choose its time point.`, 'checkpoints');
    if (!(cp.questions || []).length) warn(`${name} has no questions.`, 'checkpoints');
    (cp.questions || []).forEach((q, qi) => {
      if (!(q.step >= 0 && q.step <= 5)) warn(`${name}, question ${qi + 1}: choose its clinical judgment step.`, 'checkpoints');
      ehrQuestionProblems(q.question || {}).forEach(p => warn(`${name}, question ${qi + 1}: ${p}.`, 'checkpoints'));
    });
  });
  if (/\bcues?\b/i.test(JSON.stringify((s.checkpoints || []).map(c => c.questions)))) warn('A checkpoint question or rationale uses the word “cue(s)” (not NCLEX® wording).', 'checkpoints');
  scenarioTextWarnings(s).forEach(w => warn(w.text, w.tab)); // units and conversions (js/content-checks.js)
  return out;
}

function ehrCheckTab(problems) {
  const tabName = id => (EHR_TABS.find(t => t[0] === id) || [id, id])[1];
  if (!problems.length) return '<section class="app-card"><h2 class="app-card-title">No problems found</h2><p class="app-card-sub">Preview the scenario in the EHR and chart it as a student to check the timeline and the scoring.</p></section>';
  const group = level => problems.filter(p => p.level === level);
  const list = items => `<ul class="ehrs-problems">${items.map(p => `<li><span>${ehrEsc(p.text)}</span> <button type="button" class="ehrs-link" data-ehr-tab="${p.tab}">${ehrEsc(tabName(p.tab))}</button></li>`).join('')}</ul>`;
  return `${group('error').length ? `<section class="app-card"><h2 class="app-card-title">Must be fixed before saving (${group('error').length})</h2>${list(group('error'))}</section>` : ''}
    ${group('warn').length ? `<section class="app-card"><h2 class="app-card-title">Worth checking (${group('warn').length})</h2>${list(group('warn'))}</section>` : ''}`;
}

/* ---------- JSON ---------- */

function ehrJsonTab() {
  return `<section class="app-card"><h2 class="app-card-title">The whole scenario as JSON</h2>
    <p class="app-card-sub">For changes the forms don’t offer. “Apply” replaces the scenario in the editor (save afterwards); nothing changes while the JSON is not valid.</p>
    <textarea id="ehrs-json" aria-label="The scenario as JSON" class="ehrs-code" rows="30" spellcheck="false">${ehrEsc(JSON.stringify(ehrEd.data, null, 2))}</textarea>
    <p class="ehrs-sub" id="ehrs-json-msg" role="status"></p>
    <div class="ehrs-row"><button type="button" class="app-btn primary" data-ehr-ed="json-apply">Apply</button><button type="button" class="app-btn" data-ehr-ed="download">Download JSON</button></div></section>`;
}

/* ---------- Changes ---------- */

let ehrDraftTimer = null;

function ehrChanged(opts) {
  clearTimeout(ehrDraftTimer);
  ehrDraftTimer = setTimeout(() => {
    if (!ehrEd.data) return;
    if (ehrIsDirty() || !ehrEd.base) writeEhrDraft(ehrEd.id, { data: ehrEd.data, published: ehrEd.published, at: new Date().toISOString(), rev: ehrEd.rev });
    else writeEhrDraft(ehrEd.id, null);
  }, 300);
  if (opts && opts.rerender) ehrRefreshPanel();
  else ehrUpdateStatus();
}

function ehrReadInput(el) {
  const kind = el.dataset.kind;
  const path = el.dataset.path ? JSON.parse(el.dataset.path) : null;
  const v = el.value;
  if (kind === 'published') { ehrEd.published = el.checked; return true; }
  if (kind === 'requires-sbar') {
    const tp = ehrEd.data.timePoints[Number(el.dataset.index)];
    const req = (tp.requires || []).filter(r => r !== 'sbar');
    if (el.checked) req.push('sbar');
    if (req.length) tp.requires = req; else delete tp.requires;
    return true;
  }
  if (!path) return false;
  if (kind === 'text') {
    // A time point id renamed: carry it to the answer key and the checkpoints.
    if (path[0] === 'timePoints' && path[2] === 'id') ehrRenameTimePoint(ehrGet(ehrEd.data, path), v);
    ehrSet(ehrEd.data, path, v);
    if (path.length === 1 && path[0] === 'id') ehrRenameNewScenario(v);
    return true;
  }
  if (kind === 'text-or-delete') { ehrSet(ehrEd.data, path, v.trim() ? v.trim() : undefined); ehrTidyScoring(path); return true; }
  if (kind === 'radio') { if (el.checked) ehrSet(ehrEd.data, path, v); return true; }
  if (kind === 'num' || kind === 'num-select') {
    const n = v.trim() === '' ? null : Number(v);
    el.classList.toggle('invalid', n != null && !Number.isFinite(n));
    if (n == null || Number.isFinite(n)) ehrSet(ehrEd.data, path, n);
    return true;
  }
  if (kind === 'numbers') {
    const nums = v.split(/[,\s]+/).filter(Boolean).map(Number);
    const ok = nums.every(Number.isFinite);
    el.classList.toggle('invalid', !ok);
    if (ok) { ehrSet(ehrEd.data, path, nums.length ? nums : undefined); ehrTidyScoring(path); }
    return true;
  }
  if (kind === 'lines') { ehrSet(ehrEd.data, path, v.split('\n').map(x => x.trim()).filter(Boolean)); return true; }
  if (kind === 'lines-either') {
    // Either-or findings: keep the chip findings, replace the written ones.
    const sys = path[path.length - 1];
    const chips = (EHR_ASSESSMENT_CHIPS.find(c => c[0] === sys) || [null, []])[1];
    const current = (ehrGet(ehrEd.data, path) || []).filter(x => chips.includes(x));
    const written = v.split('\n').map(x => x.trim()).filter(Boolean);
    const next = current.concat(written);
    ehrSet(ehrEd.data, path, next.length ? next : undefined);
    ehrTidyScoring(path);
    return true;
  }
  if (kind === 'json') {
    try {
      const parsed = JSON.parse(v);
      el.classList.remove('invalid');
      ehrSet(ehrEd.data, path, parsed);
    } catch (e) {
      el.classList.add('invalid');
      return false;
    }
    return true;
  }
  if (kind === 'flag') { ehrSet(ehrEd.data, path, el.checked ? true : undefined); return true; }
  if (kind === 'task') {
    const entryPath = path.slice(0, -1);
    const entry = ehrGet(ehrEd.data, entryPath);
    if (v) {
      entry.task = v;
      if (!entry.role) entry.role = 'student';
    } else {
      delete entry.task;
    }
    return 'rerender';
  }
  if (kind === 'member') {
    const list = (ehrGet(ehrEd.data, path) || ehrDefaultMembers(path)).slice();
    const i = list.indexOf(v);
    if (el.checked && i < 0) list.push(v);
    if (!el.checked && i >= 0) list.splice(i, 1);
    ehrSet(ehrEd.data, path, list.length ? list : undefined);
    ehrTidyScoring(path);
    return true;
  }
  return false;
}

// What a scoring list means while it is not written (the key's own value), so the first click starts from it.
function ehrDefaultMembers(path) {
  const field = path[path.length - 1];
  const entry = ehrGet(ehrEd.data, path.slice(0, -2));
  if (!entry) return [];
  if (field === 'accept') return [entry.problem || entry.discipline || entry.topic].filter(Boolean);
  if (field === 'acceptStatus') return [entry.status].filter(Boolean);
  if (field === 'learners') return entry.learners || [];
  return [];
}

// Drop empty scoring objects.
function ehrTidyScoring(path) {
  const i = path.lastIndexOf('scoring');
  if (i < 0) return;
  const scPath = path.slice(0, i + 1);
  const sc = ehrGet(ehrEd.data, scPath);
  if (!sc) return;
  ['expect', 'avoid'].forEach(k => { if (sc[k] && !Array.isArray(sc[k]) && !Object.keys(sc[k]).length) delete sc[k]; if (Array.isArray(sc[k]) && !sc[k].length) delete sc[k]; });
  if (!Object.keys(sc).length) ehrSet(ehrEd.data, scPath, undefined);
}

// A scenario not saved yet can change its id: its unsaved copy and the address follow.
function ehrRenameNewScenario(newId) {
  const oldId = ehrEd.id;
  if (oldId === newId) return;
  writeEhrDraft(oldId, null);
  ehrEd.id = newId;
  ehrStudio.editId = newId;
  ehrStudio.newScenario = { data: ehrEd.data, published: ehrEd.published };
  if (typeof urlForView === 'function' && window.history && history.replaceState) history.replaceState(history.state, '', urlForView('ehredit'));
}

function ehrRenameTimePoint(oldId, newId) {
  if (!oldId || oldId === newId) return;
  ehrKeyEntries(ehrEd.data).forEach(k => { if (k.entry.task === oldId) k.entry.task = newId; });
  (ehrEd.data.checkpoints || []).forEach(c => { if (c.tp === oldId) c.tp = newId; });
}

function onEhrEditorInput(e) {
  const el = e.target;
  if (el.id === 'ehrs-bank-search') {
    ehrEd.bankPick.query = el.value;
    const pos = el.selectionStart;
    ehrRefreshPanel();
    const again = document.getElementById('ehrs-bank-search');
    if (again) { again.focus(); again.setSelectionRange(pos, pos); }
    return;
  }
  if (!el.dataset || !el.dataset.kind) return;
  // Typing is read as it happens; checkboxes, radio buttons and selects when they change.
  const picked = ['checkbox', 'radio'].includes(el.type) || el.tagName === 'SELECT';
  if ((e.type === 'input') === picked) return;
  const result = ehrReadInput(el);
  if (result) ehrChanged({ rerender: result === 'rerender' || el.dataset.kind === 'published' });
}

function onEhrEditorChange(e) {
  const sel = e.target.closest('[data-ehr-add-key]');
  if (sel && sel.value) {
    const tpId = sel.dataset.ehrAddKey;
    const section = sel.value;
    ehrAddKeyEntry(section, tpId);
    return;
  }
  onEhrEditorInput(e);
}

function ehrAddKeyEntry(section, tpId) {
  const s = ehrEd.data;
  const tp = (s.timePoints || []).find(t => t.id === tpId);
  if (section === 'mar' || section === 'lines') {
    const list = s[section] || [];
    if (!list.length) { showToast(`Add a ${section === 'mar' ? 'MAR row' : 'line'} in the Chart tab first.`, 'error'); ehrEd.tab = 'chart'; ehrEd.section = section; ehrRefreshPanel(); return; }
    const sub = section === 'mar' ? 'admin' : 'checks';
    const item = Object.assign({ day: tp.day, time: tp.time }, ehrCopy(EHR_SUB_TEMPLATES[sub]), { role: 'student', task: tpId });
    list[0][sub] = (list[0][sub] || []).concat(item);
    ehrEd.tab = 'chart'; ehrEd.section = section; ehrEd.open = `${section}:0`;
    showToast(`Added to “${list[0].name}”. Move it to another ${section === 'mar' ? 'MAR row' : 'line'} with Edit as JSON if needed.`);
  } else {
    const entry = ehrNewEntry(section, true);
    entry.day = tp.day; entry.time = tp.time; entry.task = tpId;
    s[section] = (s[section] || []).concat(entry);
    ehrEd.tab = 'chart'; ehrEd.section = section; ehrEd.open = `${section}:${s[section].length - 1}`;
  }
  ehrChanged({ rerender: true });
}

async function onEhrEditorClick(e) {
  const tabBtn = e.target.closest('[data-ehr-tab]');
  if (tabBtn) { ehrEd.tab = tabBtn.dataset.ehrTab; ehrEd.bankPick = null; renderEhrEditor(); const t = document.getElementById(`ehrs-tab-${ehrEd.tab}`); if (t) t.focus(); return; }
  const secBtn = e.target.closest('[data-ehr-section]');
  if (secBtn) { ehrEd.section = secBtn.dataset.ehrSection; ehrEd.open = null; ehrRefreshPanel(); return; }
  const btn = e.target.closest('[data-ehr-ed]');
  if (!btn) return;
  const act = btn.dataset.ehrEd;
  const s = ehrEd.data;
  const path = btn.dataset.path ? JSON.parse(btn.dataset.path) : null;
  // Two clicks for anything that deletes content.
  const confirmTwice = text => {
    if (btn.dataset.confirm === '1') return true;
    btn.dataset.confirm = '1';
    btn.dataset.oldText = btn.textContent;
    btn.textContent = text || (btn.textContent.trim() === '×' ? 'Delete?' : `${btn.textContent.trim()}?`);
    btn.classList.add('confirming');
    setTimeout(() => { if (btn.isConnected && btn.dataset.confirm === '1') { btn.dataset.confirm = ''; btn.textContent = btn.dataset.oldText; btn.classList.remove('confirming'); } }, 4000);
    return false;
  };
  switch (act) {
    case 'save': return ehrSave(false);
    case 'preview': return ehrPreview();
    case 'download': return downloadEhrScenarioJSON(s);
    case 'discard':
      if (!confirmTwice('Discard: click again')) return;
      writeEhrDraft(ehrEd.id, null); ehrEd.data = null; loadIntoEhrEditor(ehrEd.id); ehrEd.pendingDraft = null; renderEhrEditor(); return;
    case 'restore-draft':
      ehrEd.data = ehrCopy(ehrEd.pendingDraft.data); ehrEd.published = !!ehrEd.pendingDraft.published; ehrEd.pendingDraft = null; ehrChanged({ rerender: true }); return;
    case 'drop-draft':
      writeEhrDraft(ehrEd.id, null); ehrEd.pendingDraft = null; renderEhrEditor(); return;
    case 'conflict-overwrite': return ehrSave(true);
    case 'conflict-load': {
      downloadEhrScenarioJSON(s);
      const latest = ehrEd.conflict;
      rememberEhrRow(latest);
      writeEhrDraft(ehrEd.id, null);
      ehrEd.data = null; loadIntoEhrEditor(ehrEd.id); ehrEd.pendingDraft = null; renderEhrEditor();
      return;
    }
    case 'toggle-entry': ehrEd.open = ehrEd.open === btn.dataset.key ? null : btn.dataset.key; ehrRefreshPanel(); return;
    case 'json-toggle': if (ehrEd.jsonMode.has(btn.dataset.key)) ehrEd.jsonMode.delete(btn.dataset.key); else ehrEd.jsonMode.add(btn.dataset.key); ehrRefreshPanel(); return;
    case 'goto-entry': ehrEd.tab = 'chart'; ehrEd.section = btn.dataset.section; ehrEd.open = `${btn.dataset.section}:${btn.dataset.index}`; renderEhrEditor(); return;
    case 'add-entry': {
      const section = btn.dataset.section;
      s[section] = (s[section] || []).concat(ehrNewEntry(section, btn.dataset.keyEntry === '1'));
      ehrEd.open = `${section}:${s[section].length - 1}`;
      return ehrChanged({ rerender: true });
    }
    case 'duplicate-entry': {
      const section = btn.dataset.section;
      const copy = ehrCopy(s[section][Number(btn.dataset.index)]);
      if (copy.id && EHR_ID_PREFIX[section]) copy.id = ehrNextId(section);
      s[section].push(copy);
      ehrEd.open = `${section}:${s[section].length - 1}`;
      return ehrChanged({ rerender: true });
    }
    case 'delete-entry': {
      if (!confirmTwice('Delete: click again')) return;
      s[btn.dataset.section].splice(Number(btn.dataset.index), 1);
      ehrEd.open = null;
      return ehrChanged({ rerender: true });
    }
    case 'remove-item':
      if (!confirmTwice(btn.dataset.confirmText)) return;
      ehrSet(s, path, undefined);
      return ehrChanged({ rerender: true });
    case 'add-pair': ehrGet(s, path).push(['', '']); return ehrChanged({ rerender: true });
    case 'add-sub': {
      const list = ehrGet(s, path);
      const key = btn.dataset.key;
      const last = list[list.length - 1];
      const blank = last ? Object.fromEntries(Object.keys(last).filter(k => !['task', 'scoring', 'optional', 'role', 'day', 'time'].includes(k))
        .map(k => [k, typeof last[k] === 'number' ? null : Array.isArray(last[k]) ? [] : ''])) : {};
      const tp = (s.timePoints || [])[0];
      const item = Object.assign({
        day: last && last.day != null ? last.day : tp ? tp.day : 1,
        time: last && last.time ? last.time : tp ? tp.time : '0800'
      }, ehrCopy(EHR_SUB_TEMPLATES[key] || blank));
      list.push(item);
      return ehrChanged({ rerender: true });
    }
    case 'move': {
      const list = ehrGet(s, path.slice(0, -1));
      const i = path[path.length - 1];
      const j = i + Number(btn.dataset.dir);
      if (j < 0 || j >= list.length) return;
      [list[i], list[j]] = [list[j], list[i]];
      return ehrChanged({ rerender: true });
    }
    case 'chip': {
      const item = btn.dataset.item;
      const flat = path[path.length - 1][0] === '@flat';
      const scPath = path.slice(0, -1);
      const sys = flat ? null : path[path.length - 1][1];
      const get = kind => { const v = ehrGet(s, scPath.concat(kind)); return flat ? (Array.isArray(v) ? v : []) : ((v || {})[sys] || []); };
      const put = (kind, list) => {
        if (flat) ehrSet(s, scPath.concat(kind), list.length ? list : undefined);
        else ehrSet(s, scPath.concat(kind, sys), list.length ? list : undefined);
      };
      const expect = get('expect').slice(), avoid = get('avoid').slice();
      if (expect.includes(item)) { expect.splice(expect.indexOf(item), 1); avoid.push(item); }
      else if (avoid.includes(item)) avoid.splice(avoid.indexOf(item), 1);
      else expect.push(item);
      put('expect', expect); put('avoid', avoid);
      ehrTidyScoring(scPath.concat('expect'));
      return ehrChanged({ rerender: true });
    }
    case 'add-allergy': s.patient.allergies = (Array.isArray(s.patient.allergies) ? s.patient.allergies : []).concat({ agent: '', reaction: '' }); return ehrChanged({ rerender: true });
    case 'add-admission-history': s.admissionHistory = { day: s.patient && s.patient.admitted ? s.patient.admitted.day : 1, time: '2030', by: 'Admitting nurse', sections: [['Reason for admission (client’s words)', ''], ['Functional status', ''], ['Support', '']] }; return ehrChanged({ rerender: true });
    case 'add-sbar': s.sbarResponse = { provider: 'Hospitalist service', says: '', orders: [] }; return ehrChanged({ rerender: true });
    case 'add-tp': {
      const tps = s.timePoints || (s.timePoints = []);
      const last = tps[tps.length - 1];
      let n = tps.length + 1;
      while (tps.some(t => t.id === `tp${n}`)) n++;
      tps.push({ id: `tp${n}`, day: last ? last.day : (s.shift ? s.shift.day : 1), time: '', title: '', brief: '' });
      return ehrChanged({ rerender: true });
    }
    case 'remove-tp': {
      const i = Number(btn.dataset.index);
      const tp = s.timePoints[i];
      const used = ehrKeyEntries(s).filter(k => k.entry.task === tp.id).length + (s.checkpoints || []).filter(c => c.tp === tp.id).length;
      if (!confirmTwice(used ? `Delete? ${used} key entr${used === 1 ? 'y and checkpoint' : 'ies/checkpoints'} use it` : 'Delete?')) return;
      s.timePoints.splice(i, 1);
      return ehrChanged({ rerender: true });
    }
    case 'add-checkpoint': {
      const cps = s.checkpoints || (s.checkpoints = []);
      let n = cps.length + 1;
      while (cps.some(c => c.id === `cj${n}`)) n++;
      cps.push({ id: `cj${n}`, tp: (s.timePoints[0] || {}).id || '', title: '', intro: 'Use the chart to answer.', questions: [] });
      return ehrChanged({ rerender: true });
    }
    case 'bank-pick': ehrEd.bankPick = { ci: Number(btn.dataset.index), query: '' }; ehrRefreshPanel(); { const f = document.getElementById('ehrs-bank-search'); if (f) f.focus(); } return;
    case 'bank-cancel': ehrEd.bankPick = null; ehrRefreshPanel(); return;
    case 'bank-copy': {
      const found = ehrBankQuestions().find(x => x.key === btn.dataset.key);
      if (!found) return;
      const cp = s.checkpoints[Number(btn.dataset.index)];
      // A case study screen's step (1–6) is its clinical judgment step; a stand-alone question has none.
      const step = found.group === 'Case study screens' && found.step >= 1 && found.step <= 6 ? found.step - 1 : 0;
      cp.questions = (cp.questions || []).concat({ step, question: ehrCopy(found.question) });
      ehrEd.bankPick = null;
      showToast('Question copied. Check its clinical judgment step and the wording for this client.');
      return ehrChanged({ rerender: true });
    }
    case 'add-question-json': {
      const cp = s.checkpoints[Number(btn.dataset.index)];
      cp.questions = (cp.questions || []).concat({ step: 0, question: { type: 'multiple_choice', preamble: '', stem: '', explanation: '', options: [{ text: '', correct: true }, { text: '', correct: false }, { text: '', correct: false }, { text: '', correct: false }] } });
      ehrEd.jsonMode.add(`cp:${Number(btn.dataset.index)}:${cp.questions.length - 1}`);
      return ehrChanged({ rerender: true });
    }
    case 'json-apply': {
      const msg = document.getElementById('ehrs-json-msg');
      let parsed;
      try { parsed = JSON.parse(document.getElementById('ehrs-json').value); } catch (err) { msg.textContent = `Not valid JSON: ${err.message}`; return; }
      if (!ehrLooksLikeScenario(parsed)) { msg.textContent = 'This is not a scenario (it needs id, shift, patient and timePoints).'; return; }
      if (parsed.id !== s.id && ehrEd.base) { msg.textContent = `The id can’t change after the first save (it is “${s.id}”).`; return; }
      ehrEd.data = parsed;
      if (!ehrEd.base) { ehrEd.id = parsed.id; ehrStudio.editId = parsed.id; if (ehrStudio.newScenario) ehrStudio.newScenario.data = parsed; }
      showToast('Applied. Save to keep it.');
      return ehrChanged({ rerender: true });
    }
  }
}

/* ---------- Preview and save ---------- */

function ehrPreview() {
  try {
    localStorage.setItem(EHR_PREVIEW_KEY, JSON.stringify({ id: ehrEd.data.id, data: ehrEd.data, at: new Date().toISOString() }));
  } catch (e) {
    showToast('The preview could not be prepared (browser storage is full).', 'error');
    return;
  }
  window.open(ehrSiteUrl(ehrEd.data.id, '&preview=1'), '_blank', 'noopener');
}

function ehrTimelineSignature(s) {
  return JSON.stringify((s.timePoints || []).map(tp => [tp.id, tp.day, tp.time]));
}

async function ehrSave(force) {
  if (ehrEd.saving) return;
  const s = ehrEd.data;
  const errors = ehrScenarioProblems(s).filter(p => p.level === 'error');
  if (errors.length) {
    ehrEd.status = { error: true, text: `Not saved: ${errors.length} problem${errors.length === 1 ? '' : 's'} to fix (Check tab).` };
    ehrEd.tab = 'check';
    renderEhrEditor();
    return;
  }
  if (!canSaveEhrScenarios()) { showToast(ehrReadOnlyReason(), 'error'); return; }
  // Students' saved progress points at time points: a new timeline starts everyone again.
  const before = ehrEd.base ? JSON.parse(ehrEd.base) : (ehrEd.source === 'file' ? (ehrStudio.files.find(f => f.id === s.id) || {}).data : null);
  let bumped = false;
  if (before && ehrTimelineSignature(before) !== ehrTimelineSignature(s) && (s.version || 1) <= (before.version || 1)) {
    s.version = (before.version || 1) + 1;
    bumped = true;
  }
  // Which version of the built-in file this copy started from (ehrOutdatedCopy in ehr-studio.js).
  if (before && s.builtInVersion == null && ehrStudio.files.some(f => f.id === s.id)) s.builtInVersion = before.version || 1;
  ehrEd.saving = true;
  ehrEd.status = null;
  ehrUpdateStatus();
  const result = await saveEhrScenarioRow({ id: s.id, data: s, published: ehrEd.published, rev: ehrEd.rev, force });
  ehrEd.saving = false;
  if (result.ok) {
    rememberEhrRow(result.row);
    if (ehrStudio.newScenario && ehrStudio.newScenario.data.id === s.id) ehrStudio.newScenario = null;
    ehrEd.base = JSON.stringify(result.row.data);
    ehrEd.data = ehrCopy(result.row.data);
    ehrEd.published = !!result.row.published;
    ehrEd.basePublished = ehrEd.published;
    ehrEd.rev = result.row.rev;
    ehrEd.source = 'db';
    ehrEd.conflict = null;
    writeEhrDraft(s.id, null);
    showToast(bumped ? `Saved. The time points changed, so the version is now ${s.version}: students start the scenario again.` : 'Saved.');
  } else {
    if (bumped) s.version -= 1;
    if (result.reason === 'conflict') ehrEd.conflict = result.latest;
    ehrEd.status = { error: true, text: ehrSaveFailureText(result) };
  }
  renderEhrEditor();
}

function initEhrEditorEvents() {
  const view = document.getElementById('ehredit-view');
  if (!view) return;
  view.addEventListener('click', onEhrEditorClick);
  view.addEventListener('input', onEhrEditorInput);
  view.addEventListener('change', onEhrEditorChange);
  document.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's' && view.classList.contains('active')) {
      e.preventDefault();
      ehrSave(false);
    }
  });
  window.addEventListener('beforeunload', e => {
    if (view.classList.contains('active') && ehrEd.data && ehrIsDirty()) { e.preventDefault(); e.returnValue = ''; }
  });
}
