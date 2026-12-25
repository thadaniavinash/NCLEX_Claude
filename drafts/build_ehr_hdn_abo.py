"""Simulated EHR scenario: ABO hemolytic disease of the newborn under phototherapy (blood disorders).

Different from NURS 1021 Unit 1 Case Study 10 (Rh disease in a second-born, exchange transfusion): here a term
newborn of a group O mother is group A with a positive direct antiglobulin test, jaundiced at 16 hours and under
phototherapy. On Day 2 (28–41 hours old) the student charts the newborn's feeds, diapers, weight, jaundice and the
phototherapy checks; at 1000 the bilirubin is rising fast and the newborn is sleepy and feeding poorly, so the
student calls the provider; intensive phototherapy, IVIG and supplements follow, and the parents are taught.
One checkpoint sets the newborn's findings against other causes of newborn jaundice.

Facts checked against:
- American Academy of Pediatrics, "Clinical Practice Guideline Revision: Management of Hyperbilirubinemia in the
  Newborn Infant 35 or More Weeks of Gestation" (Kemper et al., Pediatrics 2022): jaundice in the first 24 hours
  needs a bilirubin level; isoimmune hemolytic disease (positive DAT) is a neurotoxicity risk factor; hour-specific
  phototherapy and exchange thresholds; escalation of care when the bilirubin is within 2 mg/dL (34 µmol/L) of the
  exchange level; IVIG 0.5–1 g/kg over 2 hours for isoimmune hemolytic disease at the escalation level; continue
  breastfeeding, supplement with expressed milk or formula when intake is poor; maximum skin exposure, eye
  protection; signs of acute bilirubin encephalopathy (lethargy, hypotonia, poor suck, then high-pitched cry and
  arching).
- Canadian Paediatric Society position statement on hyperbilirubinemia in term and late preterm newborns.
- Merck Manual Professional Edition, "Neonatal Hyperbilirubinemia" and "Erythroblastosis Fetalis" (2025): ABO
  incompatibility (mother O, newborn A or B) is the most common hemolytic disease of the newborn, usually milder
  than Rh disease, with spherocytes and a weakly positive DAT; it can affect a first pregnancy and there is no
  prevention like Rh immune globulin.
Bilirubin in µmol/L (1 mg/dL = 17.1 µmol/L). Written for teaching; flagged for clinician review (the thresholds
depend on the hour-specific charts).
Run: python3 drafts/build_ehr_hdn_abo.py
"""
from ehr_common import *

PEDS = 'Pediatrics service'
NB_NIGHT = 'Night nurse'

