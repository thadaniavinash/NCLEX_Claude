/* Studio only: "Share with students", the same dialog for everything on the platform: a case study or
   stand-alone question, an EHR scenario, a virtual lab, a lab value. It gives the short code (js/platform.js,
   typed on the landing page) and the link, with Copy and a QR code to show on the projector. Case studies and
   questions have two links: Practice (feedback and rationale after each question) and Exam conditions
   (&mode=test: no going back, results at the end).

   Links go through the landing page (thadaniavinash.github.io/?code=...) and open the item even when it is
   hidden from students or its app is switched off. Links shared earlier (?case=, ?standalone=) still work.
   Students see nothing of this. */

let shareDialog = null; // { title, kind, code, links: [{ mode, name, badge, text, url }], ... }
let shareQrMode = null;

// `item`: a case study, a question or a question set.
function studentLink(item, mode, time) {
  return Platform.shareUrl(item.outcomes ? setCode(item) : itemShortCode(item), mode, time);
}

// The Exam link's time limit: the student chooses (nothing in the link), minutes, or none.
function shareTimeHTML(item) {
  const { standard, extra } = examMinutes((item.outcomes ? item.items : item.screens || []).length || 1);
  const options = [['', 'Student chooses'], [standard, minutesText(standard)], [extra, minutesText(extra)], [0, 'No limit']];
  return `<div class="share-time" role="group" aria-label="Time limit">
      <span class="share-time-label">Time limit</span>
      <div class="share-time-options">${options.map(([v, t], i) => `<button type="button" data-share-time="${v}" aria-pressed="${i === 0}">${t}</button>`).join('')}</div>
      <span class="share-time-hint" id="share-time-hint">${SHARE_TIME_HINT.choose}</span>
    </div>`;
}

const SHARE_TIME_HINT = {
  choose: '2 minutes per question, time and a half, or no limit.',
  fixed: 'Set in the link and QR code. A code typed by hand lets the student choose.',
  none: 'Exam conditions without a clock.'
};

function setShareTime(button) {
  const time = button.dataset.shareTime;
  document.querySelectorAll('[data-share-time]').forEach(b => b.setAttribute('aria-pressed', b === button ? 'true' : 'false'));
  document.getElementById('share-time-hint').textContent = SHARE_TIME_HINT[time === '' ? 'choose' : time === '0' ? 'none' : 'fixed'];
  const link = shareDialog.links.find(l => l.mode === 'test');
  link.url = studentLink(shareDialog.item, 'test', time);
  document.getElementById('share-link-test').value = link.url;
  if (shareQrMode === 'test') { shareQrMode = null; showShareQr('test'); }
}

// The QR library is only needed here, so it loads the first time a code is shown.
let qrLibraryPromise = null;
function loadQrLibrary() {
  if (typeof qrcode === 'function') return Promise.resolve();
  if (!qrLibraryPromise) {
    qrLibraryPromise = new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = 'js/vendor/qrcode.js';
      script.onload = resolve;
      script.onerror = () => { qrLibraryPromise = null; reject(new Error('QR library failed to load')); };
      document.head.appendChild(script);
    });
  }
  return qrLibraryPromise;
}

const SHARE_MODES = [
  { mode: 'review', name: 'Practice', badge: 'Recommended for class',
    text: 'After each question students see whether they were right and the rationale. They can go back.' },
  { mode: 'test', name: 'Exam', badge: 'Before a midterm or final',
    text: 'Like the NCLEX®: no going back and no feedback until the end, then results and rationales.' }
];

function shareStatusHTML(item, fromEditor) {
  const notes = [];
  const problems = itemProblems(item).filter(p => p !== 'marked as draft');
  if (problems.length) {
    notes.push({ tone: 'warn', text: `Not finished: ${problems.slice(0, 3).join('; ')}${problems.length > 3 ? `; and ${problems.length - 3} more` : ''}. Students who open the link will meet these problems.` });
  }
  if (fromEditor && typeof editorDirty !== 'undefined' && editorDirty) {
    notes.push({ tone: 'warn', text: 'You have unsaved changes. Students get the last saved version, so save first.' });
  }
  if (isDatabaseUnavailable) {
    notes.push({ tone: 'warn', text: 'The database could not be reached, so this is the backup copy. The link works for items saved in the database.' });
  }
  notes.push(isReadyForStudents(item)
    ? { tone: 'info', text: 'Also in the practice sessions students build (when NCLEX® prep is switched on).' }
    : { tone: 'info', text: 'Hidden from practice sessions. Only students with the code or link can open it.' });
  return notes.map(n => `<p class="share-note ${n.tone}">${escapeHTML(n.text)}</p>`).join('');
}

