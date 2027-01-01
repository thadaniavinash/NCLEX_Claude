"""Realistic drawings for NURS 1021 Units 1 to 6 stand-alone questions (and the ones they share)."""
from realkit import *
from real_a import heart
R = random.Random(23)
def cols(g, y, items, xs, w, size=13.5):
    ys = []
    for x, (t, s, col) in zip(xs, items): yy = g.para(x, y, t, w, 15.5, True, C[col][0], 'middle'); ys.append(g.para(x, yy, s, w, size, False, '#334155', 'middle'))
    g.y = max(ys)
def side(g, x, y, items, w, gap=14):
    for n, (h, t, col) in enumerate(items): g.num(x + 12, y + 12, n + 1, col); y = g.para(x + 34, y, h, w - 34, 15, True, C[col][0]); y = g.para(x + 34, y, t, w - 34, 14, False, '#334155') + gap
    return y
def ecg():
    g = Real('Bradycardia and heart block on the ECG'); W0, H = 568, 74; mm = 4.6
    def beat(x, b, p=True, q=True, pr=0, w=1):
        d = ''
        if p: d += f'M{x:.1f} {b}q5 -9 10 0'
        return d
    rows = (('Sinus bradycardia, 40 beats/min', 'P before every QRS, regular, slow', [(20, 1, .16), (158, 1, .16), (296, 1, .16), (434, 1, .16)], None, 'blue'),
      ('First-degree block', 'Every PR interval is long (more than 0.20 s)', [(20, 1, .30), (135, 1, .30), (250, 1, .30), (365, 1, .30), (480, 1, .30)], None, 'teal'),
      ('Second-degree, Mobitz I (Wenckebach)', 'PR longer, longer, longer, then a QRS is dropped', [(16, 1, .18), (106, 1, .28), (196, 1, .38), (286, 0, 0), (376, 1, .18), (466, 1, .28)], None, 'amber'),
      ('Second-degree, Mobitz II', 'Constant PR, then a sudden dropped QRS: pacing', [(16, 1, .18), (106, 1, .18), (196, 0, 0), (286, 1, .18), (376, 1, .18), (466, 0, 0)], None, 'red'),
      ('Third-degree (complete) block', 'P waves and QRS complexes are unrelated: pacing', [(k * 78 + 14, 0, 0) for k in range(7)], [76, 268, 460], 'red'))
    y = 44; s1 = 25 * mm  # 25 mm/s: 1 s = 115 px
    for t, sub, ps, qs, col in rows:
        g.t(16, y + 14, t, 15, True, C[col][0]); g.t(584, y + 14, sub, 13, False, '#334155', 'end'); y += 21; g.rect(16, y, W0, H, '#fff6f4', r=0); m = ''; M = ''; k = 0
        while k * mm <= W0:
            z = f'M{16 + k * mm:.1f} {y}v{H}'; (M := M + z) if k % 5 == 0 else (m := m + z); k += 1
        k = 0
        while k * mm <= H: z = f'M16 {y + k * mm:.1f}h{W0}'; (M := M + z) if k % 5 == 0 else (m := m + z); k += 1
        g.path(m, st='#f6c9c2', w=.6); g.path(M, st='#e79a90', w=1); b = y + 50; ev = [(16 + x, 'p') for x, _, _ in ps]; ev += [(16 + x + pr * s1, 'n') for x, q, pr in ps if q] + [(16 + x, 'w') for x in (qs or [])]
        yy = [0.0] * (W0 + 1)
        def bump(c, w, h):
            for i in range(max(0, int(c - 16 - 4 * w)), min(W0, int(c - 16 + 4 * w)) + 1): yy[i] += h * math.exp(-((i + 16 - c) / w) ** 2)
        for x, kind in ev:
            if kind == 'p': bump(x + 5, 4.6, 6)
            else: wd = 1 if kind == 'n' else 2.4; bump(x - 3 * wd, 1.4 * wd, -4); bump(x + 1, 1.7 * wd, 36); bump(x + 5 * wd, 1.7 * wd, -9); bump(x + 30 + 6 * wd, 9, 8 if kind == 'n' else -9)
        g.path('M' + 'L'.join(f'{16 + i} {b - v:.1f}' for i, v in enumerate(yy)), st='#111827', w=1.7); g.rect(16, y, W0, H, 'none', '#d08a80', 0, 1); y += H + 8
    g.y = y - 4; return g.save('real-ecg-blocks', 'Unstable bradycardia (faint, hypotension, chest pain): stay with the client, atropine as ordered, prepare for transcutaneous pacing.')
