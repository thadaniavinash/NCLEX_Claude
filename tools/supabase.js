// NCLEX_Claude's Supabase tool. Talks to this copy's own project; the original
// app's database is only ever read (by `compare-original`), never written.
//
//   node tools/supabase.js ping              read-only: counts (daily keep-alive, so the free project is not paused)
//   node tools/supabase.js check             table exists, rows present, key can read/write
//   node tools/supabase.js compare-original  what changed on the original live site since this copy was made
//   node tools/supabase.js upload            cases-data.js -> this copy's database (verified)
//   node tools/supabase.js download          this copy's database -> cases-data.js + backup/items/*/<id>.json
//   node tools/supabase.js add <file.json>   add one new case study or stand-alone question to the database
//   node tools/supabase.js patch <patch.json> change listed fields only ([{row, id, path, before, after}];
//                                            refused as a whole if any field no longer holds `before`)
//   node tools/supabase.js remove <list.json> remove the listed items ([{row, id, title}]; refused as a whole if
//                                            an item is missing or its title differs). The next `download`
//                                            keeps their last version in backup/deleted/.
//   node tools/supabase.js ehr-replace <file.json>  replace a studio copy of an EHR scenario (same id, must already be in
//                                            the table) with a file from ehr/scenarios; `published` is kept
//
// Needs Node 18+ (global fetch). Writes use the SUPABASE_SECRET_KEY environment variable when
// it is set (required once supabase/002_admin_logins.sql restricts saving to admins); reads use
// the publishable key. When the table has a `version` column, every write only succeeds if
// nobody else saved in the meantime (and bumps the version, so open editors notice).

const fs = require('fs');
const path = require('path');
const vm = require('vm');
const { execSync } = require('child_process');
const { nextBaseline } = require('./review-baseline.js');

const NEW_URL = 'https://wgnrcopjkylviiyllsgz.supabase.co';
const NEW_KEY = 'sb_publishable_yHZHAVA7OjJajQJfJ8zFAw_q2ld1l6M';
const ORIGINAL_URL = 'https://taprukpiubqsckahocaz.supabase.co';
const ORIGINAL_KEY = 'sb_publishable_V1u7recZMcdc2-DXhoMwoQ_BEVWej3g';
// The commit this copy was made from: the original app's data at that moment.
const COPY_BASE_COMMIT = 'a922452';

const REPO_DIR = path.dirname(__dirname);
const DATA_FILE = path.join(REPO_DIR, 'cases-data.js');

const WRITE_KEY = process.env.SUPABASE_SECRET_KEY || NEW_KEY;

const headers = key => ({ apikey: key, Authorization: `Bearer ${key}` });

function parseBank(source) {
  const ctx = { window: {} };
  vm.runInNewContext(source, ctx);
  return { cases: ctx.window.NCLEX_CASES || [], standalone: ctx.window.NCLEX_STANDALONE || [] };
}

function bankToSource({ cases, standalone }) {
  return `window.NCLEX_CASES = ${JSON.stringify(cases, null, 2)};\n\nwindow.NCLEX_STANDALONE = ${JSON.stringify(standalone, null, 2)};\n`;
}

// Postgres jsonb does not keep object key order, so compare with keys sorted.
function canonical(value) {
  if (Array.isArray(value)) return value.map(canonical);
  if (value && typeof value === 'object') {
    return Object.keys(value).sort().reduce((o, k) => { o[k] = canonical(value[k]); return o; }, {});
  }
  return value;
}
const same = (a, b) => JSON.stringify(canonical(a)) === JSON.stringify(canonical(b));

async function readBank(url, key) {
  // select=* so this works both before and after the `version` column exists.
  const res = await fetch(`${url}/rest/v1/nclex_data?select=*`, { headers: headers(key) });
  if (!res.ok) throw new Error(`Reading ${url} failed: ${res.status} ${await res.text()}`);
  const rows = await res.json();
  const row = k => rows.find(r => r.key === k);
  const version = k => (row(k) && row(k).version !== undefined ? row(k).version : null);
  return {
    rows,
    cases: row('cases') ? row('cases').data : null,
    standalone: row('standalone') ? row('standalone').data : null,
    versions: { cases: version('cases'), standalone: version('standalone') }
  };
}

