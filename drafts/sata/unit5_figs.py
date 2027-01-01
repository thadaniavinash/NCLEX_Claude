"""Drawings of the Unit 5 SATA set (files/rationale/sata5-*.svg). Pathophysiology only."""
from unit2_figs import flow  # noqa: F401  (also sets the path to drafts/rationales)
from realkit import *
from unit4_figs import neut
def red(g, x, y, r=13): g.circle(x, y, r, '#e0776f', '#b04a44', .9); g.circle(x, y, r * .42, '#f3b9b1')
def blast(g, x, y, r=27, auer=False, nr=.8, seed=1):
    """an immature cell: large pale nucleus with nucleoli, little cytoplasm; Auer rods if asked"""
    q = random.Random(seed); g.raw(f'<path d="{ring(x, y, r, r, 14, .03, seed)}" fill="#a9b8e6" stroke="#5b6ba8" stroke-width="1.2"/>'); dx = -r * (.96 - nr) * .7
    g.raw(f'<path d="{ring(x + dx, y + dx * .5, r * nr, r * nr, 12, .045, seed + 3)}" fill="#a07cc4" stroke="#6a4798" stroke-width="1"/>')
    for a in ((-.25, -.2), (.2, .18), (.1, -.38))[:3 if auer else 1]: g.circle(x + dx + a[0] * r, y + a[1] * r, r * .12, '#d9c6ee', '#7e5aad', .7)
    if auer:
        for a, b, c, d in ((.66, -.42, .84, .12), (.55, .5, .8, .3)): g.path(f'M{x + a * r:.1f} {y + b * r:.1f}L{x + c * r:.1f} {y + d * r:.1f}', st='#b3123f', w=2.8)
def lymph(g, x, y, r=17, seed=1):
    g.circle(x, y, r, '#b9c8ee', '#5b6ba8', 1); g.raw(f'<path d="{ring(x - 1, y, r * .86, r * .86, 12, .03, seed)}" fill="#54307f"/>')
    for a, b in ((-.4, -.2), (.1, -.45), (.35, .2), (-.15, .4)): g.circle(x + a * r, y + b * r, r * .13, '#7b57a8')
def band(g, x, y, r=19, rot=0): g.circle(x, y, r, '#f6e1ee', '#a67aa0', 1.1); g.raw(f'<g transform="rotate({rot} {x} {y})">'); g.path(f'M{x - r * .5:.1f} {y - r * .3:.1f}C{x - r * .5:.1f} {y + r * .75:.1f} {x + r * .5:.1f} {y + r * .75:.1f} {x + r * .5:.1f} {y - r * .3:.1f}', st='#6a4798', w=r * .42); g.end()
def gran(g, x, y, r, col):
    q = random.Random(int(x)); g.circle(x, y, r, '#f6e9f4', '#8b6a93', 1.1); g.ell(x - r * .35, y, r * .4, r * .5, '#6a4798'); g.ell(x + r * .38, y - r * .1, r * .36, r * .46, '#6a4798')
    for _ in range(30): a = q.uniform(0, 6.28); d = r * .84 * q.random() ** .5; g.circle(x + d * math.cos(a), y + d * math.sin(a), r * .12, col)
