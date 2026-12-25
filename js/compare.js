/* Studio: before/after comparison of an item (case study, stand-alone question) or an EHR scenario.

   compareItems(before, now) turns both into labelled sections of plain text lines, pairs the lines and
   returns only what differs; compareHTML() shows it as Before | Now with the changed words marked.
   Because every case screen repeats the chart of the screens before it, a change already shown on an
   earlier screen is not listed again, only counted. Used by js/review.js, the editor's review note
   (js/editor-header.js) and the EHR scenarios list (js/ehr-studio.js). */

/* ---------- Content -> lines of text ---------- */

const CMP_BLOCKS = new Set(['P', 'DIV', 'LI', 'UL', 'OL', 'TABLE', 'TR', 'H1', 'H2', 'H3', 'H4', 'H5', 'H6', 'FIGURE', 'FIGCAPTION', 'BLOCKQUOTE', 'SECTION']);

function cmpHtmlLines(html) {
  const s = String(html == null ? '' : html);
  if (!s) return [];
  if (!/[<&]/.test(s)) return s.split(/\n+/).map(cmpSpaces).filter(Boolean);
  const tpl = document.createElement('template'); // inert: nothing runs or loads
  tpl.innerHTML = s;
  const lines = [];
  let line = '';
  const flush = () => { const t = cmpSpaces(line); if (t) lines.push(t); line = ''; };
  const walk = node => {
    node.childNodes.forEach(n => {
      if (n.nodeType === 3) { line += n.nodeValue; return; }
      if (n.nodeType !== 1) return;
      if (n.tagName === 'BR') { flush(); return; }
      if (n.tagName === 'IMG') { line += ` [picture: ${cmpImageName(n.getAttribute('src'))}${n.alt ? `, ${n.alt}` : ''}] `; return; }
      if (n.tagName === 'TR') { flush(); lines.push([...n.children].map(c => cmpHtmlLines(c.innerHTML).join(' ')).join(' | ')); return; }
      if (CMP_BLOCKS.has(n.tagName)) { flush(); walk(n); flush(); return; }
      if (n.tagName === 'SUP' || n.tagName === 'SUB') { line += cmpScript(n); return; }
      walk(n);
      if (n.classList.contains('nurse-note-time')) line += ' ';
    });
  };
  walk(tpl.content);
  flush();
  return lines;
}

function cmpSpaces(text) { return String(text).replace(/[\s ]+/g, ' ').trim(); }

function cmpScript(el) {
  const map = el.tagName === 'SUP' ? '⁰¹²³⁴⁵⁶⁷⁸⁹' : '₀₁₂₃₄₅₆₇₈₉';
  const t = el.textContent;
  if (/^\d+$/.test(t)) return t.replace(/\d/g, d => map[d]);
  return el.tagName === 'SUP' ? `^${t}` : t;
}

// A picture stored inside the item has no name: its size tells two pictures apart.
function cmpImageName(src) {
  if (!src) return 'none';
  return /^data:/.test(src) ? `stored in the question, ${Math.round(src.length * 0.75 / 1024)} KB` : src.split('/').pop();
}

const cmpText = html => cmpHtmlLines(html).join(' ');
const cmpKey = (ok, text) => `${ok ? '✓' : '○'} ${text}`;

/* ---------- Item -> sections ---------- */

const CMP_QUESTION_KNOWN = new Set(['type', 'preamble', 'stem', 'explanation', 'footnote', 'limit', 'options', 'matrix', 'cloze', 'highlightTabs',
  'highlightText', 'maxCorrectSelections', 'orderedOptions', 'questionImage', 'highlightReasons']);

