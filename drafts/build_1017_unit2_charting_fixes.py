"""NURS 1017 Unit 2: professional charting (user request, 26 Dec 2026; see charting_fixes.py).

Clinical facts, times and answer keys are unchanged. Run once, on the bank as it was before the patch:
python3 drafts/build_1017_unit2_charting_fixes.py  ->  drafts/1017_unit2_charting_patch.json
"""
from charting_fixes import Fixer, sec

F = Fixer()

# ------------------------------------------------------------------ Case Study 1 (metaplasia, LVH, atrophy)
C = "case_1782360000001"
F.intro(C, "The nurse in an outpatient gastroenterology and pulmonology clinic is reviewing the records of a 58-year-old male "
        "client who has chronic gastroesophageal reflux disease (GERD), a long history of cigarette smoking, and shortness of "
        "breath on exertion that is getting worse.")
F.notes_tab(C, "nn_1", [
    (0, "0800", "The client arrived at the clinic for assessment of persistent heartburn, a chronic cough, and shortness of "
     "breath on exertion. The health history was obtained."),
    (5, "12-Month Follow-Up", "The client returned for the annual review. The client has not smoked for 10 months, confirmed by "
     "exhaled carbon monoxide testing. Blood pressure is 124/78 mm Hg, and the client is taking ramipril 10 mg daily. The "
     "client reports that the reflux symptoms have resolved completely while taking esomeprazole 40 mg daily. A repeat "
     "surveillance endoscopy with targeted biopsies shows an intact mucosal lining without dysplastic progression. Repeat "
     "spirometry shows an improved FEV1."),
], [("hx_nn_1", "Health History", [
    sec("Reflux", "The client reports daily burning behind the breastbone (heartburn) and acid regurgitation for more than 12 "
        "years. The symptoms have become worse over the past 18 months, although the client has been taking over-the-counter "
        "antacids. The client reports occasional difficulty swallowing tough meats."),
    sec("Respiratory", "The client reports a chronic morning cough that produces thick, sticky, grey-white mucus. The client "
        "also reports shortness of breath, which is getting worse, when climbing more than one flight of stairs."),
    sec("Smoking", "The client has smoked 1 pack of cigarettes daily for 38 years (38 pack-years)."),
    sec("Medical history", "Essential hypertension was diagnosed 7 years ago. The client reports often not taking the prescribed "
        "medications. The client reports no history of myocardial infarction or stroke."),
    sec("Orthopedic history", "The client had a right tibial fracture 4 years ago that required 10 weeks in a rigid cast. The "
        "client recalls that the right calf was visibly smaller and weaker than the left when the cast was removed, and that it "
        "gradually improved with physical therapy."),
])])
F.swap(C, [
    ("Educate the client that he can stop taking prescribed proton pump inhibitors once his heartburn symptoms resolve",
     "Teach the client that the prescribed proton pump inhibitor can be stopped once the heartburn symptoms resolve"),
    ("has allowed his bronchial mucosa", "has allowed the bronchial mucosa"),
    ("the client reports he has quit smoking completely for 10 months, adheres to his prescribed ramipril and esomeprazole, and "
     "participates in regular aerobic walking.",
     "the client reports not smoking for 10 months, taking the prescribed ramipril and esomeprazole, and walking regularly for "
     "exercise."),
])
F.notes[C] = ("The long 0800 note is now a short note plus a Health History tab (on every screen). The 12-month note is in full "
              "sentences. The introduction, the questions and the notes no longer use he/she. The diagnostic reports are "
              "unchanged.")

# ------------------------------------------------------------------ Case Study 2 (hepatic steatosis)
C = "case_1782360000002"
F.intro(C, "The medical-surgical nurse is admitting a 46-year-old female client, who was brought to the hospital by a sister "
        "because of worsening abdominal distension, severe fatigue, right upper quadrant tenderness, and jaundice.")
