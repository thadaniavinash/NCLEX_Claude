"""Realistic drawings for the NURS 1017 Units 6 to 11 stand-alone questions (and the ones they share)."""
from realkit import *
R = random.Random(11)
def cap2(g, y, a, b, sa, sb, ca='green', cb='red', xa=150, xb=450, w=262):
    g.t(xa, y, a, 16, True, C[ca][0], 'middle'); g.t(xb, y, b, 16, True, C[cb][0], 'middle'); p = g.para(xa, y + 4, sa, w, 14, a='middle') if sa else y; q = g.para(xb, y + 4, sb, w, 14, a='middle') if sb else y; g.y = max(p, q); return g.y
def ileus():
    g = Real('Paralytic ileus and mechanical obstruction')
    P3 = ((110, 'Normal', 'Waves of peristalsis move gas and stool', 'green'), (300, 'Paralytic ileus', 'Lumen open, but the muscle does not contract: whole bowel distended, sounds absent', 'red'), (490, 'Mechanical obstruction', 'Adhesion, tumour or hernia blocks the lumen: high-pitched sounds above it, at first', 'purple'))
    ys = []
    for x, t, s, col in P3:
        sn = lambda k0, k1, a=62: smooth([(x + (a if k % 2 else -a) * .9, 66 + k * 27) for k in range(k0, k1)])
        w = 24 if col == 'green' else 34 if col == 'red' else 36
        if col == 'purple': g.tube(sn(3, 8), 15, '#d99a8b'); g.tube(sn(0, 4), w, '#d9786a'); g.organ(ring(x + 54, 146, 13, 11, 9, .15), '#5a3a2c', 'volxs')
        else: g.tube(sn(0, 8), w, '#e39a8a' if col == 'green' else '#cf8f8a')
        if col == 'green': [g.path(f'M{x + dx - 9} {y - 9}q9 9 0 18', st='#8a4238', w=2.4, op=.7) for dx, y in ((-10, 80), (14, 106), (-12, 134), (12, 160), (-12, 188), (12, 214))]
        if col == 'red': [g.ell(x + R.uniform(-46, 46), 78 + k * 13, R.uniform(4, 7), R.uniform(3, 5), '#fff', '#a66', .6, op=.55) for k in range(13)]
        g.t(x, 292, t, 15.5, True, C[col][0], 'middle'); ys.append(g.para(x, 296, s, 178, 13.5, False, '#334155', 'middle'))
    g.y = max(ys); return g.save('real-ileus', 'No flatus, a distended abdomen and quiet bowel sounds in a client with pancreatitis point to paralytic ileus.')
def bone():
    g = Real('Trabecular bone: normal and osteoporotic')
    for cx, bad in ((150, 0), (450, 1)):
        g.clip(f'bo{bad}', f'M{cx - 118} 60Q{cx} {78 if not bad else 96} {cx + 118} 60Q{cx + 96} 160 {cx + 118} 262Q{cx} {246 if not bad else 226} {cx - 118} 262Q{cx - 96} 160 {cx - 118} 60Z')
        d = f'M{cx - 118} 60Q{cx} {78 if not bad else 96} {cx + 118} 60Q{cx + 96} 160 {cx + 118} 262Q{cx} {246 if not bad else 226} {cx - 118} 262Q{cx - 96} 160 {cx - 118} 60Z'
        g.organ(d, '#7d2f28', 'smooth', 1); g.group(f'clip-path="url(#bo{bad})"'); st = 21 if not bad else 34; w = 8.5 if not bad else 3.6; o = ''; cl = '#ead9b4'; q = random.Random(5)
        for i in range(-1, int(240 / st) + 1):
            x = cx - 118 + i * st; pts = [(x + q.uniform(-4, 4), 50 + j * 27) for j in range(9)]
            if bad and i % 3 == 1: pts = pts[:4]; 
            o += smooth(pts)
        for j in range(0, int(210 / st) + 1):
            y = 66 + j * st
            for i in range(int(240 / st) + 1):
                if q.random() < (.92 if not bad else .42): x = cx - 118 + i * st; o += f'M{x:.0f} {y + q.uniform(-4, 4):.0f}L{x + st:.0f} {y + q.uniform(-5, 5):.0f}'
        g.raw(f'<g filter="url(#volxs)"><path d="{o}" fill="none" stroke="{cl}" stroke-width="{w}" stroke-linecap="round"/></g>'); g.end(); g.path(d, st='#efe0bd', w=11 if not bad else 5); g.path(d, st='#8c7a4c', w=1.2)
    cap2(g, 288, 'Normal bone', 'Osteoporosis', 'Thick, connected trabeculae; formation matches resorption', 'Thin, broken struts; osteoclasts remove more than osteoblasts replace')
    return g.save('real-bone', 'Load on the bone (weight-bearing exercise) stimulates osteoblasts. Loss of estrogen removes the restraint on osteoclasts.')
