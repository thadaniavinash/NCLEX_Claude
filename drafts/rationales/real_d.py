"""Realistic drawings: renal, reproductive, obstetric, vascular access, trauma, infection."""
from realkit import *
from real_c import cols, side
R = random.Random(41)
def tubule():
    g = Real('Renal tubule: normal and acute tubular injury')
    for cx, bad in ((150, 0), (450, 1)):
        g.clip(f'tu{bad}', f'M{cx - 130} 46h260v226h-260Z'); g.group(f'clip-path="url(#tu{bad})"'); g.rect(cx - 130, 46, 260, 226, '#f8dfe0', r=0); q = random.Random(3)
        for x, y, r in ((cx - 58, 110, 62), (cx + 68, 112, 58), (cx - 6, 220, 60), (cx - 126, 216, 48), (cx + 122, 224, 50)):
            n = 13; g.organ(ring(x, y, r, r * .95, 20, .015, int(r)), '#e58f97' if not bad else '#ecc0be', 'vols', 2, ec='#8a3345'); lr = r * (.42 if not bad else .66)
            for k in range(n):
                a = 2 * math.pi * k / n; dead = bad and k % 3 != 0
                if not bad: g.path(f'M{x + lr * math.cos(a + .24):.1f} {y + lr * math.sin(a + .24):.1f}L{x + r * .96 * math.cos(a + .24):.1f} {y + r * .92 * math.sin(a + .24):.1f}', st='#a34a5c', w=1, op=.7)
                if not dead: g.ell(x + r * .72 * math.cos(a), y + r * .69 * math.sin(a), 5.6, 5.6, 'url(#nucg)')
            g.organ(ring(x, y, lr, lr * .94, 26, .07 if not bad else .1, 2), '#fffafa', 'smooth', 1, ec='#a34a5c')
            if bad: [(g.ell(x + q.uniform(-lr, lr) * .62, y + q.uniform(-lr, lr) * .58, q.uniform(5, 10), q.uniform(4, 8), '#c98a86', '#8a4a4a', .7, q.uniform(0, 90))) for _ in range(11)]
        g.end(); g.rect(cx - 130, 46, 260, 226, 'none', '#8a97a8', 1.6)
    g.num(92, 84, 1, 'green'); g.num(392, 110, 2, 'red'); g.num(524, 78, 3, 'amber'); g.t(150, 294, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 294, 'Tubular injury', 16, True, C['red'][0], 'middle')
    g.key(304, [('Tall cells, open lumen', 'Reabsorb water and electrolytes', 'green'), ('Debris and casts', 'Necrotic cells block the lumen: oliguria', 'red'), ('Bare membrane', 'Waste leaks back: urea and creatinine rise', 'amber')])
    return g.save('real-tubule', 'Two causes to remember: ischemia (hypotension, aortic surgery) and toxins (aminoglycosides, vancomycin, NSAIDs, contrast media).')
def fistula():
    g = Real('Arteriovenous fistula in the forearm'); arm = smooth([(16, 96), (110, 88), (230, 92), (340, 106), (424, 116), (470, 104), (540, 98), (580, 108), (584, 124), (520, 134), (584, 142), (586, 158), (516, 160), (572, 174), (568, 188), (500, 186), (440, 188), (340, 198), (230, 214), (110, 226), (16, 230)], True); g.organ(arm, '#dcab8b', 'vol', 1.3); g.group('opacity=".97"')
    g.tube('M16 182C120 180 230 172 330 160C372 156 410 158 452 160', 13, ART, cap='butt'); g.tube('M16 128C70 126 100 134 132 122C160 112 190 134 220 124C252 114 280 134 306 136C330 140 340 148 346 158', 25, '#7d5aa0', cap='round'); g.tube('M352 128C392 128 420 132 452 134', 8, VEIN); g.end()
    for x in (90, 160, 232): g.path(f'M{x} 100q8 -10 0 -20M{x + 10} 102q12 -13 0 -28', st='#1d5f9e', w=2.6)
    g.arrow(420, 172, 380, 174, '#fff', 3) if False else None; g.arrow(60, 194, 140, 192, '#7a1010', 3, 10); g.arrow(330, 126, 268, 116, '#fff', 3, 10)
    g.num(348, 170, 1, 'purple'); g.num(204, 150, 2, 'blue'); g.num(96, 210, 3, 'red')
    g.key(246, [('Anastomosis', 'Artery joined to a vein by surgery', 'purple'), ('Arterialized vein', 'High flow makes it wide and thick-walled for the needles: feel the THRILL, hear the BRUIT', 'blue'), ('Radial artery', 'Watch the hand: cool, pale or painful fingers mean the fistula steals blood (steal syndrome)', 'red')])
    return g.save('real-fistula', 'High flow keeps it open. Pressure (BP cuff, tight sleeve, sleeping on the arm) or a puncture can clot it. No thrill = report at once.')
