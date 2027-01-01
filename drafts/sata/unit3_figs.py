"""Drawings of the Unit 3 SATA set (files/rationale/sata3-*.svg). Pathophysiology only."""
import sys
from unit2_figs import reuse, flow  # noqa: F401  (also sets the path to drafts/rationales)
from realkit import *
def side(g, x, y, items, w, gap=14):
    for n, (h, t, col) in enumerate(items, 1): g.num(x + 12, y + 13, n, col); yy = g.para(x + 34, y, h, w - 34, 14.5, True, C[col][0]); y = g.para(x + 34, yy, t, w - 34, 13.5, False, '#334155') + gap
    return y
def thorax(g, a, kind):
    """front view of the chest, 200 wide; the client's left side (viewer's right) is affected"""
    k = .72; X = lambda v: a + v * k; Y = lambda v: 50 + (v - 50) * k; S = lambda pts: smooth([(X(x), Y(y)) for x, y in pts], True)
    g.organ(S([(-60, 58), (60, 58), (112, 92), (136, 170), (138, 262), (0, 292), (-138, 262), (-136, 170), (-112, 92)]), '#e6b899', 'vol', 1.3)
    g.organ(S([(-34, 76), (-90, 100), (-116, 176), (-120, 258), (-64, 244), (-22, 256), (-18, 150)]), '#d98b82', 'vol', 1.1)
    full = [(34, 76), (90, 100), (116, 176), (120, 258), (70, 246), (46, 250), (40, 190), (20, 150)]
    if kind == 'air':
        g.organ(S(full), '#e3f1fa', 'smooth', 1.1, ec='#6c8ba3'); g.organ(S([(30, 104), (62, 122), (76, 170), (74, 222), (54, 228), (42, 186), (24, 150)]), '#c9766e', 'vols', 1.1)
    else:
        g.organ(S(full), '#d98b82', 'vol', 1.1); g.clip('eff' + str(int(a)), S(full)); g.group(f'clip-path="url(#eff{int(a)})"'); g.path(f'M{X(16)} {Y(206)}Q{X(60)} {Y(214)} {X(126)} {Y(168)}V{Y(280)}H{X(16)}Z', '#e8c65d', '#a9812a', 1.3, .93); g.end(); g.path(S(full), 'none', '#7c3a34', 1.1)
    g.organ(S([(-26, 178), (2, 168), (40, 190), (52, 224), (20, 246), (-18, 232)]), '#a83a34', 'vols', 1.1)
    for y in (108, 142, 176, 210, 244): g.path(f'M{X(26)} {Y(y)}Q{X(84)} {Y(y - 16)} {X(120)} {Y(y + 18)}M{X(-26)} {Y(y)}Q{X(-84)} {Y(y - 16)} {X(-120)} {Y(y + 18)}', st='#f3ead2', w=5, op=.45)
    g.tube(f'M{X(0)} {Y(44)}V{Y(140)}', 10, '#d5e0e6', hl=False); return X, Y
def pleura():
    g = Real('Air or fluid in the pleural space'); oy = 4; g.group(f'transform="translate(0 {oy})"')
    X, Y = thorax(g, 155, 'air'); g.num(X(100), Y(150), 1, 'blue'); g.num(X(58), Y(176), 2, 'red'); X, Y = thorax(g, 445, 'fluid'); g.num(X(88), Y(228), 3, 'amber'); g.num(X(66), Y(140), 4, 'red'); g.end()
    y = 250
    for x, t, c, rows in ((20, 'Pneumothorax: AIR', 'blue', ((1, 'Air collects at the top and side'), (2, 'Lung recoils and collapses'))), (310, 'Pleural effusion: FLUID', 'amber', ((3, 'Fluid settles at the base'), (4, 'Lung is compressed from below')))):
        g.t(x, y, t, 16, True, C[c][0])
        for i, (n, s) in enumerate(rows): g.num(x + 12, y + 22 + i * 30, n, {1: 'blue', 2: 'red', 3: 'amber', 4: 'red'}[n]); g.t(x + 32, y + 27 + i * 30, s, 14, False, '#334155')
        yy = y + 88; g.t(x, yy, 'Percussion: ' + ('hyperresonant' if c == 'blue' else 'dull'), 14.5, True); g.t(x, yy + 22, 'Breath sounds: decreased or absent', 14.5); g.t(x, yy + 44, 'Tactile fremitus: decreased or absent', 14.5)
    g.y = 388; return g.save('sata3-pleura', 'Percussion tells them apart: air sounds hollow like a drum, fluid sounds dull like a full barrel.')
