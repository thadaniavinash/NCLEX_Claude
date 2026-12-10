"""Simulated EHR scenario: beta-thalassemia major on a transfusion day, with an allergic transfusion reaction
(blood disorders).

Different from NURS 1021 Unit 1 Case Study 8 (cardiac iron overload with heart failure): here a 19-year-old who has
had red cells every 3–4 weeks since infancy is in hospital for 2 days for a cardiac MRI, an endocrine review and the
monthly transfusion. Thirty minutes into the first unit, hives and itching appear without breathing problems or a
fall in blood pressure (a mild allergic reaction): the transfusion is stopped, an antihistamine is given and, on the
provider's order, the same unit is restarted slowly. The cardiac MRI shows iron in the heart; the client has been
missing deferasirox doses, so chelation is intensified and taught.

Facts checked against:
- Merck Manual Professional Edition, "Thalassemias" (2025): beta-thalassemia major: severe microcytic anemia from
  infancy, ineffective erythropoiesis, transfusion dependence; iron overload from transfusions damages the heart
  (the leading cause of death), liver and endocrine glands (hypogonadism, diabetes, hypothyroidism, osteoporosis);
  chelation with deferasirox, deferoxamine or deferiprone, guided by ferritin and MRI (cardiac T2* below 20 ms means
  cardiac iron).
- Thalassaemia International Federation, Guidelines for the management of transfusion-dependent thalassaemia (4th
  ed., 2021): pre-transfusion Hb 95–105 g/L; transfusions every 2–5 weeks; deferasirox film-coated tablets once daily;
  monitor creatinine, ALT, hearing and vision.
- Canadian Blood Services, Clinical Guide to Transfusion, "Allergic reactions": hives or itching alone (no
  hypotension, wheeze or swelling of the lips or throat): stop, assess, give an antihistamine; the same unit may be
  restarted slowly on the physician's order once the hives fade; anaphylaxis is never restarted.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js. Written for teaching; flagged for clinician
review.
Run: python3 drafts/build_ehr_thalassemia.py
"""
from ehr_common import *

HEME = 'Hematology service'
ALL_CHECKS = ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup']

