"""Simulated EHR scenario: megaloblastic anemia with alcohol use disorder (blood disorders).

Different from NURS 1021 Unit 1 Case Study 7 (pernicious anemia with neurologic signs): here a 54-year-old with
alcohol use disorder and months of poor eating is admitted after a fall with a macrocytic anemia, a sore, smooth
tongue, numb feet and an unsteady gait. The folate is low and the B12 borderline (methylmalonic acid pending), so
B12 is given with the folic acid, with thiamine. On Day 2 the student finds new confusion, nystagmus and truncal
ataxia (Wernicke encephalopathy), checks the glucose, calls the provider and gives high-dose thiamine before any
glucose. One checkpoint sets the client's results against the other anemias.

Facts checked against:
- Merck Manual Professional Edition, "Vitamin B12 Deficiency Anemia" and "Folate Deficiency Anemia" (2025):
  macrocytic anemia (MCV often above 115 fL with B12 or folate deficiency), oval macrocytes and hypersegmented
  neutrophils, low reticulocytes, often low WBC and platelets, high LDH and indirect bilirubin (ineffective
  erythropoiesis); glossitis; alcohol use disorder and poor intake cause folate deficiency; B12 in the low-normal
  range needs methylmalonic acid (and homocysteine); folic acid alone can correct the anemia while the neurologic
  damage of B12 deficiency goes on, so B12 is given until B12 deficiency is ruled out; reticulocytes rise in 3–5 days.
- Merck Manual Professional Edition, "Wernicke Encephalopathy" and "Alcohol Withdrawal" (2025): confusion,
  ophthalmoplegia or nystagmus and ataxia; thiamine IV before glucose; correct magnesium; withdrawal symptoms
  6–48 hours after the last drink, benzodiazepines guided by a symptom scale (CIWA-Ar).
Values in SI units with the MCC reference ranges used in js/lab-ranges.js. Written for teaching; flagged for clinician
review.
Run: python3 drafts/build_ehr_megaloblastic.py
"""
from ehr_common import *

MED = 'Internal medicine service'

