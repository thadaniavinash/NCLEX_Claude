"""University of Maryland stand-alone trends and bow-ties (17, hidden, in Others): professional charting (user request, 26 Dec 2026;
see charting_fixes.py). Where the matching case study was corrected earlier (CS4, 19, 20, 21), the same correction is made here.

Answer keys are unchanged. Run once, on the bank as it was before the patch:
python3 drafts/build_maryland_standalone_charting_fixes.py  ->  drafts/maryland_standalone_charting_patch.json
"""
from charting_fixes import Fixer, sec

F = Fixer()
SPLIT = "The long first note is now a short note plus Health History and Physical Assessment tabs. "
NOTES = "The notes are in full sentences. "
SAME = "The other facts and the answers are the same."
X4 = "oriented to person, place, time, and situation"
CREDIT = ("Taken from the Maryland", "Adapted from the Maryland")


def sid(n):
    return f"standalone_1790776801{n:02d}1"


def hx(*p):
    return ("hx_nn_1", "Health History", list(p))


def pa(*p):
    return ("pa_nn_1", "Physical Assessment", list(p))


def replace_tab(iid, tab_id, docs):
    """docs take the place of a tab (an old table or admission note)."""
    tabs = F.item[iid]["screens"][0]["leftContent"]["tabs"]
    i = next(k for k, t in enumerate(tabs) if t["id"] == tab_id)
    tabs[i:i + 1] = [{"id": d, "title": t, "content": "".join(p)} for d, t, p in docs]


def done(iid, note, pairs=(), credit=True):
    F.swap(iid, ([CREDIT] if credit else []) + list(pairs))
    F.notes[iid] = note + ("The credit line now says “Adapted from”. " if credit else "") + SAME


# CS2 trend (tuberculosis)
C = "standalone_1790776800001"
F.notes_tab(C, "nn_1790776800001", [
    (0, "April 25", "The client reports recent extended travel to Asia with a tour group. The client reports coughing, mild fatigue, and loss of appetite since returning 3 weeks ago and rates chest pain "
     "with coughing at 4/10. The client has taken an over-the-counter cough medication with limited results. Lung sounds are diminished bilaterally, with mild crackles in the bases. Weight is 95 kg "
     "(210 lb), and BMI is 30. Vital signs: BP 120/76 mm Hg sitting and 118/72 mm Hg standing, HR 78 beats/min and regular, T 37.8° C orally, RR 20 breaths/min, pulse oximetry reading 95% on room air. "
     "Blood was drawn for laboratory tests, and a chest X-ray was done."),
    (0, "May 25", "The client returned for a follow-up appointment 4 weeks after being diagnosed with a tuberculosis infection. The client reports missing several doses of medication. The client continues to "
     "have a productive cough and reports being tired most days. The client rates pain with the cough at 3/10 but now has new abdominal pain. Vital signs: T 37.1° C, P 80 beats/min, RR 22 breaths/min, "
     "BP 144/88 mm Hg, pulse oximetry reading 95% on room air. The repeat WBC count is 9.0 × 10<sup>9</sup>/L."),
])
done(C, NOTES)

# CS4 trend (lymphedema)
C = sid(4)
F.notes_tab(C, "nn_umd04t", [
    (0, "1000", "The client arrived at the oncology clinic with the client's spouse because of right arm symptoms. The health history and physical assessment were completed, and vital signs were taken. A "
     "Doppler ultrasound of the right arm is pending."),
    (0, "1100", "The Doppler ultrasound shows no evidence of clots."),
    (0, "1130", "The client states, “I'm so glad that I don't have a blood clot, but my arm still hurts a lot and I still don't know what is wrong.” Orders were received for oral acetaminophen, sequential "
     "pneumatic compression, and physical therapy. Acetaminophen was given by mouth with 240 mL of fluids. The right arm was elevated."),
    (0, "1400", "Orders were received for discharge home. The prescriptions were reviewed. Outpatient physical therapy was consulted, and home health nursing was consulted for the sequential pneumatic "
     "compression device. The client states, “I am very concerned about how my arm got like this. I am afraid I won't be able to manage at home.”"),
])
replace_tab(C, "hp_umd04t", [hx(
    sec("Reason for visit", "The client has had weakness, numbness, tingling, and swelling of the right arm for the past 48 hours. The client states, “My right arm aches and feels tight. I am really "
        "worried about what's wrong.”"),
    sec("Cancer history", "The client had a right-sided radical mastectomy with removal of multiple axillary lymph nodes 45 days ago for triple-negative breast cancer. The client finished the first of six "
        "cycles of chemotherapy 10 days ago."),
    sec("Appetite", "The client has had a poor appetite for 9 days."),
    sec("Exposure to illness", "The client has had no known contact with anyone who is sick."),
), pa(
    sec("General", "The client is alert and oriented and appears anxious."),
    sec("Cardiovascular", "The heart rate is regular. The ECG shows sinus tachycardia."),
    sec("Respiratory", "Breath sounds are clear. The client has no cough or dyspnea. The chest X-ray is clear."),
    sec("Gastrointestinal", "The abdomen is soft and nondistended."),
    sec("Skin", "The skin is warm and dry. There is noticeable swelling of the right arm and hand. The mastectomy incision is healed, without drainage."),
    sec("Venous access", "A single-lumen implantable port is present on the left side."),
)])
rows = F.item[C]["screens"][0]["question"]["matrix"]["rows"]
for r in rows:
    r["text"] = {"HR": "Heart rate", "RR": "Respiratory rate"}.get(r["text"], r["text"])