function cmpAnswerLines(q) {
  const out = [];
  if (q.limit) out.push(`Students select: ${q.limit}`);
  (q.options || []).forEach(o => out.push(cmpKey(o.correct, cmpText(o.text)) + (o.image ? ` [picture: ${cmpImageName(o.image)}]` : '')));
  if (q.matrix && (q.matrix.rows || []).length) {
    const cols = (q.matrix.columns || []).map(c => cmpText(typeof c === 'string' ? c : c && c.text));
    out.push(`Columns: ${[cmpText(q.matrix.firstColumnHeader), ...cols].filter(Boolean).join(' | ')}`);
    q.matrix.rows.forEach(r => {
      const keys = Array.isArray(r.correctIndices) ? r.correctIndices : r.correctIndex == null ? [] : [r.correctIndex];
      out.push(`${cmpText(r.text !== undefined ? r.text : r.label)} → ${keys.map(i => cols[i] || `column ${i + 1}`).join(', ') || 'no answer'}`);
    });
  }
  if (q.cloze) {
    out.push(...cmpHtmlLines(q.cloze.text).map(l => l.replace(/\[\[drop(\d+)\]\]/g, (m, n) => `[drop-down ${Number(n) + 1}]`)));
    (q.cloze.dropdowns || []).forEach((d, i) => (d.options || []).forEach(o => out.push(`Drop-down ${i + 1}: ${cmpKey(o.correct, cmpText(o.text))}`)));
  }
  (q.orderedOptions || []).forEach((o, i) => out.push(`${i + 1}. ${cmpText(typeof o === 'string' ? o : o && o.text)}`));
  if (q.type === 'bowtie') {
    [['Actions', q.bowtieActions], ['Condition', q.bowtieConditions], ['Parameters', q.bowtieParams]]
      .forEach(([name, list]) => (list || []).forEach(o => out.push(`${name}: ${cmpKey(o.correct, cmpText(o.text))}`)));
  }
  if (/^highlight/.test(q.type || '')) {
    if (q.maxCorrectSelections) out.push(`Students may select: ${q.maxCorrectSelections}`);
    (q.highlightTabs || []).forEach(t => cmpHtmlLines(t.content).forEach(l => out.push(`${t.title ? `${cmpText(t.title)}: ` : ''}${l}`
      .replace(/\{([^{}|]*)\|correct\}/g, '[✓ $1]').replace(/\{([^{}]*)\}/g, '[○ $1]'))));
  }
  if (/^highlight/.test(q.type || '')) (q.highlightReasons || []).forEach(r => out.push(`Reason · ${cmpText(r.phrase)}: ${cmpText(r.reason)}`));
  if (q.questionImage) out.push(`[picture: ${cmpImageName(q.questionImage)}]`);
  return out;
}

// { key, group, label, lines, raw }: raw catches changes that leave the text the same (bold, colours).
function cmpItemSections(item) {
  const out = [];
  const add = (key, group, label, lines, raw) => out.push({ key, group, label, lines, raw: JSON.stringify(raw === undefined ? null : raw) });
  const facts = [['Title', item.title], ['Course', item.course], ['Unit', item.unit], ['Description', item.description], ['Hidden from students', item.draft ? 'yes' : '']];
  add('details', 'Title and details', '', facts.filter(f => f[1]).map(([k, v]) => `${k}: ${cmpText(v)}`), null);
  const many = (item.screens || []).length > 1;
  (item.screens || []).forEach((s, i) => {
    const group = many ? `Screen ${i + 1}` : 'Question';
    const left = s.leftContent || {};
    const q = s.question || {};
    const part = (name, label, html) => add(`${i}|${name}`, group, label, cmpHtmlLines(html), html);
    part('intro', 'Introduction', left.intro);
    (left.tabs || []).forEach(t => {
      const section = `${i}|tab:${t.id}`;
      add(section, group, `Chart: ${cmpText(t.title) || 'untitled tab'}`, [`Tab: ${cmpText(t.title)}`, ...cmpHtmlLines(t.content)], t.content);
    });
    add(`${i}|type`, group, 'Question type', q.type ? [getQuestionTypeLabel(q.type)] : [], null);
    part('preamble', 'Text before the question', q.preamble);
    part('stem', 'Question', q.stem);
    add(`${i}|answers`, group, 'Answers', cmpAnswerLines(q), [q.options, q.cloze, q.highlightTabs, q.orderedOptions, q.highlightReasons].map(v => v || null));
    part('explanation', 'Rationale', q.explanation);
    part('footnote', 'Credit line', q.footnote);
    const other = Object.keys(q).filter(k => !CMP_QUESTION_KNOWN.has(k) && !/^bowtie/.test(k) && q[k] != null && q[k] !== '' && !(Array.isArray(q[k]) && !q[k].length));
    add(`${i}|other`, group, 'Other settings', other.sort().map(k => `${k}: ${typeof q[k] === 'string' ? cmpText(q[k]) : JSON.stringify(q[k])}`), null);
  });
  return out;
}

