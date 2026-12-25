/* Keyboard and screen reader help shared by the practice site, the studio and the simulated EHR.
   - The focus is not lost when a page draws itself again after a click made with the keyboard.
   - Tab stays inside a pop-up dialog; the focus goes back to where it was when the dialog closes.
   - Opening another page moves the focus to its heading, so a screen reader reads where you are.
   - Arrow keys move through menus.
   The exam player is left alone: it imitates the NCLEX screen. */
const A11y = (() => {
  const CONTROL = 'a[href], button:not([disabled]), input:not([disabled]):not([type="hidden"]), select:not([disabled]), textarea:not([disabled]), summary, [tabindex]:not([tabindex="-1"]), [contenteditable="true"]';
  const shown = el => el.getClientRects().length > 0;
  const controls = box => [...box.querySelectorAll(CONTROL)].filter(shown);

  // How to find "the same" control again after its page was drawn anew: its id, or its kind and its place among those.
  function keyOf(el) {
    if (el.id) return { selector: `#${CSS.escape(el.id)}`, index: 0 };
    let selector = el.tagName.toLowerCase();
    [...el.attributes].filter(a => /^data-|^(href|name|type|role)$/.test(a.name)).forEach(a => { selector += `[${a.name}="${CSS.escape(a.value)}"]`; });
    if (selector === el.tagName.toLowerCase() || !/data-|href|name/.test(selector)) {
      [...el.classList].filter(c => !/^(active|open|selected|hidden|is-.*)$/.test(c)).forEach(c => { selector += `.${CSS.escape(c)}`; });
    }
    return { selector, index: Math.max(0, [...document.querySelectorAll(selector)].indexOf(el)) };
  }
  function findKey(key) {
    if (!key) return null;
    const all = [...document.querySelectorAll(key.selector)];
    const el = all[Math.min(key.index, all.length - 1)];
    return el && shown(el) && !el.disabled ? el : null;
  }

  let last = null; // { el, key }: the control that had the focus last
  const remember = el => { last = el && el !== document.body && !el.closest('#player-view') ? { el, key: keyOf(el) } : null; };
  function restoreIfLost() {
    const a = document.activeElement;
    if (!last || (last.el.isConnected && shown(last.el)) || (a && a !== document.body)) return;
    const again = findKey(last.key);
    if (again) { again.focus({ preventScroll: true }); return; }
    const main = document.querySelector('.view.active:not(#player-view) h1, #ehr-main'); // the control is gone for good
    if (main) focusQuietly(main);
  }
  function focusQuietly(el) {
    if (!el.hasAttribute('tabindex')) el.tabIndex = -1;
    el.focus({ preventScroll: true });
  }

  function trapTab(e) {
    const boxes = [...document.querySelectorAll('[aria-modal="true"]')].filter(b => b.tagName !== 'DIALOG' && shown(b));
    const box = boxes[boxes.length - 1];
    if (!box || box.closest('.view:not(.active)')) return;
    const list = controls(box);
    if (!list.length) return;
    const first = list[0], end = list[list.length - 1], a = document.activeElement;
    if (!box.contains(a) || (e.shiftKey ? a === first : a === end)) { e.preventDefault(); (e.shiftKey ? end : first).focus(); }
  }

  document.addEventListener('focusin', e => remember(e.target));
  // detail 0: a click made with Enter, Space or a screen reader. Saving can take a moment, so look more than once.
  document.addEventListener('click', e => { if (e.detail === 0) [30, 400, 1500].forEach(ms => setTimeout(restoreIfLost, ms)); }, true);
  document.addEventListener('keydown', e => { if (e.key === 'Tab') trapTab(e); });

  let pageBefore = null;
  return {
    // For a dialog that is not a <dialog>: const back = A11y.rememberFocus(); ... back() when it closes.
    rememberFocus() {
      const el = document.activeElement;
      const key = el && el !== document.body ? keyOf(el) : null;
      return () => { const to = el && el.isConnected && shown(el) ? el : findKey(key); if (to) to.focus({ preventScroll: true }); };
    },
    // A page of the app was opened: its name goes in the browser tab, and the focus to its heading (not for the first page).
    pageShown(id, view, name) {
      const changed = pageBefore !== null && pageBefore !== id;
      pageBefore = id;
      if (!changed || !view || id === 'player' || id === 'signin') return;
      setTimeout(() => {
        if (view.contains(document.activeElement) || !shown(view) || document.querySelector('dialog[open]')) return;
        const h = [...view.querySelectorAll('h1, [aria-level="1"]')].find(shown) || view;
        if (h === view && name) view.setAttribute('aria-label', name);
        focusQuietly(h);
      });
    },
    // Arrow keys, Home and End in a menu; Esc is the menu's own business.
    menuKeys(menu) {
      menu.addEventListener('keydown', e => {
        const list = controls(menu);
        const i = list.indexOf(document.activeElement);
        const to = { ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: list.length - 1 }[e.key];
        if (to === undefined || !list.length) return;
        e.preventDefault();
        list[(to + list.length) % list.length].focus();
      });
    },
    // Enter and Space work on something that is not a real button.
    actAsButton(el) {
      el.setAttribute('role', 'button');
      el.tabIndex = 0;
      el.addEventListener('keydown', e => { if (e.target === el && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); el.click(); } });
    },
    // A table wider than its box can be scrolled with the arrow keys once it takes the focus.
    scrollBoxes(selector) {
      document.querySelectorAll(selector).forEach(box => {
        const wide = box.scrollWidth > box.clientWidth + 1 && !box.querySelector('a[href], button, input');
        if (wide) {
          const near = box.closest('.card, section');
          const title = near && near.querySelector('h2, h3');
          box.tabIndex = 0;
          box.setAttribute('role', 'region');
          box.setAttribute('aria-label', `${title ? title.textContent.trim() : 'Table'}, scrolls sideways`);
        } else if (box.getAttribute('role') === 'region') ['tabindex', 'role', 'aria-label'].forEach(a => box.removeAttribute(a));
      });
    }
  };
})();
