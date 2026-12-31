"""NURS 1017 Units 1 to 5, stand-alone questions: one memory aid each. python3 sa1017_1to5.py [--apply]"""
from sakit import *
U = lambda u, n: f'standalone_17830{u}00000{n:02d}'
RD, RC = '#8f2219', '#d9574a'
KID = 'M8,-62 C44,-66 56,-30 52,0 C48,38 22,64 -6,60 C-28,56 -26,34 -18,20 C-12,8 -12,-8 -20,-20 C-32,-40 -18,-60 8,-62 Z'
def place(g, d, x, y, k, f, s, w=3, rot=0): g.o.append(f'<path transform="translate({x},{y}) rotate({rot}) scale({k})" d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"/>')
# ===================================================================== drawings
def liver():
    g = Svg('Alcohol and the liver: fat can leave, scar stays'); y = g.y; w = 180; L = 'M-70,-14 C-58,-42 12,-46 72,-28 C66,0 36,6 10,16 C-12,38 -58,40 -70,16 Z'; r = random.Random(4)
    for i, (t, s, c, f, a, b) in enumerate((('Steatosis', 'fat', 'green', '#ecc969', 'Smooth, enlarged liver. ALT and AST mildly elevated.', 'REVERSIBLE if alcohol stops'), ('Hepatitis', 'inflammation', 'amber', '#cf7352', 'Tender liver, fever, jaundice. AST usually higher than ALT.', 'MAY still recover'), ('Cirrhosis', 'scar', 'red', '#a97a4b', 'Firm, nodular liver, later small. Portal hypertension.', 'Usually PERMANENT'))):
        x = 16 + i * (w + 14); yy = panel(g, x, y, w, 258, t, c, s); cx, cy = x + w / 2, yy + 58; place(g, L, cx, cy, 1 if i < 2 else .82, f, '#5c2618', 2.6)
        if i == 0:
            for px, py in ((-50, -8), (-34, 12), (-26, -20), (-8, 2), (6, -26), (20, -8), (44, -20), (-52, 16), (-12, -30), (30, -30)): g.circle(cx + px, cy + py, 6, '#fff6d6', '#b98a1e', 1.2)
        elif i == 1:
            for px, py in ((-46, 0), (-22, 12), (-14, -16), (10, -10), (34, -20), (-36, -18), (22, 0)): g.circle(cx + px, cy + py, 4, '#7d1f1a')
        else:
            for px, py, rr in ((-42, 0, 9), (-26, 14, 8), (-24, -16, 9), (-6, 0, 9), (8, -20, 9), (22, -6, 8), (40, -18, 8), (-44, 16, 6)): g.circle(cx + px, cy + py, rr, '#c99c68', '#5c2618', 1.6)
        q = g.para(cx, yy + 112, a, w - 14, 14, False, INK, 'middle'); g.para(cx, q + 6, b, w - 12, 14, True, C[c][0], 'middle')
    g.y = y + 258; return g.save('sa-liver', 'Fatty change is a reversible cell injury. The fibrosis of cirrhosis is what usually remains.')
def seesaw():
    g = Svg('Shock is a seesaw: perfusion falls, lactate rises'); y = g.y
    for x, yy, h, c, it in ((16, y + 30, 'DOWN: oxygen delivery', 'blue', ('MAP 82 → 55 mm Hg', 'Urine output 45 → 12 mL/h', 'pH 7.36 → 7.21', 'Bicarbonate 21 → 13 mmol/L')), (322, y, 'UP: anaerobic metabolism', 'red', ('Lactate 2.4 → 6.2 mmol/L', 'Heart rate 98 → 132 beats/min', 'Respiratory rate 20 → 30', 'Potassium 4.2 → 5.4 mmol/L'))):
        q = panel(g, x, yy, 262, 138, h, c)
        for i, t in enumerate(it): g.arrow(x + 16, q + 13 + i * 26, x + 16, q + 25 + i * 26, C[c][0], 2.4, 7) if c == 'blue' else g.arrow(x + 16, q + 25 + i * 26, x + 16, q + 13 + i * 26, C[c][0], 2.4, 7); g.t(x + 32, q + 24 + i * 26, t, 14.5)
    g.line(f'M30,{y + 198} L570,{y + 150}', '#475467', 9); g.o.append(f'<path d="M300,{y + 178} L336,{y + 236} H264 Z" fill="#98a2b3" stroke="#475467" stroke-width="2.5"/>'); g.y = y + 238
    return g.save('sa-seesaw', 'Low MAP starves the cells of oxygen. Cells without oxygen make lactic acid. Effective resuscitation tips the seesaw back: lactate falls.')
def metaplasia():
    g = Svg('Metaplasia: Smoke to Squamous, aCid to Columnar'); y = g.y; r = random.Random(1)
    def columnar(x, y0, n=5, cilia=False, goblet=()):
        for i in range(n):
            X = x + i * 21; g.rect(X, y0 - 62, 20, 62, '#d5e8f5' if i not in goblet else '#e9f3df', EDGE, 4, 1.6); g.circle(X + 10, y0 - 13, 5, NUC)
            if cilia: g.line(''.join(f'M{X + 4 + k * 6},{y0 - 63} v-9 ' for k in range(3)), '#4d7f9e', 1.5)
            if i in goblet: g.o.append(f'<ellipse cx="{X + 10}" cy="{y0 - 42}" rx="7.5" ry="15" fill="#fff" stroke="#6a9a4a" stroke-width="1.5"/>')
        g.line(f'M{x - 4},{y0 + 3} H{x + n * 21 + 3}', '#8a7a5c', 4)
    def squamous(x, y0, w=106):
        for k in range(4):
            for i in range(3 + k % 2): cell(g, x + 24 + i * 29 - (k % 2) * 14.5, y0 - 9 - k * 15, 13.5, 7, 3)
        g.line(f'M{x - 4},{y0 + 3} H{x + w + 3}', '#8a7a5c', 4)
    for i, (t, s, c, a, b, e) in enumerate((('BRONCHUS', 'Smoke → Squamous', 'grey', 'Ciliated columnar', 'Squamous', 'Risk later: squamous cell carcinoma'), ('ESOPHAGUS (Barrett)', 'aCid → Columnar', 'red', 'Squamous', 'Columnar + goblet cells', 'Risk later: adenocarcinoma (adeno = gland)'))):
        x = 16 + i * 290; q = panel(g, x, y, 278, 212, t, c, s); b0 = q + 92
        (columnar(x + 14, b0, cilia=True) if i == 0 else squamous(x + 14, b0)); g.arrow(x + 127, b0 - 30, x + 151, b0 - 30); (squamous(x + 158, b0) if i == 0 else columnar(x + 158, b0, goblet=(1, 3)))
        g.para(x + 66, b0 + 6, a, 128, 13.5, True, INK, 'middle'); g.para(x + 211, b0 + 6, b, 130, 13.5, True, INK, 'middle'); g.t(x + 139, y + 202, e, 13, False, C['red'][0], 'middle')
    g.y = y + 212; return g.save('sa-metaplasia', 'Both are one MATURE cell type replacing another. Early, removing the irritant may allow it to reverse.')
def prostate():
    g = Svg('BPH squeezes the urethra; cancer usually starts at the edge'); y = g.y; w = 180
    for i, (t, c, a, b) in enumerate((('Normal', 'grey', 'Urethra open', 'Transition zone is small'), ('BPH', 'blue', 'Hyperplasia: MORE cells around the urethra', 'Hesitancy, weak stream, residual urine EARLY'), ('Cancer', 'red', 'Usually the peripheral zone, near the rectum', 'Often NO urinary symptoms early'))):
        x = 16 + i * (w + 14); q = panel(g, x, y, w, 238, t, c); cx, cy = x + w / 2, q + 62
        g.o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{66 if i != 1 else 74}" ry="{46 if i != 1 else 52}" fill="#f6dcc8" stroke="{EDGE}" stroke-width="2.6"/>')
        rx, ry = (24, 18) if i != 1 else (56, 40); g.o.append(f'<ellipse cx="{cx}" cy="{cy - (8 if i != 1 else 4)}" rx="{rx}" ry="{ry}" fill="#e9b08e" stroke="{EDGE}" stroke-width="2"/>')
        if i == 1:
            for px, py in ((-36, -8), (-26, 10), (-20, -20), (24, -20), (36, -6), (28, 12), (-10, 22), (12, 24), (-42, 4), (42, 6)): g.circle(cx + px, cy - 4 + py, 6.5, '#f3cdb3', EDGE, 1.3); g.circle(cx + px, cy - 4 + py, 2.2, NUC)
            g.o.append(f'<ellipse cx="{cx}" cy="{cy - 4}" rx="2.6" ry="13" fill="#fff6c9" stroke="#8a6a16" stroke-width="2"/>')
        else: g.circle(cx, cy - 8, 8.5, '#fff6c9', '#8a6a16', 2)
        if i == 2: g.o.append(f'<path d="M{cx + 14},{cy + 24} l9,-9 l7,5 l10,-7 l5,9 l9,3 l-9,8 l-7,8 l-10,-3 l-10,4 Z" fill="#a32020" stroke="#5c0f0f" stroke-width="1.8"/>')
        qq = g.para(cx, q + 122, a, w - 14, 14, True, INK, 'middle'); g.para(cx, qq + 5, b, w - 14, 14, False, C[c][0], 'middle')
    g.y = y + 238; return g.save('sa-prostate', 'Yellow = urethra; darker area = transition zone. BPH: “Benign, Presses on the Pipe, Hyperplasia”.')