def smears():
    g = Real('Four leukemias in the peripheral blood'); w, h = 277, 158
    P = (('AML', 'Myeloblasts with Auer rods (red needles)', 'red'), ('ALL', 'Lymphoblasts: little cytoplasm, no Auer rods', 'amber'), ('CML', 'Granulocytes at every stage of maturation', 'blue'), ('CLL', 'Many small, mature lymphocytes; smudge cells', 'green'))
    for k, (t, s, c) in enumerate(P):
        x = 16 + (k % 2) * (w + 14); y = 70 + (k // 2) * 232; g.t(x, y - 9, t, 15.5, True, C[c][0]); g.clip(f'sm{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#sm{k})"'); g.rect(x, y, w, h, '#fdf6ee', r=0); q = random.Random(k + 5); big = []
        if k == 0: big = [(70, 62, 31), (170, 50, 30), (222, 118, 30), (120, 118, 29)]
        if k == 1: big = [(58, 50, 24), (122, 92, 24), (192, 52, 24), (240, 112, 23), (62, 122, 23), (172, 128, 22)]
        if k == 2: big = [(40, 42, 25), (100, 34, 19), (158, 52, 19), (220, 38, 19), (250, 92, 19), (62, 104, 20), (122, 98, 19), (184, 108, 19), (232, 136, 17), (26, 142, 17), (120, 140, 17)]
        if k == 3: big = [(40, 38, 17), (98, 54, 17), (156, 32, 17), (214, 52, 17), (254, 98, 17), (60, 100, 17), (176, 88, 17), (222, 132, 17), (28, 138, 17), (92, 138, 17)]; 
        if k == 3: big.append((134, 120, 24))
        R = []
        for _ in range(900):
            a, b = q.uniform(0, w), q.uniform(0, h)
            if all(math.hypot(a - m, b - n) > r + 15 for m, n, r in big) and all(math.hypot(a - m, b - n) > 25 for m, n in R): R.append((a, b))
        for a, b in R: red(g, x + a, y + b, 11.5)
        for m, (a, b, r) in enumerate(big):
            X, Y = x + a, y + b
            if k == 0: blast(g, X, Y, r, True, .78, m + 1)
            elif k == 1: blast(g, X, Y, r, False, .9, m + 1)
            elif k == 2:
                if m == 0: blast(g, X, Y, r, False, .76, 2)
                elif m in (2, 6): band(g, X, Y, r, 30 * m)
                elif m == 3: gran(g, X, Y, r, '#e2703a')
                elif m == 7: gran(g, X, Y, r, '#3b2a6b')
                else: neut(g, X, Y, r - 1, rot=m * 25)
            elif r == 24: g.ell(X, Y, 26, 17, '#b79bd0', rot=-20, op=.75, f='soft2'); g.ell(X + 8, Y - 3, 12, 8, '#9a78bd', rot=30, op=.7, f='soft2')
            else: lymph(g, X, Y, r, m + 1)
        g.end(); g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6); g.para(x, y + h + 6, s, w, 13.5, False, '#334155')
    g.y = 70 + 232 + h + 44; return g.save('sata5-smears', 'Acute = blasts (cells that never mature). Chronic = cells that look mature but are too many.')
def marrow():
    g = Real('Why acute leukemia causes pancytopenia'); w, h = 277, 196
    for k, (t, c) in enumerate((('Normal bone marrow', 'green'), ('Acute leukemia', 'red'))):
        x, y = 16 + k * (w + 14), 70; q = random.Random(3); g.t(x, 60, t, 15.5, True, C[c][0]); g.clip(f'ma{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#ma{k})"'); g.rect(x, y, w, h, '#fbeae4', r=0)
        g.organ(f'M{x - 20} {y - 20}H{x + 34}C{x + 18} {y + 60} {x + 44} {y + 120} {x + 22} {y + h + 20}H{x - 20}Z', BONE, 'bone', 1.1)
        fat = [(78, 40, 21), (226, 54, 24), (150, 152, 25), (242, 160, 20), (72, 142, 18)] if not k else [(236, 30, 13)]
        for a, b, r in fat: g.circle(x + a, y + b, r, '#fffdf8', '#d8b98f', 1.4)
        if not k: g.organ(ring(x + 148, y + 78, 30, 25, 14, .1, 2), '#f0c6d6', 'vols', 1, ec='#9a6580'); [g.ell(x + 148 + a, y + 78 + b, 9, 8, 'url(#nucg)') for a, b in ((-8, -5), (7, -6), (0, 7), (11, 5))]
        L = []
        for _ in range(9000):
            a, b = q.uniform(44, w), q.uniform(0, h); d = 11 if not k else 23
            if all(math.hypot(a - m, b - n) > r + d * .55 for m, n, r in fat) and (k or ((a - 148) / 38) ** 2 + ((b - 78) / 32) ** 2 > 1) and all(math.hypot(a - m, b - n) > d for m, n in L): L.append((a, b))
        for m, (a, b) in enumerate(L):
            X, Y = x + a, y + b
            if k: blast(g, X, Y, 11.5, False, .84, m % 7 + 1)
            elif m % 3 == 0: g.circle(X, Y, 5.3, '#c9453c', '#7d1717', .7)
            elif m % 3 == 1: g.circle(X, Y, 5.6, '#eadcf1', '#8b6a93', .7); g.circle(X, Y, 3.5, '#5b3a8c')
            else: g.circle(X, Y, 5.8, '#f6d9df', '#a8645b', .7); g.circle(X - .8, Y, 3.2, '#6d4a9c')
        g.end(); g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6)
        for a, b, n, cc in (((20, 30, 1, 'grey'), (148, 78, 2, 'purple'), (104, 104, 3, 'green')) if not k else ((168, 104, 4, 'red'),)): g.num(x + a, y + b, n, cc)
    g.key(282, [('Bone', 'Trabecula around the marrow', 'grey'), ('Megakaryocyte', 'Large cell that makes platelets', 'purple'), ('Blood-forming cells', 'Red cells and granulocytes at all stages', 'green'), ('Blasts', 'They fill the space and do not mature', 'red')], 2)
    return g.save('sata5-marrow', 'The marrow is full, but the blood lacks red blood cells, neutrophils and platelets.')
