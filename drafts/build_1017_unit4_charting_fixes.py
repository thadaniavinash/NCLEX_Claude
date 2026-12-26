"""NURS 1017 Unit 4: professional charting (user request, 26 Dec 2026; see charting_fixes.py).

Clinical facts, times and answer keys are unchanged unless a review note says so. Run once, on the bank as it was before the
patch: python3 drafts/build_1017_unit4_charting_fixes.py  ->  drafts/1017_unit4_charting_patch.json
"""
from charting_fixes import Fixer, sec

F = Fixer()
SPO2 = "SpO<sub>2</sub>"

# ------------------------------------------------------------------ Case Study 1 (leiomyoma and breast cancer)
C = "case_1782380000001"
F.notes_tab(C, None, [
    (0, "0830", "The client arrived for evaluation of a known uterine mass and a new lump in the right breast. The health history and "
     "physical assessment were completed. Vital signs are stable. The client was prepared for diagnostic imaging and a biopsy."),
    (1, "1130", "The pathology reports were received and reviewed with the client and the surgical oncologist. The client asks, “How can "
     "I have a lump in my uterus that is safe, but a lump in my breast that is life-threatening? What makes them so different?” The "
     "nurse is preparing to explain how benign and malignant cells differ in behaviour, differentiation, and ability to spread."),
    (2, "1300", "The surgical oncology consultation was completed. The client is scheduled for a right partial mastectomy (lumpectomy) "
     "with an intraoperative sentinel lymph node biopsy (SLNB). The client is anxious about arm swelling and states, “My friend had "
     "breast surgery 10 years ago and had terrible arm lymphedema because they took all 20 lymph nodes out. Will that happen to "
     "me?” The nurse explained that a dye and a tracer identify the first 1 to 3 lymph nodes that drain the breast, and that these "
     "nodes are examined first to avoid an unnecessary complete axillary dissection."),
    (3, "1430", "Preoperative teaching was completed. The client took an active part and asked detailed questions about the blue dye "
     "mapping and the surgical incisions. The client stated that the uterine leiomyoma is benign and does not need urgent surgery, "
     "and that the breast carcinoma is the medical priority. Written information about sentinel node mapping and postoperative "
     "wound care was provided."),
    (4, "0630", "The client was admitted for a right partial mastectomy with SLNB. The client has had nothing by mouth since 2400. A "
     "20-gauge peripheral IV line was inserted in the left forearm, and lactated Ringer's solution is infusing at 50 mL/hr. A limb "
     "alert band was applied to the right wrist. The surgeon marked the surgical site (right breast, 10:00 position), and the client "
     "verified it. The client reports no fever, chills, or new symptoms. Vital signs are BP 124/76 mm Hg (left arm), P 78 "
     "beats/min, RR 16 breaths/min, and " + SPO2 + " 99% on room air. The preoperative surgical checklist was completed."),
    (5, "1400", "The client is awake, alert, and oriented to person, place, time, and situation. The dressings on the right breast and "
     "the small right axillary incision are clean, dry, and intact, with no active bleeding. The client rates the pain 3/10 after "
     "oral acetaminophen. The client voided 350 mL of clear, blue-green urine without discomfort. Sensation and pulses are intact "
     "in the right arm. The pathology report confirms a 2.8 cm invasive ductal carcinoma with widely negative margins (&gt; 5 mm) "
     "and no malignant cells in the two sentinel lymph nodes (0/2). A full axillary dissection was not needed. Discharge teaching "
     "was started with the client and the client's spouse."),
], [("hx_nn_1", "Health History", [
    sec("Reason for visit", "The client is a 46-year-old female who is seen for evaluation of a uterine mass and a new breast lump."),
    sec("Gynecological history", "The client has had two pregnancies and two births (G2P2). A uterine mass has been monitored with "
        "serial ultrasounds for 6 years. The client reports heavy menstrual bleeding and mild lower abdominal pressure."),
    sec("Ultrasound last week", "The pelvic ultrasound showed a 5.2 cm well-circumscribed, encapsulated intramural uterine leiomyoma, "
        "with no abnormal vascularity and no enlarged pelvic lymph nodes."),
    sec("Breast lump", "The client found a separate lump in the upper outer quadrant of the right breast 10 weeks ago and reports that "
        "it has grown quickly since then."),
    sec("General health", "The client reports fatigue and an unintentional weight loss of 3 kg over the past 2 months."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Right breast", "On inspection, the nipple is slightly retracted, and there is a small area of skin dimpling over the lump. On "
        "palpation, the mass is about 3 cm in diameter, hard, and irregular, with poorly defined edges. It moves only slightly."),
    sec("Right axilla", "No enlarged lymph nodes are palpable."),
    sec("Left breast and axilla", "There are no abnormal findings."),
])])
F.swap(C, [
    ("Reassure the client that her uterine leiomyoma requires", "Reassure the client that the uterine leiomyoma requires"),
    ("Inform the client that her urine and skin may", "Inform the client that urine and skin may"),
    ("and connect her with cancer support resources", "and connect the client with cancer support resources"),
    ("the nurse instructs the client that if she notices sudden swelling, tautness, or a sensation of heaviness in the right arm, she "
     "should [[drop2]].",
     "the nurse instructs the client to [[drop2]] if there is sudden swelling, tautness, or a sensation of heaviness in the right arm."),
])
F.notes[C] = ("The long 0830 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other "
              "notes are in full sentences. He/she was removed from the options of screen 4 and from screen 6, where the last sentence "
              "of the drop-down question was reordered. The facts and answers are the same.")

