/* Orders and the MAR in action (Stage 3).

   - Give or hold a medication from the MAR: rights checks, the assessment the drug needs (blood
     pressure, temperature and pain, glucose and the correction scale), and safety alerts (order on hold,
     hold parameter, too soon, 24-hour maximum, dose not matching the scale, outside the time window,
     allergy). An alert can be overridden only with a reason, which is kept with the entry.
   - Acknowledge new and changed orders (written after the shift started).
   - SBAR call: after the student's call, the provider answers with telephone orders (scenario
     sbarResponse) that the student reads back; read-back orders count as acknowledged.
   - Unlocks: a time point with requires: ['sbar'] opens (self-paced) only after the call. */

const SUBCUT_SITES = ['Left abdomen', 'Right abdomen', 'Left thigh', 'Right thigh', 'Left upper arm', 'Right upper arm'];
const HOLD_REASONS = ['Hold parameter met', 'Order on hold', 'Client condition: provider to be notified', 'Client refused', 'Client off the unit', 'Other'];
const ACK_STATUSES = ['On hold', 'Changed', 'Discontinued'];

/* ---------- Orders to acknowledge ---------- */
// New orders, and changes that ask the nurse to act, charted after the shift started and in (from, to].
function ackTargetsBetween(from, to) {
  const s = clock.scenario;
  const start = shiftStartMinutes(s);
  const lo = Math.max(from, start);
  const out = [];
  s.orders.forEach(o => {
    const m = minutesOf(o);
    if (m > lo && m <= to) out.push({ key: o.id, label: o.text, when: o, order: o });
    (o.changes || []).forEach(c => {
      const cm = minutesOf(c);
      if (ACK_STATUSES.includes(c.status) && cm > lo && cm <= to) out.push({ key: `${o.id}@${cm}`, label: `${c.status}: ${o.text}`, when: c, order: o });
    });
  });
  return out;
}

function ackTargetsAt(tpIndex) {
  const s = clock.scenario;
  return ackTargetsBetween(previousMinutes(s, tpIndex), nowMinutes(s, tpIndex));
}

function ackEntry(key) {
  return work.entries.find(e => e.type === 'ack' && !e.error && e.data.target === key);
}

function isAcknowledged(key) { return !!ackEntry(key); }

function acknowledge(targets, readBack) {
  const tp = clock.scenario.timePoints[clock.tp];
  const now = new Date().toISOString();
  targets.filter(t => !isAcknowledged(t.key)).forEach(t => {
    work.entries.push({ id: newEntryId(), type: 'ack', day: tp.day, time: tp.time, tp: clock.tp, late: false, error: false, errorReason: '', savedAt: now, editedAt: '', data: { target: t.key, label: t.label, readBack: !!readBack }, history: [] });
  });
  saveWork();
}

/* ---------- SBAR: the provider's answer ---------- */
function sbarKeyTimePoint() {
  const key = (clock.scenario.nursingNotes || []).find(n => n.kind === 'sbar' && n.task);
  return key ? key.task : null;
}

function openSbarResponse() {
  const s = clock.scenario;
  const r = s.sbarResponse;
  const tpId = s.timePoints[clock.tp].id;
  if (!r || sbarKeyTimePoint() !== tpId) {
    openDialog(`<div class="dialog-body"><h2 id="ehr-dialog-title">The provider answers</h2>
        <p>The provider thanks you for the update and will review the client on rounds. No new orders.</p></div>
      <div class="dialog-actions"><button class="btn btn-primary" value="cancel">OK</button></div>`);
    return;
  }
  const orders = r.orders.map(id => orderById(s, id)).filter(Boolean);
  const when = orders.length ? orders[0].time : '';
  openDialog(`<div class="dialog-body">
      <h2 id="ehr-dialog-title">The provider answers</h2>
      <blockquote class="provider-says">“${escapeHTML(r.says)}”<span class="ehr-subtle">${escapeHTML(r.provider)}, by telephone</span></blockquote>
      <p>Write the orders down, then read each one back to the provider and tick it.</p>
      <ul class="readback">${orders.map(o => `<li><label><input type="checkbox" name="rb" value="${escapeHTML(o.id)}"><span>${escapeHTML(o.text)}</span></label></li>`).join('')}</ul>
      <p class="form-error" role="alert" hidden></p>
      <p class="ehr-subtle">The orders are entered at ${escapeHTML(when)} and appear in the Orders when the chart reaches the next time point.</p>
    </div>
    <div class="dialog-actions"><button class="btn btn-quiet" value="cancel">Later</button><button class="btn btn-primary" value="ok">Read back and verified</button></div>`, form => {
    const ticked = new FormData(form).getAll('rb');
    if (ticked.length < orders.length) {
      const box = form.querySelector('.form-error');
      box.textContent = `Read back every order (${ticked.length} of ${orders.length} ticked).`;
      box.hidden = false;
      return false;
    }
    acknowledge(orders.map(o => ({ key: o.id, label: o.text })), true);
    toast('Telephone orders read back and verified.');
    renderChart();
    return true;
  }, { wide: true });
}

