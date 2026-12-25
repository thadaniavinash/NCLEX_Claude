"""Highlight questions (user request, 25 Dec 2026):
1. plausible wrong choices for the two questions in which every selectable phrase was correct;
2. a short reason for each phrase (question.highlightReasons, shown after Submit), drafted from the existing rationales.
Writes drafts/highlight_reasons_patch.json (workflow `patch`)."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import bank
PHRASE = re.compile(r'\{([^{|]+)(?:\|([^{}]+))?\}')
WHEN = '2026-12-25T23:00:00.000Z'

# ---- 1. New wrong choices -------------------------------------------------------------------------------
GANGRENE = [
    ('Right second toe displays dry, dark brown, shriveled tissue with a distinct line of demarcation and no drainage.',
     '{Right second toe displays dry, dark brown, shriveled tissue with a distinct line of demarcation and no drainage}.'),
    ('Temperature is 36.6° C, heart rate 74 beats/min.', '{Temperature is 36.6° C, heart rate 74 beats/min}.'),
    ('Capillary refill in left foot is 2 seconds.', '{Capillary refill in left foot is 2 seconds}.'),
]
GANGRENE_RATIONALE = ('<br><br><b>Not signs of wet gangrene:</b> the dry, shriveled right second toe with a clear line of demarcation and no drainage is dry gangrene. '
                      'The normal temperature and heart rate do not point to wet gangrene; they also do not rule it out, because a client with diabetes may have a severe foot infection without a fever. '
                      'Capillary refill of 2 seconds in the left foot is normal.')
SPLENECTOMY = [
    ('and is able to ambulate in the corridor 3 or 4 times daily with minimal assistance. Client has clear breath sounds bilaterally. Left-sided chest tube in place attached to a closed-chest drainage system. Tidaling in the water-seal chamber noted on drainage system. ',
     'and is {able to ambulate in the corridor 3 or 4 times daily with minimal assistance}. {Client has clear breath sounds bilaterally.} Left-sided chest tube in place attached to a closed-chest drainage system. {Tidaling in the water-seal chamber noted on drainage system.} '),
    ('stating it causes left-sided chest pain. Client is using', 'stating it causes left-sided chest pain.|correct} {Client is using'),
    ('Adequate urine output. Abdominal surgical incision site with dressing clean, dry, and intact with no erythema, edema, or drainage.',
     '{Adequate urine output.} {Abdominal surgical incision site with dressing clean, dry, and intact with no erythema, edema, or drainage.}'),
]

# ---- 2. Reasons, one per phrase in the order of the passage ----------------------------------------------
R = {
 ('case_1780489713691', 4): [
  'A glucose value was obtained a few minutes ago.',
  'Essential, but given after fluids are running and the potassium has been checked.',
  'Protects a drowsy, vomiting client from aspiration, but does not correct the shock.',
  'P 132 beats/min and BP 86/54 mm Hg suggest hypovolemic shock: rapid isotonic fluid restores the circulation first.',
  'Continues after the bolus.',
  'Needed only if hypoglycemia occurs.'],
 ('case_1781741217820', 0): [
  'A common symptom of appendicitis and other acute abdominal conditions.',
  'Often comes with acute abdominal inflammation, and adds to the risk of dehydration.',
  'Two weeks of symptoms suggest an acute abdominal process and a risk of dehydration.',
  'Severe pain lasting a week is out of proportion to one minor kick and needs assessment.',
  'Background information.',
  'The fever points to infection or inflammation; the rest of the set is read together with it.',
  'Baseline information, not an acute finding.',
  'A long-term health risk, not an acute finding.',
  'Lifestyle information, not an acute finding.',
  'Lifestyle information, not an acute finding.'],
 ('case_1782390000006', 0): [
  'An expected emotional response; support is given once the client is stable.',
  'New confusion after smoke exposure suggests cerebral hypoxia from carbon monoxide or poor gas exchange.',
  'Heat and smoke injure the larynx, and swelling can progress to airway obstruction within hours.',
  'Soot in the sputum shows that smoke was inhaled below the vocal cords.',
  'Classic external signs of smoke and heat inhalation.',
  'Bronchospasm and lower-airway irritation from inhaled smoke.',
  'Comes from the painful partial-thickness burn of the chest; it needs treatment but is not an airway sign.',
  'A circulation concern (compartment syndrome), not an airway concern.',
  'Must come off before swelling starts, but does not signal airway risk.'],
 ('case_1782390000007', 5): [
  'Afebrile: expected progress.',
  'The rash has not spread, and crusted lesions are no longer infectious.',
  'Pain is controlled.',
  'The eye is stable.',
  'More than doubled since admission: suggests acute kidney injury related to acyclovir.',
  'Oliguria despite adequate intake supports kidney injury.',
  'Acceptable for a client with diabetes who is taking prednisone.',
  'Pain that persists after the rash heals may be postherpetic neuralgia and should be reported.',
  'Accurate: the vaccine is recommended after recovery.',
  'Accurate: hand hygiene and not touching the eye help prevent spread.'],
 ('case_1782390000008', 0): [
  'Inflamed skin over most of the body loses heat: impaired thermoregulation.',
  'Tachycardia from fluid lost through the damaged skin.',
  'Low blood pressure with an orthostatic drop: hemodynamic instability from fluid loss.',
  'Within normal limits.',
  'Oliguria from hypovolemia: about 0.14 mL/kg/h.',
  'Meets the definition of erythroderma, a life-threatening condition.',
  'A long-standing finding of nail psoriasis.',
  'Low potassium raises the risk of dysrhythmias.',
  'Low magnesium raises the risk of dysrhythmias.',
  'The rise suggests acute kidney injury from hypovolemia.',
  'Protein is lost through the shedding, inflamed skin; low albumin contributes to edema.',
  'Expected with psoriatic inflammation; monitor.',
  'Mild anemia, not immediately dangerous.',
  'Normal, and a useful baseline before systemic therapy.'],
 ('case_1786030000001', 4): [
  'Reasonable, but not as time-critical as cultures, antibiotics and fluids.',
  'Antibiotics are given promptly when sepsis is likely, after the cultures are drawn.',
  'Reasonable, but it does not come before cultures, antibiotics and fluids.',
  'Fluid treats the hypotension.',
  'Cultures are drawn before the antibiotic, and the results guide care.'],
 ('case_1786060000002', 5): [
  'Expected progress on postoperative day 3.',
  'The lungs are clear: reassuring.',
  'Tidaling with breathing shows that the chest tube is working.',
  'Pain is preventing deep breathing, which raises the risk of atelectasis and pneumonia.',
  'Pain is still poorly controlled, and nausea and vomiting are not expected to continue by day 3.',
  'Adequate output is reassuring.',
  'No sign of wound infection.'],
 ('case_1790776800002', 4): [
  'Can be placed after the other treatments.',
  'There is no indication that suctioning is needed now.',
  'The reading is already above 95%, so no adjustment is needed.',
  'Venous access is needed right away so that medications can be given.',
  'Given next, once there is venous access.',
  'Sedation reduces agitation and the risk of self-extubation.',
  'Given only as needed for a fever.',
  'Can be done next.',
  'Confirms the position of the endotracheal tube after intubation.',
  'Not due yet.'],
 ('case_1790776800012', 0): [
  'New, acute pain that needs assessment now.',
  'New, acute symptoms that need assessment now.',
  'There is no chest pain now. A cardiac cause is still ruled out with an ECG and troponin.',
  'A long-standing symptom, not an acute change.',
  'Within normal limits.'],
 ('case_1790776800016', 4): [
  'Routine monitoring, carried out as scheduled.',
  'Carried out as ordered, but not urgent.',
  'Routine monitoring, carried out as scheduled.',
  'Improves oxygenation to the ordered target.',
  'Not one of the immediate priorities.',
  'The first dose starts to lower the ammonia level.',
  'Promotes prompt diuresis of the excess fluid.',
  'A daily medication, given as scheduled.'],
 ('case_1790776800017', 4): [
  'Treats the hypovolemia.',
  'Improves oxygen delivery while blood volume is low.',
  'Follows after fluid and oxygen are started.',
  'Follows once the results are available.',
  'Depends on the hemoglobin result.'],
 ('case_1790776800019', 0): [
  'Background information.',
  'Suggests poor cerebral perfusion.',
  'Sudden one-sided weakness is a stroke warning sign.',
  'A sudden headache can be a sign of stroke, including bleeding in the brain.',
  'Background information about self-care for the pain.',
  'Lifestyle information, not an acute finding.',
  'A long-term risk factor, not an acute finding.',
  'Tachycardia: part of the acute change.',
  'High blood pressure with sudden neurological changes needs immediate follow-up.'],
 ('case_1790776800021', 4): [
  'Follows once urgent care has started.',
  'Started after the ECG.',
  'Given after cooling is started, because it takes longer to work.',
  'A comfort measure, given after the other interventions.',
  'The client is tachypneic and short of breath: breathing comes first.',
  'Palpitations need a check for a life-threatening rhythm.',
  'Started after the ECG.'],
 ('case_1782400000002', 0): [
  'The classic picture of a displaced femoral shaft fracture: the limb must be immobilized.',
  'A closed fracture: no open wound over the bone.',
  'Blood flow below the fracture is intact.',
  'The shoulder joint is dislocated and is reduced as soon as possible.',
  'Suggests injury to the axillary nerve.',
  'Blood flow to the left arm is intact.',
  'Need cleaning, but are not urgent.',
  'An early sign of hypovolemic shock.',
  'Within normal limits.',
  'Tachycardia: an early sign of blood loss into the thigh.',
  'Slightly fast, which is expected with pain.',
  'Low for an injured client in pain: suggests blood loss.',
  'Within normal limits.'],
 ('case_1782400000004', 0): [
  'Early menopause (before 45) means more years of rapid bone loss without estrogen.',
  'Long-term glucocorticoids suppress bone formation and increase resorption.',
  'Not a risk factor for osteoporosis.',
  'Low body weight puts less load on the bones.',
  'Smoking is toxic to osteoblasts and lowers estrogen.',
  'Risk rises with 3 or more drinks a day.',
  'Without other sources of calcium, the body takes calcium from bone.',
  'Weight-bearing exercise protects bone.',
  'A hip fracture in a parent is a strong family risk factor.'],
 ('case_1782400000006', 0): [
  'Damaged joint surfaces hurt under load and ease with rest.',
  'Short morning stiffness (usually under 30 minutes) is typical of osteoarthritis.',
  'Roughened cartilage and bone surfaces grate against each other.',
  'Heberden nodes: bony growths on the end finger joints.',
  'Obesity adds load to weight-bearing joints.',
  'Argues against an inflammatory arthritis such as rheumatoid arthritis.',
  'Normal: argues against a systemic inflammatory arthritis.',
  'Argues against a systemic inflammatory arthritis.',
  'Treats hypertension; not related to osteoarthritis.'],
 ('case_1782410000001', 0): [
  'Would set the last known well time only if the client had woken up with the deficits.',
  'Sets the last known well at 0800, which decides whether thrombolysis is still possible.',
  'Non-fluent aphasia points to the dominant (left) hemisphere.',
  'Right facial droop: a sudden focal deficit.',
  'Right-sided weakness, arm more than leg, fits the left middle cerebral artery.',
  'Normal strength on the unaffected side.',
  'Matters for aspiration risk and the swallowing screen, not for reperfusion eligibility.',
  'Not related to the stroke or to eligibility.',
  'Surgery 8 years ago does not affect eligibility.',
  'Background information.',
  'Untreated atrial fibrillation can form a clot; with no recent anticoagulant, thrombolysis is not ruled out.',
  'Within normal limits.',
  'Suggests atrial fibrillation, a common source of clots that travel to the brain.',
  'Within normal limits.',
  'Must be below 185/110 mm Hg before thrombolysis can start.',
  'Within an acceptable range.'],
 ('case_1782410000002', 0): [
  'Even a brief loss of consciousness after a head injury needs assessment for a brain injury.',
  'Reassuring, and part of the baseline.',
  'Disorientation and amnesia for the event are signs of a traumatic brain injury.',
  'May be a concussion, but can also be an early sign of rising intracranial pressure.',
  'May be a concussion, but can also be an early sign of rising intracranial pressure.',
  'The temporal bone is thin, and the middle meningeal artery beneath it can tear.',
  'No sign of a basal skull fracture or CSF leak.',
  'Normal pupils: baseline for later checks.',
  'Normal: baseline for later checks.',
  'Below 15: the client is confused.',
  'Within normal limits.',
  'Within normal limits.',
  'Within normal limits.',
  'Within normal limits.',
  'Within normal limits.'],
 ('case_1782410000004', 0): [
  'A feature of the seizure.',
  'A feature of the seizure.',
  'A feature of the seizure.',
  'A feature of the seizure.',
  'Lying flat, coughing and bending all raise the pressure in the head.',
  'Pressure on the vomiting centre causes vomiting without nausea.',
  'Swollen optic discs are a reliable sign of sustained raised pressure.',
  'Normal: rules out hypoglycemia as the cause of the seizure.',
  'Within normal limits.',
  "No bradycardia, so this is not Cushing's triad.",
  'Regular rate within normal limits.',
  "Slightly high, but not the wide pulse pressure of Cushing's triad.",
  'Within normal limits.'],
 ('case_1782410000005', 0): [
  'Correct: keeping the head in line protects the spinal cord.',
  'Reassuring.',
  'The chest muscles are paralyzed and the diaphragm is doing all the work.',
  'A sign that breathing is limited.',
  'Without strong abdominal and chest muscles, secretions cannot be cleared.',
  'Fits neurogenic shock, but is not a separate problem to act on.',
  'Needs no immediate action.',
  'Needs no immediate action.',
  'Bradycardia with hypotension after a cervical injury suggests neurogenic shock.',
  'Fast, shallow breathing can lead to respiratory failure.',
  'Low pressure reduces blood flow to the injured spinal cord.',
  'Oxygenation is falling because ventilation is weak.'],
 ('case_1782410000007', 0): [
  'A stroke warning sign, even though it has gone: possible transient ischemic attack (TIA).',
  'A stroke warning sign, even though it has gone: possible transient ischemic attack (TIA).',
  'Normal today.',
  'Normal today.',
  'Normal today.',
  'Normal today.',
  'Untreated hypertension, and a teaching need about reporting side effects.',
  'A modifiable stroke risk factor.',
  'Rules out hypoglycemia as the cause of the episode.',
  'Background information.',
  'Within normal limits.',
  'May be atrial fibrillation, a common source of clots that travel to the brain.',
  'Within normal limits.',
  'Uncontrolled hypertension is the most important modifiable stroke risk factor.',
  'Within normal limits.'],
 ('case_1782410000009', 0): [
  'Missed medication is the most common cause of a breakthrough seizure.',
  'Lack of sleep is one of the strongest seizure triggers.',
  'Alcohol, and the withdrawal period the next day, lower the seizure threshold.',
  'Low blood glucose and missed routines can trigger seizures.',
  'A usual amount of coffee is not a likely trigger.',
  'Only flashing or flickering light affects people with photosensitive epilepsy.',
  'Regular exercise is not a trigger.',
  'A result of the seizure, not a cause.'],
 ('case_1782410000011', 0): [
  'A wide-based, “magnetic” gait is part of the normal pressure hydrocephalus triad.',
  'Falls show that the gait problem is a safety risk.',
  'New urinary incontinence is part of the triad.',
  'Slowed thinking and forgetfulness are part of the triad.',
  'Part of the history; the nurse checks that they are working.',
  'Part of the history.',
  'Makes Parkinson disease less likely.',
  'Makes a raised-pressure problem less likely.',
  'A slow Timed Up and Go means a high risk of falls.'],
 ('case_1786010000002', 0): [
  'Repeated bleeds make this a target joint, which can lead to hemophilic arthropathy.',
  'Without the infusions there was almost no factor VIII to prevent bleeding.',
  'Ibuprofen inhibits platelet function and adds to the bleeding.',
  'Alert and oriented: reassuring.',
  'Signs of acute bleeding into the joint (hemarthrosis).',
  'The client holds the knee bent because blood fills the joint space.',
  'The 5 cm difference shows how much the joint is swollen.',
  'Blood flow below the knee is intact.',
  'Blood flow below the knee is intact.',
  'Nerve function below the knee is intact.',
  'Severe pain comes from the pressure of blood in the joint.'],
 ('case_1786010000004', 5): [
  'Shows better oxygen delivery.',
  'Pica resolves as iron is replaced.',
  'Restless legs resolve as iron is replaced.',
  'This is the cause of the anemia, which iron does not treat.',
  'Angular cheilitis resolves as iron is replaced.',
  'Nails take months to grow out, so this does not show an effect yet.',
  'Down from 108 beats/min: better oxygen delivery.',
  'Up from 86 g/L.',
  'Up from 4 µg/L: the iron stores are refilled.',
  'Still slightly low: cells made before treatment are still circulating.'],
 ('case_1786010000007', 0): [
  'Loss of position sense makes falls more likely in the dark.',
  'Anemia reduces oxygen delivery.',
  'Damage to the peripheral nerves and spinal cord, in a stocking distribution.',
  'In the dark, vision cannot make up for lost position sense.',
  'B12 deficiency can cause changes in memory and mood.',
  'Supplies B12, so the cause is poor absorption, not intake.',
  'Makes blood loss unlikely.',
  'Pallor from anemia with mild jaundice from destroyed red cell precursors.',
  'Tongue cells divide quickly and need B12 to make DNA.',
  'The dorsal columns of the spinal cord carry vibration and position sense.',
  'Shows loss of position sense.',
  'Pain and temperature sensation are usually spared in B12 deficiency.'],
 ('case_1786010000010', 0): [
  'Jaundice in the first 24 hours is pathologic until proven otherwise.',
  'Pallor reflects anemia from the destruction of red cells.',
  'Acrocyanosis: expected in the first day.',
  'Erythema toxicum: a harmless newborn rash.',
  'Congenital dermal melanocytosis: a harmless birthmark.',
  'Molding: expected after a vaginal birth.',
  'The liver and spleen enlarge as they remove damaged red cells and make new ones.',
  'Can be early signs of bilirubin affecting the brain.'],
 ('standalone_1783010000006', 0): [
  'Dry gangrene: dry, shriveled tissue with a clear border and no drainage.',
  'Swelling with foul-smelling pus shows infected, dying tissue.',
  'Crepitus means that bacteria are producing gas in the tissues.',
  'Normal, although a client with diabetes may have a severe foot infection without a fever.',
  'Hot, discoloured skin with spreading red streaks shows that the infection is moving up the limb.',
  'Normal capillary refill.'],
 ('standalone_1783020000007', 0): [
  'Colposcopic signs of high-grade dysplasia.',
  'The cells vary in size and shape and have lost their normal order.',
  'Large, dark nuclei are a hallmark of dysplasia.',
  'Abnormal cell division above the basal layer shows uncontrolled growth.',
  'The absence of symptoms says nothing about the cells.',
  'Within normal limits.',
  'Not related to dysplasia.'],
 ('standalone_1783030000007', 0): [
  'Phenylalanine by-products are excreted in urine and sweat.',
  'Tyrosine is needed to make melanin, which explains fair skin and hair.',
  'High phenylalanine is toxic to the developing brain.',
  'The missing enzyme lets phenylalanine build up (normal is below 120 µmol/L).',
  'Not specific to PKU.',
  'Within normal limits; not specific to PKU.',
  'Normal; not specific to PKU.'],
 ('standalone_1783040000006', 0): [
  'C: change in bowel or bladder habits.',
  'A: a sore that does not heal.',
  'T: thickening or lump in the breast or elsewhere.',
  'N: nagging cough or hoarseness.',
  'Normal findings.',
  'Normal findings.',
  'Normal findings.'],
 ('standalone_1783050000007', 0): [
  'A: asymmetry.',
  'B: border irregularity.',
  'C: colour variegation.',
  'D: diameter greater than 6 mm.',
  'E: evolving in size, shape or colour.',
  'Freckles without dysplasia are harmless.',
  'Within normal limits.',
  'No symptoms of spread; not one of the ABCDE criteria.'],
}

patch, notes = [], {}
def put(row, item, path, before, after):
    patch.append({'row': row, 'id': item['id'], 'path': path, 'before': before, 'after': after})

def swap(text, subs):
    for a, b in subs:
        assert text.count(a) == 1, a
        text = text.replace(a, b)
    return text

seen = set()
cases, standalone = bank.load()
for row, items in (('cases', cases), ('standalone', standalone)):
    for item in items:
        touched = []
        for si, screen in enumerate(item['screens']):
            q = screen['question']
            if not q.get('type', '').startswith('highlight') or 'Lower Extremity' in item['title']:
                continue
            path = ['screens', si, 'question']
            tabs = [t['content'] for t in q['highlightTabs']]
            label = 'The question' if row == 'standalone' else f'Screen {si + 1}'
            subs = {'standalone_1783010000006': GANGRENE, 'case_1786060000002': SPLENECTOMY}.get(item['id'])
            if subs:
                assert len(tabs) == 1
                new = swap(tabs[0], subs)
                assert re.sub(r'[{}]|\|correct', '', new) == re.sub(r'[{}]|\|correct', '', tabs[0]), 'the wording must not change'
                put(row, item, path + ['highlightTabs', 0, 'content'], tabs[0], new)
                tabs = [new]
            if subs is GANGRENE:
                put(row, item, path + ['highlightText'], q['highlightText'], swap(q['highlightText'], subs))
                put(row, item, path + ['explanation'], q['explanation'], q['explanation'] + GANGRENE_RATIONALE)
                touched.append('Three wrong choices were added (the dry toe, the temperature and heart rate, the capillary refill); every choice was correct before. The rationale now explains them. The wording of the note is unchanged.')
            if subs is SPLENECTOMY:
                foot = q['footnote'].replace('Taken from', 'Adapted from')
                assert foot != q['footnote']
                put(row, item, path + ['footnote'], q['footnote'], foot)
                touched.append('Screen 6: the single correct phrase is now two correct answers (the incentive spirometer; the PCA use with nausea and vomiting), and five wrong choices were added (ambulation, breath sounds, tidaling, urine output, incision). The question is now worth 2 points instead of 1. The wording of the note is unchanged. Credit line: “Adapted from”.')
            phrases = [m.group(1) for t in tabs for m in PHRASE.finditer(t)]
            reasons = R[(item['id'], si)]
            seen.add((item['id'], si))
            assert len(phrases) == len(reasons), (item['title'], len(phrases), len(reasons))
            key = lambda s: re.sub(r'\s+', ' ', html.unescape(s)).strip()
            assert len({key(p) for p in phrases}) == len(phrases), item['title']
            put(row, item, path + ['highlightReasons'], None, [{'phrase': key(p), 'reason': r} for p, r in zip(phrases, reasons)])
            touched.append(f'{label}: a short reason was written for each phrase students can highlight, from the existing rationale. Students see it after Submit; edit them under “Reasons shown after Submit”.')
        if touched:
            old = item.get('authorReview')
            note = 'Highlight feedback by Claude, 25 Dec 2026; please check:\n' + '\n'.join(touched)
            put(row, item, ['authorReview'], old, {'note': f"{old['note']}\n\n{note}" if old else note, 'flaggedAt': WHEN})
assert seen == set(R), set(R) - seen
json.dump(patch, open(os.path.join(HERE, 'highlight_reasons_patch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(patch), 'fields in', len({p['id'] for p in patch}), 'items;', sum(len(v) for v in R.values()), 'reasons')