// expectedVersion: the version read before this write (null when the table has no version
// column). The write then only applies if the row is still at that version.
// writeKey: which key signs the request; defaults to WRITE_KEY (the secret key, or the
// publishable key when the secret is not set). `check` also calls this with the plain
// publishable key to confirm it is correctly refused once admin lock-down is in place.
async function writeRow(key, data, expectedVersion = null, writeKey = WRITE_KEY) {
  if (NEW_URL === ORIGINAL_URL) throw new Error('Refusing to write: the target is the original database.');
  const versioned = expectedVersion !== null && expectedVersion !== undefined;
  const filter = versioned ? `&version=eq.${expectedVersion}` : '';
  const res = await fetch(`${NEW_URL}/rest/v1/nclex_data?key=eq.${key}${filter}`, {
    method: 'PATCH',
    headers: { ...headers(writeKey), 'Content-Type': 'application/json', Prefer: 'return=representation' },
    body: JSON.stringify(versioned ? { data, version: expectedVersion + 1 } : { data })
  });
  const body = await res.text();
  if (!res.ok) throw new Error(`Writing '${key}' failed: ${res.status} ${body}`);
  if (JSON.parse(body).length !== 1) {
    throw new Error(versioned
      ? `Writing '${key}' was refused: someone saved in the meantime, or this key may not save (set SUPABASE_SECRET_KEY). Nothing was changed.`
      : `Writing '${key}' changed no row: the rows are missing, or this key may not save (set SUPABASE_SECRET_KEY).`);
  }
}

async function ping() {
  const bank = await readBank(NEW_URL, NEW_KEY);
  console.log(`OK: ${(bank.cases || []).length} case studies, ${(bank.standalone || []).length} stand-alone questions.`);
}

async function check() {
  const bank = await readBank(NEW_URL, NEW_KEY);
  console.log(`Rows: ${bank.rows.map(r => r.key).join(', ') || '(none)'}`);
  if (!Array.isArray(bank.cases) || !Array.isArray(bank.standalone)) {
    throw new Error("The 'cases' and 'standalone' rows are missing. Run supabase/setup.sql in the project's SQL Editor.");
  }
  console.log(`Currently holds ${bank.cases.length} case studies and ${bank.standalone.length} stand-alone questions.`);
  console.log(`Versions: cases=${bank.versions.cases}, standalone=${bank.versions.standalone} (null = no version column yet)`);
  // Rewrite the same data (version-checked): proves the write key can update.
  await writeRow('standalone', bank.standalone, bank.versions.standalone);
  console.log(`Read and write access with the ${process.env.SUPABASE_SECRET_KEY ? 'secret' : 'publishable'} key: OK`);

  // Once a secret key is set, confirm the plain publishable key is now refused (the point of
  // supabase/002_admin_logins.sql): re-read the current version, then try the same rewrite
  // signed with NEW_KEY instead of WRITE_KEY.
  if (process.env.SUPABASE_SECRET_KEY) {
    const after = await readBank(NEW_URL, NEW_KEY);
    try {
      await writeRow('standalone', after.standalone, after.versions.standalone, NEW_KEY);
      console.log('WARNING: the publishable key can still write to the database. Admin lock-down ' +
                  '(supabase/002_admin_logins.sql) has not taken effect yet.');
    } catch {
      console.log('Publishable key correctly refused: admin lock-down is in effect.');
    }
  }
}

// Field-level differences between two versions of an item, with short excerpts.
function diffPaths(before, after, path = '', out = []) {
  if (same(before, after)) return out;
  const isObj = v => v && typeof v === 'object';
  if (isObj(before) && isObj(after)) {
    new Set([...Object.keys(before), ...Object.keys(after)]).forEach(k => diffPaths(before[k], after[k], `${path}.${k}`, out));
    return out;
  }
  const show = v => v === undefined ? '(missing)' : JSON.stringify(v);
  out.push(`${path}\n        was: ${show(before)}\n        now: ${show(after)}`);
  return out;
}

function describeChanges(label, base, live) {
  const byId = list => new Map(list.map(x => [x.id, x]));
  const b = byId(base), l = byId(live);
  const added = live.filter(x => !b.has(x.id));
  const removed = base.filter(x => !l.has(x.id));
  const edited = live.filter(x => b.has(x.id) && !same(b.get(x.id), x));
  console.log(`\n${label}: ${base.length} when copied, ${live.length} on the live site now`);
  added.forEach(x => console.log(`  + added:   ${x.title} [${x.id}]`));
  edited.forEach(x => {
    console.log(`  ~ edited:  ${x.title} [${x.id}]`);
    diffPaths(b.get(x.id), x).forEach(d => console.log(`      ${d}`));
  });
  removed.forEach(x => console.log(`  - removed: ${x.title} [${x.id}]`));
  if (!added.length && !edited.length && !removed.length) console.log('  no changes');
  return added.length + edited.length + removed.length;
}