scenario = {
    'id': 'megaloblastic-anemia-alcohol',
    'version': 2,
    'title': 'Megaloblastic anemia and alcohol use disorder',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: megaloblastic anemia',
    'draft': True,
    'authorReview': 'New scenario (blood disorders: megaloblastic anemia). Please review: Hb 84 g/L, MCV 121 fL, folate 4.2 nmol/L, B12 168 pmol/L (low-normal), methylmalonic acid 0.62 µmol/L at 1700; WBC 3.4 and platelets 96; cyanocobalamin 1000 mcg IM daily with folic acid 1 mg daily; thiamine 100 mg IV daily then 500 mg IV every 8 hours for suspected Wernicke encephalopathy (the change at 1030: new confusion, nystagmus, truncal ataxia; glucose 5.4 mmol/L; CIWA-Ar 9); magnesium sulfate 2 g IV for Mg 0.58 mmol/L; the lorazepam protocol (CIWA-Ar 10 or more); the differential matrix; teaching the brother with the client present. RN-focus revision (Dec 2026): the opening checkpoint now matches clients described by bedside findings (with a few key results) to the type of anemia, rows in a random order, with the nursing focus of each type in the rationale; the Wernicke drop-down now asks for the nurse’s first action (stay with the client, report at once) instead of the medical treatment; the B12 row is about not holding an ordered medication; a question on instructions for the sitter (UCP) was added.',
    'summary': 'A 54-year-old with alcohol use disorder, a sore tongue and numb feet has a large-cell anemia, and becomes confused on the second morning.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 4C-07 on the medical unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission.',
        'The client was admitted yesterday after a fall at home, with a large-cell anemia, a sore tongue, numb feet and an unsteady gait. The client drinks alcohol daily. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The morning medications are due at 0800.'},
        {'id': 'tp2', **at(2, '1030'), 'title': 'A change in the client',
         'brief': 'At 1020 the bed alarm sounds. The client is sitting on the edge of the bed. It is now 1030.'},
        {'id': 'tp3', **at(2, '1230'), 'title': 'After the call', 'requires': ['sbar'],
         'brief': 'The provider was called at 1030. A sitter has been with the client since 1100. It is now 1230.'},
        {'id': 'tp4', **at(2, '1600'), 'title': 'Reassessment',
         'brief': 'You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The 1700 results are back. The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'J. M.', 'age': 54, 'sex': 'Male', 'mrn': '0019 8835', 'codeStatus': 'Full code',
        'allergies': [], 'isolation': 'None', 'diet': 'Regular, soft; supplements twice daily',
        'heightCm': 180, 'weightKg': 61, 'room': '4C-07', 'admitted': at(1, '1400'),
        'diagnosis': 'Macrocytic (megaloblastic) anemia; alcohol use disorder; fall at home', 'attending': MED,
    },

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is sitting up in bed and says, “My tongue is so sore I can only drink. And my feet feel like they are wrapped in cotton.”',
            'Monitor: P 102 beats/min, regular; BP 138/84 mm Hg; SpO₂ 97% on room air. Oral temperature 37.2° C. Respirations 18 breaths/min; breath sounds clear.',
            'Alert and oriented to person, place and time. Speech clear. A fine tremor of both hands. Numbness and tingling of both feet to the ankles; position sense reduced in the toes.',
            'The tongue is smooth, red and sore; the corners of the mouth are cracked. Skin pale; the whites of the eyes slightly yellow. Capillary refill under 3 seconds. No edema.',
            'Abdomen soft, not tender; bowel sounds present. Poor appetite; drank a supplement at 0700; no nausea or vomiting.',
            'Voided 450 mL of dark yellow urine at 0730.',
            'The 20 G IV in the left forearm has no redness, swelling or pain; flushes easily; dressing dry and intact. 0.9% sodium chloride with potassium chloride 20 mmol/L at 100 mL/h.',
            'The client fell in the kitchen last week; walks with a wide-based, unsteady gait, holding on to the furniture. Got up alone to the bathroom twice overnight.',
            'Last drink: Day 1 at 0500 (“about 8 beers a day”). CIWA-Ar score at 0700: 6.',
            'Due at 0800: thiamine, cyanocobalamin (IM), folic acid, multivitamin.',
        ]},
        {**at(2, '1030'), 'text': [
            'At 1020 the bed alarm sounded: the client was sitting on the edge of the bed, swaying, and said, “I have to get to work, the truck is waiting.” The client was guided back into bed without a fall.',
            'Oriented to person only. Speech clear. Cannot sit upright without support (sways to both sides). Jerking eye movements (nystagmus) when looking to either side; the client says, “I see two of you.”',
            'Monitor: P 112 beats/min, BP 146/88 mm Hg, SpO₂ 96% on room air. Oral temperature 37.4° C. Respirations 20 breaths/min. Mild sweating; tremor unchanged. CIWA-Ar score: 9.',
            'Capillary blood glucose: 5.4 mmol/L.',
            'Moves all limbs; grips equal. No facial droop.',
        ]},
        {**at(2, '1230'), 'text': [
            'A sitter is at the bedside. The client is calm, drowsy at times, oriented to person, and thinks it is the year 2019.',
            'Monitor: P 104 beats/min, BP 140/84 mm Hg, SpO₂ 97% on room air. Oral temperature 37.3° C. Respirations 18 breaths/min. CIWA-Ar score: 7.',
            'Nystagmus on looking to the side; still sways when sitting.',
            'Magnesium sulfate 2 g IV running since 1100 (over 2 hours). Thiamine 500 mg IV was due at 1200.',
            'The lunch tray holds toast, orange juice and chili. The client pushes it away: “It burns my tongue.”',
        ]},
        {**at(2, '1600'), 'text': [
            'The client is awake with the sitter and says, “I’m in the hospital. My brother is coming later.” Not sure of the date.',
            'Monitor: P 96 beats/min, BP 134/80 mm Hg, SpO₂ 97% on room air. Oral temperature 37.1° C. Respirations 16 breaths/min. CIWA-Ar score: 5.',
            'Nystagmus only on looking far to the side. Sits without support; stands with two people but the gait is still wide-based and unsteady. Feet still numb.',
            'Ate mashed potatoes, yogurt and a cool supplement at 1500.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s brother visits and asks, “Why does my brother need shots and pills? The tongue, the feet and now the confusion: is it all the drinking?” The client is awake and listening, oriented to person and place.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting with the sitter.',
            'Monitor: P 94 beats/min, BP 132/80 mm Hg, SpO₂ 97% on room air. Oral temperature 37.0° C. Respirations 16 breaths/min. CIWA-Ar score: 4.',
            'Oriented to person and place. Voided 1200 mL since 0730.',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '1500'), 'type': 'History and physical', 'author': MED, 'sections': [
            ['Reason for admission', 'Fall at home; 3 months of tiredness, a sore tongue, numb feet and unsteady walking.'],
            ['History', 'Alcohol use disorder, about 8 beers a day for years; last drink today at 0500. Eats little (“toast and coffee”). No withdrawal seizures. Smokes 1 pack a day.'],
            ['Examination', 'P 104 beats/min, BP 140/86 mm Hg, T 37.1° C. Pale; mild scleral icterus; smooth red tongue, angular cheilitis. Reduced vibration and position sense in the feet; wide-based gait. Liver edge 2 cm below the costal margin. Oriented.'],
            ['Results', 'Hb 86 g/L, MCV 121 fL, WBC 3.6 × 10⁹/L, platelets 98 × 10⁹/L. Smear: oval macrocytes, hypersegmented neutrophils. AST 96 IU/L, GGT 310 IU/L. Mg 0.58 mmol/L, K 3.3 mmol/L. CT head: no bleed.'],
            ['Assessment and plan', 'Megaloblastic anemia from folate deficiency (poor diet, alcohol); B12 low-normal with neuropathy, so B12 deficiency is not ruled out: methylmalonic acid sent. Give cyanocobalamin with folic acid (folic acid alone could let the nerve damage progress). Thiamine IV before any glucose. Withdrawal protocol (CIWA-Ar). Replace potassium and magnesium. Fall precautions. Dietitian and social work.'],
        ]},
        {'id': 'event', **at(2, '1045'), 'type': 'Event note', 'author': MED, 'sections': [
            ['Called at 1030', 'New confusion (oriented to person only), nystagmus, double vision and truncal ataxia; glucose 5.4 mmol/L; CIWA-Ar 9; no focal weakness.'],
            ['Assessment', 'Probable Wernicke encephalopathy (thiamine deficiency). Alcohol withdrawal delirium less likely at this score; hypoglycemia ruled out.'],
            ['Plan', 'Thiamine 500 mg IV every 8 hours for 3 days. Magnesium sulfate 2 g IV now. No dextrose-containing fluids until thiamine given. Neurological checks every 2 hours. Constant observation (sitter). Repeat Mg at 1500.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '1600'), 'by': EVENING, 'text': 'Admitted from the emergency department at 1400 after a fall at home. Unsteady gait; fall precautions in place. CIWA-Ar every 4 hours.'},
        {**at(2, '0300'), 'by': NIGHT, 'text': 'CIWA-Ar 12 (tremor, sweating, anxiety). Lorazepam 2 mg PO given per protocol. Found walking to the bathroom alone; returned to bed. Bed alarm on.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 54-year-old in 4C-07 with a large-cell anemia, a sore tongue and numb feet, admitted after a fall. Background: alcohol use disorder, last drink Day 1 at 0500; no known allergies. Assessment: CIWA-Ar 12 at 0300 (lorazepam 2 mg), 6 at 0700; got up alone twice overnight; oriented. Recommendation: thiamine, B12, folic acid and multivitamin at 0800; keep the bed alarm on; CIWA-Ar every 4 hours.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports a sore tongue and numb feet. Oriented to person, place and time; fine hand tremor; CIWA-Ar 6 at 0700. P 102 beats/min, BP 138/84 mm Hg, T 37.2° C. Smooth, red tongue; cracked corners of the mouth; pale; slight scleral icterus. Numbness and tingling of both feet; wide-based, unsteady gait. Thiamine, cyanocobalamin (IM, left deltoid), folic acid and multivitamin given. Bed low, bed alarm on, call bell and urinal within reach; reminded to call before getting up.'},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'text': 'Bed alarm at 1020: client sitting on the edge of the bed, swaying, saying the truck is waiting. Guided back to bed; no fall. Oriented to person only (oriented to all three at 0830). Nystagmus on looking to either side; double vision; cannot sit without support. P 112 beats/min, BP 146/88 mm Hg, T 37.4° C, SpO₂ 96%. Mild sweating, tremor unchanged; CIWA-Ar 9. Glucose 5.4 mmol/L. Moves all limbs; no facial droop. Staying with the client.'},
        {**at(2, '1030'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: new confusion since 0830 (oriented to person only), nystagmus, double vision and swaying when sitting. Background: macrocytic anemia with folate deficiency and a low-normal B12; alcohol use disorder, last drink 29 hours ago; thiamine 100 mg IV at 0800; Mg 0.58 mmol/L yesterday. Assessment: P 112 beats/min, BP 146/88 mm Hg, T 37.4° C; glucose 5.4 mmol/L; CIWA-Ar 9; no focal weakness. I am concerned about Wernicke encephalopathy. Recommendation: please assess; I am asking about more thiamine, magnesium and a sitter. Telephone orders received at 1035, read back and verified.'},
        {**at(2, '1100'), 'by': PRIMARY, 'text': 'Sitter at the bedside from 1100. Magnesium sulfate 2 g IV started at 1100. Neurological checks every 2 hours.'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'text': 'Thiamine 500 mg IV given at 1200. Oriented to person only; calm; nystagmus on looking to the side; sways when sitting. P 104 beats/min, BP 140/84 mm Hg. CIWA-Ar 7. Sitter at the bedside. Lunch changed to soft, cool, bland foods (the client could not eat toast, juice and chili because of the sore tongue).'},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Oriented to person and place, not the date. Nystagmus only on far gaze; sits without support; stands with two people, gait wide-based. P 96 beats/min, BP 134/80 mm Hg, T 37.1° C. CIWA-Ar 5. Ate soft foods and a supplement at 1500. Mg 0.78 mmol/L at 1500.'},
    ],

    'assessments': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert, oriented; fine tremor; numbness and tingling of both feet.'],
            ['Respiratory', 'RR 18 breaths/min, clear.'],
            ['Cardiovascular', 'P 102 beats/min, regular; capillary refill under 3 seconds; no edema.'],
            ['Gastrointestinal', 'Sore, smooth, red tongue; poor appetite; abdomen soft.'],
            ['Genitourinary', 'Voiding dark yellow urine.'],
            ['Musculoskeletal', 'Wide-based, unsteady gait.'],
            ['Integumentary', 'Pale; slight scleral icterus; cracked corners of the mouth.'],
        ]},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Confused, oriented to person only; nystagmus; double vision; moves all limbs.'],
            ['Musculoskeletal', 'Cannot sit without support.'],
            ['Integumentary', 'Mild sweating.'],
            ['Psychosocial', 'Restless.'],
        ]},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Drowsy at times; oriented to person only; nystagmus.'],
            ['Gastrointestinal', 'Sore tongue; poor appetite.'],
            ['Musculoskeletal', 'Sways when sitting.'],
            ['Psychosocial', 'Calm; sitter at the bedside.'],
        ]},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Oriented to person and place; feet numb.'],
            ['Gastrointestinal', 'Ate soft foods.'],
            ['Musculoskeletal', 'Stands with two people; unsteady gait.'],
        ]},
    ],

    'admissionHistory': {**at(1, '1600'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“My legs gave out in the kitchen. I have been wobbly for months.”'],
        ['Alcohol and diet', 'About 8 beers a day; little food; no withdrawal seizures before. Would like help to cut down.'],
        ['Support', 'Lives alone; a brother nearby; drives a delivery truck.'],
    ]},

    'vitals': [
        {**at(1, '1600'), 'by': EVENING, 't': 37.1, 'p': 104, 'rr': 18, 'sbp': 140, 'dbp': 86, 'spo2': 97, 'pain': 3},
        {**at(2, '0300'), 'by': NIGHT, 't': 37.4, 'p': 114, 'rr': 20, 'sbp': 152, 'dbp': 90, 'spo2': 96},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 37.2, 'p': 102, 'rr': 18, 'sbp': 138, 'dbp': 84, 'spo2': 97, 'pain': 3},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 't': 37.4, 'p': 112, 'rr': 20, 'sbp': 146, 'dbp': 88, 'spo2': 96},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 't': 37.3, 'p': 104, 'rr': 18, 'sbp': 140, 'dbp': 84, 'spo2': 97},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 't': 37.1, 'p': 96, 'rr': 16, 'sbp': 134, 'dbp': 80, 'spo2': 97},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.0, 'p': 94, 'rr': 16, 'sbp': 132, 'dbp': 80, 'spo2': 97},
    ],

    'orders': [
        {'id': 'o1', **at(1, '1500'), 'type': 'Admission', 'text': 'Admit to the medical unit, Internal medicine service. Condition: fair.'},
        {'id': 'o2', **at(1, '1500'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '1500'), 'type': 'Nursing', 'text': 'Vital signs and CIWA-Ar every 4 hours. Fall precautions; bed alarm. Notify for CIWA-Ar 20 or more, seizure, new confusion, or SBP above 170 mm Hg.'},
        {'id': 'o4', **at(1, '1500'), 'type': 'Diet', 'text': 'Regular, soft diet; nutritional supplement twice daily. Dietitian consult.'},
        {'id': 'o5', **at(1, '1500'), 'type': 'IV', 'text': '0.9% sodium chloride with potassium chloride 20 mmol/L IV at 100 mL/h. No dextrose-containing fluids before thiamine.'},
        {'id': 'o6', **at(1, '1500'), 'type': 'Medication', 'text': 'Thiamine 100 mg IV daily at 0800.', 'changes': [{**at(2, '1035'), 'status': 'Discontinued', 'note': 'Replaced by thiamine 500 mg IV every 8 hours'}]},
        {'id': 'o7', **at(1, '1500'), 'type': 'Medication', 'text': 'Cyanocobalamin 1000 mcg IM daily at 0800 for 7 days.'},
        {'id': 'o8', **at(1, '1500'), 'type': 'Medication', 'text': 'Folic acid 1 mg PO daily at 0800.'},
        {'id': 'o9', **at(1, '1500'), 'type': 'Medication', 'text': 'Multivitamin 1 tablet PO daily at 0800.'},
        {'id': 'o10', **at(1, '1500'), 'type': 'Medication', 'text': 'Lorazepam 2 mg PO every hour as needed for CIWA-Ar 10 or more. Hold for sedation or RR below 12 breaths/min.'},
        {'id': 'o11', **at(1, '1500'), 'type': 'Laboratory', 'text': 'Methylmalonic acid and homocysteine (sent Day 1). CBC, reticulocytes, electrolytes, Mg at 0600.', 'changes': [{**at(2, '0650'), 'status': 'Resulted'}]},
        {'id': 'o12', **at(1, '1500'), 'type': 'Consult', 'text': 'Social work: alcohol use disorder, treatment options.'},
        {'id': 'o13', **at(2, '1035'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Thiamine 500 mg IV every 8 hours (1200, 2000, 0400) for 3 days.'},
        {'id': 'o14', **at(2, '1035'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Magnesium sulfate 2 g IV in 50 mL over 2 hours now.'},
        {'id': 'o15', **at(2, '1035'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Neurological checks every 2 hours. Constant observation (sitter).'},
        {'id': 'o16', **at(2, '1035'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'Mg at 1500.', 'changes': [{**at(2, '1520'), 'status': 'Resulted'}]},
    ],

    'mar': [
        {'id': 'm-thia', 'order': 'o6', 'name': 'Thiamine', 'dose': '100 mg', 'route': 'IV', 'kind': 'scheduled', 'times': ['0800'],
         'admin': [{**at(1, '1600'), 'by': EVENING, 'status': 'Given', 'note': 'First dose, before any glucose'},
                   {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-b12', 'order': 'o7', 'name': 'Cyanocobalamin', 'dose': '1000 mcg', 'route': 'IM', 'kind': 'scheduled', 'times': ['0800'],
         'admin': [{**at(1, '1600'), 'by': EVENING, 'status': 'Given', 'note': 'Right deltoid, first dose'},
                   {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800', 'note': 'Left deltoid'}]},
        {'id': 'm-fol', 'order': 'o8', 'name': 'Folic acid', 'dose': '1 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'],
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-mvi', 'order': 'o9', 'name': 'Multivitamin', 'dose': '1 tablet', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'],
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-thia-hi', 'order': 'o13', 'name': 'Thiamine (high dose)', 'dose': '500 mg', 'route': 'IV', 'kind': 'scheduled', 'times': ['1200', '2000', '0400'],
         'admin': [{**at(2, '1200'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '1200'}]},
        {'id': 'm-mg', 'order': 'o14', 'name': 'Magnesium sulfate', 'dose': '2 g in 50 mL', 'route': 'IV over 2 hours', 'kind': 'once',
         'admin': [{**at(2, '1100'), 'by': PRIMARY, 'status': 'Started'}, {**at(2, '1300'), 'by': PRIMARY, 'status': 'Completed'}]},
        {'id': 'm-lzp', 'order': 'o10', 'name': 'Lorazepam', 'dose': '2 mg', 'route': 'PO', 'kind': 'prn', 'everyHours': 1, 'prnReasons': ['CIWA-Ar 10 or more'],
         'admin': [{**at(2, '0300'), 'by': NIGHT, 'status': 'Given', 'note': 'CIWA-Ar 12'}]},
        {'id': 'm-ivf', 'order': 'o5', 'name': '0.9% sodium chloride with potassium chloride 20 mmol/L', 'dose': '100 mL/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(1, '1500'), 'rate': 100}],
         'admin': [{**at(1, '1500'), 'by': EVENING, 'status': 'Started', 'note': '100 mL/h'}]},
    ],

    'sbarResponse': {'provider': MED, 'says': 'With confusion, nystagmus and ataxia in someone who drinks heavily, I am treating this as Wernicke encephalopathy. Give thiamine 500 mg IV every 8 hours for 3 days, the first dose at 1200, and keep any dextrose away until it is in. Magnesium sulfate 2 g IV over 2 hours now, because thiamine does not work well when magnesium is low; repeat the Mg at 1500. Neurological checks every 2 hours and a sitter. Keep using the CIWA protocol. Call me for a seizure, a CIWA of 20 or more, or if the confusion gets worse.',
                     'orders': ['o13', 'o14', 'o15', 'o16']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Male: 125–170 g/L', 'results': [{**at(1, '1430'), 'value': '86', 'flag': 'L'}, {**at(2, '0600'), 'value': '84', 'flag': 'L'}, {**at(2, '1700'), 'value': '83', 'flag': 'L'}]},
        {'name': 'MCV', 'range': '80–100 fL', 'results': [{**at(1, '1430'), 'value': '121', 'flag': 'H'}, {**at(2, '0600'), 'value': '120', 'flag': 'H'}]},
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(1, '1430'), 'value': '3.6'}, {**at(2, '0600'), 'value': '3.4', 'flag': 'L'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '1430'), 'value': '98', 'flag': 'L'}, {**at(2, '0600'), 'value': '96', 'flag': 'L'}]},
        {'name': 'Reticulocytes', 'range': '0.5%–1.5%', 'results': [{**at(2, '0600'), 'value': '0.6%'}, {**at(2, '1700'), 'value': '0.7%'}]},
        {'name': 'Folate', 'range': '≥ 10.0 nmol/L', 'results': [{**at(1, '1430'), 'value': '4.2', 'flag': 'L'}]},
        {'name': 'Vitamin B12', 'range': '133–675 pmol/L', 'results': [{**at(1, '1430'), 'value': '168'}]},
        {'name': 'Methylmalonic acid', 'range': '≤ 0.40 µmol/L', 'results': [{**at(2, '1700'), 'value': '0.62', 'flag': 'H'}]},
        {'name': 'Homocysteine', 'range': '≤ 15 µmol/L', 'results': [{**at(2, '1700'), 'value': '34', 'flag': 'H'}]},
        {'name': 'LDH', 'range': '100–205 IU/L', 'results': [{**at(1, '1430'), 'value': '640', 'flag': 'H'}]},
        {'name': 'Bilirubin (total)', 'range': '3–17 µmol/L', 'results': [{**at(1, '1430'), 'value': '28', 'flag': 'H'}]},
        {'name': 'AST', 'range': '15–37 IU/L', 'results': [{**at(1, '1430'), 'value': '96', 'flag': 'H'}]},
        {'name': 'GGT', 'range': 'Male: 15.0–85.0 IU/L', 'results': [{**at(1, '1430'), 'value': '310', 'flag': 'H'}]},
        {'name': 'Magnesium', 'range': '0.74–1.03 mmol/L', 'results': [{**at(1, '1430'), 'value': '0.58', 'flag': 'L'}, {**at(2, '0600'), 'value': '0.62', 'flag': 'L'}, {**at(2, '1500'), 'value': '0.78'}]},
        {'name': 'Potassium', 'range': '3.5–5.1 mmol/L', 'results': [{**at(1, '1430'), 'value': '3.3', 'flag': 'L'}, {**at(2, '0600'), 'value': '3.7'}]},
        {'name': 'Peripheral blood smear', 'range': '', 'results': [{**at(1, '1430'), 'value': 'Oval macrocytes; hypersegmented neutrophils (6 lobes)'}]},
    ],
    'imaging': [{'title': 'CT head without contrast', **at(1, '1300'), 'text': 'No bleed or fracture. Mild generalized atrophy.'}],
    'micro': [],
    'infusions': [{'name': 'IV 0.9% sodium chloride with KCl 20 mmol/L', 'rates': [{**at(1, '1500'), 'rate': 100}]}],
    'io': [
        {**at(2, '0700'), 'by': NIGHT, 'kind': 'intake', 'route': 'Oral', 'amount': 240, 'note': 'Supplement'},
        {**at(2, '0730'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 450, 'note': 'Dark yellow'},
        {**at(2, '1500'), 'by': PRIMARY, 'kind': 'intake', 'route': 'Oral', 'amount': 360, 'note': 'Supplement and water'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 1200, 'note': 'Since 0730, yellow'},
    ],
    'glucose': [
        {**at(1, '1400'), 'by': EVENING, 'value': 4.8, 'note': 'On admission'},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'value': 5.4, 'note': 'New confusion'},
    ],
    'weights': [{**at(1, '1600'), 'by': EVENING, 'kg': 61.0, 'note': 'Bed scale; about 8 kg lost in 6 months'}],
    'lines': [
        {'name': 'Peripheral IV, 20 G, left forearm', 'inserted': at(1, '1230'), 'insertedBy': 'Emergency department nurse', 'checks': [
            {**at(2, '0000'), 'by': NIGHT, 'text': 'No redness or swelling; infusing.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'},
            {**at(2, '1600'), 'by': PRIMARY, 'text': 'No redness or swelling; infusing.'}]},
    ],
    'respiratory': [],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'Yes, in the past 3 months', 25], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'Holds on to furniture', 30],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Impaired', 20], ['Mental status', 'Overestimates or forgets limits', 15]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'Slightly limited', 3], ['Moisture', 'Occasionally moist', 3], ['Activity', 'Walks occasionally', 3],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'Potential problem', 2]]),
    ],

    'carePlanProblems': [
        'Risk for falls', 'Acute confusion', 'Imbalanced nutrition: less than body requirements', 'Impaired oral mucous membrane',
        'Risk for injury', 'Activity intolerance', 'Disturbed sensory perception', 'Ineffective health management', 'Deficient knowledge',
    ],
    'teachingTopics': [
        'Why B12 and folic acid are both needed', 'Thiamine and alcohol', 'Eating with a sore tongue', 'Folate-rich foods',
        'Preventing falls at home', 'Getting help to stop drinking',
    ],
    'carePlans': [
        {'id': 'cp-falls', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for falls', 'priority': 1,
         'relatedTo': 'Risk factors: fall last week, numb feet with poor position sense, wide-based unsteady gait, Hb 84 g/L, alcohol withdrawal, lorazepam overnight, gets up alone (Morse 125).',
         'evidence': '',
         'goal': 'Through the shift, the client has no falls and calls for help before getting up.',
         'interventions': [
             ['Bed low and locked, bed alarm on, call bell and urinal within reach.', 'Reduces unassisted trips and alerts staff.'],
             ['Help with every transfer and walk; non-slip socks.', 'The client cannot feel where the feet are.'],
             ['Check orientation and CIWA-Ar every 4 hours and with any change.', 'Confusion and withdrawal raise the fall risk.'],
             ['Give thiamine, B12 and folic acid as ordered.', 'Treats the causes of the neuropathy, ataxia and anemia.'],
             ['Toilet the client every 2 hours while awake.', 'Prevents rushed trips to the bathroom.'],
         ]},
        {'id': 'cp-nutr', **at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'problem': 'Imbalanced nutrition: less than body requirements', 'priority': 2,
         'relatedTo': 'Related to alcohol replacing meals and a sore tongue that makes eating painful.',
         'evidence': 'Lost about 8 kg in 6 months; folate 4.2 nmol/L; smooth, red, sore tongue; pushed away lunch.',
         'goal': 'By discharge, the client eats at least half of each meal and drinks 2 supplements a day.',
         'interventions': [
             ['Offer soft, cool, bland foods; avoid hot, spicy and acidic foods.', 'Less pain from the sore tongue.'],
             ['Mouth care with a soft brush and saline rinses; no alcohol-based mouthwash.', 'Soothes the mucosa; alcohol stings and dries.'],
             ['Record intake and weigh twice weekly.', 'Shows whether intake is improving.'],
             ['Work with the dietitian on folate-rich foods the client likes.', 'Preferred foods improve intake after discharge.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-falls', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'No falls. At 1020 the client tried to get up alone while confused (bed alarm, guided back to bed); a sitter has been at the bedside since 1100. Oriented to person and place at 1830; gait still unsteady.',
         'next': 'Revise the plan', 'revision': 'Keep the sitter while confused; two people for transfers until the gait improves.'},
    ],
    'interprofessional': [
        {**at(2, '1500'), 'by': PRIMARY, 'discipline': 'Dietitian', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Poor intake, folate deficiency, sore tongue.', 'goal': 'Half of each meal and 2 supplements a day.',
         'plan': 'Soft, cool diet; supplements twice daily; folate-rich food list for home.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Social work', 'communication': 'Referral sent',
         'problem': 'Alcohol use disorder; the client asked for help to cut down; lives alone.', 'goal': 'The client chooses a treatment option before discharge.',
         'plan': 'Social worker to meet the client and brother tomorrow (once less confused): withdrawal management, addiction services, support groups, medication options with the provider.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Why B12 and folic acid are both needed',
         'learners': ['Client', 'Other family member'], 'readiness': ['Asks questions', 'Wants to learn', 'Tired'],
         'barriers': 'The client is still confused; the brother will help after discharge. Kept it short and will repeat it with the client tomorrow.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'Heavy drinking and little food used up folate and thiamine; the B12 level is also low enough to matter. Without folate and B12 the bone marrow makes large, faulty red cells. Folic acid alone could fix the blood count while the nerves in the feet keep getting worse, so B12 shots are given with it. Thiamine prevents and treats the brain problem causing the confusion and unsteadiness. The blood count improves over weeks; the numbness may improve slowly or not completely. Stopping alcohol and eating regular meals prevent it from coming back.',
         'response': ['Teach-back correct'],
         'evaluation': 'The brother said, “The B12 shots protect the nerves, the folic acid makes the blood, and the thiamine is for the brain. Drinking and not eating caused it.” The client nodded and said, “No more beer instead of food.”',
         'followUp': 'Repeat with the client tomorrow when less confused; social work and dietitian visits.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 4C-07: J. M., MRN 0019 8835.',
         'situation': '54-year-old with megaloblastic anemia (folate and B12) and alcohol use disorder who developed probable Wernicke encephalopathy at 1020; improving on high-dose thiamine.',
         'background': 'Admitted Day 1 after a fall; Hb 84 g/L, MCV 120 fL, folate 4.2 nmol/L, B12 168 pmol/L, methylmalonic acid 0.62 µmol/L (B12 deficiency too). Sore tongue, numb feet, wide-based gait. Last drink Day 1 at 0500; lorazepam 2 mg at 0300 (CIWA-Ar 12). At 1020 confused, nystagmus, truncal ataxia; glucose 5.4 mmol/L. Thiamine 500 mg IV at 1200; Mg 2 g IV 1100–1300 (Mg 0.78 at 1500). B12 IM, folic acid and multivitamin given at 0800. No allergies.',
         'assessment': 'At 1830: P 94 beats/min, BP 132/80 mm Hg, T 37.0° C, SpO₂ 97%. Oriented to person and place; nystagmus only on far gaze; stands with two people. CIWA-Ar 4. Eating soft foods. Sitter at the bedside.',
         'recommendation': 'Thiamine 500 mg IV at 2000 and 0400; no dextrose fluids before thiamine.\nNeurological checks every 2 hours; CIWA-Ar every 4 hours (lorazepam for 10 or more); call for a seizure, CIWA-Ar 20 or more or worse confusion.\nSitter and bed alarm; two people for transfers.\nSoft, cool foods; social work and dietitian tomorrow.',
         'synthesis': True},
    ],

    'checkpoints': [
        anemia_checkpoint('Megaloblastic anemia',
            'Smooth, sore, red tongue, numb feet, wide-based unsteady gait, drinks 8 beers a day; Hb 84 g/L, MCV 121 fL, folate low',
            '<b>Megaloblastic anemia</b> (this client): without folate or B12 the cells cannot make DNA, so they grow large (MCV above 100 fL) and many die in the marrow. Alcohol use and a poor diet cause folate deficiency; B12 deficiency adds nerve damage (numb feet, poor position sense, unsteady gait). <i>Nursing focus:</i> the unsteady gait and numb feet put the client at high risk for falls; the sore tongue makes eating painful (soft, cool, bland food, gentle mouth care); folic acid and B12 are given as ordered, and the alcohol use is part of the plan of care.',
            ['Iron deficiency anemia', 'Aplastic anemia', 'Anemia of chronic kidney disease'], 34),
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client is confused, sways when sitting and has jerking eye movements.',
         'questions': [{'step': 2, 'question': {
             'type': 'dropdown_cloze', 'preamble': '',
             'stem': 'Complete the following sentence by choosing from the lists of options.',
             'cloze': {'text': 'The client is most likely experiencing [[drop0]], as shown by [[drop1]], and the nurse should first [[drop2]].', 'dropdowns': [
                 {'placeholder': 'Select...', 'options': [
                     {'text': 'alcohol withdrawal delirium', 'correct': False},
                     {'text': 'hypoglycemia', 'correct': False},
                     {'text': 'Wernicke encephalopathy', 'correct': True},
                     {'text': 'a stroke', 'correct': False}]},
                 {'placeholder': 'Select...', 'options': [
                     {'text': 'new confusion with nystagmus and truncal ataxia', 'correct': True},
                     {'text': 'a CIWA-Ar score of 9', 'correct': False},
                     {'text': 'a glucose of 5.4 mmol/L', 'correct': False}]},
                 {'placeholder': 'Select...', 'options': [
                     {'text': 'offer orange juice and recheck the glucose in 15 minutes', 'correct': False},
                     {'text': 'stay with the client and report the change to the provider at once', 'correct': True},
                     {'text': 'give lorazepam under the withdrawal protocol', 'correct': False}]},
             ]},
             'explanation': 'Confusion, abnormal eye movements (nystagmus, double vision) and ataxia are the classic signs of Wernicke encephalopathy, brain damage from a lack of thiamine, common with heavy drinking and poor eating. It is an emergency that can leave lasting memory loss, so the nurse keeps the confused, unsteady client safe (stays at the bedside, bed low, alarm on) and reports the change to the provider at once with SBAR. The nurse anticipates an order for high-dose IV thiamine and makes sure no glucose-containing fluid is started before it: glucose uses up the little thiamine left and can make the damage worse. Magnesium is needed for thiamine to work, so the low magnesium is part of the report.<br><br>The glucose of 5.4 mmol/L rules out hypoglycemia, so juice is not needed. A CIWA-Ar of 9 is below the protocol threshold of 10, so lorazepam is not indicated by the protocol, and withdrawal delirium brings severe tremor, sweating, agitation and hallucinations, usually 48–96 hours after the last drink. There is no facial droop or limb weakness to suggest a stroke.',
         }}]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'Treatment and comfort',
         'intro': 'The client has had high-dose thiamine and cannot eat the lunch tray.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Give cyanocobalamin with the folic acid as ordered', 'correctIndex': 0},
                 {'text': 'Hold the cyanocobalamin until the methylmalonic acid result is back', 'correctIndex': 1},
                 {'text': 'Offer soft, cool, bland foods', 'correctIndex': 0},
                 {'text': 'Use an alcohol-based mouthwash after meals', 'correctIndex': 1},
                 {'text': 'Keep the sitter at the bedside while the client is confused', 'correctIndex': 0},
                 {'text': 'Encourage the client to walk alone to the bathroom to improve balance', 'correctIndex': 1},
             ]},
             'explanation': '<b>Indicated:</b> B12 is given with folic acid, as ordered, until B12 deficiency is ruled out, because folic acid alone can correct the anemia while the nerve damage from B12 deficiency goes on. A smooth, sore tongue (glossitis) hurts with hot, spicy or acidic food. A confused client with poor balance needs constant observation to prevent falls.<br><br><b>Not indicated:</b> the nurse does not hold an ordered medication to wait for a result unless the order says so; holding the B12 while folic acid is given risks the nerves. If the nurse is unsure about an order, the nurse clarifies it with the provider or pharmacist before the dose. Alcohol-based mouthwash stings and dries the sore mouth. Walking alone with ataxia and numb feet leads to falls.',
         }},
             {'step': 4, 'question': {
                 'type': 'select_all', 'preamble': '',
                 'stem': 'A sitter, an unregulated care provider (UCP), stays with the client. Which instructions should the nurse give the sitter? <b>Select all that apply.</b>',
                 'options': [
                     {'text': 'Stay within arm’s reach and call the nurse if the client tries to get up alone', 'correct': True},
                     {'text': 'Check the client’s eye movements every hour and record them', 'correct': False},
                     {'text': 'Tell the nurse at once about new shaking, sweating, seeing things or more confusion', 'correct': True},
                     {'text': 'Decide whether the client needs lorazepam from the withdrawal protocol', 'correct': False},
                     {'text': 'Keep the bed low, the bed alarm on and the call bell within reach', 'correct': True},
                     {'text': 'Explain to the brother why the thiamine is given', 'correct': False},
                     {'text': 'Help with mouth care using a soft toothbrush and plain water', 'correct': True},
                 ],
                 'explanation': 'The nurse can assign a UCP tasks that are routine, have a predictable outcome and need no nursing judgment: staying close to prevent falls, keeping the environment safe, helping with hygiene, and reporting what the sitter sees. The nurse gives clear instructions on what to report and when (new tremor, sweating, hallucinations or worse confusion can mean alcohol withdrawal or a worsening Wernicke encephalopathy).<br><br>Assessing the eye movements, deciding on a protocol medication and teaching the family need nursing knowledge and judgment, so they stay with the nurse. The nurse remains accountable for the client and checks on the client and the sitter regularly.',
             }},
         ]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with earlier findings, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with earlier findings. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'Oriented to person and place (person only at 1025)', 'correctIndex': 0},
                 {'text': 'Nystagmus only on far gaze (on looking to either side at 1025)', 'correctIndex': 0},
                 {'text': 'Hb 83 g/L (84 g/L at 0600)', 'correctIndex': 1},
                 {'text': 'Mg 0.78 mmol/L (0.62 mmol/L at 0600)', 'correctIndex': 0},
                 {'text': 'Numbness of both feet (numb at 0800)', 'correctIndex': 1},
             ]},
             'explanation': '<b>Improved:</b> eye signs and confusion often improve within hours to days of high-dose thiamine; magnesium was replaced.<br><br><b>No change (expected):</b> the hemoglobin does not rise on the first day: the reticulocytes rise in 3–5 days and the hemoglobin over the following weeks. Nerve damage from B12 deficiency recovers slowly over months and may not recover completely, which is why B12 was started early.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0730'): 'tp1', ('mar', 'm-thia', '0800'): 'tp1', ('mar', 'm-b12', '0800'): 'tp1', ('mar', 'm-fol', '0800'): 'tp1', ('mar', 'm-mvi', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1025'): 'tp2', ('assessments', '1025'): 'tp2', ('glucose', '1025'): 'tp2', ('nursingNotes', '1025'): 'tp2', ('nursingNotes', '1030'): 'tp2',
    ('vitals', '1230'): 'tp3', ('assessments', '1230'): 'tp3', ('nursingNotes', '1230'): 'tp3', ('mar', 'm-thia-hi', '1200'): 'tp3',
    ('vitals', '1600'): 'tp4', ('assessments', '1600'): 'tp4', ('nursingNotes', '1600'): 'tp4', ('carePlans', '1600'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time', 'Numbness or tingling'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Capillary refill under 3 seconds', 'No edema'], 'Gastrointestinal': ['Sore, smooth tongue', 'Poor appetite'],
                   'Genitourinary': ['Voiding'], 'Musculoskeletal': ['Unsteady gait'], 'Integumentary': ['Pale']},
        'avoid': {'Neurological': ['Confused'], 'Musculoskeletal': ['Steady gait'], 'Integumentary': ['Petechiae'], 'Gastrointestinal': ['Black or bloody stool']}},
    ('assessments', '1025'): {
        'expect': {'Neurological': ['Confused', 'Moves all limbs'], 'Musculoskeletal': ['Unsteady gait'], 'Integumentary': ['Diaphoretic']},
        'avoid': {'Neurological': ['Oriented to person, place and time', 'Weakness'], 'Musculoskeletal': ['Steady gait']}},
    ('assessments', '1230'): {
        'expect': {'Neurological': ['Confused'], 'Gastrointestinal': ['Sore, smooth tongue', 'Poor appetite'], 'Psychosocial': ['Calm']},
        'avoid': {'Neurological': ['Oriented to person, place and time'], 'Gastrointestinal': ['Tolerating diet']}},
    ('assessments', '1600'): {
        'expect': {'Neurological': ['Alert', 'Numbness or tingling'], 'Musculoskeletal': ['Unsteady gait']},
        'avoid': {'Neurological': ['Oriented to person, place and time'], 'Musculoskeletal': ['Steady gait']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Risk for falls', 'Risk for injury'], 'priority': [1]},
    ('carePlans', '1600'): {'accept': ['Imbalanced nutrition: less than body requirements', 'Impaired oral mucous membrane', 'Acute confusion'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Social work', 'Dietitian']},
    ('teaching', '1700'): {'accept': ['Why B12 and folic acid are both needed', 'Thiamine and alcohol'], 'acceptRegex': 'b12|folic|folate|thiamine',
                           'learners': ['Other family member'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