/* ---------- Unlocks ---------- */
const REQUIREMENT_LABELS = { sbar: 'Call the provider (SBAR)' };

function unmetRequirements(tpIndex) {
  const tp = clock.scenario.timePoints[tpIndex];
  // A time point's checkpoints are finished before the chart leaves it.
  const checkpoints = checkpointsAt(tpIndex - 1).filter(cp => !checkpointDone(cp.id)).map(cp => ({ type: `checkpoint:${cp.id}`, label: `Finish the checkpoint (${cp.title})` }));
  return [...checkpoints, ...(tp && tp.requires || []).filter(r => !work.entries.some(e => e.type === r && !e.error)).map(r => ({ type: r, label: REQUIREMENT_LABELS[r] || r }))];
}

/* ---------- MAR: give or hold ---------- */
function marRowById(s, id) { return (s.mar || []).find(r => r.id === id); }

function marActionable(s, row, now) {
  if (row.kind !== 'scheduled' && row.kind !== 'prn') return false;
  const order = orderById(s, row.order);
  if (!order || minutesOf(order) > now) return false;
  return orderStatus(order, now).status !== 'Discontinued';
}

function expectedUnits(row, glucose) {
  if (!row.scale || glucose == null) return null;
  let units = 0;
  row.scale.forEach(([min, , u]) => { if (glucose >= min) units = u; });
  return units;
}

function latestGlucose(s, now) {
  const list = shown(s.glucose, now);
  return list.length ? list[list.length - 1] : null;
}

function marNote(d) {
  if (d.status === 'Held') return `Held: ${d.reason || ''}${d.providerNotified ? '; provider notified' : ''}${d.note ? `. ${d.note}` : ''}`;
  const a = d.assess || {};
  const parts = [];
  if (a.sbp != null) parts.push(`BP ${a.sbp}/${a.dbp} mm Hg`);
  if (a.t != null) parts.push(`T ${a.t}° C`);
  if (a.pain != null) parts.push(`pain ${a.pain}/10`);
  if (a.glucose != null) parts.push(`glucose ${a.glucose} mmol/L`);
  return [`${d.dose || ''}${d.site ? `, ${d.site.toLowerCase()}` : ''}`, parts.length ? `(${parts.join(', ')})` : '', d.reason ? `for ${d.reason.toLowerCase()}` : '', d.override ? `Alert overridden: ${d.override}` : '', d.note].filter(Boolean).join(' ');
}

function marSummary(d) {
  const row = marRowById(clock.scenario, d.row);
  return `${row ? `${row.name} ${row.dose}` : d.row}: ${String(d.status || '').toLowerCase()}${d.status === 'Given' && d.dose ? ` ${d.dose}` : ''}${d.for ? ` (${d.for} dose)` : ''}`;
}