// An EHR scenario: one section per part of the scenario, one line per entry.
function cmpScenarioSections(s) {
  const labels = new Map(typeof EHR_SECTIONS !== 'undefined' ? EHR_SECTIONS.map(x => [x[0], x[1]]) : []);
  Object.entries({ timePoints: 'Time points', patient: 'Client', shift: 'Shift', brief: 'Assignment', checkpoints: 'Checkpoints', authorReview: 'Needs review (note to you)' })
    .forEach(([k, v]) => { if (!labels.has(k)) labels.set(k, v); });
  const flat = v => {
    if (v == null) return '';
    if (Array.isArray(v)) return v.map(flat).filter(Boolean).join(', ');
    if (typeof v === 'object') return Object.entries(v).map(([k, x]) => { const t = flat(x); return t ? `${k}: ${/^\{|: /.test(t) && typeof x === 'object' ? `(${t})` : t}` : ''; }).filter(Boolean).join('; ');
    return cmpText(v);
  };
  const out = [];
  Object.keys(s).filter(k => !['id', 'builtInVersion'].includes(k)).forEach(key => {
    const v = s[key];
    const label = labels.get(key) || key.replace(/([A-Z])/g, ' $1').replace(/^./, c => c.toUpperCase());
    if (key === 'checkpoints') {
      (v || []).forEach(cp => {
        out.push({ key: `cp:${cp.id}`, group: `Checkpoint: ${cmpText(cp.title) || cp.id}`, label: 'Introduction', lines: [`Time point: ${cp.tp}`, ...cmpHtmlLines(cp.intro)], raw: '' });
        (cp.questions || []).forEach((x, i) => {
          const q = x.question || {};
          out.push({ key: `cp:${cp.id}:${i}`, group: `Checkpoint: ${cmpText(cp.title) || cp.id}`, label: `Question ${i + 1}`, raw: '',
            lines: [getQuestionTypeLabel(q.type), ...cmpHtmlLines(q.preamble), ...cmpHtmlLines(q.stem), ...cmpAnswerLines(q), ...cmpHtmlLines(q.explanation)] });
        });
      });
      return;
    }
    const lines = Array.isArray(v) ? v.map(flat) : v && typeof v === 'object' ? Object.entries(v).map(([k, x]) => `${k}: ${flat(x)}`) : cmpHtmlLines(v);
    out.push({ key, group: label, label: '', lines: lines.filter(Boolean), raw: '' });
  });
  return out;
}

/* ---------- Pairing lines and words ---------- */

// Longest common subsequence of two lists, as steps { t: 'same'|'del'|'add', a, b }.
function cmpSteps(a, b) {
  let start = 0, endA = a.length, endB = b.length;
  while (start < endA && start < endB && a[start] === b[start]) start++;
  while (endA > start && endB > start && a[endA - 1] === b[endB - 1]) { endA--; endB--; }
  const n = endA - start, m = endB - start;
  const steps = a.slice(0, start).map(x => ({ t: 'same', a: x, b: x }));
  const w = m + 1;
  const table = new Uint16Array((n + 1) * w);
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) {
    table[i * w + j] = a[start + i] === b[start + j] ? table[(i + 1) * w + j + 1] + 1 : Math.max(table[(i + 1) * w + j], table[i * w + j + 1]);
  }
  let i = 0, j = 0;
  while (i < n || j < m) {
    if (i < n && j < m && a[start + i] === b[start + j]) { steps.push({ t: 'same', a: a[start + i], b: b[start + j] }); i++; j++; }
    else if (i < n && (j >= m || table[(i + 1) * w + j] >= table[i * w + j + 1])) steps.push({ t: 'del', a: a[start + i++] });
    else steps.push({ t: 'add', b: b[start + j++] });
  }
  a.slice(endA).forEach(x => steps.push({ t: 'same', a: x, b: x }));
  return steps;
}

