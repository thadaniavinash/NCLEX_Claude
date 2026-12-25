"""Simulated EHR scenario: acute DIC in sepsis from acute cholangitis (blood disorders, DIC scenario 1 of 4).

Different from NURS 1021 Unit 1 Case Study 3 (DIC in septic shock from pyelonephritis): here a client with
cholangitis from a common bile duct stone, on a medical unit waiting for ERCP, whose platelet count and fibrinogen
fall overnight; at 1100 bleeding from several sites, petechiae, red-tinged urine, cool dusky fingertips, low blood
pressure and new confusion. The student calls the provider, gives the platelets with the transfusion record, watches
for bleeding and organ perfusion, and evaluates the response after the bile duct is drained.

Facts checked against:
- Merck Manual Professional Edition, "Disseminated Intravascular Coagulation" (full review Jul 2025): causes include
  sepsis (gram-negative), shock, obstetric complications, trauma and surgery, cancer, hemolytic transfusion reactions;
  tissue factor exposure → thrombin and fibrin; consumption of platelets and clotting factors with fibrinolysis →
  bleeding; microvascular thrombi → organ dysfunction (kidneys, brain, skin: acral cyanosis); acute DIC: bleeding
  from puncture sites, IV sites, mucous membranes, GI and urinary tract, petechiae and ecchymoses; tests: falling
  platelet count, prolonged PT/INR and aPTT, low (or falling) fibrinogen, high D-dimer, schistocytes; treatment:
  correct the cause; platelets for bleeding with a low count; cryoprecipitate for low fibrinogen; plasma for
  prolonged clotting times with bleeding; heparin is not used in acute DIC with bleeding.
- Merck Manual Professional Edition, "Acute Cholangitis" (2025): fever, right upper quadrant pain and jaundice
  (Charcot triad), with hypotension and confusion (Reynolds pentad) in severe cholangitis; blood cultures,
  antibiotics and urgent biliary drainage (ERCP) are the treatment.
- ISTH DIC score (platelets, D-dimer, PT, fibrinogen) for overt DIC; nursing bleeding precautions and transfusion
  monitoring (vital signs before and 15 minutes after the start) from standard Canadian transfusion practice
  (Canadian Blood Services, Clinical Guide to Transfusion).
Values in SI units with the MCC reference ranges used in js/lab-ranges.js (fibrinogen 2.0–4.0 g/L, not on the MCC
page). Written for teaching; flagged for clinician review before class use.
Run: python3 drafts/build_ehr_dic_sepsis.py
"""
from ehr_common import *

MED = 'Internal medicine service'
GI = 'Gastroenterology service'

