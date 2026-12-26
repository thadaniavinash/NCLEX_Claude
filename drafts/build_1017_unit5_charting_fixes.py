"""NURS 1017 Unit 5: professional charting (user request, 26 Dec 2026; see charting_fixes.py).

Clinical facts, times and answer keys are unchanged unless a review note says so. Run once, on the bank as it was before the
patch: python3 drafts/build_1017_unit5_charting_fixes.py  ->  drafts/1017_unit5_charting_patch.json
The diagrams in files/rationale/ (Case Studies 6 to 8) were edited to match (no initials, no he/she).
"""
from charting_fixes import Fixer, sec, note_rows

F = Fixer()
SPO2 = "SpO<sub>2</sub>"


def tab(iid, tab_id, content):
    """Rewrites a tab that holds the same text on every screen that has it."""
    old = {t["content"] for s in F.item[iid]["screens"] for t in s["leftContent"]["tabs"] if t["id"] == tab_id}
    assert len(old) == 1, (iid, tab_id, len(old))
    for s in F.item[iid]["screens"]:
        for t in s["leftContent"]["tabs"]:
            if t["id"] == tab_id:
                t["content"] = content


# ------------------------------------------------------------------ Case Study 1 (photoaging, basal cell carcinoma, melanoma)
C = "case_1782390000001"
F.notes_tab(C, None, [
    (0, "0900", "The client arrived for evaluation of long-standing skin changes and what the client calls two “troublesome spots”. The "
     "health history and physical assessment were completed. Vital signs are stable. Biopsies are planned."),
    (1, "1000", "The dermatologist examined both lesions with a dermatoscope. The lesion on the nose shows branching (arborizing) "
     "telangiectatic vessels, shiny white structures, and blue-gray ovoid nests, and the dermatologist suspects basal cell carcinoma. "
     "The lesion on the back shows an atypical pigment network, irregular globules, and a blue-white veil, and the dermatologist "
     "strongly suspects invasive melanoma. A shave biopsy of the nasal lesion and a full-thickness excisional biopsy of the back "
     "lesion with 2 mm margins were performed. The client tolerated the procedures well. The specimens were sent for "
     "histopathology."),
    (2, "1400 (4 days post-biopsy)", "The pathology reports were received. The nasal lesion is a nodular basal cell carcinoma that "
     "involves the deep margin, and Mohs micrographic surgery is scheduled to preserve as much tissue as possible. The back lesion is "
     "an invasive malignant melanoma of the superficial spreading type, with a Breslow depth of 1.8 mm (intermediate thickness, Clark "
     "level IV), ulceration, and 3 mitoses/mm². The deep and peripheral margins are positive for melanoma in situ. An "
     "ultrasound-guided needle biopsy of the palpable left axillary lymph node was negative for melanoma. A wide local excision with "
     "2 cm margins and a sentinel lymph node biopsy are scheduled. The nurse reviewed the findings and the plan of care with the "
     "client and the client's spouse."),
    (3, "1500", "A teaching session was completed. The client expressed surprise that decades of farming without a shirt contributed to "
     "both the easy bruising (senile purpura) and the melanoma on the back. The nurse reviewed the ABCDE guide for skin "
     "self-examination and provided example photographs. The client's spouse agreed to inspect the client's back every month. Sun "
     "safety (sunscreen, long-sleeved UV-protective clothing, and a wide-brimmed hat) and gentle skin care were reinforced."),
    (4, "1000 (Post-Op Day 2)", "The surgical incisions were assessed. The flap on the right side of the nose is pink and viable, with "
     "a capillary refill of less than 2 seconds. The sutures are intact, and there is no hematoma. The dressing on the left side of "
     "the back was removed with a silicone adhesive remover, and there are no skin tears on the fragile surrounding skin. The 6 cm "
     "linear incision is clean, dry, and well approximated, with mild redness limited to the edges. The client rates the pain 2/10 "
     "with acetaminophen. The client stated that heavy farm work must be avoided for 2 weeks."),
    (5, "1100 (Post-Op Day 10)", "The sutures were removed from the nose and the back. The incisions have healed with clean, flat "
     "scars. The pathology report for the wide local excision shows margins clear of melanoma (more than 2 cm). Two sentinel lymph "
     "nodes from the left axilla were examined, and both are negative for melanoma (0/2; pN0). The melanoma is Stage IIA (pT2b N0 "
     "M0). The oncology team does not recommend adjuvant therapy at this time. Full-body skin examinations are scheduled every 3 "
     "months for 2 years, then every 6 months. The client and the client's spouse described how they will protect the skin from the "
     "sun."),
], [("hx_nn_1", "Health History", [
    sec("Reason for visit", "The client is a 74-year-old male who is seen for evaluation of long-standing skin changes and two skin "
        "lesions."),
    sec("Sun exposure", "The client worked outdoors as a farmer and landscaper for more than 50 years and rarely used sunscreen or "
        "protective clothing."),
    sec("Lesion on the nose", "The client reports that the spot bleeds whenever the face is washed."),
    sec("Lesion on the back", "The client's spouse noticed the lesion 4 months ago and reports that it has become darker and larger."),
    sec("Medical history", "The client has hypertension and osteoarthritis."),
    sec("General health", "The client reports no weight loss or bone pain."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Face and neck", "The skin is yellowed, deeply wrinkled, dry, and coarse."),
    sec("Forearms", "There are several flat purple patches on the backs of both forearms. They do not blanch, and there is no hematoma."),
    sec("Nose", "There is a 6 mm pearly, translucent, pink papule on the right nasal ala, with a central indentation and fine, "
        "branching surface blood vessels."),
    sec("Upper back", "There is an 8 mm pigmented lesion below the left scapula. It is asymmetrical, with irregular, notched borders and "
        "mixed colours (tan, dark brown, jet black, and bluish-red)."),
    sec("Left axilla", "One lymph node is palpable. It is 1.5 cm, firm, mobile, and not tender."),
])])
F.swap(C, [
    ("Biopsy pathology results have returned for the client's two skin lesions. The nurse evaluates the definitive diagnoses.",
     "The pathology results for the client's two skin lesions have been received, and the nurse reviews the diagnoses."),
    ("with the client and his spouse prior to his upcoming definitive oncologic re-excision",
     "with the client and the client's spouse before the re-excision"),
    ("wide local excision with sentinel node biopsy on his back", "wide local excision on the back with a sentinel lymph node biopsy"),
    ("rarely metastasizes, he may cancel all future dermatological appointments",
     "rarely metastasizes, all future dermatological appointments can be cancelled"),
    ("Educate the client and his spouse to perform", "Educate the client and the client's spouse to perform"),
    ("for the client following his wide local re-excision and nasal Mohs surgery",
     "for the client after the wide local re-excision and nasal Mohs surgery"),
    ("the client's understanding of his pathology results", "the client's understanding of the pathology results"),
    ("the prognosis of his nasal basal cell carcinoma", "the prognosis of the nasal basal cell carcinoma"),
    ("Regarding his malignant melanoma", "Regarding the malignant melanoma"),
    ("when the client states he will [[drop2]]", "when the client states a plan to [[drop2]]"),
    ("his skin has become completely immune", "the skin has become completely immune"),
    ("he will require immediate total nasal amputation and systemic high-dose chemotherapy",
     "immediate total nasal amputation and systemic high-dose chemotherapy will be required"),
    ("guaranteed to recur in his lungs", "guaranteed to recur in the lungs"),
    ("the local cure rate exceeds 98%, but he requires regular follow-up", "the local cure rate exceeds 98%, but regular follow-up is needed"),
    ("all brown spots on his skin twice daily", "all brown spots on the skin twice daily"),
    ("and have his spouse check his back each month", "and have the spouse check the back each month"),
])
F.notes[C] = ("The long 0900 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes "
              "are in full sentences. The 1000 note gives the dermatologist's impression as suspected cancers (it said “diagnostic of”), "
              "because the biopsy results come 4 days later. He/his was removed from the introductions, options and sentences. The "
              "facts and answers are the same.")

# ------------------------------------------------------------------ Case Study 2 (impetigo and shingles, two brothers)
C = "case_1782390000002"
F.notes_tab(C, None, [
    (0, "1000", "The mother arrived with both brothers. The health histories and physical assessments of the child (8 years old) and the "
     "older brother (21 years old) were completed. The nurse is preparing for infection control precautions."),
    (1, "1045", "The child's crusted facial lesion was swabbed for a bacterial culture and Gram stain. Fluid from the older brother's "
     "vesicles was swabbed for a varicella-zoster virus (VZV) PCR test. Physical distancing and contact precautions are maintained. The "
     "nurse explained to the mother that bacteria (staphylococci or streptococci) are the suspected cause of the child's rash and that "
     "a virus (varicella-zoster) is the suspected cause of the older brother's rash. Transmission precautions were reviewed for both "
     "brothers."),
    (2, "1130", "The preliminary results were received. The child's Gram stain shows Gram-positive cocci in clusters and chains, "
     "consistent with <i>Staphylococcus aureus</i> and <i>Streptococcus pyogenes</i>. The older brother's VZV PCR test is positive. The "
     "provider ordered topical mupirocin 2% ointment for the child and oral valacyclovir for the older brother. The mother asks, “Can my "
     "older son give his little brother chickenpox or shingles? Can the little one give his sister his face sores?” The nurse provided "
     "teaching about contact precautions and how each infection spreads."),
    (3, "1215", "The nursing plan of care was started. The child will have mupirocin 2% ointment applied three times daily after the "
     "crusts are softened with warm soaks. The mother was taught to keep the child's fingernails short and clean, and to keep the child "
     "home from school until 24 hours after the antibiotic is started. The older brother will take valacyclovir 1,000 mg by mouth three "
     "times daily for 7 days. Treatment is starting within 72 hours of the rash, when it is most effective in reducing the acute pain. "
     "Non-stick dressings were provided to keep the lesions on the right side of the trunk covered."),
    (4, "1300", "The prescriptions were reviewed and dispensed. The older brother took the first dose of valacyclovir with a large glass "
     "of water. The mother demonstrated how to soak the child's crusts and apply a thin layer of mupirocin ointment with a cotton swab. "
     "The mother agreed to keep the child home until tomorrow afternoon, when 24 hours of treatment will be complete. A follow-up visit "
     "is scheduled in 1 week."),
    (5, "1330", "Discharge teaching was completed. The mother stated that facial puffiness or tea-coloured urine can be a sign of kidney "
     "inflammation after a streptococcal infection and that the child would need to be seen again. The older brother stated a plan to "
     "avoid a pregnant sister-in-law until all of the blisters are crusted and dry. The mother and the older brother reported no "
     "further questions."),
], [("hx_nn_1", "Health History", [
    sec("The child: reason for visit", "The child is 8 years old and has crusted sores around the mouth and nose."),
    sec("The child: history", "The mother reports that the child had mosquito bites on the chin 5 days ago and scratched them "
        "persistently. Small blisters appeared 2 days ago, burst, and formed crusts. The mother reports that the sores are itchy."),
    sec("The older brother: reason for visit", "The older brother is a 21-year-old college student who has a painful rash on the right "
        "side of the trunk."),
    sec("The older brother: history", "The older brother reports 4 days of severe burning, tingling, and deep, aching pain along the "
        "right side of the mid-back and ribs. Yesterday morning, red bumps and clustered, fluid-filled blisters appeared in the same "
        "area. The older brother states, “Even my shirt brushing against my rib cage feels like fire.”"),
    sec("The older brother: medical history", "The older brother had chickenpox at age 4 and has never had shingles."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("The child: vital signs", "T 37.1° C, P 92 beats/min, and RR 18 breaths/min."),
    sec("The child: skin", "There are thick, sticky, golden-yellow crusts that look like dried honey around the mouth, the nares, and the "
        "chin. The lesions are weeping, and the child rubs the face constantly."),
    sec("The older brother: skin", "A band of grouped vesicles follows the right T6 dermatome and does not cross the midline. The "
        "vesicles contain clear fluid. There are no pustules or crusts."),
])])
F.swap(C, [
    ("rapid spread of crusted lesions to his chin and cheeks", "rapid spread of crusted lesions around the mouth and nose"),
    ("to keep his shingles vesicles completely covered", "to keep the shingles vesicles completely covered"),
    ("when he states that an unvaccinated person exposed to his open blister fluid could develop",
     "when the brother states that an unvaccinated person exposed to the open blister fluid could develop"),
    ("The nurse conducts detailed discharge counseling and infection control instruction with the mother and brothers.",
     "The nurse provides discharge teaching about infection control to the mother and both brothers."),
])
F.item[C]["description"] = F.item[C]["description"].replace("and his 21-year-old sibling presenting", "and a 21-year-old brother presenting")
F.notes[C] = ("The long 1000 note is now a short note plus Health History and Physical Assessment tabs that cover both brothers; the other "
              "notes are in full sentences. The “chin and cheeks” in a screen 1 option is now “around the mouth and nose”, to match the "
              "chart. The 1045 note now says suspected causes, because the results come at 1130. "
              "He/his was removed. The answers are the same.")

# ------------------------------------------------------------------ Case Study 3 (systemic lupus erythematosus)
C = "case_1782390000003"
F.notes_tab(C, None, [
    (0, "0900", "The client arrived for evaluation of a persistent facial rash and joint pain. The health history and physical assessment "
     "were completed. Blood was drawn for autoantibody tests, and a urine sample was collected for urinalysis."),
    (1, "1100", "The results were reviewed with the rheumatologist. The antinuclear antibody (ANA) test is positive at a high titer "
     "(1:640, homogeneous pattern), and the anti-double-stranded DNA (anti-dsDNA) level is 142 kIU/L. The complement levels (C3 and C4) "
     "are low. The white blood cell count is 3.2 × 10⁹/L. The urinalysis shows 1+ protein (0.3 g/L) and 5 to 10 red blood cells per "
     "high-power field, without casts. The rheumatologist suspects early lupus nephritis. The nurse is preparing to teach the client "
     "about protection from sunlight, kidney monitoring, and immunosuppressive therapy."),
    (2, "1300", "The plan of care was established. The rheumatologist ordered hydroxychloroquine to control the skin disease and prevent "
     "flares, and low-dose oral prednisone for the joint inflammation. The client was taught to avoid sun exposure, to apply a "
     "broad-spectrum sunscreen every day, and to report swelling of the face or legs or frothy urine. A nephrology appointment was "
     "arranged for a 24-hour urine protein collection."),
    (3, "1430", "Teaching was completed. The client stated that sunlight triggered the facial rash after the day at the beach. The client "
     "plans to buy SPF 50 sunscreen, wide-brimmed hats, and a UV-filtering umbrella. A baseline eye examination was booked before "
     "hydroxychloroquine is started. The nurse reviewed the warning signs of a lupus flare (fever, worsening joint pain, swelling of "
     "the legs, and chest pain on breathing)."),
    (4, "1530", "The client thanked the staff for the explanations. The client reported having a sister with atopic dermatitis and a "
     "partner with plaque psoriasis, and commented that each condition needs different skin care: emollients and skin barrier repair for "
     "eczema, topical vitamin D analogues and phototherapy for psoriasis, and strict protection from ultraviolet light for lupus. "
     "Written discharge materials were provided."),
    (5, "1600", "The visit was completed. The client correctly described the disease process, the prevention of flares, the safe use of "
     "the medications, and the symptoms that need urgent care. The follow-up appointments were confirmed: ophthalmology next week, "
     "nephrology in 2 weeks with the 24-hour urine collection, and rheumatology in 6 weeks to repeat the complement and anti-dsDNA "
     "levels. Vital signs are stable."),
], [("hx_nn_1", "Health History", [
    sec("Reason for visit", "The client is a 28-year-old female who is seen for a persistent facial rash and pain in several joints."),
    sec("Symptoms", "Over the past 2 months, the client has had profound fatigue, intermittent low-grade fevers, and morning stiffness in "
        "both hands and wrists that lasts for more than an hour."),
    sec("Facial rash", "Last weekend, after an outdoor family gathering at the beach, the client developed a burning red rash across the "
        "cheeks and the bridge of the nose. The rash has not resolved."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Face", "There is a bright red, slightly raised rash across both cheeks and the bridge of the nose. The nasolabial folds are not "
        "affected."),
    sec("Mouth", "There are two shallow, painless ulcers on the hard palate."),
    sec("Joints", "The knuckle joints (MCP) and middle finger joints (PIP) of both hands are tender, warm, and mildly swollen, and the "
        "grip is weak. There is no joint deformity."),
    sec("Other skin areas", "There are no silvery plaques on the elbows or knees and no thickened skin in the flexural creases."),
])])
F.swap(C, [
    ("The client completes her visit and reviews comparative educational brochures on managing",
     "The client reviews educational brochures that compare inflammatory skin conditions, including managing"),
    ("The client completes her visit and schedules her multi-specialty follow-up visits.",
     "The client completes the visit and schedules follow-up appointments with several specialists."),
    ("as soon as her facial rash fades", "as soon as the facial rash fades"),
    ("to keep her skin warm and improve joint stiffness", "to keep the skin warm and improve joint stiffness"),
    ("photosensitivity management when she states that ultraviolet light", "photosensitivity management when the client states that "
     "ultraviolet light"),
    ("when the client states she will [[drop1]]", "when the client states a plan to [[drop1]]"),
    ("the nurse instructs the client that if a new medication causes widespread blistering with skin peeling, she must [[drop2]].",
     "the nurse instructs the client to [[drop2]] if a new medication causes widespread blistering with skin peeling."),
    ("autoimmune flares throughout her body", "autoimmune flares throughout the body"),
    ("only affects the skin if she stays in the sun for more than 12 consecutive hours",
     "only affects the skin after more than 12 consecutive hours in the sun"),
    ("stop the medication whenever she plans to spend time outdoors", "stop the medication before spending time outdoors"),
    ("discontinue the medication immediately if she develops joint pain", "discontinue the medication immediately if joint pain develops"),
    ("37.6° C (oral) (Low-grade fever)", "37.6° C (oral)"),
    ("142 kIU/L (Marked Elevation)", "142 kIU/L"),
    ("0.62 g/L (Low / Consumed)", "0.62 g/L"), ("0.08 g/L (Low / Consumed)", "0.08 g/L"),
    ("48 mm/hr (Elevated)", "48 mm/h"),
])
F.swap(C, [("The client reviews educational brochures that compare inflammatory skin conditions, including managing inflammatory skin "
            "conditions and avoiding allergic contact triggers.",
            "The client reviews educational brochures that compare inflammatory skin conditions and explain how to avoid allergic contact "
            "triggers.")])
F.notes[C] = ("The long 0900 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes "
              "are in full sentences. The chart no longer interprets the findings for the student (“classic malar distribution”, “Low / "
              "Consumed”, “Marked Elevation” and similar were removed), and early lupus nephritis is given as the rheumatologist's "
              "impression. The joints are now also described as warm, because the screen 1 answer says so. The last sentence of screen 6 "
              "was reordered, and she/her was removed. The answers are the same.")

# ------------------------------------------------------------------ Case Study 4 (flash fire: inhalation injury and burn shock)
C = "case_1782390000004"
F.notes_tab(C, None, [
    (0, "0845", "The client was admitted by trauma stretcher after a gasoline vapour explosion in an enclosed garage. The primary survey, "
     "health history, and physical assessment were completed. Oxygen was started at 15 L/min by non-rebreather mask. The trauma team was "
     "called and is preparing for immediate rapid sequence intubation."),
    (1, "0915", "The trauma team intubated the client without difficulty, and the tube is secured at 23 cm at the teeth. Mechanical "
     "ventilation was started with an FiO<sub>2</sub> of 100% and lung-protective settings. The burn areas were mapped: face (4.5%), "
     "anterior chest and abdomen (18%), whole right arm (9%), and whole left arm (9%), a total of 40.5% TBSA with partial- and "
     "full-thickness burns. The indwelling urinary catheter drained 15 mL of dark amber urine. The stat laboratory results were "
     "received. The fluid requirement is being calculated with the Parkland formula."),
    (2, "0930", "Fluid resuscitation is in progress. The Parkland formula gives 12,960 mL of lactated Ringer's solution for the first 24 "
     "hours. The paramedics infused 500 mL before arrival, so 5,980 mL remains for the first 8 hours after the injury. It is infusing at "
     "about 825 mL/hr over the next 7 hours and 15 minutes through two large-bore peripheral IV lines. Urine output is measured every "
     "hour. Overhead radiant warmers and warm blankets are in use, and the core temperature is 36.4° C. The burns are covered with clean, "
     "dry, sterile sheets. Topical antimicrobials will be started after the client is stabilized."),
    (3, "1130 (Hour 3 Post-Injury)", "The client remains sedated, intubated, and mechanically ventilated. A moderate amount of "
     "soot-tinged mucus was suctioned from the endotracheal tube. There are scattered rhonchi in both lungs. Lactated Ringer's solution "
     "is infusing at 825 mL/hr. Urine output over the past hour was 42 mL (0.52 mL/kg/hr). BP is 104/66 mm Hg and P is 110 beats/min. The "
     "cardiac monitor shows sinus tachycardia with a narrow QRS complex and normal T waves. The room temperature is 31° C, and the "
     "client's core temperature is 36.8° C. The dressings are clean, dry, and intact."),
    (4, "1445 (Hour 6 Post-Injury)", "Urine output over the past hour was 48 mL, and the total for 6 hours is 245 mL (about 41 mL/hr). BP "
     "is 108/68 mm Hg and P is 102 beats/min. Both radial pulses were assessed with a Doppler ultrasound, and the signals are strong and "
     "biphasic. Capillary refill is brisk in the nail beds. Both arms are elevated on pillows. Serum potassium has decreased from 5.8 to "
     "5.1 mmol/L, hematocrit from 0.54 to 0.48 L/L, and lactate from 4.2 to 2.4 mmol/L. About 5,450 mL of lactated Ringer's solution has "
     "been infused since the injury, including the fluid given by the paramedics. The first half of the volume is on schedule to be "
     "completed by Hour 8."),
    (5, "1500 (Hour 30 Post-Burn)", "The client's urine output has increased to 75 to 90 mL/hr without a diuretic. The IV fluid was "
     "changed from lactated Ringer's solution to maintenance D5 0.45% NaCl with 20 mmol/L of potassium chloride. Serum sodium is 138 "
     "mmol/L, potassium 3.8 mmol/L, and hematocrit 0.36 L/L. The arterial blood gas shows a PaO<sub>2</sub> of 128 mm Hg on an "
     "FiO<sub>2</sub> of 40% with PEEP 5 cm H<sub>2</sub>O. Weaning from the ventilator was started. Tangential excision and autografting "
     "of the deep partial-thickness arm burns are scheduled for tomorrow."),
], [("hx_nn_1", "Health History", [
    sec("Reason for admission", "The client is a 34-year-old male industrial mechanic who was burned in a gasoline vapour explosion in an "
        "enclosed auto repair garage 45 minutes before arrival. The paramedics report that the client was trapped in the closed garage "
        "for about 10 minutes."),
    sec("Care before arrival", "The paramedics inserted an IV line and infused 500 mL of lactated Ringer's solution."),
    sec("Weight", "80 kg."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Airway", "The client is awake and speaks in a raspy, strained whisper, with a brassy cough that brings up sooty sputum. The face is "
        "burned, and the eyebrows and nasal hairs are singed. There is soot on the hard palate, posterior pharynx, and uvula, and the "
        "buccal mucosa is mildly swollen. High-pitched inspiratory stridor is audible."),
    sec("Breathing", "Respirations are 28 breaths/min. There are scattered expiratory wheezes in both lungs."),
    sec("Circulation", "The peripheral pulses are thready at 124 beats/min, and BP is 98/62 mm Hg."),
    sec("Neurological", "The Glasgow Coma Scale score is 14. The client is confused and anxious."),
    sec("Skin", "There are severe burns over the anterior torso and the whole surface of both arms, with areas of blistered red dermis and "
        "areas of dry, waxy, leathery eschar."),
])])
F.swap(C, [
    ("The client has been successfully intubated with an 8.0 mm cuffed endotracheal tube to secure his airway. Two large-bore 14-gauge IV "
     "lines and an indwelling Foley catheter have been placed.",
     "The client has been intubated with an 8.0 mm cuffed endotracheal tube. Two large-bore 14-gauge IV lines and an indwelling urinary "
     "catheter have been inserted."),
    ("124 beats/min, sinus tachycardia", "124 beats/min"),
    ("98/62 mm Hg (Hypotension)", "98/62 mm Hg"),
    ("28 breaths/min (Tachypnea, stridor)", "28 breaths/min"),
    ("36.1° C (core temp, hypothermia risk)", "36.1° C (core)"),
    ("0.54 L/L (Hemoconcentration)", "0.54 L/L"), ("5.8 mmol/L (Hyperkalemia)", "5.8 mmol/L"),
    ("132 mmol/L (Mild Hyponatremia)", "132 mmol/L"), ("4.2 mmol/L (Lactic Acidosis)", "4.2 mmol/L"),
])
F.notes[C] = ("The long 0845 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes "
              "are in full sentences. The chart no longer interprets the findings for the student (labels such as “Hemoconcentration”, "
              "“Hyperkalemia” and “Hypotension” in the tables, and “has entered the diuretic phase” at Hour 30, which was the answer on "
              "screen 6). Details added so that the chart supports the screen 1 answers: trapped for about 10 minutes, a brassy cough and "
              "sooty sputum. The core temperature at 0930 is now 36.4° C (it was 37.0° C, too fast a rise from 36.1° C at 0845). At Hour "
              "30, “hypokalemia monitored and replaced” was removed because the potassium is 3.8 mmol/L. The answers are the same.")

# ------------------------------------------------------------------ Case Study 5 (circumferential burn, escharotomy, grafting)
C = "case_1782390000005"
F.notes_tab(C, None, [
    (0, "1600 (Hour 8 Post-Injury)", "The client was transferred from the emergency department. The health history and physical assessment "
     "were completed. Fluid resuscitation is infusing according to the Parkland formula, and urine output is 35 mL/hr. The burn surgeon "
     "was called immediately about the neurovascular findings in the right leg and is on the way to assess the client."),
    (1, "1620", "The burn surgeon arrived at the bedside. The pressure in the right calf compartment is 38 mm Hg (normal is less than 10 to "
     "15 mm Hg). The Doppler signal of the right dorsalis pedis artery can no longer be heard. The surgeon performed an escharotomy at the "
     "bedside under sterile conditions, with incisions along the medial and lateral sides of the right lower leg through the eschar to the "
     "subcutaneous fat. The edges of the eschar separated by 1.5 cm. Bleeding was controlled with electrocautery. Within 5 minutes, the "
     "dorsalis pedis signal was strong, the toes were warm, and capillary refill was less than 2 seconds. The client reports less pain "
     "when the toes are moved. Sterile non-adherent dressings were applied."),
    (2, "1000 (Post-Burn Day 3)", "The client is resting in the burn step-down unit. The escharotomy wounds on the right leg are clean, with "
     "healthy granulation tissue, and the pedal pulses are strong (+2). The deep partial-thickness burns on the right forearm were "
     "cleansed with chlorhexidine and dressed with silver sulfadiazine cream. Enteral nutrition is infusing through a small-bore "
     "nasojejunal tube at 75 mL/hr (target 2,400 kcal and 130 g of protein per day). The client is tolerating it well, without abdominal "
     "distension. Resting energy expenditure is 60% above the predicted basal rate. Serum prealbumin is 110 mg/L (target more than 180 "
     "mg/L). Blood glucose is maintained between 7.0 and 10.0 mmol/L with sliding-scale insulin."),
    (3, "1330", "The physical and occupational therapy assessments were completed. The right ankle is splinted in a neutral position (90 "
     "degrees) with a multipodus boot to prevent foot drop. The right knee is kept in full extension, and the pillows under the knees were "
     "removed. The client was given IV hydromorphone before range-of-motion exercises of the right toes, knee, and shoulder, and took an "
     "active part in the session. Silver sulfadiazine was applied to the right lower leg and forearm and covered with sterile stretch "
     "gauze."),
    (4, "1600 (Post-Op Day 1 / Post-Burn Day 8)", "The client returned to the unit from the post-anesthesia care unit after surgery "
     "yesterday. Meshed split-thickness autografts are in place on the right lower leg and right forearm. The donor site on the left thigh "
     "is dressed with calcium alginate and a semi-permeable film. The right leg is immobilized in a posterior splint and elevated above "
     "heart level on a foam ramp. The pedal pulses are +2 in both feet, and the toes are warm and pink. Enteral nutrition was resumed at "
     "the goal rate of 75 mL/hr. The client reports that the pain is controlled with patient-controlled analgesia (PCA)."),
    (5, "1100 (Post-Burn Day 21)", "The discharge assessment was completed. More than 95% of the skin graft area on the right leg and forearm "
     "has taken, and the grafts are clean and intact. The donor site on the left thigh has healed. Custom pressure garments were fitted for "
     "the right arm and leg, and the client can put them on and take them off with help from family. Daily skin care with a plain, "
     "unscented moisturizer was reviewed. The client was asked to describe the plan for pressure garments, skin care, and sun protection "
     "at home. Outpatient burn therapy and a clinic follow-up visit are scheduled."),
], [("hx_nn_1", "Health History", [
    sec("Reason for admission", "The client is a 42-year-old female chef who was burned by boiling oil 8 hours ago, when a commercial deep "
        "fryer tipped over."),
    sec("Current symptoms", "The client reports tingling and numbness spreading across the right foot, and severe, deep pain in the right "
        "lower leg."),
    sec("Weight", "68 kg."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Burn size", "24% TBSA."),
    sec("Right thigh", "The burned skin is red, moist, and blistered. The client reports that it is very painful."),
    sec("Right lower leg", "There is a circumferential burn from the knee to the ankle, with dry, white-tan, leathery eschar. The client does "
        "not feel a pinprick on the eschar. The calf is hard and tense on palpation. The client cries out in severe pain when the toes are "
        "moved upward passively."),
    sec("Right foot", "The foot is pale and cooler than the left foot. Capillary refill in the great toe is 4 to 5 seconds. The dorsalis "
        "pedis pulse is not palpable, and the Doppler signal is faint and monophasic."),
    sec("Right forearm", "There are circumferential deep partial-thickness burns."),
])])
F.swap(C, [
    ("burns across her right upper and lower extremities", "burns of the right arm and leg"),
    ("The surgical team prepares for emergency intervention. The nurse documents",
     "The surgical team responds to the emergency. The nurse documents"),
    ("for the client before and after her tangential excision and autografting", "for the client before and after the tangential excision and "
     "autografting"),
    ("burns of her right leg and forearm, with split-thickness autografts harvested from her unburned left thigh",
     "burns of the right leg and forearm, with split-thickness autografts taken from the unburned left thigh"),
    ("the nurse instructs the client that she will need to wear [[drop1]]", "the nurse instructs the client to wear [[drop1]]"),
    ("118 beats/min, sinus tachycardia", "118 beats/min"),
])
F.notes[C] = ("The long 1600 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes "
              "are in full sentences. The chart no longer interprets the findings for the student (“full-thickness third-degree” for the "
              "leg, “diagnostic of compartment syndrome”, “reflecting ongoing catabolism”). The Day 21 note no longer states how long the "
              "garments are worn or the sun protection, which were the answers on screen 6. On Post-Op Day 1 the client returned from the "
              "recovery unit after surgery “yesterday” (it read as if the transfer had just happened). She/her was removed. The answers "
              "are the same.")

# ------------------------------------------------------------------ Case Study 6 (house fire, inhalation injury)
C = "case_1782390000006"
N0305 = [
    "The client is tearful and repeatedly asks about the family dog.",
    "The client is oriented to person only and is unsure of the time and place.",
    "The voice is hoarse, with a frequent cough",
    "that produces black-tinged sputum.",
    "The nasal hairs and eyebrows are singed, and there is soot around the nose and mouth.",
    "Expiratory wheezes are heard in both lungs.",
    "The client rates the chest pain 9/10.",
    "The whole right arm, from shoulder to wrist on all sides, is waxy white and tan, dry, and leathery. It does not blanch, and the client "
    "feels no pain when it is touched.",
    "The client is wearing a wedding ring on the right hand and a metal watch on the right wrist.",
]
T0305 = ("{0} {1} The client reports a headache and nausea. {2} {3} {4} The face is red and dry, without blisters. {5} The anterior chest and "
         "abdomen are bright red and moist, with intact blisters of different sizes, and blanch with pressure. {6} {7} {8} The right radial "
         "pulse is 2+, and capillary refill is 3 seconds.")
F.notes_tab(C, "c1_notes", [
    (1, "0305", T0305.format(*N0305)),
    (3, "0340", "The client's voice is more hoarse, and a high-pitched inspiratory sound can now be heard at rest. The oxygen was changed "
     "to a non-rebreather mask. The provider, respiratory therapist, and anesthesiologist are preparing for endotracheal intubation. The "
     "fingers of the right hand are cool and pale, capillary refill is 5 seconds, and the right radial pulse is faint (1+). The client "
     "reports numbness and tingling in the right fingers. The right forearm feels tense on palpation. Two large-bore IV catheters were "
     "inserted in unburned skin of the left arm."),
])
S0 = F.item[C]["screens"][0]["question"]
marked = ["{" + t + ("|correct}" if i in (1, 2, 3, 4, 5) else "}") for i, t in enumerate(N0305)]
S0["highlightTabs"][0]["content"] = "0305: " + T0305.format(*marked)
assert len(S0["highlightReasons"]) == len(N0305)
order = ["tearful", "Oriented", "Voice", "producing", "Nasal", "Expiratory", "rates", "Entire", "Wearing"]
for r, first, t in zip(S0["highlightReasons"], order, N0305):
    assert r["phrase"].startswith(first), r
    r["phrase"] = t
tab(C, "c1_hp",
    sec("Reason for admission", "The client is a 46-year-old male who was brought in by paramedics after a house fire that began at about "
        "0215. Firefighters found the client in a smoke-filled bedroom.")
    + sec("Medical history", "The client has hypertension and takes lisinopril 10 mg daily.")
    + sec("Allergies", "No known drug allergies.")
    + sec("Immunizations", "The tetanus immunization status is unknown.")
    + sec("Weight", "80 kg (stated)."))
tab(C, "c1_notes3", note_rows([("Post-injury Day 5",
    "An escharotomy of the right arm was performed on arrival at the burn centre. The client was extubated on day 3. IV morphine is given 30 "
    "minutes before each dressing change. Silver sulfadiazine and non-adherent dressings are applied to the anterior trunk twice "
    "daily.<br><br>Urine output has averaged 55 mL/h over the past 24 hours. The right hand is warm, capillary refill is 2 seconds, and the "
    "right radial pulse is 2+. " + SPO2 + " is 96% on oxygen at 2 L/min by nasal cannula. The lungs are clear, and the client speaks in full "
    "sentences. The client rated the pain 3/10 during a dressing change. There is green-yellow, foul-smelling drainage from the chest wound, "
    "with redness extending 2 cm beyond the wound edge. T is 38.9° C, and the WBC count is 17.4 × 10⁹/L.")]))
F.swap(C, [
    ("Smoke inhalation injury: D.R.'s findings", "Smoke inhalation injury: the client's findings"),
    ("Tearful, asking about his dog:</b> an expected emotional response. He will need support once he is stable.",
     "Tearful, asking about the family dog:</b> an expected emotional response. The client will need support once stable."),
    ("like D.R.'s chest and abdomen", "like this client's chest and abdomen"),
    ("ABCDE applied to D.R.:", "ABCDE applied to this client:"),
    ("Burn depth decides what counts: D.R.'s face", "Burn depth decides what counts: the client's face"),
])
F.notes[C] = ("The History and Physical is set out under headings, and the Nurses' and Progress Notes are in full sentences. The passage "
              "students highlight on screen 1 was reworded in the same way (the same nine phrases, the same five correct answers), with its "
              "reasons matched to the new wording. The initials “D.R.” and he/his were removed from the rationales and the diagrams. The "
              "facts and answers are the same.")

# ------------------------------------------------------------------ Case Study 7 (herpes zoster ophthalmicus)
C = "case_1782390000007"
F.notes_tab(C, "c2_notes", [
    (1, "1030", "The client reports 3 days of burning, tingling pain over the left forehead and scalp, fatigue, and feeling “like I was "
     "getting the flu.” The client noticed clusters of blisters yesterday. There are grouped vesicles on a red base over the left forehead, "
     "left scalp, and left upper eyelid, and one vesicle on the tip of the nose. The lesions stop at the midline. The left eye is red and "
     "tearing. The client states that the eye “feels gritty”, that light hurts the eyes, and that vision in the left eye is blurry. The "
     "client rates the pain 8/10 and describes it as burning and worse with light touch."),
])
tab(C, "c2_hp",
    sec("Reason for visit", "The client is a 72-year-old female who has a painful rash on the left side of the face and scalp.")
    + sec("Medical history", "The client has rheumatoid arthritis and type 2 diabetes. The client had chickenpox as a child and has not "
          "received a shingles vaccine.")
    + sec("Medications", "Methotrexate 15 mg by mouth once weekly, prednisone 7.5 mg by mouth daily, and metformin.")
    + sec("Social history", "The client lives with a daughter, a son-in-law, and a 4-month-old grandson, and cares for the infant during the "
          "day.")
    + sec("Weight", "60 kg."))
tab(C, "c2_notes2", note_rows([("1400",
    "The client was admitted for IV antiviral therapy. The ophthalmologist confirmed that the left eye is involved and prescribed topical eye "
    "medications. The lesions remain limited to the left forehead, scalp, upper eyelid, and tip of the nose. The client is being assessed "
    "for disseminated infection. The client rates the pain 8/10. The admission creatinine is 78 µmol/L. The client's daughter asks whether "
    "the baby can visit this evening.")]))
tab(C, "c2_notes3", note_rows([("Hospital Day 4",
    "Disseminated infection was ruled out on day 2. Discharge is possible tomorrow. The nurse is reviewing today's flowsheet and the "
    "discharge teaching with the client.")]))
F.swap(C, [
    ("Provides daytime care for her 4-month-old grandson", "Provides daytime care for a 4-month-old grandson"),
    ("daytime care of her 4-month-old grandson", "daytime care of a 4-month-old grandson"),
    ("to improve her immune response", "to improve the immune response"),
    ("to the eye clinic for her slit-lamp examination", "to the eye clinic for a slit-lamp examination"),
    ("and prepares her by ", "and prepares the client by "),
    ("to contain her respiratory secretions", "to contain respiratory secretions"),
    ("far below what her intake should produce", "far below what the intake should produce"),
    ("Once all lesions are crusted, she is no longer considered infectious.", "Once all lesions are crusted, the client is no longer "
     "considered infectious."),
    ("Her age, the vesicles", "The client's age, the vesicles"),
    ("L.T.'s rash (forehead", "The client's rash (forehead"),
    ("the symptoms L.T. already has", "the symptoms the client already has"),
    ("precautions for L.T. until", "precautions for the client until"),
])
F.notes[C] = ("The History and Physical is set out under headings, and all Nurses' Notes are in full sentences. The initials “L.T.” and "
              "she/her were removed from the questions, rationales and diagrams. The facts and answers are the same.")

# ------------------------------------------------------------------ Case Study 8 (erythroderma)
C = "case_1782390000008"
F.notes_tab(C, "c3_notes", [
    (1, "2140", "The client reports that redness has spread over “my whole body” in the past 3 days, with skin peeling in sheets, intense "
     "itching and burning, and shaking chills. The client states, “I can't get warm.” The client is dizzy when standing. There is bright "
     "redness with fine scaling and peeling over about 90% of the body, including the palms and soles. The oral mucosa is dry. There is 2+ "
     "pitting edema in both ankles. Several fingernails are pitted and ridged, and there are scratch marks on both forearms. The client is "
     "tearful and states, “I've stopped leaving the house. People stare.”"),
])
tab(C, "c3_hp",
    sec("Reason for admission", "The client is a 54-year-old male who has had plaque psoriasis for 20 years and now has redness and peeling "
        "over most of the body.")
    + sec("Treatment history", "A dermatologist managed the psoriasis with methotrexate once weekly. The client stopped taking it 6 weeks ago, "
          "after being laid off and losing drug coverage. Two weeks ago, a walk-in clinic prescribed a short course of oral prednisone for a "
          "flare, and the client finished it 5 days ago.")
    + sec("Alcohol use", "Since stopping work, the client drinks “6 to 8 beers a day.”")
    + sec("Family history", "The client's father has psoriasis.")
    + sec("Weight", "92 kg."))
tab(C, "c3_notes2", note_rows([("Hospital Day 3",
    "BP is 118/72 mm Hg with no orthostatic change, P is 88 beats/min, and T is 36.9° C. The potassium level is 3.9 mmol/L. The alcohol "
    "withdrawal scores are 2 to 4. The dermatologist plans to start infliximab (a biologic) by IV infusion today. The client states, “I "
    "stopped the methotrexate because I lost my job and my drug plan. I hate the way people look at my skin. I really do want to cut down on "
    "drinking.”")]))
tab(C, "c3_notes3", note_rows([("Hospital Day 7",
    "The first infliximab infusion was completed on day 3 without a reaction. The nurse is reviewing today's findings before discharge "
    "planning.")]))
F.swap(C, [
    ("His temperature of 35.6° C is most likely", "The temperature of 35.6° C is most likely"),
    ("What J.M.'s skin is losing", "What the client's skin is losing"),
    ("He has not stopped drinking long enough for significant withdrawal", "The client has not stopped drinking long enough for significant "
     "withdrawal"),
    ("even while he is intravascularly depleted. No IV", "even while the client is intravascularly depleted. No IV"),
    ("that he stopped methotrexate and", "that the client stopped methotrexate and"),
    ("(he is tearful and isolating) and are addressed once he is physiologically stable", "(the client is tearful and isolating) and are "
     "addressed once the client is physiologically stable"),
    ("the form J.M. has had for 20 years", "the form the client has had for 20 years"),
    ("he drinks 6 to 8 beers a day", "the client drinks 6 to 8 beers a day"),
    ("would worsen his hemodynamic instability", "would worsen the hemodynamic instability"),
    ("low albumin while he is intravascularly depleted", "low albumin while the client is intravascularly depleted"),
    ("and he is unstable.", "and the client is unstable."),
    ("can be stopped once his skin clears", "can be stopped once the skin clears"),
    ("support his plan to reduce alcohol intake", "support the client's plan to reduce alcohol intake"),
    ("teach him to report fever", "teach the client to report fever"),
    ("support his plan to cut down on alcohol", "support the client's plan to cut down on alcohol"),
    ("the root cause of his non-adherence", "the root cause of the non-adherence"),
    ("the psychosocial impact of his skin disease", "the psychosocial impact of the skin disease"),
    ("The same crust on J.M.'s excoriation", "The same crust on this client's excoriation"),
])
F.notes[C] = ("The History and Physical is set out under headings, and all Nurses' Notes are in full sentences. The initials “J.M.” and "
              "he/his were removed from the questions, rationales and diagrams. The facts and answers are the same.")

# ------------------------------------------------------------------ Stand-alone questions
Q = "standalone_1783050000002"
F.swap(Q, [
    ("A 4-year-old child attending daycare presents with a 4-day history of worsening clustered sores around the mouth and anterior nares.",
     "A 4-year-old child who attends daycare has had sores around the mouth and nose for 4 days, and they are getting worse."),
    ("<p><strong>Perioral & Nasal Area:</strong> Multiple erythematous papules and ruptured vesicles covered with confluent, thick, sticky "
     "amber/honey-colored crusts; child actively scratches face.<br><strong>Lymph Nodes:</strong> Mild, non-tender bilateral submandibular "
     "lymphadenopathy.<br><strong>Systemic:</strong> Temperature 37.1° C; child is alert, energetic, and playful.</p>",
     sec("Mouth and nose", "There are several red papules and ruptured vesicles covered with thick, sticky, amber (honey-coloured) crusts. The "
         "child is scratching the face.")
     + sec("Lymph nodes", "The submandibular lymph nodes are slightly enlarged on both sides and are not tender.")
     + sec("General condition", "T is 37.1° C. The child is alert, energetic, and playful.")),
])
F.notes[Q] = "The introduction and the Dermatological Exam tab are in full sentences; the findings are the same."

Q = "standalone_1783050000003"
F.swap(Q, [
    ("A 35-year-old client presents with an 8-month history of itchy, scaly patches over both elbows, anterior knees, and posterior scalp that "
     "worsen during stressful periods.",
     "A 35-year-old client reports itchy, scaly patches on both elbows, the knees, and the back of the scalp for the past 8 months. The "
     "patches get worse during stressful periods."),
    ("<p><strong>Integumentary Findings:</strong> Symmetrically distributed, well-circumscribed salmon-pink plaques with overlying thick, "
     "micaceous, silvery-white scales over bilateral extensor elbows and patellar regions.<br><strong>Special Tests:</strong> Auspitz sign "
     "positive (pinpoint capillary bleeding upon scraping scale); nail pitting and oil drop discoloration noted on multiple fingernails.</p>",
     sec("Skin", "There are well-defined, salmon-pink plaques covered with thick, silvery-white scales on both elbows and both knees. Small "
         "points of bleeding appear when a scale is scraped off.")
     + sec("Nails", "Several fingernails are pitted and have yellow-brown (oil drop) discoloration.")),
    ("such as bilateral elbows, knees, and the presacral scalp", "such as the elbows and knees, and for the scalp and sacral area"),
])
F.notes[Q] = ("The introduction and the Physical Examination tab are in full sentences. The option “presacral scalp” (no such place) is now "
              "“the scalp and sacral area”. The chart describes the pinpoint bleeding without naming the Auspitz sign. The answers are the "
              "same.")

Q = "standalone_1783050000004"
F.swap(Q, [
    ("<p><strong>Burn Distribution:</strong><br>- Entire right upper extremity (circumferential arm, forearm, hand): 9%<br>- Anterior chest "
     "and anterior abdominal wall: 18%<br>- Anterior right thigh, leg, and dorsum of foot: 9%<br>Total calculated burn surface area = 36% "
     "TBSA.</p>",
     sec("Right arm", "The arm, forearm, and hand are burned on all sides.")
     + sec("Trunk", "The front of the chest and abdomen is burned. The back is not burned.")
     + sec("Right leg", "The front of the thigh and lower leg and the top of the foot are burned. The back of the leg is not burned.")
     + sec("Other areas", "The head and neck, left arm, left leg, and perineum are not burned.")),
])
F.notes[Q] = ("The Anatomical Burn Mapping tab listed the percentages and the total (36% TBSA), which gave the answer away. It now describes "
              "the burned areas only; the calculation is still in the rationale.")

Q = "standalone_1783050000005"
F.swap(Q, [
    ("<p><strong>Hour 8 Post-Injury:</strong> Right hand is pale and cool; right radial pulse is no longer palpable and only faintly audible "
     "by ultrasonic Doppler; capillary refill > 4 seconds; client reports intense tingling, numbness in fingers, and severe throbbing deep "
     "muscular forearm pain. Forearm is tense and board-like on palpation.</p>",
     sec("Hour 8 after the injury", "The right hand is pale and cool. The right radial pulse can no longer be palpated and is only faintly "
         "audible with a Doppler ultrasound. Capillary refill is longer than 4 seconds. The client reports intense tingling and numbness in "
         "the fingers and severe, throbbing, deep pain in the forearm. The forearm is tense and hard on palpation.")),
])
F.notes[Q] = "The Neurovascular Assessment is in full sentences; the findings are the same."

Q = "standalone_1783050000006"
F.swap(Q, [
    ("<p><strong>Primary Survey:</strong> Airway patent; singed nasal hairs; hoarse voice; spontaneous respirations at 28 breaths/min; SpO2 "
     "94% on room air; blood pressure 92/58 mm Hg, pulse 124 beats/min.<br><strong>Wounds:</strong> Extensive blistering and leathery eschar "
     "across chest, abdomen, and both arms.</p>",
     sec("Airway", "The airway is patent. The nasal hairs are singed, and the voice is hoarse.")
     + sec("Breathing", "RR is 28 breaths/min, and " + SPO2 + " is 94% on room air.")
     + sec("Circulation", "BP is 92/58 mm Hg, and P is 124 beats/min.")
     + sec("Wounds", "There are extensive blisters and leathery eschar across the chest, abdomen, and both arms.")),
])
F.notes[Q] = "The Trauma Bay Admission tab is in full sentences; the findings and values are the same."

Q = "standalone_1783050000007"
F.swap(Q, [
    ("A 48-year-old client with Fitzpatrick skin type II presents after a spouse noticed a rapidly darkening, irregular mole on the mid-back.",
     "A 48-year-old client with fair skin (Fitzpatrick type II) is seen because the client's spouse noticed a mole on the back that is "
     "quickly becoming darker."),
    ("<p><strong>Lesion Location:</strong> Left infrascapular back.<br><strong>Clinical History:</strong> History of multiple blistering "
     "sunburns during adolescence; positive family history of melanoma in a maternal aunt.<br><strong>Biopsy Plan:</strong> Scheduled for "
     "full-thickness complete excisional biopsy with 2 mm margins.</p>",
     sec("Location", "The lesion is on the left side of the back, below the scapula.")
     + sec("History", "The client had several blistering sunburns during adolescence. A maternal aunt had melanoma.")
     + sec("Plan", "A full-thickness excisional biopsy with 2 mm margins is scheduled.")),
])
F.notes[Q] = ("The introduction and the Dermoscopy Examination tab are in full sentences. The highlight passage was already in full sentences "
              "and is unchanged.")

Q = "standalone_1783050000010"
F.swap(Q, [
    ("<p><strong>Vitals:</strong> Core Temperature 38.3° C, Heart Rate 112 beats/min, Blood Pressure 128/78 mm Hg.<br><strong>Indirect "
     "Calorimetry:</strong> Resting energy expenditure 3,400 kcal/day (185% of predicted basal metabolic rate).<br><strong>Urinary "
     "Nitrogen:</strong> 24-hour urinary urea nitrogen demonstrates severe negative nitrogen balance (-18 g/day).</p>",
     sec("Vital signs", "The core temperature is 38.3° C, P is 112 beats/min, and BP is 128/78 mm Hg.")
     + sec("Indirect calorimetry", "The resting energy expenditure is 3,400 kcal/day (185% of the predicted basal metabolic rate).")
     + sec("Nitrogen balance", "The 24-hour urine collection shows a nitrogen balance of −18 g/day.")),
])
F.notes[Q] = "The Metabolic Panel tab is in full sentences; the values are the same."

F.finish("1017_unit5_charting_patch.json", "2026-12-26T15:30:00.000Z")
