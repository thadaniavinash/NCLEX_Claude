"""The five older case studies of NURS 1021 (Unit 2 CS1, Unit 3 CS1, Unit 6 CS1 to 3): professional charting (user request, 26 Dec 2026;
see charting_fixes.py).

Clinical facts, times and answer keys are unchanged. Run once, on the bank as it was before the patch:
python3 drafts/build_1021_own_charting_fixes.py  ->  drafts/1021_own_charting_patch.json
"""
from charting_fixes import Fixer, note_rows, sec

F = Fixer()
SPLIT = "The first note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes are in full sentences. "
SAME = "The other facts and the answers are the same."
NCSBN = [("Taken from https", "Adapted from https")]


def both(hx, pa):
    return [("hx_nn_1", "Health History", hx), ("pa_nn_1", "Physical Assessment", pa)]


def title(text):
    return f"<p><b>{text}</b></p>"


def tab(iid, tab_id, content, name=None):
    for s in F.item[iid]["screens"]:
        for t in s["leftContent"]["tabs"]:
            if t["id"] == tab_id:
                t["content"], t["title"] = content, name or t["title"]


def above(iid, tab_id, label, block):
    """Puts a title line (or paragraph) above a note, on every screen that has the note."""
    row = f'<p class="nurse-note-row"><span class="nurse-note-time">{label}:</span>'
    n = 0
    for s in F.item[iid]["screens"]:
        for t in s["leftContent"]["tabs"]:
            if t["id"] == tab_id and row in t["content"]:
                t["content"] = t["content"].replace(row, block + row)
                n += 1
    assert n, (iid, label)


def describe(iid):
    d = F.item[iid]["description"]
    assert ", from recognize cues through evaluate outcomes" in d
    F.item[iid]["description"] = d.replace(", from recognize cues through evaluate outcomes", "")


# ------------------------------------------------------------------ Unit 2 Case Study 1 (heart failure)
C = "cardio-case-1"
s5 = F.item[C]["screens"][4]["leftContent"]["tabs"]
nn = next(t for t in s5 if t["id"] == "nn_s5")
s5.remove(nn)
s5.insert(0, {**nn, "id": "nn"})
F.notes_tab(C, "nn", [
    (0, "0730", "The client arrived by ambulance in moderate respiratory distress, accompanied by the client's daughter. The client was placed on a cardiac "
     "monitor. The health history and physical assessment were completed, and vital signs were taken."),
    (1, "0800", "The client's breathing remains labored. The client has a productive cough with small amounts of pink-tinged, frothy sputum. The jugular "
     "veins are distended with the head of the bed elevated to 45 degrees. The abdomen appears slightly distended, and the client reports a feeling of "
     "fullness and bloating. Right upper quadrant tenderness was noted on palpation, and hepatomegaly is suspected. The edema in the lower extremities "
     "is now 2+ pitting, dependent edema."),
    (2, "0815", "The provider examined the client and is writing admission and stabilization orders. The client is sitting on the edge of the stretcher and "
     "gasping for breath. The pulse oximetry reading is 89% on 6 L/min of oxygen by face mask. The heart rate is 108 beats/min, and the blood pressure is "
     "172/98 mm Hg."),
    (3, "0830", "Furosemide 40 mg IV was administered stat. An indwelling urinary catheter was inserted, and 150 mL of concentrated amber urine returned "
     "immediately. Orders for diagnostic tests were received."),
    (5, "1200", "The client's symptoms have improved significantly after IV furosemide. Breathing is comfortable at 18 breaths/min, and the pulse oximetry "
     "reading is 96% on 2 L/min of oxygen by nasal cannula. The plan is to change to oral medications and discharge the client home with close outpatient "
     "follow-up. The nurse is preparing teaching on lifestyle modifications."),
], [("pa_nn_1", "Physical Assessment", [
    sec("Vital signs", "T 36.8° C, P 112 beats/min, RR 30 breaths/min, BP 178/102 mm Hg, pulse oximetry reading 88% on 6 L/min of oxygen by face mask."),
    sec("Respiratory", "Respirations are shallow and labored, and the client has difficulty completing sentences. Bilateral crackles are heard in the lower lung "
        "bases."),
    sec("Cardiovascular", "The cardiac monitor shows sinus tachycardia. There is 1+ pitting edema in both ankles."),
])])
tab(C, "hp", "".join([
    sec("Reason for visit", "The client reports shortness of breath. The client's daughter reports that it has become progressively worse over the last 3 days."),
    sec("Care before arrival", "Oxygen at 6 L/min by face mask was applied, and a peripheral IV line was inserted on the way to the hospital."),
    sec("Medical history", "The client has had primary hypertension for 15 years, which is poorly controlled because the medications have not been taken as "
        "prescribed. The client had a myocardial infarction (MI) 5 years ago."),
    sec("Medications", "The client's medications include lisinopril. The client's daughter reports that the client ran out of blood pressure medications 2 "
        "weeks ago."),
    sec("Social history", "The client has smoked for over 40 years. The client used to smoke 5–10 cigarettes a day and has cut down to 2–3 a day since the MI."),
]), "Health History")
for s in F.item[C]["screens"]:  # Nurses' Notes, Health History, Physical Assessment, then the rest
    order = ["nn", "hp", "pa_nn_1"]
    s["leftContent"]["tabs"].sort(key=lambda t: order.index(t["id"]) if t["id"] in order else 9)
