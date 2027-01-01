"""Drawings of the Unit 7 SATA set (files/rationale/sata7-*.svg). Pathophysiology only."""
from unit2_figs import flow
from realkit import *
from real_c import side
from unit4_figs import neut, bact
def frame(g, x, y, w, h): g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6)
_n = [0]
OUT = [(100, 10), (50, 24), (16, 80), (10, 140), (18, 200), (52, 256), (100, 270), (140, 250), (150, 210), (128, 176), (114, 140), (128, 104), (150, 70), (140, 30)]
PEL = '#ecd39a'
def kid(g, x, y, k=1, flip=False, big=1.0, pale=False, ureter=True, vessels=False, cortex='#b0533f', inner=None, over=None):
    """a kidney cut lengthwise, 160 x 280 before scaling, hilum on the right (on the left when flip); big > 1 = dilated pelvis; inner() draws clipped to the kidney, over() on top"""
    _n[0] += 1; i = f'kd{_n[0]}'; g.raw(f'<g transform="translate({x - 160 * k if flip else x} {y}) scale({k})">'); S = -1 if flip else 1  # mirrored by its coordinates: a mirrored transform turns the lighting black
    if vessels: g.tube('M128 128C160 122 190 116 236 112', 15, ART, hl=False); g.tube('M126 146C160 150 190 148 236 144', 19, VEIN, hl=False)
    d = smooth([(160 - a, b) for a, b in OUT] if flip else OUT, True); g.organ(d, cortex, 'vol', 1.5); g.clip(i, d); g.group(f'clip-path="url(#{i})"'); cx, cy = (48 if flip else 112), 140
    for a in (100, 128, 154, 180, 206, 232, 260):
        p = lambda r, t: (cx + S * r * math.cos(math.radians(t)), cy + 1.28 * r * math.sin(math.radians(t))); ap, b1, b2, bm = p(34 * big, a), p(76, a - 10), p(76, a + 10), p(84, a)
        g.organ(f'M{ap[0]:.1f} {ap[1]:.1f}L{b1[0]:.1f} {b1[1]:.1f}Q{bm[0]:.1f} {bm[1]:.1f} {b2[0]:.1f} {b2[1]:.1f}Z', '#8e3430' if not pale else '#b98d78', 'volxs', .9)
        for t in (-5, 0, 5): u, v = p(40 * big, a + t * .5), p(73, a + t); g.path(f'M{u[0]:.1f} {u[1]:.1f}L{v[0]:.1f} {v[1]:.1f}', st='#e0a08d', w=.9, op=.6)
    for a in (100, 128, 154, 180, 206, 232, 260):
        r = 33 * big; g.tube(f'M{cx + S * r * math.cos(math.radians(a)):.1f} {cy + 1.28 * r * math.sin(math.radians(a)):.1f}L{cx + S * 10:.0f} {cy + 2}', 9 * big, PEL, hl=False)
    g.ell(cx + S * 8, cy, 17 * big, 27 * big, PEL, '#9a7a3c', .8)
    if inner: inner()
    g.end()
    if ureter: g.tube(f'M{cx + 8} {cy + 8}C146 {cy + 18} 158 {cy + 50} 156 {cy + 94}C155 {cy + 130} 160 {cy + 150} 160 {cy + 170}', 11 * big, PEL, hl=False)
    if over: over()
    g.end()
