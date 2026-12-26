"""University of Maryland case studies in NURS 1017 (CS4, 5, 7, 15, 18, 19, 21): professional charting (user request, 26 Dec 2026;
see charting_fixes.py).

Clinical facts, times and answer keys are unchanged. Run once, on the bank as it was before the patch:
python3 drafts/build_1017_maryland_charting_fixes.py  ->  drafts/1017_maryland_charting_patch.json
"""
import re
from charting_fixes import Fixer, note_rows, sec

F = Fixer()
SPLIT = "The first note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes are in full sentences. "
SAME = "The facts and answers are the same. The credit line now says “Adapted from”."
X4 = "oriented to person, place, time, and situation"


def both(hx, pa):
    return [("hx_nn_1", "Health History", hx), ("pa_nn_1", "Physical Assessment", pa)]


def tab(iid, tab_id, content, title=None):
    """Rewrites a tab that holds the same facts on every screen that has it."""
    for s in F.item[iid]["screens"]:
        for t in s["leftContent"]["tabs"]:
            if t["id"] == tab_id:
                t["content"] = content
                t["title"] = title or t["title"]


def finish_case(iid, sides=False):
    """Credit line, and (sides) R/L written out as right/left before a body part."""
    F.swap(iid, [("Taken from the Maryland", "Adapted from the Maryland")])
    if not sides:
        return

    def words(text):
        def one(m):
            before = re.sub(r"<[^>]+>", "", re.sub(r"<(p|td|th|br|li)\b[^>]*>", ".", text[:m.start()])).rstrip(" “*")
            w = {"R": "right", "L": "left"}[m[1]]
            return w.capitalize() if not before or before[-1] in ".:?!" else w
        return re.sub(r"\b([RL])(?=[ -](?:arm|upper|lower|side|leg|hand|wrist|index|radical)\b)", one, text)

    def walk(v):
        return words(v) if isinstance(v, str) else [walk(x) for x in v] if isinstance(v, list) else \
            {k: walk(x) for k, x in v.items()} if isinstance(v, dict) else v
    F.item[iid]["screens"] = walk(F.item[iid]["screens"])


# ------------------------------------------------------------------ CS4 (breast cancer, lymphedema)
C = "case_1790776800004"
F.notes_tab(C, "nn_umd04", [
    (0, "1000", "The client arrived at the oncology clinic with the client's spouse because of right arm symptoms. The health history and physical "
     "assessment were completed, and vital signs were taken. A Doppler ultrasound of the right arm is pending."),
    (2, "1100", "The Doppler ultrasound shows no evidence of clots."),
    (4, "1130", "The client states, “I'm so glad that I don't have a blood clot, but my arm still hurts a lot and I still don't know what is wrong.” "
     "Orders were received for oral acetaminophen, sequential pneumatic compression, and physical therapy."),
    (5, "1400", "Orders were received for discharge home. The prescriptions include acetaminophen 500 mg by mouth every 6 hours as needed for pain. "
     "Outpatient physical therapy was consulted, and home health nursing was consulted for the sequential pneumatic compression device. The client "
     "states, “I am very concerned about how my arm got like this. I am afraid I won't be able to manage at home.”"),
], [("hx_nn_1", "Health History", [
    sec("Reason for visit", "The client is a 48-year-old female who has had weakness, numbness, tingling, and swelling of the right arm for the past 48 "
        "hours. The client states, “My right arm aches and feels tight. I am really worried about what's wrong.”"),
    sec("Cancer history", "The client had a right-sided radical mastectomy with removal of multiple axillary lymph nodes 45 days ago for triple-negative "
        "breast cancer. The client finished the first of six cycles of chemotherapy 10 days ago."),
    sec("Appetite", "The client has had a poor appetite for 9 days."),
    sec("Exposure to illness", "The client has had no known contact with anyone who is sick."),
])])
last = next(t for t in F.item[C]["screens"][5]["leftContent"]["tabs"] if t["id"] == "nn_umd04")
end = "sequential pneumatic compression, and physical therapy."
assert last["content"].count(end) == 1
last["content"] = last["content"].replace(end, end + " Acetaminophen was given by mouth with 240 mL of fluids. The right arm was elevated.")
tab(C, "hp_umd04", "".join([
    sec("General", "The client is alert and oriented and appears anxious."),
    sec("Cardiovascular", "The heart rate is regular. The ECG shows sinus tachycardia."),
    sec("Respiratory", "Breath sounds are clear. The client has no cough or dyspnea. The chest X-ray is clear."),
    sec("Gastrointestinal", "The abdomen is soft and nondistended."),
    sec("Skin", "The skin is warm and dry. There is noticeable swelling of the right arm and hand. The mastectomy incision is healed, without drainage."),
    sec("Venous access", "A single-lumen implantable port is present on the left side."),
]), "Physical Assessment")
F.swap(C, [("Because she is neutropenic, she is watched closely", "Because the client is neutropenic, the nurse watches closely"),
           ("Post-op R radical mastectomy", "Right radical mastectomy"), ("on the R side are avoided", "on the right side are avoided"),
           ("the R hand or arm is not used", "the right hand or arm is not used"), ("A cut on the R hand", "A cut on the right hand")])
