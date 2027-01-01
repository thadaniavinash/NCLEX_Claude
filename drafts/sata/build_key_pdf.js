// Answer key of a question set, for the author only (never commit the PDF): node drafts/sata/build_key_pdf.js <set.json> <out.pdf>
const fs = require('fs'), path = require('path');
let pw; try { pw = require('playwright'); } catch { pw = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright'); }
const [src, out] = process.argv.slice(2), root = path.join(__dirname, '..', '..');
const items = JSON.parse(fs.readFileSync(src, 'utf8'));
const inline = h => h.replace(/src="(files\/rationale\/[^"]+\.svg)"/g, (m, f) => `src="data:image/svg+xml;base64,${fs.readFileSync(path.join(root, f)).toString('base64')}"`);
let last = '';
const body = items.map((it, i) => { const q = it.screens[0].question, o = it.set.outcome; const head = o === last ? '' : `<h2>${o}</h2>`; last = o;
  return `<section>${head}<div class="q"><h3>${i + 1}. ${it.title.replace(/^.*?: /, '')}</h3><p>${q.preamble} ${q.stem}</p>${q.questionImage ? `<p><img style="width:520px;border:1px solid #cbd5e1" src="data:image/svg+xml;base64,${fs.readFileSync(path.join(root, q.questionImage)).toString('base64')}"></p>` : ''}${it.screens[0].leftContent.tabs.map(t => `<p><b>${t.title}</b></p>${t.content}`).join('')}<ol>${q.options.map(x => `<li class="${x.correct ? 'ok' : ''}">${x.correct ? '✓ ' : ''}${x.text}</li>`).join('')}</ol></div><div class="r">${inline(q.explanation)}</div></section>`; }).join('');
const css = `body{font:10pt/1.45 Arial,sans-serif;color:#1e293b;margin:0}h1{font-size:19pt;color:#0b2f57;margin:0 0 4px}h2{font-size:13pt;color:#fff;background:#0b2f57;padding:5px 10px;margin:0 0 8px}h3{font-size:11.5pt;margin:0 0 4px;color:#0b2f57}
section{margin-top:20px}.q{break-inside:avoid;border:1px solid #cbd5e1;padding:8px 12px}.q ol{margin:4px 0}.ok{font-weight:bold;color:#166534}h2{break-after:avoid}.r{padding:2px 12px}.r p{margin:5px 0}.r ul{margin:2px 0;padding-left:18px}
figure{margin:8px 0;break-inside:avoid}figure img{width:420px;max-width:100%}table{border-collapse:collapse;break-inside:avoid}.rationale-strategy{border-left:3px solid #059669;background:#ecfdf5;padding:5px 8px}.rationale-caption,figcaption{color:#64748b;font-size:9pt}tr{break-inside:avoid}`;
(async () => { const b = await pw.chromium.launch(), p = await b.newPage();
  await p.setContent(`<style>${css}</style><h1>${items[0].course} ${items[0].unit}</h1><p>SATA questions: answer key and rationales. ${items.length} questions. For the author only.</p>${body}`);
  await p.pdf({ path: out, format: 'Letter', margin: { top: '14mm', bottom: '16mm', left: '14mm', right: '14mm' }, printBackground: true, displayHeaderFooter: true, headerTemplate: '<i></i>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#64748b"><span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  await b.close(); })();