def stone(g, x, y, r, s=1): g.organ(ring(x, y, r, r * .9, 9, .16, s), '#c9a548', 'volxs', 1, ec='#57410c')
def tract(g, ox, oy, left=None, right=None, lbig=1.0, lure=10, rure=10):
    """both kidneys, ureters, bladder and urethra, 300 x 372"""
    g.raw(f'<g transform="translate({ox} {oy})">')
    g.tube('M140 0V150C140 176 124 200 112 222', 17, VEIN, hl=False); g.tube('M162 0V150C162 176 178 200 190 222', 17, ART, hl=False)
    g.tube('M160 66C130 64 112 66 86 72', 7, ART, hl=False); g.tube('M162 66C190 64 206 66 218 72', 7, ART, hl=False)
    g.tube('M78 84C92 92 94 120 94 160C94 220 110 268 130 300', lure, PEL, hl=False); g.tube('M222 84C208 92 206 120 206 160C206 220 190 268 170 300', rure, PEL, hl=False)
    kid(g, 20, 18, .5, big=lbig, ureter=False, inner=left); kid(g, 280, 18, .5, flip=True, ureter=False, inner=right)
    g.organ(smooth([(150, 262), (108, 274), (88, 304), (104, 334), (138, 350), (162, 350), (196, 334), (212, 304), (192, 274)], True), '#c7776a', 'vol', 1.5); g.organ(smooth([(150, 280), (118, 288), (106, 306), (118, 326), (142, 338), (158, 338), (182, 326), (194, 306), (182, 288)], True), '#f3dd9a', 'vols', 1)
    g.tube('M150 338V372', 15, '#c7776a', cap='butt'); g.path('M150 334V372', st='#f3dd9a', w=5.5); g.end()
def adpkd():
    g = Real('Normal kidney and polycystic kidneys'); w, h, y = 178, 250, 70; q = random.Random(5)
    for k, (t, c) in enumerate((('Normal', 'green'), ('ADPKD', 'red'), ('ARPKD', 'purple'))):
        x = 16 + k * (w + 17); g.t(x + w / 2, 60, t, 15.5, True, C[c][0], 'middle'); g.rect(x, y, w, h, '#fdf3ec', r=0); g.clip(f'ad{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#ad{k})"')
        if k == 0: kid(g, x + 32, y + 30, .66)
        if k == 1:
            def cysts():
                P = []
                for r in (24, 20, 17, 14, 11, 8, 6):
                    for _ in range(90):
                        a, b = q.uniform(8, 152), q.uniform(8, 272)
                        if all((a - u) ** 2 + (b - v) ** 2 > (r + s - 2) ** 2 for u, v, s in P) and len(P) < 64: P.append((a, b, r))
                for n, (a, b, r) in enumerate(P): g.organ(ring(a, b, r, r * .96, 10, .03, n), ('#e7c77a', '#d9a05a', '#c98f86', '#7a2f35', '#e9dcb4', '#a98a5e')[n % 6], 'volxs', 1, ec='#6b3a2c')
            g.raw(f'<g transform="translate({x + 2} {y + 6})">'); kid(g, 0, 0, .87, cortex='#c98a72', inner=cysts, ureter=False); g.end()
        if k == 2:
            def ducts():
                for a in range(0, 360, 7):
                    for r in (44, 62, 80, 98): e = math.radians(a + r / 9); g.ell(112 + r * math.cos(e), 140 + 1.3 * r * math.sin(e), 8.5, 2.7, '#f0d2b2', '#8a5a45', .8, rot=a + r / 9)
            kid(g, x + 28, y + 24, .72, cortex='#c7826c', inner=ducts, ureter=False)
        g.end(); frame(g, x, y, w, h)
    ys = [g.para(16 + k * 195, zz, b, 176, 13.5, False, '#334155') for k, (a, b, c) in enumerate((('Smooth, 10 to 12 cm', 'Clear cortex and medulla', 'green'), ('Large cysts of all sizes', 'Autosomal dominant. Usually diagnosed in adults. Enlarged, irregular kidneys.', 'red'), ('Dilated collecting ducts', 'Autosomal recessive. Infants and children. Enlarged but smooth kidneys.', 'purple'))) for zz in [g.para(16 + k * 195, y + h + 8, a, 176, 14.5, True, C[c][0])]]
    g.y = max(ys); return g.save('sata7-pkd', 'The cysts compress the normal nephrons, and the GFR falls.')
