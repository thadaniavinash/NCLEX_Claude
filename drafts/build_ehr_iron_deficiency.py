"""Simulated EHR scenario: iron deficiency anemia from upper GI blood loss (blood disorders).

Different from NURS 1021 Unit 1 Case Study 4 (heavy menstrual bleeding and a vegan diet): here a 72-year-old who has
taken naproxen daily for knee arthritis (with low-dose aspirin) is admitted with dizziness, a near-faint and black
stools; Hb 68 g/L, small pale cells, ferritin 6 µg/L. On Day 2 the student finds the client faint in the bathroom
after a large maroon stool (rebleed), calls the provider, records the red cells, and cares for the client after an
urgent endoscopy (NSAID gastric ulcer with a visible vessel, treated). IV iron is given before the end of the shift.
One checkpoint sets the client's results against the other anemias.

Facts checked against:
- Merck Manual Professional Edition, "Iron Deficiency Anemia" (2025): in adults (men and postmenopausal women) iron
  deficiency means blood loss, usually from the GI tract, until proved otherwise; microcytic, hypochromic cells, low
  ferritin (below 30 µg/L), low transferrin saturation, high TIBC; treatment of the cause and iron replacement (oral,
  or IV when oral is not tolerated or losses continue); transfusion for severe symptomatic anemia.
- Merck Manual Professional Edition, "Gastrointestinal Bleeding" and "Peptic Ulcer Disease" (2025): melena and a high
  urea with a normal creatinine point to an upper GI source; NSAIDs and aspirin cause ulcers; orthostatic changes show
  significant volume loss; IV proton pump inhibitor; endoscopy within 24 hours (sooner when unstable) with endoscopic
  therapy for a visible vessel; test for H. pylori; stop NSAIDs.
- Health Canada product monograph for ferric derisomaltose: 1000 mg IV over at least 20 minutes; watch for
  hypersensitivity during and for 30 minutes after the infusion.
- Care after upper endoscopy with sedation: nothing by mouth until the gag reflex returns; watch for perforation
  (severe abdominal or chest pain, fever) and rebleeding.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js. Written for teaching; flagged for clinician
review.
Run: python3 drafts/build_ehr_iron_deficiency.py
"""
from ehr_common import *

MED = 'Internal medicine service'
GI = 'Gastroenterology service'
ALL_CHECKS = ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup']