def vq():
    g = Real('Ventilation (V) and perfusion (Q)')
    for a, t, c, note, k in ((110, 'Matched', 'green', 'Air and blood meet: gas exchange is normal.', 0), (300, 'Shunt: blood, no air', 'red', 'Alveolus is filled or collapsed: pneumonia, ARDS, atelectasis. Added oxygen helps little.', 1), (490, 'Dead space: air, no blood', 'purple', 'Capillary is blocked: pulmonary embolism. Ventilation is wasted.', 2)):
        g.t(a, 62, t, 14.5, True, C[c][0], 'middle'); g.tube(f'M{a} 74V118', 20, '#eac0b6', hl=False); d = ring(a, 158, 46, 44, 16, .03, 4); g.organ(d, '#fdfeff' if k != 1 else '#ecd98a', 'vols', 4, ec='#c9675f'); g.rect(a - 6.5, 74, 13, 46, '#fdfeff' if k != 1 else '#ecd98a', None, 0)
        if k == 1:
            q = random.Random(5); [g.cell(a + q.uniform(-30, 30), 158 + q.uniform(-28, 28), 6, nr=.5) for _ in range(13)]
        else: g.arrow(a, 82, a, 138, '#1d5f9e', 3, 11)
        g.path(f'M{a - 80} 198Q{a} 244 {a + 80} 198', st='#8f2f2c', w=21); g.path(f'M{a - 80} 198Q{a} 244 {a + 80} 198', st='#f0b3aa', w=18)
        P = lambda u: (a - 80 + 160 * u, 198 + 92 * u * (1 - u))
        if k == 2: x, y = P(.3); g.organ(ring(x, y, 20, 8.5, 12, .1, 3), '#4d0a10', 'volxs', 1); us = (.04, .12)
        else: us = (.06, .2, .34, .48, .62, .76, .9)
        for u in us: g.rbc(*P(u), 7, 20 * (1 - 2 * u))
        g.para(a, 246, note, 176, 13.5, False, '#334155', 'middle')
    g.y = 340; return g.save('sata3-vq', 'Shunt = perfused but not ventilated. Dead space = ventilated but not perfused.')
def ards():
    g = Real('ARDS: the alveolar-capillary membrane leaks'); w = 277
    for k, (t, c) in enumerate((('Normal alveolus', 'green'), ('ARDS', 'red'))):
        x = 16 + k * (w + 14); y = 46; H = 210; g.clip(f'ar{k}', f'M{x} {y}h{w}v{H}h-{w}Z'); g.group(f'clip-path="url(#ar{k})"'); g.rect(x, y, w, H, '#f7cfc6' if not k else '#eda79d', r=0); a, b = x + 128, y + 92; d = ring(a, b, 88, 74, 18, .03 + .03 * k, 7)
        g.organ(d, '#fdfeff', 'vols', 6 if not k else 9, ec='#cf7b71'); g.clip(f'ari{k}', d); g.group(f'clip-path="url(#ari{k})"')
        if k:
            g.rect(a - 100, b + 2, 200, 90, '#efb3b8', r=0); g.path(f'M{a - 100} {b + 2}q25 -6 50 0t50 0t50 0t50 0', st='#d27f8c', w=1.4); g.path(ring(a, b, 79, 65, 18, .04, 7), st='#b0507f', w=8, op=.8)
            q = random.Random(9); [g.cell(a + q.uniform(-50, 50), b + 30 + q.uniform(-16, 18), 7.5, nr=.55) for _ in range(8)]
        else: g.path(ring(a, b, 82, 68, 18, .03, 7), st='#8cc5e8', w=3.4, dash='2 5')
        g.end(); g.path(f'M{x - 10} {y + 196}Q{a} {y + 172} {x + w + 10} {y + 196}', st='#8f2f2c', w=27); g.path(f'M{x - 10} {y + 196}Q{a} {y + 172} {x + w + 10} {y + 196}', st='#f0b3aa', w=23); [g.rbc(x + 14 + j * 33, y + 196 - 12 * math.sin(math.pi * (14 + j * 33) / w), 8.5, 0) for j in range(9)]
        if k: [g.arrow(a + e, y + 180, a + e * .9, y + 148, '#1d5f9e', 3, 10) for e in (-46, 0, 46)]
        g.end(); g.rect(x, y, w, H, 'none', '#8a97a8', 0, 1.6); g.t(x, y + H + 20, t, 15.5, True, C[c][0])
        if not k: g.num(a + 62, b - 48, 1, 'blue'); g.num(x + 24, y + 176, 2, 'green')
        else: g.num(x + 24, y + 170, 3, 'navy'); g.num(a + 68, b - 42, 4, 'purple'); g.num(a, b + 46, 5, 'red')
    y = 46 + 210 + 32
    for x, rows in ((16, ((1, 'Surfactant keeps the alveolus open', 'blue'), (2, 'Thin membrane, tight capillary', 'green'))), (307, ((3, 'Capillary leaks protein-rich fluid', 'navy'), (4, 'Hyaline membrane, little surfactant', 'purple'), (5, 'Fluid and neutrophils fill the airspace', 'red')))):
        for i, (n, s, c) in enumerate(rows): g.num(x + 12, y + 10 + i * 30, n, c); g.para(x + 32, y + 1 + i * 30, s, 262, 13.5, False, '#334155')
    g.y = y + 92; return g.save('sata3-ards', 'The fluid comes from a leaking membrane, not from a failing left ventricle: noncardiogenic pulmonary edema.')
