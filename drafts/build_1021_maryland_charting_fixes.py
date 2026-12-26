"""University of Maryland case studies in NURS 1021 (CS1, 2, 3, 6, 8 to 14, 16, 17, 20): professional charting (user request, 26 Dec 2026;
see charting_fixes.py). CS10 was already in this style: only its credit line and "R" change.

Clinical facts, times and answer keys are unchanged. Run once, on the bank as it was before the patch:
python3 drafts/build_1021_maryland_charting_fixes.py  ->  drafts/1021_maryland_charting_patch.json
"""
import re
from charting_fixes import Fixer, note_rows, sec

F = Fixer()
SPLIT = "The first note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes are in full sentences. "
NOTES = "The notes are in full sentences. "
SAME = "The other facts and the answers are the same."
X4 = "oriented to person, place, time, and situation"
X3 = "oriented to person, place, and time"


def cid(n):
    return f"case_17907768000{n:02d}"


def both(hx, pa):
    return [("hx_nn_1", "Health History", hx), ("pa_nn_1", "Physical Assessment", pa)]


def tab(iid, tab_id, content, title=None):
    for s in F.item[iid]["screens"]:
        for t in s["leftContent"]["tabs"]:
            if t["id"] == tab_id:
                t["content"], t["title"] = content, title or t["title"]


def done(iid, note, pairs=()):
    F.swap(iid, [("Taken from the Maryland", "Adapted from the Maryland"), *pairs])
    F.notes[iid] = note + "The credit line now says “Adapted from”. " + SAME


# ------------------------------------------------------------------ CS1 (asthma)
C = "case_1780591712513"
F.item[C]["screens"][0]["leftContent"]["intro"] = F.item[C]["screens"][1]["leftContent"]["intro"]  # Word markup removed
F.intro(C, "The nurse in the emergency department is caring for a 23-year-old male client with acute onset of shortness of breath.")
F.notes_tab(C, "nn_1780591712513", [
    (0, "1100", "The client was admitted to the emergency department. The health history was completed."),
    (0, "1115", "The physical assessment was completed, and vital signs were taken. Blood was drawn for laboratory tests. A chest X-ray was ordered."),
    (5, "1330", "The client states that the shortness of breath and chest tightness have resolved. The client speaks in full sentences and sits comfortably. Breath "
     "sounds are clear, with no wheezing. RR 18 breaths/min, P 88 beats/min, pulse oximetry reading 98% on room air."),
], both([
    sec("Reason for visit", "The client reports shortness of breath and chest tightness that have progressively worsened over the past 2 to 3 days. The client reports "
        "feeling fatigued and having a dry cough at night. The client reports no fever or vomiting."),
    sec("Medical history", "The client has seasonal allergies."),
    sec("Social history", "The client does not smoke. The client lives at home with the client's mother, who currently smokes."),
], [
    sec("Respiratory", "Audible expiratory wheezing is heard throughout the lung fields bilaterally. The respiratory rate is increased. The client sits upright, leaning "
        "forward with hands on the knees (tripod position), and speaks only a few words between breaths. The trachea is midline."),
    sec("Chest wall", "The chest wall is symmetrical, with no deformity, and is tender on palpation."),
    sec("Skin and circulation", "The skin is warm to the touch. Capillary refill is less than 3 seconds."),
]))
F.swap(C, [("Administer 2L of oxygen for pulse oximetry < 93% as needed", "Administer oxygen at 2 L/min as needed for a pulse oximetry reading below 93%"),
           ("Administer 2L of oxygen by nasal cannula", "Administer oxygen at 2 L/min by nasal cannula"), ("Instruct client on home meds", "Instruct client on home "
                                                                                                     "medications")])
F.notes[C] = (SPLIT + "The introduction now says that the nurse is caring for the client. “2L of oxygen” now reads “oxygen at 2 L/min” in the options. " + SAME)