finish_case(C, True)
F.notes[C] = (SPLIT + "The History and Physical table is now the Physical Assessment tab. “R” and “L” are written out as right and left, also in the options. " + SAME)

# ------------------------------------------------------------------ CS5 (burns)
C = "case_1790776800005"
F.notes_tab(C, "nn_umd05", [
    (0, "2000", "The client arrived at the emergency department by ambulance with second- and third-degree burns from a house fire that occurred at 1800 "
     "today. The burns encircle both lower extremities (front and back) and are estimated at 36% of the total body surface area. The client weighs 100 "
     "kg (220 lb). Fluid resuscitation was started with IV lactated Ringer's."),
    (0, "2100", "The client was admitted to the burn unit, and vital signs were taken. Morphine sulfate was given for pain, and wound care was provided. "
     "Breath sounds are clear. There is +2 pitting edema in both lower extremities. Pedal pulses are present by Doppler."),
    (5, "2200", "The IV rate was increased. Blood was drawn for laboratory tests, and a portable chest X-ray was done."),
    (5, "2300", "The client has audible stridor."),
])
finish_case(C)
F.notes[C] = "The Nurses' Notes are in full sentences. " + SAME

# ------------------------------------------------------------------ CS7 (compartment syndrome)
C = "case_1790776800007"
F.notes_tab(C, "nn_umd07", [
    (0, "0830", "The client was admitted from the post-anesthesia care unit after open reduction and internal fixation of an open fracture. A fiberglass "
     "cast is in place, and the right leg is elevated. IV fluid is infusing as ordered. The client was medicated for pain before transport. BP 110/72 mm "
     "Hg, HR 90 beats/min, RR 20 breaths/min, T 37.2° C. The pedal pulse of the right leg cannot be assessed because of the cast. Movement of the toes "
     "is limited by pain and the cast. The nurse will monitor for signs of acute complications."),
    (0, "0930", "The client is resting. The nurse will continue to monitor."),
    (0, "1100", "The client reports pain of 10/10 in the right lower extremity. The neurovascular checks were updated."),
    (3, "1115", "BP 82/44 mm Hg, HR 112 beats/min, RR 22 breaths/min, T 37.2° C. The provider was notified of the changes in the client's condition."),
    (5, "1145", "The cast was removed at the bedside. The neurovascular flow sheet was updated."),
    (5, "1245", "BP 116/70 mm Hg, HR 88 beats/min, RR 16 breaths/min, T 37.1° C. The client rates the pain 3/10."),
])
F.swap(C, [("The nurse documented, &ldquo;Will monitor for signs of acute complications.&rdquo;", "The nurse documented, &ldquo;The nurse will monitor for "
            "signs of acute complications.&rdquo;"),
           ("<br>VS and neurovascular checks", "<br>Vital signs and neurovascular checks")])
finish_case(C, True)
F.notes[C] = ("The Nurses' Notes are in full sentences, and the screen 2 introduction quotes the new wording. “R” is written out as right, also in the options "
              "and orders. " + SAME)

# ------------------------------------------------------------------ CS15 (type 2 diabetes, ketoacidosis)
C = "case_1790776800015"
F.intro(C, "The nurse in the emergency department is caring for a 73-year-old male client with a history of type 2 diabetes who has a change in mental "
        "status.")
F.notes_tab(C, "nn_umd15", [
    (0, "1200", "The client was brought to the emergency department by the client's wife because of a change in mental status. The health history and "
     "physical assessment were completed, and vital signs were taken."),
    (1, "1215", "The client voided 30 mL of dark amber urine, which was sent for urinalysis. Blood was drawn for a comprehensive metabolic panel, CBC, and "
     "ABG. An IV of normal saline was started. The capillary glucose is 24.4 mmol/L."),
    (5, "1230", "The client was transferred to the ICU. The IV fluid bolus was given."),
    (5, "1300", "The maintenance IV fluids and the insulin infusion were started."),
    (5, "1330", "The capillary glucose is 24.2 mmol/L. The client is awake, alert, and oriented to person and place and is talking in full sentences. The "
     "client reports no pain. Breath sounds are clear. The client voided 300 mL of clear urine."),
], both([
    sec("Reason for visit", "The client's wife reports that the client woke at 0600 and completed the usual morning routine. At about 1100, the client became "
        "unaware of the surroundings, began sweating profusely, and had slurred speech. This is a change from the client's baseline."),
    sec("Medical history", "The client has type 2 diabetes."),
], [
    sec("Weight", "93 kg (205 lb)."),
    sec("Neurological", "The client is awake and alert. The pupils are equal and reactive to light."),
    sec("Respiratory", "Breath sounds are clear. Respirations are deep and rapid, and the breath has a fruity odor."),
    sec("Cardiovascular", "The cardiac monitor shows sinus tachycardia."),
]))
F.swap(C, [("His medications include", "The client's medications include"), ("is stable and he feels like eating", "is stable and the client feels like "
                                                                             "eating")])
