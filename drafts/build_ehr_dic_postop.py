"""Simulated EHR scenario: acute DIC after emergency bowel surgery (blood disorders, DIC scenario 3 of 4: post-surgical).

The client is on postoperative day 2 after a Hartmann procedure (sigmoid resection and end colostomy) for a perforated
sigmoid colon with fecal peritonitis. Platelets and fibrinogen fall overnight; the heparin prophylaxis is put on hold;
at 1030 the pelvic drain fills with bright red blood, the incision and the stoma ooze, the urine turns pink, and the
fingers are cool and mottled. The student tells DIC from heparin-induced thrombocytopenia and dilution, calls the
surgeon, records the frozen plasma, and evaluates the response.

Facts checked against:
- Merck Manual Professional Edition, "Disseminated Intravascular Coagulation" (2025): causes include sepsis, major
  surgery and tissue injury; bleeding from surgical wounds, drains, puncture sites and mucosa; falling platelets,
  prolonged PT/aPTT, low fibrinogen, high D-dimer; treatment of the cause, platelets, cryoprecipitate and plasma for
  bleeding; heparin is not given to a client with DIC who is bleeding.
- Merck Manual Professional Edition, "Heparin-Induced Thrombocytopenia" (2025): the platelet count falls 5–10 days
  after heparin is started (sooner only with heparin in the past 100 days), with thrombosis rather than bleeding,
  and the PT and fibrinogen are usually normal.
- Merck Manual Professional Edition, "Diverticulitis" (2025): free perforation with generalized peritonitis needs
  emergency surgery (often a Hartmann procedure) and antibiotics.
- Canadian Blood Services, Clinical Guide to Transfusion: frozen plasma must be ABO compatible; vital signs before
  and 15 minutes after the start; watch for circulatory overload; plasma is given for bleeding with a prolonged INR.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js (fibrinogen 2.0–4.0 g/L, not on the MCC
page). Written for teaching; flagged for clinician review.
Run: python3 drafts/build_ehr_dic_postop.py
"""
from ehr_common import *

SURG = 'General surgery service'
OR_NURSE = 'Recovery room nurse'

