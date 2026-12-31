/* What students can see, and the codes that open things: shared by every site of the platform.

   One file, loaded by five pages, so the rules never drift apart:
     the student landing page and the code-only page   thadaniavinash.github.io (its own repository)
     the NCLEX practice site and the authoring studio  NCLEX_Claude/
     the simulated EHR                                 NCLEX_Claude/ehr/
     the A&P virtual labs and LabRef                   anatomy-physiology-virtual-labs/
   (the other repositories load it as /NCLEX_Claude/js/platform.js).

   Settings: one public row, table site_settings, key "platform" (supabase/005_site_settings.sql), written
   only by the signed-in author in the studio (js/student-access.js):
     { apps: [{ id, on }, ...]            the order students see; the first one that is on opens first
       labs: { "<lab id>": { hidden, title, description } }
       ehrHidden: ["<scenario id>", ...]  built-in EHR scenario files not listed (studio scenarios have
                                          their own "published" column) }
   Hiding is not locking: codes and links open everything, and all content is public.

   load() -> { status, settings }
     saved        the author's settings
     defaults     nothing saved yet: everything stays as it was before the switches existed
     unreachable  the database can't be reached: students get the code box only

   Codes: a letter, a hyphen and five characters worked out from the item's id (js/short-codes.js)
     C- case study   Q- stand-alone question   S- question set   L- virtual lab   E- EHR scenario   V- lab value
   A class code of the EHR has six characters and never starts with one of those letters. */