def hip():
    g = Real('Total hip prosthesis: in place and dislocated')
    for cx, bad in ((150, 0), (414, 1)):
        pel = smooth([(cx - 120, 62), (cx - 60, 50), (cx - 6, 66), (cx + 34, 92), (cx + 52, 128), (cx + 30, 172), (cx - 4, 190), (cx - 28, 222), (cx - 58, 214), (cx - 70, 180), (cx - 100, 150), (cx - 124, 110)], True); g.organ(pel, BONE, 'bone', 1.4, ec='#8c7a4c')
        g.ell(cx - 38, 196, 19, 13, '#c9ad83', '#8c7a4c', 1, 40); g.path(f'M{cx + 44} 98A40 40 0 1 0 {cx + 36} 168', '#e8edf2', '#5a6673', 1.6); g.path(f'M{cx + 40} 106A32 32 0 1 0 {cx + 34} 162', '#fbfcfd', '#9aa6b2', 1.2)
        g.group(f'transform="translate({44 if bad else 0} {-34 if bad else 0}) rotate({-15 if bad else 0} {cx + 60} 200)"')
        g.organ(smooth([(cx + 52, 176), (cx + 84, 150), (cx + 112, 168), (cx + 106, 210), (cx + 92, 262), (cx + 92, 340), (cx + 56, 340), (cx + 56, 270), (cx + 44, 214)], True), BONE, 'bone', 1.4, ec='#8c7a4c')
        g.organ(f'M{cx + 34} 140L{cx + 48} 130L{cx + 88} 178C{cx + 90} 230 {cx + 80} 290 {cx + 74} 316C{cx + 66} 290 {cx + 60} 240 {cx + 58} 200Z', '#aab4bf', 'vols', 1, ec='#46525e'); g.organ(ring(cx + 24, 132, 27, 27, 24, 0), '#d6dde4', 'smooth', 1, ec='#46525e'); g.end()
    g.num(134, 88, 1, 'grey'); g.num(120, 132, 2, 'blue'); g.num(222, 250, 3, 'teal')
    g.t(150, 372, 'Head in the socket', 16, True, C['green'][0], 'middle'); g.t(430, 372, 'Posterior dislocation', 16, True, C['red'][0], 'middle')
    g.key(382, [('Pelvis (acetabulum)', 'The cup is fixed in the bone', 'grey'), ('Prosthetic head', 'Leaves the cup when the hip bends past 90°, crosses the midline or turns inward', 'blue'), ('Femoral stem', 'Dislocated leg: sudden pain, shortened, internally rotated', 'teal')])
    return g.save('real-hip', 'After a posterior approach, the healing tissue at the back of the joint is weak. An elevated toilet seat keeps flexion below 90°.')
def gout():
    g = Real('Acute gout of the first metatarsophalangeal joint')
    sk = smooth([(20, 118), (90, 92), (170, 78), (215, 60), (262, 66), (300, 92), (360, 104), (398, 124), (402, 160), (372, 186), (300, 196), (220, 214), (120, 226), (20, 232)], True); g.organ(sk, '#d98a78', 'vol', 1.4); g.clip('gt', sk); g.group('clip-path="url(#gt)"'); g.path(ring(236, 130, 96, 78, 14, .06), '#b3202a', op=.55, f='soft'); g.end()
    g.organ(smooth([(24, 142), (110, 134), (168, 118), (206, 110), (224, 130), (222, 162), (200, 178), (160, 172), (100, 180), (24, 192)], True), BONE, 'bone', 1.3, ec='#8c7a4c'); g.organ(smooth([(240, 126), (262, 114), (296, 126), (346, 128), (356, 146), (344, 162), (298, 162), (262, 172), (240, 160)], True), BONE, 'bone', 1.3, ec='#8c7a4c')
    g.path('M206 104C230 92 246 98 262 108M202 184C226 192 244 186 262 176', st='#8a1f22', w=9, op=.85, f='soft2'); g.organ('M210 112C226 116 242 116 256 114L250 126C238 134 240 156 248 164L254 174C240 180 220 182 206 180C226 168 230 132 210 112Z', '#f0c26d', 'volxs', .8)
    def crystals(cx, cy, rx, ry, n, L, col='#fff', w=1.4):
        for _ in range(n): a = R.uniform(0, math.pi); x, y = cx + R.uniform(-rx, rx), cy + R.uniform(-ry, ry); g.path(f'M{x - L * math.cos(a):.1f} {y - L * math.sin(a):.1f}L{x + L * math.cos(a):.1f} {y + L * math.sin(a):.1f}', st=col, w=w)
    crystals(231, 146, 6, 26, 26, 5, '#fffdf0', 1.3)
    g.raw('<clipPath id="gi"><circle cx="498" cy="142" r="82"/></clipPath>'); g.path('M238 150L424 100M238 156L432 194', st='#64748b', w=1.1, dash='4 4'); g.group('clip-path="url(#gi)"'); g.rect(410, 50, 180, 180, '#4a2f63', r=0); g.path(ring(498, 142, 82, 82, 14, .05), '#6b4486', op=.6, f='soft')
    for x, y in ((462, 116), (520, 176), (540, 100)): g.circle(x, y, 17, '#c9b2dc', '#8d6fae', 1); [g.circle(x + a, y + b, 6, '#54307e') for a, b in ((-6, -4), (5, -5), (1, 6))]
    for k in range(17): a = R.uniform(0, math.pi); x, y = R.uniform(432, 566), R.uniform(74, 212); g.path(f'M{x - 17 * math.cos(a):.0f} {y - 17 * math.sin(a):.0f}L{x + 17 * math.cos(a):.0f} {y + 17 * math.sin(a):.0f}', st='#ffe66b' if k % 3 else '#7fc7ff', w=2.6)
    g.end(); g.raw('<circle cx="498" cy="142" r="82" fill="none" stroke="#334155" stroke-width="2.4"/>'); g.t(498, 244, 'Synovial fluid, polarized', 13.5, True, '#0b2f57', 'middle')
    g.num(150, 104, 1, 'red'); g.num(231, 206, 2, 'amber'); g.num(498, 50, 3, 'purple')
    g.key(258, [('Hot, erythematous joint', 'Neutrophils attack the crystals: intense inflammation', 'red'), ('Joint space', 'Uric acid settles out as monosodium urate; the cool, distal joint favours this', 'amber'), ('Needle-shaped crystals', 'Joint aspiration confirms gout and excludes septic arthritis', 'purple')])
    return g.save('real-gout', 'One joint, sudden onset, often at night, so painful that a bedsheet hurts.')