scenario = {
    'id': 'iron-deficiency-gi-bleed',
    'version': 3,
    'title': 'Iron deficiency anemia from GI blood loss',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: iron deficiency anemia',
    'draft': True,
    'authorReview': 'New scenario (blood disorders: iron deficiency). Please review: naproxen 500 mg twice daily plus aspirin 81 mg for a year; Hb 68 g/L, MCV 72 fL, ferritin 6 µg/L, urea 18.4 mmol/L with creatinine 84 µmol/L; orthostatic drop at 0800; the rebleed at 1015 (maroon stool, BP 88/52 mm Hg) and the telephone orders (bolus, second unit, pantoprazole 80 mg then 8 mg/h, endoscopy moved to 1130); endoscopy: gastric ulcer with a visible vessel, clips and epinephrine; ferric derisomaltose 1000 mg IV at 1800; the differential matrix; aspirin held; physiotherapy entry and NSAID teaching. RN-focus revision (Dec 2026): the opening checkpoint now matches clients described by bedside findings (with a few key results) to the type of anemia, rows in a random order, with the nursing focus of each type in the rationale; a delegation question (what to assign to a UCP) was added after the endoscopy. Accuracy review (25 Dec 2026): the hemoglobin after the second unit is now 75 g/L (64 before it; one unit raises it by about 10 g/L), it was 84.',
    'summary': 'A 72-year-old who takes naproxen every day is admitted with black stools and an Hb of 68 g/L, and bleeds again on the morning of the endoscopy.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 6B-10 on the medical unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission.',
        'The client was admitted last night with dizziness, a near-faint and black stools. The hemoglobin is 68 g/L and an endoscopy is booked for this afternoon. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back and red cells are ordered for 0900.'},
        {'id': 'tp2', **at(2, '1030'), 'title': 'A change in the client',
         'brief': 'The first unit of red cells was given 0900–1000. At 1015 you hear a thud from the bathroom. It is now 1030.'},
        {'id': 'tp3', **at(2, '1300'), 'title': 'After the endoscopy', 'requires': ['sbar'],
         'brief': 'The provider was called at 1030. The endoscopy was moved up to 1130; the client came back to the unit at 1240. It is now 1300.'},
        {'id': 'tp4', **at(2, '1600'), 'title': 'Reassessment',
         'brief': 'The 1500 results are back. You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'Ferric derisomaltose was due at 1800. The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'R. D.', 'age': 72, 'sex': 'Male', 'mrn': '0027 6619', 'codeStatus': 'Full code',
        'allergies': [{'agent': 'Codeine', 'reaction': 'constipation and confusion'}], 'isolation': 'None', 'diet': 'NPO for endoscopy',
        'heightCm': 176, 'weightKg': 82, 'room': '6B-10', 'admitted': at(1, '2100'),
        'diagnosis': 'Iron deficiency anemia; upper GI bleeding (melena); NSAID use', 'attending': MED,
    },
    'bannerChanges': [{**at(2, '1430'), 'field': 'diet', 'value': 'Clear fluids'}],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is lying in bed and says, “I got dizzy when I stood up to use the urinal, so I sat back down.” No abdominal pain; mild aching in both knees.',
            'Monitor lying: P 96 beats/min, regular; BP 118/70 mm Hg; SpO₂ 96% on room air. Oral temperature 36.6° C. Respirations 18 breaths/min; breath sounds clear.',
            'Standing for 1 minute with help: P 120 beats/min, BP 98/60 mm Hg; the client says the room is spinning and sits down.',
            'Alert and oriented. Skin and conjunctivae pale; nail beds pale; the corners of the mouth are cracked. Capillary refill under 3 seconds. No edema.',
            'Abdomen soft, not tender; bowel sounds present. One black, tarry, sticky stool at 0600 (about 250 mL). NPO since midnight for the endoscopy.',
            'Voided 350 mL of yellow urine at 0700.',
            'The 18 G IV in the left forearm has no redness, swelling or pain; it flushes easily; the dressing is dry and intact. 0.9% sodium chloride at 75 mL/h.',
            'The client walks with a cane at home; has not fallen in the past 3 months. Moves freely in bed.',
            'Pantoprazole 40 mg IV is due at 0800.',
        ]},
        {**at(2, '1030'), 'text': [
            'At 1015 the client got up alone to the bathroom and passed a large maroon stool with clots. You found the client sitting on the bathroom floor, pale and sweaty, saying, “Everything went grey.” The client did not hit the head and has no pain.',
            'Back in bed with the head flat and legs raised. Monitor: P 128 beats/min, BP 88/52 mm Hg, SpO₂ 95% on room air. Oral temperature 36.4° C. Respirations 24 breaths/min.',
            'Alert, oriented, anxious. Skin pale, cool and clammy. Capillary refill 3 seconds; radial pulses weak.',
            'Abdomen soft, mildly tender in the upper abdomen; bowel sounds hyperactive. The stool in the commode: about 400 mL, maroon with clots.',
            'The first unit of red cells finished at 1000 (before: T 36.6° C, P 94 beats/min, BP 116/68 mm Hg; at 15 minutes: T 36.6° C, P 94 beats/min, BP 118/70 mm Hg; no reaction).',
        ]},
        {**at(2, '1300'), 'text': [
            'Back from endoscopy at 1240. The client is drowsy but easy to rouse and says, “My throat is numb.”',
            'Monitor: P 104 beats/min, BP 112/66 mm Hg, SpO₂ 95% on 2 L/min by nasal cannula. Oral temperature 36.5° C. Respirations 16 breaths/min; breath sounds clear.',
            'Alert when spoken to; oriented. Skin pale, warm. Capillary refill under 3 seconds.',
            'Abdomen soft, not distended, mild bloating, no pain. No stool or vomiting since the endoscopy.',
            'The second red cell unit is running (started 1100 before the endoscopy). Pantoprazole infusion at 8 mg/h. The throat spray was given at 1140; the client has not been tested for a gag reflex yet.',
        ]},
        {**at(2, '1600'), 'text': [
            'The client is awake and sitting up and says, “I feel much stronger. Can I have something to eat?” Swallowing sips of water without coughing since 1430.',
            'Monitor: P 90 beats/min, BP 122/72 mm Hg (standing 1 minute: P 98 beats/min, BP 116/70 mm Hg, no dizziness), SpO₂ 97% on room air. Oral temperature 36.7° C. Respirations 16 breaths/min.',
            'Alert and oriented. Pale but warm. Abdomen soft, not tender. No stool since 1015.',
            'Hb 75 g/L at 1500 after 2 units.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s spouse is visiting and asks, “What can my partner take for the knees now? The naproxen was the only thing that worked.” The client listens and asks about aspirin too.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting after supper (clear fluids and a soft diet tolerated).',
            'Monitor: P 86 beats/min, BP 124/74 mm Hg, SpO₂ 97% on room air. Oral temperature 36.8° C. Respirations 16 breaths/min.',
            'No stool since 1015; abdomen soft. Voided 900 mL since 0700.',
            'Ferric derisomaltose 1000 mg IV in 100 mL 0.9% sodium chloride is due at 1800 over 20 minutes.',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '2200'), 'type': 'History and physical', 'author': MED, 'sections': [
            ['Reason for admission', 'Dizziness and a near-faint at home; black stools for 3 days; short of breath on the stairs for a month.'],
            ['History', 'Osteoarthritis of both knees; takes naproxen 500 mg twice daily (over the counter) for a year and aspirin 81 mg daily (prescribed after a transient ischemic attack 5 years ago). Hypertension. No previous ulcers. Colonoscopy 4 years ago normal.'],
            ['Medications', 'Naproxen 500 mg twice daily, aspirin 81 mg daily, ramipril 5 mg daily, acetaminophen as needed.'],
            ['Examination', 'P 104 beats/min, BP 112/66 mm Hg lying; dizzy on standing. Pale. Abdomen soft. Rectal: black tarry stool.'],
            ['Results', 'Hb 70 g/L, MCV 72 fL, platelets 420 × 10⁹/L, ferritin 6 µg/L, urea 18.4 mmol/L, creatinine 84 µmol/L, INR 1.0.'],
            ['Assessment and plan', 'Upper GI bleeding, probably an NSAID ulcer, with iron deficiency anemia from chronic and acute loss. Stop naproxen; hold aspirin and ramipril. Pantoprazole 40 mg IV every 12 hours. Endoscopy Day 2 at 1300; NPO from midnight. Red cells 1 unit Day 2 at 0900 (symptomatic). IV iron once the bleeding is controlled.'],
        ]},
        {'id': 'event', **at(2, '1045'), 'type': 'Event note', 'author': MED, 'sections': [
            ['Called at 1030', 'Near-faint in the bathroom at 1015 after a large maroon stool with clots; P 128 beats/min, BP 88/52 mm Hg; no head injury.'],
            ['Assessment', 'Active upper GI rebleed with hypovolemia.'],
            ['Plan', 'Second large-bore IV; 0.9% sodium chloride 500 mL bolus; second unit of red cells now; pantoprazole 80 mg IV bolus then 8 mg/h; endoscopy moved to 1130; Hb STAT and at 1500.'],
        ]},
        {'id': 'scope', **at(2, '1230'), 'type': 'Procedure note', 'author': GI, 'sections': [
            ['Procedure', 'Upper endoscopy 1130–1215 under sedation (midazolam 2 mg, fentanyl 50 mcg IV); throat spray.'],
            ['Findings', 'A 12 mm ulcer in the gastric antrum with a visible vessel and fresh blood. Biopsies for H. pylori.'],
            ['Treatment', 'Epinephrine injection and 2 clips; bleeding stopped.'],
            ['Plan', 'Pantoprazole infusion 8 mg/h for 72 hours. Nothing by mouth until the gag reflex returns, then clear fluids; soft diet tonight if no pain. No NSAIDs. Aspirin: restart in 3–5 days if no rebleeding (secondary prevention after a transient ischemic attack); discuss with the medical team. Watch for rebleeding and perforation (severe pain, fever, a rigid abdomen).'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '2130'), 'by': EVENING, 'text': 'Admitted from the emergency department at 2100. Dizzy on standing; up only with help. Naproxen and aspirin stopped; the client is aware.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 72-year-old in 6B-10 with black stools and Hb 68 g/L, probably an NSAID ulcer. Background: naproxen twice daily and aspirin for a year; admitted at 2100; codeine allergy. Assessment: P 96 beats/min, BP 118/70 mm Hg lying; one black tarry stool at 0600; NPO since midnight. Recommendation: red cells at 0900; pantoprazole at 0800; endoscopy at 1300 with consent signed; check orthostatic vital signs; up only with help.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports dizziness on standing. Lying P 96 beats/min, BP 118/70 mm Hg; standing P 120 beats/min, BP 98/60 mm Hg with dizziness. Pale skin, conjunctivae and nail beds; cracked corners of the mouth. One black tarry stool at 0600. Abdomen soft, not tender. NPO for endoscopy. Reminded to call for help before getting up; bed low, call bell within reach.'},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'text': 'At 1015 found the client sitting on the bathroom floor after getting up alone; large maroon stool with clots (about 400 mL). Did not hit the head; no pain. Returned to bed with help, head flat, legs raised. P 128 beats/min, BP 88/52 mm Hg, RR 24 breaths/min, SpO₂ 95%. Pale, cool, clammy; anxious. Abdomen mildly tender in the upper abdomen; bowel sounds hyperactive.'},
        {**at(2, '1030'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: near-faint in the bathroom at 1015 after a large maroon stool with clots; P 128 beats/min, BP 88/52 mm Hg. Background: upper GI bleeding from probable NSAID ulcer, Hb 68 g/L this morning, one unit of red cells finished at 1000; endoscopy booked for 1300. Assessment: pale, cool, clammy, anxious, RR 24 breaths/min, SpO₂ 95%; no head injury; upper abdomen mildly tender. I think the client is bleeding again. Recommendation: please assess now; I am asking for fluids, more blood and an earlier endoscopy. Telephone orders received at 1035, read back and verified.'},
        {**at(2, '1120'), 'by': PRIMARY, 'text': 'Second IV (18 G, right forearm) at 1040. 500 mL bolus 1040–1100. Pantoprazole 80 mg IV at 1045, infusion 8 mg/h from 1050. Second red cell unit started at 1100 after the bedside check. To endoscopy at 1120 with the nurse.'},
        {**at(2, '1300'), 'by': PRIMARY, 'role': 'student', 'text': 'Back from endoscopy at 1240: ulcer with a visible vessel treated with epinephrine and clips. Drowsy, rousable, oriented. P 104 beats/min, BP 112/66 mm Hg, SpO₂ 95% on 2 L/min. Abdomen soft, mild bloating, no pain. Throat numb: NPO until the gag reflex returns. Second unit running without a reaction. Head of the bed at 30 degrees; side rails up while drowsy; call bell in hand.'},
        {**at(2, '1430'), 'by': PRIMARY, 'text': 'Gag reflex present at 1430; swallowed sips without coughing. Clear fluids started. Oxygen stopped, SpO₂ 96%. Second unit completed at 1400.'},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Lying P 90 beats/min, BP 122/72 mm Hg; standing P 98 beats/min, BP 116/70 mm Hg, no dizziness. T 36.7° C, SpO₂ 97% on room air. Alert. Abdomen soft, not tender; no stool since 1015. Tolerating clear fluids. Hb 75 g/L at 1500.'},
    ],

    'assessments': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented; dizzy on standing.'],
            ['Respiratory', 'RR 18 breaths/min, clear.'],
            ['Cardiovascular', 'P 96 beats/min lying, 120 standing; capillary refill under 3 seconds; no edema.'],
            ['Gastrointestinal', 'Abdomen soft, not tender; bowel sounds present; black tarry stool at 0600; NPO.'],
            ['Genitourinary', 'Voiding yellow urine.'],
            ['Musculoskeletal', 'Knee aching; walks with a cane.'],
            ['Integumentary', 'Pale skin, conjunctivae and nail beds; cracked corners of the mouth.'],
            ['Pain', 'Knees, aching.'],
        ]},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert, oriented; anxious; “everything went grey”; no head injury.'],
            ['Cardiovascular', 'P 128 beats/min; BP 88/52 mm Hg; radial pulses weak; capillary refill 3 seconds.'],
            ['Gastrointestinal', 'Large maroon stool with clots; upper abdomen mildly tender; hyperactive bowel sounds.'],
            ['Integumentary', 'Pale, cool, clammy.'],
            ['Psychosocial', 'Anxious.'],
        ]},
        {**at(2, '1300'), 'by': PRIMARY, 'role': 'student', 'title': 'Post-procedure assessment', 'systems': [
            ['Neurological', 'Drowsy, easy to rouse; oriented.'],
            ['Respiratory', 'RR 16 breaths/min, clear; oxygen 2 L/min.'],
            ['Cardiovascular', 'P 104 beats/min; capillary refill under 3 seconds.'],
            ['Gastrointestinal', 'Abdomen soft, mild bloating, no pain; throat numb; no stool or vomiting since the endoscopy; NPO.'],
            ['Integumentary', 'Pale, warm.'],
        ]},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented; no dizziness standing.'],
            ['Cardiovascular', 'P 90 beats/min lying, 98 standing.'],
            ['Gastrointestinal', 'Abdomen soft, not tender; tolerating clear fluids; no stool since 1015.'],
            ['Integumentary', 'Pale, warm.'],
        ]},
    ],

    'admissionHistory': {**at(1, '2130'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“My stools have been black for days and I nearly passed out in the kitchen.”'],
        ['Functional status', 'Independent with a cane; drives; gardens.'],
        ['Support', 'Lives with a spouse.'],
    ]},

    'vitals': [
        {**at(1, '2130'), 'by': EVENING, 't': 36.5, 'p': 104, 'rr': 18, 'sbp': 112, 'dbp': 66, 'spo2': 96, 'pain': 2},
        {**at(2, '0400'), 'by': NIGHT, 't': 36.6, 'p': 98, 'rr': 18, 'sbp': 116, 'dbp': 68, 'spo2': 96, 'pain': 2},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 36.6, 'p': 96, 'rr': 18, 'sbp': 118, 'dbp': 70, 'spo2': 96, 'pain': 2},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 't': 36.4, 'p': 128, 'rr': 24, 'sbp': 88, 'dbp': 52, 'spo2': 95},
        {**at(2, '1100'), 'by': PRIMARY, 't': 36.5, 'p': 112, 'rr': 20, 'sbp': 102, 'dbp': 60, 'spo2': 96},
        {**at(2, '1300'), 'by': PRIMARY, 'role': 'student', 't': 36.5, 'p': 104, 'rr': 16, 'sbp': 112, 'dbp': 66, 'spo2': 95, 'o2': 'NC 2 L/min'},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 't': 36.7, 'p': 90, 'rr': 16, 'sbp': 122, 'dbp': 72, 'spo2': 97, 'pain': 2},
        {**at(2, '1830'), 'by': PRIMARY, 't': 36.8, 'p': 86, 'rr': 16, 'sbp': 124, 'dbp': 74, 'spo2': 97, 'pain': 2},
    ],

    'orders': [
        {'id': 'o1', **at(1, '2200'), 'type': 'Admission', 'text': 'Admit to the medical unit, Internal medicine service. Condition: guarded.'},
        {'id': 'o2', **at(1, '2200'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '2200'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours, with orthostatic vital signs at 0800 and 1600. Notify for SBP below 95 mm Hg, P above 115 beats/min, more black or maroon stool, or vomiting blood. Up with help only.'},
        {'id': 'o4', **at(1, '2200'), 'type': 'Diet', 'text': 'NPO from midnight for endoscopy.', 'changes': [{**at(2, '1430'), 'status': 'Changed', 'note': 'Clear fluids once the gag reflex returns; soft diet tonight'}]},
        {'id': 'o5', **at(1, '2200'), 'type': 'IV', 'text': '0.9% sodium chloride IV at 75 mL/h.'},
        {'id': 'o6', **at(1, '2200'), 'type': 'Medication', 'text': 'Pantoprazole 40 mg IV every 12 hours (0800, 2000).', 'changes': [{**at(2, '1035'), 'status': 'Changed', 'note': '80 mg IV bolus, then 8 mg/h infusion for 72 hours'}]},
        {'id': 'o7', **at(1, '2200'), 'type': 'Medication', 'text': 'Discontinue naproxen. Hold aspirin and ramipril.'},
        {'id': 'o8', **at(1, '2200'), 'type': 'Medication', 'text': 'Acetaminophen 650 mg PO every 6 hours as needed for pain (when not NPO). Maximum 3 g in 24 hours.'},
        {'id': 'o9', **at(1, '2200'), 'type': 'Procedure', 'by': GI, 'text': 'Upper endoscopy Day 2 at 1300. Consent signed.', 'changes': [{**at(2, '1035'), 'status': 'Changed', 'note': 'Moved to 1130'}, {**at(2, '1230'), 'status': 'Completed'}]},
        {'id': 'o10', **at(1, '2200'), 'type': 'Blood product', 'text': 'Red cells 1 unit IV on Day 2 at 0900 over 1 hour. Consent signed.', 'changes': [{**at(2, '1000'), 'status': 'Completed'}]},
        {'id': 'o11', **at(1, '2200'), 'type': 'Laboratory', 'text': 'CBC, ferritin, iron studies, urea, creatinine, INR at 0600; group and screen.', 'changes': [{**at(2, '0650'), 'status': 'Resulted'}]},
        {'id': 'o12', **at(2, '1035'), 'type': 'IV', 'mode': 'Telephone order, read back and verified', 'text': 'Start a second IV (18 G or larger). 0.9% sodium chloride 500 mL IV bolus over 20 minutes.'},
        {'id': 'o13', **at(2, '1035'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Red cells 1 more unit IV now over 1–2 hours.', 'changes': [{**at(2, '1400'), 'status': 'Completed'}]},
        {'id': 'o14', **at(2, '1035'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Pantoprazole 80 mg IV bolus now, then 8 mg/h IV infusion.'},
        {'id': 'o15', **at(2, '1035'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Vital signs every 15 minutes until endoscopy. Bed rest; commode at the bedside with help.'},
        {'id': 'o16', **at(2, '1035'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'Hb now and at 1500.', 'changes': [{**at(2, '1520'), 'status': 'Resulted'}]},
        {'id': 'o17', **at(2, '1300'), 'type': 'Medication', 'by': MED, 'text': 'Ferric derisomaltose 1000 mg IV in 100 mL 0.9% sodium chloride over 20 minutes at 1800. Vital signs before, during and 30 minutes after.'},
    ],

    'mar': [
        {'id': 'm-panto', 'order': 'o6', 'name': 'Pantoprazole', 'dose': '40 mg', 'route': 'IV', 'kind': 'scheduled', 'times': ['0800', '2000'],
         'admin': [{**at(1, '2200'), 'by': EVENING, 'status': 'Given', 'for': '2000', 'note': 'First dose'},
                   {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'}]},
        {'id': 'm-panto-bolus', 'order': 'o14', 'name': 'Pantoprazole bolus', 'dose': '80 mg', 'route': 'IV', 'kind': 'once',
         'admin': [{**at(2, '1045'), 'by': PRIMARY, 'status': 'Given'}]},
        {'id': 'm-panto-inf', 'order': 'o14', 'name': 'Pantoprazole infusion', 'dose': '8 mg/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(2, '1050'), 'rate': 8}],
         'admin': [{**at(2, '1050'), 'by': PRIMARY, 'status': 'Started', 'note': '8 mg/h'}]},
        {'id': 'm-ns', 'order': 'o5', 'name': '0.9% sodium chloride', 'dose': '75 mL/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(1, '2130'), 'rate': 75}],
         'admin': [{**at(1, '2130'), 'by': EVENING, 'status': 'Started', 'note': '75 mL/h'}]},
        {'id': 'm-bolus', 'order': 'o12', 'name': '0.9% sodium chloride bolus', 'dose': '500 mL', 'route': 'IV over 20 min', 'kind': 'once',
         'admin': [{**at(2, '1040'), 'by': PRIMARY, 'status': 'Started'}, {**at(2, '1100'), 'by': PRIMARY, 'status': 'Completed'}]},
        {'id': 'm-apap', 'order': 'o8', 'name': 'Acetaminophen', 'dose': '650 mg', 'route': 'PO', 'kind': 'prn', 'everyHours': 6, 'mgPerDose': 650, 'maxMgPerDay': 3000,
         'assess': ['pain'], 'prnReasons': ['Pain'], 'admin': []},
        {'id': 'm-fdi', 'order': 'o17', 'name': 'Ferric derisomaltose', 'dose': '1000 mg in 100 mL', 'route': 'IV over 20 min', 'kind': 'once', 'showLab': 'Ferritin',
         'admin': [{**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Over 20 minutes; no reaction at 30 minutes'}]},
    ],

    'sbarResponse': {'provider': MED, 'says': 'This sounds like a rebleed. Start a second large IV and give 500 mL of 0.9% sodium chloride over 20 minutes. Give a second unit of red cells now. Give pantoprazole 80 mg IV now and start the infusion at 8 mg an hour. I have called gastroenterology: they will scope at 1130. Vital signs every 15 minutes until then, bed rest with the commode and help, and send an Hb now and at 1500. Call me if the pressure stays below 90 after the bolus or the client vomits blood.',
                     'orders': ['o12', 'o13', 'o14', 'o15', 'o16']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Male: 125–170 g/L', 'results': [{**at(1, '2000'), 'value': '70', 'flag': 'L'}, {**at(2, '0600'), 'value': '68', 'flag': 'L'}, {**at(2, '1040'), 'value': '64', 'flag': 'L'}, {**at(2, '1500'), 'value': '75', 'flag': 'L'}]},
        {'name': 'MCV', 'range': '80–100 fL', 'results': [{**at(2, '0600'), 'value': '72', 'flag': 'L'}]},
        {'name': 'Reticulocytes', 'range': '0.5%–1.5%', 'results': [{**at(2, '0600'), 'value': '1.2%'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(2, '0600'), 'value': '420', 'flag': 'H'}]},
        {'name': 'Ferritin', 'range': 'Male: 24–336 µg/L', 'results': [{**at(2, '0600'), 'value': '6', 'flag': 'L'}]},
        {'name': 'Iron', 'range': 'Male: 12–31 µmol/L', 'results': [{**at(2, '0600'), 'value': '4', 'flag': 'L'}]},
        {'name': 'TIBC', 'range': '45–81 µmol/L', 'results': [{**at(2, '0600'), 'value': '88', 'flag': 'H'}]},
        {'name': 'Transferrin saturation', 'range': '0.20–0.50', 'results': [{**at(2, '0600'), 'value': '0.05', 'flag': 'L'}]},
        {'name': 'Urea', 'range': '2.1–8.0 mmol/L', 'results': [{**at(2, '0600'), 'value': '18.4', 'flag': 'H'}]},
        {'name': 'Creatinine', 'range': 'Male: 49–93 µmol/L', 'results': [{**at(2, '0600'), 'value': '84'}]},
        {'name': 'INR', 'range': '0.9–1.2', 'results': [{**at(2, '0600'), 'value': '1.0'}]},
        {'name': 'Peripheral blood smear', 'range': '', 'results': [{**at(2, '0600'), 'value': 'Small, pale red cells (microcytic, hypochromic); pencil cells'}]},
    ],
    'imaging': [],
    'micro': [{'title': 'Gastric biopsy for H. pylori', 'collected': at(2, '1200'), 'results': [{**at(2, '1800'), 'text': 'Rapid urease test negative. Histology to follow.'}]}],
    'infusions': [
        {'name': 'IV 0.9% sodium chloride', 'rates': [{**at(1, '2130'), 'rate': 75}]},
        {'name': 'Pantoprazole infusion (8 mg/h)', 'rates': [{**at(2, '1050'), 'rate': 10}]},
    ],
    'io': [
        {**at(2, '0600'), 'by': NIGHT, 'kind': 'output', 'route': 'Stool', 'amount': 250, 'note': 'Black, tarry'},
        {**at(2, '0700'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 350, 'note': 'Yellow'},
        {**at(2, '1015'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Stool', 'amount': 400, 'note': 'Maroon with clots'},
        {**at(2, '1400'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 1100, 'note': 'Red cells 2 units (600 mL); bolus 500 mL'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 900, 'note': 'Since 0700, voided'},
    ],
    'glucose': [],
    'weights': [{**at(1, '2130'), 'by': EVENING, 'kg': 82.0, 'note': 'Bed scale'}],
    'lines': [
        {'name': 'Peripheral IV, 18 G, left forearm', 'inserted': at(1, '1900'), 'insertedBy': 'Emergency department nurse', 'checks': [
            {**at(2, '0000'), 'by': NIGHT, 'text': 'No redness or swelling; infusing.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'}]},
        {'name': 'Peripheral IV, 18 G, right forearm', 'inserted': at(2, '1040'), 'insertedBy': PRIMARY, 'checks': [
            {**at(2, '1600'), 'by': PRIMARY, 'text': 'No redness or swelling; pantoprazole infusing.'}]},
    ],
    'respiratory': [{**at(2, '1240'), 'by': PRIMARY, 'text': 'Oxygen 2 L/min after sedation; SpO₂ 95%.'}, {**at(2, '1430'), 'by': PRIMARY, 'text': 'Oxygen stopped; SpO₂ 96% on room air.'}],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'Crutches, cane or walker', 15],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Weak', 10], ['Mental status', 'Overestimates or forgets limits', 15]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Rarely moist', 4], ['Activity', 'Walks occasionally', 3],
            ['Mobility', 'No limitation', 4], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'No apparent problem', 3]]),
    ],

    'transfusions': [
        {**at(2, '1000'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0433 26 810341 (B Rh positive)',
         'checks': ALL_CHECKS, 'start': '0900',
         'pre': {'t': 36.6, 'p': 94, 'rr': 18, 'sbp': 116, 'dbp': 68, 'spo2': 96}, 'at15': {'t': 36.6, 'p': 94, 'rr': 18, 'sbp': 118, 'dbp': 70, 'spo2': 96},
         'rate': 'Over 1 hour', 'volume': 300, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Left forearm IV. Completed at 1000.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match']}},
        {**at(2, '1400'), 'by': PRIMARY, 'product': 'Packed red blood cells', 'unitNo': 'C0433 26 810356 (B Rh positive)',
         'checks': ALL_CHECKS, 'start': '1100',
         'pre': {'t': 36.5, 'p': 112, 'rr': 20, 'sbp': 102, 'dbp': 60, 'spo2': 96}, 'at15': {'t': 36.5, 'p': 108, 'rr': 20, 'sbp': 106, 'dbp': 62, 'spo2': 96},
         'rate': 'Over 2 hours', 'volume': 300, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1400.'},
    ],

    'carePlanProblems': [
        'Risk for falls', 'Deficient fluid volume', 'Activity intolerance', 'Risk for bleeding', 'Risk for aspiration', 'Acute pain',
        'Chronic pain', 'Deficient knowledge', 'Anxiety', 'Imbalanced nutrition: less than body requirements',
    ],
    'teachingTopics': [
        'Avoiding NSAIDs and managing arthritis pain safely', 'Signs of GI bleeding to report', 'Iron-rich foods', 'What to expect after IV iron',
        'Taking a proton pump inhibitor', 'Getting up safely with anemia',
    ],
    'carePlans': [
        {'id': 'cp-falls', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for falls', 'priority': 1,
         'relatedTo': 'Risk factors: Hb 68 g/L with orthostatic hypotension (BP 118/70 → 98/60 mm Hg standing), ongoing GI blood loss, age 72, cane, gets up alone (Morse 75).',
         'evidence': '',
         'goal': 'Through the shift, the client calls before getting up, has no falls, and has no dizziness on standing by 1600.',
         'interventions': [
             ['Bed low, call bell and urinal within reach, bed alarm on; commode at the bedside.', 'Reduces trips to the bathroom alone.'],
             ['Dangle before standing; stand with help; check for dizziness.', 'Allows the blood pressure to adjust.'],
             ['Give the red cells and IV fluids as ordered.', 'Restores volume and oxygen-carrying capacity.'],
             ['Check orthostatic vital signs at 1600.', 'Shows whether the volume is restored.'],
             ['Report any black or maroon stool at once.', 'A rebleed causes sudden faintness and falls.'],
         ]},
        {'id': 'cp-know', **at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'problem': 'Deficient knowledge', 'priority': 2,
         'relatedTo': 'Related to not knowing that naproxen and aspirin cause stomach ulcers and bleeding.',
         'evidence': 'Took over-the-counter naproxen twice daily with aspirin for a year; asks what to take for knee pain.',
         'goal': 'Before discharge, the client names NSAIDs to avoid, a safe pain plan, and signs of bleeding to report.',
         'interventions': [
             ['Explain how NSAIDs and aspirin damage the stomach lining, using the endoscopy result.', 'Links the cause to the event.'],
             ['List common NSAIDs by name, including cold remedies.', 'Many over-the-counter products contain NSAIDs.'],
             ['Plan knee pain relief: acetaminophen on schedule, physiotherapy, heat, weight-bearing exercise.', 'Effective alternatives reduce the urge to restart naproxen.'],
             ['Teach signs of bleeding: black or maroon stool, vomiting blood or “coffee grounds”, dizziness.', 'Early care prevents shock.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-falls', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'A near-fall at 1015 when the client got up alone during a rebleed (no injury). Since then the client has called before every move. No dizziness standing at 1600 (BP 116/70 mm Hg, P 98 beats/min); Hb 75 g/L.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1300'), 'by': GI, 'discipline': 'Provider', 'communication': 'Discussed by telephone',
         'problem': 'Aspirin after a transient ischemic attack and a bleeding NSAID ulcer.', 'goal': 'Balance stroke prevention and rebleeding.',
         'plan': 'Aspirin held; medical team to decide on restarting in 3–5 days with continued pantoprazole. No NSAIDs.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Physiotherapy', 'communication': 'Referral sent',
         'problem': 'Knee osteoarthritis pain without naproxen; deconditioned after anemia.', 'goal': 'Walks with the cane with pain 3/10 or less using non-drug strategies.',
         'plan': 'Physiotherapist to assess tomorrow: strengthening exercises, heat, cane use, and an outpatient program.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Avoiding NSAIDs and managing arthritis pain safely',
         'learners': ['Client', 'Spouse or partner'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Wants to learn'],
         'barriers': 'Worried about knee pain without naproxen; listened and built the plan with the client.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'Naproxen, ibuprofen, diclofenac and aspirin can cause stomach ulcers and bleeding; check labels of cold and pain remedies; do not restart aspirin until the doctor says so; acetaminophen on a schedule (no more than 3 g a day), heat and exercises for the knees; call for black or maroon stools, vomiting blood or coffee-ground material, or feeling faint. Dark stools are also expected for a while from swallowed blood, but not new ones after a few days.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “No naproxen or ibuprofen, check the labels, Tylenol and the exercises instead, and black stool means I call.” The spouse read the list of NSAID names on the handout.',
         'followUp': 'Physiotherapy tomorrow; review iron-rich foods with the dietitian if needed.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 6B-10: R. D., MRN 0027 6619.',
         'situation': '72-year-old with iron deficiency anemia from an NSAID gastric ulcer, who rebled at 1015 and had endoscopic treatment at 1130; stable since.',
         'background': 'Naproxen twice daily and aspirin for a year. Hb 68 g/L, ferritin 6 µg/L on admission. At 1015 near-faint on the bathroom floor after a large maroon stool, BP 88/52 mm Hg, no injury. Given a bolus, 2 units of red cells (no reactions), pantoprazole 80 mg then 8 mg/h. Endoscopy: 12 mm antral ulcer with a visible vessel, epinephrine and clips. Ferric derisomaltose 1000 mg IV at 1800, no reaction. Aspirin and ramipril held. Codeine allergy.',
         'assessment': 'At 1830: P 86 beats/min, BP 124/74 mm Hg, SpO₂ 97% on room air, T 36.8° C. Not dizzy standing at 1600. Abdomen soft; no stool since 1015. Tolerating a soft diet. Hb 75 g/L at 1500.',
         'recommendation': 'Vital signs every 4 hours; call for P above 115 beats/min, SBP below 95 mm Hg, black or maroon stool, vomiting blood, or severe abdominal pain or fever (perforation).\nPantoprazole infusion 8 mg/h for 72 hours.\nUp with help only; commode at the bedside.\nCBC at 0600. Physiotherapy tomorrow; aspirin decision by the medical team.',
         'synthesis': True},
    ],

    'checkpoints': [
        anemia_checkpoint('Iron deficiency anemia',
            'Dizzy on standing, pale nail beds, cracked mouth corners, black stools, takes naproxen; Hb 68 g/L, MCV 72 fL, ferritin 6 µg/L',
            '<b>Iron deficiency anemia</b> (this client): without iron the marrow makes small, pale cells (low MCV); the ferritin, the iron store, is very low. In an older adult the cause is blood loss until proved otherwise, here from the stomach (black, tarry stools while taking an NSAID). <i>Nursing focus:</i> the dizziness on standing shows the client cannot yet compensate for the blood lost, so the priorities are fall prevention (help to stand, commode at the bedside), watching for more bleeding (stool colour, pulse and blood pressure), and later teaching about NSAIDs and iron.',
            ['Thalassemia', 'Megaloblastic anemia', 'Anemia of chronic kidney disease'], 33),
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client was found on the bathroom floor after a large maroon stool.',
         'questions': [
             {'step': 2, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client is most likely experiencing [[drop0]], as shown by [[drop1]] and [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a vasovagal faint from straining', 'correct': False},
                         {'text': 'active GI bleeding with hypovolemia', 'correct': True},
                         {'text': 'a hemolytic transfusion reaction', 'correct': False},
                         {'text': 'a transient ischemic attack', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a large maroon stool with clots', 'correct': True},
                         {'text': 'the low ferritin', 'correct': False},
                         {'text': 'cracked corners of the mouth', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a pulse of 128 beats/min with a BP of 88/52 mm Hg', 'correct': True},
                         {'text': 'a temperature of 36.4° C', 'correct': False},
                         {'text': 'an SpO₂ of 95%', 'correct': False}]},
                 ]},
                 'explanation': 'Maroon stool with clots after black stools means brisk bleeding: blood passed quickly enough that it was not fully digested. A rapid pulse with a low blood pressure, pallor and clammy skin show that the volume lost is large (hypovolemia). This is an emergency: the provider is called at once.<br><br>A vasovagal faint does not explain the maroon stool or the persistent tachycardia. A hemolytic reaction would start during the transfusion with fever and back pain; the unit finished without a reaction. A transient ischemic attack causes focal neurological signs, not a grey-out with hypotension. The low ferritin and cracked mouth corners show the chronic iron deficiency, not the acute bleed.',
             }},
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'After helping the client back to bed, which action should the nurse take first?',
                 'options': [
                     {'text': 'Give acetaminophen for the knee pain from the fall.', 'correct': False},
                     {'text': 'Complete a safety event report for the fall.', 'correct': False},
                     {'text': 'Lay the client flat with the legs raised and call the provider at once.', 'correct': True},
                     {'text': 'Offer clear fluids to replace the lost volume.', 'correct': False},
                 ],
                 'explanation': 'The client is in early hypovolemic shock from a rebleed: lying flat with the legs raised improves blood flow to the brain while the provider is called for fluids, blood and urgent endoscopy. The client must stay NPO for the endoscopy and cannot replace blood loss by drinking.<br><br>The safety report is completed later. The client has no pain from the fall; acetaminophen is not the priority.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'After the endoscopy',
         'intro': 'The client is back on the unit after sedation and endoscopic treatment.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Check the gag reflex before giving any fluids', 'correctIndex': 0},
                 {'text': 'Give the client water now because of the dry, numb throat', 'correctIndex': 1},
                 {'text': 'Report severe abdominal pain, a rigid abdomen or fever at once', 'correctIndex': 0},
                 {'text': 'Watch the stools and vital signs for rebleeding', 'correctIndex': 0},
                 {'text': 'Give naproxen for the knee pain now that the ulcer is treated', 'correctIndex': 1},
                 {'text': 'Keep the call bell in reach and the bed low while the client is drowsy', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> the throat spray numbs the gag reflex; fluids are given only once it returns, to prevent aspiration. Endoscopic treatment can perforate the stomach (severe pain, a rigid abdomen, fever) and the ulcer can rebleed in the first 72 hours (new black or maroon stool, a rising pulse, a falling blood pressure). Sedation causes drowsiness and falls.<br><br><b>Not indicated:</b> water before the gag reflex returns risks aspiration. NSAIDs caused the ulcer and are stopped for good; acetaminophen is used for pain.',
         }},
             {'step': 4, 'question': {
                 'type': 'select_all', 'preamble': '',
                 'stem': 'The nurse works with an unregulated care provider (UCP) for the rest of the shift. Which tasks are appropriate to assign to the UCP? <b>Select all that apply.</b>',
                 'options': [
                     {'text': 'Empty the commode and tell the nurse the colour of any stool', 'correct': True},
                     {'text': 'Check the gag reflex before the client’s first drink', 'correct': False},
                     {'text': 'Help the client wash and change position in bed', 'correct': True},
                     {'text': 'Assess the abdomen for pain and rigidity', 'correct': False},
                     {'text': 'Take and record the vital signs on schedule and report them to the nurse', 'correct': True},
                     {'text': 'Teach the client which pain medications to avoid at home', 'correct': False},
                     {'text': 'Help the client walk to the bathroom for the first time after the sedation', 'correct': False},
                 ],
                 'explanation': 'The nurse can assign a UCP tasks that are routine, have a predictable outcome and need no nursing judgment, with clear instructions on what to report and when. Assessment, evaluation, teaching, medication decisions and the care of an unstable client stay with the nurse, who remains accountable for the client.<br><br>Here, emptying the commode (and reporting black or maroon stool), hygiene and turning, and scheduled vital signs in a client who is now stable can be assigned. Checking the gag reflex and the abdomen are assessments; teaching is the nurse’s role; and the first walk after sedation, in a client who nearly fainted this morning, needs the nurse’s judgment at the bedside.',
             }},
         ]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with the findings at 1025, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings at 1025. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'P 86 beats/min, BP 124/74 mm Hg (P 128, BP 88/52 at 1025)', 'correctIndex': 0},
                 {'text': 'No stool since 1015', 'correctIndex': 0},
                 {'text': 'Hb 75 g/L (64 g/L at 1040)', 'correctIndex': 0},
                 {'text': 'Ferritin 6 µg/L (before the IV iron)', 'correctIndex': 1},
                 {'text': 'No dizziness on standing (dizzy at 0800)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> endoscopic treatment stopped the bleeding, and fluids and red cells restored the volume and hemoglobin, so the pulse, blood pressure and orthostatic tolerance are back to normal.<br><br><b>No change:</b> the iron stores are still empty: red cells raise the hemoglobin but replace only a little iron. The IV iron given at 1800 refills the stores over the next weeks, and the ferritin and Hb are rechecked in 4–8 weeks.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0700'): 'tp1', ('mar', 'm-panto', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1025'): 'tp2', ('assessments', '1025'): 'tp2', ('io', '1015'): 'tp2', ('nursingNotes', '1025'): 'tp2', ('nursingNotes', '1030'): 'tp2', ('transfusions', '1000'): 'tp2',
    ('vitals', '1300'): 'tp3', ('assessments', '1300'): 'tp3', ('nursingNotes', '1300'): 'tp3',
    ('vitals', '1600'): 'tp4', ('assessments', '1600'): 'tp4', ('nursingNotes', '1600'): 'tp4', ('carePlans', '1600'): 'tp4',
    ('io', '1800'): 'tp5', ('mar', 'm-fdi', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time', 'Dizziness'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Capillary refill under 3 seconds', 'No edema'], 'Gastrointestinal': ['Bowel sounds present', 'Abdomen soft, non-tender', 'Black or bloody stool'],
                   'Genitourinary': ['Voiding'], 'Integumentary': ['Pale'], 'Pain': ['Joint pain']},
        'avoid': {'Integumentary': ['Jaundice', 'Petechiae'], 'Gastrointestinal': ['Vomiting'], 'Cardiovascular': ['Edema']}},
    ('assessments', '1025'): {
        'expect': {'Neurological': ['Alert', 'Dizziness'], 'Cardiovascular': ['Tachycardic', 'Peripheral pulses weak'],
                   'Gastrointestinal': ['Black or bloody stool'], 'Integumentary': ['Pale', 'Cool', 'Diaphoretic'], 'Psychosocial': ['Anxious']},
        'avoid': {'Neurological': ['Headache', 'Confused'], 'Integumentary': ['Warm', 'Flushed'], 'Gastrointestinal': ['Abdomen soft, non-tender']}},
    ('assessments', '1300'): {
        'expect': {'Neurological': ['Drowsy'], 'Respiratory': ['Breath sounds clear', 'Oxygen in use'], 'Integumentary': ['Pale', 'Warm']},
        'avoid': {'Gastrointestinal': ['Vomiting', 'Black or bloody stool', 'Tolerating diet'], 'Respiratory': ['Laboured']}},
    ('assessments', '1600'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Gastrointestinal': ['Abdomen soft, non-tender', 'Tolerating diet'], 'Integumentary': ['Pale', 'Warm']},
        'avoid': {'Neurological': ['Dizziness'], 'Gastrointestinal': ['Black or bloody stool', 'Vomiting'], 'Cardiovascular': ['Tachycardic']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Risk for falls', 'Deficient fluid volume', 'Activity intolerance'], 'priority': [1]},
    ('carePlans', '1600'): {'accept': ['Deficient knowledge', 'Risk for bleeding'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Physiotherapy']},
    ('teaching', '1700'): {'accept': ['Avoiding NSAIDs and managing arthritis pain safely', 'Signs of GI bleeding to report'], 'acceptRegex': 'nsaid|naproxen|bleed',
                           'learners': ['Client', 'Spouse or partner'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
