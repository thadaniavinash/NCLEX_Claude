"""brain and head drawings for the neurological cases"""
from posekit import *
WHOLE = 'M-126,14 C-138,-44 -96,-94 -20,-98 C50,-102 118,-70 130,-6 C134,24 118,44 92,46 C70,62 20,70 -40,62 C-76,58 -92,40 -86,22 C-100,28 -120,26 -126,14 Z'
LOBE = {'frontal': 'M-140,40 V-110 H-6 C4,-80 -16,-40 -26,2 C-56,8 -76,14 -86,24 Z', 'parietal': 'M-6,-110 C4,-80 -16,-40 -26,2 C10,-4 40,-10 70,2 L92,-10 L84,-110 Z', 'occipital': 'M84,-110 L92,-10 L70,2 L88,60 H150 V-110 Z', 'temporal': 'M-86,24 C-56,8 -16,0 20,-6 C44,-10 60,-2 70,2 L88,60 V80 H-100 Z'}
_n = [0]
def brain(g, cx, cy, k=1, fills=None, extra=''):
    """left side view, front of the brain on the left"""
    f = {'frontal': '#f3d3cd', 'parietal': '#f3d3cd', 'occipital': '#f3d3cd', 'temporal': '#f3d3cd', **(fills or {})}; _n[0] += 1; i = f'br{_n[0]}'
    g.o.append(f'<g transform="translate({cx},{cy}) scale({k})">' + P('M22,56 C30,80 34,96 32,118 H58 C58,92 66,76 72,58 Z', '#ecc7b0', O, 2.6) + P('M46,56 C60,46 112,40 122,52 C128,72 104,90 78,86 C58,84 44,72 46,56 Z', '#e8bcb4', O, 2.6) + P('M54,66 C78,62 100,60 120,62 M58,76 C80,74 98,72 114,72', 'none', '#b98981', 1.6))
    g.o.append(f'<clipPath id="{i}"><path d="{WHOLE}"/></clipPath><g clip-path="url(#{i})">' + ''.join(f'<path d="{LOBE[l]}" fill="{f[l]}" stroke="{f[l]}"/>' for l in LOBE))
    g.o.append(P('M-110,-30 C-96,-44 -84,-30 -92,-14 C-98,2 -82,8 -72,-4 M-86,-62 C-70,-70 -58,-56 -66,-42 C-72,-28 -56,-20 -46,-32 M-50,-86 C-38,-78 -40,-62 -28,-60 M24,-92 C16,-76 34,-66 28,-50 C22,-36 36,-28 46,-38 M66,-84 C56,-70 72,-60 66,-46 M10,-24 C22,-30 28,-20 40,-22 M112,-48 C98,-46 100,-30 110,-26 C120,-20 112,-4 102,-6 M104,16 C94,12 88,22 96,30 M-60,34 C-40,26 -28,38 -10,30 C6,24 20,34 40,26 M-48,50 C-24,42 0,54 28,46 C44,42 54,46 66,40', 'none', '#b98981', 1.9) + P('M-6,-100 C4,-80 -16,-40 -26,2 M-86,22 C-56,8 -16,0 20,-6 C44,-10 58,-4 68,0', 'none', '#8f5f58', 2.6) + extra + '</g>' + P(WHOLE, 'none', O, 3) + '</g>')
def headcut(g, cx, cy, k=1, vent=1, shift=0, kind=None):
    """cross-section of the head seen from the front; the viewer's left is the client's right"""
    g.o.append(f'<g transform="translate({cx},{cy}) scale({k})"><ellipse rx="92" ry="96" fill="{SKIN}" stroke="{O}" stroke-width="2.6"/><ellipse rx="84" ry="88" fill="#efe6d2" stroke="#8a7a5c" stroke-width="2"/><ellipse rx="74" ry="78" fill="#f3d3cd" stroke="{O}" stroke-width="2"/>')
    if vent < 1.5: g.o.append(P('M-72,-22 C-60,-26 -56,-14 -46,-18 M-73,6 C-60,2 -56,14 -46,8 M-66,34 C-54,28 -48,40 -40,34 M72,-22 C60,-26 56,-14 46,-18 M73,6 C60,2 56,14 46,8 M66,34 C54,28 48,40 40,34 M-46,-60 C-38,-50 -44,-42 -34,-38 M46,-60 C38,-50 44,-42 34,-38 M-18,-74 C-14,-62 -22,-56 -14,-48 M18,-74 C14,-62 22,-56 14,-48', 'none', '#b98981', 1.8))
    s = shift; g.o.append(P(f'M0,-78 C{s},-50 {s*1.6},-10 {s},36', 'none', '#8f5f58', 2.4)); v = vent
    g.o.append(P(f'M{s-3},-10 C{s-10*v:.0f},{-34*v**.5:.0f} {s-32*v:.0f},{-34*v**.5:.0f} {s-30*v:.0f},{-14*v**.5:.0f} C{s-24*v:.0f},{-10*v**.3:.0f} {s-12*v:.0f},2 {s-3},2 Z M{s+3},-10 C{s+10*v:.0f},{-34*v**.5:.0f} {s+32*v:.0f},{-34*v**.5:.0f} {s+30*v:.0f},{-14*v**.5:.0f} C{s+24*v:.0f},{-10*v**.3:.0f} {s+12*v:.0f},2 {s+3},2 Z', '#7fb6dd', '#2b6391', 2) + f'<ellipse cx="{s}" cy="16" rx="{3.5*v}" ry="12" fill="#7fb6dd" stroke="#2b6391" stroke-width="1.6"/>')
    if kind == 'epidural': g.o.append(P('M-75,-28 C-56,-20 -40,-4 -42,12 C-44,30 -58,40 -70,38 C-80,16 -80,-8 -75,-28 Z', '#b3262a', '#6e1518', 2) + P('M-86,-2 L-78,2 L-87,8', 'none', O, 3))
    if kind == 'subdural': g.o.append(P('M-22,-76 C-64,-66 -82,-20 -74,24 C-68,44 -56,58 -46,62 C-62,40 -64,4 -56,-22 C-48,-48 -36,-64 -22,-76 Z', '#8d3a3c', '#5a1d20', 2))
    if kind == 'intra': g.o.append(P('M34,-6 C46,-20 62,-10 60,6 C62,22 44,30 34,20 C24,14 24,2 34,-6 Z', '#b3262a', '#6e1518', 2))
    if kind == 'tumour': g.o.append(f'<ellipse cx="42" cy="4" rx="38" ry="36" fill="#a9cfe8" opacity=".75"/>' + P('M42,-16 C54,-20 64,-8 60,4 C66,16 50,26 40,20 C28,22 22,8 30,0 C28,-10 34,-16 42,-16 Z', '#8f6bb0', '#4d3270', 2))
    g.o.append('</g>')
