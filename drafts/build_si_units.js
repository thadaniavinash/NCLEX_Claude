// SI units only (user decision, 25 Dec 2026): no °F, no imperial lengths, no conventional laboratory units; weight and height may
// give pounds or feet/inches in brackets after kg or cm. Writes drafts/si_units_patch.json (workflow `patch`).
const fs = require('fs');
const path = require('path');
global.window = {};
require('../cases-data.js');

const D = String.raw`(?:°|&deg;)\s?`;
const N = String.raw`\d[\d,]*(?:\.\d+)?(?:\s?(?:[-–]|&ndash;|to)\s?\d+(?:\.\d+)?)?`;
const re = s => new RegExp(s, 'g');
const RULES = [
  [re(`(${N}\\s?${D}C)\\s*[(\\[]${N}\\s?${D}F[)\\]]`), '$1'],               // 38.4° C (101.1° F)
  [re(`${N}\\s?${D}F\\s*[(\\[](${N}\\s?${D}C)[)\\]]`), '$1'],               // 101.1° F (38.4° C)
  [re(`(${N})(\\s?|-)(?:lbs?|pounds?) ([(\\[])(${N})(\\s?|-)kg([)\\]])`), '$4$5kg $3$1$2lb$6'],
  [/9 to 10 in \(22\.5 to 25 cm\)/g, '22.5 to 25 cm'],
  [/4 to 6 in \(10 to 15 cm\)/g, '10 to 15 cm'],
  [/175\.3 cm \(69 in\)/g, '175.3 cm (5 ft 9 in)'],
  [/(\d+(?:\.\d+)?) in \((\d+(?:\.\d+)?) cm\)/g, '$2 cm'],
  [/(\d+(?:\.\d+)?) cm \(\d+(?:\.\d+)? in\)/g, '$1 cm']
];
// Single places: [item id ending, text, replacement]
const PLACES = [
  ['1786030000001', 'a fever of 101.1° F and', 'a fever of 38.4° C and'],
  ['1790776800013', 'an 8-lb (3.6-kg)', 'a 3.6-kg (8-lb)'],
  ['1790300000001', '99.7° F (Option', '37.6° C (Option'],
  ['1782370000002', `6'5" tall`, `196 cm (6'5") tall`],
  ['1782370000002', `6'6" (198 cm) tall`, `198 cm (6'6") tall`],
  ['1782370000003', '10 weeks, 10 lbs, Hb', '10 weeks, 4.5 kg (10 lb), Hb'],
  ['1782370000003', '10 pounds weight', '4.5 kg (10 lb) weight'],
  ['1782370000003', 'WBC < 10,000)', 'WBC < 10 × 10⁹/L)'],
  ['1782360000003', '8,400 /mm3', '8.4 × 10⁹/L'],
  ['cardio-case-1', '0.5 lbs overnight', '0.2 kg (0.5 lb) overnight'],
  ['cardio-case-1', 'Gaining 0.5 lb overnight', 'Gaining 0.2 kg (0.5 lb) overnight'],
  ['cardio-case-1', '2-3 lbs in 24 hours or 5 lbs in a week', '1–1.5 kg (2–3 lb) in 24 hours or 2.3 kg (5 lb) in a week'],
  ['1790300000010', '3 miles (4.8 km)', '5 km'],
  ['1790776800019', '2.5-mile', '4-km'],
  ['1790776801191', '2.5-mile', '4-km'],
  ['1790300000037', 'not 9 to 10 in away', 'not 22.5 to 25 cm away'],
  ['1782380000002', '185 ng/mL', '185 µg/L'],
  ['1783030000001', '42 mcg/g stool', '42 µg/g stool'],
  ['1782380000005', '242 mOsm/kg', '242 mmol/kg'],
  ['1783040000001', '245 mOsm/kg', '245 mmol/kg'],
  ['1783040000001', '275 mOsm/kg', '275 mmol/kg'],
  ['1782350000002', '112 IU/mL', '112 kIU/L'],
  ['1782350000002', '14 IU/mL', '14 kIU/L'],
  ['1782390000003', '142 IU/mL', '142 kIU/L'],
  ['1782390000003', '25 IU/mL', '25 kIU/L'],
  ['1782400000001', '20 U/mL', '20 kU/L'],
  ['1782400000001', '210 U/mL', '210 kU/L'],
  ['1790776800011', '(&lt; 100 cells/&micro;L)', ''],
  ['1790776800011', '(483 cells/&micro;L)', ''],
  ['1780591712513', '38 - 50%', '0.38–0.50 L/L'],
  ['1780591712513', '>48%<', '>0.48 L/L<'],
  ['1782390000004', 'elevated to 54%', 'elevated to 0.54 L/L'],
  ['1782390000004', 'Hct > 50%', 'Hct > 0.50 L/L'],
  ['1782390000004', '54% (Hemoconcentration)', '0.54 L/L (Hemoconcentration)'],
  ['1782390000004', '42 – 52%', '0.42–0.52 L/L'],
  ['1782390000004', 'hematocrit stabilized at 48%', 'hematocrit stabilized at 0.48 L/L'],
  ['1782390000004', 'rising above 65%', 'rising above 0.65 L/L'],
  ['1782390000004', 'hematocrit 36%', 'hematocrit 0.36 L/L'],
  ['1782390000006', '0.53 L/L (53%)', '0.53 L/L'],
  ['1782390000006', 'Hematocrit 53%:', 'Hematocrit 0.53 L/L:'],
  ['1783070000009', '42%–52% (0.42–0.52)', '0.42–0.52 L/L'],
  ['1783070000009', '42% (0.42)', '0.42 L/L'],
  ['1783070000009', '40% (0.40)', '0.40 L/L']
];
const used = new Set();