F.swap(C, [("The nurse has reviewed the Lab Results.", "The nurse has reviewed the Laboratory Results from 0930."), ("fluctuation;&nbsp; clients",
                                                                                                                "fluctuation; clients")])
F.notes[C] = ("The first note and the History and Physical are now a short note plus Health History and Physical Assessment tabs; the other notes are in full "
              "sentences, and he/his was removed. " + SAME + "\nTo decide: screen 1 asks about pedal pulses, capillary refill, orientation, and heart sounds, "
              "but the chart records none of them (heart sounds is a correct answer). I did not make up findings.")

# ------------------------------------------------------------------ Unit 3 Case Study 1 (pneumonia, sepsis)
C = "case_1786030000001"
F.notes_tab(C, "nn_case3", [
    (0, "1000", "The client was brought to the ED by the client's adult child. The health history and physical assessment were completed, and vital signs were "
     "taken. A peripheral venous access device (VAD) was placed in the right forearm."),
    (3, "1200", "The nurse was called to the bedside by the adult child, who states that the client “isn't acting right.” The client is difficult to arouse, "
     "pale, and diaphoretic. Vital signs: P 112 beats/min, RR 32 breaths/min, BP 90/62 mm Hg, pulse oximetry reading 91% on oxygen at 2 L/min via nasal "
     "cannula."),
], both([
    sec("Reason for visit", "The adult child reports that the client has had increased shortness of breath since this morning."),
    sec("Past few days", "The adult child reports that the client has had a fever for the past few days and has started to cough up greenish mucus and to report "
        "soreness throughout the body. The adult child states, “Sometimes it seems like my parent is confused.”"),
    sec("Medical history", "The client has a history of hypertension and was hospitalized for atrial fibrillation 6 days ago."),
], [
    sec("Vital signs", "T 38.4° C, P 92 beats/min, RR 22 breaths/min, BP 152/86 mm Hg, pulse oximetry reading 94% on oxygen at 2 L/min via nasal cannula."),
    sec("Neurological", "The client is alert and oriented to person, place, and time."),
    sec("Respiratory", "Breathing appears slightly labored. Coarse crackles (rales) are heard in both lung bases."),
    sec("Cardiovascular", "Pulses are 3+ and irregular. Capillary refill is 3 seconds."),
    sec("Skin", "The skin is slightly cool to the touch and pale pink in tone."),
]))
above(C, "nn_case3", "1000", title("Emergency Department"))
F.swap(C, NCSBN)
describe(C)
F.notes[C] = SPLIT + "The NCSBN credit line now says “Adapted from”. " + SAME

# ------------------------------------------------------------------ Unit 6 Case Study 1 (appendicitis)
C = "case_1781741217820"
docs = F.passage(C, both([
    sec("Reason for visit", "The client reports {0:nausea} and {1:loss of appetite}, as well as {2:vomiting, fever, and constipation for the past 2 weeks}. The client also "
        "reports {3:abdominal pain rated 7/10 on the Numerical Rating Scale for 1 week. The client states, “The abdominal pain started after my 7-year-old "
        "child accidentally kicked me in the stomach.”}"),
    sec("Medical and surgical history", "{6:The client has no significant past medical or surgical history.}"),
    sec("Social history", "{4:The client plays soccer with the child once a week.} {8:The client drinks alcohol only during social occasions, usually 3 beverages.} "
        "{9:The client smokes cigarettes during social occasions.}"),
], [
    sec("Vital signs", "{5:T 39.7° C, P 92 beats/min, RR 22 breaths/min, BP 130/86 mm Hg, pulse oximetry reading 98% on room air.}"),
    sec("Body mass index", "{7:The body mass index (BMI) is 32.}"),
]))
F.notes_tab(C, "nn_1781741217820", [
    (1, "1100", "The client was assessed in the ED for abdominal pain. The health history and physical assessment were completed, and vital signs were taken."),
    (3, "1130", "The primary health care provider was notified of the client's status. The nurse is awaiting orders."),
    (4, "1230", "The client was transported to the radiology department for an abdominal computed tomography (CT) scan."),
    (4, "1245", "A 20-gauge peripheral venous access device (VAD) was inserted into the left hand. The VAD site is patent, without signs of infiltration. 0.9% "
     "sodium chloride (normal saline) is infusing at 75 mL/hr."),
    (4, "1400", "The client reports sudden relief of abdominal pain. Vital signs: T 39.2° C, P 110 beats/min, RR 20 breaths/min, BP 125/86 mm Hg."),
    (4, "1415", "The primary health care provider was notified of the client's status. An order was received for an additional abdominal CT scan. The client was "
     "transported to the radiology department."),
    (5, "1800", "The client was transported to the operating room for an open appendectomy."),
    (5, "2030", "The client was transported to the medical-surgical unit after surgery."),
    (5, "2230", "The client is performing coughing and deep-breathing exercises with the incentive spirometer every hour while awake and postoperative leg "
     "exercises every hour while awake. The nasogastric (NG) tube was removed. The client is drinking clear liquids. The abdomen is boardlike, with diminished "
     "bowel sounds in all quadrants. Rebound tenderness is present."),
], docs)
above(C, "nn_1781741217820", "1100", title("Emergency Department"))
above(C, "nn_1781741217820", "2030", title("Medical-Surgical Unit"))
F.swap(C, NCSBN)
describe(C)
F.notes[C] = (SPLIT + "The passage students highlight on screen 1 uses the same two tabs, with the same phrases, answers and reasons. The NCSBN credit line now says "
              "“Adapted from” on every screen. " + SAME)

