"""Simulated EHR scenario: anemia of chronic kidney disease on hemodialysis, with transfusion-associated circulatory
overload (blood disorders).

Different from NURS 1021 Unit 1 Case Study 6 (CKD stage 4 not on dialysis, darbepoetin): here a 67-year-old on
hemodialysis (Monday, Wednesday, Friday), who missed several darbepoetin doses, is admitted with fatigue and dyspnea
on exertion, Hb 71 g/L. On Tuesday, a non-dialysis day, a red cell unit is started; 60 minutes in, the client
becomes breathless with crackles, distended neck veins, a high blood pressure and a falling SpO₂ (TACO). The
client makes almost no urine, so the fluid is removed by urgent dialysis, where the rest of the red cells are given.
One checkpoint sets the client's results against the other anemias; another sets TACO against TRALI.

Facts checked against:
- Merck Manual Professional Edition, "Anemia of Chronic Kidney Disease" (2025): normocytic anemia from reduced
  erythropoietin, a low reticulocyte count; iron studies to guide IV iron (ferritin and transferrin saturation
  targets in dialysis); erythropoiesis-stimulating agents (epoetin, darbepoetin) to a Hb of about 100–115 g/L.
- Merck Manual Professional Edition, "Complications of Transfusion" (2025) and Canadian Blood Services, Clinical
  Guide to Transfusion, "Transfusion-associated circulatory overload": dyspnea, orthopnea, crackles, hypoxemia,
  hypertension, distended neck veins, a high BNP, within 12 hours; risk factors: kidney failure, heart failure, a
  positive fluid balance, older age, fast rates; stop the transfusion, sit upright, oxygen, diuretic or (when anuric)
  fluid removal by dialysis. TRALI: hypoxemia with fever and hypotension, normal neck veins, within 6 hours.
- Hemodialysis care: no blood pressure, IV or blood draws in the fistula arm; check the thrill and bruit; red cells
  are best given during dialysis so the fluid and potassium are removed.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js (BNP as MCC prints it). Written for
teaching; flagged for clinician review.
Run: python3 drafts/build_ehr_ckd_anemia.py
"""
from ehr_common import *

MED = 'Internal medicine service'
NEPH = 'Nephrology service'
HD = 'Hemodialysis nurse'
ALL_CHECKS = ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup']