def tamponade():
    g = Real('Cardiac tamponade and pulsus paradoxus')
    g.organ(smooth([(40, 122), (70, 86), (110, 72), (186, 70), (236, 88), (262, 130), (262, 190), (238, 246), (192, 290), (146, 296), (92, 268), (52, 222), (36, 168)], True), '#8d1f22', 'vol', 1.6); g.path(smooth([(40, 122), (70, 86), (110, 72), (186, 70), (236, 88), (262, 130), (262, 190), (238, 246), (192, 290), (146, 296), (92, 268), (52, 222), (36, 168)], True), st='#ecd6b4', w=5)
    heart(g, 150, 186, .76); g.num(62, 236, 1, 'red'); g.num(98, 200, 2, 'blue')
    x0, y0 = 316, 58; g.rect(x0, y0, 268, 150, '#f8fafc', '#ccd8e0'); g.rect(x0 + 70, y0, 66, 150, '#dbeafe', r=0); g.rect(x0 + 202, y0, 66, 150, '#dbeafe', r=0)
    d = ''; px = 0
    for k in range(12): cx = x0 + 6 + k * 22; ins = (70 <= k * 22 + 6 < 136) or k * 22 + 6 >= 202; h = 58 if ins else 98; b = y0 + 132; d += ('M' if not k else 'L') + f'{cx} {b}C{cx + 3} {b - h} {cx + 5} {b - h - 4} {cx + 8} {b - h * .8:.0f}L{cx + 11} {b - h * .5:.0f}L{cx + 13} {b - h * .56:.0f}L{cx + 21} {b}'
    g.path(d, st='#a11d1d', w=1.9); g.line(f'M{x0} {y0 + 41}H{x0 + 268}', '#475569', 1.2, '5 4'); g.line(f'M{x0} {y0 + 79}H{x0 + 268}', '#475569', 1.2, '5 4'); g.t(x0 + 103, y0 + 146, 'inspiration', 12.5, True, '#1d5f9e', 'middle'); g.t(x0 + 235, y0 + 146, 'inspiration', 12.5, True, '#1d5f9e', 'middle'); g.t(x0 + 8, y0 + 18, 'Arterial pressure', 13.5, True, '#0b2f57')
    y = g.para(x0, 212, 'Systolic pressure falls more than 10 mm Hg on inspiration (here 20 mm Hg)', 268, 14, True, C['red'][0]); g.y = 306
    g.key(max(y + 8, 312), [('Blood or fluid in the pericardial sac', 'The sac cannot stretch quickly', 'red'), ('Chambers cannot fill', 'On inspiration the right ventricle fills and pushes the septum into the left: stroke volume falls', 'blue')], 2)
    return g.save('real-tamponade', 'Beck triad: hypotension, distended jugular veins, muffled heart sounds. Call for help: pericardiocentesis relieves the pressure.')
def aaa():
    g = Real('Abdominal aortic aneurysm'); a, b = 150, 40
    for sg in (-1, 1):
        k = [(a + sg * (125 - x), y) for x, y in ((0, 120), (34, 130), (48, 175), (42, 225), (14, 248), (-12, 232), (-10, 205), (-2, 186), (-12, 165), (-16, 135))]; k = [(a + sg * d, y) for d, y in ((96, 104), (122, 112), (132, 146), (126, 186), (104, 204), (84, 192), (86, 170), (92, 154), (84, 136), (82, 116))]; g.organ(smooth(k, True), '#8e3a34'); g.tube(f'M{a + sg * 86} 158C{a + sg * 66} 190 {a + sg * 78} 260 {a + sg * 70} 372', 7, '#e0b77a')
    g.tube(f'M{a} 142C{a - 30} 140 {a - 56} 142 {a - 84} 152', 12, ART); g.tube(f'M{a} 142C{a + 30} 140 {a + 56} 142 {a + 84} 152', 12, ART); g.tube(f'M{a - 4} 340C{a - 14} 366 {a - 32} 384 {a - 46} 410', 22, ART, cap='butt'); g.tube(f'M{a + 4} 340C{a + 14} 366 {a + 32} 384 {a + 46} 410', 22, ART, cap='butt')
    d = f'M{a - 16} 50L{a + 16} 50L{a + 16} 178C{a + 20} 194 {a + 58} 206 {a + 60} 254C{a + 62} 302 {a + 32} 322 {a + 17} 350L{a - 17} 350C{a - 32} 322 {a - 62} 302 {a - 60} 254C{a - 58} 206 {a - 20} 194 {a - 16} 178Z'; g.organ(d, ART); g.clip('aa', d); g.group('clip-path="url(#aa)"'); g.path(ring(a + 46, 262, 22, 46, 12, .06), '#5a0f12', op=.55, f='soft'); g.end()
    g.path(ring(a + 74, 268, 24, 34, 12, .12, 4), '#5a0f12', op=.75, f='soft2'); g.path(f'M{a + 54} 246l7 8l-6 7l8 9l-5 8', st='#2a0507', w=2.6); g.num(a - 30, 252, 1, 'red'); g.num(a + 84, 270, 2, 'purple'); g.num(a - 74, 128, 3, 'amber')
    y = side(g, 304, 58, (('Weakened, dilated wall', 'Atherosclerosis, smoking and hypertension. Pulsatile abdominal mass: do NOT palpate it.', 'red'), ('Expansion or leak', 'Blood behind the peritoneum irritates nerves: NEW low back, flank or groin pain. Then hypotension and shock.', 'purple'), ('Renal arteries', 'Most aneurysms lie below them. After repair, watch urine output and creatinine.', 'amber')), 282); g.y = 414
    return g.save('real-aaa', 'Wider vessel, more wall tension: the larger the aneurysm, the more likely it is to rupture.')