# ------------------------------------------------------------------ Unit 6 Case Study 2 (splenic laceration)
C = "case_1786060000002"
F.notes_tab(C, "nn_case2", [
    (0, "0900", "The client appears pale and slightly diaphoretic. A large amount of bruising is present along the left torso and over the left upper quadrant "
     "(LUQ) of the abdomen. Tenderness, guarding, and dullness to percussion were noted on abdominal assessment. Breath sounds are slightly diminished in the "
     "left lung fields, and the client has a productive cough. The electrocardiogram (ECG) shows normal sinus rhythm."),
    (3, "1000", "The physician diagnosed a splenic laceration and a left-sided hemothorax."),
    (4, "1030", "The client was referred for immediate surgery."),
])
above(C, "nn_case2", "0900", title("Emergency Department, Day 1"))
tab(C, "hp_case2", "".join([
    sec("Reason for visit", "The client was struck in the left rib cage by a mechanically pitched baseball in a batting cage last week. The client has not felt well "
        "enough to attend baseball practice since the injury."),
    sec("Surgical history", "The client had an arthroscopic repair of a torn rotator cuff in the left shoulder last year."),
    sec("Neurological", "The client reports feeling light-headed."),
    sec("Pulmonary", "The client reports no shortness of breath but has discomfort in the lower left side of the chest when taking a deep breath."),
    sec("Gastrointestinal", "The client reports a feeling of abdominal fullness and occasional nausea."),
    sec("Musculoskeletal", "The client reports intermittent pain in the left shoulder, rated 6/10 on the Numerical Rating Scale. There is significant bruising to "
        "the shoulder."),
]))
text = ("The client is on postoperative day 3 after a splenectomy and {0:is able to walk in the corridor 3 or 4 times daily with minimal assistance}. {1:Breath "
        "sounds are clear bilaterally.} A left-sided chest tube is in place and attached to a closed-chest drainage system. {2:Tidaling is present in the "
        "water-seal chamber.} {3:The client declines to use the incentive spirometer and states that it causes left-sided chest pain.} {4:The client is using the "
        "prescribed patient-controlled analgesia (PCA) device the maximum number of times every hour and continues to have intermittent nausea and vomiting.} "
        "{5:Urine output is adequate.} {6:The dressing on the abdominal surgical incision is clean, dry, and intact, with no erythema, edema, or drainage.}")
[(_, _, [plain])] = F.passage(C, [("pn_case2_s6", "Progress Notes", [note_rows([("Day 3 0800", text)])])], screen=5)
tab(C, "pn_case2_s6", plain)
F.swap(C, NCSBN + [("The nurse has reviewed the Progress Notes from 0800.", "The nurse has reviewed the Progress Notes from Day 3 0800."),
                   ("tachypnea (RR 24 breaths/min), and borderline pulse oximetry all point to a possible hemothorax compromising oxygenation, which is",
                    "and tachypnea (RR 24 breaths/min) all point to a possible hemothorax that can compromise oxygenation, even though the pulse oximetry "
                    "reading is still 98%. This is")])
describe(C)
F.notes[C] = ("The History and Physical table is now set out under headings, and all notes are in full sentences. The passage students highlight on screen 6 has the "
              "same phrases, answers and reasons. The NCSBN credit line now says “Adapted from” on every screen.\nScreen 3 rationale: “borderline pulse oximetry” "
              "removed, because the reading is 98% (normal). " + SAME)