scenario = {
    'id': 'ckd-anemia-taco',
    'version': 3,
    'title': 'Anemia of chronic kidney disease, circulatory overload',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: anemia of chronic kidney disease',
    'draft': True,
    'authorReview': 'New scenario (blood disorders: anemia of CKD). Please review: hemodialysis Monday/Wednesday/Friday, missed darbepoetin doses, Hb 71 g/L with ferritin 420 µg/L and transferrin saturation 0.22; red cells on a non-dialysis day at 100 mL/h from 0930 (weight 2.2 kg above the dry weight); TACO at 1030 (SpO₂ 88%, BP 184/100 mm Hg, crackles, distended neck veins, BNP) and the answer-key reaction record; urgent dialysis with 2.5 L ultrafiltration and the rest of the red cells during dialysis; darbepoetin and iron sucrose restarted at dialysis; the differential and TACO vs TRALI checkpoints; the dietitian referral and fluid teaching. RN-focus revision (Dec 2026): the opening checkpoint now matches clients described by bedside findings (with a few key results) to the type of anemia, rows in a random order, with the nursing focus of each type in the rationale; the TACO vs TRALI question now asks why the nursing care differs and its rationale gives the nursing actions for each. Accuracy review (25 Dec 2026): the teaching now says darbepoetin is given every 2 weeks at dialysis; one note was retimed.',
    'summary': 'A 67-year-old on hemodialysis with anemia of chronic kidney disease becomes breathless during a red cell transfusion on a non-dialysis day.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2 (Tuesday), 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 5C-11 on the medical unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission (a Tuesday).',
        'The client has kidney failure treated with hemodialysis on Monday, Wednesday and Friday, and was admitted yesterday with fatigue and breathlessness on exertion from anemia. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back and a red cell transfusion is ordered.'},
        {'id': 'tp2', **at(2, '1040'), 'title': 'During the transfusion',
         'brief': 'You and the primary nurse started the red cells at 0930. At 1030 the client puts on the call light: “I can’t get my breath.” It is now 1040.'},
        {'id': 'tp3', **at(2, '1200'), 'title': 'Waiting for dialysis', 'requires': ['sbar'],
         'brief': 'The provider was called at 1040 and gave orders at 1045. The dialysis unit will take the client at 1230. It is now 1200.'},
        {'id': 'tp4', **at(2, '1630'), 'title': 'Back from dialysis',
         'brief': 'The client came back from dialysis at 1615 with the rest of the red cells given during dialysis. You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'G. P.', 'age': 67, 'sex': 'Male', 'mrn': '0039 7726', 'codeStatus': 'Full code',
        'allergies': [{'agent': 'Contrast dye (iodinated)', 'reaction': 'hives'}], 'isolation': 'None', 'diet': 'Renal: 2 g sodium, low potassium, low phosphate; fluid 1 L/day',
        'heightCm': 172, 'weightKg': 78.2, 'room': '5C-11', 'admitted': at(1, '1600'),
        'diagnosis': 'Symptomatic anemia of chronic kidney disease; kidney failure on hemodialysis', 'attending': MED,
    },
    'bannerChanges': [],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is sitting on the side of the bed and says, “I’m worn out. Walking to the bathroom makes me puff.” No pain.',
            'Monitor: P 96 beats/min, regular; BP 158/88 mm Hg (right arm); SpO₂ 95% on room air. Oral temperature 36.8° C. Respirations 20 breaths/min; fine crackles at both bases.',
            'Alert and oriented. Skin pale, dry, with scratch marks on the forearms (itching). Capillary refill under 3 seconds. 1+ pitting edema of both ankles. Neck veins not distended sitting up.',
            'Left forearm arteriovenous fistula: thrill felt and bruit heard; no redness. A sign above the bed: “No blood pressure, IV or blood draws in the left arm.”',
            'Makes about 100 mL of urine a day; voided 40 mL at 0630. Bowel sounds present; ate half the renal breakfast. Weight this morning 78.2 kg (dry weight 76.0 kg; last dialysis Monday).',
            'The 20 G IV in the right hand has no redness, swelling or pain; it flushes easily; the dressing is dry and intact.',
            'The client walks with a cane, steady but slow; tired after a few metres; knows to call for help. Moves in bed independently.',
            'Amlodipine 10 mg and sevelamer 800 mg (with breakfast) are due at 0800.',
        ]},
        {**at(2, '1040'), 'text': [
            'You and the primary nurse checked the unit at the bedside at 0925; everything matched. You started it at 0930 at 100 mL/h through the right hand IV (the unit is to run over 3 hours).',
            'Before the transfusion (0925): T 36.8° C, P 94 beats/min, RR 20 breaths/min, BP 156/86 mm Hg, SpO₂ 95% on room air.',
            'At 15 minutes (0945): T 36.8° C, P 94 beats/min, RR 20 breaths/min, BP 158/88 mm Hg, SpO₂ 95%. No symptoms.',
            'At 1030 the client is sitting bolt upright, breathing fast, and says, “I can’t get my breath; I can’t lie down.” A cough with frothy white sputum.',
            'At 1030: T 37.0° C, P 114 beats/min, RR 30 breaths/min, BP 184/100 mm Hg, SpO₂ 88% on room air. Crackles to the middle of both lungs. Neck veins distended at 45 degrees. No hives, itching, back pain or chills.',
            'About 100 mL has run in. The primary nurse stopped the transfusion at 1031 and kept the vein open with 0.9% sodium chloride at the lowest rate with new tubing; you raised the head of the bed and applied oxygen at 4 L/min (SpO₂ 92%). The label and identity match on a second check.',
        ]},
        {**at(2, '1200'), 'text': [
            'The client is sitting upright with the legs down and says, “It’s a little easier, but I still feel like I’m drowning when I lean back.”',
            'Monitor: P 104 beats/min, BP 168/94 mm Hg, SpO₂ 93% on 4 L/min by nasal cannula. Oral temperature 36.9° C. Respirations 24 breaths/min; crackles to the middle of both lungs.',
            'Alert and oriented, anxious. Skin pale and cool; neck veins distended at 45 degrees. Ankle edema 1+.',
            'Fistula thrill and bruit present. Chest X-ray at 1110 shows pulmonary edema. The dialysis unit will take the client at 1230 for dialysis with fluid removal.',
        ]},
        {**at(2, '1630'), 'text': [
            'Back from dialysis at 1615. The client says, “I can breathe again.” Lying with the head of the bed at 30 degrees.',
            'Monitor: P 88 beats/min, BP 138/80 mm Hg, SpO₂ 95% on 1 L/min. Oral temperature 36.8° C. Respirations 18 breaths/min; fine crackles at the bases only.',
            'Alert and oriented. Neck veins flat at 45 degrees. Ankle edema trace. Skin warm and pale.',
            'Fistula: needle sites covered with gauze, dry, no bleeding; thrill and bruit present.',
            'Dialysis report: 2.5 L of fluid removed; weight 75.7 kg after dialysis. The rest of the first unit was discarded; a new red cell unit was given during dialysis without a reaction. Darbepoetin and iron sucrose given IV at dialysis.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s spouse is visiting. The client says, “I don’t understand why the doctor keeps talking about my weight and how much I drink. And I didn’t think the injections mattered.” Both are ready to talk.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting with the head of the bed at 30 degrees.',
            'Monitor: P 86 beats/min, BP 136/78 mm Hg, SpO₂ 96% on room air. Oral temperature 36.8° C. Respirations 16 breaths/min; fine crackles at the bases.',
            'Fistula thrill and bruit present; needle sites dry. Drank 300 mL since returning (fluid allowance 1 L a day; 600 mL taken today).',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '1700'), 'type': 'History and physical', 'author': MED, 'sections': [
            ['Reason for admission', 'Fatigue for 3 weeks and breathlessness after a few steps.'],
            ['History', 'Kidney failure from diabetic nephropathy; hemodialysis for 2 years (Monday, Wednesday, Friday) through a left forearm fistula. Type 2 diabetes, hypertension, heart failure with preserved ejection fraction. Darbepoetin 60 mcg IV every 2 weeks at dialysis; the last three doses were missed while the client was away for a family funeral. No bleeding; stool negative for blood.'],
            ['Medications', 'Amlodipine 10 mg daily, sevelamer 800 mg three times a day with meals, insulin glargine 12 units at bedtime, darbepoetin at dialysis.'],
            ['Examination', 'P 96 beats/min, BP 160/90 mm Hg, SpO₂ 95% on room air. Pale. Fine crackles at the bases; 1+ ankle edema. Weight 78.4 kg (dry weight 76.0 kg).'],
            ['Results', 'Hb 71 g/L (102 g/L 2 months ago), MCV 88 fL, reticulocytes 0.6%, ferritin 420 µg/L, transferrin saturation 0.22, potassium 5.4 mmol/L, creatinine 760 µmol/L.'],
            ['Assessment and plan', 'Symptomatic anemia of CKD after missed darbepoetin. Transfuse 1 unit of red cells on Day 2 over 3 hours, watching for fluid overload; restart darbepoetin and iron sucrose at Wednesday’s dialysis. Renal diet, fluid 1 L/day.'],
        ]},
        {'id': 'event', **at(2, '1100'), 'type': 'Event note', 'author': MED, 'sections': [
            ['Called at 1040', 'Breathless 60 minutes into the red cells (about 100 mL): SpO₂ 88% on room air, RR 30 breaths/min, BP 184/100 mm Hg, P 114 beats/min, crackles to the middle of both lungs, distended neck veins, frothy sputum; afebrile.'],
            ['Assessment', 'Transfusion-associated circulatory overload in a client who makes almost no urine and was already 2.2 kg above the dry weight. TRALI unlikely: hypertensive, afebrile, distended neck veins.'],
            ['Plan', 'Do not restart the unit. Sit upright, oxygen to SpO₂ 92% or higher. Furosemide will not work (anuric): urgent dialysis with fluid removal today (nephrology agrees), with a new red cell unit given during dialysis. Chest X-ray, BNP, potassium.'],
        ]},
        {'id': 'neph', **at(2, '1600'), 'type': 'Dialysis note', 'author': NEPH, 'sections': [
            ['Treatment', 'Hemodialysis 1230–1600 (3.5 hours). Ultrafiltration 2.5 L. Red cells 1 unit given during dialysis. Darbepoetin 60 mcg IV and iron sucrose 100 mg IV given.'],
            ['Result', 'Weight 75.7 kg. BP 138/80 mm Hg. Potassium 4.0 mmol/L after dialysis. SpO₂ 95% on 1 L/min.'],
            ['Plan', 'Regular dialysis on Wednesday; darbepoetin every 2 weeks at dialysis; dietitian review of fluid and potassium.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '1630'), 'by': EVENING, 'text': 'Admitted at 1600 from the dialysis clinic referral. Pale and tired. Fistula thrill and bruit present. Renal diet and 1 L fluid limit explained.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 67-year-old in 5C-11 with anemia of kidney failure, Hb 71 g/L, tired and breathless on exertion. Background: hemodialysis Monday, Wednesday, Friday; missed darbepoetin doses; heart failure with preserved ejection fraction; contrast allergy. Assessment: BP 160/88 mm Hg, SpO₂ 95% on room air, fine crackles at the bases, 1+ ankle edema; weight 78.2 kg (dry weight 76.0 kg). Slept upright on two pillows. Recommendation: red cells ordered for this morning over 3 hours; no BP or IV in the left arm; amlodipine and sevelamer at 0800.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports fatigue and breathlessness walking to the bathroom. T 36.8° C, P 96 beats/min, BP 158/88 mm Hg (right arm), SpO₂ 95% on room air. Fine crackles at both bases; 1+ ankle edema. Fistula thrill and bruit present. Weight 78.2 kg, 2.2 kg above the dry weight. Pale skin with scratch marks. Consent for the red cells signed.'},
        {**at(2, '1035'), 'by': PRIMARY, 'role': 'student', 'text': 'At 1030, 60 minutes into the red cells (about 100 mL): sudden breathlessness and orthopnea, frothy white sputum, RR 30 breaths/min, SpO₂ 88% on room air, BP 184/100 mm Hg, P 114 beats/min, T 37.0° C; crackles to the middle of both lungs; neck veins distended. Transfusion stopped at 1031; vein kept open at the lowest rate with new tubing; head of the bed raised with the legs down; oxygen 4 L/min, SpO₂ 92%. Label and identity match.'},
        {**at(2, '1040'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: suspected transfusion reaction: sudden breathlessness 60 minutes into a red cell unit, SpO₂ 88% on room air, BP 184/100 mm Hg. Background: kidney failure on hemodialysis, makes about 100 mL of urine a day, last dialysis Monday, 2.2 kg above the dry weight; heart failure; Hb 71 g/L; about 100 mL given at 100 mL/h. Assessment: RR 30 breaths/min, P 114 beats/min, T 37.0° C, crackles to the middle of both lungs, distended neck veins, frothy sputum; SpO₂ 92% on 4 L/min sitting upright; transfusion stopped. I think this is circulatory overload. Recommendation: please assess the client now; I am asking whether the client needs urgent dialysis, and for a chest X-ray. Orders received at 1045, read back and verified.'},
        {**at(2, '1115'), 'by': PRIMARY, 'text': 'Blood bank notified at 1045; bag and blood set returned. Chest X-ray done at the bedside at 1110. Dialysis unit booked for 1230.'},
        {**at(2, '1200'), 'by': PRIMARY, 'role': 'student', 'text': 'Sitting upright on 4 L/min: SpO₂ 93%, RR 24 breaths/min, P 104 beats/min, BP 168/94 mm Hg, T 36.9° C. Crackles to the middle of both lungs; neck veins distended. Anxious; reassured, stayed with the client. Fistula thrill and bruit present. BNP 1850 pg/mL, potassium 5.6 mmol/L at 1100. Going to dialysis at 1230 on oxygen with a nurse.'},
        {**at(2, '1630'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Back from dialysis at 1615: 2.5 L removed; weight 75.7 kg. P 88 beats/min, BP 138/80 mm Hg, RR 18 breaths/min, SpO₂ 95% on 1 L/min, T 36.8° C. Fine crackles at the bases only; neck veins flat; trace ankle edema. Fistula needle sites dry; thrill and bruit present. Red cells given during dialysis without a reaction. The client says breathing is much easier.'},
    ],

    'assessments': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'RR 20 breaths/min, unlaboured at rest; fine crackles at both bases; short of breath on exertion.'],
            ['Cardiovascular', 'P 96 beats/min, regular; 1+ ankle edema; neck veins flat sitting up; fistula thrill and bruit present.'],
            ['Gastrointestinal', 'Bowel sounds present; ate half the breakfast.'],
            ['Genitourinary', 'About 100 mL of urine a day.'],
            ['Musculoskeletal', 'Walks with a cane, steady but slow.'],
            ['Integumentary', 'Pale, dry; scratch marks on the forearms.'],
            ['Psychosocial', 'Tired.'],
        ]},
        {**at(2, '1200'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'RR 24 breaths/min; crackles to the middle of both lungs; oxygen 4 L/min; orthopnea.'],
            ['Cardiovascular', 'P 104 beats/min; neck veins distended at 45 degrees; ankle edema 1+; fistula thrill and bruit present.'],
            ['Integumentary', 'Pale, cool.'],
            ['Psychosocial', 'Anxious.'],
        ]},
        {**at(2, '1630'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'RR 18 breaths/min; fine crackles at the bases only; oxygen 1 L/min.'],
            ['Cardiovascular', 'P 88 beats/min; neck veins flat; trace ankle edema; fistula thrill and bruit present.'],
            ['Integumentary', 'Warm, pale; needle sites dry.'],
            ['Psychosocial', 'Calm.'],
        ]},
    ],

    'admissionHistory': {**at(1, '1630'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“I’ve no energy. I get out of breath just walking to the kitchen.”'],
        ['Functional status', 'Walks with a cane at home; drives to dialysis.'],
        ['Support', 'Lives with a spouse.'],
    ]},

    'vitals': [
        {**at(1, '1630'), 'by': EVENING, 't': 36.7, 'p': 96, 'rr': 20, 'sbp': 160, 'dbp': 90, 'spo2': 95, 'pain': 0},
        {**at(2, '0400'), 'by': NIGHT, 't': 36.6, 'p': 92, 'rr': 20, 'sbp': 162, 'dbp': 88, 'spo2': 95, 'pain': 0},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 36.8, 'p': 96, 'rr': 20, 'sbp': 158, 'dbp': 88, 'spo2': 95, 'pain': 0},
        {**at(2, '1030'), 'by': PRIMARY, 'role': 'student', 't': 37.0, 'p': 114, 'rr': 30, 'sbp': 184, 'dbp': 100, 'spo2': 88},
        {**at(2, '1100'), 'by': PRIMARY, 't': 36.9, 'p': 108, 'rr': 26, 'sbp': 172, 'dbp': 96, 'spo2': 92, 'o2': 'NC 4 L/min'},
        {**at(2, '1200'), 'by': PRIMARY, 'role': 'student', 't': 36.9, 'p': 104, 'rr': 24, 'sbp': 168, 'dbp': 94, 'spo2': 93, 'o2': 'NC 4 L/min'},
        {**at(2, '1630'), 'by': PRIMARY, 'role': 'student', 't': 36.8, 'p': 88, 'rr': 18, 'sbp': 138, 'dbp': 80, 'spo2': 95, 'o2': 'NC 1 L/min', 'pain': 0},
        {**at(2, '1830'), 'by': PRIMARY, 't': 36.8, 'p': 86, 'rr': 16, 'sbp': 136, 'dbp': 78, 'spo2': 96, 'pain': 0},
    ],

    'orders': [
        {'id': 'o1', **at(1, '1700'), 'type': 'Admission', 'text': 'Admit to the medical unit, Internal medicine service. Condition: stable.'},
        {'id': 'o2', **at(1, '1700'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '1700'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours. Daily weight before breakfast. Strict intake and output. No blood pressure, IV or blood draws in the left arm (fistula); check the thrill and bruit every shift.'},
        {'id': 'o4', **at(1, '1700'), 'type': 'Diet', 'text': 'Renal diet: 2 g sodium, low potassium, low phosphate. Fluid restriction 1 L/day.'},
        {'id': 'o5', **at(1, '1700'), 'type': 'Medication', 'text': 'Amlodipine 10 mg PO daily at 0800. Hold for SBP below 110 mm Hg.'},
        {'id': 'o6', **at(1, '1700'), 'type': 'Medication', 'text': 'Sevelamer 800 mg PO three times a day with meals (0800, 1200, 1700).'},
        {'id': 'o7', **at(1, '1700'), 'type': 'Medication', 'text': 'Insulin glargine 12 units subcut at 2200. Glucose before meals and at bedtime.'},
        {'id': 'o8', **at(1, '1700'), 'type': 'Laboratory', 'text': 'CBC, reticulocytes, ferritin, transferrin saturation, electrolytes, creatinine at 0600.', 'changes': [{**at(2, '0640'), 'status': 'Resulted'}]},
        {'id': 'o9', **at(1, '1700'), 'type': 'Blood product', 'text': 'Red cells 1 unit IV on Day 2 at 0930, over 3 hours (100 mL/h). Watch for fluid overload.', 'changes': [{**at(2, '1031'), 'status': 'Discontinued', 'note': 'Stopped: suspected circulatory overload'}]},
        {'id': 'o10', **at(2, '1045'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Do not restart the red cells; return the bag to the blood bank. Sit upright. Vital signs and SpO₂ every 15 minutes until dialysis.'},
        {'id': 'o11', **at(2, '1045'), 'type': 'Respiratory', 'mode': 'Telephone order, read back and verified', 'text': 'Oxygen 2–6 L/min to keep SpO₂ 92% or higher.'},
        {'id': 'o12', **at(2, '1045'), 'type': 'Imaging', 'mode': 'Telephone order, read back and verified', 'text': 'Portable chest X-ray now.', 'changes': [{**at(2, '1125'), 'status': 'Resulted'}]},
        {'id': 'o13', **at(2, '1045'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'BNP, potassium, DAT now.', 'changes': [{**at(2, '1130'), 'status': 'Resulted'}]},
        {'id': 'o14', **at(2, '1045'), 'type': 'Consult', 'mode': 'Telephone order, read back and verified', 'text': 'Nephrology: urgent hemodialysis with ultrafiltration today; red cells 1 unit to be given during dialysis.', 'changes': [{**at(2, '1600'), 'status': 'Completed'}]},
        {'id': 'o15', **at(2, '1600'), 'type': 'Medication', 'by': NEPH, 'text': 'Darbepoetin 60 mcg IV every 2 weeks at dialysis (given Day 2). Iron sucrose 100 mg IV at dialysis × 5 doses (dose 1 given Day 2).'},
        {'id': 'o16', **at(2, '1600'), 'type': 'Laboratory', 'by': NEPH, 'text': 'CBC and potassium at 0600.'},
    ],

    'mar': [
        {'id': 'm-amlo', 'order': 'o5', 'name': 'Amlodipine', 'dose': '10 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'], 'assess': ['bp'], 'hold': {'sbpBelow': 110},
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'BP 158/88 mm Hg', 'for': '0800'}]},
        {'id': 'm-sev', 'order': 'o6', 'name': 'Sevelamer', 'dose': '800 mg', 'route': 'PO with meals', 'kind': 'scheduled', 'times': ['0800', '1200', '1700'],
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'With breakfast', 'for': '0800'},
                   {**at(2, '1200'), 'by': PRIMARY, 'status': 'Held', 'note': 'Not eating before dialysis', 'for': '1200'},
                   {**at(2, '1700'), 'by': PRIMARY, 'status': 'Given', 'note': 'With supper', 'for': '1700'}]},
        {'id': 'm-glar', 'order': 'o7', 'name': 'Insulin glargine', 'dose': '12 units', 'route': 'Subcut', 'kind': 'scheduled', 'times': ['2200'], 'site': 'subcut',
         'admin': [{**at(1, '2200'), 'by': EVENING, 'status': 'Given', 'note': 'Right abdomen', 'for': '2200'}]},
        {'id': 'm-darb', 'order': 'o15', 'name': 'Darbepoetin', 'dose': '60 mcg', 'route': 'IV at dialysis', 'kind': 'once',
         'admin': [{**at(2, '1530'), 'by': HD, 'status': 'Given', 'note': 'At dialysis'}]},
        {'id': 'm-iron', 'order': 'o15', 'name': 'Iron sucrose', 'dose': '100 mg', 'route': 'IV at dialysis', 'kind': 'once',
         'admin': [{**at(2, '1530'), 'by': HD, 'status': 'Given', 'note': 'At dialysis, dose 1 of 5'}]},
    ],

    'sbarResponse': {'provider': MED, 'says': 'I agree, this is circulatory overload, not TRALI: the pressure is up, there is no fever and the neck veins are full. Do not restart that unit; send it back to the blood bank. Keep the client sitting upright and give oxygen up to 6 L to keep the saturation at 92% or more. Furosemide will not help: there is almost no urine. I have spoken to nephrology; they will dialyze today with fluid removal and give a new unit of red cells during dialysis. Get a portable chest X-ray, a BNP, potassium and a DAT, and vital signs every 15 minutes until the client goes to dialysis. Call me if the saturation stays below 90%.',
                     'orders': ['o10', 'o11', 'o12', 'o13', 'o14']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Male: 125–170 g/L', 'results': [{**at(1, '1630'), 'value': '71', 'flag': 'L'}, {**at(2, '0600'), 'value': '71', 'flag': 'L'}, {**at(2, '1600'), 'value': '84', 'flag': 'L'}]},
        {'name': 'MCV', 'range': '80–100 fL', 'results': [{**at(2, '0600'), 'value': '88'}]},
        {'name': 'Reticulocytes', 'range': '0.5%–1.5%', 'results': [{**at(2, '0600'), 'value': '0.6%'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(2, '0600'), 'value': '188'}]},
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(2, '0600'), 'value': '6.4'}]},
        {'name': 'Ferritin', 'range': 'Male: 24–336 µg/L', 'results': [{**at(2, '0600'), 'value': '420', 'flag': 'H'}]},
        {'name': 'Transferrin saturation', 'range': '0.20–0.50', 'results': [{**at(2, '0600'), 'value': '0.22'}]},
        {'name': 'Potassium', 'range': '3.5–5.1 mmol/L', 'results': [{**at(2, '0600'), 'value': '5.4', 'flag': 'H'}, {**at(2, '1100'), 'value': '5.6', 'flag': 'H'}, {**at(2, '1600'), 'value': '4.0'}]},
        {'name': 'Creatinine', 'range': 'Male: 49–93 µmol/L', 'results': [{**at(2, '0600'), 'value': '760', 'flag': 'H'}, {**at(2, '1600'), 'value': '340', 'flag': 'H'}]},
        {'name': 'Urea', 'range': '2.1–8.0 mmol/L', 'results': [{**at(2, '0600'), 'value': '26.4', 'flag': 'H'}, {**at(2, '1600'), 'value': '9.8', 'flag': 'H'}]},
        {'name': 'BNP', 'range': '< 100 pg/mL', 'results': [{**at(2, '1100'), 'value': '1850', 'flag': 'H'}]},
        {'name': 'Direct antiglobulin test (DAT)', 'range': 'Negative', 'results': [{**at(2, '1100'), 'value': 'Negative'}]},
    ],
    'imaging': [{**at(2, '1110'), 'title': 'Chest X-ray, portable', 'findings': 'Enlarged heart. Bilateral perihilar haziness, Kerley B lines and small pleural effusions. Compared with Day 1: new.', 'impression': 'Pulmonary edema.'}],
    'micro': [],
    'infusions': [],
    'io': [
        {**at(2, '0630'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 40, 'note': 'Voided'},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 150, 'note': 'Breakfast fluids (of the 1 L allowance)'},
        {**at(2, '1035'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 100, 'note': 'Red cells, stopped at 1031'},
        {**at(2, '1615'), 'by': HD, 'kind': 'output', 'route': 'Dialysis (fluid removed)', 'amount': 2500, 'note': 'Ultrafiltration'},
        {**at(2, '1615'), 'by': HD, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 300, 'note': 'Red cells during dialysis'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 450, 'note': 'Since 0800 (lunch and supper fluids)'},
    ],
    'glucose': [
        {**at(2, '0730'), 'by': NIGHT, 'value': 8.2},
        {**at(2, '1130'), 'by': PRIMARY, 'value': 9.4},
        {**at(2, '1700'), 'by': PRIMARY, 'value': 7.6},
    ],
    'weights': [{**at(1, '1630'), 'by': EVENING, 'kg': 78.4, 'note': 'Dry weight 76.0 kg'}, {**at(2, '0600'), 'by': NIGHT, 'kg': 78.2, 'note': 'Before breakfast'}, {**at(2, '1615'), 'by': HD, 'kg': 75.7, 'note': 'After dialysis'}],
    'lines': [
        {'name': 'Peripheral IV, 20 G, right hand', 'inserted': at(1, '1630'), 'insertedBy': EVENING, 'checks': [
            {**at(2, '0200'), 'by': NIGHT, 'text': 'No redness or swelling; flushed.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'}]},
    ],
    'respiratory': [
        {**at(2, '1032'), 'by': PRIMARY, 'text': 'Oxygen 4 L/min by nasal cannula; sitting upright; SpO₂ 88% → 92%.'},
        {**at(2, '1615'), 'by': PRIMARY, 'text': 'Oxygen 1 L/min after dialysis; SpO₂ 95%.'},
        {**at(2, '1800'), 'by': PRIMARY, 'text': 'Oxygen stopped; SpO₂ 96% on room air.'},
    ],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'Crutches, cane or walker', 15],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Weak', 10], ['Mental status', 'Knows own limits', 0]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'Slightly limited', 3], ['Moisture', 'Rarely moist', 4], ['Activity', 'Walks occasionally', 3],
            ['Mobility', 'No limitation', 4], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'No apparent problem', 3]]),
    ],

    'transfusions': [
        {**at(2, '1040'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0428 26 602273 (A Rh negative)',
         'checks': ALL_CHECKS, 'start': '0930',
         'pre': {'t': 36.8, 'p': 94, 'rr': 20, 'sbp': 156, 'dbp': 86, 'spo2': 95}, 'at15': {'t': 36.8, 'p': 94, 'rr': 20, 'sbp': 158, 'dbp': 88, 'spo2': 95},
         'rate': '100 mL/h', 'volume': 100, 'reaction': 'Suspected reaction',
         'signs': ['Shortness of breath', 'Crackles', 'Hypertension', 'Tachycardia', 'Anxiety or sense of doom'],
         'actions': ['Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Stayed with the client', 'Checked the vital signs', 'Notified the provider', 'Notified the blood bank', 'Rechecked the label and the client’s identity', 'Raised the head of the bed', 'Gave oxygen', 'Returned the bag and tubing to the blood bank'],
         'comment': 'At 1030: RR 30 breaths/min, SpO₂ 88% on room air, BP 184/100 mm Hg, P 114 beats/min, T 37.0° C; crackles to the middle of both lungs, distended neck veins, frothy sputum. Stopped at 1031; vein kept open at the lowest rate.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match'],
                     'signs': ['Shortness of breath', 'Crackles', 'Hypertension', 'Tachycardia'], 'avoidSigns': ['Hypotension', 'Fever or chills', 'Hives or itching', 'Back or flank pain'],
                     'actions': ['Stopped the transfusion', 'Raised the head of the bed', 'Gave oxygen', 'Notified the provider', 'Notified the blood bank'],
                     'avoidActions': ['Resumed the transfusion as ordered', 'Slowed the rate as ordered']}},
        {**at(2, '1615'), 'by': HD, 'product': 'Packed red blood cells', 'unitNo': 'C0428 26 602291 (A Rh negative)',
         'checks': ALL_CHECKS, 'start': '1300',
         'pre': {'t': 36.8, 'p': 100, 'rr': 22, 'sbp': 160, 'dbp': 90, 'spo2': 94}, 'at15': {'t': 36.8, 'p': 98, 'rr': 22, 'sbp': 156, 'dbp': 88, 'spo2': 94},
         'rate': 'Over 2 hours during dialysis', 'volume': 300, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Given into the dialysis circuit; completed at 1500.'},
    ],

    'carePlanProblems': [
        'Activity intolerance', 'Fatigue', 'Excess fluid volume', 'Impaired gas exchange', 'Decreased cardiac output', 'Risk for falls',
        'Anxiety', 'Ineffective health management', 'Risk for infection', 'Impaired skin integrity',
    ],
    'teachingTopics': [
        'Fluid and salt limits between dialysis', 'Why darbepoetin matters', 'Daily weights at home', 'Protecting the fistula',
        'Signs of fluid overload to report', 'Low-potassium foods',
    ],
    'carePlans': [
        {'id': 'cp-act', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Activity intolerance', 'priority': 1,
         'relatedTo': 'Related to reduced oxygen-carrying capacity (Hb 71 g/L) from too little erythropoietin, and fluid overload.',
         'evidence': 'Breathless walking to the bathroom; fatigue; P 96 beats/min at rest.',
         'goal': 'By discharge, the client walks to the bathroom and back without stopping, with SpO₂ 92% or higher and P below 110 beats/min.',
         'interventions': [
             ['Cluster care and plan rest between activities.', 'Saves energy while the hemoglobin is low.'],
             ['Check P, RR and SpO₂ before and after walking.', 'Shows tolerance and guides progress.'],
             ['Give the red cells slowly as ordered and watch for overload.', 'Raises oxygen delivery; the client cannot excrete extra fluid.'],
             ['Walk with the cane and one person; call for help before getting up.', 'Prevents falls when tired and short of breath.'],
         ]},
        {'id': 'cp-fluid', **at(2, '1200'), 'by': PRIMARY, 'role': 'student', 'problem': 'Excess fluid volume', 'priority': 1,
         'relatedTo': 'Related to kidney failure (almost no urine) and a transfusion on a non-dialysis day.',
         'evidence': 'Weight 2.2 kg above the dry weight; crackles to the middle of both lungs; distended neck veins; BP 184/100 mm Hg; SpO₂ 88% on room air; BNP 1850 pg/mL.',
         'goal': 'By the end of the shift, the client breathes comfortably lying at 30 degrees, SpO₂ 92% or higher on 2 L/min or less, neck veins flat, and weight at or near the dry weight.',
         'interventions': [
             ['Sit upright with the legs down; oxygen to keep SpO₂ 92% or higher.', 'Pools blood in the legs and eases breathing.'],
             ['Respiratory rate, SpO₂, lung sounds and vital signs every 15 minutes until dialysis.', 'Detects worsening pulmonary edema.'],
             ['Keep the IV at the lowest rate; no extra fluids; keep the 1 L fluid limit.', 'Prevents more volume.'],
             ['Get the client to dialysis on oxygen with a nurse; weigh after dialysis.', 'Fluid removal by dialysis is the treatment when the kidneys do not work.'],
             ['Stay with the client and explain each step.', 'Breathlessness causes fear, which increases oxygen demand.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-fluid', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Met',
         'text': 'After dialysis with 2.5 L removed: weight 75.7 kg (dry weight 76.0 kg), SpO₂ 96% on room air at 1830, RR 16 breaths/min, fine crackles at the bases only, neck veins flat, BP 136/78 mm Hg. Lying at 30 degrees comfortably.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1600'), 'by': NEPH, 'discipline': 'Provider', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Missed darbepoetin doses; Hb 71 g/L.', 'goal': 'Hb 100–115 g/L without transfusion.',
         'plan': 'Darbepoetin every 2 weeks and a course of iron sucrose at dialysis; any further red cells during dialysis only.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Dietitian', 'communication': 'Referral sent',
         'problem': 'Weight gain of 2.2 kg between dialysis; potassium 5.4–5.6 mmol/L; fluid and salt limits not clear to the client.', 'goal': 'The client gains no more than 2 kg between dialysis sessions and keeps the potassium in range.',
         'plan': 'Dietitian to see the client and spouse tomorrow: fluid limits, salt, low-potassium choices, phosphate binder timing.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Fluid and salt limits between dialysis',
         'learners': ['Client', 'Spouse or partner'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Tired'],
         'barriers': 'Tired after dialysis; used a measuring cup and kept it short.',
         'methods': ['Explanation', 'Demonstration', 'Teach-back'],
         'content': 'The kidneys no longer remove fluid, so everything taken in stays until dialysis; why the transfusion caused breathlessness; 1 L of fluid a day, including soup, ice and jelly; less salt reduces thirst; weigh every morning and call the dialysis unit for a gain of more than 2 kg or breathlessness lying down; why the darbepoetin injection every 2 weeks at dialysis matters for the hemoglobin.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “One litre a day, ice counts, and if I gain more than 2 kilos or can’t lie flat, I call.” The spouse measured 1 L with the cup.',
         'followUp': 'Dietitian visit tomorrow; review the darbepoetin schedule at Wednesday’s dialysis.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 5C-11: G. P., MRN 0039 7726.',
         'situation': '67-year-old with anemia of kidney failure on hemodialysis who had transfusion-associated circulatory overload at 1030; better after urgent dialysis.',
         'background': 'Hb 71 g/L after missed darbepoetin doses. Red cells started at 0930 on a non-dialysis day, 2.2 kg above the dry weight; at 1030 SpO₂ 88%, BP 184/100 mm Hg, crackles, distended neck veins (about 100 mL given). Stopped; oxygen; chest X-ray pulmonary edema; BNP 1850. Dialysis 1230–1600: 2.5 L removed, a new unit of red cells given during dialysis, darbepoetin and iron sucrose given. Heart failure with preserved ejection fraction; diabetes; contrast allergy.',
         'assessment': 'At 1830: P 86 beats/min, BP 136/78 mm Hg, RR 16 breaths/min, SpO₂ 96% on room air, T 36.8° C. Fine crackles at the bases; neck veins flat. Weight 75.7 kg. Hb 84 g/L, potassium 4.0 mmol/L after dialysis. Fistula thrill and bruit present, needle sites dry. Fluid 600 mL of 1 L taken today.',
         'recommendation': 'Respiratory rate, SpO₂ and lung sounds every 4 hours; call for SpO₂ below 92% or breathlessness lying down.\nNo blood pressure, IV or blood draws in the left arm; check the needle sites for bleeding and the thrill and bruit.\nFluid 400 mL left for today; glargine at 2200, glucose at bedtime.\nWeight and CBC, potassium at 0600. Dietitian tomorrow; dialysis Wednesday.',
         'synthesis': True},
    ],

    'checkpoints': [
        anemia_checkpoint('Anemia of chronic kidney disease',
            'Worn out after a few metres, itchy skin, ankle edema, left arm fistula; Hb 71 g/L, MCV 88 fL, ferritin 420 µg/L, creatinine 760 µmol/L',
            '<b>Anemia of CKD</b> (this client): the failing kidneys make too little erythropoietin, so the marrow makes too few red cells of normal size; the ferritin is normal or high. The client also carries extra fluid between dialysis sessions (edema, crackles, weight above the dry weight). <i>Nursing focus:</i> because the client has little room for extra volume, a transfusion is given slowly with close watching of the breathing, blood pressure and lungs; the fistula arm is protected; missed erythropoiesis-stimulating agent doses and the fluid limit are part of the teaching.',
            ['Iron deficiency anemia', 'Aplastic anemia', 'Thalassemia'], 32),
        {'id': 'cj2', 'tp': 'tp2', 'title': 'During the transfusion',
         'intro': 'The client is breathless 60 minutes into the red cells.',
         'questions': [{'step': 4, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The nurse finds the client sitting bolt upright with SpO₂ 88%, crackles and BP 184/100 mm Hg. Which actions should the nurse take? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Stop the transfusion', 'correct': True},
                 {'text': 'Lay the client flat with the legs raised', 'correct': False},
                 {'text': 'Give oxygen', 'correct': True},
                 {'text': 'Increase the 0.9% sodium chloride to flush the line', 'correct': False},
                 {'text': 'Keep the client sitting upright with the legs down', 'correct': True},
                 {'text': 'Notify the provider and the blood bank', 'correct': True},
                 {'text': 'Take the next blood pressure on the left (fistula) arm', 'correct': False},
             ],
             'explanation': '<b>Correct:</b> breathlessness, hypoxemia, crackles and a high blood pressure during a transfusion are a suspected reaction (here circulatory overload): the transfusion is stopped, the client sits upright with the legs down to reduce the blood returning to the heart, oxygen is given, and the provider and blood bank are notified.<br><br><b>Incorrect:</b> lying flat with raised legs sends more blood to the lungs. Running more fluid adds to the overload; the vein is kept open at the lowest rate. Blood pressures are never taken on the fistula arm: the cuff can clot the fistula, the client’s lifeline for dialysis.',
         }}]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'Overload or lung injury?',
         'intro': 'Tell circulatory overload from transfusion-related acute lung injury.',
         'questions': [{'step': 2, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse analyzes the findings, because the nursing care for the two reactions differs. For each finding, specify whether it is more consistent with transfusion-associated circulatory overload (TACO) or transfusion-related acute lung injury (TRALI).',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['TACO', 'TRALI'], 'rows': [
                 {'text': 'Blood pressure 184/100 mm Hg', 'correctIndex': 0},
                 {'text': 'Fever and a falling blood pressure', 'correctIndex': 1},
                 {'text': 'Distended neck veins and a BNP of 1850 pg/mL', 'correctIndex': 0},
                 {'text': 'Breathing improves once fluid is removed', 'correctIndex': 0},
                 {'text': 'Normal heart size and neck veins with white-out of both lungs', 'correctIndex': 1},
             ]},
             'explanation': 'Both cause sudden breathlessness, hypoxemia and crackles during or soon after a transfusion. <b>TACO</b> is too much volume for the heart and kidneys: high blood pressure, distended neck veins, a high BNP, an enlarged heart on X-ray, and improvement with diuretics or, for a client on dialysis, fluid removal. <b>TRALI</b> is lung injury from antibodies in the donor plasma: fever, low blood pressure, normal neck veins and heart size, and it does not respond to fluid removal. This client’s high blood pressure, full neck veins, BNP and response to dialysis point to TACO.<br><br><i>Nursing focus:</i> for both, the nurse stops the transfusion, keeps the line open, gives oxygen, stays with the client and notifies the provider and the blood bank. With TACO, the client sits upright with the legs down and the nurse anticipates a diuretic or, for a client on dialysis, urgent fluid removal; later units run more slowly. With TRALI, the blood pressure may need fluids and the breathing may need the rapid response team; a diuretic can make it worse. Either way, the nurse records the reaction and sends the bag and tubing to the blood bank as policy requires.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with the findings at 1030, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings at 1030. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'SpO₂ 96% on room air (88% on room air at 1030)', 'correctIndex': 0},
                 {'text': 'Weight 75.7 kg (78.2 kg this morning)', 'correctIndex': 0},
                 {'text': 'Neck veins flat (distended at 1030)', 'correctIndex': 0},
                 {'text': 'Fistula thrill and bruit present', 'correctIndex': 1},
                 {'text': 'Hb 84 g/L (71 g/L this morning)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> dialysis removed 2.5 L, bringing the weight to the dry weight, so the lungs and neck veins cleared and the oxygen could be stopped; the red cells given during dialysis raised the hemoglobin without adding volume.<br><br><b>No change:</b> the fistula still has a thrill and bruit, as it should; it is checked every shift because a fistula can clot after low blood pressure or pressure on the arm.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0800'): 'tp1', ('mar', 'm-amlo', '0800'): 'tp1', ('mar', 'm-sev', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1030'): 'tp2', ('transfusions', '1040'): 'tp2', ('nursingNotes', '1035'): 'tp2', ('nursingNotes', '1040'): 'tp2',
    ('vitals', '1200'): 'tp3', ('assessments', '1200'): 'tp3', ('nursingNotes', '1200'): 'tp3', ('carePlans', '1200'): 'tp3',
    ('vitals', '1630'): 'tp4', ('assessments', '1630'): 'tp4', ('nursingNotes', '1630'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Crackles', 'Short of breath'],
                   'Cardiovascular': ['Regular rhythm', 'Edema', 'Fistula thrill and bruit present'], 'Gastrointestinal': ['Bowel sounds present'],
                   'Musculoskeletal': ['Steady gait'], 'Integumentary': ['Pale', 'Dry'], 'Psychosocial': ['Tired']},
        'avoid': {'Cardiovascular': ['Fistula thrill or bruit absent', 'No edema', 'Neck veins distended'], 'Respiratory': ['Breath sounds clear']}},
    ('assessments', '1200'): {
        'expect': {'Respiratory': ['Crackles', 'Short of breath', 'Oxygen in use'], 'Cardiovascular': ['Tachycardic', 'Neck veins distended', 'Edema', 'Fistula thrill and bruit present'],
                   'Integumentary': ['Pale', 'Cool'], 'Psychosocial': ['Anxious']},
        'avoid': {'Respiratory': ['Breath sounds clear'], 'Cardiovascular': ['Fistula thrill or bruit absent'], 'Integumentary': ['Hot', 'Flushed']}},
    ('assessments', '1630'): {
        'expect': {'Respiratory': ['Crackles', 'Oxygen in use'], 'Cardiovascular': ['Fistula thrill and bruit present'], 'Psychosocial': ['Calm']},
        'avoid': {'Cardiovascular': ['Neck veins distended', 'Fistula thrill or bruit absent', 'Tachycardic'], 'Respiratory': ['Laboured']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Activity intolerance', 'Fatigue', 'Excess fluid volume'], 'priority': [1, 2]},
    ('carePlans', '1200'): {'accept': ['Excess fluid volume', 'Impaired gas exchange'], 'priority': [1]},
    ('interprofessional', '1830'): {'accept': ['Dietitian']},
    ('teaching', '1700'): {'accept': ['Fluid and salt limits between dialysis', 'Daily weights at home', 'Signs of fluid overload to report'], 'acceptRegex': 'fluid|weigh',
                           'learners': ['Client', 'Spouse or partner'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
