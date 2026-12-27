"""Simulated EHR scenario: community-acquired pneumonia with early sepsis, day shift.

Writes ehr/scenarios/pneumonia-day-shift.json (stage 1 format: everything the chart shows, each entry
with the chart time it was charted; the EHR shows an entry once the shift clock reaches its time).
The student is a nursing student working with the client's primary nurse. Entries with "role": "student"
are the primary nurse's charting. Those that also carry "task": "<time point id>" are what the student
charts at that time point (stage 2 on): the EHR hides them from the student's chart and keeps them as the
answer key (compared with the student's charting in stage 6). The bedside findings give the student every
value those tasks need.

Clinical content written for teaching (NURS 1021); flagged for clinician review before class use.
Values in SI units with MCC reference ranges (js/lab-ranges.js); temperatures "38.4° C".
Run: python3 drafts/build_ehr_pneumonia.py
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ehr', 'scenarios', 'pneumonia-day-shift.json')


def at(day, time):
    return {'day': day, 'time': time}


NIGHT = 'Night nurse'
EVENING = 'Evening nurse'
ED = 'Emergency department nurse'
PRIMARY = 'Primary nurse'
HOSP = 'Hospitalist service'

scenario = {
    'id': 'pneumonia-day-shift',
    'version': 5,
    'title': 'Pneumonia, day shift',
    'course': 'NURS 1021',
    'topic': 'Respiratory infection and sepsis',
    'draft': True,
    'authorReview': 'New scenario (stages 1–6). Stage 6 added the scoring details of the answer key: the assessment findings each assessment should mark (and findings that contradict the bedside), the IV-site findings, the accepted care-plan problems and priorities (gas exchange at 0845; shock or fluid volume at 1400), the diabetes educator referral, and the teaching topic, learners and teach-back; lisinopril at 0900 accepts given or held. Stage 5 added four clinical judgment checkpoints (0800 findings that need follow-up, 1100 sepsis and the first action, 1130 the next hour of care, 1845 evaluation), with rationales to review. Stage 4 added the afternoon to 1845 (vital signs, repeat lactate, oxygen weaned to 3 L/min, supper glucose and insulin, acetaminophen at 1430, ceftriaxone due 1830), the care plans and their evaluations, the interprofessional entries (respiratory therapy, pharmacy, dietitian, physiotherapy), the teaching need at 1500 and the ISBAR handoff; the answer-key care plans, teaching record, diabetes educator referral and handoff need review. Lisinopril at 0900 (BP 118/70 mm Hg, rising creatinine, poor intake): the key gives it per the hold parameter; holding it and telling the provider is also defensible, and both are accepted in the scoring. Clinical values, orders, the correction-insulin scale, the timeline and the charting tasks with their answer-key entries need clinician review before class use. RN-focus revision (Dec 2026): a delegation question (what to assign to a UCP during the bolus) was added to the 1130 checkpoint.',
    'summary': 'A 68-year-old client admitted overnight with right lower lobe pneumonia shows early signs of sepsis during the day shift.',
    'handoffFormat': 'ISBAR',  # or 'I-PASS'; the EHR offers both
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 4B-12 on the medical unit with the client’s primary nurse, from 0700 to 1900 on Day 2 of the admission.',
        'The client was admitted last evening from the emergency department with community-acquired pneumonia. Begin by reading the shift report in the nursing notes, then review the provider charts, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point new information appears: what you find at the bedside, results, orders and notes. Assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: write a nursing care plan for the priority problems, evaluate it, add to the interprofessional plan, record any teaching, and give the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are in the room for your first assessment.'},
        {'id': 'tp2', **at(2, '1100'), 'title': 'A change in the client',
         'brief': 'The client’s call light comes on at 1100.'},
        {'id': 'tp3', **at(2, '1130'), 'title': 'After the call to the provider', 'requires': ['sbar'],
         'brief': 'The primary nurse called the provider at 1110. Review what has happened since.'},
        {'id': 'tp4', **at(2, '1400'), 'title': 'Reassessment',
         'brief': 'Two and a half hours after the fluid bolus started, you reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845. Review the afternoon, finish your charting, and give the handoff report.'},
    ],
    'patient': {
        'initials': 'R. T.',
        'age': 68,
        'sex': 'Male',
        'mrn': '0048 2916',
        'codeStatus': 'Full code',
        'allergies': [{'agent': 'Sulfonamides', 'reaction': 'rash'}],
        'isolation': 'Droplet (influenza and SARS-CoV-2 PCR pending)',
        'diet': 'Consistent carbohydrate',
        'heightCm': 175,
        'weightKg': 92,
        'room': '4B-12',
        'admitted': at(1, '1950'),
        'diagnosis': 'Community-acquired pneumonia, right lower lobe',
        'attending': HOSP,
    },
    'bannerChanges': [
        {**at(2, '1300'), 'field': 'isolation', 'value': 'None (droplet precautions stopped at 1300)'},
    ],

    # What the nurse finds at the bedside at each time point (the student's assessment data).
    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is sitting up in bed, coughing, and says, “I feel worn out.” The breakfast tray is untouched.',
            'Monitor: P 106 beats/min, BP 118/70 mm Hg, SpO₂ 92% on 2 L/min by nasal cannula. Tympanic temperature 38.4° C. You count respirations at 24 breaths/min, slightly laboured.',
            'Coarse crackles and bronchial breath sounds over the right lower posterior chest; the other lung fields are clear. Cough productive of thick, rust-coloured sputum. Right-sided chest pain on deep breathing, 3/10.',
            'Alert and oriented to person, place and time. Skin warm and flushed; mucous membranes dry. Capillary refill under 3 seconds; no edema. Bowel sounds present; abdomen soft. The client voided 120 mL of dark amber urine at 0730.',
            'The 20 G IV in the left forearm has no redness, swelling or pain; it flushes easily and the dressing is dry and intact.',
            'The client has not fallen in the past 3 months and walks only to the bathroom, with one person to steady a weak gait; the client knows to call for help. The client turns in bed without help but tires quickly, has eaten little for 2 days, and the gown is damp with sweat at times. Sensation is intact.',
        ]},
        {**at(2, '1130'), 'text': [
            'The fluid bolus is running at 1000 mL/h through the left forearm IV. The client is on oxygen at 4 L/min by nasal cannula and says, “It’s a little easier to breathe.”',
            'Before lunch, you check the point-of-care glucose: 13.6 mmol/L.',
        ]},
        {**at(2, '1100'), 'text': [
            'The call light is on. The client says, “I can’t catch my breath.”',
            'Monitor: P 118 beats/min, BP 94/58 mm Hg, SpO₂ 89% on 2 L/min. Tympanic temperature 38.9° C. Respirations 28 breaths/min with accessory muscle use.',
            'Crackles over the right lower posterior chest, unchanged; no crackles elsewhere. Skin hot and diaphoretic. Alert and oriented, more tired. Chest pain 4/10 on deep breathing.',
            'Last void at 1045: 80 mL of dark amber urine.',
        ]},
        {**at(2, '1400'), 'text': [
            'The client is resting with the head of the bed at 45° and says, “My breathing is a bit easier.”',
            'Monitor: P 102 beats/min, BP 112/66 mm Hg, SpO₂ 94% on 4 L/min. Tympanic temperature 38.6° C. Respirations 22 breaths/min.',
            'Crackles over the right lower posterior chest, unchanged; no new crackles. Alert and oriented. Chest pain 3/10.',
            'Voided 140 mL of amber urine at 1330.',
        ]},
        {**at(2, '1500'), 'text': [
            'The incentive spirometer sits on the table out of reach. The client says, “I’ve only done it a few times since lunch. It makes me cough, so what’s the point?” The best volume today is 900 mL (goal 1500 mL).',
            'The client is alert, breathing more easily, and says, “Show me again, then.” The spouse has arrived and asks how to help.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is sitting in the chair after supper and says, “I feel better than this morning.” The spouse is at the bedside.',
            'Monitor: P 94 beats/min, BP 120/72 mm Hg, SpO₂ 95% on 3 L/min by nasal cannula. Tympanic temperature 37.8° C. Respirations 20 breaths/min, unlaboured.',
            'Crackles over the right lower posterior chest, fewer than at 1400. Cough productive of thick, rust-coloured sputum. Chest pain 2/10 on deep breathing. The client reaches 1000 mL on the incentive spirometer and has used it each hour since 1530.',
            'Alert and oriented. Mucous membranes moist. Voided 220 mL of yellow urine at 1800.',
            'The client asks, “My sugar has never been this high. Is that the infection? I don’t really know what to do with my diabetes when I’m sick.”',
            'Ceftriaxone 1 g IV is due at 1830; the IV in the left forearm has no redness or swelling and flushes easily. The blood culture identification is still pending.',
        ]},
    ],

    'providerNotes': [
        {'id': 'hp', **at(1, '1930'), 'type': 'History and physical', 'author': HOSP, 'sections': [
            ['Reason for admission', 'Cough, fever and shortness of breath for 3 days.'],
            ['History of present illness', 'The client is a 68-year-old with type 2 diabetes and hypertension who reports 3 days of cough with rust-coloured sputum, fever to 38.9° C at home, chills, right-sided chest pain on deep breathing and increasing shortness of breath. Oral intake has been poor for 2 days. No hospital stay or antibiotics in the past 90 days.'],
            ['Past history', 'Type 2 diabetes (HbA1c 8.1% three months ago), hypertension, hyperlipidemia. Former smoker, 30 pack-years, quit 8 years ago. No influenza vaccine this season; pneumococcal vaccine status unknown.'],
            ['Home medications', 'Metformin 1000 mg PO twice daily; lisinopril 10 mg PO daily; atorvastatin 40 mg PO at bedtime.'],
            ['Allergies', 'Sulfonamides (rash).'],
            ['Social', 'Lives with spouse in a bungalow; independent in daily activities; alcohol about 2 drinks per week.'],
            ['Examination (emergency department)', 'T 38.6° C, P 104 beats/min, RR 24 breaths/min, BP 136/82 mm Hg, SpO₂ 91% on room air. Alert and oriented. Crackles and bronchial breath sounds over the right lower posterior chest, dull to percussion. Dry mucous membranes. No peripheral edema.'],
            ['Results', 'Chest x-ray: right lower lobe consolidation. WBC 15.9 × 10⁹/L, CRP 186 mg/L, lactate 2.1 mmol/L, urea 9.4 mmol/L, creatinine 98 µmol/L.'],
            ['Severity', 'CURB-65 score 2 (urea above 7 mmol/L; age 65 or older).'],
            ['Assessment and plan', 'Community-acquired pneumonia, right lower lobe, CURB-65 score 2: admit to the medical unit. Ceftriaxone and azithromycin; blood and sputum cultures sent before the first doses. IV fluids. Oxygen to keep SpO₂ 92–96%. Hold metformin; basal insulin with correction doses. VTE prophylaxis. Monitor for sepsis.'],
        ]},
        {'id': 'prog1', **at(2, '0730'), 'type': 'Progress note', 'author': HOSP, 'sections': [
            ['Subjective', 'The client slept poorly because of coughing and is still short of breath with activity.'],
            ['Objective', 'Overnight temperature up to 38.1° C. SpO₂ 93–94% on 2 L/min. WBC 16.8 × 10⁹/L, creatinine 112 µmol/L (98 on admission), urea 10.8 mmol/L. Blood cultures: no growth at 12 hours.'],
            ['Assessment', 'Pneumonia, day 1 of antibiotics. Mild acute kidney injury, likely from dehydration.'],
            ['Plan', 'Continue antibiotics and IV fluids. Encourage oral fluids. Nursing to notify for SBP below 100 mm Hg, SpO₂ below 92% or new confusion.'],
        ]},
        {'id': 'event', **at(2, '1120'), 'type': 'Event note', 'author': HOSP, 'sections': [
            ['Called by nursing at 1110', 'Temperature 38.9° C, P 118 beats/min, RR 28 breaths/min, BP 94/58 mm Hg, SpO₂ 89% on 2 L/min, improved to 93% on 4 L/min. Urine output 200 mL since 0700.'],
            ['Assessment', 'Possible sepsis from right lower lobe pneumonia, with low blood pressure and falling urine output.'],
            ['Plan', '0.9% sodium chloride 1000 mL bolus over 60 minutes. Lactate now and 2 hours after the bolus. Hold lisinopril. Titrate oxygen up to 6 L/min. Bedside review at 1230; ICU outreach if SBP stays below 90 mm Hg after fluids.'],
        ]},
        {'id': 'review', **at(2, '1235'), 'type': 'Bedside review', 'author': HOSP, 'sections': [
            ['Findings', 'After the bolus: BP 108/64 mm Hg, P 106 beats/min, RR 24 breaths/min, SpO₂ 94% on 4 L/min. Crackles right lower lobe, no new crackles. Alert and oriented. Lactate 3.4 mmol/L at 1130.'],
            ['Assessment', 'Sepsis from right lower lobe pneumonia, responding to fluids. No signs of fluid overload.'],
            ['Plan', 'Continue ceftriaxone and azithromycin. Increase 0.9% sodium chloride to 100 mL/h. Vital signs every hour for 4 hours. Repeat lactate as ordered. Lisinopril stays on hold. ICU outreach if SBP below 90 mm Hg or lactate rising.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '2030'), 'by': EVENING, 'text': 'The client arrived on the unit at 1950 by stretcher from the emergency department. Oxygen at 2 L/min by nasal cannula. The client reports right-sided chest pain on deep breathing, 4/10. Oriented to the room and call light. The spouse is at the bedside.'},
        {**at(2, '0230'), 'by': NIGHT, 'text': 'The client woke coughing and reports right-sided chest pain, 3/10. Acetaminophen given at 0200. Repositioned with the head of the bed at 45°. Drank 150 mL of water.'},
        {**at(2, '0600'), 'by': NIGHT, 'text': 'Morning bloodwork drawn. Weight 91.4 kg. The client slept about 3 hours in total. SpO₂ 93% on 2 L/min.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 68-year-old in 4B-12, day 1 of treatment for right lower lobe pneumonia. Background: type 2 diabetes, hypertension; ceftriaxone and azithromycin started in the emergency department last evening; metformin on hold. Assessment: temperature 37.9–38.1° C overnight, P 96–98 beats/min, SpO₂ 93–94% on 2 L/min, crackles right lower lobe. Poor oral intake; urine output 650 mL overnight. Creatinine up to 112 µmol/L this morning. Recommendation: encourage fluids, watch the blood pressure and urine output, glucose before breakfast is due.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports feeling “more tired than yesterday.” Coarse crackles in the right lower lobe. Incentive spirometer 750 mL. Encouraged oral fluids; the client drank 240 mL.'},
        {**at(2, '1105'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports being more short of breath. T 38.9° C, P 118 beats/min, RR 28 breaths/min, BP 94/58 mm Hg, SpO₂ 89% on 2 L/min. Oxygen increased to 4 L/min per order; SpO₂ 93%. Head of the bed raised to 45°. Provider to be called.'},
        {**at(2, '1110'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: BP down to 94/58 mm Hg and P 118 beats/min since 1100. Background: right lower lobe pneumonia, on antibiotics since 1830 yesterday; lisinopril given at 0900. Assessment: T 38.9° C, RR 28 breaths/min, SpO₂ 89% on 2 L/min, now 93% on 4 L/min; urine 200 mL since 0700; concerned about sepsis. Recommendation: asked the provider to assess the client and whether a fluid bolus and lactate are wanted. Telephone orders received at 1115, read back and verified.'},
        {**at(2, '1125'), 'by': PRIMARY, 'role': 'student', 'text': '0.9% sodium chloride 1000 mL bolus started at 1000 mL/h through the left forearm IV. Lungs reassessed before the bolus: crackles right lower lobe only. Lactate drawn at 1120.'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'text': 'Bolus completed at 1225. BP 108/64 mm Hg, P 106 beats/min, SpO₂ 94% on 4 L/min. No new crackles. The provider assessed the client at the bedside.'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Reassessed 2.5 hours after the fluid bolus started. T 38.6° C, P 102 beats/min, RR 22 breaths/min, BP 112/66 mm Hg (MAP 81), SpO₂ 94% on 4 L/min. Crackles right lower lobe, unchanged; no new crackles. Voided 140 mL at 1330. The client reports that breathing is easier. Hourly vital signs continue.'},
        {**at(2, '1345'), 'by': PRIMARY, 'role': 'student', 'text': 'Microbiology called with a critical result: blood culture growing Gram-positive cocci in pairs in 1 of 2 bottles. Result read back. Provider notified at 1347; no new orders, current antibiotics continue.'},
        {**at(2, '1430'), 'by': PRIMARY, 'text': 'T 38.6° C and chest pain 3/10; acetaminophen 650 mg PO given. Repeat lactate drawn at 1425.'},
        {**at(2, '1700'), 'by': PRIMARY, 'text': 'SpO₂ 96% on 4 L/min; oxygen weaned to 3 L/min per order, SpO₂ 95%. The client ate 50% of supper and drank 300 mL. Glucose 10.6 mmol/L before supper; insulin lispro 4 units given at 1645.'},
    ],

    'assessments': [
        {**at(1, '2030'), 'by': EVENING, 'title': 'Admission assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time. Moves all limbs.'],
            ['Respiratory', 'RR 24 breaths/min. Crackles and bronchial breath sounds right lower lobe. Productive cough, rust-coloured sputum. Oxygen 2 L/min by nasal cannula.'],
            ['Cardiovascular', 'P 104 beats/min, regular. Capillary refill under 3 seconds. No edema.'],
            ['Gastrointestinal', 'Poor appetite. Bowel sounds present. Last bowel movement yesterday.'],
            ['Genitourinary', 'Voiding; urine dark yellow.'],
            ['Integumentary', 'Warm, flushed. Skin intact. Mucous membranes dry.'],
            ['Psychosocial', 'Worried about being in hospital; the spouse is supportive.'],
        ]},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented to person, place and time.'],
            ['Respiratory', 'RR 24 breaths/min, slightly laboured. Coarse crackles and bronchial breath sounds right lower lobe; other fields clear. Productive cough, thick rust-coloured sputum. SpO₂ 92% on 2 L/min.'],
            ['Cardiovascular', 'P 106 beats/min, regular. Capillary refill under 3 seconds. No edema.'],
            ['Gastrointestinal', 'Breakfast untouched. Bowel sounds present.'],
            ['Genitourinary', 'Voiding; urine dark amber.'],
            ['Integumentary', 'Warm, flushed, dry mucous membranes. Skin intact. Peripheral IV left forearm: no redness or swelling.'],
            ['Pain', 'Right-sided chest pain on deep breathing, 3/10.'],
        ]},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Respiratory', 'RR 28 breaths/min with accessory muscle use. Crackles right lower lobe, unchanged. SpO₂ 89% on 2 L/min.'],
            ['Cardiovascular', 'P 118 beats/min, BP 94/58 mm Hg.'],
            ['Neurological', 'Alert and oriented; more tired.'],
            ['Integumentary', 'Hot and diaphoretic.'],
        ]},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Respiratory', 'RR 22 breaths/min. Crackles right lower lobe, unchanged; no new crackles. SpO₂ 94% on 4 L/min.'],
            ['Cardiovascular', 'P 102 beats/min, BP 112/66 mm Hg.'],
            ['Neurological', 'Alert and oriented.'],
        ]},
    ],

    'admissionHistory': {**at(1, '2030'), 'by': EVENING, 'sections': [
        ['Reason for admission (client’s words)', '“I can’t shake this cough and I get winded walking to the bathroom.”'],
        ['Functional status', 'Independent at home; walks without an aid; no falls in the past year.'],
        ['Support', 'Lives with spouse, who visits daily.'],
        ['Diabetes self-care', 'Checks glucose “a few times a week”; no diabetes teaching since diagnosis 9 years ago.'],
        ['Advance care planning', 'Full code, confirmed with the client.'],
    ]},

    # Vital signs: t ° C, p beats/min, rr breaths/min, bp mm Hg, spo2 %, o2 text, pain /10
    'vitals': [
        {**at(1, '1950'), 'by': EVENING, 't': 38.6, 'p': 104, 'rr': 24, 'sbp': 136, 'dbp': 82, 'spo2': 94, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(2, '0000'), 'by': NIGHT, 't': 38.1, 'p': 98, 'rr': 22, 'sbp': 130, 'dbp': 78, 'spo2': 94, 'o2': 'NC 2 L/min', 'pain': 3},
        {**at(2, '0400'), 'by': NIGHT, 't': 37.9, 'p': 96, 'rr': 22, 'sbp': 126, 'dbp': 74, 'spo2': 93, 'o2': 'NC 2 L/min', 'pain': 2},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 38.4, 'p': 106, 'rr': 24, 'sbp': 118, 'dbp': 70, 'spo2': 92, 'o2': 'NC 2 L/min', 'pain': 3},
        {**at(2, '1100'), 'by': PRIMARY, 'role': 'student', 't': 38.9, 'p': 118, 'rr': 28, 'sbp': 94, 'dbp': 58, 'spo2': 89, 'o2': 'NC 2 L/min', 'pain': 4},
        {**at(2, '1110'), 'by': PRIMARY, 'role': 'student', 'spo2': 93, 'o2': 'NC 4 L/min'},
        {**at(2, '1145'), 'by': PRIMARY, 'role': 'student', 'p': 116, 'rr': 26, 'sbp': 98, 'dbp': 60, 'spo2': 93, 'o2': 'NC 4 L/min'},
        {**at(2, '1200'), 'by': PRIMARY, 'role': 'student', 't': 38.8, 'p': 112, 'rr': 26, 'sbp': 102, 'dbp': 62, 'spo2': 93, 'o2': 'NC 4 L/min'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'p': 106, 'rr': 24, 'sbp': 108, 'dbp': 64, 'spo2': 94, 'o2': 'NC 4 L/min'},
        {**at(2, '1330'), 'by': PRIMARY, 'role': 'student', 'p': 104, 'rr': 22, 'sbp': 110, 'dbp': 66, 'spo2': 94, 'o2': 'NC 4 L/min'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 't': 38.6, 'p': 102, 'rr': 22, 'sbp': 112, 'dbp': 66, 'spo2': 94, 'o2': 'NC 4 L/min', 'pain': 3},
        {**at(2, '1430'), 'by': PRIMARY, 'p': 100, 'rr': 22, 'sbp': 114, 'dbp': 68, 'spo2': 95, 'o2': 'NC 4 L/min'},
        {**at(2, '1530'), 'by': PRIMARY, 't': 38.0, 'p': 98, 'rr': 20, 'sbp': 116, 'dbp': 70, 'spo2': 95, 'o2': 'NC 4 L/min', 'pain': 2},
        {**at(2, '1630'), 'by': PRIMARY, 't': 37.9, 'p': 96, 'rr': 20, 'sbp': 118, 'dbp': 70, 'spo2': 96, 'o2': 'NC 4 L/min'},
        {**at(2, '1700'), 'by': PRIMARY, 'spo2': 95, 'o2': 'NC 3 L/min'},
    ],

    # Orders. changes: later status of the order (On hold, Changed, Discontinued, Completed, Resulted).
    'orders': [
        {'id': 'o1', **at(1, '1950'), 'type': 'Admission', 'text': 'Admit to the medical unit, Hospitalist service. Condition: guarded.'},
        {'id': 'o2', **at(1, '1950'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(1, '1950'), 'type': 'Nursing', 'text': 'Vital signs every 4 hours and as needed; continuous pulse oximetry.',
         'changes': [{**at(2, '1235'), 'status': 'Changed', 'note': 'See the 1235 order'}]},
        {'id': 'o4', **at(1, '1950'), 'type': 'Respiratory', 'text': 'Oxygen by nasal cannula 1–4 L/min to keep SpO₂ 92–96%.',
         'changes': [{**at(2, '1115'), 'status': 'Changed', 'note': 'See the 1115 order'}]},
        {'id': 'o5', **at(1, '1950'), 'type': 'Nursing', 'text': 'Droplet precautions until influenza A/B and SARS-CoV-2 PCR results.',
         'changes': [{**at(2, '1300'), 'status': 'Discontinued', 'note': 'PCR not detected'}]},
        {'id': 'o6', **at(1, '1950'), 'type': 'Nursing', 'text': 'Activity: up with assistance; fall precautions.'},
        {'id': 'o7', **at(1, '1950'), 'type': 'Diet', 'text': 'Diet: consistent carbohydrate; encourage oral fluids.'},
        {'id': 'o8', **at(1, '1950'), 'type': 'IV', 'text': '0.9% sodium chloride IV at 75 mL/h.',
         'changes': [{**at(2, '1235'), 'status': 'Changed', 'note': 'Increased to 100 mL/h'}]},
        {'id': 'o9', **at(1, '1950'), 'type': 'Medication', 'text': 'Ceftriaxone 1 g IV every 24 hours.'},
        {'id': 'o10', **at(1, '1950'), 'type': 'Medication', 'text': 'Azithromycin 500 mg IV every 24 hours.'},
        {'id': 'o11', **at(1, '1950'), 'type': 'Medication', 'text': 'Acetaminophen 650 mg PO every 6 hours as needed for temperature above 38.5° C or mild pain. Maximum 3 g in 24 hours.'},
        {'id': 'o12', **at(1, '1950'), 'type': 'Medication', 'text': 'Lisinopril 10 mg PO daily at 0900. Hold if SBP below 100 mm Hg.',
         'changes': [{**at(2, '1115'), 'status': 'On hold', 'note': 'Held until reassessed by the provider'}]},
        {'id': 'o13', **at(1, '1950'), 'type': 'Medication', 'text': 'Enoxaparin 40 mg subcut daily.'},
        {'id': 'o14', **at(1, '1950'), 'type': 'Medication', 'text': 'Insulin glargine 18 units subcut at 2100.'},
        {'id': 'o15', **at(1, '1950'), 'type': 'Medication', 'text': 'Insulin lispro subcut before meals, by point-of-care glucose: 8.1–10.0 mmol/L 2 units; 10.1–12.0 mmol/L 4 units; 12.1–14.0 mmol/L 6 units; 14.1–16.0 mmol/L 8 units; above 16.0 mmol/L 10 units and notify the provider.'},
        {'id': 'o16', **at(1, '1950'), 'type': 'Medication', 'text': 'Atorvastatin 40 mg PO at bedtime.'},
        {'id': 'o17', **at(1, '1950'), 'type': 'Medication', 'text': 'Hold home metformin.'},
        {'id': 'o18', **at(1, '1950'), 'type': 'Nursing', 'text': 'Point-of-care glucose before meals and at bedtime.'},
        {'id': 'o19', **at(1, '1950'), 'type': 'Respiratory', 'text': 'Incentive spirometer 10 times an hour while awake.'},
        {'id': 'o20', **at(1, '1950'), 'type': 'Nursing', 'text': 'Intake and output. Daily weight at 0600.'},
        {'id': 'o21', **at(1, '1950'), 'type': 'Laboratory', 'text': 'CBC, electrolytes, urea, creatinine, glucose, CRP and lactate at 0600 on Day 2.',
         'changes': [{**at(2, '0645'), 'status': 'Resulted'}]},
        {'id': 'o22', **at(1, '1800'), 'type': 'Laboratory', 'by': 'Emergency physician', 'text': 'Blood cultures × 2, sputum culture and Gram stain before the first antibiotic dose. Influenza A/B and SARS-CoV-2 PCR.'},
        {'id': 'o23', **at(2, '1115'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': '0.9% sodium chloride 1000 mL IV bolus over 60 minutes. STAT.',
         'changes': [{**at(2, '1225'), 'status': 'Completed'}]},
        {'id': 'o24', **at(2, '1115'), 'type': 'Respiratory', 'mode': 'Telephone order, read back and verified', 'text': 'Oxygen by nasal cannula up to 6 L/min to keep SpO₂ 92–96%. Notify if SpO₂ is below 92% on 6 L/min.'},
        {'id': 'o25', **at(2, '1115'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'Lactate STAT, and repeat 2 hours after the bolus ends.',
         'changes': [{**at(2, '1450'), 'status': 'Resulted', 'note': 'Repeat lactate 2.2 mmol/L'}]},
        {'id': 'o26', **at(2, '1115'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Hold lisinopril until reassessed by the provider.'},
        {'id': 'o27', **at(2, '1115'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Notify the provider for SBP below 90 mm Hg, MAP below 65 mm Hg, or urine output below 46 mL/h (0.5 mL/kg/h) for 2 hours.'},
        {'id': 'o28', **at(2, '1235'), 'type': 'IV', 'text': 'Increase 0.9% sodium chloride IV to 100 mL/h.'},
        {'id': 'o29', **at(2, '1235'), 'type': 'Nursing', 'text': 'Vital signs every hour for 4 hours, then every 4 hours.'},
    ],

    # MAR rows. kind: scheduled (times), prn (everyHours), continuous, once. admin: what was given.
    'mar': [
        {'id': 'm-bolus', 'order': 'o23', 'name': '0.9% sodium chloride', 'dose': '1000 mL bolus', 'route': 'IV over 60 min', 'kind': 'once',
         'admin': [{**at(2, '1125'), 'by': PRIMARY, 'role': 'student', 'status': 'Started', 'note': '1000 mL/h, left forearm IV'},
                   {**at(2, '1225'), 'by': PRIMARY, 'role': 'student', 'status': 'Completed', 'note': '1000 mL infused'}]},
        {'id': 'm-ns', 'order': 'o8', 'name': '0.9% sodium chloride', 'dose': '75 mL/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(1, '1950'), 'rate': 75}, {**at(2, '1240'), 'rate': 100}],
         'admin': [{**at(1, '1950'), 'by': EVENING, 'status': 'Started', 'note': '75 mL/h'},
                   {**at(2, '1240'), 'by': PRIMARY, 'role': 'student', 'status': 'Rate changed', 'note': '100 mL/h per 1235 order'}]},
        {'id': 'm-lispro', 'order': 'o15', 'name': 'Insulin lispro', 'dose': 'Correction scale', 'route': 'Subcut', 'kind': 'scheduled', 'times': ['0730', '1130', '1630'],
         'site': 'subcut', 'assess': ['glucose'], 'doseUnit': 'units',
         'scale': [[0, 8.0, 0], [8.1, 10.0, 2], [10.1, 12.0, 4], [12.1, 14.0, 6], [14.1, 16.0, 8], [16.1, 40, 10]],
         'admin': [{**at(2, '0745'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': '4 units, left abdomen (glucose 11.8 mmol/L)', 'for': '0730'},
                   {**at(2, '1145'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': '6 units, right abdomen (glucose 13.6 mmol/L)', 'for': '1130'},
                   {**at(2, '1645'), 'by': PRIMARY, 'status': 'Given', 'note': '4 units, left abdomen (glucose 10.6 mmol/L)', 'for': '1630'}]},
        {'id': 'm-apap', 'order': 'o11', 'name': 'Acetaminophen', 'dose': '650 mg', 'route': 'PO', 'kind': 'prn', 'everyHours': 6, 'maxMgPerDay': 3000, 'mgPerDose': 650,
         'assess': ['t', 'pain'], 'prnReasons': ['Temperature above 38.5° C', 'Mild pain'],
         'admin': [{**at(2, '0200'), 'by': NIGHT, 'status': 'Given', 'note': 'Chest pain 3/10'},
                   {**at(2, '0815'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Chest pain 3/10, T 38.4° C'},
                   {**at(2, '1430'), 'by': PRIMARY, 'status': 'Given', 'note': 'T 38.6° C, chest pain 3/10'}]},
        {'id': 'm-lisinopril', 'order': 'o12', 'name': 'Lisinopril', 'dose': '10 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0900'],
         'assess': ['bp'], 'hold': {'sbpBelow': 100},
         'admin': [{**at(2, '0900'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'BP 118/70 mm Hg at 0800', 'for': '0900'}]},
        {'id': 'm-enox', 'order': 'o13', 'name': 'Enoxaparin', 'dose': '40 mg', 'route': 'Subcut', 'kind': 'scheduled', 'times': ['0900'],
         'site': 'subcut', 'showLab': 'Platelet count',
         'admin': [{**at(2, '0910'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Left abdomen', 'for': '0900'}]},
        {'id': 'm-ceftriaxone', 'order': 'o9', 'name': 'Ceftriaxone', 'dose': '1 g', 'route': 'IV', 'kind': 'scheduled', 'times': ['1830'],
         'admin': [{**at(1, '1830'), 'by': ED, 'status': 'Given', 'for': '1830'},
                   {**at(2, '1835'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Left forearm IV, over 30 minutes', 'for': '1830'}]},
        {'id': 'm-azithro', 'order': 'o10', 'name': 'Azithromycin', 'dose': '500 mg', 'route': 'IV', 'kind': 'scheduled', 'times': ['1900'],
         'admin': [{**at(1, '1900'), 'by': ED, 'status': 'Given', 'for': '1900'}]},
        {'id': 'm-glargine', 'order': 'o14', 'name': 'Insulin glargine', 'dose': '18 units', 'route': 'Subcut', 'kind': 'scheduled', 'times': ['2100'],
         'admin': [{**at(1, '2100'), 'by': EVENING, 'status': 'Given', 'note': 'Right abdomen', 'for': '2100'}]},
        {'id': 'm-atorva', 'order': 'o16', 'name': 'Atorvastatin', 'dose': '40 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['2100'],
         'admin': [{**at(1, '2100'), 'by': EVENING, 'status': 'Given', 'for': '2100'}]},
    ],

    # What the provider says after the student's SBAR call (Stage 3): telephone orders to read back.
    'sbarResponse': {'provider': HOSP, 'says': 'Thanks for calling. I will come and see the client by 1230. For now: give a 1000 mL bolus of 0.9% sodium chloride over 60 minutes, STAT. You can titrate the oxygen up to 6 L/min to keep the SpO₂ at 92 to 96%; call me if it is below 92% on 6 L/min. Draw a lactate now and repeat it 2 hours after the bolus ends. Hold the lisinopril. Call me for a systolic below 90, a MAP below 65, or urine output below 46 mL an hour for 2 hours.',
                     'orders': ['o23', 'o24', 'o25', 'o26', 'o27']},

    # Laboratory results: flag is H or L when outside the range shown.
    'labs': [
        {'name': 'WBC', 'range': '3.5–10.5 × 10⁹/L', 'results': [{**at(1, '1840'), 'value': '15.9', 'flag': 'H'}, {**at(2, '0600'), 'value': '16.8', 'flag': 'H'}]},
        {'name': 'Neutrophils, absolute', 'range': '2.0–7.5 × 10⁹/L', 'results': [{**at(1, '1840'), 'value': '13.1', 'flag': 'H'}, {**at(2, '0600'), 'value': '14.2', 'flag': 'H'}]},
        {'name': 'Hemoglobin', 'range': 'Male: 125–170 g/L', 'results': [{**at(1, '1840'), 'value': '142'}, {**at(2, '0600'), 'value': '136'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '1840'), 'value': '248'}, {**at(2, '0600'), 'value': '231'}]},
        {'name': 'Sodium', 'range': '136–146 mmol/L', 'results': [{**at(1, '1840'), 'value': '134', 'flag': 'L'}, {**at(2, '0600'), 'value': '135', 'flag': 'L'}]},
        {'name': 'Potassium', 'range': '3.5–5.1 mmol/L', 'results': [{**at(1, '1840'), 'value': '4.2'}, {**at(2, '0600'), 'value': '4.4'}]},
        {'name': 'Chloride', 'range': '98–107 mmol/L', 'results': [{**at(1, '1840'), 'value': '99'}, {**at(2, '0600'), 'value': '101'}]},
        {'name': 'Bicarbonate', 'range': '21–32 mmol/L', 'results': [{**at(1, '1840'), 'value': '22'}, {**at(2, '0600'), 'value': '21'}]},
        {'name': 'Urea', 'range': '2.1–8.0 mmol/L', 'results': [{**at(1, '1840'), 'value': '9.4', 'flag': 'H'}, {**at(2, '0600'), 'value': '10.8', 'flag': 'H'}]},
        {'name': 'Creatinine', 'range': 'Male: 49–93 µmol/L', 'results': [{**at(1, '1840'), 'value': '98', 'flag': 'H'}, {**at(2, '0600'), 'value': '112', 'flag': 'H'}]},
        {'name': 'Glucose, random', 'range': '4.0–11.0 mmol/L', 'results': [{**at(1, '1840'), 'value': '14.2', 'flag': 'H'}, {**at(2, '0600'), 'value': '11.9', 'flag': 'H'}]},
        {'name': 'C-reactive protein', 'range': '≤ 10 mg/L', 'results': [{**at(1, '1840'), 'value': '186', 'flag': 'H'}, {**at(2, '0600'), 'value': '212', 'flag': 'H'}]},
        {'name': 'Lactate', 'range': '0.5–2.5 mmol/L', 'results': [{**at(1, '1840'), 'value': '2.1'}, {**at(2, '0600'), 'value': '2.4'}, {**at(2, '1130'), 'value': '3.4', 'flag': 'H'}, {**at(2, '1450'), 'value': '2.2'}]},
    ],
    'imaging': [
        {**at(1, '1815'), 'title': 'Chest x-ray, PA and lateral', 'findings': 'Airspace consolidation in the right lower lobe with air bronchograms. No pleural effusion. No pneumothorax. Heart size normal.', 'impression': 'Right lower lobe pneumonia.'},
    ],
    'micro': [
        {'title': 'Blood cultures × 2', 'collected': at(1, '1800'), 'results': [
            {**at(2, '0600'), 'text': 'No growth at 12 hours.'},
            {**at(2, '1340'), 'text': 'Gram-positive cocci in pairs in 1 of 2 bottles (aerobic). Critical result called to the unit at 1345. Identification and susceptibility to follow.', 'flag': 'Critical'},
        ]},
        {'title': 'Sputum Gram stain and culture', 'collected': at(1, '1805'), 'results': [
            {**at(2, '0900'), 'text': 'Gram stain: many neutrophils; Gram-positive diplococci. Culture pending.'},
        ]},
        {'title': 'Influenza A/B and SARS-CoV-2 PCR', 'collected': at(1, '1805'), 'results': [
            {**at(2, '1300'), 'text': 'Influenza A, influenza B and SARS-CoV-2: not detected.'},
        ]},
    ],

    # Intake and output. IV volumes are worked out from 'infusions' by the app.
    'infusions': [
        {'name': 'IV maintenance (0.9% sodium chloride)', 'rates': [{**at(1, '1950'), 'rate': 75}, {**at(2, '1240'), 'rate': 100}]},
        {'name': 'IV bolus (0.9% sodium chloride)', 'rates': [{**at(2, '1125'), 'rate': 1000}, {**at(2, '1225'), 'rate': 0}]},
    ],
    'io': [
        {**at(1, '2100'), 'by': EVENING, 'kind': 'intake', 'route': 'Oral', 'amount': 150, 'note': 'Water'},
        {**at(1, '2200'), 'by': EVENING, 'kind': 'output', 'route': 'Urine', 'amount': 200, 'note': 'Dark yellow'},
        {**at(2, '0230'), 'by': NIGHT, 'kind': 'intake', 'route': 'Oral', 'amount': 150, 'note': 'Water'},
        {**at(2, '0230'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 250, 'note': 'Dark yellow'},
        {**at(2, '0545'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 200, 'note': 'Dark amber'},
        {**at(2, '0730'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 120, 'note': 'Dark amber'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 240, 'note': 'Tea and water'},
        {**at(2, '1000'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 120, 'note': 'Water'},
        {**at(2, '1045'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 80, 'note': 'Dark amber'},
        {**at(2, '1215'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 110, 'note': 'Amber'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'kind': 'intake', 'route': 'Oral', 'amount': 180, 'note': 'Lunch fluids; ate 30% of lunch'},
        {**at(2, '1330'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 140, 'note': 'Amber'},
        {**at(2, '1500'), 'by': PRIMARY, 'kind': 'intake', 'route': 'Oral', 'amount': 200, 'note': 'Water and juice'},
        {**at(2, '1530'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 160, 'note': 'Amber'},
        {**at(2, '1700'), 'by': PRIMARY, 'kind': 'intake', 'route': 'Oral', 'amount': 300, 'note': 'Supper fluids; ate 50% of supper'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 220, 'note': 'Yellow'},
    ],
    'glucose': [
        {**at(1, '2100'), 'by': EVENING, 'value': 12.4, 'note': 'Bedtime; no correction dose ordered at bedtime'},
        {**at(2, '0730'), 'by': PRIMARY, 'role': 'student', 'value': 11.8, 'note': 'Insulin lispro 4 units at 0745'},
        {**at(2, '1130'), 'by': PRIMARY, 'role': 'student', 'value': 13.6, 'note': 'Insulin lispro 6 units at 1145'},
        {**at(2, '1630'), 'by': PRIMARY, 'value': 10.6, 'note': 'Insulin lispro 4 units at 1645'},
    ],
    'weights': [
        {**at(1, '1950'), 'by': EVENING, 'kg': 92.0, 'note': 'Admission, standing scale'},
        {**at(2, '0600'), 'by': NIGHT, 'kg': 91.4},
    ],
    'lines': [
        {'name': 'Peripheral IV, 20 G, left forearm', 'inserted': at(1, '1820'), 'insertedBy': ED, 'checks': [
            {**at(2, '0000'), 'by': NIGHT, 'text': 'No redness or swelling; flushes easily; dressing dry and intact.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'},
            {**at(2, '1125'), 'by': PRIMARY, 'role': 'student', 'text': 'Patent; bolus started.'},
        ]},
    ],
    'respiratory': [
        {**at(2, '0900'), 'by': PRIMARY, 'role': 'student', 'text': 'Incentive spirometer 750 mL (goal 1500 mL).'},
        {**at(2, '1000'), 'by': PRIMARY, 'role': 'student', 'text': 'Incentive spirometer 700 mL.'},
        {**at(2, '1105'), 'by': PRIMARY, 'role': 'student', 'text': 'Oxygen increased from 2 to 4 L/min by nasal cannula; SpO₂ 89% → 93%.'},
        {**at(2, '1300'), 'by': PRIMARY, 'role': 'student', 'text': 'Incentive spirometer 900 mL.'},
        {**at(2, '1700'), 'by': PRIMARY, 'text': 'Oxygen weaned from 4 to 3 L/min by nasal cannula; SpO₂ 95%. Incentive spirometer 1000 mL.'},
    ],
    # Risk scores: items with points; the app adds them up.
    'riskScores': [
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'tool': 'Morse fall scale', 'bands': [[0, 24, 'Low risk'], [25, 44, 'Moderate risk'], [45, 125, 'High risk']], 'items': [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'None, nurse assists', 0],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Weak', 10], ['Mental status', 'Knows own limits', 0]]},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'tool': 'Braden scale', 'lowIsRisk': True, 'bands': [[6, 9, 'Very high risk'], [10, 12, 'High risk'], [13, 14, 'Moderate risk'], [15, 18, 'Mild risk'], [19, 23, 'No risk']], 'items': [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Occasionally moist (diaphoretic)', 3], ['Activity', 'Walks occasionally', 3],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'No apparent problem', 3]]},
    ],

    # Care plans (Stage 4). Suggestions offered in the forms; the student may write any problem.
    'carePlanProblems': [
        'Impaired gas exchange', 'Ineffective airway clearance', 'Acute pain', 'Hyperthermia', 'Risk for shock',
        'Deficient fluid volume', 'Activity intolerance', 'Risk for unstable blood glucose level', 'Risk for falls',
        'Imbalanced nutrition: less than body requirements', 'Anxiety', 'Deficient knowledge',
    ],
    'teachingTopics': [
        'Incentive spirometer, deep breathing and coughing', 'Signs of worsening breathing to report',
        'Hand hygiene and covering a cough', 'Blood glucose during illness (sick-day management)',
        'Influenza and pneumococcal vaccines', 'Fluids and nutrition while recovering', 'Antibiotics: why they are given',
    ],
    'carePlans': [
        {'id': 'cp-pain', **at(1, '2100'), 'by': EVENING, 'problem': 'Acute pain', 'priority': 2,
         'relatedTo': 'Inflammation of the pleura with right lower lobe pneumonia.',
         'evidence': 'Right-sided chest pain on deep breathing, 4/10; guarding when coughing.',
         'goal': 'The client rates chest pain at 3/10 or less on deep breathing within 1 hour of analgesia and can use the incentive spirometer, throughout the stay.',
         'interventions': [
             ['Assess pain (location, intensity, character) every 4 hours and 1 hour after analgesia.', 'Shows whether the plan works and detects new pain.'],
             ['Give acetaminophen as ordered before deep breathing and coughing exercises.', 'Less pain allows deeper breaths and a more effective cough.'],
             ['Teach splinting the chest with a pillow when coughing.', 'Supporting the chest wall reduces pain on coughing.'],
             ['Position with the head of the bed at 30–45°.', 'Eases breathing and reduces the effort of each breath.'],
         ]},
        {'id': 'cp-gas', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Impaired gas exchange', 'priority': 1,
         'relatedTo': 'Alveolar consolidation and exudate in the right lower lobe (pneumonia).',
         'evidence': 'SpO₂ 92% on 2 L/min, RR 24 breaths/min and slightly laboured, coarse crackles and bronchial breath sounds right lower lobe, fatigue.',
         'goal': 'By the end of the shift, the client keeps SpO₂ 92–96% on 2 L/min or less with RR 12–20 breaths/min and unlaboured breathing.',
         'interventions': [
             ['Monitor SpO₂ continuously and RR, work of breathing and breath sounds at least every 4 hours and with any change.', 'Detects worsening gas exchange early.'],
             ['Titrate oxygen by nasal cannula to keep SpO₂ 92–96%, as ordered.', 'Corrects hypoxemia while avoiding too much oxygen.'],
             ['Keep the head of the bed at 30–45° or higher.', 'Lets the diaphragm descend and improves lung expansion.'],
             ['Coach the incentive spirometer 10 times an hour while awake, and deep breathing and coughing.', 'Opens alveoli and moves secretions out of the airways.'],
             ['Cluster care and plan rest periods.', 'Reduces oxygen demand.'],
             ['Give antibiotics on time, as ordered.', 'Treats the infection that causes the consolidation.'],
         ]},
        {'id': 'cp-shock', **at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for shock', 'priority': 1,
         'relatedTo': 'Risk factors: sepsis from pneumonia (temperature 38.9° C, P 118 beats/min, BP 94/58 mm Hg at 1100, lactate 3.4 mmol/L), poor oral intake, low urine output.',
         'evidence': '',
         'goal': 'Through the shift, the client keeps MAP 65 mm Hg or higher, SBP 90 mm Hg or higher, urine output at least 46 mL/h (0.5 mL/kg/h), stays alert and oriented, and the repeat lactate falls.',
         'interventions': [
             ['Monitor vital signs every hour for 4 hours, then every 4 hours, as ordered.', 'Detects falling blood pressure or rising heart rate early.'],
             ['Measure intake and urine output; work out mL/kg/h.', 'Urine output shows kidney perfusion.'],
             ['Assess level of consciousness, skin and capillary refill with each set of vital signs.', 'New confusion or mottled skin shows poor perfusion.'],
             ['Give IV fluids as ordered and listen to the lungs before and after.', 'Restores circulating volume; crackles or worse SpO₂ can mean fluid overload.'],
             ['Follow up the repeat lactate and the blood culture.', 'A falling lactate shows better perfusion; the culture guides antibiotics.'],
             ['Notify the provider for SBP below 90 mm Hg, MAP below 65 mm Hg or urine output below 46 mL/h for 2 hours.', 'Early treatment of septic shock saves lives.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-pain', **at(2, '0600'), 'by': NIGHT, 'status': 'Partly met', 'text': 'Pain 2–3/10 after acetaminophen at 0200; the client still avoids deep breaths.', 'next': 'Continue the plan'},
        {'plan': 'cp-gas', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'SpO₂ 95% on 3 L/min (goal: 2 L/min or less), RR 20 breaths/min and unlaboured, fewer crackles in the right lower lobe; incentive spirometer 1000 mL.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '0930'), 'by': 'Respiratory therapist', 'discipline': 'Respiratory therapy', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Hypoxemia and retained secretions from right lower lobe pneumonia.', 'goal': 'SpO₂ 92–96% on the least oxygen; clears secretions.',
         'plan': 'Oxygen titration with nursing; incentive spirometer goal 1500 mL; reassess each morning and with any increase in oxygen.'},
        {**at(2, '1000'), 'by': 'Pharmacist', 'discipline': 'Pharmacy', 'communication': 'Discussed at interprofessional rounds',
         'problem': 'Creatinine up to 112 µmol/L; age 68.', 'goal': 'Safe doses while kidney function changes.',
         'plan': 'Estimated creatinine clearance about 70 mL/min: no change to ceftriaxone, azithromycin or enoxaparin. Acetaminophen maximum 3 g a day. Metformin stays on hold. Recheck if the creatinine keeps rising.'},
        {**at(2, '1500'), 'by': 'Dietitian', 'discipline': 'Dietitian', 'communication': 'Referral sent',
         'problem': 'Poor intake for 3 days, glucose 10–14 mmol/L during infection.', 'goal': 'Eats at least 50% of meals; steady carbohydrate intake.',
         'plan': 'Consistent carbohydrate diet with small meals and a protein snack at 1500 and 2000; nursing to record the percentage of each meal eaten.'},
        {**at(2, '1530'), 'by': 'Physiotherapist', 'discipline': 'Physiotherapy', 'communication': 'Referral sent',
         'problem': 'Weakness and fatigue; up with assistance; fall risk.', 'goal': 'Sits in the chair for meals and walks to the bathroom with one assist by Day 3.',
         'plan': 'Sitting in the chair for meals from today; hallway walking with assistance once vital signs are stable; review daily.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Diabetes nurse educator', 'communication': 'Referral sent',
         'problem': 'Type 2 diabetes for 9 years with HbA1c 8.1% and no diabetes teaching since diagnosis; glucose 10.6–13.6 mmol/L during infection; the client says, “I don’t really know what to do with my diabetes when I’m sick.”',
         'goal': 'Before discharge, the client and spouse describe sick-day management and home glucose monitoring.',
         'plan': 'Referral to the diabetes nurse educator for teaching with the client and spouse; nursing reinforces glucose checks before meals in hospital.'},
    ],
    'teaching': [
        {**at(2, '1520'), 'by': PRIMARY, 'role': 'student', 'topic': 'Incentive spirometer, deep breathing and coughing',
         'learners': ['Client', 'Spouse or partner'], 'readiness': ['Alert and able to focus', 'Wants to learn', 'Tired'],
         'barriers': 'Coughing makes the chest hurt; acetaminophen given at 1430; taught splinting with a pillow.',
         'methods': ['Explanation', 'Demonstration', 'Return demonstration', 'Teach-back'],
         'content': 'Why the spirometer helps open the lungs after pneumonia; sit upright, breathe out, seal the lips, breathe in slowly and hold 3–5 seconds; 10 times an hour while awake; then cough with a pillow against the chest.',
         'response': ['Return demonstration correct', 'Teach-back correct'],
         'evaluation': 'The client reached 1000 mL and explained, “It keeps my lungs open so the infection clears.” The spouse will remind the client each hour.',
         'followUp': 'Reinforce each hour; check volumes at the next assessment.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 4B-12: R. T., MRN 0048 2916.',
         'situation': '68-year-old, Day 2 of right lower lobe pneumonia, treated for sepsis this morning; better now but still needs close watching.',
         'background': 'Type 2 diabetes, hypertension. At 1100: T 38.9° C, P 118 beats/min, BP 94/58 mm Hg, SpO₂ 89% on 2 L/min. Bolus 1000 mL 0.9% sodium chloride given; lactate 3.4 → 2.2 mmol/L; lisinopril on hold; maintenance fluid 100 mL/h. Blood culture: Gram-positive cocci in pairs in 1 of 2 bottles, identification pending. Ceftriaxone given at 1835. Taught the incentive spirometer at 1520; diabetes nurse educator referral sent.',
         'assessment': 'At 1830: T 37.8° C, P 94 beats/min, RR 20 breaths/min, BP 120/72 mm Hg, SpO₂ 95% on 3 L/min. Fewer crackles in the right lower lobe; alert and oriented; urine 220 mL at 1800. Improving, but at risk of septic shock and of fluid overload with the IV fluids.',
         'recommendation': 'Azithromycin 500 mg IV due at 1900.\nVital signs every 4 hours: next at 2030.\nGlucose at bedtime; insulin glargine 18 units and atorvastatin at 2100.\nFollow up the blood culture identification and susceptibility.\nIncentive spirometer every hour while awake.\nCall the provider for SBP below 90 mm Hg, MAP below 65 mm Hg, urine output below 46 mL/h for 2 hours, or SpO₂ below 92% on 6 L/min; watch for new confusion, and for crackles or worse SpO₂ with the IV fluids.',
         'synthesis': True},
    ],

    # Clinical judgment checkpoints (Stage 5): NCLEX-style questions answered in the practice site's player,
    # beside the chart. step = clinical judgment step 0–5. Option order is fixed here (varied, no pattern).
    'checkpointMode': 'practice',  # or 'exam': no feedback until the end
    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Start of shift',
         'intro': 'You have the shift report and your first assessment. Use the chart and the bedside findings to answer.',
         'questions': [{'step': 0, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The nurse reviews the chart and assesses the client at 0800. Which findings require follow-up? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Oriented to person, place and time', 'correct': False},
                 {'text': 'Tympanic temperature 38.4° C', 'correct': True},
                 {'text': 'Respiratory rate 24 breaths/min, slightly laboured', 'correct': True},
                 {'text': 'Platelet count 231 × 10⁹/L', 'correct': False},
                 {'text': 'Urine 120 mL, dark amber, at 0730', 'correct': True},
                 {'text': 'SpO₂ 92% on 2 L/min by nasal cannula', 'correct': True},
                 {'text': 'Capillary refill under 3 seconds', 'correct': False},
                 {'text': 'Creatinine 112 µmol/L (98 µmol/L on admission)', 'correct': True},
                 {'text': 'Potassium 4.4 mmol/L', 'correct': False},
                 {'text': 'Heart rate 106 beats/min', 'correct': True},
             ],
             'explanation': '<b>Findings that require follow-up:</b> the temperature (38.4° C), heart rate (106 beats/min) and respiratory rate (24 breaths/min, slightly laboured) are all above normal and higher than overnight. An SpO₂ of 92% on 2 L/min is at the bottom of the ordered range (92–96%), so there is no reserve if the client gets worse. The small amount of dark amber urine and the creatinine rising from 98 to 112 µmol/L point to dehydration and reduced kidney perfusion, which matter in a client with an infection and poor intake.<br><br><b>Findings that are expected or normal:</b> the client is oriented, capillary refill is under 3 seconds, and the platelet count and potassium are within the reference ranges. They are useful baselines for later comparison.<br><br>Together, these findings are the early pattern of a systemic response to the infection: the nurse watches the blood pressure, urine output and mental status closely.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client’s condition has changed. Analyze the findings before you call the provider.',
         'questions': [
             {'step': 2, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client is most likely developing [[drop0]], as shown by [[drop1]] and [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'fluid volume overload', 'correct': False},
                         {'text': 'pulmonary embolism', 'correct': False},
                         {'text': 'sepsis', 'correct': True},
                         {'text': 'hypoglycemia', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'chest pain 4/10 on deep breathing', 'correct': False},
                         {'text': 'BP 94/58 mm Hg with P 118 beats/min', 'correct': True},
                         {'text': 'crackles in the right lower lobe', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'no peripheral edema', 'correct': False},
                         {'text': 'a glucose of 11.8 mmol/L at 0730', 'correct': False},
                         {'text': 'a temperature of 38.9° C with falling urine output', 'correct': True}]},
                 ]},
                 'explanation': 'In a client with pneumonia, a new low blood pressure (94/58 mm Hg, MAP 70) with a rising heart rate (118 beats/min), a rising temperature (38.9° C), a faster respiratory rate and falling urine output (80 mL of dark amber urine at 1045) point to <b>sepsis</b>: the infection is causing a systemic response with poor perfusion.<br><br><b>Fluid volume overload</b> is unlikely: the blood pressure is low, the crackles are unchanged and only in the right lower lobe, and there is no edema. <b>Pulmonary embolism</b> can cause tachycardia and low SpO₂, but the client is on enoxaparin, and the fever, the known consolidation and the falling urine output are better explained by the infection. <b>Hypoglycemia</b> does not fit: the glucose has been high (11.8 mmol/L).<br><br>The chest pain on deep breathing and the crackles are part of the pneumonia and were present this morning; they do not show the new change.',
             }},
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'Which action should the nurse take first?',
                 'options': [
                     {'text': 'Call the provider to report the change in the client.', 'correct': False},
                     {'text': 'Encourage the client to drink 500 mL of fluid.', 'correct': False},
                     {'text': 'Increase the oxygen by nasal cannula to keep the SpO₂ at 92% or higher, as ordered.', 'correct': True},
                     {'text': 'Obtain a second set of blood cultures.', 'correct': False},
                 ],
                 'explanation': 'The SpO₂ is 89% on 2 L/min with accessory muscle use. Breathing comes first, and an existing order allows oxygen up to 4 L/min to keep the SpO₂ at 92–96%, so the nurse increases the oxygen right away (and raises the head of the bed). The nurse then calls the provider with an SBAR report: the new low blood pressure needs the provider’s orders, but calling does not correct the hypoxemia in the meantime.<br><br>Pushing 500 mL of oral fluid on a client who is short of breath is not safe or effective treatment for low blood pressure. Blood cultures were drawn before the first antibiotic dose; more are not ordered and would not come before oxygenation.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'After the call to the provider',
         'intro': 'The fluid bolus is running. Plan the next hour of care.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Listen to the lungs during the bolus and when it ends', 'correctIndex': 0},
                 {'text': 'Lay the client flat in bed to raise the blood pressure', 'correctIndex': 1},
                 {'text': 'Measure the urine output every hour', 'correctIndex': 0},
                 {'text': 'Give the lisinopril as soon as the systolic pressure is above 100 mm Hg', 'correctIndex': 1},
                 {'text': 'Check the blood pressure, pulse and SpO₂ during the bolus and when it ends', 'correctIndex': 0},
                 {'text': 'Restrict oral fluids while the bolus runs', 'correctIndex': 1},
                 {'text': 'Assess for new confusion or restlessness', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> the nurse watches for the response to the fluid bolus and for fluid overload. Blood pressure, pulse and SpO₂ during and after the bolus show whether perfusion improves; listening to the lungs detects new crackles (fluid overload), a risk in a 68-year-old receiving 1000 mL in an hour. Hourly urine output shows kidney perfusion (the provider asked to be called for less than 46 mL/h for 2 hours). New confusion or restlessness is an early sign of poor brain perfusion or worse hypoxemia.<br><br><b>Not indicated:</b> lying flat makes breathing harder for a client with pneumonia and low SpO₂; the head of the bed stays raised. Lisinopril is on hold until the provider reassesses the client, whatever the blood pressure. Oral fluids are not restricted: the client is dehydrated, and the provider has not ordered a restriction.',
         }},
             {'step': 4, 'question': {
                 'type': 'select_all', 'preamble': '',
                 'stem': 'The nurse works with an unregulated care provider (UCP) for the rest of the shift. Which tasks are appropriate to assign to the UCP? <b>Select all that apply.</b>',
                 'options': [
                     {'text': 'Measure the urine output every hour and tell the nurse the amount', 'correct': True},
                     {'text': 'Listen to the lungs during the fluid bolus', 'correct': False},
                     {'text': 'Help the client change position and sit up for meals', 'correct': True},
                     {'text': 'Decide whether the client is becoming confused', 'correct': False},
                     {'text': 'Record the client’s oral fluid intake', 'correct': True},
                     {'text': 'Increase the oxygen if the SpO₂ falls below 92%', 'correct': False},
                 ],
                 'explanation': 'The nurse can assign a UCP tasks that are routine, have a predictable outcome and need no nursing judgment, with clear instructions on what to report and when. Assessment, evaluation, teaching, medication decisions and the care of an unstable client stay with the nurse, who remains accountable for the client.<br><br>Here, measuring and reporting the urine output, repositioning and recording oral intake can be assigned. Listening to the lungs during a bolus (for fluid overload), judging a change in mental status and adjusting oxygen are assessments and decisions that stay with the nurse; the UCP reports what the UCP sees, such as new restlessness or a low reading on the monitor.',
             }},
         ]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with earlier today, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings earlier today. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding at the end of the shift', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'BP 120/72 mm Hg (94/58 mm Hg at 1100)', 'correctIndex': 0},
                 {'text': 'Cough with thick, rust-coloured sputum', 'correctIndex': 1},
                 {'text': 'SpO₂ 95% on 3 L/min (89% on 2 L/min at 1100)', 'correctIndex': 0},
                 {'text': 'Lactate 2.2 mmol/L (3.4 mmol/L at 1130)', 'correctIndex': 0},
                 {'text': 'Alert and oriented to person, place and time', 'correctIndex': 1},
                 {'text': 'Urine 220 mL, yellow, at 1800 (80 mL, dark amber, at 1045)', 'correctIndex': 0},
                 {'text': 'Tympanic temperature 37.8° C (38.9° C at 1100)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> the blood pressure, the falling lactate and the larger amount of lighter urine show that perfusion has improved with the fluids. The SpO₂ is higher on less oxygen than at its lowest (4 L/min after 1100, now 3 L/min), and the fever is settling with antibiotics and acetaminophen.<br><br><b>No change:</b> the productive cough with rust-coloured sputum is expected to last for days with pneumococcal pneumonia; it has not changed during the shift. The client has stayed alert and oriented all day, which is reassuring: there was no confusion to improve.<br><br>None of the findings has worsened. The client is improving but is still on oxygen and IV antibiotics, with a positive blood culture pending identification, so the evening nurse keeps watching closely.',
         }}]},
    ],
}

# The student's charting tasks: (section, chart time[, risk tool]) → time point. These entries are the
# answer key; the EHR hides them from the student's chart.
TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0730'): 'tp1',
    ('vitals', '1100'): 'tp2', ('assessments', '1100'): 'tp2', ('io', '1045'): 'tp2', ('nursingNotes', '1105'): 'tp2',
    ('glucose', '1130'): 'tp3', ('nursingNotes', '1110'): 'tp2',
    ('mar', 'm-lisinopril', '0900'): 'tp1', ('mar', 'm-enox', '0910'): 'tp1', ('mar', 'm-apap', '0815'): 'tp1', ('mar', 'm-lispro', '1145'): 'tp3',
    ('vitals', '1400'): 'tp4', ('assessments', '1400'): 'tp4', ('nursingNotes', '1400'): 'tp4',
    ('carePlans', '0845'): 'tp1', ('carePlans', '1400'): 'tp4',
    ('io', '1800'): 'tp5', ('mar', 'm-ceftriaxone', '1835'): 'tp5',
    ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1520'): 'tp5', ('handoffs', '1845'): 'tp5',
}
found = set()
for section in ('vitals', 'assessments', 'nursingNotes', 'riskScores', 'io', 'glucose', 'carePlans', 'carePlanEvaluations', 'interprofessional', 'teaching', 'handoffs'):
    for e in scenario[section]:
        k = (section, e['time'], e['tool']) if section == 'riskScores' else (section, e['time'])
        if e.get('day') == 2 and k in TASKS:
            assert e.get('role') == 'student', k
            e['task'] = TASKS[k]
            found.add(k)
OPTIONAL = {('mar', 'm-apap', '0815')}  # judgment calls: hidden key, not listed as a task
for row in scenario['mar']:
    for a in row['admin']:
        k = ('mar', row['id'], a['time'])
        if a.get('day') == 2 and k in TASKS:
            assert a.get('role') == 'student', k
            a['task'] = TASKS[k]
            if k in OPTIONAL:
                a['optional'] = True
            found.add(k)
for line in scenario['lines']:
    for c in line['checks']:
        k = ('lines', c['time'])
        if c.get('day') == 2 and k in TASKS:
            c['task'] = TASKS[k]
            found.add(k)
assert found == set(TASKS), set(TASKS) - found

# Stage 6 scoring details for the answer key (scoring.js). Assessment and IV-site findings are the chips of
# the student's forms; "A|B" accepts either. "avoid" = findings that contradict the bedside (a point off if marked).
PAIN = 'Pain on deep breathing|Chest pain'
SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'],
                   'Respiratory': ['Laboured', 'Crackles', 'Bronchial breath sounds', 'Productive cough', 'Oxygen in use'],
                   'Cardiovascular': ['Tachycardic', 'Capillary refill under 3 seconds', 'No edema'],
                   'Gastrointestinal': ['Bowel sounds present', 'Poor appetite'],
                   'Genitourinary': ['Voiding', 'Urine dark amber'],
                   'Integumentary': ['Warm', 'Flushed', 'Mucous membranes dry', 'IV site without redness or swelling'],
                   'Pain': [PAIN]},
        'avoid': {'Neurological': ['Confused', 'Drowsy'], 'Respiratory': ['Unlaboured', 'Wheezes', 'Dry cough'],
                  'Cardiovascular': ['Capillary refill 3 seconds or more', 'Edema'], 'Genitourinary': ['Urine pale yellow'],
                  'Integumentary': ['Cool', 'Pale', 'Mucous membranes moist'], 'Pain': ['No pain']}},
    ('assessments', '1100'): {
        'expect': {'Respiratory': ['Laboured', 'Accessory muscle use', 'Crackles', 'Short of breath', 'Oxygen in use'],
                   'Cardiovascular': ['Tachycardic'], 'Neurological': ['Alert', 'Oriented to person, place and time'],
                   'Integumentary': ['Hot', 'Diaphoretic'], 'Pain': [PAIN]},
        'avoid': {'Neurological': ['Confused', 'Drowsy'], 'Respiratory': ['Unlaboured'], 'Integumentary': ['Cool', 'Dry'], 'Pain': ['No pain']}},
    ('assessments', '1400'): {
        'expect': {'Respiratory': ['Crackles', 'Oxygen in use'], 'Cardiovascular': ['Tachycardic'],
                   'Neurological': ['Alert', 'Oriented to person, place and time'], 'Pain': [PAIN]},
        'avoid': {'Neurological': ['Confused', 'Drowsy'], 'Respiratory': ['Accessory muscle use', 'Breath sounds clear'], 'Pain': ['No pain']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    # Lisinopril at 0900: BP 118/70 mm Hg is above the hold parameter, so giving it follows the order; holding it
    # because of rising creatinine and poor intake, and telling the provider, is also defensible (author's note).
    ('mar', 'm-lisinopril', '0900'): {'acceptStatus': ['Given', 'Held']},
    ('carePlans', '0845'): {'accept': ['Impaired gas exchange', 'Ineffective airway clearance', 'Ineffective breathing pattern'], 'priority': [1]},
    ('carePlans', '1400'): {'accept': ['Risk for shock', 'Deficient fluid volume', 'Risk for deficient fluid volume', 'Ineffective peripheral tissue perfusion'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Diabetes nurse educator']},
    ('teaching', '1520'): {'accept': ['Incentive spirometer, deep breathing and coughing'], 'acceptRegex': 'spiromet|deep breath',
                           'learners': ['Client', 'Spouse or partner'], 'methods': ['Return demonstration', 'Teach-back']},
}
done = set()
for section in ('assessments', 'carePlans', 'interprofessional', 'teaching'):
    for e in scenario[section]:
        k = (section, e['time'])
        if e.get('task') and k in SCORING:
            e['scoring'] = SCORING[k]; done.add(k)
for row in scenario['mar']:
    for a in row['admin']:
        k = ('mar', row['id'], a['time'])
        if a.get('task') and k in SCORING:
            a['scoring'] = SCORING[k]; done.add(k)
for line in scenario['lines']:
    for c in line['checks']:
        k = ('lines', c['time'])
        if c.get('task') and k in SCORING:
            c['scoring'] = SCORING[k]; done.add(k)
assert done == set(SCORING), set(SCORING) - done

# Pathophysiology questions (shared with the other scenarios): drafts/ehr_patho.py.
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ehr_patho import PATHO
_cps = {c['id']: c for c in scenario['checkpoints']}
for _cj, _q in PATHO.get(scenario['id'], []):
    _cps[_cj]['questions'].append(_q)

from terminology import professional
scenario = professional(scenario)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(scenario, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('Wrote', OUT)