# ------------------------------------------------------------------ CS2 (tuberculosis)
C = "case_1790769567553"
F.notes_tab(C, "nn_1790769567553", [
    (0, "1000", "The client reports recent extended travel to Asia with a tour group. The client reports coughing, mild fatigue, and loss of appetite since returning 3 "
     "weeks ago and rates chest pain with coughing at 4/10. The client has taken an over-the-counter cough medication with limited results. Lung sounds are diminished "
     "bilaterally, with crackles in the bases."),
    (2, "1100", "A chest X-ray was done, and blood was drawn for laboratory tests."),
])
tab(C, "progress_1790769567553", "<p>The client returned for a follow-up appointment 4 weeks after being diagnosed with a tuberculosis infection. The client reports missing "
    "several doses of medication. The client continues to have a productive cough and reports being tired most days. The client rates pain with the cough at 3/10. The "
    "lungs are clear, with a few scattered crackles. Vital signs: T 37.1° C, P 80 beats/min, RR 22 breaths/min, BP 144/88 mm Hg, pulse oximetry reading 95% on room air. "
    "The repeat WBC count is 9.0 × 10<sup>9</sup>/L. The chest X-ray shows a mild pleural effusion in the right base.</p>")
done(C, NOTES + "“She” was removed from an option on screen 4.\nTo decide: screen 2 has the row “Client is overweight” (not associated), but the chart gives no weight or "
     "BMI. I did not make one up. ", [("Alert the client's family that she has tuberculosis", "Alert the client's family that the client has tuberculosis")])

# ------------------------------------------------------------------ CS3 (respiratory failure)
C = "case_1790776800002"
F.notes_tab(C, "nn_1790776800002", [
    (0, "0900", "The client was admitted to the ICU in respiratory distress. The pulse oximetry reading was 83% on room air, and there was minimal response to high-flow "
     "oxygen. The physical assessment was completed, and vital signs were taken."),
    (3, "0930", "The client was intubated with a #6 endotracheal tube and placed on assist-control mechanical ventilation: rate 14, PEEP 5 cm H<sub>2</sub>O, "
     "FiO<sub>2</sub> 60%. Vital signs: T 37.7° C, HR 110 beats/min, RR 14 breaths/min, BP 180/90 mm Hg, pulse oximetry reading 96% on FiO<sub>2</sub> 60%. The client is "
     "restless."),
    (5, "1000", "A chest X-ray was obtained. An IV line was placed, and midazolam was given. The ECG shows sinus tachycardia. Vital signs: T 37.7° C, HR 100 beats/min, RR 14 "
     "breaths/min, BP 150/70 mm Hg, pulse oximetry reading 93% on FiO<sub>2</sub> 60%. The client is drowsy, with a score of −1 on the sedation scale."),
], [("pa_nn_1", "Physical Assessment", [
    sec("Vital signs", "T 37.7° C, HR 110 beats/min, RR 30 breaths/min, BP 168/90 mm Hg, pulse oximetry reading 87% on 100% non-rebreather mask, pain 0/10."),
    sec("Respiratory", "Crackles are heard bilaterally in the lower lobes. Breath sounds are diminished in the right middle lobe."),
    sec("Cardiovascular", "S1 and S2 are heard."),
    sec("Gastrointestinal", "Bowel sounds are present in all 4 quadrants."),
    sec("Skin", "The skin is warm, dry, and intact."),
])])
n = 0
for s in F.item[C]["screens"]:
    for t in s["leftContent"]["tabs"]:
        if t["id"] == "labs_1790776800002" and "SaO<sub>2</sub>" in t["content"]:
            t["content"], k = re.subn(r"(SaO<sub>2</sub>(?:(?!</tr>).)*>)96%", r"\g<1>87%", t["content"], flags=re.S)
            n += k
assert n == 2, n
done(C, "The first note is now a short note plus a Physical Assessment tab (on every screen); the other notes are in full sentences. "
     "\nLaboratory Results, screens 5 and 6: the 0900 SaO₂ was 96%, although the pulse oximetry reading at 0900 was 87% and the PaO₂ 62 mm Hg. It is now 87%; please check. ")