async function compareOriginal() {
  const base = parseBank(execSync(`git -C "${REPO_DIR}" show ${COPY_BASE_COMMIT}:cases-data.js`, { maxBuffer: 64 * 1024 * 1024 }).toString());
  const live = await readBank(ORIGINAL_URL, ORIGINAL_KEY); // GET only
  const n = describeChanges('Case studies', base.cases, live.cases || []) +
            describeChanges('Stand-alone questions', base.standalone, live.standalone || []);
  console.log(n ? `\n${n} item(s) changed on the original live site since this copy was made.` :
                  '\nThe original live site has not changed since this copy was made.');
}

async function upload() {
  const bank = parseBank(fs.readFileSync(DATA_FILE, 'utf8'));
  if (!bank.cases.length) throw new Error('cases-data.js has no case studies; refusing to upload an empty bank.');
  const current = await readBank(NEW_URL, NEW_KEY);
  for (const key of ['cases', 'standalone']) await writeRow(key, bank[key], current.versions[key]);
  const stored = await readBank(NEW_URL, NEW_KEY);
  const ok = same(stored.cases, bank.cases) && same(stored.standalone, bank.standalone);
  console.log(`Uploaded ${bank.cases.length} case studies and ${bank.standalone.length} stand-alone questions; ` +
              `read back ${ok ? 'identical' : 'DIFFERENT'}.`);
  if (!ok) throw new Error('The database does not match cases-data.js after upload.');
}

async function download() {
  const bank = await readBank(NEW_URL, NEW_KEY);
  if (!Array.isArray(bank.cases) || !bank.cases.length) throw new Error('The database has no case studies; refusing to overwrite cases-data.js.');
  // Postgres reorders the keys inside each item. Keep the repo's copy of every item that
  // has not really changed, so the file's diff shows only real edits.
  const local = parseBank(fs.readFileSync(DATA_FILE, 'utf8'));
  let changed = 0;
  // Edited items: put keys back in the repo's order, so the diff shows only the edit.
  const orderLike = (value, model) => {
    if (Array.isArray(value)) return value.map((v, i) => orderLike(v, Array.isArray(model) ? model[i] : undefined));
    if (!value || typeof value !== 'object') return value;
    const reference = model && typeof model === 'object' && !Array.isArray(model) ? Object.keys(model) : [];
    const keys = [...reference.filter(k => k in value), ...Object.keys(value).filter(k => !reference.includes(k))];
    return keys.reduce((o, k) => { o[k] = orderLike(value[k], model ? model[k] : undefined); return o; }, {});
  };
  const keepOrder = (dbItems, localItems) => {
    const byId = new Map(localItems.map(x => [x.id, x]));
    return dbItems.map(x => {
      const mine = byId.get(x.id);
      if (mine && same(mine, x)) return mine;
      changed++;
      return orderLike(x, mine);
    });
  };
  const merged = { cases: keepOrder(bank.cases, local.cases), standalone: keepOrder(bank.standalone || [], local.standalone) };
  const dbIds = new Set([...merged.cases, ...merged.standalone].map(x => x.id));
  const removed = [...local.cases, ...local.standalone].filter(x => !dbIds.has(x.id)).length;
  const tmp = DATA_FILE + '.tmp';
  fs.writeFileSync(tmp, bankToSource(merged), 'utf8');
  fs.renameSync(tmp, DATA_FILE);
  console.log(`Saved ${merged.cases.length} case studies and ${merged.standalone.length} stand-alone questions to cases-data.js ` +
              `(${changed} added or edited in the database, ${removed} removed).`);
  writeItemFiles(merged);
  await writeEhrScenarioFiles();
  await writeSiteSettingsFile();
}

// What students can see (table site_settings, supabase/005_site_settings.sql) -> backup/site-settings.json.
async function writeSiteSettingsFile() {
  const res = await fetch(`${NEW_URL}/rest/v1/site_settings?select=key,value&order=key`, { headers: headers(NEW_KEY) });
  if (!res.ok) { console.log(`Site settings: not backed up (${res.status}; has supabase/005_site_settings.sql been run?).`); return; }
  const rows = await res.json();
  if (rows.length) fs.writeFileSync(path.join(REPO_DIR, 'backup', 'site-settings.json'), JSON.stringify(rows, null, 2) + '\n', 'utf8');
  console.log(`Site settings: ${rows.length} row(s).`);
}

