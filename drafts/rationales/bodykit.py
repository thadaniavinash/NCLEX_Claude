"""Front-view body map with labelled organs, same style as the Parkinson drawing (outline, flat colour). Original artwork."""
from figkit import *
from figkit import _boxh
O, SKIN, SKIND = '#26323f', '#f4d3bb', '#e3b496'
HALF = ('M0,86 C8,86 14,80 15,74 C15,86 17,94 26,99 C44,105 66,107 76,122 C86,142 86,176 92,206 C100,232 106,262 110,288 C120,298 124,318 118,334 C114,346 104,344 101,330 C99,316 98,304 97,292 '
        'C88,262 78,236 74,212 C68,186 64,164 60,146 C60,172 54,192 51,212 C50,232 58,250 60,276 C62,312 58,350 54,388 C54,412 56,440 50,474 C46,498 42,518 40,534 C44,546 56,552 58,560 C58,566 40,568 20,566 C14,560 18,546 18,534 C18,508 16,480 18,452 C18,430 16,408 14,388 C10,352 6,322 2,296 L0,294')
def _mir(d):
    import re
    out = []; x = True
    for tok in re.findall(r'[A-Z]|-?\d+\.?\d*', d):
        if tok.isalpha(): out.append(tok); x = True
        else: out.append(('-' + tok if tok[0] != '-' else tok[1:]) if x else tok); x = not x
    return ' '.join(out)