window.Platform = (function () {
  const PUBLIC_HOME = 'https://thadaniavinash.github.io/';
  // Beside the other sites (GitHub Pages, or a local copy with the same folders): that place. Otherwise
  // (the studio on a local server) the published site.
  const src = (document.currentScript && document.currentScript.src) || '';
  const at = src.indexOf('/NCLEX_Claude/js/platform.js');
  const HOME = at > 0 ? src.slice(0, at + 1) : PUBLIC_HOME;
  const NCLEX = HOME + 'NCLEX_Claude/';
  const EHR = NCLEX + 'ehr/';
  const LABS_SITE = HOME + 'anatomy-physiology-virtual-labs/';
  const VALUES = LABS_SITE + 'lab-values/';

  const DB_URL = 'https://wgnrcopjkylviiyllsgz.supabase.co';
  const DB_KEY = 'sb_publishable_yHZHAVA7OjJajQJfJ8zFAw_q2ld1l6M'; // the public key
  const TIMEOUT_MS = 6000;

  const APPS = [
    { id: 'nclex', name: 'NCLEX prep' },
    { id: 'labs', name: 'Virtual labs' },
    { id: 'ehr', name: 'Simulated EHR' },
    { id: 'values', name: 'Lab values' }
  ];
  // Until the author saves a choice, the landing page lists what the old home page did.
  const DEFAULT_ON = { nclex: false, labs: true, ehr: false, values: true };

  function plainObject(v) { return v && typeof v === 'object' && !Array.isArray(v) ? v : {}; }

  // Any stored value -> complete, safe settings (unknown apps dropped, new apps added switched off).
  function normalise(raw) {
    const r = plainObject(raw);
    const apps = [];
    (Array.isArray(r.apps) ? r.apps : []).forEach(a => {
      if (a && APPS.some(x => x.id === a.id) && !apps.some(x => x.id === a.id)) apps.push({ id: a.id, on: a.on === true });
    });
    const fresh = !Array.isArray(r.apps);
    APPS.forEach(a => { if (!apps.some(x => x.id === a.id)) apps.push({ id: a.id, on: fresh && DEFAULT_ON[a.id] }); });
    const labs = {};
    Object.entries(plainObject(r.labs)).forEach(([id, v]) => {
      const o = plainObject(v);
      labs[id] = { hidden: o.hidden === true };
      ['title', 'description'].forEach(k => { if (typeof o[k] === 'string' && o[k].trim()) labs[id][k] = o[k].trim(); });
    });
    // appsChosen: the author has used a switch (until then no start page closes, whatever else is saved).
    return { apps, appsChosen: !fresh, labs, ehrHidden: (Array.isArray(r.ehrHidden) ? r.ehrHidden : []).filter(x => typeof x === 'string') };
  }

  function fetchWithTimeout(url, options) {
    const ctrl = typeof AbortController === 'function' ? new AbortController() : null;
    const timer = ctrl ? setTimeout(() => ctrl.abort(), TIMEOUT_MS) : null;
    return fetch(url, Object.assign({}, options, ctrl ? { signal: ctrl.signal } : {}))
      .finally(() => { if (timer) clearTimeout(timer); });
  }

  async function load() {
    try {
      const res = await fetchWithTimeout(`${DB_URL}/rest/v1/site_settings?key=eq.platform&select=value,rev`, {
        headers: { apikey: DB_KEY, Authorization: `Bearer ${DB_KEY}` }, cache: 'no-store'
      });
      if (res.status === 404) return { status: 'defaults', settings: normalise(null) }; // table not created yet
      if (!res.ok) return { status: 'unreachable', settings: normalise(null) };
      const rows = await res.json();
      return rows[0] ? { status: 'saved', settings: normalise(rows[0].value) } : { status: 'defaults', settings: normalise(null) };
    } catch (e) {
      return { status: 'unreachable', settings: normalise(null) };
    }
  }

  // The apps the landing page and menus show, in order.
  function visibleApps(loaded) {
    if (loaded.status === 'unreachable') return [];
    return loaded.settings.apps.filter(a => a.on).map(a => a.id);
  }

  // Whether an app's own start page shows its list. Before the author has used a switch nothing that
  // was open closes (NCLEX prep was closed).
  function startPageOpen(loaded, app) {
    if (loaded.status === 'unreachable') return false;
    if (!loaded.settings.appsChosen) return app !== 'nclex';
    return visibleApps(loaded).includes(app);
  }

  /* ---------- Codes ---------- */

  const ALPHABET = '23456789ABCDEFGHJKMNPQRSTUVWXYZ';
  function codeBody(id) { // the same as shortCodeBody in js/short-codes.js (tools/check-access.js compares them)
    let h = 0x811c9dc5;
    const s = String(id);
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
    let n = h % Math.pow(31, 5);
    let out = '';
    for (let i = 0; i < 5; i++) { out = ALPHABET[n % 31] + out; n = Math.floor(n / 31); }
    return out;
  }
  const code = (letter, id) => `${letter}-${codeBody(id)}`;
  const VALUES_LIST_ID = 'lab-values'; // the whole reference list

  // "l 8t8kx", "L-8T8KX", "L8T8KX" -> { letter: 'L', body: '8T8KX' }, or null.
  function parseCode(text) {
    const s = String(text || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
    return /^[CQSLEV][2-9A-HJKMNP-Z]{5}$/.test(s) ? { letter: s[0], body: s.slice(1) } : null;
  }

  // Exam conditions, with the time limit in minutes when the author set one (0 = none).
  function examSuffix(mode, time) {
    if (mode !== 'test') return '';
    return `&mode=test${/^\d{1,3}$/.test(String(time == null ? '' : time)) ? `&time=${time}` : ''}`;
  }

  // The address the author shares: always the published front door.
  function shareUrl(codeText, mode, time) {
    return `${PUBLIC_HOME}?code=${encodeURIComponent(codeText)}${examSuffix(mode, time)}`;
  }

  /* ---------- Virtual labs ---------- */

  let labsPromise = null;
  // [{ id, chapter, short, topic, title, description, chips, path, image }] from the labs site.
  function loadLabs() {
    if (!labsPromise) {
      labsPromise = fetchWithTimeout(`${LABS_SITE}labs/labs.json`, { cache: 'no-cache' })
        .then(r => { if (!r.ok) throw new Error(`labs ${r.status}`); return r.json(); })
        .catch(e => { labsPromise = null; throw e; });
    }
    return labsPromise;
  }

  // The labs as the author has set them: titles and descriptions replaced, `hidden` marked.
  function applyLabSettings(labs, settings) {
    return labs.map(lab => {
      const o = settings.labs[lab.id] || {};
      return Object.assign({}, lab, { title: o.title || lab.title, description: o.description || lab.description, hidden: !!o.hidden });
    });
  }

  /* ---------- What a student typed or pasted ---------- */

  const HELP = 'Type a code such as C-7KD4M, or paste the link your instructor gave you.';

  // -> { url } to open, or { error } to show.
  async function resolve(text, mode, time) {
    // "C 7KD4M" and "C - 7KD4M" are one code, not two words.
    const typed = String(text || '').trim().replace(/(^|[\s,;])([CQSLEV])\s*[-–]?\s+([A-Z0-9]{5})(?=$|[\s,;])/gi, '$1$2-$3');
    if (!typed) return { error: HELP };

    if (/^https?:\/\//i.test(typed) || /^[\w.-]+\.\w+\//.test(typed)) {
      let url = null;
      try { url = new URL(/^https?:/i.test(typed) ? typed : `https://${typed}`); } catch (e) { url = null; }
      const allowed = [new URL(PUBLIC_HOME).origin, new URL(HOME).origin];
      if (!url || !allowed.includes(url.origin)) return { error: 'This link is not from this site. Check it with your instructor.' };
      const inner = url.searchParams.get('code');
      if (inner && ['/', '/index.html', '/open/', '/open/index.html'].includes(url.pathname)) {
        return resolve(inner, /^(test|exam)$/i.test(url.searchParams.get('mode') || '') ? 'test' : mode, url.searchParams.get('time') || time);
      }
      return { url: url.href };
    }

    const tokens = typed.split(/[\s,;]+/).filter(Boolean);
    const codes = tokens.map(parseCode);
    if (tokens.length === 1 && !codes[0]) {
      const bare = tokens[0].toUpperCase().replace(/[^A-Z0-9]/g, '');
      if (/^[2-9A-HJKMNP-Z]{6}$/.test(bare)) return { url: `${EHR}?class=${bare}` };
      if (/^[2-9A-HJKMNP-Z]{5}$/.test(bare)) return { url: `${NCLEX}?code=${bare}${examSuffix(mode, time)}` };
    }
    const bad = tokens.filter((t, i) => !codes[i]);
    if (bad.length) {
      const what = bad[0].length > 30 ? `${bad[0].slice(0, 30)}…` : bad[0];
      return { error: `“${what}” is not a code. Codes look like C-7KD4M and never use 0, 1, I or O. Check it with your instructor.` };
    }
    if (codes.every(c => 'CQS'.includes(c.letter))) {
      return { url: `${NCLEX}?code=${codes.map(c => `${c.letter}-${c.body}`).join(',')}${examSuffix(mode, time)}` };
    }
    if (codes.length > 1) return { error: 'Open one code at a time. Only case study, question and set codes (C, Q and S) can be typed together.' };
    const { letter, body } = codes[0];
    if (letter === 'E') return { url: `${EHR}?code=E-${body}` };
    if (letter === 'V') return { url: `${VALUES}?code=V-${body}` };
    let labs;
    try { labs = await loadLabs(); } catch (e) { return { error: 'The virtual labs can’t be reached right now. Check your connection and try again.' }; }
    const lab = labs.find(l => codeBody(l.id) === body);
    return lab ? { url: LABS_SITE + lab.path } : { error: `No lab has the code L-${body}. Check it with your instructor.` };
  }

  // A form with one text box: opens what is typed, or shows why not in `message`.
  function bindCodeForm(form, input, message) {
    const say = t => { message.textContent = t; message.hidden = !t; input.setAttribute('aria-invalid', t ? 'true' : 'false'); };
    input.addEventListener('input', () => say(''));
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const r = await resolve(input.value);
      if (r.error) { say(r.error); input.focus(); return; }
      window.location.assign(r.url);
    });
  }

  return { PUBLIC_HOME, HOME, NCLEX, EHR, LABS_SITE, VALUES, DB_URL, DB_KEY, APPS, VALUES_LIST_ID,
    normalise, load, visibleApps, startPageOpen, codeBody, code, parseCode, shareUrl, loadLabs, applyLabSettings, resolve, bindCodeForm };
})();
