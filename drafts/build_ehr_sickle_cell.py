"""Simulated EHR scenario: sickle cell disease with an aplastic crisis from parvovirus B19 (blood disorders).

Different from NURS 1021 Unit 1 Case Study 9 (vaso-occlusive crisis, priapism, acute chest syndrome, PCA
oversedation): here a 24-year-old with HbSS is admitted with a pain crisis, and the hemoglobin keeps falling with
almost no reticulocytes. The client's 4-year-old at home had a cold and then a “slapped cheek” rash last week. On
Day 2 the student recognizes symptomatic anemia on exertion (not acute chest syndrome), calls the provider, sets up
droplet precautions, records the red cell transfusion and keeps the pain and lung care going. One checkpoint sets the
client's results against other causes of a falling hemoglobin.

Facts checked against:
- Merck Manual Professional Edition, "Sickle Cell Disease" (2025): aplastic crisis when bone marrow production stops,
  usually with parvovirus B19 infection; a sudden fall in hemoglobin with reticulocytes near zero; transfusion when
  symptomatic; acute chest syndrome (chest pain, fever, new infiltrate) and splenic sequestration (mostly in children,
  enlarged spleen, high reticulocytes) as the other acute anemic and pulmonary complications; adults with HbSS
  usually have no working spleen (autosplenectomy).
- NHLBI Expert Panel Report, "Evidence-Based Management of Sickle Cell Disease" (2014): opioid within 60 minutes of
  arrival for a vaso-occlusive crisis and reassessment every 15–30 minutes; incentive spirometry while awake; IV fluids
  near maintenance (avoid overhydration); transfuse to a hemoglobin not above 100 g/L; phenotype-matched (C, E, K)
  red cells.
- Public Health Agency of Canada / CDC isolation guidance: droplet precautions for parvovirus B19 in aplastic crisis
  (contagious, high viral load) for 7 days; pregnant staff and visitors should avoid contact (fetal anemia, hydrops);
  children with erythema infectiosum are no longer contagious once the rash appears.
- Hydroxyurea held while counts are low (myelosuppression), per hematology.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js. Written for teaching; flagged for clinician
review.
Run: python3 drafts/build_ehr_sickle_cell.py
"""
from ehr_common import *

MED = 'Internal medicine service'
HEME = 'Hematology service'
ALL_CHECKS = ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup']