P = lambda d, f, s=O, w=2, e='': f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{e}/>'
two = lambda d: d + ' ' + _mir(d)
L_LUNG = 'M8,118 C14,112 24,116 32,132 C42,150 44,168 42,182 C34,186 22,180 14,172 C10,160 8,140 8,118 Z'
ORG = {  # svg, anchor on the viewer's left, anchor on the viewer's right
    'brain': (P('M-22,28 C-28,18 -20,6 -10,8 C-4,2 6,2 10,8 C20,6 28,18 22,28 C24,36 12,38 8,34 C2,38 -4,38 -8,34 C-14,38 -24,36 -22,28 Z', '#e9a3ad', '#8d4652', 1.8) + P('M0,6 V34 M-14,14 C-8,14 -8,20 -13,22 M14,14 C8,14 8,20 13,22 M-6,24 C-10,26 -10,30 -6,30 M6,24 C10,26 10,30 6,30', 'none', '#8d4652', 1.3), (-20, 22), (20, 22)),
    'face': ('', (-14, 54), (14, 54)), 'mouth': ('', (-5, 66), (5, 66)), 'eyes': ('', (-11, 47), (11, 47)), 'neck': ('', (-12, 92), (12, 92)),
    'thyroid': (P('M-3,97 C-14,82 -17,96 -12,104 C-6,108 -2,104 0,103 C2,104 6,108 12,104 C17,96 14,82 3,97 Z', '#c8607a', '#74293d', 1.6), (-12, 98), (12, 98)),
    'lungs': (P('M0,96 V118 M0,118 L-12,130 M0,118 L12,130', 'none', '#7d8ca0', 4) + P(two(L_LUNG), '#efaeb0', '#8d4652', 1.8), (-34, 150), (34, 150)),
    'heart': (P('M4,186 C-14,172 -16,154 -4,150 C2,148 6,152 8,156 C12,150 22,150 26,158 C28,170 16,182 4,186 Z', '#c8363c', '#6e1518', 1.8) + P('M4,152 V142 M11,152 C11,142 18,142 20,146', 'none', '#6e1518', 3), (-6, 166), (24, 164)),
    'liver': (P('M-46,196 C-34,184 0,184 20,190 C14,202 -6,204 -18,216 C-30,226 -46,222 -48,210 Z', '#a5543c', '#5c2618', 1.8), (-36, 204), (4, 194)),
    'stomach': (P('M12,186 C10,196 14,200 10,206 C2,212 -4,210 -8,214 C-6,222 6,224 18,220 C36,216 40,200 34,192 C28,184 20,188 18,192 L18,186 Z', '#eab08a', '#8a4f2c', 1.8), (6, 214), (32, 204)),
    'spleen': (P('M40,190 C50,190 52,206 46,214 C38,214 36,200 40,190 Z', '#8a3f63', '#4a1a32', 1.6), (40, 202), (47, 202)),
    'pancreas': (P('M-22,226 C-24,216 -12,214 -2,216 C12,214 24,208 36,212 C34,222 14,224 2,226 C-8,230 -20,234 -22,226 Z', '#eac267', '#8a6416', 1.6), (-16, 224), (30, 215)),
    'kidneys': (P(two('M24,210 C36,206 42,222 38,236 C34,246 24,246 22,236 C26,230 24,222 20,220 C20,214 22,211 24,210 Z'), '#a83f4a', '#5a1820', 1.8) + P(two('M22,232 C16,246 10,258 6,270'), 'none', '#d9a441', 2.2), (-34, 226), (34, 226)),
    'gut': (P('M-34,268 V234 C-34,226 34,226 34,234 V268', 'none', '#8a4f2c', 13) + P('M-34,268 V234 C-34,226 34,226 34,234 V268', 'none', '#e6a68c', 9.5) + P('M-20,246 C-8,240 8,240 20,246 C24,254 -22,252 -20,260 C-8,268 10,266 18,262', 'none', '#8a4f2c', 9) + P('M-20,246 C-8,240 8,240 20,246 C24,254 -22,252 -20,260 C-8,268 10,266 18,262', 'none', '#f0bfa8', 6), (-34, 250), (34, 250)),
    'bladder': (P('M-12,274 C-14,262 14,262 12,274 C10,286 -10,286 -12,274 Z', '#f0d469', '#8a6a16', 1.8), (-10, 274), (10, 274)),
    'uterus': (P('M-14,262 C-10,254 10,254 14,262 C10,272 5,276 4,284 H-4 C-5,276 -10,272 -14,262 Z', '#e08a9c', '#7a2c40', 1.6), (-12, 264), (12, 264)),
    'skin': (''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d0484a" opacity=".8"/>' for x, y, r in ((-87, 200, 3.4), (-90, 214, 2.6), (-83, 210, 2.2), (-93, 228, 3), (87, 200, 3), (91, 218, 3.4), (84, 212, 2.2))), (-90, 214), (90, 214)),
    'hands': (P(two('M97,292 C88,262 78,236 74,212'), 'none', 'none', 0), (-112, 316), (112, 316)),
    'joints': (''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d0484a" opacity=".45"/>' for x, y, r in ((-35, 404, 15), (35, 404, 15), (-83, 214, 10), (83, 214, 10), (-103, 288, 8), (103, 288, 8))), (-35, 404), (35, 404)),
    'muscle': (P(two('M16,310 C26,300 48,304 52,320 C54,350 46,378 34,384 C22,376 14,340 16,310 Z'), '#d9797a', '#8d3b3c', 1.6) + P(two('M26,312 C28,340 30,360 33,378 M38,310 C42,336 40,358 36,376'), 'none', '#f2b9b4', 1.6), (-36, 340), (36, 340)),
    'bones': (P(two('M27,304 C32,300 40,304 38,312 L36,382 C44,388 42,396 34,396 C26,396 24,388 30,382 Z'), '#f6ecd6', '#8a7a5c', 1.6), (-34, 350), (34, 350)),
    'vessels': (P(two('M4,232 C6,262 22,284 28,306 C34,350 32,396 34,430 C34,470 30,500 30,528'), 'none', '#c8363c', 4), (-33, 440), (33, 440)),
    'legs': ('', (-36, 470), (36, 470)), 'feet': ('', (-38, 556), (38, 556)),
    'nerves': (P(two('M3,232 C10,262 24,284 30,306 C38,350 36,396 38,430 C38,470 32,500 32,528 M30,306 C22,340 26,370 26,400'), 'none', '#d99a1f', 2.6), (-37, 440), (37, 440)),
    'spine': (P('M0,96 V262', 'none', '#8a7a5c', 9) + P('M0,96 V262', 'none', '#f6ecd6', 6) + ''.join(P(f'M-6,{y} H6', 'none', '#8a7a5c', 1.6) for y in range(104, 262, 9)), (-4, 130), (4, 130)),
    'marrow': (P(two('M27,304 C32,300 40,304 38,312 L36,382 C44,388 42,396 34,396 C26,396 24,388 30,382 Z'), '#f6ecd6', '#8a7a5c', 1.6) + P(two('M33,314 L33,382'), 'none', '#c8363c', 4), (-34, 350), (34, 350)),
    'nodes': (''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#6aa86f" stroke="#2b6b36" stroke-width="1.5"/>' for x, y in ((-16, 92), (16, 92), (-54, 146), (54, 146), (-14, 292), (14, 292), (0, 150), (0, 236))), (-54, 146), (54, 146)),
    'adrenals': (P(two('M22,208 C26,200 36,200 38,208 C34,211 26,211 22,208 Z'), '#e8a13a', '#8a5200', 1.6), (-32, 205), (32, 205)),
    'testes': ('', (-6, 296), (6, 296)), 'chest': ('', (-30, 140), (30, 140)), 'body': ('', (-44, 226), (44, 226)), 'abdomen': ('', (-34, 240), (34, 240)), 'arm': ('', (-84, 180), (84, 180)),
}
def body(g, cx, y, k, organs, hair='#6b5a4e'):
    d = HALF; full = d + ' ' + _mir(d)
    g.o.append(f'<g transform="translate({cx},{y}) scale({k})">')
    if organs is not None:
        g.o.append(P(d + ' L0,86 Z', SKIN, 'none', 0) + P(_mir(d) + ' L0,86 Z', SKIN, 'none', 0) + P('M0,86 V294', 'none', SKIN, 2) + P(full, 'none', O, 3))
        sh = 'M0,258 H58 C61,276 62,300 60,330 C46,336 24,336 10,330 C6,318 3,304 0,298'
        op = .35 if {'bladder', 'gut', 'uterus', 'muscle', 'bones', 'marrow', 'vessels', 'nerves', 'joints'} & set(organs) else 1
        g.o.append(f'<g opacity="{op}">'); g.o.append(P(sh + ' Z', '#8fabc4', 'none', 0) + P(_mir(sh) + ' Z', '#8fabc4', 'none', 0) + P(sh + ' ' + _mir(sh), 'none', O, 2.4) + P('M0,298 L0,300', 'none', O, 3)); g.o.append('</g>')
        g.o.append(P('M0,0 C26,0 36,18 34,40 C33,62 20,84 0,86 C-20,84 -33,62 -34,40 C-36,18 -26,0 0,0 Z', SKIN, O, 3) + P(two('M34,40 C40,36 42,46 38,54 C36,58 33,57 32,54'), SKIN, O, 2.2))
        if 'brain' not in organs: g.o.append(P('M-35,40 C-40,8 -24,-6 0,-6 C24,-6 40,8 35,40 C31,30 28,22 20,18 C6,22 -12,22 -22,17 C-28,22 -31,30 -35,40 Z', hair, O, 2.2))
        g.o.append(P(two('M7,43 C10,40 15,40 18,43'), 'none', hair, 2.4) + f'<circle cx="-12" cy="49" r="2.6" fill="{O}"/><circle cx="12" cy="49" r="2.6" fill="{O}"/>' + P('M0,50 C-3,56 -3,59 1,59 M-8,69 C-3,72 3,72 8,69', 'none', O, 1.8))
        for o in ('spine', 'lungs', 'kidneys', 'adrenals', 'pancreas', 'spleen', 'liver', 'stomach', 'gut', 'uterus', 'bladder', 'heart'):
            if o in organs: g.o.append(ORG[o][0])
        for o in organs:
            if o not in ('spine', 'lungs', 'kidneys', 'adrenals', 'pancreas', 'spleen', 'liver', 'stomach', 'gut', 'uterus', 'bladder', 'heart'): g.o.append(ORG[o][0])
    g.o.append('</g>')
def bodymap(name, title, left, right, foot=None, show=(), k=.86):
    """left / right: (organ, heading, text, colour) from top to bottom; show: organs drawn without a label"""
    g = Svg(title); top = g.y + 8; H = 566 * k; cx = W / 2; bw = 186
    organs = list(dict.fromkeys([i[0] for i in left + right] + list(show)))
    def place(items, side):
        hs = [_boxh(h, t, bw, 15, 13.5) - 6 for _, h, t, _ in items]; want = [top + ORG[o][1 if side < 0 else 2][1] * k - h / 2 for (o, *_), h in zip(items, hs)]; ys = []; y = g.y
        for w, h in zip(want, hs): y = max(y, w); ys.append(y); y += h + 8
        over = y - 8 - max(top + H, 0); i = len(ys) - 1
        if over > 0:
            lim = top + H
            for j in range(len(ys) - 1, -1, -1): ys[j] = min(ys[j], lim - hs[j]); lim = ys[j] - 8
            if ys[0] < g.y: s = g.y - ys[0]; ys = [v + s for v in ys]
        return hs, ys
    L, R_ = place(left, -1), place(right, 1); body(g, cx, top, k, organs)
    bot = top + H
    for items, (hs, ys), side in ((left, L, -1), (right, R_, 1)):
        for (o, h, t, col), hh, y in zip(items, hs, ys):
            st, li, bo = C[col]; x = 12 if side < 0 else W - 12 - bw; a = ORG[o][1 if side < 0 else 2]; ax, ay = cx + a[0] * k, top + a[1] * k; ex = x + bw if side < 0 else x
            g.line(f'M{ex:.0f},{y + hh/2:.0f} L{ax:.0f},{ay:.0f}', O, 1.5); g.circle(ax, ay, 4, O); g.rect(x, y, bw, hh, li, bo); yy = g.para(x + 10, y + 5, h, bw - 18, 15, True, st)
            if t: g.para(x + 10, yy + 1, t, bw - 18, 13.5, False, SUB)
            bot = max(bot, y + hh)
    g.y = bot; return g.save(name, foot)