// Alerts for a dose about to be given.
function marAlerts(s, row, d, when) {
  const out = [];
  const now = minutesOf(when);
  const order = orderById(s, row.order);
  const st = order ? orderStatus(order, nowMin()) : { status: 'Active' };
  if (st.status === 'On hold') out.push(`The order is on hold${st.note ? `: ${st.note}` : ''}.`);
  const allergies = bannerAt(s, nowMin()).allergies || [];
  allergies.forEach(a => { if (new RegExp(a.agent.replace(/s$/, ''), 'i').test(row.name)) out.push(`Allergy: ${a.agent} (${a.reaction}).`); });
  const a = d.assess || {};
  if (row.hold && row.hold.sbpBelow && a.sbp != null && a.sbp < row.hold.sbpBelow) out.push(`Hold parameter: SBP below ${row.hold.sbpBelow} mm Hg (the reading is ${a.sbp}/${a.dbp}).`);
  if (row.kind === 'scheduled') {
    if (!d.for) out.push('No dose is due now.');
    else {
      const due = minutesOf({ day: when.day, time: d.for });
      if (Math.abs(now - due) > MAR_WINDOW_MIN) out.push(`This is more than ${MAR_WINDOW_MIN} minutes from the scheduled time (${d.for}).`);
    }
  }
  if (row.kind === 'prn') {
    const given = shown(row.admin, nowMin()).filter(x => x.status === 'Given' && !(x.entryId && x.entryId === d.editId));
    const last = given[given.length - 1];
    if (last && minutesOf(last) + row.everyHours * 60 > now) out.push(`Too soon: the last dose was at ${fmtWhen(last, when.day)}; the next can be given from ${fmtWhen(atMinutes(minutesOf(last) + row.everyHours * 60), when.day)}.`);
    if (row.maxMgPerDay && row.mgPerDose) {
      const total = (given.filter(x => minutesOf(x) > now - 1440).length + 1) * row.mgPerDose;
      if (total > row.maxMgPerDay) out.push(`This dose brings the total to ${total} mg in 24 hours (maximum ${row.maxMgPerDay} mg).`);
    }
    const m = /Temperature above ([\d.]+)/.exec(d.reason || '');
    if (m && a.t != null && a.t <= Number(m[1])) out.push(`The order is for a temperature above ${m[1]}° C; the temperature is ${a.t}° C.`);
  }
  if (row.scale) {
    const g = latestGlucose(s, nowMin());
    if (!g || now - minutesOf(g) > 60) out.push('No point-of-care glucose charted in the last hour. Check it and chart it before giving a correction dose.');
    const exp = expectedUnits(row, a.glucose);
    if (exp != null && d.units != null && exp !== d.units) out.push(exp === 0 ? `No correction dose is ordered for a glucose of ${a.glucose} mmol/L.` : `The scale gives ${exp} units for a glucose of ${a.glucose} mmol/L; you entered ${d.units}.`);
  }
  return out;
}

function assessFields(row) {
  const f = [];
  (row.assess || []).forEach(k => {
    if (k === 'bp') f.push(`<div class="field"><span class="field-label">BP before giving <span class="ehr-subtle">(mm Hg)</span></span><div class="bp-pair"><input name="sbp" type="number" inputmode="numeric" aria-label="Systolic"><span>/</span><input name="dbp" type="number" inputmode="numeric" aria-label="Diastolic"></div></div>`);
    if (k === 't') f.push(num('t', 'Temperature', 'step="0.1"', '° C'));
    if (k === 'pain') f.push(num('pain', 'Pain', 'step="1" min="0" max="10"', '0–10'));
    if (k === 'glucose') f.push(num('glucose', 'Point-of-care glucose', 'step="0.1"', 'mmol/L'));
  });
  return f.length ? `<div class="form-grid">${f.join('')}</div>` : '';
}

