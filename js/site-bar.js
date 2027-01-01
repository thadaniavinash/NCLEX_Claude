/* What the top bars of every site on the platform share: the logo, the "Apps" menu and, for the signed-in
   author, "Back to studio". Needs js/platform.js. Loaded by NCLEX prep, the studio, the simulated EHR, the
   virtual labs, the lab values and the landing page (the other repositories as /NCLEX_Claude/js/site-bar.js).

     <script src=".../site-bar.js" data-app="labs" data-into=".pl-topbar-actions"></script>   adds it by itself
     SiteBar.mount(element, { app, author, backToStudio })                                    from a page's own code

   Students see the apps switched on in Student access; the author sees all of them, marked when switched off. */
window.SiteBar = (function () {
  const P = window.Platform;
  const LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-9.2-9.3C1.6 7.9 3.6 4.5 7 4.5c2 0 3.6 1.1 5 2.9 1.4-1.8 3-2.9 5-2.9 3.4 0 5.4 3.4 4.2 6.7-.4 1.1-1.1 2.2-2 3.2"/><path d="M3.5 12.5h4l1.6-3 2.4 6 1.6-3h3"/></svg>';
  const ICON = {
    apps: '<svg viewBox="0 0 24 24" width="17" height="17" fill="currentColor" aria-hidden="true"><rect x="3" y="3" width="7.5" height="7.5" rx="1.8"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.8"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.8"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.8"/></svg>',
    back: '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5"/><path d="m11 18-6-6 6-6"/></svg>'
  };
  // Where each app starts, and the studio page that manages it.
  const PLACES = {
    nclex: { url: P.NCLEX, studio: 'studio', text: 'Case studies and questions' },
    labs: { url: P.LABS_SITE + 'labs/', studio: 'studio&page=labs', text: 'Anatomy and physiology' },
    ehr: { url: P.EHR, studio: 'studio&page=ehr', text: 'Chart a shift' },
    values: { url: P.VALUES, studio: 'studio&page=values', text: 'Normal ranges and nursing care' },
    home: { url: P.HOME, studio: 'studio&page=access' }
  };
  const studioUrl = app => `${P.NCLEX}?${(PLACES[app] || PLACES.nclex).studio}`;

  const CSS = `
.sb { display: inline-flex; align-items: center; gap: 8px; flex: none; position: relative; font-family: Inter, system-ui, sans-serif; }
.sb-btn { display: inline-flex; align-items: center; gap: 8px; min-height: 38px; padding: 0 12px; border: 1px solid #cbd5e1; border-radius: 8px; background: #fff; color: #025287; font: 600 14px/1.2 Inter, system-ui, sans-serif; text-decoration: none; white-space: nowrap; cursor: pointer; }
.sb-btn:hover { background: #eef6fc; }
.sb-btn:focus-visible, .sb-menu a:focus-visible { outline: 2px solid #166da9; outline-offset: 2px; }
.sb-menu { position: absolute; top: calc(100% + 8px); right: 0; z-index: 400; width: 290px; max-width: calc(100vw - 24px); padding: 8px; border: 1px solid #cbd5e1; border-radius: 12px; background: #fff; color: #1e293b; box-shadow: 0 12px 32px rgba(15, 42, 67, .18); text-align: left; }
.sb-menu[hidden] { display: none; }
.sb-menu a { display: flex; align-items: center; justify-content: space-between; gap: 10px; min-height: 44px; padding: 7px 12px; border-radius: 8px; color: inherit; text-decoration: none; font: 600 15px/1.3 Inter, system-ui, sans-serif; }
.sb-menu a:hover { background: #eef6fc; }
.sb-menu a[aria-current] { background: #e6f1f9; color: #025287; }
.sb-menu small { display: block; font-size: 13px; font-weight: 400; color: #475569; }
.sb-menu .sb-off { flex: none; padding: 2px 8px; border-radius: 999px; background: #f1f5f9; color: #475569; font-size: 12px; font-weight: 600; }
.sb-menu hr { margin: 8px 4px; border: 0; border-top: 1px solid #e2e8f0; }
.sb-dark .sb-btn { background: transparent; border-color: rgba(255, 255, 255, .4); color: #fff; }
.sb-dark .sb-btn:hover { background: rgba(255, 255, 255, .12); }
.sb-dark .sb-btn:focus-visible { outline-color: #fff; }
[data-theme="dark"] .sb:not(.sb-dark) .sb-btn, [data-theme="dark"] .sb-menu { background: #16273a; border-color: #3b5168; color: #dbe8f3; }
[data-theme="dark"] .sb:not(.sb-dark) .sb-btn { color: #9fd0f5; }
[data-theme="dark"] .sb:not(.sb-dark) .sb-btn:hover, [data-theme="dark"] .sb-menu a:hover { background: #21374f; }
[data-theme="dark"] .sb-menu a[aria-current] { background: #21374f; color: #9fd0f5; }
[data-theme="dark"] .sb-menu small { color: #a9bccd; }
[data-theme="dark"] .sb-menu .sb-off { background: #2b4259; color: #dbe8f3; }
[data-theme="dark"] .sb-menu hr { border-color: #3b5168; }
@media (pointer: coarse) { .sb-btn { min-height: 44px; } }
@media (max-width: 760px) { .sb-btn { padding: 0 11px; } .sb-btn .sb-word { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); } }
@media (max-width: 760px) { .sb-menu { position: fixed; left: auto; right: 12px; } }
@media print { .sb { display: none; } }`;
  function addStyles() {
    if (document.getElementById('site-bar-css')) return;
    const s = document.createElement('style');
    s.id = 'site-bar-css';
    s.textContent = CSS;
    document.head.appendChild(s);
  }

  let access = null;
  const loadAccess = () => access || (access = P.load().then(a => { if (a.status === 'unreachable') access = null; return a; }));

  function appLink(id, current, off) {
    const app = P.APPS.find(a => a.id === id);
    return `<a href="${PLACES[id].url}"${id === current ? ' aria-current="true"' : ''}><span>${app.name}<small>${PLACES[id].text}</small></span>${off ? '<span class="sb-off">Off for students</span>' : ''}</a>`;
  }

  // into: an element of the top bar. app: where this page belongs. author: known already (true/false), or left
  // out to find out. backToStudio: false when the page has its own button. inStudio: the studio itself.
  async function mount(into, { app, author, backToStudio = true, inStudio = false, dark = false, appsForStudents = true }) {
    if (!into || !P) return;
    addStyles();
    const [loaded, session] = await Promise.all([loadAccess(), author === undefined ? P.author.find() : null]);
    const isAuthor = author === undefined ? !!session : author;
    if (!into.isConnected) return; // the page was drawn again meanwhile
    const old = into.querySelector('.sb');
    if (old) old.remove();
    const on = P.visibleApps(loaded);
    const ids = isAuthor ? on.concat(P.APPS.map(a => a.id).filter(id => !on.includes(id))) : on;
    // Nothing to choose between: no menu (the logo still leads to the landing page).
    const menu = isAuthor || (appsForStudents && ids.some(id => id !== app));
    const back = isAuthor && backToStudio && !inStudio;
    if (!menu && !back) return;
    const box = document.createElement('div');
    box.className = `sb${dark ? ' sb-dark' : ''}`;
    box.innerHTML = `${back ? `<a class="sb-btn" href="${studioUrl(app)}">${ICON.back}<span class="sb-word">Back to studio</span></a>` : ''}
      ${menu ? `<button type="button" class="sb-btn" aria-expanded="false">${ICON.apps}<span class="sb-word">Apps</span></button>
      <nav class="sb-menu" aria-label="Apps" hidden>
        <a href="${P.HOME}"${app === 'home' ? ' aria-current="true"' : ''}><span>${isAuthor ? 'Landing page' : 'Home'}<small>${isAuthor ? 'What students see first' : 'All apps and the code box'}</small></span></a>
        ${ids.map(id => appLink(id, inStudio ? null : app, isAuthor && !on.includes(id))).join('')}
        ${isAuthor ? `<hr><a href="${inStudio ? `${P.NCLEX}?studio` : studioUrl(app)}"${inStudio ? ' aria-current="true"' : ''}><span>Authoring studio<small>Only you see this</small></span></a>` : ''}
      </nav>` : ''}`;
    into.prepend(box);
    if (menu) {
      const btn = box.querySelector('button');
      const list = box.querySelector('.sb-menu');
      const open = yes => { list.hidden = !yes; btn.setAttribute('aria-expanded', yes ? 'true' : 'false'); list.style.top = yes && getComputedStyle(list).position === 'fixed' ? `${btn.getBoundingClientRect().bottom + 8}px` : ''; };
      btn.addEventListener('click', () => open(list.hidden));
      box.addEventListener('keydown', e => { if (e.key === 'Escape' && !list.hidden) { e.stopPropagation(); open(false); btn.focus(); } });
      box.addEventListener('focusout', e => { if (e.relatedTarget && !box.contains(e.relatedTarget)) open(false); });
      document.addEventListener('click', e => { if (!box.contains(e.target)) open(false); });
    }
  }

  const tag = document.currentScript;
  if (tag && tag.dataset.into) {
    const d = tag.dataset;
    const go = () => mount(document.querySelector(d.into), { app: d.app, dark: d.dark === 'true', appsForStudents: d.studentsMenu !== 'false' });
    if (P) { go(); P.author.onChange(what => { if (what !== 'renewed') go(); }); }
  }

  const appUrl = app => PLACES[app].url;

  return { LOGO, mount, studioUrl, appUrl };
})();
