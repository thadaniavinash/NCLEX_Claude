"""Simulated EHR scenario: acute DIC after placental abruption (blood disorders, DIC scenario 2 of 4: obstetric).

The client had an emergency cesarean birth at 34 weeks for a placental abruption the night before. On the postpartum
unit the next morning the fibrinogen is already low; at 1015 the uterus relaxes and the client bleeds heavily with
blood that does not clot, oozing from the incision and IV site, and signs of hypovolemia. The student massages the
fundus, measures the blood loss, makes the SBAR call, records the first red cell unit of the massive hemorrhage
protocol, and evaluates the response.

Facts checked against:
- Merck Manual Professional Edition, "Abruptio Placentae" (2025): painful vaginal bleeding, a tender, rigid uterus,
  fetal compromise; risk factors include hypertension, smoking, cocaine, trauma and a previous abruption;
  complications include DIC (low fibrinogen), hemorrhagic shock and a Couvelaire uterus.
- Merck Manual Professional Edition, "Postpartum Hemorrhage" (2025): blood loss over 1000 mL, or blood loss with
  signs of hypovolemia; uterine atony is the most common cause; coagulopathy (abruption, DIC) is a cause;
  treatment: bimanual uterine massage, oxytocin, other uterotonics (methylergonovine is contraindicated in
  hypertension; carboprost in asthma; misoprostol), blood products; massive transfusion protocol.
- Merck Manual Professional Edition, "Disseminated Intravascular Coagulation" (2025): obstetric causes (abruption,
  amniotic fluid embolism, retained dead fetus); low fibrinogen, low platelets, prolonged PT/aPTT, high D-dimer;
  cryoprecipitate for a low fibrinogen, platelets and plasma for bleeding.
- SOGC Clinical Practice Guideline No. 431, "Postpartum Hemorrhage and Hemorrhagic Shock" (2022): quantitative blood
  loss (weighing), shock index (heart rate / systolic pressure) above 0.9 as an early warning, a fibrinogen below
  2 g/L predicts severe hemorrhage (it is normally 4–6 g/L at term), tranexamic acid within 3 hours of birth.
  Tranexamic acid is therefore NOT ordered here: the bleeding starts about 12 hours after birth.
- Canadian Blood Services, Clinical Guide to Transfusion: two-person bedside check, vital signs before and 15
  minutes after the start, blood warmer for rapid transfusion.
Values in SI units with the MCC reference ranges used in js/lab-ranges.js (fibrinogen 2.0–4.0 g/L, not on the MCC
page; the explanations note that it is normally higher at term). Written for teaching; flagged for clinician review.
Run: python3 drafts/build_ehr_dic_abruption.py
"""
from ehr_common import *

OB = 'Obstetrics service'
LD = 'Labour and birth nurse'
PACU = 'Recovery room nurse'