// `item`: a case study or question; otherwise null and opts says what is shared:
//   { title, kind, code, note }      something with a code
//   { set }                        a question set (js/question-sets.js)
//   { address, name }                a page of the site: its QR code only
function openShareDialog(item, opts = {}) {
  closeShareDialog();
  shareFocusBack = A11y.rememberFocus();
  shareQrMode = null;
  const d = shareDialog = item ? {
    item, title: item.title || 'Untitled', kind: item.isStandalone ? 'Stand-alone question' : 'Case study', code: itemShortCode(item),
    notes: shareStatusHTML(item, opts.fromEditor),
    codeText: 'Students type it on the landing page, and it opens in Practice mode. Several question codes typed together open as one session, which is the way to share a set of stand-alone questions.',
    links: SHARE_MODES.map(m => ({ ...m, url: studentLink(item, m.mode) })),
    foot: 'Each student\'s answers are saved on their own device, so a refresh or a closed tab does not lose them. Nothing is sent to you.'
  } : opts.set ? {
    item: opts.set, title: opts.set.title, kind: `${opts.set.items.length} questions`, code: setCode(opts.set),
    notes: `<p class="share-note info">${opts.set.items.every(q => q.draft !== true) ? 'Also in the practice sessions students build (when NCLEX® prep is switched on).' : 'Hidden from practice sessions. Only students with the code or link can open it.'}</p>`,
    codeText: 'One code for the whole set. Students type it on the landing page, then choose all the learning outcomes or only those you are practising today.',
    links: SHARE_MODES.map(m => ({ ...m, url: studentLink(opts.set, m.mode) })),
    foot: 'Each student\'s answers are saved on their own device. Nothing is sent to you.'
  } : opts.address ? {
    title: opts.name, kind: opts.address.replace(/^https:\/\/|\/$/g, ''), notes: opts.note ? `<p class="share-note info">${escapeHTML(opts.note)}</p>` : '',
    links: [{ mode: 'link', name: 'Address', badge: '', text: 'Students open this page and choose or type what to do.', url: opts.address }]
  } : {
    title: opts.title, kind: opts.kind, code: opts.code,
    notes: opts.note ? `<p class="share-note info">${escapeHTML(opts.note)}</p>` : '',
    codeText: 'Students type it on the landing page.',
    links: [{ mode: 'link', name: 'Link', badge: '', text: 'Opens it directly.', url: Platform.shareUrl(opts.code) }]
  };
  const backdrop = document.createElement('div');
  backdrop.id = 'share-dialog';
  backdrop.className = 'share-backdrop';
  backdrop.innerHTML = `
    <div class="share-dialog" role="dialog" aria-modal="true" aria-labelledby="share-title">
      <div class="share-head">
        <div>
          <h2 id="share-title">Share with Students</h2>
          <p class="share-item"><strong>${escapeHTML(d.title)}</strong> · ${escapeHTML(d.kind)}</p>
        </div>
        <button type="button" class="share-close" data-share-close aria-label="Close">&times;</button>
      </div>
      ${d.notes ? `<div class="share-notes">${d.notes}</div>` : ''}
      ${d.code ? `<section class="share-code" aria-label="Code">
        <div>
          <span class="share-code-label">Code</span>
          <span class="share-code-value" id="share-code-value">${escapeHTML(d.code)}</span>
        </div>
        <p>${d.codeText}</p>
        <button type="button" class="app-btn small" data-share-copy="code">Copy</button>
      </section>` : ''}
      <div class="share-options${d.links.length === 1 ? ' one' : ''}">
        ${d.links.map(m => `
          <section class="share-option" data-share-mode="${m.mode}">
            <div class="share-option-head"><strong>${m.name}</strong>${m.badge ? `<span class="share-badge">${m.badge}</span>` : ''}</div>
            <p>${m.text}</p>
            ${d.item && m.mode === 'test' ? shareTimeHTML(d.item) : ''}
            <div class="share-link-row">
              <input type="text" readonly value="${escapeHTML(m.url)}" aria-label="${m.name === 'Link' || m.name === 'Address' ? m.name : `${m.name} link`}" id="share-link-${m.mode}">
              <button type="button" class="app-btn primary small" data-share-copy="${m.mode}">Copy</button>
            </div>
            <button type="button" class="share-qr-btn" data-share-qr="${m.mode}" aria-pressed="false">Show QR code</button>
          </section>`).join('')}
      </div>
      <div class="share-qr hidden" id="share-qr">
        <div class="share-qr-code" id="share-qr-code"></div>
        <div class="share-qr-side">
          <p id="share-qr-caption"></p>
          <button type="button" class="app-btn small" data-share-qr-large aria-pressed="false">Larger for the projector</button>
        </div>
      </div>
      ${d.foot ? `<p class="share-foot">${d.foot}</p>` : ''}
    </div>`;
  document.body.appendChild(backdrop);
  backdrop.addEventListener('click', onShareDialogClick);
  backdrop.querySelector('.share-link-row [data-share-copy]').focus();
  if (opts.address) showShareQr('link');
}

