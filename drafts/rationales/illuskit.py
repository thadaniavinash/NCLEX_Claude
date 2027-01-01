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