def hct():
    g = Real('What makes the hematocrit high?'); w = 180; top, bot = 92, 276
    for k, (t, c, lab, pl, cells) in enumerate((('Normal', 'green', '0.45 L/L', 97, 83), ('Relative', 'amber', '0.58 L/L', 60, 83), ('Absolute', 'red', '0.60 L/L', 75, 109))):
        m = 16 + 94 + k * (w + 14); g.t(m, 62, t, 15.5, True, C[c][0], 'middle'); total = pl + cells; y0 = bot - total; W2 = 27
        d = f'M{m - W2} {top - 12}V{bot - 16}Q{m - W2} {bot + 8} {m} {bot + 8}Q{m + W2} {bot + 8} {m + W2} {bot - 16}V{top - 12}'
        g.clip(f'hc{k}', d + 'Z'); g.group(f'clip-path="url(#hc{k})"'); g.rect(m - W2, y0, 2 * W2, pl, '#f3dc8c', r=0); g.rect(m - W2, y0 + pl, 2 * W2, cells + 12, '#a81f24', r=0); g.rect(m - W2, y0 + pl - 4, 2 * W2, 5, '#f4efe6', r=0); g.ell(m, y0, W2, 4, '#f9ecbc')
        q = random.Random(k); [g.rbc(m + q.uniform(-W2, W2), q.uniform(y0 + pl + 8, bot + 6), 6, q.uniform(-40, 40)) for _ in range(70 if k < 2 else 92)]
        g.rect(m - W2 + 5, top - 12, 7, bot - top + 8, '#ffffff', r=3); g.o[-1] = g.o[-1].replace('/>', ' opacity=".35"/>'); g.end(); g.path(d, st='#7b8794', w=2.2); g.ell(m, top - 12, W2, 4.5, 'none', '#7b8794', 2)
        g.t(m + W2 + 8, y0 + pl / 2 + 5, 'plasma', 13.5, False, '#6b4e00'); g.t(m + W2 + 8, y0 + pl + cells / 2 + 5, 'RBC', 13.5, True, '#8f1b1b'); g.t(m, bot + 30, lab, 14.5, True, C[c][0], 'middle')
    g.key(bot + 44, [('Normal', 'Red cells and plasma in proportion', 'green'), ('Relative polycythemia', 'Plasma is lost; the red cell mass is normal. Dehydration, burns, diuretics', 'amber'), ('Absolute polycythemia', 'The red cell mass is high. Polycythemia vera, hypoxemia', 'red')], 3, False)
    return g.save('sata5-hct', 'The same high hematocrit has two causes: too little plasma or too many red blood cells.')
def chrom(g, x, y, parts, w=26, cen=.3):
    """a chromosome drawn as two fused rounded arms; parts = [(height, colour)]"""
    H = sum(a for a, _ in parts); cy = y + H * cen; d = f'M{x - w / 2} {y + 10}Q{x - w / 2} {y} {x} {y}Q{x + w / 2} {y} {x + w / 2} {y + 10}V{cy - 9}Q{x + w / 2 - 7} {cy} {x + w / 2} {cy + 9}V{y + H - 10}Q{x + w / 2} {y + H} {x} {y + H}Q{x - w / 2} {y + H} {x - w / 2} {y + H - 10}V{cy + 9}Q{x - w / 2 + 7} {cy} {x - w / 2} {cy - 9}Z'
    i = f'ch{int(x)}{int(y)}'; g.clip(i, d); g.group(f'clip-path="url(#{i})"'); yy = y
    for h, c in parts:
        g.rect(x - w / 2, yy, w, h + .6, c, None, 0); [g.rect(x - w / 2, yy + 6 + j * 15, w, 5, shade(c, .8), None, 0) for j in range(int((h - 6) / 15))] if h > 16 else None; yy += h
    g.rect(x - w / 2 + 4, y, 5, H, '#ffffff', r=2); g.o[-1] = g.o[-1].replace('/>', ' opacity=".4"/>'); g.end(); g.path(d, st='#374151', w=1.6)