def coronary():
    g = Real('Coronary artery in cross-section')
    for k, (cx, st) in enumerate(((108, 0), (300, 1), (492, 2))):
        g.organ(ring(cx, 136, 82, 80, 24, .012, k), '#e3b7a0', 'vol', 1.2); g.organ(ring(cx, 136, 70, 68, 24, .01, k), '#c4544c', 'vols', 1); g.organ(ring(cx, 136, 54, 52, 24, .01, k), '#f0c9bd', 'smooth', 1)
        if st == 0: g.organ(ring(cx, 136, 50, 48, 24, .01), '#7a1418', 'smooth', .8); [g.rbc(cx + 34 * r_ * math.cos(a), 136 + 34 * r_ * math.sin(a), 9, a * 50) for r_, a in ((R.uniform(.1, 1.1), a * .7) for a in range(9))]
        else:
            g.organ(ring(cx - 8, 140, 45, 42, 16, .04, 3), '#f3d98b', 'vols', 1); [g.circle(cx - 14 + R.uniform(-24, 18), 146 + R.uniform(-18, 20), R.uniform(2, 4.5), '#fff6cf', '#cfa94a', .6) for _ in range(34)]
            lm = ring(cx + 18, 118, 24, 19, 14, .05); g.organ(lm, '#7a1418', 'smooth', 4 if st == 1 else 1.6, ec='#e9d3c8')
            if st == 1: [g.rbc(cx + 18 + x, 118 + y, 7, x * 9) for x, y in ((-10, -4), (4, 5), (10, -7))]
            else: g.organ(smooth([(cx - 6, 122), (cx + 4, 98), (cx + 24, 99), (cx + 42, 112), (cx + 38, 132), (cx + 20, 138), (cx + 4, 142), (cx - 12, 146)], True), '#4d0a10', 'volxs', .8); [g.path(f'M{cx + x} {104 + j * 7}q14 {5 - j * 2} 28 {j}', st='#d9b8a8', w=1) for j, x in enumerate((0, -4, 2, -2, 4))]; g.path(f'M{cx - 8} 126l8 6l-10 8', st='#2a0507', w=2.4)
    cols(g, 222, (('Normal', 'Wide lumen', 'green'), ('Stable plaque', 'Thick cap, narrow lumen: angina with exertion, relieved by rest', 'amber'), ('Ruptured plaque', 'Thrombus closes the lumen: myocardial infarction, pain not relieved by rest', 'red')), (108, 300, 492), 176)
    return g.save('real-coronary', 'Aspirin and clopidogrel stop platelets from adding to the thrombus. Reperfusion opens the artery. Oxygen only if the reading is below 90%.')