# ------------------------------------------------------------------ Case Study 2 (colorectal cancer, carcinogenesis)
C = "case_1782380000002"
F.notes_tab(C, None, [
    (0, "0900", "The client arrived for consultation after a positive screening test for colorectal cancer. The health history was "
     "completed. The laboratory results show microcytic anemia. A colonoscopy is scheduled for tomorrow morning."),
    (1, "1330", "The colonoscopy was completed under moderate procedural sedation. A large, friable, ulcerated, partly obstructing "
     "annular lesion was found in the sigmoid colon, 30 cm from the anal verge, and biopsies were taken. Adenomatous polyps in the "
     "descending colon were removed with a snare. The client tolerated the procedure well, was transferred to the recovery area, and "
     "is awake and alert. A surgical oncology consultation has been scheduled."),
    (2, "1500", "The nurse and the client's spouse met with the client after the procedure. The client states, “I thought colon cancer "
     "was just a bad polyp. How did genes like p53 and K-Ras cause this?” The nurse explained that normal cells gradually collect "
     "genetic changes: one switches growth on (the K-Ras oncogene), and others remove the brakes (loss of the tumor suppressor genes "
     "APC and p53), until the cells form an invasive mass. The client and the spouse state that they are ready to discuss treatment "
     "and the prevention of recurrence."),
    (3, "1600", "A teaching session was completed. The client's adult child (age 34) attended and asked, “Does this mean I will get colon "
     "cancer too?” The nurse explained that first-degree relatives are advised to begin colonoscopy screening at age 40, or 10 years "
     "before the age at which the client was diagnosed, whichever comes first. The client was referred to the hospital's smoking "
     "cessation specialist and an oncology dietitian."),
    (4, "1000 (Pre-Admission)", "The client arrived for pre-admission testing. CT scans of the chest, abdomen, and pelvis show a 4 cm "
     "sigmoid mass without liver or lung metastasis (cT3N0M0). As a precaution, the enterostomal therapy nurse marked possible stoma "
     "sites in both lower quadrants. Oral iron therapy was started as prescribed for a hemoglobin of 98 g/L. The client described the "
     "warning signs of bowel obstruction (inability to pass gas, severe nausea, and increasing distension) and stated that emergency "
     "care is needed if they occur before surgery."),
    (5, "1130", "The final evaluation was completed. The client described the steps in the development of the tumor and stated, “My years "
     "of smoking and heavy processed meat diet provided the fuel for those mutant cells to grow into this tumor. Quitting smoking "
     "today is the best thing I can do to help my surgery succeed.” Blood was drawn for a baseline serum CEA level, which is 6.4 μg/L "
     "(elevated). Surgical admission is scheduled in 4 days."),
], [("hx_nn_1", "Health History", [
    sec("Reason for visit", "The client is a 61-year-old male who took part in a provincial colorectal cancer screening program 3 weeks "
        "ago. The fecal immunochemical test (FIT) was positive for human hemoglobin (185 µg/L, above the laboratory's cut-off). The "
        "client has never had a colonoscopy."),
    sec("Bowel habits", "Over the past 4 months, the client has had increasing constipation that alternates with loose, pencil-thin "
        "stools. The client also reports intermittent cramping in the left lower abdominal quadrant and has seen maroon streaks in the "
        "stool several times."),
    sec("General health", "The client reports constant fatigue and shortness of breath when walking uphill. The body mass index (BMI) "
        "is 31.4 kg/m²."),
    sec("Lifestyle", "The client has smoked 1 pack of cigarettes per day for 40 years (40 pack-years) and has a sedentary desk job. The "
        "client eats mostly processed red meats, cured sausages, and fast food, with few fruits and vegetables."),
])])
F.swap(C, [
    ("Telomerase creatine kinase (TERT)", "Telomerase reverse transcriptase (TERT)"),
    ("to help him understand his pathology findings and prepare him for subsequent",
     "to explain the pathology findings and prepare the client for subsequent"),
    ("10 years before his age at diagnosis", "10 years before the client's age at diagnosis"),
    ("care plan for the client and his adult children", "care plan for the client and the client's adult children"),
    ("surgical resection of his sigmoid lesion", "surgical resection of the sigmoid lesion"),
    ("The client concludes his clinic visit and reviews his individualized cancer care roadmap",
     "The client is finishing the clinic visit and reviews the individualized cancer care plan"),
    ("stages of cancer development when he states that", "stages of cancer development when the client states that"),
])
F.notes[C] = ("The long 0900 note is now a short note plus a Health History tab (on every screen); the other notes are in full "
              "sentences, and he/she was removed from the questions. Correction in the Diagnostic &amp; Endoscopy Reports: “Telomerase "
              "creatine kinase (TERT)” is “Telomerase reverse transcriptase (TERT)” again. Claude caused this error in the accuracy "
              "review, when the wrong choice “reverse transcriptase” on screen 3 was replaced.").replace("&amp;", "&")