def catheter():
    g = Real('Indwelling catheter: closed, secured, below the bladder')
    bl = smooth([(70, 100), (112, 80), (160, 86), (186, 122), (172, 164), (134, 186), (100, 176), (68, 146)], True); g.organ(bl, '#d98a7f', 'vol', 1.4); g.organ(smooth([(82, 118), (120, 108), (168, 116), (172, 140), (152, 162), (130, 172), (104, 162), (84, 142)], True), '#efc84a', 'smooth', 1)
    g.tube('M128 150V214C128 244 170 246 206 240C252 232 268 250 270 300', 11, '#e8c9a0'); g.organ(ring(128, 156, 19, 14, 16, .01), '#eef4fa', 'smooth', 1, ec='#7d93ab'); g.path('M128 176V214C128 244 170 246 206 240C252 232 268 250 270 300', st='#e6b52c', w=3)
    g.organ('M226 300H314V398C314 410 306 414 298 414H242C234 414 226 410 226 398Z', '#eef4fa', 'smooth', 1.6, ec='#64748b'); g.organ('M229 352Q270 346 311 352V398C311 408 304 411 298 411H242C236 411 229 408 229 398Z', '#efc84a', 'smooth', .8); [g.path(f'M{296} {y}h14', st='#64748b', w=1.4) for y in range(318, 400, 12)]; g.organ('M196 226H226V252H196Z', '#cfd8e3', 'volxs', 1, ec='#64748b'); g.path('M20 190H200', st='#a11d1d', w=1.8, dash='7 5'); g.t(20, 208, 'bladder level', 13.5, True, '#a11d1d')
    g.num(104, 118, 1, 'red'); g.num(212, 212, 2, 'teal'); g.num(206, 360, 3, 'amber')
    side(g, 340, 56, (('Bladder', 'Urine that flows back carries bacteria: CAUTI, then pyelonephritis or urosepsis.', 'red'), ('Secured, no loops', 'Movement and kinks injure the urethra and stop drainage.', 'teal'), ('Bag below the bladder, off the floor', 'Gravity gives one-way flow. Never disconnect the closed system.', 'amber')), 246); g.y = 422
    return g.save('real-catheter', 'Spinal cord injury at T6 or above: a kinked catheter distends the bladder and can trigger autonomic dysreflexia.')