def lvh():
    g = Svg('Heart muscle cells cannot multiply, so they enlarge'); y = g.y
    for i, (t, s, c, ro, ri, a) in enumerate((('Normal left ventricle', 'normal afterload', 'grey', 50, 28, '3 cells'), ('Concentric hypertrophy', 'years of high afterload', 'red', 60, 15, 'STILL 3 cells, more sarcomeres in each'))):
        x = 16 + i * 290; q = panel(g, x, y, 278, 256, t, c, s); cx, cy = x + 82, q + 72; g.circle(cx, cy, ro, '#c96a5e', RD, 3); g.circle(cx, cy, ri, '#7d1f1a', RD, 2)
        g.t(x + 208, q + 56, 'Wall: ' + ('thick' if i else 'normal'), 14.5, True, INK, 'middle'); g.t(x + 208, q + 78, 'Chamber: ' + ('smaller' if i else 'normal'), 14.5, True, INK, 'middle')
        h = 34 if i else 16
        for k in range(3):
            X = x + 28 + k * 76; g.rect(X, q + 160 - h / 2, 72, h, '#e59a90', RD, 5, 1.8); g.line(''.join(f'M{X + 8 + j * 8},{q + 162 - h / 2} v{h - 4} ' for j in range(8)), '#c96a5e', 1.4); g.o.append(f'<ellipse cx="{X + 36}" cy="{q + 160}" rx="9" ry="5" fill="{NUC}"/>')
        g.t(x + 139, q + 199, a, 14, bool(i), C[c][0], 'middle')
    g.y = y + 256; return g.save('sa-lvh', 'Cells that cannot divide (heart, skeletal muscle, neurons) have only one way to grow: hyperTROPHY, never hyperPLASIA.')
def cin():
    g = Svg('Dysplasia: disorder ABOVE the basement membrane'); y = g.y; w = 180
    for i, (t, c, a, b) in enumerate((('Normal', 'green', 'Ordered layers, small nuclei', 'Membrane intact'), ('High-grade dysplasia', 'amber', 'Large dark nuclei, disorder, mitoses in the upper layers', 'Membrane INTACT: pre-invasive'), ('Invasive cancer', 'red', 'The same abnormal cells', 'Membrane BROKEN: invasive'))):
        r = random.Random(7 + i); x = 16 + i * (w + 14); q = panel(g, x, y, w, 266, t, c); base = q + 112; g.rect(x + 8, base, w - 16, 36, '#fbe9e4', None, 0)
        for row in range(5):
            for k in range(7):
                X = x + 22 + k * 22.6; Y = base - 12 - row * 20
                if i == 0: cell(g, X, Y, 10 + min(row, 2) * .4, 9.5 - row * 1.5, 3.4 - row * .4)
                elif row < 4: s = r.uniform(.8, 1.12); cell(g, X + r.uniform(-3, 3), Y + r.uniform(-3, 3), 10.5 * s, 10 * s, r.uniform(4.6, 7), '#43256e', '#f3bfb0')
                else: cell(g, X, Y + 3, 10.6, 4.5, 2)
        if i < 2: g.line(f'M{x + 8},{base + 1} H{x + w - 8}', '#0b2f57', 5)
        else:
            g.line(f'M{x + 8},{base + 1} H{x + 60} M{x + 122},{base + 1} H{x + w - 8}', '#0b2f57', 5)
            for px, py in ((74, 2), (92, 10), (108, 0), (84, 24), (104, 22)): cell(g, x + px, base + py, 9.5, 9, 6, '#43256e', '#f3bfb0')
        qq = g.para(x + w / 2, base + 40, a, w - 12, 13.5, False, INK, 'middle'); g.para(x + w / 2, qq + 4, b, w - 12, 14, True, C[c][0], 'middle')
    g.y = y + 266; return g.save('sa-cin', 'Blue line = basement membrane. Four signs of dysplasia: Shape varies, Size varies, Staining is dark, Stacking (polarity) is lost.')
def kidney():
    g = Svg('One kidney left: the nephrons grow, their number does not'); y = g.y
    for i, (t, s, c) in enumerate((('Before donation', 'two kidneys share the filtration', 'grey'), ('Six months later', 'one kidney carries the load', 'teal'))):
        x = 16 + i * 290; q = panel(g, x, y, 278, 236, t, c, s)
        for n, (cx, k, rot) in enumerate(((x + 76, .82, 0), (x + 202, .82, 0)) if i == 0 else ((x + 90, 1.08, 0),)):
            g.o.append(f'<g transform="translate({cx},{q + 82}) scale({-k if n == 0 else k},{k})">' + P(KID, '#b5564b', '#6f2a22', 3)); nr = 9 if i == 0 else 9.5
            for px, py in ((12, -42), (32, -22), (34, 4), (24, 28), (2, 42), (6, -14)): g.circle(px, py, nr if i == 0 else 11, '#e8a096', '#6f2a22', 1.6)
            g.o.append('</g>')
        if i: g.line(f'M{x + 206},{q + 38} q14,40 0,84', '#667085', 2.4, '6 5'); g.t(x + 212, q + 144, 'donated', 14, False, SUB, 'middle')
        g.t(x + 139, q + 166, 'Kidney length 11.2 cm' if i == 0 else 'Kidney length 12.9 cm', 14.5, True, INK, 'middle'); g.t(x + 139, q + 184 - 2, 'Creatinine 71 µmol/L' if i == 0 else 'Creatinine 141, then 88 µmol/L', 13.5, False, SUB, 'middle')
    g.y = y + 236; return g.save('sa-kidney', 'Same number of nephrons, each one larger = compensatory hyperTROPHY. Creatinine rises at first, then settles as filtration recovers.')
def grade():
    g = Svg('Well differentiated = well behaved. Anaplasia = anarchy.'); y = g.y; w = 133
    for i, (t, c, a, b) in enumerate((('Normal', 'green', 'Parent tissue', ''), ('Well diff.', 'blue', 'Resembles the parent', 'Low grade, slow'), ('Poorly diff.', 'amber', 'Little resemblance', 'High grade, fast'), ('Anaplastic', 'red', 'No resemblance', 'Aggressive, poor prognosis'))):
        r = random.Random(20 + i); x = 16 + i * (w + 12); q = panel(g, x, y, w, 232, t, c); g.rect(x + 6, q + 6, w - 12, 116, '#fdf4ef', None, 4)
        for row in range(4):
            for k in range(4):
                X, Y = x + 23 + k * 29, q + 22 + row * 28; v = (0, 1.4, 4, 5)[i]; s = (1, r.uniform(.94, 1.06), r.uniform(.75, 1.15), r.uniform(.6, 1.45))[i]
                if i == 3 and (row, k) in ((1, 1),): s = 1.9
                cell(g, X + r.uniform(-v, v), Y + r.uniform(-v, v), 12 * s * (1 if i < 2 else r.uniform(.8, 1.1)), 11.5 * s * (1 if i < 2 else r.uniform(.8, 1.1)), (4, 4.6, 6.6, 8.4)[i] * (s if i > 1 else 1), (NUC, NUC, '#55328a', '#33184f')[i])
        qq = g.para(x + w / 2, q + 128, a, w - 8, 13.5, True, INK, 'middle'); g.para(x + w / 2, qq + 3, b, w - 8, 13.5, False, C[c][0], 'middle') if b else 0
    g.y = y + 232; return g.save('sa-grade', '“Diff.” = differentiated. The LESS a tumour cell resembles its parent tissue, the MORE aggressively it behaves.')
def dissection():
    g = Svg('Aortic dissection: blood splits the wall'); y = g.y; x0, x1 = 16, 584; t = y + 8
    g.rect(x0, t, 568, 190, '#d9b48f', '#6f4a2a', 0, 2); g.rect(x0, t + 12, 568, 166, '#eeb4a6', None, 0); g.rect(x0, t + 44, 568, 102, '#c8363c', None, 0)
    g.line(f'M{x0},{t + 44} H{x1} M{x0},{t + 146} H190', '#fff3e0', 5)
    g.o.append(f'<path d="M232,{t + 176} H{x1} V{t + 116} C480,{t + 116} 330,{t + 96} 262,{t + 112} L224,{t + 146} C224,{t + 160} 226,{t + 170} 232,{t + 176} Z" fill="#7d1216"/>')
    g.line(f'M224,{t + 146} C250,{t + 108} 300,{t + 92} 420,{t + 108} C500,{t + 118} 540,{t + 116} {x1},{t + 116}', '#fff3e0', 5)
    g.arrow(40, t + 95, 170, t + 95, '#fff', 4, 13); g.arrow(180, t + 118, 236, t + 150, '#fff', 4, 13); g.arrow(330, t + 148, 440, t + 150, '#fff', 4, 13); g.t(104, t + 84, 'blood flow', 14, True, '#fff', 'middle'); g.t(388, t + 74, 'true lumen: narrowed', 14, True, '#fff', 'middle'); g.t(505, t + 155, 'FALSE lumen', 14.5, True, '#fff', 'middle')
    g.t(24, t + 33, 'media: weak in Marfan syndrome', 14, True, '#5c2618'); g.t(24, t + 136, 'intima', 13.5, True, '#fff'); yy = t + 204
    w = 181
    for i, (h, s) in enumerate((('Intima TEARS', 'Sudden, severe “tearing” chest or back pain'), ('Blood splits the media', 'The false lumen lengthens with every forceful beat'), ('Branches are blocked', 'Pulses and BP differ between the arms'))):
        X = 16 + i * (w + 12.5); g.rect(X, yy, w, 96, C['red'][1], C['red'][2]); badge(g, X + 18, yy + 19, i + 1, 'red'); q = g.para(X + 37, yy + 7, h, w - 40, 14, True, C['red'][0]); g.para(X + 12, max(q, yy + 36) + 2, s, w - 20, 13.5, False, INK)
    g.y = yy + 96; return g.save('sa-dissection', 'What drives the tear? The force of each beat: heart rate and blood pressure. Lower both, and compare BOTH arms.')
