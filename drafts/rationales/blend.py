"""Blends the author's reviewed feedback (ChatGPT illustrations and key points) into the live rationales: NEW pictures in place of weaker drawings or at
the end, checked "Clinical point" lines, and one "Exam strategy" line per screen. No word of a rationale is removed (asserted).
A unit script gives  run(name, {key: case id}, PICS, POINT, TIP, sources)  with
PICS = [(case key, screen, old figure or None, new figure, alt, caption or None = keep, heading of a new figure)]; a new figure may be (html,) as is."""
import re, sys, os, json
from figkit import fig, head, p, bank, ROOT
from sakit import strategy
MARK = '<p class="rationale-strategy">'; cp = lambda t: p('<b>Clinical point:</b> ' + t[0].upper() + t[1:])
text = lambda h: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h)).strip()
def run(name, A, PICS, POINT, TIP, sources='', when='2027-01-01T23:30:00.000Z', fixes=()):
    """fixes: [(key, screen, old text, new text)] corrections of an error in a rationale, listed in the review note"""
    cases, single = bank.load(); by = {c['id']: c for c in cases}; patch = []; used = set()
    for k, i in A.items():
        it = by[i]; o = it.get('authorReview'); new = old = 0
        for n, sc in enumerate(it['screens'], 1):
            q = sc['question']; b = a = q['explanation']; assert MARK not in b, (i, n); tail = ''
            for fk, fn, x, y in fixes:
                if (fk, fn) == (k, n): assert a.count(x) >= 1, (k, n, x); a = a.replace(x, y)
            base = a
            for j, (c, s, was, nw, alt, cap, hd) in enumerate(PICS):
                if (c, s) != (k, n): continue
                used.add(j)
                if was:
                    m = [f for f in re.findall(r'<figure.*?</figure>', a, re.S) if f'files/rationale/{was}.svg' in f]; assert len(m) == 1, (k, n, was, len(m)); old += 1
                    c0 = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', m[0], re.S); a = a.replace(m[0], fig(nw, alt, cap if cap is not None else (c0[1] if c0 else '')))
                else: new += 1; tail += (head(hd) if hd else '') + (nw[0] if isinstance(nw, tuple) else fig(nw, alt, cap or ''))
            a += tail + ''.join(cp(t) for t in ([POINT[k, n]] if isinstance(POINT.get((k, n)), str) else POINT.get((k, n), []))) + strategy(TIP[k, n])
            strip = lambda h: text(re.sub(r'<figure.*?</figure>', '', h, flags=re.S)); assert strip(a).startswith(strip(base)), (k, n)
            patch.append({'row': 'cases', 'id': i, 'path': ['screens', n - 1, 'question', 'explanation'], 'before': b, 'after': a}); q['explanation'] = a
        f = [x for x in fixes if x[0] == k]; note = ('Feedback blended with the version you reviewed in ChatGPT: ' + (f'{old} drawing(s) replaced and {new} figure(s) added with your illustrations (labels editable), ' if old or new else '') + 'an “Exam strategy” line on every screen, and new sentences that start with “Clinical point”. '
            + (f'Corrected wording: ' + '; '.join(f'screen {n}: “{text(x)[:120]}” → “{text(y)[:200]}”' for _, n, x, y in f) + '. ' if f else 'No other word of the rationales was changed. ') + 'The questions and answer keys were not changed.' + (' ' + sources if sources else ''))
        rev = {'note': note + ('\n\n' + o['note'] if o and o.get('note') else ''), 'flaggedAt': when}; patch.append({'row': 'cases', 'id': i, 'path': ['authorReview'], 'before': o, 'after': rev}); it['authorReview'] = rev
    left = [j for j in range(len(PICS)) if j not in used]; n = sum(len(by[i]['screens']) for i in A.values()); assert not left and len(TIP) == n and not set(POINT) - set(TIP), (left, len(TIP), n)
    for c, s, was, nw, *_ in PICS: assert isinstance(nw, tuple) or os.path.exists(f'{ROOT}/files/rationale/{nw}.svg'), nw
    out = os.path.join(ROOT, 'drafts', f'blend_{name}_patch.json'); json.dump(patch, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    if '--apply' in sys.argv: bank.save(cases, single)
    print(name, len(A), 'cases', n, 'screens', len(patch), 'changes')