# ------------------------------------------------------------------ Case Study 3 (metastatic lung cancer)
C = "case_1782380000003"
F.notes_tab(C, None, [
    (0, "0830", "The client arrived with a partner for evaluation of an abnormal chest CT. The health history and physical assessment "
     "were completed. The client was prepared for bronchoscopy with endobronchial ultrasound (EBUS) and a whole-body FDG-PET scan."),
    (1, "1300", "The client is awake after the bronchoscopy. The gag reflex has returned, and the client swallowed sips of water without "
     "coughing. " + SPO2 + " is 95% on oxygen at 2 L/min by nasal cannula. The oncology team completed a staging conference. The "
     "biopsy confirms poorly differentiated squamous cell carcinoma (Grade 3). The PET scan shows the primary mass in the right lung, "
     "involvement of several mediastinal and supraclavicular lymph nodes (N3), and lesions in the right adrenal gland and the third "
     "lumbar vertebra (M1c). The overall clinical stage is IVB (T2b N3 M1c). The nurse is preparing to discuss the stage and the next "
     "steps with the client and family."),
    (2, "1430", "The nurse reviewed the PET scan report with the client. The client asks, “How did cancer cells from my lung travel all "
     "the way down into my spine and adrenal gland? And why did those spots glow on the PET scan?” The nurse explained how cancer "
     "cells separate from the tumor, enter blood and lymphatic vessels, and form new blood vessels. The nurse also explained that the "
     "PET scan uses a radioactive form of sugar that rapidly dividing cancer cells absorb in large amounts. The client states that "
     "the explanation is clear and is willing to discuss systemic therapy."),
    (3, "1600", "The interprofessional oncology care conference was completed. The plan is to start palliative systemic "
     "chemo-immunotherapy (carboplatin, paclitaxel, and pembrolizumab), palliative radiotherapy to the L3 vertebra to control pain "
     "and prevent a fracture, and subcutaneous denosumab for bone health. The client rates the back pain at L3 as 6/10 and reports "
     "that it is worse when standing. Motor strength is 5/5 in both legs, and the patellar reflexes are 2+ and equal. The client "
     "reports no numbness and no bowel or bladder incontinence. The client was taught the warning signs of spinal cord compression."),
    (4, "0900 (Day 2)", "The client is resting comfortably. A right subclavian implanted port was placed in interventional radiology "
     "without complications. The chest radiograph confirms that the catheter tip is in the lower third of the superior vena cava and "
     "that there is no pneumothorax. The client rates the pain 2/10 while taking oral hydromorphone 2 mg every 4 hours, with senna and "
     "docusate to prevent constipation. Motor strength is 5/5 in both legs, and sensation to light touch is intact. RR is 18 "
     "breaths/min, and " + SPO2 + " is 96% on room air. IV hydration was started before chemotherapy."),
    (5, "1400 (Day 3)", "Discharge teaching was completed with the client and the client's partner. The prescriptions for oral "
     "analgesics, antiemetics, and the bowel regimen were filled and reviewed. Port care instructions were provided. The nurse "
     "reviewed the telephone number of the 24-hour oncology triage nurse and the symptoms that need urgent care: signs of spinal cord "
     "compression and a temperature of 38.3° C or higher. The client accurately described the diagnosis, the stage, and the home "
     "medication schedule. Vital signs are stable on room air."),
], [("hx_nn_1", "Health History", [
    sec("Reason for visit", "The client is a 54-year-old female. A chest CT performed yesterday showed a 4.5 cm central mass in the right "
        "upper lobe next to the mediastinum, with enlarged mediastinal and supraclavicular lymph nodes."),
    sec("Medical history", "The client has mild chronic obstructive pulmonary disease (COPD) and a 32 pack-year history of cigarette "
        "smoking. The client quit smoking 2 years ago."),
    sec("Cough and voice", "The client reports a nagging morning cough that began 3 months ago and produces grey sputum. Over the past "
        "month, the client has seen red streaks of blood in the sputum almost every day. The client's voice has become raspy and "
        "hoarse over the past 4 weeks."),
    sec("Pain", "The client reports a constant ache in the right posterior chest that radiates toward the scapula."),
    sec("General health", "The client reports exhaustion and very loose clothing. Weight has decreased by 7.5 kg over the past 3 "
        "months."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Respiratory", "Breath sounds are diminished over the right upper lung field, with a localized expiratory wheeze. The left lung "
        "is clear. There is no clubbing of the fingers."),
    sec("Lymph nodes", "A firm, non-tender, 1.5 cm lymph node is palpable in the right supraclavicular area."),
])])
F.swap(C, [
    ("with the client and her partner to review the pathophysiologic basis of metastasis and interpret her PET scan images",
     "with the client and the client's partner to review the pathophysiologic basis of metastasis and interpret the PET scan images"),
    ("the client's understanding of her cancer diagnosis, stage", "the client's understanding of the cancer diagnosis, stage"),
    ("the client explains that her cancer is classified", "the client explains that the cancer is classified"),
    ("the client understands her oncologic emergency warning signs when she states she will seek immediate emergency medical care if she "
     "experiences [[drop2]]",
     "the client understands the warning signs of an oncologic emergency when the client plans to seek immediate emergency care for "
     "[[drop2]]"),
    ("her tumor suppressor p53 genes have", "the tumor suppressor p53 genes have"),
    ("distant organs including her spine and adrenal gland", "distant organs including the spine and adrenal gland"),
    ("feeling sleepy after taking her evening pain medication", "feeling sleepy after taking the evening pain medication"),
])
F.notes[C] = ("The long 0830 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other "
              "notes are in full sentences. The 1430 note no longer names E-cadherin and angiogenesis, which are answers on screen 3. "
              "He/she was removed from screens 3 and 6. The answers are the same.")

