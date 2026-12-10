/* Blood transfusion record (Stage 8, blood disorders scenarios). A kind of student entry built on the charting
   forms (FORM_EXT in charting.js), like the care plans. Scenario list "transfusions"; entries in it with "task"
   are the answer key.

   An entry: { product, unitNo, checks: [bedside checks done], start: "HHMM", pre: {t, p, rr, sbp, dbp, spo2},
   at15: {…} or null, rate, volume (mL so far), reaction: "No reaction" | "Suspected reaction", signs: [...],
   actions: [...], comment }.
   Key entries' "scoring" (optional): { checks: [bedside checks that must be marked], signs: ["A|B", …],
   avoidSigns: [...], actions: [...] } (defaults: the key's own checks, signs and actions).
   Shown on the MAR page; scored under Medications and orders (scoring.js). */

const TRANSFUSION_PRODUCTS = ['Packed red blood cells', 'Platelets', 'Frozen plasma', 'Cryoprecipitate'];
const TRANSFUSION_CHECKS = [
  'Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband',
  'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only',
  'Started within 30 minutes of pickup'
];
const TRANSFUSION_SIGNS = [
  'Fever or chills', 'Hives or itching', 'Flushing', 'Shortness of breath', 'Wheezing', 'Crackles', 'Hypotension',
  'Hypertension', 'Tachycardia', 'Back or flank pain', 'Chest tightness', 'Dark or red urine', 'Oozing or bleeding',
  'Anxiety or sense of doom'
];
const TRANSFUSION_ACTIONS = [
  'Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Stayed with the client',
  'Checked the vital signs', 'Notified the provider', 'Notified the blood bank', 'Rechecked the label and the client’s identity',
  'Sent blood and urine samples', 'Returned the bag and tubing to the blood bank', 'Gave medication as ordered',
  'Raised the head of the bed', 'Gave oxygen', 'Resumed the transfusion as ordered', 'Slowed the rate as ordered'
];
const TX_VITALS = [['t', 'T', '° C', 'step="0.1"'], ['p', 'P', 'beats/min', ''], ['rr', 'RR', 'breaths/min', ''], ['sbp', 'SBP', 'mm Hg', ''], ['dbp', 'DBP', 'mm Hg', ''], ['spo2', 'SpO₂', '%', '']];

Object.assign(CHART_TYPES, {
  transfusion: { label: 'Blood transfusion record', section: 'mar',
    intro: 'Record the checks before the transfusion, the vital signs before it and at 15 minutes, and any reaction with what you did.' }
});

function txVitalsFields(prefix, legend, required) {
  return `<fieldset class="system"><legend>${legend}</legend><div class="form-grid tx-vitals">${TX_VITALS.map(([k, label, unit, attrs]) =>
    num(`${prefix}${k}`, label, `${attrs}${required && k !== 't' && k !== 'spo2' && k !== 'rr' ? ' required' : ''}`, unit)).join('')}</div></fieldset>`;
}
function txReadVitals(f, prefix) {
  const out = {};
  TX_VITALS.forEach(([k]) => { const v = String(f.get(`${prefix}${k}`) || '').trim(); if (v !== '') out[k] = Number(v); });
  return Object.keys(out).length ? out : null;
}
function txVitalsText(v) {
  if (!v) return '';
  return [v.t != null && `T ${Number(v.t).toFixed(1)}° C`, v.p != null && `P ${v.p} beats/min`, v.rr != null && `RR ${v.rr} breaths/min`,
    v.sbp != null && `BP ${v.sbp}/${v.dbp} mm Hg`, v.spo2 != null && `SpO₂ ${v.spo2}%`].filter(Boolean).join(', ');
}
function transfusionLines(o) {
  const list = v => (Array.isArray(v) ? v.join(', ') : v || '');
  return [['Product', `${o.product || ''}${o.unitNo ? ` · unit ${o.unitNo}` : ''}`], ['Bedside checks', list(o.checks)], ['Started', o.start || ''],
    ['Before', txVitalsText(o.pre)], ['At 15 minutes', txVitalsText(o.at15) || 'not recorded'], ['Rate', o.rate || ''], ['Volume given', o.volume != null && o.volume !== '' ? `${o.volume} mL` : ''],
    ['Reaction', o.reaction || ''], ['Signs', list(o.signs)], ['Actions', list(o.actions)], ['Comment', o.comment || '']].filter(([, v]) => v);
}

