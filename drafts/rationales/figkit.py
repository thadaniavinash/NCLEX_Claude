"""Learning aids for rationales (user request, 27 Dec 2026): review every case study's rationales and ADD illustrations, flow charts,
comparisons or mnemonics where they teach. Nothing that was in a rationale is ever removed or reworded.

Diagrams are original SVGs, 600 px wide, Arial, white background, in files/rationale/. Each unit has a script here (u1017_1.py, ...):
    add(case id, screen number, html, ...)   text and figures put after the existing rationale
    done('1017_unit1')                       writes drafts/rationales_<name>_patch.json ([{row, id, path, before, after}])
"--apply" also writes cases-data.js (local testing only). Publish with the workflow: patch, then download.
"""
import html, json, math, os, sys
from PIL import ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import bank  # noqa: E402
OUT = os.path.join(ROOT, 'files', 'rationale')
W = 600
# name: (strong, light fill, border, text on light)
C = {'navy': ('#0b2f57', '#eaf1f8', '#b9cde2'), 'blue': ('#1d5f9e', '#e8f2fb', '#b5d2ec'), 'teal': ('#0f6b66', '#e6f5f3', '#a9d8d3'),
     'green': ('#2b6b36', '#e9f6eb', '#b3dcba'), 'amber': ('#8a5200', '#fdf3e0', '#efcf95'), 'red': ('#a32020', '#fdecec', '#f0b9b9'),
     'purple': ('#5b3a8c', '#f2ecfa', '#d0bfea'), 'grey': ('#475467', '#f3f5f7', '#d0d5dd')}
INK, SUB = '#101828', '#3f4a5a'
_f = {}
def width(t, s, b=False):
    k = (s, b)
    if k not in _f:
        _f[k] = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf' % ('Bold' if b else 'Regular'), s * 4)
    return _f[k].getlength(t) / 4
def wrap(t, s, w, b=False):
    out = []
    for para in str(t).split('\n'):
        cur = ''
        for word in para.split(' '):
            n = (cur + ' ' + word).strip()
            if cur and width(n, s, b) > w: out.append(cur); cur = word
            else: cur = n
        out.append(cur)
    return out
class Svg:
    def __init__(s, title, w=W):
        s.o, s.w, s.y = [], w, 0
        if title:
            for ln in wrap(title, 19, w - 32, True): s.y += 25; s.t(16, s.y, ln, 19, True, C['navy'][0])
            s.y += 14
        else: s.y = 12
    def t(s, x, y, t, size=15, b=False, c=INK, a='start', it=False):
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"' + (' font-weight="700"' if b else '') + (' font-style="italic"' if it else '')
                   + (f' text-anchor="{a}"' if a != 'start' else '') + f' fill="{c}">{html.escape(t, quote=False)}</text>')
    def rect(s, x, y, w, h, f, st=None, r=7, sw=1.2): s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + '/>')
    def line(s, d, c='#667085', w=2, dash=None, fill='none'): s.o.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def arrow(s, x1, y1, x2, y2, c='#667085', w=2.4, h=9):
        a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
        s.line(f'M{x1:.1f},{y1:.1f} L{bx:.1f},{by:.1f}', c, w)
        s.o.append(f'<path d="M{x2:.1f},{y2:.1f} L{bx + h * .55 * math.sin(a):.1f},{by - h * .55 * math.cos(a):.1f} L{bx - h * .55 * math.sin(a):.1f},{by + h * .55 * math.cos(a):.1f} Z" fill="{c}"/>')
    def circle(s, x, y, r, f, st=None, sw=1.5): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + '/>')
    def para(s, x, y, t, w, size=15, b=False, c=INK, a='start', lh=1.27):
        """Wrapped text; y is the top. Returns the bottom."""
        for ln in wrap(t, size, w, b): y += size * lh; s.t(x, y - size * .22, ln, size, b, c, a)
        return y
    def foot(s, t):
        if t:
            s.y += 10; h = len(wrap(t, 15, s.w - 60)) * 19 + 16
            s.rect(16, s.y, s.w - 32, h, C['navy'][1], C['navy'][2]); s.para(30, s.y + 7, t, s.w - 60, 15, False, C['navy'][0]); s.y += h
    def save(s, name, foot=None):
        s.foot(foot); h = math.ceil(s.y + 14)
        open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {h}" width="{s.w}" height="{h}" font-family="Arial, Helvetica, sans-serif"><rect width="{s.w}" height="{h}" fill="#fff"/>' + _meta + ''.join(s.o) + '</svg>\n')
        return name
