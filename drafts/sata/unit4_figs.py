"""Drawings of the Unit 4 SATA set (files/rationale/sata4-*.svg). Pathophysiology only."""
from unit2_figs import reuse, flow  # noqa: F401  (also sets the path to drafts/rationales)
from realkit import *
AB = '#2b6cb0'
def ab(g, x, y, rot=0, k=1, col=AB):
    """an antibody (Y); the stem points down when rot is 0"""
    g.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot}) scale({k})">'); g.path('M0 15V0L-9 -11M0 0L9 -11', st='#fff', w=7); g.path('M0 15V0L-9 -11M0 0L9 -11', st=col, w=4); g.end()
def neut(g, x, y, r=17, rx=None, rot=0):
    """a neutrophil: pale granular cell with a segmented nucleus"""
    g.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot})">'); g.ell(0, 0, rx or r, r, '#f6e9f4', '#8b6a93', 1.3)
    for a, b in ((-6, -3), (1, 4), (7, -3)): g.ell(a * r / 17, b * r / 17, 5.2 * r / 17, 4.4 * r / 17, 'url(#nucg)')
    g.path(f'M{-5 * r / 17:.1f} {-1 * r / 17:.1f}L{1 * r / 17:.1f} {4 * r / 17:.1f}L{6 * r / 17:.1f} {-2 * r / 17:.1f}', st='#5b3a8c', w=2); g.end()
def bact(g, x, y, rot=0): g.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot})">'); g.rect(-8, -3.6, 16, 7.2, '#5f9e4b', '#2f5d22', 3.6, 1); g.end()
def endo(g, x0, w, y, sgn, gap):
    a, b = x0 + gap / 2, x0 + w - gap / 2; m = (a + b) / 2
    g.organ(f'M{a:.0f} {y - sgn * 5}L{b:.0f} {y - sgn * 5}L{b:.0f} {y + sgn * 5}Q{m + w * .2:.0f} {y + sgn * 11} {m:.0f} {y + sgn * 11}Q{m - w * .2:.0f} {y + sgn * 11} {a:.0f} {y + sgn * 5}Z', '#e0978c', 'volxs', .9); g.ell(m, y + sgn * 2, 13, 4, 'url(#nucg)')