def phil():
    g = Real('The Philadelphia chromosome, t(9;22)'); nine, tt, abl, bcr = '#8fb8dd', '#e8b06a', '#c62f2f', '#2e7d4f'; y = 84
    chrom(g, 72, y, [(128, nine), (11, abl), (23, nine)]); chrom(g, 154, y, [(42, tt), (11, bcr), (50, tt)], cen=.24)
    chrom(g, 370, y, [(128, nine), (50, tt)], cen=.28); chrom(g, 462, y, [(42, tt), (11, bcr), (11, abl), (23, nine)], cen=.27)
    g.t(72, 72, '9', 16, True, INK, 'middle'); g.t(154, 72, '22', 16, True, INK, 'middle'); g.t(370, 72, '9 (longer)', 14.5, True, INK, 'middle'); g.t(462, 72, '22 (Ph)', 14.5, True, C['red'][0], 'middle')
    g.arrow(210, 160, 316, 160, '#5b3a8c', 3.4, 13); g.t(262, 148, 'pieces swap', 13.5, False, '#334155', 'middle')
    g.line(f'M{72 + 16} {y + 133}H100', '#1f2937', 1.3); g.t(103, y + 138, 'ABL', 14, True, abl); g.line(f'M{154 + 16} {y + 47}H182', '#1f2937', 1.3); g.t(185, y + 52, 'BCR', 14, True, bcr)
    g.line(f'M{462 + 16} {y + 53}H494', '#1f2937', 1.3); g.t(498, y + 50, 'BCR::ABL', 14, True, C['red'][0]); g.t(498, y + 67, 'fusion gene', 13.5, False, '#334155')
    g.y = 284; x0 = 16
    for k, (a, b, c) in enumerate((('Tyrosine kinase that is always on', 'The growth signal never stops', 'red'), ('Granulocytes multiply', 'They still mature, but they do not die on time', 'blue'), ('CML', 'High count with every stage, large spleen', 'purple'))):
        w = 176; x = x0 + k * (w + 20); g.rect(x, 284, w, 84, C[c][1], C[c][2]); yy = g.para(x + w / 2, 290, a, w - 16, 14.5, True, C[c][0], 'middle'); g.para(x + w / 2, yy + 1, b, w - 16, 13.5, False, '#334155', 'middle')
        if k < 2: g.arrow(x + w + 2, 326, x + w + 18, 326)
    g.y = 368; return g.save('sata5-phil', 'The change is acquired in one stem cell. It is not inherited and cannot be passed on to children.')
def plasma(g, x, y, rx=19, ry=14, rot=0):
    g.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot})">'); g.ell(0, 0, rx, ry, '#9db2e3', '#4d5f9c', 1.1); g.ell(rx * .02, 0, rx * .34, ry * .62, '#dfe6f8'); g.circle(rx * .42, 0, ry * .6, '#6a4798', '#45277a', 1)
    for a in range(0, 360, 60): g.circle(rx * .42 + ry * .38 * math.cos(math.radians(a)), ry * .38 * math.sin(math.radians(a)), ry * .13, '#3b1f66')
    g.end()
