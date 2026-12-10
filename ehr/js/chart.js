/* The chart's rules: which entries the chart shows at the current chart time, and everything the app
   works out (mean arterial pressure, abnormal flags, order and MAR status, intake and output, risk
   totals). No rendering here; views.js draws what these return.

   Chart time: every entry carries { day, time: "HHMM" }. An entry is in the chart once the shift
   clock's time point has reached it, so the chart only ever grows (statuses can change). */

function minutesOf(e) {
  const t = String(e.time).padStart(4, '0');
  return e.day * 1440 + parseInt(t.slice(0, 2), 10) * 60 + parseInt(t.slice(2), 10);
}

function atMinutes(m) {
  const day = Math.floor(m / 1440);
  const rest = m - day * 1440;
  return { day, time: String(Math.floor(rest / 60)).padStart(2, '0') + String(rest % 60).padStart(2, '0') };
}

function fmtWhen(e, nowDay) {
  if (!e) return '';
  return nowDay && e.day === nowDay ? e.time : `Day ${e.day} ${e.time}`;
}

function byTime(a, b) { return minutesOf(a) - minutesOf(b); }

function shown(list, now) {
  return (list || []).filter(e => minutesOf(e) <= now).sort(byTime);
}

// The chart time of the current time point, in minutes.
function nowMinutes(scenario, tpIndex) {
  return minutesOf(scenario.timePoints[tpIndex]);
}

// The minute after which entries count as new at this time point.
function previousMinutes(scenario, tpIndex) {
  if (tpIndex > 0) return minutesOf(scenario.timePoints[tpIndex - 1]);
  return minutesOf({ day: scenario.shift.day, time: scenario.shift.start }) - 1;
}

/* ---------- Banner ---------- */
function bannerAt(scenario, now) {
  const p = Object.assign({}, scenario.patient);
  shown(scenario.bannerChanges, now).forEach(c => { p[c.field] = c.value; });
  const w = shown(scenario.weights, now);
  if (w.length) p.weightKg = w[w.length - 1].kg;
  return p;
}

function weightAt(scenario, now) {
  return bannerAt(scenario, now).weightKg || scenario.patient.weightKg;
}

/* ---------- Vital signs ---------- */
function mapOf(v) {
  return v.sbp && v.dbp ? Math.round((v.sbp + 2 * v.dbp) / 3) : null;
}

// Adult ranges used for the red flags (teaching defaults; SpO₂ follows this unit's 92% target).
const VITAL_FLAGS = {
  t: v => v >= 38.0 || v < 36.0,
  p: v => v > 100 || v < 60,
  rr: v => v > 20 || v < 12,
  sbp: v => v < 90 || v >= 140,
  dbp: v => v < 60 || v >= 90,
  map: v => v < 65,
  spo2: v => v < 92
};

// Newborn ranges (axillary temperature), used when the scenario's patient has "newborn: true".
const NEWBORN_VITAL_FLAGS = {
  t: v => v >= 37.5 || v < 36.5,
  p: v => v > 160 || v < 100,
  rr: v => v > 60 || v < 30,
  spo2: v => v < 95
};

function vitalFlag(key, value) {
  const s = typeof clock !== 'undefined' && clock.scenario;
  const flags = s && s.patient && s.patient.newborn ? NEWBORN_VITAL_FLAGS : VITAL_FLAGS;
  return value != null && flags[key] ? flags[key](value) : false;
}

function latestVital(scenario, now, key) {
  const rows = shown(scenario.vitals, now).filter(v => v[key] != null || (key === 'bp' && v.sbp));
  return rows.length ? rows[rows.length - 1] : null;
}

/* ---------- Orders ---------- */
function orderStatus(order, now) {
  const changes = shown(order.changes, now);
  if (!changes.length) return { status: 'Active', cls: 'status-active' };
  const c = changes[changes.length - 1];
  const cls = { 'On hold': 'status-hold', 'Discontinued': 'status-stop', 'Completed': 'status-done', 'Changed': 'status-stop', 'Resulted': 'status-done' }[c.status] || 'status-active';
  return { status: c.status, note: c.note, at: c, cls };
}

/* ---------- MAR ---------- */
const MAR_WINDOW_MIN = 60;