def alveoli_():
    g = Real('What fills the alveolus?'); w = 277; H = 190
    for k, (t, s, col) in enumerate((('Normal', 'Air; thin walls; clear lung sounds', 'green'), ('Pulmonary edema (heart failure)', 'Fluid from the capillaries: crackles, pink frothy sputum', 'blue'), ('Consolidation (pneumonia)', 'Exudate, neutrophils, bacteria: bronchial breath sounds, purulent sputum', 'red'), ('Emphysema (COPD)', 'Walls destroyed: air trapping, less surface for gas exchange', 'amber'))):
        x, y = 16 + (k % 2) * (w + 14), 46 + (k // 2) * (H + 62); g.clip(f'al{k}', f'M{x} {y}h{w}v{H - 10}h-{w}Z'); g.group(f'clip-path="url(#al{k})"'); g.rect(x, y, w, H, '#f3b5ab' if k != 2 else '#e58f86', r=0); q = random.Random(31 + k)
        cs = [(x + 48, y + 50, 45), (x + 138, y + 40, 41), (x + 226, y + 52, 45), (x + 92, y + 130, 46), (x + 186, y + 134, 46), (x + 8, y + 140, 38), (x + 272, y + 140, 38)] if k != 3 else [(x + 72, y + 62, 66), (x + 202, y + 54, 64), (x + 130, y + 150, 58), (x + 262, y + 148, 50)]
        for a, b, r in cs: 
            i = f'{k}{int(a)}{int(b)}'; d = ring(a, b, r, r * .93, 16, .05 if k != 3 else .09, int(a)); g.organ(d, '#fdfeff', 'vols', 3 if k != 3 else 1.8, ec='#c9675f'); g.clip('a' + i, d); g.group(f'clip-path="url(#a{i})"')
            if k == 1: g.path(f'M{a - 60} {b - 4}q30 -7 60 0t60 0V{b + 70}H{a - 60}Z', '#f0a9b2', '#d27f8c', 1, op=.92); [g.circle(a + q.uniform(-r, r) * .8, b - 5 + q.uniform(-7, 7), q.uniform(2.5, 6), '#fff', '#d99aa5', .9, ) for _ in range(9)]
            if k == 2: g.rect(a - 60, b - 60, 120, 120, '#ecd98a', r=0); [(g.circle(a + u, b + v, 6.4, '#e9d3ea', '#7b5487', .7), [g.circle(a + u + e, b + v + f, 2.5, '#54307e') for e, f in ((-2.4, -1.6), (2.2, -1.4), (0, 2.4))]) for u, v in ((q.uniform(-r, r) * .85, q.uniform(-r, r) * .8) for _ in range(15))]; [g.circle(a + q.uniform(-r, r) * .85, b + q.uniform(-r, r) * .8, 1.5, '#1d3f6e') for _ in range(18)]
            g.end()
            if k != 3: g.path(smooth([(a + (r + 2) * math.cos(j * .5), b + (r + 2) * .93 * math.sin(j * .5)) for j in range(1, 7)]), st='#a11d1d', w=4, op=.75)
        g.end(); g.rect(x, y, w, H - 10, 'none', '#8a97a8', 1.6); yy = g.para(x, y + H - 7, t, w, 15, True, C[col][0]); g.para(x, yy, s, w, 13.5, False, '#334155')
    g.y = 46 + 2 * (H + 62) - 2; return g.save('real-alveoli')
def lungs(g, cx, cy, s=1.0, left=None):
    """anterior view; viewer's left = client's right lung"""
    g.group(f'transform="translate({cx} {cy}) scale({s})"'); g.tube('M0 -112V-44M0 -46Q-20 -26 -44 -14M0 -46Q24 -26 46 -14', 17, '#d5e0e6', hl=False); [g.path(f'M-7 {y}h14', st='#8fa5b1', w=2.2) for y in range(-106, -46, 9)]
    r = [(-34, -92), (-66, -84), (-98, -34), (-112, 32), (-112, 86), (-72, 74), (-34, 88), (-26, 30), (-30, -30)]; g.organ(smooth(r, True), '#e79c93', 'vol', 1.3); g.path('M-108 24Q-70 2 -30 -8M-106 40Q-74 44 -56 78', st='#9c4f49', w=1.6, op=.8)
    if left is None: g.organ(smooth([(34, -92), (66, -84), (98, -34), (112, 32), (112, 86), (76, 74), (50, 88), (56, 52), (40, 30), (30, -20)], True), '#e79c93', 'vol', 1.3); g.path('M106 30Q80 0 34 -40', st='#9c4f49', w=1.6, op=.8)
    g.end()
def pe():
    g = Real('Pulmonary embolism: from the leg to the lung'); lungs(g, 158, 170, 1.12); g.tube('M158 262C150 226 146 206 150 184C156 160 176 156 196 164C214 172 232 184 240 204M156 172C136 160 112 166 96 182C84 194 78 206 74 220', 14, VEIN); g.tube('M96 182C88 200 92 216 100 230M214 174C222 160 234 156 244 158', 8, VEIN)
    g.organ(smooth([(108, 170), (130, 162), (152, 168), (172, 162), (180, 170), (158, 180), (134, 174), (112, 184), (98, 194), (94, 184)], True), '#4d0a10', 'volxs', 1); g.organ(smooth([(74, 224), (100, 232), (92, 262), (60, 264), (42, 252)], True), '#7c3040', 'soft2' if False else 'vols', .8, ec='#7c3040'); g.num(136, 150, 1, 'red'); g.num(68, 246, 2, 'purple'); g.num(158, 278, 3, 'blue')
    side(g, 312, 52, (('Embolus', 'A thrombus from a deep leg or pelvic vein lodges in the pulmonary artery.', 'red'), ('Ventilated but not perfused', 'Dead space: sudden dyspnea, tachycardia, low oxygen reading, clear or diminished lung sounds, pleuritic pain.', 'purple'), ('Right ventricle strains', 'Distended neck veins, then hypotension in a massive embolism.', 'blue')), 274); g.y = 300
    return g.save('real-pe', 'Upright position and oxygen come first, then CT pulmonary angiography and anticoagulation.')
def tension():
    g = Real('Tension pneumothorax'); a = 160
    g.organ(smooth([(a - 60, 58), (a + 60, 58), (a + 112, 92), (a + 136, 170), (a + 138, 262), (a, 292), (a - 138, 262), (a - 136, 170), (a - 112, 92)], True), '#e6b899', 'vol', 1.3); g.organ(smooth([(a - 50, 76), (a - 96, 104), (a - 120, 176), (a - 122, 258), (a - 60, 244), (a - 26, 256), (a - 40, 150)], True), '#5b2a2c', 'smooth', 1); g.organ(smooth([(a + 34, 74), (a + 100, 100), (a + 124, 176), (a + 126, 270), (a + 60, 280), (a - 4, 262), (a - 12, 170), (a + 4, 100)], True), '#dcecf7', 'smooth', 1.2, ec='#6c8ba3')
    g.organ(smooth([(a - 58, 94), (a - 92, 118), (a - 110, 182), (a - 112, 244), (a - 78, 232), (a - 56, 236), (a - 60, 170)], True), '#d08a83', 'vol', 1.2); g.organ(smooth([(a + 16, 150), (a + 38, 160), (a + 42, 196), (a + 26, 224), (a + 6, 210), (a + 2, 176)], True), '#8d4a4a', 'vols', 1.2)
    for y in (108, 142, 176, 210, 244): g.path(f'M{a + 20} {y}Q{a + 86} {y - 16} {a + 124} {y + 20}M{a - 40} {y}Q{a - 90} {y - 16} {a - 122} {y + 20}', st='#f3ead2', w=8, op=.5)
    g.tube(f'M{a} 46C{a - 4} 80 {a - 26} 106 {a - 32} 140', 14, '#d5e0e6', hl=False); g.organ(smooth([(a - 48, 178), (a - 20, 170), (a + 4, 188), (a + 2, 226), (a - 26, 248), (a - 50, 224)], True), '#a83a34', 'vol', 1.2); g.path(f'M{a + 126} 132L{a + 146} 124', st='#1f2937', w=3); g.path(f'M{a + 34} 74Q{a + 26} 60 {a + 20} 48M{a - 40} 74Q{a - 32} 60 {a - 26} 48', st=VEIN, w=8)
    [g.arrow(a + 92, y, a + 54, y, '#1d5f9e', 3.6, 12) for y in (140, 190, 236)]; g.num(a - 12, 92, 1, 'red'); g.num(a + 100, 212, 2, 'blue'); g.num(a - 28, 212, 3, 'purple'); g.num(a + 24, 188, 4, 'amber')
    side(g, 322, 50, (('Trachea deviates', 'AWAY from the affected side: a late sign.', 'red'), ('Trapped air', 'Enters with each breath and cannot leave: absent breath sounds.', 'blue'), ('Heart and great veins compressed', 'Hypotension, distended jugular veins.', 'purple'), ('Collapsed lung', 'Severe dyspnea, falling oxygen reading.', 'amber')), 264, 11); g.y = 326
    return g.save('real-tension', 'Recognized by assessment, not by X-ray. Needle decompression is immediate, then a chest tube.')
def colon():
    g = Real('Diverticulosis of the sigmoid colon'); pts = []; 
    for i in range(5): cx = 52 + i * 66; pts += [(cx - 33, 136), (cx - 20, 116), (cx, 109), (cx + 20, 116)]
    pts.append((349, 136)); pb = [(x, 366 - y) for x, y in reversed(pts)]; sac = 'M-6 14C-8 4 -20 -2 -18 -18C-16 -32 16 -32 18 -18C20 -2 8 4 6 14Z'
    for x, y, a, bad in ((116, 108, -8, 0), (190, 102, 6, 0), (256, 106, 10, 0), (150, 260, 172, 0), (220, 264, 186, 1)): g.group(f'transform="translate({x} {y}) rotate({a})"'); g.organ(sac, '#c97a6c' if not bad else '#a11d1d', 'vols', 1); g.end()
    d = smooth(pts) + 'L' + smooth(pb)[1:] + 'Z'; g.organ(d, '#dc9282'); [g.path(f'M{19 + i * 66} 136C{9 + i * 66} 158 {9 + i * 66} 206 {19 + i * 66} 230', st='#8a4238', w=3, op=.4, f='soft2') for i in range(1, 5)]; g.tube('M20 164H348', 12, '#ecc3b0', cap='butt')
    g.path(ring(220, 262, 46, 32, 12, .1), '#c0262b', op=.4, f='soft'); g.num(190, 82, 1, 'navy'); g.num(236, 292, 2, 'red'); g.num(330, 164, 3, 'teal')
    side(g, 366, 52, (('Diverticula', 'Mucosa pushed out through weak points where vessels enter the muscle.', 'navy'), ('Diverticulitis', 'One sac becomes inflamed: left lower quadrant pain, fever, high WBC count.', 'red'), ('High pressure in the lumen', 'Small, hard stool raises it. Fibre and fluids make soft bulk and lower it.', 'teal')), 222); g.y = 318
    return g.save('real-diverticula', 'Diverticulosis: high fibre. Acute diverticulitis: rest the bowel first, then return to fibre after recovery.')
def hiatal():
    g = Real('Sliding hiatal hernia')
    for cx, bad in ((150, 0), (450, 1)):
        up = 64 if bad else 0
        es = f'M{cx - 20} 46L{cx - 20} {176 - up}' ; dd = f'C{cx - 20} 196 {cx - 34} 210 {cx - 66} 224C{cx - 88} 232 {cx - 104} 232 {cx - 110} 232L{cx - 114} 262C{cx - 86} 268 {cx - 64} 274 {cx - 40} 286C{cx - 2} 304 {cx + 50} 300 {cx + 78} 262C{cx + 98} 232 {cx + 92} 188 {cx + 62} 176C{cx + 40} 168 {cx + 24} 178 {cx + 12} 190L{cx + 12} 176L{cx + 12} 46Z'
        if bad: d = f'M{cx - 20} 46L{cx - 20} 88C{cx - 40} 96 {cx - 44} 128 {cx - 28} 150C{cx - 20} 160 {cx - 20} 170 {cx - 22} 180C{cx - 30} 206 {cx - 50} 218 {cx - 66} 224C{cx - 88} 232 {cx - 104} 232 {cx - 110} 232L{cx - 114} 262C{cx - 86} 268 {cx - 64} 274 {cx - 40} 286C{cx - 2} 304 {cx + 50} 300 {cx + 78} 262C{cx + 98} 232 {cx + 88} 196 {cx + 58} 188C{cx + 36} 184 {cx + 16} 186 {cx + 14} 172C{cx + 12} 160 {cx + 30} 148 {cx + 36} 130C{cx + 40} 108 {cx + 28} 92 {cx + 12} 88L{cx + 12} 46Z'
        else: d = es + dd
        g.organ(d, '#cf7c6d', 'vol', 1.4); w = 24 if not bad else 27
        for sg in (-1, 1): x0 = cx - 4 + sg * w; g.organ(f'M{x0} 158C{x0 + sg * 40} 150 {x0 + sg * 80} 160 {x0 + sg * 108} 190L{x0 + sg * 106} 202C{x0 + sg * 80} 174 {x0 + sg * 40} 164 {x0} 172Z', '#a8453d', 'vols', 1)
        if bad: g.path(f'M{cx - 4} 170C{cx - 10} 140 {cx + 2} 120 {cx - 4} 74', st='#e2c93a', w=5, op=.95); g.arrow(cx - 4, 92, cx - 4, 60, '#c7a30f', 5, 14)
    g.num(56, 176, 1, 'red'); g.num(116, 60, 2, 'blue'); g.num(432, 122, 3, 'amber'); g.t(150, 322, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 322, 'Hernia with reflux', 16, True, C['red'][0], 'middle')
    g.key(332, [('Diaphragm', 'Its hiatus helps to close the esophagus', 'red'), ('Esophagus', 'Acid causes pyrosis, worse when lying flat', 'blue'), ('Stomach above the diaphragm', 'Lower sphincter pressure is lost: acid flows up', 'amber')])
    return g.save('real-hiatal', 'Anything that raises abdominal pressure (large meals, tight clothing, bending, binder) pushes the stomach up. Gravity helps: raise the head of the bed.')
def cirrhosis():
    g = Real('Cirrhosis and portal hypertension'); d = smooth([(30, 128), (56, 88), (120, 72), (190, 78), (262, 98), (270, 116), (214, 146), (170, 186), (110, 214), (56, 206), (30, 172)], True); q = random.Random(8); g.organ(d, '#a0583a', 'vol', 1.4); g.clip('cr', d); g.group('clip-path="url(#cr)"')
    for _ in range(150): x, y, r = q.uniform(26, 270), q.uniform(70, 216), q.uniform(7, 14); g.organ(ring(x, y, r, r * .85, 9, .08, int(x)), q.choice(('#b26a41', '#a65a38', '#bd7a48', '#96502f')), 'volxs', 1, ec='#e0c49a')
    g.end(); g.path(d, st='#5b2e1c', w=1.4)
    g.tube('M168 300C172 262 164 230 142 196M170 262C210 262 250 250 290 236M172 284C190 300 206 312 232 322', 15, VEIN); g.organ(smooth([(286, 206), (306, 180), (336, 186), (344, 222), (330, 262), (300, 272), (284, 244)], True), '#6d2b45', 'vol', 1.3); g.tube('M236 60C236 100 240 130 248 150', 17, '#d99a8b', cap='butt'); [g.tube(f'M{x} 152C{x - 7} 134 {x + 8} 118 {x} 98C{x - 5} 86 {x + 5} 76 {x} 64', 5, VEIN, hl=False) for x in (232, 243)]; g.tube('M250 152C268 178 236 214 210 256', 6, VEIN)
    g.num(80, 146, 1, 'amber'); g.num(156, 246, 2, 'blue'); g.num(214, 84, 3, 'red'); g.num(316, 226, 4, 'purple')
    side(g, 362, 48, (('Nodules and scar', 'Few clotting factors: prolonged INR, spontaneous ecchymosis. Low albumin, high ammonia.', 'amber'), ('Portal vein', 'Scar blocks the flow: pressure rises, ascites forms.', 'blue'), ('Esophageal varices', 'Thin-walled: can bleed massively.', 'red'), ('Enlarged spleen', 'Traps platelets: thrombocytopenia.', 'purple')), 226, 10); g.y = 336
    return g.save('real-cirrhosis', 'Two reasons for bleeding: factors that are not made (liver) and platelets that are trapped (spleen).')
def biliary():
    g = Real('ERCP: the ducts and where problems start'); g.organ(smooth([(40, 96), (90, 60), (180, 58), (262, 80), (272, 96), (214, 122), (150, 146), (80, 144), (44, 126)], True), '#96452f', 'vol', 1.3)
    g.organ(smooth([(96, 134), (112, 124), (134, 140), (142, 168), (128, 184), (108, 176), (98, 156)], True), '#7f9a4a', 'vols', 1.2); g.tube('M150 128C158 150 166 160 168 178C170 214 160 244 138 262M136 150C146 160 156 164 167 168', 10, '#8fae52'); g.tube('M176 112C168 118 160 122 152 130', 8, '#8fae52')
    g.organ(smooth([(140, 226), (200, 206), (262, 196), (322, 178), (330, 200), (276, 226), (214, 244), (160, 262)], True), '#e2b06f', 'vol', 1.2); g.tube('M314 192C260 212 200 232 140 262', 6, '#f1dca4', hl=False); g.path('M96 190C60 196 56 260 70 300C84 326 128 326 154 316', st='#8a4238', w=40); g.tube('M96 190C60 196 56 260 70 300C84 326 128 326 154 316', 37, '#e39a8a', cap='butt')
    g.tube('M100 196C74 204 72 250 90 268L124 262', 9, '#374151'); g.circle(127, 262, 4, '#fff6b0', '#374151', 1.4); g.organ(ring(158, 226, 6, 6, 8, .12), '#d9c25a', 'volxs', .8)
    g.num(174, 200, 1, 'green'); g.num(250, 194, 2, 'amber'); g.num(138, 288, 3, 'blue'); 
    side(g, 350, 50, (('Common bile duct', 'A stone or infection here causes cholangitis: fever, jaundice, right upper quadrant pain.', 'green'), ('Pancreatic duct', 'Irritation by the contrast causes pancreatitis, the most common complication.', 'amber'), ('Endoscope', 'Mouth, esophagus, stomach, duodenum: NPO, remove dentures, check the gag reflex after.', 'blue')), 236); g.y = 338
    return g.save('real-ercp', 'Ask before: allergies (contrast), dentures, NPO, ride home. Watch after: fever and new abdominal pain.')
def pylorus():
    g = Real('Hypertrophic pyloric stenosis')
    for cx, bad in ((150, 0), (450, 1)):
        d = smooth([(cx + 34, 66), (cx + 82, 56), (cx + 112, 92), (cx + 108, 160), (cx + 62, 212), (cx, 218), (cx - 34, 206), (cx - 34, 168), (cx - 6, 162), (cx + 22, 138), (cx + 28, 100)], True); g.organ(d, '#d98476', 'vol', 1.4); g.organ(smooth([(cx + 48, 86), (cx + 80, 78), (cx + 96, 100), (cx + 92, 152), (cx + 54, 196), (cx + 4, 202), (cx - 14, 196), (cx - 14, 180), (cx + 12, 174), (cx + 42, 146)], True), '#f6d2c6' if not bad else '#f3e6bd', 'smooth', 1)
        th = 9 if not bad else 27; g.organ(smooth([(cx - 82, 188 - th), (cx - 50, 185 - th * 1.35), (cx - 12, 186 - th), (cx - 10, 190), (cx - 12, 192 + th), (cx - 50, 193 + th * 1.35), (cx - 82, 190 + th), (cx - 86, 189)], True), '#a8453d', 'vol', 1.3); lw = 13 if not bad else 3.4; g.path(f'M{cx - 100} 189H{cx + 2}', st='#f6d2c6' if not bad else '#f3e6bd', w=lw)
        g.tube(f'M{cx - 86} 189C{cx - 122} 184 {cx - 128} 220 {cx - 120} 258', 26, '#e39a8a', cap='butt'); g.tube(f'M{cx + 40} 74C{cx + 34} 62 {cx + 34} 54 {cx + 34} 44', 17, '#d99a8b', cap='butt')
        if bad: g.arrow(cx + 46, 150, cx + 40, 84, '#a11d1d', 5, 14)
    g.num(100, 162, 1, 'green'); g.num(400, 140, 2, 'red'); g.num(532, 124, 3, 'amber'); g.t(150, 288, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 288, 'Pyloric stenosis', 16, True, C['red'][0], 'middle')
    g.key(298, [('Open pylorus', 'Stomach empties into the duodenum', 'green'), ('Thick muscle, narrow channel', 'Firm, olive-shaped mass; ultrasound shows it', 'red'), ('Milk cannot pass', 'Projectile, non-bilious vomiting; the infant is hungry again', 'amber')])
    return g.save('real-pylorus', 'Vomiting loses HCl: low chloride, low potassium, metabolic alkalosis. Correct fluid and electrolytes before surgery.')
def gtube():
    g = Real('Gastrostomy site: healthy and infected')
    for cx, bad in ((150, 0), (450, 1)):
        g.clip(f'gu{bad}', f'M{cx - 130} 46h260v230h-260Z'); g.group(f'clip-path="url(#gu{bad})"'); g.rect(cx - 130, 46, 260, 230, '#f5f9fc', r=0)
        for y, h, c, f in ((112, 22, '#e3b092', 'smooth'), (132, 34, '#f2d283', 'vol'), (164, 26, '#a8453d', 'vol'), (188, 24, '#d98476', 'vol')): g.organ(f'M{cx - 160} {y}H{cx + 160}V{y + h}H{cx - 160}Z', c, f, .8)
        g.rect(cx - 130, 211, 260, 70, '#f8e3da', r=0)
        if bad: g.path(ring(cx, 124, 78, 26, 12, .08), '#b3202a', op=.65, f='soft'); g.organ(f'M{cx - 22} 110C{cx - 16} 150 {cx - 17} 180 {cx - 15} 212H{cx + 15}C{cx + 17} 180 {cx + 16} 150 {cx + 24} 110Z', '#d8c45a', 'volxs', .8)
        t = f'M{cx + (5 if bad else 0)} 30V232'; g.tube(t, 20 if not bad else 18, '#eef2f5', cap='butt'); g.organ(f'M{cx - 30} {98 if not bad else 78}H{cx + 30}V{109 if not bad else 89}H{cx - 30}Z', '#c9d6e4', 'volxs', 1, ec='#5a6b7d'); g.organ(ring(cx + (5 if bad else 0), 230, 34, 17, 18, .01), '#d9e6f2', 'smooth', 1, ec='#5a6b7d')
        if bad: [g.organ(ring(cx + a, 110 + b, r, r * .6, 9, .15, int(a + 50)), '#e2cf62', 'volxs', .7, ec='#97832a') for a, b, r in ((-26, 0, 9), (24, 1, 11), (44, 3, 6))]
        g.end(); g.rect(cx - 130, 46, 260, 230, 'none', '#8a97a8', 1.6)
    g.num(196, 104, 1, 'blue'); g.num(200, 230, 2, 'grey'); g.num(392, 122, 3, 'red'); g.num(506, 94, 4, 'amber'); g.t(150, 298, 'Healthy tract', 16, True, C['green'][0], 'middle'); g.t(450, 298, 'Infected, leaking site', 16, True, C['red'][0], 'middle')
    g.key(308, [('Outer disc', 'Rests lightly on dry skin; the tube turns freely', 'blue'), ('Inner balloon', 'Holds the tube against the stomach wall', 'grey'), ('Erythema', 'Bacteria grow in skin kept wet by leaking formula', 'red'), ('Purulent drainage', 'With fever, tachycardia and slow capillary refill: early sepsis', 'amber')], 2)
    return g.save('real-gtube')
ALL = (ecg, tamponade, aaa, coronary, alveoli_, pe, tension, colon, hiatal, cirrhosis, biliary, pylorus, gtube)
if __name__ == '__main__':
    import sys
    for f in ALL:
        if len(sys.argv) < 2 or f.__name__ in sys.argv: print(f())