def inflam():
    g = Real('Acute inflammation in the microcirculation'); q = random.Random(7); y0, H = 46, 296; a, b = y0 + 46, y0 + 146
    g.clip('inf', f'M16 {y0}h568v{H}h-568Z'); g.group('clip-path="url(#inf)"'); g.rect(16, y0, 568, H, '#f9ddd0', r=0); g.rect(16, b, 568, H, '#f5cdbf', r=0)
    for m in range(22): x = q.uniform(0, 560); y = q.uniform(y0 + 4, a - 14) if m < 6 else q.uniform(b + 16, y0 + H); g.path(f'M{x:.0f} {y:.0f}q34 -12 78 6', st='#dfa894', w=3, op=.6)
    g.rect(16, a, 568, b - a, '#f4b8ae', r=0)
    for m in range(6): endo(g, 2 + m * 100, 100, a, 1, 2); endo(g, 2 + m * 100, 100, b, -1, 26 if m in (2, 3, 4) else 12 if m == 1 else 3)
    for m in range(12): g.rbc(34 + m * 48, a + 32 + q.uniform(-9, 9), 11, q.uniform(-30, 30))
    neut(g, 78, b - 28, 16); g.path(f'M104 {b - 38}q20 -10 38 2', st='#5b3a8c', w=2.4); g.arrow(138, b - 40, 146, b - 33, '#5b3a8c', 2.4, 9); neut(g, 172, b - 22, 14, 19)
    g.raw(f'<g transform="translate(302 {b})">'); g.path('M-22 -24C-20 -36 20 -36 22 -24C22 -12 7 -8 6 0C6 10 24 12 22 26C20 38 -20 38 -22 26C-23 12 -6 10 -6 0C-7 -8 -22 -12 -22 -24Z', '#f6e9f4', '#8b6a93', 1.3); [g.ell(x, y, 6, 5, 'url(#nucg)') for x, y in ((-9, -22), (5, -21), (0, 22))]; g.end()
    for x, y in ((400, 238), (446, 290), (338, 302)): neut(g, x, y, 17, rot=20)
    for _ in range(13): bact(g, q.uniform(478, 566), q.uniform(b + 44, y0 + H - 14), q.uniform(0, 180))
    bact(g, 432, 302, 30); bact(g, 455, 300, 80); bact(g, 448, 278, 10)
    for x in (202, 402, 502): g.arrow(x, b - 14, x, b + 26, '#1d5f9e', 3, 11)
    for _ in range(18): g.circle(q.uniform(180, 470), q.uniform(b + 16, y0 + H - 10), 3, '#e0a72c', '#8a6312', .7)
    g.organ(ring(92, 262, 42, 27, 16, .08, 4), '#e9d3ee', 'vols', 1.1, ec='#7c5a8a'); g.ell(92, 262, 13, 10, 'url(#nucg)')
    for _ in range(26):
        t = q.uniform(0, 6.28); r = q.uniform(.45, .85); g.circle(92 + 42 * r * math.cos(t), 262 + 27 * r * math.sin(t), 2.6, '#6d3f86')
    for _ in range(14): g.circle(q.uniform(122, 176), q.uniform(204, 250), 2.4, '#6d3f86')
    g.end(); g.rect(16, y0, 568, H, 'none', '#8a97a8', 0, 1.6)
    for x, y, n, c in ((92, 306, 1, 'purple'), (34, a + 74, 2, 'navy'), (226, b + 36, 3, 'blue'), (338, b + 38, 4, 'red'), (476, 316, 5, 'green')): g.num(x, y, n, c)
    g.key(y0 + H + 14, [('Mast cell releases histamine', 'With prostaglandins and bradykinin', 'purple'), ('Vasodilation', 'More blood: erythema and heat', 'navy'), ('Endothelial gaps', 'Fluid and protein leak: edema, pressure, pain', 'blue'), ('Neutrophils emigrate', 'Roll, adhere and squeeze through the wall', 'red'), ('Phagocytosis', 'Chemotaxis leads them to the bacteria (green)', 'green')], 3)
    return g.save('sata4-inflam', 'First the vessels (dilate, leak), then the cells (emigrate, ingest).')
