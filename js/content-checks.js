/* Studio: gentle content warnings on case studies and stand-alone questions ("Things to check").

   itemWarnings(item) looks for slips the readiness rule (itemProblems in data.js) does not cover:
     units    anything but SI units (mg/dL, mEq/L, °F, inches ...); only weight and height may add lb or ft/in in brackets
     convert  °C/°F, kg/lb or cm/in pairs that do not match
     later    a timed note that mentions a time later than its own
     twin     a question that is nearly the same as one in another item
   They never hide anything from students. "Not a problem" keeps a warning away for good: its key is stored
   in item.checksOk (only the studio reads it). Shown in the editor's top bar (js/editor-header.js), the
   Question bank (Status column and filter) and Overview. Uses the plain-text sections of js/compare.js. */

/* ---------- Rules on one line of text ---------- */

const CHECK_NUM = String.raw`(\d[\d,]*(?:\.\d+)?)`;
// SI units only (user decision, December 2026). mm Hg, U/L, pg/mL (BNP) and the like are kept as the Medical Council of Canada prints them.
// °F, conventional laboratory units and imperial lengths are never used, not even in brackets.
const CHECK_CONVENTIONAL = String.raw`(?:mg|g|ng|[µμ]g|mcg)\/dL|mEq(?:\/L)?|\/\s?mm(?:³|\^?3)|cells\/mm(?:³|\^?3)|° ?F|degrees F(?:ahrenheit)?|miles?|yards?|ounces?|oz|lbs?|pounds?|inch(?:es)?|feet|ft|in(?=\s*[()\[\].,;]|\s+(?:away|above|below|long|wide|tall|high|deep|from|apart|in front)\b)`;
// Weight and height may give pounds or feet/inches in brackets after the SI value: "70 kg (154 lb)", "175 cm (5 ft 9 in)".
const CHECK_IN_BRACKETS = [[/^(?:lbs?|pounds?|ounces?|oz)$/, /\d[\s-]?k?g\s*[(\[][^)\]]*$/], [/^(?:inch(?:es)?|in|feet|ft)$/, /\d\s?c?m\s*[(\[][^)\]]*$/]];

const checkNumber = s => parseFloat(String(s).replace(/,/g, ''));

function checkUnits(line) {
  const out = [];
  const re = new RegExp(String.raw`${CHECK_NUM}(?:\s?(?:[-–]|to)\s?\d[\d,.]*)?[\s-]?(${CHECK_CONVENTIONAL})(?![\p{L}/])`, 'gu');
  for (const m of line.matchAll(re)) {
    const before = line.slice(Math.max(0, m.index - 40), m.index);
    if (!CHECK_IN_BRACKETS.some(([unit, si]) => unit.test(m[2]) && si.test(before))) out.push({ quote: m[0].trim(), at: m.index });
  }
  return out;
}

const CHECK_PAIRS = [
  { a: String.raw`° ?C`, b: String.raw`° ?F`, names: ['° C', '° F'], to: c => c * 9 / 5 + 32, back: f => (f - 32) * 5 / 9 },
  { a: String.raw`kg`, b: String.raw`(?:lbs?|pounds?)`, names: ['kg', 'lb'], to: k => k * 2.20462, back: l => l / 2.20462 },
  { a: String.raw`cm`, b: String.raw`(?:in|inch|inches)\b\.?`, names: ['cm', 'in'], to: c => c / 2.54, back: i => i * 2.54 }
];
const checkDecimals = s => (String(s).split('.')[1] || '').length;