def rcc():
    g = Real('Renal cell carcinoma'); y = 46; g.rect(16, y, 318, 322, '#fdf3ec', r=0); g.clip('rc', f'M16 {y}h318v322h-318Z'); g.group('clip-path="url(#rc)"')
    def over():
        g.organ(smooth([(40, 22), (84, 0), (132, 14), (148, 54), (128, 92), (86, 102), (44, 84), (26, 52)], True), '#dba03c', 'vol', 1.6, ec='#6d4410'); r = random.Random(3)
        for a, b, s in ((66, 40, 17), (108, 62, 14), (92, 24, 10)): g.ell(a, b, s, s * .7, '#8f1d1d', op=.75, f='soft2')
        for a, b, s in ((60, 74, 11), (112, 34, 9)): g.ell(a, b, s, s * .7, '#f6e6b8', op=.8, f='soft2')
        g.organ(smooth([(122, 84), (132, 112), (128, 134), (150, 142), (190, 140), (196, 146), (190, 152), (148, 154), (118, 148), (112, 112)], True), '#dba03c', 'vols', 1.1, ec='#6d4410')
    kid(g, 42, y + 22, 1.04, vessels=True, over=over); g.end(); frame(g, 16, y, 318, 322)
    for a, b, n, c in ((92, y + 62, 1, 'amber'), (222, y + 190, 2, 'blue'), (78, y + 226, 3, 'green'), (230, y + 262, 4, 'red')): g.num(a, b, n, c)
    side(g, 350, 52, (('Tumour of the renal cortex', 'Arises from tubular cells. Yellow (lipid), with hemorrhage and necrosis.', 'amber'), ('Growth into the renal vein', 'Opens the way to the lungs, bone, liver and brain.', 'blue'), ('Normal tissue', 'Keeps the creatinine normal, so the tumour can stay silent.', 'green'), ('Blood in the collecting system', 'Painless hematuria.', 'red')), 236, 10); g.y = y + 322
    return g.save('sata7-rcc', 'Most renal cell carcinomas are found by chance on imaging.')
def uti():
    g = Real('How a urinary tract infection ascends'); y = 46; g.rect(16, y, 318, 404, '#fdf3ec', r=0)
    def inf(): [g.ell(a, b, r, r * 1.2, '#f2d9a0', op=.75, f='soft2') for a, b, r in ((38, 78, 22), (34, 176, 24), (80, 236, 20))]; g.path(smooth(OUT, True), '#e0533f', op=.28)
    tract(g, 25, y + 12, left=inf); [bact(g, 25 + a, y + 12 + b, r) for a, b, r in ((150, 376, 90), (146, 362, 70), (154, 350, 100), (132, 318, 20), (150, 326, 60), (166, 314, -30), (176, 300, 10), (126, 300, 70), (116, 274, 65), (103, 236, 75), (95, 186, 85), (94, 140, 95), (88, 106, 60))]
    for a, b in ((74, 272), (64, 186)): g.arrow(a, y + b + 44, a, y + b, '#a3242b', 3.4, 11)
    frame(g, 16, y, 318, 404)
    for a, b, n, c in ((206, y + 384, 1, 'green'), (252, y + 310, 2, 'amber'), (146, y + 190, 3, 'navy'), (64, y + 148, 4, 'red')): g.num(a, b, n, c)
    side(g, 350, 56, (('Urethra', 'Bowel bacteria, mostly E. coli, colonize the perineum and enter. The female urethra is short.', 'green'), ('Bladder: cystitis', 'Fimbriae attach to the mucosa. Dysuria, frequency, urgency, suprapubic pain.', 'amber'), ('Ureter', 'Reflux or obstruction helps the bacteria to ascend.', 'navy'), ('Kidney: pyelonephritis', 'Fever, rigors, flank pain, costovertebral angle tenderness.', 'red')), 236, 14); g.y = y + 404
    return g.save('sata7-uti', 'Bladder = local symptoms. Kidney = systemic symptoms.')
