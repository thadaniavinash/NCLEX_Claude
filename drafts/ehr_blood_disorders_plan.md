# Simulated EHR: blood disorders scenarios (NURS 1021 Unit 1), plan

Twelve scenarios (four for DIC, user request Dec 2026: sepsis, obstetric, post-surgical, transfusion reaction; one for each other disorder), each a different client and story from the matching NURS 1021 Unit 1 case
study, so students meet the disorder twice from different angles. Every scenario follows the pneumonia
pattern: a 12-hour day shift (0700–1900, Day 2 of the admission unless noted), five time points with a change in
the client, an SBAR call, a reassessment and an end-of-shift handoff (ISBAR); the student's charting tasks
are the answer key; four clinical judgment checkpoints (recognize, analyze/prioritize, generate solutions/take
action, evaluate). All are written with `draft: true` and an `authorReview` note for clinician review.

**Anemias as differential diagnoses**: each anemia scenario (aplastic, CKD, megaloblastic, iron deficiency,
thalassemia, sickle cell) has one checkpoint that sets its own client's results against the other anemias
(matrix: MCV, reticulocytes, ferritin, B12/folate, bilirubin/LDH, neutrophils and platelets → which anemia fits).

| # | Scenario (id) | Client and setting | The change during the shift | Different from the case study |
|---|---|---|---|---|
| 1 | Hemophilia A, muscle bleed (`hemophilia-iliopsoas-bleed`) **written** | 27-year-old, severe hemophilia A, medical unit, factor VIII every 8 h | Expanding right iliopsoas bleed compresses the femoral nerve (numb thigh, weaker knee extension, P up, Hb down) → SBAR → STAT factor VIII | Case study: knee hemarthrosis and head injury in the ED |
| 2a | DIC in sepsis (`dic-sepsis-cholangitis`) **written** | 66-year-old, acute cholangitis with gram-negative bacteremia, medical unit, waiting for ERCP | Bleeding gums, IV and venipuncture sites, petechiae, red-tinged urine, dusky fingertips, BP 88/52, confusion; platelets 41, fibrinogen 1.3, D-dimer 9800 → SBAR → bolus, platelets (transfusion record), cryoprecipitate, plasma, ERCP drainage | Case study: DIC in septic shock from pyelonephritis |
| 2b | DIC after placental abruption (`dic-placental-abruption`) **written** | 31-year-old, morning after an emergency cesarean at 34 weeks for abruption, postpartum unit | Boggy uterus, 650 mL of blood that does not clot in 15 minutes, oozing incision and IV site, fibrinogen 1.2 → fundal massage, SBAR, massive hemorrhage protocol (red cell record), misoprostol; no tranexamic acid (>3 h after birth) | (user request: four DIC scenarios) |
| 2c | DIC after bowel surgery (`dic-postop-bowel-surgery`) **written** | 61-year-old, postoperative day 2 after a Hartmann procedure for fecal peritonitis; heparin put on hold | Bright red drain output, oozing incision and stoma, hematuria, mottled fingers; DIC vs HIT checkpoint; frozen plasma record | |
| 2d | DIC after a hemolytic transfusion reaction (`dic-hemolytic-transfusion-reaction`) **written** | 58-year-old, day 1 after a hip replacement, Hb 74; group and screen labelled away from the bedside (wrong blood in tube) | Group A red cells to a group O client: chills, fever, back pain, sense of doom, hypotension, dark urine at 15 minutes → stop, reaction record, SBAR; then DIC and kidney injury risk | |
| 3 | Aplastic anemia, transfusion reaction (`aplastic-anemia-transfusion`) **written** | 22-year-old, severe aplastic anemia awaiting a sibling stem cell transplant; neutropenic and bleeding precautions | Fever and chills 20 minutes into a red cell transfusion (febrile non-hemolytic reaction: stop, assess, report); epistaxis with platelets 9 × 10⁹/L | Case study: benzene exposure, neutropenic fever, ATG |
| 4 | Anemia of CKD on hemodialysis (`ckd-anemia-taco`) **written** | 67-year-old on hemodialysis, admitted with fatigue and dyspnea on exertion, Hb 71 g/L | Red cell transfusion on a non-dialysis day → crackles, SpO₂ falls, BP rises (transfusion-associated circulatory overload) | Case study: CKD stage 4 not on dialysis, darbepoetin |
| 5 | Megaloblastic anemia (`megaloblastic-anemia-alcohol`) **written** | 54-year-old with alcohol use disorder, macrocytic anemia, glossitis, unsteady gait; B12 and folate both pending at first | Folate low, B12 borderline: the order sequence (B12 before or with folic acid, thiamine), fall risk, nutrition | Case study: pernicious anemia with neurologic signs |
| 6 | Iron deficiency from GI blood loss (`iron-deficiency-gi-bleed`) **written** | 72-year-old on daily naproxen for arthritis, dizziness and a near-faint, Hb 68 g/L, microcytic, low ferritin | Orthostatic drop and black stool → transfusion, IV iron, endoscopy preparation | Case study: heavy menstrual bleeding and a vegan diet |
| 7 | Beta-thalassemia major, transfusion day (`thalassemia-transfusion-day`) **written** | 19-year-old, transfusion every 3–4 weeks, deferasirox | Hives and itching during the transfusion (allergic reaction: stop, antihistamine, resume per order); chelation adherence, endocrine and fertility worries | Case study: cardiac iron overload and heart failure |
| 8 | Sickle cell disease, aplastic crisis (`sickle-cell-aplastic-crisis`) **written** | 24-year-old with HbSS whose child has “slapped cheek” (parvovirus B19); pain crisis plus a sudden fall in Hb with reticulocytes < 1% | Recognize aplastic crisis (not hemolysis), droplet precautions, transfusion; timely analgesia, fluids, incentive spirometry | Case study: VOC, priapism, acute chest syndrome, PCA |
| 9 | ABO hemolytic disease of the newborn (`hdn-abo-phototherapy`) **written** | Newborn, 30 hours old, mother O, newborn A, direct antiglobulin test positive, under phototherapy | Bilirubin rising toward the exchange line; feeding, diapers, hydration, phototherapy safety, parent teaching | Case study: Rh disease, second-born, exchange transfusion |

## EHR additions these scenarios need

1. **Blood disorder findings in the assessment form** (done with scenario 1): headache, dizziness, numbness or
   tingling; bleeding gums, sore smooth tongue, black or bloody stool; blood in urine; a Musculoskeletal system;
   jaundice, bruising, petechiae, oozing at puncture sites; joint, bone or limb, back, abdominal and groin pain.
2. **Blood transfusion record** (done with scenario 2a, `ehr/js/transfusion.js`; scenarios 2a–2d, 3, 4, 6, 7, 8): product and unit number, consent, two-person
   check at the bedside, vital signs before, at 15 minutes and at the end, rate, volume given, and reaction
   (none / signs / actions taken: stop, keep the line open with 0.9% sodium chloride, notify, return the bag).
   Scored like the MAR.
3. **Newborn charting** (scenario 9): weight in grams, newborn vital signs (no blood pressure), feeds and
   diapers instead of I&O by mL, transcutaneous and serum bilirubin, phototherapy checks (eye shields, distance,
   skin exposure, temperature), no Morse or Braden (a newborn pressure injury scale is optional).

## Order of work

Scenario 1 now (for your review as the model for the rest); then the transfusion record with scenarios 3, 4 and
7 (one reaction each: febrile, circulatory overload, allergic); then 2, 6, 8 and 5; then the newborn charting
with scenario 9.