done(C, SPLIT + "The History and Physical table is now the Physical Assessment tab. Amoxicillin was removed from the 1130 orders, as in the CS4 case study (there are no signs of infection). “R”, “L”, “HR”, and "
     "“RR” are written out in the question and flow sheet. ", [("R upper arm", "Right upper arm"), ("L upper arm", "Left upper arm")])

# CS6 bow-tie (myocardial infarction)
C = sid(6)
F.notes_tab(C, "nn_umd06b", [
    (0, "1000", "The client was admitted to the emergency department with chest pain. The health history and physical assessment were completed, and vital signs were taken."),
], [hx(
    sec("Reason for visit", "The client reports crushing sternal pain that radiates down the left arm and is worse with walking. The pain began 2 hours ago while the client was walking outside. The client "
        "also reports shortness of breath with activity."),
    sec("Medications", "The client reports taking a regular aspirin on the way to the hospital."),
), pa(
    sec("Vital signs", "T 37.2° C, HR 110 beats/min, RR 22 breaths/min, BP 160/90 mm Hg, pulse oximetry reading 88% on room air, chest pain 8/10."),
    sec("Weight", "The client reports a weight of 127 kg (280 lb). The body mass index (BMI) is 35."),
)])
done(C, SPLIT, credit=False)

# CS7 trend (compartment syndrome)
C = sid(7)
F.notes_tab(C, "nn_umd07t", [
    (0, "1115", "The neurovascular assessment was completed. Vital signs: BP 82/44 mm Hg, HR 112 beats/min, RR 22 breaths/min, T 37.2° C. The client's pain in the right lower extremity increased to 10/10. "
     "The provider was notified."),
    (0, "1145", "The cast was removed at the bedside. The neurovascular flow sheet was updated."),
    (0, "1245", "Vital signs: BP 116/70 mm Hg, HR 88 beats/min, RR 16 breaths/min, T 37.1° C. The client rates the pain 3/10."),
])
done(C, NOTES + "“Physician” now reads “provider” in the option and the rationale, as in the notes. ", [("physician", "provider")])

# CS9 bow-tie (COPD)
C = sid(9)
F.notes_tab(C, "nn_umd09b", [
    (0, "Day 1 1300", "The client was admitted to the medical-surgical unit from the ED with moderate shortness of breath. The health history and physical assessment were completed, and vital signs were taken. "
     "Blood was drawn for laboratory tests. A chest X-ray and sputum cultures are pending."),
], [hx(
    sec("Reason for visit", "The client reports having “caught a cold” about a week ago, which worsened in the past 3 days with a cough producing rust-colored sputum and a low-grade fever. The client reports "
        "a poor appetite and feeling too tired to eat."),
    sec("Medical history", "The client has had emphysema and chronic bronchitis since age 42. The client states that, until recently, inhalers and proper rest and exercise have minimized the effects of the "
        "disease."),
    sec("Medications", "The client takes fluticasone/salmeterol 250/50 mcg dry powder inhaler 1 inhalation every 12 hours and ipratropium metered-dose inhaler 2 puffs 4 times a day, as well as a “pill for my "
        "high blood pressure, cholesterol, and reflux.”"),
    sec("Immunizations", "The client wants to start the pneumococcal vaccine series but has not felt well enough to leave the house to get it."),
    sec("Social history", "The client smoked 2 packs per day for 25 years (50 pack-years), quit, and started smoking again approximately 6 months ago. The client works at a chemical factory but has been "
        "unable to work for the past few months and is confined to home."),
), pa(
    sec("Vital signs", "T 38.6° C, P 98 beats/min, RR 28 breaths/min, BP 140/52 mm Hg, pulse oximetry reading 85% on 2 L/min of oxygen."),
    sec("General", "The client appears weak and cachectic."),
    sec("Respiratory", "The client has moderate shortness of breath and a productive cough of purulent, rust-colored sputum."),
    sec("Extremities", "There is mild clubbing of the fingers."),
)])
done(C, SPLIT + "He/his was removed. ")