def buck():
    g = Real('Buck traction set up correctly'); g.organ('M10 214H440V256H10Z', '#e8edf3', 'smooth', 1, ec='#94a3b8'); g.rect(440, 96, 10, 230, '#7b8794', '#4b5563', 2); g.rect(6, 256, 444, 9, '#7b8794', '#4b5563', 2); g.rect(30, 265, 8, 60, '#7b8794'); 
    lg = smooth([(8, 128), (90, 134), (150, 144), (210, 152), (262, 158), (330, 170), (356, 168), (362, 130), (376, 112), (388, 122), (386, 176), (372, 200), (330, 208), (270, 212), (190, 214), (90, 216), (8, 216)], True); g.organ(lg, '#dcab8b', 'vol', 1.2)
    g.organ(smooth([(226, 150), (300, 158), (346, 164), (352, 138), (392, 118), (400, 170), (386, 206), (340, 214), (230, 218)], True), '#f2f4f6', 'vol', 1.2, ec='#94a3b8'); [g.path(f'M{x} {150 + (x - 230) * .1:.0f}L{x} 216', st='#7d93ab', w=9, op=.75) for x in (250, 300)]
    g.path('M400 164H452', st='#374151', w=2.6); g.ell(460, 176, 14, 14, '#cbd5e1', '#475569', 2); g.circle(460, 176, 3, '#475569'); g.path('M460 162Q474 164 474 178V262', st='#374151', w=2.6); g.organ('M460 262H490V300H460Z', '#5b6673', 'vols', 1); g.t(475, 287, '2–3 kg', 12.5, True, '#fff', 'middle') if False else None
    g.line('M20 330H584', '#64748b', 2); g.path('M475 303V327', st='#64748b', w=1.4, dash='3 3')
    g.num(150, 176, 1, 'green'); g.num(420, 150, 2, 'blue'); g.num(506, 280, 3, 'amber'); g.num(330, 232, 4, 'purple')
    g.key(344, [('Knee straight', 'No pillow under the knee: the leg stays in line with the pull', 'green'), ('Rope in the pulley', 'Straight pull; foot clear of the foot plate', 'blue'), ('Weights hang freely', 'Never on the floor or the bed; do not remove them without an order', 'amber'), ('Heel off the bed', 'Support under the lower leg protects the skin', 'purple')], 2)
    return g.save('real-buck', 'Purpose before surgery: lessen muscle spasm and pain and hold the fracture. Check neurovascular status and skin.')
def crutch():
    g = Real('Crutch fit'); 
    g.organ(smooth([(150, 62), (176, 52), (204, 62), (206, 76), (178, 70), (150, 76)], True), '#5b4a3e', 'vols', 1)
    for a in ('M156 74L160 210L172 316', 'M200 74L196 210L184 316'): g.tube(a, 9, '#b98a55')
    g.tube('M178 312V398', 10, '#b98a55'); g.organ('M168 394H188V412H168Z', '#3b4048', 'volxs', 1); g.tube('M157 214H199', 13, '#5b4a3e'); g.line('M20 412H330', '#64748b', 2)
    g.path('M20 34H232', st='#64748b', w=1.8, dash='7 5'); g.t(20, 28, 'level of the axilla', 13.5, False, '#475569') if False else g.t(20, 52, 'axilla', 14, True, '#475569')
    g.path('M124 36L108 148L172 212', st='#8fa3b8', w=9); g.path('M124 36L108 148L172 212', st='#dbe4ee', w=5); [g.circle(x, y, 7, '#fff', '#46525e', 2) for x, y in ((124, 36), (108, 148), (172, 212))]; g.path('M108 148L98 218', st='#64748b', w=1.6, dash='5 4'); g.path('M100 204A56 56 0 0 0 147 188', st='#1d5f9e', w=2.4); g.t(84, 152, 'elbow', 14, True, '#475569', 'end')
    for x1, y1, x2, y2 in ((214, 36, 214, 58),): g.path(f'M{x1 - 8} {y1}H{x1 + 8}M{x1} {y1}V{y2}M{x1 - 8} {y2}H{x1 + 8}', st='#a11d1d', w=2.2)
    g.organ('M40 398C40 384 60 380 76 384L104 396C108 402 106 410 100 411H42Z', '#4b5563', 'volxs', 1); g.path('M106 424H178M106 418v12M178 418v12', st='#a11d1d', w=2.2)
    g.num(236, 47, 1, 'red'); g.num(124, 222, 2, 'blue'); g.num(214, 214, 3, 'teal'); g.num(142, 442, 4, 'amber')
    yy = 52
    for n, (h, t, col) in enumerate((('Gap below the axilla', '3 to 5 cm (2 to 3 finger widths). Pressure here injures the radial nerve: crutch palsy, with wrist drop.', 'red'), ('Elbow flexed 15 to 30°', 'Lets the arms push off and lift the body.', 'blue'), ('Weight on the hand grip', 'Hands and arms carry the body, never the axillae.', 'teal'), ('Tip 15 cm in front and to the side', 'A wide base of support. Dry, intact rubber tips; closed, non-skid shoes.', 'amber'))):
        g.num(300, yy + 12, n + 1, col); yy = g.para(322, yy, h, 262, 15, True, C[col][0]); yy = g.para(322, yy, t, 262, 14, False, '#334155') + 18
    g.y = 458; return g.save('real-crutch', 'Stairs: up with the unaffected leg first, down with the crutches and the affected leg first.')
