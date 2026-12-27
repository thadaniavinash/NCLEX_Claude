/* Newborn care record (Stage 8, hemolytic disease of the newborn). A kind of student entry built on the charting
   forms (FORM_EXT in charting.js), like the transfusion record. Scenario list "newbornCare"; entries in it with
   "task" are the answer key. A scenario whose patient has "newborn: true" also gets newborn vital sign flags, a
   vital signs form without blood pressure and pain, and the weight in grams in the banner.

   An entry: { weight (g) or null, feedMethod, feedMinutes, feedMl, feeding: [...], voids, stools (counts since the
   last record), stoolColour, jaundice (how far it reaches, head to toe), findings: [...], photo: [phototherapy
   checks], comment }.
   Key entries' "scoring" (optional): { expect: { Feeding: [...], Findings: [...], Phototherapy: [...] },
   avoid: {...} } ("A|B" = either), plus exact checks of the weight, voids, stools and jaundice when the key has them.
   Shown on the Intake and output page; scored under Assessment and charting (scoring.js). */

const NEWBORN_FEED_METHODS = ['Breastfeeding', 'Breastfeeding plus a supplement', 'Expressed breast milk by bottle', 'Formula by bottle', 'No feed since the last record'];
const NEWBORN_FEEDING = ['Good latch', 'Audible swallowing', 'Drowsy, difficult to wake for feeds', 'Weak suck', 'Fed for less than 10 minutes', 'Spit-up'];
const NEWBORN_STOOLS = ['Meconium (black, sticky)', 'Transitional (green-brown)', 'Yellow, seedy'];
const NEWBORN_JAUNDICE = ['None', 'Face and head', 'Chest and upper abdomen', 'Lower abdomen and thighs', 'Arms and lower legs', 'Palms and soles'];
const NEWBORN_FINDINGS = [
  'Alert when awake', 'Drowsy, rouses for care', 'Lethargic, difficult to rouse', 'Irritable', 'High-pitched cry', 'Hypertonia or arching (opisthotonos)',
  'Hypotonia (poor muscle tone)', 'Normal tone', 'Fontanelle flat and soft', 'Fontanelle sunken', 'Mucous membranes moist', 'Mucous membranes dry',
  'Skin intact', 'Rash or skin breakdown'
];
const NEWBORN_PHOTO = [
  'Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only', 'Lights at the set distance', 'Light pad under the newborn',
  'Position changed', 'No lotion or oil on the skin', 'Lights and eye shields off only for feeds'
];

Object.assign(CHART_TYPES, {
  newborn: { label: 'Newborn care', section: 'tracking',
    intro: 'Record the newborn’s feeding, diapers, weight, how far the jaundice reaches, the findings and the phototherapy checks since the last record.' }
});

const isNewborn = () => !!(typeof clock !== 'undefined' && clock.scenario && clock.scenario.patient && clock.scenario.patient.newborn);

function newbornLines(o) {
  const list = v => (Array.isArray(v) ? v.join(', ') : v || '');
  const feed = [o.feedMethod, o.feedMinutes != null && `${o.feedMinutes} min`, o.feedMl != null && `${o.feedMl} mL`].filter(Boolean).join(', ');
  return [['Weight', o.weight != null ? `${o.weight} g` : ''], ['Feeding', feed], ['How the feed went', list(o.feeding)],
    ['Diapers', [o.voids != null && `${o.voids} wet`, o.stools != null && `${o.stools} stool${o.stools === 1 ? '' : 's'}`].filter(Boolean).join(', ')],
    ['Stool', o.stoolColour || ''], ['Jaundice to', o.jaundice || ''], ['Findings', list(o.findings)], ['Phototherapy', list(o.photo)],
    ['Comment', o.comment || '']].filter(([, v]) => v);
}