def endo():
    g = Real('Endometriosis: endometrial tissue outside the uterus'); cx = 172
    for sg in (-1, 1): g.tube(f'M{cx + sg * 40} 108C{cx + sg * 74} 72 {cx + sg * 122} 72 {cx + sg * 130} 112C{cx + sg * 132} 126 {cx + sg * 124} 134 {cx + sg * 118} 138', 13, '#e2938c'); [g.path(f'M{cx + sg * 118} 134q{sg * a} 10 {sg * b} 20', st='#c96a66', w=4) for a, b in ((-10, -16), (0, -4), (8, 8))]; g.organ(ring(cx + sg * 102, 168, 26, 18, 14, .04, 3), '#efe0cf', 'vols', 1.2, ec='#a5876a')
    g.organ(smooth([(cx - 52, 96), (cx, 80), (cx + 52, 96), (cx + 54, 142), (cx + 28, 204), (cx + 22, 250), (cx - 22, 250), (cx - 28, 204), (cx - 54, 142)], True), '#d9776f', 'vol', 1.4); g.organ(smooth([(cx - 32, 114), (cx, 118), (cx + 32, 114), (cx + 14, 166), (cx + 4, 214), (cx - 4, 214), (cx - 14, 166)], True), '#9c2230', 'smooth', 2.4, ec='#f0a9a0'); g.tube(f'M{cx} 262V312', 42, '#e3a098', cap='butt'); g.path(f'M{cx} 244V312', st='#8a2c33', w=4)
    g.organ(ring(cx + 104, 170, 17, 14, 12, .06), '#4a1a12', 'vols', 1); sp = ((cx - 112, 156), (cx - 92, 180), (cx - 58, 196), (cx + 46, 214), (cx + 34, 238), (cx - 36, 234), (cx + 60, 108), (cx - 112, 84), (cx - 46, 250))
    [g.organ(ring(x, y, 6.5, 5.5, 8, .2, int(x)), '#5c141c', 'volxs', .8) for x, y in sp]; g.path(f'M{cx - 70} 182q14 16 30 22M{cx + 80} 186q-14 14 -28 20', st='#f3e3dc', w=3); g.num(cx, 140, 1, 'red'); g.num(cx + 128, 188, 2, 'purple'); g.num(cx - 66, 226, 3, 'amber')
    side(g, 346, 56, (('Normal endometrium', 'Leaves the body as menstrual flow.', 'red'), ('Ovarian endometrioma', 'A cyst of old blood (“chocolate cyst”); fertility may fall.', 'purple'), ('Implants on ligaments and pelvis', 'They bleed each cycle with no way out: inflammation, adhesions, dysmenorrhea and deep DYSPAREUNIA.', 'amber')), 240); g.y = 322
    return g.save('real-endometriosis', 'The tissue depends on estrogen: menses continue, so amenorrhea and hot flashes do not fit.')
def ctg():
    g = Real('Contractions: count from start to start'); y = 48
    for t, ps, w, col, foot in (('Normal labour: every 2 to 3 minutes, with time to rest', (60, 176, 292, 408, 524), 21, 'green', None), ('Tachysystole: almost no rest between contractions', (46, 100, 154, 208, 262, 316, 370, 424, 478, 532), 17, 'red', None)):
        g.t(16, y + 14, t, 15, True, C[col][0]); y += 22; g.rect(16, y, 568, 104, '#fffaf5', r=0); m = ''.join(f'M{16 + k * 9.47:.1f} {y}v104' for k in range(61)) + ''.join(f'M16 {y + k * 8.67:.1f}h568' for k in range(13)); g.path(m, st='#f4d2bb', w=.6); g.path(''.join(f'M{16 + k * 56.8:.1f} {y}v104' for k in range(11)), st='#dd9d77', w=1)
        yy = [8 + 1.2 * math.sin(i / 3.1) + sum(66 * math.exp(-((i + 16 - p) / w) ** 2) for p in ps) for i in range(569)]; g.path('M' + 'L'.join(f'{16 + i} {y + 100 - v:.1f}' for i, v in enumerate(yy)), st='#111827', w=1.9); g.rect(16, y, 568, 104, 'none', '#c58e6c', 0, 1.2)
        if col == 'green': g.line(f'M150 {y + 84}H202', '#1d5f9e', 2.6); g.rect(212, y + 56, 46, 18, '#fff', None, 3); g.t(235, y + 70, 'rest', 13.5, True, '#1b6b3a', 'middle')
        y += 114
    g.t(584, y + 2, 'one large square = 1 minute', 13, False, '#475569', 'end'); g.y = y + 4
    return g.save('real-contractions', 'Blood reaches the placenta mainly between contractions. More than 5 contractions in 10 minutes (averaged over 30 minutes) puts the fetus at risk of hypoxia.')