# ------------------------------------------------------------------ CS6 (STEMI)
C = cid(6)
F.notes_tab(C, "nn_umd06", [
    (0, "1000", "The client was admitted to the emergency department with chest pain. The health history and physical assessment were completed, and vital signs were taken. The "
     "unit chest pain protocol was started. Oxygen was applied, and nitroglycerin was given. A peripheral IV line was placed in the client's left arm. Morphine was given. Blood was "
     "drawn for laboratory tests. This hospital has no cardiac catheterization laboratory, so fibrinolysis is the reperfusion plan."),
    (5, "1025", "The orders were received. Tenecteplase was given."),
    (5, "1030", "Vital signs: T 37.2° C, HR 120 beats/min, RR 22 breaths/min, BP 150/85 mm Hg, pulse oximetry reading 95% on 2 L/min of oxygen via nasal cannula, pain 6/10."),
], both([
    sec("Reason for visit", "The client reports crushing sternal pain that radiates down the left arm and is worse with walking. The pain began 2 hours ago while the client was "
        "walking outside. The client also reports shortness of breath with activity."),
    sec("Medications", "The client reports taking a regular aspirin on the way to the hospital."),
], [
    sec("Vital signs", "T 37.2° C, HR 110 beats/min, RR 22 breaths/min, BP 160/90 mm Hg, pulse oximetry reading 88% on room air, chest pain 8/10."),
    sec("Weight", "The client reports a weight of 127 kg (280 lb). The body mass index (BMI) is 35."),
]))
done(C, SPLIT)

# ------------------------------------------------------------------ CS8 (COPD I)
C = cid(8)
F.notes_tab(C, "nn_umd08", [
    (0, "1000", "The client arrived in the emergency department with worsening shortness of breath. The health history and physical assessment were completed, and vital signs were "
     "taken."),
    (4, "1015", "The client has increasing dyspnea, prefers to sit up in the chair, and is requesting the “rescue inhaler.” The provider was notified. Oxygen was started at 1 L/min by "
     "nasal cannula and titrated to a pulse oximetry reading of 88–92%. An IV line was started. An ipratropium bromide and albuterol nebulizer treatment was started."),
    (5, "1045", "The ipratropium bromide and albuterol nebulizer treatment and the IV methylprednisolone were completed. The client was assisted onto the bed and placed in high-Fowler's "
     "position. Coarse crackles are heard in the upper and lower lung fields bilaterally, with no expiratory wheezing. The client continues to report “severe” shortness of breath."),
], both([
    sec("Reason for visit", "The client reports shortness of breath that has worsened over the past week, a strong productive cough with green-tinged sputum, and fatigue."),
    sec("Medical history", "The client has chronic obstructive pulmonary disease (emphysema)."),
    sec("Medications", "The client has been using the “relief” inhaler at home, with no relief of symptoms."),
    sec("Social history", "The client lives independently at home and smokes approximately 1 pack of cigarettes per day."),
], [
    sec("Neurological", "The client is alert and " + X4 + "."),
    sec("Respiratory", "Coarse crackles are heard in the lower lung fields bilaterally, with an expiratory wheeze. The client has a barrel chest and is using accessory muscles. The client "
        "states that there is “less room” to take a deep breath."),
    sec("Mobility", "The client is ambulatory."),
]))
done(C, SPLIT)