def ssi():
    g = Real('Surgical site infection: how deep is it?'); g.clip('ss', 'M16 46H330V330H16Z'); g.group('clip-path="url(#ss)"')
    for y, h, c, f in ((60, 34, '#e3b092', 'smooth'), (92, 84, '#f2d283', 'vol'), (174, 16, '#e9ddd0', 'smooth'), (188, 72, '#a8453d', 'vol'), (258, 90, '#f0b9ae', 'smooth')): g.organ(f'M0 {y}H346V{y + h}H0Z', c, f, .8)
    for k in range(40): x, y = R.uniform(20, 326), R.uniform(100, 168); g.ell(x, y, 11, 9, 'none', '#d3a94f', .9, op=.8)
    for k in range(9): g.path(f'M0 {198 + k * 7}q90 -6 173 0t173 0', st='#7a2a27', w=1.2, op=.5)
    g.path(ring(173, 78, 96, 34, 12, .08), '#b3202a', op=.55, f='soft'); g.path('M150 60C160 90 166 130 168 176L178 176C180 130 186 90 196 60Z', '#c9b14a', '#7d6a1c', 1.2, f='volxs'); g.path('M173 176V250', st='#5e1f1c', w=2, dash='4 5'); [g.circle(R.uniform(160, 186), R.uniform(66, 120), 2.2, '#f7efc1') for _ in range(22)]
    g.organ('M150 60C158 46 188 46 196 60Z', '#d6c255', 'volxs', .8); g.end(); g.rect(16, 46, 314, 284, 'none', '#8a97a8', 1.6)
    yy = 54
    for y0, h, t, col in ((108, 'Superficial incisional', 'Skin and subcutaneous tissue: erythema, warmth, pain, purulent drainage', 'red'), (216, 'Deep incisional', 'Fascia and muscle: fever, dehiscence, abscess', 'amber'), (294, 'Organ or space', 'Below the muscle; after spine surgery: discitis, meningitis, epidural abscess', 'purple')):
        yb = g.para(356, yy, h, 228, 15, True, C[col][0]); yb = g.para(356, yb, t, 228, 14, False, '#334155'); g.line(f'M350 {yy + 14}L318 {y0}', '#1f2937', 1.2); g.circle(318, y0, 3, '#1f2937', '#fff', .8); yy = yb + 26
    g.y = 334; return g.save('real-ssi', 'Drainage that turns from serosanguineous to yellow, with new fever and rising WBC count, means infection: look at the incision.')
def coronal(g, cx, cy, s=1.0, atro=0, mass=None, shift=0):
    """coronal section of the brain"""
    g.group(f'transform="translate({cx} {cy}) scale({s})"'); pts = []
    for k in range(40):
        a = 2 * math.pi * k / 40 - math.pi / 2; r = 1 - (.035 + atro * .05) * (k % 2) - atro * .03; pts.append((124 * r * math.cos(a) * (1 if math.sin(a) < .3 else .93), 96 * r * math.sin(a) * (1 if math.sin(a) < 0 else .86)))
    d = smooth(pts, True); g.organ(d, '#c9a093', 'vol', 1.4); g.clip(f'co{cx}', d); g.group(f'clip-path="url(#co{cx})"')
    g.path(smooth([(x * .84, y * .84) for x, y in pts[1::2]], True), '#f3e8dc', '#b58a7c', .8, f='soft2')
    for k in range(0, 40, 2): x, y = pts[k + 1]; g.path(f'M{x * 1.02:.0f} {y * 1.02:.0f}Q{x * .88 + 5:.0f} {y * .9:.0f} {x * (.72 - atro * .06):.0f} {y * (.74 - atro * .06):.0f}', st='#6f4a42', w=2.2 + atro * 6, op=.8)
    g.path(f'M0 -96L{shift * .6} -20', st='#6f4a42', w=3 + atro * 5); v = 1 + atro * 1.5
    for sg in (-1, 1): m = shift + sg * 3; q = 1 if not mass or sg != mass[3] else .45; g.organ(f'M{m} -18C{m + sg * 22 * v * q:.0f} {-34 * v:.0f} {m + sg * 40 * v * q:.0f} -20 {m + sg * 36 * v * q:.0f} -4C{m + sg * 22 * q:.0f} -12 {m + sg * 10 * q:.0f} -6 {m} 2Z', '#3d2327', 'volxs', .8); g.path(ring(m + sg * 34, 24, 13, 18, 9, .08, 3), '#c4998b', op=.9, f='soft2'); g.organ(ring(sg * 62 + shift * .4, 56, 14 * (1 - atro * .55), 8 * (1 - atro * .5), 9, .1, 2), '#b27d70', 'volxs', .8)
    g.organ(f'M{shift - 2} 6L{shift + 2} 6L{shift + 3} 34L{shift - 3} 34Z', '#3d2327', 'volxs', .5); g.end(); g.end()