finish_case(C)
F.notes[C] = SPLIT + "He/his was removed, and the introduction now says that the nurse is caring for the client. " + SAME

# ------------------------------------------------------------------ CS18 (laminectomy)
C = "case_1790776800018"
F.notes_tab(C, "nn_umd18", [
    (0, "Day 1 1200", "The client was admitted to the surgical unit after surgery. The health history and physical assessment were completed, and vital signs "
     "were taken. Blood was sent to the laboratory after surgery. The client rates the pain 6/10."),
    (0, "Day 1 1330", "The client rates the pain 3/10 after oxycodone was given."),
    (0, "Day 1 1600", "The neurologic status remains stable. The client reports that the back feels “wet.” The Jackson-Pratt (JP) drain has had 0 mL of "
     "output and is uncompressed, and the surgical dressing is saturated with dark red blood. The client reports bending over to get the call bell from "
     "the floor. The client has not voided since the urinary catheter was removed but reports the urge to void. The client reports that the last bowel "
     "movement was 2 days before surgery."),
    (4, "Day 1 1610", "The JP drain was compressed. The provider was notified of the condition of the dressing and assessed the surgical site. The incision is "
     "open in one area. A new dressing was applied."),
    (4, "Day 2 0900", "The client is alert and " + X4 + ", with no changes in neurologic status. The JP drain output was 50 mL overnight. The provider "
     "removed the JP drain, and the client is to be discharged. The client was fitted for a thoracic-lumbar-sacral orthosis (TLSO) back brace."),
], both([
    sec("Surgery", "The client had an L2–L4 laminectomy with placement of a Jackson-Pratt (JP) drain."),
    sec("Medical history", "The client has type 2 diabetes and has had back pain for 10 years that was not relieved by pain medications."),
], [
    sec("Neurological", "The client is alert and " + X4 + ". The pupils are 3 mm bilaterally. The client reports no numbness or tingling in the extremities. "
        "Strength is 5/5 in all extremities."),
    sec("Surgical site", "The surgical dressing is clean, dry, and intact on arrival. The JP drain had 30 mL of output on arrival to the unit and was "
        "emptied."),
    sec("Urinary", "The urinary catheter was removed at about 1100, before arrival to the unit. The client is due to void."),
]))
F.swap(C, [("when the client bent over to get her call bell; she should be taught", "when the client bent over to get the call bell; the client should be "
            "taught"),
           ("unless she is unable to urinate", "unless the client is unable to urinate"), ("She has not voided 5 hours", "The client has not voided 5 hours"),
           ("Her pain appears", "The pain appears"), ("so she should not pick up her dog", "so the client should not pick up the dog")])
finish_case(C)
F.notes[C] = SPLIT + "She/her was removed. " + SAME

# ------------------------------------------------------------------ CS19 (ischemic stroke)
C = "case_1790776800019"
F.intro(C, "The nurse in the emergency department is caring for a 26-year-old female client with a sudden onset of lightheadedness and generalized weakness of "
        "the left lower and upper extremities.")