// Simulated EHR scenarios written in the studio (table ehr_scenarios, supabase/004_ehr_scenarios.sql):
// one file each in backup/ehr/<id>.json; a scenario no longer in the database moves to backup/deleted/ehr/.
// Skipped quietly while the table does not exist yet.
async function writeEhrScenarioFiles() {
  const res = await fetch(`${NEW_URL}/rest/v1/ehr_scenarios?select=id,data,published,updated_at&order=id`, { headers: headers(NEW_KEY) });
  if (!res.ok) { console.log(`EHR scenarios: not backed up (${res.status}; has supabase/004_ehr_scenarios.sql been run?).`); return; }
  const rows = await res.json();
  const dir = path.join(REPO_DIR, 'backup', 'ehr');
  fs.mkdirSync(dir, { recursive: true });
  const keep = new Set();
  let written = 0, moved = 0;
  for (const row of rows) {
    const name = `${String(row.id).replace(/[^A-Za-z0-9_-]/g, '_')}.json`;
    keep.add(name);
    const text = JSON.stringify({ id: row.id, published: row.published, updated_at: row.updated_at, data: row.data }, null, 2) + '\n';
    const file = path.join(dir, name);
    if (!fs.existsSync(file) || fs.readFileSync(file, 'utf8') !== text) { fs.writeFileSync(file, text, 'utf8'); written++; }
  }
  for (const name of fs.readdirSync(dir)) {
    if (!name.endsWith('.json') || keep.has(name)) continue;
    const target = path.join(DELETED_DIR, 'ehr');
    fs.mkdirSync(target, { recursive: true });
    fs.renameSync(path.join(dir, name), path.join(target, name));
    moved++;
  }
  console.log(`EHR scenarios: ${rows.length} in the database, ${written} file(s) written in backup/ehr${moved ? `, ${moved} moved to backup/deleted/ehr` : ''}.`);
}

// One readable JSON file per item (backup/items/cases/<id>.json, backup/items/standalone/<id>.json), next
// to the whole-bank cases-data.js, so each case has its own file and history. An item no longer in the
// database is moved to backup/deleted/ rather than removed.
const ITEMS_DIR = path.join(REPO_DIR, 'backup', 'items');
// What each item with a review note looked like before it (tools/review-baseline.js), for the studio's To review page.
const BEFORE_DIR = path.join(REPO_DIR, 'backup', 'before');
const readJSON = file => (fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : null);
const DELETED_DIR = path.join(REPO_DIR, 'backup', 'deleted');

function writeItemFiles(bank) {
  let written = 0, moved = 0;
  fs.mkdirSync(BEFORE_DIR, { recursive: true });
  const keepBefore = new Set();
  for (const [row, items] of [['cases', bank.cases], ['standalone', bank.standalone]]) {
    const dir = path.join(ITEMS_DIR, row);
    fs.mkdirSync(dir, { recursive: true });
    const keep = new Set();
    for (const item of items) {
      const safeId = String(item.id).replace(/[^A-Za-z0-9_-]/g, '_');
      const file = path.join(dir, `${safeId}.json`);
      keep.add(path.basename(file));
      const text = JSON.stringify(item, null, 2) + '\n';
      const beforeFile = path.join(BEFORE_DIR, `${safeId}.json`);
      const oldBefore = readJSON(beforeFile);
      const before = nextBaseline(readJSON(file), item, oldBefore);
      if (before) {
        keepBefore.add(path.basename(beforeFile));
        if (!oldBefore || !same(before, oldBefore)) fs.writeFileSync(beforeFile, JSON.stringify(before, null, 2) + '\n', 'utf8');
      }
      if (!fs.existsSync(file) || fs.readFileSync(file, 'utf8') !== text) { fs.writeFileSync(file, text, 'utf8'); written++; }
    }
    for (const name of fs.readdirSync(dir)) {
      if (!name.endsWith('.json') || keep.has(name)) continue;
      const target = path.join(DELETED_DIR, row);
      fs.mkdirSync(target, { recursive: true });
      fs.renameSync(path.join(dir, name), path.join(target, name));
      moved++;
    }
  }
  // Reviewed or deleted items need no comparison any more (their versions stay in git history).
  for (const name of fs.readdirSync(BEFORE_DIR)) if (name.endsWith('.json') && !keepBefore.has(name)) fs.unlinkSync(path.join(BEFORE_DIR, name));
  console.log(`Item files: ${written} written or updated in backup/items${moved ? `, ${moved} moved to backup/deleted` : ''}.`);
}

