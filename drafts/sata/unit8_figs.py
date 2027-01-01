"""Drawings of the Unit 8 SATA set (files/rationale/sata8-*.svg, ecg-strip-13 and -14). Pathophysiology only."""
from unit2_figs import flow
import ecgkit as E
from realkit import *
from real_c import side
def frame(g, x, y, w, h): g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6)
WAT, NAC, KC, ALB = '#2f86c9', '#e0882a', '#7a4fb0', '#2b7bbf'
def drop(g, x, y, k=1): g.path(f'M{x} {y - 8 * k}C{x + 7 * k} {y} {x + 6 * k} {y + 7 * k} {x} {y + 7 * k}C{x - 6 * k} {y + 7 * k} {x - 7 * k} {y} {x} {y - 8 * k}Z', WAT, '#1d5f9e', .8)
def ion(g, x, y, s, c, r=11): g.circle(x, y, r, c, '#fff', 1); g.t(x, y + 4, s, 10.5, True, '#fff', 'middle')
def compart():
    g = Real('Where the water is: a 70-kg adult, about 42 L'); y, h = 72, 210; X = (16, 86, 276, 584); q = random.Random(4)
    for k, (t, c) in enumerate((('Plasma', 'red'), ('Interstitial fluid', 'amber'), ('Intracellular fluid', 'blue'))): g.t((X[k] + X[k + 1]) / 2, 61, t, 14.5, True, C[c][0], 'middle')
    g.clip('cp', f'M16 {y}h568v{h}h-568Z'); g.group('clip-path="url(#cp)"'); g.rect(X[0], y, 70, h, '#f8d3c9', r=0); g.rect(X[1], y, 190, h, '#fdf1d8', r=0); g.rect(X[2], y, 308, h, '#f6e0dc', r=0)
    [g.rbc(q.uniform(28, 70), y + 16 + n * 30, 11, q.uniform(-30, 30)) for n in range(7)]
    for n in range(8): g.organ(f'M{X[1] - 5} {y + n * 28 - 4}h9v24h-9Z', '#e0978c', 'volxs', .8)
    for a in range(3):
        for b in range(4): cx, cy = X[2] + 52 + a * 103, y + 26 + b * 53; g.organ(ring(cx, cy, 47, 23, 14, .05, a * 5 + b), '#f0b9ad', 'vols', 1, ec='#a8645b'); g.ell(cx - 12, cy, 10, 8, 'url(#nucg)'); ion(g, cx + 20, cy, 'K⁺', KC)
    for _ in range(9): ion(g, X[1] + 26 + (_ % 3) * 64 + q.uniform(-8, 8), y + 34 + (_ // 3) * 68 + q.uniform(-10, 10), 'Na⁺', NAC, 12)
    for a, b in ((34, 62), (62, 122), (36, 184)): ion(g, a, y + b, 'Na⁺', NAC, 11)
    for a, b in ((66, 36), (30, 92), (64, 156), (28, 152)): g.ell(a, y + b, 7, 5, ALB, '#173f66', .8)
    g.end(); frame(g, 16, y, 568, h); g.path(f'M{X[2]} {y}v{h}', st='#8a97a8', w=1.4); g.path(f'M18 {y + h + 12}v6H{X[2] - 4}v-6', st=C['amber'][0], w=2); g.path(f'M{X[2] + 4} {y + h + 12}v6H582v-6', st=C['blue'][0], w=2)
    g.t(146, y + h + 37, 'Extracellular: one third, 14 L', 15, True, C['amber'][0], 'middle'); g.t(146, y + h + 56, 'Plasma 3.5 L, interstitial 10.5 L', 13.5, False, '#334155', 'middle'); g.t(430, y + h + 37, 'Intracellular: two thirds, 28 L', 15, True, C['blue'][0], 'middle'); g.t(430, y + h + 56, 'Main cation: potassium', 13.5, False, '#334155', 'middle')
    g.y = y + h + 62; return g.save('sata8-compart', 'Sodium holds water outside the cells. Potassium holds water inside. Albumin (blue) holds water in the vessels.')
def capil(g, x, y, w, h, hp=0, op=0, perm=False, lym=False, i='c', n=0):
    """a capillary between tissue cells; arterial end left. hp/op: extra size of the push and pull arrows; perm: gaps in the wall; lym: blocked lymph vessel"""
    q = random.Random(n + 3); m = y + h * .42; r = h * .155; g.clip(i, f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#{i})"'); g.rect(x, y, w, h, '#fdf1d8', r=0)
    if hp or op or perm or lym: [g.ell(q.uniform(x + 8, x + w - 8), q.uniform(y + h * .66, y + h - 8), q.uniform(14, 26), q.uniform(6, 10), '#9fd0ee', op=.6, f='soft2') for _ in range(9)]
    for a in range(int(w // 62) + 1): cx = x + 20 + a * 66; g.cell(cx, y + 10, 24, 15); g.cell(cx + 26, y + h - 4, 24, 15)
    g.raw(f'<linearGradient id="{i}g" x1="0" x2="1"><stop offset="0" stop-color="#ee9a90"/><stop offset="1" stop-color="#a9a6cf"/></linearGradient>'); g.rect(x - 4, m - r, w + 8, 2 * r, f'url(#{i}g)', r=0)
    for s in (-1, 1):
        k = 0
        while k * 34 < w: a = x + k * 34; gp = 15 if perm and k % 2 else 3; g.organ(f'M{a} {m + s * r - 3}h{34 - gp}v6h-{34 - gp}Z', '#d98a7e', 'volxs', .8); k += 1
    for a in range(int(w // 44)): g.rbc(x + 26 + a * 46, m + q.uniform(-4, 4), r * .52, q.uniform(-25, 25))
    for a in range(2 if op < 0 else 9): g.ell(x + 12 + a * (w - 16) / (1.4 if op < 0 else 9), m + (1 if a % 2 else -1) * r * .66, 5, 3.6, ALB, '#173f66', .7)
    if perm: [g.ell(x + a, y + h * .72 + b, 5, 3.6, ALB, '#173f66', .7) for a, b in ((w * .2, 0), (w * .45, 12), (w * .7, 2), (w * .9, 14))]
    L = h * .17; g.arrow(x + w * .17, m + r + 5, x + w * .17, m + r + 7 + L * (1.25 + hp), '#a3242b', 4 + 3 * hp, 11 + 4 * hp); o = max(.45, 1 + op); g.arrow(x + w * .8, m + r + 9 + L * 1.15 * o, x + w * .8, m + r + 5, '#1d5f9e', 4 * o, 11 * (o if o < 1 else 1))
    if lym is not None:
        ly = y + h * .8; g.tube(f'M{x + w * .42} {ly}C{x + w * .55} {ly + 2} {x + w * .62} {ly + 8} {x + w * .74} {ly + h * .3}', h * .1, '#8fc29a', hl=False)
        if lym: g.organ(ring(x + w * .6, ly + 6, h * .1, h * .085, 9, .14, 4), '#8a6a52', 'volxs', 1)
    g.end(); frame(g, x, y, w, h)
def starling():
    g = Real('Four pressures move fluid across the capillary wall'); y = 46; w, h = 568, 228; m, r = y + 104, 36; q = random.Random(6)
    g.clip('st', f'M16 {y}h{w}v{h}h-{w}Z'); g.group('clip-path="url(#st)"'); g.rect(16, y, w, h, '#fdf1d8', r=0)
    for a in range(9): g.cell(30 + a * 68, y + 8, 28, 17); g.cell(58 + a * 68, y + h - 4, 28, 17)
    g.raw('<linearGradient id="stg" x1="0" x2="1"><stop offset="0" stop-color="#ee9a90"/><stop offset="1" stop-color="#a9a6cf"/></linearGradient>'); g.rect(10, m - r, 580, 2 * r, 'url(#stg)', r=0)
    for s in (-1, 1):
        for k in range(12): g.organ(f'M{14 + k * 50} {m + s * r - 4}h46v8h-46Z', '#d98a7e', 'volxs', .8); g.ell(37 + k * 50, m + s * r, 10, 3, 'url(#nucg)')
    [g.rbc(52 + a * 74, m + q.uniform(-8, 8), 16, q.uniform(-25, 25)) for a in range(8)]; [g.ell(88 + a * 37, m + (22 if a % 2 else -22), 6, 4.4, ALB, '#173f66', .8) for a in range(13)]
    g.tube(f'M250 {y + 182}C290 {y + 180} 320 {y + 190} 350 {y + 240}', 18, '#8fc29a', hl=False)
    g.arrow(110, m + r + 6, 110, m + r + 56, '#a3242b', 8, 18); g.arrow(190, m + r + 6, 190, m + r + 26, '#8a5200', 4, 11); g.arrow(480, m + r + 50, 480, m + r + 6, '#1d5f9e', 7, 17); g.arrow(410, m + r + 26, 410, m + r + 6, '#5b3a8c', 4, 11); g.arrow(226, y + 196, 248, y + 184, '#2f6b36', 3, 10)
    g.end(); frame(g, 16, y, w, h)
    for a, b, n, c in ((84, m + r + 34, 1, 'red'), (454, m + r + 34, 2, 'blue'), (386, m + r + 24, 3, 'purple'), (214, m + r + 24, 4, 'amber'), (306, y + 166, 5, 'green')): g.num(a, b, n, c)
    g.t(24, m - r - 12, 'Arterial end: fluid leaves', 14, True, C['red'][0]); g.t(576, m - r - 12, 'Venous end: fluid returns', 14, True, C['blue'][0], 'end')
    g.key(y + h + 14, [('Capillary hydrostatic', 'The push of the blood: OUT. Highest at the arterial end', 'red'), ('Capillary osmotic (oncotic)', 'The pull of albumin: IN', 'blue'), ('Interstitial hydrostatic', 'The push of tissue fluid: IN (small)', 'purple'), ('Interstitial osmotic', 'The pull of protein in the tissue: OUT (small)', 'amber'), ('Lymph vessel', 'Returns the remaining fluid and protein', 'green')])
    return g.save('sata8-starling', 'Hydrostatic pressure pushes. Osmotic pressure pulls.')
def edema():
    g = Real('Four causes of edema'); w, h = 276, 150
    for k, (t, s, c, a) in enumerate((('Higher hydrostatic pressure', 'Heart failure, kidney failure, DVT', 'red', dict(hp=.9)), ('Lower oncotic pressure', 'Cirrhosis, nephrotic syndrome, malnutrition', 'blue', dict(op=-.7)), ('More permeable capillaries', 'Burns, sepsis, infection, allergic reaction', 'amber', dict(perm=True)), ('Blocked lymph vessel', 'Tumour, lymph node removal, filariasis', 'green', dict(lym=True)))):
        x = 16 + (k % 2) * (w + 16); y = 52 + (k // 2) * 226; g.num(x + 12, y + 4, k + 1, c); g.t(x + 30, y + 9, t, 14.5, True, C[c][0]); capil(g, x, y + 22, w, h, i=f'ed{k}', n=k, **a); g.para(x, y + h + 28, s, w, 13.5, False, '#334155')
    g.y = 52 + 226 + h + 50; return g.save('sata8-edema', 'Red arrow = push out. Blue arrow = pull in. Blue dots = albumin. Green = lymph vessel.')
def tonic():
    g = Real('Water follows the solute'); w, h, y = 178, 196, 70
    for k, (t, c) in enumerate((('Hypotonic plasma', 'blue'), ('Isotonic plasma', 'green'), ('Hypertonic plasma', 'red'))):
        x = 16 + k * (w + 17); q = random.Random(k + 5); cx, cy = x + w / 2, y + h / 2; g.t(cx, 60, t, 15, True, C[c][0], 'middle'); g.rect(x, y, w, h, '#eef6fb', r=0); R = (62, 50, 37)[k]
        g.organ(ring(cx, cy, R, R * .9, 18, (.015, .03, .13)[k], k + 1), '#f0b9ad', 'vol', 1.3, ec='#a8645b'); g.ell(cx, cy, 18, 14, 'url(#nucg)')
        P = []
        while len(P) < (4, 9, 20)[k]:
            a, b = q.uniform(x + 12, x + w - 12), q.uniform(y + 12, y + h - 12)
            if math.hypot(a - cx, b - cy) > R + 16 and all(math.hypot(a - u, b - v) > 15 for u, v in P) and not (abs(a - cx) < 22 or abs(b - cy) < 14): P.append((a, b))
        for a, b in P: g.circle(a, b, 5, NAC, '#8a4a0c', .8)
        if k != 1:
            for d in (0, 90, 180, 270): u, v = math.cos(math.radians(d)), math.sin(math.radians(d)); o, i = R + 20, R - 8; p = (o, i) if k == 0 else (i, o); g.arrow(cx + u * p[0], cy + v * p[0] * .92, cx + u * p[1], cy + v * p[1] * .92, WAT, 4, 11)
        else:
            for s in (-1, 1): g.arrow(cx + s * (R + 18), cy - 8, cx + s * (R - 8), cy - 8, WAT, 2.6, 8); g.arrow(cx + s * (R - 8), cy + 8, cx + s * (R + 18), cy + 8, WAT, 2.6, 8)
        frame(g, x, y, w, h)
    ys = [g.para(16 + k * 195, zz, b, 176, 13.5, False, '#334155') for k, (a, b, c) in enumerate((('The cell swells', 'Water moves in. Example: hyponatremia', 'blue'), ('No net movement', 'The cell keeps its volume', 'green'), ('The cell shrinks', 'Water moves out. Example: hypernatremia', 'red'))) for zz in [g.para(16 + k * 195, y + h + 8, a, 176, 14.5, True, C[c][0])]]
    g.y = max(ys); return g.save('sata8-tonic', 'Orange = sodium. Blue arrows = water. Water moves toward the higher concentration of solute.')
def brain():
    g = Real('Sodium and the brain'); w, h, y = 178, 176, 70
    for k, (t, c) in enumerate((('Hyponatremia', 'blue'), ('Normal', 'green'), ('Hypernatremia', 'red'))):
        x = 16 + k * (w + 17); cx, cy = x + w / 2, y + 88; g.t(cx, 60, t, 15.5, True, C[c][0], 'middle'); g.rect(x, y, w, h, '#f4f6f9', r=0); g.organ(ring(cx, cy, 80, 76, 24, .01, 2), '#e9dfc7', 'vols', 1.3, ec='#8b7d5a'); g.ell(cx, cy, 71, 67, '#b9d6ea', '#6b87a0', 1); K = (1.0, .93, .78)[k]
        if k == 2:
            for a in range(-60, 61, 20): r1, r2 = .74 * 71, 70; e = math.radians(a - 90); g.path(f'M{cx + r1 * math.cos(e):.1f} {cy + r1 * math.sin(e):.1f}L{cx + r2 * math.cos(e):.1f} {cy + r2 * .94 * math.sin(e):.1f}', st='#3d5f9e', w=2.4)
        g.raw(f'<g transform="translate({cx} {cy}) scale({K})">')
        for s in (-1, 1):
            P = []
            for n in range(15): a = math.radians(-90 + s * (4 + n * 172 / 14)); r = 1 - (.0 if k == 0 else .045 if k == 1 else .1) * (n % 2); P.append((70 * r * math.cos(a) + s * 1.2, 66 * r * math.sin(a)))
            P += [(s * 2.5, 48), (s * 2.5, 0), (s * 2.5, -48)]; d = smooth(P, True); g.organ(d, '#dba79b', 'vols', 1.2, ec='#8a4f47'); g.clip(f'br{k}{s}', d)
            g.group(f'clip-path="url(#br{k}{s})"'); g.ell(s * 31, 4, 23, 41, '#f6e7dc', op=.95); v = (.45, 1, 1.5)[k]; g.organ(f'M{s * 7} {-12 * v}C{s * 22} {-16 * v} {s * 24} {-4 * v} {s * 14} {9 * v}C{s * 10} {12 * v} {s * 6} 4 {s * 7} {-12 * v}Z', '#5f8fb5', 'smooth', .8); g.ell(s * 24, 20, 12, 15, '#cf9a92', '#9a6058', .7)
            for a in range(-72, 90, 23): e = math.radians(a); l = 53 if k else 59; g.path(f'M{s * 70 * math.cos(e):.1f} {66 * math.sin(e):.1f}Q{s * 62 * math.cos(e + .07):.1f} {58 * math.sin(e + .07):.1f} {s * l * math.cos(e):.1f} {l * .94 * math.sin(e):.1f}', st='#8a4f47', w=(1, 1.8, 3)[k])
            g.end()
        g.end()
        if k != 1:
            for s in (-1, 1): a, b = cx + s * 64, cx + s * 42; a, b = (a, b) if k == 0 else (b, a); g.arrow(a, cy + 18, b, cy + 18, '#0b5fa5', 4.5, 12)
        frame(g, x, y, w, h)
    ys = [g.para(16 + k * 195, zz, b, 176, 13.5, False, '#334155') for k, (a, b, c) in enumerate((('The brain swells', 'Headache, nausea, confusion, seizures, herniation', 'blue'), ('Stable volume', 'Sodium 136 to 146 mmol/L', 'green'), ('The brain shrinks', 'Thirst, irritability, confusion, seizures; bridging veins can tear', 'red'))) for zz in [g.para(16 + k * 195, y + h + 8, a, 176, 14.5, True, C[c][0])]]
    g.y = max(ys); return g.save('sata8-brain', 'The faster the sodium changes, the more severe the manifestations.')
def tanks():
    g = Real('Volume or water? Three different problems'); w, h, y = 130, 190, 70; W = (584 - 16 - 3 * 14) / 4; B = y + h
    for k, (t, c, e, i, n) in enumerate((('Normal', 'green', 1, 1, 12), ('Volume deficit', 'amber', .55, 1, 7), ('Dehydration', 'red', .72, .74, 12), ('Volume excess', 'blue', 1.5, 1, 18))):
        x = 16 + k * (W + 14); q = random.Random(k + 1); eh, ih = 44 * e, 104 * i; g.t(x + W / 2, 60, t, 14, True, C[c][0], 'middle'); g.rect(x, y, W, h, '#f7f9fb', r=0); g.rect(x + 1, B - ih, W - 2, ih, '#f0b9ad', r=0); g.rect(x + 1, B - ih - eh, W - 2, eh, '#9fd0ee', r=0); g.path(f'M{x} {B - ih}h{W}', st='#a8645b', w=3); g.path(f'M{x} {B - ih - eh}h{W}', st='#1d5f9e', w=1.6); g.path(f'M{x} {B - 148}h{W}', st='#64748b', w=1.3, dash='5 4')
        P = []
        for _ in range(4000):
            a, b = q.uniform(x + 9, x + W - 9), q.uniform(B - ih - eh + 8, B - ih - 9)
            if len(P) < n and all(math.hypot(a - u, b - v) > 11.5 for u, v in P): P.append((a, b))
        for a, b in P: g.circle(a, b, 4.6, NAC, '#8a4a0c', .8)
        g.t(x + W / 2, B - ih / 2 + 5, 'ICF', 14.5, True, '#6b2f28', 'middle'); frame(g, x, y, W, h)
    L = (('Sodium normal', '', 'green'), ('Salt and water lost', 'ECF falls, cells unchanged. Hemorrhage, diarrhea', 'amber'), ('More water than salt lost', 'Sodium rises, cells shrink. Fever, no access to water', 'red'), ('Salt and water kept', 'ECF rises. Heart, liver or kidney failure', 'blue'))
    ys = [g.para(16 + k * (W + 14), zz, b, W, 13, False, '#334155') for k, (a, b, c) in enumerate(L) for zz in [g.para(16 + k * (W + 14), B + 8, a, W, 13.5, True, C[c][0])]]
    g.y = max(ys); return g.save('sata8-tanks', 'Blue = extracellular fluid (ECF). Pink = intracellular fluid (ICF). Orange = sodium. Dashed line = normal level.')
def beat(g, x, y, w, pr=.16, p=1.5, tw=2.8, tc=.30, ts=(.062, .045), st=0, u=0, wide=1, sine=False, r=11, k=4.0, sec=100):
    G = E.g; d = []
    for i in range(int(w) + 1):
        t = i / sec - .14; q = t - pr
        if sine: v = 8.5 * math.sin(2 * math.pi * (t - .05) / .52)
        else:
            v = G(t, .045, .024, p) + G(q, .016 * wide, .010 * wide, -1) + G(q, .040 * wide, .0135 * wide, r) + G(q, .066 * wide, .011 * wide, -2.4) + (G(q, tc, ts[0], tw) if q < tc else G(q, tc, ts[1], tw)) + G(q, tc + .17, .05, u)
            if st: v += st * E.smoothstep((q - .055) / .03) * (1 - E.smoothstep((q - .2) / .08))
        d.append(f'{x + i} {y - v * k:.1f}')
    g.path('M' + 'L'.join(d), st='#111827', w=2.2)
def ecgbox(g, x, y, w, h):
    g.rect(x, y, w, h, '#fff8f6', r=0); g.path(''.join(f'M{x + a * 20} {y}v{h}' for a in range(1, int(w // 20) + 1)) + ''.join(f'M{x} {y + b * 20}h{w}' for b in range(1, int(h // 20) + 1)), st='#eebbb2', w=.9)
def kecg():
    g = Real('Potassium and the ECG'); w, h = 136, 130; y = 74
    for k, (t, c, a, s) in enumerate((('Hypokalemia', 'blue', dict(tw=.7, st=-1.1, u=2.2), 'Flat T wave, ST depression, U wave'), ('Normal', 'green', dict(), 'Rounded T wave'), ('Hyperkalemia', 'amber', dict(tw=8.6, tc=.25, ts=(.036, .03), p=1.0, pr=.19), 'Tall, narrow, peaked T wave'), ('Severe', 'red', dict(sine=True), 'No P wave, wide QRS, then a sine wave'))):
        x = 16 + k * (w + 8); g.t(x + w / 2, 62, t, 14.5, True, C[c][0], 'middle'); g.clip(f'ke{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#ke{k})"'); ecgbox(g, x, y, w, h); beat(g, x, y + 82, w, **a); g.end(); frame(g, x, y, w, h); g.para(x + w / 2, y + h + 8, s, w, 13.5, False, '#334155', 'middle')
    X = 16; g.t(X + 96, y + 54, 'U', 15, True, C['blue'][0], 'middle'); g.arrow(X + 96, y + 58, X + 96, y + 70, C['blue'][0], 2, 7); g.y = y + h + 60
    return g.save('sata8-kecg', 'Potassium low: the T wave sinks and the U wave appears. Potassium high: the T wave rises.')
def caecg():
    g = Real('Calcium and the QT interval'); w, h, y = 178, 130, 74
    for k, (t, c, tc, s) in enumerate((('Hypercalcemia', 'amber', .20, 'SHORT QT interval'), ('Normal', 'green', .30, 'Normal QT interval'), ('Hypocalcemia', 'blue', .44, 'LONG QT interval (long ST segment)'))):
        x = 16 + k * (w + 17); g.t(x + w / 2, 62, t, 15, True, C[c][0], 'middle'); g.clip(f'qt{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#qt{k})"'); ecgbox(g, x, y, w, h); beat(g, x + 10, y + 78, w - 12, tc=tc); g.end(); frame(g, x, y, w, h)
        a = x + 10 + (.14 + .16) * 100; b = x + 10 + (.14 + .16 + tc + .09) * 100; g.path(f'M{a:.0f} {y + 98}v8H{b:.0f}v-8', st=C[c][0], w=2.6); g.t((a + b) / 2, y + 121, 'QT', 13.5, True, C[c][0], 'middle'); g.para(x + w / 2, y + h + 8, s, w, 13.5, True, C[c][0], 'middle')
    g.y = y + h + 46; return g.save('sata8-caecg', 'Calcium and QT move in opposite directions: high calcium, short QT; low calcium, long QT.')
def strips():
    def PK(t0, rr=.8): return lambda t: E.g(t, t0 + .016, .010, -1) + E.g(t, t0 + .040, .0145, 8) + E.g(t, t0 + .068, .012, -2.4) + E.g(t, t0 + .25, .038 if t < t0 + .25 else .032, 9.5)
    def UU(t0): return lambda t: E.N(t0, st=-1.3, tw=.5)(t) + E.g(t, t0 + .46, .055, 2.5)
    rr = .78; T = [.10 + rr * k for k in range(8)]
    E.strip(13, [E.P(t, .9) for t in T] + [PK(t + .18) for t in T]); E.marked(13, 'Hyperkalemia: tall, narrow, peaked T waves', 'Every T wave is as tall as the QRS complex and has a sharp point. The P waves are becoming low.', [('p', T[k] + .18 + .25, 'T', 'red', 62) for k in (1, 3, 5)])
    rr = .84; T = [.08 + rr * k for k in range(8)]
    E.strip(14, [E.P(t, 1.6) for t in T] + [UU(t + .16) for t in T]); E.marked(14, 'Hypokalemia: flat T waves and U waves', 'The ST segment sags, the T wave is nearly flat, and an extra wave (U) follows it.', [('p', T[k] + .16 + .46, 'U', 'blue', 96) for k in (1, 3, 5)] + [('span', T[k] + .16 + .24, T[k] + .16 + .37, 'flat T', 'red') for k in (1, 3, 5)])
def tubule():
    g = Real('The kidney removes acid and makes bicarbonate'); y, h = 72, 238; g.clip('tb', f'M16 {y}h568v{h}h-568Z'); g.group('clip-path="url(#tb)"'); g.rect(16, y, 568, h, '#fdf3ec', r=0); g.rect(16, y, 168, h, '#fbf1c9', r=0); g.rect(470, y, 130, h, '#f4b8ae', r=0)
    for k in range(2): a = y + k * 120 - 1; g.organ(f'M184 {a + 6}' + ''.join(f'q-9 3 0 {8}' for _ in range(13)) + f'q2 4 8 4H440q8 0 8 -8V{a + 8}q0 -8 -8 -8H192q-8 0 -8 6Z', '#f0c3b0', 'vols', 1, ec='#a8645b'); g.ell(408, a + 84, 24, 18, 'url(#nucg)')
    for k in range(6): g.organ(f'M466 {y + k * 42}h8v36h-8Z', '#d98a7e', 'volxs', .8)
    [g.rbc(520 + (k % 2) * 30, y + 26 + k * 42, 13, k * 25) for k in range(6)]; g.end(); frame(g, 16, y, 568, h)
    def chip(x, yy, t, c, w=52): g.rect(x - w / 2, yy - 12, w, 24, C[c][0], r=12); g.t(x, yy + 5, t, 13.5, True, '#fff', 'middle')
    a = y + 30; u = y + 92; v = y + 176; chip(228, a, 'H⁺', 'red', 40); g.arrow(206, a, 136, a, C['red'][0], 3.6, 11); chip(112, a, 'H⁺', 'red', 40); chip(345, a, 'HCO₃⁻', 'blue', 60); g.arrow(377, a, 500, a, C['blue'][0], 3.6, 11); chip(535, a, 'HCO₃⁻', 'blue', 60)
    chip(288, u, 'CO₂ + H₂O', 'grey', 92); g.arrow(276, u - 14, 238, a + 15, '#667085', 2.2, 9); g.arrow(300, u - 14, 335, a + 15, '#667085', 2.2, 9); g.path(f'M104 {a + 13}L72 {u - 14}M116 {a + 13}L128 {v - 14}', st=C['red'][0], w=2, dash='4 4')
    chip(64, u, 'H₂PO₄⁻', 'amber', 72); chip(262, v, 'NH₃', 'green', 46); g.arrow(236, v, 162, v, C['green'][0], 3.6, 11); chip(130, v, 'NH₄⁺', 'amber', 56)
    for x, t, c in ((100, 'Urine', 'amber'), (316, 'Tubular cell', 'purple'), (527, 'Blood', 'red')): g.t(x, 62, t, 15, True, C[c][0], 'middle')
    g.key(y + h + 14, [('Secretes H⁺', 'Into the urine, bound to ammonia and phosphate', 'red'), ('Returns HCO₃⁻', 'One for every H⁺ that leaves', 'blue'), ('Makes more NH₃', 'In acidosis, over 3 to 5 days', 'green')]); return g.save('sata8-tubule', 'The lungs remove carbon dioxide. Only the kidneys remove metabolic acids.')
def balance():
    g = Real('The ratio of 20 to 1 keeps the pH normal'); y = 46; g.rect(16, y, 568, 196, '#f7f9fb', r=0); cx, by = 300, y + 124
    g.organ(f'M{cx} {by + 4}L{cx + 30} {by + 62}H{cx - 30}Z', '#8a97a8', 'vols', 1); g.organ(f'M70 {by - 6}H530q5 6 0 12H70q-5 -6 0 -12Z', '#b98a55', 'volxs', 1)
    for n in range(20): g.circle(92 + (n % 7) * 23 + (n // 7) * 11, by - 17 - (n // 7) * 20, 11, C['blue'][0], '#fff', 1)
    g.circle(470, by - 23, 17, C['red'][0], '#fff', 1); g.t(162, y + 24, '20 parts bicarbonate (HCO₃⁻)', 15, True, C['blue'][0], 'middle'); g.t(470, y + 24, '1 part carbonic acid', 15, True, C['red'][0], 'middle'); g.t(470, y + 43, '(from carbon dioxide)', 13.5, False, '#334155', 'middle'); g.t(162, by + 34, 'KIDNEYS: hours to days', 15, True, C['blue'][0], 'middle'); g.t(162, by + 54, 'slow and strong', 13.5, False, '#334155', 'middle'); g.t(470, by + 34, 'LUNGS: minutes to hours', 15, True, C['red'][0], 'middle'); g.t(470, by + 54, 'fast, but incomplete', 13.5, False, '#334155', 'middle'); frame(g, 16, y, 568, 196); g.y = y + 196
    return g.save('sata8-balance', 'More acid or less bicarbonate: acidosis. Less acid or more bicarbonate: alkalosis. Chemical buffers act within seconds.')
def flows():
    flow('sata8-hormones', 'Two systems: water and volume', [[('Osmolality rises', 'Too little water for the salt', 'blue'), ('Blood volume falls', 'Hemorrhage, vomiting, diarrhea', 'red')], [('ADH and thirst', 'Hypothalamus, posterior pituitary', 'blue'), ('Renin, angiotensin II, aldosterone', 'Juxtaglomerular cells, lungs, adrenal cortex', 'red')], [('Water is kept', 'Small volume of concentrated urine', 'blue'), ('Sodium and water are kept', 'Potassium is excreted; the vessels constrict', 'red')], [('Osmolality normal', 'The signal stops', 'green'), ('Volume restored', 'If too high, ANP releases sodium', 'green')]], 'ADH corrects the concentration. Aldosterone corrects the volume.')
    flow('sata8-nacause', 'Hypernatremia: why is there too little water?', [('Sodium above 146 mmol/L', 'Always a hyperosmolar state', 'purple'), [('Water does not come IN', 'No access, no thirst, dysphagia', 'amber'), ('Water goes OUT', 'More water than sodium is lost', 'red')], [('Who?', 'Infants, older adults, clients with dementia, stroke or coma', 'amber'), ('How?', 'Diabetes insipidus, osmotic diuresis, fever, sweating, diarrhea', 'red')]], 'A client who is alert, feels thirst and can reach water rarely develops hypernatremia.')
    flow('sata8-sol', 'Calcium and nerve cells', [[('Calcium LOW', 'Less than 2.12 mmol/L', 'blue'), ('Calcium HIGH', 'More than 2.52 mmol/L', 'amber')], [('Sodium channels open easily', 'The threshold is closer', 'blue'), ('Sodium channels are blocked', 'The threshold is farther away', 'amber')], [('Nerves and muscles EXCITED', 'Paresthesia, tetany, laryngospasm, seizures', 'blue'), ('Nerves and muscles SLOW', 'Weakness, hyporeflexia, constipation, lethargy', 'amber')]], 'Calcium calms the nerves. Low calcium = excited. High calcium = slow.')
    flow('sata8-malk', 'Why vomiting causes alkalosis that persists', [('Vomiting or gastric suction', 'Loss of hydrochloric acid, water and potassium', 'purple'), [('H⁺ is lost', 'Bicarbonate rises', 'blue'), ('Volume falls', 'Aldosterone rises', 'red')], ('The kidney keeps sodium and bicarbonate', 'It excretes H⁺ and potassium', 'amber'), [('Hypoventilation', 'PCO₂ rises: compensation', 'blue'), ('Hypokalemia', 'Weakness, arrhythmias', 'red')]], 'Stomach lost = acid lost. Bowel lost (diarrhea) = base lost.')
    flow('sata8-vent', 'Ventilation decides the carbon dioxide', [[('HYPOventilation', 'Opioids, COPD, Guillain-Barré syndrome', 'red'), ('HYPERventilation', 'Hypoxemia, pulmonary embolism, pain, anxiety, fever', 'blue')], [('Carbon dioxide is retained', 'PCO₂ rises, pH falls', 'red'), ('Carbon dioxide is blown off', 'PCO₂ falls, pH rises', 'blue')], [('RESPIRATORY ACIDOSIS', 'Cerebral vasodilation: headache, drowsiness', 'red'), ('RESPIRATORY ALKALOSIS', 'Cerebral vasoconstriction: dizziness, paresthesia', 'blue')], [('Kidneys keep bicarbonate', 'Over 3 to 5 days', 'green'), ('Kidneys excrete bicarbonate', 'Over 2 to 3 days', 'green')]], 'Slow breathing keeps acid. Fast breathing loses acid.')
    flow('sata8-abg', 'Four steps to read an arterial blood gas', [('1  Look at the pH', 'Low = acidosis. High = alkalosis', 'purple'), ('2  Which value explains the pH?', 'PCO₂ high = acid. HCO₃⁻ high = base', 'blue'), [('PCO₂ explains it', 'RESPIRATORY', 'red'), ('HCO₃⁻ explains it', 'METABOLIC', 'amber')], ('3  Look at the other value', 'In its range = uncompensated. PCO₂ and HCO₃⁻ moved in the SAME direction = compensation', 'green'), ('4  Look at the oxygen', 'PO₂ and SaO₂: is there hypoxemia?', 'grey')], 'ROME: Respiratory Opposite (pH and PCO₂), Metabolic Equal (pH and HCO₃⁻).')
def main():
    for f in (compart, starling, edema, tonic, brain, tanks, kecg, caecg, strips, tubule, balance, flows): f()
if __name__ == '__main__': main()