def alz():
    g = Real('Alzheimer disease: brain and neuron'); coronal(g, 150, 150, 1.03); coronal(g, 450, 150, .98, 1); g.num(450, 128, 1, 'blue'); g.num(511, 207, 2, 'amber') ; g.num(344, 84, 3, 'grey')
    cap2(g, 256, 'Healthy older adult', 'Alzheimer disease', None, None); 
    g.rect(16, 270, 568, 150, '#fbf4f0', '#ccd8e0'); 
    for x, bad in ((130, 0), (400, 1)):
        for a in range(0, 360, 60): r = R.uniform(40, 56); g.tube(f'M{x} 340Q{x + r * .6 * math.cos(math.radians(a)) + 8:.0f} {340 + r * .6 * math.sin(math.radians(a)):.0f} {x + r * math.cos(math.radians(a)):.0f} {340 + r * math.sin(math.radians(a)):.0f}', 6 if not bad else 4, '#d8b0a0' if not bad else '#b99a90', hl=False)
        g.tube(f'M{x + 20} 342C{x + 60} 350 {x + 90} 330 {x + 126} 344', 8, '#d8b0a0' if not bad else '#b99a90', hl=False); g.organ(ring(x, 340, 27, 25, 10, .09, 3), '#e0b8a8' if not bad else '#bfa096', 'vols', 1); g.circle(x, 338, 9, 'url(#nucg)')
        if bad: [g.path(f'M{x - 20 + k * 2} {330 + k * 5}q12 -10 20 2t20 0', st='#3f2a68', w=2.2) for k in range(4)]; [([g.path(f'M{px} {py}L{px + 15 * math.cos(a):.0f} {py + 15 * math.sin(a):.0f}', st='#8a5a1c', w=2) for a in [k * .52 for k in range(12)]], g.organ(ring(px, py, 11, 10, 9, .15, 2), '#c98f3d', 'volxs', .7)) for px, py in ((322, 304), (496, 390), (470, 300))]
    g.num(322, 330, 4, 'amber'); g.num(428, 372, 5, 'purple'); g.t(130, 412, 'normal neuron', 13.5, False, '#334155', 'middle')
    g.key(430, [('Ventricles enlarge', 'Brain tissue is lost', 'blue'), ('Hippocampus shrinks', 'New memories fail first; remote memories last longer', 'amber'), ('Sulci widen', 'Cortical atrophy: language, judgment', 'grey'), ('Amyloid plaques', 'Between the neurons', 'amber'), ('Tau tangles', 'Inside the neurons', 'purple')])
    return g.save('real-alzheimer')
def myelin():
    g = Real('Nerve conduction with and without myelin')
    for y, bad in ((92, 0), (226, 1)):
        g.t(16, y - 34, 'Healthy axon: the impulse jumps from node to node' if not bad else 'Multiple sclerosis: myelin destroyed, the impulse slows or stops', 15, True, C['red' if bad else 'green'][0]); g.tube(f'M20 {y + 10}H580', 15, '#e3b98f', cap='butt', hl=False)
        for k in range(5):
            x = 30 + k * 111; st = 'ok' if not bad or k in (0, 4) else 'torn' if k in (1, 3) else 'gone'
            if st == 'ok': g.organ(f'M{x} {y + 2}C{x + 6} {y - 16} {x + 90} {y - 16} {x + 98} {y + 2}L{x + 98} {y + 18}C{x + 90} {y + 37} {x + 6} {y + 37} {x} {y + 18}Z', '#f3e3a9', 'vol', 1.2, ec='#9a8034'); g.path(f'M{x + 10} {y - 4}Q{x + 50} {y - 13} {x + 88} {y - 4}M{x + 10} {y + 25}Q{x + 50} {y + 34} {x + 88} {y + 25}', st='#b89a48', w=1.2, op=.8)
            if st == 'torn': g.organ(f'M{x} {y + 2}C{x + 8} {y - 13} {x + 26} {y - 14} {x + 36} {y - 9}L{x + 30} {y + 1}L{x + 42} {y + 5}L{x + 32} {y + 12}L{x + 44} {y + 20}L{x + 30} {y + 31}C{x + 20} {y + 35} {x + 6} {y + 32} {x} {y + 18}Z', '#dcc27c', 'vols', 1.2, ec='#9a8034')
            if st != 'ok': [g.circle(x + R.uniform(48, 94), y + R.choice((R.uniform(-16, -2), R.uniform(22, 36))), R.uniform(5, 7), 'url(#nucg)', '#3a2560', .8) for _ in range(6 if st == 'gone' else 4)]
        for k in range(4 if not bad else 1): x = 30 + k * 111; g.path(f'M{x - 4 if k else 24} {y - 6}Q{x + 50} {y - 46} {x + 102} {y - 8}', st='#1d5f9e', w=2.6); g.arrow(x + 98, y - 14, x + 104, y - 6, '#1d5f9e', 2.6, 9)
        if bad:
            for k in range(6): g.path(f'M{150 + k * 30} {y + 10}h{16 - k * 2}', st='#1d5f9e', w=3.4 - k * .45)
            g.path(f'M344 {y + 2}l16 16M360 {y + 2}l-16 16', st='#a11d1d', w=4)
    g.num(270, 206, 1, 'purple') if False else None
    g.key(276, [('T lymphocytes', 'Purple cells strip the myelin in plaques of the CNS', 'purple'), ('Heat slows conduction', 'A hot bath or fever brings symptoms back for a time (Uhthoff phenomenon)', 'red'), ('Fatigue by afternoon', 'Damaged fibres tire with use: plan activity for the morning', 'amber')], 3, False)
    return g.save('real-myelin', 'Symptoms depend on where the plaque is: optic nerve (blurred vision), cerebellum (ataxia), spinal cord (bladder, legs).')
