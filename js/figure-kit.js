/* Draws the flow charts and timelines of the rationales from their text, so the author can change the wording and the
   boxes follow (js/figure-editor.js). A port of flow() and timeline() in drafts/rationales/figkit.py: both must draw the
   same figure (tools/check-figures.js compares them with every file in files/rationale/). */
const FigureKit = (() => {
  const W = 600;
  // name: [strong, light fill, border]
  const C = { navy: ['#0b2f57', '#eaf1f8', '#b9cde2'], blue: ['#1d5f9e', '#e8f2fb', '#b5d2ec'], teal: ['#0f6b66', '#e6f5f3', '#a9d8d3'],
    green: ['#2b6b36', '#e9f6eb', '#b3dcba'], amber: ['#8a5200', '#fdf3e0', '#efcf95'], red: ['#a32020', '#fdecec', '#f0b9b9'],
    purple: ['#5b3a8c', '#f2ecfa', '#d0bfea'], grey: ['#475467', '#f3f5f7', '#d0d5dd'] };
  const INK = '#101828';
  const SUB = '#3f4a5a';
  const LINE = 1.27;
  const FONT = 'Arial, "Liberation Sans", Helvetica, sans-serif';
  const esc = t => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  let ctx = null;
  function width(t, size, bold) {
    if (!ctx) ctx = document.createElement('canvas').getContext('2d');
    ctx.font = `${bold ? '700 ' : ''}${size * 4}px ${FONT}`;
    return ctx.measureText(t).width / 4;
  }
  function wrap(text, size, w, bold) {
    const out = [];
    String(text).split('\n').forEach(para => {
      let cur = '';
      para.split(' ').forEach(word => {
        const next = `${cur} ${word}`.trim();
        if (cur && width(next, size, bold) > w) { out.push(cur); cur = word; } else cur = next;
      });
      out.push(cur);
    });
    return out;
  }
  const n1 = v => v.toFixed(1);

  class Drawing {
    constructor(title) {
      this.o = []; this.y = 0; this.key = null;
      if (title) {
        this.key = 'title';
        wrap(title, 19, W - 32, true).forEach(l => { this.y += 25; this.t(16, this.y, l, 19, true, C.navy[0]); });
        this.y += 14; this.key = null;
      } else this.y = 12;
    }
    t(x, y, text, size = 15, bold = false, col = INK, anchor = 'start', italic = false) {
      this.o.push(`<text x="${n1(x)}" y="${n1(y)}" font-size="${size}"${bold ? ' font-weight="700"' : ''}${italic ? ' font-style="italic"' : ''}${anchor !== 'start' ? ` text-anchor="${anchor}"` : ''} fill="${col}"${this.key ? ` data-field="${this.key}"` : ''}>${esc(text)}</text>`);
    }
    rect(x, y, w, h, fill, stroke, r = 7, sw = 1.2) {
      this.o.push(`<rect x="${n1(x)}" y="${n1(y)}" width="${n1(w)}" height="${n1(h)}" rx="${r}" fill="${fill}"${stroke ? ` stroke="${stroke}" stroke-width="${sw}"` : ''}/>`);
    }
    line(d, col = '#667085', w = 2) { this.o.push(`<path d="${d}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`); }
    arrow(x1, y1, x2, y2, col = '#667085', w = 2.4, h = 9) {
      const a = Math.atan2(y2 - y1, x2 - x1), bx = x2 - h * Math.cos(a), by = y2 - h * Math.sin(a), s = h * .55 * Math.sin(a), c = h * .55 * Math.cos(a);
      this.line(`M${n1(x1)},${n1(y1)} L${n1(bx)},${n1(by)}`, col, w);
      this.o.push(`<path d="M${n1(x2)},${n1(y2)} L${n1(bx + s)},${n1(by - c)} L${n1(bx - s)},${n1(by + c)} Z" fill="${col}"/>`);
    }
    circle(x, y, r, fill, stroke, sw = 1.5) { this.o.push(`<circle cx="${n1(x)}" cy="${n1(y)}" r="${r}" fill="${fill}"${stroke ? ` stroke="${stroke}" stroke-width="${sw}"` : ''}/>`); }
    para(x, y, text, w, size = 15, bold = false, col = INK, anchor = 'start') {
      wrap(text, size, w, bold).forEach(l => { y += size * LINE; this.t(x, y - size * .22, l, size, bold, col, anchor); });
      return y;
    }
    save(foot, meta) {
      if (foot) {
        this.y += 10;
        const h = wrap(foot, 15, W - 60).length * 19 + 16;
        this.rect(16, this.y, W - 32, h, C.navy[1], C.navy[2]);
        this.key = 'foot'; this.para(30, this.y + 7, foot, W - 60, 15, false, C.navy[0]); this.key = null;
        this.y += h;
      }
      const h = Math.ceil(this.y + 14);
      return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${h}" width="${W}" height="${h}" font-family="Arial, Helvetica, sans-serif"><rect width="${W}" height="${h}" fill="#fff"/>`
        + `<metadata id="figure-text">${esc(JSON.stringify(meta))}</metadata>${this.o.join('')}</svg>\n`;
    }
  }

  const HS = 15.5, SS = 14;
  const boxHeight = (head, sub, w) => (head ? wrap(head, HS, w - 22, true).length * HS * LINE : 0) + (sub ? wrap(sub, SS, w - 22).length * SS * LINE + (head ? 2 : 0) : 0) + 18;
  function box(g, x, y, w, h, head, sub, col, anchor, key) {
    const [st, li, bo] = C[col] || C.blue;
    g.rect(x, y, w, h, li, bo);
    let yy = y + (h - boxHeight(head, sub, w)) / 2 + 8;
    const tx = anchor === 'middle' ? x + w / 2 : x + 11;
    if (head) { g.key = `${key}.head`; yy = g.para(tx, yy, head, w - 22, HS, true, st, anchor) + 2; }
    if (sub) { g.key = `${key}.text`; g.para(tx, yy, sub, w - 22, SS, false, SUB, anchor); }
    g.key = null;
  }

  // Rows of boxes joined by arrows; rows next to each other need the same number of boxes, or one.
  function flowProblem(spec) {
    const n = spec.rows.filter(r => typeof r !== 'string').map(r => Array.isArray(r[0]) ? r.length : 1);
    if (!n.length) return 'A flow chart needs at least one step.';
    return n.some((k, i) => i && k !== n[i - 1] && k !== 1 && n[i - 1] !== 1) ? 'This step joins two rows with different numbers of boxes, so it has to stay.' : '';
  }

  function flow(spec) {
    const { title, rows, foot, loop } = spec;
    const g = new Drawing(title), left = 16, right = W - 16 - (loop ? 74 : 0);
    let label = null, labelKey = '', prev = null, y0 = null, last = 0;
    rows.forEach((row, ri) => {
      if (typeof row === 'string') { label = row; labelKey = `${ri}`; return; }
      const r = Array.isArray(row[0]) ? row : [row]; // a row is one box [head, text, colour] or a list of them
      const n = r.length, gap = 12, tw = right - left;
      const bw = n > 1 ? (tw - gap * (n - 1)) / n : Math.min(tw, loop ? tw : 470), x0 = n > 1 ? left : left + (tw - bw) / 2;
      const xs = r.map((_, i) => x0 + i * (bw + gap) + bw / 2);
      if (prev) {
        const up = g.y, fan = label && prev.length === 1 && n > 1, dn = g.y + (fan ? 44 : label ? 34 : 24);
        if (prev.length === n) prev.forEach((a, i) => g.arrow(a, up + 2, xs[i], dn - 1));
        else if (prev.length === 1) xs.forEach(b => g.arrow(prev[0] + (b - prev[0]) * .35, up + 2, b, dn - 1));
        else prev.forEach(a => g.arrow(a, up + 2, xs[0] + (a - xs[0]) * .35, dn - 1));
        g.key = labelKey;
        if (fan) {
          const m = (left + right) / 2, w = width(label, 13.5) + 14;
          g.rect(m - w / 2, up + 3, w, 20, '#fff', null, 4); g.t(m, up + 17, label, 13.5, false, SUB, 'middle', true);
        } else if (label) g.t((left + right) / 2 + 12, up + 21, label, 13.5, false, SUB, 'start', true);
        g.key = null; g.y = dn; label = null;
      }
      y0 = y0 || g.y;
      const h = Math.max(...r.map(b => boxHeight(b[0], b[1], bw)));
      r.forEach((b, i) => box(g, xs[i] - bw / 2, g.y, bw, h, b[0], b[1], b[2] || 'blue', 'middle', `${ri}.${i}`));
      g.y += h; prev = xs; last = h;
    });
    if (loop) {
      const x = right + 22, yb = g.y - last / 2, red = C.red[0];
      g.line(`M${right},${yb.toFixed(0)} H${x} V${(y0 + 22).toFixed(0)} H${right + 10}`, red, 2.4); g.arrow(right + 14, y0 + 22, right + 1, y0 + 22, red);
      const m = (yb + y0) / 2, ls = wrap(loop, 13.5, 66, true);
      g.key = 'loop'; ls.forEach((l, i) => g.t(x + 6, m - ls.length * 8 + i * 17, l, 12.5, true, red)); g.key = null;
    }
    return g.save(foot, spec);
  }

  function timeline(spec) {
    const { title, events, foot, lw = 118 } = spec;
    const g = new Drawing(title), x = 16 + lw + 16, dots = [];
    events.forEach(([when, head, text, col], i) => {
      const w = W - 16 - (x + 18), lines = wrap(when, 14.5, lw, true).length, h = Math.max(boxHeight(head, text, w), lines * 18.5 + 12), cy = g.y + h / 2;
      dots.push([cy, col]);
      box(g, x + 18, g.y, w, h, head, text, col, 'start', `${i}`);
      g.key = `${i}.when`; g.para(16 + lw, cy - lines * 9.2, when, lw, 14.5, true, (C[col] || C.blue)[0], 'end'); g.key = null;
      g.y += h + 9;
    });
    g.y -= 9;
    g.o.splice(0, 0, `<path d="M${x},${dots[0][0].toFixed(0)} V${dots[dots.length - 1][0].toFixed(0)}" stroke="#b8c2cf" stroke-width="4"/>`);
    dots.forEach(([cy, col]) => g.circle(x, cy, 8, (C[col] || C.blue)[0], '#fff', 2.5));
    return g.save(foot, spec);
  }

  const draw = spec => spec.kind === 'flow' ? flow(spec) : spec.kind === 'timeline' ? timeline(spec) : '';
  const problem = spec => spec.kind === 'flow' ? flowProblem(spec) : spec.events.length ? '' : 'A timeline needs at least one event.';
  return { W, LINE, width, wrap, draw, problem };
})();