def healing():
    g = Real('Healing by primary and by secondary intention'); W2 = 277
    for r, lab in enumerate(('Days 3 to 7', 'Weeks later')):
        for c in (0, 1):
            x = 16 + c * (W2 + 14); y = 74 + r * 186; h = 150; m = x + W2 / 2; g.clip(f'h{r}{c}', f'M{x} {y}h{W2}v{h}h-{W2}Z'); g.group(f'clip-path="url(#h{r}{c})"'); g.rect(x, y, W2, h, '#fff', r=0)
            g.organ(f'M{x - 9} {y + 30}H{x + W2 + 9}V{y + 112}H{x - 9}Z', '#f0b7a6', 'vols', 0.6); g.rect(x, y + 110, W2, 44, '#f3d98a', '#c9a54a', 0, 1)
            for k in range(9): g.ell(x + 16 + k * 31, y + 130, 15, 12, '#f8e4a4', '#d4b35a', 1)
            tp, bt = ((5, 3) if c == 0 else (78, 48)) if r == 0 else ((2, 1.5) if c == 0 else (26, 18)); col = '#c9453c' if r == 0 else '#f7e3da'; top = y + 30
            if c: g.organ(f'M{m - tp} {top}C{m - tp + 6} {y + 70} {m - bt} {y + 92} {m - bt + 10} {y + 104}H{m + bt - 10}C{m + bt} {y + 92} {m + tp - 6} {y + 70} {m + tp} {top}Q{m} {top + (30 if r == 0 else 10)} {m - tp} {top}Z', col, 'vols', 1)
            else: g.organ(f'M{m - tp} {top - 4}L{m - bt} {y + 108}H{m + bt}L{m + tp} {top - 4}Z', col, None or 'volxs', .8)
            ep = '#c98a63'
            def skin(x1, x2, dy=0): g.path(f'M{x1} {top + dy}H{x2}', st=ep, w=11); g.path(f'M{x1} {top - 5 + dy}H{x2}', st='#8f5a3a', w=1.6)
            if c and r == 0:
                skin(x - 6, m - tp + 8); skin(m + tp - 8, x + W2 + 6)
                q = random.Random(3)
                for k in range(9): a0 = m - 50 + k * 12.5; g.path(f'M{a0} {y + 102}q{q.uniform(-7, 7):.0f} -16 {q.uniform(-4, 4):.0f} -34', st='#8f1d1d', w=2.4)
                g.arrow(m - tp + 12, top - 16, m - tp + 42, top - 16, '#8f5a3a', 2.6, 9); g.arrow(m + tp - 12, top - 16, m + tp - 42, top - 16, '#8f5a3a', 2.6, 9)
            elif c: skin(x - 6, m - 30); skin(m + 30, x + W2 + 6); g.path(f'M{m - 30} {top}Q{m} {top + 15} {m + 30} {top}', st='#dba98a', w=8); [g.arrow(m + s * 92, y + 76, m + s * 44, y + 76, '#1d5f9e', 3, 11) for s in (-1, 1)]; [g.path(f'M{m - 16} {y + 58 + k * 11}q16 7 32 0', st='#c58f7c', w=1.8) for k in range(4)]
            else:
                skin(x - 6, x + W2 + 6)
                if r == 0: [g.path(f'M{m - 13} {top + 2 + j * 0}C{m - 15} {y + 62} {m + 15} {y + 62} {m + 13} {top + 2}', st='#26406b', w=2.2) for j in (0,)]; g.path(f'M{m - 13} {top - 6}H{m + 13}', st='#26406b', w=2.6)
                else: g.path(f'M{m} {top - 4}V{y + 104}', st='#fff3ec', w=3)
            g.end(); g.rect(x, y, W2, h, 'none', '#8a97a8', 0, 1.6)
            g.num(x + W2 - 20, y + 20 if not (c and r == 0) else y + 130, [[1, 2], [3, 4]][r][c], ['green', 'red'][c] if r == 0 else ['green', 'blue'][c]); 
        g.t(16, 74 + r * 186 + 168, lab, 14.5, True)
    g.t(16, 62, 'Primary: edges together', 15.5, True, C['green'][0]); g.t(307, 62, 'Secondary: edges apart', 15.5, True, C['red'][0])
    g.key(74 + 372, [('Small clot, little granulation tissue', 'The epithelium bridges the gap within days', 'green'), ('Large defect fills from the base', 'Red granulation tissue: new capillaries, fibroblasts', 'red'), ('Thin scar', 'Low risk of infection', 'green'), ('Contraction, wide scar', 'Myofibroblasts pull the edges inward', 'blue')], 2)
    return g.save('sata4-healing', 'The phases are the same. The size of the defect makes the difference.')