docs = F.passage(C, both([
    sec("Reason for visit", "The client is a {0:26-year-old female} of Latin descent who reports {1:lightheadedness}, {2:generalized weakness of the left lower "
        "and upper extremities}, and a {3:sudden headache} after completing a 4-km sprint. The client reports that the symptoms began at about 0900."),
    sec("Other symptoms", "The client reports some nausea but no vomiting. The client also reports increasing numbness of the left side and of the left upper and "
        "lower extremities."),
    sec("Self-care", "The client thought that the cause was dehydration from exercise and drank about 1 L of water. The client {4:took 500 mg of acetaminophen "
        "for pain}, with no improvement."),
    sec("Medical and surgical history", "The client has no significant medical or surgical history."),
    sec("Medications", "The client takes an oral combined hormonal contraceptive."),
    sec("Social history", "The client occasionally {5:drinks 3–4 glasses of wine a week} and {6:vapes with e-cigarettes daily}."),
], [
    sec("Vital signs", "The {7:heart rate is 112 beats/min}, and the {8:blood pressure is 160/100 mm Hg}."),
    sec("Neurological", "The client is awake and alert and is able to express needs."),
    sec("Gastrointestinal", "The abdomen is soft, with bowel sounds in all quadrants."),
    sec("Urinary", "The client is voiding clear yellow urine."),
]))
F.notes_tab(C, "nn_umd19", [
    (0, "1100", "The client arrived in the emergency department. The health history and physical assessment were completed. Continuous cardiac monitoring was "
     "started per protocol."),
    (3, "1130", "20-gauge IV catheters were placed in the right and left antecubital veins per protocol. Blood was drawn, and the results have been returned."),
    (4, "1200", "The client weighs 75 kg. Alteplase 67.5 mg IV was started: 7 mg of the total dose was given as a bolus, and the rest is infusing over 60 minutes, per protocol."),
    (5, "1230", "The client was transferred to the critical care unit."),
], docs)
tab(C, "pn_umd19", note_rows([("Day 2 0800", "The client is awake, alert, and oriented to person, place, and time. The heart rate is 98 beats/min in sinus "
    "rhythm, the blood pressure is 128/86 mm Hg, and the client is afebrile. Bleeding and fall precautions were continued. The client was instructed to use "
    "the call bell for help with walking. The nurse provided stroke education and reviewed the expected outcomes after a stroke, health risk factors, signs "
    "and symptoms, early interventions, follow-up care, and antiplatelet therapy (aspirin) at discharge. The nurse informed the client about the speech and "
    "swallow test, which evaluates oropharyngeal motor function. The nurse also taught the client about the adverse effects of alteplase and the increased "
    "risk of bleeding.")]))
F.swap(C, [("determines whether she needs thickened", "determines whether the client needs thickened"), ("she uses an electric razor", "the client uses an "
            "electric razor"),
           ("so she should explore alternatives", "so the client should explore alternatives"), ("she will take an antiplatelet", "the client will take an "
                                                                                                   "antiplatelet")])
finish_case(C)
F.notes[C] = (SPLIT + "The passage students highlight on screen 1 uses the same tabs, with the same phrases, answers and reasons. The 1200 note now says that the "
              "alteplase was started and is infusing: it said “infused over 60 minutes”, but the transfer at 1230 comes before the hour is up. She/her was "
              "removed. The other facts and the answers are the same. The credit line now says “Adapted from”.")

# ------------------------------------------------------------------ CS21 (thyroid storm)
C = "case_1790776800021"
F.intro(C, "The nurse in the emergency department is caring for a 32-year-old female client with a history of hyperthyroidism who was brought in by the client's "
        "spouse.")
F.notes_tab(C, "nn_umd21", [
    (0, "0900", "The client was placed in a treatment room directly from triage and is accompanied by the client's spouse. The health history and physical "
     "assessment were completed, and vital signs were taken."),
    (4, "0910", "The provider assessed the client. An IV line was established, and the ordered blood work was collected and sent to the laboratory. Vital signs "
     "were reassessed, and the fever is increasing."),
    (5, "0930", "Oxygen was applied at 2 L/min. An ECG was obtained. The fluid bolus was started. Acetaminophen was given, and the cooling blanket was applied."),
    (5, "1000", "The thyroid studies show critically elevated serum T3 and T4. Orders were received for oral methimazole and propranolol."),
    (5, "1100", "The client was reassessed after cooling measures and after oral methimazole, propranolol, and acetaminophen were given as ordered. The client is "
     "sitting up on the stretcher and remains alert and cooperative but still very anxious."),
], both([
    sec("Reason for visit", "The client is a 32-year-old female who reports shortness of breath and palpitations. The client reports no pain."),
    sec("Past week", "The client reports excessive hunger and thirst that are not relieved by eating and drinking and an unexpected weight loss of about 4 kg (9 "
        "lb)."),
    sec("Medical history", "The client has hyperthyroidism."),
], [
    sec("Neurological", "The client is alert and " + X4 + " and appears restless, anxious, and fatigued."),
    sec("Skin", "The skin is flushed and hot to the touch."),
    sec("Eyes", "Both eyes protrude. The client states that this is a change from the client's baseline and that the eyes feel “very dry.”"),
    sec("Respiratory", "Lung sounds are clear. The client has no cough but has intermittent and worsening dyspnea."),
    sec("Cardiovascular", "S1 and S2 are normal. Bilateral pulses are 2–3+."),
    sec("Gastrointestinal", "Bowel sounds are hyperactive in all 4 quadrants."),
]))
finish_case(C)
F.notes[C] = SPLIT + "The introduction now says that the nurse is caring for the client. " + SAME

F.finish("1017_maryland_charting_patch.json", "2026-12-26T19:11:00.000Z")