# CS10 bow-tie (pulmonary embolism)
C = sid(10)
F.notes_tab(C, "nn_umd10b", [
    (0, "1520", "<b>Emergency department triage note:</b> The client arrived by ambulance with difficulty breathing, sharp chest pain on inspiration, and a cough that started 2 hours before arrival. Lung sounds "
     "are diminished bilaterally. The client is diaphoretic and tachypneic and is using accessory muscles with inspiration. Vital signs: BP 166/103 mm Hg, HR 122 beats/min, RR 36 breaths/min, T 37.2° C, "
     "pulse oximetry reading 88% on room air. The client was placed in a room immediately. The provider was called to the bedside for a rapid assessment."),
])
done(C, NOTES + "One sentence of the rationale was reworded (“the cardiac rhythm”). ",
     [("Respiratory status and continuous cardiac monitoring are monitored closely.", "The nurse closely monitors the respiratory status and, with continuous cardiac monitoring, the heart rate and rhythm.")])

# CS11 bow-tie (septicemia, hemodialysis)
C = sid(11)
replace_tab(C, "adm_umd11b", [hx(
    sec("Reason for visit", "The client came to the emergency department with shaking chills and reports a maximum temperature of 38.4° C."),
    sec("Medical history", "The client has end-stage renal disease secondary to heroin nephrotoxicity and has been on hemodialysis for approximately 7 months."),
    sec("Allergies", "The client has no known drug allergies."),
), pa(
    sec("Weight", "109.1 kg (240 lb)."),
    sec("Vascular access", "There is an arteriovenous (AV) fistula in the left upper arm with a positive thrill and bruit. The AV fistula is red and inflamed."),
    sec("Specimens", "Blood was sent to the laboratory."),
)])
done(C, "The Admission Note is now a Health History tab and a Physical Assessment tab, in full sentences. ")

# CS12 bow-tie (GERD)
C = sid(12)
F.notes_tab(C, "nn_umd12b", [
    (0, "0345", "The client was admitted to the emergency department with epigastric pain and nausea and vomiting. The client rates the pain at 6/10 and reports that it started 2 hours after eating last night. "
     "The client vomited 3 times before coming to the emergency department. The client reports increased episodes of epigastric pain, intermittent chest pain, and chronic cough over the last several months "
     "and states that the pain interferes with sleep at night. The client reports no diarrhea, current chest pain, or shortness of breath. Vital signs: T 37.1° C, P 90 beats/min, RR 18 breaths/min, BP "
     "130/86 mm Hg, pulse oximetry reading 97% on room air."),
])
done(C, "The note is in full sentences. ")