def hyper():
    g = Real('The four types of hypersensitivity'); w, h = 277, 176
    for k, (t, c) in enumerate((('Type I: IgE on mast cells', 'purple'), ('Type II: antibody on a cell', 'red'), ('Type III: immune complexes', 'blue'), ('Type IV: T cells, no antibody', 'green'))):
        x = 16 + (k % 2) * (w + 14); y = 70 + (k // 2) * 300; g.t(x, y - 10, t, 15.5, True, C[c][0]); g.clip(f'hy{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#hy{k})"'); g.rect(x, y, w, h, '#fdf3ee', r=0); cx, cy = x + w / 2, y + h / 2; q = random.Random(k + 2)
        if k == 0:
            cx -= 30
            for a in (-17, 17, 62, 104, 146, 188, 230, 276): ab(g, cx + 75 * math.cos(math.radians(a)), cy + 66 * math.sin(math.radians(a)), a + 90, .95)
            g.organ(ring(cx, cy, 58, 50, 18, .05, 3), '#e9d3ee', 'vols', 1.2, ec='#7c5a8a'); g.ell(cx, cy, 18, 15, 'url(#nucg)')
            for _ in range(38): t0 = q.uniform(0, 6.28); r = q.uniform(.46, .88); g.circle(cx + 58 * r * math.cos(t0), cy + 50 * r * math.sin(t0), 3, '#6d3f86')
            g.circle(cx + 97, cy, 10, '#e59a2f', '#8a5510', 1.2)
            for _ in range(20): g.circle(q.uniform(cx + 102, x + w - 8), q.uniform(y + h - 58, y + h - 12), 3, '#6d3f86')
            g.arrow(cx + 46, cy + 52, cx + 92, cy + 62, '#5b3a8c', 3, 11)
        if k == 1:
            for a in range(20, 380, 60): ab(g, cx - 30 + 74 * math.cos(math.radians(a)), cy + 58 * math.sin(math.radians(a)), a - 90, .95)
            g.ell(cx - 30, cy, 56, 42, 'url(#rbc)', '#7d1717', 1.2); g.path(f'M{cx + 8} {cy - 26}l10 10l-8 9l12 9l-9 10l8 9', st='#fff', w=3.4)
            for _ in range(16): g.circle(q.uniform(cx + 56, x + w - 10), q.uniform(y + 26, y + h - 16), 3.6, '#c23a31', '#7d1717', .6)
        if k == 2:
            b = y + 124; g.rect(x, y, w, b - y, '#f7cfc9', r=0); [endo(g, x - 20 + m * 80, 80, b, -1, 4 if m != 2 else 20) for m in range(5)]; g.rect(x, b + 8, w, 7, '#a9744f', None, 0)
            for px, py in ((x + 40, y + 34), (x + 148, b - 18), (x + 166, b - 32), (x + 132, b - 32), (x + 62, b - 24)): g.circle(px, py, 6, '#e59a2f', '#8a5510', 1.1); ab(g, px + 13, py + 2, 90, .62); ab(g, px - 13, py - 1, -90, .62)
            neut(g, x + 222, b - 42, 21); [g.circle(q.uniform(x + 180, x + 212), q.uniform(b - 34, b - 8), 2.6, '#a11d1d') for _ in range(9)]
        if k == 3:
            b = y + 46; g.rect(x, y, w, 46, '#dca57f', None, 0); g.path(f'M{x} {y + 8}H{x + w}', st='#8f5a3a', w=4)
            for m in range(7): g.circle(x + 60 + m * 25, y + 20 + (m % 2) * 9, 4, '#e59a2f', '#8a5510', 1)
            for m in range(4): g.ell(x + 84 + m * 36, b - 4, 14, 7, '#eaf5fb', '#6c8ba3', 1)
            for px, py in ((x + 44, b + 44), (x + 84, b + 78), (x + 48, b + 104)): g.cell(px, py, 15, nr=.68)
            g.organ(ring(x + 206, b + 68, 44, 34, 14, .12, 5), '#cfe3d2', 'vols', 1.2, ec='#4e7a5a'); g.ell(x + 212, b + 70, 15, 11, 'url(#nucg)'); [g.circle(q.uniform(x + 104, x + 150), q.uniform(b + 40, b + 100), 2.6, '#0f6b66') for _ in range(12)]; g.arrow(x + 108, b + 70, x + 156, b + 70, '#0f6b66', 3, 11)
        g.end(); g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6)
        for (hd, tx), yy in zip((('What happens', ['Allergen links two IgE antibodies; histamine is released.', 'IgG or IgM binds to the cell; complement lyses it.', 'Complexes deposit in vessels; neutrophils cause damage.', 'Sensitized T cells release cytokines; macrophages respond.'][k]), ('Onset', ['minutes', 'minutes to hours', 'days to weeks (often 7 to 10 days)', '24 to 72 hours'][k])), (y + h + 8, y + h + 48)):
            if hd == 'Onset': g.t(x, yy + 14, 'Onset: ' + tx, 14, True, C[c][0])
            else: g.para(x, yy, tx, w, 13.5, False, '#334155')
    g.y = 70 + 300 + h + 72; return g.save('sata4-hyper', 'Types I to III need antibodies. Type IV needs T lymphocytes, which is why it is slow.')