# ------------------------------------------------------------------ CS9 (COPD II, pneumonia)
C = cid(9)
F.notes_tab(C, "nn_umd09", [
    (0, "Day 1 1300", "The client was admitted to the medical-surgical unit from the ED with moderate shortness of breath. The health history and physical assessment were completed, and "
     "vital signs were taken. Blood was drawn for laboratory tests. A chest X-ray and sputum cultures are pending."),
    (2, "Day 1 1315", "The chest X-ray results were received. The provider was notified of the client's status. Oxygen was increased to 35% via Venturi mask."),
    (4, "Day 1 1400", "The respiratory rate is 21 breaths/min, and the pulse oximetry reading is now 87%. The client reports mild shortness of breath with exertion and is resting "
     "comfortably in bed."),
    (4, "Day 2 0900", "The temperature is 37.1° C after a dose of acetaminophen, two doses of IV antibiotic, and IV methylprednisolone. The respiratory rate is 18 breaths/min, and the "
     "pulse oximetry reading is 92% on 2 L/min of oxygen via nasal cannula. Arterial blood gases were checked this morning. The client reports no shortness of breath, is sitting up in "
     "the chair, and ate 75% of breakfast. Orders were received to discharge the client this afternoon."),
], both([
    sec("Reason for visit", "The client reports having “caught a cold” about a week ago, which worsened in the past 3 days with a cough producing rust-colored sputum and a low-grade "
        "fever. The client reports a poor appetite and feeling too tired to eat."),
    sec("Medical history", "The client has had emphysema and chronic bronchitis since age 42. The client states that, until recently, inhalers and proper rest and exercise have minimized "
        "the effects of the disease."),
    sec("Medications", "The client takes fluticasone/salmeterol 250/25 mcg metered-dose inhaler 2 puffs every 12 hours and ipratropium metered-dose inhaler 2 puffs 4 times a day, as well as "
        "a “pill for my high blood pressure, cholesterol, and reflux.”"),
    sec("Immunizations", "The client wants to start the pneumococcal vaccine series but has not felt well enough to leave the house to get it."),
    sec("Social history", "The client smoked 2 packs per day for 25 years (50 pack-years), quit, and started smoking again approximately 6 months ago. The client works at a chemical factory "
        "but has been unable to work for the past few months and is confined to home."),
], [
    sec("Vital signs", "T 38.6° C, P 98 beats/min, RR 28 breaths/min, BP 140/52 mm Hg, pulse oximetry reading 85% on 2 L/min of oxygen."),
    sec("General", "The client appears weak and cachectic."),
    sec("Respiratory", "The client has moderate shortness of breath and a productive cough of purulent, rust-colored sputum."),
    sec("Extremities", "There is mild clubbing of the fingers."),
]))
end = "Oxygen was increased to 35% via Venturi mask."
for s in F.item[C]["screens"][3:]:
    t = next(t for t in s["leftContent"]["tabs"] if t["id"] == "nn_umd09")
    assert t["content"].count(end) == 1
    t["content"] = t["content"].replace(end, end + " Sputum cultures were obtained.")
done(C, SPLIT + "He/his was removed. ", [
    ("His job at a chemical factory (inhaled irritants affecting lung function) and his smoking history", "The client's job at a chemical factory (inhaled irritants affecting lung "
     "function) and smoking history"),
    ("symptoms of his pneumonia and COPD exacerbation", "symptoms of the pneumonia and COPD exacerbation"), ("relates to his pneumonia risk", "relates to the risk of pneumonia"),
    ("contraindicated by his allergy", "contraindicated by the client's allergy")])

# ------------------------------------------------------------------ CS10 (DVT II): already in this style
C = cid(10)
done(C, "The Nurses' Notes were already in this style. “R lower extremity” is written out as “right lower extremity” in the options of screen 1. ",
     [("motion of R lower", "motion of right lower"), ("sensation of R lower", "sensation of right lower")])

# ------------------------------------------------------------------ CS11 (ESRD, peritonitis)
C = cid(11)
tab(C, "adm_umd11", "".join([
    sec("Reason for visit", "The client developed fever, vomiting, and abdominal pain 1 day ago."),
    sec("Medical history", "The client was diagnosed with chronic glomerulonephritis 5 years ago. Chronic kidney disease progressed to end-stage renal disease (ESRD) over the last year. "
        "Automated peritoneal dialysis was started 6 months ago."),
    sec("Allergies", "The client has no known drug allergies."),
]), "Health History")
for s in F.item[C]["screens"]:
    tabs = s["leftContent"]["tabs"]
    i = next(k for k, t in enumerate(tabs) if t["id"] == "adm_umd11")
    tabs.insert(i + 1, {"id": "pa_nn_1", "title": "Physical Assessment", "content": "".join([
        sec("Vital signs", "T 39.1° C, HR 104 beats/min, RR 16 breaths/min, BP 145/87 mm Hg."),
        sec("Weight", "66.8 kg (147 lb)."),
        sec("Gastrointestinal", "There is periumbilical tenderness with guarding and rebound tenderness."),
        sec("Peritoneal dialysis catheter", "There is erythema and creamy yellow exudate around the exit site. The dialysate effluent is cloudy and yellow."),
        sec("Specimens", "A peritoneal effluent culture was obtained. Blood was sent to the laboratory."),
    ])})
