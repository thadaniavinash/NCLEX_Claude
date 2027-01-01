/* A small PDF writer for the submission file (Stage 6). No library: Helvetica and Helvetica-Bold (the standard
   PDF fonts, WinAnsi encoding, so nothing is embedded), text that wraps, simple tables, page numbers, and a
   file attachment (the submission data as JSON, an ordinary PDF attachment that viewers list and that
   readSubmissionFile() finds again). Characters outside WinAnsi are written in plain form (SpO₂ → SpO2,
   ≥ → >=, 10⁹ → 10^9).

   Units are PDF points (1/72 inch); the page is US Letter, used in Canada. */

const PDF_WIDTHS = {
  R: [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556, 1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556, 333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584, 761, 556, 0, 222, 556, 333, 1000, 556, 556, 333, 1000, 667, 333, 1000, 0, 611, 0, 0, 222, 222, 333, 333, 350, 556, 1000, 333, 1000, 500, 333, 944, 0, 500, 667, 278, 333, 556, 556, 556, 556, 260, 556, 333, 737, 370, 556, 584, 333, 737, 333, 400, 584, 333, 333, 333, 556, 537, 278, 333, 333, 365, 556, 834, 834, 834, 611, 667, 667, 667, 667, 667, 667, 1000, 722, 667, 667, 667, 667, 278, 278, 278, 278, 722, 722, 778, 778, 778, 778, 778, 584, 778, 722, 722, 722, 722, 667, 667, 611, 556, 556, 556, 556, 556, 556, 889, 500, 556, 556, 556, 556, 278, 278, 278, 278, 556, 556, 556, 556, 556, 556, 556, 584, 611, 556, 556, 556, 556, 500, 556, 500],
  B: [278, 333, 474, 556, 556, 889, 722, 238, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 333, 333, 584, 584, 584, 611, 975, 722, 722, 722, 722, 667, 611, 778, 722, 278, 556, 722, 611, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 333, 278, 333, 584, 556, 333, 556, 611, 556, 611, 556, 333, 611, 611, 278, 278, 556, 278, 889, 611, 611, 611, 611, 389, 556, 333, 611, 556, 778, 556, 556, 500, 389, 280, 389, 584, 761, 556, 0, 278, 556, 500, 1000, 556, 556, 333, 1000, 667, 333, 1000, 0, 611, 0, 0, 278, 278, 500, 500, 350, 556, 1000, 333, 1000, 556, 333, 944, 0, 500, 667, 278, 333, 556, 556, 556, 556, 280, 556, 333, 737, 370, 556, 584, 333, 737, 333, 400, 584, 333, 333, 333, 611, 556, 278, 333, 333, 365, 556, 834, 834, 834, 611, 722, 722, 722, 722, 722, 722, 1000, 722, 667, 667, 667, 667, 278, 278, 278, 278, 722, 722, 778, 778, 778, 778, 778, 584, 778, 722, 722, 722, 722, 667, 667, 611, 556, 556, 556, 556, 556, 556, 889, 556, 556, 556, 556, 556, 278, 278, 278, 278, 611, 611, 611, 611, 611, 611, 611, 584, 611, 611, 611, 611, 611, 556, 611, 556]
};

const PDF_CP1252 = { 0x20AC: 0x80, 0x201A: 0x82, 0x0192: 0x83, 0x201E: 0x84, 0x2026: 0x85, 0x2020: 0x86, 0x2021: 0x87, 0x02C6: 0x88, 0x2030: 0x89,
  0x0160: 0x8A, 0x2039: 0x8B, 0x0152: 0x8C, 0x017D: 0x8E, 0x2018: 0x91, 0x2019: 0x92, 0x201C: 0x93, 0x201D: 0x94, 0x2022: 0x95, 0x2013: 0x96,
  0x2014: 0x97, 0x02DC: 0x98, 0x2122: 0x99, 0x0161: 0x9A, 0x203A: 0x9B, 0x0153: 0x9C, 0x017E: 0x9E, 0x0178: 0x9F };
const PDF_PLAIN = { '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9',
  '⁰': '^0', '⁴': '^4', '⁵': '^5', '⁶': '^6', '⁷': '^7', '⁸': '^8', '⁹': '^9', '≤': '<=', '≥': '>=', '→': '->', '←': '<-',
  '↑': 'up', '↓': 'down', '≈': '~', '−': '-', '✓': 'yes', '✗': 'no', ' ': ' ', ' ': ' ', '‑': '-' };