// The scheduled dose a "Give" at this chart time is for (the earliest open one in its window), or null.
function marOpenSlot(scenario, row, now) {
  if (row.kind !== 'scheduled') return null;
  const order = orderById(scenario, row.order);
  const orderMin = order ? minutesOf(order) : -Infinity;
  const admins = shown(row.admin, now);
  const day = atMinutes(now).day;
  const slots = [];
  for (let d = day - 1; d <= day + 1; d++) (row.times || []).forEach(t => slots.push(minutesOf({ day: d, time: t })));
  slots.sort((a, b) => a - b);
  const open = slots.filter(m => m - MAR_WINDOW_MIN <= now && m >= orderMin && !admins.some(a => a.for && minutesOf({ day: a.day, time: a.for }) === m));
  return open.length ? atMinutes(open[0]) : null;
}
function orderById(scenario, id) {
  return scenario.orders.find(o => o.id === id);
}

// What the MAR row says now: { label, cls, last, next }.
function marState(scenario, row, now) {
  const order = orderById(scenario, row.order);
  const nowDay = atMinutes(now).day;
  const admins = shown(row.admin, now);
  const last = admins.length ? admins[admins.length - 1] : null;
  const st = order ? orderStatus(order, now) : { status: 'Active' };
  if (st.status === 'On hold') return { label: 'On hold', cls: 'status-hold', last, detail: st.note };
  if (st.status === 'Discontinued') return { label: 'Discontinued', cls: 'status-stop', last };

  if (row.kind === 'once') {
    if (!last) return { label: 'Due now (STAT)', cls: 'status-new', last };
    if (last.status === 'Completed') return { label: `Completed ${fmtWhen(last, nowDay)}`, cls: 'status-done', last };
    if (last.status === 'Given' || last.status === 'Held') return { label: `${last.status} ${fmtWhen(last, nowDay)}`, cls: last.status === 'Given' ? 'status-done' : 'status-hold', last };
    const end = atMinutes(minutesOf(last) + 60);
    return { label: `Running · ends ${fmtWhen(end, nowDay)}`, cls: 'status-active', last };
  }
  if (row.kind === 'continuous') {
    const rates = shown(row.rates, now);
    const rate = rates.length ? rates[rates.length - 1].rate : null;
    return { label: rate ? `Running at ${rate} mL/h` : 'Not started', cls: rate ? 'status-active' : 'status-due', last };
  }
  if (row.kind === 'prn') {
    const given = admins.filter(a => a.status === 'Given');
    const lastGiven = given.length ? given[given.length - 1] : null;
    const inDay = given.filter(a => minutesOf(a) > now - 1440).length;
    const total = row.mgPerDose ? `${inDay * row.mgPerDose} mg in the last 24 h` : '';
    if (!lastGiven) return { label: 'Available as needed', cls: 'status-active', last, detail: total };
    const nextOk = minutesOf(lastGiven) + row.everyHours * 60;
    if (nextOk <= now) return { label: 'Available as needed', cls: 'status-active', last: lastGiven, detail: total };
    return { label: `Not before ${fmtWhen(atMinutes(nextOk), nowDay)}`, cls: 'status-hold', last: lastGiven, detail: total };
  }
  // Scheduled: the latest scheduled time at or before now that came after the order was written.
  const orderMin = order ? minutesOf(order) : -Infinity;
  const slots = [];
  for (let d = nowDay - 2; d <= nowDay + 1; d++) (row.times || []).forEach(t => slots.push(minutesOf({ day: d, time: t })));
  slots.sort((a, b) => a - b);
  const givenFor = m => admins.some(a => a.for && minutesOf({ day: a.day, time: a.for }) === m);
  // A dose can be given from 60 minutes before to 60 minutes after its time (MAR_WINDOW_MIN).
  const pending = slots.filter(m => m - MAR_WINDOW_MIN <= now && m >= orderMin && !givenFor(m));
  if (pending.length) {
    const due = pending[0];
    const late = now - due > MAR_WINDOW_MIN;
    return { label: `${late ? 'Overdue' : 'Due'} ${fmtWhen(atMinutes(due), nowDay)}`, cls: late ? 'status-new' : 'status-due', last };
  }
  const next = slots.find(m => m > now && !givenFor(m));
  return { label: next != null ? `Next ${fmtWhen(atMinutes(next), nowDay)}` : 'No more doses', cls: '', last };
}

/* ---------- Intake and output ---------- */
// mL infused between two chart minutes, from the rate changes (rate 0 stops it).
function infusedBetween(infusion, from, to) {
  const rates = (infusion.rates || []).slice().sort(byTime);
  let total = 0;
  rates.forEach((r, i) => {
    const start = Math.max(minutesOf(r), from);
    const end = Math.min(i + 1 < rates.length ? minutesOf(rates[i + 1]) : Infinity, to);
    if (end > start && r.rate) total += r.rate * (end - start) / 60;
  });
  return Math.round(total);
}

