"""Realistic, textbook-style shading for the drawings (user directive, 31 Dec 2026: "realistic and professional and not cartoon like").
Soft tissue light and texture come from SVG filters; vessels and bowel are layered strokes; labels stay plain <text>, so "Edit figure text" works.
    g = Real('Title')                 an Svg with the filters ready; g.organ(path, colour), g.tube(path, width, colour), g.fat(...), g.label(...)"""
import math, random
from figkit import Svg, C, INK, width, wrap
ART, VEIN, SKINC, FATC, MUS, BONE = '#c8342f', '#4b68a8', '#e9bd9f', '#f0cf73', '#a8453d', '#efe3c6'
def _vol(i, blur, k, tex, spec=.35, freq='0.05', el=56):
    return (f'<filter id="{i}" x="-12%" y="-12%" width="124%" height="124%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="{blur}" result="b"/>'
      f'<feDiffuseLighting in="b" surfaceScale="{k}" diffuseConstant="1.2" lighting-color="#ffffff" result="d"><feDistantLight azimuth="235" elevation="{el}"/></feDiffuseLighting>'
      f'<feSpecularLighting in="b" surfaceScale="{k}" specularConstant="{spec}" specularExponent="22" lighting-color="#ffffff" result="s"><feDistantLight azimuth="235" elevation="{el}"/></feSpecularLighting>'
      f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="3" seed="4" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .25  0 0 0 0 .08  0 0 0 0 .05  {tex} 0 0 0 -{tex * .42:.3f}" result="t"/>'
      f'<feBlend in="SourceGraphic" in2="d" mode="multiply" result="m"/><feMerge result="u"><feMergeNode in="m"/><feMergeNode in="t"/></feMerge><feComposite in="s" in2="u" operator="arithmetic" k2=".55" k3="1" result="v"/><feComposite in="v" in2="SourceAlpha" operator="in"/></filter>')
DEFS = ('<defs>' + _vol('vol', 7, 7, .28) + _vol('vols', 3, 3.2, .24, freq='0.09') + _vol('volxs', 1.4, 1.5, .25, freq='0.14') + _vol('bone', 4, 4, .35, .12, '0.35') + _vol('smooth', 5, 5, 0, .3)
  + '<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter><filter id="soft2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter>'
  '<radialGradient id="rbc" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e2716a"/><stop offset=".42" stop-color="#d2473f"/><stop offset=".8" stop-color="#bb2a27"/><stop offset="1" stop-color="#8f1b1b"/></radialGradient>'
  '<radialGradient id="cellg" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#fbe9e4"/><stop offset=".7" stop-color="#eebfb6"/><stop offset="1" stop-color="#cf8f86"/></radialGradient>'
  '<radialGradient id="nucg" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#9d7fc0"/><stop offset="1" stop-color="#4d3177"/></radialGradient></defs>')