done(C, "The Admission Note is now two tabs, Health History and Physical Assessment, in full sentences. ")

# ------------------------------------------------------------------ CS12 (GERD)
C = cid(12)
text = ("The client was admitted to the emergency department with {0:epigastric pain} and {1:nausea and vomiting}. The client rates the pain at 6/10 and reports that it started 2 hours "
        "after eating last night. The client vomited 3 times before coming to the emergency department. The client reports increased episodes of epigastric pain, {2:intermittent chest pain}, "
        "and {3:chronic cough} over the last several months and states that the pain interferes with sleep at night. The client reports no diarrhea, current chest pain, or shortness of breath. "
        "Vital signs: {4:T 37.1° C, P 90 beats/min, RR 18 breaths/min, BP 130/86 mm Hg}, pulse oximetry reading 97% on room air.")
F.passage(C, [("nn_umd12", "Nurses' Notes", [note_rows([("0345", text)])])])
F.notes_tab(C, "nn_umd12", [
    (0, "0345", re.sub(r"\{\d:([^}]*)\}", r"\1", text)),
    (4, "0415", "An IV line was placed, and 0.9% sodium chloride was started at 100 mL/hr. Pantoprazole 40 mg and ondansetron 4 mg were given IV. The 12-lead ECG shows normal sinus rhythm. "
     "The troponin is within normal limits. Blood was drawn for laboratory tests."),
    (5, "0445", "The client rates the pain at 1/10 and reports no nausea or vomiting. Potassium replacement was started per protocol. The client was taught about diet, positioning after eating, "
     "and weight management."),
])
tab(C, "pn_umd12", "<p>The working diagnosis is probable gastroesophageal reflux disease.</p>")
done(C, NOTES + "The passage students highlight on screen 1 matches the new note, with the same phrases, answers and reasons. “Him” was removed. ",
     [("pain that keeps him awake at night", "pain that interferes with sleep at night")])

# ------------------------------------------------------------------ CS13 (heart failure)
C = cid(13)
F.notes_tab(C, "cn_umd13", [
    (0, "Day 1 1000", "The client came for a routine clinic appointment. The health history and physical assessment were completed, and vital signs were taken."),
    (4, "Day 1 1030", "Orders were received to discontinue digoxin and begin sacubitril/valsartan 49/51 mg PO twice daily, with a nutrition/dietitian consult. The client is to begin a "
     "low-sodium diet and a fluid restriction of 1500 mL/24 hours. The client was instructed to check and record weight daily and to return to the clinic in 3 weeks for follow-up."),
    (5, "Day 14 0830", "The client called the clinic to report a nagging cough, pink-tinged sputum, and difficulty “catching” a breath. The client reports sleeping in a recliner because of "
     "being unable to breathe when lying down in bed. The client's wife checked the client's pulse, which is 90 beats/min. The client reports lack of appetite, thirst, and getting up twice a night "
     "to urinate and states being “worried” about health. The nurse advised the client that worsening symptoms need immediate attention. The nurse spoke with the client's wife, who agreed to call "
     "9-1-1 for transport to the emergency department."),
], both([
    sec("Reason for visit", "The client reports “tiring easily when out shopping or for walks” and has been staying home reading and watching television. The client reports difficulty sleeping and "
        "waking with shortness of breath in the middle of the night. The client reports a 3.6-kg (8-lb) weight gain in the 2 weeks since the last appointment."),
    sec("Other symptoms", "The client reports a normal appetite and no chest pain or back pain. The client reports being “anxious” about the condition."),
    sec("Allergies", "The client has no known allergies."),
    sec("Medications", "The client takes enalapril 20 mg PO twice a day, furosemide 40 mg PO twice a day, and digoxin 0.125 mg PO once a day."),
], [
    sec("Neurological", "The client is alert and " + X4 + " and appears slightly anxious."),
    sec("Cardiovascular", "The heart rate is regular at 102 beats/min. There is 4+ pitting pedal and pretibial edema."),
    sec("Respiratory", "Respirations are unlabored. Crackles are heard in the bases bilaterally."),
    sec("Gastrointestinal", "The abdomen is soft and nontender, with active bowel sounds."),
    sec("Urinary", "The client urinates small amounts of clear yellow urine frequently."),
    sec("Skin", "The skin is warm, dry, and intact."),
]))
done(C, SPLIT + "He/his was removed, also from options on screens 1 and 6. ", [
    ("States he is anxious", "Reports being anxious"), ("Worry about his health", "Worry about health"), ("is unchanged from his condition at the clinic visit", "is unchanged from the "
                                                                                                      "condition at the clinic visit"),
    ("He also takes furosemide and may become hypokalemic if his diet", "The client also takes furosemide and may become hypokalemic if the diet"), ("He is at no or low risk", "The client is "
                                                                                                                                "at no or low risk"),
    ("difficulty catching his breath", "difficulty catching a breath"), ("He was anxious about his condition on day 1 and is worried now, so his worry is unchanged", "The client was anxious "
     "about the condition on day 1 and is worried now, so the worry is unchanged")])

