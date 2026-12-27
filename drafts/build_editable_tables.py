"""Figures that are really tables become HTML tables the author can edit in the rationale box (user request, 27 Dec 2026).
Also redraws the SVGs with their text inside (metadata) for the studio's "Edit text". Writes drafts/editable_tables_patch.json; "--apply" changes cases-data.js."""
import contextlib, glob, io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, 'rationales'); sys.path.insert(0, R)
import figkit, bank  # noqa: E402
apply = '--apply' in sys.argv; sys.argv = sys.argv[:1]; figkit.done = lambda *a, **k: None; T = {}
for f in sorted(glob.glob(os.path.join(R, 'u1*.py'))):
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'__name__': 'unit', '__file__': f})
T = figkit.TABLES
FIG = re.compile(r'(?:<p><b>[^<]*</b></p>)?<figure[^>]*><a href="files/rationale/([^"]+)\.svg"(?:(?!</figure>).)*?<figcaption[^>]*>(.*?)</figcaption></figure>', re.S)
NOTE = 'Rationale (27 Dec 2026): tables, comparisons and memory aids that were pictures are now real tables you can edit in the rationale box; the wording is the same.'
cases, single = bank.load(); patch = []; n = 0; used = set()
for row, items in (('cases', cases), ('standalone', single)):
    for it in items:
        hit = False
        for i, s in enumerate(it['screens']):
            q = s['question']; b = q.get('explanation') or ''
            def sub(m):
                global n
                if m[1] not in T: return m[0]
                n += 1; used.add(m[1]); return T[m[1]] + (f'<p class="rationale-caption">{m[2]}</p>' if m[2] else '')
            a = FIG.sub(sub, b)
            if a != b: patch.append({'row': row, 'id': it['id'], 'path': ['screens', i, 'question', 'explanation'], 'before': b, 'after': a}); q['explanation'] = a; hit = True
        if hit:
            old = it.get('authorReview'); rev = {'note': (old['note'] + '\n\n' if old else '') + NOTE, 'flaggedAt': (old or {}).get('flaggedAt', '2026-12-27T23:00:00.000Z')}
            patch.append({'row': row, 'id': it['id'], 'path': ['authorReview'], 'before': old, 'after': rev}); it['authorReview'] = rev
json.dump(patch, open(os.path.join(HERE, 'editable_tables_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(n, 'figures became tables in', len(patch), 'changes;', len(T), 'tables, not used:', sorted(set(T) - used))
if apply: bank.save(cases, single)