def _boxh(head, sub, w, hs=15.5, ss=14):
    return (len(wrap(head, hs, w - 22, True)) * hs * 1.27 if head else 0) + (len(wrap(sub, ss, w - 22)) * ss * 1.27 + (2 if head else 0) if sub else 0) + 18
def _box(g, x, y, w, h, head, sub, col, a='middle', hs=15.5, ss=14, strong=False):
    st, li, bo = C[col]; g.rect(x, y, w, h, st if strong else li, st if strong else bo)
    yy = y + (h - _boxh(head, sub, w, hs, ss)) / 2 + 8; tx = x + w / 2 if a == 'middle' else x + 11
    if head: yy = g.para(tx, yy, head, w - 22, hs, True, '#fff' if strong else st, a) + 2
    if sub: g.para(tx, yy, sub, w - 22, ss, False, '#fff' if strong else SUB, a)
def flow(name, title, rows, foot=None, loop=None):
    """rows: each row is a box (head, sub, colour) or a list of boxes side by side; a string is the label of the next arrow."""
    g = Svg(title); left = 16; right = W - 16 - (74 if loop else 0); label = None; prev = None; y0 = None
    for r in rows:
        if isinstance(r, str): label = r; continue
        r = r if isinstance(r, list) else [r]; n = len(r); gap = 12; tw = right - left
        bw = (tw - gap * (n - 1)) / n if n > 1 else min(tw, 470 if not loop else tw); x0 = left if n > 1 else left + (tw - bw) / 2
        xs = [x0 + i * (bw + gap) + bw / 2 for i in range(n)]
        if prev:
            up, dn = g.y, g.y + (44 if label and len(prev) == 1 and n > 1 else 34 if label else 24)
            assert len(prev) == n or 1 in (len(prev), n), 'arrows: rows of different sizes'
            if len(prev) == n: [g.arrow(a, up + 2, b, dn - 1) for a, b in zip(prev, xs)]
            elif len(prev) == 1: [g.arrow(prev[0] + (b - prev[0]) * .35, up + 2, b, dn - 1) for b in xs]
            else: [g.arrow(a, up + 2, xs[0] + (a - xs[0]) * .35, dn - 1) for a in prev]
            if label and len(prev) == 1 and n > 1: m = (left + right) / 2; w = width(label, 13.5) + 14; g.rect(m - w / 2, up + 3, w, 20, '#fff', None, 4); g.t(m, up + 17, label, 13.5, False, SUB, 'middle', True)
            elif label: g.t((left + right) / 2 + 12, up + 21, label, 13.5, False, SUB, 'start', True)
            g.y = dn; label = None
        y0 = y0 or g.y; h = max(_boxh(b[0], b[1], bw) for b in r)
        for b, x in zip(r, xs): _box(g, x - bw / 2, g.y, bw, h, b[0], b[1], b[2] if len(b) > 2 else 'blue')
        g.y += h; prev = xs; last = h
    if loop:
        x = right + 22; yb = g.y - last / 2; g.line(f'M{right},{yb:.0f} H{x} V{y0 + 22:.0f} H{right + 10}', C['red'][0], 2.4); g.arrow(right + 14, y0 + 22, right + 1, y0 + 22, C['red'][0])
        m = (yb + y0) / 2; ls = wrap(loop, 13.5, 66, True)
        for i, l in enumerate(ls): g.t(x + 6, m - len(ls) * 8 + i * 17, l, 12.5, True, C['red'][0])
    return g.save(name, foot)
def compare(name, title, cols, foot=None, size=14.5):
    """cols: (heading, subheading, colour, [bullets])"""
    g = Svg(title); n = len(cols); gap = 12; w = (W - 32 - gap * (n - 1)) / n
    hh = max(_boxh(c[0], c[1], w) for c in cols)
    def bh(b): return len(wrap(b, size, w - 34)) * size * 1.27 + 6
    bb = max(sum(bh(b) for b in c[3]) for c in cols) + 16; y = g.y
    for i, (h, sub, col, bl) in enumerate(cols):
        x = 16 + i * (w + gap); st, li, bo = C[col]
        g.rect(x, y, w, hh + bb, li, bo); _box(g, x, y, w, hh, h, sub, col, strong=True); yy = y + hh + 8
        for b in bl: g.circle(x + 13, yy + size * .72, 2.6, st); g.para(x + 23, yy, b, w - 34, size, False, INK); yy += bh(b)
    g.y = y + hh + bb; return g.save(name, foot)