function openMarDialog(rowId, editId) {
  const s = chartScenario();
  const row = marRowById(s, rowId);
  if (!row) return;
  const now = nowMin();
  const order = orderById(s, row.order);
  const st = marState(s, row, now);
  const editing = editId ? work.entries.find(e => e.id === editId) : null;
  const slot = editing ? (editing.data.for ? { day: editing.day, time: editing.data.for } : null) : marOpenSlot(s, row, now);
  const p = bannerAt(s, now);
  const allergies = (p.allergies || []).map(a => `${a.agent} (${a.reaction})`).join(', ') || 'No known allergies';
  const lab = row.showLab ? (s.labs || []).find(t => t.name === row.showLab) : null;
  const labLast = lab ? shown(lab.results, now).pop() : null;
  const g = row.scale ? latestGlucose(s, now) : null;
  const when = slot ? `Dose for ${slot.time}` : row.kind === 'prn' ? `As needed, every ${row.everyHours} hours` : 'No dose is due now';
  openDialog(`
    <div class="dialog-body">
      <h2 id="ehr-dialog-title">${editing ? 'Edit: ' : ''}${escapeHTML(row.name)} ${escapeHTML(row.dose)} ${escapeHTML(row.route)}</h2>
      <div class="order-box"><span class="field-label">Order</span><span>${escapeHTML(order ? order.text : '')}</span>
        <span><span class="status-chip ${st.cls}">${escapeHTML(st.label)}</span> <span class="ehr-subtle">${escapeHTML(when)}</span></span></div>
      ${labLast ? `<p class="ehr-subtle">Latest ${escapeHTML(lab.name.toLowerCase())}: ${escapeHTML(labLast.value)} (${escapeHTML(lab.range)}), ${escapeHTML(fmtWhen(labLast, nowDay()))}.</p>` : ''}
      ${g ? `<p class="ehr-subtle">Latest point-of-care glucose: ${g.value} mmol/L at ${escapeHTML(fmtWhen(g, nowDay()))}.</p>` : ''}
      <fieldset class="system"><legend>Action</legend><div class="chips">
        <label class="chip"><input type="radio" name="status" value="Given" checked><span>Give</span></label>
        <label class="chip"><input type="radio" name="status" value="Held"><span>Hold</span></label></div></fieldset>
      ${timeField()}
      <div data-status="Given">
        <fieldset class="system"><legend>Before you give it</legend>
          <label class="check"><input type="checkbox" name="r-id"> Client identified with two identifiers: ${escapeHTML(p.initials)} and MRN ${escapeHTML(p.mrn)} on the ID band</label>
          <label class="check"><input type="checkbox" name="r-allergy"> Allergies checked: ${escapeHTML(allergies)}</label>
          <label class="check"><input type="checkbox" name="r-order"> Order checked: drug, dose, route and time</label>
        </fieldset>
        ${assessFields(row)}
        <div class="form-grid">
          ${row.prnReasons ? `<label class="field"><span class="field-label">Given for</span><select name="reason"><option value="">Choose…</option>${row.prnReasons.map(r => `<option>${escapeHTML(r)}</option>`).join('')}</select></label>` : ''}
          ${row.scale ? num('units', 'Dose', 'step="1" min="0" max="50"', 'units, from the scale') : `<label class="field"><span class="field-label">Dose</span><input name="dose" value="${escapeHTML(row.dose)}" readonly></label>`}
          ${row.site === 'subcut' ? `<label class="field"><span class="field-label">Site</span><select name="site"><option value="">Choose…</option>${SUBCUT_SITES.map(x => `<option>${x}</option>`).join('')}</select></label>` : ''}
        </div>
      </div>
      <div data-status="Held" hidden>
        <div class="form-grid"><label class="field"><span class="field-label">Reason</span><select name="holdReason"><option value="">Choose…</option>${HOLD_REASONS.map(r => `<option>${r}</option>`).join('')}</select></label></div>
        <label class="check"><input type="checkbox" name="providerNotified"> Provider notified</label>
      </div>
      ${text('note', 'Note (optional)', 'autocomplete="off"')}
      <div class="alert-box" hidden><strong>Check before you give it</strong><ul></ul>
        ${area('override', 'To give it anyway, write why (or choose Hold)', 2)}</div>
      <p class="form-error" role="alert" hidden></p>
    </div>
    <div class="dialog-actions">
      ${editing ? '<button class="btn btn-quiet btn-danger" value="error" formnovalidate>Mark as entered in error</button><span class="dialog-spacer"></span>' : ''}
      <button class="btn btn-quiet" value="cancel" formnovalidate>Close</button>
      <button class="btn btn-primary" value="ok">Save to the MAR</button>
    </div>`, (form, action) => {
    if (action === 'error') { markEntryError(editId); toast('Entry marked as entered in error.'); renderChart(); return true; }
    return saveMarForm(form, row, slot, editId);
  }, { wide: true });
  const form = document.querySelector('#ehr-dialog form');
  const sync = () => {
    const v = form.querySelector('[name="status"]:checked').value;
    form.querySelectorAll('[data-status]').forEach(el => { el.hidden = el.dataset.status !== v; });
    form.querySelector('.alert-box').hidden = true;
  };
  form.addEventListener('change', e => { if (e.target.name === 'status') sync(); });
  if (editing) {
    const d = editing.data;
    form.querySelector(`[name="status"][value="${d.status}"]`).checked = true;
    form.elements.time.value = editing.time;
    form.querySelectorAll('[name^="r-"]').forEach(el => { el.checked = d.status === 'Given'; });
    const a = d.assess || {};
    ['sbp', 'dbp', 't', 'pain', 'glucose'].forEach(k => { if (form.elements[k] && a[k] != null) form.elements[k].value = a[k]; });
    if (form.elements.units && d.units != null) form.elements.units.value = d.units;
    if (form.elements.site && d.site) form.elements.site.value = d.site;
    if (d.status === 'Given' && form.elements.reason && d.reason) form.elements.reason.value = d.reason;
    if (d.status === 'Held') { form.elements.holdReason.value = d.reason || ''; form.elements.providerNotified.checked = !!d.providerNotified; }
    form.elements.note.value = d.note || '';
  } else if (st.label === 'On hold') {
    form.querySelector('[name="status"][value="Held"]').checked = true;
    form.elements.holdReason.value = 'Order on hold';
  }
  sync();
}

