#!/usr/bin/env python3
"""Everyday words -> medical and nursing terms in the whole question bank (user request, 27 Dec 2026; rules in terminology.py).
Run after the figure scripts (drafts/rationales/u*.py --revise) have rewritten the captions in the local cases-data.js:
  python3 drafts/build_terminology_fixes.py <the bank as it is live>
Rewrites cases-data.js locally and writes drafts/terminology_patch.json (all differences from the live bank)."""
import copy, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, 'tools'), os.path.join(ROOT, 'drafts')]
import bank
from terminology import convert

SKIP = 'case_1790621568594'
NOTE = ('Terminology (27 Dec 2026): everyday words in the chart, questions, rationales and figures were replaced with medical and nursing '
        'terms for BScN students (for example dyspnea, edema, erythema, ecchymosis, red blood cells). No finding, value, order or answer was changed.')
KEYS = {'id', 'title', 'course', 'unit', 'topic', 'disorder', 'type', 'authorReview', 'footnote', 'image', 'updatedAt', 'checksOk', 'step', 'url', 'src'}
# Captions and alternative text of the Unit 5 pilot figures (their labels are in the SVG files).
CAPTIONS = [l.split('=>') for l in '''
Smoke inhalation injury: the client's findings from the face down to the lungs.=>Assessment findings of smoke inhalation injury, from the face to the lower airways.
with the inhalation injury findings labelled=>with the assessment findings of inhalation injury labelled
red, moist and blistered, and very painful=>erythematous, moist, blistered and severely painful
Why a normal pulse oximeter reading does not rule out=>A normal pulse oximeter reading does not rule out
and full-thickness burns count.=>and full-thickness burns are included in the TBSA.
Burn depth decides what counts: the client's face, chest and abdomen, and right arm.=>Burn depth determines TBSA: the client's face, chest and abdomen, and right arm.
showing stiff eschar, swelling underneath, and=>showing inelastic eschar, underlying edema, and
the stiff eschar cannot stretch as the tissue becomes edematous=>the inelastic eschar cannot expand as edema develops
this stiff eschar acts like a tourniquet as the underlying tissue becomes edematous=>this inelastic eschar acts like a tourniquet as edema develops in the underlying tissue
clusters of vesicles on a red base in a band along one dermatome, on one side only=>clusters of vesicles on an erythematous base in a unilateral dermatomal band
What herpes zoster ophthalmicus can damage, and the symptoms the client already has.=>Ocular complications of herpes zoster ophthalmicus, and the client's current symptoms.
crystals blocking a kidney tubule=>crystals obstructing a renal tubule
the urine output is far below what the intake should produce=>the client is oliguric despite adequate intake
What the client's skin is losing, and the findings that show it.=>Losses through the skin in erythroderma, with the supporting assessment findings.
a well-defined red plaque with=>a well-demarcated erythematous plaque with
Skin care when the barrier is gone: gentle, lukewarm, moisturizing.=>Skin care with an impaired skin barrier: gentle cleansing, lukewarm water, emollients.
what the nurse checks and teaches=>nursing assessment and client teaching
'''.strip().split('\n')]
used = set()


def fix(o, key=None):
    if isinstance(o, dict):
        return {k: v if k in KEYS else fix(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [fix(v, key) for v in o]
    if not isinstance(o, str):
        return o
    n = convert(o)
    for a, b in CAPTIONS:
        for x, y in ((a, b), (a.replace("'", '&#x27;'), b.replace("'", '&#x27;'))):
            if x in n:
                used.add(a)
                n = n.replace(x, y)
    return n


def leaves(o, path=()):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, path + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, path + (i,))
    else:
        yield path, o


cases, standalone = bank.load()
live = open(sys.argv[1], encoding='utf-8').read()
here = open(bank.DATA_FILE if hasattr(bank, 'DATA_FILE') else os.path.join(ROOT, 'cases-data.js'), encoding='utf-8').read()
DATA = os.path.join(ROOT, 'cases-data.js')
open(DATA, 'w', encoding='utf-8').write(live); old_cases, old_standalone = bank.load(); open(DATA, 'w', encoding='utf-8').write(here)
patch, changed = [], 0
for row, new_items, old_items in (('cases', cases, old_cases), ('standalone', standalone, old_standalone)):
    for i, (item, old) in enumerate(zip(new_items, old_items)):
        assert item['id'] == old['id']
        if item['id'] == SKIP:
            continue
        new = fix(item)
        a, b = dict(leaves(old)), dict(leaves(new))
        assert a.keys() == b.keys(), item['id']
        diff = [p for p in a if a[p] != b[p]]
        if diff:
            changed += 1
            review = old.get('authorReview')
            new['authorReview'] = {'note': (review['note'].rstrip() + ' ' if review else '') + NOTE, 'flaggedAt': review['flaggedAt'] if review else '2026-12-27T00:00:00.000Z'}
            patch += [{'row': row, 'id': item['id'], 'path': list(p), 'before': a[p], 'after': b[p]} for p in diff]
            patch.append({'row': row, 'id': item['id'], 'path': ['authorReview'], 'before': review, 'after': new['authorReview']})
        new_items[i] = new
bank.save(cases, standalone)
json.dump(patch, open(os.path.join(ROOT, 'drafts', 'terminology_patch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(changed, 'items,', len(patch), 'changes; captions not found:', [a for a, _ in CAPTIONS if a not in used])