def stones():
    g = Real('Where a calculus stops'); y = 46; g.rect(16, y, 318, 404, '#fdf3ec', r=0)
    tract(g, 25, y + 12, lbig=1.5, lure=10); g.tube(f'M{25 + 80} {y + 96}C{25 + 92} {y + 104} {25 + 94} {y + 130} {25 + 94} {y + 168}', 19, PEL, hl=False); stone(g, 25 + 94, y + 180, 9, 3); stone(g, 25 + 221, y + 84, 11, 5); stone(g, 25 + 228, y + 70, 7, 6); stone(g, 25 + 174, y + 304, 6.5, 8); stone(g, 25 + 150, y + 334, 10, 9); frame(g, 16, y, 318, 404)
    for a, b, n, c in ((284, y + 122, 1, 'green'), (146, y + 180, 2, 'red'), (56, y + 166, 3, 'purple'), (252, y + 322, 4, 'amber')): g.num(a, b, n, c)
    side(g, 350, 56, (('Renal pelvis or calyx', 'Often silent, or hematuria. Obstruction causes flank pain.', 'green'), ('Ureter', 'Spasm: severe, colicky flank pain that radiates to the groin. Nausea, vomiting, diaphoresis.', 'red'), ('Above the obstruction', 'Hydroureter and hydronephrosis. Back pressure lowers the GFR.', 'purple'), ('Lower ureter and bladder', 'Urgency and frequency. The pain may stop when the calculus enters the bladder.', 'amber')), 236, 14); g.y = y + 404
    return g.save('sata7-stones', 'Calculi of 5 mm or less usually pass spontaneously. Infection with obstruction is an emergency.')
def akisite():
    g = Real('Three sites, three types of acute kidney injury'); y = 46; g.rect(16, y, 318, 404, '#fdf3ec', r=0); tract(g, 25, y + 12)
    g.path(f'M41 {y + 78}C41 {y + 20} 110 {y + 10} 116 {y + 50}C100 {y + 80} 100 {y + 110} 116 {y + 130}C106 {y + 170} 44 {y + 150} 41 {y + 78}Z', st='#6d3f86', w=2.4, dash='6 5')
    g.ell(187, y + 78, 24, 17, 'none', '#a3242b', 2.4); g.ell(175, y + 330, 74, 62, 'none', '#1d5f9e', 2.4); frame(g, 16, y, 318, 404)
    for a, b, n, c in ((205, y + 46, 1, 'red'), (42, y + 30, 2, 'purple'), (266, y + 290, 3, 'blue')): g.num(a, b, n, c)
    side(g, 350, 56, (('Prerenal: too little flow IN', 'Hemorrhage, vomiting, burns, heart failure, sepsis. The nephrons are intact at first.', 'red'), ('Intrarenal: the KIDNEY is injured', 'Acute tubular necrosis (ischemia, toxins), glomerulonephritis, interstitial nephritis.', 'purple'), ('Postrenal: flow OUT is blocked', 'Prostatic hyperplasia, calculi, tumour. Both sides, or a single kidney.', 'blue')), 236, 22); g.y = y + 404
    return g.save('sata7-aki', 'Prolonged prerenal or postrenal injury becomes intrarenal injury.')
