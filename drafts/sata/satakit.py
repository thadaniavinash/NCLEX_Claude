"""Shared steps of the SATA question sets (one set of about 25 select-all-that-apply questions per NURS 1021 unit; user request, 31 Dec 2026).
Scope (user directive): pathophysiology only: etiology, risk factors, primary and secondary prevention, brief pathogenesis, and above all the
(hallmark) clinical manifestations. No nursing interventions, no pharmacology. BScN level, NCLEX style, stems begin with "The nurse" where possible.

    outcome('Hemophilia A and B')                       the learning outcome of the questions that follow
    q(title, kind, stem, options, why, aid, strategy, reading)
        kind      'manifestations' | 'etiology' | 'pathogenesis' | 'prevention' | 'tests'   (only for the coverage count)
        options   [(True/False, text, reason), ...]     the reason goes into the rationale as "(Option N)", after the options are put in a random order
        aid       a figure or table (figkit.fig)
    write(course, unit, unit_name)                      -> drafts/sata/<set id>.json, a list of stand-alone questions, hidden (draft: true)"""
import json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '..', 'rationales'), os.path.join(HERE, '..')]
from figkit import fig, table, compare, mnemonic  # noqa: F401
from terminology import RULES  # noqa: F401
from unit6_common import table as lab_table, lab
MERCK = 'https://www.merckmanuals.com/professional/'
OUT, _now = [], ['']
def outcome(t): _now[0] = t
def q(title, kind, stem, options, why, aid, strategy, reading, tabs=(), image=None):
    assert 5 <= len(options) <= 8 and 2 <= sum(o[0] for o in options) < len(options), title
    OUT.append(dict(outcome=_now[0], title=title, kind=kind, stem=stem, options=options, why=why, aid=aid, strategy=strategy, reading=reading, tabs=list(tabs), image=image))
def trend(times, rows, tid='labs'):
    """A Laboratory Results tab with one column per time: [(test, reference range, [results]), ...]"""
    return {'id': tid, 'title': 'Laboratory Results', 'content': lab_table(['Laboratory Test and Reference Range', *times], [[lab(t, rng), *v] for t, rng, v in rows])}
def labs(rows, tid='labs'):
    """A Laboratory Results tab: [(test, reference range, result), ...]. The NCLEX gives the reference range with every numeric result and shows
    exhibits as tabs (NCSBN; user decision, 31 Dec 2026): three or more results go in this tab, one or two in the question with the range in brackets."""
    return {'id': tid, 'title': 'Laboratory Results', 'content': lab_table(['Laboratory Test and Reference Range', 'Result'], [[lab(t, rng), v] for t, rng, v in rows])}
def rationale(d, opts):
    row = lambda i, o: f'<li>(Option {i + 1}) {o[2]}</li>'
    part = lambda t, want: f'<p><b>{t}</b></p><ul>' + ''.join(row(i, o) for i, o in enumerate(opts) if o[0] == want) + '</ul>'
    name, path = d['reading']
    return (f'<p>{d["why"]}</p>' + part('Correct', True) + part('Incorrect', False) + d['aid'] + f'<p class="rationale-strategy"><b>Exam strategy:</b> {d["strategy"]}</p>'
            + f'<p>Reading: <a href="{MERCK}{path}" target="_blank" rel="noopener">Merck Manual Professional Edition, {name}</a></p>')
def write(course, unit, unit_name, when='2026-12-31T23:30:00.000Z'):
    num = course.split()[1]; sid = f'set_{num}_u{unit}_sata'; label = f'Unit {unit} ({unit_name})'; items = []; first = []
    for n, d in enumerate(OUT, 1):
        opts = list(d['options']); r = random.Random(f'{sid}-{n}-k') # one seed per question: changing one question leaves the others as they are
        for _ in range(200): # random order, but never all the correct answers first or last
            r.shuffle(opts); k = [o[0] for o in opts]
            if k != sorted(k) and k != sorted(k, reverse=True): break
        first.append(k[0])
        items.append({'id': f'standalone_1785{unit:02d}0{n:06d}', 'title': f'Unit {unit} SATA {n}: {d["title"]}', 'course': course, 'unit': label, 'topic': label, 'disorder': label, 'description': '',
                      'isStandalone': True, 'draft': True, 'set': {'id': sid, 'order': n, 'outcome': d['outcome']},
                      'authorReview': {'note': f'New question for the {course} Unit {unit} SATA set (learning outcome: {d["outcome"]}). Please check the stem, the answer key and the rationale.', 'flaggedAt': when},
                      'screens': [{'step': 1, 'leftContent': {'intro': '', 'tabs': d['tabs']}, 'question': {'type': 'select_all', 'preamble': d['stem'][0], 'stem': d['stem'][1] + ' <b>Select all that apply.</b>',
                                   'options': [{'text': o[1], 'correct': o[0]} for o in opts], 'explanation': rationale(d, opts)}}]})
    text = json.dumps(items, ensure_ascii=False)
    for i, d in zip(items, OUT): # a picture with the question, such as a rhythm strip (drafts/sata/ecgkit.py)
        if d['image']: i['screens'][0]['question']['questionImage'] = d['image']
    for i in items: # a laboratory value in the question or an option needs its reference range
        k = i['screens'][0]['question']
        for t in [k['preamble'], k['stem']] + [o['text'] for o in k['options']]:
            assert 'reference range' in t or not re.search(r'\d (g/L|mmol/L|[µm]mol|[µn]g/L|fL|seconds)|×', t), (i['title'], t)
    for bad in (r'\b[Hh]e\b', r'\b[Ss]he\b', r'\b[Cc]ues?\b', 'shortness of breath', 'heart attack', '°F', 'mg/dL', '—'): assert not re.search(bad, text), (bad, re.search('.{40}' + bad, text))
    out = os.path.join(HERE, sid + '.json'); json.dump(items, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    kinds = {}
    for d in OUT: kinds[d['kind']] = kinds.get(d['kind'], 0) + 1
    print(os.path.relpath(out), len(items), 'questions', kinds, '| correct/options', ' '.join(f'{sum(o[0] for o in d["options"])}/{len(d["options"])}' for d in OUT), '| first option correct:', sum(first))
