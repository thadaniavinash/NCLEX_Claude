/* Simulated EHR: settings and small helpers shared by every script (plain scripts, one global scope,
   loaded in this order: config, chart, clock, views, instructor, main; ../js/auth.js is reused for
   the instructor's sign-in and needs SUPABASE_URL, SUPABASE_ANON_KEY and isAdminLoggedIn). */

// NCLEX_Claude's own Supabase project (same values as js/data.js; the key is the public one).
const SUPABASE_URL = 'https://wgnrcopjkylviiyllsgz.supabase.co';
const SUPABASE_ANON_KEY = 'sb_publishable_yHZHAVA7OjJajQJfJ8zFAw_q2ld1l6M';
let isAdminLoggedIn = false;

const EHR_APP_NAME = 'Clinical Judgment Lab';
const EHR_SITE_URL = 'https://thadaniavinash.github.io/NCLEX_Claude/ehr/';

// Scenarios come from two places (see loadScenario in main.js):
//  - written in the authoring studio: table ehr_scenarios (supabase/004_ehr_scenarios.sql), one row each;
//  - files published with the site: ehr/scenarios/<id>.json, listed in ehr/scenarios/index.json.
// A studio scenario with the same id as a file replaces the file.
const BUILT_IN_INDEX = 'scenarios/index.json';
// The studio's "Preview" puts the scenario being edited here (same site), so unsaved changes can be tried.
const STUDIO_PREVIEW_KEY = 'cjl_ehr_studio_preview';

// Students' progress in this browser: { "<attempt key>": { tp, startedAt, updatedAt } }.
const EHR_STORAGE_KEY = 'cjl_ehr_v1';
// How often a student's browser checks the class clock (milliseconds).
const CLASS_POLL_MS = 8000;
// Letters for class and unlock codes: no 0, 1, I, L or O, which are easy to misread.
const CODE_ALPHABET = '23456789ABCDEFGHJKMNPQRSTUVWXYZ';

function escapeHTML(value) {
  return String(value == null ? '' : value)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

function $(selector, root) { return (root || document).querySelector(selector); }

function isLocalhost() {
  return ['localhost', '127.0.0.1', ''].includes(window.location.hostname);
}

// Short-lived message at the bottom of the screen (polite live region).
function toast(message) {
  let box = document.getElementById('ehr-toast');
  if (!box) {
    box = document.createElement('div');
    box.id = 'ehr-toast';
    box.setAttribute('role', 'status');
    box.style.cssText = 'position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#0f172a;color:#fff;padding:10px 16px;border-radius:10px;font-size:14px;z-index:50;max-width:90vw;box-shadow:0 6px 20px rgba(0,0,0,.3)';
    document.body.appendChild(box);
  }
  box.textContent = message;
  box.hidden = false;
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => { box.hidden = true; }, 3500);
}

function applyStoredTheme() {
  let theme = null;
  try { theme = localStorage.getItem('nclex_color_theme'); } catch (e) {}
  if (theme !== 'light' && theme !== 'dark') {
    theme = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  document.documentElement.setAttribute('data-theme', theme);
}

function toggleTheme() {
  const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', next);
  try { localStorage.setItem('nclex_color_theme', next); } catch (e) {}
}