def table(name, title, head, rows, foot=None, widths=None, colors=None, size=14):
    """head: column names (first may be ''); rows: lists of cells; first cell is the row name."""
    g = Svg(title); n = len(head); widths = widths or [1] * n; k = (W - 32) / sum(widths); ws = [w * k for w in widths]; xs = [16 + sum(ws[:i]) for i in range(n)]
    hh = max(len(wrap(h, size, w - 16, True)) for h, w in zip(head, ws)) * size * 1.27 + 14; y = g.y; colors = colors or ['navy'] * n
    for h, x, w, c in zip(head, xs, ws, colors): g.rect(x, y, w, hh, C[c][0], '#fff', 0); g.para(x + 8, y + 6, h, w - 16, size, True, '#fff')
    y += hh
    for i, r in enumerate(rows):
        h = max(len(wrap(c, size, w - 16, j == 0)) for j, (c, w) in enumerate(zip(r, ws))) * size * 1.27 + 13
        for j, (c, x, w) in enumerate(zip(r, xs, ws)):
            g.rect(x, y, w, h, '#f3f5f7' if j == 0 else ('#fff' if i % 2 else '#fafbfc'), '#d0d5dd', 0, .8); g.para(x + 8, y + 6, c, w - 16, size, j == 0, C[colors[j]][0] if j == 0 else INK)
        y += h
    g.y = y; return g.save(name, foot)
def mnemonic(name, title, letters, foot=None, col='blue'):
    """letters: (letter, word, meaning)"""
    g = Svg(title); st, li, bo = C[col]; tw = max(38, max(width(l[0], 22, True) for l in letters) + 18)
    for l, word, mean in letters:
        w = W - 32 - tw - 12; h = max(40, _boxh(word, mean, w)); g.rect(16, g.y, W - 32, h, li, bo); g.rect(16, g.y, tw, h, st)
        g.t(16 + tw / 2, g.y + h / 2 + 8, l, 22, True, '#fff', 'middle'); _box2 = g.y + (h - _boxh(word, mean, w)) / 2 + 8
        yy = g.para(16 + tw + 12, _box2, word, w - 10, 15.5, True, st) + (2 if mean else 0)
        if mean: g.para(16 + tw + 12, yy, mean, w - 10, 14, False, SUB)
        g.y += h + 6
    g.y -= 6; return g.save(name, foot)
def timeline(name, title, events, foot=None, lw=118):
    """events: (when, heading, text, colour), top to bottom"""
    g = Svg(title); x = 16 + lw + 16; ys = []
    for when, head, txt, col in events:
        w = W - 16 - (x + 18); h = max(_boxh(head, txt, w), len(wrap(when, 14.5, lw, True)) * 18.5 + 12); cy = g.y + h / 2; ys.append((cy, col))
        _box(g, x + 18, g.y, w, h, head, txt, col, 'start'); n = len(wrap(when, 14.5, lw, True))
        g.para(16 + lw, cy - n * 9.2, when, lw, 14.5, True, C[col][0], 'end'); g.y += h + 9
    g.y -= 9; g.o.insert(0, f'<path d="M{x},{ys[0][0]:.0f} V{ys[-1][0]:.0f}" stroke="#b8c2cf" stroke-width="4"/>')
    for cy, col in ys: g.circle(x, cy, 8, C[col][0], '#fff', 2.5)
    return g.save(name, foot)
