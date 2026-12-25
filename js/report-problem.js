/* "Report a problem": a link under the feedback of every question (never during an exam). The student says
   what is wrong and copies a ready-made message with the item's code to send to the instructor. Nothing is
   sent or stored by the site (user decision, Dec 2026: no permission to store student data). */

const REPORT_KINDS = ['The answer or rationale looks wrong', 'A value, unit or time does not match', 'Spelling or wording',
  'Something does not display or work', 'Other'];

// { title, code, screen (from 1, case studies only) } of the question on screen.
function reportSource() {
  const src = sessionScreenSources()[playerStepIndex];
  const item = findBankItem(src.id) || currentCase;
  const isCase = src.kind === 'case';
  return { title: item.title || '', code: itemShortCode(item), screen: isCase ? src.screen + 1 : null };
}

function reportMessage() {
  const src = reportSource();
  const kind = document.querySelector('input[name="report-kind"]:checked');
  const text = document.getElementById('report-text').value.trim();
  return `${src.code}${src.screen ? `, screen ${src.screen}` : ''}: ${kind ? kind.value : '…'}.${text ? ` ${text}` : ''}`;
}

function updateReportMessage() {
  document.getElementById('report-message').textContent = reportMessage();
  setReportStatus('Nothing is sent from this site.');
  document.getElementById('report-copy').textContent = 'Copy message';
}

function setReportStatus(text, tone) {
  const el = document.getElementById('report-status');
  el.textContent = text;
  el.dataset.tone = tone || '';
}

function openReportDialog() {
  const src = reportSource();
  document.getElementById('report-item').textContent = `${src.title}${src.screen ? `, screen ${src.screen}` : ''}`;
  document.getElementById('report-kinds').innerHTML = REPORT_KINDS.map(k =>
    `<label><input type="radio" name="report-kind" value="${k}"> ${k}</label>`).join('');
  document.getElementById('report-text').value = '';
  updateReportMessage();
  document.getElementById('report-dialog').showModal();
}

async function copyReport() {
  if (!document.querySelector('input[name="report-kind"]:checked')) {
    setReportStatus('Choose what the problem is first.', 'warn');
    document.querySelector('input[name="report-kind"]').focus();
    return;
  }
  const box = document.getElementById('report-message');
  let copied = false;
  try {
    await navigator.clipboard.writeText(box.textContent);
    copied = true;
  } catch (e) {
    const range = document.createRange();
    range.selectNodeContents(box);
    const sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
    try { copied = document.execCommand('copy'); } catch (err) { copied = false; }
  }
  if (copied) document.getElementById('report-copy').textContent = 'Copied';
  setReportStatus(copied ? 'Paste it in an email or course message to your instructor.' : 'Could not copy. Select the message above and copy it yourself.', copied ? 'ok' : 'warn');
}

function initReportProblem() {
  document.getElementById('report-problem-btn').addEventListener('click', openReportDialog);
  document.getElementById('report-kinds').addEventListener('change', updateReportMessage);
  document.getElementById('report-text').addEventListener('input', updateReportMessage);
  document.getElementById('report-copy').addEventListener('click', copyReport);
  document.getElementById('report-close').addEventListener('click', () => document.getElementById('report-dialog').close());
}