// Both numbers may be rounded: they match when some value that rounds to one also rounds to the other.
function checkPairs(line) {
  const out = [];
  CHECK_PAIRS.forEach(p => {
    [[p.a, p.b, p.to, p.back, p.names[1]], [p.b, p.a, p.back, p.to, p.names[0]]].forEach(([u1, u2, convert, , name2]) => {
      const re = new RegExp(String.raw`${CHECK_NUM}\s?${u1}\s*(?:[(\[\/]|or|=)\s*(?:about |approximately |≈ ?|[<>≥≤] ?)?${CHECK_NUM}\s?${u2}(?![\p{L}])`, 'gu');
      for (const m of line.matchAll(re)) {
        const x = checkNumber(m[1]), y = checkNumber(m[2]);
        const half1 = 0.5 * 10 ** -checkDecimals(m[1]), half2 = 0.5 * 10 ** -checkDecimals(m[2]);
        const lo = convert(x - half1) - half2, hi = convert(x + half1) + half2;
        if (y < lo - 1e-9 || y > hi + 1e-9) out.push({ quote: m[0] + (/\([^)]*$/.test(m[0]) ? ')' : /\[[^\]]*$/.test(m[0]) ? ']' : ''), detail: `${m[1]} ${name2 === p.names[1] ? p.names[0] : p.names[1]} is ${+convert(x).toFixed(1)} ${name2}`.replace(/ °/g, '°'), at: m.index });
      }
    });
  });
  return out;
}

const CHECK_LABEL = new RegExp(String.raw`^(${NOTE_LABEL_SOURCE}|\d{4})\s*:\s`, 'i');
const checkMinutes = hhmm => { const m = /^(\d{2}):?(\d{2})$/.exec(hhmm); return m && m[1] < 24 && m[2] < 60 ? m[1] * 60 + +m[2] : null; };
// Words that make a later time all right: something planned, or on another day.
const CHECK_PLANNED = /(\b(until|till|by|due|scheduled|planned|postponed|delayed|moved to|rescheduled|next|will|to be|booked|before|expected|repeat|recheck|return|tomorrow|yesterday|last (?:night|evening)|previous|night before|evening before|every|daily|through|then|follow-?up|starting|starts|plan|hold|prior|appointment|overnight|ordered)\b|\d{1,2}\/\d{1,2}|\bday \d)/i;

// Lines of one chart tab; a note's further lines have no label of their own.
function checkLaterTimes(lines) {
  const out = [];
  let own = null;
  lines.forEach(line => {
    const label = CHECK_LABEL.exec(line);
    if (label) { const t = /(\d{2}:?\d{2})(?!\d)(?!.*\d{2}:?\d{2})/.exec(label[1].replace(/\(.*\)/, '')); own = t ? checkMinutes(t[1]) : null; }
    if (own === null) return;
    const text = label ? line.slice(label[0].length) : line;
    for (const m of text.matchAll(/\b(at|since|from|around|about|to|between|and|the)\s+(\d{2}:?\d{2})(?![\d.,]*\d|\s?(?:m[gL]|g\b|k?cal|units|L\b|steps|%|×|x |mmol|IU))/g)) {
      const t = checkMinutes(m[2]);
      if (t === null || t <= own || t - own > 720) continue; // more than 12 h later: the evening before
      const start = Math.max(text.lastIndexOf('. ', m.index) + 1, 0);
      const stop = text.indexOf('. ', m.index);
      const sentence = text.slice(start, stop < 0 ? undefined : stop + 1).trim();
      if (CHECK_PLANNED.test(sentence)) continue;
      out.push({ quote: sentence, detail: `the ${label ? label[1] : 'note'} entry mentions ${m[2]}`, time: m[2] });
    }
  });
  return out;
}

/* ---------- Nearly the same question in two items ---------- */

// Three-word runs of the question and its choices.
function checkShingles(q) {
  const text = [cmpText(q.stem), ...cmpAnswerLines({ ...q, limit: 0, maxCorrectSelections: 0, highlightReasons: null })].join(' ').toLowerCase();
  const words = text.match(/[\p{L}\p{N}]+/gu) || [];
  const set = new Set();
  for (let i = 0; i + 2 < words.length; i++) set.add(`${words[i]} ${words[i + 1]} ${words[i + 2]}`);
  return set;
}

const CHECK_TWIN_FROM = 0.4;   // share of three-word runs two questions have in common (measured on the bank:
const CHECK_TWIN_RUNS = 8;     // real duplicates 0.44 to 1, the closest unrelated pair 0.16)
const CHECK_COMMON_ITEMS = 3;  // runs used by more items than this are template wording and do not count

// Shingles per item, kept while the questions stay the same.
const checkCache = new Map();
function checkItemShingles(item) {
  const sig = JSON.stringify((item.screens || []).map(s => s.question));
  const kept = checkCache.get(item.id);
  if (kept && kept.sig === sig) return kept.runs;
  const runs = (item.screens || []).map(s => (s.question ? checkShingles(s.question) : new Set()));
  checkCache.set(item.id, { sig, runs });
  return runs;
}