def ad():
    g = Svg('Autosomal dominant: one altered copy, one coin toss'); y = g.y + 48
    punnett(g, 24, y, ['A', 'a'], ['a', 'a'], [[('Aa', 'red'), ('aa', 'green')], [('Aa', 'red'), ('aa', 'green')]], 'Affected parent (Aa)', 'Unaffected parent (aa) at the side', 72)
    x = 236
    for i, (a, b, c) in enumerate((('One affected parent (Aa)', '50% for EACH child, son or daughter', 'red'), ('Both parents affected (Aa × Aa)', '75% (homozygous form is often severe)', 'amber'), ('Child who did not inherit A', 'Cannot pass it on', 'green'))): _h = 52; g.rect(x, y + 6 + i * 60, 348, _h, C[c][1], C[c][2]); g.t(x + 12, y + 27 + i * 60, a, 14.5, True, C[c][0]); g.t(x + 12, y + 47 + i * 60, b, 14.5)
    g.y = y + 188; return g.save('sa-dominant', 'The chance does not change after an affected child: every pregnancy is a new toss. A = altered FBN1 gene (Marfan syndrome).')
def pku():
    g = Svg('PKU: what piles UP and what runs OUT'); y = g.y; w = 158
    for x, h, s, c in ((16, 'Phenylalanine', 'from dietary protein', 'red'), (244, 'Tyrosine', 'runs OUT', 'grey'), (426, 'Melanin', 'runs OUT', 'grey')): _w = w if x < 400 else w; figkit._box(g, x, y + 28, _w, 62, h, s, c)
    g.arrow(178, y + 59, 241, y + 59, '#98a2b3', 3); g.line(f'M196,{y + 45} L222,{y + 73} M222,{y + 45} L196,{y + 73}', '#a32020', 6); g.t(209, y + 18, 'enzyme missing (PAH)', 13.5, True, '#a32020', 'middle'); g.arrow(404, y + 59, 423, y + 59, '#98a2b3', 3)
    g.arrow(95, y + 92, 95, y + 116, '#a32020', 3); g.arrow(414, y + 92, 414, y + 116, '#667085', 3)
    for x, h, c, it in ((16, 'Piles UP: toxic', 'red', ('Brain: developmental delay, seizures, microcephaly', 'Urine and sweat: musty odour', 'Blood: phenylalanine high')), (308, 'Runs OUT: pale', 'grey', ('Fair skin and hair, lighter than the family', 'Blue eyes'))):
        g.rect(x, y + 120, 276, 132, C[c][1], C[c][2]); g.t(x + 12, y + 142, h, 15.5, True, C[c][0]); q = y + 148
        for t in it: g.circle(x + 16, q + 11, 2.8, C[c][0]); q = g.para(x + 26, q, t, 240, 14.5) + 4
    g.y = y + 252; return g.save('sa-pku', 'Screening finds PKU before symptoms: the newborn looks healthy because the mother’s enzyme cleared phenylalanine before birth.')
def svc():
    g = Svg('Superior vena cava syndrome: a blocked drain backs up'); y = g.y; k = 1.12
    g.o.append(f'<svg x="16" y="{y}" width="230" height="308" viewBox="0 0 230 308"><rect width="230" height="308" fill="#f7f9fb"/>'); body(g, 115, 10, k, ['lungs', 'heart'])
    X = lambda v: 115 + v * k; Y = lambda v: 10 + v * k
    v = lambda d, w: (g.line(d, '#1d3f73', w + 3), g.line(d, '#5b86c4', w))
    v(f'M{X(-14)},{Y(80)} C{X(-13)},{Y(90)} {X(-16)},{Y(104)} {X(-9)},{Y(118)} M{X(14)},{Y(80)} C{X(13)},{Y(92)} {X(10)},{Y(106)} {X(-9)},{Y(118)} M{X(-74)},{Y(150)} C{X(-56)},{Y(116)} {X(-30)},{Y(112)} {X(-9)},{Y(118)} M{X(74)},{Y(150)} C{X(56)},{Y(116)} {X(20)},{Y(112)} {X(-9)},{Y(118)}', 7); v(f'M{X(-9)},{Y(118)} V{Y(158)}', 5)
    g.o.append(f'<path d="M{X(-34)},{Y(126)} l12,-7 l10,5 l9,6 l1,12 l-6,10 l-12,3 l-12,-5 l-5,-11 Z" fill="#8a6a3a" stroke="#4a3413" stroke-width="2.4"/>'); g.o.append('</svg>')
    pts = [(X(-24), Y(136)), (X(-50), Y(118)), (X(40), Y(56)), (X(0), Y(94))]
    for i, (h, s, c) in enumerate((('Tumour compresses the SVC', 'Thin wall, low pressure: it collapses easily', 'amber'), ('Venous return is blocked', 'Blood cannot drain from the head and arms', 'blue'), ('Pressure backs up', 'Facial and periorbital edema, distended neck and chest veins', 'purple'), ('Airway and brain swell', 'Stridor, dyspnea, headache, confusion', 'red'))):
        yy = y + i * 78; g.rect(290, yy, 294, 70, C[c][1], C[c][2]); badge(g, 311, yy + 21, i + 1, c); q = g.para(333, yy + 8, h, 246, 15, True, C[c][0]); g.para(333, q + 1, s, 246, 13.5, False, INK)
        a, b = pts[i]; badge(g, 16 + a, y + b, i + 1, c)
    g.y = y + 308; return g.save('sa-svc', 'Follow the backup from the block: chest, face and neck, then airway and brain. The legs are spared: they drain through the inferior vena cava.')
def nines():
    g = Svg('Rule of Nines (adult): think in nines'); y = g.y + 4; k = .6
    lab = lambda x, yy, t, on=False: (g.rect(x - 21, yy - 13, 42, 24, '#a32020' if on else '#fff', '#a32020' if on else '#667085', 6, 1.6), g.t(x, yy + 5, t, 14, True, '#fff' if on else INK, 'middle'))
    for cx, back in ((104, 0), (282, 1)):
        body(g, cx, y, k, [])
        if back: g.o.append(f'<g transform="translate({cx},{y}) scale({k})">' + P('M-24,40 H24 V66 C16,80 -16,80 -24,66 Z', SKIN, 'none', 0) + P('M0,-6 C26,-6 38,12 35,40 C34,54 28,62 20,62 C8,58 -8,58 -20,62 C-28,62 -34,54 -35,40 C-38,12 -26,-6 0,-6 Z', '#6b5a4e', O, 2.4) + '</g>')
        on = not back; lab(cx, y + 26, '4.5'); lab(cx - 53, y + 116, '4.5', on); lab(cx + 53, y + 116, '4.5', bool(back)); lab(cx, y + 118, '18', on); lab(cx - 23, y + 258, '9', on); lab(cx + 23, y + 258, '9')
        g.t(cx, y + 358, 'BACK' if back else 'FRONT', 14.5, True, SUB, 'middle')
    x = 372
    for i, (a, b) in enumerate((('Head and neck', '9'), ('Each arm', '9'), ('Front of trunk', '18'), ('Back of trunk', '18'), ('Each leg', '18'), ('Perineum', '1'))): g.rect(x, y + i * 29, 212, 27, '#f3f5f7' if i % 2 else '#fff', '#d0d5dd', 0, .8); g.t(x + 10, y + 19 + i * 29, a, 14.5); g.t(x + 200, y + 19 + i * 29, b + '%', 14.5, True, INK, 'end')
    q = y + 188; g.rect(x, q, 212, 140, C['red'][1], C['red'][2]); g.t(x + 10, q + 22, 'This client (red)', 14.5, True, C['red'][0])
    for i, (a, b) in enumerate((('Right arm, all of it', '9'), ('Front of trunk', '18'), ('FRONT of right leg', '9'))): g.t(x + 10, q + 46 + i * 22, a, 14.5); g.t(x + 200, q + 46 + i * 22, b, 14.5, True, INK, 'end')
    g.line(f'M{x + 10},{q + 100} H{x + 202}', '#a32020', 1.8); g.t(x + 10, q + 124, 'Total', 15.5, True, C['red'][0]); g.t(x + 200, q + 124, '36%', 15.5, True, C['red'][0], 'end')
    g.y = y + 366; return g.save('sa-nines', '“Front only” halves an arm to 4.5% and a leg to 9%. Superficial burns (erythema only) are not counted.')
