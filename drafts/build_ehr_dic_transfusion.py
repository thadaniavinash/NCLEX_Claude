"""Simulated EHR scenario: acute hemolytic transfusion reaction leading to DIC (blood disorders, DIC scenario 4 of 4).

The day after an elective hip replacement, the client (group O, never transfused) has an Hb of 74 g/L and is dizzy.
The group and screen sample taken at 0630 was labelled away from the bedside and holds blood from the client in the
next bed (group A), so group A red cells are issued, and every check at the bedside matches the paperwork. Fifteen
minutes into the transfusion the client has chills, fever, back pain, chest tightness, a sense of doom, low blood
pressure and red urine. The student stops the transfusion and records the reaction, then follows the hemolysis into
DIC (oozing incision and IV site, falling platelets and fibrinogen) and acute kidney injury risk.

Facts checked against:
- Merck Manual Professional Edition, "Complications of Transfusion" (2025): acute hemolytic transfusion reaction is
  usually from ABO incompatibility, most often a clerical or identification error; fever, chills, dyspnea, chest or
  back (flank) pain, a sense of doom, hypotension, hemoglobinuria, and in severe cases DIC and acute kidney injury;
  stop the transfusion at once, keep the IV open, notify the blood bank, return the bag and tubing; tests: repeat
  ABO typing and crossmatch, DAT, plasma free hemoglobin, haptoglobin, bilirubin, LDH, urinalysis for hemoglobin,
  coagulation tests; treatment: IV fluids to keep urine output about 100 mL/h (furosemide may help), treat shock and
  DIC.
- Merck Manual Professional Edition, "Disseminated Intravascular Coagulation" (2025): hemolytic transfusion reactions
  are a cause; low platelets and fibrinogen, prolonged PT/aPTT, high D-dimer; cryoprecipitate for low fibrinogen with
  bleeding.
- Canadian Blood Services, Clinical Guide to Transfusion, chapters on hemolytic transfusion reactions and on sample
  labelling: label the tube at the bedside in the client’s presence; many hospitals require a second sample to
  confirm the group before group-specific red cells are issued to a client with no historical group ("wrong blood
  in tube" errors cannot be caught by the bedside check).
Values in SI units with the MCC reference ranges used in js/lab-ranges.js (fibrinogen 2.0–4.0 g/L and haptoglobin
0.3–2.0 g/L are not on the MCC page). Written for teaching; flagged for clinician review.
Run: python3 drafts/build_ehr_dic_transfusion.py
"""
from ehr_common import *

ORTHO = 'Orthopedic surgery service'
MED = 'Internal medicine (consult)'

ALL_CHECKS = ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup']

