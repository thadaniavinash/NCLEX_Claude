"""Drawings of the Unit 6 SATA set (files/rationale/sata6-*.svg). Pathophysiology only."""
from unit2_figs import flow, reuse
from realkit import *
from real_c import side
from unit4_figs import neut
def frame(g, x, y, w, h): g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6)
def wall():
    g = Real('How deep is the defect in the gastric wall?'); w, h, y = 178, 196, 70
    B = ((38, 44, '#e08c80', 'vols'), (82, 7, '#9c3d36', 'smooth'), (89, 34, '#f3d3ae', 'smooth'), (123, 46, '#b9534a', 'vol'), (169, 8, '#ecd9c4', 'smooth'))
    D = ('M-24 30C-20 44 -14 60 0 62C14 60 20 44 24 30Z', 'M-34 30C-28 58 -22 104 0 114C22 104 28 58 34 30Z', 'M-38 30C-30 70 -24 130 -13 180V200H13V180C24 130 30 70 38 30Z')
    for k, (t, s, c) in enumerate((('Erosion', 'Stops above the muscularis mucosae. Heals without a scar.', 'green'), ('Ulcer', 'Passes through the muscularis mucosae. May erode a vessel.', 'amber'), ('Perforation', 'Passes through the whole wall. Gastric contents enter the peritoneum.', 'red'))):
        x = 16 + k * (w + 17); m = x + w / 2; g.t(m, 60, t, 15.5, True, C[c][0], 'middle'); g.clip(f'wa{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#wa{k})"'); g.rect(x, y, w, h, '#fbf3d2', r=0); g.rect(x, y + 175, w, 30, '#fdf1ec', r=0)
        for a, b, col, f in B: g.organ(f'M{x - 20} {y + a}H{x + w + 20}V{y + a + b}H{x - 20}Z', col, f, .8)
        g.tube(f'M{x - 10} {y + 108}C{x + 50} {y + 98} {x + 120} {y + 118} {x + w + 10} {y + 106}', 9, ART, hl=False)
        g.raw(f'<g transform="translate({m} {y})">'); g.path(D[k], '#9e1f1f', op=.55, f='soft2'); g.path(D[k], '#f7e6a4', '#8f1b1b', 2.2); g.end()
        if k == 1: [g.rbc(m + a, y + b, 6, a * 3) for a, b in ((-4, 100), (7, 92), (-8, 82), (3, 74), (10, 62), (-5, 56))]
        if k == 2: [g.circle(m + a, y + b, 3, '#c9a92c', '#7d6612', .6) for a, b in ((0, 150), (-4, 174), (5, 186), (-18, 190), (22, 188))]; g.arrow(m, y + 128, m, y + 172, '#8f1b1b', 3, 10)
        for d in range(0, 7): g.circle(x + 16 + d * 24, y + 14 + (d % 2) * 7, 2.6, '#c9a92c')
        g.end(); frame(g, x, y, w, h); g.para(m, y + h + 6, s, w, 13.5, False, '#334155', 'middle')
    for a, n, c in ((60, 1, 'red'), (106, 2, 'amber'), (146, 3, 'purple')): g.num(16 + 16, y + a, n, c)
    g.key(y + h + 66, [('Mucosa', 'Below it: the thin muscularis mucosae', 'red'), ('Submucosa', 'Contains the arteries', 'amber'), ('Muscular layer', 'Covered by the serosa', 'purple')], 3)
    return g.save('sata6-wall', 'Erosion, ulcer and perforation are three depths of one process.')