def urine():
    g = Svg('Burn resuscitation: the urine output is the fuel gauge'); y = g.y + 6; X = lambda v: 40 + v * 5.2; g.t(16, y + 10, 'Urine output for a 70-kg adult (mL/h)', 14.5, True, SUB); y += 74
    for a, b, c, t, s in ((0, 35, 'red', 'TOO LITTLE', 'under 0.5 mL/kg/h'), (35, 70, 'green', 'ON TARGET', '0.5 to 1 mL/kg/h'), (70, 100, 'amber', 'TOO MUCH', 'over 1 mL/kg/h')): g.rect(X(a), y, X(b) - X(a), 46, C[c][0], '#fff', 0, 2); g.t(X((a + b) / 2), y + 20, t, 14.5, True, '#fff', 'middle'); g.t(X((a + b) / 2), y + 38, s, 13, False, '#fff', 'middle')
    for v in (0, 35, 70): g.t(X(v), y + 66, str(v), 14.5, True, INK, 'middle')
    for h, v in ((1, 15), (2, 28), (3, 45), (4, 55)): g.o.append(f'<path d="M{X(v)},{y - 2} l-9,-15 h18 Z" fill="{C["navy"][0]}"/>'); g.t(X(v), y - 23, f'{v}', 14.5, True, INK, 'middle'); g.t(X(v), y - 40, f'Hour {h}', 13.5, False, SUB, 'middle')
    for x, c, t in ((16, 'red', 'Kidneys underperfused: resuscitation is inadequate'), (208, 'green', 'Organs perfused: heart rate and lactate fall, MAP rises'), (400, 'amber', 'Excess fluid: edema and compartment syndrome')): g.rect(x, y + 80, 184, 62, C[c][1], C[c][2]); g.para(x + 92, y + 84, t, 170, 13.5, False, INK, 'middle')
    g.y = y + 142; return g.save('sa-urine', 'Many burn protocols aim for the lower part of the target (about 0.5 mL/kg/h, 30 to 50 mL/h in an adult) to avoid excess fluid.')
def cf():
    bodymap('sa-cf', 'Cystic fibrosis: CF = Chloride Fails', [('lungs', 'Lungs', 'Dehydrated, viscous mucus: plugging, bronchiectasis, Pseudomonas infection', 'blue'), ('pancreas', 'Pancreas', 'Ducts blocked, enzymes trapped: fat is not digested', 'amber')], [('skin', 'Sweat glands', 'Chloride is not reabsorbed: SALTY sweat, 60 mmol/L or higher', 'teal'), ('gut', 'Bowel', 'Steatorrhea, poor weight gain, vitamins A, D, E, K lost', 'green')], 'One defect, two rules: mucus is too THICK, sweat is too SALTY. Newborns may present with meconium ileus.')
# the samples approved by the user (31 Dec 2026)
def siadh():
    g = Svg('SIADH = Soaked Inside. DI = Dry Inside.'); top = g.y; NAC = '#7a3db8'
    def beaker(x, y, level, col, dots, label, sub, w=104, h=128):
        ly = y + h - level * h + 4; g.o.append(f'<path d="M{x+3},{ly} H{x+w-3} V{y+h-12} Q{x+w-3},{y+h-3} {x+w-14},{y+h-3} H{x+14} Q{x+3},{y+h-3} {x+3},{y+h-12} Z" fill="{col}"/>')
        g.line(f'M{x},{y} V{y+h-12} Q{x},{y+h} {x+12},{y+h} H{x+w-12} Q{x+w},{y+h} {x+w},{y+h-12} V{y}', '#344054', 2.6)
        for a, b in dots: g.circle(x + a * w, ly + b * (y + h - ly - 10) + 4, 5.5, NAC, '#fff', 1)
        g.t(x + w / 2, y + h + 21, label.split(': ')[0], 14.5, False, SUB, 'middle'); g.t(x + w / 2, y + h + 40, label.split(': ')[1], 14.5, True, INK, 'middle'); g.para(x + w / 2, y + h + 45, sub, w + 24, 14, False, INK, 'middle')
    few = [(.25, .3), (.7, .55), (.4, .8)]; many = [(.16, .14), (.4, .1), (.64, .16), (.86, .1), (.26, .38), (.52, .36), (.78, .4), (.14, .62), (.4, .64), (.66, .66), (.88, .64), (.28, .88), (.54, .9), (.8, .88)]
    for i, (nm, sub, c) in enumerate((('SIADH: too much ADH', 'Water is retained', 'blue'), ('DI: too little ADH, or no response', 'Water is lost', 'amber'))):
        x = 16 + i * 290; w = 278; s, l, b = C[c]; g.rect(x, top, w, 290, '#fff', b); g.rect(x, top, w, 50, s); g.t(x + w / 2, top + 21, nm, 15.5, True, '#fff', 'middle'); g.t(x + w / 2, top + 40, sub, 14, False, '#fff', 'middle'); y = top + 68
        if i == 0: beaker(x + 22, y, .86, '#f6b3aa', few, 'Blood: DILUTE', 'Na⁺ low, osmolality low'); beaker(x + 152, y, .24, '#c98a1b', many[:4] + many[7:11], 'Urine: CONCENTRATED', 'Scant, specific gravity high')
        else: beaker(x + 22, y, .42, '#d9675a', many, 'Blood: CONCENTRATED', 'Na⁺ high, osmolality high'); beaker(x + 152, y, .9, '#fbf0c4', few, 'Urine: DILUTE', 'Copious, specific gravity low')
    g.y = top + 290; return g.save('sa-siadh', 'Rule: blood and urine are OPPOSITES. If one is dilute, the other is concentrated. Water moves into brain cells when sodium is low: confusion, then seizures.')
def sickle():
    g = Svg('Sickle cell crisis in five words'); y = g.y; NAC = '#7a3db8'
    rows = [('TRIGGER', 'Dehydration, hypoxia, cold, infection or acidosis: HbS gives up its oxygen', 'navy'), ('CHAINS', 'Deoxygenated HbS polymerizes into long rigid chains', 'blue'), ('SICKLE', 'The chains distort the erythrocyte into a crescent', 'purple'), ('STICK', 'Rigid cells adhere to the endothelium and to each other: occlusion', 'amber'), ('STARVE', 'No perfusion downstream: ischemia, infarction, severe pain', 'red')]
    disc = lambda cx, cy, r=19: (g.circle(cx, cy, r, RC, RD, 2), g.circle(cx, cy, r * .45, '#eb8a7f'))
    def crescent(cx, cy, k=1, a=0): g.o.append(f'<path transform="translate({cx},{cy}) rotate({a}) scale({k})" d="M-24,8 Q0,-24 24,8 Q0,-6 -24,8 Z" fill="#c0392b" stroke="{RD}" stroke-width="2"/>')
    for i, (h, t, c) in enumerate(rows):
        s, l, b = C[c]; H = 74; g.rect(16, y, W - 32, H, l, b); g.rect(16, y, 40, H, s); g.t(36, y + 45, str(i + 1), 21, True, '#fff', 'middle'); g.para(70, y + 8, h, 120, 18, True, s); g.para(70, y + 31, t, 356, 14.5, False, INK); cx, cy = 510, y + 37
        if i == 0:
            disc(cx, cy)
            for dx, dy in ((34, -16), (44, 6), (32, 22)): g.t(cx + dx, cy + dy + 4, 'O₂', 13, True, C['blue'][0], 'middle')
        if i == 1:
            g.circle(cx, cy, 28, '#e98479', RD, 2)
            for k in (-12, -4, 4, 12):
                for j in range(-2, 3): g.circle(cx + j * 9, cy + k, 3.8, NAC)
        if i == 2: crescent(cx, cy + 4, 1.5, -12)
        if i >= 3:
            g.rect(440, cy - 24, 134, 48, '#fde9e6', '#b5564b', 4, 2.4)
            for a, b2, r in ((486, -10, 20), (494, 9, -30), (508, -8, 70), (512, 11, 5)): crescent(a, cy + b2, .8, r)
            if i == 3: disc(456, cy, 10)
            else: g.rect(526, cy - 22, 46, 44, '#c9ced6', None, 2); g.t(549, cy + 5, 'no O₂', 13, True, INK, 'middle')
        if i < 4: g.arrow(300, y + H + 1, 300, y + H + 13)
        y += H + 14
    g.y = y - 14; return g.save('sa-sickle', 'Two S words to keep in order: cells must SICKLE before they STICK. Remove the trigger (fluids, oxygen if hypoxemic, warmth) and the chain is interrupted.')
