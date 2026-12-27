"""python3 figcheck.py [file.svg ...]: text that leaves the figure or its box, or runs into another text."""
import glob, html, os, re, sys
from figkit import width, OUT
def check(f):
    s = open(f, encoding='utf-8').read(); W, H = [float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()]; out = []; T = []; R = []
    depth = 0; clean = re.sub(r'<g [^>]*transform.*?</g>', '', s, flags=re.S)
    for m in re.finditer(r'<rect x="([\d.-]+)" y="([\d.-]+)" width="([\d.]+)" height="([\d.]+)"', clean): x, y, w, h = map(float, m.groups()); R.append((x, y, x + w, y + h))
    for m in re.finditer(r'<text ([^>]*)>(.*?)</text>', clean, re.S):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m[1])); t = html.unescape(re.sub('<[^>]*>', '', m[2]))
        if 'transform' in a or 'x' not in a: continue
        z = float(a.get('font-size', 15)); w = width(t, z, a.get('font-weight') in ('700', 'bold')); x = float(a['x']); y = float(a['y'])
        x -= {'middle': w / 2, 'end': w}.get(a.get('text-anchor'), 0); T.append((x, y - z * .74, x + w, y + z * .2, t))
    for i, (x, y, x2, y2, t) in enumerate(T):
        if x < 3 or x2 > W - 3 or y2 > H: out.append(f'OUT  {t!r} {x:.0f}-{x2:.0f}')
        c = [r for r in R if r[0] <= (x + x2) / 2 <= r[2] and r[1] <= (y + y2) / 2 <= r[3]]
        if c:
            r = min(c, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))
            if x < r[0] or x2 > r[2] or y < r[1] - 1 or y2 > r[3] + 2: out.append(f'BOX  {t!r}')
        for r in R:
            if r[0] < (x + x2) / 2 < r[2] and y < r[3] - 1 and y2 > r[3] + .5: out.append(f'EDGE {t!r}')
        for u in T[i + 1:]:
            if min(x2, u[2]) - max(x, u[0]) > 1 and min(y2, u[3]) - max(y, u[1]) > 1.5: out.append(f'HIT  {t!r} x {u[4]!r}')
    return out
if __name__ == '__main__':
    for f in sys.argv[1:] or sorted(glob.glob(OUT + '/*.svg')):
        try: o = check(f)
        except AttributeError: continue
        if o: print(os.path.basename(f)); [print('   ', x) for x in o]