// run -> [{ id, screen }] over the whole bank; built again when the bank may have changed.
let checkIndex = null;
function resetContentChecks() { checkIndex = null; }

function checkBankIndex() {
  if (checkIndex) return checkIndex;
  const where = new Map(), sizes = new Map(), titles = new Map();
  caseStudies.concat(standaloneQuestions).forEach(item => {
    titles.set(item.id, item.title || 'Untitled');
    checkItemShingles(item).forEach((runs, screen) => runs.forEach(r => { if (!where.has(r)) where.set(r, []); where.get(r).push({ id: item.id, screen }); }));
  });
  const common = r => new Set((where.get(r) || []).map(x => x.id)).size > CHECK_COMMON_ITEMS;
  caseStudies.concat(standaloneQuestions).forEach(item => checkItemShingles(item)
    .forEach((runs, screen) => sizes.set(`${item.id}|${screen}`, [...runs].filter(r => !common(r)).length)));
  checkIndex = { where, sizes, titles };
  return checkIndex;
}

// The closest question of another item: [{ screen, id, title, otherScreen, share }], at most one per other item.
function checkTwins(item) {
  const { where, sizes, titles } = checkBankIndex();
  const best = new Map();
  checkItemShingles(item).forEach((runs, screen) => {
    let mine = 0;
    const shared = new Map();
    runs.forEach(r => {
      const others = (where.get(r) || []).filter(x => x.id !== item.id);
      if (new Set(others.map(x => x.id)).size >= CHECK_COMMON_ITEMS) return;
      mine++;
      others.forEach(x => { const k = `${x.id}|${x.screen}`; shared.set(k, (shared.get(k) || 0) + 1); });
    });
    shared.forEach((n, k) => {
      const share = n / (mine + sizes.get(k) - n);
      if (n < CHECK_TWIN_RUNS || share < CHECK_TWIN_FROM) return;
      const [id, other] = k.split('|');
      if (!best.has(id)) best.set(id, { id, title: titles.get(id), screen, otherScreen: Number(other), share, screens: new Set() });
      const b = best.get(id);
      b.screens.add(screen);
      if (share > b.share) Object.assign(b, { screen, otherScreen: Number(other), share });
    });
  });
  return [...best.values()];
}

/* ---------- Warnings of one item ---------- */

const CHECK_KINDS = { units: 'Units', convert: 'Conversion', later: 'Time', twin: 'Similar question' };

// The warnings that come from the item's own text, kept while its screens stay the same.
const checkTextCache = new Map();
function checkItemText(item) {
  const sig = JSON.stringify(item.screens);
  const kept = checkTextCache.get(item.id);
  if (kept && kept.sig === sig) return kept.list;
  const list = [];
  const seen = new Set();
  const add = w => { if (!seen.has(w.key)) { seen.add(w.key); list.push(w); } }; // the chart repeats on later screens
  cmpItemSections(item).forEach(s => {
    const m = /^(\d+)\|/.exec(s.key);
    if (!m) return;
    const base = { screen: Number(m[1]), where: s.label };
    const key = (kind, quote) => `${kind}|${quote.toLowerCase().slice(0, 160)}`;
    s.lines.forEach(line => {
      checkUnits(line).forEach(x => add({ ...base, kind: 'units', key: key('units', x.quote), quote: x.quote, text: `“${x.quote}” is not an SI unit${/^[\d\s.,–-]*(?:to [\d.]+)?\s?-?(?:lb|pound|oz|ounce)/.test(x.quote) ? " (pounds only in brackets after kg)" : ""}.` }));
      checkPairs(line).forEach(x => add({ ...base, kind: 'convert', key: key('convert', x.quote), quote: x.quote, text: `“${x.quote}” does not match: ${x.detail}.` }));
    });
    if (s.key.includes('|tab:')) {
      checkLaterTimes(s.lines).forEach(x => add({ ...base, kind: 'later', key: key('later', x.quote), quote: x.quote, text: `A later time: ${x.detail}. “${x.quote}”` }));
    }
  });
  checkTextCache.set(item.id, { sig, list });
  return list;
}