# ------------------------------------------------------------------ Case Study 4 (febrile neutropenia, cachexia, mucositis)
C = "case_1782380000004"
F.notes_tab(C, None, [
    (0, "1000", "The client arrived by wheelchair with an adult daughter. The health history and physical assessment were completed. The "
     "emergency oncology orders were started."),
    (1, "1030", "The laboratory results were reviewed with the emergency physician. The client has severe pancytopenia caused by "
     "chemotherapy-induced bone marrow suppression. The absolute neutrophil count (ANC) is 0.32 × 10⁹/L (WBC 1.2 × 10⁹/L with 20% "
     "segmented neutrophils and 7% bands). The platelet count is 28 × 10⁹/L, and hemoglobin is 72 g/L. Blood lactate is elevated at 2.8 "
     "mmol/L. Two sets of blood cultures were drawn immediately, one from a peripheral vein and one from the central line. The "
     "physician ordered broad-spectrum IV antibiotics, IV fluid resuscitation, and protective isolation."),
    (2, "1100", "The emergency orders were verified. BP decreased to 92/54 mm Hg, and P is 118 beats/min. An IV bolus of 1,000 mL of 0.9% "
     "sodium chloride was started through the peripheral line. The first dose of piperacillin-tazobactam 4.5 g IV was given within 45 "
     "minutes of arrival. Filgrastim (G-CSF) 300 mcg subcutaneously daily was ordered to stimulate the production of granulocytes. "
     "Neutropenic precautions were started: a private room, careful hand hygiene, no fresh flowers or plants, no visitors who are ill, "
     "and a cooked, low-microbial diet. The mucositis care protocol was also started."),
    (3, "1300", "The client was moved to a private positive-pressure room on the oncology unit. The IV fluid bolus is complete. BP has "
     "improved to 108/66 mm Hg, and P is 96 beats/min. One unit of irradiated, leukoreduced packed red blood cells was transfused over 2 "
     "hours without a reaction. Nystatin oral suspension (swish and swallow) was given for oral candidiasis, and a compound oral "
     "suspension of lidocaine, diphenhydramine, and antacid was given for mucositis pain. The nurse taught the client's daughter about "
     "the protective precautions."),
    (4, "0800 (Day 2)", "The client is afebrile this morning (T 37.0° C). BP is stable at 116/70 mm Hg, and P is 82 beats/min. This "
     "morning's blood counts show WBC 1.8 × 10⁹/L and an increase in ANC from 0.32 to 0.58 × 10⁹/L. Hemoglobin increased to 82 g/L after "
     "the transfusion. Platelets are 32 × 10⁹/L, and there are no new petechiae or mucosal bleeding. After a topical lidocaine rinse, the "
     "client swallowed 120 mL of a high-protein nutritional shake at room temperature with minimal pain. IV piperacillin-tazobactam "
     "continues. The blood cultures from admission show no growth so far."),
    (5, "1100 (Day 4)", "Discharge teaching was completed with the client and the client's daughter. The client has been afebrile for 48 "
     "hours. ANC has recovered to 1.62 × 10⁹/L, platelets are 84 × 10⁹/L, and hemoglobin is 84 g/L. The oral mucositis has improved to "
     "Grade 1, and the client is eating soft scrambled eggs, cottage cheese, and high-protein puddings with minimal discomfort. A "
     "digital oral thermometer was provided. The daughter stated the temperatures that need emergency care (38.0° C or higher for 1 "
     "hour, or 38.3° C or higher once). The oncologist reduced the doses of the next chemotherapy cycle by 20% to prevent severe marrow "
     "suppression. A home health nurse is scheduled to visit tomorrow."),
], [("hx_nn_1", "Health History", [
    sec("Reason for visit", "The client is a 67-year-old male. The client's daughter reports that chills, shaking, and an oral temperature "
        "of 38.6° C developed suddenly at home 2 hours ago."),
    sec("Medical history", "The client has Stage IV pancreatic adenocarcinoma with liver metastasis. The third cycle of cytotoxic "
        "chemotherapy was completed 9 days ago, so blood counts are expected to be near their lowest point."),
    sec("Oral intake", "The client reports severe mouth pain and has been unable to drink liquids for 24 hours."),
    sec("Weight", "Weight is 54 kg. It was 63 kg 10 weeks ago (a loss of 14.3%)."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("General appearance", "The client appears emaciated and very weak. There is marked temporal wasting, the eyes are sunken, and the "
        "clavicles and ribs are prominent."),
    sec("Mouth", "The oral mucosa is diffusely red. There are painful open ulcers along the buccal mucosa and the sides of the tongue, and "
        "white patches are present."),
    sec("Skin", "There are multiple petechiae and ecchymoses on the forearms and lower legs."),
    sec("Respiratory", "Breath sounds are clear."),
    sec("Cardiovascular", "Peripheral pulses are rapid and thready."),
    sec("Abdomen", "The abdomen is soft and non-tender. The liver is enlarged."),
])])
F.swap(C, [
    ("50 &times; 109/L", "50 × 10⁹/L"),
    ("28 &times; 109/L", "28 × 10⁹/L"),
    ("His counts have recovered, and he is preparing for discharge home under the care of his family",
     "The blood counts have recovered, and the client is preparing for discharge home under the care of family"),
    ("instructs the client to take his oral temperature immediately if he feels chills and to contact the oncology clinic or present to "
     "the emergency department if his temperature reaches",
     "instructs the client to take an oral temperature immediately if chills occur and to contact the oncology clinic or go to the "
     "emergency department if the temperature reaches"),
])
F.notes[C] = ("The long 1000 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes "
              "are in full sentences, and he/she was removed from screen 6. Values changed: one unit of red cells raises hemoglobin by "
              "about 10 g/L, so Day 2 hemoglobin is now 82 g/L (was 88) and Day 4 is 84 g/L (was 94). The blood cultures were drawn less "
              "than 24 hours before the Day 2 note, which now says “no growth so far”. The rationales of screens 2 and 4 printed "
              "“109/L”; they now show 10⁹/L. The mouth findings are described without the names mucositis and candidiasis on screen 1.")

# ------------------------------------------------------------------ Case Study 5 (paraneoplastic SIADH)
C = "case_1782380000005"
F.notes_tab(C, None, [
    (0, "0800", "The client was admitted from the oncology clinic with the client's spouse. The health history and physical assessment "
     "were completed. The laboratory reported a critical serum sodium of 116 mmol/L. The interprofessional care team was notified."),
    (1, "0900", "The critical results were verified with the hospital laboratory. Serum sodium is 116 mmol/L, and serum osmolality is 242 "
     "mmol/kg. Urine osmolality is 580 mOsm/kg, which is inappropriately high, and urine sodium is 56 mmol/L. Serum calcium (2.32 "
     "mmol/L), serum potassium (4.1 mmol/L), and cortisol are normal. The oncologist confirmed paraneoplastic syndrome of inappropriate "
     "antidiuretic hormone (SIADH) secondary to small cell lung cancer. Seizure precautions were started."),
    (2, "1000", "The medical orders were started. The client is on a strict fluid restriction of 800 mL in 24 hours, which includes oral "
     "fluids, IV flushes, and medication diluents. Hypertonic (3%) sodium chloride was ordered at 25 mL/hr through the central line on an "
     "infusion pump. The goal is to raise serum sodium by 4 to 6 mmol/L over the first 6 hours and by no more than 8 mmol/L in 24 hours. "
     "Point-of-care serum sodium will be checked every 2 hours. The side rails are padded, and the suction equipment and bag-valve-mask "
     "were checked at the bedside."),
    (3, "1200", "Hypertonic (3%) sodium chloride is infusing at 25 mL/hr through a dedicated lumen of the central line. A fluid restriction "
     "sign was posted. The client's thirst is managed with moisturizing mouth swabs and small amounts of ice chips, which are counted in "
     "the 800 mL allowance. The client remains drowsy but wakes more easily and is able to state name and birth month. The Glasgow Coma "
     "Scale (GCS) score is 13 (E4 V4 M5). No tremors or seizure activity were observed. Point-of-care serum sodium is 119 mmol/L, a rise "
     "of 3 mmol/L from 116 mmol/L. The infusion rate was not changed."),
    (4, "0800 (Day 2)", "The client is awake, alert, and oriented to person, place, time, and situation. Speech is clear, and the client "
     "reports no headache or nausea. The GCS score is 15. There is no muscle twitching, and the deep tendon reflexes are normal (2+). "
     "Serum sodium this morning is 124 mmol/L, a total rise of 8 mmol/L in 24 hours, which is within the ordered limit. The hypertonic "
     "sodium chloride infusion was discontinued, and the fluid restriction was changed to 1,000 mL/day. Medical oncology plans to start "
     "outpatient chemotherapy (carboplatin and etoposide) next week. The client's daughter asked about the signs of cancer in children "
     "because of concern for a 4-year-old child, and the nurse reviewed the “CHILDREN” warning signs."),
    (5, "1300 (Day 3)", "Discharge teaching was completed with the client and the client's spouse. The client is oriented to person, place, "
     "time, and situation and walks independently. Serum sodium is stable at 131 mmol/L. The spouse demonstrated how to measure all "
     "fluids so that the client's intake stays below 1,000 mL daily. Oral sodium chloride tablets, 1 g three times daily, were also "
     "prescribed. The nurse reviewed the warning signs of worsening hyponatremia: headache, nausea, confusion, and lethargy. The first "
     "cycle of chemotherapy is confirmed for Tuesday at 0900. A brochure about the warning signs of cancer in children was provided to "
     "the family."),
], [("hx_nn_1", "Health History", [
    sec("Reason for admission", "The client is a 59-year-old male. The client's spouse reports increasing lethargy, confusion, slurred "
        "speech, generalized weakness, and nausea over the past 48 hours. The client has vomited three times."),
    sec("Medical history", "Extensive-stage small cell lung carcinoma was diagnosed 3 weeks ago, with bulky mediastinal and bilateral hilar "
        "masses."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Neurological", "The client is drowsy, responds slowly to verbal stimuli, and is oriented to person only. The Glasgow Coma Scale "
        "(GCS) score is 12 (E3 V4 M5)."),
    sec("Neuromuscular", "There are coarse fasciculations in the quadriceps. The patellar reflexes are diminished (1+) bilaterally."),
    sec("Cardiovascular", "The heart rhythm is regular, with normal S1 and S2 and no murmurs."),
    sec("Respiratory", "Scattered rhonchi are heard in the right upper lung field."),
    sec("Abdomen", "The abdomen is soft and non-tender."),
    sec("Skin and fluid status", "The skin is warm, with normal turgor. The mucous membranes are moist. There is no peripheral edema."),
])])
F.swap(C, [
    ("large glasses of ice water whenever he complains of thirst", "large glasses of ice water whenever thirsty"),
    ("be unrestricted as long as he does not complain of nausea", "be unrestricted as long as there is no nausea"),
])
F.notes[C] = ("The long 0800 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes "
              "are in full sentences. “Mucous membranes are moist” was added to the assessment, because a correct answer on screen 1 "
              "refers to it. The Day 2 note said that the headache had resolved, but no headache was charted earlier; it now says that "
              "the client reports no headache or nausea. The answers are the same.")

# ------------------------------------------------------------------ Stand-alone questions
Q = "standalone_1783040000002"
F.swap(Q, [
    ("<p><strong>Anthropometrics:</strong> BMI 18.3 kg/m² (down from 23.4); temporal wasting, sunken clavicles, intercostal "
     "hollowing.<br><strong>Inflammatory Markers:</strong> C-reactive protein (CRP) 48 mg/L (normal < 5 mg/L); Erythrocyte sedimentation "
     "rate (ESR) 76 mm/hr.<br><strong>CBC:</strong> Hemoglobin 86 g/L (normocytic, normochromic); Albumin 24 g/L.</p>",
     sec("Nutrition", "The body mass index (BMI) is 18.3 kg/m². It was 23.4 kg/m² 4 months ago. There is wasting of the temporal muscles, "
         "the clavicles are prominent, and the spaces between the ribs are hollow.")
     + sec("Inflammatory markers", "C-reactive protein (CRP) 48 mg/L (normal &lt; 5 mg/L); erythrocyte sedimentation rate (ESR) 76 mm/hr.")
     + sec("Other laboratory results", "Hemoglobin 86 g/L (normocytic, normochromic); albumin 24 g/L.")),
])
F.notes[Q] = ("The assessment is in full sentences; the values are the same. “Sunken clavicles” is now “the clavicles are prominent”, the "
              "finding seen in wasting.")

Q = "standalone_1783040000004"
F.swap(Q, [
    ("<p><strong>Vitals:</strong> T 38.8° C, P 118 beats/min, RR 22 breaths/min, BP 94/56 mm Hg, SpO2 97% on room "
     "air.<br><strong>CBC:</strong> WBC 0.8 x 10^9/L ; Neutrophils 15% (Absolute Neutrophil Count [ANC] = 0.12 × 10⁹/L); Hemoglobin 91 "
     "g/L; Platelets 45 × 10⁹/L.</p>",
     sec("Vital signs", "T 38.8° C, P 118 beats/min, RR 22 breaths/min, BP 94/56 mm Hg, SpO₂ 97% on room air.")
     + sec("Complete blood count", "WBC 0.8 × 10⁹/L; neutrophils 15%; absolute neutrophil count (ANC) 0.12 × 10⁹/L; hemoglobin 91 g/L; "
           "platelets 45 × 10⁹/L.")),
])
F.notes[Q] = "The Vital Signs & CBC tab is tidied (“10^9/L” is now 10⁹/L); the values are the same."

Q = "standalone_1783040000005"
F.swap(Q, [
    ("A 58-year-old client with right upper lobe lung carcinoma presents with progressive collar tightness, facial swelling upon waking, "
     "and shortness of breath that worsens when bending forward.",
     "A 58-year-old client with carcinoma of the right upper lobe of the lung reports that shirt collars have become tighter, that the "
     "face is swollen on waking, and that shortness of breath is worse when bending forward."),
    ("<p><strong>Head & Neck:</strong> Symmetrical non-pitting facial plethora; periorbital edema; prominent distended jugular veins "
     "without pulsation.<br><strong>Chest:</strong> Tortuous, engorged subcutaneous collateral veins across the anterior thoracic "
     "wall.<br><strong>Pemberton's Sign:</strong> Marked facial flushing, stridor, and dizziness upon bilateral elevation of upper "
     "extremities for 60 seconds (positive).</p>",
     sec("Head and neck", "The face is red and swollen on both sides, with edema around the eyes. The jugular veins are distended and do not "
         "pulsate.")
     + sec("Chest", "Dilated, twisted veins are visible under the skin across the anterior chest wall.")
     + sec("Response to raising the arms", "When both arms were raised for 60 seconds, the client developed marked facial flushing, stridor, "
           "and dizziness (positive Pemberton's sign).")),
])
F.notes[Q] = ("The introduction and the Physical Examination tab are in full sentences; the findings are the same. “Non-pitting facial "
              "plethora” (plethora is redness, not swelling) is now “red and swollen”.")

Q = "standalone_1783040000006"
F.swap(Q, [
    ("A 62-year-old client presents for a routine annual health review with subtle multi-system complaints noted over the past several "
     "months.", "A 62-year-old client is seen for a routine annual health review and reports several symptoms over the past few months."),
    ("<p><strong>History of Present Illness:</strong> 62-year-old client with 30 pack-year smoking history presenting for health "
     "maintenance exam.<br><strong>Review of Systems:</strong> Multi-system assessment conducted across gastrointestinal, integumentary, "
     "breast, and respiratory domains.</p>",
     sec("Reason for visit", "The client is 62 years old, has a 30 pack-year smoking history, and is seen for a health maintenance "
         "examination.")
     + sec("Review of systems", "The gastrointestinal, integumentary, breast, and respiratory systems were reviewed.")),
    ("A 62-year-old client presents for routine annual review. Review of systems reveals {",
     "The 62-year-old client is seen for a routine annual review. The client reports {"),
])
F.notes[Q] = ("The introduction, the Provider Encounter Note and the first two sentences of the highlight passage are in full sentences. "
              "The phrases that students highlight are unchanged.")

Q = "standalone_1783040000009"
F.swap(Q, [
    ("Pathophysiology Summary", "Nursing Consultation Note"),
    ("<p><strong>Carcinogenesis Stages:</strong><br>1. Initiation: DNA damage / permanent somatic mutation.<br>2. Promotion: Epigenetic "
     "stimulation of clonal cell proliferation (reversible upon cessation).<br>3. Progression: Invasive, metastatic malignant "
     "transformation with genomic instability.</p>",
     sec("Reason for visit", "The client is 48 years old and is seen for preventive health teaching.")
     + sec("Lifestyle", "The client has a 25 pack-year history of cigarette smoking and is discussing smoking cessation.")
     + sec("Learning needs", "The client asks how tobacco smoke leads to cancer and whether stopping now would still lower the risk.")),
])
F.notes[Q] = ("The chart tab listed the three stages of carcinogenesis with their definitions, which gave the answer away. It is now a short "
              "nursing consultation note; the stages are still explained in the rationale.")

Q = "standalone_1783040000010"
F.swap(Q, [
    ("<p><strong>Oral Cavity:</strong> Grade 3 oral mucositis with extensive painful mucosal ulcerations and "
     "bleeding.<br><strong>Access:</strong> Right internal jugular tunneled central catheter with mild erythema at exit "
     "site.<br><strong>CBC:</strong> ANC 0.21 × 10⁹/L (severe neutropenia); Lymphocytes 0.4 × 10⁹/L; Platelets 32 × 10⁹/L.</p>",
     sec("Mouth", "The client has Grade 3 oral mucositis, with extensive, painful, bleeding ulcers.")
     + sec("Vascular access", "A tunneled central venous catheter is in place in the right internal jugular vein. There is mild redness at "
           "the exit site.")
     + sec("Complete blood count", "Absolute neutrophil count (ANC) 0.21 × 10⁹/L; lymphocytes 0.4 × 10⁹/L; platelets 32 × 10⁹/L.")),
])
F.notes[Q] = "The Nursing Assessment is in full sentences; the findings and values are the same."

F.finish("1017_unit4_charting_patch.json", "2026-12-26T14:25:00.000Z")