// A string whose characters are WinAnsi bytes (0–255).
function pdfWinAnsi(text) {
  let out = '';
  for (const ch of String(text == null ? '' : text)) {
    const c = ch.codePointAt(0);
    if (c === 9) out += '    ';
    else if (c >= 32 && c < 127) out += ch;
    else if (c >= 0xA0 && c <= 0xFF) out += String.fromCharCode(c);
    else if (PDF_CP1252[c]) out += String.fromCharCode(PDF_CP1252[c]);
    else if (PDF_PLAIN[ch]) out += PDF_PLAIN[ch];
    else if (c >= 0x300 && c < 0x370) continue; // combining marks
    else out += '?';
  }
  return out;
}

function pdfTextWidth(win, font, size) {
  const w = PDF_WIDTHS[font];
  let sum = 0;
  for (let i = 0; i < win.length; i++) { const c = win.charCodeAt(i); sum += c >= 32 ? (w[c - 32] || 556) : 0; }
  return sum * size / 1000;
}

function pdfString(win) {
  return '(' + win.replace(/\\/g, '\\\\').replace(/\(/g, '\\(').replace(/\)/g, '\\)') + ')';
}

// UTF-8 bytes of a string, as a "byte string" (one character per byte).
function pdfUtf8Bytes(text) {
  const bytes = new TextEncoder().encode(text);
  let out = '';
  for (let i = 0; i < bytes.length; i += 8192) out += String.fromCharCode.apply(null, bytes.subarray(i, i + 8192));
  return out;
}

class PdfDoc {
  constructor(opts = {}) {
    this.W = 612; this.H = 792; this.M = 54; this.top = 742; this.bottom = 64;
    this.pages = [];
    this.title = opts.title || 'Document';
    this.footer = opts.footer || '';
    this.attachments = [];
    this.newPage();
  }

  newPage() {
    this.ops = [];
    this.pages.push(this.ops);
    this.y = this.top;
  }

  ensure(h) { if (this.y - h < this.bottom) this.newPage(); }
  space(h) { this.y -= h; }

  draw(win, x, y, font, size, color) {
    const [r, g, b] = color || [0.1, 0.12, 0.16];
    this.ops.push(`BT ${r} ${g} ${b} rg /F${font === 'B' ? 2 : 1} ${size} Tf ${x.toFixed(2)} ${y.toFixed(2)} Td ${pdfString(win)} Tj ET`);
  }

  rect(x, y, w, h, color) {
    const [r, g, b] = color;
    this.ops.push(`${r} ${g} ${b} rg ${x.toFixed(2)} ${y.toFixed(2)} ${w.toFixed(2)} ${h.toFixed(2)} re f`);
  }

  line(x1, y1, x2, y2, color, width) {
    const [r, g, b] = color || [0.8, 0.83, 0.87];
    this.ops.push(`${r} ${g} ${b} RG ${width || 0.6} w ${x1.toFixed(2)} ${y1.toFixed(2)} m ${x2.toFixed(2)} ${y2.toFixed(2)} l S`);
  }

  // Lines of WinAnsi text that fit the width (paragraph breaks kept; long words broken).
  wrap(text, width, font, size) {
    const out = [];
    String(text == null ? '' : text).split('\n').forEach(para => {
      const words = pdfWinAnsi(para).split(' ');
      let line = '';
      words.forEach(word => {
        let w = word;
        while (pdfTextWidth(w, font, size) > width) { // a word longer than the line
          let n = w.length;
          while (n > 1 && pdfTextWidth(w.slice(0, n), font, size) > width) n--;
          if (line) { out.push(line); line = ''; }
          out.push(w.slice(0, n));
          w = w.slice(n);
        }
        const next = line ? `${line} ${w}` : w;
        if (pdfTextWidth(next, font, size) <= width) line = next;
        else { out.push(line); line = w; }
      });
      out.push(line);
    });
    return out;
  }

  // A paragraph. opts: size, bold, color, indent, after (space below), lead (line height factor).
  text(text, opts = {}) {
    const size = opts.size || 10;
    const font = opts.bold ? 'B' : 'R';
    const x = this.M + (opts.indent || 0);
    const lead = size * (opts.lead || 1.32);
    this.wrap(text, this.W - this.M - x, font, size).forEach(l => {
      this.ensure(lead);
      this.y -= lead;
      this.draw(l, x, this.y + size * 0.28, font, size, opts.color);
    });
    this.y -= opts.after == null ? 4 : opts.after;
  }

  heading(text, level = 1) {
    const size = level === 1 ? 17 : level === 2 ? 13 : 11;
    this.ensure(size * 3.2);
    this.y -= level === 1 ? 6 : 10;
    this.text(text, { size, bold: true, color: level === 1 ? [0.05, 0.29, 0.47] : [0.1, 0.12, 0.16], after: level === 1 ? 6 : 3 });
    if (level <= 2) { this.line(this.M, this.y + 2, this.W - this.M, this.y + 2, level === 1 ? [0.09, 0.43, 0.66] : [0.82, 0.85, 0.89], level === 1 ? 1.2 : 0.6); this.y -= 6; }
  }

