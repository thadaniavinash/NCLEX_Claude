"""Shared helpers for the simulated EHR scenario generators (drafts/build_ehr_*.py).

A generator builds one scenario dict in the format of ehr/scenarios/pneumonia-day-shift.json (see
drafts/build_ehr_pneumonia.py and CLAUDE.md "Simulated EHR"), then calls finish() with:
  TASKS    {(section, time[, risk tool]) or ('mar', row id, time): time point id}: the primary nurse's entries
           (role 'student') that are the student's charting tasks (the answer key, hidden from the student);
  OPTIONAL MAR keys hidden as answer key but not listed as tasks (judgment calls);
  SCORING  {same keys: scoring details} (scoring.js: expect/avoid chips, accept, acceptRegex, priority, ...).
finish() checks that every key was found on the shift day, tags the entries and writes ehr/scenarios/<id>.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NIGHT = 'Night nurse'
EVENING = 'Evening nurse'
ED = 'Emergency department nurse'
PRIMARY = 'Primary nurse'

MORSE_BANDS = [[0, 24, 'Low risk'], [25, 44, 'Moderate risk'], [45, 125, 'High risk']]
BRADEN_BANDS = [[6, 9, 'Very high risk'], [10, 12, 'High risk'], [13, 14, 'Moderate risk'], [15, 18, 'Mild risk'], [19, 23, 'No risk']]

SECTIONS = ('vitals', 'assessments', 'nursingNotes', 'riskScores', 'io', 'glucose', 'carePlans', 'carePlanEvaluations',
            'interprofessional', 'teaching', 'handoffs', 'transfusions', 'newbornCare')


def at(day, time):
    return {'day': day, 'time': time}


def morse(when, by, items):
    return {**when, 'by': by, 'role': 'student', 'tool': 'Morse fall scale', 'bands': MORSE_BANDS, 'items': items}


def braden(when, by, items):
    return {**when, 'by': by, 'role': 'student', 'tool': 'Braden scale', 'lowIsRisk': True, 'bands': BRADEN_BANDS, 'items': items}


def _key(section, e):
    return (section, e['time'], e['tool']) if section == 'riskScores' else (section, e['time'])


def finish(scenario, TASKS, SCORING, OPTIONAL=()):
    day = scenario['shift']['day']
    found = set()
    for section in SECTIONS:
        for e in scenario.get(section, []):
            k = _key(section, e)
            if e.get('day') == day and k in TASKS:
                assert e.get('role') == 'student', k
                e['task'] = TASKS[k]
                found.add(k)
    for row in scenario['mar']:
        for a in row['admin']:
            k = ('mar', row['id'], a['time'])
            if a.get('day') == day and k in TASKS:
                assert a.get('role') == 'student', k
                a['task'] = TASKS[k]
                if k in OPTIONAL:
                    a['optional'] = True
                found.add(k)
    for line in scenario.get('lines', []):
        for c in line['checks']:
            k = ('lines', c['time'])
            if c.get('day') == day and k in TASKS:
                c['task'] = TASKS[k]
                found.add(k)
    assert found == set(TASKS), set(TASKS) - found

    done = set()
    for section in SECTIONS:
        for e in scenario.get(section, []):
            k = _key(section, e)
            if e.get('task') and k in SCORING:
                e['scoring'] = SCORING[k]
                done.add(k)
    for row in scenario['mar']:
        for a in row['admin']:
            k = ('mar', row['id'], a['time'])
            if a.get('task') and k in SCORING:
                a['scoring'] = SCORING[k]
                done.add(k)
    for line in scenario.get('lines', []):
        for c in line['checks']:
            k = ('lines', c['time'])
            if c.get('task') and k in SCORING:
                c['scoring'] = SCORING[k]
                done.add(k)
    assert done == set(SCORING), set(SCORING) - done

    # Plain-text checks that the EHR's own check (tools/check-ehr.js) also makes.
    text = json.dumps(scenario, ensure_ascii=False)
    import re
    assert not re.search(r'\bcues?\b', text, re.I), 'avoid the word "cues"'
    bare = re.sub(r'"(?:by|author)": "[^"]*"', '', text)
    m = re.search(r'\b(he|she|his|her|him)\b', bare, re.I)
    assert not m, 'he/she for the client: ' + bare[max(0, m.start() - 80):m.end() + 40]

    out = os.path.join(ROOT, 'ehr', 'scenarios', scenario['id'] + '.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(scenario, f, ensure_ascii=False, indent=1)
        f.write('\n')
    index_path = os.path.join(ROOT, 'ehr', 'scenarios', 'index.json')
    index = json.load(open(index_path, encoding='utf-8'))
    if not any(e['id'] == scenario['id'] for e in index):
        index.append({'id': scenario['id'], 'file': scenario['id'] + '.json'})
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write('[\n' + ',\n'.join('  ' + json.dumps(e, ensure_ascii=False) for e in index) + '\n]\n')
    print('Wrote', out)