scenario = {
    'id': 'dic-sepsis-cholangitis',
    'version': 3,
    'title': 'DIC in sepsis (cholangitis)',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: disseminated intravascular coagulation',
    'draft': True,
    'authorReview': 'New scenario (blood disorders, DIC 1 of 4: sepsis). Please review: the laboratory trend (platelets 142 → 96 → 41, fibrinogen 4.6 → 2.6 → 1.3 g/L, INR 1.2 → 1.4 → 1.9, D-dimer to 9800 µg/L) and the response after products and drainage; the telephone orders at 1115 (bolus, platelets 1 adult dose, cryoprecipitate 10 units, frozen plasma 4 units, ICU outreach, ERCP after correction); the transfusion record in the answer key (platelets started 1140, vital signs at 1138 and 1155); the answer-key care plans (risk for shock at 0845, risk for bleeding at 1400), the dietitian referral, the bleeding precautions teaching, and the four checkpoints. RN-focus revision (Dec 2026): the vitamin K row was replaced by an IM-injection bleeding precaution, the rationale lists the nursing bleeding precautions, and a delegation question (UCP) was added to the blood products checkpoint. Accuracy review (25 Dec 2026): the 1800 urine volume now matches the hourly output (250 mL since 1400), and the acetaminophen before ERCP is charted at 1440, before the transfer.',
    'summary': 'A 66-year-old client with sepsis from acute cholangitis, waiting for ERCP, starts bleeding from several sites with falling platelets and fibrinogen during the day shift.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 6B-04 on the medical unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission.',
        'The client was admitted last night with sepsis from acute cholangitis (an infected, blocked bile duct) and is waiting for ERCP to drain the duct. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back.'},
        {'id': 'tp2', **at(2, '1110'), 'title': 'A change in the client',
         'brief': 'The client’s call light came on at 1100 and you went to the bedside with the primary nurse. The results of the 1030 blood work are back. It is now 1110.'},
        {'id': 'tp3', **at(2, '1200'), 'title': 'Blood products', 'requires': ['sbar'],
         'brief': 'The provider was called at 1110 and gave telephone orders at 1115. You started the platelets with the primary nurse at 1140; it is now 1200.'},
        {'id': 'tp4', **at(2, '1400'), 'title': 'Reassessment',
         'brief': 'The cryoprecipitate and plasma have been given. The repeat blood work from 1330 is back. You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The client had ERCP at 1500 and is back on the unit. The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'M. B.', 'age': 66, 'sex': 'Female', 'mrn': '0057 3308', 'codeStatus': 'Full code',
        'allergies': [{'agent': 'Codeine', 'reaction': 'nausea and vomiting'}], 'isolation': 'None', 'diet': 'NPO for ERCP',
        'heightCm': 163, 'weightKg': 70, 'room': '6B-04', 'admitted': at(1, '2230'),
        'diagnosis': 'Acute cholangitis with sepsis; common bile duct stone', 'attending': MED,
    },
    'bannerChanges': [{**at(2, '1730'), 'field': 'diet', 'value': 'Clear fluids after ERCP'}],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is lying in bed, eyes closed, and says, “My stomach still hurts up here,” pointing to the right upper abdomen. Pain 4/10.',
            'Monitor: P 108 beats/min, regular; BP 104/62 mm Hg; SpO₂ 95% on room air. Tympanic temperature 38.6° C. Respirations 22 breaths/min, unlaboured; breath sounds clear.',
            'Alert and oriented to person, place and time; moves all limbs. Skin warm, dry and yellow; the sclerae are yellow. Mucous membranes dry. Capillary refill under 3 seconds; peripheral pulses palpable; no edema.',
            'Abdomen soft, tender in the right upper quadrant; bowel sounds present. NPO for ERCP. Voided 120 mL of dark amber urine at 0730 (since 0400).',
            'A new bruise, 3 cm, at the right antecubital site where the 0600 blood was drawn. No other bruising, bleeding or petechiae. The gums are pink, without bleeding.',
            'The 20 G IV in the left forearm has no redness, swelling or pain; it flushes easily and the dressing is dry and intact. 0.9% sodium chloride is running at 125 mL/h.',
            'The client has not fallen in the past 3 months, walks to the bathroom with one person because of weakness, and knows to call for help. The client turns in bed without help, is sweaty at times, and has had nothing to eat since yesterday morning.',
        ]},
        {**at(2, '1100'), 'text': [
            'The call light is on. The client says, “My gums are bleeding and I feel strange.” Blood-tinged saliva on a tissue.',
            'Monitor: P 122 beats/min, BP 88/52 mm Hg, SpO₂ 92% on room air. Tympanic temperature 39.1° C. Respirations 26 breaths/min.',
            'Oriented to person and place but not to time; restless. Skin hot; the knees are mottled and the fingertips of both hands are cool and dusky. Capillary refill 4 seconds; radial pulses weak.',
            'Blood is oozing around the IV in the left forearm and from the right antecubital venipuncture site; the dressing is soaked. Petechiae on both lower legs and the upper chest. The gums are bleeding.',
            'Voided 50 mL of dark, red-tinged urine at 1045 (since 0730).',
        ]},
        {**at(2, '1200'), 'text': [
            'The bolus finished at 1150. Oxygen at 2 L/min by nasal cannula since 1105. A urinary catheter was inserted at 1130 for hourly output (40 mL of red-tinged urine at 1200).',
            'You and the primary nurse checked the platelets at the bedside at 1135: consent signed, order checked, identity matches the wristband, unit number and group match, not expired, filter blood set with 0.9% sodium chloride. You started the platelets at 1140 through the right forearm IV (new 18 G, inserted at 1125; the left forearm IV was removed and pressure held).',
            'Before the platelets (1138): T 38.9° C, P 116 beats/min, RR 24 breaths/min, BP 98/58 mm Hg, SpO₂ 95% on 2 L/min.',
            'At 15 minutes (1155): T 38.9° C, P 114 beats/min, RR 24 breaths/min, BP 100/60 mm Hg, SpO₂ 95% on 2 L/min. No chills, hives, shortness of breath or back pain. About 120 mL given.',
            'Piperacillin-tazobactam is due at 1400; the platelets will finish at about 1210, then the cryoprecipitate and plasma follow.',
        ]},
        {**at(2, '1400'), 'text': [
            'The client is more settled and says, “I feel a bit clearer now.” Right upper quadrant pain 4/10.',
            'Monitor: P 104 beats/min, BP 108/64 mm Hg, SpO₂ 95% on 2 L/min. Tympanic temperature 38.4° C. Respirations 22 breaths/min.',
            'Oriented to person, place and time. Fingertips warmer and pink; knees still slightly mottled. Capillary refill 3 seconds; radial pulses palpable.',
            'The new IV dressing in the right forearm is dry. Slight ooze at the old left forearm site, controlled with a pressure dressing. Gums no longer bleeding. Petechiae unchanged; no new bruises.',
            'Urine output 45 mL at 1300 and 50 mL at 1400, pink-tinged.',
            'Piperacillin-tazobactam 4.5 g IV is due at 1400.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s daughter has arrived and asks, “Why is my mother bleeding? What can we do to help?” The client is awake, oriented and asks what to watch for.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting after the ERCP and says, “The pain is much better.” Right upper quadrant pain 2/10.',
            'Monitor: P 96 beats/min, BP 116/68 mm Hg, SpO₂ 96% on 1 L/min. Tympanic temperature 37.9° C. Respirations 20 breaths/min.',
            'Oriented to person, place and time. Fingertips warm and pink; knees no longer mottled. Petechiae fading; no new bleeding. Gums not bleeding.',
            'Urinary catheter draining 60–65 mL/h of amber urine, no longer red-tinged. 250 mL in the bag at 1800 (emptied at 1400).',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '2200'), 'type': 'History and physical', 'author': MED, 'sections': [
            ['Reason for admission', 'Fever, right upper quadrant pain and yellow skin for 2 days.'],
            ['History of present illness', 'The client is a 66-year-old with known gallstones who reports 2 days of right upper quadrant pain, fever with shaking chills, dark urine and yellow eyes. Vomited twice today. No recent travel.'],
            ['Past history', 'Gallstones (declined cholecystectomy 2 years ago), hypertension, osteoarthritis of the knees.'],
            ['Home medications', 'Amlodipine 5 mg PO daily; acetaminophen as needed. Not on anticoagulants or antiplatelet drugs.'],
            ['Allergies', 'Codeine (nausea and vomiting).'],
            ['Social', 'Widowed; lives alone in a condominium; the daughter lives nearby. No alcohol or tobacco.'],
            ['Examination (emergency department)', 'T 39.2° C, P 118 beats/min, RR 24 breaths/min, BP 94/56 mm Hg, SpO₂ 95% on room air. Jaundiced. Right upper quadrant tenderness. Alert and oriented.'],
            ['Results', 'Ultrasound: dilated common bile duct (11 mm) with a distal stone. WBC 18.6 × 10⁹/L, bilirubin 68 µmol/L, ALP 410 U/L, ALT 180 U/L, lactate 3.6 mmol/L, creatinine 102 µmol/L, platelets 142 × 10⁹/L, INR 1.2.'],
            ['Assessment and plan', 'Acute cholangitis with sepsis from a common bile duct stone. Blood cultures, then piperacillin-tazobactam. 0.9% sodium chloride 30 mL/kg given (2100 mL), BP up to 112/64 mm Hg; continue 125 mL/h. NPO for ERCP on Day 2. Hold amlodipine. Pharmacologic VTE prophylaxis held for ERCP; pneumatic compression devices. Monitor for septic shock.'],
        ]},
        {'id': 'prog1', **at(2, '0730'), 'type': 'Progress note', 'author': MED, 'sections': [
            ['Subjective', 'Still febrile overnight; right upper quadrant pain 4–5/10.'],
            ['Objective', 'T 38.4–38.8° C, P 104–110 beats/min, BP 102–110/60–64 mm Hg. Platelets 96 × 10⁹/L (142 yesterday), INR 1.4, fibrinogen 2.6 g/L (4.6 yesterday), D-dimer 2400 µg/L. Creatinine 118 µmol/L. Blood cultures: gram-negative rods in 2 of 2 bottles at 0640.'],
            ['Assessment', 'Cholangitis with gram-negative bacteremia. Falling platelets and fibrinogen with rising INR and D-dimer: developing DIC.'],
            ['Plan', 'Continue piperacillin-tazobactam. ERCP booked for this afternoon. Repeat CBC, INR, aPTT, fibrinogen and D-dimer at 1030. Nursing to notify for any bleeding, SBP below 95 mm Hg, urine output below 35 mL/h, or new confusion.'],
        ]},
        {'id': 'event', **at(2, '1120'), 'type': 'Event note', 'author': MED, 'sections': [
            ['Called by nursing at 1110', 'Bleeding from the gums, IV and venipuncture sites; petechiae; red-tinged urine; BP 88/52 mm Hg, P 122 beats/min, T 39.1° C, new confusion; cool dusky fingertips.'],
            ['Results at 1030', 'Platelets 41 × 10⁹/L, INR 1.9, aPTT 44 s, fibrinogen 1.3 g/L, D-dimer 9800 µg/L, schistocytes on the smear. Lactate 4.1 mmol/L. Creatinine 146 µmol/L.'],
            ['Assessment', 'Overt DIC (ISTH score 7) with bleeding, from sepsis due to cholangitis; septic shock developing.'],
            ['Plan', 'Fluid bolus. Platelets, cryoprecipitate and frozen plasma. Oxygen. Urinary catheter for hourly output. ICU outreach to assess now. Gastroenterology: ERCP for biliary drainage as soon as the coagulation is corrected, today. Repeat DIC panel and lactate after the products.'],
        ]},
        {'id': 'outreach', **at(2, '1230'), 'type': 'ICU outreach consultation', 'author': 'Critical care outreach team', 'sections': [
            ['Findings', 'After 1000 mL bolus: BP 100/60 mm Hg (MAP 73), P 112 beats/min, lactate pending. More alert. Platelets running.'],
            ['Recommendations', 'Stay on the unit with close monitoring for now. Call the outreach team for MAP below 65 mm Hg after the products, lactate rising, urine output below 30 mL/h for 2 hours, or worse bleeding. ERCP is the source control and should not be delayed past this afternoon.'],
        ]},
        {'id': 'ercp', **at(2, '1640'), 'type': 'Procedure note', 'author': GI, 'sections': [
            ['Procedure', 'ERCP at 1500. Pus drained from the common bile duct; a plastic biliary stent was placed. Sphincterotomy and stone removal deferred because of the coagulopathy.'],
            ['Complications', 'None. No bleeding at the papilla.'],
            ['Plan', 'Clear fluids from 1730 if no abdominal pain. Repeat ERCP for the stone in 4–6 weeks. Continue antibiotics.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '2245'), 'by': EVENING, 'text': 'The client arrived on the unit at 2230 from the emergency department. T 38.8° C, BP 112/64 mm Hg. Jaundiced; right upper quadrant pain 5/10. NPO explained. Pneumatic compression devices on both legs.'},
        {**at(2, '0300'), 'by': NIGHT, 'text': 'T 38.8° C; the client reports chills. Acetaminophen 650 mg PO given at 0300 with sips. Urine 140 mL since 2300, dark amber.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 66-year-old in 6B-04 with sepsis from acute cholangitis, waiting for ERCP. Background: admitted at 2230; 2100 mL of fluid in the emergency department; piperacillin-tazobactam since 2000, last dose at 0200. Codeine allergy. Assessment: T 38.4–38.8° C, P 104–110 beats/min, BP around 104/62 mm Hg; jaundiced; urine output low overnight. The 0600 platelets dropped to 96 and the INR rose to 1.4. Blood cultures growing gram-negative rods. Recommendation: antibiotic due at 0800; repeat coagulation tests at 1030; watch for bleeding, low blood pressure and urine output; NPO for ERCP this afternoon.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports right upper quadrant pain 4/10. T 38.6° C, P 108 beats/min, BP 104/62 mm Hg. Jaundiced. A new 3 cm bruise at the right antecubital venipuncture site; no other bleeding or petechiae. Urine 120 mL since 0400, dark amber. Falling platelet count and rising INR reported at rounds. Bleeding precautions in place.'},
        {**at(2, '1105'), 'by': PRIMARY, 'role': 'student', 'text': 'Call light at 1100. Bleeding gums, oozing at the IV and venipuncture sites, petechiae on both lower legs and the upper chest, red-tinged urine. P 122 beats/min, BP 88/52 mm Hg, T 39.1° C, SpO₂ 92% on room air. Oriented to person and place only; restless. Fingertips cool and dusky, knees mottled. Oxygen applied at 2 L/min, SpO₂ 95%. Pressure dressing to the venipuncture site. Provider to be called.'},
        {**at(2, '1110'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: new bleeding from the gums, IV and venipuncture sites, petechiae and red-tinged urine, with BP 88/52 mm Hg, P 122 beats/min and new confusion since 1100. Background: sepsis from cholangitis with gram-negative bacteremia, waiting for ERCP; platelets 142 → 96 → 41 × 10⁹/L, fibrinogen 1.3 g/L, INR 1.9 and D-dimer 9800 µg/L at 1030. Assessment: T 39.1° C, RR 26 breaths/min, SpO₂ 95% on 2 L/min; fingertips cool and dusky; urine 50 mL since 0730. I am concerned about DIC with bleeding and septic shock. Recommendation: asked the provider to come now, and asked about a fluid bolus, blood products and the ICU outreach team. Telephone orders received at 1115, read back and verified.'},
        {**at(2, '1125'), 'by': PRIMARY, 'text': 'New 18 G IV started in the right forearm; the oozing left forearm IV removed and pressure held 10 minutes. 0.9% sodium chloride 1000 mL bolus started at 1120 through the right forearm IV. Blood bank called; group and screen on file.'},
        {**at(2, '1130'), 'by': PRIMARY, 'text': 'Urinary catheter inserted with a small catheter and plenty of lubricant; 30 mL of red-tinged urine. Pneumatic compression devices kept on.'},
        {**at(2, '1240'), 'by': PRIMARY, 'text': 'Platelets completed at 1210 without a reaction. Cryoprecipitate 10 units started at 1215 and completed at 1235. Frozen plasma 4 units started at 1240. The ICU outreach team assessed the client.'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Reassessed after the platelets and cryoprecipitate, with the plasma finishing at 1400. P 104 beats/min, BP 108/64 mm Hg (MAP 79), RR 22 breaths/min, T 38.4° C, SpO₂ 95% on 2 L/min. Oriented to person, place and time. Fingertips warmer and pink. Gums not bleeding; slight ooze at the old IV site controlled with a pressure dressing; no new petechiae. Urine 45 mL at 1300 and 50 mL at 1400, pink-tinged. Repeat results at 1330: platelets 68 × 10⁹/L, fibrinogen 1.8 g/L, INR 1.5.'},
        {**at(2, '1445'), 'by': PRIMARY, 'text': 'Transferred to the endoscopy suite at 1445 for ERCP with the primary nurse; consent signed by the client.'},
        {**at(2, '1630'), 'by': PRIMARY, 'text': 'Back on the unit at 1630 after ERCP. P 100 beats/min, BP 112/66 mm Hg, alert and oriented. No bleeding. Oxygen 1 L/min, SpO₂ 96%.'},
    ],

    'assessments': [
        {**at(1, '2245'), 'by': EVENING, 'title': 'Admission assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time.'],
            ['Respiratory', 'RR 22 breaths/min, clear.'],
            ['Cardiovascular', 'P 110 beats/min, regular; capillary refill under 3 seconds.'],
            ['Gastrointestinal', 'Right upper quadrant tenderness; nausea; NPO.'],
            ['Integumentary', 'Jaundiced skin and sclerae; warm; no bruising.'],
        ]},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time; moves all limbs.'],
            ['Respiratory', 'RR 22 breaths/min, unlaboured; breath sounds clear; SpO₂ 95% on room air.'],
            ['Cardiovascular', 'P 108 beats/min, regular; capillary refill under 3 seconds; peripheral pulses palpable; no edema.'],
            ['Gastrointestinal', 'Abdomen soft, tender in the right upper quadrant; bowel sounds present; NPO.'],
            ['Genitourinary', 'Voiding; urine dark amber, 120 mL since 0400.'],
            ['Integumentary', 'Warm, dry, jaundiced; new 3 cm bruise at the right antecubital venipuncture site; mucous membranes dry.'],
            ['Pain', 'Right upper quadrant, 4/10.'],
        ]},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Oriented to person and place, not time; restless.'],
            ['Respiratory', 'RR 26 breaths/min; SpO₂ 92% on room air.'],
            ['Cardiovascular', 'P 122 beats/min, BP 88/52 mm Hg; capillary refill 4 seconds; radial pulses weak.'],
            ['Gastrointestinal', 'Bleeding gums.'],
            ['Genitourinary', 'Urine 50 mL since 0730, dark and red-tinged.'],
            ['Integumentary', 'Hot; mottled knees; fingertips cool and dusky; petechiae on the lower legs and upper chest; oozing at the IV and venipuncture sites.'],
        ]},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time.'],
            ['Cardiovascular', 'P 104 beats/min, BP 108/64 mm Hg; capillary refill 3 seconds; radial pulses palpable.'],
            ['Genitourinary', 'Urinary catheter; 50 mL in the last hour, pink-tinged.'],
            ['Integumentary', 'Fingertips pink and warmer; knees slightly mottled; petechiae unchanged; slight ooze at the old IV site.'],
            ['Pain', 'Right upper quadrant, 4/10.'],
        ]},
    ],

    'admissionHistory': {**at(1, '2245'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“I’ve had fever and chills, and my eyes went yellow.”'],
        ['Functional status', 'Independent; walks without an aid; no falls in the past year.'],
        ['Support', 'The daughter visits daily and is the emergency contact.'],
        ['Advance care planning', 'Full code, confirmed with the client.'],
    ]},

    'vitals': [
        {**at(1, '1930'), 'by': ED, 't': 39.2, 'p': 118, 'rr': 24, 'sbp': 94, 'dbp': 56, 'spo2': 95, 'pain': 6},
        {**at(1, '2245'), 'by': EVENING, 't': 38.8, 'p': 110, 'rr': 22, 'sbp': 112, 'dbp': 64, 'spo2': 96, 'pain': 5},
        {**at(2, '0300'), 'by': NIGHT, 't': 38.8, 'p': 108, 'rr': 22, 'sbp': 106, 'dbp': 62, 'spo2': 95, 'pain': 5},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 38.6, 'p': 108, 'rr': 22, 'sbp': 104, 'dbp': 62, 'spo2': 95, 'pain': 4},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 't': 39.1, 'p': 122, 'rr': 26, 'sbp': 88, 'dbp': 52, 'spo2': 92},
        {**at(2, '1150'), 'by': PRIMARY, 'p': 114, 'rr': 24, 'sbp': 100, 'dbp': 60, 'spo2': 95, 'o2': 'NC 2 L/min'},
        {**at(2, '1300'), 'by': PRIMARY, 't': 38.6, 'p': 108, 'rr': 22, 'sbp': 104, 'dbp': 62, 'spo2': 95, 'o2': 'NC 2 L/min'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 't': 38.4, 'p': 104, 'rr': 22, 'sbp': 108, 'dbp': 64, 'spo2': 95, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(2, '1630'), 'by': PRIMARY, 'p': 100, 'rr': 20, 'sbp': 112, 'dbp': 66, 'spo2': 96, 'o2': 'NC 1 L/min'},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.9, 'p': 96, 'rr': 20, 'sbp': 116, 'dbp': 68, 'spo2': 96, 'o2': 'NC 1 L/min', 'pain': 2},
    ],

    'orders': [
        {'id': 'o1', **at(1, '2200'), 'type': 'Admission', 'text': 'Admit to the medical unit, Internal medicine service. Condition: guarded.'},
        {'id': 'o2', **at(1, '2200'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '2200'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours and as needed. Notify for SBP below 95 mm Hg, P above 120 beats/min, urine output below 35 mL/h, any bleeding or new confusion.',
         'changes': [{**at(2, '1115'), 'status': 'Changed', 'note': 'See the 1115 orders'}]},
        {'id': 'o4', **at(1, '2200'), 'type': 'Diet', 'text': 'NPO for ERCP.', 'changes': [{**at(2, '1730'), 'status': 'Changed', 'note': 'Clear fluids'}]},
        {'id': 'o5', **at(1, '2200'), 'type': 'IV', 'text': '0.9% sodium chloride IV at 125 mL/h.'},
        {'id': 'o6', **at(1, '2200'), 'type': 'Medication', 'text': 'Piperacillin-tazobactam 4.5 g IV every 6 hours (0200, 0800, 1400, 2000).'},
        {'id': 'o7', **at(1, '2200'), 'type': 'Medication', 'text': 'Acetaminophen 650 mg PO every 6 hours as needed for temperature above 38.5° C or pain, with sips. Maximum 2 g in 24 hours.'},
        {'id': 'o8', **at(1, '2200'), 'type': 'Medication', 'text': 'Hydromorphone 0.5 mg IV every 3 hours as needed for moderate to severe pain.'},
        {'id': 'o9', **at(1, '2200'), 'type': 'Medication', 'text': 'Hold amlodipine. Hold pharmacologic VTE prophylaxis (ERCP planned).'},
        {'id': 'o10', **at(1, '2200'), 'type': 'Nursing', 'text': 'Pneumatic compression devices on both legs while in bed. Intake and output. Fall precautions.'},
        {'id': 'o11', **at(1, '2200'), 'type': 'Laboratory', 'text': 'CBC, INR, aPTT, fibrinogen, D-dimer, electrolytes, creatinine, bilirubin, lactate at 0600.', 'changes': [{**at(2, '0650'), 'status': 'Resulted'}]},
        {'id': 'o12', **at(1, '1930'), 'type': 'Laboratory', 'by': 'Emergency physician', 'text': 'Blood cultures × 2 before antibiotics.'},
        {'id': 'o13', **at(2, '0730'), 'type': 'Laboratory', 'text': 'CBC, INR, aPTT, fibrinogen, D-dimer, peripheral smear and lactate at 1030.', 'changes': [{**at(2, '1050'), 'status': 'Resulted'}]},
        {'id': 'o14', **at(2, '0730'), 'type': 'Nursing', 'text': 'Bleeding precautions: no intramuscular injections; soft toothbrush or sponge swabs; electric razor only; hold pressure 5 minutes after venipuncture.'},
        {'id': 'o15', **at(2, '0730'), 'type': 'Procedure', 'by': GI, 'text': 'ERCP this afternoon. Consent to be signed by the client.', 'changes': [{**at(2, '1600'), 'status': 'Completed'}]},
        {'id': 'o16', **at(2, '1115'), 'type': 'IV', 'mode': 'Telephone order, read back and verified', 'text': '0.9% sodium chloride 1000 mL IV bolus over 30 minutes, STAT.', 'changes': [{**at(2, '1150'), 'status': 'Completed'}]},
        {'id': 'o17', **at(2, '1115'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Platelets, 1 adult dose, IV now, over 30 minutes.', 'changes': [{**at(2, '1210'), 'status': 'Completed'}]},
        {'id': 'o18', **at(2, '1115'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Cryoprecipitate 10 units IV after the platelets.', 'changes': [{**at(2, '1235'), 'status': 'Completed'}]},
        {'id': 'o19', **at(2, '1115'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Frozen plasma 4 units IV after the cryoprecipitate, each over 20–30 minutes; listen to the lungs between units.', 'changes': [{**at(2, '1400'), 'status': 'Completed'}]},
        {'id': 'o20', **at(2, '1115'), 'type': 'Respiratory', 'mode': 'Telephone order, read back and verified', 'text': 'Oxygen by nasal cannula 1–4 L/min to keep SpO₂ 92–96%.'},
        {'id': 'o21', **at(2, '1115'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Insert a urinary catheter; urine output every hour. Vital signs every 15 minutes during each product, then every hour. Notify for MAP below 65 mm Hg, urine output below 30 mL/h for 2 hours, or new bleeding.'},
        {'id': 'o22', **at(2, '1115'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'Platelets, INR, aPTT and fibrinogen 1 hour after the cryoprecipitate; lactate at 1330.', 'changes': [{**at(2, '1345'), 'status': 'Resulted'}]},
        {'id': 'o23', **at(2, '1115'), 'type': 'Consult', 'mode': 'Telephone order, read back and verified', 'text': 'ICU outreach team to assess now.'},
        {'id': 'o24', **at(2, '1640'), 'type': 'Laboratory', 'by': GI, 'text': 'CBC, INR, aPTT, fibrinogen and lactate at 1800.', 'changes': [{**at(2, '1820'), 'status': 'Resulted'}]},
    ],

    'mar': [
        {'id': 'm-pip-ed', 'order': 'o6', 'name': 'Piperacillin-tazobactam', 'dose': '4.5 g', 'route': 'IV (first dose)', 'kind': 'once',
         'admin': [{**at(1, '2000'), 'by': ED, 'status': 'Given', 'note': 'After blood cultures'}]},
        {'id': 'm-pip', 'order': 'o6', 'name': 'Piperacillin-tazobactam', 'dose': '4.5 g', 'route': 'IV over 30 min', 'kind': 'scheduled', 'times': ['0200', '0800', '1400', '2000'],
         'admin': [{**at(2, '0200'), 'by': NIGHT, 'status': 'Given', 'for': '0200'},
                   {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Left forearm IV', 'for': '0800'},
                   {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Right forearm IV, after the plasma', 'for': '1400'}]},
        {'id': 'm-ns', 'order': 'o5', 'name': '0.9% sodium chloride', 'dose': '125 mL/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(1, '2230'), 'rate': 125}],
         'admin': [{**at(1, '2230'), 'by': EVENING, 'status': 'Started', 'note': '125 mL/h'}]},
        {'id': 'm-bolus', 'order': 'o16', 'name': '0.9% sodium chloride', 'dose': '1000 mL bolus', 'route': 'IV over 30 min', 'kind': 'once',
         'admin': [{**at(2, '1120'), 'by': PRIMARY, 'status': 'Started'}, {**at(2, '1150'), 'by': PRIMARY, 'status': 'Completed'}]},
        {'id': 'm-apap', 'order': 'o7', 'name': 'Acetaminophen', 'dose': '650 mg', 'route': 'PO', 'kind': 'prn', 'everyHours': 6, 'mgPerDose': 650, 'maxMgPerDay': 2000,
         'assess': ['t', 'pain'], 'prnReasons': ['Temperature above 38.5° C', 'Pain'],
         'admin': [{**at(2, '0300'), 'by': NIGHT, 'status': 'Given', 'note': 'T 38.8° C'},
                   {**at(2, '0900'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'T 38.6° C, with sips'},
                   {**at(2, '1440'), 'by': PRIMARY, 'status': 'Given', 'note': 'T 38.6° C before ERCP, with sips'}]},
        {'id': 'm-hydro', 'order': 'o8', 'name': 'Hydromorphone', 'dose': '0.5 mg', 'route': 'IV', 'kind': 'prn', 'everyHours': 3,
         'assess': ['pain'], 'prnReasons': ['Moderate to severe pain'],
         'admin': [{**at(2, '0100'), 'by': NIGHT, 'status': 'Given', 'note': 'Pain 6/10'}]},
    ],

    'sbarResponse': {'provider': MED, 'says': 'This is DIC with bleeding from the sepsis, and the client is heading into septic shock. I am coming now and I am calling the ICU outreach team. Give a 1000 mL bolus of 0.9% sodium chloride over 30 minutes, STAT. Give one adult dose of platelets now over 30 minutes, then 10 units of cryoprecipitate, then 4 units of frozen plasma, each over 20 to 30 minutes; listen to the lungs between units. Oxygen 1 to 4 L to keep the saturation 92 to 96%. Put in a urinary catheter and measure the urine every hour; vital signs every 15 minutes during each product, then hourly. Call me for a MAP below 65, urine below 30 mL an hour for 2 hours, or new bleeding. Repeat the platelets, INR, aPTT and fibrinogen an hour after the cryo, and a lactate at 1330. Gastroenterology will do the ERCP this afternoon once the numbers are better.',
                     'orders': ['o16', 'o17', 'o18', 'o19', 'o20', 'o21', 'o22', 'o23']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Female: 115–155 g/L', 'results': [{**at(1, '2000'), 'value': '128'}, {**at(2, '0600'), 'value': '118'}, {**at(2, '1030'), 'value': '102', 'flag': 'L'}, {**at(2, '1330'), 'value': '104', 'flag': 'L'}, {**at(2, '1800'), 'value': '106', 'flag': 'L'}]},
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(1, '2000'), 'value': '18.6', 'flag': 'H'}, {**at(2, '0600'), 'value': '21.4', 'flag': 'H'}, {**at(2, '1030'), 'value': '23.0', 'flag': 'H'}, {**at(2, '1800'), 'value': '17.9', 'flag': 'H'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '2000'), 'value': '142'}, {**at(2, '0600'), 'value': '96', 'flag': 'L'}, {**at(2, '1030'), 'value': '41', 'flag': 'L'}, {**at(2, '1330'), 'value': '68', 'flag': 'L'}, {**at(2, '1800'), 'value': '74', 'flag': 'L'}]},
        {'name': 'INR', 'range': '0.9–1.2', 'results': [{**at(1, '2000'), 'value': '1.2'}, {**at(2, '0600'), 'value': '1.4', 'flag': 'H'}, {**at(2, '1030'), 'value': '1.9', 'flag': 'H'}, {**at(2, '1330'), 'value': '1.5', 'flag': 'H'}, {**at(2, '1800'), 'value': '1.4', 'flag': 'H'}]},
        {'name': 'aPTT', 'range': '22–30 s', 'results': [{**at(1, '2000'), 'value': '31', 'flag': 'H'}, {**at(2, '0600'), 'value': '34', 'flag': 'H'}, {**at(2, '1030'), 'value': '44', 'flag': 'H'}, {**at(2, '1330'), 'value': '36', 'flag': 'H'}, {**at(2, '1800'), 'value': '34', 'flag': 'H'}]},
        {'name': 'Fibrinogen', 'range': '2.0–4.0 g/L', 'results': [{**at(1, '2000'), 'value': '4.6', 'flag': 'H'}, {**at(2, '0600'), 'value': '2.6'}, {**at(2, '1030'), 'value': '1.3', 'flag': 'L'}, {**at(2, '1330'), 'value': '1.8', 'flag': 'L'}, {**at(2, '1800'), 'value': '2.0'}]},
        {'name': 'D-dimer', 'range': '< 600 µg/L', 'results': [{**at(2, '0600'), 'value': '2400', 'flag': 'H'}, {**at(2, '1030'), 'value': '9800', 'flag': 'H'}]},
        {'name': 'Peripheral blood smear', 'range': 'No schistocytes', 'results': [{**at(2, '1030'), 'value': 'Schistocytes present (2%)', 'flag': 'H'}]},
        {'name': 'Lactate', 'range': '0.5–2.5 mmol/L', 'results': [{**at(1, '2000'), 'value': '3.6', 'flag': 'H'}, {**at(2, '0600'), 'value': '2.6', 'flag': 'H'}, {**at(2, '1030'), 'value': '4.1', 'flag': 'H'}, {**at(2, '1330'), 'value': '3.0', 'flag': 'H'}, {**at(2, '1800'), 'value': '2.0'}]},
        {'name': 'Creatinine', 'range': 'Female: 22–75 µmol/L', 'results': [{**at(1, '2000'), 'value': '102', 'flag': 'H'}, {**at(2, '0600'), 'value': '118', 'flag': 'H'}, {**at(2, '1030'), 'value': '146', 'flag': 'H'}]},
        {'name': 'Bilirubin, total', 'range': '3–17 µmol/L', 'results': [{**at(1, '2000'), 'value': '68', 'flag': 'H'}, {**at(2, '0600'), 'value': '82', 'flag': 'H'}]},
        {'name': 'Potassium', 'range': '3.5–5.1 mmol/L', 'results': [{**at(1, '2000'), 'value': '3.8'}, {**at(2, '0600'), 'value': '4.0'}]},
    ],
    'imaging': [
        {**at(1, '2030'), 'title': 'Ultrasound, abdomen', 'findings': 'Common bile duct dilated to 11 mm with an echogenic stone at its lower end. Gallbladder with several stones, no wall thickening. Liver normal in size.', 'impression': 'Choledocholithiasis with biliary dilatation.'},
    ],
    'micro': [
        {'title': 'Blood cultures × 2', 'collected': at(1, '1940'), 'results': [
            {**at(2, '0640'), 'text': 'Gram-negative rods in 2 of 2 bottles. Critical result called to the unit at 0645. Identification and susceptibility to follow.', 'flag': 'Critical'}]},
    ],
    'infusions': [
        {'name': 'IV maintenance (0.9% sodium chloride)', 'rates': [{**at(1, '2230'), 'rate': 125}]},
        {'name': 'IV bolus (0.9% sodium chloride)', 'rates': [{**at(2, '1120'), 'rate': 2000}, {**at(2, '1150'), 'rate': 0}]},
    ],
    'io': [
        {**at(1, '2300'), 'by': EVENING, 'kind': 'output', 'route': 'Urine', 'amount': 180, 'note': 'Dark amber'},
        {**at(2, '0300'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 140, 'note': 'Dark amber'},
        {**at(2, '0730'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 120, 'note': 'Dark amber'},
        {**at(2, '1045'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 50, 'note': 'Dark, red-tinged'},
        {**at(2, '1200'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 70, 'note': 'Catheter inserted 1130; red-tinged'},
        {**at(2, '1210'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 250, 'note': 'Platelets'},
        {**at(2, '1235'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 150, 'note': 'Cryoprecipitate'},
        {**at(2, '1300'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 45, 'note': 'Pink-tinged'},
        {**at(2, '1400'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 1000, 'note': 'Frozen plasma, 4 units'},
        {**at(2, '1400'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 50, 'note': 'Pink-tinged'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 250, 'note': 'Amber; catheter bag emptied, since 1400'},
    ],
    'glucose': [],
    'weights': [{**at(1, '2245'), 'by': EVENING, 'kg': 70.0, 'note': 'Admission, bed scale'}],
    'lines': [
        {'name': 'Peripheral IV, 20 G, left forearm (removed 1125)', 'inserted': at(1, '1930'), 'insertedBy': ED, 'checks': [
            {**at(2, '0000'), 'by': NIGHT, 'text': 'No redness or swelling; flushes easily.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'},
            {**at(2, '1125'), 'by': PRIMARY, 'text': 'Oozing around the site; removed; pressure held 10 minutes; pressure dressing applied.'}]},
        {'name': 'Peripheral IV, 18 G, right forearm', 'inserted': at(2, '1125'), 'insertedBy': PRIMARY, 'checks': [
            {**at(2, '1400'), 'by': PRIMARY, 'text': 'No redness or swelling; dressing dry; products and antibiotic running well.'}]},
    ],
    'respiratory': [
        {**at(2, '1105'), 'by': PRIMARY, 'text': 'Oxygen 2 L/min by nasal cannula started; SpO₂ 92% → 95%.'},
        {**at(2, '1630'), 'by': PRIMARY, 'text': 'Oxygen weaned to 1 L/min; SpO₂ 96%.'},
    ],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'None, bed rest or nurse assists', 0],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Weak', 10], ['Mental status', 'Knows own limits', 0]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Occasionally moist', 3], ['Activity', 'Walks occasionally', 3],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'No apparent problem', 3]]),
    ],

    'transfusions': [
        {**at(2, '1155'), 'by': PRIMARY, 'role': 'student', 'product': 'Platelets', 'unitNo': 'C0412 26 118493',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only'],
         'start': '1140', 'pre': {'t': 38.9, 'p': 116, 'rr': 24, 'sbp': 98, 'dbp': 58, 'spo2': 95}, 'at15': {'t': 38.9, 'p': 114, 'rr': 24, 'sbp': 100, 'dbp': 60, 'spo2': 95},
         'rate': 'Over 30 minutes', 'volume': 120, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Right forearm IV, 18 G.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match']}},
        {**at(2, '1235'), 'by': PRIMARY, 'product': 'Cryoprecipitate', 'unitNo': '10-unit pool C0412 26 118520',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only'],
         'start': '1215', 'pre': {'t': 38.8, 'p': 112, 'rr': 24, 'sbp': 102, 'dbp': 60, 'spo2': 95}, 'at15': {'t': 38.7, 'p': 110, 'rr': 22, 'sbp': 104, 'dbp': 62, 'spo2': 95},
         'rate': 'Over 20 minutes', 'volume': 150, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Completed at 1235.'},
        {**at(2, '1400'), 'by': PRIMARY, 'product': 'Frozen plasma', 'unitNo': '4 units, C0412 26 1186xx',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only'],
         'start': '1240', 'pre': {'t': 38.7, 'p': 110, 'rr': 22, 'sbp': 104, 'dbp': 62, 'spo2': 95}, 'at15': {'t': 38.6, 'p': 108, 'rr': 22, 'sbp': 104, 'dbp': 62, 'spo2': 95},
         'rate': 'Each unit over 20 minutes', 'volume': 1000, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Lungs clear between units. Completed at 1400.'},
    ],

    'carePlanProblems': [
        'Risk for shock', 'Risk for bleeding', 'Ineffective peripheral tissue perfusion', 'Deficient fluid volume', 'Hyperthermia',
        'Acute pain', 'Acute confusion', 'Risk for falls', 'Imbalanced nutrition: less than body requirements', 'Anxiety', 'Deficient knowledge',
    ],
    'teachingTopics': [
        'Bleeding precautions', 'Signs of bleeding to report', 'Why blood products are given', 'What happens during ERCP',
        'Fluids and diet after ERCP', 'Hand hygiene and infection prevention',
    ],
    'carePlans': [
        {'id': 'cp-pain', **at(1, '2300'), 'by': EVENING, 'problem': 'Acute pain', 'priority': 2,
         'relatedTo': 'Inflammation and obstruction of the common bile duct.', 'evidence': 'Right upper quadrant pain 5/10; guarding.',
         'goal': 'The client rates the pain at 3/10 or less within 1 hour of analgesia.',
         'interventions': [['Assess pain every 4 hours and after analgesia.', 'Shows whether the plan works.'],
                           ['Give hydromorphone as ordered; avoid codeine (allergy).', 'Relieves pain safely.']]},
        {'id': 'cp-shock', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for shock', 'priority': 1,
         'relatedTo': 'Risk factors: sepsis from cholangitis with gram-negative bacteremia, fever, low urine output, developing coagulopathy.',
         'evidence': '',
         'goal': 'Through the shift, the client keeps SBP 95 mm Hg or higher and MAP 65 mm Hg or higher, urine output at least 35 mL/h (0.5 mL/kg/h), and stays alert and oriented.',
         'interventions': [
             ['Monitor vital signs, level of consciousness and capillary refill at least every 4 hours and with any change.', 'Detects falling perfusion early.'],
             ['Measure urine output and work out mL/kg/h.', 'Urine output reflects kidney perfusion.'],
             ['Give the antibiotic on time.', 'Treats the infection that drives the sepsis.'],
             ['Give IV fluids as ordered and listen to the lungs.', 'Restores volume; watches for overload.'],
             ['Report SBP below 95 mm Hg, urine output below 35 mL/h, new confusion or bleeding at once.', 'Septic shock and DIC need treatment without delay.'],
         ]},
        {'id': 'cp-bleed', **at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for bleeding', 'priority': 1,
         'relatedTo': 'Risk factors: DIC from sepsis (platelets 41 × 10⁹/L, fibrinogen 1.3 g/L, INR 1.9 at 1030), ERCP this afternoon.',
         'evidence': '',
         'goal': 'Through the shift, no new bleeding sites, the platelet count and fibrinogen rise after products, and urine is no longer red-tinged.',
         'interventions': [
             ['Check IV sites, gums, skin, urine, stool and level of consciousness every hour.', 'Finds new bleeding, including bleeding into the brain, early.'],
             ['No intramuscular injections; soft toothbrush or swabs; electric razor; hold pressure 5–10 minutes after any puncture.', 'Prevents new bleeding.'],
             ['Give platelets, cryoprecipitate and plasma as ordered with the bedside checks and vital signs.', 'Replaces the platelets and clotting factors used up by DIC, safely.'],
             ['Check the fingers, toes and skin colour and warmth.', 'Microclots in DIC can block small vessels.'],
             ['Follow the repeat platelets, INR and fibrinogen and report the results.', 'Shows whether the products and treatment of the cause work.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-bleed', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'No new bleeding since 1400; gums not bleeding; urine amber, no longer red-tinged. Platelets 74 × 10⁹/L and fibrinogen 2.0 g/L at 1800 (41 and 1.3 at 1030), but the platelets are still low and the INR 1.4.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '0930'), 'by': 'Pharmacist', 'discipline': 'Pharmacy', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Gram-negative bacteremia; creatinine rising (118 µmol/L).', 'goal': 'Effective antibiotic doses while kidney function changes.',
         'plan': 'Piperacillin-tazobactam 4.5 g every 6 hours is appropriate for now; review with the culture susceptibility and the next creatinine. Acetaminophen maximum 2 g a day with the liver tests.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Dietitian', 'communication': 'Referral sent',
         'problem': 'NPO for about 36 hours with sepsis; poor intake for 2 days before admission.', 'goal': 'Meets energy and protein needs as the diet advances.',
         'plan': 'Nutrition assessment tomorrow; advance from clear fluids as tolerated after ERCP; nursing to record intake.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Bleeding precautions',
         'learners': ['Client', 'Other family member'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Anxious'],
         'barriers': 'Tired after ERCP; kept short and gave a written handout.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'Why the blood is not clotting normally (the infection used up the platelets and clotting factors); the products given today; use a soft toothbrush or swabs, an electric razor, no blowing the nose hard; call for help before getting up; report bleeding gums, nosebleeds, red or dark urine, black stool, new bruises or spots, headache or confusion.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “Soft brush, no razor, and I call you if I see blood or new spots.” The daughter named headache and confusion as signs to report at once.',
         'followUp': 'Reinforce tomorrow as the platelet count recovers.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 6B-04: M. B., MRN 0057 3308.',
         'situation': '66-year-old with sepsis from acute cholangitis who developed DIC with bleeding this morning; improving after blood products and ERCP drainage.',
         'background': 'Gram-negative bacteremia; piperacillin-tazobactam every 6 hours. At 1100: bleeding gums and IV sites, petechiae, red-tinged urine, BP 88/52 mm Hg, new confusion, dusky fingertips; platelets 41 × 10⁹/L, fibrinogen 1.3 g/L, INR 1.9. Given a 1000 mL bolus, platelets (no reaction), cryoprecipitate 10 units and plasma 4 units. ICU outreach assessed. ERCP at 1500: pus drained, stent placed. Taught bleeding precautions to the client and daughter.',
         'assessment': 'At 1830: T 37.9° C, P 96 beats/min, BP 116/68 mm Hg, RR 20 breaths/min, SpO₂ 96% on 1 L/min. Oriented; fingertips warm and pink; no new bleeding. Urine 60–65 mL/h, no longer red-tinged. At 1800: platelets 74 × 10⁹/L, fibrinogen 2.0 g/L, INR 1.4, lactate 2.0 mmol/L. Improving, but still at risk of bleeding and of septic shock.',
         'recommendation': 'Piperacillin-tazobactam due at 2000.\nVital signs and urine output every hour; call the provider for MAP below 65 mm Hg, urine below 30 mL/h for 2 hours, or new bleeding; ICU outreach also follows.\nBleeding precautions; check gums, skin, urine and level of consciousness each hour.\nClear fluids allowed since 1730; watch for abdominal pain after ERCP.\nCBC, INR, aPTT and fibrinogen at 0600.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Start of shift',
         'intro': 'You have the shift report, the 0600 results and your first assessment.',
         'questions': [{'step': 0, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The nurse reviews the chart and assesses the client at 0800. Which findings require follow-up? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Platelet count 96 × 10⁹/L (142 × 10⁹/L on admission)', 'correct': True},
                 {'text': 'Oriented to person, place and time', 'correct': False},
                 {'text': 'New 3 cm bruise at the venipuncture site', 'correct': True},
                 {'text': 'Potassium 4.0 mmol/L', 'correct': False},
                 {'text': 'Urine 120 mL since 0400, dark amber', 'correct': True},
                 {'text': 'Fibrinogen 2.6 g/L (4.6 g/L on admission)', 'correct': True},
                 {'text': 'Capillary refill under 3 seconds', 'correct': False},
                 {'text': 'Tympanic temperature 38.6° C', 'correct': True},
                 {'text': 'SpO₂ 95% on room air', 'correct': False},
             ],
             'explanation': '<b>Findings that require follow-up:</b> in sepsis, a platelet count falling by a third in 10 hours and a fibrinogen falling from 4.6 to 2.6 g/L (fibrinogen is normally high in infection) are early signs that clotting factors and platelets are being used up: DIC is developing. A new bruise after a routine venipuncture is the first sign of bleeding. Urine of 120 mL in 3.5 hours (about 34 mL/h, below 0.5 mL/kg/h for 70 kg) shows poor kidney perfusion, and the fever shows the infection is not yet controlled.<br><br><b>Findings that are expected or normal:</b> the client is oriented, capillary refill is brisk, and the SpO₂ and potassium are normal. They are baselines to compare with later.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client is bleeding. Analyze the findings and decide what to do first.',
         'questions': [
             {'step': 1, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client’s findings are most consistent with [[drop0]], as shown by [[drop1]] together with [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'vitamin K deficiency', 'correct': False},
                         {'text': 'disseminated intravascular coagulation', 'correct': True},
                         {'text': 'immune thrombocytopenia', 'correct': False},
                         {'text': 'an adverse effect of the antibiotic', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'jaundice and right upper quadrant pain', 'correct': False},
                         {'text': 'a temperature of 39.1° C', 'correct': False},
                         {'text': 'bleeding from several sites with cool, dusky fingertips', 'correct': True}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'falling platelets and fibrinogen with a very high D-dimer', 'correct': True},
                         {'text': 'a white blood cell count of 23.0 × 10⁹/L', 'correct': False},
                         {'text': 'a creatinine of 146 µmol/L', 'correct': False}]},
                 ]},
                 'explanation': 'In DIC, the infection triggers clotting throughout the small vessels. Platelets and clotting factors are used up (platelets 41 × 10⁹/L, fibrinogen 1.3 g/L, INR 1.9), and the clots are broken down (D-dimer 9800 µg/L, schistocytes on the smear), so the client bleeds from several sites at once. At the same time, the small clots block blood flow: cool, dusky fingertips, mottled knees, falling urine output and new confusion.<br><br><b>Vitamin K deficiency</b> raises the INR but does not lower the platelets and fibrinogen or raise the D-dimer. <b>Immune thrombocytopenia</b> lowers the platelets only, with a normal INR and fibrinogen. An antibiotic adverse effect does not explain the whole pattern.<br><br>The jaundice, fever and high white cell count belong to the cholangitis that caused the DIC; they do not show the DIC itself.',
             }},
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'Which action should the nurse take first?',
                 'options': [
                     {'text': 'Give acetaminophen 650 mg PO for the temperature of 39.1° C.', 'correct': False},
                     {'text': 'Report the findings to the provider at once using SBAR.', 'correct': True},
                     {'text': 'Offer an alcohol-based mouthwash to rinse the blood from the mouth.', 'correct': False},
                     {'text': 'Remove the oozing IV and leave the arm uncovered so the site can be watched.', 'correct': False},
                 ],
                 'explanation': 'The client has bleeding from several sites, low blood pressure (MAP 64 mm Hg), new confusion and signs of poor perfusion: this needs the provider at once for fluids, blood products and treatment of the cause. The nurse applies oxygen and pressure at the bleeding sites while the call is made.<br><br>Acetaminophen treats the fever but not the shock or the bleeding. Alcohol-based mouthwash irritates and dries bleeding gums; cool water or saline rinses are used. An oozing IV is removed only once a new IV is in place, and pressure is held with a pressure dressing afterwards; the client needs IV access for fluids and blood products.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'Blood products',
         'intro': 'The platelets are running and more products will follow. Plan the next hours of care.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Check each product and the client’s identity with a second nurse at the bedside', 'correctIndex': 0},
                 {'text': 'Take the temperature rectally for accuracy', 'correctIndex': 1},
                 {'text': 'Measure the urine output every hour', 'correctIndex': 0},
                 {'text': 'Shave the client with a safety razor', 'correctIndex': 1},
                 {'text': 'Check the colour and warmth of the fingers and toes', 'correctIndex': 0},
                 {'text': 'Give an ordered medication by intramuscular injection if the IV is not working', 'correctIndex': 1},
                 {'text': 'Assess the level of consciousness every hour', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> the two-person bedside check prevents giving the wrong product to the wrong person. Hourly urine output and the colour and warmth of the fingers and toes show whether small clots are blocking blood flow to the kidneys and skin. Hourly level of consciousness detects bleeding into the brain or poor brain perfusion.<br><br><b>Not indicated:</b> rectal temperatures can injure the bowel lining and cause bleeding; a tympanic or oral route is used. Razors with blades cause cuts; an electric razor is used. Intramuscular injections cause muscle bleeds in a client with a low platelet count; if the IV fails, the nurse restarts it or asks the provider for another route. These are the bleeding precautions the nurse uses for every client with DIC, along with gentle mouth care with a soft toothbrush or sponge, as few needle sticks as possible (blood drawn from an existing line when allowed), and firm pressure on puncture sites for at least 5 minutes.',
         }},
             {'step': 4, 'question': {
                 'type': 'select_all', 'preamble': '',
                 'stem': 'The nurse works with an unregulated care provider (UCP) for the rest of the shift. Which tasks are appropriate to assign to the UCP? <b>Select all that apply.</b>',
                 'options': [
                     {'text': 'Shave the client with an electric razor', 'correct': True},
                     {'text': 'Help the client blow the nose firmly to clear dried blood', 'correct': False},
                     {'text': 'Help with mouth care using a soft toothbrush or sponge', 'correct': True},
                     {'text': 'Check the platelets with the second nurse at the bedside', 'correct': False},
                     {'text': 'Report new bleeding, such as pink urine or blood on the pillow, to the nurse at once', 'correct': True},
                     {'text': 'Look at the fingers and decide whether the provider must be called', 'correct': False},
                 ],
                 'explanation': 'The nurse can assign a UCP tasks that are routine, have a predictable outcome and need no nursing judgment, with clear instructions on what to report and when. Assessment, evaluation, teaching, medication decisions and the care of an unstable client stay with the nurse, who remains accountable for the client.<br><br>Here, the bleeding precautions of daily care (electric razor, soft toothbrush or sponge) and reporting new bleeding can be assigned. Blowing the nose firmly can restart bleeding. The bedside check of a blood product is done by two regulated nurses (or as hospital policy states), and judging perfusion and the need to call the provider is nursing assessment.',
             }},
         ]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with this morning, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings at 1100. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'Platelets 74 × 10⁹/L (41 × 10⁹/L at 1030)', 'correctIndex': 0},
                 {'text': 'BP 116/68 mm Hg (88/52 mm Hg at 1100)', 'correctIndex': 0},
                 {'text': 'Yellow skin and sclerae', 'correctIndex': 1},
                 {'text': 'Oriented to person, place and time (not to time at 1100)', 'correctIndex': 0},
                 {'text': 'Fibrinogen 2.0 g/L (1.3 g/L at 1030)', 'correctIndex': 0},
                 {'text': 'Urine 60–65 mL/h, amber (50 mL in 3 hours, red-tinged, at 1045)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> the products replaced platelets and fibrinogen, and draining the infected bile duct removed the cause of the DIC, so the counts are rising, the bleeding has stopped and the urine is no longer red. Better blood pressure, a return to full orientation and good urine output show that perfusion has improved.<br><br><b>No change:</b> the jaundice will take days to fade after the bile duct is drained; it is expected to be unchanged today.<br><br>The client still has a low platelet count and an INR of 1.4, so bleeding precautions and close monitoring continue overnight.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0730'): 'tp1', ('mar', 'm-pip', '0800'): 'tp1', ('mar', 'm-apap', '0900'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1100'): 'tp2', ('assessments', '1100'): 'tp2', ('io', '1045'): 'tp2', ('nursingNotes', '1105'): 'tp2', ('nursingNotes', '1110'): 'tp2',
    ('transfusions', '1155'): 'tp3',
    ('vitals', '1400'): 'tp4', ('assessments', '1400'): 'tp4', ('nursingNotes', '1400'): 'tp4', ('carePlans', '1400'): 'tp4', ('mar', 'm-pip', '1400'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = {('mar', 'm-apap', '0900')}

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Tachycardic', 'Capillary refill under 3 seconds', 'Peripheral pulses palpable'],
                   'Gastrointestinal': ['Bowel sounds present'], 'Genitourinary': ['Voiding', 'Urine dark amber'],
                   'Integumentary': ['Jaundice', 'Bruising', 'Mucous membranes dry'], 'Pain': ['Abdominal pain']},
        'avoid': {'Neurological': ['Confused'], 'Cardiovascular': ['Capillary refill 3 seconds or more'], 'Gastrointestinal': ['Abdomen soft, non-tender', 'Bleeding gums'],
                  'Integumentary': ['Petechiae', 'Oozing at puncture sites', 'Mottled'], 'Pain': ['No pain']}},
    ('assessments', '1100'): {
        'expect': {'Neurological': ['Confused|Restless'], 'Cardiovascular': ['Tachycardic', 'Capillary refill 3 seconds or more', 'Peripheral pulses weak'],
                   'Gastrointestinal': ['Bleeding gums'], 'Genitourinary': ['Blood in urine', 'Decreased urine output'],
                   'Integumentary': ['Hot', 'Mottled', 'Fingers or toes dusky', 'Petechiae', 'Oozing at puncture sites']},
        'avoid': {'Neurological': ['Oriented to person, place and time'], 'Cardiovascular': ['Capillary refill under 3 seconds'], 'Integumentary': ['Cool', 'Skin intact']}},
    ('assessments', '1400'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Cardiovascular': ['Tachycardic', 'Peripheral pulses palpable'],
                   'Genitourinary': ['Urinary catheter', 'Blood in urine'], 'Integumentary': ['Petechiae'], 'Pain': ['Abdominal pain']},
        'avoid': {'Neurological': ['Confused'], 'Gastrointestinal': ['Bleeding gums'], 'Integumentary': ['Fingers or toes dusky']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Risk for shock', 'Deficient fluid volume', 'Ineffective peripheral tissue perfusion', 'Risk for bleeding'], 'priority': [1]},
    ('carePlans', '1400'): {'accept': ['Risk for bleeding', 'Ineffective peripheral tissue perfusion'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Dietitian']},
    ('teaching', '1700'): {'accept': ['Bleeding precautions', 'Signs of bleeding to report'], 'acceptRegex': 'bleed',
                           'learners': ['Client', 'Other family member'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