  // A table. cols: [{ title, width (fraction) }]; rows: [[cell text]] or { cells, bold, fill }.
  table(cols, rows, opts = {}) {
    const size = opts.size || 9;
    const lead = size * 1.3;
    const pad = 4;
    const total = this.W - 2 * this.M;
    const xs = [];
    let acc = this.M;
    cols.forEach(c => { xs.push(acc); acc += c.width * total; });
    const ws = cols.map(c => c.width * total);
    const layout = (cells, bold) => cells.map((c, i) => this.wrap(c, ws[i] - 2 * pad, bold || (i === 0 && opts.firstBold) ? 'B' : 'R', size));
    const drawRow = (lines, h, bold, fill) => {
      if (fill) this.rect(this.M, this.y - h, total, h, fill);
      lines.forEach((ls, i) => ls.forEach((l, j) => this.draw(l, xs[i] + pad, this.y - pad - (j + 1) * lead + size * 0.3, bold || (i === 0 && opts.firstBold) ? 'B' : 'R', size, opts.colors && opts.colors[i])));
      this.y -= h;
      this.line(this.M, this.y, this.M + total, this.y);
    };
    const head = layout(cols.map(c => c.title), true);
    const headH = Math.max(...head.map(l => l.length)) * lead + 2 * pad;
    const drawHead = () => { drawRow(head, headH, true, [0.93, 0.95, 0.97]); };
    this.ensure(headH + lead * 2 + 2 * pad);
    drawHead();
    rows.forEach(row => {
      const r = Array.isArray(row) ? { cells: row } : row;
      const lines = layout(r.cells, r.bold);
      const h = Math.max(1, ...lines.map(l => l.length)) * lead + 2 * pad;
      if (this.y - h < this.bottom) { this.newPage(); drawHead(); }
      drawRow(lines, h, r.bold, r.fill);
    });
    this.y -= opts.after == null ? 10 : opts.after;
  }

  // Label: value pairs in two columns.
  pairs(list, opts = {}) {
    const size = opts.size || 10;
    const lw = opts.labelWidth || 130;
    const lead = size * 1.32;
    list.filter(p => p && p[1] != null && p[1] !== '').forEach(([label, value]) => {
      const lines = this.wrap(value, this.W - 2 * this.M - lw, 'R', size);
      const labelLines = this.wrap(label, lw - 8, 'B', size);
      const n = Math.max(lines.length, labelLines.length);
      if (this.y - lead * Math.min(n, 3) < this.bottom) this.newPage();
      for (let i = 0; i < n; i++) {
        if (this.y - lead < this.bottom) this.newPage();
        this.y -= lead;
        if (labelLines[i]) this.draw(labelLines[i], this.M, this.y + size * 0.28, 'B', size, [0.28, 0.33, 0.41]);
        if (lines[i]) this.draw(lines[i], this.M + lw, this.y + size * 0.28, 'R', size);
      }
      this.y -= 3;
    });
    this.y -= opts.after == null ? 6 : opts.after;
  }

  attach(name, text, mime, description) {
    this.attachments.push({ name, bytes: pdfUtf8Bytes(text), mime, description });
  }