def lateral(g, areas):
    pts = [(52, 210), (40, 160), (60, 104), (110, 66), (180, 46), (256, 48), (324, 74), (366, 124), (372, 176), (340, 214), (300, 222), (262, 236), (214, 262), (150, 268), (112, 246), (104, 226)]
    d = smooth(pts, True); g.organ('M268 226C300 214 344 216 356 236C356 262 312 276 280 262C262 252 258 236 268 226Z', '#c08d80', 'vols', 1.2); [g.path(f'M{272 + k * 3} {232 + k * 7}q36 -9 {78 - k * 8} 2', st='#7d4c44', w=1.4) for k in range(5)]; g.organ('M226 246C238 262 246 288 248 312L276 312C274 286 276 268 282 254Z', '#d9b3a0', 'vols', 1.2)
    g.organ(d, '#dba79a', 'vol', 1.5); g.clip('lt', d); g.group('clip-path="url(#lt)"')
    for a, c in areas: g.path(a, c, op=.72, f='soft2')
    q = random.Random(2)
    for e in ('M232 40C224 80 214 120 206 170', 'M204 42C196 84 184 122 172 168', 'M262 44C258 86 250 126 246 164', 'M92 196C140 184 200 178 262 160C290 150 306 136 316 122', 'M118 232C160 226 220 222 286 196', 'M56 128C86 120 120 128 158 120', 'M52 164C90 154 120 164 160 152', 'M92 84C120 92 150 88 180 92', 'M286 62C288 96 292 110 300 136', 'M336 96C326 126 330 150 344 172', 'M280 120C300 124 330 118 356 130', 'M140 250C180 246 220 244 256 226', 'M66 192C80 186 88 190 98 182', 'M316 170C330 176 346 172 362 178'): g.path(e, st='#8a5046', w=3.4, op=.7); g.path(e, st='#f3cfc4', w=1.2, op=.6)
    g.end()
def aphasia():
    g = Real('Language areas of the left hemisphere'); lateral(g, [(ring(120, 158, 33, 25, 12, .06), '#c8342f'), (ring(276, 168, 38, 25, 12, .06), '#1d5f9e'), ('M186 40L212 42L186 176L160 172Z', '#d99a1c')])
    g.path('M150 172C190 128 236 128 262 158', st='#fff', w=5); g.path('M150 172C190 128 236 128 262 158', st='#5a3789', w=2.6); g.num(120, 158, 1, 'red'); g.num(282, 170, 2, 'blue'); g.num(186, 84, 3, 'amber'); g.t(40, 66, 'front', 13.5, True, '#475569', 'middle')
    yy = 52
    for n, (h, t, col) in enumerate((('Broca area: expression', 'Understands, but words come out slowly or wrong. The client is aware of it: frustration is expected.', 'red'), ('Wernicke area: reception', 'Speech is fluent but makes no sense; comprehension is impaired.', 'blue'), ('Motor cortex: face and arm', 'Next to the Broca area, so right-sided weakness often comes with expressive aphasia.', 'amber'))): g.num(404, yy + 12, n + 1, col); yy = g.para(424, yy, h, 164, 14.5, True, C[col][0]); yy = g.para(424, yy, t, 164, 13.5, False, '#334155') + 12
    g.y = max(yy, 322); return g.save('real-aphasia', 'Broca = Broken speech. Wernicke = Wordy but Wrong. Both areas are supplied by the left middle cerebral artery.')
