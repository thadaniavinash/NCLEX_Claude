"""Simulated EHR scenario: severe aplastic anemia with a febrile non-hemolytic transfusion reaction (blood disorders).

Different from NURS 1021 Unit 1 Case Study 5 (benzene exposure, neutropenic fever, ATG): here a 22-year-old with
severe aplastic anemia who is waiting for a stem cell transplant from a matched sibling is admitted with a fever while
neutropenic. On Day 2 the student gives irradiated red cells; 20 minutes in, the client has chills and a temperature
rise of 1.4° C without other signs (febrile non-hemolytic reaction, a diagnosis made only after hemolysis and a
contaminated unit are ruled out). In the afternoon a nosebleed starts with platelets 9 × 10⁹/L. One checkpoint sets
the client's results against the other anemias.

Facts checked against:
- Merck Manual Professional Edition, "Aplastic Anemia" (2025): pancytopenia with a low reticulocyte count and a
  hypocellular marrow; normocytic or slightly macrocytic; severe when the neutrophils are below 0.5 × 10⁹/L, platelets
  below 20 × 10⁹/L and reticulocytes below 1%; treatment: stem cell transplant from a matched sibling for younger
  clients, otherwise immunosuppression; transfusions as needed, ideally not from family members if a transplant is
  planned, with irradiated, leukoreduced products.
- Merck Manual Professional Edition, "Complications of Transfusion" (2025) and Canadian Blood Services, Clinical Guide
  to Transfusion, "Febrile non-hemolytic transfusion reactions": fever of 38° C or more with a rise of at least 1° C,
  chills or rigors, without other signs; stop the transfusion, rule out hemolysis and bacterial contamination (return
  the unit; blood cultures from the client and the unit if rigors or a high fever), give acetaminophen; with rigors
  or in a neutropenic client the unit is not restarted.
- Merck Manual Professional Edition, "Epistaxis" (2025): sit up and lean forward; pinch the soft part of the nose
  continuously for 10–15 minutes; platelets for a bleeding client with thrombocytopenia.
- Neutropenic precautions and platelet thresholds (prophylactic below 10 × 10⁹/L; bleeding) from Merck and Canadian
  Blood Services.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js. Written for teaching; flagged for clinician
review.
Run: python3 drafts/build_ehr_aplastic_anemia.py
"""
from ehr_common import *

HEME = 'Hematology service'
ALL_CHECKS = ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup']