def myeloma():
    from unit4_figs import ab
    g = Real('How myeloma destroys bone'); w, h, y = 568, 236, 46; q = random.Random(5); g.clip('my', f'M16 {y}h{w}v{h}h-{w}Z'); g.group('clip-path="url(#my)"'); g.rect(16, y, w, h, '#fbe3da', r=0)
    top = smooth([(0, 238), (70, 232), (126, 226), (166, 214), (186, 248), (226, 262), (262, 250), (290, 264), (330, 262), (362, 242), (380, 214), (430, 226), (520, 232), (610, 236)])
    g.organ(top + f'L610 {y + h + 20}L0 {y + h + 20}Z', BONE, 'bone', 1.2)
    for _ in range(30): a, b = q.uniform(20, 580), q.uniform(268, y + h); g.ell(a, b, 4, 1.8, '#a38a5c', rot=q.uniform(-20, 20))
    for m, (a, b) in enumerate(((216, 228), (322, 226))):
        g.organ(ring(a, b, 42, 25, 18, .09, m + 2), '#e39a92', 'vols', 1.2, ec='#8a4038'); [g.ell(a + c, b + d, 8, 6.5, 'url(#nucg)') for c, d in ((-20, -3), (-6, 8), (8, -7), (22, 4))]
        for c in range(-24, 28, 8): g.path(f'M{a + c} {b + 20}v10', st='#8a4038', w=1.8)
    for a, b in ((52, 90), (104, 76), (160, 92), (78, 132), (132, 130), (192, 126), (236, 84), (44, 178), (98, 172), (152, 168), (250, 130)): plasma(g, a, b, rot=q.uniform(-40, 40))
    for _ in range(26): g.circle(q.uniform(180, 340), q.uniform(150, 196), 2.8, '#e0a72c', '#8a6312', .7)
    for a, b in ((300, 78), (334, 104), (366, 74), (398, 108), (430, 78), (350, 140), (392, 148)): ab(g, a, b, q.uniform(-50, 50), .8)
    g.tube(f'M470 {y - 20}C486 100 520 120 524 {y + h + 30}', 46, '#c8342f', cap='butt'); [g.rbc(484 + k * 8 if k < 4 else 516, 66 + k * 32, 9, 60) for k in range(6)]
    for k in range(6): g.circle(440 + (k % 3) * 18, 192 + (k // 3) * 14, 4, '#ffffff', '#475569', 1.2)
    g.arrow(378, 204, 428, 200, '#475569', 3, 11); g.end(); g.rect(16, y, w, h, 'none', '#8a97a8', 0, 1.6)
    for a, b, n, c in ((34, 64, 1, 'purple'), (344, 170, 2, 'amber'), (268, 210, 3, 'red'), (276, 262, 4, 'navy'), (452, 168, 5, 'grey'), (414, 64, 6, 'blue')): g.num(a, b, n, c)
    g.key(y + h + 14, [('Malignant plasma cells', 'They crowd the marrow: anemia', 'purple'), ('Cytokines', 'Switch on osteoclasts, switch off osteoblasts', 'amber'), ('Osteoclasts', 'Large cells that dissolve bone', 'red'), ('Lytic lesion', '“Punched-out” hole: pain, fracture', 'navy'), ('Calcium enters the blood', 'Hypercalcemia', 'grey'), ('M protein and light chains', 'Useless antibodies; light chains injure the kidney', 'blue')], 3)
    return g.save('sata5-myeloma', 'One malignant cell explains all of CRAB: calcium, renal, anemia, bone.')
def reed():
    g = Real('Lymph node biopsy in Hodgkin lymphoma'); y, w, h = 46, 568, 224; q = random.Random(8); g.clip('rs', f'M16 {y}h{w}v{h}h-{w}Z'); g.group('clip-path="url(#rs)"'); g.rect(16, y, w, h, '#f6e4ec', r=0); cx, cy = 270, 156; L = []
    for _ in range(9000):
        a, b = q.uniform(20, 582), q.uniform(y, y + h)
        if ((a - cx) / 92) ** 2 + ((b - cy) / 72) ** 2 > 1 and all(math.hypot(a - m, b - n) > 21 for m, n in L): L.append((a, b))
    for m, (a, b) in enumerate(L):
        if m % 9 == 4: gran(g, a, b, 11, '#e2703a')
        elif m % 13 == 6: plasma(g, a, b, 13, 9.5, q.uniform(0, 180))
        else: lymph(g, a, b, 8.6, m % 9 + 1)
    g.organ(ring(cx, cy, 80, 60, 18, .05, 6), '#eccfe0', 'vols', 1.3, ec='#8d5a7c')
    for s in (-1, 1): g.ell(cx + s * 31, cy, 27, 35, '#dcc7ea', '#5b3a8c', 2, rot=s * 8); g.circle(cx + s * 31, cy + 1, 11.5, '#a3243f', '#6e1228', 1.2)
    g.end(); g.rect(16, y, w, h, 'none', '#8a97a8', 0, 1.6)
    near = lambda f: min(((math.hypot(a - 440, b - 150), a, b) for m, (a, b) in enumerate(L) if f(m)))[1:]
    e = near(lambda m: m % 9 == 4); l = near(lambda m: m % 9 != 4 and m % 13 != 6 and math.hypot(L[m][0] - e[0], L[m][1] - e[1]) > 60); g.num(cx, cy - 46, 1, 'red'); g.num(e[0] + 17, e[1] - 15, 2, 'amber'); g.num(l[0] + 15, l[1] + 15, 3, 'purple')
    g.key(y + h + 14, [('Reed-Sternberg cell', 'Malignant B cell with two mirror-image nuclei and large nucleoli', 'red'), ('Eosinophil', 'Part of the reactive background', 'amber'), ('Lymphocytes', 'Reactive, not malignant', 'purple')], 3)
    return g.save('sata5-reed', '“Owl eyes” in a lymph node = Reed-Sternberg cell = Hodgkin lymphoma.')
def nodes():
    g = Real('How lymphoma spreads'); w, h = 277, 300
    N = [(104, 34), (94, 56), (174, 34), (184, 56), (112, 78), (168, 78), (46, 96), (58, 114), (232, 96), (220, 114), (130, 112), (150, 112), (140, 134), (140, 196), (130, 216), (150, 216), (140, 236), (84, 266), (98, 280), (194, 266), (180, 280)]
    E = [(0, 1), (1, 4), (2, 3), (3, 5), (4, 10), (5, 11), (6, 7), (7, 10), (8, 9), (9, 11), (10, 12), (11, 12), (12, 13), (13, 14), (13, 15), (14, 16), (15, 16), (16, 18), (18, 17), (16, 20), (20, 19)]
    for k, (t, c, bad) in enumerate((('Hodgkin lymphoma', 'blue', [0, 1, 4, 10]), ('Non-Hodgkin lymphoma', 'red', [2, 3, 6, 7, 13, 15, 16, 19]))):
        x, y = 16 + k * (w + 14), 70; g.t(x, 60, t, 15.5, True, C[c][0]); g.rect(x, y, w, h, '#fbf3ee', '#8a97a8', 0, 1.6)
        g.path(f'M{x + 22} {y + 172}Q{x + 80} {y + 142} {x + 138} {y + 160}Q{x + 200} {y + 142} {x + w - 22} {y + 172}', st='#a8453d', w=5); g.t(x + 12, y + 190, 'diaphragm', 13.5, False, '#7c2d25')
        for a, b in E: g.path(f'M{x + N[a][0]} {y + N[a][1]}L{x + N[b][0]} {y + N[b][1]}', st='#9db38a', w=3)
        for m, (a, b) in enumerate(N):
            r = 11.5 if m in bad else 6.5; g.organ(ring(x + a, y + b, r * 1.12, r, 10, .05, m + 1), C[c][0] if m in bad else '#a9c493', 'volxs', 1)
        g.organ(f'M{x + 206} {y + 198}c20 -8 34 8 30 24c-4 14 -22 18 -30 6c-6 -8 -8 -26 0 -30Z', '#8f4a5e', 'vols', 1)
        g.t(x + 196, y + 24, 'neck', 13.5, False, '#334155'); g.t(x + 10, y + 82, 'axilla', 13.5, False, '#334155'); g.t(x + 170, y + 138, 'mediastinum', 13.5, False, '#334155'); g.t(x + 26, y + 226, 'abdomen', 13.5, False, '#334155'); g.t(x + 10, y + 290, 'groin', 13.5, False, '#334155'); g.t(x + 204, y + 250, 'spleen', 13.5, False, '#334155')
        if k == 0: [g.arrow(x + a, y + b, x + c2, y + d, '#1d5f9e', 2.6, 9) for a, b, c2, d in ((76, 40, 70, 68), (84, 84, 108, 106))]
        else: g.circle(x + 62, y + 244, 10, C['red'][0], '#fff', 1.4); g.t(x + 76, y + 249, 'bowel', 13.5, True, C['red'][0])
    g.key(384, [('Contiguous', 'One group of nodes, then the next. Often neck and mediastinum', 'blue'), ('Non-contiguous', 'Several distant groups at once, and organs outside the nodes', 'red')], 2, False)
    return g.save('sata5-nodes', 'Hodgkin walks from node to node. Non-Hodgkin jumps.')
def svc():
    g = Real('A mediastinal mass compresses its neighbours'); y, w, h = 46, 300, 296; g.clip('sv', f'M16 {y}h{w}v{h}h-{w}Z'); g.group('clip-path="url(#sv)"'); g.rect(16, y, w, h, '#fbeee8', r=0)
    for s, d in ((0, 'M10 120C60 92 92 110 96 170C100 240 92 300 84 350H10Z'), (1, 'M322 120C276 92 244 112 240 170C236 226 262 250 258 350H322Z')): g.organ(d, '#eeb3ad', 'vol', 1.2)
    g.organ('M112 262C132 238 210 236 238 268C258 300 232 350 190 360C140 366 100 320 112 262Z', '#b5453c', 'vol', 1.3)
    g.tube('M196 30V150', 27, '#dcd3c0', cap='butt'); [g.path(f'M185 {44 + k * 13}q11 5 22 0', st='#9c927c', w=2.2) for k in range(9)]; g.tube('M194 146L150 190', 16, '#dcd3c0'); g.tube('M198 146L238 186', 16, '#dcd3c0')
    g.tube('M62 66Q110 74 126 104', 25, VEIN); g.tube('M282 62Q206 72 130 106', 23, VEIN); g.tube('M128 104V150', 25, VEIN, cap='butt'); g.tube('M128 148V214', 10, VEIN, cap='butt'); g.tube('M128 212V262', 25, VEIN, cap='butt')
    for k, (a, b, r) in enumerate(((162, 176, 34), (150, 216, 28), (186, 210, 30), (160, 140, 22), (196, 168, 22))): g.organ(ring(a, b, r, r * .88, 14, .07, k + 2), '#d9b98f', 'vols', 1.2, ec='#7a5a2c')
    g.end(); g.rect(16, y, w, h, 'none', '#8a97a8', 0, 1.6)
    for a, b, n, c in ((166, 196, 1, 'amber'), (106, 180, 2, 'blue'), (212, 92, 3, 'grey'), (190, 306, 4, 'red')): g.num(a, b, n, c)
    yy = 52
    for n, (a, b, c) in enumerate((('Enlarged lymph nodes', 'In the anterior and middle mediastinum', 'amber'), ('Superior vena cava', 'Blood from the head and arms cannot drain: edema of the face and neck, dilated neck and chest veins', 'blue'), ('Trachea and bronchi', 'Cough, dyspnea, wheeze; worse in the supine position', 'grey'), ('Heart', 'Shown for orientation', 'red')), 1):
        g.num(344, yy + 13, n, c); z = g.para(364, yy, a, 222, 14.5, True, C[c][0]); yy = g.para(364, z, b, 222, 13.5, False, '#334155') + 12
    g.y = y + h; return g.save('sata5-svc', 'A thin-walled vein with low pressure is easily compressed. The swelling is above the blockage.')
def tree():
    g = Real('Where each disorder arises'); y = 58; cols = (64, 196, 336, 500); heads = ('Stem cell', 'Blasts', 'Mature cells', 'If they multiply')
    for x, t in zip(cols, heads): g.t(x, y, t, 14.5, True, '#3f4a5a', 'middle')
    rowY = {'L': 118, 'M': 292}
    g.rect(138, 70, 116, 104, C['red'][1], C['red'][2]); g.rect(138, 240, 116, 104, C['red'][1], C['red'][2])
    g.circle(64, 206, 24, '#d8c9ec', '#5b3a8c', 1.3); g.circle(64, 206, 16, 'url(#nucg)'); g.arrow(84, 186, 134, 130); g.arrow(84, 226, 134, 284)
    blast(g, 196, 104, 23, False, .9, 2); blast(g, 196, 274, 25, True, .78, 3); g.t(196, 146, 'Lymphoblast', 13.5, False, INK, 'middle'); g.t(196, 165, 'ALL', 15.5, True, C['red'][0], 'middle'); g.t(196, 317, 'Myeloblast', 13.5, False, INK, 'middle'); g.t(196, 336, 'AML', 15.5, True, C['red'][0], 'middle')
    R = ((92, lambda a, b: lymph(g, a, b, 15, 2), 'B lymphocyte', 'CLL', 'In the marrow and blood', 'green', 122), (146, lambda a, b: lymph(g, a, b, 15, 4), 'B or T lymphocyte', 'Lymphoma', 'In the lymph nodes', 'blue', 122), (200, lambda a, b: plasma(g, a, b, 18, 13), 'Plasma cell', 'Multiple myeloma', 'Makes M protein', 'purple', 122), (262, lambda a, b: neut(g, a, b, 16), 'Granulocytes', 'CML', 'BCR::ABL fusion gene', 'amber', 292), (322, lambda a, b: [g.rbc(a - 7, b + 3, 11), g.rbc(a + 6, b - 3, 11)], 'Red blood cells', 'Polycythemia vera', 'JAK2 mutation', 'teal', 292))
    for b, f, t, dz, s, c, src in R:
        g.arrow(257, src, 300, b, h=8); f(318, b); ws = wrap(t, 13.5, 76); [g.t(339, b + 5 - (len(ws) - 1) * 8 + i * 16, ln, 13) for i, ln in enumerate(ws)]; g.arrow(424 if b == 262 else 416, b, 432, b, h=7); g.rect(434, b - 24, 150, 48, C[c][1], C[c][2]); g.t(509, b - 4, dz, 14.5, True, C[c][0], 'middle'); g.t(509, b + 14, s, 12.5, False, '#334155', 'middle')
    g.y = 356; return g.save('sata5-tree', 'Stopped at the blast stage = acute leukemia. Mature cells in excess = chronic leukemia, lymphoma, myeloma or polycythemia.')
def flows():
    flow('sata5-epo', 'Two roads to many red blood cells', [[('PRIMARY: polycythemia vera', 'JAK2 mutation in a stem cell', 'red'), ('SECONDARY', 'Hypoxemia, or a tumour that makes erythropoietin', 'blue')], [('The receptor is always on', 'Growth does not need erythropoietin', 'red'), ('The kidney releases more erythropoietin', 'The marrow obeys a normal signal', 'blue')], [('RBCs, WBCs and platelets rise', 'Erythropoietin is LOW', 'red'), ('Only RBCs rise', 'Erythropoietin is HIGH', 'blue')]], 'Ask who gives the order: the marrow itself (primary) or erythropoietin (secondary).')
    flow('sata5-visc', 'Polycythemia vera: from too many cells to manifestations', [('All three cell lines multiply', 'JAK2 mutation', 'purple'), [('Thick, slow blood', 'Headache, dizziness, tinnitus, visual disturbances, thrombosis', 'red'), ('Full vessels', 'Ruddy face, hypertension, red palms', 'amber'), ('Rapid cell turnover', 'Uric acid rises: gout, kidney stones', 'blue')]], 'Think of sludge: it flows slowly, and it clots.')
    flow('sata5-tls', 'Tumour lysis syndrome', [('Many malignant cells break down at once', 'Large tumour mass, rapid growth', 'purple'), [('Potassium ↑', 'Dysrhythmias', 'red'), ('Nucleic acids: uric acid ↑', 'Crystals in the tubules', 'amber'), ('Phosphate ↑', 'Binds calcium', 'blue')], ('Calcium ↓ and acute kidney injury', 'Tetany, seizures, oliguria', 'grey')], 'Everything that is inside a cell rises. Calcium is the one that falls.')
    flow('sata5-cll', 'CLL: many lymphocytes, little immunity', [('B lymphocytes that look mature accumulate', 'They live too long and do not work', 'purple'), [('Nodes, spleen and liver', 'Painless enlargement', 'blue'), ('Few normal antibodies', 'Recurrent infections', 'amber'), ('Autoantibodies', 'Hemolytic anemia, thrombocytopenia', 'red')], ('Late: bone marrow failure', 'Anemia, neutropenia, thrombocytopenia', 'grey')], 'The number of lymphocytes is high. Their quality is poor.')
def main():
    for f in (smears, marrow, hct, phil, myeloma, reed, nodes, svc, tree, flows): f()
if __name__ == '__main__': main()