def cord():
    g = Real('Umbilical cord prolapse'); a = 160
    g.organ(smooth([(a - 100, 62), (a, 46), (a + 100, 62), (a + 128, 140), (a + 104, 214), (a + 50, 266), (a - 50, 266), (a - 104, 214), (a - 128, 140)], True), '#c9665c', 'vol', 1.4); g.organ(smooth([(a - 86, 78), (a, 64), (a + 86, 78), (a + 110, 142), (a + 88, 204), (a + 38, 256), (a - 38, 256), (a - 88, 204), (a - 110, 142)], True), '#cfe3ee', 'smooth', 1.2, ec='#e9a79c')
    g.organ(f'M{a - 52} 252C{a - 48} 282 {a - 44} 304 {a - 44} 336H{a + 44}C{a + 44} 304 {a + 48} 282 {a + 52} 252C{a + 26} 270 {a - 26} 270 {a - 52} 252Z', '#e39a93', 'vol', 1.2); g.path(f'M{a - 26} 258C{a - 26} 290 {a - 24} 312 {a - 24} 336H{a + 24}C{a + 24} 312 {a + 26} 290 {a + 26} 258Z', '#8d3a3c')
    for sg in (-1, 1): g.organ(smooth([(a + sg * 62, 236), (a + sg * 86, 226), (a + sg * 104, 246), (a + sg * 96, 282), (a + sg * 72, 292), (a + sg * 58, 268)], True), BONE, 'bone', 1.2, ec='#8c7a4c')
    g.organ(ring(a - 2, 208, 58, 54, 22, .008), '#dba78d', 'vol', 1.3); g.path(f'M{a - 40} 168q36 -20 76 0', st='#b0806a', w=1.4)
    pth = f'M{a + 86} 104C{a + 60} 90 {a + 40} 120 {a + 62} 150C{a + 84} 180 {a + 70} 226 {a + 44} 250C{a + 24} 268 {a + 14} 292 {a + 14} 318C{a + 14} 336 {a - 12} 336 {a - 10} 312C{a - 8} 296 {a - 4} 288 {a + 6} 280'; g.tube(pth, 15, '#e9dcd0'); g.path(pth, st=VEIN, w=4.2, dash='9 7'); g.path(pth, st=ART, w=2.6, dash='6 10'); g.num(a - 14, 196, 1, 'blue'); g.num(a + 62, 256, 2, 'red'); g.num(a - 36, 318, 3, 'purple')
    side(g, 322, 56, (('Presenting part', 'Every contraction pushes it down.', 'blue'), ('Compressed cord', 'Oxygen supply stops: sudden fetal bradycardia, variable decelerations.', 'red'), ('Visible or palpable cord', 'Do not push it back; handling and cooling cause vasospasm.', 'purple'), ('Knee-chest position', 'Gravity moves the fetus off the cord. Call for help, lift the presenting part with a gloved hand, prepare for cesarean birth.', 'green')), 262, 11); g.y = 344
    return g.save('real-cord', 'Greatest risk: membranes rupture while the presenting part is still high.')
def neck():
    g = Real('Neck in cross-section: why a hematoma is an airway emergency')
    for cx, bad in ((150, 0), (450, 1)):
        g.organ(ring(cx, 200, 128, 116, 26, .01, 2), '#e3b295', 'vol', 1.3); g.organ(ring(cx, 200, 116, 104, 26, .01, 2), '#efcf8a', 'smooth', .6); sh = 24 if bad else 0
        for sg in (-1, 1): g.organ(smooth([(cx + sg * 58, 122), (cx + sg * 90, 144), (cx + sg * 98, 190), (cx + sg * 78, 196), (cx + sg * 64, 158)], True), '#a8453d', 'vols', 1); g.organ(smooth([(cx + sg * 14, 262), (cx + sg * 60, 236), (cx + sg * 88, 226), (cx + sg * 80, 264), (cx + sg * 40, 292), (cx + sg * 12, 294)], True), '#a8453d', 'vols', 1)
        g.organ(ring(cx, 232, 36, 25, 14, .03), BONE, 'bone', 1.2, ec='#8c7a4c'); g.organ(ring(cx, 266, 12, 9, 10, .02), '#f3e6bd', 'volxs', 1); g.organ(ring(cx - sh * .7, 196, 12, 6, 10, .04), '#c97a74', 'volxs', 1)
        for sg in (-1, 1):
            o = sh if sg > 0 else 0; g.ell(cx + sg * 50 - o * -.9, 176, 10, 10, ART, '#5e1212', 1.4); g.ell(cx + sg * 68 + o * .5, 180, 13 if not bad or sg < 0 else 9, 12 if not bad or sg < 0 else 4, VEIN, '#1f2f55', 1.4)
        if bad: g.organ(smooth([(cx + 14, 118), (cx + 48, 102), (cx + 90, 112), (cx + 116, 150), (cx + 100, 200), (cx + 62, 212), (cx + 28, 196), (cx + 12, 160)], True), '#5a0f14', 'vol', 1.4)
        w = 30 if not bad else 13; g.organ(ring(cx - sh, 156, w + 7, 31, 18, .01), '#cfdde4', 'vols', 1.2, ec='#6f8794'); g.organ(ring(cx - sh, 156, w, 24, 18, .01), '#241314', 'smooth', 1)
        if bad: [g.arrow(cx + 40, y, cx + 6, y, '#ffffff', 3.6, 12) for y in (140, 168)]
    g.num(150, 156, 1, 'blue'); g.num(82, 180, 2, 'navy'); g.num(526, 160, 3, 'red'); g.t(150, 338, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 338, 'Expanding hematoma', 16, True, C['red'][0], 'middle')
    g.key(348, [('Trachea', 'Pushed over and flattened', 'blue'), ('Carotid artery, jugular vein', 'Both sit beside the airway', 'navy'), ('Hematoma', 'Grows in minutes in a closed space', 'red')])
    return g.save('real-neck', 'Watch for hoarseness, stridor, dysphagia and a neck that enlarges. Secure the airway before it closes: A comes before C.')
