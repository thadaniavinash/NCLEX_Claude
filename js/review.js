/* Studio: To review page (./?studio&page=review). Every case study and stand-alone question that carries a
   note to the author (item.authorReview, see authorReviewNote in data.js), with the note, what changed since
   the version the author last accepted (js/compare.js, backup/before/), and "Mark as reviewed" for one item
   or for all the ticked ones. Marking removes the note only: the content and its edit date stay the same, so
   students' unfinished sessions are not affected. */

const reviewPage = {
  kind: 'ALL', unit: 'ALL',
  picked: new Set(),
  open: new Set(),   // items whose changes are shown
  undo: null,        // Map id -> authorReview, for the last marking
  busy: false,
  focusId: null
};

function itemsToReview() {
  return caseStudies.concat(standaloneQuestions).filter(authorReviewNote);
}

const reviewUnitKey = item => courseUnitKey(item.course, item.unit || item.topic);

// { intro, points }: "Changed by Claude ...:" and the lines under it (also used by the editor's popover).
function reviewNoteBlocks(note) {
  const blocks = [];
  String(note).split(/\n+/).map(l => l.replace(/^[-•]\s*/, '').trim()).filter(Boolean).forEach(l => {
    if (/:$/.test(l)) blocks.push({ intro: l, points: [] });
    else {
      if (!blocks.length) blocks.push({ intro: '', points: [] });
      blocks[blocks.length - 1].points.push(l);
    }
  });
  return blocks;
}

function reviewNoteHTML(note) {
  return reviewNoteBlocks(note).map(b => `${b.intro ? `<p class="rv-note-intro">${escapeHTML(b.intro)}</p>` : ''}
    ${b.points.length ? `<ul>${b.points.map(p => `<li>${escapeHTML(p)}</li>`).join('')}</ul>` : ''}`).join('');
}

function refreshReviewCount() {
  const tag = document.getElementById('nav-review-count');
  if (!tag) return;
  const n = itemsToReview().length;
  tag.textContent = n;
  tag.classList.toggle('hidden', !n);
}

function reviewShownItems() {
  return itemsToReview().filter(i => (reviewPage.kind === 'ALL' || (reviewPage.kind === 'standalone') === isStandaloneItem(i))
    && (reviewPage.unit === 'ALL' || reviewUnitKey(i) === reviewPage.unit))
    .sort((a, b) => reviewUnitKey(a).localeCompare(reviewUnitKey(b), undefined, { numeric: true })
      || isStandaloneItem(a) - isStandaloneItem(b)
      || String(a.title).localeCompare(String(b.title), undefined, { numeric: true }));
}

function reviewRowHTML(item) {
  const id = escapeHTML(item.id), title = escapeHTML(item.title || 'Untitled');
  const editable = canEditBank();
  const open = reviewPage.open.has(item.id);
  const when = item.authorReview.flaggedAt ? new Date(`${String(item.authorReview.flaggedAt).slice(0, 10)}T12:00`) : null;
  return `<li class="rv-item" data-review-id="${id}">
    <div class="rv-top">
      ${editable ? `<input type="checkbox" class="rv-check" data-review-pick="${id}" aria-label="Select ${title}" ${reviewPage.picked.has(item.id) ? 'checked' : ''}>` : ''}
      <div class="rv-main">
        <h3>${title}</h3>
        <p class="rv-meta">${isStandaloneItem(item) ? 'Stand-alone question' : 'Case study'}${when && !isNaN(when) ? ` · note added ${escapeHTML(when.toLocaleDateString(undefined, { day: 'numeric', month: 'short', year: 'numeric' }))}` : ''}${isReadyForStudents(item) ? '' : ' · hidden from students'}</p>
        <div class="rv-note">${reviewNoteHTML(authorReviewNote(item))}</div>
      </div>
      <div class="rv-actions">
        <button type="button" class="app-btn small" data-review-act="changes" data-id="${id}" aria-expanded="${open}">${open ? 'Hide changes' : 'See changes'}</button>
        <button type="button" class="app-btn small" data-review-act="open" data-id="${id}">${editable ? 'Edit' : 'Preview'}</button>
        ${editable ? `<button type="button" class="app-btn small" data-review-act="done" data-id="${id}" aria-label="Mark as reviewed: ${title}">Mark as reviewed</button>` : ''}
      </div>
    </div>
    <div class="rv-changes" ${open ? '' : 'hidden'}></div>
  </li>`;
}

function reviewReadOnlyText() {
  if (isBankFiltered) return 'This page was opened with a link to part of the bank, so nothing can be marked as reviewed here.';
  if (isDatabaseUnavailable) return 'The database can’t be reached, so nothing can be marked as reviewed right now. Reload the page to try again.';
  return 'You are signed out. Sign in as the author to edit items or mark them as reviewed.';
}