def hashi():
    g = Real('Hashimoto thyroiditis under the microscope'); w, h = 277, 200
    for k, (t, c) in enumerate((('Normal thyroid', 'green'), ('Hashimoto thyroiditis', 'red'))):
        x, y = 16 + k * (w + 14), 70; q = random.Random(4); g.t(x, 60, t, 15.5, True, C[c][0]); g.clip(f'ha{k}', f'M{x} {y}h{w}v{h}h-{w}Z'); g.group(f'clip-path="url(#ha{k})"'); g.rect(x, y, w, h, '#f6d9dd' if not k else '#ead9ea', r=0)
        F = [(48, 48, 42, 36), (138, 40, 40, 32), (228, 52, 42, 40), (54, 140, 44, 44), (150, 126, 44, 42), (240, 148, 36, 44)] if not k else [(44, 46, 26, 22), (236, 156, 28, 24), (220, 40, 20, 17)]
        L = []
        if k:
            while len(L) < 330:
                px, py = q.uniform(0, w), q.uniform(0, h)
                if all(((px - a) / (rx + 9)) ** 2 + ((py - b) / (ry + 9)) ** 2 > 1 for a, b, rx, ry in F): L.append((px, py))
            for px, py in L: g.circle(x + px, y + py, 4.1, '#5b3a8c', '#3a2560', .6)
            g.ell(x + 128, y + 108, 36, 30, '#cdb4dc', '#7c5a9c', 1.2, op=.88); [g.circle(x + 128 + q.uniform(-22, 22), y + 108 + q.uniform(-18, 18), 3.4, '#8a67ad') for _ in range(20)]
        for a, b, rx, ry in F:
            g.ell(x + a, y + b, rx, ry, '#e8a9b4', '#9c5565', 1.1); g.ell(x + a, y + b, rx - 9, ry - 9, '#f2a7a0' if not k else '#f6c9c0', '#c46f6a', .8); n = int((rx + ry) / 3.4)
            for m in range(n): t0 = 6.283 * m / n; g.ell(x + a + (rx - 4.6) * math.cos(t0), y + b + (ry - 4.6) * math.sin(t0), 2.9, 2.9, 'url(#nucg)')
        g.end(); g.rect(x, y, w, h, 'none', '#8a97a8', 0, 1.6)
        for px, py, n, c in (((54, 140, 1, 'green'),) if not k else ((44, 46, 4, 'amber'), (74, 150, 2, 'purple'), (128, 108, 3, 'navy'))): g.num(x + px, y + py, n, c)
    g.key(286, [('Large follicles', 'Full of colloid, in which the hormone is stored', 'green'), ('Lymphocytes', 'T and B cells fill the gland', 'purple'), ('Germinal centre', 'B cells make antibodies to thyroid peroxidase', 'navy'), ('Few, small follicles', 'Less T₄ and T₃, so the TSH rises', 'amber')], 2)
    return g.save('sata4-hashi', 'The gland becomes larger (goitre) while it makes less hormone.')
def course():
    g = Real('Untreated HIV infection over time'); x0, x1, y0, y1 = 62, 536, 62, 292; X = lambda v: x0 + (x1 - x0) * v; Y = lambda v: y1 - (y1 - y0) * v / 1200
    for a, b, t, c in ((0, .2, 'Acute', 'amber'), (.2, .72, 'Clinical latency', 'green'), (.72, 1, 'AIDS', 'red')): g.rect(X(a), y0, X(b) - X(a), y1 - y0, C[c][1], None, 0); g.t((X(a) + X(b)) / 2, y0 + 18, t, 14.5, True, C[c][0], 'middle')
    for v in (0, 200, 500, 1000): g.t(x0 - 8, Y(v) + 5, str(v), 13.5, False, '#334155', 'end'); g.line(f'M{x0 - 4} {Y(v)}H{x0}', '#667085', 1.2)
    g.path(f'M{x0} {Y(200)}H{x1}', st='#a11d1d', w=1.6, dash='6 5'); g.path(f'M{x0} {y0}V{y1}H{x1}V{y0}', st='#667085', w=1.4)
    cd = [(0, 1000), (.05, 860), (.1, 480), (.16, 620), (.22, 660), (.4, 530), (.58, 370), (.72, 200), (.85, 80), (1, 20)]; vl = [(0, 20), (.04, 250), (.085, 930), (.14, 520), (.21, 250), (.4, 230), (.58, 290), (.72, 440), (.85, 740), (1, 960)]
    g.path(smooth([(X(a), Y(b)) for a, b in cd]), st='#1d5f9e', w=3.6); g.path(smooth([(X(a), Y(b)) for a, b in vl]), st='#a11d1d', w=3.6)
    for a, t in ((.1, 'weeks'), (.46, 'about 8 to 10 years'), (.86, 'later')): g.t(X(a), y1 + 19, t, 13.5, False, '#334155', 'middle')
    g.t(16, 52, 'CD4⁺ cells/µL', 13.5, True, '#1d5f9e'); g.t(584, 52, 'Viral load', 13.5, True, '#a11d1d', 'end')
    g.t(X(.29), Y(680), 'CD4⁺ count', 14.5, True, '#1d5f9e'); g.t(X(.24), Y(310), 'Viral load', 14.5, True, '#a11d1d')
    g.key(y1 + 34, [('Acute infection', 'Very high viral load: mononucleosis-like illness, highly contagious', 'amber'), ('Clinical latency', 'Few symptoms, but CD4⁺ cells are destroyed every day', 'green'), ('AIDS', 'CD4⁺ below 200 cells/µL or an AIDS-defining illness', 'red')], 3, False)
    return g.save('sata4-hivcourse', 'As the viral load rises, the CD4⁺ count falls. No symptoms does not mean no disease.')