scenario = {
    'id': 'sickle-cell-aplastic-crisis',
    'version': 4,
    'title': 'Sickle cell disease: aplastic crisis',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: sickle cell disease',
    'draft': True,
    'authorReview': 'New scenario (blood disorders: sickle cell disease). Please review: Hb 86 g/L at baseline → 61 at 0600 → 54 at 1045 with reticulocytes 0.4%; bilirubin and LDH near the client’s baseline; hydroxyurea on hold from 0720; the change at 1030 (P 134 beats/min, SpO₂ 92%, dizziness on exertion, clear chest, no fever) and the telephone orders (red cells 2 units phenotype-matched over 2 hours each, target Hb not above 100 g/L; droplet precautions; parvovirus B19 PCR and IgM; chest x-ray); hydromorphone 1.5 mg IV every 2 hours as needed; D5W with 0.45% sodium chloride at 100 mL/h; incentive spirometry every 2 hours while awake; the pregnant sister’s visit; the differential matrix. RN-focus revision (Dec 2026): the opening checkpoint rationale gained the nursing focus (activity tolerance, droplet precautions, pregnant visitors and staff). Accuracy review (25 Dec 2026): the 0700 shift report no longer mentions the hydroxyurea hold ordered at 0720. Pregnant staff are still kept out of the room, now “according to hospital policy”: CDC guidance does not routinely exclude them.',
    'summary': 'A 24-year-old with sickle cell disease is in a pain crisis, and the hemoglobin keeps falling with almost no new red cells.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 5A-04 on the medical unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission.',
        'The client has sickle cell disease (HbSS) and was admitted yesterday with a pain crisis in the back and legs and unusual tiredness. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back.'},
        {'id': 'tp2', **at(2, '1030'), 'title': 'A change in the client',
         'brief': 'At 1020 the client walked to the bathroom with help and came back short of breath. It is now 1030.'},
        {'id': 'tp3', **at(2, '1230'), 'title': 'During the transfusion', 'requires': ['sbar'],
         'brief': 'The provider was called at 1030. The first unit of red cells started at 1130. It is now 1230.'},
        {'id': 'tp4', **at(2, '1600'), 'title': 'Reassessment',
         'brief': 'The first unit finished at 1330; the second is finishing now. You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The 1700 results are back. The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'T. A.', 'age': 24, 'sex': 'Female', 'mrn': '0031 4472', 'codeStatus': 'Full code',
        'allergies': [{'agent': 'Sulfamethoxazole-trimethoprim', 'reaction': 'rash'}], 'isolation': 'None', 'diet': 'Regular',
        'heightCm': 165, 'weightKg': 58, 'room': '5A-04', 'admitted': at(1, '1600'),
        'diagnosis': 'Sickle cell disease (HbSS); vaso-occlusive pain crisis; worsening anemia', 'attending': MED,
    },
    'bannerChanges': [{**at(2, '1040'), 'field': 'isolation', 'value': 'Droplet precautions'}],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is curled up in bed and says, “My back and thighs are aching like my usual crisis, 8 out of 10. And I am so tired I can hardly lift my head.” The last hydromorphone was at 0600.',
            'Monitor: P 112 beats/min, regular; BP 108/64 mm Hg; SpO₂ 95% on room air. Oral temperature 37.6° C. Respirations 20 breaths/min; breath sounds clear; no chest pain.',
            'Alert and oriented. Conjunctivae and palms very pale; the whites of the eyes are slightly yellow (“they are always a bit yellow”). Capillary refill under 3 seconds. No edema. Spleen not palpable.',
            'Abdomen soft, not tender; bowel sounds present. Drinking about 1 L since midnight; ate a little toast.',
            'Voided 400 mL of dark yellow urine at 0730.',
            'The 20 G IV in the right forearm has no redness, swelling or pain; flushes easily; dressing dry and intact. D5W with 0.45% sodium chloride at 100 mL/h.',
            'Incentive spirometer: 750 mL (the client’s best is 1500 mL). Walks to the bathroom with a steady gait but slowly; no falls.',
            'The client says, “My 4-year-old had a cold and then bright red cheeks last week. My partner is with our child today.”',
            'Due at 0800: hydroxyurea (order on hold since 0720), folic acid. Hydromorphone is available every 2 hours as needed.',
        ]},
        {**at(2, '1030'), 'text': [
            'Back in bed after walking to the bathroom with help at 1020. The client says, “My heart is pounding and the room is spinning. I can’t catch my breath.”',
            'Monitor: P 134 beats/min, regular; BP 96/54 mm Hg; SpO₂ 92% on room air. Oral temperature 37.7° C. Respirations 26 breaths/min.',
            'Alert, oriented, anxious. Very pale; lips pale. Capillary refill 3 seconds. Breath sounds clear in all fields; no crackles; no chest pain or cough.',
            'Pain 6/10 in the back and thighs after the 0800 dose. Abdomen soft.',
        ]},
        {**at(2, '1230'), 'text': [
            'The first unit of red cells has been running since 1130 (before: T 37.6° C, P 120 beats/min, BP 102/58 mm Hg, SpO₂ 96% on 2 L/min; at 15 minutes: T 37.6° C, P 118 beats/min, BP 104/60 mm Hg, SpO₂ 96%). A droplet precautions sign is on the door.',
            'Monitor: P 110 beats/min, BP 106/62 mm Hg, SpO₂ 97% on 2 L/min by nasal cannula. Oral temperature 37.6° C. Respirations 20 breaths/min; breath sounds clear.',
            'Alert and oriented, less dizzy at rest. Pale. No hives, itching, back pain different from the usual crisis pain, or chills.',
            'Pain 5/10 after hydromorphone at 1100. Using the incentive spirometer: 900 mL.',
            'The client says, “My sister is 24 weeks pregnant and wants to visit at 1300.”',
            'Acetaminophen 1000 mg PO was due at 1200.',
        ]},
        {**at(2, '1600'), 'text': [
            'The client is sitting up and says, “The tiredness is lifting. The pain is 4 out of 10.”',
            'Monitor: P 98 beats/min, BP 114/68 mm Hg, SpO₂ 98% on 1 L/min. Oral temperature 37.4° C. Respirations 18 breaths/min; breath sounds clear.',
            'Alert and oriented. Pale, warm. Capillary refill under 3 seconds. No edema; no crackles.',
            'The second unit is finishing (started 1400). Incentive spirometer: 1250 mL. Walked to the bathroom with help without dizziness.',
            'Drinking well; ate half of lunch.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s partner arrives for a visit (wearing a mask) and asks, “Our child is fine now. Can the rest of us catch this? And why did it make the anemia so bad?” The client wants to hear too.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting after supper.',
            'Monitor: P 96 beats/min, BP 114/68 mm Hg, SpO₂ 97% on room air since 1700. Oral temperature 37.3° C. Respirations 18 breaths/min.',
            'Pain 3/10. Voided 1150 mL since 0730.',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '1700'), 'type': 'History and physical', 'author': MED, 'sections': [
            ['Reason for admission', 'Three days of aching pain in the lower back and both thighs like previous crises, and 4 days of unusual tiredness and shortness of breath on stairs.'],
            ['History', 'Sickle cell disease (HbSS). About 2 admissions a year for pain crises; acute chest syndrome once at 17. Baseline Hb about 86 g/L, reticulocytes 8%–10%. Hydroxyurea 1000 mg daily for 3 years. Folic acid. Lives with a partner and a 4-year-old.'],
            ['Examination', 'T 37.5° C, P 108 beats/min, BP 112/66 mm Hg, RR 18 breaths/min, SpO₂ 96%. Pale; mild scleral icterus; spleen not palpable. Chest clear. Tender lower back and thighs, no swelling.'],
            ['Results', 'Hb 68 g/L, reticulocytes pending, WBC 9.4 × 10⁹/L, platelets 236 × 10⁹/L. Chest x-ray clear.'],
            ['Assessment and plan', 'Vaso-occlusive pain crisis; Hb lower than baseline. Hydromorphone IV as needed; acetaminophen; IV fluids at 100 mL/h; incentive spirometry; oxygen to keep SpO₂ 95% or higher; CBC and reticulocytes in the morning; group and screen with phenotype.'],
        ]},
        {'id': 'heme1', **at(2, '0720'), 'type': 'Progress note', 'author': HEME, 'sections': [
            ['Results', 'Hb 61 g/L, reticulocytes 0.4% (baseline 8%–10%).'],
            ['Plan', 'Hold hydroxyurea while counts are low. Will see the client this morning.'],
        ]},
        {'id': 'event', **at(2, '1045'), 'type': 'Event note', 'author': MED, 'sections': [
            ['Called at 1030', 'Short of breath, dizzy and tachycardic (P 134 beats/min, SpO₂ 92%) after walking to the bathroom; chest clear; no fever or chest pain.'],
            ['Assessment', 'Symptomatic anemia; probable aplastic crisis (very low reticulocytes, a child with “slapped cheek” rash). Acute chest syndrome less likely (clear chest, no fever or chest pain); chest x-ray to rule it out.'],
            ['Plan', 'Red cells 2 units, phenotype-matched, each over 2 hours; aim for Hb not above 100 g/L. Droplet precautions. Parvovirus B19 PCR and IgM. Portable chest x-ray. STAT CBC and reticulocytes; repeat at 1700.'],
        ]},
        {'id': 'heme2', **at(2, '1500'), 'type': 'Consultation', 'author': HEME, 'sections': [
            ['Impression', 'Transient aplastic crisis, most likely parvovirus B19 (child with erythema infectiosum last week), on top of a pain crisis. Bilirubin and LDH near baseline, so no hyperhemolysis.'],
            ['Plan', 'Transfuse as ordered; CBC and reticulocytes daily (recovery expected in 7–10 days). Hold hydroxyurea until reticulocytes recover. Droplet precautions for 7 days. Pregnant visitors should not enter; pregnant staff follow hospital policy.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '1700'), 'by': EVENING, 'text': 'Admitted from the emergency department at 1600 with back and thigh pain 8/10. Hydromorphone 1.5 mg IV at 1530 in the emergency department. Very tired.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 24-year-old in 5A-04 with HbSS and a pain crisis in the back and thighs. Background: admitted yesterday at 1600; baseline Hb about 86 g/L; on hydroxyurea and folic acid; sulfa allergy. Assessment: pain 7–8/10, hydromorphone 1.5 mg IV at 0200 and 0600; P 110 beats/min, SpO₂ 95% on room air, T 37.6° C; Hb 61 g/L at 0600, reticulocytes 0.4%. Recommendation: hematology to see the client; ask hematology about the hydroxyurea before the 0800 dose; keep up the incentive spirometer and fluids.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports aching pain 8/10 in the lower back and both thighs and extreme tiredness. Hydromorphone 1.5 mg IV given at 0800. P 112 beats/min, BP 108/64 mm Hg, SpO₂ 95% on room air, T 37.6° C. Very pale; slight scleral icterus (baseline). Chest clear. Incentive spirometer 750 mL; coached to use it 10 times every 2 hours while awake. Hydroxyurea held (order on hold). The client’s child had a rash on the cheeks last week.'},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'text': 'After walking to the bathroom with help at 1020, the client reports a pounding heart, dizziness and shortness of breath. P 134 beats/min, BP 96/54 mm Hg, RR 26 breaths/min, SpO₂ 92% on room air, T 37.7° C. Very pale; anxious. Breath sounds clear; no chest pain or cough. Back in bed with the head raised; oxygen 2 L/min by nasal cannula started per order. Staying with the client.'},
        {**at(2, '1030'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: short of breath, dizzy and tachycardic after walking to the bathroom: P 134 beats/min, BP 96/54 mm Hg, SpO₂ 92% on room air. Background: HbSS with a pain crisis; Hb 61 g/L at 0600 (baseline 86) with reticulocytes 0.4%; hydroxyurea on hold. The client’s child had a “slapped cheek” rash last week. Assessment: very pale, anxious; breath sounds clear; no chest pain or fever (37.7° C); SpO₂ 96% on 2 L/min. I think the anemia is getting worse quickly. Recommendation: please assess; I am asking whether the client needs a transfusion, a repeat Hb and isolation. Telephone orders received at 1035, read back and verified.'},
        {**at(2, '1130'), 'by': PRIMARY, 'text': 'Hb 54 g/L at 1045. Chest x-ray at 1100: no new infiltrate. Droplet precautions from 1040. First unit of red cells (phenotype-matched) started at 1130 after the bedside check.'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'text': 'First unit running, no signs of a reaction. P 110 beats/min, BP 106/62 mm Hg, SpO₂ 97% on 2 L/min, T 37.6° C. Less dizzy at rest. Pain 5/10 after hydromorphone at 1100. Incentive spirometer 900 mL. The client’s sister, 24 weeks pregnant, planned to visit at 1300: explained that pregnant visitors should not enter while droplet precautions are in place; the client will call the sister to suggest a video call.'},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Second unit finishing, no reaction. P 98 beats/min, BP 114/68 mm Hg, SpO₂ 98% on 1 L/min, T 37.4° C. Pain 4/10. Incentive spirometer 1250 mL. Walked to the bathroom with help without dizziness. Drinking well.'},
    ],

    'assessments': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented; very tired.'],
            ['Respiratory', 'RR 20 breaths/min, clear; incentive spirometer 750 mL.'],
            ['Cardiovascular', 'P 112 beats/min, regular; capillary refill under 3 seconds; no edema.'],
            ['Gastrointestinal', 'Abdomen soft, not tender; spleen not palpable; eating little.'],
            ['Genitourinary', 'Voiding dark yellow urine.'],
            ['Musculoskeletal', 'Steady but slow gait.'],
            ['Integumentary', 'Very pale; slight scleral icterus (baseline).'],
            ['Pain', 'Lower back and both thighs 8/10, aching.'],
            ['Psychosocial', 'Tired.'],
        ]},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert, oriented; dizzy.'],
            ['Respiratory', 'RR 26 breaths/min; short of breath; clear; oxygen started.'],
            ['Cardiovascular', 'P 134 beats/min; capillary refill 3 seconds.'],
            ['Integumentary', 'Very pale.'],
            ['Psychosocial', 'Anxious.'],
        ]},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented; less dizzy.'],
            ['Respiratory', 'RR 20 breaths/min, clear; oxygen 2 L/min.'],
            ['Cardiovascular', 'P 110 beats/min.'],
            ['Integumentary', 'Pale; no hives.'],
            ['Pain', 'Back and thighs 5/10.'],
        ]},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'RR 18 breaths/min, clear; oxygen 1 L/min.'],
            ['Cardiovascular', 'P 98 beats/min; capillary refill under 3 seconds; no edema.'],
            ['Integumentary', 'Pale, warm.'],
            ['Pain', 'Back and thighs 4/10.'],
        ]},
    ],

    'admissionHistory': {**at(1, '1700'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“It is my usual crisis pain, but I have never been this tired.”'],
        ['Pain plan', 'Hydromorphone works best; heat packs; the client knows the usual crisis pain well.'],
        ['Support', 'Lives with a partner and a 4-year-old; works at a bank.'],
    ]},

    'vitals': [
        {**at(1, '1700'), 'by': EVENING, 't': 37.5, 'p': 108, 'rr': 18, 'sbp': 112, 'dbp': 66, 'spo2': 96, 'pain': 8},
        {**at(2, '0400'), 'by': NIGHT, 't': 37.6, 'p': 110, 'rr': 18, 'sbp': 108, 'dbp': 62, 'spo2': 95, 'pain': 7},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 37.6, 'p': 112, 'rr': 20, 'sbp': 108, 'dbp': 64, 'spo2': 95, 'pain': 8},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 't': 37.7, 'p': 134, 'rr': 26, 'sbp': 96, 'dbp': 54, 'spo2': 92, 'pain': 6},
        {**at(2, '1130'), 'by': PRIMARY, 't': 37.6, 'p': 120, 'rr': 22, 'sbp': 102, 'dbp': 58, 'spo2': 96, 'o2': 'NC 2 L/min'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 't': 37.6, 'p': 110, 'rr': 20, 'sbp': 106, 'dbp': 62, 'spo2': 97, 'o2': 'NC 2 L/min', 'pain': 5},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 't': 37.4, 'p': 98, 'rr': 18, 'sbp': 114, 'dbp': 68, 'spo2': 98, 'o2': 'NC 1 L/min', 'pain': 4},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.3, 'p': 96, 'rr': 18, 'sbp': 114, 'dbp': 68, 'spo2': 97, 'pain': 3},
    ],

    'orders': [
        {'id': 'o1', **at(1, '1700'), 'type': 'Admission', 'text': 'Admit to the medical unit, Internal medicine service. Condition: fair.'},
        {'id': 'o2', **at(1, '1700'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '1700'), 'type': 'Nursing', 'text': 'Vital signs and pain every 4 hours and 30 minutes after each opioid dose. Oxygen by nasal cannula to keep SpO₂ 95% or higher. Incentive spirometry 10 breaths every 2 hours while awake. Notify for T 38.5° C or higher, chest pain, SpO₂ below 95% on oxygen, P above 120 beats/min or new weakness.'},
        {'id': 'o4', **at(1, '1700'), 'type': 'Diet', 'text': 'Regular diet; encourage oral fluids.'},
        {'id': 'o5', **at(1, '1700'), 'type': 'IV', 'text': 'D5W with 0.45% sodium chloride IV at 100 mL/h.'},
        {'id': 'o6', **at(1, '1700'), 'type': 'Medication', 'text': 'Hydromorphone 1.5 mg IV every 2 hours as needed for pain 6/10 or higher. Hold for sedation or RR below 12 breaths/min.'},
        {'id': 'o7', **at(1, '1700'), 'type': 'Medication', 'text': 'Acetaminophen 1000 mg PO every 6 hours (0000, 0600, 1200, 1800).'},
        {'id': 'o8', **at(1, '1700'), 'type': 'Medication', 'text': 'Hydroxyurea 1000 mg PO daily at 0800.', 'changes': [{**at(2, '0720'), 'status': 'On hold', 'by': HEME, 'note': 'Hold while counts are low'}]},
        {'id': 'o9', **at(1, '1700'), 'type': 'Medication', 'text': 'Folic acid 1 mg PO daily at 0800.'},
        {'id': 'o10', **at(1, '1700'), 'type': 'Laboratory', 'text': 'CBC, reticulocytes, bilirubin, LDH at 0600. Group and screen with extended red cell phenotype.', 'changes': [{**at(2, '0650'), 'status': 'Resulted'}]},
        {'id': 'o11', **at(2, '1035'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Red cells 2 units, phenotype-matched (C, E, K), each over 2 hours. Consent.', 'changes': [{**at(2, '1600'), 'status': 'Completed'}]},
        {'id': 'o12', **at(2, '1035'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Droplet precautions. Vital signs every 15 minutes for 1 hour, then with each unit.'},
        {'id': 'o13', **at(2, '1035'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'CBC and reticulocytes STAT and at 1700. Parvovirus B19 PCR and IgM.', 'changes': [{**at(2, '1720'), 'status': 'Resulted'}]},
        {'id': 'o14', **at(2, '1035'), 'type': 'Imaging', 'mode': 'Telephone order, read back and verified', 'text': 'Portable chest x-ray now.', 'changes': [{**at(2, '1110'), 'status': 'Completed'}]},
    ],

    'mar': [
        {'id': 'm-hu', 'order': 'o8', 'name': 'Hydroxyurea', 'dose': '1000 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'], 'showLab': 'Reticulocytes',
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Held', 'note': 'Order on hold (reticulocytes 0.4%)', 'for': '0800'}]},
        {'id': 'm-fol', 'order': 'o9', 'name': 'Folic acid', 'dose': '1 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800'],
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-apap', 'order': 'o7', 'name': 'Acetaminophen', 'dose': '1000 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0000', '0600', '1200', '1800'],
         'admin': [{**at(1, '1800'), 'by': EVENING, 'status': 'Given', 'for': '1800'},
                   {**at(2, '0000'), 'by': NIGHT, 'status': 'Given', 'for': '0000'},
                   {**at(2, '0600'), 'by': NIGHT, 'status': 'Given', 'for': '0600'},
                   {**at(2, '1200'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '1200'},
                   {**at(2, '1800'), 'by': PRIMARY, 'status': 'Given', 'for': '1800'}]},
        {'id': 'm-hydro', 'order': 'o6', 'name': 'Hydromorphone', 'dose': '1.5 mg', 'route': 'IV', 'kind': 'prn', 'everyHours': 2,
         'assess': ['pain'], 'prnReasons': ['Pain 6/10 or higher'],
         'admin': [{**at(1, '1800'), 'by': EVENING, 'status': 'Given', 'note': 'Back and thighs 8/10'},
                   {**at(1, '2200'), 'by': EVENING, 'status': 'Given', 'note': 'Back and thighs 7/10'},
                   {**at(2, '0200'), 'by': NIGHT, 'status': 'Given', 'note': 'Back and thighs 7/10'},
                   {**at(2, '0600'), 'by': NIGHT, 'status': 'Given', 'note': 'Back and thighs 8/10'},
                   {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Back and thighs 8/10; RR 20 breaths/min, alert'},
                   {**at(2, '1100'), 'by': PRIMARY, 'status': 'Given', 'note': 'Back and thighs 6/10'},
                   {**at(2, '1500'), 'by': PRIMARY, 'status': 'Given', 'note': 'Back and thighs 6/10'}]},
        {'id': 'm-ivf', 'order': 'o5', 'name': 'D5W with 0.45% sodium chloride', 'dose': '100 mL/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(1, '1700'), 'rate': 100}],
         'admin': [{**at(1, '1700'), 'by': EVENING, 'status': 'Started', 'note': '100 mL/h'}]},
    ],

    'sbarResponse': {'provider': MED, 'says': 'With reticulocytes that low and a child with slapped cheek, this sounds like an aplastic crisis from parvovirus. Keep the oxygen on. Give 2 units of phenotype-matched red cells, each over 2 hours; we do not want the Hb above 100. Put the client on droplet precautions now, and send a parvovirus PCR and IgM. Get a STAT CBC and reticulocytes, repeat at 1700, and a portable chest x-ray to rule out acute chest syndrome. Vital signs every 15 minutes for the next hour. Call me for a fever of 38.5 or higher, chest pain or crackles.',
                     'orders': ['o11', 'o12', 'o13', 'o14']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Female: 115–155 g/L', 'results': [{**at(1, '1530'), 'value': '68', 'flag': 'L'}, {**at(2, '0600'), 'value': '61', 'flag': 'L'}, {**at(2, '1045'), 'value': '54', 'flag': 'L'}, {**at(2, '1700'), 'value': '74', 'flag': 'L'}]},
        {'name': 'Reticulocytes', 'range': '0.5%–1.5%', 'results': [{**at(2, '0600'), 'value': '0.4%', 'flag': 'L'}, {**at(2, '1045'), 'value': '0.3%', 'flag': 'L'}, {**at(2, '1700'), 'value': '0.5%'}]},
        {'name': 'MCV', 'range': '80–100 fL', 'results': [{**at(2, '0600'), 'value': '98'}]},
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(1, '1530'), 'value': '9.4'}, {**at(2, '0600'), 'value': '8.8'}, {**at(2, '1045'), 'value': '8.6'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '1530'), 'value': '236'}, {**at(2, '0600'), 'value': '214'}, {**at(2, '1045'), 'value': '208'}]},
        {'name': 'Bilirubin (total)', 'range': '3–17 µmol/L', 'results': [{**at(2, '0600'), 'value': '38', 'flag': 'H'}]},
        {'name': 'LDH', 'range': '100–205 IU/L', 'results': [{**at(2, '0600'), 'value': '290', 'flag': 'H'}]},
        {'name': 'Creatinine', 'range': 'Female: 22–75 µmol/L', 'results': [{**at(2, '0600'), 'value': '48'}]},
        {'name': 'Parvovirus B19 IgM', 'range': 'Negative', 'results': [{**at(2, '1700'), 'value': 'Positive', 'flag': 'H'}]},
        {'name': 'Parvovirus B19 DNA (PCR)', 'range': 'Not detected', 'results': [{**at(2, '1700'), 'value': 'Detected', 'flag': 'H'}]},
        {'name': 'Peripheral blood smear', 'range': '', 'results': [{**at(2, '0600'), 'value': 'Sickle cells, target cells, Howell-Jolly bodies; almost no polychromasia'}]},
    ],
    'imaging': [{'title': 'Chest x-ray, portable', **at(2, '1110'), 'text': 'Lungs clear. No new infiltrate or effusion. Heart size at the upper limit of normal.'}],
    'micro': [],
    'infusions': [{'name': 'IV D5W with 0.45% sodium chloride', 'rates': [{**at(1, '1700'), 'rate': 100}]}],
    'io': [
        {**at(2, '0600'), 'by': NIGHT, 'kind': 'intake', 'route': 'Oral', 'amount': 1000, 'note': 'Since midnight'},
        {**at(2, '0730'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 400, 'note': 'Dark yellow'},
        {**at(2, '1400'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 310, 'note': 'Red cells unit 1'},
        {**at(2, '1600'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 305, 'note': 'Red cells unit 2'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 1150, 'note': 'Since 0730, pale yellow'},
    ],
    'glucose': [],
    'weights': [{**at(1, '1700'), 'by': EVENING, 'kg': 58.0, 'note': 'Standing scale'}],
    'lines': [
        {'name': 'Peripheral IV, 20 G, right forearm', 'inserted': at(1, '1500'), 'insertedBy': 'Emergency department nurse', 'checks': [
            {**at(2, '0000'), 'by': NIGHT, 'text': 'No redness or swelling; infusing.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'}]},
        {'name': 'Peripheral IV, 20 G, left forearm', 'inserted': at(2, '1110'), 'insertedBy': PRIMARY, 'checks': [
            {**at(2, '1600'), 'by': PRIMARY, 'text': 'No redness or swelling; used for the red cells.'}]},
    ],
    'respiratory': [
        {**at(2, '1025'), 'by': PRIMARY, 'text': 'Oxygen 2 L/min by nasal cannula started for SpO₂ 92%.'},
        {**at(2, '1500'), 'by': PRIMARY, 'text': 'Oxygen reduced to 1 L/min; SpO₂ 98%. Incentive spirometer 1100 mL.'},
        {**at(2, '1700'), 'by': PRIMARY, 'text': 'Oxygen stopped; SpO₂ 97% on room air.'},
    ],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'None, bed rest or nurse assists', 0],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Weak', 10], ['Mental status', 'Knows own limits', 0]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Rarely moist', 4], ['Activity', 'Walks occasionally', 3],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'No apparent problem', 3]]),
    ],

    'transfusions': [
        {**at(2, '1330'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0433 26 812207 (O Rh positive, C−, E−, K− matched)',
         'checks': ALL_CHECKS, 'start': '1130',
         'pre': {'t': 37.6, 'p': 120, 'rr': 22, 'sbp': 102, 'dbp': 58, 'spo2': 96}, 'at15': {'t': 37.6, 'p': 118, 'rr': 22, 'sbp': 104, 'dbp': 60, 'spo2': 96},
         'rate': 'Over 2 hours', 'volume': 310, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Left forearm IV. Completed at 1330.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match']}},
        {**at(2, '1600'), 'by': PRIMARY, 'product': 'Packed red blood cells', 'unitNo': 'C0433 26 812219 (O Rh positive, C−, E−, K− matched)',
         'checks': ALL_CHECKS, 'start': '1400',
         'pre': {'t': 37.5, 'p': 104, 'rr': 18, 'sbp': 110, 'dbp': 64, 'spo2': 98}, 'at15': {'t': 37.5, 'p': 102, 'rr': 18, 'sbp': 112, 'dbp': 66, 'spo2': 98},
         'rate': 'Over 2 hours', 'volume': 305, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1600.'},
    ],

    'carePlanProblems': [
        'Acute pain', 'Activity intolerance', 'Risk for falls', 'Impaired gas exchange', 'Risk for infection', 'Deficient knowledge',
        'Ineffective peripheral tissue perfusion', 'Risk for deficient fluid volume', 'Anxiety', 'Fatigue',
    ],
    'teachingTopics': [
        'Parvovirus B19: protecting others', 'Signs of an aplastic crisis to report', 'Preventing pain crises', 'Using the incentive spirometer',
        'Hydroxyurea while counts are low', 'Signs of acute chest syndrome to report',
    ],
    'carePlans': [
        {'id': 'cp-pain', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Acute pain', 'priority': 1,
         'relatedTo': 'Related to sickled cells blocking small blood vessels in the bones (vaso-occlusion).',
         'evidence': 'Aching back and thigh pain 8/10; curled up in bed; P 112 beats/min.',
         'goal': 'By 1600, the client rates the pain 4/10 or less and can walk to the bathroom and use the incentive spirometer.',
         'interventions': [
             ['Give hydromorphone as ordered for pain 6/10 or higher and reassess in 30 minutes.', 'Timely opioid doses control crisis pain; reassessment guides the next dose.'],
             ['Check sedation and respiratory rate before and after each dose.', 'Opioids can cause respiratory depression, which also raises the risk of acute chest syndrome.'],
             ['Keep the IV fluids running and encourage oral fluids.', 'Hydration lowers blood viscosity and sickling.'],
             ['Use warm packs and position changes; avoid cold.', 'Cold causes vasoconstriction and more sickling.'],
             ['Believe the client’s report and use the client’s known pain plan.', 'Clients know their crisis pain; undertreated pain is common.'],
         ]},
        {'id': 'cp-act', **at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'problem': 'Activity intolerance', 'priority': 2,
         'relatedTo': 'Related to severe anemia (aplastic crisis) and too little oxygen reaching the tissues.',
         'evidence': 'P 134 beats/min, SpO₂ 92%, dizziness and shortness of breath after walking to the bathroom at 1020; Hb 54 g/L.',
         'goal': 'Through the next 48 hours, the client walks to the bathroom with P below 110 beats/min and no dizziness or shortness of breath.',
         'interventions': [
             ['Check pulse, SpO₂ and dizziness before and after activity.', 'Shows how well the client tolerates activity.'],
             ['Help with walking; cluster care with rest periods.', 'Reduces oxygen demand.'],
             ['Give red cells as ordered and check the Hb after transfusion.', 'Restores oxygen-carrying capacity until the marrow recovers.'],
             ['Keep the oxygen at SpO₂ 95% or higher as ordered.', 'Prevents hypoxia, which causes more sickling.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-pain', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Met',
         'text': 'Pain 4/10 at 1600 and 3/10 at 1830 with hydromorphone at 1100 and 1500 and scheduled acetaminophen. Walked to the bathroom with help without dizziness; incentive spirometer 1250 mL.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1500'), 'by': HEME, 'discipline': 'Provider', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Aplastic crisis on top of a pain crisis; hydroxyurea on hold.', 'goal': 'Hb above 70 g/L until the reticulocytes recover.',
         'plan': 'CBC and reticulocytes daily; transfuse for symptoms; restart hydroxyurea when the reticulocytes recover.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Infection prevention and control', 'communication': 'Discussed by telephone',
         'problem': 'Parvovirus B19 (PCR detected) in an aplastic crisis; a pregnant relative wants to visit.', 'goal': 'No spread to staff, other clients or pregnant visitors.',
         'plan': 'Droplet precautions for 7 days; private room; pregnant staff assigned according to hospital policy; pregnant visitors asked not to enter; sign on the door.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Parvovirus B19: protecting others',
         'learners': ['Client', 'Spouse or partner'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Wants to learn'],
         'barriers': 'None; both asked for the information.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'The virus that gave the child red cheeks stops the bone marrow from making red cells for about a week; with sickle cell disease, red cells live only 10–20 days, so the hemoglobin falls quickly. The child is no longer contagious now that the rash has appeared, but the client is contagious for about a week: masks for visitors, hand hygiene, and pregnant people (like the client’s sister) should stay away and tell their own provider about the exposure. Most adults are already immune. Report more tiredness, paleness, dizziness or shortness of breath at home.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “The virus switched off my red cell factory, I can spread it for about a week, my sister has to stay away and call the doctor, and if I get pale and dizzy again I come in.” The partner repeated the mask and hand-washing rules.',
         'followUp': 'Hematology to give the date to restart hydroxyurea; reinforce the signs of acute chest syndrome tomorrow.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 5A-04: T. A., MRN 0031 4472.',
         'situation': '24-year-old with HbSS in a pain crisis and a transient aplastic crisis from parvovirus B19, on droplet precautions; transfused 2 units today.',
         'background': 'Hb fell from a baseline of 86 g/L to 54 g/L at 1045 with reticulocytes 0.3%–0.4%; the child had a “slapped cheek” rash last week. At 1020: P 134 beats/min, SpO₂ 92%, dizzy and short of breath on exertion; chest clear, x-ray clear. Two phenotype-matched units 1130–1600, no reactions. Parvovirus PCR and IgM positive. Hydroxyurea on hold. Sulfa allergy.',
         'assessment': 'At 1830: P 96 beats/min, BP 114/68 mm Hg, SpO₂ 97% on room air, T 37.3° C, RR 18 breaths/min. Pain 3/10 (hydromorphone last at 1500). Hb 74 g/L at 1700. Breath sounds clear; incentive spirometer 1250 mL. Walking to the bathroom with help without dizziness.',
         'recommendation': 'Droplet precautions; no pregnant visitors; pregnant staff follow hospital policy.\nHydromorphone 1.5 mg IV every 2 hours as needed; reassess in 30 minutes; watch sedation and RR.\nIncentive spirometry every 2 hours while awake; call for T 38.5° C or higher, chest pain, crackles or SpO₂ below 95%.\nCBC and reticulocytes at 0600.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Why is the hemoglobin falling?',
         'intro': 'Compare the client’s results with other causes of a falling hemoglobin.',
         'questions': [{'step': 1, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse reviews the client’s results and compares them with other causes of a falling hemoglobin. For each pattern of findings, specify the condition it is most consistent with.',
             'matrix': {'firstColumnHeader': 'Pattern of findings', 'columns': ['Aplastic crisis', 'Hemolytic crisis', 'Splenic sequestration', 'Iron deficiency anemia'], 'rows': [
                 {'text': 'Adult with HbSS: Hb 61 g/L (baseline 86), reticulocytes 0.4%, bilirubin and LDH near baseline', 'correctIndex': 0},
                 {'text': 'Adult with HbSS: Hb 60 g/L, reticulocytes 22%, bilirubin and LDH much higher than baseline, dark urine', 'correctIndex': 1},
                 {'text': 'Toddler with HbSS: Hb 45 g/L, reticulocytes 18%, a large, firm spleen, signs of shock', 'correctIndex': 2},
                 {'text': 'Hb 95 g/L, MCV 68 fL, ferritin 5 µg/L, reticulocytes low', 'correctIndex': 3},
             ]},
             'explanation': '<b>Aplastic crisis</b> (this client): in sickle cell disease red cells live only 10–20 days, so the marrow must work hard (reticulocytes usually 8%–10%). When a virus such as parvovirus B19 stops red cell production for a week, the hemoglobin falls quickly and reticulocytes drop to almost zero; bilirubin and LDH do not rise above baseline because no extra cells are being destroyed.<br><br><b>Hemolytic crisis:</b> faster destruction, so reticulocytes, bilirubin and LDH all rise. <b>Splenic sequestration:</b> mostly in young children (adults with HbSS usually have no working spleen); blood pools in an enlarging spleen, the marrow responds with high reticulocytes, and shock can follow quickly. <b>Iron deficiency:</b> small cells and low ferritin.<br><br><i>Nursing focus:</i> whatever the cause, a hemoglobin this low leaves little reserve, so the nurse watches for poor tolerance of activity (fast pulse, dizziness, breathlessness), helps the client to move, and reports a falling blood pressure or chest pain at once. Parvovirus B19 spreads by droplets, so droplet precautions start, and pregnant visitors and staff are kept away: the virus can harm a fetus.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client came back from the bathroom short of breath and dizzy.',
         'questions': [
             {'step': 2, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client is most likely experiencing [[drop0]], as shown by [[drop1]] and [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'acute chest syndrome', 'correct': False},
                         {'text': 'opioid-induced respiratory depression', 'correct': False},
                         {'text': 'worsening anemia with poor tolerance of activity', 'correct': True},
                         {'text': 'a panic attack', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a respiratory rate of 26 breaths/min with clear breath sounds', 'correct': False},
                         {'text': 'a pulse of 134 beats/min, dizziness and marked pallor after walking', 'correct': True},
                         {'text': 'a temperature of 37.7° C', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a hemoglobin of 61 g/L with reticulocytes of 0.4%', 'correct': True},
                         {'text': 'pain of 6/10 in the back and thighs', 'correct': False},
                         {'text': 'slightly yellow sclerae', 'correct': False}]},
                 ]},
                 'explanation': 'With too few red cells, the heart beats faster to deliver oxygen, and any activity leads to tachycardia, dizziness and breathlessness. The very low reticulocyte count shows the marrow is not replacing cells, so the hemoglobin will keep falling.<br><br>Acute chest syndrome would bring chest pain, fever, cough or crackles and a new infiltrate; the chest is clear (the x-ray is ordered to be sure). Opioid depression causes slow, shallow breathing and drowsiness, not a rate of 26. A panic attack is a diagnosis of exclusion. The yellow sclerae are the client’s baseline hemolysis.',
             }},
             {'step': 3, 'question': {
                 'type': 'select_all', 'preamble': '',
                 'stem': 'Which actions should the nurse take now? Select all that apply.',
                 'options': [
                     {'text': 'Walk the client in the hallway to build up tolerance', 'correct': False},
                     {'text': 'Start oxygen as ordered to keep SpO₂ at 95% or higher', 'correct': True},
                     {'text': 'Stay with the client with the head of the bed raised', 'correct': True},
                     {'text': 'Increase the IV rate to 250 mL/h', 'correct': False},
                     {'text': 'Call the provider with the findings and the latest results', 'correct': True},
                     {'text': 'Give an extra dose of hydromorphone for the shortness of breath', 'correct': False},
                 ],
                 'explanation': 'The standing order allows oxygen to keep SpO₂ at 95% or higher; low oxygen also causes more sickling. Staying with the client, resting with the head raised, keeps the client safe while the provider is called; the provider needs the vital signs, the clear chest and the low hemoglobin and reticulocytes to decide on a transfusion.<br><br>Walking increases oxygen demand. Raising the IV rate without an order risks fluid overload and acute chest syndrome, and it does not replace red cells. Hydromorphone treats pain, not breathlessness from anemia, and the next dose is not due.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'During the transfusion',
         'intro': 'The client is on droplet precautions, receiving red cells, and a pregnant relative wants to visit.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Wear a surgical mask when entering the room', 'correctIndex': 0},
                 {'text': 'Move the client to a negative-pressure (airborne) room', 'correctIndex': 1},
                 {'text': 'Ask the pregnant sister not to visit while precautions are in place', 'correctIndex': 0},
                 {'text': 'Assign a pregnant nurse to the client because the risk is low for adults', 'correctIndex': 1},
                 {'text': 'Check vital signs 15 minutes after the start of each unit', 'correctIndex': 0},
                 {'text': 'Continue the incentive spirometer every 2 hours while awake', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> parvovirus B19 spreads by respiratory droplets, and a client in an aplastic crisis has a high viral load, so droplet precautions (a mask within 2 metres, a private room) apply for about 7 days. Infection in pregnancy can cause severe fetal anemia and hydrops, so pregnant visitors should not enter; pregnant staff follow hospital policy (many hospitals reassign them). A transfusion reaction is most likely in the first 15 minutes. Incentive spirometry helps prevent acute chest syndrome while pain and opioids limit deep breathing.<br><br><b>Not indicated:</b> an airborne (negative-pressure) room is for tuberculosis, measles and varicella. Pregnant staff are not assigned whatever the client’s age.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with the findings at 1025, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with earlier findings. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'P 96 beats/min, BP 114/68 mm Hg (P 134, BP 96/54 at 1025)', 'correctIndex': 0},
                 {'text': 'Hb 74 g/L (54 g/L at 1045)', 'correctIndex': 0},
                 {'text': 'Reticulocytes 0.5% (0.4% at 0600)', 'correctIndex': 1},
                 {'text': 'SpO₂ 97% on room air (92% on room air at 1025)', 'correctIndex': 0},
                 {'text': 'Pain 3/10 (8/10 at 0800)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> the two units raised the hemoglobin, so the heart no longer has to race to deliver oxygen and the client no longer needs oxygen; the pain crisis is easing with regular analgesia and fluids.<br><br><b>No change:</b> the marrow is still switched off: the reticulocytes stay near zero until the infection clears, usually 7–10 days, so the hemoglobin will fall again and is checked daily. A rising reticulocyte count is the sign of recovery.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0730'): 'tp1', ('mar', 'm-hu', '0800'): 'tp1', ('mar', 'm-fol', '0800'): 'tp1', ('mar', 'm-hydro', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1025'): 'tp2', ('assessments', '1025'): 'tp2', ('nursingNotes', '1025'): 'tp2', ('nursingNotes', '1030'): 'tp2',
    ('vitals', '1230'): 'tp3', ('assessments', '1230'): 'tp3', ('nursingNotes', '1230'): 'tp3', ('mar', 'm-apap', '1200'): 'tp3',
    ('vitals', '1600'): 'tp4', ('assessments', '1600'): 'tp4', ('nursingNotes', '1600'): 'tp4', ('carePlans', '1600'): 'tp4', ('transfusions', '1330'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Tachycardic', 'Capillary refill under 3 seconds', 'No edema'], 'Gastrointestinal': ['Abdomen soft, non-tender'],
                   'Genitourinary': ['Voiding', 'Urine dark amber'], 'Integumentary': ['Pale'], 'Pain': ['Back pain', 'Bone or limb pain'], 'Psychosocial': ['Tired']},
        'avoid': {'Respiratory': ['Crackles', 'Laboured'], 'Pain': ['Chest pain'], 'Integumentary': ['Petechiae'], 'Cardiovascular': ['Edema']}},
    ('assessments', '1025'): {
        'expect': {'Neurological': ['Alert', 'Dizziness'], 'Respiratory': ['Short of breath', 'Breath sounds clear'], 'Cardiovascular': ['Tachycardic'],
                   'Integumentary': ['Pale'], 'Psychosocial': ['Anxious']},
        'avoid': {'Respiratory': ['Crackles', 'Wheezes', 'Productive cough'], 'Pain': ['Chest pain'], 'Neurological': ['Drowsy', 'Confused']}},
    ('assessments', '1230'): {
        'expect': {'Neurological': ['Alert'], 'Respiratory': ['Breath sounds clear', 'Oxygen in use'], 'Integumentary': ['Pale'], 'Pain': ['Back pain', 'Bone or limb pain']},
        'avoid': {'Respiratory': ['Crackles', 'Wheezes'], 'Integumentary': ['Flushed'], 'Pain': ['Chest pain']}},
    ('assessments', '1600'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Breath sounds clear'], 'Cardiovascular': ['No edema'], 'Integumentary': ['Pale', 'Warm']},
        'avoid': {'Respiratory': ['Crackles'], 'Neurological': ['Dizziness'], 'Cardiovascular': ['Tachycardic', 'Edema']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('mar', 'm-hu', '0800'): {'acceptStatus': ['Held']},
    ('carePlans', '0845'): {'accept': ['Acute pain'], 'priority': [1]},
    ('carePlans', '1600'): {'accept': ['Activity intolerance', 'Fatigue', 'Risk for falls'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Infection prevention and control']},
    ('teaching', '1700'): {'accept': ['Parvovirus B19: protecting others'], 'acceptRegex': 'parvo|spread|contag|pregnan',
                           'learners': ['Client', 'Spouse or partner'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