function renderReviewPage() {
  const box = document.getElementById('review-content');
  if (!box) return;
  refreshReviewCount();
  const all = itemsToReview();
  const ids = new Set(all.map(i => i.id));
  [reviewPage.picked, reviewPage.open].forEach(set => [...set].forEach(id => { if (!ids.has(id)) set.delete(id); }));

  // Units that have something to review, with counts for the chosen kind.
  const units = new Map();
  all.filter(i => reviewPage.kind === 'ALL' || (reviewPage.kind === 'standalone') === isStandaloneItem(i))
    .forEach(i => { const k = reviewUnitKey(i); units.set(k, (units.get(k) || 0) + 1); });
  if (reviewPage.unit !== 'ALL' && !units.has(reviewPage.unit)) reviewPage.unit = 'ALL';
  const unitName = k => { const [course, unit] = k.split('|'); return course === 'Others' ? 'Others' : `${course} · ${unit}`; };
  const shown = reviewShownItems();
  const kinds = [['ALL', 'Case studies and questions'], ['cases', 'Case studies'], ['standalone', 'Stand-alone questions']];

  let list = '', last = null;
  shown.forEach(i => {
    const k = reviewUnitKey(i);
    if (k !== last) { list += `${last === null ? '' : '</ul>'}<h2 class="rv-unit">${escapeHTML(unitName(k))}</h2><ul class="rv-list">`; last = k; }
    list += reviewRowHTML(i);
  });
  if (last !== null) list += '</ul>';

  const undo = reviewPage.undo;
  box.innerHTML = `
    ${canEditBank() ? '' : `<div class="ehrs-notice" role="note">${escapeHTML(reviewReadOnlyText())}</div>`}
    ${undo ? `<div class="ehrs-notice info" role="status">${undo.size === 1 ? '1 item' : `${undo.size} items`} marked as reviewed. <button type="button" class="app-btn small" data-review-act="undo">Undo</button></div>` : ''}
    ${all.length ? `
    <div class="rv-bar">
      <div class="rv-filters">
        <select id="review-kind" class="author-select" aria-label="Show">${kinds.map(([v, t]) => `<option value="${v}"${v === reviewPage.kind ? ' selected' : ''}>${t}</option>`).join('')}</select>
        <select id="review-unit" class="author-select" aria-label="Unit"><option value="ALL">All units</option>${[...units.keys()].sort((a, b) => a.localeCompare(b, undefined, { numeric: true }))
          .map(k => `<option value="${escapeHTML(k)}"${k === reviewPage.unit ? ' selected' : ''}>${escapeHTML(unitName(k))} (${units.get(k)})</option>`).join('')}</select>
      </div>
      ${canEditBank() ? `<div class="rv-bulk">
        <label><input type="checkbox" id="review-all"> Select all ${shown.length} shown</label>
        <button type="button" class="app-btn primary" data-review-act="bulk"></button>
      </div>` : ''}
    </div>
    ${list}` : '<section class="app-card"><p class="app-card-sub">Nothing to review. When the tools change a question, it is listed here with what changed.</p></section>'}`;
  refreshReviewSelection();
  shown.filter(i => reviewPage.open.has(i.id)).forEach(i => fillReviewChanges(i.id));
  if (reviewPage.focusId) {
    const row = box.querySelector(`[data-review-id="${CSS.escape(reviewPage.focusId)}"]`);
    reviewPage.focusId = null;
    if (row) { row.scrollIntoView({ block: 'start' }); row.querySelector('[data-review-act="changes"]').focus({ preventScroll: true }); }
  }
}

function refreshReviewSelection() {
  const shown = reviewShownItems();
  const n = shown.filter(i => reviewPage.picked.has(i.id)).length; // ticked items that a filter hides are not marked
  const all = document.getElementById('review-all');
  if (all) { all.checked = n > 0 && n === shown.length; all.indeterminate = n > 0 && n < shown.length; }
  const btn = document.querySelector('#review-content [data-review-act="bulk"]');
  if (btn) {
    btn.disabled = !n || reviewPage.busy;
    btn.textContent = reviewPage.busy ? 'Saving…' : n ? `Mark ${n} as reviewed` : 'Mark as reviewed';
  }
}

async function fillReviewChanges(id) {
  const find = () => document.querySelector(`#review-content [data-review-id="${CSS.escape(id)}"] .rv-changes`);
  const box = find();
  const item = findBankItem(id);
  if (!box || !item) return;
  box.innerHTML = '<p class="cmp-empty">Loading…</p>';
  const html = await itemChangesHTML(item);
  const now = find(); // the page may have been drawn again meanwhile
  if (now) now.innerHTML = html;
}

// Takes in what was saved elsewhere since this page loaded the bank, so marking cannot put back old content.
// Returns the ids whose content changed.
async function refreshBankRow(key) {
  const snapshot = bankSnapshots[key];
  if (!snapshot || !isAdminLoggedIn) return new Set();
  const latest = await fetchBankRow(key);
  if (latest.version !== null && latest.version === snapshot.version) return new Set();
  const changed = new Set(latest.items.filter(i => snapshot.items.get(i.id) !== JSON.stringify(i)).map(i => i.id));
  const { merged } = mergeBankChanges(snapshot, bankList(key), latest.items);
  rememberBankSnapshot(key, latest.items, latest.version);
  setBankList(key, merged);
  return changed;
}

