"""Realistic drawings for the NCLEX-topic stand-alone questions."""
from realkit import *
from real_c import cols, side
R = random.Random(77)
def airborne():
    g = Real('How far does the infection travel?')
    for k, (y, t, col) in enumerate(((46, 'Droplet: large, heavy, falls within about 2 m', 'blue'), (196, 'Airborne: tiny nuclei float for hours and follow the air', 'red'))):
        g.t(16, y + 14, t, 15, True, C[col][0]); y += 22; g.clip(f'ai{k}', f'M16 {y}h568v112h-568Z'); g.group(f'clip-path="url(#ai{k})"'); g.rect(16, y, 568, 112, '#eef4fa', r=0); g.rect(16, y + 100, 568, 12, '#b8c4d0', r=0)
        g.organ(f'M16 {y + 8}C40 {y + 8} 58 {y + 14} 66 {y + 24}C74 {y + 32} 82 {y + 34} 80 {y + 41}C78 {y + 46} 66 {y + 46} 54 {y + 46}L54 {y + 54}C66 {y + 54} 78 {y + 54} 80 {y + 60}C82 {y + 68} 70 {y + 76} 58 {y + 82}C44 {y + 90} 30 {y + 92} 16 {y + 92}Z', '#d9988c', 'vol', 1.2); g.path(f'M16 {y + 50}H78', st='#5d1f24', w=7)
        if not k:
            for j in range(60): f = R.random() ** .8; x = 92 + f * 235; yy = y + 50 + R.uniform(-16, 16) * (.4 + f) + 52 * f * f; g.organ(ring(x, min(yy, y + 100), R.uniform(3.5, 6.5), R.uniform(3, 5.5), 10, .05, j), '#7fb2dc', 'volxs', .6, ec='#4a7ca8')
            g.path(f'M92 {y + 14}H328M92 {y + 8}v12M328 {y + 8}v12', st='#1d5f9e', w=2); g.t(372, y + 19, 'about 2 m', 14, True, '#1d5f9e', 'middle')
        else:
            for j in range(190): g.circle(92 + 486 * R.random(), y + R.uniform(8, 92), R.uniform(1.1, 2.1), '#a11d1d')
            for a in (170, 300, 430): g.path(f'M{a} {y + 40}q30 -18 60 0t60 0', st='#64748b', w=1.6, op=.7); g.arrow(a + 112, y + 44, a + 122, y + 39, '#64748b', 1.6, 8)
        g.end(); g.rect(16, y, 568, 112, 'none', '#8a97a8', 0, 1.6)
    g.y = 332; g.key(338, [('Droplet precautions', 'Surgical mask and eye protection within 2 m, single room; the door may stay open', 'blue'), ('Airborne precautions', 'Fit-tested N95 respirator, negative-pressure room, door CLOSED; the client wears a surgical mask outside the room', 'red')], 2, False)
    return g.save('real-particles')
def impetigo():
    g = Real('Impetigo: a superficial skin infection'); g.clip('im', 'M16 46H350V290H16Z'); g.group('clip-path="url(#im)"'); g.rect(0, 40, 360, 260, '#f6fafc', r=0)
    g.organ('M0 214H360V300H0Z', '#f2d283', 'vol', 0); g.organ('M0 118H360V220Q300 230 240 218T120 220T0 216Z', '#eab7a6', 'vol', .6); g.organ('M0 88Q60 82 100 88L108 104Q180 112 252 104L262 88Q310 84 360 88V126Q330 138 300 126T240 128T180 130T120 128T60 128T0 126Z', '#d99c84', 'vols', .8)
    g.organ('M96 92C110 60 150 74 180 62C212 56 244 66 264 92C230 110 140 112 96 92Z', '#d9a22e', 'vols', 1.2, ec='#8c6210'); [g.organ(ring(R.uniform(116, 246), R.uniform(72, 92), R.uniform(6, 12), R.uniform(4, 8), 9, .2, j), '#e8bd4d', 'volxs', .6, ec='#a87a1b') for j in range(14)]
    for a in (0, 1, 2): g.tube(f'M{70 + a * 90} 230C{80 + a * 90} 190 {110 + a * 90} 190 {112 + a * 90} 150C{114 + a * 90} 140 {126 + a * 90} 142 {126 + a * 90} 156', 5, '#c8323a', hl=False)
    [g.circle(R.uniform(112, 250), R.uniform(94, 116), 2.3, '#4b2a78') for _ in range(46)]; g.path(ring(180, 124, 120, 32, 14, .05), '#c8242b', op=.32, f='soft'); g.end(); g.rect(16, 46, 334, 244, 'none', '#8a97a8', 1.6); g.num(180, 80, 1, 'amber'); g.num(214, 106, 2, 'purple'); g.num(60, 166, 3, 'red')
    side(g, 366, 54, (('Honey-coloured crust', 'Dried exudate, often around the nose and mouth. Soak and lift it gently before the ointment.', 'amber'), ('Bacteria in the epidermis', 'Staphylococcus aureus or group A Streptococcus enter through a scratch or bite.', 'purple'), ('Dilated vessels', 'Erythema and pruritus: scratching spreads it.', 'red')), 220); g.y = 296
    return g.save('real-impetigo', 'It spreads by hands, towels and toys, not through the air. Dark urine or facial edema weeks later: post-streptococcal glomerulonephritis.')