def chart(name, title, xlabels, series, ylab, ymin, ymax, band=None, foot=None, h=230, fmt='{:g}'):
    """series: (name, colour, [values]); band: (low, high, label) is the reference range"""
    g = Svg(title); x0, x1, y0 = 58, W - 30, g.y + 24; y1 = y0 + h; X = lambda i: x0 + 30 + (x1 - x0 - 60) * (i / max(1, len(xlabels) - 1)); Y = lambda v: y1 - (v - ymin) / (ymax - ymin) * h
    g.t(16, g.y + 10, ylab, 13.5, True, SUB)
    if band: g.rect(x0, Y(band[1]), x1 - x0, Y(band[0]) - Y(band[1]), '#dff3e3', None, 0); g.t(x1 - 6, Y(band[1]) + 16, band[2], 13, False, C['green'][0], 'end')
    for i in range(5): v = ymin + (ymax - ymin) * i / 4; g.line(f'M{x0},{Y(v):.1f} H{x1}', '#e4e7ec', 1); g.t(x0 - 8, Y(v) + 5, fmt.format(round(v, 2)), 13, False, SUB, 'end')
    g.line(f'M{x0},{y0} V{y1} H{x1}', '#98a2b3', 1.6)
    for i, l in enumerate(xlabels):
        for k, ln in enumerate(l.split('\n')): g.t(X(i), y1 + 20 + 17 * k, ln, 13.5, k == 0, INK, 'middle')
    for nm, col, vals in series:
        c = C[col][0]; pts = [(X(i), Y(v), v) for i, v in enumerate(vals) if v is not None]; g.line('M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b, _ in pts), c, 3)
        for k, (a, b, v) in enumerate(pts):  # below the point when another line runs just above it
            low = any(o is not vals and len(o) == len(vals) and o[i] is not None and 0 < b - Y(o[i]) < 26 for _, _, o in series for i in [vals.index(v)])
            g.circle(a, b, 5, c, '#fff', 2); g.t(a, b + (20 if low else -11), fmt.format(v), 14, True, c, 'middle')
    g.y = y1 + 20 + 17 * max(l.count('\n') for l in xlabels) + 8
    if len(series) > 1:
        x = 58; g.y += 16
        for nm, col, _ in series: g.circle(x, g.y - 5, 6, C[col][0]); g.t(x + 12, g.y, nm, 14); x += width(nm, 14) + 40
    return g.save(name, foot)
# ------------------------------------------------------------------ tables: real HTML tables, edited by the author in the rationale box
# (user request, 27 Dec 2026: every table, comparison and mnemonic must be editable). fig(name) returns the table instead of a picture.
TABLES = {}
def _e(t): return html.escape(str(t), quote=False).replace('\n', '<br>')
def _td(c, bg='#ffffff', col='#1e293b', extra='', tag='td'): return f'<{tag} style="border: 1px solid #ccd8e0; padding: 8px; background: {bg}; color: {col}; text-align: left; vertical-align: top;{extra}">{c}</{tag}>'
def _tab(name, title, head, rows, foot):
    TABLES[name] = (f'<p class="rationale-table-title"><b>{_e(title)}</b></p>' + '<table class="rationale-table">' + (f'<thead><tr>{"".join(head)}</tr></thead>' if head else '')
                    + '<tbody>' + ''.join(f'<tr>{"".join(r)}</tr>' for r in rows) + '</tbody></table>' + (f'<p class="rationale-table-note">{_e(foot)}</p>' if foot else ''))
    return name
def _ul(items): return '<ul>' + ''.join(f'<li>{_e(i)}</li>' for i in items) + '</ul>'
_B = ' font-weight: 700;'
def table(name, title, head, rows, foot=None, widths=None, colors=None, size=14):
    colors = colors or ['navy'] * len(head); k = 100 / sum(widths) if widths else 0
    return _tab(name, title, [_td(_e(h), C[c][0], '#ffffff', _B + (f' width: {widths[i] * k:.0f}%;' if k else ''), 'th') for i, (h, c) in enumerate(zip(head, colors))],
                [[_td(_e(c), '#f3f5f7', C[colors[0]][0], _B) if j == 0 else _td(_e(c)) for j, c in enumerate(r)] for r in rows], foot)
def compare(name, title, cols, foot=None, size=14.5):
    w = f' width: {100 / len(cols):.0f}%;'
    return _tab(name, title, [_td(f'<b>{_e(h)}</b>' + (f'<br>{_e(sub)}' if sub else ''), C[c][0], '#ffffff', ' font-weight: 400;' + w, 'th') for h, sub, c, _ in cols], [[_td(_ul(b), C[c][1]) for _, _, c, b in cols]], foot)
def mnemonic(name, title, letters, foot=None, col='blue'):
    return _tab(name, title, None, [[_td(_e(l), C[col][0], '#ffffff', _B + ' font-size: 18px; text-align: center; vertical-align: middle; width: 48px;'),
                                     _td(f'<b>{_e(w)}</b>' + (f'<br>{_e(m)}' if m else ''), C[col][1])] for l, w, m in letters], foot)
def _spec(kind, **k): return '<metadata id="figure-text">' + html.escape(json.dumps({'kind': kind, **k}, ensure_ascii=False), quote=False) + '</metadata>'
def flow(name, title, rows, foot=None, loop=None, _draw=flow):
    """The figure carries its own text and layout (metadata), so the studio's "Edit text" can draw it again: js/figure-kit.js."""
    global _meta; _meta = _spec('flow', title=title, rows=rows, foot=foot, loop=loop); r = _draw(name, title, rows, foot, loop); _meta = ''; return r
def timeline(name, title, events, foot=None, lw=118, _draw=timeline):
    global _meta; _meta = _spec('timeline', title=title, events=events, foot=foot, lw=lw); r = _draw(name, title, events, foot, lw); _meta = ''; return r
_meta = ''
# ------------------------------------------------------------------ rationale HTML (written as the browser serializes it)
LINK = 'target="_blank" rel="noopener"'
_alts = {}
def fig(file, alt, caption):
    if file in TABLES: return TABLES[file] + (f'<p class="rationale-caption">{caption}</p>' if caption else '')
    f = file if '.' in file else file + '.svg'; src = 'files/rationale/' + f
    if not os.path.exists(os.path.join(ROOT, src)): raise SystemExit('missing ' + src)
    return ('<figure style="margin: 12px 0; text-align: center;">' f'<a href="{src}" {LINK}><img src="{src}" alt="{html.escape(alt)}" style="max-width: 100%; height: auto; border: 1px solid #e2e8f0; border-radius: 6px;"></a>'
            f'<figcaption style="font-size: 12px; color: #64748b; margin-top: 4px; text-align: left;">{caption}</figcaption></figure>')
def head(t): return f'<p><b>{t}</b></p>'
def p(t): return f'<p>{t}</p>'
def ul(*i): return '<ul>' + ''.join(f'<li>{x}</li>' for x in i) + '</ul>'
_adds = {}
def add(cid, screen, *parts): _adds.setdefault((cid, screen), []).extend(parts)
NOTE = 'Learning aids added to the rationales (diagrams, comparisons, mnemonics or extra explanation; every word that was there is kept): please check the added figures and text on screen{s} {l}. Answer keys, options and charts were not changed.'
def photo(file, caption=None):
    """a licensed photograph already used in the bank: the same figure block with its credit"""
    import re
    for i in bank.load()[0]:
        for s in i['screens']:
            for m in re.findall(r'<figure.*?</figure>', s['question'].get('explanation') or '', re.S):
                if '/' + file in m: return re.sub(r'(<figcaption[^>]*>).*?(Photo:)', lambda k: k[1] + caption + ' ' + k[2], m, flags=re.S) if caption else m
    raise KeyError(file)
def revise(name):
    """--revise: rebuild additions that are already in the bank (new wording, same place). The original wording is found with the unit's
    patch file (never rewritten here). Changes cases-data.js locally only; build_terminology_fixes.py turns the result into the patch."""
    old = {(e['id'], e['path'][1] + 1): e for e in json.load(open(os.path.join(HERE, '..', f'rationales_{name}_patch.json'), encoding='utf-8')) if e['path'][0] == 'screens'}
    assert set(old) == set(_adds), set(old) ^ set(_adds)
    cases, single = bank.load(); by = {i['id']: i for i in cases}
    for (cid, n), parts in _adds.items():
        q = by[cid]['screens'][n - 1]['question']; e = old[(cid, n)]; added = e['after'][len(e['before']):]
        assert q['explanation'].count(added) == 1, (cid, n)
        q['explanation'] = q['explanation'].replace(added, ''.join(parts))
    bank.save(cases, single); print(name, len(_adds), 'screens revised')
def done(name, when='2026-12-27T20:00:00.000Z'):
    if '--revise' in sys.argv: return revise(name)
    cases, single = bank.load(); patch = []; by = {i['id']: i for i in cases}
    for cid in dict.fromkeys(k[0] for k in _adds):
        it = by[cid]; scr = sorted(k[1] for k in _adds if k[0] == cid)
        for n in scr:
            q = it['screens'][n - 1]['question']; b = q['explanation']; new = ''.join(_adds[(cid, n)])
            assert 'Learning aid' not in b or True
            if new[:200] in b: raise SystemExit(f'{cid} screen {n}: already added')
            a = b + new; assert a.startswith(b)
            patch.append({'row': 'cases', 'id': cid, 'path': ['screens', n - 1, 'question', 'explanation'], 'before': b, 'after': a}); q['explanation'] = a
        note = NOTE.format(s='s' if len(scr) > 1 else '', l=', '.join(map(str, scr))); old = it.get('authorReview')
        rev = {'note': (old['note'] + '\n\n' if old and old.get('note') else '') + note, 'flaggedAt': when}
        patch.append({'row': 'cases', 'id': cid, 'path': ['authorReview'], 'before': old, 'after': rev}); it['authorReview'] = rev
    json.dump(patch, open(os.path.join(HERE, '..', f'rationales_{name}_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(name, len(patch), 'changes,', len({k[0] for k in _adds}), 'cases')
    if '--apply' in sys.argv: bank.save(cases, single)