Object.assign(FORM_EXT, {
  newborn: {
    section: 'newbornCare',
    form() {
      const sel = (name, label, opts) => `<label class="field"><span class="field-label">${label}</span><select name="${name}"><option value="">Choose…</option>${opts.map(o => `<option>${o}</option>`).join('')}</select></label>`;
      return `<div class="form-grid">
          ${num('weight', 'Weight (if weighed)', 'step="1" min="500" max="6000"', 'g')}
          ${sel('feedMethod', 'Feeding since the last record', NEWBORN_FEED_METHODS)}
          ${num('feedMinutes', 'Breastfeeding time', 'step="1" min="0" max="90"', 'min')}
          ${num('feedMl', 'Volume by bottle or syringe', 'step="1" min="0" max="200"', 'mL')}</div>
        <fieldset class="system"><legend>How the feed went</legend>${chips('feeding', NEWBORN_FEEDING)}</fieldset>
        <div class="form-grid">
          ${num('voids', 'Wet diapers since the last record', 'step="1" min="0" max="20"', '')}
          ${num('stools', 'Stools since the last record', 'step="1" min="0" max="20"', '')}
          ${sel('stoolColour', 'Stool', NEWBORN_STOOLS)}
          ${sel('jaundice', 'Jaundice reaches (head to toe)', NEWBORN_JAUNDICE)}</div>
        <fieldset class="system"><legend>Findings</legend>${chips('findings', NEWBORN_FINDINGS)}</fieldset>
        <fieldset class="system"><legend>Phototherapy checks</legend>${chips('photo', NEWBORN_PHOTO)}</fieldset>
        ${text('comment', 'Details (optional)', 'autocomplete="off"')}`;
    },
    read(f, errors) {
      const n = k => { const v = String(f.get(k) || '').trim(); return v === '' ? null : Number(v); };
      const d = { weight: n('weight'), feedMethod: String(f.get('feedMethod') || ''), feedMinutes: n('feedMinutes'), feedMl: n('feedMl'),
        feeding: f.getAll('feeding').map(String), voids: n('voids'), stools: n('stools'), stoolColour: String(f.get('stoolColour') || ''),
        jaundice: String(f.get('jaundice') || ''), findings: f.getAll('findings').map(String), photo: f.getAll('photo').map(String),
        comment: String(f.get('comment') || '').trim() };
      if (d.weight != null && (d.weight < 500 || d.weight > 6000)) errors.push('Write the weight in grams, for example 3180.');
      if (!d.feedMethod && d.voids == null && d.stools == null && !d.jaundice && !d.findings.length && !d.photo.length && d.weight == null) errors.push('Record at least one finding.');
      return d;
    },
    fill(form, d, set, check) {
      ['weight', 'feedMethod', 'feedMinutes', 'feedMl', 'voids', 'stools', 'stoolColour', 'jaundice', 'comment'].forEach(k => set(k, d[k]));
      ['feeding', 'findings', 'photo'].forEach(k => check(k, d[k] || []));
    },
    add(s, e, base) { (s.newbornCare = s.newbornCare || []).push({ ...base, ...e.data }); },
    summary: d => [d.feedMethod, d.voids != null && `${d.voids} wet`, d.jaundice && `jaundice to ${d.jaundice.toLowerCase()}`].filter(Boolean).join(' · ') || 'Newborn care'
  }
});

// The newborn care card on the Intake and output page.
function newbornCard() {
  const s = chartScenario();
  const list = shown(s.newbornCare, nowMin()).reverse();
  const nowDay = s.timePoints[clock.tp].day;
  return `<section class="card"><div class="card-head"><h2>Newborn care</h2>${chartButton('newborn', 'Newborn care', true)}</div>
    ${list.length ? list.map(t => `<div class="tx-record"><div class="tx-head"><strong>${escapeHTML(fmtWhen(t, nowDay))}</strong><span class="range">${byHTML(t)}</span></div>
      <dl class="cp-fields">${newbornLines(t).map(([k, v]) => `<dt>${escapeHTML(k)}</dt><dd>${escapeHTML(v)}</dd>`).join('')}</dl></div>`).join('')
      : emptyNote('Nothing recorded yet.')}</section>`;
}