scenario = {
    'id': 'dic-placental-abruption',
    'version': 3,
    'title': 'DIC after placental abruption',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: disseminated intravascular coagulation',
    'draft': True,
    'authorReview': 'New scenario (blood disorders, DIC 2 of 4: obstetric). Please review: the laboratory trend (fibrinogen 3.1 before surgery → 1.9 → 1.2 → 2.4 g/L; platelets 196 → 112 → 74 → 96), the quantitative blood loss (1400 mL at the cesarean, 650 mL from 1015 to 1030), the telephone orders at 1035 (massive hemorrhage protocol: red cells 2 units, cryoprecipitate 10 units, frozen plasma 4 units, platelets 1 dose; oxytocin increased; misoprostol 800 mcg sublingual; ketorolac discontinued; enoxaparin on hold), that tranexamic acid is not ordered (more than 3 hours after birth), the labetalol 0800 dose with a hold parameter, the transfusion record for red cell unit 1 in the answer key (start 1050, vital signs at 1048 and 1105), the care plans, the social work referral, the teaching, and the four checkpoints. RN-focus revision (Dec 2026): the methylergonovine row was replaced by reporting a uterus that does not stay firm (the rationale notes the nurse would question methylergonovine in hypertension). Accuracy review (25 Dec 2026): ketorolac starts at 0600 (it was charted before the order was written); urine volumes match the hourly output; the 2200 note no longer mentions the newborn before the birth.',
    'summary': 'The morning after an emergency cesarean for a placental abruption, a 31-year-old client bleeds heavily from a relaxed uterus with blood that does not clot.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for the client in room 3C-12 on the postpartum unit with the client’s primary nurse, from 0700 to 1900 on the day after the birth.',
        'Last night the client had an emergency cesarean birth at 34 weeks because of a placental abruption. The newborn is in the neonatal intensive care unit (NICU). Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the client at the bedside and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the client’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bedside for your first assessment. The 0600 results are back.'},
        {'id': 'tp2', **at(2, '1030'), 'title': 'A change in the client',
         'brief': 'The client’s call light came on at 1015 and you went to the bedside with the primary nurse. The results of the 1000 blood work are back. It is now 1030.'},
        {'id': 'tp3', **at(2, '1130'), 'title': 'Massive hemorrhage protocol', 'requires': ['sbar'],
         'brief': 'The provider was called at 1030 and gave telephone orders at 1035. You started the first unit of red cells with the primary nurse at 1050; it is now 1130.'},
        {'id': 'tp4', **at(2, '1400'), 'title': 'Reassessment',
         'brief': 'All the blood products have been given. The repeat blood work from 1300 is back. You reassess the client.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'R. T.', 'age': 31, 'sex': 'Female', 'mrn': '0061 4472', 'codeStatus': 'Full code',
        'allergies': [], 'isolation': 'None', 'diet': 'Clear fluids',
        'heightCm': 168, 'weightKg': 78, 'room': '3C-12', 'admitted': at(1, '2140'),
        'diagnosis': 'Placental abruption; emergency cesarean birth at 34 weeks (Day 1 2230); gestational hypertension', 'attending': OB,
    },
    'bannerChanges': [{**at(2, '1035'), 'field': 'diet', 'value': 'NPO (operating room on standby)'},
                      {**at(2, '1500'), 'field': 'diet', 'value': 'Clear fluids'}],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The client is lying in bed with the head raised and says, “The incision is sore, but I just want to see my baby.” Incision pain 5/10.',
            'Monitor: P 102 beats/min, regular; BP 134/84 mm Hg; SpO₂ 97% on room air. Oral temperature 37.4° C. Respirations 18 breaths/min; breath sounds clear.',
            'Alert and oriented. Skin warm, dry, pink. Capillary refill under 3 seconds. No edema.',
            'Fundus firm, 1 cm below the umbilicus, midline. Lochia moderate, dark red, with a few small clots; one pad since 0600. Perineum intact.',
            'Low transverse incision: the dressing is dry and intact. Bowel sounds present. Tolerating sips of clear fluids.',
            'Urinary catheter draining clear yellow urine, 40 mL/h. A 4 cm bruise at the left antecubital site where the 0600 blood was drawn; no other bruising or bleeding.',
            'The 18 G IV in the right hand has no redness, swelling or pain; it flushes easily; the dressing is dry and intact. Oxytocin infusion at 125 mL/h.',
            'The client has not fallen, has not been out of bed yet, needs help to turn because of incision pain, and knows to call for help. Pneumatic compression devices on both legs.',
        ]},
        {**at(2, '1030'), 'text': [
            'At 1015 the client said, “I felt a big gush and I feel dizzy.” The pad and the bed pad are soaked with dark red, thin blood that is not clotting.',
            'Fundus boggy, 2 cm above the umbilicus. With massage it firms, then relaxes again; 200 mL of liquid blood without clots is expressed.',
            'Monitor: P 128 beats/min, BP 92/54 mm Hg, SpO₂ 95% on room air. Oral temperature 37.2° C. Respirations 24 breaths/min.',
            'Anxious and restless; oriented. Skin pale, cool and clammy. Capillary refill 4 seconds; radial pulses weak.',
            'The incision dressing is saturated with oozing blood. Blood is oozing around the IV in the right hand. Petechiae on both forearms under the blood pressure cuff.',
            'Urine 20 mL in the last hour, clear. Weighed blood loss from 1015 to 1030: 650 mL.',
        ]},
        {**at(2, '1130'), 'text': [
            'The obstetrician arrived at 1040, did a bimanual examination and massaged the uterus; misoprostol was given at 1045 and the oxytocin increased. A second IV (16 G, left forearm) was started at 1040.',
            'You and the primary nurse checked red cell unit 1 at the bedside at 1048: consent signed, order checked, identity matches the wristband, unit number and group match, not expired, blood set with a filter and 0.9% sodium chloride, through the blood warmer. You started it at 1050 through the 16 G IV.',
            'Before the red cells (1048): T 37.1° C, P 126 beats/min, RR 24 breaths/min, BP 94/56 mm Hg, SpO₂ 96% on 2 L/min.',
            'At 15 minutes (1105): T 37.1° C, P 118 beats/min, RR 22 breaths/min, BP 100/60 mm Hg, SpO₂ 97% on 2 L/min. No chills, hives, back pain or shortness of breath.',
            'Fundus firm at the umbilicus. Lochia moderate; small clots are forming again. Weighed blood loss from 1030 to 1130: 250 mL. Red cell unit 2 and the cryoprecipitate are running; the plasma and platelets follow.',
        ]},
        {**at(2, '1400'), 'text': [
            'The client says, “I feel less dizzy now.” Incision pain 4/10.',
            'Monitor: P 100 beats/min, BP 114/72 mm Hg, SpO₂ 98% on room air. Oral temperature 37.3° C. Respirations 18 breaths/min; breath sounds clear.',
            'Alert and oriented, calmer. Skin pale but warm and dry. Capillary refill under 3 seconds; radial pulses palpable.',
            'Fundus firm, 1 cm below the umbilicus, midline. Lochia moderate with small clots. Weighed blood loss from 1130 to 1400: 80 mL.',
            'The reinforced incision dressing has not bled through since 1200. The right hand IV site no longer oozes. Petechiae on the forearms unchanged.',
            'Urine 35 mL at 1300 and 45 mL at 1400, clear yellow.',
            'Acetaminophen 1 g PO is due at 1400.',
        ]},
        {**at(2, '1700'), 'text': [
            'The client’s partner has returned from the NICU with photographs of the newborn. The client asks, “When can I go home, and what should I watch for?” Both are ready to talk.',
        ]},
        {**at(2, '1830'), 'text': [
            'The client is resting and pumping breast milk for the newborn with help from the partner.',
            'Monitor: P 94 beats/min, BP 120/76 mm Hg, SpO₂ 98% on room air. Oral temperature 37.2° C. Respirations 16 breaths/min.',
            'Fundus firm, 1 cm below the umbilicus. Lochia light to moderate, no large clots; one pad since 1400. Incision dressing dry. Urine 55–60 mL/h. No new bruising or petechiae.',
            'Urine in the catheter bag at 1800: 230 mL since 1400.',
        ]},
    ],

    'providerNotes': [
        {'id': 'adm', **at(1, '2150'), 'type': 'Obstetric admission note', 'author': OB, 'sections': [
            ['Reason for admission', 'Sudden constant abdominal pain and dark red vaginal bleeding at 34 weeks 2 days.'],
            ['Obstetric history', 'Second pregnancy; one vaginal birth at term 3 years ago. Gestational hypertension from 30 weeks, on labetalol 200 mg twice daily. Blood group O Rh positive; antibody screen negative.'],
            ['Social', 'Smokes 5–10 cigarettes a day (cut down in pregnancy). No alcohol or drug use. Lives with a partner and a 3-year-old child.'],
            ['Examination', 'BP 152/96 mm Hg, P 112 beats/min. Uterus rigid and tender between contractions. Moderate dark red vaginal bleeding. Fetal heart rate with repeated late decelerations, then a prolonged deceleration to 80 beats/min.'],
            ['Assessment and plan', 'Placental abruption with fetal compromise. Emergency cesarean birth under general anesthesia. Group and crossmatch 4 units; CBC, INR, aPTT and fibrinogen.'],
        ]},
        {'id': 'op', **at(1, '2330'), 'type': 'Operative note', 'author': OB, 'sections': [
            ['Procedure', 'Emergency low transverse cesarean birth at 2230 under general anesthesia.'],
            ['Findings', 'Retroplacental clot of about 600 mL; 40% of the placenta separated. Couvelaire uterus (blood in the uterine wall), which firmed with oxytocin and massage. Live newborn, Apgar 4 and 8, to the NICU.'],
            ['Blood loss', 'Quantitative blood loss 1400 mL. Red cells 2 units given in the operating room.'],
            ['Plan', 'Oxytocin infusion for 12 hours. CBC, INR, aPTT, fibrinogen and D-dimer at 0600. Watch closely for bleeding: abruption is a cause of DIC.'],
        ]},
        {'id': 'prog1', **at(2, '0730'), 'type': 'Progress note', 'author': OB, 'sections': [
            ['Subjective', 'Incision pain 5/10; wants to see the newborn (on CPAP in the NICU, stable).'],
            ['Objective', 'BP 130–138/80–86 mm Hg, P 100–104 beats/min. Fundus firm; lochia moderate. Hb 94 g/L after 2 units, platelets 112 × 10⁹/L (196 before surgery), fibrinogen 1.9 g/L (3.1 before surgery), INR 1.3, D-dimer 8600 µg/L.'],
            ['Assessment', 'Day 1 after cesarean birth for abruption. Falling platelets and fibrinogen with a high D-dimer: consumption, at risk of DIC and of postpartum hemorrhage.'],
            ['Plan', 'Hold enoxaparin. Repeat CBC, INR, aPTT and fibrinogen at 1000. Blood bank: keep 2 crossmatched units available. Nursing to notify for heavy lochia, a boggy fundus, SBP below 100 mm Hg, P above 110 beats/min, or oozing.'],
        ]},
        {'id': 'event', **at(2, '1100'), 'type': 'Event note', 'author': OB, 'sections': [
            ['Called by nursing at 1030', 'Heavy bleeding of blood that does not clot since 1015 (650 mL weighed), boggy uterus, oozing incision and IV site, petechiae, P 128 beats/min, BP 92/54 mm Hg (shock index 1.4).'],
            ['Results at 1000', 'Hb 81 g/L, platelets 74 × 10⁹/L, fibrinogen 1.2 g/L, INR 1.6, aPTT 41 s, D-dimer 18 400 µg/L.'],
            ['Examination', 'Bimanual examination: no retained tissue; uterus atonic, firmed with massage, misoprostol and oxytocin.'],
            ['Assessment', 'Postpartum hemorrhage from uterine atony with DIC after placental abruption.'],
            ['Plan', 'Massive hemorrhage protocol activated. Red cells, cryoprecipitate (fibrinogen target above 2 g/L), plasma and platelets. Ketorolac stopped. Operating room and anesthesia on standby if the bleeding continues. Tranexamic acid not given: more than 3 hours after birth.'],
        ]},
        {'id': 'prog2', **at(2, '1600'), 'type': 'Progress note', 'author': OB, 'sections': [
            ['Course', 'Bleeding controlled since 1130. After the products: Hb 88 g/L, platelets 96 × 10⁹/L, fibrinogen 2.4 g/L, INR 1.3 at 1300.'],
            ['Plan', 'Clear fluids. Operating room standby cancelled. Oxytocin at 125 mL/h until 2200. CBC, INR and fibrinogen at 1800 and 0600. Enoxaparin stays on hold until the counts are normal; pneumatic compression devices.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '2200'), 'by': LD, 'text': 'Taken to the operating room at 2200 for an emergency cesarean birth. The partner is waiting near the operating room.'},
        {**at(2, '0130'), 'by': PACU, 'text': 'Transferred to the postpartum unit at 0130. Fundus firm at the umbilicus, lochia moderate. BP 138/86 mm Hg, P 104 beats/min. Oxytocin at 125 mL/h.'},
        {**at(2, '0700'), 'by': NIGHT, 'title': 'Shift report', 'text': 'Situation: 31-year-old in 3C-12, day 1 after an emergency cesarean birth at 34 weeks for a placental abruption. Background: 1400 mL blood loss at surgery; 2 units of red cells in the operating room. Gestational hypertension on labetalol. Smoker. The newborn is in the NICU on CPAP, stable. Assessment: fundus firm, lochia moderate with small clots; BP around 134/84 mm Hg; P 100–104 beats/min; urine 40 mL/h by catheter. The 0600 fibrinogen is 1.9 g/L and the platelets 112. Recommendation: repeat blood work at 1000; watch the fundus, lochia and oozing closely; enoxaparin on hold; acetaminophen and labetalol due at 0800.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'The client reports incision pain 5/10 and asks about the newborn. P 102 beats/min, BP 134/84 mm Hg, T 37.4° C. Fundus firm, 1 cm below the umbilicus, midline; lochia moderate with small clots. Incision dressing dry and intact. A 4 cm bruise at the left antecubital venipuncture site. Urine 40 mL/h by catheter. Bleeding precautions explained.'},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'text': 'At 1015 the client reported a gush of blood and dizziness. Fundus boggy, 2 cm above the umbilicus; massaged, firms then relaxes; 200 mL of liquid blood without clots expressed. Weighed loss 650 mL since 1015. Incision dressing saturated; oozing at the IV site; petechiae on the forearms. P 128 beats/min, BP 92/54 mm Hg, RR 24 breaths/min. Pale, cool, clammy; anxious. Help called; fundal massage continued by the primary nurse; head of bed lowered; oxygen applied at 2 L/min.'},
        {**at(2, '1030'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: heavy bleeding since 1015, 650 mL weighed, with blood that does not clot and a uterus that relaxes after massage; P 128 beats/min and BP 92/54 mm Hg. Background: cesarean birth at 2230 last night for a placental abruption with 1400 mL blood loss; fibrinogen 1.2 g/L, platelets 74 × 10⁹/L, INR 1.6 and D-dimer 18 400 µg/L at 1000. Assessment: oozing from the incision and IV site, petechiae, pale and clammy, urine 20 mL in the last hour. I am concerned about postpartum hemorrhage with DIC and hypovolemic shock. Recommendation: asked the provider to come now and to activate the massive hemorrhage protocol; asked about uterotonics and blood products. Telephone orders received at 1035, read back and verified.'},
        {**at(2, '1045'), 'by': PRIMARY, 'text': 'Massive hemorrhage protocol activated at 1036. Blood bank sending red cells, cryoprecipitate, plasma and platelets. Misoprostol 800 mcg given under the tongue at 1045. Oxytocin increased to 250 mL/h. Anesthesia and the operating room aware.'},
        {**at(2, '1130'), 'by': PRIMARY, 'role': 'student', 'text': 'Red cell unit 1 started at 1050 with the blood warmer and completed at 1110 without a reaction; unit 2 running. Fundus firm at the umbilicus; lochia moderate; small clots forming again. Weighed loss 250 mL since 1030. P 112 beats/min, BP 102/62 mm Hg. Urine 25 mL in the last hour. The client is less dizzy; the partner is at the bedside.'},
        {**at(2, '1245'), 'by': PRIMARY, 'text': 'Red cell unit 2 completed at 1130, cryoprecipitate 10 units at 1145, frozen plasma 4 units at 1230, platelets started at 1235. No reactions. Incision dressing reinforced at 1200.'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'Reassessed after all the products. P 100 beats/min, BP 114/72 mm Hg, RR 18 breaths/min, T 37.3° C, SpO₂ 98% on room air. Alert, calmer; skin warm and dry; capillary refill under 3 seconds. Fundus firm, 1 cm below the umbilicus; lochia moderate with small clots; weighed loss 80 mL since 1130. Incision dressing not bled through since 1200; IV site no longer oozing. Urine 35 and 45 mL in the last 2 hours. Repeat results at 1300: Hb 88 g/L, platelets 96 × 10⁹/L, fibrinogen 2.4 g/L, INR 1.3.'},
        {**at(2, '1600'), 'by': PRIMARY, 'text': 'Clear fluids restarted. The client pumped breast milk for the first time with the partner’s help; 10 mL taken to the NICU.'},
    ],

    'assessments': [
        {**at(2, '0200'), 'by': NIGHT, 'title': 'Postpartum assessment', 'systems': [
            ['Cardiovascular', 'P 104 beats/min; capillary refill under 3 seconds.'],
            ['Postpartum', 'Fundus firm at the umbilicus; lochia moderate.'],
            ['Incision or wound', 'Dressing dry and intact.'],
        ]},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'title': 'Shift assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Respiratory', 'RR 18 breaths/min, unlaboured, clear.'],
            ['Cardiovascular', 'P 102 beats/min, regular; capillary refill under 3 seconds; no edema.'],
            ['Gastrointestinal', 'Bowel sounds present; sips of clear fluids.'],
            ['Genitourinary', 'Urinary catheter; 40 mL/h, clear yellow.'],
            ['Integumentary', 'Warm, dry, pink; 4 cm bruise at the left antecubital venipuncture site.'],
            ['Incision or wound', 'Low transverse incision; dressing dry and intact.'],
            ['Postpartum', 'Fundus firm, 1 cm below the umbilicus, midline; lochia moderate with small clots; perineum intact.'],
            ['Pain', 'Incision 5/10.'],
            ['Psychosocial', 'Anxious to see the newborn.'],
        ]},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Restless; dizzy; oriented.'],
            ['Respiratory', 'RR 24 breaths/min.'],
            ['Cardiovascular', 'P 128 beats/min; BP 92/54 mm Hg; capillary refill 4 seconds; radial pulses weak.'],
            ['Genitourinary', 'Catheter; 20 mL in the last hour.'],
            ['Integumentary', 'Pale, cool, clammy; oozing at the IV site; petechiae on the forearms.'],
            ['Incision or wound', 'Dressing saturated; incision oozing.'],
            ['Postpartum', 'Fundus boggy, 2 cm above the umbilicus; lochia heavy, thin and without clots.'],
            ['Psychosocial', 'Anxious.'],
        ]},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'title': 'Focused assessment', 'systems': [
            ['Neurological', 'Alert and oriented.'],
            ['Cardiovascular', 'P 100 beats/min; capillary refill under 3 seconds; radial pulses palpable.'],
            ['Genitourinary', 'Catheter; 45 mL in the last hour.'],
            ['Integumentary', 'Pale, warm, dry; petechiae on the forearms unchanged.'],
            ['Incision or wound', 'Reinforced dressing; not bled through since 1200.'],
            ['Postpartum', 'Fundus firm, 1 cm below the umbilicus, midline; lochia moderate with small clots.'],
            ['Pain', 'Incision 4/10.'],
        ]},
    ],

    'admissionHistory': {**at(1, '2145'), 'by': LD, 'sections': [
        ['Reason for admission (client’s words)', '“The pain came on all at once and it won’t stop, and I’m bleeding.”'],
        ['Pregnancy', 'Second pregnancy, 34 weeks 2 days. Gestational hypertension from 30 weeks.'],
        ['Support', 'Partner present; a 3-year-old child at home with the grandparents.'],
        ['Infant feeding plan', 'Plans to breastfeed.'],
    ]},

    'vitals': [
        {**at(1, '2145'), 'by': LD, 't': 37.0, 'p': 112, 'rr': 22, 'sbp': 152, 'dbp': 96, 'spo2': 98, 'pain': 9},
        {**at(2, '0130'), 'by': PACU, 't': 36.8, 'p': 104, 'rr': 18, 'sbp': 138, 'dbp': 86, 'spo2': 97, 'pain': 5},
        {**at(2, '0400'), 'by': NIGHT, 't': 37.2, 'p': 102, 'rr': 18, 'sbp': 132, 'dbp': 82, 'spo2': 97, 'pain': 6},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 37.4, 'p': 102, 'rr': 18, 'sbp': 134, 'dbp': 84, 'spo2': 97, 'pain': 5},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 't': 37.2, 'p': 128, 'rr': 24, 'sbp': 92, 'dbp': 54, 'spo2': 95},
        {**at(2, '1048'), 'by': PRIMARY, 't': 37.1, 'p': 126, 'rr': 24, 'sbp': 94, 'dbp': 56, 'spo2': 96, 'o2': 'NC 2 L/min'},
        {**at(2, '1130'), 'by': PRIMARY, 't': 37.1, 'p': 112, 'rr': 20, 'sbp': 102, 'dbp': 62, 'spo2': 97, 'o2': 'NC 2 L/min'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 't': 37.3, 'p': 100, 'rr': 18, 'sbp': 114, 'dbp': 72, 'spo2': 98, 'pain': 4},
        {**at(2, '1600'), 'by': PRIMARY, 'p': 96, 'rr': 18, 'sbp': 118, 'dbp': 74, 'spo2': 98},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.2, 'p': 94, 'rr': 16, 'sbp': 120, 'dbp': 76, 'spo2': 98, 'pain': 3},
    ],

    'orders': [
        {'id': 'o1', **at(2, '0100'), 'type': 'Admission', 'text': 'Transfer to the postpartum unit after recovery, Obstetrics service. Condition: guarded.'},
        {'id': 'o2', **at(2, '0100'), 'type': 'Admission', 'text': 'Code status: full code.'},
        {'id': 'o3', **at(2, '0100'), 'type': 'Nursing', 'text': 'Vital signs, fundus and lochia every 15 minutes × 4, every 30 minutes × 2, every hour × 4, then every 4 hours. Quantitative blood loss (weigh pads). Notify for heavy lochia, a boggy fundus, SBP below 100 mm Hg, P above 110 beats/min, or oozing.',
         'changes': [{**at(2, '1035'), 'status': 'Changed', 'note': 'See the 1035 orders'}]},
        {'id': 'o4', **at(2, '0100'), 'type': 'Diet', 'text': 'Clear fluids as tolerated.', 'changes': [{**at(2, '1035'), 'status': 'On hold', 'note': 'NPO while the operating room is on standby'}, {**at(2, '1500'), 'status': 'Changed', 'note': 'Clear fluids'}]},
        {'id': 'o5', **at(2, '0100'), 'type': 'IV', 'text': 'Oxytocin 20 units in 1000 mL lactated Ringer’s IV at 125 mL/h for 12 hours after the birth.',
         'changes': [{**at(2, '1035'), 'status': 'Changed', 'note': 'Increase to 250 mL/h for 4 hours, then 125 mL/h until 2200'}]},
        {'id': 'o6', **at(2, '0100'), 'type': 'Nursing', 'text': 'Urinary catheter to straight drainage until 0600 Day 3; urine output every hour.'},
        {'id': 'o7', **at(2, '0100'), 'type': 'Medication', 'text': 'Acetaminophen 1 g PO every 6 hours (0200, 0800, 1400, 2000).'},
        {'id': 'o8', **at(2, '0100'), 'type': 'Medication', 'text': 'Ketorolac 15 mg IV every 6 hours for 24 hours, starting at 0600 (0600, 1200, 1800, 0000).', 'changes': [{**at(2, '1035'), 'status': 'Discontinued', 'note': 'Bleeding; platelets 74 × 10⁹/L'}]},
        {'id': 'o9', **at(2, '0100'), 'type': 'Medication', 'text': 'Hydromorphone 0.5 mg IV every 3 hours as needed for moderate to severe pain.'},
        {'id': 'o10', **at(2, '0100'), 'type': 'Medication', 'text': 'Labetalol 200 mg PO every 12 hours (0800, 2000). Hold for SBP below 100 mm Hg.'},
        {'id': 'o11', **at(2, '0100'), 'type': 'Medication', 'text': 'Enoxaparin 40 mg subcut daily from Day 2 at 1200.', 'changes': [{**at(2, '0730'), 'status': 'On hold', 'note': 'Falling platelets and fibrinogen'}]},
        {'id': 'o12', **at(2, '0100'), 'type': 'Nursing', 'text': 'Pneumatic compression devices on both legs while in bed. Dangle and walk with help from Day 2 when stable.'},
        {'id': 'o13', **at(2, '0100'), 'type': 'Laboratory', 'text': 'CBC, INR, aPTT, fibrinogen and D-dimer at 0600.', 'changes': [{**at(2, '0650'), 'status': 'Resulted'}]},
        {'id': 'o14', **at(2, '0730'), 'type': 'Laboratory', 'text': 'CBC, INR, aPTT and fibrinogen at 1000. Keep 2 crossmatched units of red cells available.', 'changes': [{**at(2, '1025'), 'status': 'Resulted'}]},
        {'id': 'o15', **at(2, '0730'), 'type': 'Nursing', 'text': 'Bleeding precautions: no intramuscular injections; soft toothbrush; hold pressure 5 minutes after venipuncture.'},
        {'id': 'o16', **at(2, '1035'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Activate the massive hemorrhage protocol. Red cells 2 units IV now, each over 15–20 minutes, through a blood warmer.', 'changes': [{**at(2, '1130'), 'status': 'Completed'}]},
        {'id': 'o17', **at(2, '1035'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Cryoprecipitate 10 units IV now (fibrinogen target above 2 g/L).', 'changes': [{**at(2, '1145'), 'status': 'Completed'}]},
        {'id': 'o18', **at(2, '1035'), 'type': 'Blood product', 'mode': 'Telephone order, read back and verified', 'text': 'Frozen plasma 4 units IV, then platelets 1 adult dose IV.', 'changes': [{**at(2, '1305'), 'status': 'Completed'}]},
        {'id': 'o19', **at(2, '1035'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'Misoprostol 800 mcg sublingual once now.'},
        {'id': 'o20', **at(2, '1035'), 'type': 'IV', 'mode': 'Telephone order, read back and verified', 'text': 'Start a second large-bore IV (16 G or 18 G).'},
        {'id': 'o21', **at(2, '1035'), 'type': 'Respiratory', 'mode': 'Telephone order, read back and verified', 'text': 'Oxygen by nasal cannula 2–4 L/min to keep SpO₂ 95% or higher.'},
        {'id': 'o22', **at(2, '1035'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Vital signs, fundus and weighed blood loss every 15 minutes until stable, then every hour × 4. Urine output every hour. Notify for SBP below 90 mm Hg, P above 120 beats/min, another 500 mL of blood loss, or urine below 30 mL/h for 2 hours.'},
        {'id': 'o23', **at(2, '1035'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'CBC, INR, aPTT and fibrinogen 30 minutes after the platelets; then at 1800.', 'changes': [{**at(2, '1320'), 'status': 'Resulted'}]},
        {'id': 'o24', **at(2, '1035'), 'type': 'Consult', 'mode': 'Telephone order, read back and verified', 'text': 'Anesthesia and the operating room on standby. NPO.'},
    ],

    'mar': [
        {'id': 'm-oxy', 'order': 'o5', 'name': 'Oxytocin 20 units in 1000 mL lactated Ringer’s', 'dose': '125 mL/h', 'route': 'IV continuous', 'kind': 'continuous',
         'rates': [{**at(1, '2300'), 'rate': 125}, {**at(2, '1045'), 'rate': 250}, {**at(2, '1445'), 'rate': 125}],
         'admin': [{**at(1, '2300'), 'by': 'Anesthesiologist', 'status': 'Started', 'note': '125 mL/h'},
                   {**at(2, '1045'), 'by': PRIMARY, 'status': 'Rate changed', 'note': '250 mL/h'},
                   {**at(2, '1445'), 'by': PRIMARY, 'status': 'Rate changed', 'note': '125 mL/h'}]},
        {'id': 'm-apap', 'order': 'o7', 'name': 'Acetaminophen', 'dose': '1 g', 'route': 'PO', 'kind': 'scheduled', 'times': ['0200', '0800', '1400', '2000'],
         'admin': [{**at(2, '0200'), 'by': NIGHT, 'status': 'Given', 'for': '0200'},
                   {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '0800'},
                   {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'for': '1400'}]},
        {'id': 'm-labet', 'order': 'o10', 'name': 'Labetalol', 'dose': '200 mg', 'route': 'PO', 'kind': 'scheduled', 'times': ['0800', '2000'], 'assess': ['bp'], 'hold': {'sbpBelow': 100},
         'admin': [{**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'BP 134/84 mm Hg', 'for': '0800'}]},
        {'id': 'm-ketor', 'order': 'o8', 'name': 'Ketorolac', 'dose': '15 mg', 'route': 'IV', 'kind': 'scheduled', 'times': ['0600', '1200', '1800'],
         'admin': [{**at(2, '0600'), 'by': NIGHT, 'status': 'Given', 'for': '0600'}]},
        {'id': 'm-hydro', 'order': 'o9', 'name': 'Hydromorphone', 'dose': '0.5 mg', 'route': 'IV', 'kind': 'prn', 'everyHours': 3,
         'assess': ['pain'], 'prnReasons': ['Moderate to severe pain'],
         'admin': [{**at(2, '0330'), 'by': NIGHT, 'status': 'Given', 'note': 'Incision pain 6/10'}]},
        {'id': 'm-enox', 'order': 'o11', 'name': 'Enoxaparin', 'dose': '40 mg', 'route': 'Subcut', 'kind': 'scheduled', 'times': ['1200'], 'site': 'subcut', 'admin': []},
        {'id': 'm-miso', 'order': 'o19', 'name': 'Misoprostol', 'dose': '800 mcg', 'route': 'Sublingual', 'kind': 'once',
         'admin': [{**at(2, '1045'), 'by': PRIMARY, 'status': 'Given', 'note': 'Under the tongue'}]},
    ],

    'sbarResponse': {'provider': OB, 'says': 'This sounds like postpartum hemorrhage with DIC from the abruption. I am on my way, and I am activating the massive hemorrhage protocol now. Keep massaging the uterus. Start a second large IV. Give 2 units of red cells now through the warmer, then 10 units of cryoprecipitate, 4 units of plasma and a dose of platelets. Increase the oxytocin to 250 mL an hour and give misoprostol 800 micrograms under the tongue. Stop the ketorolac. Oxygen to keep the saturation at 95% or more. Vital signs, fundus and weighed blood loss every 15 minutes and urine every hour; call me for a systolic below 90, a pulse above 120, another 500 mL, or urine below 30 an hour for 2 hours. Keep the client NPO; anesthesia and the operating room are on standby. Repeat the CBC, INR, aPTT and fibrinogen 30 minutes after the platelets.',
                     'orders': ['o16', 'o17', 'o18', 'o19', 'o20', 'o21', 'o22', 'o23', 'o24']},

    'labs': [
        {'name': 'Hemoglobin', 'range': 'Female: 115–155 g/L', 'results': [{**at(1, '2145'), 'value': '118'}, {**at(2, '0600'), 'value': '94', 'flag': 'L'}, {**at(2, '1000'), 'value': '81', 'flag': 'L'}, {**at(2, '1300'), 'value': '88', 'flag': 'L'}, {**at(2, '1800'), 'value': '90', 'flag': 'L'}]},
        {'name': 'Platelet count', 'range': '130–380 × 10⁹/L', 'results': [{**at(1, '2145'), 'value': '196'}, {**at(2, '0600'), 'value': '112', 'flag': 'L'}, {**at(2, '1000'), 'value': '74', 'flag': 'L'}, {**at(2, '1300'), 'value': '96', 'flag': 'L'}, {**at(2, '1800'), 'value': '92', 'flag': 'L'}]},
        {'name': 'INR', 'range': '0.9–1.2', 'results': [{**at(1, '2145'), 'value': '1.1'}, {**at(2, '0600'), 'value': '1.3', 'flag': 'H'}, {**at(2, '1000'), 'value': '1.6', 'flag': 'H'}, {**at(2, '1300'), 'value': '1.3', 'flag': 'H'}, {**at(2, '1800'), 'value': '1.2'}]},
        {'name': 'aPTT', 'range': '22–30 s', 'results': [{**at(1, '2145'), 'value': '28'}, {**at(2, '0600'), 'value': '33', 'flag': 'H'}, {**at(2, '1000'), 'value': '41', 'flag': 'H'}, {**at(2, '1300'), 'value': '32', 'flag': 'H'}, {**at(2, '1800'), 'value': '30'}]},
        {'name': 'Fibrinogen', 'range': '2.0–4.0 g/L (normally 4.0–6.0 g/L at term)', 'results': [{**at(1, '2145'), 'value': '3.1'}, {**at(2, '0600'), 'value': '1.9', 'flag': 'L'}, {**at(2, '1000'), 'value': '1.2', 'flag': 'L'}, {**at(2, '1300'), 'value': '2.4'}, {**at(2, '1800'), 'value': '2.6'}]},
        {'name': 'D-dimer', 'range': '< 600 µg/L', 'results': [{**at(2, '0600'), 'value': '8600', 'flag': 'H'}, {**at(2, '1000'), 'value': '18 400', 'flag': 'H'}]},
        {'name': 'Blood group and antibody screen', 'range': '', 'results': [{**at(1, '2145'), 'value': 'O Rh positive; antibody screen negative'}]},
        {'name': 'Creatinine', 'range': 'Female: 22–75 µmol/L', 'results': [{**at(1, '2145'), 'value': '58'}, {**at(2, '0600'), 'value': '64'}, {**at(2, '1300'), 'value': '78', 'flag': 'H'}]},
        {'name': 'Potassium', 'range': '3.5–5.1 mmol/L', 'results': [{**at(2, '0600'), 'value': '3.9'}, {**at(2, '1300'), 'value': '4.2'}]},
    ],
    'imaging': [],
    'micro': [],
    'infusions': [
        {'name': 'Oxytocin infusion (20 units in 1000 mL lactated Ringer’s)', 'rates': [{**at(1, '2300'), 'rate': 125}, {**at(2, '1045'), 'rate': 250}, {**at(2, '1445'), 'rate': 125}]},
    ],
    'io': [
        {**at(2, '0600'), 'by': NIGHT, 'kind': 'output', 'route': 'Urine', 'amount': 180, 'note': 'Since 0130, catheter'},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 80, 'note': 'Since 0600, catheter, clear yellow'},
        {**at(2, '1030'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Blood loss (weighed)', 'amount': 650, 'note': 'Pads and bed pads, 1015–1030; does not clot'},
        {**at(2, '1130'), 'by': PRIMARY, 'kind': 'output', 'route': 'Blood loss (weighed)', 'amount': 250, 'note': '1030–1130'},
        {**at(2, '1130'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 620, 'note': 'Red cells, 2 units'},
        {**at(2, '1245'), 'by': PRIMARY, 'kind': 'intake', 'route': 'IV (not on a pump)', 'amount': 1150, 'note': 'Cryoprecipitate 150 mL; frozen plasma 1000 mL'},
        {**at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Blood loss (weighed)', 'amount': 80, 'note': '1130–1400'},
        {**at(2, '1355'), 'by': PRIMARY, 'kind': 'output', 'route': 'Urine', 'amount': 190, 'note': 'Since 0800'},
        {**at(2, '1800'), 'by': PRIMARY, 'role': 'student', 'kind': 'output', 'route': 'Urine', 'amount': 230, 'note': 'Since 1400, clear yellow'},
    ],
    'glucose': [],
    'weights': [{**at(1, '2145'), 'by': LD, 'kg': 78.0, 'note': 'Admission'}],
    'lines': [
        {'name': 'Peripheral IV, 18 G, right hand', 'inserted': at(1, '2150'), 'insertedBy': LD, 'checks': [
            {**at(2, '0200'), 'by': NIGHT, 'text': 'No redness or swelling; flushes easily.'},
            {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'},
            {**at(2, '1400'), 'by': PRIMARY, 'text': 'Oozing stopped; pressure dressing changed; flushes easily.'}]},
        {'name': 'Peripheral IV, 16 G, left forearm', 'inserted': at(2, '1040'), 'insertedBy': PRIMARY, 'checks': [
            {**at(2, '1400'), 'by': PRIMARY, 'text': 'No redness or swelling; dressing dry.'}]},
        {'name': 'Urinary catheter', 'inserted': at(1, '2200'), 'insertedBy': LD, 'checks': [
            {**at(2, '0900'), 'by': PRIMARY, 'text': 'Draining well; catheter secured; perineal care given.'}]},
    ],
    'respiratory': [
        {**at(2, '1025'), 'by': PRIMARY, 'text': 'Oxygen 2 L/min by nasal cannula started; SpO₂ 95% → 96%.'},
        {**at(2, '1330'), 'by': PRIMARY, 'text': 'Oxygen stopped; SpO₂ 98% on room air.'},
    ],
    'riskScores': [
        morse(at(2, '0830'), PRIMARY, [
            ['History of falling', 'No', 0], ['Secondary diagnosis', 'Yes', 15], ['Ambulatory aid', 'None, bed rest or nurse assists', 0],
            ['IV or heparin lock', 'Yes', 20], ['Gait', 'Weak', 10], ['Mental status', 'Knows own limits', 0]]),
        braden(at(2, '0830'), PRIMARY, [
            ['Sensory perception', 'No impairment', 4], ['Moisture', 'Occasionally moist', 3], ['Activity', 'Bedfast', 1],
            ['Mobility', 'Slightly limited', 3], ['Nutrition', 'Probably inadequate', 2], ['Friction and shear', 'Potential problem', 2]]),
    ],

    'transfusions': [
        {**at(2, '1110'), 'by': PRIMARY, 'role': 'student', 'product': 'Packed red blood cells', 'unitNo': 'C0418 26 204117 (O Rh positive)',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup'],
         'start': '1050', 'pre': {'t': 37.1, 'p': 126, 'rr': 24, 'sbp': 94, 'dbp': 56, 'spo2': 96}, 'at15': {'t': 37.1, 'p': 118, 'rr': 22, 'sbp': 100, 'dbp': 60, 'spo2': 97},
         'rate': 'Over 20 minutes, through a blood warmer', 'volume': 310, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Unit 1 of 2, massive hemorrhage protocol; 16 G left forearm IV. Completed at 1110.',
         'scoring': {'checks': ['Consent signed', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match']}},
        {**at(2, '1130'), 'by': PRIMARY, 'product': 'Packed red blood cells', 'unitNo': 'C0418 26 204129 (O Rh positive)',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only', 'Started within 30 minutes of pickup'],
         'start': '1110', 'pre': {'t': 37.1, 'p': 118, 'rr': 22, 'sbp': 100, 'dbp': 60, 'spo2': 97}, 'at15': {'t': 37.1, 'p': 114, 'rr': 20, 'sbp': 102, 'dbp': 62, 'spo2': 97},
         'rate': 'Over 20 minutes, through a blood warmer', 'volume': 310, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Unit 2 of 2. Completed at 1130.'},
        {**at(2, '1145'), 'by': PRIMARY, 'product': 'Cryoprecipitate', 'unitNo': '10-unit pool C0418 26 204160',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only'],
         'start': '1125', 'pre': {'t': 37.1, 'p': 114, 'rr': 20, 'sbp': 102, 'dbp': 62, 'spo2': 97}, 'at15': {'t': 37.1, 'p': 110, 'rr': 20, 'sbp': 104, 'dbp': 64, 'spo2': 97},
         'rate': 'Over 20 minutes', 'volume': 150, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'Right hand IV. Completed at 1145.'},
        {**at(2, '1305'), 'by': PRIMARY, 'product': 'Platelets', 'unitNo': 'C0418 26 204188',
         'checks': ['Consent signed', 'Order checked', 'Two-person check at the bedside', 'Client identity matches the wristband', 'Unit number and blood group match', 'Expiry date checked', 'Blood tubing with filter, 0.9% sodium chloride only'],
         'start': '1235', 'pre': {'t': 37.2, 'p': 104, 'rr': 18, 'sbp': 110, 'dbp': 68, 'spo2': 98}, 'at15': {'t': 37.2, 'p': 102, 'rr': 18, 'sbp': 112, 'dbp': 70, 'spo2': 98},
         'rate': 'Over 30 minutes', 'volume': 250, 'reaction': 'No reaction', 'signs': [], 'actions': [], 'comment': 'After 4 units of frozen plasma (1145–1230). Completed at 1305.'},
    ],

    'carePlanProblems': [
        'Risk for bleeding', 'Risk for shock', 'Deficient fluid volume', 'Ineffective peripheral tissue perfusion', 'Acute pain',
        'Anxiety', 'Risk for impaired attachment', 'Risk for infection', 'Risk for falls', 'Deficient knowledge',
    ],
    'teachingTopics': [
        'Signs of heavy bleeding to report', 'Bleeding precautions', 'Why blood products are given', 'Expressing breast milk for a newborn in the NICU',
        'Getting up safely after a cesarean birth', 'Incision care',
    ],
    'carePlans': [
        {'id': 'cp-pain', **at(2, '0200'), 'by': NIGHT, 'problem': 'Acute pain', 'priority': 2,
         'relatedTo': 'Surgical incision (cesarean birth).', 'evidence': 'Incision pain 5–6/10.',
         'goal': 'The client rates the pain at 3/10 or less and can turn in bed.',
         'interventions': [['Give acetaminophen on schedule and hydromorphone as needed.', 'Multimodal pain relief.'],
                           ['Splint the incision with a pillow when turning or coughing.', 'Reduces pull on the incision.']]},
        {'id': 'cp-bleed', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Risk for bleeding', 'priority': 1,
         'relatedTo': 'Risk factors: placental abruption with consumption of clotting factors (fibrinogen 1.9 g/L, platelets 112 × 10⁹/L), Couvelaire uterus at risk of atony, 1400 mL blood loss at surgery.',
         'evidence': '',
         'goal': 'Through the shift, the fundus stays firm, the lochia stays light to moderate (one pad or less per hour), and the client keeps SBP 100 mm Hg or higher and P 110 beats/min or less.',
         'interventions': [
             ['Check the fundus, lochia, incision and vital signs at least every hour and weigh the pads.', 'Detects atony and bleeding early; weighing is more accurate than estimating.'],
             ['Massage the fundus if it is boggy, supporting the lower uterus.', 'Massage makes the uterus contract and compress the bleeding vessels.'],
             ['Keep the oxytocin infusion running as ordered and the bladder empty.', 'Keeps the uterus contracted; a full bladder displaces the uterus.'],
             ['Bleeding precautions; check IV and puncture sites, gums and skin for oozing or petechiae.', 'Oozing from several sites points to DIC.'],
             ['Report the 1000 results and any heavy bleeding or a falling blood pressure at once.', 'Abruption can lead to DIC and postpartum hemorrhage that need products quickly.'],
         ]},
        {'id': 'cp-fluid', **at(2, '1400'), 'by': PRIMARY, 'role': 'student', 'problem': 'Deficient fluid volume', 'priority': 1,
         'relatedTo': 'Related to postpartum hemorrhage with DIC.',
         'evidence': 'Weighed blood loss 980 mL since 1015; P 128 beats/min and BP 92/54 mm Hg at 1025; urine 20 mL/h; Hb 81 g/L.',
         'goal': 'By the end of the shift, the client keeps SBP 100 mm Hg or higher, P below 110 beats/min, urine output at least 30 mL/h, and capillary refill under 3 seconds.',
         'interventions': [
             ['Vital signs, fundus and weighed blood loss every hour.', 'Shows whether the bleeding has stopped and the volume is restored.'],
             ['Measure the urine output every hour.', 'Urine output reflects kidney perfusion.'],
             ['Give blood products as ordered with the bedside checks and vital signs.', 'Replaces red cells, fibrinogen, platelets and clotting factors safely.'],
             ['Get up for the first time slowly with two people, after dangling.', 'Orthostatic hypotension and fainting are likely after hemorrhage.'],
             ['Follow the repeat CBC, INR and fibrinogen and report the results.', 'Shows whether DIC is resolving.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-bleed', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Partly met',
         'text': 'Postpartum hemorrhage with DIC at 1015 (980 mL weighed, BP 92/54 mm Hg) needed the massive hemorrhage protocol. Since 1130 the fundus has stayed firm and the lochia light to moderate; BP 120/76 mm Hg, P 94 beats/min at 1830; fibrinogen 2.6 g/L and platelets 92 × 10⁹/L at 1800.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1000'), 'by': 'NICU nurse', 'discipline': 'Nursing', 'communication': 'Discussed by telephone',
         'problem': 'Newborn at 34 weeks in the NICU; the client cannot visit yet.', 'goal': 'The client receives news and photographs of the newborn daily.',
         'plan': 'NICU nurse to call the client twice a day; the partner brings photographs; breast milk to be labelled and brought to the NICU.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Social work', 'communication': 'Referral sent',
         'problem': 'Emergency birth with a hemorrhage; newborn in the NICU; a 3-year-old at home; the client is anxious and separated from the newborn.', 'goal': 'The family has support for child care and the stay, and the client can talk about the birth.',
         'plan': 'Social work to meet the client and partner tomorrow: coping, child care, parking and meal passes for NICU visits.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Signs of heavy bleeding to report',
         'learners': ['Client', 'Spouse or partner'], 'readiness': ['Alert and able to focus', 'Asks questions', 'Tired'],
         'barriers': 'Tired after the hemorrhage; kept short with a handout.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'Why the bleeding happened (the abruption used up clotting factors); what normal lochia looks like over the next weeks; call for help or go to the emergency department for soaking a pad in an hour or less, clots larger than a golf ball, dizziness or fainting, a fast heartbeat, bleeding gums, nosebleeds or new bruises; get up slowly with help today.',
         'response': ['Teach-back correct'],
         'evaluation': 'The client said, “If I soak a pad in an hour or pass big clots, or feel faint, I call right away.” The partner named bleeding gums and new bruises.',
         'followUp': 'Review again before discharge with the written handout.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the client in 3C-12: R. T., MRN 0061 4472.',
         'situation': '31-year-old, day 1 after an emergency cesarean birth at 34 weeks for a placental abruption, who had a postpartum hemorrhage with DIC at 1015; stable since 1130.',
         'background': 'Blood loss 1400 mL at surgery (2 units in the operating room). At 1015: boggy uterus, 650 mL of blood that did not clot in 15 minutes, oozing incision and IV site, P 128 beats/min, BP 92/54 mm Hg; fibrinogen 1.2 g/L, platelets 74 × 10⁹/L. Massive hemorrhage protocol: red cells 2 units, cryoprecipitate 10 units, plasma 4 units, platelets 1 dose, no reactions. Misoprostol, oxytocin increased; ketorolac discontinued; enoxaparin on hold. Gestational hypertension on labetalol. Newborn in the NICU, stable.',
         'assessment': 'At 1830: P 94 beats/min, BP 120/76 mm Hg, T 37.2° C, SpO₂ 98% on room air. Fundus firm, 1 cm below the umbilicus; lochia light to moderate, one pad since 1400. Incision dressing dry. Urine 55–60 mL/h. At 1800: Hb 90 g/L, platelets 92 × 10⁹/L, fibrinogen 2.6 g/L, INR 1.2. Total weighed loss today 980 mL.',
         'recommendation': 'Fundus, lochia and vital signs every hour until 2200, then every 4 hours; weigh the pads.\nCall the obstetrician for a boggy fundus, a pad soaked in an hour, SBP below 90 mm Hg, P above 120 beats/min, or oozing.\nLabetalol due at 2000: check the BP first (hold below 100 mm Hg).\nOxytocin at 125 mL/h until 2200. First time up with two people, after dangling.\nCBC, INR and fibrinogen at 0600. Social work referral sent; the client is pumping for the newborn.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Start of shift',
         'intro': 'You have the shift report, the 0600 results and your first assessment.',
         'questions': [{'step': 0, 'question': {
             'type': 'select_all', 'preamble': '',
             'stem': 'The nurse reviews the chart and assesses the client at 0800. Which findings require follow-up? <b>Select all that apply.</b>',
             'options': [
                 {'text': 'Fundus firm, 1 cm below the umbilicus', 'correct': False},
                 {'text': 'Fibrinogen 1.9 g/L (3.1 g/L before surgery)', 'correct': True},
                 {'text': 'Lochia moderate with a few small clots', 'correct': False},
                 {'text': 'Platelet count 112 × 10⁹/L (196 × 10⁹/L before surgery)', 'correct': True},
                 {'text': 'Temperature 37.4° C', 'correct': False},
                 {'text': 'New 4 cm bruise at the venipuncture site', 'correct': True},
                 {'text': 'D-dimer 8600 µg/L', 'correct': True},
                 {'text': 'Urine output 40 mL/h', 'correct': False},
             ],
             'explanation': '<b>Findings that require follow-up:</b> fibrinogen is normally 4–6 g/L at term, so 3.1 g/L before surgery was already low, and 1.9 g/L now means clotting factors are being used up; a fibrinogen below 2 g/L after birth predicts severe postpartum hemorrhage. Platelets falling by 40% overnight, a very high D-dimer (clots being formed and broken down) and a large bruise after a routine venipuncture complete the picture of developing DIC after an abruption.<br><br><b>Expected findings:</b> on the first day after a cesarean birth, a firm fundus at or 1 cm below the umbilicus, moderate lochia with a few small clots, a temperature up to 38° C and urine output above 30 mL/h are expected. They are baselines to compare with later.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the client',
         'intro': 'The client is bleeding heavily. Analyze the findings and decide what to do first.',
         'questions': [
             {'step': 1, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The client is most likely experiencing [[drop0]] made worse by [[drop1]], as shown by [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a retained placenta', 'correct': False},
                         {'text': 'postpartum hemorrhage from uterine atony', 'correct': True},
                         {'text': 'a perineal laceration', 'correct': False},
                         {'text': 'normal lochia after a cesarean birth', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'disseminated intravascular coagulation', 'correct': True},
                         {'text': 'the ketorolac given at 0600', 'correct': False},
                         {'text': 'gestational hypertension', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'blood that does not clot and oozing from the incision and IV site', 'correct': True},
                         {'text': 'a boggy fundus above the umbilicus', 'correct': False},
                         {'text': 'a pulse of 128 beats/min', 'correct': False}]},
                 ]},
                 'explanation': 'A boggy fundus that rises above the umbilicus and relaxes after massage is uterine atony, the most common cause of postpartum hemorrhage; a Couvelaire uterus after an abruption contracts poorly. What makes this bleeding different is that the blood does not clot and the client oozes from the incision, the IV site and under the blood pressure cuff (petechiae): the abruption has triggered DIC, and the fibrinogen (1.2 g/L) and platelets (74 × 10⁹/L) are used up.<br><br>The boggy fundus shows the atony, not the DIC; the pulse of 128 beats/min shows hypovolemia. Ketorolac affects platelet function and was rightly stopped, but it does not lower the fibrinogen or cause oozing from several sites by itself. The bimanual examination found no retained tissue, and there is no perineal laceration after a cesarean birth.',
             }},
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'Which action should the nurse take first?',
                 'options': [
                     {'text': 'Raise the head of the bed to ease the dizziness.', 'correct': False},
                     {'text': 'Weigh the soaked pads and linen.', 'correct': False},
                     {'text': 'Massage the fundus until it is firm.', 'correct': True},
                     {'text': 'Increase the oxytocin infusion to 250 mL/h.', 'correct': False},
                 ],
                 'explanation': 'Fundal massage is the first nursing action for a boggy uterus: it makes the muscle contract and squeeze the open vessels at the placental site, and the nurse can start it at once while calling for help. The nurse then calls the provider with an SBAR.<br><br>Weighing the pads is important (the provider will ask how much), but it comes after the bleeding is being controlled. Raising the head of the bed lowers the blood flow to the brain in a client in shock; the bed is lowered and the legs may be raised. The oxytocin rate is changed only with a provider’s order.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'Massive hemorrhage protocol',
         'intro': 'The products are running. Plan the next hour of care.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the client at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Weigh every pad and bed pad to measure the blood loss', 'correctIndex': 0},
                 {'text': 'Report a uterus that does not stay firm after massage at once', 'correctIndex': 0},
                 {'text': 'Give the red cells through a blood warmer', 'correctIndex': 0},
                 {'text': 'Remove the urinary catheter so the client can void', 'correctIndex': 1},
                 {'text': 'Check the fundus, vital signs and oozing sites every 15 minutes', 'correctIndex': 0},
                 {'text': 'Measure the urine output every hour', 'correctIndex': 0},
                 {'text': 'Give the enoxaparin due at 1200', 'correctIndex': 1},
             ]},
             'explanation': '<b>Indicated:</b> weighing pads and linen gives the true blood loss (1 g ≈ 1 mL), which guides how many products are needed. Rapid transfusion of cold blood causes hypothermia, which makes clotting worse, so a blood warmer is used. Fundus, vital signs and oozing sites every 15 minutes show whether the treatment works; hourly urine output shows kidney perfusion. A uterus that relaxes again means the bleeding goes on, and the provider needs to know at once (more uterotonic medication or surgery). Note that if methylergonovine were ordered, the nurse would question the order: it raises the blood pressure and is contraindicated in hypertension, which this client has, and it is an intramuscular injection in a client with DIC.<br><br><b>Not indicated:</b> the catheter keeps the bladder empty, so the uterus can contract, and measures the urine output. Enoxaparin is on hold: an anticoagulant during active bleeding with DIC would worsen the bleeding.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the client now with the findings at 1025, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the client’s findings at the end of the shift with the findings at 1025. For each finding, specify whether it shows that the client’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'Fundus firm, 1 cm below the umbilicus (boggy, 2 cm above at 1025)', 'correctIndex': 0},
                 {'text': 'Fibrinogen 2.6 g/L (1.2 g/L at 1000)', 'correctIndex': 0},
                 {'text': 'Petechiae on both forearms', 'correctIndex': 1},
                 {'text': 'P 94 beats/min, BP 120/76 mm Hg (P 128, BP 92/54 at 1025)', 'correctIndex': 0},
                 {'text': 'Urine output 55–60 mL/h (20 mL/h at 1025)', 'correctIndex': 0},
                 {'text': 'Lochia light to moderate, one pad since 1400 (650 mL in 15 minutes at 1025)', 'correctIndex': 0},
             ]},
             'explanation': '<b>Improved:</b> the uterotonics and massage keep the uterus contracted, and the cryoprecipitate, plasma and platelets restored the fibrinogen and platelets, so the blood clots again and the bleeding has slowed to light or moderate lochia. The pulse, blood pressure and urine output show that the volume has been restored.<br><br><b>No change:</b> petechiae are small bleeds into the skin; they fade over several days and do not disappear once the counts recover.<br><br>The client still has a platelet count of 92 × 10⁹/L and lost nearly 1 L today, so hourly checks continue overnight.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('assessments', '0830'): 'tp1', ('nursingNotes', '0830'): 'tp1',
    ('riskScores', '0830', 'Morse fall scale'): 'tp1', ('riskScores', '0830', 'Braden scale'): 'tp1',
    ('lines', '0830'): 'tp1', ('io', '0800'): 'tp1', ('mar', 'm-apap', '0800'): 'tp1', ('mar', 'm-labet', '0800'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1025'): 'tp2', ('assessments', '1025'): 'tp2', ('io', '1030'): 'tp2', ('nursingNotes', '1025'): 'tp2', ('nursingNotes', '1030'): 'tp2',
    ('transfusions', '1110'): 'tp3', ('nursingNotes', '1130'): 'tp3',
    ('vitals', '1400'): 'tp4', ('assessments', '1400'): 'tp4', ('nursingNotes', '1400'): 'tp4', ('io', '1400'): 'tp4', ('carePlans', '1400'): 'tp4', ('mar', 'm-apap', '1400'): 'tp4',
    ('io', '1800'): 'tp5', ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('assessments', '0830'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Respiratory': ['Unlaboured', 'Breath sounds clear'],
                   'Cardiovascular': ['Capillary refill under 3 seconds', 'No edema'], 'Gastrointestinal': ['Bowel sounds present'],
                   'Genitourinary': ['Urinary catheter'], 'Integumentary': ['Warm', 'Bruising'],
                   'Incision or wound': ['Dressing dry and intact'], 'Postpartum': ['Fundus firm, midline', 'Lochia light or moderate'], 'Pain': ['Abdominal pain']},
        'avoid': {'Postpartum': ['Fundus boggy', 'Lochia heavy', 'Fundus above the umbilicus'], 'Integumentary': ['Petechiae', 'Oozing at puncture sites', 'Pale'],
                  'Incision or wound': ['Incision oozing', 'Dressing saturated'], 'Pain': ['No pain']}},
    ('assessments', '1025'): {
        'expect': {'Neurological': ['Restless|Dizziness'], 'Cardiovascular': ['Tachycardic', 'Capillary refill 3 seconds or more', 'Peripheral pulses weak'],
                   'Genitourinary': ['Decreased urine output'], 'Integumentary': ['Pale', 'Cool', 'Diaphoretic', 'Oozing at puncture sites', 'Petechiae'],
                   'Incision or wound': ['Incision oozing|Dressing saturated'], 'Postpartum': ['Fundus boggy', 'Fundus above the umbilicus', 'Lochia heavy'],
                   'Psychosocial': ['Anxious']},
        'avoid': {'Postpartum': ['Fundus firm, midline', 'Clots passed'], 'Cardiovascular': ['Capillary refill under 3 seconds'],
                  'Incision or wound': ['Dressing dry and intact'], 'Integumentary': ['Warm']}},
    ('assessments', '1400'): {
        'expect': {'Neurological': ['Alert', 'Oriented to person, place and time'], 'Cardiovascular': ['Capillary refill under 3 seconds', 'Peripheral pulses palpable'],
                   'Integumentary': ['Pale', 'Petechiae'], 'Postpartum': ['Fundus firm, midline', 'Lochia light or moderate'], 'Pain': ['Abdominal pain']},
        'avoid': {'Postpartum': ['Fundus boggy', 'Lochia heavy'], 'Cardiovascular': ['Capillary refill 3 seconds or more'],
                  'Incision or wound': ['Dressing saturated', 'Incision oozing'], 'Integumentary': ['Oozing at puncture sites']}},
    ('lines', '0830'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Risk for bleeding', 'Risk for shock'], 'priority': [1]},
    ('carePlans', '1400'): {'accept': ['Deficient fluid volume', 'Risk for shock', 'Risk for bleeding'], 'priority': [1]},
    ('interprofessional', '1830'): {'accept': ['Social work']},
    ('teaching', '1700'): {'accept': ['Signs of heavy bleeding to report', 'Bleeding precautions'], 'acceptRegex': 'bleed',
                           'learners': ['Client', 'Spouse or partner'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
