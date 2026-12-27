// All figures, tables and memory aids of the case-study rationales in one PDF, for the author's offline review.
//   node drafts/build_figures_pdf.js out.pdf      (serve the repo first: python3 -m http.server 8765)
// Order: course, unit, case, screen. A figure used again later is listed there with the number of its first place.
// Do not commit the PDF: rationales give answers away.
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');
const { chromium } = require(execSync('npm root -g').toString().trim() + '/playwright');
const out = process.argv[2], root = path.join(__dirname, '..');
const window = {}; new Function('window', fs.readFileSync(path.join(root, 'cases-data.js'), 'utf8'))(window);
const esc = t => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const unitNo = c => +(/\d+/.exec(c.unit) || [99])[0], caseNo = c => +(/(?:Case Study |CS ?)(\d+)/i.exec(c.title) || [0, 99])[1], umd = c => /Maryland/.test(c.title) ? 1 : 0;
const cases = window.NCLEX_CASES.slice().sort((a, b) => a.course.localeCompare(b.course) || unitNo(a) - unitNo(b) || umd(a) - umd(b) || caseNo(a) - caseNo(b) || a.title.localeCompare(b.title));

(async () => {
  const browser = await chromium.launch(), page = await browser.newPage();
  await page.route(/supabase\.co/, r => r.abort()); await page.goto('http://localhost:8765/?case=none');
  // From each rationale: the pieces in reading order, with the heading in front of a picture.
  const pieces = await page.evaluate(list => list.map(h => {
    const d = document.createElement('div'); d.innerHTML = h; const res = [];
    d.querySelectorAll('figure, table').forEach(e => {
      if (e.closest('figure') && e.tagName === 'TABLE') return;
      const prev = e.previousElementSibling, sib = [];
      if (e.tagName === 'FIGURE') {
        const i = e.querySelector('img'), cap = e.querySelector('figcaption');
        const title = prev && prev.tagName === 'P' && prev.children.length === 1 && prev.firstElementChild.tagName === 'B' && prev.textContent === prev.firstElementChild.textContent ? prev.textContent : '';
        res.push({ kind: /\.jpe?g$/.test(i.getAttribute('src')) ? 'photo' : 'figure', key: i.getAttribute('src'), title, body: `<img src="${i.getAttribute('src')}" alt="">`, cap: cap ? cap.innerHTML : '' });
      } else {
        const title = prev && prev.classList.contains('rationale-table-title') ? prev.textContent : '';
        let n = e.nextElementSibling, note = '', cap = '';
        if (n && n.classList.contains('rationale-table-note')) { note = n.outerHTML; n = n.nextElementSibling; }
        if (n && n.classList.contains('rationale-caption')) cap = n.innerHTML;
        res.push({ kind: 'table', key: title + e.outerHTML + note, title, body: e.outerHTML + note, cap });
      }
    });
    return res;
  }), cases.flatMap(c => c.screens.map(s => s.question.explanation || '')));
  const codes = await page.evaluate(list => list.map(c => itemShortCode(c)), cases.map(({ id, isStandalone }) => ({ id, isStandalone }))).catch(() => null);

  let n = 0, k = 0, again = 0, body = '', group = ''; const first = new Map(), toc = [], none = [], count = { figure: 0, photo: 0, table: 0 };
  cases.forEach((c, ci) => {
    const g = `${c.course} · ${c.unit}`, from = n; let h = '';
    c.screens.forEach((s, i) => pieces[k++].forEach(p => {
      const where = `Screen ${i + 1}`;
      if (first.has(p.key)) { const f = first.get(p.key); again++; h += `<div class="again"><b>${where}:</b> the same ${p.kind} as <a href="#n${f.n}">No. ${f.n}</a>${p.title ? ` (${esc(p.title)})` : ''}, here with the caption: ${p.cap || 'none'}</div>`; return; }
      n++; count[p.kind]++; first.set(p.key, { n });
      h += `<section class="item ${p.kind}" id="n${n}"><div class="bar"><b>No. ${n}</b><span>${where}</span>${p.title ? `<span class="t">${esc(p.title)}</span>` : ''}</div>${p.body}${p.cap ? `<p class="cap">${p.cap}</p>` : ''}<div class="mark"><i></i> Correct as it is <i></i> Change: <u></u></div></section>`;
    }));
    if (!h) { none.push(c.title); return; }
    if (g !== group) { toc.push({ g }); body += `<h1 class="unit">${esc(g)}</h1>`; group = g; }
    toc.push({ t: c.title, id: `c${ci}`, code: codes && codes[ci], r: n > from ? (n === from + 1 ? `${n}` : `${from + 1}–${n}`) : 'repeats only' });
    body += `<h2 id="c${ci}">${esc(c.title)}${codes ? ` <small>${codes[ci]}</small>` : ''}</h2>${h}`;
  });
  const html = pages => `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><base href="http://localhost:8765/"><title>Figures and tables in the case study rationales</title><style>
    @page { size: Letter; margin: 16mm 15mm 16mm; } * { box-sizing: border-box; } body { margin: 0; font: 10.5pt/1.4 Arial, "Liberation Sans", sans-serif; color: #1e293b; -webkit-print-color-adjust: exact; }
    .title { font-size: 21pt; color: #0b2f57; margin: 0 0 6pt; } .lead { margin: 0 0 6pt; } h1.unit { font-size: 16pt; color: #0b2f57; border-bottom: 2pt solid #0b2f57; padding-bottom: 3pt; margin: 0 0 8pt; break-before: page; break-after: avoid; }
    h2 { font-size: 13pt; color: #1d5f9e; margin: 14pt 0 6pt; break-after: avoid; } h2 small { font-weight: 400; color: #475467; font-size: 9.5pt; }
    .item { break-inside: avoid; border: .8pt solid #c4ccd6; border-radius: 5pt; padding: 7pt 9pt; margin: 0 0 11pt; } .item.long { break-inside: auto; }
    .bar { display: flex; gap: 10pt; margin-bottom: 5pt; font-size: 10pt; break-after: avoid; } .bar b { color: #0b2f57; } .bar span { color: #475467; } .bar .t { font-weight: 700; color: #1e293b; }
    .item img { display: block; margin: 0 auto; width: 140mm; height: auto; max-height: 205mm; object-fit: contain; } .photo img { width: auto; max-width: 120mm; max-height: 110mm; }
    table { width: 100%; border-collapse: collapse; font-size: 9.5pt; line-height: 1.35; } tr { break-inside: avoid; } td, th { padding: 4.5pt 6pt !important; } td ul { margin: 0; padding-left: 12pt; }
    .rationale-table-note { margin: 5pt 0 0; padding: 5pt 8pt; border-left: 2.5pt solid #1d5f9e; background: #f3f6f9; } .cap { margin: 5pt 0 0; font-size: 9.5pt; color: #475467; }
    .mark { margin-top: 6pt; font-size: 9pt; color: #475467; display: flex; align-items: center; gap: 5pt; break-before: avoid; } .mark i { width: 9pt; height: 9pt; border: .8pt solid #667085; } .mark i + i, .mark i:nth-of-type(2) { margin-left: 10pt; } .mark u { flex: 1; border-bottom: .8pt solid #98a2b3; text-decoration: none; height: 11pt; }
    .again { margin: 0 0 9pt; padding: 5pt 9pt; background: #f3f5f7; border-radius: 4pt; font-size: 9.5pt; break-inside: avoid; }
    a { color: #1d5f9e; } .toc { width: 100%; font-size: 9.5pt; } .toc td, .toc th { padding: 2.2pt 4pt !important; border-bottom: .5pt solid #e4e7ec; text-align: left; } .toc td.g { text-align: left !important; font-weight: 700; color: #0b2f57; padding-top: 8pt !important; break-after: avoid; } .toc td:last-child, .toc th:last-child, .toc td:nth-child(3), .toc th:nth-child(3) { text-align: right; white-space: nowrap; } .toc a { text-decoration: none; color: #1e293b; }
  </style></head><body><p class="title">Figures and tables in the case study rationales</p>
  <p class="lead">For the author's review. From the question bank on ${new Date().toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' })}: ${count.figure} drawings and flow charts, ${count.photo} photographs, and ${count.table} tables and memory aids. Figures that return in another case are shown once (${again} repeats are listed in their place).</p>
  <p class="lead">Each piece has a number, so a change can be requested as “No. 57: …”. To change the words yourself: open the case in the studio, go to the screen, and use the rationale box (tables) or “Edit figure text” (drawings). Please do not share this file with students: the figures give answers away.</p>
  <table class="toc"><tr><th>Case study</th><th>Code</th><th>No.</th><th>Page</th></tr>${toc.map(t => t.g ? `<tr><td class="g" colspan="4">${esc(t.g)}</td></tr>` : `<tr><td><a href="#${t.id}">${esc(t.t)}</a></td><td>${t.code || ''}</td><td>${t.r}</td><td>${pages[t.id] || '000'}</td></tr>`).join('')}</table>${none.length ? `<p class="lead" style="margin-top:8pt">No figures: ${esc(none.join('; '))}.</p>` : ''}${body}</body></html>`;
  let doc = ''; const p = await browser.newPage(); await p.route('**/figures-review', r => r.fulfill({ contentType: 'text/html; charset=utf-8', body: doc }));
  const print = async pages => {
    doc = html(pages); await p.goto('http://localhost:8765/figures-review', { waitUntil: 'load' });
    await p.evaluate(async () => { await document.fonts.ready; const bad = [...document.images].filter(i => !i.complete || !i.naturalWidth); if (bad.length) throw new Error('pictures missing: ' + bad.map(i => i.src).join(', ')); });
    await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#667085">Figures and tables in the case study rationales · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>' });
  };
  await print({});
  const text = execSync(`pdftotext -layout "${out}" -`, { maxBuffer: 1e9 }).toString().split('\f'), pages = {}; let at = 0;
  const flat = text.map(t => t.replace(/\s+/g, ' ')); while (flat[at].includes(' 000')) at++; // after the contents
  toc.filter(t => t.t).forEach(t => { const want = `${t.t}${t.code ? ` ${t.code}` : ''}`.replace(/\s+/g, ' '); let i = at; while (i < flat.length && !flat[i].includes(want)) i++; if (i === flat.length) throw new Error('heading not found: ' + want); at = i; pages[t.id] = i + 1; });
  await print(pages); await browser.close();
  console.log(count, 'repeats', again, 'pages', text.length - 1, 'cases', toc.filter(t => t.t).length, 'none:', none.join('; '));
})().catch(e => { console.error(e); process.exit(1); });