# ------------------------------------------------------------------ Unit 6 Case Study 3 (peptic ulcer, GI bleed)
C = "case_1786060000003"
F.intro(C, "The nurse is caring for a 54-year-old client with worsening epigastric pain.")
VISIT = title("Community Health Clinic, 1330")
F.notes_tab(C, "gi_notes", [
    (0, "1330", "The client came to the community health clinic because of worsening epigastric pain. The health history and physical assessment were completed, and "
     "vital signs were taken."),
    (2, "0815", "The client was brought to the ED by ambulance after a fall at the local homeless shelter. The client was diagnosed with probable peptic ulcer disease "
     "last week at the community health clinic. The client reports not taking the PPI-triple therapy as prescribed. The client is drowsy but arousable and oriented to "
     "person and place only. The client reports pain of 8/10 in the “stomach area” and several episodes of vomiting today. The client vomited 120 mL of blood "
     "(hematemesis) once while in the ED. Vital signs: T 37.9° C, HR 110 beats/min, RR 16 breaths/min, BP 98/56 mm Hg while lying down, pulse oximetry reading 95% "
     "on room air."),
    (5, "Medical Unit", "The client was transferred to the medical unit after receiving 2 units of packed red blood cells and IV fluid resuscitation in the ED. The "
     "client is alert and oriented to person, place, and time. There have been no further episodes of hematemesis. The client reports pain of 4/10. BP 118/70 mm Hg, "
     "pulse oximetry reading 97% on room air."),
], both([
    VISIT + sec("Reason for visit", "The client reports worsening epigastric pain and anorexia that have continued for the past 2 weeks. The client tries to avoid foods "
                "that make the pain worse, such as onions and garlic. Excessive alcohol also increases the pain."),
    sec("Nutrition", "The client reports not eating well for months. The client states that weight has been about the same for 5 years."),
    sec("Test results", "The client's <i>H. pylori</i> infection is confirmed."),
    sec("Social history", "The client lost a longtime job and became depressed, and the client's partner then “threw” the client out of the house. The client has been "
        "living in the car most nights but stays at the homeless shelter when the weather gets too cold. The client is unemployed. Family members sometimes give the "
        "client money to buy food or gas."),
], [
    VISIT + sec("Vital signs", "T 36.6° C, HR 84 beats/min, RR 18 breaths/min, BP 126/78 mm Hg, pulse oximetry reading 95% on room air."),
    sec("Height and weight", "Weight 68.9 kg (152 lb), height 175.3 cm (5 ft 9 in)."),
    sec("Neurological", "The client is alert and oriented to person, place, and time."),
    sec("Respiratory", "There are no adventitious breath sounds. The client has no shortness of breath."),
    sec("Cardiovascular", "S1 and S2 are present."),
    sec("Gastrointestinal", "Bowel sounds are present in all four quadrants."),
]))
CARE = ("The client was seen by the physician and was prescribed a 14-day course of PPI-triple therapy. Health teaching was done about how to take the medication and the "
        "need for adherence to the medication regimen. The client was discharged with a follow-up clinic visit in 2 weeks.")
above(C, "gi_notes", "1330", title("Community Health Clinic"))
above(C, "gi_notes", "0815", f"<p>{CARE}</p>" + title("Emergency Department, One Week Later"))
F.swap(C, [("The client is seen by the physician and was prescribed", "The client was seen by the physician and was prescribed"),
           ("The nurse reviews the nurses’ note for a 54-year-old client", "The nurse reviews the Nurses' Notes, Health History, and Physical Assessment for a "
            "54-year-old client"),
           ("The nurse reviews the nurses’ note entries for a 54-year-old client", "The nurse reviews the chart of a 54-year-old client"),
           ("SpO2 95% on RA", "SpO2 95% on room air"), ("SpO2 97% on RA", "SpO2 97% on room air"), ("3 L/min via NC", "3 L/min via nasal cannula"),
           ("IV infusion with NS and", "IV infusion with normal saline and"), ("would need FSBG monitoring", "would need finger-stick blood glucose monitoring"),
           ("H. pylori +", "Positive H. pylori test")])
F.swap(C, [('4.2 × 10¹²/L <span style="color:#1d4ed8; font-weight:600;">L</span>', "4.2 × 10¹²/L")])
F.notes[C] = (SPLIT + "Abbreviations such as RA, NC and NS are written out, also in the options. “Oriented × 2” now reads “oriented to person and place only”.\n"
              "The introduction no longer names gastritis/peptic ulcer disease, because that is the answer on screen 2.\nLaboratory Tests: the L (low) flag on the red "
              "blood cells was removed, because 4.2 is within the range shown (4.2–5.7). " + SAME)

F.finish("1021_own_charting_patch.json", "2026-12-26T19:16:00.000Z")