def flows():
    flow('sata4-tests', 'Why the CRP and the ESR rise', [('Macrophages in the injured tissue', 'Release interleukin-1, interleukin-6 and TNF', 'purple'), ('Interleukin-6 reaches the liver', 'The liver makes acute-phase proteins', 'blue'), [('C-reactive protein (CRP)', 'Coats bacteria (opsonin); rises within hours', 'amber'), ('Fibrinogen', 'Red blood cells stack and sink faster: the ESR rises', 'red')]], 'CRP is fast to rise and fast to fall. The ESR is slower. Neither shows where or why.')
    flow('sata4-fever', 'From local injury to systemic manifestations', [('Cytokines enter the blood', 'Interleukin-1, interleukin-6, TNF', 'purple'), [('Hypothalamus', 'PGE₂ raises the set point: fever, chills', 'red'), ('Brain', 'Malaise, somnolence, anorexia', 'blue'), ('Bone marrow and liver', 'Leukocytosis, high CRP', 'amber')]], 'Local signs come from the vessels at the site. Systemic signs come from cytokines in the blood.')
    flow('sata4-anaph', 'Anaphylaxis: one release, many organs', [('Re-exposure to the allergen', 'IgE is already on the mast cells', 'purple'), ('Histamine, leukotrienes, tryptase', 'Released throughout the body within minutes', 'red'), [('Smooth muscle contracts', 'Wheeze, cramps, vomiting', 'blue'), ('Vessels dilate and leak', 'Hypotension, tachycardia, angioedema, urticaria', 'amber')], ('Shock and airway obstruction', 'Stridor is upper airway; wheeze is lower airway', 'grey')], 'The pulse is fast and the skin is warm at first: this is distributive shock.')
    flow('sata4-contact', 'Allergic contact dermatitis: two meetings', [('FIRST contact: sensitization', 'Langerhans cells carry the allergen to a lymph node', 'blue'), ('Memory T cells form', 'No rash during the 1 to 2 weeks or longer that this takes', 'purple'), ('NEXT contact: elicitation', 'Memory T cells return to the skin and release cytokines', 'amber'), ('Rash 24 to 72 hours later', 'Pruritus, erythema, vesicles in the shape of the contact', 'red')], 'The first contact is silent. The second contact itches.')
    flow('sata4-tolerance', 'How self-tolerance is lost', [('Genetic susceptibility', 'HLA variants, female sex', 'purple'), ('Environmental trigger', 'Infection, ultraviolet light, smoking, some medications', 'amber'), ('Self-reactive lymphocytes escape control', 'Regulatory T cells fail', 'red'), [('Organ specific', 'Thyroid, CNS, pancreas', 'blue'), ('Systemic', 'Skin, joints, kidneys, blood', 'teal')]], 'Genes load the system; the environment triggers it.')
    flow('sata4-thyroid', 'Why the TSH is high when the thyroid fails', [('Lymphocytes destroy thyroid follicles', 'Antibodies to thyroid peroxidase (TPO)', 'purple'), ('Free T₄ falls', 'The metabolic rate falls', 'blue'), ('The pituitary loses its negative feedback', 'TSH rises', 'amber'), ('The remaining tissue is stimulated', 'Goitre, but not enough hormone', 'red')], 'Low T₄ with a high TSH: the problem is in the thyroid (primary hypothyroidism).')
def main():
    reuse('real-myelin', 'sata4-myelin', [('plan activity for the morning', 'weakness grows with effort')])
    for f in (inflam, healing, hyper, hashi, course, flows): f()
if __name__ == '__main__': main()
