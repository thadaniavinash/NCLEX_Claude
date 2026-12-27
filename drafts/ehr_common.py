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

    # Pathophysiology questions (manifestations matrix, teaching from etiology/pathogenesis): drafts/ehr_patho.py.
    from ehr_patho import PATHO
    cps = {c['id']: c for c in scenario['checkpoints']}
    for cj, q in PATHO.get(scenario['id'], []):
        cps[cj]['questions'].append(q)

    from terminology import professional
    scenario = professional(scenario)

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


# The "recognize the anemia" checkpoint every anemia scenario opens with (RN-focus revision, Dec 2026):
# each row is a client described by what the nurse sees, hears and reads at the bedside, with a few key
# results, and the rationale gives the nursing focus of each type, not only the laboratory pattern.
ANEMIA_TYPES = {
    'Iron deficiency anemia': {
        'row': 'Craves ice, spoon-shaped nails, cracks at the corners of the mouth, heavy periods; Hb 86 g/L, MCV 65 fL, ferritin 3 µg/L',
        'explain': '<b>Iron deficiency anemia:</b> pica (craving ice or starch), spoon-shaped nails, cracks at the corners of the mouth, small, pale cells (low MCV) and a very low ferritin. <i>Nursing focus:</i> look for the source of blood loss (stool colour, periods, NSAID use); teach that oral iron is taken with vitamin C and apart from antacids, tea and milk, and that it turns stools dark; watch for a reaction during IV iron.'},
    'Thalassemia': {
        'row': 'Mild tiredness, no bleeding, a family from the Mediterranean; Hb 104 g/L, MCV 63 fL, ferritin 160 µg/L',
        'explain': '<b>Thalassemia (trait):</b> small cells too, but the ferritin is normal or high and there is no blood loss; often found on routine blood work. <i>Nursing focus:</i> iron supplements do not help and can cause iron overload; the family is offered genetic counselling.'},
    'Beta-thalassemia major': {
        'row': 'Bronze-grey skin, prominent cheekbones, transfused every 3 weeks; Hb 82 g/L, MCV 70 fL, ferritin 2850 µg/L',
        'explain': '<b>Beta-thalassemia major:</b> almost no normal adult hemoglobin; small cells, an enlarged liver and spleen and bone changes from an overworked marrow; regular transfusions leave a very high ferritin. <i>Nursing focus:</i> safe transfusion, teaching and support for daily chelation, and watching for iron overload in the heart (palpitations, breathlessness, edema); never iron supplements.'},
    'Megaloblastic anemia': {
        'row': 'Smooth, sore, red tongue, numb feet, unsteady gait; Hb 80 g/L, MCV 118 fL, low vitamin B12',
        'explain': '<b>Megaloblastic anemia:</b> large cells (high MCV) from a lack of vitamin B12 or folate; a smooth, sore, red tongue; with B12 deficiency, numbness, poor balance, memory loss or confusion. <i>Nursing focus:</i> fall prevention, mouth care with soft, bland foods, giving B12 and folic acid as ordered, and teaching that B12 injections may be lifelong when the body cannot absorb it.'},
    'Aplastic anemia': {
        'row': 'Fever, petechiae on the legs, gums that bleed when brushing; Hb 70 g/L, neutrophils 0.4 × 10⁹/L, platelets 12 × 10⁹/L',
        'explain': '<b>Aplastic anemia:</b> the marrow makes too few cells of every kind: tiredness and pallor (red cells), infection with fever (neutrophils), petechiae and bleeding gums (platelets). <i>Nursing focus:</i> neutropenic precautions (hand hygiene, report a temperature of 38.0° C or higher at once), bleeding precautions (soft toothbrush, electric razor, no IM injections or rectal temperatures) and planned rest.'},
    'Anemia of chronic kidney disease': {
        'row': 'On hemodialysis, itchy skin, swollen ankles; Hb 90 g/L, MCV 90 fL, creatinine 520 µmol/L',
        'explain': '<b>Anemia of chronic kidney disease:</b> normal-sized cells in a client with kidney failure, whose kidneys make too little erythropoietin. <i>Nursing focus:</i> check the blood pressure before each dose of an erythropoiesis-stimulating agent (they raise it), give IV iron as ordered at dialysis, help the client keep to the fluid limit, and protect the fistula arm (no blood pressure or blood draws).'},
    'Sickle cell disease': {
        'row': 'Yellow sclerae, episodes of severe pain in the back and limbs; Hb 78 g/L, reticulocytes 12%, HbS 90%',
        'explain': '<b>Sickle cell disease:</b> normal-sized cells, a high reticulocyte count and jaundice from ongoing hemolysis, and painful vaso-occlusive crises. <i>Nursing focus:</i> prompt pain relief, fluids, incentive spirometry, and watching for acute chest syndrome, infection and stroke.'},
}


def anemia_checkpoint(this_type, this_row, this_explain, others, seed):
    """cj1 at tp1: match four clients (this client and three others) with the type of anemia."""
    import random
    columns = [this_type] + list(others)
    rows = [{'text': 'This client: ' + this_row, 'correctIndex': 0}]
    rows += [{'text': ANEMIA_TYPES[t]['row'], 'correctIndex': i + 1} for i, t in enumerate(others)]
    random.Random(seed).shuffle(rows)
    explain = this_explain + '<br><br>' + '<br><br>'.join(ANEMIA_TYPES[t]['explain'] for t in others)
    explain += '<br><br>Knowing the type of anemia tells the nurse what to assess, what to teach and which safety measures the client needs: the provider makes the diagnosis, but the nurse is often the first to notice findings that do not fit.'
    return {'id': 'cj1', 'tp': 'tp1', 'title': 'Recognize the anemia',
            'intro': 'Compare what the nurse sees and hears at the bedside, with a few key results, across types of anemia.',
            'questions': [{'step': 1, 'question': {
                'type': 'matrix_mc', 'preamble': '',
                'stem': 'The nurse compares the findings of this client with those of clients who have other types of anemia. For each client, specify the type of anemia the findings are most consistent with.',
                'matrix': {'firstColumnHeader': 'Client findings', 'columns': columns, 'rows': rows},
                'explanation': explain,
            }}]}