// [{ kind, key, screen, where, text, quote }], without the ones marked "Not a problem".
function itemWarnings(item, withIgnored) {
  if (!item || !Array.isArray(item.screens)) return [];
  const out = [...checkItemText(item)];
  checkTwins(item).forEach(t => out.push({ kind: 'twin', key: `twin|${t.id}`, screen: t.screen, where: 'Question', quote: '', other: t.id,
    text: `Nearly the same as “${t.title}”${(findBankItem(t.id) || { screens: [] }).screens.length > 1 ? `, screen ${t.otherScreen + 1}` : ''} (${Math.round(t.share * 100)}% alike${t.screens.size > 1 ? `; ${t.screens.size} screens are similar` : ''}).` }));
  const ok = new Set(item.checksOk || []);
  return withIgnored ? out : out.filter(w => !ok.has(w.key));
}

// "2 units, 1 time"
function warningSummary(list) {
  return Object.entries(CHECK_KINDS).map(([k, label]) => { const n = list.filter(w => w.kind === k).length; return n ? `${label.toLowerCase()} (${n})` : ''; }).filter(Boolean).join(', ');
}

/* ---------- Whole bank (Question bank, Overview) ---------- */

let bankChecks = new Map();   // id -> warnings, from the last run
let bankCheckTimer = null;

// Runs after the page has been drawn; `then` shows the result.
function scheduleBankChecks(then) {
  clearTimeout(bankCheckTimer);
  bankCheckTimer = setTimeout(() => {
    resetContentChecks();
    bankChecks = new Map();
    caseStudies.concat(standaloneQuestions).forEach(i => { const w = itemWarnings(i); if (w.length) bankChecks.set(i.id, w); });
    then();
  }, 30);
}

function showDashboardChecks() {
  document.querySelectorAll('[data-checks-for]').forEach(el => {
    const list = bankChecks.get(el.dataset.checksFor);
    el.innerHTML = list ? `<button type="button" class="status-pill check-item" data-checks-open="${escapeHTML(el.dataset.checksFor)}" title="${escapeHTML(list.map(w => w.text).join('\n'))}">Check (${list.length})</button>` : '';
    el.closest('tr').dataset.checks = list ? 'yes' : '';
  });
  applyAuthorTableFilters();
}

function overviewChecksHTML() {
  const items = caseStudies.concat(standaloneQuestions).filter(i => bankChecks.has(i.id));
  if (!items.length) return '';
  return `<section class="app-card" aria-labelledby="overview-checks-title">
      <div class="app-card-head">
        <div><h2 id="overview-checks-title" class="app-card-title">Things to check</h2>
        <p class="app-card-sub">Units, conversions, times and similar questions that may be slips. Students can still see these items.</p></div>
        <button type="button" class="app-btn small" data-goto-bank="checks">Show in question bank</button>
      </div>
      <ul class="app-list">${items.slice(0, 8).map(i => `<li class="app-list-row"><span class="app-list-main"><strong>${escapeHTML(i.title || 'Untitled')}</strong>
        <span class="muted">${escapeHTML(warningSummary(bankChecks.get(i.id)))}</span></span>
        <button type="button" class="app-btn small" data-checks-open="${escapeHTML(i.id)}">Look</button></li>`).join('')}</ul>
      ${items.length > 8 ? `<p class="app-card-sub">And ${items.length - 8} more in the question bank.</p>` : ''}
    </section>`;
}

/* ---------- Editor: "3 things to check" ---------- */

let editorWarnings = [];

function refreshChecksChip() {
  const wrap = document.getElementById('editor-checks-wrap');
  if (!wrap || !currentCase) return;
  const item = buildPreviewItem(); // unsaved edits count
  editorWarnings = itemWarnings(item);
  const n = editorWarnings.length;
  const pop = document.getElementById('editor-checks-pop');
  const open = !pop.classList.contains('hidden');
  wrap.classList.toggle('hidden', !n && !open);
  document.getElementById('editor-checks-btn').textContent = n ? `${n} thing${n === 1 ? '' : 's'} to check` : 'Nothing to check';
  if (open) renderChecksPopover();
}

