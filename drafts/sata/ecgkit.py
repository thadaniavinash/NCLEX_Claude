"""Computed 6-second rhythm strips (lead II, 25 mm/s, 10 mm/mV; 1 mm = 0.04 second = 4.8 px) for the SATA questions.
    strip(n, beats, fn=None)                  -> files/rationale/ecg-strip-<n>.svg : the question's picture, no rhythm name in the file or the drawing
    marked(n, title, foot, notes, ...)        -> files/rationale/ecg-strip-<n>-marked.svg : the same tracing, labelled, for the rationale
Times in seconds, heights in mm. A beat: P(t) P wave that starts at t; N(t, ...) narrow QRS complex that starts at t; V(t) wide ventricular complex."""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '..', 'rationales')]
from figkit import Svg, C, OUT
MM, SEC = 4.8, 120.0; WD, HT, BASE = 720, 192, 120
SAVED = {}
def g(t, c, s, h): return h * math.exp(-((t - c) / s) ** 2)
def P(t0, h=1.5): return lambda t: g(t, t0 + .045, .024, h)
def smoothstep(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def N(t0, r=11, st=0, tw=2.8, rr=.8):
    k = min(1, math.sqrt(rr / .8)); tc = t0 + .30 * k + .01
    def f(t):
        u = t - t0
        if u < -.1 or u > .75: return 0
        v = g(t, t0 + .016, .010, -1.0) + g(t, t0 + .040, .0135, r) + g(t, t0 + .066, .011, -2.4)
        if st > 0: v += st * smoothstep((u - .055) / .03) * (1 - smoothstep((u - .30 * k) / .15))  # raised J point that runs into the T wave
        elif st < 0: v += st * smoothstep((u - .055) / .03) * (1 - smoothstep((u - .22) / .07))
        return v + (g(t, tc, .062 * k, tw) if t < tc else g(t, tc, .045 * k, tw))
    return f
def V(t0, h=14, w=1.0, tw=-5): return lambda t: g(t, t0 + .035 * w, .022 * w, -1.8) + g(t, t0 + .085 * w, .034 * w, h) + g(t, t0 + .145 * w, .028 * w, -3.2) + g(t, t0 + .33 * w, .075 * w, tw)
def trace(beats, seed, fn=None):
    r = random.Random(seed); ph = [r.uniform(0, 6.3) for _ in range(4)]; d = []; n = 0
    for i in range(0, WD * 2 + 1):
        t = i / 2 / SEC; n = .82 * n + r.gauss(0, .045)
        v = sum(b(t) for b in beats) + (fn(t) if fn else 0) + .22 * math.sin(1.1 * t + ph[0]) + .12 * math.sin(2.7 * t + ph[1]) + n
        d.append(f'{i / 2:.1f} {BASE - v * MM:.1f}')
    return 'M' + 'L'.join(d)
def grid(x0, y0):
    m = ''.join(f'M{x0 + k * MM:.1f} {y0}v{HT}' for k in range(151) if k % 5) + ''.join(f'M{x0} {y0 + k * MM:.1f}h{WD}' for k in range(41) if k % 5)
    M = ''.join(f'M{x0 + k * MM:.1f} {y0}v{HT}' for k in range(0, 151, 5)) + ''.join(f'M{x0} {y0 + k * MM:.1f}h{WD}' for k in range(0, 41, 5))
    return f'<rect x="{x0}" y="{y0}" width="{WD}" height="{HT}" fill="#fff8f6"/><path d="{m}" fill="none" stroke="#f7d3cc" stroke-width=".6"/><path d="{M}" fill="none" stroke="#e9a79d" stroke-width="1"/>'
def strip(n, beats, fn=None):
    tr = trace(beats, n * 7 + 3, fn); SAVED[n] = tr; ticks = ''.join(f'<path d="M{k * SEC:.0f} 0v{9 if k % 3 else 14}" stroke="#334155" stroke-width="1.4"/>' for k in range(7))
    open(os.path.join(OUT, f'ecg-strip-{n}.svg'), 'w', encoding='utf-8').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WD} {HT + 24}" width="{WD}" height="{HT + 24}" font-family="Arial, Helvetica, sans-serif"><rect width="{WD}" height="{HT + 24}" fill="#fff"/>{grid(0, 0)}{ticks}'
        f'<path d="{tr}" fill="none" stroke="#111827" stroke-width="1.9" stroke-linejoin="round"/><text x="4" y="{HT + 17}" font-size="13" fill="#334155">Lead II, 6-second strip</text><text x="{WD - 4}" y="{HT + 17}" font-size="13" fill="#334155" text-anchor="end">25 mm/s, 10 mm/mV (1 small square = 0.04 second)</text></svg>\n')
def marked(n, title, foot, notes):
    """notes: ('p', time, label, colour) arrow from above a wave; ('span', t1, t2, label, colour[, level]) bracket under the tracing; ('top', t1, t2, label, colour) bracket above it; ('line', mm, label, colour) level"""
    s = Svg(title, WD + 32); y0 = s.y + 2; s.o.append(grid(16, y0)); X = lambda t: 16 + t * SEC
    for k in notes:
        if k[0] == 'line': y = y0 + BASE - k[1] * MM; s.line(f'M16 {y:.1f}h{WD}', C[k[3]][0], 1.6, '7 5'); up = -36 if len(k) > 4 else 0; x = X(k[4]) if up else 24; s.rect(x - 4, y + 3 + up, 9 * len(k[2]) * .78 + 8, 19, '#fff', None, 3); s.t(x, y + 17 + up, k[2], 13, True, C[k[3]][0])
    s.o.append(f'<g transform="translate(16 {y0})"><path d="{SAVED[n]}" fill="none" stroke="#111827" stroke-width="1.9" stroke-linejoin="round"/></g>')
    low = 0
    for k in notes:
        if k[0] == 'p':
            c = C[k[3]][0]; ytip = y0 + (k[4] if len(k) > 4 else BASE - 14); s.arrow(X(k[1]), ytip - 26, X(k[1]), ytip, c, 2.2, 8)
            if k[2]: s.t(X(k[1]), ytip - 31, k[2], 14, True, c, 'middle')
        elif k[0] in ('span', 'top'):
            c = C[k[4]][0]; lv = k[5] if len(k) > 5 else 0; y = y0 + (HT - 40 + lv * 24 if k[0] == 'span' else 12 + lv * 22); e = -6 if k[0] == 'span' else 6
            s.line(f'M{X(k[1]):.1f} {y + e}V{y}H{X(k[2]):.1f}V{y + e}', c, 2.2); m = (X(k[1]) + X(k[2])) / 2; w = len(k[3]) * 7.4 + 8; ty = y + 16 if k[0] == 'span' else y + 17
            m = max(16 + w / 2, min(16 + WD - w / 2, m))
            if not k[3]: continue
            s.rect(m - w / 2, ty - 12.5, w, 17, '#fff', None, 3); s.t(m, ty, k[3], 13.5, True, c, 'middle')
    s.y = y0 + HT; return s.save(f'ecg-strip-{n}-marked', foot)