F.notes_tab(C, "nn_1", [
    (0, "0900", "The client was admitted to the medical-surgical unit, accompanied by a sister. The client is alert but slow to "
     "respond, and the sister helped to provide the history. The health history and physical assessment were completed."),
    (5, "4-Week Outpatient Follow-up", "The client returned to the clinic, accompanied by the sister. The client reports drinking "
     "no alcohol for 30 days and states that energy has returned. The jaundice has cleared completely, and the client reports "
     "that the abdominal fullness has resolved. The liver edge is non-tender and barely palpable at the costal margin. AST is "
     "46 U/L, ALT is 38 U/L, total bilirubin is 15 µmol/L, and serum albumin has increased to 38 g/L. A repeat liver ultrasound "
     "shows a marked reduction in hepatic echogenicity and a normal liver span."),
], [("hx_nn_1", "Health History", [
    sec("Reason for admission", "Over the past 10 days, the client has had increasing heaviness in the right upper quadrant, "
        "yellowing of the eyes, dark amber urine, and generalized weakness."),
    sec("Alcohol use", "The sister reports that the client has drunk 1 to 2 bottles of wine daily for the past 12 years. The "
        "amount has increased over the past 6 months, after a period of acute personal stress."),
    sec("Nutrition", "For the past 4 weeks, the client has eaten very little and has lived almost entirely on alcohol and "
        "crackers."),
    sec("Medical history", "The client has no known history of viral hepatitis, biliary disease, or diabetes."),
    sec("Medications", "The client takes no medications and reports no use of acetaminophen, prescription medications, or "
        "intravenous drugs."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Neurological", "The client is alert but slow to respond. There is no asterixis."),
    sec("Skin and mucous membranes", "The sclerae and the mucosa under the tongue are visibly jaundiced."),
    sec("Abdomen", "The liver is enlarged, firm, smooth, and tender, and is palpable 4 cm below the right costal margin."),
    sec("Extremities", "There is no peripheral edema."),
])])
F.swap(C, [
    ("cellular mechanisms with her reversible clinical state", "cellular mechanisms with the reversible clinical state"),
    ("response to therapy at her 4-week follow-up visit", "response to therapy at the 4-week follow-up visit"),
    ("demonstrates that her AST has decreased", "demonstrates that the AST has decreased"),
    ("She reports complete alcohol abstinence, active participation in a recovery support program, and excellent appetite with "
     "balanced nutrition.",
     "The client reports drinking no alcohol, taking part in a recovery support program, and having a very good appetite with a "
     "balanced diet."),
    ("Place client in reverse Trendelenburg", "Place the client in reverse Trendelenburg"),
])
it = F.item[C]
assert "chronic alcohol abuse" in it["description"]
it["description"] = it["description"].replace("chronic alcohol abuse", "long-term heavy alcohol use")
F.notes[C] = ("The long 0900 note is now a short note plus Health History and Physical Assessment tabs (on every screen). The "
              "4-week note is in full sentences, and nothing uses he/she. The description says “long-term heavy alcohol use” "
              "instead of “chronic alcohol abuse”. The laboratory and biopsy reports are unchanged.")

# ------------------------------------------------------------------ Case Study 3 (gangrene, septic shock)
C = "case_1782360000003"
F.intro(C, "The emergency department nurse is caring for a 72-year-old male client with long-standing type 2 diabetes mellitus and "
        "advanced peripheral arterial disease (PAD), who has severe, constant pain in the right foot and rapidly spreading "
        "discoloration of the tissue.")
F.notes_tab(C, "nn_1", [
    (0, "1400", "The client arrived by ambulance, accompanied by a daughter, who provided the history. The client appears "
     "lethargic, is diaphoretic, and is shivering. The health history and physical assessment were completed."),
    (4, "1830 (Postoperative SICU)", "The client was transferred from the operating room after a right transmetatarsal "
     "amputation and extensive plantar fascial debridement. Clean surgical margins were obtained. The incision was left open, "
     "and negative pressure wound therapy (wound VAC) is in place at -125 mm Hg continuous suction. The client is receiving IV "
     "piperacillin-tazobactam, IV clindamycin, and IV crystalloids. Blood pressure is 114/72 mm Hg, and heart rate is 88 "
     "beats/min."),
    (5, "Postoperative Day 4", "The client is alert and oriented and is sitting up in bed eating breakfast. Vital signs: T 36.8° "
     "C, P 76 beats/min, RR 16 breaths/min, BP 122/74 mm Hg, SpO<sub>2</sub> 97% on room air. The wound VAC dressing was "
     "changed. The wound bed has clean, beefy red granulation tissue, with no purulent drainage, erythema, or crepitus. The "
     "white blood cell count is 8.4 × 10⁹/L, lactate is 1.2 mmol/L, and serum creatinine has improved to 97 µmol/L. The client "
     "will be transferred to the step-down unit for continued wound therapy, physical therapy, and blood glucose management."),
], [("hx_nn_1", "Health History", [
    sec("Past 3 weeks", "The daughter reports that the client has had severe, burning pain at rest in the right forefoot. The pain "
        "kept the client awake at night and was relieved only briefly by hanging the foot over the edge of the bed. The right "
        "second and third toes first became pale, cold, and numb, then gradually turned dark purple. They finally became dry, "
        "shriveled, hard, and black, with a sharp line of demarcation between the dead tissue and the healthy skin (dry "
        "gangrene)."),
    sec("Past 48 hours", "The black tissue softened and began to drain foul-smelling, brown-yellow fluid. The surrounding forefoot "
        "became swollen, red, and hot."),
    sec("Medical history", "The client has a 25-year history of poorly controlled type 2 diabetes mellitus and severe peripheral "
        "arterial disease (PAD) in both legs. The client had a coronary artery bypass graft many years ago."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("General", "The client appears lethargic, is diaphoretic, and is shivering."),
    sec("Right foot", "A distinct spongy, crackling sensation (subcutaneous crepitus) is palpated across the top of the foot and "
        "extends toward the ankle."),
    sec("Pulses", "The right dorsalis pedis and posterior tibial pulses are not palpable. Only a monophasic signal is heard with "
        "the Doppler."),
])])
F.swap(C, [
    ("The nurse is managing his postoperative critical care.", "The nurse is providing postoperative critical care."),
    ("to inspect his incision every 2 hours", "to inspect the incision every 2 hours"),
    ("infected gangrene, his WBC count", "infected gangrene, the WBC count"),
    ("afebrile, and his amputation site", "afebrile, and the amputation site"),
])
F.notes[C] = ("The long 1400 note is now a short note plus Health History (set out by date) and Physical Assessment tabs (on every "
              "screen). The 1830 and Day 4 notes are in full sentences, and nothing uses he/she. The laboratory, wound and "
              "X-ray reports are unchanged.")

# ------------------------------------------------------------------ Stand-alone questions
Q = "standalone_1783020000002"
F.intro(Q, "A 68-year-old male client visits the outpatient urology clinic and reports increasing difficulty voiding, waking 4 to 5 "
        "times a night to urinate, and a feeling that the bladder never empties completely.")
F.swap(Q, [
    ("<p><strong>Digital Rectal Examination:</strong> Symmetrically enlarged, smooth, firm prostate without palpable nodules or "
     "induration.<br><strong>Bladder Ultrasound (Post-Void):</strong> Residual urine volume 240 mL (normal < 50 mL).<br>"
     "<strong>Urinalysis:</strong> Trace leukocytes, negative nitrites, specific gravity 1.018.</p>",
     sec("Digital rectal examination", "The prostate is symmetrically enlarged, smooth, and firm, with no palpable nodules or "
         "induration.")
     + sec("Bladder ultrasound after voiding", "The residual urine volume is 240 mL (normal: less than 50 mL).")
     + sec("Urinalysis", "Leukocytes: trace. Nitrites: negative. Specific gravity: 1.018.")),
    ("evaluating a 68-year-old male presenting with", "assessing a 68-year-old male client with"),
])
F.notes[Q] = "The introduction and the assessment are in full sentences, without he/she; the findings are the same."

Q = "standalone_1783020000004"
F.swap(Q, [
    ("<p><strong>Right Lower Extremity:</strong> Severe visible reduction in gastrocnemius and quadriceps bulk compared to left "
     "side; right mid-calf circumference 31 cm vs left mid-calf 37 cm; 3/5 motor strength; passive ankle dorsiflexion restricted "
     "to neutral (0 degrees). Skin intact without swelling or erythema.</p>",
     sec("Muscle size", "The right gastrocnemius and quadriceps muscles are visibly much smaller than on the left. The mid-calf "
         "circumference is 31 cm on the right and 37 cm on the left.")
     + sec("Strength and movement", "Muscle strength in the right leg is 3/5. Passive dorsiflexion of the right ankle is limited to "
           "neutral (0 degrees).")
     + sec("Skin", "The skin of the right leg is intact, with no swelling or erythema.")),
])
F.notes[Q] = "The Physical Therapy Assessment is in full sentences under three headings; the findings are the same."

Q = "standalone_1783020000006"
F.intro(Q, "A hospice client with end-stage heart failure has died peacefully in the palliative care unit, surrounded by family.")
F.swap(Q, [
    ("<p><strong>Pronouncement:</strong> Somatic death pronounced at 0415 following absence of apical pulse, respirations, "
     "pupillary light reflex, and corneal reflexes.<br><strong>Post-Mortem Protocol:</strong> Family bereavement support "
     "facilitated; post-mortem care scheduled in accordance with cultural preferences.</p>",
     sec("Pronouncement of death", "Death was pronounced at 0415. The apical pulse, respirations, pupillary light reflex, and "
         "corneal reflexes were absent.")
     + sec("Care after death", "Bereavement support was provided to the family. Post-mortem care is scheduled according to the "
           "family's cultural preferences.")),
])
F.notes[Q] = ("The introduction and the Clinical Record are in full sentences; the facts are the same. The record said “cultural "
              "preferences”; it now says “the family's cultural preferences”.")

Q = "standalone_1783020000007"
F.swap(Q, [
    ("<p><strong>History:</strong> Nulliparous; HPV genotype 16 positive on previous two annual routine screens; Pap smear reported "
     "as HSIL.<br><strong>Procedure:</strong> Diagnostic colposcopy with acetic acid application and targeted transformation zone "
     "biopsies.</p>",
     sec("History", "The client has never given birth. The last two annual screening tests were positive for HPV genotype 16. The "
         "Pap test was reported as high-grade squamous intraepithelial lesion (HSIL).")
     + sec("Procedure", "The client is having a diagnostic colposcopy with acetic acid application and targeted biopsies of the "
           "transformation zone.")),
    ("Vitals: T 36.8° C, P 72 beats/min, BP 118/74 mm Hg.", "Vital signs are T 36.8° C, P 72 beats/min, and BP 118/74 mm Hg."),
    ("{Urine human chorionic gonadotropin pregnancy test is negative.}",
     "{The urine human chorionic gonadotropin pregnancy test is negative.}"),
])
for r in F.item[Q]["screens"][0]["question"]["highlightReasons"]:
    if r["phrase"].startswith("Urine human"):
        r["phrase"] = "The urine" + r["phrase"][5:]
F.notes[Q] = ("The Clinical Summary and two sentences of the highlight passage are in full sentences; the same four phrases are "
              "correct. The reasons shown after Submit follow the new wording.")

F.finish("1017_unit2_charting_patch.json", "2026-12-26T00:15:00.000Z")