def neck():
    g = Real('Where is the obstruction?'); cy = 48
    for a, t, c, k in ((110, 'Normal', 'green', 0), (300, 'Croup', 'blue', 1), (490, 'Epiglottitis', 'red', 2)):
        g.t(a, 62, t, 16, True, C[c][0], 'middle'); y = 76; g.organ(f'M{a - 74} {y}H{a + 74}V{y + 196}H{a - 74}Z', '#e9a79c', 'vols', 1.1)
        n = 6 if k == 1 else 25  # half width under the vocal cords
        L = [(0, 50), (40, 48), (62, 32), (80, 9), (88, 9), (100, n if k == 1 else 24), (122, n + 2 if k == 1 else 25), (150, 19 if k == 1 else 25), (196, 25)]
        r = [(a + w, y + h) for h, w in L]; l = [(a - w, y + h) for h, w in reversed(L)]; g.path(smooth(r) + 'L' + smooth(l)[1:] + 'Z', '#2f1516', '#7c2e2a', 1.5)
        if k == 1:
            for s in (-1, 1): g.organ(smooth([(a + s * 26, y + 94), (a + s * 9, y + 102), (a + s * 9, y + 122), (a + s * 18, y + 148), (a + s * 28, y + 150)], True), '#c8413b', 'volxs', .9)
        for h in (106, 126, 146, 166, 186):
            for s in (-1, 1): g.rect(a + s * 36 - 5, y + h - 4, 10, 9, '#cfe0e8', '#7f9aa8', 3, 1)
        for s in (-1, 1): g.path(f'M{a + s * 31} {y + 78}L{a + s * 8} {y + 84}', st='#f6eee0', w=5)
        if k == 2: g.organ(smooth([(a - 9, y + 74), (a - 34, y + 46), (a - 30, y + 14), (a, y + 4), (a + 30, y + 14), (a + 34, y + 46), (a + 9, y + 74)], True), '#cf2f2b', 'vols', 1.2)
        else: g.organ(smooth([(a - 5, y + 68), (a - 15, y + 46), (a - 10, y + 26), (a, y + 20), (a + 10, y + 26), (a + 15, y + 46), (a + 5, y + 68)], True), '#dd8f84', 'volxs', 1)
        if k == 0: g.num(a, y + 44, 1, 'green'); g.num(a + 52, y + 82, 2, 'navy'); g.num(a, y + 150, 3, 'grey')
        if k == 1: g.num(a + 55, y + 118, 4, 'blue')
        if k == 2: g.num(a, y + 36, 5, 'red')
    for x, rows in ((16, ((1, 'Epiglottis', 'green'), (2, 'Vocal cords', 'navy'), (3, 'Trachea', 'grey'))), (206, ((4, 'Edema BELOW the vocal cords: barking cough, hoarseness, stridor', 'blue'),)), (396, ((5, 'Swollen epiglottis ABOVE the vocal cords: dysphagia, drooling, muffled voice', 'red'),))):
        for i, (n, s, c) in enumerate(rows): g.num(x + 12, 294 + i * 28, n, c); g.para(x + 32, 285 + i * 28, s, 152, 13.5, False, '#334155')
    g.y = 372; return g.save('sata3-neck', 'On a radiograph, croup gives the “steeple sign” and epiglottitis the “thumb sign”.')