scenario = {
    'id': 'hdn-abo-phototherapy',
    'version': 3,
    'title': 'ABO hemolytic disease of the newborn',
    'course': 'NURS 1021',
    'topic': 'Blood disorders: hemolytic disease of the newborn',
    'draft': True,
    'authorReview': 'New scenario (blood disorders: hemolytic disease of the newborn) with the new newborn care record. Please review: mother O Rh positive, newborn A Rh positive, DAT weakly positive; total serum bilirubin 150 µmol/L at 16 hours, 214 at 28 hours, 262 at 32 hours (described as near the escalation-of-care level for a newborn with a risk factor), 251 at 36 and 229 at 40 hours; Hb 132 g/L, reticulocytes 7.8%; weight 3200 g (birth 3400 g, −5.9%); the telephone orders (intensive phototherapy with a light pad, IVIG 0.5 g/kg = 1.6 g IV over 2 hours, expressed milk or formula 15–30 mL by syringe after each breastfeed, bilirubin every 4 hours, crossmatch on hold for a possible exchange); the warm temperature at 1230 (37.6° C) under the lights; the differential matrix; teaching the parents. RN-focus revision (Dec 2026): the opening checkpoint rationale gained the nursing focus (jaundice spread, feeding, diapers, early signs of bilirubin affecting the brain). Accuracy review (25 Dec 2026): the wet diaper goal follows Canadian guidance (at least 2 on day 2 and 3 on day 3); bilirubin leaves the body mainly in stool.',
    'summary': 'A 28-hour-old newborn of a group O mother is under phototherapy, and the bilirubin keeps rising while feeding falls off.',
    'handoffFormat': 'ISBAR',
    'debrief': 'after-submit',
    'checkpointMode': 'practice',
    'shift': {'day': 2, 'start': '0700', 'end': '1900', 'label': 'Day 2, 0700–1900'},
    'brief': [
        'You are a nursing student caring for a newborn in room 3-12 on the mother-baby unit with the newborn’s primary nurse, from 0700 to 1900 on Day 2. The newborn was born at 0200 on Day 1 at 39 weeks and is 29 hours old at the start of the shift.',
        'The newborn was jaundiced at 16 hours and has been under phototherapy since 1830 on Day 1. The newborn is the client: chart the vital signs and the newborn care record (feeding, diapers, weight, jaundice, phototherapy). The mother is recovering from the birth in the same room. Begin with the shift report in the nursing notes, then review the provider notes, orders, MAR and results.',
        'The chart moves forward through the shift. At each time point, assess the newborn and chart what you find; the Summary lists what to chart at each time point. Entries signed “Primary nurse” are the nurse’s charting between your assessments.',
        'Plan the newborn’s care as you go: a nursing care plan and its evaluation, the interprofessional plan, teaching the parents, and the handoff report to the evening nurse at the end of the shift.',
    ],
    'timePoints': [
        {'id': 'tp1', **at(2, '0800'), 'title': 'Start of shift',
         'brief': 'You have received the shift report and are at the bassinet for your first assessment. The 0600 results are back.'},
        {'id': 'tp2', **at(2, '1030'), 'title': 'A change in the newborn',
         'brief': 'The 1000 bilirubin is back. The mother says the newborn would not stay awake to feed at 1000. It is now 1030.'},
        {'id': 'tp3', **at(2, '1230'), 'title': 'Intensive phototherapy', 'requires': ['sbar'],
         'brief': 'The provider was called at 1030. A light pad was added at 1100 and an IV was placed at 1145. It is now 1230.'},
        {'id': 'tp4', **at(2, '1600'), 'title': 'Reassessment',
         'brief': 'The 1400 bilirubin is back. You reassess the newborn.'},
        {'id': 'tp5', **at(2, '1845'), 'title': 'End of shift',
         'brief': 'The 1800 bilirubin is back. The evening nurse arrives at 1845: finish your charting and give the handoff report.'},
    ],
    'patient': {
        'initials': 'Baby G.', 'age': None, 'ageText': 'Born Day 1 at 0200, 39 weeks', 'newborn': True, 'sex': 'Female', 'mrn': '0044 1093', 'codeStatus': 'Full code',
        'allergies': [], 'isolation': 'None', 'diet': 'Breastfeeding on demand, at least 8 times in 24 hours',
        'heightCm': 51, 'weightKg': 3.4, 'room': '3-12 (mother-baby unit)', 'admitted': at(1, '0200'),
        'diagnosis': 'Jaundice in the first 24 hours (hyperbilirubinemia); DAT positive; on phototherapy', 'attending': PEDS,
    },
    'bannerChanges': [{**at(2, '1035'), 'field': 'diet', 'value': 'Breastfeeding every 2–3 hours, then expressed milk or formula 15–30 mL by syringe'}],

    'bedside': [
        {**at(2, '0800'), 'text': [
            'The newborn is in the bassinet under the phototherapy light, wearing a diaper and eye shields. A receiving blanket covers the legs; the mother says, “The legs felt cold.” You remove the blanket so the skin is exposed and explain why.',
            'Axillary temperature 36.9° C. Apical pulse 144 beats/min, regular. Respirations 48 breaths/min, unlaboured. SpO₂ not measured.',
            'Weighed at 0745: 3200 g (birth weight 3400 g).',
            'Yellow skin from the head to the lower abdomen and thighs; the sclerae are yellow. The newborn is sleepy but wakes for care, with normal tone and a normal cry. Anterior fontanelle flat and soft. Mucous membranes moist. Skin intact.',
            'Breastfed at 0700 for 12 minutes with a good latch and audible swallowing (lights off and eye shields off for the feed, then back on).',
            'Since 0200: 1 wet diaper (0500) and 1 green-brown stool (0600).',
            'The mother asks, “Why is the baby yellow already? My sister’s babies were never yellow this early.” This is the mother’s first baby; the mother is group O.',
        ]},
        {**at(2, '1030'), 'text': [
            'The newborn is hard to wake for the 1000 feed: latched for 5 minutes with a weak suck and fell asleep at the breast.',
            'Axillary temperature 37.1° C. Apical pulse 152 beats/min. Respirations 52 breaths/min, unlaboured.',
            'Yellow skin now down to the arms and lower legs. Sleepy, rouses with care and cries; tone normal; no arching; the cry is not high-pitched. Fontanelle flat. Mucous membranes slightly dry and sticky.',
            'No wet diaper since 0500. No stool since 0600.',
            'Eye shields on; skin exposed except the diaper; light at the set distance.',
        ]},
        {**at(2, '1230'), 'text': [
            'The newborn lies on a light pad with the overhead light on (intensive phototherapy since 1100). Eye shields on, diaper only.',
            'Axillary temperature 37.6° C. Apical pulse 156 beats/min. Respirations 54 breaths/min, unlaboured. You check the bassinet: the newborn is wrapped in a second blanket the mother added from the waist down. You remove it.',
            'Breastfed at 1200 for 10 minutes, then took 20 mL of expressed milk by syringe. One wet diaper at 1215.',
            'Sleepy but rouses for care; normal tone and cry. Fontanelle flat. Mucous membranes moist.',
            'The IV in the left hand (placed at 1145) has no redness or swelling; flushes easily; dressing dry and intact. IVIG 1.6 g IV over 2 hours is due to start now.',
            'The mother asks, “Can I take the baby out to hold for a while? The baby looks so lonely under there.”',
        ]},
        {**at(2, '1600'), 'text': [
            'The newborn is more alert and breastfed at 1500 for 15 minutes with audible swallowing, then took 25 mL of expressed milk by syringe.',
            'Axillary temperature 37.1° C (37.2° C recheck at 1300). Apical pulse 140 beats/min. Respirations 46 breaths/min.',
            'Since 1230: 2 wet diapers and 1 green-brown stool.',
            'Yellow skin to the lower abdomen and thighs. Alert when awake; normal tone. Mucous membranes moist. Fontanelle flat. Skin intact.',
            'IVIG finished at 1430 without a reaction. Eye shields on; diaper only; light pad and overhead light on.',
        ]},
        {**at(2, '1700'), 'text': [
            'The mother and the mother’s partner ask, “Will this happen with the next baby? What do we watch for at home? And when can the lights come off?”',
        ]},
        {**at(2, '1830'), 'text': [
            'Axillary temperature 37.0° C. Apical pulse 138 beats/min. Respirations 44 breaths/min.',
            'Breastfed at 1800 for 15 minutes, then 25 mL of expressed milk. Wet diapers: 4 since 0700. Alert when awake.',
        ]},
    ],

    'providerNotes': [
        {'id': 'nb', **at(1, '0300'), 'type': 'Newborn examination', 'author': PEDS, 'sections': [
            ['Birth', 'Born 0200 at 39 weeks by spontaneous vaginal birth; Apgar 8 and 9; birth weight 3400 g. Rupture of membranes 4 hours before birth; group B streptococcus negative.'],
            ['Mother', 'First pregnancy; blood group O Rh positive; antibody screen negative.'],
            ['Examination', 'Well newborn. No bruising or cephalohematoma.'],
            ['Plan', 'Routine care; vitamin K and eye ointment given; breastfeeding.'],
        ]},
        {'id': 'jaund', **at(1, '1900'), 'type': 'Progress note', 'author': PEDS, 'sections': [
            ['Called at 1800', 'Jaundice of the face and chest at 16 hours old.'],
            ['Results', 'Total serum bilirubin 150 µmol/L at 16 hours. Newborn group A Rh positive; direct antiglobulin test (DAT) weakly positive.'],
            ['Assessment', 'Jaundice in the first 24 hours from hemolysis: ABO incompatibility (mother O, newborn A). Positive DAT = a neurotoxicity risk factor; above the phototherapy threshold for age.'],
            ['Plan', 'Phototherapy now. Bilirubin, CBC, reticulocytes and smear at 0600. Breastfeed at least 8 times in 24 hours. Weigh daily.'],
        ]},
        {'id': 'event', **at(2, '1045'), 'type': 'Event note', 'author': PEDS, 'sections': [
            ['Called at 1030', 'Bilirubin 262 µmol/L at 32 hours (214 at 28 hours) despite phototherapy; sleepy with a weak suck; no wet diaper for 5.5 hours. Tone, cry and fontanelle normal.'],
            ['Assessment', 'ABO hemolytic disease with bilirubin rising about 12 µmol/L an hour, close to the escalation-of-care level (within 34 µmol/L of the exchange level for age and risk). No signs of acute bilirubin encephalopathy. Poor intake adds to the rise.'],
            ['Plan', 'Intensive phototherapy (add a light pad). IVIG 0.5 g/kg = 1.6 g IV over 2 hours. IV access. Breastfeed every 2–3 hours, then expressed milk or formula 15–30 mL by syringe. Bilirubin every 4 hours (1400, 1800). Crossmatch on hold for a possible exchange transfusion. Neonatology aware.'],
        ]},
    ],

    'nursingNotes': [
        {**at(1, '1830'), 'by': 'Evening nurse', 'text': 'Phototherapy started at 1830 with eye shields and diaper only. Parents told why; the mother is upset that the newborn needs the lights.'},
        {**at(2, '0700'), 'by': NB_NIGHT, 'title': 'Shift report', 'text': 'Situation: 29-hour-old newborn under phototherapy for jaundice from ABO incompatibility (mother O, newborn A, DAT positive). Background: born 0200 Day 1 at 39 weeks, 3400 g; phototherapy since 1830. Assessment: bilirubin 214 µmol/L at 0600 (150 at 16 hours); sleepy, breastfeeding every 3 hours, last at 0700; 1 wet diaper at 0500; vital signs normal. Recommendation: weigh this morning; keep the skin exposed (the mother keeps covering the legs); watch feeds and diapers; next bilirubin at 1000.'},
        {**at(2, '0830'), 'by': PRIMARY, 'role': 'student', 'text': 'Newborn under phototherapy with eye shields and diaper only; a blanket over the legs was removed and the reason explained to the mother. Axillary T 36.9° C, P 144 beats/min, RR 48 breaths/min. Weight 3200 g (−5.9% from birth). Jaundice to the lower abdomen and thighs; sleepy but rouses for care; normal tone and cry; fontanelle flat; mucous membranes moist. Breastfed at 0700 for 12 minutes with a good latch. One wet diaper and one transitional stool since 0200.'},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'text': 'Hard to wake for the 1000 feed; latched 5 minutes with a weak suck. No wet diaper since 0500. Jaundice now to the arms and lower legs. Mucous membranes slightly dry. Rouses with care; normal tone; cry not high-pitched; no arching. T 37.1° C, P 152 beats/min, RR 52 breaths/min. Bilirubin 262 µmol/L at 1000 (214 at 0600).'},
        {**at(2, '1030'), 'by': PRIMARY, 'role': 'student', 'kind': 'sbar', 'title': 'SBAR call to the provider', 'text': 'Situation: the bilirubin is 262 µmol/L at 32 hours, up from 214 at 0600 despite phototherapy, and the newborn is sleepy with a weak suck and no wet diaper since 0500. Background: ABO incompatibility, mother O, newborn A, DAT positive; phototherapy since 1830 yesterday; weight 3200 g (−5.9%). Assessment: jaundice to the arms and lower legs; mucous membranes slightly dry; tone, cry and fontanelle normal; T 37.1° C, P 152 beats/min. I am concerned the bilirubin is rising toward the exchange level. Recommendation: please assess; I am asking about intensive phototherapy, supplements and the next bilirubin. Telephone orders received at 1035, read back and verified.'},
        {**at(2, '1145'), 'by': PRIMARY, 'text': 'Light pad added under the newborn at 1100 with the overhead light (intensive phototherapy). 24 G IV placed in the left hand at 1145 by the nurse; the newborn was comforted with sucrose and skin-to-skin contact afterward.'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'text': 'Axillary T 37.6° C with a second blanket over the newborn under the lights; blanket removed, recheck planned in 30 minutes. P 156 beats/min, RR 54 breaths/min. Breastfed at 1200 for 10 minutes plus 20 mL expressed milk by syringe; wet diaper at 1215. IVIG started at 1230 over 2 hours. The mother asked to hold the newborn for a while: explained that the lights work best with as few breaks as possible, and that holding and breastfeeding happen at feeds.'},
        {**at(2, '1300'), 'by': PRIMARY, 'text': 'Axillary T 37.2° C on recheck.'},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'title': 'Reassessment', 'text': 'More alert. Breastfed at 1500 for 15 minutes with audible swallowing plus 25 mL expressed milk. Two wet diapers and one transitional stool since 1230. Jaundice to the lower abdomen and thighs. T 37.1° C, P 140 beats/min, RR 46 breaths/min. IVIG finished at 1430 without a reaction. Bilirubin 251 µmol/L at 1400.'},
    ],

    'vitals': [
        {**at(1, '1800'), 'by': 'Evening nurse', 't': 36.8, 'p': 138, 'rr': 44},
        {**at(2, '0400'), 'by': NB_NIGHT, 't': 37.0, 'p': 140, 'rr': 46},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 't': 36.9, 'p': 144, 'rr': 48},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 't': 37.1, 'p': 152, 'rr': 52},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 't': 37.6, 'p': 156, 'rr': 54},
        {**at(2, '1300'), 'by': PRIMARY, 't': 37.2, 'p': 148, 'rr': 50},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 't': 37.1, 'p': 140, 'rr': 46},
        {**at(2, '1830'), 'by': PRIMARY, 't': 37.0, 'p': 138, 'rr': 44},
    ],

    'newbornCare': [
        {**at(1, '2200'), 'by': 'Evening nurse', 'feedMethod': 'Breastfeeding', 'feedMinutes': 15, 'feedMl': None, 'feeding': ['Good latch'], 'voids': 1, 'stools': 1,
         'stoolColour': 'Meconium (black, sticky)', 'jaundice': 'Chest and upper abdomen', 'findings': ['Alert when awake', 'Normal tone'], 'photo': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only'], 'comment': ''},
        {**at(2, '0800'), 'by': PRIMARY, 'role': 'student', 'weight': 3200, 'feedMethod': 'Breastfeeding', 'feedMinutes': 12, 'feedMl': None,
         'feeding': ['Good latch', 'Audible swallowing'], 'voids': 1, 'stools': 1, 'stoolColour': 'Transitional (green-brown)', 'jaundice': 'Lower abdomen and thighs',
         'findings': ['Sleepy, rouses for care', 'Normal tone', 'Fontanelle flat and soft', 'Mucous membranes moist', 'Skin intact'],
         'photo': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only', 'Lights and eye shields off only for feeds'], 'comment': 'Blanket over the legs removed; reason explained to the mother.'},
        {**at(2, '1025'), 'by': PRIMARY, 'role': 'student', 'weight': None, 'feedMethod': 'Breastfeeding', 'feedMinutes': 5, 'feedMl': None,
         'feeding': ['Sleepy, hard to wake for feeds', 'Weak suck', 'Fed for less than 10 minutes'], 'voids': 0, 'stools': 0, 'stoolColour': '', 'jaundice': 'Arms and lower legs',
         'findings': ['Sleepy, rouses for care', 'Normal tone', 'Fontanelle flat and soft', 'Mucous membranes dry'],
         'photo': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only', 'Lights at the set distance'], 'comment': 'No wet diaper since 0500.'},
        {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'weight': None, 'feedMethod': 'Breastfeeding plus a supplement', 'feedMinutes': 10, 'feedMl': 20,
         'feeding': [], 'voids': 1, 'stools': 0, 'stoolColour': '', 'jaundice': 'Arms and lower legs',
         'findings': ['Sleepy, rouses for care', 'Normal tone', 'Mucous membranes moist'],
         'photo': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only', 'Light pad under the newborn'], 'comment': 'Second blanket removed; temperature recheck at 1300.'},
        {**at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'weight': None, 'feedMethod': 'Breastfeeding plus a supplement', 'feedMinutes': 15, 'feedMl': 25,
         'feeding': ['Good latch', 'Audible swallowing'], 'voids': 2, 'stools': 1, 'stoolColour': 'Transitional (green-brown)', 'jaundice': 'Lower abdomen and thighs',
         'findings': ['Alert when awake', 'Normal tone', 'Mucous membranes moist', 'Skin intact'],
         'photo': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only', 'Light pad under the newborn'], 'comment': ''},
        {**at(2, '1830'), 'by': PRIMARY, 'weight': None, 'feedMethod': 'Breastfeeding plus a supplement', 'feedMinutes': 15, 'feedMl': 25,
         'feeding': ['Good latch', 'Audible swallowing'], 'voids': 1, 'stools': 0, 'stoolColour': '', 'jaundice': 'Lower abdomen and thighs',
         'findings': ['Alert when awake', 'Normal tone'], 'photo': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only', 'Light pad under the newborn'], 'comment': ''},
    ],

    'orders': [
        {'id': 'o1', **at(1, '0300'), 'type': 'Admission', 'text': 'Admit to the mother-baby unit, Pediatrics service. Rooming-in.'},
        {'id': 'o2', **at(1, '0300'), 'type': 'Nursing', 'text': 'Vital signs (axillary temperature, apical pulse, respirations) every 4 hours. Record feeds, wet diapers and stools. Weigh daily.'},
        {'id': 'o3', **at(1, '0300'), 'type': 'Diet', 'text': 'Breastfeeding on demand, at least 8 times in 24 hours.', 'changes': [{**at(2, '1035'), 'status': 'Changed', 'note': 'Breastfeed every 2–3 hours, then expressed milk or formula 15–30 mL by syringe'}]},
        {'id': 'o4', **at(1, '0300'), 'type': 'Medication', 'text': 'Vitamin K 1 mg IM once; erythromycin eye ointment once.', 'changes': [{**at(1, '0330'), 'status': 'Completed'}]},
        {'id': 'o5', **at(1, '1900'), 'type': 'Nursing', 'text': 'Phototherapy: eye shields, diaper only, lights at the set distance; interrupt only for feeds. Notify for jaundice spreading to the legs, poor feeding, fewer wet diapers, lethargy, high-pitched cry or arching, or T 37.5° C or higher.'},
        {'id': 'o6', **at(1, '1900'), 'type': 'Laboratory', 'text': 'Total serum bilirubin, CBC, reticulocytes and smear at 0600; bilirubin at 1000.', 'changes': [{**at(2, '1020'), 'status': 'Resulted'}]},
        {'id': 'o7', **at(2, '1035'), 'type': 'Nursing', 'mode': 'Telephone order, read back and verified', 'text': 'Intensive phototherapy: add a light pad under the newborn; keep the overhead light; breaks only for feeds.'},
        {'id': 'o8', **at(2, '1035'), 'type': 'Medication', 'mode': 'Telephone order, read back and verified', 'text': 'IVIG 0.5 g/kg = 1.6 g IV over 2 hours. Start a peripheral IV.'},
        {'id': 'o9', **at(2, '1035'), 'type': 'Laboratory', 'mode': 'Telephone order, read back and verified', 'text': 'Total serum bilirubin every 4 hours (1400, 1800). Type and crossmatch; hold for a possible exchange transfusion.', 'changes': [{**at(2, '1820'), 'status': 'Resulted'}]},
    ],

    'mar': [
        {'id': 'm-vitk', 'order': 'o4', 'name': 'Vitamin K (phytonadione)', 'dose': '1 mg', 'route': 'IM', 'kind': 'once',
         'admin': [{**at(1, '0330'), 'by': 'Labour and delivery nurse', 'status': 'Given', 'note': 'Left thigh'}]},
        {'id': 'm-ivig', 'order': 'o8', 'name': 'Immune globulin IV (IVIG)', 'dose': '1.6 g (0.5 g/kg)', 'route': 'IV over 2 hours', 'kind': 'once', 'showLab': 'Total serum bilirubin',
         'admin': [{**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'status': 'Given', 'note': 'Started at 1230 over 2 hours; left hand IV'}]},
    ],

    'sbarResponse': {'provider': PEDS, 'says': 'Thank you, that rise is too fast and it is getting close to where we would escalate. Add a light pad under the baby for intensive phototherapy and keep the breaks to feeds only. Give IVIG 0.5 grams per kilogram, that is 1.6 grams, IV over 2 hours: it slows the hemolysis. Start an IV. Breastfeed every 2 to 3 hours and then give 15 to 30 mL of expressed milk or formula by syringe. Repeat the bilirubin at 1400 and 1800, and send a type and crossmatch in case we need an exchange. Call me right away for a high-pitched cry, arching, poor tone or if the baby will not wake to feed.',
                     'orders': ['o7', 'o8', 'o9']},

    'labs': [
        {'name': 'Total serum bilirubin', 'range': 'Hour-specific (see the nomogram)', 'results': [
            {**at(1, '1800'), 'value': '150 (16 h)', 'flag': 'H'}, {**at(2, '0600'), 'value': '214 (28 h)', 'flag': 'H'}, {**at(2, '1000'), 'value': '262 (32 h)', 'flag': 'H'},
            {**at(2, '1400'), 'value': '251 (36 h)', 'flag': 'H'}, {**at(2, '1800'), 'value': '229 (40 h)', 'flag': 'H'}]},
        {'name': 'Hemoglobin', 'range': 'Newborn: 145–225 g/L', 'results': [{**at(2, '0600'), 'value': '132', 'flag': 'L'}]},
        {'name': 'Reticulocytes', 'range': 'Newborn: 3%–7%', 'results': [{**at(2, '0600'), 'value': '7.8%', 'flag': 'H'}]},
        {'name': 'Blood group (newborn)', 'range': '', 'results': [{**at(1, '1800'), 'value': 'A Rh positive'}]},
        {'name': 'Direct antiglobulin test (DAT)', 'range': 'Negative', 'results': [{**at(1, '1800'), 'value': 'Weakly positive (anti-A)', 'flag': 'H'}]},
        {'name': 'Blood group (mother)', 'range': '', 'results': [{**at(1, '0200'), 'value': 'O Rh positive; antibody screen negative'}]},
        {'name': 'Peripheral blood smear', 'range': '', 'results': [{**at(2, '0600'), 'value': 'Spherocytes; polychromasia'}]},
        {'name': 'Glucose', 'range': '≥ 2.6 mmol/L (newborn)', 'results': [{**at(2, '0600'), 'value': '3.4'}]},
    ],
    'imaging': [],
    'micro': [],
    'infusions': [],
    'io': [],
    'glucose': [],
    'weights': [{**at(1, '0215'), 'by': 'Labour and delivery nurse', 'kg': 3.4, 'note': 'Birth weight'}, {**at(2, '0745'), 'by': PRIMARY, 'kg': 3.2, 'note': '−5.9% from birth'}],
    'lines': [
        {'name': 'Peripheral IV, 24 G, left hand', 'inserted': at(2, '1145'), 'insertedBy': PRIMARY, 'checks': [
            {**at(2, '1230'), 'by': PRIMARY, 'role': 'student', 'text': 'No redness, swelling or pain; flushes easily; dressing dry and intact.'},
            {**at(2, '1600'), 'by': PRIMARY, 'text': 'No redness or swelling; saline lock.'}]},
    ],
    'respiratory': [],
    'riskScores': [],

    'carePlanProblems': [
        'Neonatal hyperbilirubinemia', 'Ineffective breastfeeding', 'Risk for deficient fluid volume', 'Risk for imbalanced body temperature',
        'Risk for injury', 'Deficient knowledge', 'Anxiety', 'Interrupted family processes',
    ],
    'teachingTopics': [
        'Phototherapy and why breaks are short', 'Feeding and counting wet diapers', 'Jaundice signs to watch at home', 'ABO incompatibility in future pregnancies',
        'Follow-up bilirubin check', 'Safe sleep',
    ],
    'carePlans': [
        {'id': 'cp-bili', **at(2, '0845'), 'by': PRIMARY, 'role': 'student', 'problem': 'Neonatal hyperbilirubinemia', 'priority': 1,
         'relatedTo': 'Related to hemolysis of red cells by maternal anti-A antibodies (ABO incompatibility) and an immature liver.',
         'evidence': 'Jaundice at 16 hours, now to the lower abdomen and thighs; bilirubin 150 → 214 µmol/L; DAT positive; spherocytes; Hb 132 g/L.',
         'goal': 'Through the shift, the bilirubin stays below the exchange transfusion level and the newborn shows no signs of acute bilirubin encephalopathy.',
         'interventions': [
             ['Keep phototherapy on with the skin exposed (diaper only) and eye shields on; breaks only for feeds.', 'Light changes bilirubin in the skin into forms the body can excrete; more skin exposed works better.'],
             ['Check how far the jaundice reaches and report the bilirubin results and their rate of rise.', 'A fast rise can need escalation (intensive phototherapy, IVIG, exchange).'],
             ['Support feeds at least 8 times in 24 hours; count wet diapers and stools.', 'Bilirubin leaves mainly in stool; poor intake raises the level.'],
             ['Check axillary temperature every 4 hours and after adding equipment.', 'Lights and extra covers can overheat the newborn; cold stress raises the energy demand.'],
             ['Watch for lethargy, poor suck, low tone, a high-pitched cry or arching.', 'Signs of acute bilirubin encephalopathy need urgent treatment.'],
         ]},
        {'id': 'cp-feed', **at(2, '1600'), 'by': PRIMARY, 'role': 'student', 'problem': 'Ineffective breastfeeding', 'priority': 2,
         'relatedTo': 'Related to a sleepy newborn from hyperbilirubinemia and interruptions for phototherapy.',
         'evidence': 'Latched only 5 minutes with a weak suck at 1000; no wet diaper 0500–1215; weight −5.9% from birth; mucous membranes dry at 1025.',
         'goal': 'By discharge, the newborn breastfeeds effectively at least 8 times in 24 hours, with at least 2 wet diapers on day 2 and at least 3 on day 3, and loses less than 10% of the birth weight.',
         'interventions': [
             ['Wake the newborn for feeds every 2–3 hours (unwrap, diaper change, skin-to-skin).', 'Sleepy jaundiced newborns miss feeds.'],
             ['Give expressed milk or formula by syringe after breastfeeds as ordered.', 'Adds intake without nipple confusion.'],
             ['Help the mother hand-express and pump after feeds.', 'Builds the milk supply.'],
             ['Count wet diapers and stools; weigh daily.', 'Shows whether intake is enough.'],
         ]},
    ],
    'carePlanEvaluations': [
        {'plan': 'cp-bili', **at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'status': 'Met',
         'text': 'Bilirubin peaked at 262 µmol/L at 1000 and fell to 251 at 1400 and 229 at 1800 with intensive phototherapy, IVIG and better feeds; no exchange needed. More alert, normal tone and cry; jaundice back to the lower abdomen and thighs.',
         'next': 'Continue the plan', 'revision': ''},
    ],
    'interprofessional': [
        {**at(2, '1045'), 'by': PEDS, 'discipline': 'Provider', 'communication': 'Discussed by telephone',
         'problem': 'Rising bilirubin in ABO hemolytic disease.', 'goal': 'Bilirubin falling without an exchange transfusion.',
         'plan': 'Intensive phototherapy, IVIG, supplements; bilirubin every 4 hours; neonatology aware.'},
        {**at(2, '1830'), 'by': PRIMARY, 'role': 'student', 'discipline': 'Lactation consultant', 'communication': 'Referral sent',
         'problem': 'Sleepy, jaundiced newborn with short feeds; supplements needed.', 'goal': 'Effective breastfeeding at least 8 times in 24 hours; the mother pumps after feeds.',
         'plan': 'Lactation consultant to see the mother tomorrow morning: latch, waking techniques, hand expression and pumping, plan to stop supplements.'},
    ],
    'teaching': [
        {**at(2, '1700'), 'by': PRIMARY, 'role': 'student', 'topic': 'Jaundice signs to watch at home',
         'learners': ['Parent'], 'readiness': ['Asks questions', 'Wants to learn', 'Anxious'],
         'barriers': 'Both parents tired and worried; kept it short with a handout.',
         'methods': ['Explanation', 'Written handout', 'Teach-back'],
         'content': 'The mother’s group O blood made antibodies that break down the newborn’s group A red cells, so bilirubin builds up faster than the newborn can clear it. It can happen again with another group A or B baby, and there is no injection to prevent it (unlike Rh disease), so tell the next care provider. The lights stay on with breaks only for feeds until the bilirubin is low enough; then a level is checked again after the lights come off. At home: at least 8 feeds a day, wet diapers (6 or more a day by day 5), yellow stools by day 4–5; call or come in for yellow colour spreading to the legs, a baby too sleepy to feed, fewer wet diapers, or a high-pitched cry or stiffness. A follow-up bilirubin and weight check is booked 1–2 days after discharge.',
         'response': ['Teach-back correct'],
         'evaluation': 'The mother said, “If the yellow goes down to the legs, the baby won’t wake to feed, or there are fewer wet diapers, we call right away, and we tell the next doctor about my blood group.” The partner showed the feeding and diaper log.',
         'followUp': 'Repeat before discharge with the discharge bilirubin plan; lactation consultant tomorrow.'},
    ],
    'handoffs': [
        {**at(2, '1845'), 'by': PRIMARY, 'role': 'student', 'format': 'ISBAR', 'to': 'Evening nurse',
         'identify': 'Nursing student with the primary nurse, reporting to the evening nurse on the newborn in 3-12: Baby G., MRN 0044 1093.',
         'situation': '40-hour-old newborn with ABO hemolytic disease (mother O, newborn A, DAT positive) on intensive phototherapy; bilirubin now falling.',
         'background': 'Born 0200 Day 1 at 39 weeks, 3400 g; jaundiced at 16 hours; phototherapy since 1830 Day 1. At 1000 bilirubin 262 µmol/L (rising about 12 µmol/L an hour), sleepy with a weak suck and no wet diaper since 0500. Intensive phototherapy with a light pad from 1100; IVIG 1.6 g IV 1230–1430 without a reaction; supplements after breastfeeds. Hb 132 g/L, reticulocytes 7.8%. Crossmatch held. No allergies.',
         'assessment': 'Bilirubin 251 µmol/L at 1400 and 229 at 1800. At 1830: T 37.0° C, P 138 beats/min, RR 44 breaths/min. Alert when awake; normal tone and cry. Jaundice to the lower abdomen and thighs. Breastfed at 1800 for 15 minutes plus 25 mL expressed milk; 4 wet diapers since 0700. Weight 3200 g this morning (−5.9%). IV in the left hand, saline lock.',
         'recommendation': 'Intensive phototherapy, eye shields, diaper only; breaks for feeds only. Axillary temperature every 4 hours (37.6° C at 1230 with an extra blanket).\nBreastfeed every 2–3 hours plus 15–30 mL by syringe; count diapers; weigh at 0600.\nBilirubin at 2200; call for a rise, lethargy, poor feeding, a high-pitched cry or arching.\nThe parents keep covering the legs; lactation consultant tomorrow.',
         'synthesis': True},
    ],

    'checkpoints': [
        {'id': 'cj1', 'tp': 'tp1', 'title': 'Why is the newborn jaundiced?',
         'intro': 'Compare the newborn’s findings with other causes of jaundice in a newborn.',
         'questions': [{'step': 1, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse reviews the newborn’s findings and compares them with other causes of newborn jaundice. For each pattern of findings, specify the cause it is most consistent with.',
             'matrix': {'firstColumnHeader': 'Pattern of findings', 'columns': ['ABO hemolytic disease', 'Rh hemolytic disease', 'Physiologic jaundice', 'Jaundice from poor milk intake'], 'rows': [
                 {'text': 'Jaundice at 16 hours; mother O, newborn A; DAT weakly positive; spherocytes; mild anemia', 'correctIndex': 0},
                 {'text': 'Mother Rh negative, no Rh immune globulin after a first birth; DAT strongly positive; Hb 95 g/L; enlarged liver and spleen at birth', 'correctIndex': 1},
                 {'text': 'Jaundice first seen on day 3 in a well, feeding newborn; DAT negative; normal Hb', 'correctIndex': 2},
                 {'text': 'Day 4: weight down 12% from birth, 2 wet diapers a day, DAT negative, sodium high', 'correctIndex': 3},
             ]},
             'explanation': '<b>ABO hemolytic disease</b> (this newborn): a group O mother has anti-A and anti-B IgG that cross the placenta and coat the newborn’s group A or B red cells, which the spleen destroys. It can happen in a first pregnancy, is usually milder than Rh disease, and shows a weakly positive DAT and spherocytes. Jaundice in the first 24 hours is never physiologic.<br><br><b>Rh disease:</b> an Rh-negative mother sensitized by an earlier pregnancy; strongly positive DAT, more severe anemia, possibly hydrops. <b>Physiologic jaundice:</b> appears after 24 hours (usually day 2–3) in a well newborn with a negative DAT. <b>Poor intake:</b> too little milk means more bilirubin is reabsorbed from the gut; weight loss, few diapers, dehydration.<br><br><i>Nursing focus:</i> jaundice in the first 24 hours is reported, and the bilirubin is checked; the nurse then watches how far the jaundice spreads (head to toe), how well the newborn feeds and how many wet diapers and stools there are, and for sleepiness, a weak suck or a high-pitched cry, which can be early signs of bilirubin affecting the brain.',
         }}]},
        {'id': 'cj2', 'tp': 'tp2', 'title': 'A change in the newborn',
         'intro': 'The 1000 bilirubin is back and the newborn would not stay awake to feed.',
         'questions': [
             {'step': 2, 'question': {
                 'type': 'dropdown_cloze', 'preamble': '',
                 'stem': 'Complete the following sentence by choosing from the lists of options.',
                 'cloze': {'text': 'The nurse is most concerned that the newborn’s [[drop0]], as shown by [[drop1]] and [[drop2]].', 'dropdowns': [
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'bilirubin is rising toward a dangerous level', 'correct': True},
                         {'text': 'jaundice is physiologic and will settle', 'correct': False},
                         {'text': 'eyes are injured by the light', 'correct': False},
                         {'text': 'temperature is too low under the lights', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'a bilirubin of 262 µmol/L, up 48 in 4 hours despite phototherapy', 'correct': True},
                         {'text': 'a pulse of 152 beats/min', 'correct': False},
                         {'text': 'a weight 5.9% below the birth weight', 'correct': False}]},
                     {'placeholder': 'Select...', 'options': [
                         {'text': 'jaundice spreading to the arms and lower legs', 'correct': True},
                         {'text': 'a flat, soft fontanelle', 'correct': False},
                         {'text': 'a temperature of 37.1° C', 'correct': False}]},
                 ]},
                 'explanation': 'A bilirubin rising about 12 µmol/L an hour despite phototherapy shows ongoing hemolysis; with a positive DAT (a risk factor) the level is close to where care must be escalated. Jaundice spreads from the head down as the level rises. Sleepiness with a weak suck and no wet diaper for 5.5 hours mean poor intake, which also raises the bilirubin, and can be an early sign of bilirubin affecting the brain.<br><br>The pulse and temperature are within normal limits for a newborn. A 5.9% weight loss on day 2 is within the expected range (under 10%). Eye shields are on. Jaundice in the first 24 hours with hemolysis is never physiologic.',
             }},
             {'step': 4, 'question': {
                 'type': 'multiple_choice', 'preamble': '',
                 'stem': 'Which action should the nurse take first?',
                 'options': [
                     {'text': 'Give the newborn 30 mL of sterile water by bottle to flush out the bilirubin.', 'correct': False},
                     {'text': 'Turn off the phototherapy so the newborn can rest and feed longer.', 'correct': False},
                     {'text': 'Notify the provider of the bilirubin, the feeding and the missing wet diapers.', 'correct': True},
                     {'text': 'Wrap the newborn to keep warm and let the newborn sleep until the next feed.', 'correct': False},
                 ],
                 'explanation': 'The rising bilirubin and poor intake need escalation now: intensive phototherapy, IVIG and supplements are medical orders. Water does not lower bilirubin (bilirubin leaves the body mainly in stool) and can cause low sodium. Phototherapy should stay on with breaks only for feeds. Wrapping covers the skin and letting a sleepy newborn sleep misses a feed.',
             }},
         ]},
        {'id': 'cj3', 'tp': 'tp3', 'title': 'Intensive phototherapy',
         'intro': 'The newborn is on intensive phototherapy and IVIG, and the mother would like to hold the newborn.',
         'questions': [{'step': 3, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'For each nursing action, specify whether it is indicated or not indicated for the newborn at this time.',
             'matrix': {'firstColumnHeader': 'Nursing action', 'columns': ['Indicated', 'Not indicated'], 'rows': [
                 {'text': 'Keep the eye shields on while the lights are on', 'correctIndex': 0},
                 {'text': 'Cover the newborn with a blanket from the waist down for warmth', 'correctIndex': 1},
                 {'text': 'Recheck the axillary temperature in 30 minutes', 'correctIndex': 0},
                 {'text': 'Apply lotion to protect the skin from the lights', 'correctIndex': 1},
                 {'text': 'Let the mother hold the newborn out of the lights for an hour', 'correctIndex': 1},
                 {'text': 'Count wet diapers and stools', 'correctIndex': 0},
             ]},
             'explanation': '<b>Indicated:</b> eye shields protect the retinas. A temperature of 37.6° C under the lights with an extra blanket is rechecked after removing the cover. Diapers show whether intake is enough, and bilirubin leaves the body in stool.<br><br><b>Not indicated:</b> covering the skin reduces the light that treats the jaundice. Lotions and oils can cause burns under the lights. With the bilirubin close to the escalation level, breaks are kept to feeds; holding and skin-to-skin contact happen during feeds.',
         }}]},
        {'id': 'cj4', 'tp': 'tp5', 'title': 'End of shift',
         'intro': 'Compare the newborn now with the findings at 1025, before you give the handoff report.',
         'questions': [{'step': 5, 'question': {
             'type': 'matrix_mc', 'preamble': '',
             'stem': 'The nurse compares the newborn’s findings at the end of the shift with the findings at 1025. For each finding, specify whether it shows that the newborn’s condition has improved, not changed or worsened.',
             'matrix': {'firstColumnHeader': 'Finding', 'columns': ['Improved', 'No change', 'Worsened'], 'rows': [
                 {'text': 'Bilirubin 229 µmol/L at 1800 (262 at 1000)', 'correctIndex': 0},
                 {'text': 'Breastfeeds 15 minutes with audible swallowing (5 minutes with a weak suck)', 'correctIndex': 0},
                 {'text': '4 wet diapers since 0700 (none since 0500 at 1025)', 'correctIndex': 0},
                 {'text': 'Jaundice to the lower abdomen and thighs (to the arms and lower legs)', 'correctIndex': 0},
                 {'text': 'Normal tone and cry (normal at 1025)', 'correctIndex': 1},
             ]},
             'explanation': '<b>Improved:</b> intensive phototherapy, IVIG (which slows the antibody-driven hemolysis) and better feeding turned the bilirubin around without an exchange transfusion; the jaundice recedes from the feet upward as the level falls.<br><br><b>No change:</b> tone and cry stayed normal all day: there were no signs of acute bilirubin encephalopathy, which is the outcome the care aimed to prevent. The bilirubin is still checked every 4 hours, as hemolysis can continue for days.',
         }}]},
    ],
}