function convert(id, text) {
  let t = text;
  PLACES.forEach((p, i) => { if (id.endsWith(p[0]) && t.includes(p[1])) { t = t.split(p[1]).join(p[2]); used.add(i); } });
  RULES.forEach(([r, to]) => { t = t.replace(r, to); });
  return t.replace(/ (?=<\/td>)/g, m => (text.includes(' </td>') ? m : ''));
}

const NOTE = 'Units: SI only (your rule of 25 December 2026). °F, imperial lengths and conventional laboratory units were removed or converted; weight and height keep pounds or feet/inches in brackets.';
const flaggedAt = '2026-12-25T21:00:00.000Z';
const patch = [], shown = new Map();
[['cases', window.NCLEX_CASES], ['standalone', window.NCLEX_STANDALONE]].forEach(([row, items]) => items.forEach(item => {
  const n = patch.length;
  const walk = (o, p) => {
    if (typeof o === 'string') {
      if (o.startsWith('data:')) return;
      const after = convert(item.id, o);
      if (after === o) return;
      patch.push({ row, id: item.id, path: p, before: o, after });
      // the changed stretch, for reading
      const a = o.split(/(?<=[ >])/), b = after.split(/(?<=[ >])/);
      let i = 0, j = 0;
      while (a[i] === b[i]) i++;
      while (j < Math.min(a.length, b.length) - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++;
      const key = `${item.id.slice(-13)} ${a.slice(Math.max(0, i - 2), a.length - j + 1).join('')}  =>  ${b.slice(Math.max(0, i - 2), b.length - j + 1).join('')}`.replace(/<[^>]*>/g, '|');
      shown.set(key, (shown.get(key) || 0) + 1);
    } else if (o && typeof o === 'object') Object.keys(o).forEach(k => { if (k !== 'authorReview' && k !== 'id') walk(o[k], p.concat(Array.isArray(o) ? Number(k) : k)); });
  };
  walk(item, []);
  if (patch.length === n) return;
  const old = item.authorReview;
  const entry = { row, id: item.id, path: ['authorReview'], after: { note: old && old.note ? `${old.note}\n\n${NOTE}` : NOTE, flaggedAt } };
  entry.before = old || null; // the patch tool reads a missing field as null
  patch.push(entry);
}));
PLACES.forEach((p, i) => { if (!used.has(i)) console.log('not used:', p.join(' | ')); });
fs.writeFileSync(path.join(__dirname, 'si_units_patch.json'), JSON.stringify(patch, null, 1) + '\n');
console.log(`${patch.length} fields in ${new Set(patch.map(p => p.id)).size} items`);
if (process.argv.includes('--show')) shown.forEach((c, k) => console.log(c, k.slice(0, 420)));