scenario = {
    'id': 'aplastic-anemia-transfusion',
    'version': 3,
    'title': 'Aplastic anemia, transfusion reaction',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: aplastic anemia',
    'draft': True,
    'authorReview': 'New scenario (blood disorders: aplastic anemia). Please review: severe aplastic anemia waiting for a matched sibling transplant, admitted with neutropenic fever (cefepime); irradiated, leukoreduced products; the febrile non-hemolytic reaction at 0920 (T 37.4 → 38.8° C with rigors, BP stable) and the answer-key reaction record (not restarted; cultures from the client and the unit); acetaminophen before the second unit; the nosebleed at 1415 with platelets 9 × 10⁹/L and the platelet order; the differential matrix (aplastic vs iron deficiency vs megaloblastic vs anemia of CKD); the care plans, social work entry and teaching. RN-focus revision (Dec 2026): the opening checkpoint now matches clients described by bedside findings (with a few key results) to the type of anemia, rows in a random order, with the nursing focus of each type in the rationale; a delegation question (what to assign to a UCP) was added to the nosebleed checkpoint. Accuracy review (25 Dec 2026): the bleeding goal is now evaluated as partly met (the nosebleed took 70 minutes to stop), and the 0000 note no longer mentions 0500.',
    'summary': 'A 22-year-old with severe aplastic anemia, waiting for a stem cell transplant, has a febrile reaction to a red cell transfusion and later a nosebleed with a platelet count of 9.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 8A-02 (a single room with neutropenic precautions) on the hematology unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission.',
        'The client has severe aplastic anemia and is waiting for a stem cell transplant from a sibling; the client was admitted last night with a fever and a very low neutrophil count. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back and red cells are ordered.'},
        {'id': 'tp2', **at(2, '0930'), 'title': 'During the transfusion',
         'brief': 'You and the primary nurse started the red cells at 0900. At 0920 the client calls you back: “I’m freezing.” It is now 0930.'},
        {'id': 'tp3', **at(2, '1145'), 'title': 'A second unit', 'requires': ['sbar'],
         'brief': 'The provider was called at 0925 and gave orders at 0935. A new unit of red cells is ready for 1215; it is now 1145.'},
        {'id': 'tp4', **at(2, '1430'), 'title': 'A nosebleed',
         'brief': 'The second unit finished at 1415. At 1415 the client’s nose started to bleed. The 1400 results are back. It is now 1430.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'K. W.', 'age': 22, 'sex': 'Male', 'mrn': '0083 1150', 'codeStatus': 'Full code',
        'allergies': [], 'isolation': 'Neutropenic precautions', 'diet': 'Regular, food-safety precautions',
        'heightCm': 178, 'weightKg': 70, 'room': '8A-02', 'admitted': at(1, '2130'),
        'diagnosis': 'Severe aplastic anemia; fever with neutropenia', 'attending': HEME,
    },
    'bannerChanges': [],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is sitting in a chair by the window and says, “I’m tired all the time, and I get short of breath on the stairs.” No pain.',
            'Monitor: P 104 beats/min, regular; BP 112/64 mm Hg; SpO₂ 98% on room air. Oral temperature 37.4° C (38.6° C at 2200). Respirations 18 breaths/min; breath sounds clear.',
            'Alert and oriented. Skin and conjunctivae pale; warm and dry. Capillary refill under 3 seconds. Soft systolic murmur.',
            'Scattered petechiae on both lower legs; a 3 cm bruise on the left thigh. No bleeding from the gums. The mouth has no sores.',
            'Voided clear yellow urine. Bowel sounds present; ate most of the breakfast.',
            'The PICC in the right upper arm (two lumens) has no redness, swelling or pain at the site; both lumens flush easily; the dressing is dry and intact, changed 3 days ago.',
            'The client walks steadily without help and knows to call for help. Turns and moves freely; skin intact except for the bruises.',
        ]},
        {**at(2, '0930'), 'text': [
            'You and the primary nurse checked the unit at the bedside at 0855: consent signed, order checked, identity matches the wristband, unit number and group match, irradiated and leukoreduced as ordered, not expired, blood set with a filter and 0.9% sodium chloride. You started it at 0900 through the PICC.',
            'Before the transfusion (0855): T 37.4° C, P 102 beats/min, RR 18 breaths/min, BP 114/66 mm Hg, SpO₂ 98% on room air.',
            'At 0915 (15 minutes): T 37.6° C, P 104 beats/min, RR 18 breaths/min, BP 112/64 mm Hg, SpO₂ 98%. No symptoms.',
            'At 0920 the client is shaking under the blankets and says, “I’m freezing.” T 38.8° C, P 118 beats/min, RR 20 breaths/min, BP 118/68 mm Hg, SpO₂ 98%. No back pain, chest tightness, shortness of breath, hives or itching; breath sounds clear. The client voided clear yellow urine at 0922. About 60 mL has run in.',
            'The primary nurse stopped the transfusion at 0921, disconnected the blood set and ran 0.9% sodium chloride with new tubing through the PICC; you stayed with the client. The label and identity match on a second check.',
        ]},
        {**at(2, '1145'), 'text': [
            'The shaking stopped by 1000. The client says, “I feel better, just tired.”',
            'Monitor: P 100 beats/min, BP 116/66 mm Hg, SpO₂ 98% on room air. Oral temperature 37.8° C. Respirations 18 breaths/min.',
            'Blood cultures from the PICC and a peripheral vein were drawn at 0940; the bag and blood set went back to the blood bank at 0945.',
            'Acetaminophen 650 mg PO is ordered for 1145, 30 minutes before the new unit.',
        ]},
        {**at(2, '1430'), 'text': [
            'The client is sitting up holding tissues to the nose; bright red blood is dripping from the left nostril since 1415. The client says, “It won’t stop.” Some blood was swallowed; no vomiting.',
            'Monitor: P 108 beats/min, BP 120/70 mm Hg, SpO₂ 98% on room air. Oral temperature 37.6° C. Respirations 20 breaths/min.',
            'Alert and oriented, anxious. New petechiae on the upper arms where the blood pressure cuff sits. Gums ooze slightly when touched. No headache; pupils equal and reactive.',
            'The second unit finished at 1415 without a reaction (before: T 37.5° C, P 98 beats/min, BP 116/66 mm Hg; at 15 minutes: T 37.5° C, P 98 beats/min, BP 116/68 mm Hg).',
            'Cefepime 2 g IV was due at 1400 and has not been given yet. The second lumen of the PICC is free.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s older sibling (the stem cell donor) is visiting and asks how to keep the client safe from infection, and what to do about nosebleeds at home. The client is awake and wants to be part of it.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting in bed. No bleeding from the nose since 1530; a small clot in the left nostril. Gums no longer ooze.',
            'Monitor: P 94 beats/min, BP 118/68 mm Hg, SpO₂ 99% on room air. Oral temperature 37.3° C. Respirations 16 breaths/min.',
            'Pale but less tired after the red cells. Petechiae unchanged; no new bruises. Voiding; intake 1600 mL, output 1350 mL today.',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '2230'), 'type': 'History and physical', 'author': HEME, 'sections': [
            ['Reason for admission', 'Fever of 38.6° C at home with chills; known severe aplastic anemia.'],
            ['History of present illness', 'Diagnosed 7 weeks ago after bruising and fatigue; bone marrow biopsy: 10% cellularity, no abnormal cells. A sibling is a full HLA match; stem cell transplant planned in 3 weeks. Red cells about every 2 weeks and platelets weekly at the day clinic. Last red cells 12 days ago.'],
            ['Past history', 'None before this illness. No medications or chemicals linked to marrow failure were found; considered idiopathic (immune).'],
            ['Medications', 'Fluconazole 400 mg PO daily, acyclovir 400 mg PO twice daily (transplant work-up prophylaxis).'],
            ['Social', 'Second-year engineering student; lives with parents. No alcohol or drugs.'],
            ['Examination', 'T 38.6° C, P 112 beats/min, BP 110/62 mm Hg. Pale; petechiae on the legs. No mouth sores. PICC site clean. Chest clear.'],
            ['Results', 'WBC 1.1 × 10⁹/L, neutrophils 0.3 × 10⁹/L, Hb 72 g/L, platelets 16 × 10⁹/L.'],
            ['Assessment and plan', 'Fever with severe neutropenia. Blood cultures from the PICC and a vein, urine culture, chest X-ray; cefepime within 1 hour. Neutropenic precautions. Red cells if Hb below 70 g/L; platelets if below 10 × 10⁹/L or bleeding. All products irradiated and leukoreduced; no family donors.'],
        ]},
        {'id': 'prog1', **at(2, '0730'), 'type': 'Progress note', 'author': HEME, 'sections': [
            ['Subjective', 'Fever settled after acetaminophen at 0000; fatigue, short of breath on the stairs.'],
            ['Objective', 'T max 38.6° C. Hb 68 g/L, MCV 98 fL, reticulocytes 0.2%, neutrophils 0.3 × 10⁹/L, platelets 14 × 10⁹/L. Blood cultures no growth at 10 hours. Chest X-ray clear.'],
            ['Plan', 'Red cells 1 unit now, a second unit after; platelets if below 10 × 10⁹/L or bleeding. CBC at 1400. Continue cefepime. Transplant team aware of the admission.'],
        ]},
        {'id': 'rx', **at(2, '1000'), 'type': 'Event note', 'author': HEME, 'sections': [
            ['Called at 0925', 'Rigors and T 38.8° C 20 minutes into the red cells (rise of 1.4° C); BP, breathing and urine normal; no back pain or hives.'],
            ['Assessment', 'Probable febrile non-hemolytic reaction. Hemolysis and bacterial contamination to be ruled out; the client is also neutropenic, so infection must be considered.'],
            ['Plan', 'Do not restart the unit. Blood cultures from the client and culture of the unit; DAT, bilirubin and urinalysis. Acetaminophen before the next unit, given slowly with close checks. Continue cefepime.'],
        ]},
        {'id': 'prog2', **at(2, '1500'), 'type': 'Progress note', 'author': HEME, 'sections': [
            ['Course', 'DAT negative; bilirubin and urinalysis normal: no hemolysis. Second unit given without a reaction. Nosebleed at 1415 with platelets 9 × 10⁹/L.'],
            ['Plan', 'Platelets 1 dose now (irradiated). If the bleeding continues after the platelets and 15 minutes of pressure, ear, nose and throat to see the client for packing. CBC 1 hour after the platelets. Tranexamic acid not needed for now.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '2200'), 'by': EVENING, 'text': 'Admitted at 2130 to a single room with neutropenic precautions. T 38.6° C. Blood cultures drawn from the PICC and a peripheral vein at 2140; cefepime started at 2150 (within 1 hour of arrival).'},
        {**at(2, '0000'), 'by': NIGHT, 'text': 'T 38.4° C; acetaminophen 650 mg PO given. No bleeding.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 22-year-old in 8A-02 with severe aplastic anemia, admitted with a fever while neutropenic. Background: waiting for a transplant from a sibling in 3 weeks; red cells every 2 weeks; PICC in the right arm. Assessment: T 37.4° C this morning after 38.6° C; P 104 beats/min; pale and tired; petechiae on the legs. Neutrophils 0.3, Hb 68, platelets 14 at 0600. Recommendation: red cells ordered for this morning, irradiated; cefepime due at 1400; platelets if below 10 or bleeding.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports fatigue and shortness of breath on the stairs; no pain. T 37.4° C, P 104 beats/min, BP 112/64 mm Hg, SpO₂ 98% on room air. Pale skin and conjunctivae; soft systolic murmur. Petechiae on both lower legs, a 3 cm bruise on the left thigh, no oral sores or gum bleeding. PICC site clean, both lumens flush. Neutropenic precautions and hand hygiene reviewed. Consent for red cells signed.'},
        {**at(2, '0922'), 'by': PRIMARY, 'role': 'student', 'text': 'At 0920, 20 minutes into the red cells (about 60 mL given): rigors, T 38.8° C (37.4° C before), P 118 beats/min, BP 118/68 mm Hg, RR 20 breaths/min, SpO₂ 98%. No back pain, chest tightness, shortness of breath, hives or dark urine. Transfusion stopped at 0921; 0.9% sodium chloride with new tubing; label and identity rechecked: they match. Warm blankets. Provider and blood bank to be called.'},
        {**at(2, '0925'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: suspected transfusion reaction: rigors and a temperature of 38.8° C, up from 37.4° C, 20 minutes into a red cell unit. Background: severe aplastic anemia, neutrophils 0.3 × 10⁹/L, admitted with a fever on cefepime; irradiated red cells started at 0900, about 60 mL given. Assessment: P 118 beats/min, BP 118/68 mm Hg, RR 20 breaths/min, SpO₂ 98%; no back pain, breathing problems, hives or dark urine; the transfusion is stopped and the line kept open; the label and identity match. Recommendation: please assess the client; I am asking about cultures, whether to restart this unit, and an antipyretic. Orders received at 0935, read back and verified.'},
        {**at(2, '0945'), 'by': PRIMARY, 'text': 'Blood bank notified at 0926; bag, blood set and the reaction form returned at 0945. Blood cultures from the PICC and the left arm, DAT, bilirubin and urinalysis sent at 0940.'},
        {**at(2, '1145'), 'by': PRIMARY, 'role': 'student', 'text': 'Rigors stopped by 1000. T 37.8° C, P 100 beats/min, BP 116/66 mm Hg. DAT negative; urine clear. Acetaminophen 650 mg PO given at 1145 before the second unit, as ordered. The client knows to report chills, itching or breathing problems at once.'},
        {**at(2, '1430'), 'by': PRIMARY, 'role': 'student', 'text': 'Nosebleed from the left nostril since 1415. The client sitting up and leaning forward; pinching the soft part of the nose with continuous pressure since 1420; ice to the bridge of the nose. Gums ooze when touched; new petechiae on the upper arms. P 108 beats/min, BP 120/70 mm Hg. Platelets 9 × 10⁹/L at 1400. Provider notified; platelets ordered. Cefepime 1400 dose started at 1430.'},
        {**at(2, '1530'), 'by': PRIMARY, 'text': 'Platelets given 1445–1515 without a reaction. Nosebleed stopped at 1530 after pressure; about 60 mL of blood lost. Soft toothbrush replaced with sponge swabs.'},
    ],

    'assessments': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'RR 18 breaths/min, clear; short of breath on the stairs.'],
            ['Cardiovascular', 'P 104 beats/min, regular; soft systolic murmur; capillary refill under 3 seconds.'],
            ['Gastrointestinal', 'Bowel sounds present; eating well; no mouth sores.'],
            ['Genitourinary', 'Voiding clear yellow urine.'],
            ['Musculoskeletal', 'Walks steadily.'],
            ['Integumentary', 'Pale, warm, dry; petechiae on both lower legs; 3 cm bruise on the left thigh.'],
            ['Psychosocial', 'Tired; coping.'],
        ]},
        {**at(2, '1430'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented; no headache; pupils equal and reactive.'],
            ['Cardiovascular', 'P 108 beats/min.'],
            ['Gastrointestinal', 'Gums ooze when touched; some swallowed blood.'],
            ['Integumentary', 'Pale; new petechiae on the upper arms; nosebleed from the left nostril.'],
            ['Psychosocial', 'Anxious.'],
        ]},
    ],

    'admissionHistory': {**at(1, '2200'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“My temperature went up to 38.6 and the clinic told me to come in.”'],
        ['Functional status', 'Independent; attends classes online since the diagnosis.'],
        ['Support', 'Parents and an older sibling (the stem cell donor).'],
    ]},

    'vitals': [
        {**at(1, '2200'), 'by': EVENING, 't': 38.6, 'p': 112, 'rr': 20, 'sbp': 110, 'dbp': 62, 'spo2': 98, 'pain': 0},
        {**at(2, '0400'), 'by': NIGHT, 't': 37.6, 'p': 104, 'rr': 18, 'sbp': 110, 'dbp': 62, 'spo2': 98, 'pain': 0},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 37.4, 'p': 104, 'rr': 18, 'sbp': 112, 'dbp': 64, 'spo2': 98, 'pain': 0},
        {**at(2, '0920'), 'by': PRIMARY, 'role': 'student', 't': 38.8, 'p': 118, 'rr': 20, 'sbp': 118, 'dbp': 68, 'spo2': 98},
        {**at(2, '1000'), 'by': PRIMARY, 't': 38.2, 'p': 108, 'rr': 18, 'sbp': 116, 'dbp': 66, 'spo2': 98},
        {**at(2, '1145'), 'by': PRIMARY, 'role': 'student', 't': 37.8, 'p': 100, 'rr': 18, 'sbp': 116, 'dbp': 66, 'spo2': 98},
        {**at(2, '1430'), 'by': PRIMARY, 'role': 'student', 't': 37.6, 'p': 108, 'rr': 20, 'sbp': 120, 'dbp': 70, 'spo2': 98},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.3, 'p': 94, 'rr': 16, 'sbp': 118, 'dbp': 68, 'spo2': 99, 'pain': 0},
    ],

    'orders': [
        {'id': 'o1', **at(1, '2140'), 'type': 'Admission', 'text': 'Admit to the hematology unit, Hematology service. Single room; neutropenic precautions.'},
        {'id': 'o2', **at(1, '2140'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '2140'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours. Notify for T 38.0° C or higher, SBP below 90 mm Hg, any bleeding.'},
        {'id': 'o4', **at(1, '2140'), 'type': 'Diet', 'text': 'Regular diet with food-safety precautions (no raw or undercooked meat, eggs or fish; washed fruit and vegetables).'},
        {'id': 'o5', **at(1, '2140'), 'type': 'Nursing', 'text': 'Bleeding precautions: no IM injections, no rectal temperatures or medications; electric razor; soft toothbrush. Daily chlorhexidine shower.'},
        {'id': 'o6', **at(1, '2140'), 'type': 'Medication', 'text': 'Cefepime 2 g IV every 8 hours (2200, 0600, 1400).'},
        {'id': 'o7', **at(1, '2140'), 'type': 'Medication', 'text': 'Acetaminophen 650 mg PO every 6 hours as needed for temperature 38.0° C or higher (after cultures) or pain. Maximum 3 g in 24 hours.'},
        {'id': 'o8', **at(1, '2140'), 'type': 'Medication', 'text': 'Fluconazole 400 mg PO daily at 0900; acyclovir 400 mg PO twice daily (0900, 2100).'},
        {'id': 'o9', **at(1, '2140'), 'type': 'Blood product', 'text': 'All blood products irradiated and leukoreduced. No directed donations from family members.'},
        {'id': 'o10', **at(1, '2140'), 'type': 'Laboratory', 'text': 'CBC with differential, reticulocytes, ferritin, creatinine at 0600.', 'changes': [{**at(2, '0650'), 'status': 'Resulted'}]},
        {'id': 'o11', **at(2, '0730'), 'type': 'Blood product', 'text': 'Red cells 2 units IV, each over 2 hours. Consent obtained.', 'changes': [{**at(2, '0921'), 'status': 'Changed', 'note': 'Unit 1 stopped: reaction'}, {**at(2, '1415'), 'status': 'Completed'}]},
        {'id': 'o12', **at(2, '0730'), 'type': 'Laboratory', 'text': 'CBC at 1400.', 'changes': [{**at(2, '1405'), 'status': 'Resulted'}]},
        {'id': 'o13', **at(2, '0935'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Do not restart the red cell unit. Return the bag and blood set to the blood bank for culture. Vital signs every 15 minutes for 1 hour.'},
        {'id': 'o14', **at(2, '0935'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'Blood cultures from the PICC and a peripheral vein; DAT, bilirubin, urinalysis.', 'changes': [{**at(2, '1050'), 'status': 'Resulted'}]},
        {'id': 'o15', **at(2, '0935'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Acetaminophen 650 mg PO once at 1145, 30 minutes before the next red cell unit.'},
        {'id': 'o16', **at(2, '0935'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Next red cell unit (irradiated, leukoreduced) at 1215 over 2 hours; vital signs every 15 minutes for the first 30 minutes.'},
        {'id': 'o17', **at(2, '1435'), 'type': 'Blood product', 'text': 'Platelets 1 adult dose (irradiated) IV now over 30 minutes.', 'changes': [{**at(2, '1515'), 'status': 'Completed'}]},
        {'id': 'o18', **at(2, '1435'), 'type': 'Laboratory', 'text': 'CBC 1 hour after the platelets.', 'changes': [{**at(2, '1630'), 'status': 'Resulted'}]},
    ],

    'mar': [
        {'id': 'm-cef', 'order': 'o6', 'name': 'Cefepime', 'dose': '2 g', 'route': 'IV over 30 min', 'kind': 'scheduled', 'times': ['2200', '0600', '1400'],
         'admin': [{**at(1, '2150'), 'by': EVENING, 'status': 'Given', 'for': '2200'}, {**at(2, '0600'), 'by': NIGHT, 'status': 'Given', 'for': '0600'},
                   {**at(2, '1430'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'PICC, after the red cells', 'for': '1400'}]},
        {'id': 'm-fluc', 'order': 'o8', 'name': 'Fluconazole', 'dose': '400 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0900'],
         'admin': [{**at(2, '0900'), 'by': PRIMARY, 'status': 'Given', 'for': '0900'}]},
        {'id': 'm-acyc', 'order': 'o8', 'name': 'Acyclovir', 'dose': '400 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0900', '2100'],
         'admin': [{**at(2, '0900'), 'by': PRIMARY, 'status': 'Given', 'for': '0900'}]},
        {'id': 'm-apap', 'order': 'o7', 'name': 'Acetaminophen', 'dose': '650 mg', 'route': 'PO', 'kind': 'prn', 'everyHours': 6, 'mgPerDose': 650, 'maxMgPerDay': 3000,
         'assess': ['t', 'pain'], 'prnReasons': ['Temperature 38.0° C or higher', 'Pain'],
         'admin': [{**at(2, '0000'), 'by': NIGHT, 'status': 'Given', 'note': 'T 38.4° C'}]},
        {'id': 'm-apap-pre', 'order': 'o15', 'name': 'Acetaminophen (before the transfusion)', 'dose': '650 mg', 'route': 'PO', 'kind': 'once', 'assess': ['t'],
         'admin': [{**at(2, '1145'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'T 37.8° C', 'for': '1145'}]},
    ],

    'sbarResponse': {'provider': HEME, 'says': 'This is most likely a febrile non-hemolytic reaction, but with rigors and the neutropenia we have to rule out hemolysis and a contaminated unit. Do not restart that unit; send the bag and blood set back for culture. Draw blood cultures from the PICC and a peripheral vein, a DAT, bilirubin and a urinalysis. Vital signs every 15 minutes for an hour. Give acetaminophen 650 mg by mouth at 1145, then start a new irradiated unit at 1215, slowly, with vital signs every 15 minutes for the first 30 minutes. Keep the cefepime going.',
                     'orders': ['o13', 'o14', 'o15', 'o16']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Male: 125–170 g/L', 'results': [{**at(1, '2145'), 'value': '72', 'flag': 'L'}, {**at(2, '0600'), 'value': '68', 'flag': 'L'}, {**at(2, '1400'), 'value': '78', 'flag': 'L'}, {**at(2, '1615'), 'value': '79', 'flag': 'L'}]},
        {'name': 'MCV', 'range': '80–100 fL', 'results': [{**at(2, '0600'), 'value': '98'}]},
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(1, '2145'), 'value': '1.1', 'flag': 'L'}, {**at(2, '0600'), 'value': '1.0', 'flag': 'L'}, {**at(2, '1400'), 'value': '1.0', 'flag': 'L'}]},
        {'name': 'Neutrophils', 'range': '2.0–7.5 × 10⁹/L', 'results': [{**at(1, '2145'), 'value': '0.3', 'flag': 'L'}, {**at(2, '0600'), 'value': '0.3', 'flag': 'L'}, {**at(2, '1400'), 'value': '0.2', 'flag': 'L'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '2145'), 'value': '16', 'flag': 'L'}, {**at(2, '0600'), 'value': '14', 'flag': 'L'}, {**at(2, '1400'), 'value': '9', 'flag': 'L'}, {**at(2, '1615'), 'value': '38', 'flag': 'L'}]},
        {'name': 'Reticulocytes', 'range': '0.5%–1.5%', 'results': [{**at(2, '0600'), 'value': '0.2%', 'flag': 'L'}]},
        {'name': 'Ferritin', 'range': 'Male: 24–336 µg/L', 'results': [{**at(2, '0600'), 'value': '610', 'flag': 'H'}]},
        {'name': 'Vitamin B12', 'range': '133–675 pmol/L', 'results': [{**at(1, '2145'), 'value': '402'}]},
        {'name': 'Folate', 'range': '≥ 10.0 nmol/L', 'results': [{**at(1, '2145'), 'value': '24.6'}]},
        {'name': 'Creatinine', 'range': 'Male: 49–93 µmol/L', 'results': [{**at(2, '0600'), 'value': '78'}]},
        {'name': 'Direct antiglobulin test (DAT)', 'range': 'Negative', 'results': [{**at(2, '0940'), 'value': 'Negative'}]},
        {'name': 'Bilirubin, total', 'range': '3–17 µmol/L', 'results': [{**at(2, '0940'), 'value': '11'}]},
        {'name': 'Urinalysis', 'range': 'Blood negative', 'results': [{**at(2, '0940'), 'value': 'Blood negative; no hemoglobin'}]},
    ],
    'imaging': [{**at(1, '2200'), 'title': 'Chest X-ray', 'findings': 'Lungs clear. PICC tip in the lower superior vena cava.', 'impression': 'No pneumonia.'}],
    'micro': [
        {'title': 'Blood cultures × 2 (admission)', 'collected': at(1, '2140'), 'results': [{**at(2, '0800'), 'text': 'No growth at 10 hours.'}, {**at(2, '1800'), 'text': 'No growth at 20 hours.'}]},
        {'title': 'Blood cultures × 2 and culture of the red cell unit (reaction)', 'collected': at(2, '0940'), 'results': [{**at(2, '1800'), 'text': 'No growth at 8 hours.'}]},
    ],
    'infusions': [],
    'io': [
        {**at(2, '0600'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 450, 'note': 'Since 2200'},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 350, 'note': 'Breakfast fluids'},
        {**at(2, '1415'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 360, 'note': 'Red cells: 60 mL (unit 1, stopped) and 300 mL (unit 2)'},
        {**at(2, '1430'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Blood loss (weighed)', 'amount': 40, 'note': 'Nosebleed since 1415, tissues weighed; no vomiting'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 900, 'note': 'Since 0600, voided'},
    ],
    'glucose': [],
    'weights': [{**at(1, '2200'), 'by': EVENING, 'kg': 70.0, 'note': 'Standing scale'}],
    'lines': [
        {'name': 'PICC, 2 lumens, right upper arm', 'inserted': at(1, '0000'), 'insertedBy': 'Vascular access team (7 weeks ago)', 'checks': [
            {**at(1, '2200'), 'by': EVENING, 'text': 'Site clean; both lumens flush; dressing dry and intact.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; both lumens flush easily; dressing dry and intact (changed 3 days ago).'}]},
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
        {**at(2, '0930'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0425 26 506118 (irradiated, leukoreduced)',
         'checks': ALL_CHECKS, 'start': '0900',
         'pre': {'t': 37.4, 'p': 102, 'rr': 18, 'sbp': 114, 'dbp': 66, 'spo2': 98}, 'at15': {'t': 37.6, 'p': 104, 'rr': 18, 'sbp': 112, 'dbp': 64, 'spo2': 98},
         'rate': '150 mL/h', 'volume': 60, 'reaction': 'Suspected reaction',
         'signs': ['Fever or chills', 'Tachycardia'],
         'actions': ['Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Stayed with the client', 'Checked the vital signs', 'Notified the provider', 'Notified the blood bank', 'Rechecked the label and the client’s identity', 'Sent blood and urine samples', 'Returned the bag and tubing to the blood bank'],
         'comment': 'At 0920: rigors, T 38.8° C, P 118 beats/min, BP 118/68 mm Hg. No back pain, breathing problems, hives or dark urine. Stopped at 0921.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match'],
                     'signs': ['Fever or chills'], 'avoidSigns': ['Hypotension', 'Back or flank pain', 'Dark or red urine', 'Hives or itching', 'Wheezing'],
                     'actions': ['Stopped the transfusion', 'Kept the IV open with 0.9% sodium chloride and new tubing', 'Notified the provider', 'Notified the blood bank', 'Rechecked the label and the client’s identity'],
                     'avoidActions': ['Resumed the transfusion as ordered']}},
        {**at(2, '1415'), 'by': PRIMARY, 'product': 'Packed red blood cells', 'unitNo': 'C0425 26 506164 (irradiated, leukoreduced)',
         'checks': ALL_CHECKS, 'start': '1215',
         'pre': {'t': 37.5, 'p': 98, 'rr': 18, 'sbp': 116, 'dbp': 66, 'spo2': 98}, 'at15': {'t': 37.5, 'p': 98, 'rr': 18, 'sbp': 116, 'dbp': 68, 'spo2': 98},
         'rate': '150 mL/h', 'volume': 300, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'After acetaminophen at 1145. Completed at 1415.'},
        {**at(2, '1515'), 'by': PRIMARY, 'product': 'Platelets', 'unitNo': 'C0425 26 506190 (irradiated)',
         'checks': ALL_CHECKS[:7], 'start': '1445',
         'pre': {'t': 37.6, 'p': 106, 'rr': 18, 'sbp': 120, 'dbp': 70, 'spo2': 98}, 'at15': {'t': 37.6, 'p': 104, 'rr': 18, 'sbp': 118, 'dbp': 70, 'spo2': 98},
         'rate': 'Over 30 minutes', 'volume': 250, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1515.'},
    ],

    'carePlanProblems': [
        'Risk for infection', 'Risk for bleeding', 'Fatigue', 'Activity intolerance', 'Hyperthermia', 'Anxiety', 'Deficient knowledge', 'Ineffective coping',
    ],
    'teachingTopics': [
        'Preventing infection with a low neutrophil count', 'Managing a nosebleed', 'Bleeding precautions', 'Signs of a transfusion reaction to report',
        'Food safety with neutropenia', 'Preparing for the stem cell transplant',
    ],
    'carePlans': [
        {'id': 'cp-inf', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for infection', 'priority': 1,
         'relatedTo': 'Risk factors: neutrophils 0.3 × 10⁹/L from marrow failure, PICC, fever on admission.',
         'evidence': '',
         'goal': 'Through the shift, the client has no new signs of infection, the PICC site stays clean, and a temperature of 38.0° C or higher is reported within 15 minutes.',
         'interventions': [
             ['Hand hygiene before and after every contact; single room; no fresh flowers; screen visitors for illness.', 'Prevents transmission to a client who cannot fight infection.'],
             ['Temperature every 4 hours and with any chills; report 38.0° C or higher at once.', 'Fever may be the only sign of infection without neutrophils.'],
             ['Check the PICC site, mouth, skin and perianal area every shift.', 'Common entry points; redness and pus may be absent.'],
             ['Give the cefepime on time.', 'Empirical treatment of a fever with neutropenia.'],
             ['Food safety and daily chlorhexidine shower.', 'Reduces bacteria from food and skin.'],
         ]},
        {'id': 'cp-bleed', **at(2, '1430'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for bleeding', 'priority': 1,
         'relatedTo': 'Risk factors: platelets 9 × 10⁹/L from marrow failure.',
         'evidence': '',
         'goal': 'The nosebleed stops within 30 minutes of pressure and platelets, and no new bleeding appears through the shift.',
         'interventions': [
             ['Sit up, lean forward and pinch the soft part of the nose continuously for 10–15 minutes; ice to the bridge.', 'Pressure on the bleeding vessels; leaning forward keeps blood out of the throat.'],
             ['Give the platelets as ordered with the bedside checks.', 'Replaces the platelets the marrow cannot make.'],
             ['Check for headache, confusion, blood in the urine or stool, and new petechiae every 4 hours.', 'Finds bleeding into the brain or the gut early.'],
             ['Sponge swabs instead of a toothbrush; no blowing the nose, straining or IM injections.', 'Prevents new bleeding.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-bleed', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'The nosebleed stopped at 1530 after 70 minutes of pressure and platelets (the goal was 30 minutes); no bleeding since. Gums no longer ooze; no new bruises or petechiae. Platelets 38 × 10⁹/L at 1615.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1000'), 'by': 'Transplant coordinator', 'discipline': 'Nursing', 'communication': 'Discussed by telephone',
         'problem': 'Transplant in 3 weeks; admitted with a fever and a transfusion reaction.', 'goal': 'The transplant stays on schedule if the infection is ruled out.',
         'plan': 'Coordinator to visit tomorrow; transplant team informed of the reaction (irradiated, leukoreduced products continue; acetaminophen before red cells).'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Social work', 'communication': 'Referral sent',
         'problem': 'A university student facing a transplant; missed courses; anxious about the plan and the family’s finances.', 'goal': 'The client and family know the supports available for the transplant period.',
         'plan': 'Social worker to meet the client and family tomorrow: university accommodations, travel and lodging for the transplant centre, financial supports.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Preventing infection with a low neutrophil count',
         'learners': ['Client', 'Other family member'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Wants to learn'],
         'barriers': 'None; the sibling is the stem cell donor and very engaged.',
         'methods': ['Explanation', 'Demonstration', 'Written handout', 'Teach-back'],
         'content': 'Hand hygiene for the client and every visitor; avoid crowds and people who are ill; food safety; no gardening or cleaning litter boxes; check the temperature twice a day and with any chills; call the hematology clinic or go to the emergency department for 38.0° C or higher; keep the PICC dressing dry. For nosebleeds: sit up, lean forward, pinch the soft part of the nose for 15 minutes without letting go; go to the emergency department if it does not stop.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “If my temperature is 38 or more I call right away, even at night.” The sibling showed how to pinch the nose and lean forward.',
         'followUp': 'Review the transplant teaching booklet with the coordinator tomorrow.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 8A-02: K. W., MRN 0083 1150.',
         'situation': '22-year-old with severe aplastic anemia, admitted with a fever while neutropenic, who had a febrile reaction to red cells this morning and a nosebleed this afternoon.',
         'background': 'Waiting for a sibling stem cell transplant in 3 weeks. Neutropenic precautions; cefepime every 8 hours. At 0920 rigors and T 38.8° C 20 minutes into irradiated red cells: unit stopped, not restarted; cultures from the client and the unit; DAT negative, no hemolysis. Second unit after acetaminophen, no reaction. Nosebleed 1415–1530 with platelets 9 × 10⁹/L: pressure and 1 dose of platelets.',
         'assessment': 'At 1830: T 37.3° C, P 94 beats/min, BP 118/68 mm Hg, SpO₂ 99% on room air. No bleeding since 1530; clot in the left nostril; petechiae unchanged. Hb 79 g/L, platelets 38 × 10⁹/L at 1615; neutrophils 0.2 × 10⁹/L. Cultures no growth so far.',
         'recommendation': 'Temperature every 4 hours: call for 38.0° C or higher. Cefepime due at 2200; acyclovir at 2100.\nBleeding checks every 4 hours; no nose blowing; sponge swabs. Platelets if below 10 × 10⁹/L or bleeding.\nAny red cells: irradiated and leukoreduced, acetaminophen 30 minutes before, close checks for the first 30 minutes.\nSocial work referral sent; transplant coordinator visits tomorrow.',
         'synthesis': True},
    ],

    'checkpoints': [
        anemia_checkpoint('Aplastic anemia',
            'Tired, short of breath on the stairs, petechiae on both legs, fever overnight; Hb 68 g/L, neutrophils 0.3 × 10⁹/L, platelets 14 × 10⁹/L, reticulocytes 0.2%',
            '<b>Aplastic anemia</b> (this client): the marrow makes too few cells of every kind, so the red cells, neutrophils and platelets are all low (pancytopenia) and the reticulocyte count is very low. Each low count brings its own nursing priority: tiredness and breathlessness (plan rest, help with activity), fever with almost no neutrophils (neutropenic precautions; a temperature of 38.0° C or higher is reported at once, because infection can turn to sepsis within hours), and petechiae with a platelet count of 14 (bleeding precautions: soft toothbrush, electric razor, no IM injections, no rectal temperatures, watch for headache or confusion).',
            ['Iron deficiency anemia', 'Megaloblastic anemia', 'Anemia of chronic kidney disease'], 31),
        {'id': 'cj2', 'tp': 'tp2', 'title': 'During the transfusion',
         'intro': 'The client has chills 20 minutes into the red cells.',
         'questions': [
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'At 0920 the client has rigors and a temperature of 38.8° C (37.4° C before the transfusion). Which action should the nurse take first?',
                 'options': [
                     {'text': 'Give acetaminophen and continue the transfusion at the same rate.', 'correct': False},
                     {'text': 'Stop the transfusion and keep the IV open with 0.9% sodium chloride.', 'correct': True},
                     {'text': 'Slow the transfusion and recheck the temperature in 30 minutes.', 'correct': False},
                     {'text': 'Draw blood cultures through the blood set.', 'correct': False},
                 ],
                 'explanation': 'A temperature rise of 1° C or more with rigors during a transfusion is a suspected reaction: the nurse stops the transfusion first, keeps the line open with 0.9% sodium chloride and new tubing, checks the label and identity, and calls the provider and the blood bank. Only after hemolysis and a contaminated unit are ruled out is it called a febrile non-hemolytic reaction.<br><br>Continuing or slowing the transfusion gives more of a unit that may be incompatible or contaminated. Cultures are drawn from the PICC and a peripheral vein, never through the blood set.',
             }},
             {'step': 2, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client’s findings are most consistent with [[drop0]], but [[drop1]] must be ruled out because [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'an allergic reaction', 'correct': False},
                         {'text': 'a febrile non-hemolytic reaction', 'correct': True},
                         {'text': 'circulatory overload', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a hemolytic reaction or a contaminated unit', 'correct': True},
                         {'text': 'iron overload', 'correct': False},
                         {'text': 'a drug allergy to cefepime', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'the client has had many transfusions', 'correct': False},
                         {'text': 'fever and rigors can be the first signs of both', 'correct': True},
                         {'text': 'the blood pressure is high', 'correct': False}]},
                 ]},
                 'explanation': 'Fever and rigors with a stable blood pressure, clear lungs, no back pain, hives or dark urine fit a febrile non-hemolytic reaction (from white cell fragments and cytokines in the unit; less common with leukoreduced blood, but still seen in clients who have had many transfusions). Fever and rigors are also the first signs of an acute hemolytic reaction and of a bacterially contaminated unit, which can be fatal, so the unit is returned for culture, blood cultures and a DAT are sent, and the unit is not restarted. In this neutropenic client, a new infection is also possible.<br><br>An allergic reaction causes hives and itching; circulatory overload causes breathlessness, crackles and a high blood pressure.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp4', 'title': 'A nosebleed',
         'intro': 'The client has a nosebleed with a platelet count of 9 × 10⁹/L.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Have the client sit up and lean forward', 'correctIndex': 0},
                 {'text': 'Tilt the head back to stop the blood running out', 'correctIndex': 1},
                 {'text': 'Pinch the soft part of the nose without letting go for 10–15 minutes', 'correctIndex': 0},
                 {'text': 'Ask the client to blow the nose to clear the clots every 5 minutes', 'correctIndex': 1},
                 {'text': 'Check for headache and a change in level of consciousness', 'correctIndex': 0},
                 {'text': 'Take the next temperature rectally to avoid the mouth', 'correctIndex': 1},
             ]},
             'explanation': '<b>Indicated:</b> sitting up and leaning forward keeps blood out of the throat and stomach (swallowed blood causes vomiting and hides the amount lost); continuous pressure on the soft part of the nose compresses the bleeding vessels at the front of the nasal septum. With platelets below 10 × 10⁹/L, bleeding into the brain is the most dangerous complication, so headache and level of consciousness are checked.<br><br><b>Not indicated:</b> tilting the head back sends blood down the throat. Blowing the nose dislodges the clot. Rectal temperatures are avoided in neutropenic and thrombocytopenic clients (injury, bleeding and infection).',
         }},
             {'step': 4, 'question': {
                 'type': 'select_all', 'preamble': '',
                 'stem': 'The nurse works with an unregulated care provider (UCP) for the rest of the shift. Which tasks are appropriate to assign to the UCP? <b>Select all that apply.</b>',
                 'options': [
                     {'text': 'Help with mouth care using a soft sponge swab', 'correct': True},
                     {'text': 'Take the temperature rectally to avoid the nose bleeding again', 'correct': False},
                     {'text': 'Measure and record the intake and output', 'correct': True},
                     {'text': 'Decide whether the nosebleed needs a call to the provider', 'correct': False},
                     {'text': 'Also care for the client with influenza in the next room', 'correct': False},
                     {'text': 'Take the oral temperature every 4 hours and report 38.0° C or higher at once', 'correct': True},
                     {'text': 'Give the acetaminophen before the next unit', 'correct': False},
                 ],
                 'explanation': 'The nurse can assign a UCP tasks that are routine, have a predictable outcome and need no nursing judgment, with clear instructions on what to report and when. Assessment, evaluation, teaching, medication decisions and the care of an unstable client stay with the nurse, who remains accountable for the client.<br><br>Here, gentle mouth care, intake and output, and scheduled oral temperatures with a clear reporting rule can be assigned. A rectal temperature can injure the bowel lining and cause bleeding or infection. Deciding whether to call the provider is nursing judgment, and giving medications is not a UCP task. Assigning the same UCP to a client with influenza risks carrying the infection to a client with almost no neutrophils.',
             }},
         ]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with this morning, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings this morning. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'Hb 79 g/L (68 g/L at 0600)', 'correctIndex': 0},
                 {'text': 'Neutrophils 0.2 × 10⁹/L (0.3 × 10⁹/L at 0600)', 'correctIndex': 1},
                 {'text': 'Platelets 38 × 10⁹/L after the platelets (14 × 10⁹/L at 0600)', 'correctIndex': 0},
                 {'text': 'No bleeding since 1530', 'correctIndex': 0},
                 {'text': 'Temperature 37.3° C (38.8° C at 0920)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> the red cells raised the hemoglobin; the platelets stopped the nosebleed and raised the count for now (transfused platelets last only a few days); the fever of the reaction has settled.<br><br><b>No change:</b> the neutrophil count does not respond to transfusions; it stays very low until the marrow recovers after the transplant, so neutropenic precautions and temperature checks continue.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '0920'): 'tp2', ('transfusions', '0930'): 'tp2', ('nursingNotes', '0922'): 'tp2', ('nursingNotes', '0925'): 'tp2',
    ('vitals', '1145'): 'tp3', ('nursingNotes', '1145'): 'tp3', ('mar', 'm-apap-pre', '1145'): 'tp3',
    ('vitals', '1430'): 'tp4', ('assessments', '1430'): 'tp4', ('nursingNotes', '1430'): 'tp4', ('io', '1430'): 'tp4', ('carePlans', '1430'): 'tp4', ('mar', 'm-cef', '1430'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Tachycardic', 'Capillary refill under 3 seconds'], 'Gastrointestinal': ['Bowel sounds present', 'Tolerating diet'],
                   'Genitourinary': ['Voiding', 'Urine pale yellow'], 'Musculoskeletal': ['Steady gait'],
                   'Integumentary': ['Pale', 'Petechiae', 'Bruising'], 'Psychosocial': ['Tired']},
        'avoid': {'Gastrointestinal': ['Bleeding gums'], 'Integumentary': ['Oozing at puncture sites', 'Jaundice'], 'Neurological': ['Confused']}},
    ('assessments', '1430'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Cardiovascular': ['Tachycardic'],
                   'Gastrointestinal': ['Bleeding gums'], 'Integumentary': ['Pale', 'Petechiae'], 'Psychosocial': ['Anxious']},
        'avoid': {'Neurological': ['Headache', 'Confused'], 'Gastrointestinal': ['Black or bloody stool']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Risk for infection'], 'priority': [1]},
    ('carePlans', '1430'): {'accept': ['Risk for bleeding'], 'priority': [1]},
    ('interprofessional', '1830'): {'accept': ['Social work']},
    ('teaching', '1700'): {'accept': ['Preventing infection with a low neutrophil count', 'Food safety with neutropenia', 'Managing a nosebleed'], 'acceptRegex': 'infection|neutro|nosebleed',
                           'learners': ['Client', 'Other family member'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