# CS13 bow-tie (heart failure)
C = sid(13)
F.intro(C, "The nurse is caring for a 68-year-old male client who is admitted to the medical unit from an outpatient clinic.")
F.notes_tab(C, "cn_umd13b", [
    (0, "Day 1 1100", "The client was admitted from the outpatient clinic. The health history and physical assessment were completed, and vital signs were taken."),
])
replace_tab(C, "hp_umd13b", [hx(
    sec("Reason for visit", "The client reports being sent to the hospital by the primary care provider after today's follow-up appointment because of a nagging cough, pink-tinged sputum, and difficulty "
        "“catching” a breath. The client reports sleeping in a recliner because of difficulty breathing when lying down in bed."),
    sec("Other symptoms", "The client reports lack of appetite, thirst, and getting up twice a night to urinate. The client states being “worried” about health."),
    sec("Allergies", "The client has no known drug allergies."),
), pa(
    sec("Neurological", "The client is " + X4 + " and appears anxious."),
    sec("Cardiovascular", "The heart rhythm is regular, with tachycardia. There is 4+ pitting pedal and pretibial edema."),
    sec("Respiratory", "Respirations are unlabored. Crackles are heard in the bases bilaterally."),
    sec("Gastrointestinal", "The abdomen is soft and nontender, with active bowel sounds."),
    sec("Urinary", "The client urinates small amounts of clear yellow urine frequently, with no foul odor."),
    sec("Skin", "The skin is warm, dry, and intact."),
)])
done(C, SPLIT + "The History and Physical table is now the Physical Assessment tab. The introduction now says “male client”, and he/his was removed. The rationale said that the pulse oximetry reading and heart sounds "
     "are stable, but the chart has only one reading and no heart sounds; that sentence was reworded. ",
     [("A indwelling", "An indwelling"),
      ("The pulse oximetry reading and heart sounds are stable.", "The pulse oximetry reading (93% on room air) is only slightly low, and no abnormal heart sounds are charted, so they show the response to "
       "these actions less directly than weight and lung sounds.")])

# CS14 trend (HIV)
C = sid(14)
F.notes_tab(C, "nn_umd14t", [
    (0, "Day 1 1100", "The client was admitted with respiratory distress. The health history and physical assessment were completed, and vital signs were taken. Oxygen and antibiotics were started."),
    (0, "Day 1 1500", "The client is resting in bed and sleeping at intervals. The client has a frequent dry cough. The skin is warm and dry. An IV of 0.9% sodium chloride is infusing in the right arm at 75 mL/hr."),
    (0, "Day 2 0800", "The client is afebrile. The lungs are slightly congested. The client has no shortness of breath and is coughing less frequently. The skin is warm and dry. An IV of 0.9% sodium chloride is "
     "infusing in the right arm at 75 mL/hr."),
], [hx(
    sec("Reason for visit", "The client reports a dry cough, fever, fatigue, and shortness of breath. The symptoms did not improve after 3 days of over-the-counter medications."),
    sec("Medical history", "The client has been HIV positive for 3 years."),
    sec("Medications", "The client has taken antiretroviral medications since the diagnosis of HIV but recently stopped taking them after being laid off from a job."),
), pa(
    sec("Respiratory", "The client is tachypneic, and breathing is slightly labored. The client reports a tight feeling in the chest on deep inspiration."),
)])
done(C, SPLIT + "The rationale called a blood pressure of 138/86 mm Hg “within normal limits”; it now says that the blood pressure has changed little. ",
     [("The blood pressure has been consistently within normal limits.", "The blood pressure has changed little (138/86 mm Hg on day 1 and 134/80 mm Hg on day 2).")])

# CS15 bow-tie (diabetic ketoacidosis)
C = sid(15)
F.notes_tab(C, "nn_umd15b", [
    (0, "1200", "The client was brought to the emergency department by the client's wife because of a change in mental status. The health history and physical assessment were completed, and vital signs were taken."),
    (0, "1215", "The client voided 30 mL of dark amber urine, which was sent for urinalysis. Blood was drawn for a comprehensive metabolic panel, CBC, and ABG. An IV of normal saline was started. Oxygen was started "
     "at 2 L/min by nasal cannula. The capillary glucose is 24.4 mmol/L."),
], [hx(
    sec("Reason for visit", "The client's wife reports that the client woke at 0600 to complete the usual morning routine. At about 1100, the client became unaware of the surroundings, began sweating profusely, "
        "and had slurred speech. This is a change from the client's baseline."),
    sec("Medical history", "The client has type 2 diabetes."),
), pa(
    sec("Weight", "93 kg (205 lb)."),
    sec("Neurological", "The client is awake and alert. The pupils are equal and reactive to light."),
    sec("Respiratory", "Breath sounds are clear. Respirations are deep and rapid, and the breath has a fruity odor."),
    sec("Cardiovascular", "The cardiac monitor shows sinus tachycardia."),
)])
done(C, SPLIT + "He/his was removed. ")