async function add() {
  const files = process.argv.slice(3);
  if (!files.length) throw new Error('Usage: node tools/supabase.js add <item.json> [more.json ...]');
  const bank = await readBank(NEW_URL, NEW_KEY);
  if (!Array.isArray(bank.cases) || !Array.isArray(bank.standalone)) throw new Error('The database rows are missing.');
  const touched = new Set();
  // A file holds one item, or a list of them (a question set).
  const items = files.flatMap(file => [].concat(JSON.parse(fs.readFileSync(path.resolve(REPO_DIR, file), 'utf8'))).map(item => ({ file, item })));
  for (const { file, item } of items) {
    if (!item.id || !Array.isArray(item.screens) || !item.screens.length) throw new Error(`${file} is not a case study or stand-alone question.`);
    if ([...bank.cases, ...bank.standalone].some(x => x.id === item.id)) throw new Error(`${item.id} is already in the database; not added.`);
    const key = item.isStandalone ? 'standalone' : 'cases';
    bank[key].push(item);
    touched.add(key);
    console.log(`Adding ${item.title} [${item.id}] to ${key}.`);
  }
  for (const key of touched) await writeRow(key, bank[key], bank.versions[key]);
  console.log(`Database now holds ${bank.cases.length} case studies and ${bank.standalone.length} stand-alone questions.`);
}

// Applies a list of field changes ([{row: 'cases'|'standalone', id, path: [...keys], before, after}]),
// for example drafts/content_patch.json. Every field must still hold its `before` value, so an edit
// made in the studio since the patch was built is never overwritten: otherwise nothing is written.
// Each changed row is written version-checked, then read back and compared with the expected result.
async function patch() {
  const file = process.argv[3];
  if (!file) throw new Error('Usage: node tools/supabase.js patch <patch.json>');
  const entries = JSON.parse(fs.readFileSync(path.resolve(REPO_DIR, file), 'utf8'));
  const bank = await readBank(NEW_URL, NEW_KEY);
  if (!Array.isArray(bank.cases) || !bank.cases.length || !Array.isArray(bank.standalone)) throw new Error('The database rows are missing or empty.');
  const expected = { cases: JSON.parse(JSON.stringify(bank.cases)), standalone: JSON.parse(JSON.stringify(bank.standalone)) };
  const problems = [];
  const touched = new Map(); // row -> Set of items
  let changed = 0;
  for (const e of entries) {
    const where = `${e.id} ${e.path.join('.')}`;
    const list = expected[e.row];
    const item = list && list.find(x => x.id === e.id);
    if (!item) { problems.push(`${where}: item not found`); continue; }
    let parent = item;
    for (const k of e.path.slice(0, -1)) parent = parent == null ? undefined : parent[k];
    const last = e.path[e.path.length - 1];
    if (parent == null || typeof parent !== 'object') { problems.push(`${where}: path not found`); continue; }
    const current = parent[last] === undefined ? null : parent[last];
    if (same(current, e.after)) continue; // already applied
    if (!same(current, e.before)) { problems.push(`${where}: changed since the patch was built`); continue; }
    parent[last] = e.after;
    if (!touched.has(e.row)) touched.set(e.row, new Set());
    touched.get(e.row).add(item);
    changed++;
  }
  if (problems.length) throw new Error(`Nothing was changed:\n  ${problems.join('\n  ')}`);
  if (!changed) { console.log('Every change in the patch is already in the database.'); return; }
  const stamp = new Date().toISOString();
  for (const [row, items] of touched) {
    items.forEach(item => { item.updatedAt = stamp; });
    await writeRow(row, expected[row], bank.versions[row]);
  }
  const stored = await readBank(NEW_URL, NEW_KEY);
  for (const row of ['cases', 'standalone']) {
    if (!same(stored[row], expected[row])) throw new Error(`The '${row}' row does not match the expected result after patching.`);
  }
  const items = [...touched.values()].reduce((n, set) => n + set.size, 0);
  console.log(`Applied ${changed} changes to ${items} items; read back identical, nothing else changed.`);
}