// notes: null to remove the notes of `ids`, or a Map id -> authorReview to put back (Undo).
async function saveReviewNotes(ids, notes) {
  if (reviewPage.busy || !canEditBank()) return;
  reviewPage.busy = true;
  refreshReviewSelection();
  const done = new Map();
  let skipped = 0, failed = false;
  for (const key of ['cases', 'standalone']) {
    const wanted = ids.filter(id => bankList(key).some(i => i.id === id));
    if (!wanted.length) continue;
    let changed;
    try { changed = await refreshBankRow(key); } catch (e) { failed = true; showToast('Not saved: the database could not be reached. Try again.', 'error'); continue; }
    const before = new Map();
    wanted.forEach(id => {
      const item = bankList(key).find(i => i.id === id);
      if (!item || changed.has(id)) { skipped++; return; }
      before.set(id, item.authorReview);
      if (notes) item.authorReview = notes.get(id);
      else delete item.authorReview;
    });
    if (!before.size) continue;
    await saveBankToStorage(key);
    if (lastSaveOutcome && lastSaveOutcome.ok) before.forEach((note, id) => done.set(id, note));
    else {
      failed = true;
      before.forEach((note, id) => {
        const item = bankList(key).find(i => i.id === id);
        if (!item) return;
        if (note) item.authorReview = note; else delete item.authorReview;
      });
    }
  }
  reviewPage.busy = false;
  if (notes) { if (!failed) reviewPage.undo = null; }
  else if (done.size) { reviewPage.undo = done; done.forEach((n, id) => { reviewPage.picked.delete(id); reviewPage.open.delete(id); }); }
  if (skipped) showToast(`${skipped === 1 ? '1 item was' : `${skipped} items were`} changed somewhere else since you opened this page, so ${skipped === 1 ? 'it was' : 'they were'} left as is. Look at the changes again first.`, 'warning');
  if (currentShellView() === 'review') renderReviewPage(); else refreshReviewCount();
}

function openReviewPageAt(id) {
  reviewPage.kind = 'ALL';
  reviewPage.unit = 'ALL';
  reviewPage.focusId = id;
  reviewPage.open.add(id);
  switchView('review');
}

function onReviewClick(e) {
  const btn = e.target.closest('[data-review-act]');
  if (!btn) return;
  const id = btn.dataset.id;
  const act = btn.dataset.reviewAct;
  if (act === 'bulk') { saveReviewNotes(reviewShownItems().filter(i => reviewPage.picked.has(i.id)).map(i => i.id), null); return; }
  if (act === 'undo') { saveReviewNotes([...reviewPage.undo.keys()], reviewPage.undo); return; }
  if (act === 'done') { btn.disabled = true; btn.textContent = 'Saving…'; saveReviewNotes([id], null); return; }
  const item = findBankItem(id);
  if (!item) return;
  if (act === 'open') {
    if (canEditBank()) startEditor(item); else startPlayer(item, { source: 'studio' });
    return;
  }
  if (act === 'changes') {
    const open = !reviewPage.open.has(id);
    if (open) reviewPage.open.add(id); else reviewPage.open.delete(id);
    btn.setAttribute('aria-expanded', String(open));
    btn.textContent = open ? 'Hide changes' : 'See changes';
    btn.closest('.rv-item').querySelector('.rv-changes').hidden = !open;
    if (open) fillReviewChanges(id);
  }
}

function onReviewChange(e) {
  const t = e.target;
  if (t.id === 'review-kind') { reviewPage.kind = t.value; renderReviewPage(); document.getElementById('review-kind').focus(); return; }
  if (t.id === 'review-unit') { reviewPage.unit = t.value; renderReviewPage(); document.getElementById('review-unit').focus(); return; }
  if (t.id === 'review-all') {
    reviewShownItems().forEach(i => { if (t.checked) reviewPage.picked.add(i.id); else reviewPage.picked.delete(i.id); });
    document.querySelectorAll('#review-content [data-review-pick]').forEach(c => { c.checked = t.checked; });
  } else if (t.dataset.reviewPick) {
    if (t.checked) reviewPage.picked.add(t.dataset.reviewPick); else reviewPage.picked.delete(t.dataset.reviewPick);
  }
  refreshReviewSelection();
}

function initReviewPage() {
  const view = document.getElementById('review-view');
  if (!view) return;
  view.addEventListener('click', onReviewClick);
  view.addEventListener('change', onReviewChange);
  // The "Review" tag in the Question bank opens the item here.
  document.addEventListener('click', e => {
    const tag = e.target.closest('[data-review-open]');
    if (tag) openReviewPageAt(tag.dataset.reviewOpen);
  });
}