const cmpWords = line => line.match(/\s+|[^\s]+/g) || [];

// Share of words two lines have in common (0 to 1).
function cmpLikeness(a, b) {
  const wa = a.toLowerCase().match(/[\p{L}\p{N}/.%]+/gu) || [], wb = b.toLowerCase().match(/[\p{L}\p{N}/.%]+/gu) || [];
  if (!wa.length || !wb.length) return 0;
  const left = new Map();
  wa.forEach(w => left.set(w, (left.get(w) || 0) + 1));
  let common = 0;
  wb.forEach(w => { const n = left.get(w); if (n) { common++; left.set(w, n - 1); } });
  return 2 * common / (wa.length + wb.length);
}

// Rows for the table: { t: 'same'|'change'|'del'|'add', a, b }. Within a changed block, a removed line is
// put beside the added line it resembles most, keeping the order.
function cmpRows(a, b) {
  const rows = [];
  let del = [], add = [];
  const flush = () => {
    const n = del.length, m = add.length;
    const like = del.map(x => add.map(y => { const s = cmpLikeness(x, y); return s >= 0.35 ? s : 0; }));
    const best = Array.from({ length: n + 1 }, () => new Float64Array(m + 1));
    for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) {
      best[i][j] = Math.max(best[i + 1][j], best[i][j + 1], like[i][j] ? like[i][j] + best[i + 1][j + 1] : 0);
    }
    let i = 0, j = 0;
    while (i < n || j < m) {
      if (i < n && j < m && like[i][j] && best[i][j] === like[i][j] + best[i + 1][j + 1]) rows.push({ t: 'change', a: del[i++], b: add[j++] });
      else if (i < n && (j >= m || best[i][j] === best[i + 1][j])) rows.push({ t: 'del', a: del[i++], b: '' });
      else rows.push({ t: 'add', a: '', b: add[j++] });
    }
    del = []; add = [];
  };
  cmpSteps(a, b).forEach(s => {
    if (s.t === 'same') { flush(); rows.push(s); }
    else if (s.t === 'del') del.push(s.a);
    else add.push(s.b);
  });
  flush();
  return rows;
}

/* ---------- Comparison ---------- */

// [{ group, sections: [{ label, status: 'changed'|'new'|'removed'|'format', rows, repeated }] }]; only what differs.
function cmpCompareSections(before, now) {
  const old = new Map(before.map(s => [s.key, s]));
  const nowKeys = new Set(now.map(s => s.key));
  // Sections in the new order, removed ones after the section they followed.
  const order = [];
  now.forEach(s => order.push([old.get(s.key) || null, s]));
  before.forEach((s, i) => {
    if (nowKeys.has(s.key)) return;
    let at = -1;
    for (let k = i - 1; k >= 0 && at < 0; k--) at = order.findIndex(p => (p[0] || p[1]).key === before[k].key);
    order.splice(at + 1, 0, [s, null]);
  });
  const seen = new Map(); // chart changes already shown, per tab: signature -> true
  const groups = [];
  order.forEach(([a, b]) => {
    const s = b || a;
    const la = a ? a.lines : [], lb = b ? b.lines : [];
    let status = !a ? 'new' : !b ? 'removed' : 'changed';
    if (la.join('\n') === lb.join('\n')) {
      if (!a || !b || a.raw === b.raw) return;
      status = 'format';
    }
    let rows = status === 'format' ? [] : cmpRows(la, lb);
    let repeated = 0;
    const chart = /^\d+\|(tab:.*|intro)$/.exec(s.key);
    if (chart && status !== 'format') {
      const shown = seen.get(chart[1]) || new Set();
      seen.set(chart[1], shown);
      rows = rows.filter(r => {
        if (r.t === 'same') return true;
        const sig = `${r.t}\n${r.a}\n${r.b}`;
        if (shown.has(sig)) { repeated++; return false; }
        shown.add(sig);
        return true;
      });
      if (!rows.some(r => r.t !== 'same')) rows = [];
    }
    let g = groups.find(x => x.name === s.group);
    if (!g) groups.push(g = { name: s.group, sections: [] });
    g.sections.push({ label: s.label, status, rows, repeated });
  });
  return groups;
}