def flows():
    flow('sata3-hypervent', 'What happens when too much CO₂ is exhaled', [('Hyperventilation', 'Anxiety, pain, fever, hypoxemia, early sepsis', 'purple'), ('PaCO₂ falls, pH rises', 'Respiratory alkalosis', 'blue'), [('Cerebral vasoconstriction', 'Light-headedness, presyncope', 'teal'), ('Ionized calcium falls', 'Paresthesia, carpopedal spasm', 'amber')]], 'Alkalosis makes more calcium bind to albumin, so nerves become hyperexcitable.')
    flow('sata3-ph', 'From pulmonary hypertension to cor pulmonale', [('Pulmonary arterioles narrow', 'Vasoconstriction, remodelling, thrombosis', 'purple'), ('Pulmonary artery pressure rises', 'Mean above 20 mm Hg at rest', 'blue'), ('Right ventricle hypertrophies, then dilates', 'Cor pulmonale when the cause is lung disease', 'amber'), [('Less blood reaches the left heart', 'Fatigue, exertional dyspnea, syncope', 'red'), ('Blood backs up in the veins', 'Jugular distention, hepatomegaly, edema', 'teal')]], 'Forward failure explains the syncope. Backward failure explains the edema.')
    flow('sata3-copd', 'Two ways in which smoke obstructs the airways', [('Inhaled smoke, dust or fumes', 'Neutrophils and macrophages enter the lung', 'grey'), [('Airways: chronic bronchitis', 'Goblet cells and mucous glands enlarge; cilia are lost', 'blue'), ('Alveoli: emphysema', 'Elastase destroys the walls; elastic recoil is lost', 'amber')], [('Mucus plugs the airway', 'Productive cough, infections', 'blue'), ('Small airways collapse in expiration', 'Air trapping, barrel chest', 'amber')], ('Airflow limitation that is not fully reversible', 'Hypoxemia, hypercapnia, pulmonary hypertension', 'red')], 'Most clients have both. Alpha-1 antitrypsin normally blocks elastase.')
    flow('sata3-asthma', 'An asthma attack in two phases', [('Trigger reaches a sensitized airway', 'Allergen binds to IgE on mast cells', 'purple'), ('EARLY: minutes', 'Histamine, leukotrienes: bronchospasm, edema, mucus', 'amber'), ('LATE: 4 to 8 hours', 'Eosinophils and T cells: inflammation, airway hyperresponsiveness', 'red'), ('REPEATED attacks', 'Airway remodelling: thick basement membrane and smooth muscle', 'grey')], 'Improvement after the early phase does not mean that the attack is over.')
    flow('sata3-covid', 'COVID-19: from the nose to the whole body', [('SARS-CoV-2 binds to ACE2 receptors', 'Nose, then alveoli and blood vessels', 'purple'), ('Viral phase', 'Fever, cough, sore throat, loss of smell or taste', 'blue'), ('Inflammatory phase, in some people', 'Cytokines, endothelial injury', 'amber'), [('Lungs', 'Pneumonia, ARDS', 'red'), ('Blood', 'DVT, pulmonary embolism', 'red'), ('Heart', 'Myocarditis, arrhythmia', 'red')]], 'Deterioration, when it occurs, is often about a week after the first symptoms.')
    flow('sata3-respfail', 'From effort to respiratory failure', [('Effort rises', 'Tachypnea, accessory muscles, tripod position', 'green'), ('Respiratory muscles tire', 'Shallow breaths, CO₂ is retained', 'amber'), ('PaCO₂ rises, pH falls', 'Headache, drowsiness, asterixis', 'red'), ('CO₂ narcosis', 'Stupor, coma, respiratory arrest', 'grey')], 'As the muscles tire, the respiratory rate may fall. This is not recovery.')
    flow('sata3-hypoxia', 'Hypoxia over time', [('EARLY: sympathetic response', 'Restlessness, anxiety, tachycardia, tachypnea', 'amber'), ('LATER: organs lack oxygen', 'Confusion, drowsiness, arrhythmia', 'red'), ('LATE: compensation fails', 'Cyanosis, bradycardia, hypotension, coma', 'grey')], 'Brain first, skin colour last.')
def main():
    reuse('real-pe', 'sata3-pe', [('Upright position and oxygen come first, then CT pulmonary angiography and', 'Ventilation continues but perfusion stops: the blood flow is obstructed, not the'), ('anticoagulation.', 'airway.')])
    reuse('real-tension', 'sata3-tension', [('Recognized by assessment, not by X-ray. Needle decompression is immediate,', 'A one-way valve: air enters on inspiration and cannot leave. The pressure falls on'), ('then a chest tube.', 'the heart and great veins, so the blood pressure falls.')])
    reuse('asthma-airway', 'sata3-airway', [('A silent chest is more ominous than a wheeze: call for help immediately.', 'A wheeze needs airflow. A silent chest means that almost no air is moving.')])
    for f in (pleura, vq, ards, neck, flows): f()
if __name__ == '__main__': main()