scenario = {
    'id': 'thalassemia-transfusion-day',
    'version': 1,
    'title': 'Beta-thalassemia major, transfusion day',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: thalassemia',
    'draft': True,
    'authorReview': 'New scenario (blood disorders: thalassemia). Please review: beta-thalassemia major, pre-transfusion Hb 82 g/L, ferritin 2850 µg/L, cardiac MRI T2* 14 ms, missed deferasirox doses; the allergic reaction at 0945 (hives and itching only), diphenhydramine 25 mg IV at 1015 and the same unit restarted at half rate at 1030 on the provider’s order (two answer-key transfusion records); drowsiness and fall precautions after diphenhydramine; deferasirox 1260 mg (about 24 mg/kg) with deferoxamine added 5 nights a week; amenorrhea and low bone density referred to endocrinology; the differential matrix; pharmacy entry and teaching.',
    'summary': 'A 19-year-old with beta-thalassemia major gets hives during the monthly red cell transfusion; the cardiac MRI shows iron in the heart.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 8A-06 on the hematology unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of a 2-day stay.',
        'The client has beta-thalassemia major and has needed red cell transfusions every 3–4 weeks since infancy. Yesterday the client had a cardiac MRI and endocrine tests; today is the monthly transfusion of 2 units. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back.'},
        {'id': 'tp2', **at(2, '1000'), 'title': 'During the transfusion',
         'brief': 'You and the primary nurse started the first unit at 0915. At 0945 the client calls: “I’m so itchy.” It is now 1000.'},
        {'id': 'tp3', **at(2, '1100'), 'title': 'Restarting the unit', 'requires': ['sbar'],
         'brief': 'The provider was called at 1000. Diphenhydramine was given at 1015 and the same unit restarted at half the rate at 1030, as ordered. It is now 1100.'},
        {'id': 'tp4', **at(2, '1530'), 'title': 'After the transfusion',
         'brief': 'Both units have been given. The provider has reviewed the MRI with the client. You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'S. R.', 'age': 19, 'sex': 'Female', 'mrn': '0091 4407', 'codeStatus': 'Full code',
        'allergies': [], 'isolation': 'None', 'diet': 'Regular',
        'heightCm': 154, 'weightKg': 52, 'room': '8A-06', 'admitted': at(1, '0800'),
        'diagnosis': 'Beta-thalassemia major; transfusional iron overload', 'attending': HEME,
    },
    'bannerChanges': [{**at(2, '1000'), 'field': 'allergies', 'value': [{'agent': 'Red cell transfusion', 'reaction': 'hives (allergic reaction, Day 2)'}]}],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is sitting up on the bed scrolling on a phone and says, “I always feel wiped out the week before my blood. Can we start soon? I have a class at four.” No pain.',
            'Monitor: P 96 beats/min, regular; BP 106/62 mm Hg; SpO₂ 99% on room air. Oral temperature 36.7° C. Respirations 16 breaths/min; breath sounds clear.',
            'Alert and oriented. Skin pale with a bronze-grey tinge; sclerae slightly yellow. Prominent cheekbones and forehead. Capillary refill under 3 seconds. Soft systolic murmur. No edema.',
            'The spleen was removed at age 12. The liver edge is felt 3 cm below the ribs. Bowel sounds present; ate breakfast.',
            'Voiding clear yellow urine. Short for age (154 cm); periods stopped a year ago.',
            'The 22 G IV in the left forearm (inserted at 0700) has no redness, swelling or pain; it flushes easily; the dressing is dry and intact.',
            'Walks steadily without help. Skin intact.',
            'Deferasirox 1260 mg and folic acid 5 mg are due at 0800. The client says, “Honestly I skip the deferasirox a few times a week. It upsets my stomach.”',
        ]},
        {**at(2, '1000'), 'text': [
            'You and the primary nurse checked the first unit at the bedside at 0910; everything matched. You started it at 0915 at 150 mL/h.',
            'Before the transfusion (0910): T 36.7° C, P 94 beats/min, RR 16 breaths/min, BP 106/62 mm Hg, SpO₂ 99% on room air.',
            'At 15 minutes (0930): T 36.7° C, P 94 beats/min, RR 16 breaths/min, BP 108/62 mm Hg, SpO₂ 99%. No symptoms.',
            'At 0945 the client is scratching the chest and arms. Raised red wheals on the upper chest, neck and both forearms. T 36.8° C, P 100 beats/min, RR 18 breaths/min, BP 110/64 mm Hg, SpO₂ 99%. No wheeze or stridor; breathing comfortably; lips and tongue not swollen; no dizziness, back pain or chills. About 75 mL has run in.',
            'The primary nurse stopped the transfusion at 0946 and kept the vein open with 0.9% sodium chloride and new tubing; you stayed with the client. The label and identity match on a second check.',
        ]},
        {**at(2, '1100'), 'text': [
            'The client is drowsy but rousable and says, “The itch is gone. I feel sleepy.” The wheals have faded to faint pink marks.',
            'Monitor: P 92 beats/min, BP 108/64 mm Hg, SpO₂ 99% on room air. Oral temperature 36.7° C. Respirations 16 breaths/min; no wheeze.',
            'Diphenhydramine 25 mg IV was given at 1015. The same unit was restarted at 1030 at 75 mL/h, as ordered.',
            'Before the restart (1028): T 36.7° C, P 90 beats/min, RR 16 breaths/min, BP 108/62 mm Hg, SpO₂ 99%. At 15 minutes (1045): T 36.7° C, P 92 beats/min, RR 16 breaths/min, BP 108/64 mm Hg, SpO₂ 99%. No new hives or itching.',
            'The client wants to get up to the bathroom alone.',
        ]},
        {**at(2, '1530'), 'text': [
            'The client is awake and sitting up. No hives or itching since 1015. The second unit (started 1310) finished at 1500 without a reaction.',
            'Monitor: P 84 beats/min, BP 112/66 mm Hg, SpO₂ 99% on room air. Oral temperature 36.6° C. Respirations 16 breaths/min; breath sounds clear, no crackles.',
            'Alert and oriented. Lips and nail beds pinker. No edema. Voiding.',
            'The hematologist explained the MRI at 1430: there is iron in the heart muscle. The client is quiet and says, “So the deferasirox actually matters. I didn’t know it could hurt my heart.”',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s mother has arrived to drive the client home tomorrow. The client asks about the new night-time pump (deferoxamine) and how to take the deferasirox without feeling sick.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting, alert, and practising with the deferoxamine pump and the needle set with the mother.',
            'Monitor: P 82 beats/min, BP 112/64 mm Hg, SpO₂ 99% on room air. Oral temperature 36.6° C. Respirations 16 breaths/min.',
            'No hives. IV site clean. Drank 1200 mL and voided 1050 mL today.',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '0900'), 'type': 'Admission note', 'author': HEME, 'sections': [
            ['Reason for admission', 'Planned 2-day stay: cardiac MRI (T2*), endocrine review, monthly transfusion.'],
            ['History', 'Beta-thalassemia major diagnosed at 9 months (Hb electrophoresis: no HbA, HbF 96%). Red cells every 3–4 weeks since infancy. Splenectomy at age 12. Deferasirox since age 4; adherence poor for the past year (about 4 doses a week). No previous transfusion reactions.'],
            ['Endocrine', 'Periods stopped 12 months ago. Bone density low for age (Z-score −2.3). Fasting glucose 6.4 mmol/L.'],
            ['Medications', 'Deferasirox 1260 mg PO daily (about 24 mg/kg), folic acid 5 mg daily, penicillin V 300 mg twice daily (after splenectomy), vitamin D 2000 units daily.'],
            ['Social', 'University student, lives with parents. No alcohol, smoking or drugs.'],
            ['Plan', 'Cardiac MRI and echocardiogram Day 1. Red cells 2 units Day 2 (phenotype-matched). Endocrinology referral. Review chelation after the MRI.'],
        ]},
        {'id': 'react', **at(2, '1005'), 'type': 'Event note', 'author': HEME, 'sections': [
            ['Called at 1000', 'Hives and itching on the chest, neck and forearms 30 minutes into the first unit (about 75 mL). BP 110/64 mm Hg, SpO₂ 99%, no wheeze, no swelling of the lips or tongue, afebrile.'],
            ['Assessment', 'Mild allergic transfusion reaction (hives only). No signs of anaphylaxis or hemolysis.'],
            ['Plan', 'Diphenhydramine 25 mg IV. Restart the same unit at half the rate once the hives fade, with vital signs at restart and at 15 minutes. Stop again and call for any wheeze, swelling, low blood pressure or worsening hives. Record the reaction; consider premedication before future transfusions.'],
        ]},
        {'id': 'mri', **at(2, '1430'), 'type': 'Progress note', 'author': HEME, 'sections': [
            ['Results', 'Cardiac MRI T2* 14 ms (cardiac iron present; below 20 ms), ejection fraction 58% on echocardiogram. Liver iron 12 mg/g dry weight. Ferritin 2850 µg/L.'],
            ['Assessment', 'Moderate cardiac iron loading with poor deferasirox adherence. Heart function still normal.'],
            ['Plan', 'Continue deferasirox, taken in the evening with a light meal to ease nausea. Add deferoxamine 2 g subcut over 10 hours overnight, 5 nights a week, from tonight. Home care nursing for the pump. Repeat MRI in 12 months. Endocrinology for amenorrhea and bone density. Premedication with an antihistamine before future transfusions.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '1600'), 'by': EVENING, 'text': 'Back from the cardiac MRI and echocardiogram. Endocrine blood tests drawn. The client went out for supper with friends and returned at 2000.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 19-year-old in 8A-06 with beta-thalassemia major, here for the monthly transfusion of 2 units today. Background: transfusions every 3–4 weeks since infancy; splenectomy; deferasirox with poor adherence; cardiac MRI yesterday, results pending; periods stopped a year ago. Assessment: P 96 beats/min, BP 106/62 mm Hg; pale and tired; slept well. IV inserted at 0700. Hb 82 g/L at 0600. Recommendation: red cells crossmatched and ready at 0900; deferasirox and folic acid at 0800; penicillin V at 0800.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports fatigue before the transfusion; no pain. T 36.7° C, P 96 beats/min, BP 106/62 mm Hg, SpO₂ 99% on room air. Pale with a bronze tinge; slightly yellow sclerae; soft systolic murmur; liver edge 3 cm below the ribs. The client reports missing deferasirox about 3 times a week because of nausea. Hb 82 g/L. Consent for 2 units signed.'},
        {**at(2, '0950'), 'by': PRIMARY, 'role': 'student', 'text': 'At 0945, 30 minutes into the first unit (about 75 mL): itching and raised wheals on the upper chest, neck and forearms. T 36.8° C, P 100 beats/min, BP 110/64 mm Hg, RR 18 breaths/min, SpO₂ 99%. No wheeze, stridor, lip or tongue swelling, dizziness, chills or back pain. Transfusion stopped at 0946; vein kept open with 0.9% sodium chloride and new tubing; label and identity rechecked: they match.'},
        {**at(2, '1000'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: hives and itching on the chest, neck and forearms 30 minutes into the first red cell unit. Background: beta-thalassemia major, transfused every 3–4 weeks, no previous reactions; about 75 mL given at 150 mL/h. Assessment: BP 110/64 mm Hg, P 100 beats/min, SpO₂ 99%, T 36.8° C; no wheeze, no swelling of the lips or tongue, breathing comfortably; transfusion stopped and the line kept open. I think this is a mild allergic reaction. Recommendation: I am asking for an antihistamine and whether to restart this unit. Orders received at 1005, read back and verified.'},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'text': 'Diphenhydramine 25 mg IV given at 1015. Hives faded by 1025. Same unit restarted at 1030 at 75 mL/h; no hives or itching at 15 minutes. Drowsy but rousable; P 92 beats/min, BP 108/64 mm Hg, SpO₂ 99%. Bed in the low position, call bell within reach; asked to call before getting up because of the drowsiness. Blood bank informed of the reaction.'},
        {**at(2, '1300'), 'by': PRIMARY, 'text': 'First unit completed at 1250 without further hives. Second unit started at 1310 at 150 mL/h after the bedside check.'},
        {**at(2, '1530'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Both units given; the second without a reaction (1310–1500). P 84 beats/min, BP 112/66 mm Hg, RR 16 breaths/min, SpO₂ 99%, T 36.6° C. Breath sounds clear, no edema. No hives since 1015; alert, no longer drowsy. The client understands the MRI shows iron in the heart and wants to learn the new night-time pump.'},
    ],

    'assessments': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'RR 16 breaths/min, clear.'],
            ['Cardiovascular', 'P 96 beats/min, regular; soft systolic murmur; capillary refill under 3 seconds; no edema.'],
            ['Gastrointestinal', 'Bowel sounds present; ate breakfast; liver edge 3 cm below the ribs; nausea with deferasirox.'],
            ['Genitourinary', 'Voiding clear yellow urine; no periods for a year.'],
            ['Musculoskeletal', 'Walks steadily.'],
            ['Integumentary', 'Pale with a bronze tinge; slightly yellow sclerae; skin intact.'],
            ['Psychosocial', 'Tired; wants to get to class.'],
        ]},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Drowsy but rousable; oriented.'],
            ['Respiratory', 'RR 16 breaths/min; no wheeze.'],
            ['Integumentary', 'Hives faded to faint pink marks; no new wheals; no itching.'],
        ]},
        {**at(2, '1530'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'Breath sounds clear; no crackles.'],
            ['Cardiovascular', 'P 84 beats/min, regular; no edema.'],
            ['Integumentary', 'No hives; pinker lips and nail beds.'],
            ['Psychosocial', 'Quiet; asking questions about the MRI and the pump.'],
        ]},
    ],

    'admissionHistory': {**at(1, '0800'), 'by': 'Day nurse', 'sections': [
        ['Reason for admission (client’s words)', '“My heart scan and my blood.”'],
        ['Support', 'Lives with parents; the mother helps with clinic visits.'],
        ['Goals', 'Wants to finish the engineering degree and travel next summer.'],
    ]},

    'vitals': [
        {**at(1, '0830'), 'by': 'Day nurse', 't': 36.6, 'p': 94, 'rr': 16, 'sbp': 108, 'dbp': 62, 'spo2': 99, 'pain': 0},
        {**at(2, '0400'), 'by': NIGHT, 't': 36.5, 'p': 90, 'rr': 14, 'sbp': 104, 'dbp': 60, 'spo2': 99, 'pain': 0},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 36.7, 'p': 96, 'rr': 16, 'sbp': 106, 'dbp': 62, 'spo2': 99, 'pain': 0},
        {**at(2, '0945'), 'by': PRIMARY, 'role': 'student', 't': 36.8, 'p': 100, 'rr': 18, 'sbp': 110, 'dbp': 64, 'spo2': 99},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 't': 36.7, 'p': 92, 'rr': 16, 'sbp': 108, 'dbp': 64, 'spo2': 99},
        {**at(2, '1530'), 'by': PRIMARY, 'role': 'student', 't': 36.6, 'p': 84, 'rr': 16, 'sbp': 112, 'dbp': 66, 'spo2': 99, 'pain': 0},
        {**at(2, '1830'), 'by': PRIMARY, 't': 36.6, 'p': 82, 'rr': 16, 'sbp': 112, 'dbp': 64, 'spo2': 99, 'pain': 0},
    ],

    'orders': [
        {'id': 'o1', **at(1, '0900'), 'type': 'Admission', 'text': 'Admit to the hematology unit, Hematology service, for 2 days. Condition: stable.'},
        {'id': 'o2', **at(1, '0900'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '0900'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours and with each transfusion.'},
        {'id': 'o4', **at(1, '0900'), 'type': 'Diet', 'text': 'Regular diet.'},
        {'id': 'o5', **at(1, '0900'), 'type': 'Medication', 'text': 'Deferasirox 1260 mg PO daily at 0800.', 'changes': [{**at(2, '1430'), 'status': 'Changed', 'note': 'Take at 1800 with a light meal from Day 3'}]},
        {'id': 'o6', **at(1, '0900'), 'type': 'Medication', 'text': 'Folic acid 5 mg PO daily at 0800. Vitamin D 2000 units PO daily at 0800.'},
        {'id': 'o7', **at(1, '0900'), 'type': 'Medication', 'text': 'Penicillin V 300 mg PO twice daily (0800, 2000).'},
        {'id': 'o8', **at(1, '0900'), 'type': 'Laboratory', 'text': 'CBC, ferritin, creatinine, ALT, glucose on Day 2 at 0600; crossmatch 2 units (phenotype-matched).', 'changes': [{**at(2, '0650'), 'status': 'Resulted'}]},
        {'id': 'o9', **at(1, '0900'), 'type': 'Blood product', 'text': 'Red cells 2 units IV on Day 2 from 0900, each over 2 hours.', 'changes': [{**at(2, '0946'), 'status': 'On hold', 'note': 'Hives'}, {**at(2, '1005'), 'status': 'Changed', 'note': 'Restart the same unit at half rate once the hives fade'}, {**at(2, '1500'), 'status': 'Completed'}]},
        {'id': 'o10', **at(1, '0900'), 'type': 'Imaging', 'text': 'Cardiac MRI (T2*) and echocardiogram on Day 1.', 'changes': [{**at(2, '1400'), 'status': 'Resulted'}]},
        {'id': 'o11', **at(2, '1005'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Diphenhydramine 25 mg IV once now.'},
        {'id': 'o12', **at(2, '1005'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'When the hives have faded, restart the same unit at 75 mL/h; vital signs at the restart and at 15 minutes. Stop and call for any wheeze, swelling, low blood pressure or worse hives. Second unit at 150 mL/h if no further reaction.'},
        {'id': 'o13', **at(2, '1005'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Record the reaction (blood bank and allergy list). Fall precautions while drowsy.'},
        {'id': 'o14', **at(2, '1430'), 'type': 'Medication', 'text': 'Deferoxamine 2 g subcut over 10 hours by pump at 2000, 5 nights a week (Monday to Friday).'},
        {'id': 'o15', **at(2, '1430'), 'type': 'Consult', 'text': 'Endocrinology (amenorrhea, low bone density, fasting glucose). Home care nursing for the deferoxamine pump.'},
        {'id': 'o16', **at(2, '1430'), 'type': 'Nursing', 'text': 'Before future transfusions: diphenhydramine 25 mg IV 30 minutes before the first unit.'},
    ],

    'mar': [
        {'id': 'm-dfx', 'order': 'o5', 'name': 'Deferasirox', 'dose': '1260 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'], 'showLab': 'Creatinine',
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'With a glass of water; creatinine 58 µmol/L', 'for': '0800'}]},
        {'id': 'm-fol', 'order': 'o6', 'name': 'Folic acid', 'dose': '5 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'],
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-vitd', 'order': 'o6', 'name': 'Vitamin D', 'dose': '2000 units', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'],
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-pen', 'order': 'o7', 'name': 'Penicillin V', 'dose': '300 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800', '2000'],
         'admin': [{**at(1, '2000'), 'by': EVENING, 'status': 'Given', 'for': '2000'}, {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-dph', 'order': 'o11', 'name': 'Diphenhydramine', 'dose': '25 mg', 'route': 'IV', 'kind': 'once',
         'admin': [{**at(2, '1015'), 'by': PRIMARY, 'status': 'Given', 'note': 'Hives on the chest, neck and forearms'}]},
    ],

    'sbarResponse': {'provider': HEME, 'says': 'That sounds like a mild allergic reaction: hives only, normal pressure and breathing. Give diphenhydramine 25 mg IV now. Once the hives have faded you can restart the same unit at half the rate, 75 mL an hour, with vital signs when you restart and again at 15 minutes. If there is any wheeze, swelling of the lips or throat, a drop in blood pressure or the hives get worse, stop it and call me straight away. If the first unit finishes without trouble, run the second at 150. Let the blood bank know and add it to the allergy list. The diphenhydramine will make the client drowsy, so fall precautions.',
                     'orders': ['o11', 'o12', 'o13']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Female: 115–155 g/L', 'results': [{**at(2, '0600'), 'value': '82', 'flag': 'L'}]},
        {'name': 'MCV', 'range': '80–100 fL', 'results': [{**at(2, '0600'), 'value': '70', 'flag': 'L'}]},
        {'name': 'Reticulocytes', 'range': '0.5%–1.5%', 'results': [{**at(2, '0600'), 'value': '1.2%'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(2, '0600'), 'value': '520', 'flag': 'H'}]},
        {'name': 'Ferritin', 'range': 'Female: 11–307 µg/L', 'results': [{**at(2, '0600'), 'value': '2850', 'flag': 'H'}]},
        {'name': 'Bilirubin, total', 'range': '3–17 µmol/L', 'results': [{**at(2, '0600'), 'value': '34', 'flag': 'H'}]},
        {'name': 'ALT', 'range': '< 36 U/L', 'results': [{**at(2, '0600'), 'value': '48', 'flag': 'H'}]},
        {'name': 'Creatinine', 'range': 'Female: 22–75 µmol/L', 'results': [{**at(2, '0600'), 'value': '58'}]},
        {'name': 'Glucose, fasting', 'range': '3.6–6.0 mmol/L', 'results': [{**at(1, '0830'), 'value': '6.4', 'flag': 'H'}]},
        {'name': 'Hemoglobin electrophoresis (at diagnosis, age 9 months)', 'range': '', 'results': [{**at(1, '0800'), 'value': 'HbA absent; HbF 96%; HbA₂ 4%'}]},
    ],
    'imaging': [
        {**at(2, '1400'), 'title': 'Cardiac MRI (T2*)', 'findings': 'Myocardial T2* 14 ms (normal above 20 ms). Left ventricular ejection fraction 58%. Liver iron concentration 12 mg/g dry weight.', 'impression': 'Moderate cardiac iron loading with normal function; heavy liver iron.'},
    ],
    'micro': [],
    'infusions': [],
    'io': [
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 300, 'note': 'Breakfast fluids'},
        {**at(2, '1500'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 590, 'note': 'Red cells, 2 units'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 1050, 'note': 'Since 0700, voided'},
    ],
    'glucose': [],
    'weights': [{**at(1, '0830'), 'by': 'Day nurse', 'kg': 52.0, 'note': 'Standing scale'}],
    'lines': [
        {'name': 'Peripheral IV, 22 G, left forearm', 'inserted': at(2, '0700'), 'insertedBy': NIGHT, 'checks': [
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'}]},
    ],
    'respiratory': [],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'None, bed rest or nurse assists', 0],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Normal, bed rest or wheelchair', 0], ['Mental status', 'Knows own limits', 0]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Rarely moist', 4], ['Activity', 'Walks frequently', 4],
            ['Mobility', 'No limitation', 4], ['Nutrition', 'Adequate', 3], ['Friction and shear', 'No apparent problem', 3]]),
    ],

    'transfusions': [
        {**at(2, '1000'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0431 26 707215 (O Rh positive, phenotype-matched)',
         'checks': ALL_CHECKS, 'start': '0915',
         'pre': {'t': 36.7, 'p': 94, 'rr': 16, 'sbp': 106, 'dbp': 62, 'spo2': 99}, 'at15': {'t': 36.7, 'p': 94, 'rr': 16, 'sbp': 108, 'dbp': 62, 'spo2': 99},
         'rate': '150 mL/h', 'volume': 75, 'reaction': 'Suspected reaction',
         'signs': ['Hives or itching'],
         'actions': ['Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Stayed with the client', 'Checked the vital signs', 'Notified the provider', 'Rechecked the label and the client’s identity'],
         'comment': 'At 0945: hives on the chest, neck and forearms with itching. BP 110/64 mm Hg, SpO₂ 99%, no wheeze or swelling of the lips or tongue. Stopped at 0946.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match'],
                     'signs': ['Hives or itching'], 'avoidSigns': ['Wheezing', 'Hypotension', 'Shortness of breath', 'Fever or chills', 'Back or flank pain'],
                     'actions': ['Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Checked the vital signs', 'Notified the provider']}},
        {**at(2, '1045'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0431 26 707215 (same unit, restarted)',
         'checks': ['Order checked', 'Client identity matches the wristband', 'Unit number and blood group match', 'Blood tubing with filter, 0.9% sodium chloride only'], 'start': '1030',
         'pre': {'t': 36.7, 'p': 90, 'rr': 16, 'sbp': 108, 'dbp': 62, 'spo2': 99}, 'at15': {'t': 36.7, 'p': 92, 'rr': 16, 'sbp': 108, 'dbp': 64, 'spo2': 99},
         'rate': '75 mL/h', 'volume': 95, 'reaction': 'No reaction', 'signs': [], 'actions': [],
         'comment': 'Restarted at half the rate after diphenhydramine 25 mg IV at 1015, as ordered; hives faded by 1025. No hives or itching at 15 minutes.',
         'scoring': {'checks': ['Order checked', 'Client identity matches the wristband', 'Unit number and blood group match']}},
        {**at(2, '1500'), 'by': PRIMARY, 'product': 'Packed red blood cells', 'unitNo': 'C0431 26 707228 (O Rh positive, phenotype-matched)',
         'checks': ALL_CHECKS, 'start': '1310',
         'pre': {'t': 36.6, 'p': 86, 'rr': 16, 'sbp': 110, 'dbp': 64, 'spo2': 99}, 'at15': {'t': 36.6, 'p': 86, 'rr': 16, 'sbp': 110, 'dbp': 64, 'spo2': 99},
         'rate': '150 mL/h', 'volume': 295, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1500.'},
    ],

    'carePlanProblems': [
        'Activity intolerance', 'Fatigue', 'Ineffective health management', 'Risk for decreased cardiac output', 'Risk for falls',
        'Risk for infection', 'Disturbed body image', 'Deficient knowledge', 'Anxiety',
    ],
    'teachingTopics': [
        'Using the deferoxamine pump', 'Taking deferasirox every day', 'How iron overload harms the heart', 'Signs of a transfusion reaction to report',
        'Fever after splenectomy', 'Bone health',
    ],
    'carePlans': [
        {'id': 'cp-act', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Activity intolerance', 'priority': 2,
         'relatedTo': 'Related to reduced oxygen-carrying capacity (Hb 82 g/L) before the monthly transfusion.',
         'evidence': 'Reports being “wiped out” the week before each transfusion; P 96 beats/min at rest.',
         'goal': 'After the transfusion, the client reports usual energy and walks the unit without fatigue.',
         'interventions': [
             ['Give both units as ordered with the bedside check and vital signs.', 'Brings the Hb to the target and suppresses the ineffective marrow.'],
             ['Watch closely in the first 15 minutes of each unit.', 'Most reactions start early.'],
             ['Plan rest and activity around the transfusion.', 'Saves energy while the Hb is low.'],
         ]},
        {'id': 'cp-hm', **at(2, '1530'), 'by': PRIMARY, 'role': 'student', 'problem': 'Ineffective health management', 'priority': 1,
         'relatedTo': 'Related to nausea with deferasirox and not knowing that iron overload damages the heart.',
         'evidence': 'Misses deferasirox about 3 times a week; ferritin 2850 µg/L; cardiac MRI T2* 14 ms; amenorrhea and low bone density.',
         'goal': 'By discharge, the client explains why chelation protects the heart, sets up the deferoxamine pump correctly, and makes a plan to take deferasirox every day.',
         'interventions': [
             ['Explain how transfused iron builds up in the heart, liver and glands, using the MRI result.', 'Understanding the risk supports adherence.'],
             ['Teach the deferoxamine pump with return demonstration.', 'The client must manage the pump at home.'],
             ['Plan deferasirox with a light evening meal and a phone reminder.', 'Reduces nausea and missed doses.'],
             ['Refer to pharmacy and home care nursing.', 'Supports adherence and the pump at home.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-hm', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'The client explained that iron in the heart can cause heart failure and that the drugs remove it, and set up the pump with the mother, needing one prompt for the needle site. Deferasirox plan written with an evening reminder. Adherence can only be judged at home.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1430'), 'by': HEME, 'discipline': 'Provider', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Cardiac iron on MRI with poor adherence.', 'goal': 'Cardiac T2* above 20 ms within 2 years.',
         'plan': 'Deferasirox plus deferoxamine 5 nights a week; repeat MRI in 12 months; endocrinology referral.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Pharmacy', 'communication': 'Discussed by telephone',
         'problem': 'Nausea with deferasirox; new deferoxamine pump; penicillin and vitamin D at home.', 'goal': 'The client takes every chelation dose with as little nausea as possible.',
         'plan': 'Pharmacist to see the client tomorrow before discharge: deferasirox timing with a light meal, no antacids containing aluminum at the same time, a dosing calendar, and supplies for the pump.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Using the deferoxamine pump',
         'learners': ['Client', 'Other family member'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Wants to learn'],
         'barriers': 'None; the client is motivated after the MRI result.',
         'methods': ['Explanation', 'Demonstration', 'Return demonstration', 'Written handout'],
         'content': 'Why deferoxamine is added (iron in the heart); preparing the dose, filling the syringe, setting the pump for 10 hours; choosing and rotating sites on the abdomen or thighs; redness or a small lump at the site is common, but call for fever, spreading redness or pain; keep taking deferasirox every evening with a light meal; yearly hearing and eye checks.',
         'response': ['Return demonstration correct'],
         'evaluation': 'The client prepared the syringe and set the pump for 10 hours with one prompt to clean the site; the mother inserted the needle set correctly.',
         'followUp': 'Home care nurse visit for the first night at home; review at the clinic in 4 weeks.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 8A-06: S. R., MRN 0091 4407.',
         'situation': '19-year-old with beta-thalassemia major who had a mild allergic reaction (hives) to the first red cell unit today; both units given; iron in the heart on MRI.',
         'background': 'Transfused every 3–4 weeks since infancy; splenectomy (penicillin V). Hb 82 g/L before. Hives at 0945 (about 75 mL in): stopped, diphenhydramine 25 mg IV at 1015, same unit restarted at half rate at 1030 and completed; second unit 1310–1500, no reaction. Reaction added to the allergy list and reported to the blood bank. Cardiac MRI T2* 14 ms, ferritin 2850 µg/L; missing deferasirox doses.',
         'assessment': 'At 1830: T 36.6° C, P 82 beats/min, BP 112/64 mm Hg, SpO₂ 99% on room air. No hives; breath sounds clear. Alert, no longer drowsy. Learned the deferoxamine pump with the mother (one prompt).',
         'recommendation': 'First deferoxamine dose by pump at 2000 over 10 hours: supervise the set-up and check the site at 2200.\nPenicillin V at 2000.\nCBC in the morning before discharge; pharmacist visit tomorrow.\nFuture transfusions: diphenhydramine 30 minutes before the first unit.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Which anemia?',
         'intro': 'Compare the client’s results with the patterns of other anemias.',
         'questions': [{'step': 1, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse reviews the client’s results and compares them with other types of anemia. For each pattern of results, specify the type of anemia it is most consistent with.',
             'matrix': {'firstColumnHeader': 'Pattern of results', 'columns': ['Beta-thalassemia major', 'Iron deficiency anemia', 'Sickle cell disease', 'Anemia of chronic kidney disease'], 'rows': [
                 {'text': 'Hb 82 g/L, MCV 70 fL, ferritin 2850 µg/L, no HbA on electrophoresis', 'correctIndex': 0},
                 {'text': 'Hb 86 g/L, MCV 65 fL, ferritin 3 µg/L, heavy periods', 'correctIndex': 1},
                 {'text': 'Hb 78 g/L, MCV 88 fL, reticulocytes 12%, HbS 90%', 'correctIndex': 2},
                 {'text': 'Hb 90 g/L, MCV 90 fL, ferritin 300 µg/L, creatinine 520 µmol/L', 'correctIndex': 3},
             ]},
             'explanation': '<b>Beta-thalassemia major</b> (this client): the genes for the beta chain do not work, so almost no HbA is made; the red cells are small (low MCV) and are destroyed in the marrow. Unlike iron deficiency, the ferritin is high: transfused iron cannot be excreted, so it builds up. Iron supplements are never given.<br><br><b>Iron deficiency:</b> also small cells, but a very low ferritin. <b>Sickle cell disease:</b> normal-sized cells, a high reticulocyte count from hemolysis, and HbS on electrophoresis. <b>Anemia of CKD:</b> normal-sized cells, a high creatinine.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'During the transfusion',
         'intro': 'The client has hives 30 minutes into the first unit.',
         'questions': [{'step': 4, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The client has hives and itching with BP 110/64 mm Hg, SpO₂ 99% and no wheeze. For each action, specify whether it is indicated or not indicated now.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Stop the transfusion', 'correctIndex': 0},
                 {'text': 'Check the airway, breathing and blood pressure', 'correctIndex': 0},
                 {'text': 'Give epinephrine IM', 'correctIndex': 1},
                 {'text': 'Notify the provider', 'correctIndex': 0},
                 {'text': 'Restart the unit at once at a slower rate without calling', 'correctIndex': 1},
                 {'text': 'Look for swelling of the lips, tongue or throat', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> any suspected reaction is stopped first. Hives can be the first sign of anaphylaxis, so the nurse checks the airway, breathing, blood pressure and for swelling of the lips, tongue or throat, then notifies the provider and keeps the line open with 0.9% sodium chloride.<br><br><b>Not indicated:</b> epinephrine is for anaphylaxis (wheeze, stridor, swelling, low blood pressure), which this client does not have. A unit is restarted only on the provider’s order, after an antihistamine and once the hives fade; restarting without an order could expose the client to a more severe reaction.',
         }}]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'Restarting the unit',
         'intro': 'The same unit is running again after diphenhydramine.',
         'questions': [{'step': 3, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The unit has been restarted at 75 mL/h after diphenhydramine 25 mg IV. Which actions should the nurse take? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Take vital signs at the restart and 15 minutes later', 'correct': True},
                 {'text': 'Keep the bed low and ask the client to call before getting up', 'correct': True},
                 {'text': 'Add the reaction to the client’s allergy list', 'correct': True},
                 {'text': 'Give a second dose of diphenhydramine before the second unit without an order', 'correct': False},
                 {'text': 'Stop the unit again and call if wheeze or swelling appears', 'correct': True},
                 {'text': 'Increase the rate to 150 mL/h to make up the lost time', 'correct': False},
             ],
             'explanation': '<b>Correct:</b> a restarted unit is watched like a new one, with vital signs at the restart and at 15 minutes. Diphenhydramine causes drowsiness, so the client is at risk of falling. The reaction is recorded so future transfusions can be planned (premedication). If wheeze, swelling or low blood pressure appear, the reaction is getting worse: stop and call.<br><br><b>Incorrect:</b> medications need an order; premedication for future transfusions was ordered later. The rate stays at the ordered 75 mL/h for this unit; speeding up does not make up time safely.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Think about the client’s iron overload before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse evaluates the client’s learning about chelation. For each statement by the client, specify whether it shows understanding or needs more teaching.',
             'matrix': {'firstColumnHeader': 'Client statement', 'columns': ['Shows understanding', 'Needs more teaching'], 'rows': [
                 {'text': '“Every transfusion adds iron, and my body can’t get rid of it on its own.”', 'correctIndex': 0},
                 {'text': '“I can skip the deferasirox on days I feel sick, because the pump does the same job.”', 'correctIndex': 1},
                 {'text': '“Iron in my heart can make it fail, so the chelation is protecting my heart.”', 'correctIndex': 0},
                 {'text': '“I should take an iron pill when I feel tired before my transfusion.”', 'correctIndex': 1},
                 {'text': '“I need hearing and eye tests every year while I’m on these drugs.”', 'correctIndex': 0},
             ]},
             'explanation': '<b>Understanding:</b> the body has no way to excrete iron, so each unit (about 200 mg of iron) adds to the load in the heart, liver and glands; cardiac iron causes heart failure and arrhythmias, the main cause of death in thalassemia major. Deferoxamine can affect hearing and vision, so yearly checks are needed.<br><br><b>Needs more teaching:</b> deferoxamine is added to deferasirox, not instead of it; both are needed every day planned. Iron supplements add to the overload and must never be taken; the tiredness is from the anemia, which the transfusions treat.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0800'): 'tp1', ('mar', 'm-dfx', '0800'): 'tp1', ('mar', 'm-fol', '0800'): 'tp1', ('mar', 'm-pen', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '0945'): 'tp2', ('transfusions', '1000'): 'tp2', ('nursingNotes', '0950'): 'tp2', ('nursingNotes', '1000'): 'tp2',
    ('vitals', '1100'): 'tp3', ('assessments', '1100'): 'tp3', ('nursingNotes', '1100'): 'tp3', ('transfusions', '1045'): 'tp3',
    ('vitals', '1530'): 'tp4', ('assessments', '1530'): 'tp4', ('nursingNotes', '1530'): 'tp4', ('carePlans', '1530'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Regular rhythm', 'Capillary refill under 3 seconds', 'No edema'], 'Gastrointestinal': ['Bowel sounds present', 'Nausea'],
                   'Genitourinary': ['Voiding'], 'Musculoskeletal': ['Steady gait'], 'Integumentary': ['Pale', 'Jaundice', 'Skin intact'], 'Psychosocial': ['Tired']},
        'avoid': {'Integumentary': ['Petechiae', 'Bruising'], 'Respiratory': ['Crackles'], 'Cardiovascular': ['Edema']}},
    ('assessments', '1100'): {
        'expect': {'Neurological': ['Drowsy'], 'Respiratory': ['Unlaboured']},
        'avoid': {'Respiratory': ['Wheezes', 'Laboured', 'Short of breath'], 'Neurological': ['Confused']}},
    ('assessments', '1530'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Breath sounds clear'], 'Cardiovascular': ['Regular rhythm', 'No edema']},
        'avoid': {'Respiratory': ['Crackles', 'Wheezes'], 'Cardiovascular': ['Edema'], 'Neurological': ['Drowsy']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Activity intolerance', 'Fatigue', 'Ineffective health management', 'Risk for decreased cardiac output'], 'priority': [1, 2]},
    ('carePlans', '1530'): {'accept': ['Ineffective health management', 'Risk for decreased cardiac output', 'Deficient knowledge'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Pharmacy']},
    ('teaching', '1700'): {'accept': ['Using the deferoxamine pump', 'Taking deferasirox every day', 'How iron overload harms the heart'], 'acceptRegex': 'deferoxamine|deferasirox|chelat|iron',
                           'learners': ['Client', 'Other family member'], 'methods': ['Return demonstration']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
