"""Drawings of the Unit 9 SATA set (files/rationale/sata9-*.svg). Pathophysiology only."""
from unit2_figs import flow, reuse
from realkit import *
from real_c import side
from figkit import timeline
def frame(g, x, y, w, h): g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6)
SKIN, TIS, UT = '#e3b494', '#fdf3ec', '#d9776f'
def panel(g, i, x, y, w, h, bg=TIS): g.rect(x, y, w, h, bg, r=0); g.clip(i, f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#{i})"')
def heads(g, X, w, y, items):
    for x, (t, c) in zip(X, items): g.t(x + w / 2, y, t, 15, True, C[c][0], 'middle')
def notes(g, X, w, y, items):
    """bold line + text under each panel"""
    ys = []
    for x, (a, b, c) in zip(X, items): z = g.para(x, y, a, w, 14, True, C[c][0]); ys.append(g.para(x, z + 2, b, w, 13.5, False, '#334155') if b else z)
    g.y = max(ys)
# ---------------------------------------------------------------- male
def shaft(g, cx, cy, k=1, full=False):
    """cross-section: two corpora cavernosa above, corpus spongiosum with the urethra below"""
    q = random.Random(6); g.organ(ring(cx, cy, 82 * k, 78 * k, 20, .01), SKIN, 'vol', 1.5, ec='#8a5a40'); g.organ(ring(cx, cy, 71 * k, 67 * k, 20, .01), '#f2d9c4', 'smooth', 1)
    for s in (-1, 1):
        g.organ(ring(cx + s * 31 * k, cy - 13 * k, 30 * k, 33 * k, 18, .01), '#8f2136' if full else '#c9686a', 'vols', 3, ec='#f6eee4'); g.ell(cx + s * 31 * k, cy - 13 * k, 31 * k, 34 * k, 'none', '#7c3a2c', 1)
        for _ in range(26 if full else 15):
            a, r = q.uniform(0, 6.28), q.uniform(.25, .82); g.ell(cx + s * 31 * k + r * 27 * k * math.cos(a), cy - 13 * k + r * 30 * k * math.sin(a), (4.6 if full else 3) * k, (3.6 if full else 2) * k, '#4f0d1f' if full else '#8e3038')
        g.circle(cx + s * 31 * k, cy - 13 * k, 3.6 * k, '#e2433f', '#7a1010', 1)
    g.organ(ring(cx, cy + 41 * k, 21 * k, 17 * k, 16, .01), '#dc938b', 'vols', 1.2); g.ell(cx, cy + 41 * k, 8 * k, 4.4 * k, '#f3dd9a', '#7c5a1c', 1.3)
    g.ell(cx, cy - 58 * k, 7 * k, (1.8 if full else 4.5) * k, '#4b6fb5', '#223e7a', 1)
def dorsal():
    g = Real('Where does the urethra open?'); panel(g, 'do', 16, 46, 262, 244); shaft(g, 147, 168, 1.1); g.end(); frame(g, 16, 46, 262, 244)
    g.t(147, 66, 'DORSAL (upper) side', 14, True, C['purple'][0], 'middle'); g.t(147, 282, 'VENTRAL (under) side', 14, True, C['blue'][0], 'middle')
    g.num(232, 100, 1, 'purple'); g.num(147, 177 + 16, 2, 'green'); g.num(232, 240, 3, 'blue'); g.path('M220 104L163 104', st=C['purple'][0], w=2); g.path('M220 240L160 222', st=C['blue'][0], w=2)
    side(g, 296, 52, (('Epispadias: dorsal', 'EPI = above. Rare. Part of the same defect as bladder exstrophy.', 'purple'), ('Normal urethra', 'Runs in the corpus spongiosum and opens at the tip of the glans.', 'green'), ('Hypospadias: ventral', 'HYPO = below. Common. The urethral folds did not fuse completely.', 'blue')), 288)
    g.y = 296; return g.save('sata9-dorsal', 'Cross-section of the penis. Both defects are present at birth.')
def priap():
    g = Real('Ischemic priapism: blood cannot leave'); X, w = (16, 307), 277
    heads(g, X, w, 60, (('Flaccid state', 'green'), ('Ischemic priapism', 'red')))
    for k, x in enumerate(X):
        panel(g, f'pr{k}', x, 70, w, 210); shaft(g, x + w / 2, 176, .98 if k == 0 else 1.16, bool(k)); g.end(); frame(g, x, 70, w, 210)
    notes(g, X, w, 290, (('Veins open', 'Small arteries fill the corpora slowly, and the veins drain them.', 'green'), ('Veins compressed', 'The corpora cavernosa are full of dark, hypoxic blood: rigid and painful. The corpus spongiosum and the glans stay soft.', 'red')))
    return g.save('sata9-priap', 'After about 4 hours the tissue becomes ischemic. Fibrosis and erectile dysfunction may follow.')
def testis(g, x, y, k=1, c='#e9cdb4', rot=0, dead=False):
    g.raw(f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">'); g.organ(smooth([(0, -34), (22, -24), (27, 4), (16, 30), (0, 36), (-16, 30), (-26, 4), (-21, -24)], True), '#6b2038' if dead else c, 'vol', 1.3, ec='#3d0f1d' if dead else '#8a5f46')
    g.organ(smooth([(-14, -38), (4, -42), (24, -30), (34, -4), (29, 24), (16, 40), (14, 34), (24, 14), (26, -6), (16, -26), (0, -34)], True), '#8a3a4e' if dead else '#d99a7a', 'vols', 1.1); g.end()
def descent():
    g = Real('Where can an undescended testis stop?'); panel(g, 'ds', 16, 46, 300, 330, '#fbeee4')
    g.organ(smooth([(-10, 30), (340, 30), (344, 210), (300, 306), (236, 268), (232, 312), (216, 352), (186, 364), (166, 350), (146, 364), (116, 352), (100, 312), (96, 268), (32, 306), (-12, 210)], True), '#ecc7ab', 'smooth', 1.4, ec='#9a6a4d')
    for s in (-1, 1): g.organ(smooth([(166 + s * 142, 92), (166 + s * 128, 76), (166 + s * 96, 108), (166 + s * 84, 168), (166 + s * 36, 222), (166 + s * 10, 226), (166 + s * 12, 242), (166 + s * 44, 240), (166 + s * 104, 196), (166 + s * 138, 140)], True), '#efe3cc', 'vols', 1.1, ec='#a08a63')
    g.path('M254 86C250 140 232 190 200 226C194 250 196 290 196 322', st='#2e7d4f', w=3, dash='8 6'); g.path('M78 86C82 140 100 190 132 226C138 250 136 290 136 322', st='#2e7d4f', w=3, dash='8 6')
    g.path('M262 196L196 236', st=C['grey'][0], w=2.4, dash='2 5')
    g.tube('M78 78C84 140 106 192 134 226C140 250 136 286 136 306', 5, '#c9868a', hl=False); testis(g, 136, 324, .5)
    testis(g, 250, 112, .42, '#e6b98f'); testis(g, 221, 196, .42, '#e6b98f'); testis(g, 196, 272, .42, '#e6b98f')
    g.num(250 + 27, 112, 1, 'red'); g.num(221 + 27, 190, 2, 'amber'); g.num(196 + 27, 266, 3, 'purple'); g.num(104, 334, 4, 'green'); g.end(); frame(g, 16, 46, 300, 330)
    side(g, 332, 52, (('Abdominal', 'Cannot be palpated. Highest risk of cancer.', 'red'), ('Inguinal canal', 'The most common place. Often palpable.', 'amber'), ('High scrotal', 'Just outside the external ring.', 'purple'), ('Normal place', 'The scrotum is cooler than the body, which sperm production needs.', 'green')), 252)
    g.y = 384; return g.save('sata9-descent', 'The green dashed line is the normal path. An ectopic testis lies away from this line, for example in the thigh or the perineum.')
def torsion():
    g = Real('Testicular torsion'); X, w, y, h = (16, 307), 277, 70, 252
    heads(g, X, w, 60, (('Normal', 'green'), ('Torsion', 'red')))
    for k, x in enumerate(X):
        c = x + w / 2; panel(g, f'to{k}', x, y, w, h); g.organ(smooth([(c - 40, y - 12), (c + 40, y - 12), (c + 62, y + 40), (c + 86, y + 130), (c + 66, y + 212), (c, y + 238), (c - 66, y + 212), (c - 86, y + 130), (c - 62, y + 40)], True), SKIN if not k else '#dd9a86', 'vol', 1.5, ec='#8a5a40')
        g.organ(smooth([(c - 26, y + 84), (c + 26, y + 84), (c + 62, y + 140), (c + 50, y + 200), (c, y + 222), (c - 50, y + 200), (c - 62, y + 140)], True), '#f6e6d6', 'smooth', 1.2, ec='#a8805f')
        if not k:
            for d, col, t in ((-9, ART, 5.5), (2, VEIN, 7.5), (12, '#e9d3b2', 4.5)): g.tube(f'M{c + d} {y - 12}C{c + d - 3} {y + 30} {c + d + 3} {y + 60} {c + d} {y + 116}', t, col)
            testis(g, c, y + 158, 1.1)
        else:
            tw = lambda a, e: 'M' + 'L'.join(f'{c + e * 9 * math.cos(t / 16 * math.pi + a) * (1 if t < 62 else max(.4, 1 - (t - 62) / 30)):.1f} {y - 12 + t * 1.42:.1f}' for t in range(0, 82, 2))
            for a, col, t in ((0, ART, 5.5), (2.1, VEIN, 9), (4.2, '#e9d3b2', 4.5)): g.tube(tw(a, 1), t, col)
            testis(g, c, y + 142, 1.14, rot=84, dead=True)
        g.end(); frame(g, x, y, w, h)
    notes(g, X, w, y + h + 10, (('The testis is fixed', 'It hangs vertically and cannot rotate on the spermatic cord.', 'green'), ('The cord is twisted', 'The thin-walled veins close first (edema), then the artery (infarction). The testis lies high and horizontal.', 'red')))
    return g.save('sata9-torsion', 'The chance of saving the testis falls quickly after about 6 hours.')
def bph():
    g = Real('What an enlarged prostate does to the urine flow'); X, w, y, h = (16, 307), 277, 70, 292; heads(g, X, w, 60, (('Normal', 'green'), ('Benign prostatic hyperplasia', 'amber')))
    for k, x in enumerate(X):
        c = x + w / 2; panel(g, f'bp{k}', x, y, w, h); W1 = 9 if not k else 18
        for s in (-1, 1): g.tube(f'M{c + s * 106} {y - 10}C{c + s * 112} {y + 40} {c + s * 104} {y + 70} {c + s * 64} {y + 104}', 9 if not k else 17, '#e6b9a0')
        o = [(c, y + 22), (c - 58, y + 34), (c - 82, y + 84), (c - 62, y + 130), (c - 18, y + 158), (c + 18, y + 158), (c + 62, y + 130), (c + 82, y + 84), (c + 58, y + 34)]; g.organ(smooth(o, True), '#c7776a', 'vol', 1.6)
        t = .82 if not k else .66; g.organ(smooth([(c + (a - c) * t, y + 88 + (b - y - 88) * t + (4 if not k else 0)) for a, b in o], True), '#f3dd9a', 'vols', 1.2)
        if k: [g.path(f'M{c + a} {y + b}q9 -7 17 0', st='#8f4a3e', w=3) for a, b in ((-60, 62), (-62, 92), (-50, 116), (44, 62), (46, 92), (34, 118))]; g.organ(ring(c - 14, y + 122, 9, 7, 8, .18), '#a9793f', 'volxs', 1)
        R1 = 42 if not k else 66; g.organ(smooth([(c - R1 * .6, y + 158), (c, y + 152), (c + R1 * .6, y + 158), (c + R1, y + 196), (c + R1 * .6, y + 240), (c, y + 250), (c - R1 * .6, y + 240), (c - R1, y + 196)], True), '#dba58a', 'vol', 1.5)
        if k:
            for s in (-1, 1): [g.organ(ring(c + s * a, y + b, r, r * .9, 10, .08, int(a + b)), '#e9c9a2', 'vols', 1.1, ec='#9a6a3a') for a, b, r in ((23, 178, 16), (28, 206, 18), (20, 230, 11), (46, 190, 9))]
        g.path(f'M{c} {y + 140}V{y + h + 6}' if not k else f'M{c} {y + 140}V{y + 158}', st='#f3dd9a', w=13); g.path(f'M{c} {y + 156}V{y + 246}', st='#8a5a2c', w=15 if not k else 6); g.path(f'M{c} {y + 152}V{y + 250}', st='#f3dd9a', w=12 if not k else 3.2); g.path(f'M{c} {y + 250}V{y + h + 6}', st='#f3dd9a', w=12 if not k else 5)
        g.end(); frame(g, x, y, w, h)
    a, b = X[0] + w / 2, X[1] + w / 2
    for x, yy, n in ((b - 58, y + 200, 1), (b + 72, y + 50, 2), (b + 2, y + 84, 3), (b + 106, y + 34, 4)): g.num(x, yy, n, ('amber', 'red', 'blue', 'purple')[n - 1])
    g.t(a, y + 92, 'Bladder', 14, True, '#5b4410', 'middle'); g.t(a + 50, y + 232, 'Prostate', 14, True, '#5b3a22')
    g.key(y + h + 12, [('Hyperplasia around the urethra', 'Hesitancy, weak stream, dribbling', 'amber'), ('Thick bladder wall', 'The detrusor muscle works harder: urgency, nocturia', 'red'), ('Residual urine', 'Infection and bladder calculi', 'blue'), ('Wide ureters', 'Back pressure: hydronephrosis, reduced GFR', 'purple')], 2)
    return g.save('sata9-bph', 'The nodules grow in the transition zone, right around the urethra, so urinary symptoms appear early.')
# ---------------------------------------------------------------- female
def uterus(g, cx, y, k=1, tube='#e2938c', cav='#9c2230', ov='#efe0cf'):
    """front section: uterus, tubes, ovaries, cervix, vagina; y = top of the fundus"""
    g.raw(f'<g transform="translate({cx} {y}) scale({k})">')
    for s in (-1, 1): g.tube(f'M{s * 40} 28C{s * 74} -8 {s * 122} -8 {s * 130} 32C{s * 132} 46 {s * 124} 54 {s * 118} 58', 13, tube); [g.path(f'M{s * 118} 54q{s * a} 10 {s * b} 20', st='#c96a66', w=4) for a, b in ((-10, -16), (0, -4), (8, 8))]; g.organ(ring(s * 102, 88, 26, 18, 14, .04, 3), ov, 'vols', 1.2, ec='#a5876a')
    g.tube('M0 182V250', 42, '#e3a098', cap='butt'); g.organ(smooth([(-52, 16), (0, 0), (52, 16), (54, 62), (28, 124), (24, 178), (-24, 178), (-28, 124), (-54, 62)], True), UT, 'vol', 1.4)
    g.organ(smooth([(-32, 34), (0, 38), (32, 34), (14, 86), (5, 134), (5, 180), (-5, 180), (-5, 134), (-14, 86)], True), cav, 'smooth', 2.4, ec='#f0a9a0'); g.path('M0 186V250', st='#8a2c33', w=5); g.end()
def pid():
    g = Real('Pelvic inflammatory disease: the infection ascends'); panel(g, 'pi', 16, 46, 318, 300); cx, y = 175, 74; P = '#c9bb4a'
    uterus(g, cx, y, 1, '#d1655f', '#a8382e')
    for s in (-1, 1): g.path(f'M{cx + s * 42} {y + 27}C{cx + s * 74} {y - 7} {cx + s * 122} {y - 7} {cx + s * 130} {y + 32}C{cx + s * 131} {y + 42} {cx + s * 126} {y + 50} {cx + s * 120} {y + 56}', st=P, w=6)
    g.organ(ring(cx + 104, y + 86, 36, 29, 14, .08, 5), '#b04a3c', 'vols', 1.4); g.organ(ring(cx + 104, y + 86, 25, 19, 12, .08, 2), P, 'smooth', 1.1); g.ell(cx, y + 186, 9, 4, P, '#8a7a1c', 1)
    q = random.Random(2)
    for _ in range(34): a, b = q.uniform(-6, 6), q.uniform(60, 246); g.circle(cx + a, y + b, 1.9, '#2b3f8c')
    for a, b in ((-112, 78), (-96, 90), (-118, 96)): g.ell(cx + a, y + b, 4, 3, P, '#8a7a1c', .8)
    g.path(f'M{cx - 120} {y + 104}q16 26 48 34', st='#f3e3dc', w=3.4); g.path(f'M{cx - 92} {y + 106}q12 16 34 18', st='#f3e3dc', w=3)
    g.arrow(cx - 14, y + 242, cx - 14, y + 200, '#1d5f9e', 3, 10); g.end(); frame(g, 16, 46, 318, 300)
    for x, yy, n, c in ((cx + 32, y + 214, 1, 'blue'), (cx, y + 62, 2, 'red'), (cx - 84, y - 8, 3, 'amber'), (cx + 130, y + 118, 4, 'purple'), (cx - 82, y + 150, 5, 'grey')): g.num(x, yy, n, c)
    side(g, 350, 50, (('Cervicitis', 'Mucopurulent discharge, friable cervix.', 'blue'), ('Endometritis', 'Lower abdominal pain, abnormal bleeding.', 'red'), ('Salpingitis', 'Pus and scars in the tubes.', 'amber'), ('Tubo-ovarian abscess', 'Adnexal mass and fever.', 'purple'), ('Adhesions', 'Chronic pelvic pain.', 'grey')), 234)
    g.y = 352; return g.save('sata9-pid', 'Scarred tubes: infertility when no ovum can pass, ectopic pregnancy when it gets stuck on the way.')
def gyn():
    g = Real('Three gynecologic cancers, three first signs'); panel(g, 'gy', 16, 46, 318, 300); cx, y = 175, 74; uterus(g, cx, y)
    g.organ(smooth([(cx - 30, y + 36), (cx + 2, y + 40), (cx + 8, y + 56), (cx - 2, y + 72), (cx - 12, y + 66), (cx - 20, y + 62)], True), '#e9c25a', 'vols', 1.3, ec='#5e430c')
    g.organ(smooth([(cx + 5, y + 160), (cx + 24, y + 158), (cx + 30, y + 176), (cx + 20, y + 192), (cx + 3, y + 188)], True), '#e9c25a', 'vols', 1.3, ec='#5e430c')
    g.organ(ring(cx - 102, y + 92, 40, 33, 14, .12, 4), '#e9c25a', 'vols', 1.5, ec='#5e430c'); [g.organ(ring(cx + a, y + b, r, r * .9, 9, .15, r), '#dba03c', 'volxs', .9, ec='#5e430c') for a, b, r in ((-116, 80, 11), (-92, 104, 13), (-84, 78, 8), (-60, 136, 7), (-46, 158, 5), (68, 130, 6), (-120, 138, 6), (90, 150, 5))]
    g.end(); frame(g, 16, 46, 318, 300)
    for x, yy, n, c in ((cx + 24, y + 62, 1, 'red'), (cx + 48, y + 180, 2, 'blue'), (cx - 130, y + 40, 3, 'purple')): g.num(x, yy, n, c)
    side(g, 350, 52, (('Endometrial', 'POSTMENOPAUSAL BLEEDING, early. Cause: estrogen without progesterone.', 'red'), ('Cervical', 'POSTCOITAL BLEEDING. Cause: persistent infection with high-risk HPV.', 'blue'), ('Ovarian', 'BLOATING, early satiety, increased abdominal girth, LATE. Spreads over the peritoneum.', 'purple')), 234)
    g.y = 352; return g.save('sata9-gyn', 'The uterus opens to the outside, so its cancers bleed early. The ovary lies free in the pelvis, so its cancer stays silent.')
def cin():
    g = Real('From normal cervical epithelium to invasive carcinoma'); w, h, y = 134, 212, 72; X = [16 + k * 145 for k in range(4)]; q = random.Random(8)
    heads(g, X, w, 61, (('Normal', 'green'), ('CIN 1', 'amber'), ('CIN 3', 'red'), ('Invasive', 'purple')))
    for k, x in enumerate(X):
        panel(g, f'ci{k}', x, y, w, h, '#f9dcd2'); base = y + 142; n = (1, 3, 7, 7)[k]; g.rect(x, y, w, 142, '#fbeadf', r=0)
        for r in range(7):
            yy = base - 10 - r * 20; bad = r < n and k > 0; f = r / 6
            for a in range(-1, 9 if (bad or r == 0) else int(8 - 3 * f)):
                st = 17 if (bad or r == 0) else 17 + 12 * f; cx = x + 6 + a * st + (r % 2) * st / 2
                if bad: z = q.uniform(5.4, 8); g.ell(cx, yy + q.uniform(-2, 2), 8.6, 9.4, '#efb6ad', '#a8645b', .8); g.ell(cx, yy + q.uniform(-2, 2), z * .8, z, '#3c2a6b', rot=q.uniform(-30, 30))
                elif r == 0: g.ell(cx, yy, 8, 9.5, '#f3c9bd', '#a8645b', .8); g.ell(cx, yy, 4, 5, '#6a4f9c')
                else: g.ell(cx, yy, st * .52, 9.6 - 5.5 * f, '#f8d9cc', '#b98073', .8); g.ell(cx, yy, 3.6 - 1.6 * f, 3.4 - 2 * f, '#7a62a8')
        L = f'M{x - 4} {base + 2}H{x + w + 4}' if k < 3 else f'M{x - 4} {base + 2}H{x + 34}M{x + 102} {base + 2}H{x + w + 4}'
        if k == 3:
            for _ in range(46):
                b = q.uniform(0, 62); a = q.uniform(36 - b * .1, 100 + b * .1); g.ell(x + a, base + 2 + b, 7.6, 8.2, '#efb6ad', '#a8645b', .7); g.ell(x + a, base + 2 + b, 4.6, q.uniform(4.6, 6.6), '#3c2a6b', rot=q.uniform(-40, 40))
        g.path(L, st='#3b2417', w=4.5); g.path(f'M{x - 5} {y + h - 9}C{x + 40} {y + h - 15} {x + 90} {y + h - 3} {x + w + 5} {y + h - 9}', st='#b9373b', w=8); g.end(); frame(g, x, y, w, h)
    notes(g, X, w, y + h + 10, (('Orderly layers', 'The cells mature and flatten.', 'green'), ('Lower third', 'Most regress without treatment.', 'amber'), ('Full thickness', 'Basement membrane is intact.', 'red'), ('Membrane broken', 'Reaches vessels and lymphatics.', 'purple')))
    return g.save('sata9-cin', 'Dark line: basement membrane. Progression usually takes years, so screening can find the precursor.')
def duct():
    g = Real('Breast cancer: from the duct into the tissue'); w, h, y = 182, 190, 72; X = [16 + k * 193 for k in range(3)]; q = random.Random(11)
    heads(g, X, w, 61, (('Normal duct', 'green'), ('Ductal carcinoma in situ', 'amber'), ('Invasive carcinoma', 'red')))
    for k, x in enumerate(X):
        panel(g, f'du{k}', x, y, w, h, '#fdf0d6'); cx, cy, R1 = x + 80, y + 90, 50 if not k else 60
        for _ in range(34): a, b = q.uniform(0, w), q.uniform(0, h); g.ell(x + a, y + b, 15, 13, '#fce3a4', '#d9b45e', .8)
        g.circle(cx, cy, R1 + 6, '#f5d9cb', '#3b2417', 3.4 if k < 2 else .01)
        if k == 2: [g.path(f'M{cx + 66 * math.cos(a)} {cy + 66 * math.sin(a)}A66 66 0 0 1 {cx + 66 * math.cos(b)} {cy + 66 * math.sin(b)}', st='#3b2417', w=3.4) for a, b in ((.9, 2.9), (3.1, 5.3))]
        n = 20; 
        for i in range(n): a = 2 * math.pi * i / n; g.ell(cx + R1 * .9 * math.cos(a), cy + R1 * .9 * math.sin(a), 8, 6.6, '#f0b9ad', '#a8645b', .8, rot=math.degrees(a)); g.ell(cx + R1 * .9 * math.cos(a), cy + R1 * .9 * math.sin(a), 3.4, 3.4, '#6a4f9c')
        if k:
            for _ in range(90): a, r = q.uniform(0, 6.28), R1 * .8 * math.sqrt(q.random()); g.ell(cx + r * math.cos(a), cy + r * math.sin(a), 7, 6.4, '#e9a59c', '#94483f', .7); g.ell(cx + r * math.cos(a), cy + r * math.sin(a), q.uniform(3.4, 5.2), 4, '#3c2a6b')
        g.tube(f'M{x + 168} {y - 8}C{x + 158} {y + 60} {x + 172} {y + 120} {x + 160} {y + h + 8}', 12, '#8fc29a', hl=False)
        if k == 2:
            for _ in range(52): r = q.uniform(56, 96); a = q.uniform(-.75, .8); g.ell(cx + r * math.cos(a), cy + r * math.sin(a), 6.6, 6, '#e9a59c', '#94483f', .7); g.ell(cx + r * math.cos(a), cy + r * math.sin(a), 4, 4, '#3c2a6b')
            for b in (26, 60, 104, 140, 168): g.ell(x + 163 + 3 * math.sin(b), y + b, 4.4, 4.4, '#3c2a6b')
        g.end(); frame(g, x, y, w, h)
    notes(g, X, w, y + h + 10, (('One layer of cells', 'The lumen is open.', 'green'), ('Cells fill the duct', 'The basement membrane is intact: no metastasis. Usually found only on a mammogram.', 'amber'), ('Through the membrane', 'The cells reach the lymph vessel (green) and the axillary lymph nodes.', 'red')))
    return g.save('sata9-duct', 'Dark ring: basement membrane. About three quarters of invasive breast cancers begin in the ducts.')
def skin():
    g = Real('Why breast cancer changes the skin'); w, h, y = 277, 206, 72; X = (16, 307); heads(g, X, w, 61, (('Dimpling', 'blue'), ('Peau d’orange', 'amber')))
    for k, x in enumerate(X):
        panel(g, f'sk{k}', x, y, w, h, '#ffffff'); q = random.Random(4)
        top = f'M{x - 5} {y + 40}C{x + 70} {y + 36} {x + 104} {y + 42} {x + 122} {y + 62}C{x + 132} {y + 74} {x + 146} {y + 74} {x + 156} {y + 62}C{x + 174} {y + 42} {x + 210} {y + 36} {x + w + 5} {y + 40}' if not k else f'M{x - 5} {y + 24}' + ''.join(f'q{w / 16 - 4:.1f} -7 {w / 8 - 7:.1f} 0q3.5 11 7 0' for _ in range(9))
        g.organ(top + f'V{y + h + 6}H{x - 5}Z', '#fbe0a0', 'smooth', .01); [g.ell(x + q.uniform(0, w), y + q.uniform(100, h), 15, 12, '#fce9b8', '#dcb765', .8) for _ in range(44)]
        g.path(top, st='#9a5f42', w=3); g.raw(f'<g transform="translate(0 {9 if not k else 15})">'); g.path(top, st='#e3a98a' if not k else '#eaa59a', w=16 if not k else 27); g.end()
        if k: [g.ell(x + a, y + b, 9, 5, '#9fd0ee', op=.75) for a, b in ((20, 44), (62, 40), (104, 45), (146, 40), (188, 45), (230, 41), (262, 45))]
        if not k:
            g.organ(smooth([(x + 112, y + 138), (x + 126, y + 128), (x + 139, y + 116), (x + 150, y + 128), (x + 170, y + 130), (x + 164, y + 146), (x + 178, y + 162), (x + 156, y + 166), (x + 142, y + 182), (x + 130, y + 166), (x + 108, y + 168), (x + 116, y + 152)], True), '#8d5a66', 'vols', 1.5, ec='#3d1b25')
            g.path(f'M{x + 139} {y + 84}V{y + 120}', st='#f7f2ea', w=6); g.path(f'M{x + 139} {y + 84}V{y + 120}', st='#a99a84', w=1.4); [g.path(f'M{x + a} {y + 58}C{x + a + b} {y + 100} {x + a - b} {y + 150} {x + a + b} {y + h + 6}', st='#f7f2ea', w=5) for a, b in ((40, 10), (236, -10))]
        else:
            g.tube(f'M{x - 6} {y + 76}C{x + 70} {y + 70} {x + 120} {y + 82} {x + w + 6} {y + 76}', 15, '#8fc29a', hl=False); [g.tube(f'M{x + a} {y + 76}C{x + a + 4} {y + 64} {x + a - 4} {y + 58} {x + a} {y + 48}', 6, '#8fc29a', hl=False) for a in (42, 110, 178, 246)]
            [g.ell(x + 120 + q.uniform(-26, 26), y + 77 + q.uniform(-4, 4), 5, 4.6, '#3c2a6b', '#1d1438', .6) for _ in range(20)]; g.organ(smooth([(x + 90, y + 128), (x + 130, y + 112), (x + 168, y + 132), (x + 176, y + 164), (x + 140, y + 184), (x + 98, y + 172)], True), '#8d5a66', 'vols', 1.5, ec='#3d1b25')
        g.end(); frame(g, x, y, w, h)
    notes(g, X, w, y + h + 10, (('The tumour pulls on a ligament', 'It shortens the suspensory (Cooper) ligament, which pulls the skin or the nipple inward.', 'blue'), ('Cancer cells block the lymph vessels', 'Lymph stays in the skin. The swollen skin looks like the peel of an orange.', 'amber')))
    return g.save('sata9-skin', 'Both are signs of cancer until proven otherwise, even without a palpable mass.')
# ---------------------------------------------------------------- infections
def germs():
    g = Real('Two bacteria, two ways to live'); X, w, y, h = (16, 307), 277, 72, 214; heads(g, X, w, 61, (('Neisseria gonorrhoeae', 'red'), ('Chlamydia trachomatis', 'purple'))); q = random.Random(9)
    panel(g, 'g0', X[0], y, w, h); cx, cy = X[0] + 138, y + 106; g.organ(ring(cx, cy, 112, 92, 20, .03, 3), '#f4dfe2', 'vol', 1.4, ec='#a36a7c')
    for a, b, r in ((-34, -30, 27), (18, -42, 25), (44, -2, 24)): g.organ(ring(cx + a, cy + b, r, r * .84, 12, .06, int(r)), '#7a5aa8', 'vols', 1, ec='#3c2a6b')
    for a, b, t in ((-66, 20, 20), (-34, 36, -30), (0, 24, 60), (-10, 58, 5), (32, 46, 40), (66, 34, -20), (-76, -14, 80), (-50, 62, 50), (62, -46, 30), (26, 72, 15)):
        g.raw(f'<g transform="translate({cx + a} {cy + b}) rotate({t})">'); [g.ell(s * 6.2, 0, 5.2, 7.4, '#d23b57', '#7a1230', 1.1) for s in (-1, 1)]; g.end()
    g.end(); frame(g, X[0], y, w, h)
    panel(g, 'g1', X[1], y, w, h); cx = X[1] + 138; g.organ(smooth([(cx - 96, y + 14), (cx + 96, y + 14), (cx + 104, y + 110), (cx + 96, y + 204), (cx - 96, y + 204), (cx - 104, y + 110)], True), '#f0b9ad', 'vols', 1.5, ec='#8f4c42'); [g.path(f'M{cx - 88 + a * 16} {y + 17}v-13', st='#8f4c42', w=2.4) for a in range(12)]
    g.ell(cx + 4, y + 168, 40, 25, 'url(#nucg)', '#3c2a6b', 1); g.organ(ring(cx - 4, y + 84, 72, 48, 18, .03, 6), '#dbe7f5', 'smooth', 2, ec='#3f6ea3')
    for _ in range(64): a, r = q.uniform(0, 6.28), math.sqrt(q.random()); z = q.choice((2.6, 2.6, 5.4)); g.circle(cx - 4 + 62 * r * math.cos(a), y + 84 + 38 * r * math.sin(a), z, '#5b2f8f' if z < 3 else '#b08fd6', '#3c2a6b', .7)
    g.end(); frame(g, X[1], y, w, h)
    notes(g, X, w, y + h + 10, (('Pairs inside a neutrophil', 'Gram-negative diplococci attach with pili. Many neutrophils arrive: thick, purulent discharge.', 'red'), ('Inclusion inside an epithelial cell', 'It can multiply only inside human cells. Little inflammation at first: often no manifestations.', 'purple')))
    return g.save('sata9-germs', 'Both spread upward from the cervix to the tubes, and from the urethra to the epididymis. Coinfection is common.')
def flows():
    flow('sata9-axis', 'Amenorrhea: at which level is the problem?', [('Hypothalamus: GnRH', 'Low energy intake, strenuous exercise, stress', 'purple'), ('Anterior pituitary: FSH and LH', 'Prolactin-secreting adenoma, postpartum necrosis (Sheehan syndrome)', 'blue'), ('Ovary: estrogen and progesterone', 'Turner syndrome, primary ovarian insufficiency, polycystic ovary syndrome', 'amber'), ('Uterus and outflow tract', 'Imperforate hymen, Müllerian agenesis, intrauterine adhesions, PREGNANCY', 'red')], 'Ovary fails: FSH is HIGH, because estrogen no longer inhibits the pituitary. Hypothalamus or pituitary fails: FSH is LOW or normal.')
    flow('sata9-prosta', 'Primary dysmenorrhea: prostaglandins', [('Ovulation, then progesterone falls', 'The secretory endometrium breaks down', 'purple'), ('Prostaglandin F2-alpha rises', 'Highest on the first 1 to 2 days of menses', 'amber'), [('Strong uterine contractions', 'The vessels are compressed', 'red'), ('Prostaglandin in the blood', 'Smooth muscle elsewhere responds', 'blue')], [('Myometrial ischemia', 'Crampy suprapubic pain', 'red'), ('Systemic manifestations', 'Nausea, diarrhea, headache', 'blue')]], 'No ovulation, no secretory endometrium, no primary dysmenorrhea. That is why it often starts months after menarche.')
    flow('sata9-estro', 'Too much estrogen, too little progesterone', [[('Obesity', 'Aromatase in adipose tissue makes estrogen', 'amber'), ('Anovulation (PCOS)', 'No corpus luteum, so no progesterone', 'blue')], ('UNOPPOSED ESTROGEN', 'The endometrium proliferates month after month', 'purple'), ('Endometrial hyperplasia', 'With atypia, it is a precursor of cancer', 'amber'), ('Endometrial adenocarcinoma', 'The fragile tissue bleeds early', 'red')], 'Estrogen builds the endometrium. Progesterone stabilizes it, and its withdrawal sheds it.')
    flow('sata9-hpv', 'HPV: from infection to cancer', [('High-risk HPV enters the basal cells', 'Transformation zone of the cervix. Types 16 and 18 cause about 70%', 'blue'), [('Cleared by the immune system', 'Most infections, within 1 to 2 years', 'green'), ('Persistent infection', 'More likely with smoking or immunodeficiency', 'amber')], [('No disease', 'Reinfection with other types is possible', 'green'), ('E6 and E7 inactivate p53 and RB', 'The cells divide without control', 'red')]], 'HPV infection is very common. Cervical cancer is rare. PERSISTENCE makes the difference.')
def syph():
    timeline('sata9-syph', 'Syphilis: the lesions heal, the infection stays', [('About 3 weeks', 'PRIMARY: chancre', 'One painless, firm ulcer. Nontender inguinal nodes. Contagious.', 'red'), ('Weeks to months later', 'SECONDARY: rash', 'Palms and soles, fever, generalized lymphadenopathy, condylomata lata. Highly contagious.', 'amber'), ('Months to years', 'LATENT', 'No manifestations; serology is positive. Secondary lesions may return in the first year.', 'grey'), ('Years later', 'TERTIARY: about one third', 'Aortitis and aneurysm, gummas, late neurosyphilis. Not contagious by sexual contact.', 'purple')], 'Neurosyphilis and transmission to the fetus can occur at ANY stage.', 112)
def main():
    for f in (dorsal, priap, descent, torsion, bph, pid, gyn, cin, duct, skin, germs, flows, syph): f()
if __name__ == '__main__': main()