  // The finished file as bytes.
  output() {
    const objs = []; // byte strings, object n at index n-1
    const add = body => { objs.push(body); return objs.length; };
    const catalog = add(null);
    const pagesObj = add(null);
    const f1 = add('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>');
    const f2 = add('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>');
    const n = this.pages.length;
    const kids = [];
    this.pages.forEach((ops, i) => {
      const foot = [];
      const fy = 34;
      const left = pdfWinAnsi(this.footer);
      const right = pdfWinAnsi(`Page ${i + 1} of ${n}`);
      foot.push(`0.82 0.85 0.89 RG 0.6 w ${this.M} ${fy + 12} m ${this.W - this.M} ${fy + 12} l S`);
      foot.push(`BT 0.39 0.45 0.55 rg /F1 8 Tf ${this.M} ${fy} Td ${pdfString(left)} Tj ET`);
      foot.push(`BT 0.39 0.45 0.55 rg /F1 8 Tf ${(this.W - this.M - pdfTextWidth(right, 'R', 8)).toFixed(2)} ${fy} Td ${pdfString(right)} Tj ET`);
      const stream = ops.concat(foot).join('\n');
      const content = add(`<< /Length ${stream.length} >>\nstream\n${stream}\nendstream`);
      kids.push(add(`<< /Type /Page /Parent ${pagesObj} 0 R /MediaBox [0 0 ${this.W} ${this.H}] /Resources << /Font << /F1 ${f1} 0 R /F2 ${f2} 0 R >> >> /Contents ${content} 0 R >>`));
    });
    objs[pagesObj - 1] = `<< /Type /Pages /Kids [${kids.map(k => `${k} 0 R`).join(' ')}] /Count ${n} >>`;
    const names = this.attachments.map(a => {
      const ef = add(`<< /Type /EmbeddedFile /Subtype /${a.mime.replace('/', '#2F')} /Params << /Size ${a.bytes.length} >> /Length ${a.bytes.length} >>\nstream\n${a.bytes}\nendstream`);
      const spec = add(`<< /Type /Filespec /F ${pdfString(pdfWinAnsi(a.name))} /UF ${pdfString(pdfWinAnsi(a.name))} /Desc ${pdfString(pdfWinAnsi(a.description || ''))} /EF << /F ${ef} 0 R >> >>`);
      return `${pdfString(pdfWinAnsi(a.name))} ${spec} 0 R`;
    });
    objs[catalog - 1] = `<< /Type /Catalog /Pages ${pagesObj} 0 R${names.length ? ` /Names << /EmbeddedFiles << /Names [${names.join(' ')}] >> >>` : ''} >>`;
    const d = new Date();
    const pad = v => String(v).padStart(2, '0');
    const info = add(`<< /Title ${pdfString(pdfWinAnsi(this.title))} /Producer (Virtual Experiential Learning for Nurses) /CreationDate (D:${d.getUTCFullYear()}${pad(d.getUTCMonth() + 1)}${pad(d.getUTCDate())}${pad(d.getUTCHours())}${pad(d.getUTCMinutes())}${pad(d.getUTCSeconds())}Z) >>`);
    let out = '%PDF-1.7\n%\xE2\xE3\xCF\xD3\n';
    const offsets = [];
    objs.forEach((body, i) => { offsets.push(out.length); out += `${i + 1} 0 obj\n${body}\nendobj\n`; });
    const xref = out.length;
    out += `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n${offsets.map(o => `${String(o).padStart(10, '0')} 00000 n \n`).join('')}`;
    out += `trailer\n<< /Size ${objs.length + 1} /Root ${catalog} 0 R /Info ${info} 0 R >>\nstartxref\n${xref}\n%%EOF\n`;
    const bytes = new Uint8Array(out.length);
    for (let i = 0; i < out.length; i++) bytes[i] = out.charCodeAt(i) & 0xFF;
    return bytes;
  }
}

/* ---------- Reading the attachment back (instructor review) ---------- */
function pdfBytesToString(bytes) {
  let out = '';
  for (let i = 0; i < bytes.length; i += 8192) out += String.fromCharCode.apply(null, bytes.subarray(i, i + 8192));
  return out;
}

async function pdfInflate(byteString) {
  const bytes = Uint8Array.from(byteString, c => c.charCodeAt(0));
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate'));
  return new Uint8Array(await new Response(stream).arrayBuffer());
}

// The JSON texts of every embedded file in a PDF (a viewer that saves the file again may compress them).
async function pdfEmbeddedTexts(buffer) {
  const s = pdfBytesToString(new Uint8Array(buffer));
  const out = [];
  const re = /\/Type\s*\/EmbeddedFile\b/g;
  let m;
  while ((m = re.exec(s))) {
    const dictStart = s.lastIndexOf('obj', m.index);
    const streamAt = s.indexOf('stream', m.index);
    if (dictStart < 0 || streamAt < 0) continue;
    const dict = s.slice(dictStart, streamAt);
    let start = streamAt + 6;
    if (s[start] === '\r') start++;
    if (s[start] === '\n') start++;
    const len = /\/Length\s+(\d+)(\s+\d+\s+R)?/.exec(dict);
    let end = len && !len[2] ? start + Number(len[1]) : s.indexOf('endstream', start);
    if (end < 0) continue;
    if (!(len && !len[2])) { while (end > start && (s[end - 1] === '\n' || s[end - 1] === '\r')) end--; }
    let raw = s.slice(start, end);
    try {
      let bytes;
      if (/\/Filter\s*\/FlateDecode/.test(dict)) bytes = await pdfInflate(raw);
      else bytes = Uint8Array.from(raw, c => c.charCodeAt(0));
      out.push(new TextDecoder('utf-8').decode(bytes));
    } catch (e) { /* not readable: skip */ }
  }
  return out;
}