def ibd():
    g = Real('Crohn disease and ulcerative colitis'); w, h, y = 277, 238, 70; N, BAD = '#e8b0a2', '#a3242b'
    for k, (t, c) in enumerate((('Crohn disease', 'purple'), ('Ulcerative colitis', 'red'))):
        x = 16 + k * (w + 14); P = lambda pts: smooth([(x + a, y + b) for a, b in pts]); g.t(x, 60, t, 15.5, True, C[c][0]); g.rect(x, y, w, h, '#fdf6f2', r=0); g.clip(f'ib{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#ib{k})"')
        g.tube(P([(150, 92), (112, 104), (176, 120), (116, 138), (170, 152), (118, 168), (64, 172)]), 15, '#efc3b5')
        g.tube(P([(56, 186), (52, 150), (52, 100), (58, 58), (90, 46), (140, 54), (190, 44), (224, 54), (230, 100), (228, 148), (212, 182), (176, 186), (150, 198), (144, 228)]), 30, N)
        S = ([[(118, 168), (92, 172), (64, 172)]], [[(56, 186), (52, 160), (52, 138)], [(126, 52), (146, 53), (166, 49)], [(230, 92), (230, 110), (229, 124)]]) if not k else ([], [[(216, 50), (229, 66), (230, 100), (228, 148), (212, 182), (176, 186), (150, 198), (144, 228)]])
        for p in S[0]: g.tube(P(p), 15, BAD)
        for p in S[1]: g.tube(P(p), 30, BAD)
        g.end()
        frame(g, x, y, w, h)
        cy = y + h + 84; cx = x + 74; g.rect(x, y + h + 10, w, 148, '#fdf6f2', r=0); R = 56
        if not k:
            g.organ(ring(cx, cy, 62, 60, 18, .03, 3), '#c98f6a', 'vol', 1.2); g.organ(ring(cx, cy, 55, 53, 18, .03, 4), '#a3242b', 'vols', 1); g.organ(ring(cx, cy, 20, 17, 10, .12, 5), '#fff8ea', 'volxs', 1.4, ec='#6b1418')
            for a in (20, 95, 170, 215, 290): r1, r2 = math.radians(a), 48; g.path(f'M{cx + 17 * math.cos(r1):.1f} {cy + 15 * math.sin(r1):.1f}L{cx + r2 * math.cos(r1):.1f} {cy + r2 * math.sin(r1):.1f}', st='#fbeecb', w=3.2)
            for a, b in ((-30, -26), (32, 20), (-22, 34)): g.circle(cx + a, cy + b, 7, '#d9b6cf', '#6a4798', 1); g.circle(cx + a, cy + b, 2.6, '#6a4798')
        else:
            g.organ(ring(cx, cy, 62, 60, 18, .02, 3), '#c98f6a', 'vol', 1.2); g.organ(ring(cx, cy, 52, 50, 18, .02, 4), '#f3d3ae', 'vols', 1); g.organ(ring(cx, cy, 46, 44, 18, .03, 5), '#a3242b', 'vols', 1); g.organ(ring(cx, cy, 34, 32, 18, .1, 6), '#fff8ea', 'volxs', 1.4, ec='#6b1418')
            [g.rbc(cx + a, cy + b, 5, a * 5) for a, b in ((-14, 6), (-4, 14), (10, 10), (4, -4), (-8, -12))]
        frame(g, x, y + h + 10, w, 148); hd = ('Whole wall (transmural)', 'Thick wall, narrow lumen, deep fissures, granulomas') if not k else ('Mucosa and submucosa only', 'Shallow ulcers, bleeding, pseudopolyps'); yy = g.para(x + 146, y + h + 30, hd[0], 124, 14.5, True, C[c][0]); g.para(x + 146, yy, hd[1], 124, 13.5, False, '#334155')
    g.t(28, y + 20, 'Skip areas', 13.5, True, C['purple'][0]); g.t(28 + w + 14, y + 20, 'Continuous from the rectum', 13.5, True, C['red'][0]); g.y = y + h + 158
    return g.save('sata6-ibd', 'Dark red = inflamed. Crohn skips and goes deep. Ulcerative colitis is continuous and shallow.')