TASKS = {
    ('vitals', '0800'): 'tp1', ('newbornCare', '0800'): 'tp1', ('nursingNotes', '0830'): 'tp1', ('carePlans', '0845'): 'tp1',
    ('vitals', '1025'): 'tp2', ('newbornCare', '1025'): 'tp2', ('nursingNotes', '1025'): 'tp2', ('nursingNotes', '1030'): 'tp2',
    ('vitals', '1230'): 'tp3', ('newbornCare', '1230'): 'tp3', ('nursingNotes', '1230'): 'tp3', ('mar', 'm-ivig', '1230'): 'tp3', ('lines', '1230'): 'tp3',
    ('vitals', '1600'): 'tp4', ('newbornCare', '1600'): 'tp4', ('nursingNotes', '1600'): 'tp4', ('carePlans', '1600'): 'tp4',
    ('carePlanEvaluations', '1830'): 'tp5', ('interprofessional', '1830'): 'tp5', ('teaching', '1700'): 'tp5', ('handoffs', '1845'): 'tp5',
}
OPTIONAL = set()

SCORING = {
    ('newbornCare', '0800'): {
        'expect': {'Findings': ['Sleepy, rouses for care|Alert when awake', 'Normal tone', 'Mucous membranes moist'],
                   'Phototherapy': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only']},
        'avoid': {'Findings': ['Lethargic, hard to rouse', 'High-pitched cry', 'Arching or stiff', 'Mucous membranes dry']}},
    ('newbornCare', '1025'): {
        'expect': {'Feeding': ['Sleepy, hard to wake for feeds', 'Weak suck|Fed for less than 10 minutes'], 'Findings': ['Normal tone', 'Mucous membranes dry'],
                   'Phototherapy': ['Phototherapy on', 'Eye shields on, eyes closed']},
        'avoid': {'Findings': ['High-pitched cry', 'Arching or stiff', 'Mucous membranes moist'], 'Feeding': ['Good latch']}},
    ('newbornCare', '1230'): {
        'expect': {'Findings': ['Normal tone'], 'Phototherapy': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only', 'Light pad under the newborn']},
        'avoid': {'Findings': ['High-pitched cry', 'Arching or stiff', 'Lethargic, hard to rouse']}},
    ('newbornCare', '1600'): {
        'expect': {'Feeding': ['Audible swallowing'], 'Findings': ['Alert when awake', 'Normal tone', 'Mucous membranes moist'],
                   'Phototherapy': ['Phototherapy on', 'Eye shields on, eyes closed', 'Skin exposed, diaper only']},
        'avoid': {'Findings': ['Mucous membranes dry', 'Lethargic, hard to rouse'], 'Feeding': ['Weak suck']}},
    ('lines', '1230'): {'expect': ['No redness', 'No swelling', 'No pain at the site', 'Flushes easily', 'Dressing dry and intact'],
                        'avoid': ['Redness', 'Swelling', 'Pain at the site', 'Leaking', 'Dressing loose or wet']},
    ('carePlans', '0845'): {'accept': ['Neonatal hyperbilirubinemia', 'Risk for injury'], 'priority': [1]},
    ('carePlans', '1600'): {'accept': ['Ineffective breastfeeding', 'Risk for deficient fluid volume'], 'priority': [1, 2]},
    ('interprofessional', '1830'): {'accept': ['Lactation consultant']},
    ('teaching', '1700'): {'accept': ['Jaundice signs to watch at home', 'Phototherapy and why breaks are short', 'Feeding and counting wet diapers', 'ABO incompatibility in future pregnancies'],
                           'acceptRegex': 'jaundice|bilirubin|photo|diaper|feed', 'learners': ['Parent'], 'methods': ['Teach-back']},
}

finish(scenario, TASKS, SCORING, OPTIONAL)