def icp():
    g = Real('Rising pressure inside a closed skull')
    for cx, m in ((150, None), (450, (1, 1, 1, -1))):
        g.organ(ring(cx, 158, 134, 112, 24, .008), '#e6b899', 'vol', 1.2); g.organ(ring(cx, 158, 125, 104, 24, .008), BONE, 'bone', 1, ec='#8c7a4c'); g.ell(cx, 158, 114, 94, '#a9cfe8' if not m else '#c99a8c')
        coronal(g, cx, 156, .88 if not m else .93, 0, m, 0 if not m else 17)
        if m: g.path(ring(cx - 52, 134, 44, 36, 12, .1, 4), '#5f86b8', op=.6, f='soft'); g.organ(ring(cx - 50, 134, 18, 15, 10, .15, 4), '#7c3b56', 'volxs', .8); [g.arrow(cx - 24, y, cx + 4, y + 2, '#ffffff', 3.4, 11) for y in (122, 146)]; g.arrow(cx - 8, 206, cx + 2, 244, '#ffffff', 3.6, 11)
    g.num(400, 134, 1, 'purple'); g.num(476, 104, 2, 'blue'); g.num(464, 256, 3, 'red')
    g.t(150, 294, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 294, 'Cerebral edema, midline shift', 16, True, C['red'][0], 'middle')
    g.key(304, [('Edema around the surgical site', 'Reticular formation and cortex lose perfusion: level of consciousness falls FIRST', 'purple'), ('Midline shift', 'Ventricle compressed; opposite limbs weaken', 'blue'), ('Downward herniation', 'Brainstem: Cushing triad (high systolic BP with wide pulse pressure, bradycardia, irregular respirations). LATE', 'red')])
    return g.save('real-icp', 'Brain, blood and cerebrospinal fluid share a fixed space. When one increases and the others cannot give way, pressure rises.')
def epidural():
    g = Real('Why somnolence matters after a head injury'); g.organ(ring(150, 158, 134, 112, 24, .008), '#e6b899', 'vol', 1.2); g.organ(ring(150, 158, 125, 104, 24, .008), BONE, 'bone', 1, ec='#8c7a4c'); g.ell(150, 158, 114, 94, '#a9cfe8'); coronal(g, 156, 158, .88, 0, (1, 1, 1, -1), 12)
    g.organ('M60 100C44 124 40 160 48 196C62 204 86 184 90 152C92 126 80 104 60 100Z', '#7d1717', 'vols', 1.2); g.tube('M34 176C40 150 44 120 60 98', 5, ART); g.path('M22 128l10 6l-6 8l12 8', st='#3b2a1c', w=2.4); g.num(66, 152, 1, 'red'); g.num(166, 100, 2, 'blue'); g.num(168, 246, 3, 'purple')
    yy = 54
    for n, (h, t, col) in enumerate((('Epidural hematoma', 'A torn artery under a skull fracture bleeds between bone and dura. A lucid interval may come first.', 'red'), ('Midline shift', 'The hematoma pushes the brain across.', 'blue'), ('Brainstem compression', 'Dilated pupil, bradycardia, irregular respirations: LATE.', 'purple'))): g.num(316, yy + 12, n + 1, col); yy = g.para(338, yy, h, 246, 15, True, C[col][0]); yy = g.para(338, yy, t, 246, 14, False, '#334155') + 14
    g.y = 280; return g.save('real-epidural', '“Easily aroused” is the reassuring baseline. Harder to arouse than at the last check is the first warning.')
def penumbra():
    g = Real('Ischemic stroke: core and penumbra'); coronal(g, 160, 160, 1.12); g.clip('pn', ring(160, 156, 132, 98, 20, 0)); g.group('clip-path="url(#pn)"'); g.path(ring(238, 150, 66, 58, 14, .09, 4), '#e0862b', op=.62, f='soft2'); g.path(ring(250, 152, 34, 30, 12, .12, 5), '#3f1216', op=.88, f='soft2'); g.end()
    g.tube('M176 262C186 236 196 214 214 200', 9, ART); g.tube('M214 200C232 186 248 176 262 168', 7, '#8c6a70'); g.organ(ring(215, 199, 8, 7, 9, .1), '#33090c', 'volxs'); g.num(258, 146, 1, 'red'); g.num(216, 112, 2, 'amber'); g.num(196, 196, 3, 'navy')
    yy = 54
    for n, (h, t, col) in enumerate((('Core', 'Dies within minutes: liquefactive necrosis.', 'red'), ('Penumbra', 'Silent but alive. It lives on collateral flow and can be saved for hours.', 'amber'), ('Occlusion', 'Thrombus, or an embolus from atrial fibrillation.', 'navy'))): g.num(342, yy + 12, n + 1, col); yy = g.para(364, yy, h, 220, 15, True, C[col][0]); yy = g.para(364, yy, t, 220, 14, False, '#334155') + 14
    g.y = 280; return g.save('real-penumbra', 'Time is brain: every step of a code stroke protects the penumbra. A CT scan first excludes hemorrhage.')