function saveMarForm(form, row, slot, editId) {
  const s = chartScenario();
  const f = new FormData(form);
  const errors = [];
  const t = readTime(form);
  if (t.error) errors.push(t.error);
  const status = f.get('status') === 'Held' ? 'Held' : 'Given';
  const numOf = (name, label, min, max, int) => {
    const raw = String(f.get(name) || '').trim();
    if (!raw) { errors.push(`${label}: enter a value.`); return null; }
    const v = Number(raw);
    if (!Number.isFinite(v) || v < min || v > max || (int && !Number.isInteger(v))) { errors.push(`${label}: enter ${int ? 'a whole number' : 'a number'} from ${min} to ${max}.`); return null; }
    return v;
  };
  const d = { row: row.id, status, for: slot ? slot.time : '', note: String(f.get('note') || '').trim() };
  if (status === 'Held') {
    d.reason = String(f.get('holdReason') || '');
    d.providerNotified = f.get('providerNotified') != null;
    if (!d.reason) errors.push('Choose why the dose is held.');
  } else {
    if (!f.get('r-id') || !f.get('r-allergy') || !f.get('r-order')) errors.push('Tick the three checks before you give it.');
    const a = {};
    (row.assess || []).forEach(k => {
      if (k === 'bp') { a.sbp = numOf('sbp', 'Systolic pressure', 40, 280, true); a.dbp = numOf('dbp', 'Diastolic pressure', 20, 180, true); }
      if (k === 't') a.t = numOf('t', 'Temperature', 30, 43.5);
      if (k === 'pain') a.pain = numOf('pain', 'Pain', 0, 10, true);
      if (k === 'glucose') a.glucose = numOf('glucose', 'Glucose', 0.5, 40);
    });
    d.assess = a;
    if (row.prnReasons) { d.reason = String(f.get('reason') || ''); if (!d.reason) errors.push('Choose what the dose is given for.'); }
    if (row.scale) { d.units = numOf('units', 'Dose', 0, 50, true); d.dose = d.units == null ? '' : `${d.units} units`; } else d.dose = row.dose;
    if (row.site === 'subcut') { d.site = String(f.get('site') || ''); if (!d.site) errors.push('Choose the injection site.'); }
  }
  const box = form.querySelector('.form-error');
  if (errors.length) { box.innerHTML = errors.map(escapeHTML).join('<br>'); box.hidden = false; return false; }
  box.hidden = true;
  if (status === 'Given') {
    const alerts = marAlerts(s, row, { ...d, editId }, t.when);
    const override = String(f.get('override') || '').trim();
    const alertBox = form.querySelector('.alert-box');
    if (alerts.length && !override) {
      alertBox.querySelector('ul').innerHTML = alerts.map(x => `<li>${escapeHTML(x)}</li>`).join('');
      alertBox.hidden = false;
      alertBox.scrollIntoView({ block: 'nearest' });
      form.querySelector('button[value="ok"]').textContent = 'Give anyway';
      return false;
    }
    d.alerts = alerts;
    d.override = alerts.length ? override : '';
  }
  saveEntry('mar', d, t.when, editId);
  toast(`${row.name}: ${status === 'Given' ? 'given' : 'held'} at ${t.when.time}.`);
  renderChart();
  return true;
}