function renderChecksPopover() {
  const pop = document.getElementById('editor-checks-pop');
  const many = currentCase.screens.length > 1;
  const hidden = itemWarnings(buildPreviewItem(), true).length - editorWarnings.length;
  const html = `<p class="ready-pop-head">Things to check</p>
    ${editorWarnings.length ? `<ul class="checks-list">${editorWarnings.map((w, i) => `<li>
      <span class="checks-where">${many ? `<button type="button" class="ready-pop-screen" data-check-screen="${w.screen}">Screen ${w.screen + 1}</button>` : ''} ${escapeHTML(w.where)}</span>
      <span class="checks-text">${escapeHTML(w.text)}</span>
      ${canEditBank() ? `<button type="button" class="ready-pop-action" data-check-ok="${i}">Not a problem</button>` : ''}</li>`).join('')}</ul>` : '<p class="ready-pop-note">Nothing left to check.</p>'}
    <p class="ready-pop-note">These may be slips; they never hide the item from students.${hidden && canEditBank() ? ` ${hidden} marked “Not a problem”. <button type="button" class="ready-pop-action" data-check-reset>Show again</button>` : ''}</p>`;
  if (pop.dataset.html !== html) { pop.innerHTML = html; pop.dataset.html = html; } // leave the focus alone when nothing changed
}

function setChecksPopover(open) {
  const pop = document.getElementById('editor-checks-pop');
  const btn = document.getElementById('editor-checks-btn');
  if (!pop || !btn || open === !pop.classList.contains('hidden')) return;
  pop.classList.toggle('hidden', !open);
  btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  refreshChecksChip();
}

function onChecksPopoverClick(e) {
  const screen = e.target.closest('[data-check-screen]');
  if (screen) {
    setChecksPopover(false);
    if (saveCurrentStepData()) renderEditorStep(Number(screen.dataset.checkScreen));
    return;
  }
  const ok = e.target.closest('[data-check-ok]');
  if (ok && editorWarnings[ok.dataset.checkOk]) currentCase.checksOk = (currentCase.checksOk || []).concat(editorWarnings[ok.dataset.checkOk].key);
  else if (e.target.closest('[data-check-reset]')) delete currentCase.checksOk;
  else return;
  setEditorDirty(true);
  refreshChecksChip();
  document.getElementById('editor-checks-btn').focus();
}

// The "Check (2)" tag and "Look": open the item on the first screen with a warning, list open.
function openItemChecks(id) {
  const item = findBankItem(id);
  const list = bankChecks.get(id);
  if (!item) return;
  startEditor(item);
  if (list && list[0].screen) renderEditorStep(list[0].screen);
  setChecksPopover(true);
}

function initContentChecks() {
  document.addEventListener('click', e => {
    const open = e.target.closest('[data-checks-open]');
    if (open) openItemChecks(open.dataset.checksOpen);
  });
  const wrap = document.getElementById('editor-checks-wrap');
  if (!wrap) return;
  const pop = document.getElementById('editor-checks-pop');
  document.getElementById('editor-checks-btn').addEventListener('click', () => setChecksPopover(pop.classList.contains('hidden')));
  pop.addEventListener('click', onChecksPopoverClick);
  document.addEventListener('mousedown', e => { if (!e.target.closest('.editor-checks-wrap')) setChecksPopover(false); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !pop.classList.contains('hidden')) { setChecksPopover(false); document.getElementById('editor-checks-btn').focus(); }
  });
}

/* ---------- EHR scenarios (Check tab, js/ehr-scenario-editor.js) ---------- */

function scenarioTextWarnings(scenario) {
  const seen = new Set(), out = [];
  cmpScenarioSections(scenario).forEach(s => s.lines.forEach(line => [
    ...checkUnits(line).map(x => `“${x.quote}” is not an SI unit`),
    ...checkPairs(line).map(x => `“${x.quote}” does not match: ${x.detail}`)
  ].forEach(t => { const text = `${s.group}${s.label ? `, ${s.label}` : ''}: ${t}.`; if (!seen.has(text)) { seen.add(text); out.push({ text, tab: /^cp:/.test(s.key) ? 'checkpoints' : 'chart' }); } })));
  return out;
}