Object.assign(FORM_EXT, {
  transfusion: {
    section: 'transfusions',
    form() {
      return `<div class="form-grid">
          <label class="field"><span class="field-label">Product</span><select name="product" required><option value="">Choose…</option>${TRANSFUSION_PRODUCTS.map(p => `<option>${p}</option>`).join('')}</select></label>
          ${text('unitNo', 'Unit number (optional)', 'autocomplete="off"')}
          <label class="field"><span class="field-label">Started at</span><input name="start" type="text" inputmode="numeric" maxlength="4" pattern="([01][0-9]|2[0-3])[0-5][0-9]" autocomplete="off"></label></div>
        <fieldset class="system"><legend>Checks before starting</legend>${chips('checks', TRANSFUSION_CHECKS)}</fieldset>
        ${txVitalsFields('pre_', 'Vital signs before the transfusion', true)}
        ${txVitalsFields('q15_', 'Vital signs at 15 minutes (if reached)', false)}
        <div class="form-grid">${text('rate', 'Rate (optional)', 'autocomplete="off"')}${num('volume', 'Volume given so far', 'step="1" min="0"', 'mL')}</div>
        <fieldset class="system"><legend>Reaction</legend><div class="chips">${['No reaction', 'Suspected reaction'].map(v => `<label class="chip"><input type="radio" name="reaction" value="${v}" required><span>${v}</span></label>`).join('')}</div></fieldset>
        <fieldset class="system tx-reaction"><legend>Signs of a reaction</legend>${chips('signs', TRANSFUSION_SIGNS)}</fieldset>
        <fieldset class="system tx-reaction"><legend>What you did</legend>${chips('actions', TRANSFUSION_ACTIONS)}</fieldset>
        ${text('comment', 'Details (optional)', 'autocomplete="off"')}`;
    },
    read(f, errors) {
      const d = { product: String(f.get('product') || ''), unitNo: String(f.get('unitNo') || '').trim(), start: String(f.get('start') || '').trim(),
        checks: f.getAll('checks').map(String), pre: txReadVitals(f, 'pre_'), at15: txReadVitals(f, 'q15_'), rate: String(f.get('rate') || '').trim(),
        volume: String(f.get('volume') || '').trim() === '' ? null : Number(f.get('volume')), reaction: String(f.get('reaction') || ''),
        signs: f.getAll('signs').map(String), actions: f.getAll('actions').map(String), comment: String(f.get('comment') || '').trim() };
      if (!d.product) errors.push('Choose the product.');
      if (d.start && !/^([01]\d|2[0-3])[0-5]\d$/.test(d.start)) errors.push('Write the start time as 24-hour time, for example 1015.');
      if (!d.checks.length) errors.push('Mark the checks you did before starting.');
      if (!d.pre || d.pre.p == null || d.pre.sbp == null || d.pre.dbp == null) errors.push('Record the pulse and blood pressure before the transfusion.');
      if (!d.reaction) errors.push('Say whether there was a reaction.');
      if (d.reaction === 'Suspected reaction' && (!d.signs.length || !d.actions.length)) errors.push('For a suspected reaction, mark the signs and what you did.');
      return d;
    },
    fill(form, d, set, check) {
      ['product', 'unitNo', 'start', 'rate', 'volume', 'comment'].forEach(k => set(k, d[k]));
      TX_VITALS.forEach(([k]) => { set(`pre_${k}`, d.pre ? d.pre[k] : ''); set(`q15_${k}`, d.at15 ? d.at15[k] : ''); });
      ['checks', 'signs', 'actions'].forEach(k => check(k, d[k] || []));
      const r = form.querySelector(`[name="reaction"][value="${d.reaction}"]`);
      if (r) r.checked = true;
    },
    update(form) {
      const r = form.querySelector('[name="reaction"]:checked');
      form.querySelectorAll('.tx-reaction').forEach(el => { el.hidden = !r || r.value !== 'Suspected reaction'; });
    },
    add(s, e, base) { (s.transfusions = s.transfusions || []).push({ ...base, ...e.data }); },
    summary: d => `${d.product}${d.reaction === 'Suspected reaction' ? ': suspected reaction' : ''}`
  }
});

// The transfusions card on the MAR page.
function transfusionsCard() {
  const s = chartScenario();
  const list = shown(s.transfusions, nowMin()).reverse();
  const nowDay = s.timePoints[clock.tp].day;
  return `<section class="card"><div class="card-head"><h2>Blood transfusions</h2>${chartButton('transfusion', 'Record a transfusion')}</div>
    ${list.length ? list.map(t => `<div class="tx-record${t.reaction === 'Suspected reaction' ? ' tx-alert' : ''}"><div class="tx-head"><strong>${escapeHTML(fmtWhen(t, nowDay))} · ${escapeHTML(t.product)}</strong><span class="range">${byHTML(t)}</span></div>
      <dl class="cp-fields">${transfusionLines(t).slice(1).map(([k, v]) => `<dt>${escapeHTML(k)}</dt><dd>${escapeHTML(v)}</dd>`).join('')}</dl></div>`).join('')
      : emptyNote('No transfusions recorded.')}</section>`;
}
