"""Painted illustrations (from the author's other model) as backgrounds of our figures: the picture is embedded in the SVG, every word and leader line
is SVG on top of it, so "Edit figure text" still works. Pictures are prepared (baked-in words removed, side corrected) by illus/prep.py; the folder with
the clean PNGs is given by ILLUS (they are not in the repository)."""
import base64, io, os
from PIL import Image
from figkit import *  # noqa: F401,F403
SRC = os.environ.get('ILLUS', '')
def picture(g, name, x, y, w, crop=None, q=80, res=1.9):
    """Places a picture w px wide; returns (height, f) where f(px, py) turns picture pixels into figure coordinates."""
    im = Image.open(os.path.join(SRC, name + '.png')).convert('RGB'); cx, cy = (crop[0], crop[1]) if crop else (0, 0)
    if crop: im = im.crop(crop)
    k = w / im.width; h = im.height * k; out = im
    if im.width > w * res: out = im.resize((round(w * res), round(h * res)), Image.LANCZOS)
    b = io.BytesIO(); out.save(b, 'JPEG', quality=q, optimize=True, subsampling=1)
    g.o.append(f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>')
    return h, lambda px, py: (x + (px - cx) * k, y + (py - cy) * k)
def lead(g, p, q, c='#0b2f57'):
    """Leader from the label (p) to the structure (q), with a white edge so it shows on any tissue."""
    d = f'M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}'; g.line(d, '#fff', 4.6); g.line(d, c, 1.8); g.circle(q[0], q[1], 4, c, '#fff', 1.5)
def name(g, x, y, t, w=150, a='start', size=15, col=None, sub=None):
    """Bold label with an optional plain line below; y = top"""
    y = g.para(x, y, t, w, size, True, col or C['navy'][0], a, 1.22)
    return g.para(x, y + 1, sub, w, 13.5, False, SUB, a, 1.22) if sub else y
def num(g, p, n, col='navy'): g.circle(p[0], p[1], 11.5, C[col][0], '#fff', 2); g.t(p[0], p[1] + 5, str(n), 14, True, '#fff', 'middle')
def keylist(g, items, x=16, w=568, col='navy', cols=2):
    cw = w / cols; ys = [g.y] * cols; n = -(-len(items) // cols)
    for i, (h, s) in enumerate(items):
        c = i // n; X = x + c * cw; num(g, (X + 12, ys[c] + 13), i + 1, col if isinstance(col, str) else col[i]); ys[c] = max(name(g, X + 30, ys[c] + 2, h, cw - 40, sub=s), ys[c] + 26) + 7
    g.y = max(ys)
def heading(g, x, w, t, col): s, l, b = C[col]; g.rect(x, g.y, w, 28, s); g.t(x + w / 2, g.y + 20, t, 15.5, True, '#fff', 'middle')
# ---- layouts for the label-free originals
def _h(t, sub, w, size=15): return len(wrap(t, size, w, True)) * size * 1.22 + (1 + len(wrap(sub, 13.5, w)) * 13.5 * 1.22 if sub else 0)
def sides(g, img, w, left, right, crop=None, x=None, gap=9, q=80, lines=True):
    """Picture with labels on both sides: [(title, sub, (px, py) in the picture or None, colour)], top to bottom"""
    x = (600 - w) / 2 if x is None else x; y0 = g.y; h, f = picture(g, img, x, y0, w, crop, q)
    def col(L, X, cw, edge, sg):
        hs = [_h(t, s, cw) for t, s, *_ in L]; ys = []; y = y0
        for (t, s, p, *c), hh in zip(L, hs): y = max(y, (f(*p)[1] - 12) if p else y); ys.append(y); y += hh + gap
        over = max(0, (ys[-1] + hs[-1] - (y0 + h)) if L else 0); low = y0 + h - over if over else None; end = max(y0 + h, y0 + sum(hs) + gap * (len(L) - 1))
        for i in range(len(L) - 1, -1, -1): ys[i] = min(ys[i], end - hs[i]); end = ys[i] - gap
        for (t, s, p, *c), yy in zip(L, ys):
            cc = C[c[0]][0] if c and c[0] else C['navy'][0]; name(g, X, yy, t, cw, col=cc, sub=s)
            if p and lines: tw = max(width(l, 15, True) for l in wrap(t, 15, cw, True)); ln = len(wrap(t, 15, cw, True)); lead(g, (X + width(wrap(t, 15, cw, True)[0], 15, True) + 5 if sg > 0 else X - 5, yy + 11), f(*p), cc)
        return max([yy + hh for yy, hh in zip(ys, hs)] or [0])
    b = max(col(left, 12, x - 24, x, 1), col(right, x + w + 12, 600 - x - w - 24, x + w, -1)); g.y = max(y0 + h, b) + 4; return f
def panels(g, items, hgt=None, gap=10, size=15):
    """Columns: [(heading, colour, picture, crop, text or [(title, sub)])]"""
    n = len(items); cw = (576 - gap * (n - 1)) / n; y = g.y; b = []
    for i, (t, c, img, crop, tx) in enumerate(items):
        x = 12 + i * (cw + gap); k = len(wrap(t, size, cw - 10, True)); hh = k * 18 + 10; _ = g.rect(x, y, cw, hh, C[c][0])
        for j, l in enumerate(wrap(t, size, cw - 10, True)): g.t(x + cw / 2, y + 20 + j * 18, l, size, True, '#fff', 'middle')
    top = y + max(len(wrap(t, size, cw - 10, True)) for t, *_ in items) * 18 + 16
    for i, (t, c, img, crop, tx) in enumerate(items):
        x = 12 + i * (cw + gap); im = Image.open(os.path.join(SRC, img + '.png')); r = (crop[3] - crop[1]) / (crop[2] - crop[0]) if crop else im.height / im.width; w = min(cw, (hgt or 1e9) / r); h, _ = picture(g, img, x + (cw - w) / 2, top, w, crop); yy = top + (hgt or h) + 6
        for a in ([(None, tx)] if isinstance(tx, str) else tx):
            if a[0]: yy = name(g, x + cw / 2, yy, a[0], cw - 4, 'middle', 14, C[c][0], a[1]) + 5
            else: yy = g.para(x + cw / 2, yy, a[1], cw - 4, 13.5, False, INK, 'middle', 1.24)
        b.append(yy)
    g.y = max(b) + 4
def rows(g, img, w, items, crop=None, caption=None, top=0):
    """Picture on the left, boxes on the right: [(title, sub, colour)]; caption = bold line under the picture"""
    y = g.y; h, f = picture(g, img, 12, y + top, w, crop); X = 12 + w + 14; cw = 588 - X; hs = [_h(t, s, cw - 22) + 16 for t, s, c in items]; gp = max(6, min(12, (h + top - sum(hs)) / max(1, len(items) - 1))); yy = y
    for (t, s, c), hh in zip(items, hs): g.rect(X, yy, cw, hh, C[c][1], C[c][2]); name(g, X + 11, yy + 7, t, cw - 22, col=C[c][0], sub=s); yy += hh + gp
    cy = y + top + h + 2
    if caption: cy = g.para(12 + w / 2, cy, caption, w, 13.5, True, SUB, 'middle', 1.22)
    g.y = max(cy, yy - gp) + 4; return f
