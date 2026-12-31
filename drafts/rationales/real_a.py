"""Realistic drawings for NURS 1017 Units 1 to 5 stand-alone questions (names start with real-)."""
from realkit import *
R = random.Random(7)
def mesenteric():
    g = Real('Embolus in the superior mesenteric artery')
    cx, cy = 330, 215; pt = lambda a, r=1.0, q=1.0: (cx + 205 * r * math.cos(math.radians(a)), cy + 128 * r * q * math.sin(math.radians(a)))
    g.organ(smooth([(150, 150)] + [pt(a) for a in range(-105, 126, 23)] + [(190, 300), (150, 230)], True), '#f1cf8d', 'vol', .8)
    g.tube('M95 52L95 372', 40, ART, cap='butt')
    bow = lambda a0, a1: smooth([pt(a, 1 + (.075 if k % 2 else -.045)) for k, a in enumerate(range(a0, a1, 9))])
    ends = list(range(-80, 121, 20))
    for a in ends:
        x, y = pt(a, .88); mx, my = pt(a, .6); dark = a > -45; c = '#7c4a56' if dark else ART
        g.tube(f'M{178 + (a + 80) * .62:.0f} {150 + (a + 80) * .42:.0f}Q{mx:.0f} {my:.0f} {x:.0f} {y:.0f}', 6, c, hl=False)
    g.tube(bow(-108, -44), 36, '#e39a8a'); g.tube(bow(-54, 132), 36, '#6d4152')
    g.tube('M95 118C150 118 172 138 190 162', 19, ART, cap='butt'); g.tube('M186 156C230 200 262 240 300 262', 15, '#7c4a56')
    g.organ(ring(192, 163, 14, 10, 10, .12), '#4a1015', 'volxs')
    g.num(192, 136, 1, 'red'); g.num(480, 96, 2, 'green') if False else g.num(300, 52, 2, 'green'); g.num(536, 215, 3, 'purple')
    g.t(95, 392, 'aorta', 14, True, '#0b2f57', 'middle'); g.key(402, [('Embolus', 'Often from atrial fibrillation; lodges past the origin of the artery', 'red'), ('Perfused bowel', 'Pink, with peristalsis', 'green'), ('Ischemic bowel', 'Dusky, no peristalsis; necrosis and perforation follow within hours', 'purple')])
    return g.save('real-mesenteric', 'Early: severe pain with a soft abdomen (pain out of proportion). Late: rigidity, absent bowel sounds and high lactate mean necrosis.')
def foot(g, x, wet, i):
    """dorsal view of a right forefoot; x = left edge"""
    sk = '#dcab8b'; d = f'M{x + 74} 50C{x + 70} 100 {x + 52} 150 {x + 44} 196C{x + 38} 226 {x + 36} 246 {x + 42} 262C{x + 56} 272 {x + 76} 268 {x + 84} 270C{x + 94} 274 {x + 104} 270 {x + 112} 266C{x + 122} 268 {x + 130} 262 {x + 137} 256C{x + 146} 256 {x + 154} 250 {x + 160} 243C{x + 168} 242 {x + 178} 236 {x + 184} 226C{x + 186} 190 {x + 176} 130 {x + 172} 50Z'
    toes = [(x + 63, 282, 22, 46, 3), (x + 99, 286, 13.5, 40, 0), (x + 125, 279, 12.5, 37, -5), (x + 149, 268, 12, 33, -10), (x + 172, 251, 11.5, 29, -16)]
    for k, (a, b, rx, ry, rot) in enumerate(toes):
        dead = k < (3 if wet else 2); c = ('#4b4738' if k else '#3c3a30') if dead and wet else '#2a2422' if dead else sk; f = .86 if dead and not wet else 1.06 if dead else 1
        g.group(f'transform="rotate({rot} {a} {b})"'); g.organ(f'M{a - rx * .9 * f:.1f} {b - ry}C{a - rx * .86 * f:.1f} {b - ry * .3:.1f} {a - rx * 1.12 * f:.1f} {b + ry * .1:.1f} {a - rx * f:.1f} {b + ry * .55:.1f}C{a - rx * .8 * f:.1f} {b + ry * f:.1f} {a + rx * .8 * f:.1f} {b + ry * f:.1f} {a + rx * f:.1f} {b + ry * .55:.1f}C{a + rx * 1.12 * f:.1f} {b + ry * .1:.1f} {a + rx * .86 * f:.1f} {b - ry * .3:.1f} {a + rx * .9 * f:.1f} {b - ry}Z', c, 'vols', 1); ny = b + ry * .5
        g.path(f'M{a - rx * .5:.1f} {ny - 5}Q{a} {ny - 10} {a + rx * .5:.1f} {ny - 5}L{a + rx * .55:.1f} {ny + 6}Q{a} {ny + 12} {a - rx * .55:.1f} {ny + 6}Z', '#ecd3c4' if not dead else '#5b4a3e', '#8f6a56' if not dead else '#171210', .8)
        if not dead: g.path(f'M{a - rx * .5:.1f} {b - 2}q{rx * .5:.1f} 4 {rx:.1f} 0', st='#a87a5f', w=1.2, op=.7)
        g.end()
    g.organ(d, sk, 'vol', 1)
    for k, w in enumerate((66, 99, 124, 147)): g.path(f'M{x + w} 246C{x + w + 2} 200 {x + 96 + k * 12} 140 {x + 104 + k * 10} 90', st='#a87a5f', w=3.2, op=.3, f='soft2')
    g.path(f'M{x + 88} 80C{x + 96} 130 {x + 84} 160 {x + 92} 200M{x + 92} 150C{x + 118} 160 {x + 128} 190 {x + 134} 214', st='#7f8fa8', w=3, op=.35, f='soft2')
    if wet: g.clip(f'ft{i}', d); g.group(f'clip-path="url(#ft{i})"'); g.path(ring(x + 82, 236, 70, 52, 14, .16, 5), '#7a2f35', op=.66, f='soft'); g.path(ring(x + 78, 258, 52, 30, 12, .16, 6), '#3e3a2c', op=.75, f='soft'); g.end()
    else: g.clip(f'ft{i}', d); g.group(f'clip-path="url(#ft{i})"'); g.path(f'M{x + 30} 250C{x + 60} 238 {x + 92} 246 {x + 114} 256L{x + 114} 290L{x + 30} 290Z', '#7c3428', op=.75, f='soft2'); g.end()
    if wet:
        for a, b, r in ((x + 62, 218, 13), (x + 94, 232, 9), (x + 108, 208, 7)): g.ell(a, b, r, r * .8, '#c79a5e', '#6d4a22', .8, f='volxs')
        g.path(f'M{x + 84} 262q6 16 -1 34', st='#d9c26d', w=6, op=.85, f='soft2')
    else: g.path(f'M{x + 40} 250C{x + 58} 240 {x + 90} 246 {x + 113} 257', st='#7d1f1b', w=2.6)
