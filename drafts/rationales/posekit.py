"""Side-view figures in clothes built from joints, same outline style. Original artwork."""
from bodykit import *
def limbs(g, parts, ol=3):
    """parts: [(points, width, colour)] drawn as one shape with a single outline"""
    d = lambda p: 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in p)
    for pts, w, c in parts: g.o.append(f'<path d="{d(pts)}" fill="none" stroke="{O}" stroke-width="{w + 2*ol}" stroke-linecap="round" stroke-linejoin="round"/>')
    for pts, w, c in parts: g.o.append(f'<path d="{d(pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def headside(g, x, y, r=22, rot=0, f=1, hair='#6b4a34', look='M'):
    g.o.append(f'<g transform="translate({x},{y}) rotate({rot}) scale({f*r/22},{r/22})">' + P('M-20,-2 C-22,-22 -4,-26 8,-22 C18,-18 20,-8 19,-2 L23,5 L18,7 C18,14 16,20 8,20 C2,20 -2,18 -6,16 C-14,14 -19,8 -20,-2 Z', SKIN, O, 2.8) + P('M-21,2 C-26,-22 -6,-30 9,-24 C17,-21 18,-15 17,-12 C8,-14 2,-12 -2,-8 C-2,-2 -6,0 -8,-2 C-8,6 -12,12 -16,10 C-20,8 -21,6 -21,2 Z', hair, O, 2) + f'<circle cx="11" cy="-3" r="2" fill="{O}"/>' + P('M11,12 L17,11', 'none', O, 1.8) + P('M-6,0 C-10,-2 -11,5 -6,6', SKIN, O, 1.6) + '</g>')
def person(g, J, top='#5b93b8', pants='#4d5b73', skin=SKIN, shoe='#3b4252', k=1, f=1, far=True, hair='#6b4a34', headrot=0, r=22, short=False):
    """J: head, neck, sh, el, ha, el2, ha2, hip, kn, an, to, kn2, an2, to2 as (x, y)"""
    d = lambda c: {'#5b93b8': '#477999', '#4d5b73': '#3c485c', SKIN: SKIND, '#3b4252': '#2c3240'}.get(c, c)
    if far and 'kn2' in J: limbs(g, [([J['an2'], J['to2']], 11 * k, d(shoe)), ([J['kn2'], J['an2']], 15 * k, d(skin if short else pants)), ([J['hip'], J['kn2']], 21 * k, d(pants))])
    if far and 'el2' in J: limbs(g, [([J['ha2'], J['ha2']], 13 * k, d(skin)), ([J['el2'], J['ha2']], 11 * k, d(skin)), ([J['sh'], J['el2']], 15 * k, d(top))])
    limbs(g, [([J['neck'], ((J['neck'][0] * .45 + J['head'][0] * .55), J['neck'][1] * .45 + J['head'][1] * .55)], 14 * k, skin)])
    limbs(g, [([J['an'], J['to']], 12 * k, shoe), ([J['kn'], J['an']], 17 * k, skin if short else pants), ([J['hip'], J['kn']], 24 * k, pants)])
    limbs(g, [([J['neck'], J['sh'], J['hip']], 34 * k, top)])
    g.o.append(f'<path d="M{J["hip"][0]},{J["hip"][1]} L{J["hip"][0]*.93+J["kn"][0]*.07},{J["hip"][1]*.93+J["kn"][1]*.07}" stroke="{pants}" stroke-width="{26*k}" stroke-linecap="round"/>')
    headside(g, *J['head'], r * k, headrot, f, hair)
    limbs(g, [([J['ha'], J['ha']], 14 * k, skin), ([J['el'], J['ha']], 12 * k, skin), ([J['sh'], J['el']], 17 * k, top)])
def punnett(g, x, y, cols, rows, cells, title=None, sub=None, s=56):
    """cells[r][c] = (text, colour)"""
    if title: g.t(x + 26 + s, y - 34, title, 15.5, True, C['navy'][0], 'middle')
    if sub: g.t(x + 26 + s, y - 17, sub, 13.5, False, SUB, 'middle')
    for c, t in enumerate(cols): g.t(x + 26 + s * c + s / 2, y + 14, t, 17, True, INK, 'middle')
    for r, t in enumerate(rows):
        g.t(x + 12, y + 22 + s * r + s / 2 + 6, t, 17, True, INK, 'middle')
        for c in range(len(cols)): tx, col = cells[r][c]; g.rect(x + 26 + s * c, y + 22 + s * r, s, s, C[col][1], '#667085', 0, 1.5); g.t(x + 26 + s * c + s / 2, y + 22 + s * r + s / 2 + 6, tx, 16.5, True, C[col][0], 'middle')
def key(g, items, y=None, size=14):
    y = y or g.y; x = 20
    for col, t in items: g.rect(x, y, 15, 15, C[col][1], C[col][0], 3, 1.5); g.t(x + 21, y + 12.5, t, size); x += 40 + width(t, size)
    g.y = y + 22
def face(g, x, y, fas):
    g.o.append(f'<g transform="translate({x},{y})">' + P('M0,-86 C48,-86 70,-50 68,-8 C67,34 40,74 0,78 C-40,74 -67,34 -68,-8 C-70,-50 -48,-86 0,-86 Z', SKIN, O, 3) + P('M-70,-10 C-82,-16 -82,18 -66,18 M70,-10 C82,-16 82,18 66,18', SKIN, O, 2.6) + P('M-66,-26 C-64,-70 -36,-94 4,-90 C40,-88 64,-62 66,-28 C52,-58 30,-70 6,-70 C-22,-70 -52,-56 -66,-26 Z', '#7a5a41', O, 2.2))
    w = 13 if fas else 19
    for s in (-1, 1):
        cx = s * 29; g.o.append(P(f'M{cx-w},0 C{cx-w*.4:.0f},{-9} {cx+w*.4:.0f},{-9} {cx+w},0 C{cx+w*.4:.0f},7 {cx-w*.4:.0f},7 {cx-w},0 Z', '#fff', O, 2) + f'<circle cx="{cx}" cy="-1" r="6" fill="#5b4632"/><circle cx="{cx}" cy="-1" r="2.6" fill="#111"/>' + P(f'M{cx-17},-20 C{cx-6},-25 {cx+6},-25 {cx+17},-20', 'none', '#7a5a41', 3))
    g.o.append(P('M-8,26 C-12,32 -4,35 0,32 C4,35 12,32 8,26', 'none', O, 2.2) + ('' if fas else P('M-4,37 V46 M4,37 V46', 'none', SKIND, 3)))
    g.o.append(P('M-18,54 C-8,51 8,51 18,54 C8,56 -8,56 -18,54 Z' if fas else 'M-19,54 C-10,45 -4,45 0,49 C4,45 10,45 19,54 C8,56 -8,56 -19,54 Z', '#d98984', O, 1.6) + P('M-18,54 C-10,63 10,63 18,54', '#e3a09a', O, 1.6) + '</g>')