# ------------------------------------------------------------------ CS14 (HIV, Pneumocystis pneumonia)
C = cid(14)
F.notes_tab(C, "nn_umd14", [
    (0, "1100", "The client was admitted with respiratory distress. The health history and physical assessment were completed. An IV of 0.9% sodium chloride was started in the right arm at 75 "
     "mL/hr. Blood was drawn for laboratory tests. Bronchoalveolar lavage was completed, and the cytology report is pending."),
], both([
    sec("Reason for visit", "The client reports a dry cough, fever, fatigue, and shortness of breath. The symptoms did not improve after 3 days of over-the-counter medications."),
    sec("Medical history", "The client has been HIV positive for 3 years."),
    sec("Medications", "The client has taken antiretroviral medications since the diagnosis of HIV but recently stopped taking them after being laid off from a job."),
], [
    sec("Vital signs", "Temperature 38.3° C, respiratory rate 28 breaths/min, pulse oximetry reading 90% on room air."),
    sec("Respiratory", "Breathing is slightly labored. The client reports a tight feeling in the chest on deep inspiration."),
]))
done(C, SPLIT + "“His” was removed from an option on screen 2.\nScreen 4 rationale: “without insurance” removed, because the chart does not say so. ", [
    ("Stopped taking his medication", "Stopped taking antiretroviral medications"), ("the client is out of work, without insurance, and facing a long-term illness", "the client is out of work "
                                                                                     "and facing a long-term illness")])

# ------------------------------------------------------------------ CS16 (liver failure)
C = cid(16)
F.notes_tab(C, "nn_umd16", [
    (0, "Day 1 1000", "The client was admitted with ascites and confusion, accompanied by the client's sister. The health history and physical assessment were completed, and vital signs were taken. "
     "Oxygen was started at 2 L/min by nasal cannula. Blood was sent to the laboratory."),
    (3, "Day 1 1400", "The client remains alert at times but is confused and mumbles off and on. A mild hand flap (asterixis) was noted. The client is moderately dyspneic on 2 L/min of oxygen by nasal "
     "cannula, with a respiratory rate of 26 breaths/min. Bulging flanks and prominent veins around the umbilicus were noted. The provider was notified."),
    (5, "Day 1 1700", "The pulse oximetry reading is 93% on 4 L/min of oxygen. The second dose of lactulose was given. The client has had 2 large, loose brown stools since the first dose. The client is "
     "alert, coherent, and cooperative with the assessment. Urine output is 400 mL since 1400."),
    (5, "Day 2 0900", "The pulse oximetry reading is 95% on room air, and the client has no dyspnea. The client is alert and " + X3 + ", with no signs of agitation. The urine is clear and yellow at 30–40 "
     "mL/hr since 0600. The client weighs 62.7 kg (138 lb), and the abdominal girth was recorded. The morning medications (propranolol and spironolactone) were given. The ammonia level is now 42 µmol/L."),
], both([
    sec("Medical history", "The client has mild hypertension and gastroesophageal reflux disease."),
    sec("Alcohol use", "The client has a 25-year history of alcohol use disorder. The client reports not having had a drink in a few weeks. The client's sister reports a drinking binge a week ago."),
], [
    sec("General", "The client appears thin and malnourished. The admission weight is 64.5 kg (142 lb)."),
    sec("Neurological", "The client is oriented to person only. The client is drowsy, dozes off and on, and is somewhat agitated when answering questions."),
    sec("Respiratory", "The client is mildly dyspneic."),
    sec("Abdomen and extremities", "Bulging flanks and peripheral edema are present."),
]))
done(C, SPLIT + "He/his was removed, and “VS” in the orders (also on screen 5) now reads “Vital signs”. ", [
    ("VS, pulse oximetry, and neuro assessment", "Vital signs, pulse oximetry, and neuro assessment"), ("flat in bed when he is dyspneic from ascites", "flat in bed when dyspneic from ascites"),
    ("so his liver cannot make enough glucose, and his fasting glucose is already", "so the liver cannot make enough glucose, and the fasting glucose is already"),
    ("explore his readiness to stop drinking", "explore the client&rsquo;s readiness to stop drinking")])