def genes():
    g = Svg('Inheritance: look at the family first'); top = g.y; PU = '#5b3a8c'
    def who(x, y, male, fill, half=False):
        g.rect(x - 12, y - 12, 24, 24, PU if fill else '#fff', PU, 0, 2.4) if male else g.circle(x, y, 13, PU if fill else '#fff', PU, 2.4)
        if half: g.circle(x, y, 4.5, PU)
    pan = [('Autosomal DOMINANT', 'One altered copy: 50%', 'Usually seen in every generation', 'Marfan syndrome, Huntington disease', 'teal'), ('Autosomal RECESSIVE', 'Two altered copies: 25%', 'Parents are healthy carriers', 'Cystic fibrosis, PKU, sickle cell', 'blue'), ('X-LINKED recessive', 'Carrier mother: 50% of sons', 'Never from father to son', 'Hemophilia A, Duchenne dystrophy', 'amber'), ('ANEUPLOIDY', 'Nondisjunction: count is wrong', 'Usually not inherited', 'Trisomy 21: Down. 45,X: Turner', 'red')]
    for i, (h, a, b, e, c) in enumerate(pan):
        w = 278; H = 196; x = 16 + (i % 2) * 290; y = top + (i // 2) * (H + 12); s, l, bo = C[c]; g.rect(x, y, w, H, '#fff', bo); g.rect(x, y, w, 30, s); g.t(x + w / 2, y + 21, h, 16, True, '#fff', 'middle'); cx = x + w / 2
        if i < 3:
            g.line(f'M{cx-40},{y+54} H{cx+40} M{cx},{y+54} V{y+82} M{cx-84},{y+94} V{y+82} H{cx+84} V{y+94} M{cx-28},{y+82} V{y+94} M{cx+28},{y+82} V{y+94}', '#667085', 2)
            pf, ph, mf, mh = [(1, 0, 0, 0), (0, 1, 0, 1), (0, 0, 0, 1)][i]; who(cx - 40, y + 54, True, pf, ph); who(cx + 40, y + 54, False, mf, mh)
            for j, (m, fl, hf) in enumerate([[(1, 1, 0), (0, 1, 0), (1, 0, 0), (0, 0, 0)], [(1, 1, 0), (0, 0, 1), (1, 0, 1), (0, 0, 0)], [(1, 1, 0), (1, 0, 0), (0, 0, 1), (0, 0, 0)]][i]): who(cx - 84 + j * 56, y + 106, m, fl, hf)
        else:
            chrom = lambda X, Y, col: g.line(f'M{X-7},{Y-20} Q{X},{Y} {X-7},{Y+20} M{X+7},{Y-20} Q{X},{Y} {X+7},{Y+20}', col, 6)
            for j in range(3): chrom(cx - 100 + j * 30, y + 74, '#a32020' if j == 2 else '#475467')
            g.t(cx - 70, y + 118, '21, 21, 21', 14, True, INK, 'middle'); chrom(cx + 56, y + 74, '#475467'); g.o.append(f'<rect x="{cx+74}" y="{y+52}" width="24" height="44" fill="none" stroke="#a32020" stroke-width="2" stroke-dasharray="4 4"/>'); g.t(cx + 72, y + 118, 'X, missing', 14, True, INK, 'middle')
        yy = g.para(cx, y + 126, a, w - 14, 15, True, INK, 'middle'); yy = g.para(cx, yy + 2, b, w - 14, 14.5, False, INK, 'middle'); g.para(cx, yy + 4, e, w - 14, 14, True, s, 'middle')
    g.y = top + 2 * 196 + 12 + 24; who(30, g.y - 5, True, 0); g.t(48, g.y, 'male', 13.5, False, SUB); who(108, g.y - 5, False, 0); g.t(127, g.y, 'female', 13.5, False, SUB); who(202, g.y - 5, False, 1); g.t(221, g.y, 'affected', 13.5, False, SUB); who(306, g.y - 5, False, 0, True); g.t(325, g.y, 'healthy carrier', 13.5, False, SUB); g.y += 6
    return g.save('sa-genes', 'Dominant: usually every generation. Recessive: seems to skip. X-linked: mothers carry, sons are affected.')
for fn in (liver, seesaw, metaplasia, prostate, lvh, cin, kidney, grade, dissection, ad, pku, svc, nines, urine, cf, siadh, sickle, genes): fn()
# ===================================================================== Unit 1
mnemonic('u1-1', 'No oxygen, no ATP: the cell loses its PALS', [('P', 'Pump fails', 'The Na⁺/K⁺ pump needs ATP: Na⁺ stays IN, K⁺ leaks OUT'), ('A', 'Acid accumulates', 'Anaerobic glycolysis produces lactic acid'), ('L', 'Loose ribosomes', 'They detach from the endoplasmic reticulum: LESS protein is made'), ('S', 'Swelling of the cell', 'Hydropic change: water follows Na⁺ into the cell. Calcium also enters')], 'Rule for the ions: when the pumps stop, sodium, water and CALCIUM go IN; potassium goes OUT.')
aid(U(1, 1), 'u1-1', '', '', 'Ask “Does this need ATP?” for each option. Whatever needs ATP (pumps, protein synthesis) goes DOWN, so “enhanced protein synthesis” is incorrect. Calcium enters the cell, so “decreased intracellular calcium” is incorrect.')
compare('u1-2', 'SIgn = I See It. SYmptom = Say it.', [('SIGN (objective)', 'the nurse sees, hears, feels or measures it', 'blue', ['Expiratory wheezes on auscultation', 'Temperature 38.6° C', 'BP 88/50 mm Hg', 'Edema, cyanosis, petechiae']), ('SYMPTOM (subjective)', 'only the client can say it', 'amber', ['Dyspnea: “I feel short of breath”', 'Pain rated 7 out of 10', 'Nausea, dizziness, fatigue', 'Pruritus'])], 'A number does not make a finding objective: a pain rating is still what the client SAYS.')
aid(U(1, 2), 'u1-2', '', '', 'Look at the verb. “States”, “describes”, “reports” and “rates” introduce symptoms. “Auscultated”, “palpated” and “measured” introduce signs.')
compare('u1-3', 'Mesenteric ischemia: the pain arrives before the abdomen', [('EARLY: ischemia', 'big pain, soft abdomen', 'amber', ['Sudden, severe pain out of proportion to the examination', 'Soft abdomen with minimal tenderness', 'Look for the source of an embolus: atrial fibrillation']), ('LATE: infarction and necrosis', 'the abdomen now matches the pain', 'red', ['Guarding, rigidity, rebound tenderness (peritonitis)', 'Rising lactate, falling pH', 'Bloody stool, hypotension, sepsis'])], 'Hook: Pain out of Proportion = a Perfusion Problem.')
aid(U(1, 3), 'u1-3', '', '', 'Choose the condition first: “pain out of proportion” fits only one of them. Then keep the actions that rest the bowel and restore volume, and the parameters that show necrosis (lactate) and perforation (peritoneal signs).')
aid(U(1, 4), 'sa-liver', 'Three livers: steatosis with fat droplets, reversible; hepatitis with inflammation, may recover; cirrhosis with nodules and scar, usually permanent.', 'Alcohol-related liver disease: which stage can be reversed.', 'Reject the absolute words. “Immediate irreversible” and “total absence” contradict the definition of a fatty, reversible change.')
mnemonic('u1-5', 'Ischemia-reperfusion injury in five B words', [('1', 'BLOCKED', 'The artery is occluded: no oxygen, no ATP'), ('2', 'BLOATED', 'Pumps fail: Na⁺, water and calcium enter the cell'), ('3', 'BACK', 'Surgery brings the blood and the oxygen back'), ('4', 'BURST', 'Oxygen meets hypoxanthine: a burst of free radicals'), ('5', 'BROKEN', 'Free radicals break the membranes: edema and MORE injury')], 'The surprise is step 4: the returning oxygen causes the second injury. After revascularization, watch for edema and compartment syndrome.', 'purple')
aid(U(1, 5), 'u1-5', '', '', 'Find the middle first: the surgery that restores flow. Everything about LOSS of oxygen goes before it; everything about free radicals goes after it.')
compare('u1-6', 'DRY stays put. WET spreads.', [('DRY gangrene', 'arterial occlusion, little or no infection', 'grey', ['D: Dark brown or black', 'R: Retracted (shrivelled), with a clear line of demarcation', 'Y: Yields no drainage']), ('WET gangrene', 'infected: an emergency', 'red', ['W: Warm, spreading erythema with red streaks', 'E: Edematous and tense, with purulent drainage', 'T: Toxic: malodorous, gas under the skin (crepitus), sepsis'])], 'Gas or crepitus always means the dangerous side: gas-forming bacteria are in the tissue.')
aid(U(1, 6), 'u1-6', '', '', 'Highlight only what is spreading, edematous, draining or crackling. A clear border and dry tissue describe the OTHER type and are there as the distractor.')
aid(U(1, 7), 'sa-seesaw', 'A seesaw: MAP, urine output, pH and bicarbonate go down on one side while lactate, heart rate, respiratory rate and potassium go up on the other.', 'The client’s trend from 0800 to 1400.', 'Read a trend by direction before you read the numbers. If perfusion is falling and lactate is rising, choose the actions that restore perfusion or treat the cause, and reject anything by mouth.')
mnemonic('u1-8', 'Name the necrosis from the organ', [('CO', 'COagulative = COronary', 'Heart, kidney, spleen: artery blocked, tissue stays firm and pale'), ('LI', 'LIquefactive = LIquid brain', 'Stroke; also a bacterial abscess'), ('CA', 'CASEous = CASEin (cheese)', 'Tuberculosis: soft, crumbly granuloma'), ('FA', 'FAt = FAt becomes soap', 'Acute pancreatitis: lipase frees fatty acids, calcium binds them, chalky white deposits form. Serum calcium may fall')], 'Common trap: ischemia usually causes coagulative necrosis, but in the BRAIN it causes liquefactive necrosis.')
aid(U(1, 8), 'u1-8', '', '', 'Read each row for the ORGAN first, then choose the column.')
mnemonic('u1-9', 'The three levels of prevention: Prevent, Screen, Treat', [('P', 'Primary = Prevent', 'No disease yet: immunization, not starting to smoke, low-sodium diet, helmet use'), ('S', 'Secondary = Screen', 'Disease may be present, no symptoms: BP and lipid screening, mammogram, Pap test, colonoscopy'), ('T', 'Tertiary = Treat and rehabilitate', 'Disease is known: cardiac rehabilitation, medication administration, insulin teaching')], 'Trap: a screening test is NOT primary prevention. It finds disease; it does not prevent it.', 'green')
aid(U(1, 9), 'u1-9', '', '', 'Ask “Does the client have the disease?” No = primary. Not known, so we test = secondary. Yes = tertiary.')
compare('u1-10', 'DYstrophic = DYing tissue. METastatic = METabolic problem.', [('DYSTROPHIC', 'serum calcium NORMAL', 'blue', ['Calcium settles in damaged or DYing tissue', 'Calcified aortic valve, atheroma, old tuberculous granuloma', 'Local']), ('METASTATIC', 'serum calcium HIGH', 'red', ['Calcium settles in healthy tissue: kidneys, lungs, gastric mucosa', 'Hyperparathyroidism, bone metastases, vitamin D toxicity', 'Widespread'])], 'METastatic here describes the calcium, not a cancer. In chronic kidney disease, high phosphate can also cause it.')
aid(U(1, 10), 'u1-10', '', '', 'Use the one laboratory value in the stem. A normal calcium removes every option that needs hypercalcemia: parathyroid adenoma, vitamin D toxicity and generalized deposits.')
# ===================================================================== Unit 2
aid(U(2, 1), 'sa-metaplasia', 'Bronchus: ciliated columnar epithelium becomes squamous with smoke. Esophagus: squamous epithelium becomes columnar with goblet cells with acid.', 'Metaplasia in two organs: the change goes in opposite directions.', 'Goblet cells and columnar cells make mucus, so they are glandular: link Barrett esophagus to ADENOcarcinoma. An option with “complete irreversibility” or another cancer type is a distractor.')
aid(U(2, 2), 'sa-prostate', 'Cross-sections of the prostate: normal with an open urethra; BPH with an enlarged transition zone compressing the urethra; cancer in the peripheral zone.', 'Where BPH and prostate cancer usually grow.', 'HyperPLASIA = PLus cells. Choose the options that mean “more cells” or “the urethra is compressed”, and reject the ones about bigger muscle fibres or an “obligatory” cancer.')
aid(U(2, 3), 'sa-lvh', 'Normal ventricle beside concentric hypertrophy: the wall is thicker, the chamber smaller and the same three muscle cells are larger.', 'Concentric left ventricular hypertrophy: larger cells, not more cells.', 'When the organ is the heart, cross out every option that mentions mitosis, division or a higher cell count.')
compare('u2-4', 'Immobility: Smaller muscle, Stuck joint', [('ATROPHY', 'the MUSCLE is Smaller', 'blue', ['A-trophy = without growth: cells shrink, they do not disappear', 'Less work, less protein made, more protein broken down', 'Usually returns with use', 'Measured with a TAPE: limb circumference']), ('CONTRACTURE', 'the JOINT is Stuck', 'amber', ['Muscle, tendon and capsule shorten and fibrose', 'Range of motion is lost', 'May be permanent', 'Measured with a GONIOMETER: joint angle'])], 'Use it or lose it: movement protects the joint, and muscle contraction protects the muscle.')
aid(U(2, 4), 'u2-4', '', '', 'In a bow-tie, match each parameter to the condition: atrophy changes SIZE (circumference) and contracture changes ANGLE (goniometry). Glucose and calcitonin measure neither.')
aid(U(2, 5), 'u2-cell-adaptation.svg', 'Drawings of normal cells, atrophy, hypertrophy, hyperplasia, metaplasia and dysplasia.', 'Each cellular adaptation with a clinical example.', 'Look for the key word in each row: “shrinkage” = atrophy, “fibres enlarge” = hypertrophy, “proliferation” = hyperplasia, “conversion” = metaplasia, “disordered” = dysplasia.')
mnemonic('u2-6', 'After death: A Life Rests in Peace', [('A', 'Algor = cool', 'Heat production stops: the body cools to the temperature of the room'), ('L', 'Livor = colour', 'Blood settles by gravity: purple-red dependent areas, visible within about 2 hours'), ('R', 'Rigor = rigid', 'No ATP: actin and myosin stay locked. Begins within about 2 to 4 hours, starting in the small muscles of the face'), ('P', 'Putrefaction', 'Rigidity resolves; enzymes and bacteria break down the tissue')], 'The first three overlap, and temperature changes their timing. Position the body and close the eyelids before rigor develops.', 'grey')
aid(U(2, 6), 'u2-6', '', '', 'Translate the Latin: cool, colour, rigid, breakdown. Rigor must wait until the ATP is used up, so it cannot come first.')
aid(U(2, 7), 'sa-cin', 'Three epithelia: normal with ordered layers; high-grade dysplasia with large dark disordered nuclei above an intact basement membrane; invasive cancer crossing a broken membrane.', 'Normal epithelium, high-grade dysplasia and invasion.', 'Highlight the words that describe disorder: pleomorphism, loss of polarity, hyperchromatic, atypical mitoses, acetowhite with mosaic pattern. “Basement membrane intact” is a reassuring finding, not a dysplastic one.')
aid(U(2, 8), 'sa-kidney', 'Two kidneys before donation; one larger kidney with larger nephrons six months later.', 'Compensatory hypertrophy of the remaining kidney, with the client’s values.', 'Read the two trends together: the kidney gets LONGER while creatinine FALLS toward baseline. Bigger and working well = hypertrophy. Atrophy would be smaller; neoplasia and metaplasia would not improve function.')
aid(U(2, 9), 'sa-grade', 'Four groups of cells: normal, well differentiated, poorly differentiated and anaplastic, with increasing variation in size, shape and nucleus.', 'From normal cells to anaplasia.', '“Undifferentiated”, “anaplastic”, “poorly differentiated” and “high grade” all point the same way: aggressive, with a poorer prognosis. Remove any option that says uniform, organized, mature or slow.')
aid(U(2, 10), 'u2-necrosis-apoptosis.svg', 'Necrosis: the cell swells, ruptures and causes inflammation. Apoptosis: the cell shrinks into apoptotic bodies that are phagocytosed without inflammation.', 'Necrosis and apoptosis step by step.', 'The distractors swap the two columns. If contents LEAK (troponin, amylase) it is necrosis; if the process is ORDERLY and needs ATP it is apoptosis.')
# ===================================================================== Unit 3
aid(U(3, 1), 'sa-cf', 'Body map of cystic fibrosis: lungs, pancreas, sweat glands and bowel.', 'One defective chloride channel, four sites.', 'For each option ask “Is this a duct or gland blocked by thick secretions, or salty sweat?” If neither, as with renal calcium loss, leave it out.')
mnemonic('u3-2', 'Turner syndrome (45,X): what is SHOWN', [('S', 'Short stature', 'One copy of the growth gene SHOX is missing'), ('H', 'Heart', 'Coarctation of the aorta, bicuspid aortic valve'), ('O', 'Ovaries are streaks', 'No estrogen: primary amenorrhea, no pubertal development'), ('W', 'Webbed neck', 'With a low posterior hairline'), ('N', 'Nipples widely spaced', 'Broad, shield-shaped chest')], 'In the newborn, look for lymphedema of the hands and feet. Missing X = missing height and missing puberty.', 'purple')
aid(U(3, 2), 'u3-2', '', '', 'The distractors are opposites: TALL stature and EARLY puberty. In Turner syndrome, height and puberty are both reduced.')
mnemonic('u3-3', 'Duchenne muscular dystrophy: think CALF', [('C', 'CK very high', 'Torn muscle fibres release creatine kinase'), ('A', 'Absent dystrophin', 'The protein that anchors the muscle membrane is missing'), ('L', 'Legs climbed with the hands', 'Gowers sign: weak hip and thigh muscles'), ('F', 'Fat and fibrous tissue', 'They replace muscle, so the calves look large but are weak (pseudohypertrophy)')], 'Who: boys, because it is X-linked recessive. What is spared: SENSATION. This is a muscle disease, not a nerve disease.', 'teal')
aid(U(3, 3), 'u3-3', '', '', '“Muscular” means muscle: reject options about numbness or loss of sensation. “Pseudo” means false: the calf is larger, not stronger.')
aid(U(3, 4), 'sa-dissection', 'Section of the aorta: the intima tears, blood enters the media and forms a false lumen that narrows the true lumen.', 'How a dissection starts and spreads.', 'Marfan syndrome + sudden tearing pain = the aorta until proven otherwise. Choose the actions that LOWER heart rate and blood pressure, and reject anything that raises them (exercise, Trendelenburg position).')
aid(U(3, 5), 'sa-dominant', 'Punnett square of an affected heterozygous parent and an unaffected parent: half of the squares are affected.', 'Risk for each child of one affected parent.', 'Count the altered copies in the parents. ONE affected parent, dominant = 50%. TWO healthy carriers, recessive = 25%. The sex of the child does not matter when the gene is autosomal.')
aid(U(3, 6), 'sa-sickle', 'Five steps: trigger, chains, sickle, stick, starve, each with a drawing of the red blood cells.', 'The vaso-occlusive cascade in five words.', 'Place the trigger first and the pain last, then fill in chains, sickle, stick.')
aid(U(3, 7), 'sa-pku', 'Pathway from phenylalanine to tyrosine to melanin, blocked at the first step: phenylalanine piles up and tyrosine and melanin run out.', 'The metabolic block in phenylketonuria.', 'Highlight a finding only if you can place it on the pathway: something that piles UP (odour, brain, blood level) or runs OUT (pigment). Normal results are distractors.')
aid(U(3, 8), 'sa-genes', 'Four panels: autosomal dominant, autosomal recessive, X-linked recessive and aneuploidy, with family patterns and examples.', 'Four patterns of transmission.', '“Single defective copy”, “carrier parents”, “mostly males” and “extra or missing chromosome” each point to one column.')
mnemonic('u3-9', 'Heart failure in an infant: the four Fs', [('F', 'Fast breathing (tachypnea)', 'Too much blood reaches the lungs. This client: 42 → 68 breaths/min'), ('F', 'Feeding is work', 'Diaphoresis and fatigue with feeds: feeding is the infant’s “exercise”'), ('F', 'Failure to gain weight', 'This client: 25th percentile → below the 10th'), ('F', 'Full liver', 'Venous congestion. This client: 0.5 → 3.5 cm below the costal margin')], 'Why at 2 to 4 months? Pulmonary resistance is high at birth and then FALLS, so more blood shunts from left to right through the AV septal defect.', 'red')
aid(U(3, 9), 'u3-9', '', '', 'Down syndrome in a stem should make you think “heart”. Then check that the trend fits: respiratory rate, liver size and BNP up, weight percentile down.')
aid(U(3, 10), 'u3-critical-periods.svg', 'Chart of organ development by week after conception: the period of major anomalies falls mainly in weeks 3 to 8.', 'Hook: “Weeks three to eight: organs create.” Critical periods of development.', 'Match the timing to the effect. Before week 3 = all or none. Weeks 3 to 8 = STRUCTURE. After week 8 = growth and FUNCTION. Check whether the weeks are counted from conception or from the last menstrual period (add 2).')
# ===================================================================== Unit 4
aid(U(4, 1), 'sa-siadh', 'SIADH: dilute blood and scant concentrated urine. Diabetes insipidus: concentrated blood and copious dilute urine.', 'SIADH and diabetes insipidus are mirror images.', 'Ask “Is this blood or urine?” for each option. Copious dilute urine belongs to DI, so it is the distractor.')
compare('u4-2', 'Starvation spares muscle. Cachexia consumes it.', [('STARVATION', 'not enough food', 'blue', ['Fat is used first', 'Metabolic rate goes DOWN to save energy', 'Little inflammation', 'Food reverses it']), ('CACHEXIA', 'Cytokines Consume musCle', 'red', ['MUSCLE is lost, with or without fat', 'Metabolic rate is often UP', 'TNF-alpha, IL-1 and IL-6: anorexia, early satiety, anemia', 'Food alone does NOT reverse it'])], 'TNF-alpha was once called “cachectin”: the name of the cytokine is the name of the syndrome.')
aid(U(4, 2), 'u4-2', '', '', 'Beware of “complete” and “solely”: calories alone do not restore the muscle. Any option in which muscle GROWS is incorrect.')
aid(U(4, 3), 'u4-benign-malignant.svg', 'Benign tumour: encapsulated with uniform cells. Malignant tumour: irregular border with pleomorphic cells entering a blood vessel.', 'Benign = Borders. Malignant = Moves and Metastasizes.', 'Three of the options describe the benign tumour (capsule, well differentiated, few mitoses). Choose the one with INVASION or METASTASIS: these define malignancy.')
compare('u4-4', 'Few neutrophils, little inflammation: fever may be the only sign', [('Neutrophils NORMAL', 'infection is visible', 'blue', ['Purulent exudate or sputum', 'Erythema, edema, warmth', 'Infiltrate on the chest X-ray', 'Fever']), ('Neutrophils VERY LOW', 'infection is hidden', 'red', ['Little or no purulent exudate', 'Little erythema or edema', 'Chest X-ray may look clear', 'FEVER: often the only sign, then rapid sepsis'])], 'Numbers to know: ANC below 0.5 × 10⁹/L is severe. Fever is 38.3° C once, or 38.0° C for 1 hour. This client: ANC 0.12 and 38.8° C.')
aid(U(4, 4), 'u4-4', '', '', 'Low ANC + fever = infection until proven otherwise. Cultures come first, then antibiotics within the hour. Reject whatever breaks a barrier or promotes bleeding (rectal temperature, aspirin).')
aid(U(4, 5), 'sa-svc', 'Upper body with a tumour pressing on the superior vena cava and four numbered steps: compression, blocked return, edema of the face and neck, airway and brain edema.', 'Progression of superior vena cava syndrome.', 'Order the steps from the block outward: cause, blocked flow, visible edema, then the life-threatening signs (stridor, altered mental status) last.')
mnemonic('u4-6', 'CAUTION: the sign and the cancer it may point to', [('C', 'Change in bowel or bladder habits', 'Colorectal, bladder'), ('A', 'A sore that does not heal', 'Skin, oral'), ('U', 'Unusual bleeding or discharge', 'Endometrial, cervical, colorectal, lung, bladder'), ('T', 'Thickening or lump', 'Breast, testicular, lymphoma'), ('I', 'Indigestion or difficulty swallowing', 'Gastric, esophageal'), ('O', 'Obvious change in a wart or mole', 'Melanoma'), ('N', 'Nagging cough or hoarseness', 'Lung, laryngeal')], 'The common thread is PERSISTENCE: a change that lasts for weeks without another explanation. These signs call for assessment; they do not make the diagnosis.', 'amber')
aid(U(4, 6), 'u4-6', '', '', 'Say the letter as you highlight: C (bowel), A (lip ulcer), T (breast), N (hoarseness). If a finding has no letter, leave it. Normal vital signs, urine and vision have no letter.')
compare('u4-7', 'The accelerator and the brakes', [('ONCOGENE', 'the accelerator is stuck ON', 'red', ['Gain of function', 'ONE altered copy is enough', 'KRAS, HER2, MYC', 'The protein says “GO”: growth signal, receptor']), ('TUMOUR SUPPRESSOR', 'the BRakes fail', 'blue', ['Loss of function', 'Usually BOTH copies must be lost (two hits)', 'BRCA1, BRCA2, RB1, TP53', 'The protein says “STOP”: checkpoint, DNA repair, apoptosis'])], 'BRAKES: BRCA, RB1 and p53 stop the cell. When the brakes fail, damaged DNA is copied.')
aid(U(4, 7), 'u4-7', '', '', 'You do not need to memorize every gene: read what the protein DOES. “Growth signal” or “receptor” = oncogene. “Halts”, “restricts” or “repairs” = tumour suppressor.')
mnemonic('u4-8', 'CEA after colorectal surgery', [('C', 'Colorectal cancer', 'The marker’s main use; it is not specific, and smoking can raise it'), ('E', 'Elevated and climbing', 'One value means little; the TREND matters: 2.1 → 2.4 → 8.9 → 44.5 µg/L'), ('A', 'After treatment', 'Used to look for recurrence, NOT to screen healthy people')], 'Why the liver? Venous blood from the colon drains through the PORTAL vein to the liver first. Rising ALP, ALT and AST point to the same place. Other markers: PSA = prostate, AFP = liver and testis, CA-125 = ovary.', 'purple')
aid(U(4, 8), 'u4-8', '', '', 'Put the marker and the organ enzymes together: CEA says “it is back” and the liver enzymes say “it is here”. Imaging and biopsy confirm it.')
mnemonic('u4-9', 'Carcinogenesis: I, P, P', [('I', 'Initiation = Irreversible', 'One exposure mutates the DNA (tobacco smoke, radiation). The cell looks normal and waits'), ('P', 'Promotion = Pausable', 'Months to years: mutated cells multiply (hormones, inflammation, continued smoking). REVERSIBLE if the promoter is removed'), ('P', 'Progression = Point of no return', 'Invasion, new vessels, metastasis')], 'This is why stopping smoking helps at any age: it removes the promoter.', 'red')
aid(U(4, 9), 'u4-9', '', '', 'The key word is “reversible”: only PROMOTION is. “Mutation” = initiation. “Invasion” or “spread” = progression.')
mnemonic('u4-10', 'Infection risk in cancer: the four Ms', [('M', 'Marrow suppressed', 'Neutropenia: too few phagocytes'), ('M', 'Mucositis', 'The lining of the mouth and bowel breaks: flora enter the blood'), ('M', 'Medical devices', 'A central line opens a path through the skin'), ('M', 'Malnutrition', 'Cachexia: weak cellular immunity, slow wound healing')], 'Two walls are broken (skin, mucosa), and the soldiers (neutrophils) and their supplies (protein) are missing.', 'teal')
aid(U(4, 10), 'u4-10', '', '', 'Keep the options that WEAKEN a defence. Words such as “enhanced”, “exuberant” or “accelerated” describe a stronger defence, so they are incorrect.')
compare('u4-11', 'Improved, declined or unchanged? Compare with the first value', [('IMPROVED', 'moves TOWARD normal', 'green', ['Heart rate 104 → 86 beats/min', 'Respiratory rate 22 → 20 breaths/min', 'Pain 5/10 → 3/10']), ('DECLINED', 'moves AWAY from normal', 'red', ['Anxiety: new worry about the cause and about managing at home']), ('UNCHANGED', 'same, or no meaningful difference', 'grey', ['Arm circumference 39 → 39 cm', 'Temperature 36.7 → 36.8° C'])], 'Why the arm has not changed: lymph nodes were removed, so protein-rich lymph cannot drain. Lymphedema decreases over weeks of compression and therapy, not hours.')
aid('standalone_1790776801041', 'u4-11', '', '', 'Compare the FIRST and LAST values only, one row at a time. A tiny change within the normal range counts as unchanged. For anxiety, the evidence is in what the client says.')
# ===================================================================== Unit 5
mnemonic('u5-1', 'Burn shock in the first 24 to 48 hours: LEAK', [('L', 'Leaky capillaries', 'Plasma and protein move into the interstitial space: edema, hypovolemia, tachycardia, low cardiac output'), ('E', 'Elevated hematocrit', 'Water leaves, erythrocytes stay: hemoconcentration'), ('A', 'Acidosis', 'Low perfusion, anaerobic metabolism, lactic acid'), ('K', 'K⁺ rises', 'Destroyed cells release potassium')], 'After about 48 hours the leak closes and fluid returns to the vessels: hematocrit and K⁺ tend to FALL and urine output rises.', 'red')
aid(U(5, 1), 'u5-1', '', '', 'Check the time in the stem. In the first 48 hours, options with low hematocrit, low potassium or an expanded plasma volume are incorrect.')
mnemonic('u5-2', 'Impetigo: think HONEY', [('H', 'Honey-coloured crusts', 'Thin vesicles rupture and dry'), ('O', 'On the face', 'Around the mouth and nose, then the limbs'), ('N', 'No scar', 'The infection stays in the epidermis'), ('E', 'Easily spread', 'Scratching, direct contact, shared towels'), ('Y', 'Young children', 'Most common at about 2 to 5 years')], 'Who causes it: Staphylococcus aureus, Streptococcus pyogenes or both. After a streptococcal infection, watch for dark urine and edema (glomerulonephritis).', 'amber')
aid(U(5, 2), 'u5-2', '', '', 'Think of DEPTH. Impetigo is superficial, so “deep”, “dermis”, “fascial” and “permanent scarring” are incorrect.')
mnemonic('u5-3', 'Plaque psoriasis: SCALE', [('S', 'Silvery scale', 'On a sharply demarcated erythematous plaque'), ('C', 'Cytokines from T Cells', 'IL-17, IL-23, TNF-alpha: the targets of the biologics'), ('A', 'Auspitz sign', 'Pinpoint bleeding when a scale is removed'), ('L', 'Lightning turnover', '3 to 5 days instead of about 28: immature cells pile up'), ('E', 'Extensor surfaces', 'Elbows and knees; also the scalp and sacral area')], 'Extensor = psoriasis. Flexor (inside of the elbow, behind the knee) = atopic dermatitis.')
aid(U(5, 3), 'u5-3', '', '', 'Psoriasis makes TOO MUCH skin, too fast. An option in which skin sloughs or is lost describes another disease (toxic epidermal necrolysis).')
aid(U(5, 4), 'sa-nines', 'Front and back of an adult body with the Rule of Nines percentages; the client’s burned areas are marked in red and total 36%.', 'Rule of Nines, with this client’s calculation.', 'Underline “entire”, “anterior” and “posterior” in the stem before you add. An entire leg would give 45%: this is the distractor for the student who misses “anterior surface”.')
mnemonic('u5-5', 'Compartment syndrome: the 6 Ps, from early to late', [('1', 'Pain', 'EARLY: out of proportion, worse with passive stretch, not relieved by opioids'), ('2', 'Pressure', 'EARLY: tense, firm compartment'), ('3', 'Paresthesia', 'EARLY: nerves suffer first'), ('4', 'Pallor', 'LATER: with cool skin and slow capillary refill'), ('5', 'Paralysis', 'LATE: nerve and muscle injury'), ('6', 'Pulselessness', 'LATE: do not wait for it')], 'Why a burn does it: the eschar is a rigid band. Resuscitation fluid leaks UNDER the band, the pressure rises and the vessels collapse. Deep burns can hide the pain because nerve endings are destroyed.', 'red')
aid(U(5, 5), 'u5-5', '', '', 'Circumferential + edema = pressure. Choose the actions that RELEASE pressure, keep the limb at heart level, and choose the parameters that match the Ps: pulses, capillary refill, sensation, movement.')
mnemonic('u5-6', 'Burn resuscitation in five words', [('1', 'BREATHE', 'Stop the burning, airway, 100% oxygen'), ('2', 'FILL', 'Two large-bore IV lines, warmed Lactated Ringer’s: the capillaries are leaking'), ('3', 'MEASURE', 'Urinary catheter: urine output shows whether the kidneys are perfused'), ('4', 'COVER', 'Clean, dry sheets and blankets: burned skin cannot hold heat'), ('5', 'PROTECT', 'Tetanus prophylaxis')], 'The first four follow the threats to life: hypoxia, burn shock, organ hypoperfusion, hypothermia. Tetanus is important, but it is not urgent.', 'navy')
aid(U(5, 6), 'u5-6', '', '', 'Place the first (airway) and the last (immunization) steps, then ask what must exist before the next step: you cannot measure the response to fluid before you give the fluid.')
aid(U(5, 7), 'abcde.svg', 'ABCDE of a pigmented lesion: asymmetry, border, colour, diameter and evolving, benign beside suspicious.', 'The ABCDE rule, benign beside suspicious.', 'There are five letters and five findings: give each letter one phrase. If two phrases seem to fit one letter, read again. E (Evolving) is often hidden in the client’s own report.')
aid(U(5, 8), 'skin-lesions.svg', 'Cross-sections of primary lesions (macule, papule, plaque, nodule, vesicle, bulla, pustule, wheal) and secondary lesions (scale, crust, fissure, ulcer, lichenification, scar).', 'Primary = the Process itself. Secondary = what happens after. A keloid is a scar that grows BEYOND the edge of the wound.', 'Ask three questions in order: Is it flat, raised or sunken? If raised, is it solid or fluid-filled? Is it scar? MAcule = MAkes no bump; PLAque = PLAteau; VEsicle = VEssel of fluid; Ulcer goes Under.')
aid(U(5, 9), 'sa-urine', 'Gauge of urine output for a 70-kg adult with the client’s hourly values moving from too little into the target range.', 'The client’s hourly urine output on the 70-kg gauge.', 'Calculate the target from the weight BEFORE you read the options (70 kg: 35 to 70 mL/h). Hours 3 and 4 are inside it and every other trend improves, so the action is to continue.')
mnemonic('u5-10', 'Why a burn burns fuel: three Cs cause Catabolism', [('C', 'Catecholamines', 'Heart rate, heat production and energy use go UP'), ('C', 'Cortisol', 'Muscle protein is broken down; glucose rises'), ('C', 'gluCagon', 'The liver makes and releases glucose')], 'Result: temperature about 38 to 39° C without infection, tachycardia, weight and muscle loss, hyperglycemia. The thermostat is reset; it is not broken. Infection must still be excluded.', 'amber')
aid(U(5, 10), 'u5-10', '', '', 'The stem says “without identifiable infection”, so remove bacteremia. Resting energy at 185% of normal is FAST metabolism, so remove hypothyroidism.')
mnemonic('u5-11', 'House fire + confusion = CO until proven otherwise', [('C', 'Confusion', 'Also headache, dizziness, nausea: the brain is short of oxygen'), ('O', 'Oximeter is fooled', 'It counts carboxyhemoglobin as oxyhemoglobin, so the SpO₂ may look NORMAL. Measure carboxyhemoglobin')], 'CO holds hemoglobin more than 200 times more tightly than oxygen does, so hemoglobin is full but the tissues are starved.', 'purple')
aid(U(5, 11), 'u5-11', '', '', 'For “immediate follow-up”, ask “Is it expected after this injury?” Pain and slow bowel sounds are expected. A change in level of consciousness is not, and it may be hypoxia.')
assert len(AIDS) == 52, len(AIDS)
finish('1017', [(U(4, 1), 'mOsm/kg', 'mmol/kg')])