# CS16 bow-tie (hepatic encephalopathy)
C = sid(16)
F.notes_tab(C, "nn_umd16b", [
    (0, "Day 1 1000", "The client was admitted with ascites and confusion, accompanied by the client's sister. The health history and physical assessment were completed, and vital signs were taken. Oxygen was "
     "started at 2 L/min by nasal cannula. Blood was sent to the laboratory."),
], [hx(
    sec("Medical history", "The client has mild hypertension and gastroesophageal reflux disease."),
    sec("Alcohol use", "The client has a 25-year history of alcohol use disorder. The client reports not having had a drink in a few weeks. The client's sister reports a drinking binge a week ago."),
), pa(
    sec("General", "The client appears thin and malnourished. The admission weight is 64.5 kg (142 lb)."),
    sec("Neurological", "The client is oriented to person only. The client is drowsy, dozes off and on, and is somewhat agitated when answering questions."),
    sec("Respiratory", "The client is mildly dyspneic."),
    sec("Abdomen and extremities", "Bulging flanks and peripheral edema are present."),
)])
done(C, SPLIT + "He/his was removed. ")

# CS17 bow-tie (hemorrhagic shock)
C = sid(17)
F.notes_tab(C, "nn_umd17b", [
    (0, "1315", "The client was transferred from the postanesthesia care unit to the surgical unit after a robotic-assisted laparoscopic prostatectomy for early-stage prostate cancer. The client is alert and "
     + X4 + ". Vital signs are normal. There are six small abdominal incisions with 4 × 4 dressings covered by clear dressings, which are dry and intact. The indwelling urinary catheter is draining "
     "light red urine."),
    (0, "1330", "The dressings are dry and intact. The urinary catheter is draining red urine. The patency of the catheter was checked."),
    (0, "1345", "The dressings are dry and intact. Morphine 2 mg IV push was given. The urine is slightly red."),
    (0, "1415", "The client's pain has decreased, but the client is slightly confused. The urine is bright red."),
])
done(C, NOTES)

# CS18 bow-tie (surgical site infection)
C = sid(18)
F.notes_tab(C, "nn_umd18b", [
    (0, "Day 1 1200", "The client was admitted to the surgical unit after surgery. The health history and physical assessment were completed, and vital signs were taken. Blood was sent to the laboratory after surgery."),
    (0, "Day 2 0900", "Vital signs were taken. The client reports feeling “lousy.” The client is alert and " + X4 + ", with full sensation in all extremities. The Jackson-Pratt (JP) drain has 10 mL of "
     "serosanguineous drainage. The surgical dressing is intact, with an area of yellow drainage the size of a quarter. The client rates back pain at 9/10, unrelieved by the oxycodone given at 0700."),
], [hx(
    sec("Surgery", "The client had an L2–L4 laminectomy with placement of a Jackson-Pratt (JP) drain."),
    sec("Medical history", "The client has type 2 diabetes and has had back pain for 10 years that was not relieved by pain medications."),
), pa(
    sec("Neurological", "The client is alert and " + X4 + ". The pupils are 3 mm bilaterally. The client reports no numbness or tingling in the extremities. Strength is 5/5 in all extremities."),
    sec("Surgical site", "The surgical dressing is clean, dry, and intact on arrival. The JP drain had 30 mL of output on arrival to the unit and was emptied."),
    sec("Urinary", "The urinary catheter was removed at about 1100, before arrival to the unit. The client is due to void."),
)])
for t in F.item[C]["screens"][0]["leftContent"]["tabs"]:
    if t["id"] == "pa_nn_1":
        t["title"] = "Physical Assessment (Day 1)"
done(C, SPLIT + "The Physical Assessment tab is marked “Day 1”, because the findings changed on Day 2. ")