def eyes():
    g = Real('Conjunctivitis: look at the discharge'); D = (('Bacterial', 'Thick, purulent; eyelids stuck together in the morning. Often starts in one eye.', 'amber'), ('Viral', 'Watery; follows a cold; preauricular node. Spreads to the other eye.', 'blue'), ('Allergic', 'Watery or stringy; both eyes; intense pruritus.', 'purple')); ys = []
    for k, (t, s, col) in enumerate(D):
        cx, cy = 108 + k * 192, 122; g.organ(ring(cx, cy, 90, 66, 18, .02, k), '#e3b295', 'vol', 0, ec='#e3b295'); g.path(f'M{cx - 78} {cy - 34}Q{cx} {cy - 70} {cx + 78} {cy - 30}', st='#4a3426', w=6, op=.75, f='soft2')
        e = f'M{cx - 68} {cy + 6}C{cx - 40} {cy - 36} {cx + 34} {cy - 38} {cx + 68} {cy + 2}C{cx + 38} {cy + 32} {cx - 34} {cy + 34} {cx - 68} {cy + 6}Z'; g.clip(f'ey{k}', e); g.organ(e, '#f4d3cd' if k != 2 else '#f6dcd8', 'smooth', 1.6, ec='#7d3b34'); g.group(f'clip-path="url(#ey{k})"')
        for j in range(26): a = R.uniform(0, 6.28); g.path(f'M{cx + 68 * math.cos(a):.0f} {cy + 34 * math.sin(a):.0f}q{-13 * math.cos(a) + R.uniform(-7, 7):.0f} {-8 * math.sin(a) + R.uniform(-5, 5):.0f} {-34 * math.cos(a):.0f} {-13 * math.sin(a):.0f}', st='#c02f2f', w=1.2, op=.75)
        g.circle(cx, cy - 2, 25, '#5a7a55' if k != 1 else '#6b4a2c', '#2b2f2a', 2); [g.path(f'M{cx + 11 * math.cos(a):.1f} {cy - 2 + 11 * math.sin(a):.1f}L{cx + 24 * math.cos(a):.1f} {cy - 2 + 24 * math.sin(a):.1f}', st='#c9d2b0' if k != 1 else '#b98a55', w=.9, op=.6) for a in [j * .26 for j in range(24)]]; g.circle(cx, cy - 2, 10.5, '#0d0d0f'); g.circle(cx - 8, cy - 11, 4.4, '#fff'); g.end()
        for j in range(15): x = cx - 60 + j * 8.6; yy = cy - 22 - 11 * math.sin((j + .5) / 15 * math.pi); g.path(f'M{x:.0f} {yy:.0f}q{(j - 7) * .7:.1f} -9 {(j - 7) * 1.5:.1f} -14', st='#2b1d16', w=1.5)
        if k == 0: [g.organ(ring(cx + a, cy + b, r, r * .62, 9, .2, int(a + 99)), '#e2cf62', 'volxs', .6, ec='#97832a') for a, b, r in ((-60, 10, 10), (-40, 21, 8), (-18, 26, 7), (12, 27, 8), (36, 21, 6), (58, 7, 6))]
        else: g.path(f'M{cx - 48} {cy + 20}q-8 20 -5 34q7 5 9 -4q0 -16 2 -28Z' + (f'M{cx + 30} {cy + 24}q6 14 3 26q-7 3 -8 -4Z' if k == 1 else ''), '#cfe6f5', '#7fa9c6', .9, op=.9)
        g.t(cx, 212, t, 16, True, C[col][0], 'middle'); ys.append(g.para(cx, 216, s, 178, 13.5, False, '#334155', 'middle'))
    g.y = max(ys); return g.save('real-conjunctivitis', 'Refer the same day for pain, photophobia or loss of vision: they suggest keratitis, uveitis or acute glaucoma.')
def thyroid():
    g = Real('Thyroid gland: normal and Graves disease')
    for cx, bad in ((150, 0), (450, 1)):
        k = 1.36 if bad else 1; g.tube(f'M{cx} 60V262', 54, '#e2ccc0', cap='butt', hl=False); [g.path(f'M{cx - 25} {y}q25 9 50 0', st='#9fb6c3', w=7, op=.9) for y in range(148, 262, 17)]
        g.organ(f'M{cx - 34} 66C{cx - 44} 92 {cx - 38} 118 {cx - 22} 130L{cx} 138L{cx + 22} 130C{cx + 38} 118 {cx + 44} 92 {cx + 34} 66L{cx} 86Z', '#cfdde4', 'vols', 1.1, ec='#6f8794')
        for sg in (-1, 1): g.tube(f'M{cx + sg * 74 * (1.1 if bad else 1):.0f} 60V262', 15, ART, cap='butt')
        d = smooth([(cx - 6, 186), (cx - 22 * k, 176), (cx - 30 * k, 140 - 14 * bad), (cx - 48 * k, 118 - 18 * bad), (cx - 60 * k, 150), (cx - 58 * k, 196), (cx - 42 * k, 226 + 12 * bad), (cx - 20 * k, 214), (cx, 208 + 6 * bad), (cx + 20 * k, 214), (cx + 42 * k, 226 + 12 * bad), (cx + 58 * k, 196), (cx + 60 * k, 150), (cx + 48 * k, 118 - 18 * bad), (cx + 30 * k, 140 - 14 * bad), (cx + 22 * k, 176), (cx + 6, 186)], True)
        g.organ(d, '#a8443c' if not bad else '#b83a34', 'vol', 1.4)
        if bad: [g.path(f'M{cx + sg * (30 + j * 14):.0f} {126 + j * 22}q{sg * 14} 16 {sg * 6} 40', st='#6d1414', w=1.6, op=.7) for sg in (-1, 1) for j in range(3)]
    cap2(g, 286, 'Normal', 'Graves disease', 'About 20 g; TSH controls hormone output', 'Antibodies act like TSH: diffuse goitre, bruit, high T₃ and T₄, low TSH')
    return g.save('real-thyroid', 'Methimazole and propylthiouracil block the synthesis of new hormone. Stored hormone must be used up first, so improvement takes weeks.')
ALL = (ileus, bone, hip, gout, buck, crutch, ssi, alz, myelin, aphasia, icp, epidural, penumbra, eyes, thyroid)
if __name__ == '__main__':
    import sys
    for f in ALL:
        if len(sys.argv) < 2 or f.__name__ in sys.argv: print(f())
