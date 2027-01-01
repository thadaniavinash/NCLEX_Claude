/* Figures in the rationale.
   Studio: "Edit figure text" (rationale toolbar, or the button on a picture) opens a window with every word of a drawing in
   text boxes and the picture beside it, redrawn while typing. Flow charts and timelines are laid out again (js/figure-kit.js);
   in other drawings the changed label is wrapped, and made a little smaller if its box is full. The changed picture is stored in
   the rationale itself (an SVG image, with the original file's name in data-original), saved with the item. Tables are not
   pictures: they are edited in the rationale box (js/table-tools.js).
   Students: a click on a figure shows it larger. */
const FigureEditor = (() => {
  const PREFIX = 'data:image/svg+xml;base64,';
  const NS = 'http://www.w3.org/2000/svg';
  const encode = svg => PREFIX + btoa(Array.from(new TextEncoder().encode(svg), b => String.fromCharCode(b)).join(''));
  const decode = uri => new TextDecoder().decode(Uint8Array.from(atob(uri.slice(uri.indexOf(',') + 1)), c => c.charCodeAt(0)));
  const isDrawing = img => { const s = img.getAttribute('src') || ''; return s.startsWith(PREFIX) || /^files\/rationale\/[\w.-]+\.svg$/.test(s); };

  // Parsed apart from the page, and nothing that could run is kept.
  function parse(svg) {
    const doc = new DOMParser().parseFromString(svg, 'image/svg+xml');
    const root = doc.documentElement;
    if (doc.querySelector('parsererror') || root.localName !== 'svg') throw new Error('not a drawing');
    root.querySelectorAll('script, foreignObject, iframe, a, use, style').forEach(e => e.remove());
    // A painted illustration is part of the drawing itself (embedded picture); anything that would be fetched is not kept.
    const painted = e => e.localName === 'image' && /^data:image\/(jpeg|png|webp);base64,[\w+/=\s]+$/.test(e.getAttribute('href') || '');
    root.querySelectorAll('image').forEach(e => { if (!painted(e)) e.remove(); });
    [root, ...root.querySelectorAll('*')].forEach(e => Array.from(e.attributes).forEach(a => { if (/^on/i.test(a.name) || (/href$/i.test(a.name) && !(a.name === 'href' && painted(e)))) e.removeAttribute(a.name); }));
    return document.importNode(root, true);
  }
  function specOf(svg) {
    if (!svg.includes('<metadata id="figure-text">')) return null;
    try { return JSON.parse(parse(svg).querySelector('#figure-text').textContent); } catch (e) { return null; }
  }

  /* ---------- Drawings: labels ---------- */

  // Lines of one label are separate <text> elements below each other; they become one field. The drawing is always
  // built again from its first state, so writing the old words back gives exactly the old picture.
  function labelDrawing(source, host) {
    const own = !host;
    if (own) { host = document.createElement('div'); host.style.cssText = 'position:fixed;left:-2000px;top:0;width:600px;visibility:hidden'; document.body.append(host); }
    const svg = parse(source); host.replaceChildren(svg);
    const first = Array.from(svg.childNodes, n => n.cloneNode(true)), firstBox = ['viewBox', 'height'].map(a => [a, svg.getAttribute(a)]);
    let texts = [];
    const collect = () => { texts = Array.from(svg.querySelectorAll('text')).filter(t => t.textContent.trim() && !t.closest('defs')); };
    const bounds = el => { // in the picture's own coordinates
      const b = el.getBBox(), m = svg.getScreenCTM().inverse().multiply(el.getScreenCTM());
      const p = [[b.x, b.y], [b.x + b.width, b.y], [b.x, b.y + b.height], [b.x + b.width, b.y + b.height]].map(([x, y]) => new DOMPoint(x, y).matrixTransform(m));
      const x = Math.min(...p.map(q => q.x)), y = Math.min(...p.map(q => q.y));
      return { x, y, width: Math.max(...p.map(q => q.x)) - x, height: Math.max(...p.map(q => q.y)) - y, scale: m.a, turned: Math.abs(m.b) > .01 };
    };
    const join = (a, b) => { const x = Math.min(a.x, b.x), y = Math.min(a.y, b.y); return { ...a, x, y, width: Math.max(a.x + a.width, b.x + b.width) - x, height: Math.max(a.y + a.height, b.y + b.height) - y }; };
    collect();
    const num = (el, a) => parseFloat(el.getAttribute(a)) || 0;
    const style = el => { const c = getComputedStyle(el); return { size: parseFloat(c.fontSize), bold: +c.fontWeight >= 600, anchor: c.textAnchor }; };
    const labels = [];
    texts.forEach((el, i) => {
      const s = style(el), x = num(el, 'x'), y = num(el, 'y'), prev = labels[labels.length - 1], b = bounds(el), text = el.textContent.replace(/\s+/g, ' ').trim();
      const rich = !!el.querySelector('tspan');
      if (prev && prev.lastIndex === i - 1 && !rich && !prev.rich && prev.parent === el.parentNode && Math.abs(prev.x - x) < .6 && prev.size === s.size && prev.bold === s.bold
        && prev.anchor === s.anchor && prev.fill === el.getAttribute('fill') && !b.turned) {
        const dy = y - prev.lastY, kit = Math.abs(dy - s.size * FigureKit.LINE) < .3;
        const wraps = kit && FigureKit.width(`${prev.lastText} ${text.split(' ')[0]}`, s.size, s.bold) > prev.widest * .98; // figkit wrapped here
        if (wraps || (dy > s.size && dy < s.size * 1.45 && /^[a-z(]/.test(text) && !/[.:;]$/.test(prev.lastText))) {
          Object.assign(prev, { text: `${prev.text} ${text}`, lastIndex: i, lastY: y, lastText: text, lh: dy, bounds: join(prev.bounds, b), widest: Math.max(prev.widest, b.width / b.scale) });
          prev.index.push(i); return;
        }
      }
      labels.push({ ...s, x, y, text, rich, index: [i], lastIndex: i, lastY: y, lastText: text, lh: s.size * FigureKit.LINE, parent: el.parentNode, fill: el.getAttribute('fill'), bounds: b, widest: b.width / b.scale });
    });

    // The box a label sits in, and how far it may reach before it meets the edge or another label.
    const vb = svg.viewBox.baseVal, page = { x: 0, y: 0, width: vb.width, height: vb.height, page: true };
    const rects = Array.from(svg.querySelectorAll('rect')).filter(r => !r.closest('defs')).map((r, i) => ({ ...bounds(r), i })).filter(r => r.width * r.height < vb.width * vb.height * .95);
    labels.forEach(l => {
      const b = l.bounds, cx = b.x + b.width / 2, cy = b.y + b.height / 2;
      l.box = rects.filter(r => cx > r.x && cx < r.x + r.width && cy > r.y && cy < r.y + r.height && b.width <= r.width + 2 && b.height <= r.height + 4).sort((p, q) => p.width * p.height - q.width * q.height)[0] || page;
      const beside = labels.filter(o => o !== l && o.bounds.y < b.y + b.height && o.bounds.y + o.bounds.height > b.y);
      const right = Math.min(l.box.x + l.box.width - 8, ...beside.filter(o => o.bounds.x >= b.x + b.width - 1).map(o => o.bounds.x - 8));
      const left = Math.max(l.box.x + 8, ...beside.filter(o => o.bounds.x + o.bounds.width <= b.x + 1).map(o => o.bounds.x + o.bounds.width + 8));
      const ax = l.anchor === 'middle' ? cx : l.anchor === 'end' ? b.x + b.width : b.x;
      let room = l.anchor === 'middle' ? 2 * Math.min(right - ax, ax - left) : l.anchor === 'end' ? ax - left : right - ax;
      if (l.box.page) room = Math.min(room, Math.max(b.width * 1.3, b.width + 40)); // a loose label must not run into the drawing
      l.room = Math.max(room, b.width + .5) / (b.scale || 1);
    });

    const now = labels.map(l => l.text);
    let nodes = labels.map(l => l.index.map(i => texts[i])), tight = new Set();

    function draw() {
      firstBox.forEach(([a, v]) => v !== null && svg.setAttribute(a, v));
      svg.replaceChildren(...first.map(n => n.cloneNode(true)));
      collect(); nodes = labels.map(l => l.index.map(i => texts[i])); tight = new Set();
      labels.forEach((l, i) => { if (now[i] !== l.text) layOut(i); });
    }
    const shift = (i, dy) => nodes[i].forEach(n => n.setAttribute('y', +(num(n, 'y') + dy / (labels[i].bounds.scale || 1)).toFixed(1)));
    function layOut(i) {
      const l = labels[i], k = l.bounds.scale || 1;
      const write = (size, lines) => {
        const lh = l.lh * size / l.size, base = nodes[i][0].cloneNode(false), after = nodes[i][nodes[i].length - 1];
        const made = lines.map((t, n) => { const e = base.cloneNode(false); e.textContent = t; e.setAttribute('y', +(l.y + n * lh).toFixed(1)); if (size !== l.size) { e.setAttribute('font-size', size); if (e.style.fontSize) e.style.fontSize = ''; } return e; });
        after.after(...made); nodes[i].forEach(n => n.remove()); nodes[i] = made;
      };
      const text = now[i].trim();
      if (!text) { nodes[i].forEach(n => { n.textContent = ''; }); return; }
      if (l.bounds.turned) { write(l.size, [text.replace(/\n/g, ' ')]); return; }
      // Labels stacked right under this one in the same box move with it.
      const stack = []; let edge = l.bounds.y + l.bounds.height;
      labels.map((o, j) => [o, j]).filter(([o]) => o !== l && o.box === l.box && o.bounds.y >= l.bounds.y + l.bounds.height - 6 && o.bounds.x < l.bounds.x + Math.max(l.bounds.width, l.room * k) && o.bounds.x + o.bounds.width > l.bounds.x)
        .sort(([a], [b]) => a.bounds.y - b.bounds.y).forEach(([o, j]) => { if (!l.box.page && o.anchor === l.anchor && o.bounds.y - edge < 12) { stack.push(j); edge = Math.max(edge, o.bounds.y + o.bounds.height); } });
      const next = labels.filter((o, j) => o !== l && !stack.includes(j) && o.bounds.y >= edge - 2 && o.bounds.x < l.bounds.x + l.bounds.width && o.bounds.x + o.bounds.width > l.bounds.x).map(o => o.bounds.y - 3);
      const isFoot = !l.box.page && l.box.y + l.box.height > vb.height - 24 && l.box.width > vb.width * .8 && l.box.height < 120;
      const inside = isFoot ? Infinity : Math.max(0, Math.min(l.box.y + l.box.height - 4, ...next) - edge);
      // A box of text with free space under it can grow, down to the next box or label.
      const canGrow = !isFoot && !l.box.page && l.box.height < 150 && !next.some(y => y < l.box.y + l.box.height);
      const under = canGrow ? [...rects, ...labels.map(o => o.bounds)].filter(o => o.y >= l.box.y + l.box.height - 1 && o.x < l.box.x + l.box.width && o.x + o.width > l.box.x).map(o => o.y - 6) : [];
      const spare = canGrow ? Math.max(0, Math.min(vb.height - 6, ...under) - (l.box.y + l.box.height)) : 0;
      const below = inside + spare;
      const above = l.box.page || l.anchor !== 'middle' ? 0 : Math.max(0, l.bounds.y - l.box.y - 4 - labels.filter(o => o !== l && o.box === l.box && o.bounds.y + o.bounds.height <= l.bounds.y + 6).reduce((m, o) => Math.max(m, o.bounds.y + o.bounds.height - l.box.y), 0));
      let size = l.size, lines, grow;
      for (;;) {
        lines = FigureKit.wrap(text, size, l.room, l.bold);
        grow = (lines.length * l.lh * size / l.size - l.index.length * l.lh) * k;
        const wide = lines.some(t => FigureKit.width(t, size, l.bold) > l.room + 1);
        if ((grow <= above + below + 1 && !wide) || size <= Math.max(9, l.size * .72)) { if (grow > above + below + 1 || wide) tight.add(i); break; }
        size -= .5;
      }
      write(size, lines);
      const up = grow > 0 ? Math.min(above, Math.max(grow / 2, grow - below)) : l.anchor === 'middle' && !l.box.page && !stack.length ? grow / 2 : 0;
      if (up) shift(i, -up);
      if (grow > 0) stack.forEach(j => shift(j, grow - up));
      const longer = grow - up - inside; // what the box itself has to give
      if (spare && longer > 0 && l.box.i !== undefined) {
        const e = Array.from(svg.querySelectorAll('rect')).filter(e => !e.closest('defs'))[l.box.i];
        e.setAttribute('height', +(num(e, 'height') + longer / (l.box.scale || 1)).toFixed(1));
      }
      if (isFoot && grow > 0) { // the note at the foot: its box and the picture grow
        const r = Array.from(svg.querySelectorAll('rect')).filter(e => !e.closest('defs'))[l.box.i];
        const h = Math.ceil(num(svg, 'height') || vb.height) + Math.ceil(grow);
        r.setAttribute('height', num(r, 'height') + grow); const ground = svg.querySelector('rect'); if (ground !== r) ground.setAttribute('height', h);
        svg.setAttribute('viewBox', `0 0 ${vb.width} ${h}`); if (svg.hasAttribute('height')) svg.setAttribute('height', h);
      }
    }
    return {
      svg, labels, texts: now,
      set(i, text) { if (now[i] === text) return; now[i] = text; draw(); },
      nodesOf: i => nodes[i],
      boundsOf: i => nodes[i].map(bounds).reduce(join),
      isTight: i => tight.has(i),
      changed: () => labels.some((l, i) => l.text !== now[i]),
      toString: () => new XMLSerializer().serializeToString(svg),
      close() { if (own) host.remove(); }
    };
  }

  /* ---------- The window ---------- */

  let dlg = null, box = null, figures = [], at = 0, state = null, back = null;
  const drawings = editor => Array.from(editor.querySelectorAll('figure img')).filter(isDrawing);

  function ensureDialog() {
    if (dlg) return;
    dlg = document.createElement('dialog'); dlg.id = 'figure-editor'; dlg.className = 'figure-editor'; dlg.setAttribute('aria-labelledby', 'figure-editor-title');
    dlg.innerHTML = `<div class="figure-editor-in">
      <div class="figure-editor-head"><div><h3 id="figure-editor-title">Edit figure text</h3><p id="figure-editor-sub"></p></div>
        <div class="figure-editor-nav"><button type="button" class="btn btn-secondary" data-fe="prev">Previous</button><button type="button" class="btn btn-secondary" data-fe="next">Next</button></div></div>
      <div class="figure-editor-body"><div class="figure-editor-picture" id="figure-editor-picture" tabindex="0" role="group" aria-label="Preview of the figure"></div><div class="figure-editor-fields" id="figure-editor-fields"></div></div>
      <p class="figure-editor-note" id="figure-editor-note" role="status"></p>
      <div class="figure-editor-foot"><button type="button" class="btn btn-secondary" data-fe="original">Restore the original</button><span></span>
        <button type="button" class="btn btn-secondary" data-fe="cancel">Cancel</button><button type="button" class="btn btn-primary" data-fe="done">Done</button></div></div>`;
    document.body.append(dlg);
    dlg.addEventListener('click', onClick);
    dlg.addEventListener('input', onInput);
    dlg.addEventListener('focusin', e => mark(e.target));
    dlg.addEventListener('cancel', e => { e.preventDefault(); cancel(); });
    dlg.addEventListener('close', () => { if (back) back(); back = null; });
  }
  const $ = id => document.getElementById(id);
  const note = (text, warn) => { $('figure-editor-note').textContent = text || ''; $('figure-editor-note').classList.toggle('is-warning', !!warn); };

  async function sourceOf(img) {
    const src = img.getAttribute('src');
    if (src.startsWith(PREFIX)) return decode(src);
    const r = await fetch(src); if (!r.ok) throw new Error('missing'); return r.text();
  }

  async function open(editor, img) {
    ensureDialog(); hidePill();
    box = editor; figures = drawings(editor);
    if (!figures.length) { showToast('This rationale has no drawings or flow charts. Tables are edited right in the box: click a cell.', 'info'); return; }
    at = Math.max(0, figures.indexOf(img));
    if (!img) { // the figure with the cursor, or the first one on screen
      const s = getSelection(), n = s.rangeCount ? s.getRangeAt(0).startContainer : null, f = n && (n.nodeType === 1 ? n : n.parentElement);
      const own = f && editor.contains(f) && f.closest('figure');
      if (own && figures.includes(own.querySelector('img'))) at = figures.indexOf(own.querySelector('img'));
    }
    back = typeof A11y !== 'undefined' ? A11y.rememberFocus() : null;
    await show();
  }

  async function show() {
    const img = figures[at];
    let source;
    try { source = await sourceOf(img); } catch (e) { showToast('The figure could not be read. Check the internet connection and try again.', 'error'); return; }
    if (!dlg.open) dlg.showModal(); // before the drawing is read: its labels can only be measured on screen
    begin(img, source, false);
    sizeAll();
    const f = dlg.querySelector('textarea'); if (f) f.focus({ preventScroll: true });
  }

  function begin(img, source, restored) {
    const spec = specOf(source);
    state = { img, source, restored, spec, before: JSON.stringify(spec), alt: img.alt, drawing: null };
    if (spec) $('figure-editor-picture').innerHTML = ''; else state.drawing = labelDrawing(source, $('figure-editor-picture'));
    $('figure-editor-sub').textContent = `${figures.length > 1 ? `Figure ${at + 1} of ${figures.length}. ` : ''}Change the words on the right; the picture follows. Clear a box to leave that text out.`;
    dlg.querySelector('[data-fe="prev"]').disabled = at === 0; dlg.querySelector('[data-fe="next"]').disabled = at === figures.length - 1;
    dlg.querySelector('.figure-editor-nav').hidden = figures.length < 2;
    dlg.querySelector('[data-fe="original"]').disabled = !img.dataset.original || restored;
    dlg.querySelector('[data-fe="cancel"]').textContent = 'Cancel';
    note(''); fields(); picture();
  }

  /* ---------- Fields ---------- */

  const area = (attrs, label, value) => `<label class="figure-field"><span>${escapeHTML(label)}</span><textarea rows="1" ${attrs}>${escapeHTML(value || '')}</textarea></label>`;
  const steps = s => `<div class="figure-step-tools"><button type="button" data-fe="add" data-row="${s}">+ Add below</button><button type="button" data-fe="remove" data-row="${s}">Remove</button></div>`;
  function fields() {
    const { spec, drawing } = state;
    let h = '';
    const key = (k, label, v) => area(`data-key="${k}"`, label, v);
    if (spec) {
      h += key('title', 'Title', spec.title);
      if (spec.kind === 'flow') {
        let n = 0;
        spec.rows.forEach((row, i) => {
          if (typeof row === 'string') { h += `<fieldset class="figure-step is-arrow"><legend>Beside the arrow</legend>${key(`${i}`, 'Text', row)}</fieldset>`; return; }
          const list = Array.isArray(row[0]) ? row : [row]; n++;
          h += `<fieldset class="figure-step"><legend>${list.length > 1 ? `Row ${n}: ${list.length} boxes side by side` : `Box ${n}`}</legend>`
            + list.map((b, j) => `<div class="figure-box">${key(`${i}.${j}.head`, list.length > 1 ? `Box ${j + 1}, heading` : 'Heading', b[0])}${key(`${i}.${j}.text`, 'Text under it', b[1])}</div>`).join('') + steps(i) + '</fieldset>';
        });
        if (spec.loop) h += key('loop', 'Beside the arrow that goes back', spec.loop);
      } else {
        spec.events.forEach((e, i) => { h += `<fieldset class="figure-step"><legend>Event ${i + 1}</legend>${key(`${i}.when`, 'Time', e[0])}${key(`${i}.head`, 'Heading', e[1])}${key(`${i}.text`, 'Text under it', e[2])}${steps(i)}</fieldset>`; });
      }
      h += key('foot', 'Note at the bottom', spec.foot);
    } else {
      h += '<p class="figure-editor-tip">Click a word in the picture to find its box here.</p>';
      h += drawing.labels.map((l, i) => area(`data-label="${i}"`, `Label ${i + 1}`, drawing.texts[i])).join('');
    }
    h += area('data-alt', 'Description for students who use a screen reader', state.alt);
    $('figure-editor-fields').innerHTML = h; sizeAll();
  }
  const autosize = t => { t.style.height = 'auto'; t.style.height = `${t.scrollHeight + 2}px`; };
  const sizeAll = () => dlg.querySelectorAll('textarea').forEach(autosize);

  function put(key, value) {
    const s = state.spec, p = key.split('.');
    if (['title', 'foot', 'loop'].includes(key)) { s[key] = value || (key === 'title' ? '' : null); return; }
    if (s.kind === 'timeline') { s.events[+p[0]][{ when: 0, head: 1, text: 2 }[p[1]]] = value; return; }
    if (p.length === 1) { s.rows[+p[0]] = value; return; }
    const row = s.rows[+p[0]]; (Array.isArray(row[0]) ? row[+p[1]] : row)[p[2] === 'head' ? 0 : 1] = value;
  }
  function onInput(e) {
    const t = e.target; if (t.tagName !== 'TEXTAREA') return;
    autosize(t);
    if ('alt' in t.dataset) { state.alt = t.value.replace(/\s+/g, ' ').trim(); return; }
    if (t.dataset.key) { put(t.dataset.key, t.value.replace(/[ \t]+/g, ' ').trim()); picture(); }
    else {
      const i = +t.dataset.label; state.drawing.set(i, t.value.replace(/[ \t]+/g, ' ').trim());
      note(state.drawing.isTight(i) ? 'This label is too long for its place in the drawing. Please shorten it.' : '', true);
    }
    mark(t);
  }
  function picture() {
    if (!state.spec) return;
    const holder = $('figure-editor-picture'), top = holder.scrollTop;
    holder.replaceChildren(parse(FigureKit.draw(state.spec))); holder.scrollTop = top;
  }
  // Shows in the picture which words the field with the cursor changes.
  function mark(t) {
    const holder = $('figure-editor-picture'); if (!holder || !t.dataset) return;
    holder.querySelectorAll('.figure-mark').forEach(e => e.remove());
    const els = t.dataset.key ? Array.from(holder.querySelectorAll(`[data-field="${t.dataset.key}"]`)) : t.dataset.label ? state.drawing.nodesOf(+t.dataset.label) : [];
    const svg = holder.querySelector('svg'); if (!els.length || !svg || !els[0].isConnected || !els.some(e => e.textContent)) return;
    const m = svg.getScreenCTM().inverse(), r = els.map(e => e.getBoundingClientRect()), pt = (x, y) => new DOMPoint(x, y).matrixTransform(m);
    const a = pt(Math.min(...r.map(b => b.left)), Math.min(...r.map(b => b.top))), z = pt(Math.max(...r.map(b => b.right)), Math.max(...r.map(b => b.bottom)));
    const f = document.createElementNS(NS, 'rect'); f.setAttribute('class', 'figure-mark');
    Object.entries({ x: a.x - 4, y: a.y - 2, width: z.x - a.x + 8, height: z.y - a.y + 4, rx: 4 }).forEach(([k, v]) => f.setAttribute(k, v));
    svg.append(f);
    const h = holder.getBoundingClientRect(); if (r[0].top < h.top || r[0].bottom > h.bottom) holder.scrollTop += r[0].top - h.top - h.height / 3;
  }

  function onClick(e) {
    const inPicture = e.target.closest('#figure-editor-picture');
    if (inPicture) {
      const el = document.elementsFromPoint(e.clientX, e.clientY).find(n => n.closest && n.closest('#figure-editor-picture text')); if (!el) return;
      const text = el.closest('text'); let f;
      if (text.dataset.field) f = dlg.querySelector(`textarea[data-key="${text.dataset.field}"]`);
      else if (state.drawing) { const i = state.drawing.labels.findIndex((_, k) => state.drawing.nodesOf(k).includes(text)); f = dlg.querySelector(`textarea[data-label="${i}"]`); }
      if (f) { f.focus(); f.select(); }
      return;
    }
    const b = e.target.closest('[data-fe]'); if (!b) return;
    const act = b.dataset.fe;
    if (act === 'cancel') cancel();
    else if (act === 'done') { apply(); dlg.close(); }
    else if (act === 'prev' || act === 'next') { apply(); at += act === 'next' ? 1 : -1; show(); }
    else if (act === 'original') restore();
    else if (act === 'add' || act === 'remove') step(act, +b.dataset.row);
  }

  function step(act, i) {
    const s = state.spec, list = s.kind === 'flow' ? s.rows : s.events, was = JSON.stringify(list);
    if (act === 'add') {
      if (s.kind === 'timeline') list.splice(i + 1, 0, ['Time', 'New event', '', list[i][3]]);
      else { const like = Array.isArray(list[i][0]) ? list[i][0] : list[i]; list.splice(i + 1, 0, ['New step', '', like[2] || 'blue']); }
    } else {
      list.splice(i, 1);
      if (s.kind === 'flow') { // the arrow's text goes with the step; none before the first or after the last box
        if (typeof list[i - 1] === 'string') list.splice(i - 1, 1);
        while (typeof list[0] === 'string') list.shift();
        while (typeof list[list.length - 1] === 'string') list.pop();
      }
    }
    const problem = FigureKit.problem(s);
    if (problem) { list.splice(0, list.length, ...JSON.parse(was)); note(act === 'add' ? 'A box cannot be added here.' : problem, true); return; }
    note(''); fields(); picture();
    const next = dlg.querySelector(s.kind === 'flow' ? `textarea[data-key="${act === 'add' ? i + 1 : Math.max(0, i - 1)}.0.head"]` : `textarea[data-key="${act === 'add' ? i + 1 : Math.max(0, i - 1)}.head"]`) || dlg.querySelector('textarea');
    next.focus(); if (act === 'add') next.select();
  }

  const isChanged = () => !!state && (state.restored || state.alt !== state.img.alt || (state.spec ? JSON.stringify(state.spec) !== state.before : state.drawing.changed()));
  function cancel() {
    const b = dlg.querySelector('[data-fe="cancel"]');
    if (isChanged() && b.textContent === 'Cancel') { b.textContent = 'Discard changes?'; note('The changes to this figure are not kept yet: choose Done to keep them, or Cancel again to discard them.', true); return; }
    dlg.close();
  }
  async function restore() {
    const file = state.img.dataset.original; if (!file) return;
    try { const r = await fetch(file); if (!r.ok) throw new Error('missing'); begin(state.img, await r.text(), true); } catch (e) { note('The original could not be read. Check the internet connection.', true); return; }
    note('This is the original figure. Choose Done to use it again.');
  }

  function apply() {
    if (!isChanged()) return;
    const { img, spec, drawing, restored } = state, link = img.closest('a');
    const words = spec ? JSON.stringify(spec) !== state.before : drawing.changed();
    if (words) {
      if (drawing) drawing.svg.querySelectorAll('.figure-mark').forEach(e => e.remove());
      const svg = spec ? FigureKit.draw(spec).replace(/ data-field="[^"]*"/g, '') : drawing.toString();
      if (!img.dataset.original) img.dataset.original = img.getAttribute('src');
      img.setAttribute('src', encode(svg));
      if (link) { link.setAttribute('href', '#figure'); link.removeAttribute('target'); link.removeAttribute('rel'); }
    } else if (restored) {
      const file = img.dataset.original; img.setAttribute('src', file); img.removeAttribute('data-original');
      if (link) { link.setAttribute('href', file); link.setAttribute('target', '_blank'); link.setAttribute('rel', 'noopener'); }
    }
    if (img.alt !== state.alt) img.setAttribute('alt', state.alt);
    box.dispatchEvent(new Event('input', { bubbles: true })); // unsaved-changes marker, live preview
  }

  /* ---------- The button on a picture in the rationale box ---------- */

  let pill = null, pillFor = null;
  function hidePill() { if (pill) pill.classList.add('hidden'); pillFor = null; }
  function showPill(img) {
    if (!pill) {
      pill = document.createElement('button'); pill.type = 'button'; pill.className = 'figure-edit-pill hidden'; pill.textContent = 'Edit text'; pill.tabIndex = -1; // the toolbar button does the same
      pill.addEventListener('mousedown', e => e.preventDefault());
      pill.addEventListener('click', () => { const i = pillFor; if (i && i.isConnected) open(i.closest('.rich-text-editor'), i); });
      document.body.append(pill);
    }
    const r = img.getBoundingClientRect(), t = img.closest('.rich-editor-container').querySelector('.rich-editor-toolbar').getBoundingClientRect();
    pillFor = img; pill.classList.remove('hidden');
    pill.style.left = `${r.right - pill.offsetWidth - 8}px`; pill.style.top = `${Math.max(r.top, t.bottom) + 8}px`;
  }

  /* ---------- Students: a larger picture ---------- */

  let viewer = null;
  function view(img) {
    if (!viewer) {
      viewer = document.createElement('dialog'); viewer.id = 'figure-viewer'; viewer.className = 'figure-viewer theme-locked-light'; viewer.setAttribute('aria-label', 'Figure');
      viewer.innerHTML = '<button type="button" class="figure-viewer-close">Close</button><div class="figure-viewer-scroll" tabindex="0" role="group" aria-label="The figure, larger"></div>';
      viewer.addEventListener('click', e => { if (e.target === viewer || e.target.closest('.figure-viewer-close')) viewer.close(); });
      document.body.append(viewer);
    }
    const big = document.createElement('img'); big.src = img.src; big.alt = img.alt;
    viewer.querySelector('.figure-viewer-scroll').replaceChildren(big); viewer.showModal();
  }

  function init() {
    const inBox = t => { const i = t.closest && t.closest('.explanation-group .rich-text-editor[contenteditable="true"] figure img'); return i && isDrawing(i) ? i : null; };
    document.addEventListener('mouseover', e => { const i = inBox(e.target); if (i) showPill(i); else if (pillFor && !e.target.closest('.figure-edit-pill')) hidePill(); });
    document.addEventListener('click', e => {
      const i = inBox(e.target); if (i) { showPill(i); return; }
      const a = e.target.closest('.feedback-explanation figure a'), img = a && a.querySelector('img');
      if (img) { e.preventDefault(); view(img); }
    });
    document.addEventListener('dblclick', e => { const i = inBox(e.target); if (i) open(i.closest('.rich-text-editor'), i); });
    window.addEventListener('scroll', e => { if (pillFor && !(e.target.closest && e.target.closest('dialog'))) hidePill(); }, true);
  }
  return { init, open, specOf, labelDrawing, decode, encode };
})();
FigureEditor.init();