# CS19 bow-tie (stroke)
C = sid(19)
F.intro(C, "The nurse in the emergency department is caring for a 26-year-old female client with a sudden onset of lightheadedness and generalized weakness of the left lower and upper extremities.")
F.notes_tab(C, "nn_umd19b", [
    (0, "1100", "The client arrived in the emergency department. The health history and physical assessment were completed. Continuous cardiac monitoring was started per protocol."),
    (0, "1130", "20-gauge IV catheters were placed in the right and left antecubital veins per protocol. Blood was drawn, and the results have been returned."),
], [hx(
    sec("Reason for visit", "The client reports lightheadedness, generalized weakness of the left lower and upper extremities, and a sudden headache after completing a 4-km sprint. The client reports that the "
        "symptoms began at about 0900."),
    sec("Other symptoms", "The client reports some nausea but no vomiting. The client also reports increasing numbness of the left side and of the left upper and lower extremities."),
    sec("Self-care", "The client thought that the cause was dehydration from exercise and drank about 1 L of water. The client took 500 mg of acetaminophen for pain, with no improvement."),
    sec("Medical and surgical history", "The client has no significant medical or surgical history."),
    sec("Medications", "The client takes an oral combined hormonal contraceptive."),
    sec("Social history", "The client occasionally drinks 3–4 glasses of wine a week and vapes with e-cigarettes daily."),
), pa(
    sec("Vital signs", "The heart rate is 99 beats/min, the blood pressure is 160/100 mm Hg, and the pulse oximetry reading is 91% on room air."),
    sec("Neurological", "The client is awake and alert and is able to express needs."),
    sec("Gastrointestinal", "The abdomen is soft, with bowel sounds in all quadrants."),
    sec("Urinary", "The client is voiding clear yellow urine."),
)])
done(C, SPLIT + "The introduction now says that the nurse is caring for the client. She/her was removed. Hematocrit 0.55 → 0.40 L/L (0.55 did not fit a hemoglobin of 130 g/L) and platelets 500 → 250 × 10⁹/L, "
     "as in the CS19 case study. ", [("0.55 L/L", "0.40 L/L"), ("500 &times; 10", "250 &times; 10")], credit=False)

# CS20 bow-tie (tension pneumothorax)
C = sid(20)
F.intro(C, "The nurse in the ICU is caring for a 58-year-old female client who was admitted with fractured ribs after a severe motor vehicle collision.")
F.notes_tab(C, "nn_umd20", [
    (0, "1500", "The physical assessment was completed, and vital signs were taken. An IV of 0.9% sodium chloride was started at 100 mL/hr in the left arm. Oxygen was started at 4 L/min by nasal cannula."),
    (0, "1530", "The client has increasing shortness of breath and labored breathing. The client is tachycardic, and the blood pressure is dropping. The jugular veins are distended. The client is stuporous. "
     "Tracheal deviation was noted."),
], [pa(
    sec("Neurological", "The client is lethargic but easy to arouse."),
    sec("Respiratory", "The client has difficulty breathing. Breath sounds are absent on the anterior and posterior left lower chest wall. Chest movement is asymmetrical, with less movement on the left side."),
    sec("Pain", "The client reports chest pain that increases to 5/10 with inspiration."),
    sec("Skin", "There is cyanosis of the lips and fingertips. There is bruising on the anterior chest from the seat belt."),
)])
done(C, "The first note is now a short note plus a Physical Assessment tab. The introduction now says that the nurse is caring for the client. “Muffled heart sounds” (a sign of cardiac tamponade, one of the wrong "
     "choices) is now “The jugular veins are distended”, as in the CS20 case study. ")

# CS21 bow-tie (thyroid storm)
C = sid(21)
F.intro(C, "The nurse in the emergency department is caring for a 32-year-old female client with a history of hyperthyroidism who was brought in by the client's spouse.")
F.notes_tab(C, "nn_umd21b", [
    (0, "0900", "The client was placed in a treatment room directly from triage and is accompanied by the client's spouse. The health history and physical assessment were completed, and vital signs were taken."),
], [hx(
    sec("Reason for visit", "The client reports shortness of breath and palpitations. The client reports no pain."),
    sec("Past week", "The client reports excessive hunger and thirst that are not relieved by eating and drinking and an unexpected weight loss of about 4 kg (9 lb)."),
    sec("Medical history", "The client has hyperthyroidism."),
), pa(
    sec("Neurological", "The client is alert and " + X4 + " and appears restless, anxious, and fatigued."),
    sec("Skin", "The skin is flushed and hot to the touch."),
    sec("Eyes", "Both eyes protrude. The client states that this is a change from the client's baseline and that the eyes feel “very dry.”"),
    sec("Respiratory", "Lung sounds are clear. The client has no cough but has intermittent and worsening dyspnea."),
    sec("Cardiovascular", "S1 and S2 are normal. Bilateral pulses are 2–3+."),
    sec("Gastrointestinal", "Bowel sounds are hyperactive in all 4 quadrants."),
)])
done(C, SPLIT + "The introduction now says that the nurse is caring for the client. TSH 0.27 → < 0.01 mU/L (suppressed, as expected in thyroid storm), as in the CS21 case study. ",
     [("0.27 mU/L", "&lt; 0.01 mU/L")])

F.finish("maryland_standalone_charting_patch.json", "2026-12-26T20:30:00.000Z")