scenario = {
    'id': 'dic-postop-bowel-surgery',
    'version': 3,
    'title': 'DIC after bowel surgery',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: disseminated intravascular coagulation',
    'draft': True,
    'authorReview': 'New scenario (blood disorders, DIC 3 of 4: post-surgical). Please review: postoperative day 2 after a Hartmann procedure for a perforated sigmoid colon; the laboratory trend (platelets 245 → 168 → 102 → 58 → 84, fibrinogen 1.8 → 1.1 → 1.9 g/L, INR 1.5 → 1.8 → 1.4, D-dimer 12 800 µg/L); heparin put on hold at 0730 (the answer key holds the 0800 dose); the drain output (220 mL of bright red blood from 0900 to 1030); the telephone orders at 1050 (red cells 2 units, frozen plasma 4 units, cryoprecipitate 10 units, platelets 1 dose, CT angiography if the drain keeps bleeding); the answer-key transfusion record for the first unit of plasma (start 1130, vital signs at 1128 and 1145); the DIC vs HIT vs dilution checkpoint; the pharmacy entry; and the four checkpoints. RN-focus revision (Dec 2026): the DIC vs HIT question now explains why the nursing care differs, a row on skin necrosis at the injection sites replaced the timing-of-onset row, and the rationale gives the nursing focus for each. Accuracy review (25 Dec 2026): heparin now starts on Day 1 at 2000 (three doses), so it fits “36 hours ago” and the bruises at the injection sites; the shift report no longer mentions the 0730 hold.',
    'summary': 'On the second day after emergency surgery for a perforated colon, a 61-year-old client starts bleeding from the drain, the incision and the stoma while the platelets and fibrinogen fall.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 3, 'start': '0700', 'end': '1900', 'label': 'Day 3 (postoperative day 2), 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 4A-17 on the surgical unit with the client’s primary nurse, from 0700 to 1900 on postoperative day 2.',
        'Two nights ago the client had emergency surgery for a perforated sigmoid colon with fecal peritonitis: the sigmoid colon was removed and an end colostomy made (Hartmann procedure). Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(3, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back.'},
        {'id': 'tp2', **at(3, '1045'), 'title': 'A change in the client',
         'brief': 'The primary nurse asked you to empty the drain at 1030. The results of the 1000 blood work are back. It is now 1045.'},
        {'id': 'tp3', **at(3, '1200'), 'title': 'Blood products', 'requires': ['sbar'],
         'brief': 'The surgeon was called at 1045 and gave telephone orders at 1050. You started the first unit of frozen plasma with the primary nurse at 1130; it is now 1200.'},
        {'id': 'tp4', **at(3, '1500'), 'title': 'Reassessment',
         'brief': 'The products have been given and the surgeon has seen the client. The repeat blood work from 1430 is back. You reassess the client.'},
        {'id': 'tp5', **at(3, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'J. O.', 'age': 61, 'sex': 'Male', 'mrn': '0048 9915', 'codeStatus': 'Full code',
        'allergies': [{'agent': 'Sulfonamides', 'reaction': 'rash'}], 'isolation': 'None', 'diet': 'Sips of clear fluids',
        'heightCm': 180, 'weightKg': 92, 'room': '4A-17', 'admitted': at(1, '0030'),
        'diagnosis': 'Perforated sigmoid diverticulitis with fecal peritonitis; Hartmann procedure (Day 1 0200)', 'attending': SURG,
    },
    'bannerChanges': [{**at(3, '1050'), 'field': 'diet', 'value': 'NPO'}, {**at(3, '1600'), 'field': 'diet', 'value': 'Sips of clear fluids'}],

    'bedside': [
        {**at(3, '0800'), 'text': [
            'The client is lying in bed and says, “I’m sore, and I feel hot again.” Incision pain 4/10 at rest, 6/10 when moving.',
            'Monitor: P 112 beats/min, regular; BP 108/66 mm Hg; SpO₂ 94% on 2 L/min by nasal cannula. Tympanic temperature 38.4° C. Respirations 22 breaths/min; breath sounds diminished at both bases.',
            'Alert and oriented. Skin warm and flushed. Capillary refill under 3 seconds; peripheral pulses palpable.',
            'Midline incision with staples: the dressing has a 2 cm serosanguineous mark. The pelvic drain (left lower quadrant) has drained 60 mL of serosanguineous fluid since 2200.',
            'The stoma in the left lower quadrant is red, moist and slightly swollen; no output yet. Abdomen distended, bowel sounds hypoactive. Sips only; mild nausea.',
            'Urinary catheter: 35 mL/h of amber urine. Bruises 4–5 cm across around the heparin injection sites on the abdomen and at the right antecubital venipuncture site.',
            'The 20 G IV in the right forearm has no redness, swelling or pain; it flushes easily; the dressing is dry and intact. 0.9% sodium chloride at 100 mL/h.',
            'The client has not fallen, gets up only with one person and the IV pole, and knows to call for help. Turns in bed slowly; sweats at times; has eaten nothing for 3 days.',
            'Heparin 5000 units subcut is due at 0800; the order was put on hold at 0730.',
        ]},
        {**at(3, '1045'), 'text': [
            'At 1030 the drain bulb was full of bright red blood: 220 mL since it was emptied at 0900. The client says, “I feel weak and a bit muddled.”',
            'Monitor: P 124 beats/min, BP 92/56 mm Hg, SpO₂ 93% on 2 L/min. Tympanic temperature 38.7° C. Respirations 26 breaths/min.',
            'Oriented to person and place, not to time. Skin pale and clammy; the fingers of both hands are cool, mottled and dusky. Capillary refill 4 seconds; radial pulses weak.',
            'The incision dressing is saturated with blood, oozing between the staples. Blood oozes from the edge of the stoma. New bruises on both arms; petechiae on the chest.',
            'Pink urine in the catheter bag: 40 mL in the last 2 hours.',
        ]},
        {**at(3, '1200'), 'text': [
            'Red cells 2 units were given from 1055 to 1125 through the left forearm IV (new 18 G at 1055).',
            'You and the primary nurse checked the first unit of frozen plasma at the bedside at 1128: consent signed, order checked, identity matches the wristband, unit number and group (group A plasma for a group A client) match, not expired, blood set with a filter and 0.9% sodium chloride. You started it at 1130 through the left forearm IV.',
            'Before the plasma (1128): T 38.6° C, P 116 beats/min, RR 24 breaths/min, BP 98/60 mm Hg, SpO₂ 94% on 2 L/min.',
            'At 15 minutes (1145): T 38.6° C, P 114 beats/min, RR 24 breaths/min, BP 100/62 mm Hg, SpO₂ 94% on 2 L/min. Breath sounds unchanged; no shortness of breath, chills or hives.',
            'Drain output 1030–1200: 90 mL, dark red. Piperacillin-tazobactam 4.5 g IV is due at 1200 through the right forearm IV.',
        ]},
        {**at(3, '1500'), 'text': [
            'The client says, “My head is clearer.” Incision pain 4/10.',
            'Monitor: P 104 beats/min, BP 112/68 mm Hg, SpO₂ 95% on 2 L/min. Tympanic temperature 38.1° C. Respirations 22 breaths/min; diminished at the bases, no crackles.',
            'Oriented to person, place and time. Fingers warmer and pink; capillary refill 3 seconds; radial pulses palpable.',
            'Drain output 1200–1500: 70 mL, dark serosanguineous. The incision dressing was changed at 1300 and has a 3 cm mark of blood. The stoma edge no longer oozes. Petechiae on the chest unchanged.',
            'Urine 40 mL at 1400 and 45 mL at 1500, light pink.',
        ]},
        {**at(3, '1700'), 'text': [
            'The client’s spouse is at the bedside and asks, “Is the bleeding going to happen again? What can I do?” The client is awake and listening.',
        ]},
        {**at(3, '1830'), 'text': [
            'The client is resting. Incision pain 3/10.',
            'Monitor: P 98 beats/min, BP 118/70 mm Hg, SpO₂ 95% on 1 L/min. Tympanic temperature 37.8° C. Respirations 20 breaths/min.',
            'Oriented. Fingers warm and pink. Drain output 1500–1800: 75 mL, serosanguineous. Incision dressing mark unchanged since 1300. Stoma red and moist, no bleeding.',
            'Urine 50–55 mL/h, amber. 160 mL in the bag at 1800 (since 1500).',
        ]},
    ],

    'providerNotes': [
        {'id': 'op', **at(1, '0400'), 'type': 'Operative note', 'author': SURG, 'sections': [
            ['Procedure', 'Emergency laparotomy at 0200: perforated sigmoid diverticulitis with fecal peritonitis. Sigmoid resection with end colostomy (Hartmann procedure); peritoneal washout; pelvic drain.'],
            ['Blood loss', '400 mL. No transfusion.'],
            ['Plan', 'Piperacillin-tazobactam. Heparin prophylaxis from Day 1 evening. NPO, then sips. Watch for sepsis.'],
        ]},
        {'id': 'prog1', **at(3, '0730'), 'type': 'Progress note', 'author': SURG, 'sections': [
            ['Subjective', 'Febrile overnight; incision pain controlled.'],
            ['Objective', 'T 38.4° C, P 112 beats/min, BP 108/66 mm Hg. Drain serosanguineous. Stoma healthy. Platelets 102 × 10⁹/L (245 on admission, 168 yesterday), INR 1.5, fibrinogen 1.8 g/L, D-dimer 5200 µg/L, lactate 2.8 mmol/L, creatinine 128 µmol/L, WBC 19.4 × 10⁹/L.'],
            ['Assessment', 'Ongoing sepsis from the peritonitis with developing DIC. HIT unlikely: heparin started only 36 hours ago with no recent exposure, and the INR and fibrinogen are abnormal.'],
            ['Plan', 'Hold heparin; pneumatic compression devices. Repeat CBC, INR, aPTT, fibrinogen at 1000. CT abdomen tomorrow if still febrile, for a collection. Notify for any bleeding, drain output above 100 mL/h or bright red, SBP below 95 mm Hg, urine below 30 mL/h.'],
        ]},
        {'id': 'event', **at(3, '1110'), 'type': 'Event note', 'author': SURG, 'sections': [
            ['Called at 1045', 'Bright red drain output 220 mL in 90 minutes, oozing incision and stoma, hematuria, BP 92/56 mm Hg, P 124 beats/min, new confusion, mottled fingers.'],
            ['Results at 1000', 'Hb 84 g/L (102 at 0600), platelets 58 × 10⁹/L, INR 1.8, aPTT 42 s, fibrinogen 1.1 g/L, D-dimer 12 800 µg/L, schistocytes on the smear.'],
            ['Assessment', 'Overt DIC with diffuse bleeding, from sepsis after fecal peritonitis and surgery. No single bleeding vessel suspected at this point: bleeding from every site.'],
            ['Plan', 'Red cells 2 units, frozen plasma 4 units, cryoprecipitate 10 units, platelets 1 dose. Recheck after the products. CT angiography and a return to the operating room if the drain still bleeds bright red after correction. Continue antibiotics; infectious diseases consult.'],
        ]},
        {'id': 'prog2', **at(3, '1530'), 'type': 'Progress note', 'author': SURG, 'sections': [
            ['Course', 'Bleeding slowed after the products: drain dark serosanguineous, about 25 mL/h. Hb 88 g/L, platelets 84 × 10⁹/L, fibrinogen 1.9 g/L, INR 1.4 at 1430.'],
            ['Plan', 'No operation now. CT abdomen tomorrow. Heparin stays on hold. CBC, INR, fibrinogen at 2000 and 0600; cryoprecipitate if fibrinogen below 1.5 g/L with bleeding. Sips of clear fluids.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '0630'), 'by': OR_NURSE, 'text': 'Transferred to the surgical unit at 0630 after surgery. Drowsy, arousable. Midline incision dressing dry; pelvic drain serosanguineous; stoma red and moist.'},
        {**at(2, '2000'), 'by': EVENING, 'text': 'Heparin 5000 units subcut given at 2000 in the left lower abdomen. T 38.2° C. Up to the chair for 20 minutes with help.'},
        {**at(3, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 61-year-old in 4A-17, postoperative day 2 after a Hartmann procedure for a perforated sigmoid colon with fecal peritonitis. Background: piperacillin-tazobactam every 6 hours; heparin 5000 units subcut every 12 hours since the evening of Day 1; sulfonamide allergy. Assessment: T 38.4° C overnight, P 108–112 beats/min, BP 108/66 mm Hg; SpO₂ 94% on 2 L/min; urine 35 mL/h; drain 60 mL serosanguineous since 2200; stoma healthy, no output yet; new bruises around the injection sites. Platelets 102 and INR 1.5 at 0600. Recommendation: ask the surgeon about the heparin before the 0800 dose; repeat blood work as ordered; watch for bleeding and urine output.'},
        {**at(3, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports incision pain 4/10 at rest. T 38.4° C, P 112 beats/min, BP 108/66 mm Hg, SpO₂ 94% on 2 L/min. Drain 60 mL serosanguineous overnight; incision dressing with a small serosanguineous mark; stoma red and moist. Bruises around the heparin injection sites. Heparin 0800 dose held: order on hold. Urine 35 mL/h by catheter. Bleeding precautions explained.'},
        {**at(3, '1040'), 'by': PRIMARY, 'role': 'student', 'text': 'Drain emptied at 1030: 220 mL of bright red blood since 0900. Incision dressing saturated with oozing between the staples; oozing at the stoma edge; pink urine; new bruises on the arms and petechiae on the chest. P 124 beats/min, BP 92/56 mm Hg, RR 26 breaths/min, T 38.7° C. Oriented to person and place only. Fingers cool, mottled and dusky. Head of the bed lowered; reinforced the dressing with pressure; surgeon to be called.'},
        {**at(3, '1045'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the surgeon', 'text': 'Situation: 220 mL of bright red blood from the pelvic drain since 0900, oozing from the incision and the stoma, pink urine, BP 92/56 mm Hg, P 124 beats/min and new confusion. Background: postoperative day 2 after a Hartmann procedure for fecal peritonitis, still febrile; heparin on hold since 0730; at 1000 Hb 84 g/L, platelets 58 × 10⁹/L, INR 1.8, fibrinogen 1.1 g/L, D-dimer 12 800 µg/L. Assessment: T 38.7° C, RR 26 breaths/min, SpO₂ 93% on 2 L/min; fingers cool and mottled; urine 40 mL in 2 hours. I think this is DIC with bleeding and the client is heading into shock. Recommendation: please come now; I am asking about blood products, fluids and whether the client needs to go back to the operating room. Telephone orders received at 1050, read back and verified.'},
        {**at(3, '1100'), 'by': PRIMARY, 'text': 'Second IV (18 G, left forearm) started at 1055. Red cells unit 1 started at 1055 after the bedside check. Blood bank preparing plasma, cryoprecipitate and platelets.'},
        {**at(3, '1200'), 'by': PRIMARY, 'role': 'student', 'text': 'Red cells 2 units completed at 1125, no reaction. Frozen plasma unit 1 started at 1130; no reaction at 15 minutes. Drain 90 mL dark red since 1030. P 112 beats/min, BP 102/62 mm Hg. The client is oriented to person, place and time. Piperacillin-tazobactam given at 1200 through the right forearm IV.'},
        {**at(3, '1320'), 'by': PRIMARY, 'text': 'Frozen plasma 4 units completed at 1250, cryoprecipitate 10 units at 1305, platelets started at 1310. Lungs: no new crackles. Surgeon at the bedside at 1315: no operation now.'},
        {**at(3, '1500'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Reassessed after the products. P 104 beats/min, BP 112/68 mm Hg, RR 22 breaths/min, T 38.1° C, SpO₂ 95% on 2 L/min. Oriented to person, place and time. Fingers warmer and pink; capillary refill 3 seconds. Drain 70 mL dark serosanguineous since 1200. Incision dressing changed at 1300, small mark since; stoma no longer oozing. Urine 40 and 45 mL in the last 2 hours, light pink. Results at 1430: Hb 88 g/L, platelets 84 × 10⁹/L, fibrinogen 1.9 g/L, INR 1.4.'},
    ],

    'assessments': [
        {**at(3, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time.'],
            ['Respiratory', 'RR 22 breaths/min; breath sounds diminished at both bases; oxygen 2 L/min.'],
            ['Cardiovascular', 'P 112 beats/min, regular; capillary refill under 3 seconds; pulses palpable.'],
            ['Gastrointestinal', 'Abdomen distended; bowel sounds hypoactive; mild nausea; stoma red and moist, no output.'],
            ['Genitourinary', 'Urinary catheter; 35 mL/h, amber.'],
            ['Integumentary', 'Warm, flushed; bruises around the abdominal injection sites and the venipuncture site.'],
            ['Incision or wound', 'Midline incision with staples; small serosanguineous mark; pelvic drain serosanguineous.'],
            ['Pain', 'Incision 4/10 at rest.'],
        ]},
        {**at(3, '1040'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Oriented to person and place only.'],
            ['Respiratory', 'RR 26 breaths/min; SpO₂ 93% on 2 L/min.'],
            ['Cardiovascular', 'P 124 beats/min; BP 92/56 mm Hg; capillary refill 4 seconds; radial pulses weak.'],
            ['Genitourinary', 'Pink urine; 40 mL in 2 hours.'],
            ['Integumentary', 'Pale, clammy; fingers cool, mottled and dusky; new bruises; petechiae on the chest; stoma edge oozing.'],
            ['Incision or wound', 'Dressing saturated; oozing between the staples; drain 220 mL bright red since 0900.'],
        ]},
        {**at(3, '1500'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time.'],
            ['Cardiovascular', 'P 104 beats/min; capillary refill 3 seconds; radial pulses palpable.'],
            ['Genitourinary', 'Catheter; 45 mL in the last hour, light pink.'],
            ['Integumentary', 'Fingers pink, warmer; petechiae unchanged.'],
            ['Incision or wound', 'New dressing with a small mark of blood; drain dark serosanguineous, 70 mL in 3 hours.'],
            ['Pain', 'Incision 4/10.'],
        ]},
    ],

    'admissionHistory': {**at(1, '0030'), 'by': 'Emergency department nurse', 'sections': [
        ['Reason for admission (client’s words)', '“My belly has hurt for three days, and tonight it got so bad I couldn’t move.”'],
        ['History', 'Diverticulitis twice in 2 years, treated at home. Type 2 diabetes (diet only). No heparin or other blood thinners in the past year.'],
        ['Support', 'Lives with a spouse, who is the emergency contact.'],
    ]},

    'vitals': [
        {**at(2, '2000'), 'by': EVENING, 't': 38.2, 'p': 104, 'rr': 20, 'sbp': 116, 'dbp': 70, 'spo2': 95, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(3, '0400'), 'by': NIGHT, 't': 38.4, 'p': 110, 'rr': 22, 'sbp': 110, 'dbp': 66, 'spo2': 94, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(3, '0800'), 'by': PRIMARY, 'role': 'student', 't': 38.4, 'p': 112, 'rr': 22, 'sbp': 108, 'dbp': 66, 'spo2': 94, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(3, '1040'), 'by': PRIMARY, 'role': 'student', 't': 38.7, 'p': 124, 'rr': 26, 'sbp': 92, 'dbp': 56, 'spo2': 93, 'o2': 'NC 2 L/min'},
        {**at(3, '1128'), 'by': PRIMARY, 't': 38.6, 'p': 116, 'rr': 24, 'sbp': 98, 'dbp': 60, 'spo2': 94, 'o2': 'NC 2 L/min'},
        {**at(3, '1300'), 'by': PRIMARY, 't': 38.4, 'p': 108, 'rr': 22, 'sbp': 108, 'dbp': 66, 'spo2': 95, 'o2': 'NC 2 L/min'},
        {**at(3, '1500'), 'by': PRIMARY, 'role': 'student', 't': 38.1, 'p': 104, 'rr': 22, 'sbp': 112, 'dbp': 68, 'spo2': 95, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(3, '1830'), 'by': PRIMARY, 't': 37.8, 'p': 98, 'rr': 20, 'sbp': 118, 'dbp': 70, 'spo2': 95, 'o2': 'NC 1 L/min', 'pain': 3},
    ],

    'orders': [
        {'id': 'o1', **at(1, '0600'), 'type': 'Admission', 'text': 'Admit to the surgical unit after recovery, General surgery service. Condition: guarded.'},
        {'id': 'o2', **at(1, '0600'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '0600'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours. Drain output and stoma check every 4 hours. Notify for drain output above 100 mL/h or bright red, SBP below 95 mm Hg, urine below 30 mL/h.',
         'changes': [{**at(3, '1050'), 'status': 'Changed', 'note': 'See the 1050 orders'}]},
        {'id': 'o4', **at(2, '0800'), 'type': 'Diet', 'text': 'Sips of clear fluids.', 'changes': [{**at(3, '1050'), 'status': 'On hold', 'note': 'NPO'}, {**at(3, '1600'), 'status': 'Changed', 'note': 'Sips of clear fluids'}]},
        {'id': 'o5', **at(1, '0600'), 'type': 'IV', 'text': '0.9% sodium chloride IV at 100 mL/h.'},
        {'id': 'o6', **at(1, '0600'), 'type': 'Medication', 'text': 'Piperacillin-tazobactam 4.5 g IV every 6 hours (0000, 0600, 1200, 1800).'},
        {'id': 'o7', **at(1, '0600'), 'type': 'Medication', 'text': 'Heparin 5000 units subcut every 12 hours (0800, 2000), starting Day 1 at 2000.',
         'changes': [{**at(3, '0730'), 'status': 'On hold', 'note': 'Falling platelets and fibrinogen; pneumatic compression devices'}]},
        {'id': 'o8', **at(1, '0600'), 'type': 'Medication', 'text': 'Hydromorphone 0.5–1 mg IV every 2 hours as needed for pain.'},
        {'id': 'o9', **at(1, '0600'), 'type': 'Medication', 'text': 'Acetaminophen 1 g IV every 6 hours as needed for temperature above 38.5° C or pain. Maximum 4 g in 24 hours.'},
        {'id': 'o10', **at(1, '0600'), 'type': 'Nursing', 'text': 'Urinary catheter; urine output every hour. Pneumatic compression devices on both legs. Incentive spirometer 10 times an hour while awake.'},
        {'id': 'o11', **at(1, '0600'), 'type': 'Respiratory', 'text': 'Oxygen 1–4 L/min to keep SpO₂ 92–96%.'},
        {'id': 'o12', **at(2, '1600'), 'type': 'Laboratory', 'text': 'CBC, INR, aPTT, fibrinogen, D-dimer, creatinine, lactate at 0600.', 'changes': [{**at(3, '0650'), 'status': 'Resulted'}]},
        {'id': 'o13', **at(3, '0730'), 'type': 'Laboratory', 'text': 'CBC, INR, aPTT, fibrinogen, peripheral smear at 1000.', 'changes': [{**at(3, '1030'), 'status': 'Resulted'}]},
        {'id': 'o14', **at(3, '0730'), 'type': 'Nursing', 'text': 'Bleeding precautions: no intramuscular injections; soft toothbrush; electric razor; hold pressure 5 minutes after venipuncture.'},
        {'id': 'o15', **at(3, '1050'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Red cells 2 units IV now, each over 15–30 minutes.', 'changes': [{**at(3, '1125'), 'status': 'Completed'}]},
        {'id': 'o16', **at(3, '1050'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Frozen plasma 4 units IV after the red cells, each over 20–30 minutes; listen to the lungs between units.', 'changes': [{**at(3, '1250'), 'status': 'Completed'}]},
        {'id': 'o17', **at(3, '1050'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Cryoprecipitate 10 units IV, then platelets 1 adult dose IV.', 'changes': [{**at(3, '1340'), 'status': 'Completed'}]},
        {'id': 'o18', **at(3, '1050'), 'type': 'IV', 'mode': 'Telephone order, read back and verified', 'text': 'Start a second IV (18 G or larger).'},
        {'id': 'o19', **at(3, '1050'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'NPO. Vital signs every 15 minutes during each product, then every hour. Drain output every hour. Notify for bright red drain output above 100 mL in an hour, SBP below 90 mm Hg, or urine below 30 mL/h for 2 hours.'},
        {'id': 'o20', **at(3, '1050'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'CBC, INR, aPTT, fibrinogen 1 hour after the platelets; then at 2000.', 'changes': [{**at(3, '1450'), 'status': 'Resulted'}]},
        {'id': 'o21', **at(3, '1050'), 'type': 'Imaging', 'mode': 'Telephone order, read back and verified', 'text': 'CT angiography of the abdomen if the drain still drains bright red blood after the products. Surgeon to reassess at 1300.', 'changes': [{**at(3, '1530'), 'status': 'Discontinued', 'note': 'Not needed: bleeding slowed'}]},
        {'id': 'o22', **at(3, '1050'), 'type': 'Consult', 'mode': 'Telephone order, read back and verified', 'text': 'Infectious diseases consultation.'},
    ],

    'mar': [
        {'id': 'm-pip', 'order': 'o6', 'name': 'Piperacillin-tazobactam', 'dose': '4.5 g', 'route': 'IV over 30 min', 'kind': 'scheduled', 'times': ['0000', '0600', '1200', '1800'],
         'admin': [{**at(3, '0000'), 'by': NIGHT, 'status': 'Given', 'for': '0000'}, {**at(3, '0600'), 'by': NIGHT, 'status': 'Given', 'for': '0600'},
                   {**at(3, '1200'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Right forearm IV', 'for': '1200'},
                   {**at(3, '1800'), 'by': PRIMARY, 'status': 'Given', 'for': '1800'}]},
        {'id': 'm-hep', 'order': 'o7', 'name': 'Heparin', 'dose': '5000 units', 'route': 'Subcut', 'kind': 'scheduled', 'times': ['0800', '2000'], 'site': 'subcut', 'showLab': 'Platelet count',
         'admin': [{**at(1, '2000'), 'by': EVENING, 'status': 'Given', 'note': 'Right lower abdomen', 'for': '2000'},
                   {**at(2, '0800'), 'by': 'Day nurse', 'status': 'Given', 'note': 'Right abdomen', 'for': '0800'},
                   {**at(2, '2000'), 'by': EVENING, 'status': 'Given', 'note': 'Left lower abdomen', 'for': '2000'},
                   {**at(3, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Held', 'note': 'Order on hold (platelets 102 × 10⁹/L, fibrinogen 1.8 g/L)', 'for': '0800'}]},
        {'id': 'm-ns', 'order': 'o5', 'name': '0.9% sodium chloride', 'dose': '100 mL/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(1, '0630'), 'rate': 100}],
         'admin': [{**at(1, '0630'), 'by': OR_NURSE, 'status': 'Started', 'note': '100 mL/h'}]},
        {'id': 'm-hydro', 'order': 'o8', 'name': 'Hydromorphone', 'dose': '0.5–1 mg', 'route': 'IV', 'kind': 'prn', 'everyHours': 2,
         'assess': ['pain'], 'prnReasons': ['Pain'],
         'admin': [{**at(3, '0500'), 'by': NIGHT, 'status': 'Given', 'note': '0.5 mg; pain 5/10'}, {**at(3, '1600'), 'by': PRIMARY, 'status': 'Given', 'note': '0.5 mg; pain 5/10 when turning'}]},
        {'id': 'm-apap', 'order': 'o9', 'name': 'Acetaminophen', 'dose': '1 g', 'route': 'IV', 'kind': 'prn', 'everyHours': 6, 'mgPerDose': 1000, 'maxMgPerDay': 4000,
         'assess': ['t', 'pain'], 'prnReasons': ['Temperature above 38.5° C', 'Pain'],
         'admin': [{**at(3, '0200'), 'by': NIGHT, 'status': 'Given', 'note': 'T 38.6° C'}, {**at(3, '1040'), 'by': PRIMARY, 'status': 'Given', 'note': 'T 38.7° C'}]},
    ],

    'sbarResponse': {'provider': SURG, 'says': 'I agree, this looks like DIC from the sepsis, bleeding everywhere rather than from one vessel. I am coming now. Start a second IV and give 2 units of red cells now, then 4 units of frozen plasma, then 10 units of cryoprecipitate and a dose of platelets; listen to the lungs between the plasma units. Keep the client NPO. Vital signs every 15 minutes during each product, then hourly, and drain output every hour; call me for more than 100 mL of bright red blood in an hour, a systolic below 90, or urine below 30 mL an hour for 2 hours. Repeat the CBC, INR, aPTT and fibrinogen an hour after the platelets. If the drain keeps bleeding bright red after the products, we will do a CT angiogram and may go back to the operating room. I am also asking infectious diseases to see the client.',
                     'orders': ['o15', 'o16', 'o17', 'o18', 'o19', 'o20', 'o21', 'o22']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Male: 125–170 g/L', 'results': [{**at(1, '0000'), 'value': '138'}, {**at(2, '0600'), 'value': '112', 'flag': 'L'}, {**at(3, '0600'), 'value': '102', 'flag': 'L'}, {**at(3, '1000'), 'value': '84', 'flag': 'L'}, {**at(3, '1430'), 'value': '88', 'flag': 'L'}]},
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(1, '0000'), 'value': '22.8', 'flag': 'H'}, {**at(2, '0600'), 'value': '17.6', 'flag': 'H'}, {**at(3, '0600'), 'value': '19.4', 'flag': 'H'}, {**at(3, '1000'), 'value': '20.2', 'flag': 'H'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '0000'), 'value': '245'}, {**at(2, '0600'), 'value': '168'}, {**at(3, '0600'), 'value': '102', 'flag': 'L'}, {**at(3, '1000'), 'value': '58', 'flag': 'L'}, {**at(3, '1430'), 'value': '84', 'flag': 'L'}]},
        {'name': 'INR', 'range': '0.9–1.2', 'results': [{**at(1, '0000'), 'value': '1.1'}, {**at(2, '0600'), 'value': '1.2'}, {**at(3, '0600'), 'value': '1.5', 'flag': 'H'}, {**at(3, '1000'), 'value': '1.8', 'flag': 'H'}, {**at(3, '1430'), 'value': '1.4', 'flag': 'H'}]},
        {'name': 'aPTT', 'range': '22–30 s', 'results': [{**at(1, '0000'), 'value': '29'}, {**at(3, '0600'), 'value': '35', 'flag': 'H'}, {**at(3, '1000'), 'value': '42', 'flag': 'H'}, {**at(3, '1430'), 'value': '33', 'flag': 'H'}]},
        {'name': 'Fibrinogen', 'range': '2.0–4.0 g/L', 'results': [{**at(2, '0600'), 'value': '3.4'}, {**at(3, '0600'), 'value': '1.8', 'flag': 'L'}, {**at(3, '1000'), 'value': '1.1', 'flag': 'L'}, {**at(3, '1430'), 'value': '1.9', 'flag': 'L'}]},
        {'name': 'D-dimer', 'range': '< 600 µg/L', 'results': [{**at(3, '0600'), 'value': '5200', 'flag': 'H'}, {**at(3, '1000'), 'value': '12 800', 'flag': 'H'}]},
        {'name': 'Peripheral blood smear', 'range': 'No schistocytes', 'results': [{**at(3, '1000'), 'value': 'Schistocytes present', 'flag': 'H'}]},
        {'name': 'Lactate', 'range': '0.5–2.5 mmol/L', 'results': [{**at(1, '0000'), 'value': '3.9', 'flag': 'H'}, {**at(3, '0600'), 'value': '2.8', 'flag': 'H'}]},
        {'name': 'Creatinine', 'range': 'Male: 49–93 µmol/L', 'results': [{**at(1, '0000'), 'value': '96', 'flag': 'H'}, {**at(2, '0600'), 'value': '110', 'flag': 'H'}, {**at(3, '0600'), 'value': '128', 'flag': 'H'}]},
        {'name': 'Blood group and antibody screen', 'range': '', 'results': [{**at(1, '0000'), 'value': 'A Rh positive; antibody screen negative'}]},
    ],
    'imaging': [
        {**at(1, '0010'), 'title': 'CT abdomen and pelvis', 'findings': 'Free air under the diaphragm; free fluid in the pelvis; thickened sigmoid colon with diverticula and a perforation.', 'impression': 'Perforated sigmoid diverticulitis with generalized peritonitis.'},
    ],
    'micro': [
        {'title': 'Peritoneal fluid culture', 'collected': at(1, '0230'), 'results': [
            {**at(2, '1400'), 'text': 'Mixed growth: Escherichia coli and anaerobes (Bacteroides fragilis). Susceptible to piperacillin-tazobactam.'}]},
        {'title': 'Blood cultures × 2', 'collected': at(1, '0000'), 'results': [
            {**at(2, '0800'), 'text': 'Escherichia coli in 1 of 2 bottles.', 'flag': 'Critical'}]},
    ],
    'infusions': [
        {'name': 'IV maintenance (0.9% sodium chloride)', 'rates': [{**at(1, '0630'), 'rate': 100}]},
    ],
    'io': [
        {**at(3, '0600'), 'by': NIGHT, 'kind': 'output', 'route': 'Drain', 'amount': 60, 'note': 'Pelvic drain, serosanguineous, since 2200'},
        {**at(3, '0600'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 280, 'note': 'Since 2200'},
        {**at(3, '0800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 70, 'note': 'Since 0600, amber'},
        {**at(3, '1030'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Drain', 'amount': 220, 'note': 'Bright red blood, since 0900'},
        {**at(3, '1125'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 600, 'note': 'Red cells, 2 units'},
        {**at(3, '1200'), 'by': PRIMARY, 'kind': 'output', 'route': 'Drain', 'amount': 90, 'note': 'Dark red, since 1030'},
        {**at(3, '1340'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 1400, 'note': 'Plasma 1000 mL, cryoprecipitate 150 mL, platelets 250 mL'},
        {**at(3, '1500'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Drain', 'amount': 70, 'note': 'Dark serosanguineous, since 1200'},
        {**at(3, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Drain', 'amount': 75, 'note': 'Serosanguineous, since 1500'},
        {**at(3, '1805'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 160, 'note': 'Since 1500'},
    ],
    'glucose': [],
    'weights': [{**at(1, '0030'), 'by': 'Emergency department nurse', 'kg': 92.0, 'note': 'Stated'}],
    'lines': [
        {'name': 'Peripheral IV, 20 G, right forearm', 'inserted': at(1, '0000'), 'insertedBy': 'Emergency department nurse', 'checks': [
            {**at(3, '0200'), 'by': NIGHT, 'text': 'No redness or swelling; flushes easily.'},
            {**at(3, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'}]},
        {'name': 'Peripheral IV, 18 G, left forearm', 'inserted': at(3, '1055'), 'insertedBy': PRIMARY, 'checks': [
            {**at(3, '1500'), 'by': PRIMARY, 'text': 'No redness or swelling; dressing dry.'}]},
    ],
    'respiratory': [
        {**at(3, '0900'), 'by': PRIMARY, 'text': 'Incentive spirometer 1000 mL, 10 times; weak cough.'},
        {**at(3, '1800'), 'by': PRIMARY, 'text': 'Oxygen weaned to 1 L/min; SpO₂ 95%. Incentive spirometer 1250 mL.'},
    ],
    'riskScores': [
        morse(at(3, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'None, bed rest or nurse assists', 0],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Weak', 10], ['Mental status', 'Knows own limits', 0]]),
        braden(at(3, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Occasionally moist', 3], ['Activity', 'Chairfast', 2],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'Potential problem', 2]]),
    ],

    'transfusions': [
        {**at(3, '1125'), 'by': PRIMARY, 'product': 'Packed red blood cells', 'unitNo': '2 units, C0420 26 311402 and 311415',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup'],
         'start': '1055', 'pre': {'t': 38.7, 'p': 124, 'rr': 26, 'sbp': 92, 'dbp': 56, 'spo2': 93}, 'at15': {'t': 38.7, 'p': 120, 'rr': 24, 'sbp': 96, 'dbp': 58, 'spo2': 94},
         'rate': 'Each unit over 15 minutes', 'volume': 600, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1125.'},
        {**at(3, '1150'), 'by': PRIMARY, 'role': 'student', 'product': 'Frozen plasma', 'unitNo': 'C0420 26 311460 (group A)',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup'],
         'start': '1130', 'pre': {'t': 38.6, 'p': 116, 'rr': 24, 'sbp': 98, 'dbp': 60, 'spo2': 94}, 'at15': {'t': 38.6, 'p': 114, 'rr': 24, 'sbp': 100, 'dbp': 62, 'spo2': 94},
         'rate': 'Over 20 minutes', 'volume': 200, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Unit 1 of 4; left forearm IV; breath sounds unchanged.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match']}},
        {**at(3, '1305'), 'by': PRIMARY, 'product': 'Cryoprecipitate', 'unitNo': '10-unit pool C0420 26 311488',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only'],
         'start': '1250', 'pre': {'t': 38.4, 'p': 108, 'rr': 22, 'sbp': 106, 'dbp': 64, 'spo2': 95}, 'at15': {'t': 38.4, 'p': 108, 'rr': 22, 'sbp': 108, 'dbp': 66, 'spo2': 95},
         'rate': 'Over 15 minutes', 'volume': 150, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1305.'},
    ],

    'carePlanProblems': [
        'Risk for bleeding', 'Risk for shock', 'Deficient fluid volume', 'Ineffective peripheral tissue perfusion', 'Hyperthermia',
        'Acute pain', 'Acute confusion', 'Risk for impaired skin integrity around the stoma', 'Ineffective breathing pattern', 'Risk for falls', 'Disturbed body image',
    ],
    'teachingTopics': [
        'Bleeding precautions', 'Signs of bleeding to report', 'Why blood products are given', 'Deep breathing and the incentive spirometer',
        'Looking after the colostomy', 'Splinting the incision',
    ],
    'carePlans': [
        {'id': 'cp-pain', **at(2, '0800'), 'by': 'Day nurse', 'problem': 'Acute pain', 'priority': 2,
         'relatedTo': 'Midline incision and peritonitis.', 'evidence': 'Incision pain 5–6/10 when moving.',
         'goal': 'The client rates the pain at 4/10 or less and can use the incentive spirometer.',
         'interventions': [['Give hydromorphone as needed and before getting up.', 'Lets the client move and breathe deeply.'],
                           ['Splint the incision with a pillow.', 'Reduces pull on the incision.']]},
        {'id': 'cp-bleed', **at(3, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for bleeding', 'priority': 1,
         'relatedTo': 'Risk factors: developing DIC from sepsis after fecal peritonitis (platelets 102 × 10⁹/L, fibrinogen 1.8 g/L, INR 1.5), fresh surgical wounds, pelvic drain, stoma.',
         'evidence': '',
         'goal': 'Through the shift, the drain output stays serosanguineous and below 100 mL/h, the dressing stays dry, and no new bleeding sites appear.',
         'interventions': [
             ['Check the drain, incision, stoma, urine, skin and level of consciousness every hour.', 'Finds new bleeding early; surgical sites bleed first in DIC.'],
             ['Hold the heparin while the order is on hold; keep the pneumatic compression devices on.', 'Heparin would add to the bleeding; the devices still prevent clots.'],
             ['No intramuscular injections; electric razor; hold pressure 5 minutes after any puncture.', 'Prevents new bleeding.'],
             ['Follow the 1000 platelets, INR and fibrinogen and report the results.', 'Shows whether the DIC is getting worse.'],
             ['Report bright red drain output, a falling blood pressure or new confusion at once.', 'DIC with bleeding needs blood products without delay.'],
         ]},
        {'id': 'cp-perf', **at(3, '1500'), 'by': PRIMARY, 'role': 'student', 'problem': 'Ineffective peripheral tissue perfusion', 'priority': 1,
         'relatedTo': 'Related to microclots and blood loss in DIC.',
         'evidence': 'Cool, mottled, dusky fingers; capillary refill 4 seconds; confusion; urine 20 mL/h at 1040.',
         'goal': 'By the end of the shift, the fingers are warm and pink, capillary refill is under 3 seconds, the client is oriented, and urine output is at least 0.5 mL/kg/h (46 mL/h).',
         'interventions': [
             ['Check the colour, warmth and capillary refill of the fingers and toes every hour.', 'Microclots in DIC block small vessels first.'],
             ['Measure the urine output every hour.', 'Shows kidney perfusion.'],
             ['Check the level of consciousness every hour.', 'Confusion shows poor brain perfusion or bleeding.'],
             ['Give products and fluids as ordered.', 'Restores the volume and clotting factors.'],
             ['Give the antibiotic on time.', 'Treating the infection removes the cause of the DIC.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-bleed', **at(3, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Not met',
         'text': 'At 1030 the drain filled with 220 mL of bright red blood with oozing from the incision and stoma and pink urine. After the products the drain output is 25 mL/h, serosanguineous; dressing mark unchanged since 1300; stoma not bleeding. Platelets 84 × 10⁹/L and fibrinogen 1.9 g/L at 1430.',
         'next': 'Revise the plan', 'revision': 'Hourly drain, dressing and stoma checks overnight; report a fibrinogen below 1.5 g/L or bright red drain output; heparin stays on hold.'},
    ],
    'interprofessional': [
        {**at(3, '0930'), 'by': 'Enterostomal therapy nurse', 'discipline': 'Nursing', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'New colostomy; the client has not looked at it yet.', 'goal': 'The client looks at and touches the stoma before discharge, then empties the pouch.',
         'plan': 'Visit daily; first pouch change with the client on Day 4.'},
        {**at(3, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Pharmacy', 'communication': 'Discussed by telephone',
         'problem': 'Heparin on hold with DIC; creatinine rising (128 µmol/L); piperacillin-tazobactam dosing.', 'goal': 'Safe doses and a plan to prevent clots while bleeding is a risk.',
         'plan': 'Pharmacist to review the antibiotic dose with tomorrow’s creatinine; heparin to restart only on the surgeon’s order once the platelets and fibrinogen recover; no NSAIDs.'},
    ],
    'teaching': [
        {**at(3, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Signs of bleeding to report',
         'learners': ['Client', 'Spouse or partner'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Tired'],
         'barriers': 'Tired; kept short and gave a handout.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'Why the blood was not clotting (the infection used up platelets and clotting factors); the products given today; call the nurse for blood in the drain, on the dressing or around the stoma, pink or red urine, new bruises or spots, bleeding gums, feeling faint or confused; use the electric razor and a soft toothbrush.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “If I see blood on the dressing or around the bag, or I feel faint, I press the call bell.” The spouse named new bruises and confusion.',
         'followUp': 'Reinforce tomorrow; stoma teaching with the enterostomal therapy nurse.'},
    ],
    'handoffs': [
        {**at(3, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 4A-17: J. O., MRN 0048 9915.',
         'situation': '61-year-old, postoperative day 2 after a Hartmann procedure for fecal peritonitis, who developed DIC with bleeding from the drain, incision and stoma at 1030; bleeding slowed after products.',
         'background': 'E. coli in the blood and peritoneal fluid; piperacillin-tazobactam every 6 hours; sulfonamide allergy. Heparin on hold since 0730. At 1030: 220 mL of bright red drain output in 90 minutes, BP 92/56 mm Hg, P 124 beats/min, confusion, mottled fingers; platelets 58 × 10⁹/L, fibrinogen 1.1 g/L, INR 1.8. Given red cells 2 units, plasma 4 units, cryoprecipitate 10 units, platelets 1 dose, no reactions. Surgeon: no operation now; CT tomorrow.',
         'assessment': 'At 1830: T 37.8° C, P 98 beats/min, BP 118/70 mm Hg, RR 20 breaths/min, SpO₂ 95% on 1 L/min. Oriented; fingers warm and pink. Drain 25 mL/h serosanguineous; dressing mark unchanged since 1300; stoma red, not bleeding. Urine 50–55 mL/h. At 1430: Hb 88 g/L, platelets 84 × 10⁹/L, fibrinogen 1.9 g/L, INR 1.4.',
         'recommendation': 'Drain, dressing, stoma, vital signs and urine every hour; call the surgeon for more than 100 mL of bright red drain output in an hour, SBP below 90 mm Hg, or urine below 30 mL/h for 2 hours.\nHeparin stays on hold; pneumatic compression devices on.\nCBC, INR, aPTT and fibrinogen at 2000: cryoprecipitate ordered if the fibrinogen is below 1.5 g/L with bleeding.\nPiperacillin-tazobactam due at 0000. Sips of clear fluids.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Start of shift',
         'intro': 'You have the shift report, the 0600 results and your first assessment.',
         'questions': [{'step': 0, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The nurse reviews the chart and assesses the client at 0800. Which findings require follow-up? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Stoma red, moist and slightly swollen', 'correct': False},
                 {'text': 'Platelet count 102 × 10⁹/L (168 × 10⁹/L yesterday)', 'correct': True},
                 {'text': 'Fibrinogen 1.8 g/L (3.4 g/L yesterday)', 'correct': True},
                 {'text': 'Large bruises around the heparin injection sites', 'correct': True},
                 {'text': 'No stool from the stoma yet', 'correct': False},
                 {'text': 'Tympanic temperature 38.4° C on postoperative day 2', 'correct': True},
                 {'text': 'Serosanguineous drain output, 60 mL since 2200', 'correct': False},
                 {'text': 'Urine output 35 mL/h (92 kg)', 'correct': True},
             ],
             'explanation': '<b>Findings that require follow-up:</b> the platelets have fallen by more than half since admission and the fibrinogen has halved in a day, with a rising INR: clotting factors are being used up, the pattern of DIC. Bruises 4–5 cm across around small subcutaneous injections are early bleeding. A fever on postoperative day 2 after fecal peritonitis means the infection, which drives the DIC, is not controlled. Urine of 35 mL/h is below 0.5 mL/kg/h for 92 kg (46 mL/h).<br><br><b>Expected findings:</b> a new stoma is red, moist and swollen for several weeks; a colostomy often does not pass stool for 2–4 days after surgery; a small amount of serosanguineous drain fluid is expected after a pelvic washout.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client is bleeding from several sites. Analyze the findings and decide what to do first.',
         'questions': [
             {'step': 1, 'question': {
                 'type': 'matrix_mc', 'preamble': '',
                 'stem': 'The surgeon put the heparin on hold at 0730. The nurse analyzes why the platelet count has fallen, because the nursing care for each cause differs. For each finding, specify whether it is more consistent with disseminated intravascular coagulation (DIC) or with heparin-induced thrombocytopenia (HIT).',
                 'matrix': {'firstColumnHeader': 'Finding', 'columns': ['DIC', 'HIT'], 'rows': [
                     {'text': 'Fibrinogen 1.1 g/L and INR 1.8', 'correctIndex': 0},
                     {'text': 'Platelets falling 5–10 days after heparin was started', 'correctIndex': 1},
                     {'text': 'Bleeding from the drain, the incision and the stoma', 'correctIndex': 0},
                     {'text': 'A new clot in a leg vein while on heparin', 'correctIndex': 1},
                     {'text': 'Skin at the heparin injection sites turning dark, hard and painful', 'correctIndex': 1},
                     {'text': 'A trigger such as sepsis, major surgery or tissue injury', 'correctIndex': 0},
                 ]},
                 'explanation': '<b>DIC:</b> a trigger (sepsis, surgery, tissue injury) sets off clotting throughout the small vessels; platelets <i>and</i> clotting factors are used up, so the fibrinogen falls, the INR and aPTT rise, and the client bleeds from many sites, surgical sites first.<br><br><b>HIT:</b> antibodies against heparin activate platelets, so the platelet count falls 5–10 days after heparin is started (within a day only if heparin was given in the past 100 days). The clotting factors are normal (normal INR and fibrinogen), and the danger is new clots, not bleeding. Skin at the injection sites can turn dark and die (necrosis). This client received the first heparin dose 36 hours ago, with no recent exposure, and is bleeding with a low fibrinogen: DIC.<br><br><i>Nursing focus:</i> with DIC, the nurse watches for bleeding and shock, applies pressure, reinforces dressings and gives blood products as ordered. With HIT, every source of heparin is stopped (including heparin flushes and heparin-coated catheters), heparin is recorded as an allergy, and the nurse watches for new clots (a swollen leg, chest pain, sudden breathlessness, a cold, pale limb).',
             }},
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'Which action should the nurse take first?',
                 'options': [
                     {'text': 'Milk the drain tubing to keep it from clotting off.', 'correct': False},
                     {'text': 'Give hydromorphone for the incision pain before calling.', 'correct': False},
                     {'text': 'Call the surgeon now and report the findings using SBAR.', 'correct': True},
                     {'text': 'Remove the saturated dressing to inspect the incision.', 'correct': False},
                 ],
                 'explanation': 'Bright red drain output of more than 100 mL in an hour, oozing from several sites, a falling blood pressure and new confusion need the surgeon now for blood products and a decision about the operating room. The nurse reinforces the dressing with pressure and lowers the head of the bed while calling.<br><br>Removing the saturated dressing disturbs the clot that is forming; it is reinforced instead. Milking the drain is not done without an order and does not treat the cause. An opioid would lower the blood pressure further and cloud the level of consciousness; pain is treated once the client is stable.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'Blood products',
         'intro': 'The plasma is running and more products will follow. Plan the next hours of care.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Listen to the lungs between the units of plasma', 'correctIndex': 0},
                 {'text': 'Give the heparin due at 2000 if the platelets are above 50 × 10⁹/L', 'correctIndex': 1},
                 {'text': 'Measure the drain output every hour', 'correctIndex': 0},
                 {'text': 'Check that the plasma is ABO compatible with the client’s blood group', 'correctIndex': 0},
                 {'text': 'Run the piperacillin-tazobactam through the line with the plasma', 'correctIndex': 1},
                 {'text': 'Check the fingers for colour, warmth and capillary refill', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> 4 units of plasma add about 1 L of volume, so the lungs are checked between units for circulatory overload. Plasma carries antibodies and must be ABO compatible (group A plasma for this group A client). Hourly drain output shows whether the bleeding is slowing; the fingers show whether perfusion is improving.<br><br><b>Not indicated:</b> heparin is on hold by the surgeon’s order; a platelet count alone does not decide this, and heparin is not given to a bleeding client with DIC. Nothing but 0.9% sodium chloride runs in the same line as blood products: the antibiotic goes through the other IV.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with the findings at 1040, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings at 1040. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'Drain output 25 mL/h, serosanguineous (147 mL/h bright red at 1030)', 'correctIndex': 0},
                 {'text': 'Fingers warm and pink (cool, mottled, dusky at 1040)', 'correctIndex': 0},
                 {'text': 'Petechiae on the chest', 'correctIndex': 1},
                 {'text': 'Oriented to person, place and time (not to time at 1040)', 'correctIndex': 0},
                 {'text': 'Platelets 84 × 10⁹/L (58 × 10⁹/L at 1000)', 'correctIndex': 0},
                 {'text': 'Stoma red and moist, not bleeding (oozing at 1040)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> the products restored the platelets and clotting factors, so the drain, the incision and the stoma stopped bleeding; perfusion of the fingers and the brain recovered as the volume was restored.<br><br><b>No change:</b> petechiae fade over several days.<br><br>The fibrinogen (1.9 g/L) and platelets are still low and the infection that drives the DIC is still being treated, so the plan for bleeding was not met and is revised: hourly checks and a repeat at 2000.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0800'): 'tp1', ('mar', 'm-hep', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1040'): 'tp2', ('assessments', '1040'): 'tp2', ('io', '1030'): 'tp2', ('nursingNotes', '1040'): 'tp2', ('nursingNotes', '1045'): 'tp2',
    ('transfusions', '1150'): 'tp3', ('nursingNotes', '1200'): 'tp3', ('mar', 'm-pip', '1200'): 'tp3',
    ('vitals', '1500'): 'tp4', ('assessments', '1500'): 'tp4', ('nursingNotes', '1500'): 'tp4', ('io', '1500'): 'tp4', ('carePlans', '1500'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Diminished breath sounds', 'Oxygen in use'],
                   'Cardiovascular': ['Tachycardic', 'Capillary refill under 3 seconds', 'Peripheral pulses palpable'], 'Gastrointestinal': ['Nausea'],
                   'Genitourinary': ['Urinary catheter', 'Urine dark amber'], 'Integumentary': ['Warm|Hot', 'Flushed', 'Bruising'],
                   'Incision or wound': ['Drain in place'], 'Pain': ['Abdominal pain']},
        'avoid': {'Neurological': ['Confused'], 'Integumentary': ['Petechiae', 'Mottled', 'Oozing at puncture sites'],
                  'Incision or wound': ['Dressing saturated', 'Drain output bloody'], 'Pain': ['No pain']}},
    ('assessments', '1040'): {
        'expect': {'Neurological': ['Confused'], 'Cardiovascular': ['Tachycardic', 'Capillary refill 3 seconds or more', 'Peripheral pulses weak'],
                   'Genitourinary': ['Blood in urine', 'Decreased urine output'],
                   'Integumentary': ['Pale', 'Diaphoretic', 'Mottled', 'Fingers or toes dusky', 'Bruising', 'Petechiae'],
                   'Incision or wound': ['Incision oozing', 'Dressing saturated', 'Drain output bloody']},
        'avoid': {'Neurological': ['Oriented to person, place and time'], 'Cardiovascular': ['Capillary refill under 3 seconds'],
                  'Incision or wound': ['Dressing dry and intact', 'Incision edges approximated']}},
    ('assessments', '1500'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Cardiovascular': ['Tachycardic', 'Peripheral pulses palpable'],
                   'Genitourinary': ['Urinary catheter', 'Blood in urine'], 'Integumentary': ['Petechiae'], 'Incision or wound': ['Drain in place'], 'Pain': ['Abdominal pain']},
        'avoid': {'Neurological': ['Confused'], 'Integumentary': ['Mottled', 'Fingers or toes dusky'], 'Incision or wound': ['Dressing saturated']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('mar', 'm-hep', '0800'): {'acceptStatus': ['Held']},
    ('carePlans', '0845'): {'accept': ['Risk for bleeding', 'Risk for shock'], 'priority': [1]},
    ('carePlans', '1500'): {'accept': ['Ineffective peripheral tissue perfusion', 'Deficient fluid volume', 'Risk for shock', 'Risk for bleeding'], 'priority': [1]},
    ('interprofessional', '1830'): {'accept': ['Pharmacy']},
    ('teaching', '1700'): {'accept': ['Signs of bleeding to report', 'Bleeding precautions'], 'acceptRegex': 'bleed',
                           'learners': ['Client', 'Spouse or partner'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
