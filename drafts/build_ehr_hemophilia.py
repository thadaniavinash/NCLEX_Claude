"""Simulated EHR scenario: severe hemophilia A with a right iliopsoas bleed that expands during the day shift and
compresses the femoral nerve (NURS 1021 Unit 1, blood disorders).

Different story from NURS 1021 Unit 1 Case Study 2 (knee hemarthrosis, then a head injury, in the emergency
department): here an admitted client on factor replacement, the nurse's neurovascular checks, recognizing an
expanding retroperitoneal muscle bleed (pain, falling hemoglobin, rising heart rate, numbness of the front of the
thigh, weaker knee extension), the STAT factor dose, bleeding precautions, and teaching about prophylaxis.

Facts checked against:
- Merck Manual Professional Edition, "Hemophilia" (full review Jul 2025): factor VIII deficiency (hemophilia A, about
  80%), X-linked; severe = factor level < 1%; bleeding into joints and muscles, deep tissue and retroperitoneal
  bleeding; prolonged aPTT with normal PT and platelet count; factor replacement raises the level (1 unit/kg of factor
  VIII raises it by about 2%); factor VIII half-life 8–12 hours; avoid aspirin and NSAIDs; no intramuscular injections;
  inhibitors (alloantibodies) in about 30% of severe hemophilia A, screened with the Bethesda assay when the response
  to factor is poor.
- World Federation of Hemophilia Guidelines for the Management of Hemophilia, 3rd edition (2020), chapter 7
  (iliopsoas hemorrhage): groin or lower abdominal pain, hip held in flexion with pain on extension (rotation may be
  possible), paresthesia of the thigh and quadriceps weakness from femoral nerve compression, possible large blood
  loss; confirm with ultrasound or CT; raise factor VIII to 80–100 IU/dL at once and keep it up (30–60 IU/dL in the
  maintenance phase), admit for bed rest and observation, physiotherapy once pain allows, no hip extension stretching
  early; treat a suspected bleed before imaging.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js; factor VIII activity in IU/mL
(0.50–1.50 IU/mL; 1 IU/mL = 100%). Written for teaching; flagged for clinician review before class use.
Run: python3 drafts/build_ehr_hemophilia.py
"""
from ehr_common import *

MED = 'Internal medicine service'
HEME = 'Hematology (hemophilia treatment centre)'
F8 = 'Factor VIII activity'