def iv():
    g = Real('What went wrong at the IV site?'); T = (('Normal', 'Drips freely, no pain', 'green'), ('Venous spasm', 'Vein tightens on cold or irritating fluid: SHARP pain, SLOW rate', 'purple'), ('Infiltration', 'Fluid in the tissue: cool, pale, edematous', 'blue'), ('Phlebitis', 'Inflamed vein: warm, erythema along the vein, tender cord', 'red'), ('Thrombosis', 'Clot at the tip: infusion slows or stops, no blood return', 'grey'), ('Hematoma', 'Blood in the tissue: ecchymosis, raised area', 'amber'))
    for k, (t, s, col) in enumerate(T):
        w, h = 180, 112; x, y = 16 + (k % 3) * (w + 14), 46 + (k // 3) * (h + 84); g.clip(f'iv{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#iv{k})"'); g.organ(f'M{x - 20} {y - 20}h{w + 40}v{h + 40}h-{w + 40}Z', '#f4d9a0', 'vol', 0); g.organ(f'M{x - 20} {y - 20}h{w + 40}v40h-{w + 40}Z', '#e3b295', 'smooth', 0); v = y + 74
        if k == 2: g.path(ring(x + 106, y + 56, 72, 40, 14, .06), '#cfe4f3', op=.9, f='soft')
        if k == 3: g.path(ring(x + 96, y + 66, 92, 42, 14, .05), '#d1343a', op=.6, f='soft')
        if k == 5: g.path(ring(x + 92, y + 52, 58, 34, 14, .09), '#5a1a3a', op=.8, f='soft2')
        d = f'M{x - 10} {v}H{x + w + 10}'
        if k == 1: g.organ(f'M{x - 10} {v - 14}H{x + 70}C{x + 92} {v - 14} {x + 92} {v - 6} {x + 104} {v - 6}H{x + 150}C{x + 164} {v - 6} {x + 164} {v - 12} {x + w + 10} {v - 12}V{v + 12}C{x + 164} {v + 12} {x + 164} {v + 6} {x + 150} {v + 6}H{x + 104}C{x + 92} {v + 6} {x + 92} {v + 14} {x + 70} {v + 14}H{x - 10}Z', VEIN, 'vols', 1.2)
        else: g.tube(d, 30 if k != 3 else 34, VEIN if k != 3 else '#a03a52', cap='butt')
        tipx, tipy = (x + 98, v) if k not in (2,) else (x + 100, y + 48); g.tube(f'M{x + 14} {y + 4}L{x + 58} {v - (4 if k != 2 else 34)}L{tipx} {tipy}', 7, '#e8f0f7'); 
        if k == 4: g.organ(ring(x + 112, v, 20, 12, 11, .12), '#4d0a10', 'volxs', 1)
        if k == 0: [g.circle(x + 112 + j * 15, v, 3, '#e8f4ff') for j in range(5)]
        if k == 1: [g.circle(x + 108 + j * 13, v, 2, '#e8f4ff') for j in range(3)]
        if k == 2: [g.circle(x + 104 + R.uniform(0, 52), y + 48 + R.uniform(-18, 20), 3, '#fff', '#7fa9c6', .8) for _ in range(12)]
        g.end(); g.rect(x, y, w, h, 'none', '#8a97a8', 1.6); yy = g.para(x, y + h + 2, t, w, 15, True, C[col][0]); g.para(x, yy, s, w, 13.5, False, '#334155')
    g.y = 46 + 2 * (112 + 84) - 4; return g.save('real-iv')
def platelets():
    g = Real('Where antiplatelet and anticoagulant medications act'); y0 = 48; g.clip('pl', f'M16 {y0}h568v190h-568Z'); g.group('clip-path="url(#pl)"'); g.rect(16, y0, 568, 190, '#8f1f24', r=0); g.organ(f'M0 {y0 + 146}H232L246 {y0 + 164}H352L366 {y0 + 146}H600V{y0 + 200}H0Z', '#eab7a6', 'vols', 1.2); 
    for k in range(9):
        x = 14 + k * 66
        if 232 < x + 30 < 366: continue
        g.organ(f'M{x} {y0 + 140}Q{x + 32} {y0 + 128} {x + 63} {y0 + 140}V{y0 + 152}H{x}Z', '#f0c5b6', 'volxs', .8); g.ell(x + 32, y0 + 142, 11, 4, 'url(#nucg)')
    for k in range(6): g.path(f'M{244 + k * 18} {y0 + 168}q14 8 26 0', st='#f6e6c8', w=3)
    for k in range(17): g.rbc(R.uniform(26, 210) if k % 2 else R.uniform(390, 574), y0 + R.uniform(14, 122), 13, R.uniform(-50, 50))
    for k in range(34): a = R.uniform(0, math.pi); r = R.uniform(4, 58); x, y = 298 + r * 1.05 * math.cos(a), y0 + 164 - r * .98 * math.sin(a); g.organ(ring(x, y, 10, 7, 9, .28, k), '#e9d8f0', 'volxs', .8, ec='#7a5a94')
    for k in range(13): x = 246 + k * 8; g.path(f'M{x} {y0 + 158}q{R.uniform(-30, 30):.0f} {R.uniform(-60, -30):.0f} {R.uniform(-20, 40):.0f} {R.uniform(-66, -36):.0f}', st='#f7efc1', w=1.3, op=.9)
    for x, y in ((226, 70), (374, 82), (300, 56), (344, 60), (250, 58)): g.organ(ring(x, y0 + y - 40, 8, 5, 10, .06, int(x)), '#e9d8f0', 'volxs', .8, ec='#7a5a94')
    g.end(); g.rect(16, y0, 568, 190, 'none', '#8a97a8', 1.6); g.num(374, y0 + 62, 1, 'purple'); g.num(298, y0 + 128, 2, 'navy'); g.num(252, y0 + 106, 3, 'amber'); g.num(300, y0 + 176, 4, 'red')
    g.key(y0 + 200, [('Free platelets', 'Clopidogrel blocks the P2Y₁₂ receptor; aspirin blocks thromboxane. Platelets cannot signal each other.', 'purple'), ('Platelet plug', 'Without it, small injuries ooze: ecchymosis, epistaxis, gingival bleeding', 'navy'), ('Fibrin mesh', 'Heparin and warfarin act here, not clopidogrel', 'amber'), ('Exposed collagen', 'Injury or a coronary stent: platelets stick first', 'red')], 2)
    return g.save('real-platelets', 'The effect lasts for the life of the platelet, about 7 to 10 days. Do not stop it without the provider: a stent can thrombose.')
def pump():
    g = Real('How an insulin pump copies the pancreas'); x0, y0, w, h = 62, 60, 512, 190; X = lambda hr: x0 + w * hr / 24; g.rect(x0, y0, w, h, '#f8fafc', '#ccd8e0', 0)
    for k in range(5): g.line(f'M{x0} {y0 + k * h / 4:.0f}H{x0 + w}', '#e2e8f0', 1)
    base = [18] * 97; d = [18 + sum(108 * ((i / 4 - m) / .9) * math.exp(1 - (i / 4 - m) / .9) if i / 4 > m else 0 for m in (7.75, 12, 17.5)) for i in range(97)]
    P = lambda a: 'L'.join(f'{X(i / 4):.1f} {y0 + h - v:.1f}' for i, v in enumerate(a)); g.path('M' + P(d) + f'L{x0 + w} {y0 + h}L{x0} {y0 + h}Z', '#bcd8f1'); g.path('M' + P(base) + f'L{x0 + w} {y0 + h}L{x0} {y0 + h}Z', '#5b8fc4'); g.path('M' + P(d), st='#1d5f9e', w=2.6)
    for m, t in ((7.75, 'breakfast'), (12, 'lunch'), (17.5, 'supper')): g.arrow(X(m), y0 + 34, X(m), y0 + 60, '#a11d1d', 2.6, 10); g.t(X(m), y0 + 26, 'bolus', 14, True, '#a11d1d', 'middle'); g.t(X(m) + 12, y0 + h + 36, t, 13.5, False, '#334155', 'middle')
    for m in range(0, 25, 4): g.t(X(m), y0 + h + 18, f'{m:02d}00' if m < 24 else '2400', 13, False, '#475569', 'middle')
    g.t(X(1.2), y0 + h - 28, 'basal rate, 24 hours', 14, True, '#0b2f57'); g.raw(f'<text transform="translate(36 {y0 + h / 2}) rotate(-90)" font-size="14" font-weight="700" fill="#334155" text-anchor="middle">Insulin in the blood</text>'); g.y = y0 + h + 44
    return g.save('real-pump', 'The pump holds only rapid-acting insulin. If the flow stops (kink, empty reservoir, loose needle), there is no long-acting reserve: ketoacidosis can start within hours. That is why glucose is checked at least 4 times a day.')
def mono():
    g = Real('Infectious mononucleosis: where to look'); g.organ(smooth([(108, 46), (196, 46), (202, 92), (214, 116), (270, 134), (290, 170), (14, 170), (34, 134), (90, 116), (102, 92)], True), '#dcab8b', 'vol', 1.2)
    for sg in (-1, 1): g.path(f'M{152 + sg * 40} 54L{152 + sg * 10} 128', st='#b8866a', w=9, op=.4, f='soft2'); [g.organ(ring(152 + sg * a, b, 9, 7.5, 9, .08, int(b)), '#b9a35a', 'volxs', 1) for a, b in ((36, 60), (31, 78), (25, 96), (44, 84), (40, 104))]
    g.organ(smooth([(20, 214), (90, 204), (214, 204), (286, 214), (276, 290), (270, 366), (152, 376), (36, 366), (30, 290)], True), '#dcab8b', 'vol', 1.2); g.organ(smooth([(54, 238), (120, 220), (186, 228), (204, 244), (150, 268), (92, 292), (58, 276)], True), '#96452f', 'vols', 1); g.organ(smooth([(214, 236), (246, 228), (266, 252), (264, 300), (242, 322), (218, 306), (206, 268)], True), '#6d2b45', 'vol', 1.3); g.path('M152 210V366M36 300H272', st='#fff', w=1.8, dash='6 5', op=.9); g.t(62, 352, 'RLQ', 13.5, True, '#7a4a30', 'middle'); g.t(240, 352, 'LLQ', 13.5, True, '#7a4a30', 'middle')
    g.num(102, 78, 1, 'amber'); g.num(236, 274, 2, 'purple'); g.num(110, 252, 3, 'red')
    side(g, 312, 58, (('Cervical lymphadenopathy', 'B lymphocytes infected by the Epstein-Barr virus multiply; the posterior nodes enlarge.', 'amber'), ('Splenomegaly', 'LEFT UPPER quadrant fullness or tenderness, not LLQ. Risk of rupture: no heavy lifting or contact sports for 1 month and until the spleen is back to normal size.', 'purple'), ('Liver', 'Mild rise in AST and ALT: avoid alcohol; acetaminophen in safe doses only.', 'red')), 272); g.y = 386
    return g.save('real-mono', 'Classic triad: fever, exudative pharyngitis and lymphadenopathy, with marked fatigue. Ampicillin or amoxicillin often causes a rash.')
ALL = (tubule, fistula, catheter, endo, ctg, cord, neck, iv, platelets, pump, mono)
if __name__ == '__main__':
    import sys
    for f in ALL:
        if len(sys.argv) < 2 or f.__name__ in sys.argv: print(f())