def gangrene():
    g = Real('Dry and wet gangrene of the forefoot'); foot(g, 40, 0, 1); foot(g, 340, 1, 2)
    g.t(150, 362, 'Dry gangrene', 16, True, C['grey'][0], 'middle'); g.t(450, 362, 'Wet gangrene', 16, True, C['red'][0], 'middle')
    for x, col, n in ((16, 'grey', ('Arterial occlusion, no infection', 'Black, dry, shrunken (mummified) toes', 'Clear line of demarcation')), (316, 'red', ('Bacterial infection of necrotic tissue', 'Edematous, moist, blisters, foul odour', 'No clear margin: spreads, sepsis risk'))):
        y = 368
        for t in n: g.circle(x + 6, y + 13, 3, C[col][0]); y = g.para(x + 16, y, t, 250, 14)
    g.y = y; return g.save('real-gangrene')
def valve():
    g = Real('Dystrophic calcification of an aortic valve (seen from above)')
    for cx, bad in ((150, 0), (450, 1)):
        g.organ(ring(cx, 160, 112, 108, 18, .02), '#d9705f', 'vol'); g.organ(ring(cx, 160, 92, 88, 18, .02), '#f2dccb', 'smooth', .8); g.ell(cx, 160, 84, 80, '#5a1a1c')
        for a in (90, 210, 330):
            p = lambda ang, r: (cx + 86 * r * math.cos(math.radians(ang)), 160 + 82 * r * math.sin(math.radians(ang)))
            in_ = .42 if not bad else .16
            q = [p(a - 58, 1), p(a - 30, 1), p(a, 1), p(a + 30, 1), p(a + 58, 1), p(a + 34, in_ + .28), p(a, in_ + (.16 if not bad else .02)), p(a - 34, in_ + .28)]
            g.organ(smooth(q, True), '#ecd3bd' if not bad else '#d6b48f', 'vols', 1)
            if bad:
                for k in range(9): an, rr = a + R.uniform(-40, 40), R.uniform(.42, .9); x, y = p(an, rr); g.organ(ring(x, y, R.uniform(6, 13), R.uniform(5, 10), 8, .2, k + a), '#f4ecd2', 'volxs', .7, ec='#8c7a4c')
    g.t(150, 292, 'Normal valve', 16, True, C['green'][0], 'middle'); g.t(450, 292, 'Calcified, stenotic valve', 16, True, C['red'][0], 'middle')
    a = g.para(150, 296, 'Thin, flexible cusps open widely', 250, 14, a='middle'); b = g.para(450, 296, 'Nodules of calcium stiffen the cusps; the opening is narrow', 260, 14, a='middle'); g.y = max(a, b)
    return g.save('real-valve', 'Dystrophic: damaged tissue, normal serum calcium. Metastatic: healthy tissue (kidneys, lungs, gastric mucosa), high serum calcium.')
def gej():
    g = Real('Barrett’s esophagus at the gastroesophageal junction')
    st = 'M206 50L206 214C206 236 196 256 176 272C150 292 112 300 78 296L70 338C104 350 128 358 156 378C190 404 250 416 300 398C368 372 402 306 392 240C386 192 344 170 312 186C298 194 290 204 288 214L288 50Z'
    g.organ(st, '#c8786a', 'vol')
    inn = 'M224 50L224 218C222 246 208 268 186 286C156 306 118 314 84 311L82 326C114 334 140 344 166 364C196 388 248 398 292 382C346 360 378 304 372 246C368 206 340 188 316 202C300 212 284 226 272 236C270 230 270 224 270 214L270 50Z'
    g.clip('gejc', inn); g.organ(inn, '#d2655c', 'smooth', .9); g.group('clip-path="url(#gejc)"')
    g.path('M216 40L280 40L280 150L272 172L264 140L257 178L248 148L240 184L232 146L224 176L214 160Z', '#f3d2c4')
    for k in range(5): g.path(f'M{229 + k * 9} 44L{230 + k * 9} {150 + (k % 2) * 14}', st='#d59f8e', w=1.3, op=.7)
    for k in range(8): g.path(smooth([(262 + k * 13, 238 + abs(k - 5) * 3), (268 + k * 13, 292), (236 + k * 9, 338 + k * 5), (170 + k * 3, 316 + k * 7), (92, 318 + k)]), st='#9c3d38', w=5, op=.42, f='soft2')
    for k in range(32): g.circle(R.uniform(226, 268), R.uniform(172, 222), R.uniform(1.6, 3), '#a93c36')
    g.path('M224 230C238 222 256 222 271 232', st='#7c2520', w=2.4); g.end()
    g.label(420, 90, 262, 90, 'Squamous mucosa', 'Pale and smooth; not built for acid', 165); g.label(420, 182, 262, 200, 'Barrett’s segment', 'Salmon-coloured columnar mucosa with goblet cells (intestinal metaplasia)', 165, col=C['red'][0])
    g.label(170, 130, 226, 170, 'Displaced junction', 'Tongues of red mucosa extend up the esophagus', 150, 'end'); g.label(420, 306, 268, 229, 'Gastroesophageal junction', None, 165); g.t(270, 356, 'stomach', 15, True, '#fff', 'middle')
    g.y = 416; return g.save('real-barrett', 'Metaplasia protects against acid but is premalignant: surveillance endoscopy with biopsy looks for dysplasia.')