scenario = {
    'id': 'hemophilia-iliopsoas-bleed',
    'version': 3,
    'title': 'Hemophilia A, muscle bleed',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: hemophilia',
    'draft': True,
    'authorReview': 'New scenario (blood disorders, scenario 1 of 9). Please review: the factor VIII doses (loading 4000 IU = 50 IU/kg; maintenance 2000 IU every 8 hours; STAT 2000 IU at 1130) and the factor VIII levels; the timing of the femoral nerve signs at 1100 and their partial recovery by 1830; the provider’s telephone orders; the answer-key care plans (risk for bleeding at 0845; risk for peripheral neurovascular dysfunction at 1400), the physiotherapy referral, the teaching on prophylaxis and early treatment of bleeds, and the four checkpoints with their rationales. RN-focus revision (Dec 2026): the rationale for the femoral nerve question now stresses the nurse’s neurovascular checks and prompt reporting. Accuracy review (25 Dec 2026): two notes no longer mention times later than the note, and the partner takes the ibuprofen home in the evening.',
    'summary': 'A 27-year-old client with severe hemophilia A, admitted with a bleed into the right iliopsoas muscle, develops new numbness of the thigh and a falling hemoglobin during the day shift.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 5A-08 on the medical unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission.',
        'The client has severe hemophilia A and was admitted yesterday afternoon with a bleed into the right iliopsoas muscle. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan for the priority problems and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0800 factor VIII dose is due.'},
        {'id': 'tp2', **at(2, '1100'), 'title': 'A change in the client',
         'brief': 'The client’s call light comes on at 1100.'},
        {'id': 'tp3', **at(2, '1130'), 'title': 'After the call to the provider', 'requires': ['sbar'],
         'brief': 'The primary nurse called the provider at 1110. Review the new orders and results.'},
        {'id': 'tp4', **at(2, '1400'), 'title': 'Reassessment',
         'brief': 'Two and a half hours after the STAT factor VIII dose, you reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845. Review the afternoon, finish your charting, and give the handoff report.'},
    ],
    'patient': {
        'initials': 'D. K.',
        'age': 27,
        'sex': 'Male',
        'mrn': '0061 4473',
        'codeStatus': 'Full code',
        'allergies': [],
        'isolation': 'None',
        'diet': 'Regular',
        'heightCm': 180,
        'weightKg': 80,
        'room': '5A-08',
        'admitted': at(1, '1900'),
        'diagnosis': 'Severe hemophilia A; right iliopsoas hemorrhage',
        'attending': MED,
    },

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client lies in bed with the right hip bent at about 30° and a pillow under the right knee, and says, “It hurts more when I try to straighten my leg.” Pain in the right groin and lower abdomen, 6/10 (4/10 overnight).',
            'Monitor: P 96 beats/min, regular; BP 126/74 mm Hg; SpO₂ 98% on room air. Tympanic temperature 37.6° C. Respirations 18 breaths/min, unlaboured; breath sounds clear.',
            'Right leg: pedal and posterior tibial pulses palpable, foot warm, capillary refill under 3 seconds, no edema. Sensation is intact over the thigh, leg and foot. The client moves the toes and ankle and straightens the knee against resistance as strongly as on the left. Hip extension is limited by pain; the client can roll the hip in and out.',
            'Alert and oriented to person, place and time. Abdomen soft, tender deep in the right lower quadrant; bowel sounds present. The client ate most of breakfast. Voided 350 mL of pale yellow urine in the urinal at 0730.',
            'Skin warm, dry and intact; mucous membranes moist. The 20 G IV saline lock in the left forearm has no redness, swelling or pain; it flushes easily and the dressing is dry and intact.',
            'The client has not fallen in the past 3 months, is on bed rest, uses the urinal, and knows to call for help. The client shifts position in bed without help but slowly because of pain, and eats well.',
            'The client points to a backpack on the chair: “I have ibuprofen in there. Can I take that instead? The Tylenol doesn’t do much.” The client also says, “I missed three of my prophylaxis doses in the last two weeks. I was travelling for work.”',
        ]},
        {**at(2, '1100'), 'text': [
            'The call light is on. The client says, “The front of my thigh has gone numb and the pain is way worse.” Pain in the right groin, spreading to the front of the thigh, 8/10, despite hydromorphone at 0815.',
            'Monitor: P 114 beats/min, BP 108/66 mm Hg, SpO₂ 98% on room air. Tympanic temperature 37.7° C. Respirations 22 breaths/min, unlaboured.',
            'Numbness and tingling over the front and inner right thigh. The client cannot lift the right leg off the bed; knee extension is weaker on the right than on the left. Pedal pulses palpable, foot warm, capillary refill under 3 seconds. The hip is held bent and the client cannot straighten it.',
            'Alert and oriented, anxious. Skin pale, warm and dry.',
        ]},
        {**at(2, '1130'), 'text': [
            'Pharmacy has sent factor VIII 2000 IU for the STAT dose. The primary nurse gave hydromorphone 1 mg IV at 1125; the client now rates the pain 7/10.',
            'Numbness over the front and inner right thigh, unchanged. Acetaminophen 1000 mg PO is due at 1200.',
        ]},
        {**at(2, '1400'), 'text': [
            'The client is resting with the right hip bent on a pillow and says, “The numbness is a bit better.” Groin pain 5/10.',
            'Monitor: P 100 beats/min, BP 118/72 mm Hg, SpO₂ 98% on room air. Tympanic temperature 37.6° C. Respirations 18 breaths/min, unlaboured.',
            'Numbness and tingling now only over the front of the right thigh, above the knee. The client lifts the heel off the bed but knee extension is still weaker than on the left. Pedal pulses palpable, foot warm, capillary refill under 3 seconds. Hip extension still limited by pain.',
            'Alert and oriented. Voided 300 mL of pale yellow urine at 1330.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s partner has arrived. The client says, “I thought I could skip a few doses. It was just a sore groin at first, so I waited two days.”',
            'The partner asks, “How would we know it’s a bleed next time, before it gets this bad?” Both are calm and ask questions. The client’s home infusion log and the hemophilia treatment centre’s bleed plan are in the backpack.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting in bed with the partner at the bedside and says, “I can feel more of my thigh now.” Groin pain 4/10.',
            'Monitor: P 92 beats/min, BP 124/76 mm Hg, SpO₂ 99% on room air. Tympanic temperature 37.4° C. Respirations 16 breaths/min.',
            'A small patch of numbness remains above the right knee; knee extension is a little weaker than on the left. Pedal pulses palpable, foot warm.',
            'Voided 400 mL of pale yellow urine at 1800. Acetaminophen 1000 mg PO was due at 1800. The next factor VIII dose is due at 0000, with a trough level at 2345.',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '1830'), 'type': 'History and physical', 'author': MED, 'sections': [
            ['Reason for admission', 'Right groin and lower abdominal pain for 2 days.'],
            ['History of present illness', 'The client is a 27-year-old with severe hemophilia A (factor VIII below 0.01 IU/mL) on home prophylaxis who felt a pull in the right groin while playing recreational hockey 2 days ago. The pain increased over 2 days and the client began holding the hip bent. The client self-infused factor VIII 3000 IU once at home yesterday and missed three prophylaxis doses in the past 2 weeks while travelling. No head injury. No numbness on arrival.'],
            ['Past history', 'Severe hemophilia A diagnosed at age 1; followed by the hemophilia treatment centre. Target joint: left ankle. No history of inhibitors. Hepatitis B vaccinated.'],
            ['Home medications', 'Recombinant factor VIII 3000 IU IV three times a week (Monday, Wednesday, Friday) and as needed for bleeds; acetaminophen as needed.'],
            ['Allergies', 'No known allergies.'],
            ['Social', 'Lives with a partner in an apartment; works as a sales representative with frequent travel. Alcohol socially; no tobacco or drug use.'],
            ['Examination (emergency department)', 'T 37.4° C, P 92 beats/min, RR 18 breaths/min, BP 132/78 mm Hg, SpO₂ 98% on room air. Right hip held in flexion; pain on hip extension; hip rotation possible with mild pain. Right lower quadrant tenderness. Femoral, popliteal and pedal pulses palpable. Sensation and quadriceps strength intact.'],
            ['Results', 'CT abdomen and pelvis: right iliopsoas hematoma 7.2 × 4.1 × 9.0 cm. Hemoglobin 138 g/L (152 g/L at the clinic 3 months ago). aPTT 74 s, PT 12 s, platelet count 245 × 10⁹/L. Factor VIII below 0.01 IU/mL before treatment; 1.04 IU/mL 30 minutes after 4000 IU.'],
            ['Assessment and plan', 'Severe hemophilia A with a right iliopsoas hemorrhage. Admit for factor replacement, bed rest and observation for femoral nerve compression and blood loss. Factor VIII 4000 IU given at 1600 (50 IU/kg); then 2000 IU every 8 hours, with levels as ordered. Hematology following. Acetaminophen and opioid analgesia; no NSAIDs or intramuscular injections. Inhibitor screen sent.'],
        ]},
        {'id': 'heme1', **at(1, '2000'), 'type': 'Consultation', 'author': HEME, 'sections': [
            ['Reason for consultation', 'Right iliopsoas hemorrhage in severe hemophilia A.'],
            ['Assessment', 'Good recovery after the loading dose (1.04 IU/mL). Bleed probably started 2 days before treatment, after missed prophylaxis.'],
            ['Recommendations', 'Factor VIII 2000 IU every 8 hours; keep levels close to 1.00 IU/mL at first and the trough above 0.50 IU/mL. Bed rest with the hip in the position of comfort; no stretching of the hip into extension. Neurovascular checks of the right leg every 4 hours. Daily CBC. Physiotherapy once pain settles. Review prophylaxis before discharge.'],
        ]},
        {'id': 'prog1', **at(2, '0730'), 'type': 'Progress note', 'author': MED, 'sections': [
            ['Subjective', 'Groin pain 4–5/10 overnight with hydromorphone at 0200. No numbness.'],
            ['Objective', 'P 86–90 beats/min, BP 124–128/74–76 mm Hg, afebrile. Right hip held in flexion. Sensation and knee extension intact. Hemoglobin 131 g/L (138 g/L on admission).'],
            ['Assessment', 'Right iliopsoas hemorrhage, day 2 of factor replacement. Small fall in hemoglobin.'],
            ['Plan', 'Continue factor VIII every 8 hours; trough and peak levels around the 0800 dose. Neurovascular checks. Nursing to notify for new numbness or weakness of the right leg, increasing pain, P above 110 beats/min or SBP below 100 mm Hg.'],
        ]},
        {'id': 'event', **at(2, '1120'), 'type': 'Event note', 'author': MED, 'sections': [
            ['Called by nursing at 1110', 'New numbness of the front and inner right thigh, weaker knee extension, groin pain 8/10, P 114 beats/min, BP 108/66 mm Hg.'],
            ['Assessment', 'Expanding right iliopsoas hemorrhage with femoral nerve compression.'],
            ['Plan', 'Factor VIII 2000 IU IV STAT. CBC, aPTT and factor VIII level now, and factor VIII 30 minutes after the dose. Hourly neurovascular checks. Hydromorphone IV for severe pain. Ultrasound of the right iliopsoas today. Hematology to review today.'],
        ]},
        {'id': 'heme2', **at(2, '1330'), 'type': 'Consultation follow-up', 'author': HEME, 'sections': [
            ['Findings', 'Seen at the bedside at 1315. Numbness now limited to the front of the thigh above the knee; knee extension improving. Factor VIII 0.74 IU/mL at 1115 (falling faster than expected), 1.18 IU/mL 30 minutes after the STAT dose. Inhibitor screen not detected. Ultrasound at 1300: hematoma 8.6 × 5.2 cm, larger than on CT yesterday.'],
            ['Assessment', 'Expanding iliopsoas hemorrhage with early femoral nerve compression, now improving after the extra dose. No inhibitor.'],
            ['Recommendations', 'Continue factor VIII 2000 IU every 8 hours with a trough level before each dose; call hematology for a trough below 0.70 IU/mL, new or spreading numbness, or weaker knee extension. Hourly neurovascular checks until 1515, then every 4 hours. Strict bed rest. Repeat ultrasound in 48 hours. Physiotherapy referral for when pain allows. Surgical decompression is not needed at this time.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '1915'), 'by': EVENING, 'text': 'The client arrived on the unit at 1900 by stretcher from the emergency department, with the right hip bent on a pillow. Pain 5/10 in the right groin. Pedal pulses palpable, sensation intact. Bed rest and the call light explained. The client’s partner is at the bedside.'},
        {**at(2, '0300'), 'by': NIGHT, 'text': 'The client woke with groin pain 6/10; hydromorphone 2 mg PO given at 0200, pain 4/10 at 0300. Neurovascular check of the right leg: pulses palpable, sensation and movement intact. Factor VIII 2000 IU given at 0000.'},
        {**at(2, '0600'), 'by': NIGHT, 'text': 'Morning bloodwork drawn. Neurovascular check of the right leg unchanged. Slept about 4 hours.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 27-year-old in 5A-08 with severe hemophilia A, day 2 of a right iliopsoas bleed. Background: factor VIII 4000 IU in the emergency department at 1600 yesterday, then 2000 IU every 8 hours; last dose at 0000. Missed prophylaxis doses before admission. Assessment: groin pain 4–6/10 with hydromorphone at 0200; hip held bent; neurovascular checks normal overnight; P 86–90 beats/min, BP 124–128/74–76 mm Hg. Hemoglobin 131 g/L this morning (138 g/L yesterday). Recommendation: factor VIII due at 0800, with a trough level at 0745 and a level at 0830; neurovascular checks every 4 hours; bed rest; no NSAIDs or intramuscular injections.'},
        {**at(2, '0745'), 'by': PRIMARY, 'text': 'Trough factor VIII level drawn from the right arm at 0745; pressure held for 5 minutes, no bleeding.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'Factor VIII 2000 IU given by slow IV push at 0800. Groin pain 6/10, up from 4/10 overnight; hip held bent, pain on extension. Neurovascular check of the right leg: pulses palpable, foot warm, sensation intact, knee extension strong. The client asked to take ibuprofen from home; explained that NSAIDs increase bleeding and must not be taken. The ibuprofen will be sent home with the partner. Missed prophylaxis doses reported; to include in teaching.'},
        {**at(2, '0835'), 'by': PRIMARY, 'text': 'Factor VIII level drawn at 0830, 30 minutes after the dose.'},
        {**at(2, '1105'), 'by': PRIMARY, 'role': 'student', 'text': 'Call light at 1100. The client reports new numbness of the front and inner right thigh and groin pain 8/10. Cannot lift the right leg; knee extension weaker on the right. P 114 beats/min, BP 108/66 mm Hg, RR 22 breaths/min. Pedal pulses palpable, foot warm. Kept on bed rest with the hip in the position of comfort. Provider to be called.'},
        {**at(2, '1110'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: new numbness of the front and inner right thigh and weaker right knee extension since 1100, with groin pain 8/10 and P 114 beats/min, BP 108/66 mm Hg. Background: severe hemophilia A with a right iliopsoas bleed, admitted yesterday; factor VIII 2000 IU every 8 hours, last at 0800; hemoglobin 131 g/L at 0600 (138 g/L yesterday); hydromorphone 2 mg PO at 0815. Assessment: concerned the bleed is expanding and pressing on the femoral nerve, with ongoing blood loss. Recommendation: asked the provider to assess the client urgently and whether an extra factor VIII dose, a CBC and a factor VIII level are wanted. Telephone orders received at 1115, read back and verified.'},
        {**at(2, '1130'), 'by': PRIMARY, 'role': 'student', 'text': 'Factor VIII 2000 IU STAT given by slow IV push at 1130 through the left forearm saline lock. CBC, aPTT and factor VIII level drawn at 1115 before the dose. Neurovascular check: numbness of the front and inner right thigh unchanged; pedal pulses palpable.'},
        {**at(2, '1215'), 'by': PRIMARY, 'text': 'Hourly neurovascular check of the right leg: numbness of the front of the thigh, less on the inner thigh; knee extension weak; pedal pulses palpable, foot warm. Factor VIII level drawn at 1200.'},
        {**at(2, '1335'), 'by': PRIMARY, 'text': 'Ultrasound of the right iliopsoas done at the bedside at 1300. The client reports pain 6/10; hydromorphone 2 mg PO given at 1330.'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Reassessed 2.5 hours after the STAT factor VIII dose. P 100 beats/min, BP 118/72 mm Hg, RR 18 breaths/min, T 37.6° C. Groin pain 5/10. Numbness now only over the front of the right thigh above the knee; knee extension still weaker than on the left but improving. Pedal pulses palpable, foot warm. Hourly neurovascular checks continue until 1515.'},
        {**at(2, '1605'), 'by': PRIMARY, 'text': 'Hourly neurovascular check at 1515: numbness over the front of the right thigh above the knee, smaller area; knee extension improving. Checks now every 4 hours. Trough factor VIII drawn at 1545; factor VIII 2000 IU given at 1600.'},
    ],

    'assessments': [
        {**at(1, '1915'), 'by': EVENING, 'title': 'Admission assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time. Sensation intact in both legs.'],
            ['Respiratory', 'RR 18 breaths/min, unlaboured. Breath sounds clear.'],
            ['Cardiovascular', 'P 90 beats/min, regular. Pedal pulses palpable. Capillary refill under 3 seconds.'],
            ['Musculoskeletal', 'Right hip held in flexion; pain on extension. Full strength of both knees and ankles.'],
            ['Integumentary', 'Warm, dry, intact. Old bruise on the left ankle.'],
            ['Pain', 'Right groin and lower abdomen, 5/10.'],
            ['Psychosocial', 'Worried about missing work; the partner is supportive.'],
        ]},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time. Sensation intact over the right thigh, leg and foot.'],
            ['Respiratory', 'RR 18 breaths/min, unlaboured. Breath sounds clear.'],
            ['Cardiovascular', 'P 96 beats/min, regular. Right pedal and posterior tibial pulses palpable; capillary refill under 3 seconds; no edema.'],
            ['Gastrointestinal', 'Abdomen soft, tender deep in the right lower quadrant. Bowel sounds present. Ate most of breakfast.'],
            ['Genitourinary', 'Voiding in the urinal; urine pale yellow.'],
            ['Musculoskeletal', 'Right hip held at about 30° of flexion; extension limited by pain; rotation possible. Knee extension equal and strong on both sides. On bed rest.'],
            ['Integumentary', 'Warm, dry, intact. Saline lock left forearm: no redness or swelling.'],
            ['Pain', 'Right groin and lower abdomen, 6/10.'],
        ]},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented; anxious. Numbness and tingling over the front and inner right thigh.'],
            ['Cardiovascular', 'P 114 beats/min, BP 108/66 mm Hg. Pedal pulses palpable; foot warm.'],
            ['Musculoskeletal', 'Cannot lift the right leg; right knee extension weaker than the left. Hip held in flexion.'],
            ['Integumentary', 'Pale, warm, dry.'],
            ['Pain', 'Right groin, spreading to the front of the thigh, 8/10.'],
        ]},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented. Numbness and tingling over the front of the right thigh above the knee only.'],
            ['Cardiovascular', 'P 100 beats/min, BP 118/72 mm Hg. Pedal pulses palpable.'],
            ['Musculoskeletal', 'Lifts the right heel off the bed; knee extension still weaker than the left. Hip extension limited.'],
            ['Pain', 'Right groin, 5/10, after hydromorphone at 1330.'],
        ]},
    ],

    'admissionHistory': {**at(1, '1915'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“I pulled something in my groin playing hockey and it just kept getting worse.”'],
        ['Bleeding history', 'Severe hemophilia A; joint bleeds about twice a year, mostly the left ankle. Self-infuses factor at home.'],
        ['Functional status', 'Independent; walks without an aid; no falls in the past year.'],
        ['Support', 'Lives with a partner, who visits after work.'],
        ['Advance care planning', 'Full code, confirmed with the client.'],
    ]},

    'vitals': [
        {**at(1, '1530'), 'by': ED, 't': 37.4, 'p': 92, 'rr': 18, 'sbp': 132, 'dbp': 78, 'spo2': 98, 'pain': 7},
        {**at(1, '1915'), 'by': EVENING, 't': 37.5, 'p': 90, 'rr': 18, 'sbp': 128, 'dbp': 76, 'spo2': 98, 'pain': 5},
        {**at(1, '2300'), 'by': EVENING, 't': 37.3, 'p': 88, 'rr': 16, 'sbp': 126, 'dbp': 74, 'spo2': 98, 'pain': 4},
        {**at(2, '0400'), 'by': NIGHT, 't': 37.4, 'p': 86, 'rr': 16, 'sbp': 124, 'dbp': 76, 'spo2': 98, 'pain': 4},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 37.6, 'p': 96, 'rr': 18, 'sbp': 126, 'dbp': 74, 'spo2': 98, 'pain': 6},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 't': 37.7, 'p': 114, 'rr': 22, 'sbp': 108, 'dbp': 66, 'spo2': 98, 'pain': 8},
        {**at(2, '1215'), 'by': PRIMARY, 'p': 106, 'rr': 20, 'sbp': 114, 'dbp': 70, 'spo2': 98, 'pain': 7},
        {**at(2, '1315'), 'by': PRIMARY, 'p': 102, 'rr': 18, 'sbp': 116, 'dbp': 70, 'spo2': 98, 'pain': 6},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 't': 37.6, 'p': 100, 'rr': 18, 'sbp': 118, 'dbp': 72, 'spo2': 98, 'pain': 5},
        {**at(2, '1515'), 'by': PRIMARY, 'p': 96, 'rr': 18, 'sbp': 120, 'dbp': 74, 'spo2': 98, 'pain': 5},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.4, 'p': 92, 'rr': 16, 'sbp': 124, 'dbp': 76, 'spo2': 99, 'pain': 4},
    ],

    'orders': [
        {'id': 'o1', **at(1, '1545'), 'type': 'Medication', 'by': 'Emergency physician', 'text': 'Factor VIII (recombinant) 4000 IU IV now (50 IU/kg). Do not wait for imaging.'},
        {'id': 'o2', **at(1, '1545'), 'type': 'Laboratory', 'by': 'Emergency physician', 'text': 'CBC, aPTT, PT/INR, factor VIII level before the dose and 30 minutes after it; factor VIII inhibitor screen (Bethesda); group and screen.',
         'changes': [{**at(2, '1300'), 'status': 'Resulted', 'note': 'Inhibitor screen not detected'}]},
        {'id': 'o3', **at(1, '1845'), 'type': 'Admission', 'text': 'Admit to the medical unit, Internal medicine service. Hematology (hemophilia treatment centre) consulted.'},
        {'id': 'o4', **at(1, '1845'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o5', **at(1, '1845'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours.'},
        {'id': 'o6', **at(1, '1845'), 'type': 'Nursing', 'text': 'Neurovascular checks of the right leg (pulses, colour, warmth, sensation, movement and knee extension strength) every 4 hours. Notify for new numbness or weakness.',
         'changes': [{**at(2, '1115'), 'status': 'Changed', 'note': 'Every hour for 4 hours; see the 1115 order'}]},
        {'id': 'o7', **at(1, '1845'), 'type': 'Nursing', 'text': 'Activity: bed rest. Right hip in the position of comfort; do not force hip extension. Urinal at the bedside.'},
        {'id': 'o8', **at(1, '1845'), 'type': 'Nursing', 'text': 'Bleeding precautions. No intramuscular injections. No aspirin, NSAIDs or other antiplatelet drugs. Hold pressure 5 minutes after venipuncture.'},
        {'id': 'o9', **at(1, '1845'), 'type': 'Diet', 'text': 'Diet: regular.'},
        {'id': 'o10', **at(1, '1845'), 'type': 'IV', 'text': 'Saline lock; flush with 0.9% sodium chloride 10 mL before and after each dose and every 8 hours.'},
        {'id': 'o11', **at(1, '1845'), 'type': 'Medication', 'text': 'Factor VIII (recombinant) 2000 IU IV by slow push every 8 hours (0000, 0800, 1600).'},
        {'id': 'o12', **at(1, '1845'), 'type': 'Medication', 'text': 'Acetaminophen 1000 mg PO every 6 hours (0000, 0600, 1200, 1800). Maximum 4 g in 24 hours.'},
        {'id': 'o13', **at(1, '1845'), 'type': 'Medication', 'text': 'Hydromorphone 2 mg PO every 4 hours as needed for moderate to severe pain (4–10/10).'},
        {'id': 'o14', **at(1, '1845'), 'type': 'Laboratory', 'text': 'Factor VIII level at 0745 (before the 0800 dose) and at 0830 on Day 2.',
         'changes': [{**at(2, '0830'), 'status': 'Resulted'}]},
        {'id': 'o15', **at(1, '1845'), 'type': 'Laboratory', 'text': 'CBC daily at 0600.'},
        {'id': 'o16', **at(1, '1845'), 'type': 'Nursing', 'text': 'Intake and output.'},
        {'id': 'o17', **at(2, '1115'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Factor VIII (recombinant) 2000 IU IV by slow push STAT.',
         'changes': [{**at(2, '1130'), 'status': 'Completed'}]},
        {'id': 'o18', **at(2, '1115'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'CBC, aPTT and factor VIII level STAT, before the STAT dose; factor VIII level 30 minutes after the dose.',
         'changes': [{**at(2, '1200'), 'status': 'Resulted'}]},
        {'id': 'o19', **at(2, '1115'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Neurovascular checks of the right leg every hour for 4 hours, then every 4 hours. Notify for spreading numbness or weaker knee extension.'},
        {'id': 'o20', **at(2, '1115'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Hydromorphone 1 mg IV every 2 hours as needed for severe pain (7–10/10).'},
        {'id': 'o21', **at(2, '1115'), 'type': 'Imaging', 'mode': 'Telephone order, read back and verified', 'text': 'Ultrasound of the right iliopsoas today.',
         'changes': [{**at(2, '1300'), 'status': 'Completed'}]},
        {'id': 'o22', **at(2, '1115'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Notify the provider for P above 120 beats/min or SBP below 100 mm Hg.'},
        {'id': 'o23', **at(2, '1330'), 'type': 'Laboratory', 'by': HEME, 'text': 'Factor VIII trough level before each dose. Notify hematology for a trough below 0.70 IU/mL.'},
        {'id': 'o24', **at(2, '1330'), 'type': 'Consult', 'by': HEME, 'text': 'Physiotherapy referral: hip and quadriceps program once pain allows. No hip extension stretching until cleared by hematology.'},
    ],

    'mar': [
        {'id': 'm-load', 'order': 'o1', 'name': 'Factor VIII (recombinant)', 'dose': '4000 IU', 'route': 'IV push', 'kind': 'once',
         'admin': [{**at(1, '1600'), 'by': ED, 'status': 'Given', 'note': 'Right forearm IV, over 8 minutes'}]},
        {'id': 'm-f8', 'order': 'o11', 'name': 'Factor VIII (recombinant)', 'dose': '2000 IU', 'route': 'IV push', 'kind': 'scheduled', 'times': ['0000', '0800', '1600'],
         'showLab': F8,
         'admin': [{**at(2, '0000'), 'by': NIGHT, 'status': 'Given', 'note': 'Left forearm saline lock', 'for': '0000'},
                   {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Left forearm saline lock, over 5 minutes; trough drawn at 0745', 'for': '0800'},
                   {**at(2, '1600'), 'by': PRIMARY, 'status': 'Given', 'note': 'Trough 0.71 IU/mL at 1545', 'for': '1600'}]},
        {'id': 'm-f8stat', 'order': 'o17', 'name': 'Factor VIII (recombinant)', 'dose': '2000 IU', 'route': 'IV push', 'kind': 'once',
         'showLab': F8,
         'admin': [{**at(2, '1130'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'STAT, left forearm saline lock, over 5 minutes'}]},
        {'id': 'm-apap', 'order': 'o12', 'name': 'Acetaminophen', 'dose': '1000 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0000', '0600', '1200', '1800'],
         'admin': [{**at(2, '0000'), 'by': NIGHT, 'status': 'Given', 'for': '0000'},
                   {**at(2, '0600'), 'by': NIGHT, 'status': 'Given', 'for': '0600'},
                   {**at(2, '1200'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '1200'},
                   {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '1800'}]},
        {'id': 'm-hydro', 'order': 'o13', 'name': 'Hydromorphone', 'dose': '2 mg', 'route': 'PO', 'kind': 'prn', 'everyHours': 4,
         'assess': ['pain'], 'prnReasons': ['Moderate pain (4–6/10)', 'Severe pain (7–10/10)'],
         'admin': [{**at(1, '2000'), 'by': EVENING, 'status': 'Given', 'note': 'Groin pain 5/10'},
                   {**at(2, '0200'), 'by': NIGHT, 'status': 'Given', 'note': 'Groin pain 6/10'},
                   {**at(2, '0815'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Groin pain 6/10'},
                   {**at(2, '1330'), 'by': PRIMARY, 'status': 'Given', 'note': 'Groin pain 6/10'},
                   {**at(2, '1730'), 'by': PRIMARY, 'status': 'Given', 'note': 'Groin pain 5/10'}]},
        {'id': 'm-hydroiv', 'order': 'o20', 'name': 'Hydromorphone', 'dose': '1 mg', 'route': 'IV', 'kind': 'prn', 'everyHours': 2,
         'assess': ['pain'], 'prnReasons': ['Severe pain (7–10/10)'],
         'admin': [{**at(2, '1125'), 'by': PRIMARY, 'status': 'Given', 'note': 'Groin pain 8/10; RR 22 breaths/min, alert'}]},
    ],

    'sbarResponse': {'provider': MED, 'says': 'Thanks, that sounds like the bleed is expanding and pressing on the femoral nerve. Give factor VIII 2000 IU IV STAT. Before the dose, draw a CBC, an aPTT and a factor VIII level, and draw another factor VIII level 30 minutes after it. Do neurovascular checks of the right leg every hour for 4 hours, then every 4 hours, and call me for spreading numbness or weaker knee extension. For the pain, hydromorphone 1 mg IV every 2 hours as needed for severe pain. I am ordering an ultrasound of the iliopsoas today, and I will ask hematology to see the client. Call me for a pulse above 120 or a systolic below 100.',
                     'orders': ['o17', 'o18', 'o19', 'o20', 'o21', 'o22']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Male: 125–170 g/L', 'results': [{**at(1, '1550'), 'value': '138'}, {**at(2, '0600'), 'value': '131'}, {**at(2, '1115'), 'value': '114', 'flag': 'L'}, {**at(2, '1600'), 'value': '112', 'flag': 'L'}]},
        {'name': 'Hematocrit', 'range': '0.38–0.50 L/L', 'results': [{**at(1, '1550'), 'value': '0.41'}, {**at(2, '0600'), 'value': '0.39'}, {**at(2, '1115'), 'value': '0.34', 'flag': 'L'}, {**at(2, '1600'), 'value': '0.33', 'flag': 'L'}]},
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(1, '1550'), 'value': '8.2'}, {**at(2, '0600'), 'value': '9.1'}, {**at(2, '1115'), 'value': '9.6'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '1550'), 'value': '245'}, {**at(2, '0600'), 'value': '238'}, {**at(2, '1115'), 'value': '231'}]},
        {'name': 'aPTT', 'range': '22–30 s', 'results': [{**at(1, '1550'), 'value': '74', 'flag': 'H'}, {**at(2, '0600'), 'value': '29'}, {**at(2, '1115'), 'value': '30'}]},
        {'name': 'PT', 'range': '10–14 s', 'results': [{**at(1, '1550'), 'value': '12'}]},
        {'name': 'INR', 'range': '0.9–1.2', 'results': [{**at(1, '1550'), 'value': '1.0'}]},
        {'name': F8, 'range': '0.50–1.50 IU/mL', 'results': [
            {**at(1, '1550'), 'value': '< 0.01', 'flag': 'L'}, {**at(1, '1630'), 'value': '1.04'},
            {**at(2, '0745'), 'value': '0.62'}, {**at(2, '0830'), 'value': '1.12'},
            {**at(2, '1115'), 'value': '0.74'}, {**at(2, '1200'), 'value': '1.18'},
            {**at(2, '1545'), 'value': '0.71'}]},
        {'name': 'Factor VIII inhibitor screen (Bethesda)', 'range': '< 0.6 BU/mL', 'results': [{**at(2, '1300'), 'value': 'Not detected'}]},
        {'name': 'Creatinine', 'range': 'Male: 49–93 µmol/L', 'results': [{**at(1, '1550'), 'value': '78'}]},
    ],
    'imaging': [
        {**at(1, '1700'), 'title': 'CT abdomen and pelvis with contrast', 'findings': 'Enlarged right iliopsoas muscle containing a hematoma of 7.2 × 4.1 × 9.0 cm. No intraperitoneal blood. Kidneys normal.', 'impression': 'Right iliopsoas hematoma.'},
        {**at(2, '1320'), 'title': 'Ultrasound, right iliopsoas', 'findings': 'Heterogeneous collection in the right iliopsoas of 8.6 × 5.2 cm in the largest plane, larger than on yesterday’s CT. The femoral nerve region is compressed at the level of the inguinal ligament.', 'impression': 'Enlarging right iliopsoas hematoma.'},
    ],
    'micro': [],
    'infusions': [],
    'io': [
        {**at(1, '2000'), 'by': EVENING, 'kind': 'intake', 'route': 'Oral', 'amount': 400, 'note': 'Supper fluids'},
        {**at(1, '2200'), 'by': EVENING, 'kind': 'output', 'route': 'Urine', 'amount': 450, 'note': 'Pale yellow'},
        {**at(2, '0300'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 400, 'note': 'Pale yellow'},
        {**at(2, '0730'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 350, 'note': 'Pale yellow'},
        {**at(2, '0830'), 'by': PRIMARY, 'kind': 'intake', 'route': 'Oral', 'amount': 400, 'note': 'Breakfast fluids; ate 80% of breakfast'},
        {**at(2, '1230'), 'by': PRIMARY, 'kind': 'intake', 'route': 'Oral', 'amount': 350, 'note': 'Lunch fluids; ate 50% of lunch'},
        {**at(2, '1330'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 300, 'note': 'Pale yellow'},
        {**at(2, '1500'), 'by': PRIMARY, 'kind': 'intake', 'route': 'Oral', 'amount': 250, 'note': 'Water'},
        {**at(2, '1730'), 'by': PRIMARY, 'kind': 'intake', 'route': 'Oral', 'amount': 450, 'note': 'Supper fluids; ate 75% of supper'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 400, 'note': 'Pale yellow'},
    ],
    'glucose': [],
    'weights': [{**at(1, '1915'), 'by': EVENING, 'kg': 80.0, 'note': 'Admission, bed scale'}],
    'lines': [
        {'name': 'Peripheral IV saline lock, 20 G, left forearm', 'inserted': at(1, '1540'), 'insertedBy': ED, 'checks': [
            {**at(2, '0000'), 'by': NIGHT, 'text': 'No redness or swelling; flushes easily; dressing dry and intact.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'},
            {**at(2, '1600'), 'by': PRIMARY, 'text': 'No redness or swelling; flushes easily.'},
        ]},
    ],
    'respiratory': [],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'None, bed rest or nurse assists', 0],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Normal, bed rest or wheelchair', 0], ['Mental status', 'Knows own limits', 0]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Rarely moist', 4], ['Activity', 'Bedfast', 1],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Adequate', 3], ['Friction and shear', 'No apparent problem', 3]]),
    ],

    'carePlanProblems': [
        'Risk for bleeding', 'Acute pain', 'Risk for peripheral neurovascular dysfunction', 'Impaired physical mobility',
        'Risk for shock', 'Risk for deficient fluid volume', 'Risk for falls', 'Anxiety', 'Deficient knowledge',
        'Ineffective health self-management', 'Risk for infection',
    ],
    'teachingTopics': [
        'Prophylaxis and early treatment of bleeds', 'Signs of a muscle or joint bleed to report',
        'Medicines to avoid (aspirin and NSAIDs)', 'Bed rest and positioning of the hip',
        'Returning to sport and activity safely', 'Self-infusion of factor VIII',
    ],
    'carePlans': [
        {'id': 'cp-pain', **at(1, '2100'), 'by': EVENING, 'problem': 'Acute pain', 'priority': 2,
         'relatedTo': 'Bleeding into the right iliopsoas muscle.',
         'evidence': 'Right groin pain 5/10; hip held in flexion; guarding.',
         'goal': 'The client rates the pain at 4/10 or less within 1 hour of analgesia and rests between assessments.',
         'interventions': [
             ['Assess pain every 4 hours and 1 hour after analgesia.', 'Shows whether the plan works; increasing pain can mean the bleed is expanding.'],
             ['Give acetaminophen as scheduled and hydromorphone as needed, as ordered.', 'Controls pain without affecting platelet function.'],
             ['Support the hip in the position of comfort with pillows; do not force extension.', 'Stretching the muscle increases pain and pressure in the bleed.'],
             ['Give factor VIII on time.', 'Stopping the bleed relieves the pressure that causes the pain.'],
         ]},
        {'id': 'cp-bleed', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for bleeding', 'priority': 1,
         'relatedTo': 'Risk factors: severe hemophilia A (factor VIII below 0.01 IU/mL without treatment), active bleeding into the right iliopsoas muscle, missed prophylaxis doses.',
         'evidence': '',
         'goal': 'Through the shift, the client keeps P below 110 beats/min and SBP 100 mm Hg or higher, the hemoglobin stays stable, and the groin pain does not increase.',
         'interventions': [
             ['Give factor VIII on time and draw the levels as ordered.', 'Keeps the factor VIII level high enough for the bleed to clot.'],
             ['Monitor P, BP, groin pain and the hemoglobin; compare with earlier values.', 'A rising pulse, falling BP or hemoglobin, or more pain can mean the bleed is expanding.'],
             ['Keep the client on bed rest with the hip in the position of comfort.', 'Movement and stretching can restart or extend the bleed.'],
             ['No intramuscular injections, aspirin or NSAIDs; hold pressure 5 minutes after venipuncture.', 'Prevents new bleeding and avoids drugs that impair platelet function.'],
             ['Report new numbness, weakness or increasing pain to the provider at once.', 'A larger bleed needs more factor without delay.'],
         ]},
        {'id': 'cp-nv', **at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for peripheral neurovascular dysfunction', 'priority': 1,
         'relatedTo': 'Risk factors: expanding right iliopsoas hematoma compressing the femoral nerve (numbness of the front of the thigh and weaker knee extension at 1100).',
         'evidence': '',
         'goal': 'By the end of the shift, the area of numbness is smaller, knee extension strength is the same or better, and the right foot stays warm with palpable pulses.',
         'interventions': [
             ['Check sensation of the thigh, knee extension strength, pulses, colour and warmth of the right leg every hour for 4 hours, then every 4 hours.', 'Detects worsening nerve compression early.'],
             ['Compare each check with the last one and report spreading numbness or weaker knee extension at once.', 'Worsening compression needs more factor or other treatment quickly.'],
             ['Keep the hip supported in flexion; no stretching into extension.', 'Extension stretches the muscle and increases pressure on the nerve.'],
             ['Protect the numb thigh from heat, cold and pressure.', 'The client cannot feel injury in the numb area.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-pain', **at(2, '0600'), 'by': NIGHT, 'status': 'Partly met', 'text': 'Pain 4/10 after hydromorphone at 0200; slept about 4 hours.', 'next': 'Continue the plan'},
        {'plan': 'cp-bleed', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'P 92 beats/min and BP 124/76 mm Hg at 1830 (P 114 beats/min and BP 108/66 mm Hg at 1100); hemoglobin 112 g/L at 1600, stable since 1115; groin pain 4/10. The ultrasound at 1300 showed a larger hematoma than on Day 1.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '0930'), 'by': 'Pharmacist', 'discipline': 'Pharmacy', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Factor VIII dosing by weight (80 kg) during an iliopsoas bleed.', 'goal': 'Factor VIII levels close to 1.00 IU/mL at first; trough above 0.50 IU/mL.',
         'plan': 'Factor VIII 2000 IU every 8 hours; review the levels around each dose with hematology. No NSAIDs; acetaminophen maximum 4 g a day.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Physiotherapy', 'communication': 'Referral sent',
         'problem': 'Right iliopsoas hematoma with femoral nerve compression; hip held in flexion and weaker knee extension; on bed rest.',
         'goal': 'Regains full hip extension and quadriceps strength, and walks safely, before returning to sport.',
         'plan': 'Physiotherapy assessment once hematology allows; gentle, gradual hip and quadriceps program with no forced stretching; crutches when walking starts.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Prophylaxis and early treatment of bleeds',
         'learners': ['Client', 'Spouse or partner'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Wants to learn'],
         'barriers': 'Frequent work travel; plans to bring factor when travelling.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'Why regular prophylaxis prevents bleeds; how to plan doses around travel; early signs of a muscle or joint bleed (tingling or a “funny feeling”, warmth, swelling, pain, stiffness, holding a limb bent); infuse factor at the first sign and call the hemophilia treatment centre, instead of waiting; signs of an iliopsoas bleed (groin or lower abdominal pain, cannot straighten the hip, numbness of the thigh); no aspirin or ibuprofen; acetaminophen for pain.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “At the first tingle or stiffness I infuse and call the clinic, and I don’t skip prophylaxis when I travel.” The partner named groin pain and not being able to straighten the hip as signs to act on.',
         'followUp': 'Hemophilia treatment centre nurse to review the travel plan and home infusion log before discharge.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 5A-08: D. K., MRN 0061 4473.',
         'situation': '27-year-old with severe hemophilia A, day 2 of a right iliopsoas bleed; the bleed expanded this morning and pressed on the femoral nerve; improving since an extra factor VIII dose.',
         'background': 'Factor VIII 2000 IU every 8 hours; at 1100 new numbness of the front and inner right thigh, weaker knee extension, pain 8/10, P 114 beats/min, BP 108/66 mm Hg, hemoglobin 131 → 114 g/L. STAT factor VIII 2000 IU at 1130; level 1.18 IU/mL after it. Ultrasound at 1300: hematoma larger than on CT. Inhibitor screen not detected. Trough 0.71 IU/mL at 1545; dose given at 1600. Ibuprofen sent home with the partner. Taught prophylaxis and early treatment of bleeds at 1700; physiotherapy referral sent.',
         'assessment': 'At 1830: P 92 beats/min, BP 124/76 mm Hg, RR 16 breaths/min, T 37.4° C, SpO₂ 99% on room air. Pain 4/10. Small patch of numbness above the right knee; knee extension slightly weaker than the left; foot warm with palpable pulses. Hemoglobin 112 g/L at 1600, stable. Voided 400 mL at 1800. Still at risk of further bleeding and nerve compression.',
         'recommendation': 'Factor VIII 2000 IU due at 0000, trough level at 2345; call hematology for a trough below 0.70 IU/mL.\nNeurovascular checks of the right leg every 4 hours (next at 1915); call the provider at once for spreading numbness or weaker knee extension.\nCall the provider for P above 120 beats/min or SBP below 100 mm Hg.\nStrict bed rest, hip supported in flexion; no NSAIDs or intramuscular injections.\nHydromorphone 2 mg PO available from 2130; CBC at 0600.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Start of shift',
         'intro': 'You have the shift report and your first assessment. Use the chart and the bedside findings to answer.',
         'questions': [{'step': 0, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The nurse reviews the chart and assesses the client at 0800. Which findings require follow-up? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Platelet count 238 × 10⁹/L', 'correct': False},
                 {'text': 'Groin pain 6/10, up from 4/10 overnight', 'correct': True},
                 {'text': 'Sensation intact over the right thigh', 'correct': False},
                 {'text': 'Ibuprofen from home in the client’s backpack', 'correct': True},
                 {'text': 'SpO₂ 98% on room air', 'correct': False},
                 {'text': 'Hemoglobin 131 g/L (138 g/L on admission)', 'correct': True},
                 {'text': 'Trough factor VIII level 0.62 IU/mL', 'correct': False},
                 {'text': 'Three missed prophylaxis doses in the past 2 weeks', 'correct': True},
                 {'text': 'Capillary refill under 3 seconds in the right foot', 'correct': False},
             ],
             'explanation': '<b>Findings that require follow-up:</b> pain that is increasing (6/10, up from 4/10) and a falling hemoglobin (138 to 131 g/L) can both mean the iliopsoas bleed is still growing; the nurse reports the trend and watches the pulse, blood pressure and the right leg closely. Ibuprofen at the bedside is a safety risk: NSAIDs impair platelet function and increase bleeding, so the nurse explains why it must not be taken and has it sent home. The missed prophylaxis doses probably let this bleed happen, and they are a teaching need.<br><br><b>Findings that are expected or normal:</b> the platelet count and SpO₂ are normal. Intact sensation and brisk capillary refill in the right leg are reassuring baselines for the neurovascular checks. A trough factor VIII level of 0.62 IU/mL meets the target set by hematology (above 0.50 IU/mL).',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client’s condition has changed. Analyze the findings before you call the provider.',
         'questions': [
             {'step': 1, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client’s findings are most consistent with [[drop0]], as shown by [[drop1]] together with [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a deep vein thrombosis of the right leg', 'correct': False},
                         {'text': 'an opioid adverse effect', 'correct': False},
                         {'text': 'a bleed into the right hip joint', 'correct': False},
                         {'text': 'an expanding iliopsoas bleed compressing the femoral nerve', 'correct': True}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'numbness of the front of the thigh and weaker knee extension', 'correct': True},
                         {'text': 'a warm right foot with palpable pulses', 'correct': False},
                         {'text': 'a respiratory rate of 22 breaths/min', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a temperature of 37.7° C', 'correct': False},
                         {'text': 'a rising pulse, falling blood pressure and more pain', 'correct': True},
                         {'text': 'a normal platelet count', 'correct': False}]},
                 ]},
                 'explanation': 'The femoral nerve runs beside the iliopsoas muscle. When the bleed in the muscle grows, it presses on the nerve: the client feels numbness and tingling over the front and inner thigh, and the quadriceps weaken (the client cannot lift the leg or straighten the knee strongly). The pulse rising from 96 to 114 beats/min, the blood pressure falling from 126/74 to 108/66 mm Hg and pain increasing to 8/10 show that the bleed is still active and blood is being lost into the muscle.<br><br>A <b>deep vein thrombosis</b> causes calf or leg swelling and pain, not numbness in a nerve’s area; it is rare in severe hemophilia. An <b>opioid adverse effect</b> would cause drowsiness or slow breathing, not numbness of one thigh and a faster pulse. A <b>hip joint bleed</b> also holds the hip bent, but it makes rotating the hip painful and does not compress the femoral nerve.<br><br>The warm foot with palpable pulses shows that blood flow to the leg is intact: the problem is the nerve, not the artery.<br><br>Recognizing this pattern is a nursing responsibility: the hourly neurovascular checks (sensation, movement, pulses, colour, warmth and pain) are how the change is found early, and a femoral nerve that stays compressed can leave lasting leg weakness. The nurse reports the change at once rather than treating the pain alone.',
             }},
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'Which action should the nurse take first?',
                 'options': [
                     {'text': 'Give hydromorphone 2 mg PO for the pain and reassess in 1 hour.', 'correct': False},
                     {'text': 'Help the client gently straighten the hip to take pressure off the nerve.', 'correct': False},
                     {'text': 'Apply a warm pack to the right groin.', 'correct': False},
                     {'text': 'Report the findings to the provider at once using SBAR.', 'correct': True},
                 ],
                 'explanation': 'New nerve compression with signs of ongoing blood loss is an emergency: only more factor VIII stops the bleed, and it needs a provider’s order. The nurse keeps the client on bed rest and calls the provider at once with an SBAR report (the call itself takes a few minutes).<br><br>Hydromorphone PO is not due until 1215 (it was given at 0815, and the order is every 4 hours), and pain relief does not treat the cause. Straightening the hip stretches the muscle and increases pressure in the bleed and on the nerve; the hip is kept in the position of comfort. Heat dilates blood vessels and can increase bleeding.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'After the call to the provider',
         'intro': 'The STAT factor VIII dose has arrived. Plan the next hours of care.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Give the STAT factor VIII dose by slow IV push now', 'correctIndex': 0},
                 {'text': 'Check thigh sensation and knee extension strength every hour', 'correctIndex': 0},
                 {'text': 'Give hydromorphone intramuscularly if the saline lock stops working', 'correctIndex': 1},
                 {'text': 'Help the client walk to the bathroom to prevent a blood clot', 'correctIndex': 1},
                 {'text': 'Monitor the pulse and blood pressure for further blood loss', 'correctIndex': 0},
                 {'text': 'Offer ibuprofen if the pain is not controlled', 'correctIndex': 1},
                 {'text': 'Draw the factor VIII level 30 minutes after the dose', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> the STAT dose raises the factor VIII level so the bleed can clot; it is given now, not at the next scheduled time. Hourly checks of thigh sensation and knee extension show whether the nerve compression is getting better or worse. A rising pulse or falling blood pressure shows further blood loss. The level 30 minutes after the dose shows whether the dose reached the target (a poor rise can mean an inhibitor).<br><br><b>Not indicated:</b> intramuscular injections cause muscle bleeds in hemophilia; if the saline lock fails, a new IV is started. Walking stretches the iliopsoas and can extend the bleed; the client stays on strict bed rest. NSAIDs such as ibuprofen impair platelet function and increase bleeding.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with earlier today, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings earlier today. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'P 92 beats/min (114 beats/min at 1100)', 'correctIndex': 0},
                 {'text': 'Numbness only in a small patch above the knee (front and inner thigh at 1100)', 'correctIndex': 0},
                 {'text': 'Hemoglobin 112 g/L at 1600 (114 g/L at 1115)', 'correctIndex': 1},
                 {'text': 'Hematoma 8.6 × 5.2 cm on ultrasound at 1300 (7.2 × 4.1 cm on CT on Day 1)', 'correctIndex': 2},
                 {'text': 'Groin pain 4/10 (8/10 at 1100)', 'correctIndex': 0},
                 {'text': 'Right foot warm with palpable pedal pulses', 'correctIndex': 1},
             ]},
             'explanation': '<b>Improved:</b> the pulse has come down, the area of numbness has shrunk, and the pain is less, so the extra factor VIII has controlled the bleed and the pressure on the femoral nerve is easing.<br><br><b>No change:</b> the hemoglobin of 112 g/L is about the same as at 1115 (a difference of 2 g/L is within the variation of the test), which shows no further large blood loss since the STAT dose. The right foot has been warm with palpable pulses all day.<br><br><b>Worsened:</b> the ultrasound at 1300 showed a larger hematoma than on the CT on Day 1: the bleed grew before the extra dose. A large hematoma takes weeks to be reabsorbed, so the client still needs factor VIII, bed rest and neurovascular checks.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0730'): 'tp1', ('mar', 'm-f8', '0800'): 'tp1', ('mar', 'm-hydro', '0815'): 'tp1',
    ('carePlans', '0845'): 'tp1',
    ('vitals', '1100'): 'tp2', ('assessments', '1100'): 'tp2', ('nursingNotes', '1105'): 'tp2', ('nursingNotes', '1110'): 'tp2',
    ('mar', 'm-f8stat', '1130'): 'tp3', ('mar', 'm-apap', '1200'): 'tp3', ('nursingNotes', '1130'): 'tp3',
    ('vitals', '1400'): 'tp4', ('assessments', '1400'): 'tp4', ('nursingNotes', '1400'): 'tp4', ('carePlans', '1400'): 'tp4',
    ('io', '1800'): 'tp5', ('mar', 'm-apap', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5',
    ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = {('mar', 'm-hydro', '0815')}  # a judgment call (pain 6/10): hidden key, not a task

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'],
                   'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Regular rhythm', 'Peripheral pulses palpable', 'Capillary refill under 3 seconds'],
                   'Gastrointestinal': ['Bowel sounds present'],
                   'Genitourinary': ['Voiding', 'Urine pale yellow'],
                   'Musculoskeletal': ['Limited range of motion', 'On bed rest'],
                   'Integumentary': ['Warm', 'Dry', 'Skin intact'],
                   'Pain': ['Groin pain|Abdominal pain']},
        'avoid': {'Neurological': ['Numbness or tingling', 'Confused'], 'Cardiovascular': ['Tachycardic', 'Capillary refill 3 seconds or more'],
                  'Gastrointestinal': ['Abdomen soft, non-tender'], 'Musculoskeletal': ['Full range of motion', 'Muscle weakness'],
                  'Integumentary': ['Bruising', 'Pale'], 'Pain': ['No pain']}},
    ('assessments', '1100'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time', 'Numbness or tingling'],
                   'Cardiovascular': ['Tachycardic', 'Peripheral pulses palpable'],
                   'Musculoskeletal': ['Muscle weakness', 'Limited range of motion'],
                   'Integumentary': ['Pale'], 'Pain': ['Groin pain']},
        'avoid': {'Neurological': ['Confused', 'Drowsy'], 'Musculoskeletal': ['Full range of motion'], 'Pain': ['No pain', 'Pain relieved by medication']}},
    ('assessments', '1400'): {
        'expect': {'Neurological': ['Alert', 'Numbness or tingling'], 'Cardiovascular': ['Peripheral pulses palpable'],
                   'Musculoskeletal': ['Muscle weakness', 'Limited range of motion'], 'Pain': ['Groin pain']},
        'avoid': {'Neurological': ['Confused', 'Drowsy'], 'Musculoskeletal': ['Full range of motion'], 'Pain': ['No pain']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Risk for bleeding', 'Risk for shock', 'Risk for deficient fluid volume'], 'priority': [1]},
    ('carePlans', '1400'): {'accept': ['Risk for peripheral neurovascular dysfunction', 'Impaired physical mobility'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Physiotherapy']},
    ('teaching', '1700'): {'accept': ['Prophylaxis and early treatment of bleeds', 'Signs of a muscle or joint bleed to report'],
                           'acceptRegex': 'prophylaxis|early (treatment|signs)|bleed',
                           'learners': ['Client', 'Spouse or partner'], 'methods': ['Teach-back', 'Return demonstration']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