// Removes the listed items ([{row: 'cases'|'standalone', id, title}], e.g. duplicates the author asked to
// delete). Every item must still be in the database under the same title, otherwise nothing is removed.
// Each changed row is written version-checked, then read back: only the listed items may be gone.
async function remove() {
  const file = process.argv[3];
  if (!file) throw new Error('Usage: node tools/supabase.js remove <list.json>');
  const entries = JSON.parse(fs.readFileSync(path.resolve(REPO_DIR, file), 'utf8'));
  const bank = await readBank(NEW_URL, NEW_KEY);
  if (!Array.isArray(bank.cases) || !bank.cases.length || !Array.isArray(bank.standalone)) throw new Error('The database rows are missing or empty.');
  const problems = [];
  const drop = { cases: new Set(), standalone: new Set() };
  for (const e of entries) {
    const list = bank[e.row];
    const item = list && list.find(x => x.id === e.id);
    if (!item) { problems.push(`${e.id}: not in ${e.row}`); continue; }
    if ((item.title || '') !== (e.title || '')) { problems.push(`${e.id}: title is "${item.title}", expected "${e.title}"`); continue; }
    drop[e.row].add(e.id);
  }
  if (problems.length) throw new Error(`Nothing was removed:\n  ${problems.join('\n  ')}`);
  const expected = {};
  for (const row of ['cases', 'standalone']) {
    expected[row] = bank[row].filter(x => !drop[row].has(x.id));
    if (drop[row].size) {
      [...drop[row]].forEach(id => console.log(`Removing ${bank[row].find(x => x.id === id).title} [${id}] from ${row}.`));
      await writeRow(row, expected[row], bank.versions[row]);
    }
  }
  const stored = await readBank(NEW_URL, NEW_KEY);
  for (const row of ['cases', 'standalone']) {
    if (!same(stored[row], expected[row])) throw new Error(`The '${row}' row does not match the expected result after removing.`);
  }
  console.log(`Removed ${drop.cases.size + drop.standalone.size} items; read back, nothing else changed. Run "download" to keep their last version in backup/deleted/.`);
}

async function ehrReplace() {
  const file = process.argv[3];
  if (!file) throw new Error('Usage: node tools/supabase.js ehr-replace <ehr/scenarios/id.json>');
  const data = JSON.parse(fs.readFileSync(path.resolve(REPO_DIR, file), 'utf8'));
  const url = `${NEW_URL}/rest/v1/ehr_scenarios?id=eq.${encodeURIComponent(data.id)}`;
  const read = async () => {
    const res = await fetch(`${url}&select=id,data,published,rev`, { headers: headers(NEW_KEY) });
    if (!res.ok) throw new Error(`Reading ehr_scenarios failed (${res.status}): ${await res.text()}`);
    return (await res.json())[0];
  };
  const row = await read();
  if (!row) throw new Error(`No studio copy of "${data.id}" in the database; the file in the repo is already what students see.`);
  if (same(row.data, data)) { console.log('The studio copy already matches the file.'); return; }
  // The version being replaced must have been backed up (workflow "download"), so nothing is lost.
  const backupFile = path.join(REPO_DIR, 'backup', 'ehr', `${data.id}.json`);
  const backup = fs.existsSync(backupFile) ? JSON.parse(fs.readFileSync(backupFile, 'utf8')) : null;
  if (!backup || !same(backup.data, row.data)) throw new Error('The studio copy is not in backup/ehr yet. Run "download" first.');
  const res = await fetch(`${url}&rev=eq.${row.rev}`, {
    method: 'PATCH',
    headers: { ...headers(WRITE_KEY), 'Content-Type': 'application/json', Prefer: 'return=representation' },
    body: JSON.stringify({ data })
  });
  if (!res.ok) throw new Error(`Saving failed (${res.status}): ${await res.text()}`);
  if (!(await res.json()).length) throw new Error('Nothing was saved: the scenario changed meanwhile, or this key may not write.');
  const stored = await read();
  if (!same(stored.data, data) || stored.published !== row.published) throw new Error('The stored scenario does not match the file.');
  console.log(`Replaced "${data.id}" (version ${row.data.version} -> ${data.version}); read back identical, published: ${stored.published}.`);
}

const commands = { 'ehr-replace': ehrReplace, ping, check, 'compare-original': compareOriginal, upload, download, add, patch, remove };
const command = commands[process.argv[2]];
if (!command) {
  console.error(`Usage: node tools/supabase.js <${Object.keys(commands).join('|')}>`);
  process.exit(1);
}
command().catch(err => { console.error('ERROR: ' + err.message); process.exit(1); });