def diarrhea():
    g = Real('Four mechanisms of diarrhea'); w, h = 277, 134
    for k, (t, s, c) in enumerate((('1  Osmotic', 'Unabsorbed solute holds water in the lumen', 'purple'), ('2  Secretory', 'A toxin makes the cells secrete chloride and water', 'blue'), ('3  Exudative', 'Damaged mucosa leaks blood, protein and pus', 'red'), ('4  Altered motility', 'Rapid transit: no time to absorb water', 'green'))):
        x = 16 + (k % 2) * (w + 14); y = 70 + (k // 2) * 216; q = random.Random(k + 2); g.t(x, y - 9, t, 15.5, True, C[c][0]); g.clip(f'di{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#di{k})"'); g.rect(x, y, w, h, '#eef6fb' if k < 2 else '#fdf7ec', r=0); g.rect(x, y + 112, w, 30, '#f3d3ae', r=0)
        for i in range(12):
            a = x + 4 + i * 23
            if k == 2 and i in (4, 5, 6): continue
            g.organ(f'M{a} {y + 116}V{y + 80}q0 -6 6 -6h9q6 0 6 6V{y + 116}Z', '#eaa79b', 'volxs', .9); g.ell(a + 10.5, y + 102, 5.5, 6.5, 'url(#nucg)'); [g.path(f'M{a + 4 + j * 4} {y + 74}v-6', st='#a8645b', w=1.2) for j in range(4)]
        if k == 0: [g.raw(f'<path d="{ring(x + 24 + i * 29, y + 24 + (i % 3) * 13, 7.5, 7.5, 6, .05, i)}" fill="#7a4fa3" stroke="#4a2c6a"/>') for i in range(9)]; [g.arrow(x + a, y + 98, x + a, y + 60, '#2b7bbf', 3.2, 10) for a in (50, 119, 188, 250)]
        if k == 1:
            for a in (36, 98, 168, 234): g.ell(x + a, y + 22, 13, 5.5, '#4f9a61', '#22552f', 1, rot=20); g.circle(x + a + 12, y + 46, 3.4, '#d99a1c', '#7d560c', .6); g.circle(x + a - 8, y + 50, 3.4, '#d99a1c', '#7d560c', .6)
            [g.arrow(x + a, y + 98, x + a, y + 60, '#2b7bbf', 3.2, 10) for a in (27, 96, 142, 211)]; [g.t(x + a, y + 66, 'Cl⁻', 13.5, True, '#1d5f9e') for a in (36, 105, 151, 220)]
        if k == 2:
            g.path(f'M{x + 92} {y + 78}C{x + 110} {y + 124} {x + 156} {y + 124} {x + 170} {y + 78}', st='#a3242b', w=3); [g.rbc(x + 131 + q.uniform(-36, 36), y + q.uniform(30, 108), 6.5, q.uniform(-50, 50)) for _ in range(13)]; neut(g, x + 86, y + 42, 12); neut(g, x + 182, y + 48, 12, rot=40); neut(g, x + 132, y + 22, 12, rot=80); [g.ell(x + a, y + b, 10, 4.5, '#4f9a61', '#22552f', 1, rot=r) for a, b, r in ((40, 30, 20), (226, 26, -30), (246, 54, 10))]
        if k == 3:
            [g.arrow(x + 14, y + b, x + 262, y + b, '#2e7d4f', 5, 16) for b in (24, 54)]; [g.circle(x + 50 + i * 42, y + 39, 5.5, '#a7793f', '#64451f', .8) for i in range(5)]
        g.end(); frame(g, x, y, w, h); g.para(x, y + h + 6, s, w, 13.5, False, '#334155')
    g.y = 70 + 216 + h + 44; return g.save('sata6-diarrhea', 'Blue arrows = water that enters the lumen. More than one mechanism can act at once.')
def polyp():
    g = Real('From normal mucosa to colorectal cancer'); x, y, w, h = 16, 50, 568, 216; g.clip('po', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group('clip-path="url(#po)"'); g.rect(x, y, w, h, '#fdf6f2', r=0); top = y + 128
    g.organ(f'M-10 {top + 46}H620V{top + 76}H-10Z', '#b9534a', 'vol', 1); g.organ(f'M-10 {top + 20}H620V{top + 48}H-10Z', '#f3d3ae', 'smooth', .8); g.tube(f'M-10 {top + 36}C150 {top + 30} 300 {top + 42} 620 {top + 34}', 7, VEIN, hl=False); g.organ(f'M-10 {top}H620V{top + 22}H-10Z', '#e39a8a', 'vols', 1)
    g.organ(ring(230, top - 4, 21, 15, 12, .05, 2), '#d9776a', 'vols', 1.1)
    g.organ(f'M358 {top + 8}C362 {top - 20} 358 {top - 34} 354 {top - 44}H384C380 {top - 30} 378 {top - 18} 384 {top + 8}Z', '#d98476', 'vols', 1); g.organ(ring(369, top - 62, 40, 32, 14, .09, 4), '#c05347', 'vols', 1.2)
    g.organ(smooth([(456, top + 4), (466, top - 40), (490, top - 62), (508, top - 40), (524, top - 64), (556, top - 46), (568, top + 4), (558, top + 40), (540, top + 66), (518, top + 46), (500, top + 72), (478, top + 40)], True), '#7d2030', 'vol', 1.4); g.organ(ring(512, top - 30, 17, 11, 9, .2, 3), '#3e0f18', 'volxs', 1)
    for a, b in ((506, 36), (530, 34), (556, 36)): g.circle(a + 12, top + b, 3.6, '#7d2030', '#fff', .6)
    for a in range(8): g.ell(30 + a * 15, top + 9, 3, 7, '#c46e62')
    g.end(); frame(g, x, y, w, h)
    ys = [g.para(m, g_y, b, 132, 13.5, False, '#334155', 'middle') for m, a, b, c in ((84, 'Normal mucosa', 'Cells divide in the crypts', 'green'), (230, 'Small adenoma', 'Loss of the APC gene', 'amber'), (369, 'Large adenoma', 'KRAS and other mutations, dysplasia', 'amber'), (512, 'Adenocarcinoma', 'p53 lost: invades the wall and the veins', 'red')) for g_y in [g.para(m, y + h + 8, a, 136, 14.5, True, C[c][0], 'middle')]]
    g.y = max(ys); return g.save('sata6-polyp', 'The sequence usually takes 10 years or more. Removal of an adenoma interrupts it.')
def _bil(g, stones=()):
    g.organ(smooth([(40, 96), (90, 60), (180, 58), (262, 80), (272, 96), (214, 122), (150, 146), (80, 144), (44, 126)], True), '#96452f', 'vol', 1.3)
    g.organ(smooth([(90, 138), (108, 122), (136, 138), (146, 172), (128, 192), (102, 182), (90, 160)], True), '#7f9a4a', 'vols', 1.2); g.tube('M150 128C158 150 166 160 168 178C170 214 160 244 138 262M140 150C148 160 156 164 167 168', 12, '#8fae52'); g.tube('M176 112C168 118 160 122 152 130', 9, '#8fae52')
    g.organ(smooth([(140, 226), (200, 206), (262, 196), (322, 178), (330, 200), (276, 226), (214, 244), (160, 262)], True), '#e2b06f', 'vol', 1.2); g.tube('M314 192C260 212 200 232 140 262', 7, '#f1dca4', hl=False); g.path('M96 196C60 200 56 262 70 300C84 326 128 326 154 316', st='#8a4238', w=40); g.tube('M96 196C60 200 56 262 70 300C84 326 128 326 154 316', 37, '#e39a8a', cap='butt')
    g.tube('M168 196C166 226 158 246 134 264', 12, '#8fae52'); g.tube('M196 234C170 244 156 252 134 266', 7, '#f1dca4', hl=False)
    for x, y, r in stones: g.organ(ring(x, y, r, r * .92, 8, .1, int(x)), '#e6cf6a', 'volxs', 1, ec='#6b5512')
def gall():
    g = Real('Where a gallstone stops decides what happens'); _bil(g, ((110, 168, 7), (122, 176, 7), (112, 181, 5), (151, 160, 7), (167, 206, 7), (139, 261, 7)))
    for x, y, n, c in ((88, 152, 1, 'green'), (160, 142, 2, 'amber'), (188, 200, 3, 'red'), (122, 240, 4, 'purple')): g.num(x, y, n, c)
    side(g, 350, 46, (('In the gallbladder', 'Usually no symptoms.', 'green'), ('In the cystic duct', 'Brief: biliary colic. Persistent: acute cholecystitis.', 'amber'), ('In the common bile duct', 'Obstructive jaundice; with infection, cholangitis.', 'red'), ('At the ampulla', 'Blocks the pancreatic duct as well: acute pancreatitis.', 'purple')), 236, 10); g.y = 338
    return g.save('sata6-gall', 'Jaundice is not typical of cholecystitis. It means that bile cannot leave the liver.')
def jaund():
    g = Real('Three sites, three types of jaundice'); w, h, y = 178, 168, 70
    for k, (t, c) in enumerate((('Prehepatic', 'red'), ('Intrahepatic', 'amber'), ('Posthepatic', 'green'))):
        x = 16 + k * (w + 17); m = x + w / 2; g.t(m, 60, t, 15.5, True, C[c][0], 'middle'); g.clip(f'ja{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.rect(x, y, w, h, '#fdf8ee', r=0); g.group(f'clip-path="url(#ja{k})"')
        if k == 0:
            g.tube(f'M{x - 20} {y + 84}C{x + 50} {y + 70} {x + 120} {y + 98} {x + w + 20} {y + 84}', 84, '#d9786a', cap='butt'); g.path(f'M{x - 20} {y + 84}C{x + 50} {y + 70} {x + 120} {y + 98} {x + w + 20} {y + 84}', st='#f7ddd4', w=64)
            [g.rbc(x + a, y + b, 12, r) for a, b, r in ((20, 66, 10), (42, 100, -20), (66, 68, 30), (34, 82, 0))]
            for a, b in ((100, 84), (134, 96)): [g.raw(f'<path d="M{x + a} {y + b}l{13 * math.cos(r):.1f} {9 * math.sin(r):.1f}a13 9 0 0 1 {13 * math.cos(r + 1.2) - 13 * math.cos(r):.1f} {9 * math.sin(r + 1.2) - 9 * math.sin(r):.1f}Z" fill="#bb2a27" stroke="#7d1717" transform="translate({5 * math.cos(r + .6):.1f} {4 * math.sin(r + .6):.1f})"/>') for r in (0, 1.57, 3.14, 4.71)]
            [g.circle(x + a, y + b, 4.2, '#e6b422', '#7d5d0c', .8) for a, b in ((118, 68), (150, 76), (160, 98), (116, 108), (146, 112), (166, 84), (84, 104))]
        else:
            g.raw(f'<g transform="translate({x - 8} {y - 2}) scale(.68)">') if k == 1 else g.raw(f'<g transform="translate({x - 22} {y - 46}) scale(.78)">')
            if k == 1:
                d = smooth([(26, 110), (60, 54), (150, 40), (248, 62), (264, 88), (214, 138), (160, 176), (90, 206), (36, 176)], True); g.organ(d, '#b06a3c', 'vol', 1.6); q = random.Random(4); g.clip('jl', d); g.group('clip-path="url(#jl)"')
                for _ in range(26): a, b = q.uniform(40, 245), q.uniform(56, 190); g.ell(a, b, q.uniform(7, 15), q.uniform(6, 11), '#7d2f22', op=.55, f='soft2')
                for _ in range(60): g.circle(q.uniform(30, 256), q.uniform(50, 200), 4.2, '#e6b422', '#7d5d0c', .8)
                g.end()
            else: _bil(g, ((167, 214, 9),))
            g.end()
        g.end(); frame(g, x, y, w, h)
    ys = [g.para(16 + k * 195, zz, b, 176, 13.5, False, '#334155') for k, (a, b, c) in enumerate((('Too much bilirubin is made', 'Hemolysis. Unconjugated rises. Stool and urine keep their colour or are darker.', 'red'), ('The hepatocytes are damaged', 'Hepatitis, cirrhosis. Often both forms rise. Dark urine.', 'amber'), ('Bile cannot flow out', 'Stone, tumour. Conjugated rises. Dark urine, pale stool, pruritus.', 'green'))) for zz in [g.para(16 + k * 195, y + h + 8, a, 176, 14.5, True, C[c][0])]]
    g.y = max(ys); return g.save('sata6-jaund', 'Before the liver, in the liver, after the liver. Yellow dots = bilirubin.')
def pancr():
    g = Real('Acute and chronic pancreatitis'); w, h, y = 277, 176, 70
    for k, (t, c) in enumerate((('Acute: autodigestion', 'red'), ('Chronic: fibrosis', 'grey'))):
        x = 16 + k * (w + 14); g.t(x, 60, t, 15.5, True, C[c][0]); g.clip(f'pa{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.rect(x, y, w, h, '#fdf3ec', r=0); g.group(f'clip-path="url(#pa{k})"'); P = lambda pts, cl=False: smooth([(x + a, y + b) for a, b in pts], cl); q = random.Random(k + 3)
        if not k:
            d = P([(40, 92), (62, 64), (104, 70), (150, 56), (206, 40), (252, 36), (262, 60), (226, 88), (164, 108), (112, 126), (70, 142), (42, 124)], True); g.path(d, '#e0533f', op=.5, f='soft'); g.organ(d, '#e09a62', 'vol', 1.3); g.clip('pc0', d); g.group('clip-path="url(#pc0)"')
            for _ in range(15): a, b = q.uniform(44, 250), q.uniform(44, 134); g.ell(x + a, y + b, q.uniform(8, 18), q.uniform(6, 12), '#96201f', op=.7, f='soft2')
            g.end(); g.tube(P([(244, 50), (190, 72), (120, 98), (48, 112)]), 7, '#f1dca4', hl=False); [g.raw(f'<path d="{ring(x + a, y + b, 5, 5, 5, .25, a)}" fill="#3b6ea5" stroke="#1d3f66"/>') for a, b in ((84, 82), (124, 116), (160, 80), (196, 92), (214, 56), (66, 126), (132, 78))]; g.num(x + 232, y + 108, 1, 'red'); g.num(x + 106, y + 48, 2, 'blue')
        else:
            d = P([(44, 102), (64, 78), (104, 84), (150, 72), (206, 58), (246, 54), (252, 68), (222, 86), (164, 102), (112, 116), (72, 130), (48, 120)], True); g.organ(d, '#cdb08c', 'vol', 1.3); g.clip('pc1', d); g.group('clip-path="url(#pc1)"')
            for i in range(20): a = 40 + i * 11; g.path(f'M{x + a} {y + 50}q8 30 -6 84', st='#efe4d2', w=2.6, op=.8)
            g.end(); g.tube(P([(240, 62), (190, 78), (120, 98), (50, 112)]), 7, '#f1dca4', hl=False)
            for a, b, r in ((204, 74, 9), (164, 86, 12), (122, 98, 9), (86, 106, 12)): g.organ(ring(x + a, y + b, r, r * .7, 10, .06, a), '#f1dca4', 'volxs', .9, ec='#8a6b2e')
            for a, b in ((166, 86), (88, 106), (140, 82), (110, 110), (222, 66), (190, 92), (66, 104), (206, 73)): g.organ(ring(x + a, y + b, 4.2, 3.8, 6, .2, a), '#ffffff', 'volxs', .9, ec='#475569')
            g.num(x + 184, y + 50, 3, 'amber'); g.num(x + 118, y + 138, 4, 'grey')
        g.end(); frame(g, x, y, w, h)
    g.key(y + h + 14, [('Edema and hemorrhage', 'Severe epigastric pain that radiates to the back', 'red'), ('Active enzymes', 'Trypsin and lipase digest the gland', 'blue'), ('Dilated, irregular duct', 'Strictures, protein plugs and stones', 'amber'), ('Scar and calcification', 'Lost acini: steatorrhea. Lost islets: diabetes', 'grey')], 2)
    return g.save('sata6-pancr', 'Acute = the enzymes are active in the wrong place. Chronic = the enzymes are no longer made.')
def reused():
    reuse('il-quadrants', 'sata6-quad', [('consider a cardiac cause. Auscultate before palpating.', 'consider a cardiac cause.')])
    reuse('real-barrett', 'sata6-barrett', [('Metaplasia protects against acid but is premalignant: surveillance endoscopy', 'Metaplasia: squamous cells are replaced by columnar cells that resist acid.'), ('with biopsy looks for dysplasia.', 'The new lining can become dysplastic and then malignant.')])
    reuse('real-diverticula', 'sata6-divert', [('Diverticulosis: high fibre. Acute diverticulitis: rest the bowel first, then return to', 'Diverticulosis = pouches are present, usually without symptoms.'), ('fibre after recovery.', 'Diverticulitis = one of them is inflamed.')])
    reuse('real-ileus', 'sata6-ileus', [('No flatus, a distended abdomen and quiet bowel sounds in a client with', 'In both conditions, stool and flatus stop. Ask whether the lumen is blocked'), ('pancreatitis point to paralytic ileus.', 'or the muscle does not work.')])
def flows():
    flow('sata6-dysph', 'Dysphagia: where is the problem?', [('Which step fails?', 'Starting the swallow, or moving the food down', 'purple'), [('OROPHARYNGEAL', 'Cannot start to swallow: coughing, choking, nasal regurgitation', 'red'), ('ESOPHAGEAL', 'Food sticks behind the sternum, seconds after swallowing', 'blue')], [('Nerve or muscle', 'Stroke, Parkinson disease, ALS, myasthenia gravis', 'red'), ('Obstruction or abnormal motility', 'Solids only: stricture, ring, cancer. Solids and liquids: achalasia, spasm, systemic sclerosis', 'blue')]], 'Solids first, then liquids = the lumen becomes narrower. Both from the start = the muscle does not work.')
    flow('sata6-gastr', 'Two patterns of gastritis', [[('ACUTE (erosive)', 'NSAIDs, alcohol, severe physiological stress', 'red'), ('CHRONIC', 'H. pylori, or antibodies to parietal cells', 'purple')], [('The mucosal barrier breaks', 'Fewer prostaglandins, less mucus and bicarbonate, less blood flow', 'red'), ('Lymphocytes infiltrate', 'Glands are lost over years (atrophy)', 'purple')], [('Erosions that bleed', 'Dyspepsia, hematemesis, melena', 'red'), ('Atrophy and metaplasia', 'Vitamin B₁₂ deficiency, gastric cancer', 'purple')]], 'Acute gastritis bleeds. Chronic gastritis loses function.')
    flow('sata6-hp', 'Helicobacter pylori: the site decides the ulcer', [('H. pylori in the mucus layer', 'Urease makes ammonia, which neutralizes the acid around the organism', 'purple'), [('ANTRUM infected', 'More gastrin, MORE acid', 'red'), ('BODY infected', 'Atrophy, LESS acid, weak mucosa', 'blue')], [('Duodenal ulcer', 'Acid overloads the duodenum', 'red'), ('Gastric ulcer, gastric cancer', 'The defence is lost', 'blue')]], 'Duodenal ulcer: too much attack. Gastric ulcer: too little defence.')
    flow('sata6-dump', 'Dumping syndrome: early and late', [('The stomach empties too quickly', 'After gastric resection or bypass; worse with sugar', 'purple'), [('EARLY: within about 30 minutes', 'Hyperosmolar chyme draws water into the bowel', 'blue'), ('LATE: 1 to 3 hours', 'Rapid glucose absorption triggers excess insulin', 'amber')], [('Distended bowel, low plasma volume', 'Cramps, diarrhea, tachycardia, dizziness', 'blue'), ('Hypoglycemia', 'Diaphoresis, tremor, confusion, hunger', 'amber')]], 'Early = water shifts. Late = glucose falls.')
    flow('sata6-ibs', 'Irritable bowel syndrome: a disorder of gut-brain interaction', [('Triggers', 'Previous enteric infection, food, stress, hormonal changes', 'purple'), [('Visceral hypersensitivity', 'Normal gas and stretch are felt as pain', 'red'), ('Altered motility', 'Fast: diarrhea. Slow: constipation', 'blue')], ('Pain related to defecation + a change in stool', 'The mucosa looks normal', 'green')], 'The function is disturbed, but the structure is intact. So no blood, no fever, no weight loss.')
    flow('sata6-chole', 'Acute cholecystitis', [('A stone stays in the cystic duct', 'Bile cannot leave the gallbladder', 'green'), ('The gallbladder distends', 'Trapped bile irritates the mucosa; inflammatory mediators are released', 'amber'), ('Edema and ischemia of the wall', 'Bacteria may multiply', 'red'), [('Persistent RUQ pain', 'More than 6 hours, Murphy sign', 'red'), ('Fever, leukocytosis', 'Nausea, vomiting', 'red')]], 'Without relief: gangrene, perforation, peritonitis.')
    flow('sata6-ascites', 'Pathogenesis of ascites', [[('Portal hypertension', 'High hydrostatic pressure pushes fluid out', 'red'), ('Hypoalbuminemia', 'Low oncotic pressure cannot hold fluid in', 'amber')], ('Fluid collects in the peritoneal cavity', 'The effective circulating volume falls', 'blue'), ('The kidneys retain sodium and water', 'Renin, angiotensin and aldosterone rise', 'purple')], 'The retained fluid leaks again, so the ascites grows.')
    flow('sata6-ammonia', 'From the bowel to the brain: ammonia', [('Bacteria digest protein or blood in the bowel', 'Ammonia is absorbed into the portal blood', 'amber'), ('The cirrhotic liver does not make enough urea', 'Blood also bypasses the liver through collaterals', 'red'), ('Ammonia reaches the brain', 'Astrocytes change it into glutamine and swell', 'purple'), ('Asterixis, confusion, coma', 'Hepatic encephalopathy', 'red')], 'Gastrointestinal bleeding, infection, hypokalemia, constipation and sedatives can precipitate an episode.')
    flow('sata6-crcliver', 'Why colorectal cancer spreads to the liver first', [('Primary tumour in the colon', 'Cells enter the mesenteric veins', 'amber'), ('Portal vein', 'Drains the bowel directly to the liver', 'blue'), ('Hepatic sinusoids', 'The first capillary bed: tumour cells lodge and grow', 'red')], 'Venous blood from the colon passes through the liver before it reaches the heart.')
def main():
    reused()
    for f in (wall, ibd, diarrhea, polyp, gall, jaund, pancr, flows): f()
if __name__ == '__main__': main()