scenario = {
    'id': 'dic-hemolytic-transfusion-reaction',
    'version': 3,
    'title': 'DIC after a hemolytic transfusion reaction',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: disseminated intravascular coagulation',
    'draft': True,
    'authorReview': 'New scenario (blood disorders, DIC 4 of 4: transfusion complication). Please review: the error chain (group and screen drawn at 0630 from the client in the next bed and labelled at the desk; no second group-check sample), the reaction at 0915 and the answer-key transfusion record (signs and the nine actions; resuming or slowing the transfusion costs a point), the telephone orders at 0935 (fluids to keep urine output about 100 mL/h, furosemide 40 mg IV at 1100, hemolysis and DIC tests, enoxaparin on hold, red cells only after a new sample), the laboratory trend (platelets 210 → 92 → 104, fibrinogen 3.6 → 1.3 → 2.0 g/L, LDH 680, haptoglobin below 0.1 g/L, DAT positive, creatinine 72 → 118 → 126), the safety event report and disclosure by the surgeon, the physiotherapy entry, and the four checkpoints. Accuracy review (25 Dec 2026): the dark red urine is charted at 0918, the time of the note; the blood loss during surgery is 1200 mL (it was 650), which fits the fall in hemoglobin from 128 to 74 g/L.',
    'summary': 'The day after a hip replacement, a 58-year-old client receives red cells of the wrong group because of a mislabelled sample; an acute hemolytic reaction leads to DIC.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2 (postoperative day 1), 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 7B-09 on the orthopedic unit with the client’s primary nurse, from 0700 to 1900 on the day after an elective total hip replacement.',
        'The client’s hemoglobin this morning is 74 g/L and the surgeon has ordered a red cell transfusion. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The red cells have been ordered.'},
        {'id': 'tp2', **at(2, '0925'), 'title': 'During the transfusion',
         'brief': 'You and the primary nurse started the red cells at 0900. At 0915, when you return for the 15-minute check, the client says, “Something is wrong.” It is now 0925.'},
        {'id': 'tp3', **at(2, '1100'), 'title': 'After the reaction', 'requires': ['sbar'],
         'brief': 'The surgeon was called at 0920 and gave telephone orders at 0935. The blood bank has called back about the sample. The 1030 results are back. It is now 1100.'},
        {'id': 'tp4', **at(2, '1400'), 'title': 'Reassessment',
         'brief': 'The cryoprecipitate and the correctly matched red cells have been given. The 1330 results are back. You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'L. N.', 'age': 58, 'sex': 'Female', 'mrn': '0072 0164', 'codeStatus': 'Full code',
        'allergies': [], 'isolation': 'None', 'diet': 'Regular',
        'heightCm': 160, 'weightKg': 74, 'room': '7B-09', 'admitted': at(1, '0630'),
        'diagnosis': 'Osteoarthritis of the right hip; total hip arthroplasty (Day 1 0900); postoperative anemia', 'attending': ORTHO,
    },
    'bannerChanges': [],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is sitting up in bed and says, “When I dangled my legs this morning the room spun.” Right hip pain 3/10.',
            'Monitor: P 96 beats/min, regular; BP 118/70 mm Hg lying, 102/64 mm Hg sitting with P 112 beats/min; SpO₂ 97% on room air. Oral temperature 37.0° C. Respirations 18 breaths/min; breath sounds clear.',
            'Alert and oriented. Skin pale, warm and dry; conjunctivae pale. Capillary refill under 3 seconds; pedal pulses palpable; no edema.',
            'Right hip dressing dry and intact; the incision edges are approximated. Abduction pillow in place. Toes warm and pink, moves and feels the right foot.',
            'Voiding clear yellow urine (catheter removed at 0600); 300 mL at 0700. Bowel sounds present; ate half the breakfast.',
            'The 20 G IV in the left forearm has no redness, swelling or pain; it flushes easily; the dressing is dry and intact.',
            'The client has not fallen, uses a walker with one person, and knows to call for help. Turns with help; skin intact.',
            'Enoxaparin 40 mg subcut is due at 0800. The client signed the transfusion consent with the surgeon at 0745.',
        ]},
        {**at(2, '0925'), 'text': [
            'You and the primary nurse checked the unit at the bedside at 0855 against the order, the wristband and the issue label: everything matched (unit group A Rh positive, the client’s group on the label A Rh positive). You started it at 0900 at 120 mL/h through the left forearm IV.',
            'Before the transfusion (0855): T 37.0° C, P 96 beats/min, RR 18 breaths/min, BP 118/70 mm Hg, SpO₂ 97% on room air.',
            'At 0915 the client is shivering and says, “My back hurts, my chest feels tight, and I feel like something terrible is happening.” About 30 mL has run in.',
            'At 0915: T 38.9° C, P 128 beats/min, RR 26 breaths/min, BP 88/50 mm Hg, SpO₂ 92% on room air. Flushed face; skin clammy.',
            'The primary nurse stopped the transfusion at 0916, disconnected the blood set, and hung 0.9% sodium chloride with new tubing; you stayed with the client, raised the head of the bed slightly and applied oxygen at 2 L/min. The client voided 80 mL of dark red urine at 0918.',
            'The label and the client’s identity were checked again at 0918: they match. The bag and blood set were sealed for the blood bank.',
        ]},
        {**at(2, '1100'), 'text': [
            'The client says, “I’m cold and so tired.” Shivering has stopped. Hip pain 4/10.',
            'Monitor: P 114 beats/min, BP 104/62 mm Hg, SpO₂ 95% on 2 L/min. Oral temperature 38.3° C. Respirations 22 breaths/min; breath sounds clear.',
            'Alert and oriented. Skin pale with a yellow tinge; sclerae slightly yellow. Capillary refill 3 seconds; pedal pulses palpable.',
            'The hip dressing has a 6 cm mark of fresh blood that was not there at 0800. Blood oozes around the IV site. Petechiae on both shins.',
            'Urinary catheter inserted at 0945: 60 mL at 1000 and 75 mL at 1100, red-brown (hemoglobin in the urine).',
            'The 1000 mL bolus finished at 1005; 0.9% sodium chloride now at 200 mL/h. Furosemide 40 mg IV is ordered for 1100.',
        ]},
        {**at(2, '1400'), 'text': [
            'The client says, “I feel more like myself.” Hip pain 3/10.',
            'Monitor: P 98 beats/min, BP 116/70 mm Hg, SpO₂ 96% on room air. Oral temperature 37.6° C. Respirations 18 breaths/min; breath sounds clear, no crackles.',
            'Alert and oriented. Pale, slight yellow tinge. Capillary refill under 3 seconds.',
            'The hip dressing mark was outlined at 1100 and has not spread. The IV site no longer oozes. Petechiae unchanged.',
            'Urine 140 mL at 1200, 160 mL at 1300 and 150 mL at 1400, now pink and clearing.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s daughter is visiting. The client asks, “The surgeon told us the blood was the wrong type. Could this happen if I need blood again? What should I watch for?”',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting. Hip pain 2/10.',
            'Monitor: P 90 beats/min, BP 122/72 mm Hg, SpO₂ 97% on room air. Oral temperature 37.3° C. Respirations 16 breaths/min; clear.',
            'Hip dressing mark unchanged. No new bruising or petechiae. Urine amber, 100–120 mL/h; 440 mL in the bag at 1800 (since 1400).',
        ]},
    ],

    'providerNotes': [
        {'id': 'op', **at(1, '1130'), 'type': 'Operative note', 'author': ORTHO, 'sections': [
            ['Procedure', 'Elective right total hip arthroplasty (posterior approach) at 0900 under spinal anesthesia.'],
            ['Blood loss', '1200 mL. Tranexamic acid given. Preoperative Hb 128 g/L.'],
            ['Plan', 'Hip precautions; physiotherapy from Day 2; enoxaparin 40 mg daily from Day 2 at 0800; CBC on Day 2.'],
        ]},
        {'id': 'prog1', **at(2, '0730'), 'type': 'Progress note', 'author': ORTHO, 'sections': [
            ['Subjective', 'Dizzy when dangling at 0600; pain controlled.'],
            ['Objective', 'Hb 74 g/L (128 before surgery), orthostatic drop in BP with dizziness. Platelets 210 × 10⁹/L, INR 1.1, creatinine 72 µmol/L. Group and screen (0630): A Rh positive, antibody screen negative; no historical group.'],
            ['Plan', 'Transfuse 1 unit of red cells over 2 hours; consent obtained. Repeat CBC at 1400. Physiotherapy after the transfusion.'],
        ]},
        {'id': 'react', **at(2, '1000'), 'type': 'Event note', 'author': ORTHO, 'sections': [
            ['Called at 0920', 'Fever, chills, back pain, chest tightness and a sense of doom 15 minutes into the red cell transfusion; BP 88/50 mm Hg, P 128 beats/min; dark red urine.'],
            ['Assessment', 'Acute hemolytic transfusion reaction until proved otherwise.'],
            ['Blood bank at 0955', 'A new sample (0935) groups the client as O Rh positive. The 0630 sample was group A: it was labelled at the desk and came from another client. The unit given was group A. Clerical error confirmed; safety event report filed by the blood bank and the unit.'],
            ['Plan', 'Fluids for urine output about 100 mL/h; furosemide; hemolysis and DIC tests; internal medicine consult. No further red cells except group O, crossmatched on the new sample. Disclosure to the client and family by me today.'],
        ]},
        {'id': 'consult', **at(2, '1130'), 'type': 'Internal medicine consultation', 'author': MED, 'sections': [
            ['Results at 1030', 'Hb 66 g/L, platelets 92 × 10⁹/L, INR 1.6, aPTT 39 s, fibrinogen 1.3 g/L, D-dimer 7800 µg/L. DAT positive (anti-A on the red cells). LDH 680 U/L, haptoglobin below 0.1 g/L, bilirubin 44 µmol/L, potassium 5.3 mmol/L, creatinine 118 µmol/L. Urine dipstick large blood with no red cells on microscopy (hemoglobinuria).'],
            ['Assessment', 'Acute hemolytic transfusion reaction (ABO) with DIC and acute kidney injury risk. Oozing from the hip wound and IV site.'],
            ['Plan', 'Cryoprecipitate 10 units now (fibrinogen 1.3 with bleeding). Group O red cells 1 unit, crossmatched on the 0935 sample, after the cryoprecipitate. Continue 0.9% sodium chloride 200 mL/h, urine output target 100 mL/h. Hold enoxaparin. CBC, INR, aPTT, fibrinogen, potassium and creatinine at 1330 and 2000. Repeat ECG if potassium above 5.5.'],
        ]},
        {'id': 'disclose', **at(2, '1600'), 'type': 'Progress note', 'author': ORTHO, 'sections': [
            ['Disclosure', 'Met with the client and the daughter at 1530 with the nurse manager: explained that the blood given was the wrong type because the earlier sample was taken from another person, what happened since, the treatment, and the review under way. Questions answered.'],
            ['Course', 'Improving: urine clearing, fibrinogen 2.0 g/L and platelets 104 × 10⁹/L at 1330, creatinine 126 µmol/L, potassium 5.0 mmol/L.'],
            ['Plan', 'Continue fluids and hourly urine output overnight. Enoxaparin on hold; pneumatic compression devices. Physiotherapy tomorrow.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '1430'), 'by': EVENING, 'text': 'Arrived on the unit at 1430 after a right total hip replacement. Spinal anesthesia wearing off; moves the toes. Dressing dry. Abduction pillow in place.'},
        {**at(2, '0600'), 'by': NIGHT, 'text': 'Catheter removed at 0600. Dangled at the bedside with help; dizzy, BP 104/62 mm Hg sitting; returned to bed. CBC drawn at 0500.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 58-year-old in 7B-09, day 1 after a right total hip replacement, with an Hb of 74 g/L and dizziness when sitting up. Background: no previous transfusions; group and screen drawn at 0630 by the laboratory assistant; the surgeon will see the client about a transfusion. Assessment: BP 118/70 mm Hg lying; pain 3/10; voided after the catheter came out; dressing dry. Recommendation: red cells likely this morning; enoxaparin due at 0800; up with physiotherapy after the transfusion.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports dizziness on dangling this morning. Lying BP 118/70 mm Hg, P 96 beats/min; sitting BP 102/64 mm Hg, P 112 beats/min. Pale skin and conjunctivae. Hip dressing dry; foot warm with normal movement and sensation. Voiding clear yellow urine. Hb 74 g/L. Consent for transfusion signed. Enoxaparin given at 0800. Fall precautions; the client will call before getting up.'},
        {**at(2, '0918'), 'by': PRIMARY, 'role': 'student', 'text': 'At 0915, 15 minutes into the red cells (about 30 mL given): chills, back pain, chest tightness, a sense of doom; T 38.9° C, P 128 beats/min, BP 88/50 mm Hg, RR 26 breaths/min, SpO₂ 92%. Transfusion stopped at 0916; 0.9% sodium chloride with new tubing; oxygen 2 L/min; label and identity rechecked: they match. Dark red urine 80 mL at 0918. Provider and blood bank to be called.'},
        {**at(2, '0920'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the surgeon', 'text': 'Situation: suspected acute transfusion reaction: 15 minutes into a red cell transfusion the client has chills, T 38.9° C, back pain, chest tightness, P 128 beats/min, BP 88/50 mm Hg and dark red urine. Background: day 1 after a total hip replacement; Hb 74 g/L; group A red cells started at 0900, about 30 mL given; never transfused before. Assessment: RR 26 breaths/min, SpO₂ 92% on room air then 95% on 2 L/min; the transfusion was stopped at 0916 and the IV kept open with 0.9% sodium chloride and new tubing; the label and identity match. I am concerned about an acute hemolytic reaction. Recommendation: please assess the client now; I am asking for orders for fluids, tests and the blood bank investigation. Telephone orders received at 0935, read back and verified.'},
        {**at(2, '0940'), 'by': PRIMARY, 'text': 'Blood bank notified at 0925; bag, blood set and the transfusion form returned at 0940. New group and screen, DAT and hemolysis tests drawn at 0935 and labelled at the bedside. 1000 mL bolus started at 0935.'},
        {**at(2, '1000'), 'by': PRIMARY, 'text': 'Blood bank called at 0955: the client is group O Rh positive; the 0630 sample was group A and came from another client. Surgeon informed. Safety event report completed.'},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'text': 'P 114 beats/min, BP 104/62 mm Hg, T 38.3° C, SpO₂ 95% on 2 L/min. New oozing: 6 cm of fresh blood on the hip dressing (outlined) and around the IV site; petechiae on both shins. Slight jaundice. Urine red-brown, 60 and 75 mL in the last 2 hours by catheter. Furosemide 40 mg IV given at 1100. Results at 1030 reported to the surgeon: platelets 92 × 10⁹/L, fibrinogen 1.3 g/L, INR 1.6, potassium 5.3 mmol/L, creatinine 118 µmol/L.'},
        {**at(2, '1310'), 'by': PRIMARY, 'text': 'Cryoprecipitate 10 units given 1145–1205; group O red cells (crossmatched on the 0935 sample) 1215–1305; no reaction to either.'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Reassessed after the cryoprecipitate and the group O red cells. P 98 beats/min, BP 116/70 mm Hg, RR 18 breaths/min, T 37.6° C, SpO₂ 96% on room air. Alert and oriented. Hip dressing mark unchanged since 1100; IV site no longer oozing. Urine 140, 160 and 150 mL in the last 3 hours, pink and clearing. Results at 1330: Hb 78 g/L, platelets 104 × 10⁹/L, fibrinogen 2.0 g/L, INR 1.3, potassium 5.0 mmol/L, creatinine 126 µmol/L.'},
    ],

    'assessments': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented; dizzy on dangling; moves and feels the right foot.'],
            ['Respiratory', 'RR 18 breaths/min, clear.'],
            ['Cardiovascular', 'P 96 beats/min lying, 112 sitting; capillary refill under 3 seconds; pedal pulses palpable; no edema.'],
            ['Gastrointestinal', 'Bowel sounds present; ate half the breakfast.'],
            ['Genitourinary', 'Voiding clear yellow urine.'],
            ['Musculoskeletal', 'Right hip replacement; abduction pillow; up with a walker and one person.'],
            ['Integumentary', 'Pale, warm, dry; skin intact.'],
            ['Incision or wound', 'Right hip dressing dry and intact; edges approximated.'],
            ['Pain', 'Right hip 3/10.'],
        ]},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Cardiovascular', 'P 114 beats/min; capillary refill 3 seconds; pedal pulses palpable.'],
            ['Genitourinary', 'Urinary catheter; red-brown urine; 75 mL in the last hour.'],
            ['Integumentary', 'Pale with a yellow tinge; oozing at the IV site; petechiae on both shins.'],
            ['Incision or wound', 'Hip dressing with 6 cm of fresh blood, outlined.'],
            ['Pain', 'Right hip 4/10; back pain eased.'],
        ]},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'Clear; no crackles.'],
            ['Cardiovascular', 'P 98 beats/min; capillary refill under 3 seconds.'],
            ['Genitourinary', 'Catheter; 150 mL in the last hour, pink and clearing.'],
            ['Integumentary', 'Pale, slight jaundice; petechiae unchanged; IV site no longer oozing.'],
            ['Incision or wound', 'Dressing mark unchanged since 1100.'],
            ['Pain', 'Right hip 3/10.'],
        ]},
    ],

    'admissionHistory': {**at(1, '0630'), 'by': 'Surgical day care nurse', 'sections': [
        ['Reason for admission (client’s words)', '“I’m here for my new hip.”'],
        ['History', 'Osteoarthritis of the right hip; hypertension (amlodipine). Never had a blood transfusion. No pregnancies with complications.'],
        ['Support', 'Lives with a daughter, who is the emergency contact.'],
    ]},

    'vitals': [
        {**at(1, '1430'), 'by': EVENING, 't': 36.6, 'p': 84, 'rr': 16, 'sbp': 126, 'dbp': 74, 'spo2': 97, 'pain': 3},
        {**at(2, '0400'), 'by': NIGHT, 't': 37.0, 'p': 92, 'rr': 16, 'sbp': 120, 'dbp': 70, 'spo2': 97, 'pain': 3},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 37.0, 'p': 96, 'rr': 18, 'sbp': 118, 'dbp': 70, 'spo2': 97, 'pain': 3},
        {**at(2, '0855'), 'by': PRIMARY, 't': 37.0, 'p': 96, 'rr': 18, 'sbp': 118, 'dbp': 70, 'spo2': 97},
        {**at(2, '0915'), 'by': PRIMARY, 'role': 'student', 't': 38.9, 'p': 128, 'rr': 26, 'sbp': 88, 'dbp': 50, 'spo2': 92},
        {**at(2, '1000'), 'by': PRIMARY, 't': 38.6, 'p': 118, 'rr': 22, 'sbp': 98, 'dbp': 58, 'spo2': 95, 'o2': 'NC 2 L/min'},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 't': 38.3, 'p': 114, 'rr': 22, 'sbp': 104, 'dbp': 62, 'spo2': 95, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 't': 37.6, 'p': 98, 'rr': 18, 'sbp': 116, 'dbp': 70, 'spo2': 96, 'pain': 3},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.3, 'p': 90, 'rr': 16, 'sbp': 122, 'dbp': 72, 'spo2': 97, 'pain': 2},
    ],

    'orders': [
        {'id': 'o1', **at(1, '1130'), 'type': 'Admission', 'text': 'Admit to the orthopedic unit, Orthopedic surgery service. Condition: stable.'},
        {'id': 'o2', **at(1, '1130'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '1130'), 'type': 'Nursing', 'text': 'Vital signs and neurovascular checks of the right leg every 4 hours. Posterior hip precautions; abduction pillow. Up with a walker and one person.'},
        {'id': 'o4', **at(1, '1130'), 'type': 'Diet', 'text': 'Regular diet.'},
        {'id': 'o5', **at(1, '1130'), 'type': 'IV', 'text': 'Saline lock; flush every 8 hours.', 'changes': [{**at(2, '0935'), 'status': 'Changed', 'note': 'See the 0935 orders'}]},
        {'id': 'o6', **at(1, '1130'), 'type': 'Medication', 'text': 'Enoxaparin 40 mg subcut daily at 0800 from Day 2.', 'changes': [{**at(2, '0935'), 'status': 'On hold', 'note': 'Hemolytic reaction; DIC screen'}]},
        {'id': 'o7', **at(1, '1130'), 'type': 'Medication', 'text': 'Acetaminophen 1 g PO every 6 hours (0000, 0600, 1200, 1800).'},
        {'id': 'o8', **at(1, '1130'), 'type': 'Medication', 'text': 'Hydromorphone 1–2 mg PO every 4 hours as needed for pain.'},
        {'id': 'o9', **at(1, '1130'), 'type': 'Medication', 'text': 'Amlodipine 5 mg PO daily at 0900.', 'changes': [{**at(2, '0935'), 'status': 'On hold', 'note': 'Hypotension'}]},
        {'id': 'o10', **at(1, '1130'), 'type': 'Laboratory', 'text': 'CBC, INR, creatinine and electrolytes on Day 2 at 0500.', 'changes': [{**at(2, '0600'), 'status': 'Resulted'}]},
        {'id': 'o11', **at(2, '0600'), 'type': 'Laboratory', 'by': 'Night resident', 'text': 'Group and screen now.', 'changes': [{**at(2, '0720'), 'status': 'Resulted'}]},
        {'id': 'o12', **at(2, '0740'), 'type': 'Blood product', 'text': 'Red cells 1 unit IV over 2 hours. Consent obtained.', 'changes': [{**at(2, '0916'), 'status': 'Discontinued', 'note': 'Stopped: suspected transfusion reaction'}]},
        {'id': 'o13', **at(2, '0935'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Do not restart the red cells. Return the bag, blood set and form to the blood bank. Insert a urinary catheter; urine output every hour; notify for urine below 100 mL/h. Vital signs every 15 minutes for 1 hour, then every hour.'},
        {'id': 'o14', **at(2, '0935'), 'type': 'IV', 'mode': 'Telephone order, read back and verified', 'text': '0.9% sodium chloride 1000 mL IV bolus over 30 minutes, then 200 mL/h.', 'changes': [{**at(2, '1500'), 'status': 'Changed', 'note': '150 mL/h'}]},
        {'id': 'o15', **at(2, '0935'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'New group and screen, direct antiglobulin test, CBC, INR, aPTT, fibrinogen, D-dimer, LDH, haptoglobin, bilirubin, potassium, creatinine, urinalysis for hemoglobin; label at the bedside.', 'changes': [{**at(2, '1045'), 'status': 'Resulted'}]},
        {'id': 'o16', **at(2, '0935'), 'type': 'Respiratory', 'mode': 'Telephone order, read back and verified', 'text': 'Oxygen 1–4 L/min to keep SpO₂ 92% or higher.'},
        {'id': 'o17', **at(2, '0935'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Furosemide 40 mg IV once at 1100 if SBP is 100 mm Hg or higher.'},
        {'id': 'o18', **at(2, '0935'), 'type': 'Consult', 'mode': 'Telephone order, read back and verified', 'text': 'Internal medicine consultation today.'},
        {'id': 'o19', **at(2, '1130'), 'type': 'Blood product', 'by': MED, 'text': 'Cryoprecipitate 10 units IV now. Then group O red cells 1 unit IV over 1 hour, crossmatched on the 0935 sample.', 'changes': [{**at(2, '1305'), 'status': 'Completed'}]},
        {'id': 'o20', **at(2, '1130'), 'type': 'Laboratory', 'by': MED, 'text': 'CBC, INR, aPTT, fibrinogen, potassium and creatinine at 1330 and 2000.', 'changes': [{**at(2, '1345'), 'status': 'Resulted'}]},
    ],

    'mar': [
        {'id': 'm-enox', 'order': 'o6', 'name': 'Enoxaparin', 'dose': '40 mg', 'route': 'Subcut', 'kind': 'scheduled', 'times': ['0800'], 'site': 'subcut', 'showLab': 'Platelet count',
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Left abdomen', 'for': '0800'}]},
        {'id': 'm-apap', 'order': 'o7', 'name': 'Acetaminophen', 'dose': '1 g', 'route': 'PO', 'kind': 'scheduled', 'times': ['0000', '0600', '1200', '1800'],
         'admin': [{**at(2, '0000'), 'by': NIGHT, 'status': 'Given', 'for': '0000'}, {**at(2, '0600'), 'by': NIGHT, 'status': 'Given', 'for': '0600'},
                   {**at(2, '1200'), 'by': PRIMARY, 'status': 'Given', 'for': '1200'}, {**at(2, '1800'), 'by': PRIMARY, 'status': 'Given', 'for': '1800'}]},
        {'id': 'm-amlo', 'order': 'o9', 'name': 'Amlodipine', 'dose': '5 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0900'], 'assess': ['bp'],
         'admin': [{**at(2, '0900'), 'by': PRIMARY, 'status': 'Held', 'note': 'Lying BP 118/70 mm Hg, sitting 102/64 mm Hg with dizziness; surgeon aware', 'for': '0900'}]},
        {'id': 'm-hydro', 'order': 'o8', 'name': 'Hydromorphone', 'dose': '1–2 mg', 'route': 'PO', 'kind': 'prn', 'everyHours': 4,
         'assess': ['pain'], 'prnReasons': ['Pain'],
         'admin': [{**at(2, '0400'), 'by': NIGHT, 'status': 'Given', 'note': '1 mg; pain 5/10'}, {**at(2, '1430'), 'by': PRIMARY, 'status': 'Given', 'note': '1 mg before repositioning'}]},
        {'id': 'm-ns', 'order': 'o14', 'name': '0.9% sodium chloride', 'dose': '1000 mL bolus, then 200 mL/h', 'route': 'IV', 'kind': 'continuous',
         'rates': [{**at(2, '0935'), 'rate': 2000}, {**at(2, '1005'), 'rate': 200}, {**at(2, '1500'), 'rate': 150}],
         'admin': [{**at(2, '0935'), 'by': PRIMARY, 'status': 'Started', 'note': 'Bolus 1000 mL over 30 minutes'},
                   {**at(2, '1005'), 'by': PRIMARY, 'status': 'Rate changed', 'note': '200 mL/h'},
                   {**at(2, '1500'), 'by': PRIMARY, 'status': 'Rate changed', 'note': '150 mL/h'}]},
        {'id': 'm-furo', 'order': 'o17', 'name': 'Furosemide', 'dose': '40 mg', 'route': 'IV', 'kind': 'once', 'assess': ['bp'],
         'admin': [{**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'BP 104/62 mm Hg', 'for': '1100'}]},
    ],

    'sbarResponse': {'provider': ORTHO, 'says': 'Do not restart that blood. Send the bag, the tubing and the form back to the blood bank and call them. Give 1000 mL of 0.9% sodium chloride over 30 minutes, then 200 mL an hour; put in a catheter and measure the urine every hour, and call me if it is under 100 mL an hour. Oxygen to keep the saturation at 92% or more. Draw a new group and screen, a DAT, CBC, INR, aPTT, fibrinogen, D-dimer, LDH, haptoglobin, bilirubin, potassium and creatinine, and a urinalysis, and label them at the bedside. Vital signs every 15 minutes for an hour, then hourly. Hold the enoxaparin and the amlodipine. Give furosemide 40 mg IV at 1100 if the systolic is 100 or more. I am asking internal medicine to see the client, and I am coming to the unit now.',
                     'orders': ['o13', 'o14', 'o15', 'o16', 'o17', 'o18']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Female: 115–155 g/L', 'results': [{**at(1, '0630'), 'value': '128'}, {**at(2, '0500'), 'value': '74', 'flag': 'L'}, {**at(2, '1030'), 'value': '66', 'flag': 'L'}, {**at(2, '1330'), 'value': '78', 'flag': 'L'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '0630'), 'value': '245'}, {**at(2, '0500'), 'value': '210'}, {**at(2, '1030'), 'value': '92', 'flag': 'L'}, {**at(2, '1330'), 'value': '104', 'flag': 'L'}]},
        {'name': 'INR', 'range': '0.9–1.2', 'results': [{**at(2, '0500'), 'value': '1.1'}, {**at(2, '1030'), 'value': '1.6', 'flag': 'H'}, {**at(2, '1330'), 'value': '1.3', 'flag': 'H'}]},
        {'name': 'aPTT', 'range': '22–30 s', 'results': [{**at(2, '1030'), 'value': '39', 'flag': 'H'}, {**at(2, '1330'), 'value': '32', 'flag': 'H'}]},
        {'name': 'Fibrinogen', 'range': '2.0–4.0 g/L', 'results': [{**at(1, '0630'), 'value': '3.6'}, {**at(2, '1030'), 'value': '1.3', 'flag': 'L'}, {**at(2, '1330'), 'value': '2.0'}]},
        {'name': 'D-dimer', 'range': '< 600 µg/L', 'results': [{**at(2, '1030'), 'value': '7800', 'flag': 'H'}]},
        {'name': 'Group and screen', 'range': '', 'results': [{**at(2, '0630'), 'value': 'A Rh positive; antibody screen negative'}, {**at(2, '0935'), 'value': 'O Rh positive; anti-A and anti-B present. Does not match the 0630 sample (A Rh positive): wrong blood in tube', 'flag': 'Critical'}]},
        {'name': 'Direct antiglobulin test (DAT)', 'range': 'Negative', 'results': [{**at(2, '0935'), 'value': 'Positive (IgG and complement)', 'flag': 'H'}]},
        {'name': 'LDH', 'range': '100–205 U/L', 'results': [{**at(2, '1030'), 'value': '680', 'flag': 'H'}]},
        {'name': 'Haptoglobin', 'range': '0.3–2.0 g/L', 'results': [{**at(2, '1030'), 'value': '< 0.1', 'flag': 'L'}]},
        {'name': 'Bilirubin, total', 'range': '3–17 µmol/L', 'results': [{**at(2, '1030'), 'value': '44', 'flag': 'H'}]},
        {'name': 'Potassium', 'range': '3.5–5.1 mmol/L', 'results': [{**at(2, '0500'), 'value': '4.1'}, {**at(2, '1030'), 'value': '5.3', 'flag': 'H'}, {**at(2, '1330'), 'value': '5.0'}]},
        {'name': 'Creatinine', 'range': 'Female: 22–75 µmol/L', 'results': [{**at(2, '0500'), 'value': '72'}, {**at(2, '1030'), 'value': '118', 'flag': 'H'}, {**at(2, '1330'), 'value': '126', 'flag': 'H'}]},
        {'name': 'Urinalysis', 'range': 'Blood negative', 'results': [{**at(2, '1030'), 'value': 'Blood large; 0–2 red cells per high-power field (hemoglobinuria)', 'flag': 'H'}]},
    ],
    'imaging': [],
    'micro': [],
    'infusions': [
        {'name': 'IV 0.9% sodium chloride', 'rates': [{**at(2, '0935'), 'rate': 2000}, {**at(2, '1005'), 'rate': 200}, {**at(2, '1500'), 'rate': 150}]},
    ],
    'io': [
        {**at(2, '0700'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 300, 'note': 'Voided, clear yellow'},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 240, 'note': 'Breakfast fluids'},
        {**at(2, '0918'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 80, 'note': 'Dark red'},
        {**at(2, '1000'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 60, 'note': 'Catheter; red-brown'},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 75, 'note': 'Catheter; red-brown'},
        {**at(2, '1305'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 450, 'note': 'Cryoprecipitate 150 mL; red cells 300 mL'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 450, 'note': 'Catheter; since 1100, pink and clearing'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 440, 'note': 'Catheter; since 1400, amber'},
    ],
    'glucose': [],
    'weights': [{**at(1, '0630'), 'by': 'Surgical day care nurse', 'kg': 74.0, 'note': 'Before surgery'}],
    'lines': [
        {'name': 'Peripheral IV, 20 G, left forearm', 'inserted': at(1, '0700'), 'insertedBy': 'Surgical day care nurse', 'checks': [
            {**at(2, '0000'), 'by': NIGHT, 'text': 'No redness or swelling; flushed.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'},
            {**at(2, '1400'), 'by': PRIMARY, 'text': 'Oozing stopped; dressing changed; no redness or swelling.'}]},
    ],
    'respiratory': [
        {**at(2, '0917'), 'by': PRIMARY, 'text': 'Oxygen 2 L/min by nasal cannula started; SpO₂ 92% → 95%.'},
        {**at(2, '1330'), 'by': PRIMARY, 'text': 'Oxygen stopped; SpO₂ 96% on room air.'},
    ],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'Crutches, cane or walker', 15],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Impaired', 20], ['Mental status', 'Knows own limits', 0]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Rarely moist', 4], ['Activity', 'Chairfast', 2],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Adequate', 3], ['Friction and shear', 'Potential problem', 2]]),
    ],

    'transfusions': [
        {**at(2, '0925'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0422 26 418831 (A Rh positive)',
         'checks': ALL_CHECKS, 'start': '0900',
         'pre': {'t': 37.0, 'p': 96, 'rr': 18, 'sbp': 118, 'dbp': 70, 'spo2': 97}, 'at15': {'t': 38.9, 'p': 128, 'rr': 26, 'sbp': 88, 'dbp': 50, 'spo2': 92},
         'rate': '120 mL/h', 'volume': 30, 'reaction': 'Suspected reaction',
         'signs': ['Fever or chills', 'Flushing', 'Shortness of breath', 'Hypotension', 'Tachycardia', 'Back or flank pain', 'Chest tightness', 'Dark or red urine', 'Anxiety or sense of doom'],
         'actions': ['Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Stayed with the client', 'Checked the vital signs', 'Notified the provider', 'Notified the blood bank', 'Rechecked the label and the client’s identity', 'Sent blood and urine samples', 'Returned the bag and tubing to the blood bank', 'Raised the head of the bed', 'Gave oxygen'],
         'comment': 'Stopped at 0916 after about 30 mL. Label and identity match. Dark red urine 80 mL at 0918.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match'],
                     'signs': ['Fever or chills', 'Hypotension', 'Tachycardia', 'Back or flank pain', 'Chest tightness', 'Dark or red urine', 'Anxiety or sense of doom'],
                     'avoidSigns': ['Hives or itching', 'Hypertension'],
                     'actions': ['Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Stayed with the client', 'Notified the provider', 'Notified the blood bank', 'Rechecked the label and the client’s identity', 'Returned the bag and tubing to the blood bank'],
                     'avoidActions': ['Resumed the transfusion as ordered', 'Slowed the rate as ordered']}},
        {**at(2, '1205'), 'by': PRIMARY, 'product': 'Cryoprecipitate', 'unitNo': '10-unit pool C0422 26 418870',
         'checks': ALL_CHECKS[:7], 'start': '1145',
         'pre': {'t': 38.0, 'p': 108, 'rr': 20, 'sbp': 108, 'dbp': 64, 'spo2': 96}, 'at15': {'t': 38.0, 'p': 106, 'rr': 20, 'sbp': 110, 'dbp': 66, 'spo2': 96},
         'rate': 'Over 20 minutes', 'volume': 150, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1205.'},
        {**at(2, '1305'), 'by': PRIMARY, 'product': 'Packed red blood cells', 'unitNo': 'C0422 26 418902 (O Rh positive, crossmatched on the 0935 sample)',
         'checks': ALL_CHECKS, 'start': '1215',
         'pre': {'t': 37.9, 'p': 104, 'rr': 18, 'sbp': 112, 'dbp': 68, 'spo2': 96}, 'at15': {'t': 37.9, 'p': 102, 'rr': 18, 'sbp': 112, 'dbp': 68, 'spo2': 96},
         'rate': 'Over 50 minutes', 'volume': 300, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'The primary nurse and the charge nurse checked the unit; the student watched the client for the first 15 minutes. Completed at 1305.'},
    ],

    'carePlanProblems': [
        'Risk for falls', 'Activity intolerance', 'Risk for bleeding', 'Risk for shock', 'Deficient fluid volume', 'Hyperthermia',
        'Acute pain', 'Anxiety', 'Impaired physical mobility', 'Deficient knowledge',
    ],
    'teachingTopics': [
        'Signs of a transfusion reaction to report', 'Telling future care providers about this reaction', 'Bleeding precautions',
        'Signs of bleeding to report', 'Hip precautions', 'Getting up safely with anemia',
    ],
    'carePlans': [
        {'id': 'cp-pain', **at(1, '1500'), 'by': EVENING, 'problem': 'Acute pain', 'priority': 2,
         'relatedTo': 'Hip replacement.', 'evidence': 'Right hip pain 3–5/10.',
         'goal': 'The client rates the pain at 3/10 or less and takes part in physiotherapy.',
         'interventions': [['Give acetaminophen on schedule and hydromorphone as needed.', 'Multimodal pain relief.'],
                           ['Ice to the hip 20 minutes every 2 hours.', 'Reduces swelling and pain.']]},
        {'id': 'cp-falls', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for falls', 'priority': 1,
         'relatedTo': 'Risk factors: Hb 74 g/L with orthostatic hypotension and dizziness, hip replacement, walker, opioid analgesia (Morse 70).',
         'evidence': '',
         'goal': 'Through the shift, the client calls for help before getting up and does not fall.',
         'interventions': [
             ['Bed in the low position, call bell and walker within reach, bed alarm on.', 'Reduces the chance and the harm of a fall.'],
             ['Dangle for 1–2 minutes and check the BP and dizziness before standing.', 'Detects orthostatic hypotension before the client stands.'],
             ['Give the red cells as ordered and watch for a reaction.', 'Raises the oxygen-carrying capacity; reactions are most likely early.'],
             ['Get up only with one person and the walker.', 'Support during the first walks after a hip replacement.'],
         ]},
        {'id': 'cp-bleed', **at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for bleeding', 'priority': 1,
         'relatedTo': 'Risk factors: DIC after an acute hemolytic transfusion reaction (platelets 92 × 10⁹/L, fibrinogen 1.3 g/L, INR 1.6 at 1030), fresh surgical wound.',
         'evidence': '',
         'goal': 'Through the shift, the hip dressing mark does not spread, no new bleeding sites appear, and the urine output stays at 100 mL/h or more and clears.',
         'interventions': [
             ['Check the dressing (outlined), IV site, skin, urine and level of consciousness every hour.', 'Detects new bleeding early.'],
             ['Keep the enoxaparin on hold; pneumatic compression devices on.', 'Anticoagulation would add to the bleeding.'],
             ['Measure the urine output every hour; report below 100 mL/h.', 'Free hemoglobin can damage the kidneys; a high urine flow protects them.'],
             ['Give the cryoprecipitate and the group O red cells with the full bedside check and close monitoring.', 'Restores fibrinogen and oxygen-carrying capacity safely.'],
             ['Follow the platelets, fibrinogen, INR, potassium and creatinine and report the results.', 'Shows whether DIC and kidney injury are resolving; hemolysis releases potassium.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-bleed', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Met',
         'text': 'Dressing mark unchanged since 1100; IV site no longer oozing; no new bruising or petechiae. Urine 100–150 mL/h, now amber. Fibrinogen 2.0 g/L and platelets 104 × 10⁹/L at 1330.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1015'), 'by': 'Charge nurse', 'discipline': 'Nursing', 'communication': 'Discussed by telephone',
         'problem': 'Wrong blood in tube: the 0630 sample was labelled away from the bedside.', 'goal': 'No further sample errors on the unit.',
         'plan': 'Safety event report completed; the nurse manager and the blood bank review the event; the client next door had a new sample drawn and labelled at the bedside.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Physiotherapy', 'communication': 'Discussed by telephone',
         'problem': 'Physiotherapy postponed today after the transfusion reaction; Hb 78 g/L.', 'goal': 'Walks 20 m with a walker tomorrow, following hip precautions.',
         'plan': 'Physiotherapist to see the client tomorrow morning; check orthostatic BP before walking; nursing to dangle the client this evening.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Signs of a transfusion reaction to report',
         'learners': ['Client', 'Other family member'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Anxious'],
         'barriers': 'Upset about the error; acknowledged the feelings and kept the focus on what the client can do.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'Signs of a reaction during or after a transfusion: chills, fever, back pain, chest tightness, trouble breathing, hives, dark urine, feeling that something is wrong; ask the nurse to check the wristband and the blood with a second nurse; the client is group O and the reaction is recorded in the chart and with the blood bank; tell every future care team about it. Report dark urine, yellow eyes, bleeding or less urine after discharge.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “If I get chills, back pain or feel strange during a transfusion, I say so right away, and I tell anyone giving me blood that I had a reaction.” The daughter named dark urine and yellow eyes.',
         'followUp': 'Give the blood bank’s reaction card before discharge.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 7B-09: L. N., MRN 0072 0164.',
         'situation': '58-year-old, day 1 after a right total hip replacement, who had an acute hemolytic transfusion reaction at 0915 (group A red cells given to a group O client) followed by DIC; improving.',
         'background': 'Hb 74 g/L this morning. The 0630 group and screen came from another client. About 30 mL given; transfusion stopped at 0916. At 1030: platelets 92 × 10⁹/L, fibrinogen 1.3 g/L, INR 1.6, DAT positive, LDH 680, haptoglobin below 0.1, potassium 5.3, creatinine 118. Oozing from the hip wound and IV site. Given fluids, furosemide 40 mg IV at 1100, cryoprecipitate 10 units and 1 unit of group O red cells (no reaction). Surgeon disclosed the error to the client and the daughter; safety event report filed. Enoxaparin and amlodipine on hold.',
         'assessment': 'At 1830: T 37.3° C, P 90 beats/min, BP 122/72 mm Hg, RR 16 breaths/min, SpO₂ 97% on room air. Alert. Hip dressing mark unchanged since 1100; no new bleeding. Urine 100–120 mL/h, amber. At 1330: Hb 78 g/L, platelets 104 × 10⁹/L, fibrinogen 2.0 g/L, INR 1.3, potassium 5.0, creatinine 126 µmol/L.',
         'recommendation': 'Urine output every hour: call for below 100 mL/h. 0.9% sodium chloride at 150 mL/h.\nCBC, INR, aPTT, fibrinogen, potassium and creatinine at 2000; report potassium above 5.5 or a falling urine output.\nAny further blood: group O, crossmatched on the 0935 sample, labelled at the bedside.\nBleeding checks each hour; enoxaparin on hold, compression devices on. Hip precautions; dangle before standing.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Before the transfusion',
         'intro': 'The surgeon has ordered red cells. Prepare to give them safely.',
         'questions': [{'step': 3, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The nurse prepares to give the red cells. Which actions should the nurse take? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Take and record the vital signs just before starting', 'correct': True},
                 {'text': 'Check the unit, the order and the client’s wristband with a second nurse at the bedside', 'correct': True},
                 {'text': 'Prime the blood set with 5% dextrose in water', 'correct': False},
                 {'text': 'Stay with the client or check on the client often during the first 15 minutes', 'correct': True},
                 {'text': 'Warm the unit in a basin of hot water to prevent chills', 'correct': False},
                 {'text': 'Ask the client to state their full name and date of birth', 'correct': True},
                 {'text': 'Give the enoxaparin through the blood set', 'correct': False},
             ],
             'explanation': '<b>Correct:</b> baseline vital signs make a reaction recognizable; the two-person check at the bedside (order, unit label, issue form, wristband, the client stating name and date of birth) prevents giving a unit to the wrong person. Most severe reactions start within the first 15 minutes, so the nurse watches the client closely then.<br><br><b>Incorrect:</b> only 0.9% sodium chloride is used with red cells; dextrose makes the cells clump and burst (hemolysis). Blood is warmed only in an approved blood warmer; hot water can damage the cells. Nothing is given through the blood set; enoxaparin is a subcutaneous injection.<br><br><b>Note:</b> the bedside check confirms that the unit was issued for this client. It cannot detect a sample that was taken from someone else and labelled with this client’s name; that is prevented by labelling every tube at the bedside, and by the second group-check sample that many hospitals require when there is no historical group.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'During the transfusion',
         'intro': 'The client has symptoms 15 minutes into the transfusion.',
         'questions': [
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'At 0915 the nurse finds the client shivering with back pain, chest tightness, T 38.9° C and BP 88/50 mm Hg. Which action should the nurse take first?',
                 'options': [
                     {'text': 'Slow the transfusion to half the rate and recheck in 15 minutes.', 'correct': False},
                     {'text': 'Give acetaminophen for the fever.', 'correct': False},
                     {'text': 'Call the blood bank to ask whether the unit was checked.', 'correct': False},
                     {'text': 'Stop the transfusion.', 'correct': True},
                 ],
                 'explanation': 'The first action in any suspected transfusion reaction is to stop the transfusion, so no more of the unit enters the client: the severity of a hemolytic reaction depends on how much incompatible blood is given. The nurse then keeps the IV open with 0.9% sodium chloride and new tubing, stays with the client, checks the label and identity, and notifies the provider and the blood bank.<br><br>Slowing the rate still gives more of the unit. Acetaminophen treats a symptom, not the reaction. Calling the blood bank is needed, but after the transfusion has been stopped.',
             }},
             {'step': 1, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client’s findings are most consistent with [[drop0]], because of [[drop1]] together with [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a febrile non-hemolytic reaction', 'correct': False},
                         {'text': 'an allergic reaction', 'correct': False},
                         {'text': 'an acute hemolytic reaction', 'correct': True},
                         {'text': 'transfusion-associated circulatory overload', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'back pain, a sense of doom and dark red urine', 'correct': True},
                         {'text': 'the rate of 120 mL/h', 'correct': False},
                         {'text': 'the low hemoglobin before the transfusion', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'hives and itching', 'correct': False},
                         {'text': 'crackles and a high blood pressure', 'correct': False},
                         {'text': 'fever with low blood pressure within minutes of the start', 'correct': True}]},
                 ]},
                 'explanation': 'In an acute hemolytic reaction the client’s antibodies destroy the transfused red cells inside the vessels: fever, chills, back or flank pain, chest tightness, a sense of doom, low blood pressure and hemoglobin in the urine (dark red urine), usually within minutes and after only a small volume. It is most often caused by an identification error.<br><br>A <b>febrile non-hemolytic</b> reaction causes fever and chills without low blood pressure, back pain or red urine. An <b>allergic</b> reaction causes hives and itching. <b>Circulatory overload</b> causes shortness of breath, crackles and a high blood pressure, usually later and with larger volumes.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'After the reaction',
         'intro': 'The hemolysis has led to DIC. Plan the next hours of care.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Measure the urine output every hour and report below 100 mL/h', 'correctIndex': 0},
                 {'text': 'Give the enoxaparin due tomorrow at 0800 as scheduled', 'correctIndex': 1},
                 {'text': 'Outline the blood on the hip dressing and check it every hour', 'correctIndex': 0},
                 {'text': 'Follow the potassium results', 'correctIndex': 0},
                 {'text': 'Restrict IV fluids to prevent overload', 'correctIndex': 1},
                 {'text': 'Use the group A unit returned from the blood bank if more red cells are needed', 'correctIndex': 1},
             ]},
             'explanation': '<b>Indicated:</b> free hemoglobin from the destroyed cells can injure the kidneys, so fluids keep the urine flowing at about 100 mL/h and the output is measured every hour. Outlining the dressing shows whether the wound oozing from DIC is spreading. Red cells release potassium when they burst, and kidney injury keeps it in the body, so the potassium is followed.<br><br><b>Not indicated:</b> enoxaparin is on hold while the client has DIC with bleeding. Fluids are given freely here to protect the kidneys (the lungs are checked). A returned unit is never reused; any further red cells must be group O, crossmatched on the new sample labelled at the bedside.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with the findings at 1100, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings at 1100. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'Urine amber, 100–120 mL/h (red-brown, 75 mL/h at 1100)', 'correctIndex': 0},
                 {'text': 'Fibrinogen 2.0 g/L (1.3 g/L at 1030)', 'correctIndex': 0},
                 {'text': 'Creatinine 126 µmol/L (118 µmol/L at 1030)', 'correctIndex': 2},
                 {'text': 'Hip dressing mark outlined at 1100, not spread', 'correctIndex': 1},
                 {'text': 'BP 122/72 mm Hg, P 90 beats/min (104/62 mm Hg, 114 beats/min at 1100)', 'correctIndex': 0},
                 {'text': 'Temperature 37.3° C (38.3° C at 1100)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> with the transfusion stopped early and fluids given, the hemolysis is settling: the urine is clearing, the fever is gone, and the blood pressure and pulse are back to baseline. Cryoprecipitate raised the fibrinogen.<br><br><b>No change:</b> the outlined dressing mark has not spread, which is the goal: the wound is no longer oozing.<br><br><b>Worsened:</b> the creatinine is still rising, a sign of kidney injury from the free hemoglobin and the period of low blood pressure. The urine output and potassium are watched every hour overnight.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0800'): 'tp1', ('mar', 'm-enox', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '0915'): 'tp2', ('io', '0918'): 'tp2', ('nursingNotes', '0918'): 'tp2', ('nursingNotes', '0920'): 'tp2', ('transfusions', '0925'): 'tp2',
    ('vitals', '1100'): 'tp3', ('assessments', '1100'): 'tp3', ('nursingNotes', '1100'): 'tp3', ('io', '1100'): 'tp3', ('mar', 'm-furo', '1100'): 'tp3',
    ('vitals', '1400'): 'tp4', ('assessments', '1400'): 'tp4', ('nursingNotes', '1400'): 'tp4', ('io', '1400'): 'tp4', ('carePlans', '1400'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time', 'Dizziness'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Capillary refill under 3 seconds', 'Peripheral pulses palpable', 'No edema'], 'Gastrointestinal': ['Bowel sounds present'],
                   'Genitourinary': ['Voiding', 'Urine pale yellow'], 'Musculoskeletal': ['Limited range of motion'],
                   'Integumentary': ['Pale', 'Warm', 'Skin intact'], 'Incision or wound': ['Dressing dry and intact', 'Incision edges approximated'], 'Pain': ['Joint pain|Bone or limb pain']},
        'avoid': {'Integumentary': ['Petechiae', 'Bruising', 'Jaundice'], 'Incision or wound': ['Incision oozing', 'Dressing saturated'], 'Genitourinary': ['Blood in urine']}},
    ('assessments', '1100'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Cardiovascular': ['Tachycardic'],
                   'Genitourinary': ['Urinary catheter', 'Blood in urine'], 'Integumentary': ['Pale', 'Jaundice', 'Oozing at puncture sites', 'Petechiae'],
                   'Incision or wound': ['Incision oozing']},
        'avoid': {'Neurological': ['Confused'], 'Incision or wound': ['Dressing dry and intact'], 'Genitourinary': ['Urine pale yellow']}},
    ('assessments', '1400'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Breath sounds clear'], 'Cardiovascular': ['Capillary refill under 3 seconds'],
                   'Genitourinary': ['Urinary catheter'], 'Integumentary': ['Pale', 'Jaundice', 'Petechiae']},
        'avoid': {'Respiratory': ['Crackles'], 'Integumentary': ['Oozing at puncture sites'], 'Incision or wound': ['Dressing saturated']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Risk for falls', 'Activity intolerance'], 'priority': [1, 2]},
    ('carePlans', '1400'): {'accept': ['Risk for bleeding', 'Risk for shock', 'Deficient fluid volume'], 'priority': [1]},
    ('interprofessional', '1830'): {'accept': ['Physiotherapy']},
    ('teaching', '1700'): {'accept': ['Signs of a transfusion reaction to report', 'Telling future care providers about this reaction'], 'acceptRegex': 'transfusion|reaction',
                           'learners': ['Client', 'Other family member'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