def syringe():
    g = Real('Same thumb, different pressure')
    for y, h, L, t, col, lab in ((66, 18, 210, '3 mL syringe: narrow barrel, HIGH pressure', 'red', 'about 3 times the pressure'), (182, 34, 230, '10 mL syringe: wide barrel, LOW pressure', 'green', 'gentle flow')):
        g.t(16, y - (4 if h < 20 else 10), t, 15, True, C[col][0]); m = y + 40; g.organ(f'M18 {m - 20}h10v40h-10Z', '#cbd5e1', 'volxs', 1, ec='#64748b'); g.organ(f'M28 {m - 5}H150V{m + 5}H28Z', '#dbe4ee', 'volxs', 1, ec='#64748b'); g.organ(f'M96 {m - h - 6}h7v{2 * h + 12}h-7Z', '#dbe4ee', 'volxs', 1, ec='#64748b')
        g.organ(f'M103 {m - h}H{103 + L}L{115 + L} {m - 5}H{137 + L}V{m + 5}H{115 + L}L{103 + L} {m + h}H103Z', '#eef6fc', 'smooth', 1.6, ec='#64748b'); g.organ(f'M160 {m - h + 2}H{102 + L}L{113 + L} {m - 3}H{136 + L}V{m + 3}H{113 + L}L{102 + L} {m + h - 2}H160Z', '#a9d3ee', 'smooth', .6); g.organ(f'M146 {m - h + 1.5}h15v{2 * h - 3}h-15Z', '#2f3640', 'volxs', .8); [g.path(f'M{178 + j * 18} {m - h}v{7 + 5 * (j % 2 == 0)}', st='#475569', w=1.3) for j in range(int((L - 80) / 18))]
        x = 137 + L; g.tube(f'M{x} {m}C{x + 60} {m} {x + 80} {m + (0 if h > 20 else 0)} 584 {m}', 12, '#dfe7f2', cap='butt')
        for j in range(3 if h > 20 else 5): g.arrow(x + 12 + j * 34, m, x + 34 + j * 34, m, C[col][0], 2.4 if h > 20 else 4, 9)
        if h < 20: g.path(f'M548 {m - 9}l-6 9l10 3l-6 8M556 {m - 12}l8 -10M562 {m - 6}l12 -4M556 {m + 12}l8 10', st='#a11d1d', w=2.4)
        g.t(584, m + 34, lab, 14, True, C[col][0], 'end')
    g.y = 274; return g.save('real-syringe', 'Pressure = force ÷ area. High pressure can rupture the catheter or push a thrombus into the circulation. Flush with 10 mL syringes, push-pause, and stop at resistance.')
def dopamine():
    g = Real('What an antipsychotic does at the synapse')
    for cx, bad in ((150, 0), (450, 1)):
        g.organ(f'M{cx - 24} 40C{cx - 24} 80 {cx - 90} 84 {cx - 88} 122C{cx - 84} 150 {cx + 84} 150 {cx + 88} 122C{cx + 90} 84 {cx + 24} 80 {cx + 24} 40Z', '#e8bfa6', 'vol', 1.2); g.organ(f'M{cx - 104} 222C{cx - 60} 196 {cx + 60} 196 {cx + 104} 222V262H{cx - 104}Z', '#c9b2dc', 'vol', 1.2); q = random.Random(4)
        for j in range(6): x, y = cx - 56 + j * 22, 108 + 12 * (j % 2); g.organ(ring(x, y, 9.5, 9.5, 12, .02), '#f6e3d6', 'volxs', .8); [g.circle(x + a, y + b, 2.2, '#1b6b3a') for a, b in ((-3, -2), (3, -2), (0, 3))]
        [g.circle(cx + q.uniform(-66, 66), q.uniform(152, 186), 3, '#1b6b3a') for _ in range(20)]
        for j in range(5):
            x = cx - 64 + j * 32; y = 206 - (6 if j in (1, 2, 3) else 0); g.organ(f'M{x - 9} {y - 9}L{x - 4} {y - 2}H{x + 4}L{x + 9} {y - 9}V{y + 15}H{x - 9}Z', '#6d4fa0', 'volxs', .8)
            if bad and j != 3: g.organ(f'M{x - 10} {y - 18}H{x + 10}L{x + 5} {y - 5}H{x - 5}Z', '#a11d1d', 'volxs', .8)
            elif not bad or j == 3: g.circle(x, y - 6, 3.4, '#1b6b3a')
    g.num(60, 80, 1, 'grey'); g.num(236, 170, 2, 'green'); g.num(358, 178, 3, 'red'); g.t(150, 284, 'Normal', 16, True, C['green'][0], 'middle'); g.t(450, 284, 'D₂ receptors blocked', 16, True, C['red'][0], 'middle')
    g.key(294, [('Nerve ending', 'Releases dopamine', 'grey'), ('Dopamine', 'Mesolimbic path: too much causes hallucinations. Basal ganglia: needed for smooth movement', 'green'), ('Haloperidol, phenothiazine', 'Fewer hallucinations, but stiffness (EPS). In the hypothalamus: loss of heat control (NMS)', 'red')])
    return g.save('real-dopamine')
ALL = (airborne, impetigo, syringe, dopamine)
if __name__ == '__main__':
    import sys
    for f in ALL:
        if len(sys.argv) < 2 or f.__name__ in sys.argv: print(f())