function ioPeriod(scenario, from, to) {
  const entries = (scenario.io || []).filter(e => minutesOf(e) > from && minutesOf(e) <= to).sort(byTime);
  const iv = (scenario.infusions || []).map(inf => ({ name: inf.name, amount: infusedBetween(inf, from, to) })).filter(x => x.amount > 0);
  const sum = (kind, route) => entries.filter(e => e.kind === kind && (!route || e.route === route)).reduce((s, e) => s + e.amount, 0);
  const intake = sum('intake') + iv.reduce((s, x) => s + x.amount, 0);
  const output = sum('output');
  const urine = sum('output', 'Urine');
  const hours = (to - from) / 60;
  return { entries, iv, intake, output, urine, balance: intake - output, hours };
}

function shiftStartMinutes(scenario) {
  return minutesOf({ day: scenario.shift.day, time: scenario.shift.start });
}

/* ---------- Results ---------- */
function labRows(scenario, now) {
  return (scenario.labs || []).map(t => ({ ...t, shownResults: shown(t.results, now) })).filter(t => t.shownResults.length);
}

function labColumns(scenario, now) {
  const keys = new Map();
  (scenario.labs || []).forEach(t => shown(t.results, now).forEach(r => keys.set(minutesOf(r), { day: r.day, time: r.time })));
  return [...keys.entries()].sort((a, b) => a[0] - b[0]).map(([, v]) => v);
}

function microShown(scenario, now) {
  return (scenario.micro || []).filter(m => minutesOf(m.collected) <= now)
    .map(m => ({ ...m, shownResults: shown(m.results, now) }));
}

/* ---------- Risk scores ---------- */
function riskTotal(score) {
  const total = score.items.reduce((s, it) => s + it[2], 0);
  const band = (score.bands || []).find(b => total >= b[0] && total <= b[1]);
  return { total, band: band ? band[2] : '' };
}

/* ---------- What is new at this time point ---------- */
// One list for the Summary and the menu's badges: [{ section, text, when }].
function newSince(scenario, from, to) {
  // The student's own entries are not news to the student.
  const inWindow = e => !e.mine && minutesOf(e) > from && minutesOf(e) <= to;
  const out = [];
  const add = (section, text, e) => out.push({ section, text, when: e });
  (scenario.bedside || []).filter(inWindow).forEach(e => add('bedside', 'Bedside findings', e));
  (scenario.providerNotes || []).filter(inWindow).forEach(e => add('provider', `${e.type} (${e.author})`, e));
  (scenario.orders || []).filter(inWindow).forEach(e => add('orders', `New order: ${e.text}`, e));
  (scenario.orders || []).forEach(o => (o.changes || []).filter(inWindow).forEach(c => add('orders', `Order ${c.status.toLowerCase()}: ${o.text}`, c)));
  (scenario.labs || []).forEach(t => t.results.filter(inWindow).forEach(r => add('data', `${t.name} ${r.value}${r.flag ? ` (${r.flag === 'H' ? 'high' : 'low'})` : ''}`, r)));
  (scenario.micro || []).forEach(m => m.results.filter(inWindow).forEach(r => add('data', `${m.title}: ${r.text}`, r)));
  (scenario.imaging || []).filter(inWindow).forEach(e => add('data', e.title, e));
  (scenario.nursingNotes || []).filter(inWindow).forEach(e => add('nursing', `Nursing note${e.title ? `: ${e.title}` : ''} (${e.by})`, e));
  (scenario.vitals || []).filter(inWindow).forEach(e => add('vitals', 'Vital signs', e));
  (scenario.mar || []).forEach(m => (m.admin || []).filter(inWindow).forEach(a => add('mar', `${m.name}: ${a.status.toLowerCase()}`, a)));
  (scenario.carePlans || []).filter(inWindow).forEach(e => add('careplan', `Care plan: ${e.problem} (${e.by})`, e));
  (scenario.carePlanEvaluations || []).filter(inWindow).forEach(e => add('careplan', `Care plan evaluated: ${e.status.toLowerCase()} (${e.by})`, e));
  (scenario.interprofessional || []).filter(inWindow).forEach(e => add('careplan', `Interprofessional plan: ${e.discipline}`, e));
  (scenario.teaching || []).filter(inWindow).forEach(e => add('teaching', `Teaching: ${e.topic} (${e.by})`, e));
  (scenario.handoffs || []).filter(inWindow).forEach(e => add('handoff', `Hand-off report (${e.by})`, e));
  (scenario.bannerChanges || []).filter(inWindow).forEach(c => add('summary', `${c.field === 'isolation' ? 'Isolation' : c.field}: ${c.value}`, c));
  return out.sort((a, b) => byTime(a.when, b.when));
}