def casts():
    g = Real('Urinary casts: what was in the tubule?'); w, h = 178, 104
    it = (('Hyaline', 'Protein only. May be normal: concentrated urine, exercise', 'grey'), ('Red blood cell', 'Glomerulonephritis', 'red'), ('White blood cell', 'Pyelonephritis, interstitial nephritis', 'green'), ('Muddy brown granular', 'Acute tubular necrosis', 'amber'), ('Fatty', 'Nephrotic syndrome', 'purple'), ('Waxy', 'Advanced chronic kidney disease', 'blue'))
    for k, (t, s, c) in enumerate(it):
        x = 16 + (k % 3) * (w + 17); y = 70 + (k // 3) * 186; q = random.Random(k + 9); g.t(x + w / 2, y - 10, t, 15, True, C[c][0], 'middle'); g.rect(x, y, w, h, '#fbf6e2', r=0); g.raw(f'<g transform="rotate(-9 {x + w / 2} {y + h / 2})">'); X, YY, W, H = x + 20, y + 30, w - 40, 44
        col = ('#ece6d2', '#e9b9a6', '#efe6ea', '#a97a45', '#efe3c0', '#dcc694')[k]; d = f'M{X + 20} {YY}H{X + W - 20}q20 2 20 22q0 20 -20 22H{X + 20}q-20 -2 -20 -22q0 -20 20 -22Z' if k != 5 else f'M{X} {YY - 4}H{X + 46}l4 9l4 -9H{X + 96}l4 9l4 -9H{X + W}V{YY + H + 4}H{X + 78}l-4 -9l-4 9H{X}Z'
        g.organ(d, col, 'volxs', 1.3, ec='#7a6a45'); g.clip(f'ca{k}', d); g.group(f'clip-path="url(#ca{k})"')
        if k == 1: [g.rbc(X + 9 + a * 13.5 + (b % 2) * 6, YY + 7 + b * 10.5, 7, q.uniform(-30, 30), .85) for b in range(4) for a in range(11)]
        if k == 2: [neut(g, X + 13 + a * 22 + (b % 2) * 9, YY + 12 + b * 20, 10, rot=q.uniform(0, 180)) for b in range(2) for a in range(6)]
        if k == 3: [g.circle(q.uniform(X + 3, X + W - 3), q.uniform(YY + 3, YY + H - 3), q.uniform(1.5, 3.6), ('#5b3a17', '#7d5426', '#c79a5f')[m % 3]) for m in range(150)]
        if k == 4: [g.circle(q.uniform(X + 5, X + W - 5), q.uniform(YY + 5, YY + H - 5), r, '#fdf3c4', '#a8841f', 1.1) for r in [q.uniform(3, 7) for _ in range(34)]]
        g.end(); g.end(); frame(g, x, y, w, h); g.para(x + w / 2, y + h + 7, s, w, 13.5, False, '#334155', 'middle')
    g.y = 70 + 186 + h + 46; return g.save('sata7-casts', 'A cast is a mould of the tubule. Its presence shows that the cells come from the kidney.')
def barrier():
    g = Real('The glomerular filter'); w, h, y = 178, 290, 70
    for k, (t, c) in enumerate((('Normal', 'green'), ('Nephrotic', 'purple'), ('Nephritic', 'red'))):
        x = 16 + k * (w + 17); q = random.Random(k + 2); g.t(x + w / 2, 60, t, 15.5, True, C[c][0], 'middle'); g.clip(f'ba{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#ba{k})"'); g.rect(x, y, w, 140, '#f9d9d0', r=0); g.rect(x, y + 140, w, 150, '#fbf3d2', r=0)
        gap = lambda a: k == 2 and 74 < a < 112
        for a in range(-10, 190, 23):
            if not gap(a + 9): g.organ(f'M{x + a} {y + 118}h17q3 6 0 12h-17q-3 -6 0 -12Z', '#e0978c', 'volxs', .8)
        for a, b in (((-5, 72), (112, 200)) if k == 2 else ((-5, 200),)): g.organ(f'M{x + a} {y + 134}H{x + b}V{y + 150}H{x + a}Z', '#c9a7d6', 'volxs', .8)
        if k != 1:
            for a in range(-6, 190, 24):
                if not gap(a + 8): g.organ(f'M{x + a} {y + 154}q9 -4 17 0l-2 20q-7 6 -13 0Z', '#7fb5a6', 'volxs', .9)
        else: g.organ(f'M{x - 10} {y + 154}H{x + 200}V{y + 166}H{x - 10}Z', '#7fb5a6', 'volxs', .9)
        for m in ((34, 96, 160) if k != 2 else (34, 160)): g.organ(ring(x + m, y + 192, 25, 15, 12, .07, m), '#a5cdc0', 'vols', .9); g.ell(x + m, y + 193, 9, 6, 'url(#nucg)')
        [g.rbc(x + a, y + b, 13, q.uniform(-25, 25)) for a, b in ((30, 26), (78, 52), (128, 24), (156, 66), (28, 76))]
        al = lambda a, b: g.ell(x + a, y + b, 6.2, 4.6, '#2b7bbf', '#173f66', .8, rot=a)
        [al(a, b) for a, b in ((54, 30), (100, 30), (52, 64), (112, 70), (146, 94), (70, 96), (20, 102), (160, 40))]
        if k == 1: [al(a, b) for a, b in ((24, 142), (66, 143), (108, 142), (150, 142), (16, 228), (44, 246), (66, 222), (88, 262), (108, 234), (130, 254), (152, 226), (164, 262), (28, 270), (122, 276))]
        if k == 2:
            neut(g, x + 92, y + 94, 17); [g.circle(x + a, y + b, 5, '#e0a72c', '#7d560c', 1) for a, b in ((14, 142), (36, 141), (58, 143), (124, 142), (146, 141), (168, 143))]
            [g.rbc(x + a, y + b, 11, r) for a, b, r in ((92, 140, 80), (88, 172, 40), (76, 226, 10), (110, 242, -30), (52, 258, 20), (138, 268, 0))]; [al(a, b) for a, b in ((100, 212), (150, 236), (30, 240))]
        g.end(); frame(g, x, y, w, h)
    ys = [g.para(16 + k * 195, zz, b, 176, 13.5, False, '#334155') for k, (a, b, c) in enumerate((('Water and small solutes pass', 'Blood cells and albumin stay in the capillary.', 'green'), ('Podocyte feet are flattened', 'Large amounts of ALBUMIN pass.', 'purple'), ('Inflammation breaks the wall', 'RED BLOOD CELLS pass, and the GFR falls.', 'red'))) for zz in [g.para(16 + k * 195, y + h + 8, a, 176, 14.5, True, C[c][0])]]
    g.y = max(ys); return g.save('sata7-filter', 'Top = capillary. Purple band = basement membrane. Green = podocytes. Bottom = urine. Blue = albumin. Gold = immune complexes.')
def ckd():
    g = Real('Healthy kidney and end-stage kidney'); w, h, y = 277, 250, 70
    for k, (t, c) in enumerate((('Healthy', 'green'), ('End-stage kidney disease', 'red'))):
        x = 16 + k * (w + 14); g.t(x, 60, t, 15.5, True, C[c][0]); g.rect(x, y, w, h, '#fdf3ec', r=0); g.clip(f'ck{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#ck{k})"')
        if not k: kid(g, x + 60, y + 18, .8)
        else:
            def scar():
                q = random.Random(8)
                for _ in range(30): a, b = q.uniform(8, 150), q.uniform(10, 268); g.ell(a, b, q.uniform(6, 14), q.uniform(4, 9), '#ead9c2', op=.75, f='soft2')
            def dent():
                for a, b, r in ((14, 92, 9), (9, 138, 7), (16, 190, 10), (40, 240, 9), (44, 32, 9), (92, 268, 8), (88, 12, 7)): g.circle(a - 4, b, r, '#fdf3ec'); 
            kid(g, x + 84, y + 62, .5, cortex='#b99a86', pale=True, inner=scar, over=dent)
        g.end(); frame(g, x, y, w, h)
    g.key(y + h + 14, [('About 1 million nephrons', 'Smooth surface, thick cortex', 'green'), ('Few nephrons remain', 'Small, pale, granular; thin cortex; fibrosis', 'red')], 2, False)
    return g.save('sata7-ckd', 'Exceptions that stay large: polycystic kidney disease and often diabetic kidney disease.')
def flows():
    flow('sata7-pign', 'Poststreptococcal glomerulonephritis', [('Group A Streptococcus', 'Pharyngitis or impetigo', 'amber'), ('Latency of about 1 to 3 weeks', 'Antibodies form', 'blue'), ('Immune complexes in the glomerulus', 'Complement is used (low C3), and neutrophils arrive', 'purple'), [('The filter leaks', 'Hematuria, red blood cell casts, proteinuria', 'red'), ('The GFR falls', 'Oliguria, edema, hypertension, high creatinine', 'red')]], 'The organism is usually gone. The immune response injures the kidney.')
    flow('sata7-nephrotic', 'Nephrotic syndrome: one leak, three losses', [('The podocytes are injured', 'Plasma proteins pass into the urine', 'purple'), [('Albumin is lost', 'The oncotic pressure falls', 'blue'), ('Antithrombin is lost', 'Coagulation is not inhibited', 'red'), ('IgG is lost', 'Bacteria are not opsonized', 'green')], [('EDEMA', 'The liver also makes more lipoproteins: hyperlipidemia', 'blue'), ('THROMBOSIS', 'Renal vein, legs, lungs', 'red'), ('INFECTION', 'Cellulitis, peritonitis', 'green')]], 'Every effect begins with a protein that is lost.')
    flow('sata7-htn', 'Why kidney disease causes hypertension and edema', [('Fewer working nephrons', 'The GFR falls', 'purple'), [('Sodium and water are retained', 'The blood volume rises', 'blue'), ('Renin is released', 'Angiotensin II constricts vessels; aldosterone retains sodium', 'red')], ('HYPERTENSION and EDEMA', 'Periorbital in the morning, ankles in the evening', 'red'), ('More injury to the glomeruli', 'More nephrons are lost', 'purple')], 'A vicious circle: kidney disease causes hypertension, and hypertension causes kidney disease.')
    flow('sata7-phases', 'Phases of acute tubular necrosis', [('1  INITIATION', 'Hours to days: ischemia or toxin; the GFR begins to fall', 'amber'), ('2  OLIGURIC (maintenance)', 'About 1 to 2 weeks: fluid overload, hyperkalemia, azotemia, acidosis', 'red'), ('3  DIURETIC', 'Days to weeks: dilute polyuria; risk of hypovolemia, hypokalemia, hyponatremia', 'blue'), ('4  RECOVERY', 'Up to 12 months: the tubules concentrate urine again; creatinine falls', 'green')], 'Some clients are never oliguric. More urine does not yet mean a working tubule.')
    flow('sata7-hyperf', 'Why chronic kidney disease progresses', [[('Diabetes mellitus', 'High glucose damages the glomeruli', 'amber'), ('Hypertension', 'High pressure damages the arterioles', 'red')], ('Nephrons are lost', 'Permanently', 'purple'), ('The remaining nephrons filter more', 'Hyperfiltration keeps the creatinine near normal at first', 'blue'), ('Glomerulosclerosis', 'The overloaded nephrons are scarred as well', 'red')], 'The compensation that helps today causes the loss of tomorrow.')
    flow('sata7-mbd', 'Kidney, calcium and bone', [('The kidney fails', 'Chronic kidney disease, usually from stage 3', 'purple'), [('Less calcitriol', 'Less calcium is absorbed in the bowel', 'amber'), ('Phosphate is retained', 'It binds calcium', 'blue')], ('HYPOCALCEMIA', 'The parathyroid glands respond', 'red'), ('Secondary hyperparathyroidism', 'PTH takes calcium from the bone', 'red'), [('Bone pain, fractures', 'Renal osteodystrophy', 'grey'), ('Vascular calcification', 'Cardiovascular disease', 'grey')]], 'Phosphate up, calcium down, PTH up.')
def main():
    for f in (adpkd, rcc, uti, stones, akisite, casts, barrier, ckd, flows): f()
if __name__ == '__main__': main()