def necrosis():
    g = Real('What necrosis looks like in the organ'); w = 277; H = 196
    def box(k, t, s): x, y = 16 + (k % 2) * (w + 14), 44 + (k // 2) * (H + 14); g.rect(x, y, w, H, '#fbfcfe', '#ccd8e0'); g.t(x + w / 2, y + H - 32, t, 15.5, True, '#0b2f57', 'middle'); g.t(x + w / 2, y + H - 13, s, 13.5, False, '#334155', 'middle'); return x + w / 2, y + 76
    x, y = box(0, 'Coagulative', 'Kidney: pale, firm wedge-shaped infarct')
    kd = smooth([(x - 74, y + 20), (x - 78, y - 24), (x - 40, y - 60), (x + 26, y - 58), (x + 64, y - 26), (x + 40, y - 6), (x + 40, y + 12), (x + 62, y + 34), (x + 24, y + 62), (x - 40, y + 58)], True)
    g.organ(kd, '#9c4138', 'vol'); g.clip('kc', kd); g.group('clip-path="url(#kc)"')
    for a in (150, 185, 220, 262, 300, 108, 70): ex, ey = x + 6 + 46 * math.cos(math.radians(a)), y + 40 * math.sin(math.radians(a)); g.path(f'M{x + 14} {y + 2}L{ex + 12 * math.sin(math.radians(a)):.0f} {ey - 12 * math.cos(math.radians(a)):.0f}L{ex - 12 * math.sin(math.radians(a)):.0f} {ey + 12 * math.cos(math.radians(a)):.0f}Z', '#7a2a27', op=.8, f='soft2')
    g.path(f'M{x - 20} {y - 14}L{x - 92} {y - 34}L{x - 46} {y - 78}Z', '#8d1d1d', f='soft2'); g.path(f'M{x - 24} {y - 17}L{x - 86} {y - 34}L{x - 47} {y - 70}Z', '#efdcae', f='soft2'); g.end(); g.ell(x + 34, y + 3, 20, 13, '#f0d596', '#a77e35', .8, f='volxs')
    x, y = box(1, 'Liquefactive', 'Brain: soft, fluid-filled cavity')
    br = ring(x, y, 92, 64, 22, .045, 9); g.organ(br, '#d9b3a6', 'vol'); g.clip('bc', br); g.group('clip-path="url(#bc)"'); g.path(ring(x, y + 2, 74, 47, 20, .12, 4), '#f3e6da', f='soft2')
    for k in range(20): a = k * 18; rr = R.uniform(.62, .8); g.path(f'M{x + 94 * math.cos(math.radians(a)):.0f} {y + 66 * math.sin(math.radians(a)):.0f}Q{x + 80 * math.cos(math.radians(a + 6)):.0f} {y + 58 * math.sin(math.radians(a + 6)):.0f} {x + 92 * rr * math.cos(math.radians(a)):.0f} {y + 64 * rr * math.sin(math.radians(a)):.0f}', st='#8c5a50', w=2.2, op=.8)
    g.path(f'M{x} {y - 66}L{x} {y - 6}', st='#7d4c44', w=2.4); g.path(f'M{x - 6} {y - 12}C{x - 30} {y - 22} {x - 30} {y + 10} {x - 8} {y + 8}Z M{x + 6} {y - 12}C{x + 30} {y - 22} {x + 30} {y + 10} {x + 8} {y + 8}Z', '#54312f'); g.end()
    g.organ(ring(x + 56, y - 6, 27, 26, 11, .14, 2), '#c8a56b', 'vols', 1); g.path(ring(x + 57, y - 5, 18, 17, 10, .16, 3), '#6f5a35', f='soft2', op=.9)
    x, y = box(2, 'Caseous', 'Lung (tuberculosis): crumbly, cheese-like')
    lg = smooth([(x - 14, y - 68), (x + 24, y - 60), (x + 48, y - 20), (x + 62, y + 40), (x + 30, y + 54), (x - 26, y + 62), (x - 52, y + 44), (x - 50, y - 6), (x - 38, y - 48)], True); g.organ(lg, '#d98f88', 'vol'); g.clip('lc', lg); g.group('clip-path="url(#lc)"')
    for k in range(150): g.circle(R.uniform(x - 56, x + 64), R.uniform(y - 68, y + 62), R.uniform(1, 2.6), '#a8564f' if k % 2 else '#f0c0b8')
    g.end()
    for a, b, r in ((x - 6, y - 34, 17), (x + 20, y - 22, 11), (x - 24, y - 12, 9), (x + 6, y - 4, 7)): g.organ(ring(a, b, r, r * .88, 11, .13, int(r)), '#f3ecd0', 'volxs', 1.6, ec='#8f4a43'); [g.circle(a + R.uniform(-r, r) * .5, b + R.uniform(-r, r) * .5, 1.3, '#cbb98a') for _ in range(int(r))]
    x, y = box(3, 'Enzymatic fat necrosis', 'Pancreas: chalky white calcium soaps')
    g.organ(smooth([(x - 96, y + 26), (x - 84, y - 24), (x - 44, y - 30), (x + 10, y - 18), (x + 60, y - 38), (x + 100, y - 40), (x + 98, y - 16), (x + 56, y + 6), (x + 6, y + 20), (x - 42, y + 24), (x - 66, y + 48)], True), '#e2b06f', 'vol')
    for k in range(46): a = R.uniform(-80, 84); g.path(f'M{x + a:.0f} {y - 2 - a * .2 + R.uniform(-16, 18):.0f}q5 -6 10 0q-4 6 -10 0', st='#a8742f', w=1, op=.6)
    g.tube(f'M{x - 78} {y + 8}C{x - 40} {y - 4} {x + 20} {y + 2} {x + 86} {y - 28}', 6, '#e9d6a4', hl=False)
    for a, b, r in ((x - 56, y - 14, 10), (x - 20, y + 10, 8), (x + 16, y - 12, 9), (x + 44, y - 4, 6), (x - 70, y + 22, 7), (x + 74, y - 30, 6)): g.organ(ring(a, b, r, r * .75, 9, .2, int(a) % 9), '#fbf8ec', 'volxs', .7, ec='#a99c74')
    g.y = 44 + 2 * H + 14; return g.save('real-necrosis')
def fibres(g, cx, cy, n, r, f, seed):
    q = random.Random(seed); pts = []; tries = 0
    while len(pts) < n and tries < 9000:
        tries += 1; a, d = q.uniform(0, 2 * math.pi), math.sqrt(q.random()) * 100; x, y = cx + d * math.cos(a), cy + d * math.sin(a) * .92
        if all(math.hypot(x - u, y - v) > r * 1.72 for u, v in pts): pts.append((x, y))
    for k, (x, y) in enumerate(pts): f(x, y, k, q)
def atrophy():
    g = Real('Disuse atrophy: skeletal muscle in cross-section')
    for cx, r, col, n, t, s in ((150, 17, 'green', 60, 'Active muscle', 'Large, plump fibres'), (450, 17, 'red', 60, 'After weeks of immobility', 'Same number of fibres, much smaller; more connective tissue')):
        bad = cx > 300; g.organ(ring(cx, 160, 116, 106, 20, .015, 3), '#e9d3c8' if not bad else '#efe0c8', 'smooth', 1.4)
        def one(x, y, k, q, bad=bad):
            rr = r * (.57 if bad else 1.0); g.organ(ring(x, y, rr, rr * .96, 7, .1, k), '#b8504a' if not bad else '#b9665d', 'volxs', .7)
            a = q.uniform(0, 6.28); g.ell(x + rr * .82 * math.cos(a), y + rr * .82 * math.sin(a), 3, 1.7, '#4d3177', rot=math.degrees(a) + 90)
        fibres(g, cx, 160, n, r, one, 5); g.t(cx, 292, t, 16, True, C[col][0], 'middle'); y = g.para(cx, 296, s, 250, 14, a='middle')
    g.y = y; return g.save('real-atrophy', 'Fewer contractile proteins, same cells: reversible with use. Shortening of the muscle and joint capsule (contracture) may become permanent.')
def dmd():
    g = Real('Skeletal muscle: normal and Duchenne muscular dystrophy')
    for cx, bad in ((150, 0), (450, 1)):
        c = f'dm{bad}'; g.clip(c, f'M{cx - 130} 46h260v220h-260Z'); g.group(f'clip-path="url(#{c})"'); g.rect(cx - 130, 46, 260, 220, '#f3d9dc' if bad else '#fbeef0', r=0); q = random.Random(12)
        if bad:
            for k in range(26): x, y = cx + q.uniform(-130, 130), 46 + q.uniform(0, 220); g.path(f'M{x:.0f} {y:.0f}q30 -14 62 6', st='#d79ab0', w=9, op=.5, f='soft2')
        pts = []; t = 0
        while len(pts) < (34 if bad else 60) and t < 9000:
            t += 1; r = q.uniform(9, 27) if bad else q.uniform(19, 21); x, y = cx + q.uniform(-140, 140), 156 + q.uniform(-122, 122)
            if all(math.hypot(x - u, y - v) > (r + w) * (1.08 if bad else .93) for u, v, w in pts): pts.append((x, y, r))
        for k, (x, y, r) in enumerate(pts):
            kind = 'fat' if bad and k % 5 == 1 else 'nec' if bad and k % 9 == 4 else ''
            g.organ(ring(x, y, r, r * .96, 7 if not bad else 12, .07 if not bad else .04, k), {'fat': '#fffdf7', 'nec': '#e9b9bd', '': '#d9717f' if not bad else '#cf5f70'}[kind], 'volxs', .8, ec='#8a3345' if kind != 'fat' else '#b99a7a')
            if kind == '':
                for m in range(2): a = q.uniform(0, 6.28); z = .84 if not bad else (.84 if m else .1); g.ell(x + r * z * math.cos(a), y + r * z * math.sin(a), 3.4, 1.9 if z > .5 else 3, '#4d3177', rot=math.degrees(a) + 90)
            if kind == 'nec': [g.circle(x + q.uniform(-r, r) * .6, y + q.uniform(-r, r) * .6, 2.1, '#4d3177') for _ in range(9)]
        g.end(); g.rect(cx - 130, 46, 260, 220, 'none', '#8a97a8', 2)
        if bad: ft = next((x, y) for k, (x, y, r) in enumerate(pts) if k % 5 == 1 and cx - 90 < x < cx + 90 and 80 < y < 230); nc = next((x, y) for k, (x, y, r) in enumerate(pts) if k % 9 == 4 and k % 5 != 1 and cx - 115 < x < cx + 115 and 60 < y < 250); g.num(*ft, 1, 'amber'); g.num(*nc, 2, 'red')
    g.t(150, 288, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 288, 'Duchenne muscular dystrophy', 16, True, C['red'][0], 'middle'); a = g.para(150, 292, 'Fibres of even size, nuclei at the edge, dystrophin at the membrane', 260, 14, a='middle')
    g.para(450, 292, 'Uneven, rounded fibres with central nuclei; no dystrophin', 260, 14, a='middle'); g.key(a + 8, [('Adipose tissue', 'Replaces fibres: enlarged but weak calves (pseudohypertrophy)', 'amber'), ('Necrotic fibre', 'Without dystrophin the membrane tears; creatine kinase leaks out', 'red')], 2)
    return g.save('real-dmd', 'Pink bands between the fibres are fibrosis: the muscle is replaced and does not recover.')
def heart(g, x, y, s, hole=False, pal=None):
    """four-chamber section, viewer's left = client's right"""
    g.group(f'transform="translate({x} {y}) scale({s})"')
    g.organ('M-24 -92C-24 -120 -28 -138 -34 -150L-6 -150C0 -136 4 -118 6 -92Z', '#4b68a8', 'vols', 1); g.organ('M4 -92C6 -122 14 -140 24 -152L50 -146C40 -128 34 -112 34 -90Z', ART, 'vols', 1)
    g.organ('M-96 -96L-96 -150L-70 -150L-68 -92Z', '#4b68a8', 'vols', 1)
    g.organ('M-108 -62C-112 -96 -78 -108 -46 -98C-20 -92 -6 -92 14 -96C50 -106 98 -100 106 -62C116 -24 104 22 82 62C62 98 36 128 18 132C-14 128 -62 92 -86 52C-104 20 -108 -24 -108 -62Z', '#b2473f', 'vol', 1.6)
    ch = (('M-94 -62C-96 -86 -72 -92 -48 -86C-26 -82 -14 -76 -14 -58L-14 -34C-34 -24 -70 -24 -92 -34Z', '#5b76b3'), ('M-90 -18C-66 -8 -34 -8 -16 -18L-10 24C-6 62 0 92 4 106C-26 98 -58 66 -74 36C-84 16 -88 0 -90 -18Z', '#5b76b3'),
          ('M12 -58C12 -78 28 -84 48 -88C74 -90 92 -84 92 -58L90 -34C68 -24 34 -24 12 -34Z', '#d6554c'), ('M12 -18C32 -8 62 -8 82 -18C84 8 74 34 58 60C46 80 34 96 24 102C18 82 14 52 12 18Z', '#d6554c'))
    for d, c in ch: g.organ(d, c, 'vols', .9)
    if hole: g.organ('M-30 -52C-10 -58 10 -58 28 -52L30 -26C30 -8 26 8 22 14C8 22 -8 22 -22 14C-28 4 -30 -10 -30 -26Z', '#a0628a', 'smooth', 0, ec='#a0628a'); g.path('M-88 -26C-60 -4 -34 -14 -2 -20C28 -14 56 -4 84 -26', st='#f1ddc8', w=5)
    else:
        for a in (-1, 1): m = -52 if a < 0 else 47; g.path(f'M{m - 38} -28Q{m - 22} -10 {m - 5} 2M{m + 36} -28Q{m + 20} -10 {m + 5} 2', st='#f1ddc8', w=5); g.path(f'M{m - 5} 2L{m - 16} 40M{m + 5} 2L{m + 12} 42', st='#e7cdb4', w=1.4)
    g.end()
def avsd():
    g = Real('Atrioventricular septal defect in Down syndrome'); heart(g, 152, 208, 1.02); heart(g, 440, 208, 1.02, True)
    for a, b, c, d in ((478, 172, 414, 172), (476, 226, 410, 226)): g.path(f'M{a} {b}L{c + 10} {d}', st='#fff', w=7, op=.8); g.arrow(a, b, c, d, '#7a1010', 4, 14)
    for cx in (152, 440): g.t(cx - 56, 150, 'RA', 14.5, True, '#fff', 'middle'); g.t(cx + 54, 150, 'LA', 14.5, True, '#fff', 'middle'); g.t(cx - 50, 238, 'RV', 14.5, True, '#fff', 'middle') if cx > 300 else g.t(cx - 44, 268, 'RV', 14.5, True, '#fff', 'middle'); g.t(cx + 46, 268, 'LV', 14.5, True, '#fff', 'middle')
    g.t(152, 368, 'Normal heart', 16, True, C['green'][0], 'middle'); g.t(440, 368, 'Atrioventricular septal defect', 16, True, C['red'][0], 'middle'); a = g.para(152, 372, 'Intact septum, two separate valves', 250, 14, a='middle'); b = g.para(440, 372, 'One opening in the centre of the heart and one common valve: blood shunts from left to right', 280, 14, a='middle'); g.y = max(a, b)
    return g.save('real-avsd', 'More blood reaches the lungs: tachypnea, diaphoresis with feeds, poor weight gain (heart failure), later pulmonary hypertension.')
def marrow():
    g = Real('Bone marrow before and after chemotherapy')
    for cx, bad in ((150, 0), (450, 1)):
        g.clip(f'mw{bad}', f'M{cx - 130} 46h260v210h-260Z'); g.group(f'clip-path="url(#mw{bad})"'); g.rect(cx - 130, 46, 260, 210, '#f6e3e2' if not bad else '#fbf3ee', r=0); q = random.Random(21)
        g.organ(f'M{cx - 140} 40L{cx - 62} 40C{cx - 80} 90 {cx - 112} 100 {cx - 118} 150C{cx - 122} 196 {cx - 100} 214 {cx - 112} 262L{cx - 140} 262Z', '#e2a7b3', 'bone', 1, ec='#9d5a68'); fat = []
        t = 0
        while len(fat) < (7 if not bad else 34) and t < 6000:
            t += 1; r = q.uniform(15, 23); x, y = cx + q.uniform(-86, 130), 46 + q.uniform(0, 210)
            if all(math.hypot(x - a, y - b) > r + c + 1 for a, b, c in fat): fat.append((x, y, r))
        for x, y, r in fat: g.organ(ring(x, y, r, r * .95, 12, .04, int(r)), '#fffdf6', 'volxs', .9, ec='#c79c86')
        n = 0; t = 0; pts = []
        while n < (330 if not bad else 26) and t < 20000:
            t += 1; x, y = cx + q.uniform(-96 if 60 < t % 200 else -80, 130), 46 + q.uniform(0, 210)
            if x < cx - 88 or any(math.hypot(x - a, y - b) < c + 4 for a, b, c in fat) or any(abs(x - a) < 8 and abs(y - b) < 8 for a, b in pts): continue
            pts.append((x, y)); n += 1; k = n % 4
            if k == 0: g.rbc(x, y, 5, 0, 1)
            else: g.ell(x, y, 5.6, 5.4, '#d9b6d6' if k == 1 else '#e8a9b4', '#7b5487', .5); g.circle(x - .6, y - .4, 3.6, '#5a3a86' if k != 3 else '#7a3f7f')
        if not bad:
            for x, y in ((cx + 36, 104), (cx - 26, 196)): g.organ(ring(x, y, 21, 19, 11, .12, int(x)), '#eeb9cb', 'volxs', 1, ec='#8c4f77'); [g.circle(x + a, y + b, 7, 'url(#nucg)') for a, b in ((-6, -3), (4, -6), (7, 3), (-2, 5))]
        g.end(); g.rect(cx - 130, 46, 260, 210, 'none', '#8a97a8', 2)
    g.num(186, 104, 1, 'purple'); g.num(48, 70, 2, 'grey'); g.num(498, 150, 3, 'amber')
    g.t(150, 278, 'Normal cellularity', 16, True, C['green'][0], 'middle'); g.t(450, 278, 'Myelosuppression', 16, True, C['red'][0], 'middle')
    g.key(290, [('Megakaryocyte', 'Large cell that makes platelets', 'purple'), ('Bone', 'Trabecula around the marrow', 'grey'), ('Adipocytes', 'Fat fills the space of the lost blood-forming cells', 'amber')])
    return g.save('real-marrow', 'All three cell lines fall: neutropenia (infection), thrombocytopenia (bleeding) and anemia (fatigue). Lowest count about 7 to 14 days after treatment.')
def capleak():
    g = Real('Capillary leak in burn shock'); q = random.Random(4)
    for k, y0 in enumerate((46, 236)):
        bad = k; h = 170; g.clip(f'cl{k}', f'M16 {y0}h568v{h}h-568Z'); g.group(f'clip-path="url(#cl{k})"'); g.rect(16, y0, 568, h, '#fbe6da' if not bad else '#dcebf6', r=0)
        for m in range(16): x = q.uniform(10, 560); y = y0 + (q.uniform(4, 34) if m % 2 else q.uniform(138, 168)); g.path(f'M{x:.0f} {y:.0f}q34 -12 78 6', st='#e6b9a4' if not bad else '#b9d0e2', w=3, op=.7)
        a, b = y0 + 48, y0 + 122; g.rect(16, a, 568, b - a, '#f7cfc9' if not bad else '#f3b9b0', r=0)
        for m in range(7):
            x0 = 10 + m * 84; gap = 12 if bad else 1.5
            for yy, sgn in ((a, 1), (b, -1)): g.organ(f'M{x0 + gap / 2:.0f} {yy - 5}L{x0 + 84 - gap / 2:.0f} {yy - 5}L{x0 + 84 - gap / 2:.0f} {yy + 5}Q{x0 + 60} {yy + 5 + sgn * 6} {x0 + 42} {yy + sgn * 11}Q{x0 + 24} {yy + 5 + sgn * 6} {x0 + gap / 2:.0f} {yy + 5}Z' if sgn > 0 else f'M{x0 + gap / 2:.0f} {yy + 5}L{x0 + 84 - gap / 2:.0f} {yy + 5}L{x0 + 84 - gap / 2:.0f} {yy - 5}Q{x0 + 60} {yy - 11} {x0 + 42} {yy - 11}Q{x0 + 24} {yy - 11} {x0 + gap / 2:.0f} {yy - 5}Z', '#e0978c', 'volxs', .9); g.ell(x0 + 42, yy + sgn * 2, 13, 4, 'url(#nucg)')
        for m in range(10 if not bad else 17): x = 36 + m * (58 if not bad else 33.5); g.rbc(x, (a + b) / 2 + q.uniform(-14, 14), 13, q.uniform(-40, 40))
        pr = '#e0a72c'
        for m in range(17 if not bad else 6): g.circle(q.uniform(24, 576), q.uniform(a + 14, b - 14), 3.4, pr, '#8a6312', .7)
        if bad:
            for m in range(20): g.circle(q.uniform(24, 576), q.choice((q.uniform(y0 + 6, y0 + 34), q.uniform(y0 + 136, y0 + 164))), 3.4, pr, '#8a6312', .7)
            for m in range(1, 7): x = 10 + m * 84; g.arrow(x, a + 14, x, a - 28, '#1d5f9e', 3, 11); g.arrow(x, b - 14, x, b + 28, '#1d5f9e', 3, 11)
        g.end(); g.rect(16, y0, 568, h, 'none', '#8a97a8', 1.6); g.rect(24, y0 + 6, 214 if bad else 146, 25, '#fff', '#ccd8e0', 5); g.t(32, y0 + 24, 'After a major burn' + ' (24 h)' * 1 if bad else 'Normal capillary', 15, True, C['red' if bad else 'green'][0])
    g.key(418, [('Gaps between endothelial cells', 'Histamine and cytokines open the junctions', 'red'), ('Plasma protein leaks', 'Albumin (gold) pulls water and sodium with it', 'amber'), ('Red blood cells stay behind', 'Hemoconcentration: hematocrit rises, blood volume falls', 'purple')], 3, False)
    return g.save('real-capleak', 'Edema outside, hypovolemia inside. Fluid resuscitation refills the vessels until the capillaries recover, about 24 to 48 hours.')
def leg(g, cx, cy, bad, cast=None):
    """cross-section of the lower leg with its four compartments"""
    g.organ(ring(cx, cy, 122, 112, 22, .015, 2), '#e2b394' if not bad or cast else '#3b2a24', 'vol', 1.4)
    if cast: g.path(ring(cx, cy, 126, 116, 22, .012, 2), st='#f6f4ee', w=15); g.path(ring(cx, cy, 134, 124, 22, .012, 2), st='#9aa3ad', w=1.4); g.path(ring(cx, cy, 118, 108, 22, .012, 2), st='#b9bfc6', w=1.2)
    g.organ(ring(cx, cy, 108, 99, 22, .015, 2), '#f1d283', 'vols', .8); e = 1.05 if bad else .96
    m = '#a8453d' if not bad else '#8a3f4c'
    cs = ([(-64, -52), (-22, -66), (-10, -22), (-34, -2), (-70, -8), (-80, -30)], [(-82, -20), (-68, 2), (-60, 34), (-78, 40), (-93, 10)], [(-50, 6), (-16, -10), (34, -4), (50, 22), (20, 34), (-34, 36), (-54, 26)], [(-70, 44), (-20, 42), (34, 40), (66, 16), (82, 24), (58, 66), (6, 88), (-46, 78)])
    for k, q in enumerate(cs):
        g.organ(smooth([(cx + x * e, cy + y * e) for x, y in q], True), m, 'vols', 2.2 if bad else 1.6, ec='#f3e8dc'); xm = sum(p[0] for p in q) / len(q); ym = sum(p[1] for p in q) / len(q)
        for j in range(7): a = R.uniform(0, 6.28); r = R.uniform(4, 15); g.path(f'M{cx + xm + r * math.cos(a):.0f} {cy + ym + r * .7 * math.sin(a):.0f}q5 3 10 -1', st='#5e1f1c', w=1, op=.5)
    ti = [(cx + x, cy + y) for x, y in ((-10, -66), (22, -76), (52, -40), (50, -8), (18, -10), (0, -28))]; g.organ(smooth(ti, True), BONE, 'bone', 1.2, ec='#8c7a4c'); g.path(ring(cx + 26, cy - 40, 13, 13, 9, .1), '#c98b5c', op=.85, f='soft2')
    g.organ(ring(cx - 62, cy + 14, 11, 12, 9, .08, 3), BONE, 'volxs', 1, ec='#8c7a4c'); g.circle(cx - 62, cy + 14, 4, '#c98b5c')
    for x, y in ((-38, 2), (10, 14), (-22, 34)):
        r = (3.2, 3.4) if bad else (6, 7); g.ell(cx + x, cy + y, r[0], r[0] * (.7 if bad else 1), ART, '#5e1212', 1); g.ell(cx + x + 12, cy + y + 1, r[1], r[1] * (.45 if bad else 1), VEIN, '#1f2f55', 1); g.ell(cx + x + 5, cy + y + 10, 3.4, 2.6, '#f2d64b', '#8b6d0c', .8)
def compartment():
    g = Real('Circumferential burn: compartments of the lower leg'); leg(g, 150, 170, 0); leg(g, 450, 170, 1)
    for a in range(0, 360, 60): c, s_ = math.cos(math.radians(a + 25)), math.sin(math.radians(a + 25)); g.arrow(450 + 104 * c, 170 + 96 * s_, 450 + 76 * c, 170 + 70 * s_, '#ffffff', 3.4, 11)
    g.num(180, 128, 1, 'grey'); g.num(186, 224, 2, 'red'); g.num(150, 202, 3, 'blue') if False else g.num(170, 170, 3, 'blue')
    g.t(150, 302, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 302, 'Rigid eschar, edema inside', 16, True, C['red'][0], 'middle')
    g.key(312, [('Tibia', 'Bone and fascia do not stretch', 'grey'), ('Muscle compartment', 'Edema raises the pressure inside', 'red'), ('Artery, vein, nerve', 'Veins collapse first, then nerve and muscle lose perfusion', 'blue')])
    return g.save('real-compartment', 'Pain out of proportion and paresthesia come first. A lost pulse is a late sign. Eschar is released by escharotomy, fascia by fasciotomy.')
def castleg():
    g = Real('Compartment syndrome under a rigid cast'); leg(g, 150, 176, 0, 1); leg(g, 450, 176, 1, 1)
    for a in range(0, 360, 60): c, s_ = math.cos(math.radians(a + 25)), math.sin(math.radians(a + 25)); g.arrow(450 + 104 * c, 176 + 96 * s_, 450 + 76 * c, 176 + 70 * s_, '#ffffff', 3.4, 11)
    g.num(281, 176, 1, 'grey'); g.num(486, 230, 2, 'red'); g.num(470, 178, 3, 'blue')
    g.t(150, 326, 'Limb perfused', 16, True, C['green'][0], 'middle'); g.t(450, 326, 'Edema under the cast', 16, True, C['red'][0], 'middle')
    g.key(336, [('Cast', 'Rigid: it cannot expand', 'grey'), ('Muscle compartment', 'Edema raises the pressure inside', 'red'), ('Artery, vein, nerve', 'Compressed: cool, edematous toes, paresthesia, pain on passive stretch', 'blue')])
    return g.save('real-cast', 'Removing the cast lowers the pressure. If perfusion does not return, a fasciotomy is needed within hours.')
def melanoma():
    g = Real('ABCDE of melanoma'); w, h = 180, 128
    T = (('Benign nevus', 'Round, even border, one colour', 'green'), ('A  Asymmetry', 'The two halves do not match', 'red'), ('B  Border', 'Notched, blurred or irregular', 'red'), ('C  Colour', 'Brown, black, red, white or blue', 'red'), ('D  Diameter', 'More than 6 mm', 'red'), ('E  Evolving', 'Change in size, shape or colour', 'red'))
    for k, (t, s_, col) in enumerate(T):
        x, y = 16 + (k % 3) * (w + 14), 46 + (k // 3) * (h + 66); cx, cy = x + w / 2, y + h / 2; g.clip(f'me{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#me{k})"'); g.organ(f'M{x - 40} {y - 40}h{w + 80}v{h + 80}h-{w + 80}Z', '#e6b899', 'bone', 0)
        for j in range(26): a, b = x + R.uniform(0, w), y + R.uniform(0, h); g.path(f'M{a:.0f} {b:.0f}l{R.uniform(-14, 14):.0f} {R.uniform(-14, 14):.0f}', st='#b98a6c', w=.8, op=.5)
        for j in range(4): a, b = x + R.uniform(10, w - 10), y + R.uniform(8, h - 8); g.path(f'M{a:.0f} {b:.0f}q12 -16 30 -14', st='#5c4334', w=1.1, op=.7)
        if k == 0: g.organ(ring(cx, cy, 21, 21, 14, .015), '#8d5a3b', 'volxs', .5, ec='#7a4a30')
        if k == 1: g.organ(smooth([(cx - 38, cy - 4), (cx - 18, cy - 26), (cx + 8, cy - 18), (cx + 20, cy - 30), (cx + 44, cy - 6), (cx + 26, cy + 10), (cx + 30, cy + 34), (cx, cy + 20), (cx - 24, cy + 18)], True), '#5a3626', 'volxs', .5); g.path(f'M{cx} {y + 6}V{y + h - 6}', st='#fff', w=1.8, dash='5 5')
        if k == 2: g.organ(ring(cx, cy, 36, 30, 19, .24, 8), '#53301f', 'volxs', .5); g.path(ring(cx + 20, cy + 16, 22, 15, 12, .25, 3), '#7b4b33', op=.6, f='soft2')
        if k == 3:
            m = ring(cx, cy, 40, 31, 15, .13, 5); g.organ(m, '#6b422d', 'volxs', .5); g.clip('mc', m); g.group('clip-path="url(#mc)"'); [g.path(ring(cx + a, cy + b, r, r * .8, 10, .2, r), c, op=.92, f='soft2') for a, b, r, c in ((-18, -6, 17, '#1d1514'), (14, -14, 13, '#a43a30'), (20, 12, 12, '#46536e'), (-6, 18, 10, '#dcc4b2'))]; g.end()
        if k == 4: g.organ(ring(cx, cy - 10, 38, 33, 15, .09, 4), '#4a2b20', 'volxs', .5); g.line(f'M{cx - 38} {y + h - 16}H{cx + 38}M{cx - 38} {y + h - 22}v12M{cx + 38} {y + h - 22}v12', '#111827', 1.8); g.rect(cx - 27, y + h - 29, 54, 18, '#fff', None, 3); g.t(cx, y + h - 15, '> 6 mm', 13.5, True, '#111827', 'middle')
        if k == 5: [g.organ(ring(cx + a, cy, r, r * .9, 13, j, 6), c, 'volxs', .5) for a, r, j, c in ((-62, 9, .02, '#94623f'), (-24, 16, .09, '#6b412b'), (38, 31, .19, '#35201a'))]; g.arrow(cx - 50, cy, cx - 43, cy, '#111827', 2, 6)
        g.end(); g.rect(x, y, w, h, 'none', '#8a97a8', 1.6); yy = g.para(x, y + h + 2, t, w, 15, True, C[col][0]); g.para(x, yy, s_, w, 13.5, False, '#334155')
    g.y = 46 + 2 * (h + 66); return g.save('real-melanoma', 'Depth of invasion (Breslow thickness), not width, best predicts the outcome.')
def psoriasis():
    g = Real('Plaque psoriasis: skin in cross-section'); q = random.Random(6)
    for cx, bad in ((150, 0), (450, 1)):
        x0, x1 = cx - 130, cx + 130; top = 104 if not bad else 92; g.clip(f'ps{bad}', f'M{x0} 46h260v230h-260Z'); g.group(f'clip-path="url(#ps{bad})"'); g.rect(x0, 46, 260, 230, '#f4f8fc', r=0); g.organ(f'M{x0 - 20} {top + 18}H{x1 + 20}V300H{x0 - 20}Z', '#f0b9ae' if not bad else '#ee9f98', 'smooth', 0)
        for j in range(26): x, y = q.uniform(x0, x1), q.uniform(top + 70, 272); g.path(f'M{x:.0f} {y:.0f}q18 -7 38 3', st='#d98f86', w=2, op=.6)
        dep, base, st = (20, top + 34, 32.5) if not bad else (82, top + 52, 37.2); d = f'M{x0 - 20} {top}H{x1 + 20}V{base}'; x = x1 + 20
        while x > x0 - 20: d += f'C{x - st * .12:.0f} {base + dep * 1.25:.0f} {x - st * .52:.0f} {base + dep * 1.25:.0f} {x - st * .62:.0f} {base}C{x - st * .7:.0f} {base - 9} {x - st * .92:.0f} {base - 9} {x - st:.0f} {base}'; x -= st
        d += 'Z'; g.organ(d, '#c98aa8' if not bad else '#b9749a', 'vols', 1, ec='#6b3a62'); g.clip(f'pe{bad}', d); g.group(f'clip-path="url(#pe{bad})"')
        yy = top + 6
        while yy < base + dep: 
            xx = x0 + q.uniform(0, 6)
            while xx < x1: g.ell(xx + q.uniform(-2, 2), yy + q.uniform(-1, 1), 3.2, 2.5 if yy > top + 14 else 1.4, '#5b3a86', op=.75); xx += 11
            yy += 9
        g.end(); x = x1 + 20 - st * .81
        while x > x0 - 20:
            t = base + (4 if not bad else -2); g.tube(f'M{x - 3:.0f} {t + dep + 30}L{x - 3:.0f} {t + 9}Q{x:.0f} {t} {x + 3:.0f} {t + 9}L{x + 3:.0f} {t + dep + 30}' if bad else f'M{x - 2:.0f} {t + 40}L{x - 2:.0f} {t + 14}Q{x:.0f} {t + 9} {x + 2:.0f} {t + 14}L{x + 2:.0f} {t + 40}', 6.4 if bad else 3, ART, hl=False); x -= st
        if bad:
            for j in range(70): g.ell(q.uniform(x0, x1), q.uniform(base + dep * .5 + 40, 270), 3.4, 3.4, '#4d3177', op=.8)
        for j in range(5 if not bad else 13): y = top - (1.6 * j if not bad else 2.8 * j); g.path(smooth([(x, y + q.uniform(-1, 1) * (1 if not bad else 3)) for x in range(int(x0) - 10, int(x1) + 20, 26 if bad else 40)]), st='#d9a9ac' if not bad else ('#dfe3e9' if j % 2 else '#b9c0cb'), w=1.6 if not bad else 3)
        if bad: [g.path(f'M{x} {58 + q.uniform(-3, 3):.0f}q14 -9 32 -3l-4 7q-14 -3 -26 2Z', '#eef1f5', '#aab2be', .8) for x in range(int(x0) + 6, int(x1) - 20, 44)]
        g.end(); g.rect(x0, 46, 260, 230, 'none', '#8a97a8', 1.6)
    g.num(334, 74, 1, 'grey'); g.num(420, 170, 2, 'purple'); g.num(548, 152, 3, 'red'); g.t(150, 298, 'Normal skin', 16, True, C['green'][0], 'middle'); g.t(450, 298, 'Psoriatic plaque', 16, True, C['red'][0], 'middle')
    g.key(308, [('Silvery scale', 'Cells reach the surface in days instead of about 4 weeks', 'grey'), ('Thick epidermis', 'Long rete ridges: raised plaque', 'purple'), ('Dilated capillaries', 'Close to the surface: erythema, and pinpoint bleeding when scale is lifted (Auspitz sign)', 'red')])
    return g.save('real-psoriasis', 'Immune cells below the epidermis (T lymphocytes, dendritic cells) release TNF-α, IL-17 and IL-23, which drive the rapid cell turnover.')
def airway():
    g = Real('Inhalation injury: the trachea in cross-section')
    for cx, bad in ((150, 0), (450, 1)):
        g.organ(ring(cx, 164, 118, 108, 22, .012, 2), '#d08c7f', 'vol', 1.4); g.path(f'M{cx - 62} 236C{cx - 118} 190 {cx - 108} 92 {cx - 44} 76C{cx - 10} 68 {cx + 20} 68 {cx + 44} 76C{cx + 108} 92 {cx + 118} 190 {cx + 62} 236', st='#6f8794', w=24); g.raw(f'<g filter="url(#vols)"><path d="M{cx - 62} 236C{cx - 118} 190 {cx - 108} 92 {cx - 44} 76C{cx - 10} 68 {cx + 20} 68 {cx + 44} 76C{cx + 108} 92 {cx + 118} 190 {cx + 62} 236" fill="none" stroke="#d5e3ea" stroke-width="21" stroke-linecap="round"/></g>')
        g.path(f'M{cx - 52} 246Q{cx} 262 {cx + 52} 246', st='#a4473f', w=11); g.organ(ring(cx, 158, 82, 74, 20, .012, 3), '#e79a94' if not bad else '#c4403d', 'smooth', 1); r = 68 if not bad else 34
        g.organ(ring(cx, 158, r, r * .9, 18, .01 if not bad else .07, 4), '#33191a', 'smooth', 2.4, ec='#f1b9b0' if not bad else '#e5736c')
        if bad: [g.circle(cx + rr * math.cos(a), 158 + rr * .9 * math.sin(a), R.uniform(1.4, 3.6), '#15100f') for rr, a in ((R.uniform(30, 44), R.uniform(0, 6.28)) for _ in range(46))]
        g.line(f'M{cx} 158H{cx + r}', '#fff', 1.8); g.t(cx + r / 2, 152, 'r' if not bad else '½ r', 15, True, '#fff', 'middle')
    g.num(84, 92, 1, 'blue'); g.num(392, 176, 2, 'red'); g.num(474, 176, 3, 'grey') if False else g.num(450, 190, 3, 'grey')
    g.t(150, 294, 'Normal airway', 16, True, C['green'][0], 'middle'); g.t(450, 294, 'After smoke and heat', 16, True, C['red'][0], 'middle')
    g.key(304, [('Cartilage', 'A rigid ring: edema can only go inward', 'blue'), ('Edematous mucosa with soot', 'Edema increases for the first 24 hours', 'red'), ('Lumen', 'Half the radius means about 16 times the resistance', 'grey')])
    return g.save('real-airway', 'Hoarseness, stridor, singed nasal hair or sooty sputum: the airway is still open now, so it is secured early.')
ALL = (mesenteric, gangrene, valve, gej, necrosis, atrophy, dmd, avsd, marrow, capleak, compartment, castleg, melanoma, psoriasis, airway)
if __name__ == '__main__':
    import sys
    for f in ALL:
        if len(sys.argv) < 2 or f.__name__ in sys.argv: print(f())
