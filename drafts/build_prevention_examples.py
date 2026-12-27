"""Prevention figure of NURS 1017 Unit 1 Case Studies 1 to 3, screen 4: specific clinical examples per level (user request, 27 Dec 2026).
Takes the new additions from rationales/u1017_1.py and writes drafts/prevention_examples_patch.json; "--apply" also changes cases-data.js."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'rationales'))
import figkit, bank  # noqa: E402
apply = '--apply' in sys.argv; sys.argv = sys.argv[:1]; figkit.done = lambda *a, **k: None
import types; src = open(os.path.join(HERE, 'rationales', 'u1017_1.py'), encoding='utf-8').read()  # noqa: E401
exec(compile(src, 'u1017_1.py', 'exec'), {'__name__': 'u1017_1', '__file__': os.path.join(HERE, 'rationales', 'u1017_1.py')})
cases, single = bank.load(); patch = []; MARK = '<p><b>Levels of prevention</b></p>'
NOTE = 'Rationale, screen 4 (27 Dec 2026): the prevention figure now gives specific clinical examples of primary, secondary and tertiary prevention beside the interventions from this case. The answer key was not changed.'
for it in cases:
    new = ''.join(figkit._adds.get((it['id'], 4), []))
    if not new.startswith(MARK): continue
    q = it['screens'][3]['question']; b = q['explanation']; assert b.count(MARK) == 1
    a = b[:b.index(MARK)] + new; old = it.get('authorReview')
    if a == b: continue
    rev = {'note': (old['note'] + '\n\n' if old else '') + NOTE, 'flaggedAt': '2026-12-27T22:00:00.000Z'}
    patch += [{'row': 'cases', 'id': it['id'], 'path': ['screens', 3, 'question', 'explanation'], 'before': b, 'after': a},
              {'row': 'cases', 'id': it['id'], 'path': ['authorReview'], 'before': old, 'after': rev}]
    q['explanation'] = a; it['authorReview'] = rev
json.dump(patch, open(os.path.join(HERE, 'prevention_examples_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print(len(patch), 'changes')
if apply: bank.save(cases, single)