def shade(c, k):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5)); f = (lambda v: v * k) if k <= 1 else (lambda v: v + (255 - v) * (k - 1))
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(f(v)))) for v in (r, g, b))
class Real(Svg):
    def __init__(s, title): super().__init__(title); s.o.append(DEFS)
    def raw(s, x): s.o.append(x)
    def organ(s, d, c, f='vol', edge=1.3, clip=None, ec=None):
        s.raw(f'<g filter="url(#{f})"><path d="{d}" fill="{c}"/></g><path d="{d}" fill="none" stroke="{ec or shade(c, .48)}" stroke-width="{edge}" stroke-linejoin="round"/>')
    def tube(s, d, w, c, lumen=None, cap='round', hl=True):
        """a round vessel or bowel along a path: dark edge, body, soft light along the upper side"""
        a = f'fill="none" stroke-linecap="{cap}" stroke-linejoin="round"'
        s.raw(f'<path d="{d}" {a} stroke="{shade(c, .42)}" stroke-width="{w}"/><path d="{d}" {a} stroke="{shade(c, .8)}" stroke-width="{w - 2.2}"/><path d="{d}" {a} stroke="{c}" stroke-width="{w * .68:.1f}"/>'
              f'<g filter="url(#soft2)"><path d="{d}" {a} stroke="{shade(c, 1.22)}" stroke-width="{w * .36:.1f}"/>' + (f'<path d="{d}" {a} stroke="#fff" stroke-opacity=".38" stroke-width="{w * .11:.1f}" transform="translate({-w * .11:.1f} {-w * .11:.1f})"/>' if hl else '') + '</g>')
    def path(s, d, fill='none', st=None, w=1.2, op=1, f=None, dash=None): s.raw(f'<path d="{d}" fill="{fill}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if st else '') + (f' opacity="{op}"' if op != 1 else '') + (f' filter="url(#{f})"' if f else '') + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
    def ell(s, x, y, rx, ry, fill, st=None, w=1.2, rot=0, op=1, f=None): s.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"' + (f' stroke="{st}" stroke-width="{w}"' if st else '') + (f' transform="rotate({rot} {x:.1f} {y:.1f})"' if rot else '') + (f' opacity="{op}"' if op != 1 else '') + (f' filter="url(#{f})"' if f else '') + '/>')
    def rbc(s, x, y, r=8, rot=0, flat=.62): s.ell(x, y, r, r * flat, 'url(#rbc)', '#7d1717', .7, rot)
    def cell(s, x, y, rx, ry=None, nr=.42, rot=0, nx=0, ny=0): s.ell(x, y, rx, ry or rx, 'url(#cellg)', '#a8645b', 1, rot); s.ell(x + nx, y + ny, rx * nr, (ry or rx) * nr, 'url(#nucg)')
    def label(s, x, y, tx, ty, head, sub=None, w=150, a='start', col=None, size=14.5):
        """text at x,y with a thin leader line that ends in a dot at tx,ty"""
        n = len(wrap(head, size, w, True)); ex = x - 6 if a == 'start' else x + 6
        if a == 'middle': ex = x
        ey = y + 12 if a != 'middle' else (y - 18 if ty < y else y + 8 + (len(wrap(sub, 13.5, w)) * 17 if sub else 0) + (n - 1) * 18)
        s.raw(f'<path d="M{ex:.1f} {ey:.1f}L{tx:.1f} {ty:.1f}" stroke="#fff" stroke-width="3.4" opacity=".75"/>'); s.line(f'M{ex:.1f} {ey:.1f}L{tx:.1f} {ty:.1f}', '#1f2937', 1.2); s.circle(tx, ty, 2.8, '#1f2937', '#fff', .8)
        y2 = s.para(x, y, head, w, size, True, col or '#0b2f57', a); return s.para(x, y2 if y2 else y + 18, sub, w, 13.5, False, '#334155', a) if sub else y2
    def num(s, x, y, n, col='navy'): s.circle(x, y, 12, C[col][0], '#fff', 1.6); s.t(x, y + 5.2, str(n), 14.5, True, '#fff', 'middle')
    def key(s, y, items, cols=3, num=True):
        """numbered notes under the picture: (heading, text[, colour])"""
        w = (s.w - 32 - 14 * (cols - 1)) / cols; bottom = y
        for r in range(0, len(items), cols):
            top = bottom
            for k, it in enumerate(items[r:r + cols]):
                x = 16 + k * (w + 14); col = it[2] if len(it) > 2 else 'navy'; ind = 32 if num else 0
                if num: s.num(x + 12, top + 13, r + k + 1, col)
                yy = s.para(x + ind, top, it[0], w - ind, 14.5, True, C[col][0]); yy = s.para(x + ind, yy, it[1], w - ind, 13.5, False, '#334155') if it[1] else yy
                bottom = max(bottom, yy + 8)
        s.y = bottom; return bottom
    def clip(s, i, d): s.raw(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
    def group(s, attr): s.raw(f'<g {attr}>')
    def end(s): s.raw('</g>')
def smooth(pts, close=False):
    """Catmull-Rom curve through the points, as an SVG path"""
    n = len(pts); P = lambda i: pts[i % n] if close else pts[max(0, min(n - 1, i))]; d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n if close else n - 1):
        a, b, c, e = P(i - 1), P(i), P(i + 1), P(i + 2)
        d += f'C{b[0] + (c[0] - a[0]) / 6:.1f} {b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f} {c[1] - (e[1] - b[1]) / 6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d + ('Z' if close else '')
def ring(cx, cy, rx, ry, n=16, j=.06, seed=1):
    r = random.Random(seed); return smooth([(cx + rx * (1 + r.uniform(-j, j)) * math.cos(2 * math.pi * k / n), cy + ry * (1 + r.uniform(-j, j)) * math.sin(2 * math.pi * k / n)) for k in range(n)], True)