let shareFocusBack = null; // puts the focus back on the Share button
function closeShareDialog() {
  const d = document.getElementById('share-dialog');
  if (d) d.remove();
  shareDialog = null;
  if (d && shareFocusBack) shareFocusBack();
  shareFocusBack = null;
}

function copyShareLink(mode, button) {
  const input = document.getElementById(`share-link-${mode}`);
  const text = mode === 'code' ? shareDialog.code : input.value;
  copyText(text, button, input);
}

// Copies `text` and says so on the button; `input` is selected when the browser refuses.
async function copyText(text, button, input) {
  let copied = false;
  try {
    await navigator.clipboard.writeText(text);
    copied = true;
  } catch (e) {
    if (input) {
      input.focus();
      input.select();
      try { copied = document.execCommand('copy'); } catch (err) { copied = false; }
    }
  }
  button.textContent = copied ? 'Copied' : input ? 'Select and copy' : 'Not copied';
  setTimeout(() => { if (button.isConnected) button.textContent = 'Copy'; }, 2000);
}

async function showShareQr(mode) {
  const panel = document.getElementById('share-qr');
  document.querySelectorAll('[data-share-qr]').forEach(b => {
    const on = b.dataset.shareQr === mode && shareQrMode !== mode;
    b.setAttribute('aria-pressed', on ? 'true' : 'false');
    b.textContent = on ? 'Hide QR code' : 'Show QR code';
  });
  if (shareQrMode === mode) { shareQrMode = null; panel.classList.add('hidden'); return; }
  shareQrMode = mode;
  const link = shareDialog.links.find(l => l.mode === mode);
  const url = link.url;
  const box = document.getElementById('share-qr-code');
  panel.classList.remove('hidden');
  box.textContent = 'Loading…';
  try {
    await loadQrLibrary();
    const qr = qrcode(0, 'M');
    qr.addData(url);
    qr.make();
    if (!box.isConnected) return;
    box.innerHTML = qr.createSvgTag({ cellSize: 4, margin: 16, scalable: true, title: `QR code for ${url}` });
  } catch (e) {
    box.textContent = 'The QR code could not be made. Copy the link instead.';
  }
  document.getElementById('share-qr-caption').innerHTML =
    `<strong>${mode === 'link' ? 'QR code' : `${link.name} link`}</strong><br>Students scan it with their phone camera. It opens ${escapeHTML(shareDialog.title)}${mode === 'test' ? ' under exam conditions' : ''}.`;
}

function onShareDialogClick(e) {
  const t = e.target;
  if (t.id === 'share-dialog' || t.closest('[data-share-close]')) { closeShareDialog(); return; }
  const copy = t.closest('[data-share-copy]');
  if (copy) { copyShareLink(copy.dataset.shareCopy, copy); return; }
  const time = t.closest('[data-share-time]');
  if (time) { setShareTime(time); return; }
  const qr = t.closest('[data-share-qr]');
  if (qr) { showShareQr(qr.dataset.shareQr); return; }
  const large = t.closest('[data-share-qr-large]');
  if (large) {
    const on = document.getElementById('share-qr').classList.toggle('large');
    large.setAttribute('aria-pressed', on ? 'true' : 'false');
    large.textContent = on ? 'Smaller' : 'Larger for the projector';
    return;
  }
  if (t.matches('input[readonly]')) t.select();
}

function initShareDialog() {
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && document.getElementById('share-dialog')) closeShareDialog();
  });
}