function compareItems(before, now) {
  const a = JSON.parse(JSON.stringify(before)), b = JSON.parse(JSON.stringify(now));
  migrateCaseTypes(a); // the same clean-up the bank gets when it loads
  migrateCaseTypes(b);
  const old = cmpItemSections(a), cur = cmpItemSections(b);
  // A chart tab that was rebuilt has a new id: compare it with the tab of the same name on the same screen.
  const oldKeys = new Set(old.map(s => s.key)), nowKeys = new Set(cur.map(s => s.key));
  cur.filter(s => s.key.includes('|tab:') && !oldKeys.has(s.key)).forEach(s => {
    const match = old.find(o => o.key.includes('|tab:') && !nowKeys.has(o.key) && o.group === s.group && o.label === s.label);
    if (match) { match.key = s.key; nowKeys.add(s.key); oldKeys.add(s.key); }
  });
  return cmpCompareSections(old, cur);
}

function compareScenarios(before, now) {
  return cmpCompareSections(cmpScenarioSections(before), cmpScenarioSections(now));
}

/* ---------- Showing it ---------- */

function cmpMarkedLine(row, side) {
  const text = side === 'a' ? row.a : row.b;
  if (row.t !== 'change') return escapeHTML(text);
  const want = side === 'a' ? 'del' : 'add', tag = side === 'a' ? 'del' : 'ins';
  let html = '', run = '';
  const flush = () => {
    if (!run) return;
    const m = /^(\s*)([\s\S]*?)(\s*)$/.exec(run);
    html += m[2] ? `${m[1]}<${tag}>${escapeHTML(m[2])}</${tag}>${m[3]}` : run;
    run = '';
  };
  cmpSteps(cmpWords(row.a), cmpWords(row.b)).forEach(s => {
    if (s.t === want) { run += side === 'a' ? s.a : s.b; return; }
    if (s.t !== 'same') return;
    // A space between two changed words belongs to the change.
    if (run && /^\s+$/.test(s.a)) { run += s.a; return; }
    flush();
    html += escapeHTML(s.a);
  });
  flush();
  return html;
}

function cmpRowsHTML(rows, names) {
  let html = '';
  for (let i = 0; i < rows.length; i++) {
    if (rows[i].t === 'same') {
      let j = i;
      while (j < rows.length && rows[j].t === 'same') j++;
      const run = rows.slice(i, j);
      html += `<details class="cmp-same"><summary>${run.length} line${run.length === 1 ? '' : 's'} not changed</summary>${run.map(r => `<p>${escapeHTML(r.a)}</p>`).join('')}</details>`;
      i = j - 1;
      continue;
    }
    const r = rows[i];
    html += `<div class="cmp-row is-${r.t}">
      <div class="cmp-cell cmp-before">${r.t === 'add' ? '<span class="cmp-none">Not there</span>' : `<span class="visually-hidden">${escapeHTML(names[0])}: </span>${cmpMarkedLine(r, 'a')}`}</div>
      <div class="cmp-cell cmp-now">${r.t === 'del' ? '<span class="cmp-none">Removed</span>' : `<span class="visually-hidden">${escapeHTML(names[1])}: </span>${cmpMarkedLine(r, 'b')}`}</div>
    </div>`;
  }
  return html;
}

