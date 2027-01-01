"""Memory aids of the stand-alone questions (user request, 31 Dec 2026): ONE pathophysiology hook per question (mnemonic, word link, drawing,
pattern picture, ordered words), no lists of nursing interventions, and a green "Exam strategy" line that shows how to use the hook on that question type.
    aid(id, name, alt, caption, strategy)   name = a figkit table/mnemonic, or an SVG in files/rationale (new ones start with "sa-")
    finish('1017', fixes)                   writes drafts/standalone_aids_<name>_patch.json; --apply also saves cases-data.js for local checks
Only adds: the words that were there stay, apart from the corrections listed in fixes."""
import json, os, random, re, sys
from figkit import *  # noqa: F401,F403
import figkit, bank
from bodykit import P, ORG, body, bodymap, two, O, SKIN  # noqa: F401
from posekit import punnett  # noqa: F401
AIDS = {}
def strategy(t): return f'<p class="rationale-strategy"><b>Exam strategy:</b> {t}</p>'
def aid(i, name, alt, caption, tip, more=()):
    '''more = teaching figures after the memory aid: names of HTML tables, or (name, alt, caption) of drawings'''
    assert i not in AIDS, i
    AIDS[i] = fig(name, alt, caption) + ''.join(fig(*m) if isinstance(m, tuple) else fig(m, '', '') for m in more) + strategy(tip)
NOTE = 'Learning aids added at the end of the rationale (memory aid, teaching figures and an “Exam strategy” line; every word that was there is kept): please check it. The question, the options and the answer key were not changed.'
def finish(name, fixes=(), when='2026-12-31T20:00:00.000Z'):
    cases, single = bank.load(); by = {i['id']: i for i in single}; patch = []
    for i, new in AIDS.items():
        it = by[i]; q = it['screens'][0]['question']; b = q['explanation']; a = b; note = NOTE
        if 'rationale-strategy' in b: raise SystemExit(i + ': already added')
        for fid, old, now in fixes:
            if fid == i: assert a.count(old) == 1, (i, old); a = a.replace(old, now); note += f' Corrected: “{old}” → “{now}”.'
        a += new; o = it.get('authorReview')
        rev = {'note': note + ('\n\n' + o['note'] if o and o.get('note') else ''), 'flaggedAt': when}
        patch += [{'row': 'standalone', 'id': i, 'path': ['screens', 0, 'question', 'explanation'], 'before': b, 'after': a}, {'row': 'standalone', 'id': i, 'path': ['authorReview'], 'before': o, 'after': rev}]
        q['explanation'] = a; it['authorReview'] = rev
    json.dump(patch, open(os.path.join(HERE, '..', f'standalone_aids_{name}_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(name, len(AIDS), 'questions,', len(patch), 'changes')
    if '--apply' in sys.argv: bank.save(cases, single)
# ---- extra teaching figures (user request, 31 Dec 2026: flow charts, diagrams and realistic illustrations besides the memory aid) ----
EXTRA = {}
def extra(i, *figs): EXTRA.setdefault(i, []).extend(figs)
XNOTE = 'Teaching figure(s) added to the rationale before the “Exam strategy” line (flow chart, diagram or realistic illustration; every word that was there is kept): please check them. The question, the options and the answer key were not changed.'
def finish_extra(name, when='2026-12-31T23:00:00.000Z'):
    cases, single = bank.load(); by = {i['id']: i for i in single}; patch = []; mark = '<p class="rationale-strategy">'
    for i, figs in EXTRA.items():
        it = by[i]; q = it['screens'][0]['question']; b = q['explanation']; assert b.count(mark) == 1, i
        for f in figs:
            for src in re.findall(r'src="([^"]+)"', f):
                if src in b: raise SystemExit(f'{i}: {src} is already there')
        a = b.replace(mark, ''.join(figs) + mark); o = it.get('authorReview'); rev = {'note': XNOTE + ('\n\n' + o['note'] if o and o.get('note') else ''), 'flaggedAt': when}
        patch += [{'row': 'standalone', 'id': i, 'path': ['screens', 0, 'question', 'explanation'], 'before': b, 'after': a}, {'row': 'standalone', 'id': i, 'path': ['authorReview'], 'before': o, 'after': rev}]
        q['explanation'] = a; it['authorReview'] = rev
    json.dump(patch, open(os.path.join(HERE, '..', f'standalone_figures_{name}_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(name, len(EXTRA), 'questions,', sum(map(len, EXTRA.values())), 'figures')
    if '--apply' in sys.argv: bank.save(cases, single)
# ---- small drawing helpers -------------------------------------------------------------------------------------------------------------
CELL, EDGE, NUC = '#f8d5c2', '#a4634a', '#7a56a8'
def panel(g, x, y, w, h, title, col, sub=None):
    s, l, b = C[col]; hh = 48 if sub else 30; g.rect(x, y, w, h, '#fff', b); g.rect(x, y, w, hh, s); g.t(x + w / 2, y + 21, title, 15.5, True, '#fff', 'middle')
    if sub: g.t(x + w / 2, y + 39, sub, 13.5, False, '#fff', 'middle')
    return y + hh
def cell(g, x, y, rx, ry, nr=None, nc=NUC, fill=CELL):
    g.o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{EDGE}" stroke-width="1.6"/>'); g.circle(x, y, nr or min(rx, ry) * .42, nc)
def badge(g, x, y, n, col='navy'): g.circle(x, y, 13, C[col][0], '#fff', 1.5); g.t(x, y + 5.5, str(n), 15, True, '#fff', 'middle')