# ------------------------------------------------------------------ CS17 (prostatectomy, hemorrhagic shock)
C = cid(17)
F.notes_tab(C, "nn_umd17", [
    (0, "1315", "The client was transferred from the postanesthesia care unit to the surgical unit after a robotic-assisted laparoscopic prostatectomy for early-stage prostate cancer. The client is alert and "
     + X4 + ". Vital signs are normal. There are six small abdominal incisions with 4 × 4 dressings covered by clear dressings, which are dry and intact. The indwelling urinary catheter is draining "
     "light red urine."),
    (0, "1330", "The dressings are dry and intact. The urinary catheter is draining red urine. The patency of the catheter was checked."),
    (0, "1345", "The dressings are dry and intact. Morphine 2 mg IV push was given. The urine is slightly red."),
    (0, "1415", "The client's pain has decreased, but the client is slightly confused. The urine is bright red."),
    (3, "1420", "The provider was notified of the change in the client's status."),
    (5, "1445", "The provider retaped the catheter to the client's leg. Oxygen and a fluid bolus were given. The urine is light pink."),
])
done(C, NOTES)

# ------------------------------------------------------------------ CS20 (tension pneumothorax)
C = cid(20)
F.intro(C, "The nurse in the ICU is caring for a 58-year-old female client who was admitted with fractured ribs after a severe motor vehicle collision.")
F.notes_tab(C, "nn_umd20", [
    (0, "1500", "The physical assessment was completed, and vital signs were taken. An IV of 0.9% sodium chloride was started at 100 mL/hr in the left arm. Oxygen was started at 4 L/min by nasal cannula."),
    (1, "1530", "The client has increasing shortness of breath and labored breathing. The client is tachycardic, and the blood pressure is dropping. The jugular veins are distended. The client is "
     "stuporous. Tracheal deviation was noted."),
    (4, "1545", "The provider used a 14-gauge needle to decompress the chest. Morphine IV was given, and a 28 Fr chest tube was inserted in the left lower chest wall. The chest tube was connected to "
     "water seal drainage with 20 cm H<sub>2</sub>O wall suction. Fluctuations were noted in the water seal chamber. A chest X-ray was obtained after the chest tube was placed. The drainage chamber "
     "contains 20 mL of light red drainage. Breath sounds are clear on the right and diminished on the left."),
    (5, "1600", "The client is resting in bed. The chest tube is draining a small amount of light red drainage into the collection chamber. Chest movement is symmetrical. The lips and fingertips are pink."),
], [("pa_nn_1", "Physical Assessment", [
    sec("Neurological", "The client is lethargic but easy to arouse."),
    sec("Respiratory", "The client has difficulty breathing. Breath sounds are absent on the anterior and posterior left lower chest wall. Chest movement is asymmetrical, with less movement on the left "
        "side."),
    sec("Pain", "The client reports chest pain that increases to 5/10 with inspiration."),
    sec("Skin", "There is cyanosis of the lips and fingertips. There is bruising on the anterior chest from the seat belt."),
])])
done(C, "The first note is now a short note plus a Physical Assessment tab (on every screen); the other notes are in full sentences. The introduction now says that the nurse is caring for the client. ")

F.finish("1021_maryland_charting_patch.json", "2026-12-26T19:23:00.000Z")