function compareHTML(groups, names) {
  names = names || ['Before', 'Now'];
  if (!groups.length) return '<p class="cmp-empty">No differences in the content.</p>';
  const status = { new: 'New', removed: 'Removed', format: 'Formatting only', changed: '' };
  const body = groups.map(g => {
    // Screens whose only differences were already shown on an earlier screen take one line.
    const parts = g.sections.filter(s => s.rows.length || s.status === 'format');
    const repeats = g.sections.filter(s => s.repeated).map(s => s.label.replace(/^Chart: /, ''));
    const note = repeats.length ? `<p class="cmp-repeat">The changes shown above in ${escapeHTML(repeats.join(', '))} are on this screen too.</p>` : '';
    return `<section class="cmp-group"><h4>${escapeHTML(g.name)}</h4>
      ${parts.map(s => `<div class="cmp-section">
        ${s.label || status[s.status] ? `<h5>${escapeHTML(s.label)}${status[s.status] ? ` <span class="cmp-tag">${status[s.status]}</span>` : ''}</h5>` : ''}
        ${s.status === 'format' ? '<p class="cmp-repeat">The words are the same; only the formatting (such as bold or spacing) changed.</p>' : cmpRowsHTML(s.rows, names)}
      </div>`).join('')}${note}</section>`;
  }).join('');
  return `<div class="cmp"><div class="cmp-head" aria-hidden="true"><span>${escapeHTML(names[0])}</span><span>${escapeHTML(names[1])}</span></div>${body}</div>`;
}

/* ---------- The version before a review note ---------- */

const cmpBeforeCache = new Map();

// { status: 'ok', item } | { status: 'none' } (nothing earlier to compare with) | { status: 'error' }
async function loadBeforeVersion(id) {
  if (cmpBeforeCache.has(id)) return cmpBeforeCache.get(id);
  let result;
  try {
    const res = await fetch(`backup/before/${String(id).replace(/[^A-Za-z0-9_-]/g, '_')}.json`, { cache: 'no-cache' });
    if (res.ok) result = { status: 'ok', item: await res.json() };
    else result = { status: res.status === 404 ? 'none' : 'error' };
  } catch (e) {
    result = { status: 'error' };
  }
  if (result.status !== 'error') cmpBeforeCache.set(id, result);
  return result;
}

// The comparison of an item with its version before the review note, as HTML.
async function itemChangesHTML(item) {
  const before = await loadBeforeVersion(item.id);
  if (before.status === 'error') return '<p class="cmp-empty">The earlier version could not be loaded. Check your connection and try again.</p>';
  if (before.status === 'none') return '<p class="cmp-empty">There is no earlier version to compare with: this item was new, or its content has not changed since the note was added. Changes published in the last few minutes can take a little while to show here.</p>';
  return compareHTML(compareItems(before.item, item));
}

function openCompareDialog(title, html, sub) {
  let dlg = document.getElementById('compare-dialog');
  if (!dlg) {
    dlg = document.createElement('dialog');
    dlg.id = 'compare-dialog';
    dlg.className = 'cmp-dialog';
    dlg.setAttribute('aria-labelledby', 'compare-dialog-title');
    dlg.addEventListener('click', e => { if (e.target === dlg || e.target.closest('[data-compare-close]')) dlg.close(); });
    document.body.appendChild(dlg);
  }
  dlg.innerHTML = `<div class="cmp-dialog-in"><div class="cmp-dialog-head"><div><h3 id="compare-dialog-title">${escapeHTML(title)}</h3>${sub ? `<p>${escapeHTML(sub)}</p>` : ''}</div>
    <button type="button" class="app-btn small" data-compare-close>Close</button></div><div class="cmp-dialog-body" tabindex="0">${html}</div></div>`;
  if (!dlg.open) dlg.showModal();
}
