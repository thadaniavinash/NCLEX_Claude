"""NURS 1017 Unit 7: professional charting (user request, 26 Dec 2026; see charting_fixes.py).

Clinical facts, times and answer keys are unchanged unless a review note says so. Run once, on the bank as it was before the
patch: python3 drafts/build_1017_unit7_charting_fixes.py  ->  drafts/1017_unit7_charting_patch.json
"""
import re
from charting_fixes import Fixer, note_rows, sec

F = Fixer()
SPLIT = ("The first note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes are in full "
         "sentences. ")
HIGHLIGHT = "The passage students highlight on screen 1 uses the same tabs, with the same phrases, answers and reasons in the new wording. "
SAME = "The facts and answers are the same."
OTHERS = "The other facts and the answers are the same."
STEM = "The nurse reviews the client's history and assessment. <b>Highlight</b>"
STEM_VS = "The nurse reviews the client's history, assessment, and vital signs. <b>Highlight</b>"
OLD_STEM = "The nurse reviews the Nurses' Notes. <b>Highlight</b>"
OLD_STEM_VS = "The nurse reviews the Nurses' Notes and the Vital Signs. <b>Highlight</b>"
X4 = "oriented to person, place, time, and situation"


def both(hx, pa):
    return [("hx_nn_1", "Health History", hx), ("pa_nn_1", "Physical Assessment", pa)]


def history(iid, tab_id, content):
    """An existing History and Physical tab becomes the Health History, before the Physical Assessment."""
    for s in F.item[iid]["screens"]:
        tabs = s["leftContent"]["tabs"]
        t = next(t for t in tabs if t["id"] == tab_id)
        t.update(title="Health History", content="".join(content))
        tabs.remove(t)
        tabs.insert(next(i for i, x in enumerate(tabs) if x["id"] == "pa_nn_1"), t)


# ------------------------------------------------------------------ Case Study 1 (ischemic stroke, alteplase)
C = "case_1782410000001"
docs = F.passage(C, both([
    sec("Reason for visit", "The client is a 68-year-old male with sudden difficulty speaking."),
    sec("Onset", "The client's wife states that the client {0:went to bed feeling fine at 2200 last night}. The client {1:woke at 0730 at the usual "
        "baseline and was eating breakfast at 0800 when the client suddenly dropped a coffee mug and could not get words out clearly}."),
    sec("Medical history", "The client has hypertension (diagnosed 12 years ago), paroxysmal atrial fibrillation, hyperlipidemia, type 2 diabetes "
        "mellitus, and {7:gastroesophageal reflux disease (GERD)}."),
    sec("Surgical history", "The client had a {8:laparoscopic cholecystectomy 8 years ago}."),
    sec("Medications", "The client takes lisinopril 20 mg daily, metoprolol succinate 50 mg daily, atorvastatin 40 mg daily, metformin 1,000 mg twice "
        "daily, and pantoprazole 40 mg daily, all by mouth. The client's wife reports that the client {10:stopped taking the prescribed apixaban 3 "
        "months ago because of out-of-pocket costs}."),
    sec("Social history", "The client is a {9:retired accountant}, lives with the client's wife, and quit smoking 10 years ago."),
], [
    sec("Weight", "82 kg."),
    sec("General", "The client is awake and appears frustrated when trying to speak."),
    sec("Speech", "{2:Speech is halting, effortful, and non-fluent, but the client follows 1-step commands} (“squeeze my hand,” “close your eyes”)."),
    sec("Face", "{3:The right nasolabial fold is flattened, and the smile is asymmetrical.}"),
    sec("Strength", "{4:The right arm drifts down to the bed within 3 seconds when held extended. The right leg drifts but does not touch the bed "
        "within 5 seconds (strength 4/5).} {5:The left arm and leg have full strength (5/5).}"),
    sec("Cough", "{6:The cough is weak when the client clears the throat.}"),
    sec("Stroke scale", "The National Institutes of Health Stroke Scale (NIHSS) score is 11."),
]), keep=["Vital Signs"])
F.label(C, "0950", "0952", [("Nurses' Notes from 0950 and 1015", "Nurses' Notes from 0952 and 1015")])
F.notes_tab(C, "nn", [
    (0, "0915", "The client arrived in the emergency department by ambulance with sudden difficulty speaking. The client's wife is present and "
     "gave the health history."),
    (0, "0920", "A rapid neurological assessment was completed. A Code Stroke was activated."),
    (4, "0952", "The BP is 176/98 mm Hg after labetalol 10 mg IV was given at 0945. The alteplase 7.4 mg IV bolus was given, and the 60-minute "
     "infusion was started on a dedicated line. Neurological checks and vital signs are being done every 15 minutes."),
    (4, "1015", "The client suddenly became restless, groaned, and clutched the left side of the head with the left hand 23 minutes after the "
     "alteplase was started. The client does not open the eyes to voice. The client opens the eyes to a painful stimulus, localizes the "
     "stimulus, and makes incomprehensible sounds. The Glasgow Coma Scale score is 9 (it was 14). The client vomited 150 mL of clear fluid. "
     "The left pupil is 6 mm and sluggish to light, and the right pupil is 3 mm and brisk. Respirations are irregular."),
    (5, "1030", "The alteplase was stopped at 1016, after about 33 mg had been given. Cryoprecipitate 10 units and tranexamic acid 1 g IV were given. "
     "Hypertonic saline and an IV antihypertensive infusion were started as prescribed. The thrombectomy was cancelled. The client was "
     "transferred to the neurological intensive care unit."),
    (5, "Day 7 0800", "The client was transferred from the neurological intensive care unit to the stroke unit on Day 5 and has been neurologically "
     "stable for 72 hours. The client is alert and follows commands. There is residual right-sided weakness (right arm 3/5, right leg 4/5), right "
     "homonymous hemianopsia, and expressive aphasia that is slowly improving. The speech-language pathologist's swallowing assessment on Day 6 "
     "showed oropharyngeal dysphagia, and the client has a soft diet with mildly thick liquids. The client's wife is at the bedside and is eager "
     "to help with care. The rehabilitation plan of care is in progress."),
], docs[1:])
history(C, "hp", docs[0][2])
F.swap(C, [
    ("The nurse reviews the Nurses' Notes, the History and Physical, and the Vital Signs. <b>Highlight</b>", STEM_VS),
    ("acute condition and his eligibility", "acute condition and eligibility"),
    ("his wife saw him at his usual baseline until the sudden onset at 0800, so his <b>last known well is 0800</b>", "the client's wife saw the client "
     "at the usual baseline until the sudden onset at 0800, so the <b>last known well is 0800</b>"),
    ("only if he had woken up", "only if the client had woken up"), ("It also means he has taken", "It also means that the client has taken"),
    ("his former occupation", "the former occupation"), ("if his blood pressure is not reduced", "if the blood pressure is not reduced"),
    ("</b> he is within 4.5 hours", "</b> the client is within 4.5 hours"), ("His BP of 196/106", "The BP of 196/106"),
    ("while he is vomiting", "while the client is vomiting"),
    ("The wife approaches the client from his left side and places the call light and his personal items within reach of his left hand",
     "The client's wife approaches from the left side and places the call light and personal items within reach of the client's left hand"),
    ("through a straw to help him swallow more easily", "through a straw to make swallowing easier"),
    ("The wife asks the client yes/no questions, gives him extra time to respond", "The client's wife asks yes/no questions, gives extra time to respond"),
    ("by pulling upward under his right arm and axilla", "by pulling upward under the right arm and axilla"),
    ("the UAP reminds him to turn his head to the right to scan his whole tray", "the UAP gives reminders to turn the head to the right to scan the "
     "whole tray"),
    ("avoids startling him, and he can see and reach the call light with his stronger hand", "avoids startling the client, who can see and reach the "
     "call light with the stronger hand"),
    ("finishing his sentences", "finishing the client's sentences"), ("to turn his head toward the blind field", "to turn the head toward the blind field"),
    ("so he sees all his food", "so that all the food is seen"),
])
F.notes[C] = (SPLIT + "The History and Physical tab is now the Health History. " + HIGHLIGHT + "The 0950 note mentioned the bolus given at 0952, so the "
              "note is now timed 0952. He/his was removed. " + OTHERS)

# ------------------------------------------------------------------ Case Study 2 (head injury, epidural hematoma)
C = "case_1782410000002"
docs = F.passage(C, both([
    sec("Reason for visit", "The client is a 19-year-old male who fell from a longboard at about 1500 and struck the right side of the head on a curb. The "
        "client was not wearing a helmet."),
    sec("After the fall", "A friend of the client states that the client was {0:“knocked out for about a minute”} and then woke up and was talking. The "
        "client {4:vomited once in the ambulance}."),
    sec("Current symptoms", "The client reports a {3:headache rated 6/10 with nausea}."),
    sec("Past history", "The client plays recreational hockey and had a concussion last winter."),
], [
    sec("Neurological", "The client is {1:alert}. The client is {2:oriented to person and place but not to time, repeatedly asks “What happened?”, and "
        "cannot remember the fall}. The Glasgow Coma Scale (GCS) score is {9:14 (E4 V4 M6)}. {7:The pupils are equal, 3 mm, and briskly reactive.} "
        "{8:The client moves all extremities with equal strength.}"),
    sec("Head", "{5:There is a 4-cm boggy swelling with an abrasion over the right temporal area.} {6:There is no drainage from the nose or ears.}"),
    sec("Neck", "The neck is not tender. The cervical collar stays on until imaging has cleared the neck."),
]), keep=["Vital Signs"])
F.notes_tab(C, "nn", [
    (0, "1540", "The client arrived by ambulance with a cervical collar in place after a fall from a longboard. A friend of the client is present. The "
     "health history and physical assessment were completed, and vital signs were taken."),
    (1, "1615", "The CT of the neck shows no injury, and the emergency physician removed the cervical collar. Neurosurgery was consulted. The plan is "
     "observation in the emergency department, with neurological checks every 15 minutes and a repeat CT in 4 hours. The client states that the "
     "headache is “a bit better” and asks to go home."),
    (2, "1720", "The client is difficult to rouse. The client opens the eyes only to a painful stimulus, speaks in confused, inappropriate words, and "
     "localizes pain (GCS 10, E2 V3 M5). The client has vomited twice since 1700. The right pupil is 6 mm and sluggish, and the left pupil is 3 "
     "mm and brisk. The left arm and leg are weaker (3/5) than the right. Respirations are irregular."),
    (3, "2130", "The client returned from the operating room after an emergency right temporal craniotomy and evacuation of the epidural hematoma and was "
     "admitted to the neurological intensive care unit. The client is intubated, mechanically ventilated, and sedated with propofol and fentanyl "
     "infusions. An intracranial pressure (ICP) monitor is in place, and the ICP is 12 mm Hg. The pupils are 3 mm, equal, and reactive. The client "
     "moves all limbs to painful stimuli, and the left side is weaker."),
    (4, "Day 2 0400", "The client is coughing and pushing against the ventilator during repositioning. The sedation scale shows light sedation. The ICP has "
     "been 26 mm Hg for the last 10 minutes, and the MAP is 78 mm Hg. The head is turned to the right on the pillow. The skin is warm and flushed. "
     "The client received two doses of 3% sodium chloride overnight."),
    (5, "Day 9 1000", "The client was extubated on Day 4 and transferred to the neurosurgical unit on Day 5. The GCS score is 15. The client reports a mild "
     "headache (2/10), tires easily, and states that bright screens are bothersome. The client walks independently, and the incision is healing. "
     "The client will be discharged home with the client's parents today. Neurosurgery has continued levetiracetam by mouth until the follow-up "
     "visit in 2 weeks. The nurse is reviewing the discharge teaching with the client."),
], docs)
F.swap(C, [
    (OLD_STEM_VS, STEM_VS), ("fell from a longboard and struck his head.", "fell from a longboard and struck the head."),
    ("so closely:</b> his CT shows", "so closely:</b> the CT shows"), ("seems well (as he does now, asking to go home)", "seems well (as now, asking to go "
     "home)"),
    ("his left frontal contusion", "the left frontal contusion"), ("His normal platelets and INR", "The normal platelets and INR"),
    ("the abrasion over his right temple", "the abrasion over the right temple"),
    ("immediately and prepare him for emergency surgery", "immediately and prepare the client for emergency surgery"),
    ("recheck his neurological status", "recheck the neurological status"), ("give him an antiemetic and let him sleep", "give an antiemetic and let the "
     "client sleep"),
    ("his level of consciousness has fallen (GCS 14 to 10), and he now has late signs", "the level of consciousness has fallen (GCS 14 to 10), and there "
     "are now late signs"),
    ("and stays with him)", "and stays with the client)"), ("sedating him, or lying him flat", "sedating the client, or lowering the head of the bed"),
    ("suicidal thoughts, which he reports", "suicidal thoughts, which the client should report"), ("until the provider clears him", "until the provider "
     "approves it"),
])
F.notes[C] = SPLIT + HIGHLIGHT + "He/his was removed. " + SAME

# ------------------------------------------------------------------ Case Study 3 (bacterial meningitis)
C = "case_1782410000003"
F.label(C, "Day 1 2215", "Day 1 2220", [("Nurses' Notes from Day 1 2215 and 2310", "Nurses' Notes from Day 1 2220 and 2310")])
F.notes_tab(C, "nn", [
    (0, "Day 1 2200", "The client arrived in the emergency department with a roommate. The health history and physical assessment were completed. Vital "
     "signs were taken."),
    (1, "Day 1 2220", "Two sets of blood cultures were drawn at 2215. Dexamethasone IV was given at 2218, and ceftriaxone IV and vancomycin IV were "
     "started at 2220. Droplet precautions are in place."),
    (1, "Day 1 2310", "A lumbar puncture was done after the head CT, and the CSF was sent to the laboratory."),
    (4, "Day 2 0545", "The client had a generalized tonic-clonic seizure that lasted 2 minutes. The whole body suddenly stiffened, and then all four limbs "
     "jerked rhythmically. There was no warning or focal movement beforehand. The client is now postictal, with snoring respirations, and opens the "
     "eyes only to pain (GCS 8). The headache had been getting worse overnight, and the client vomited twice. The pupils are equal, 4 mm, and "
     "sluggish."),
    (5, "Day 2 0730", "The neurosurgeon inserted an external ventricular drain (EVD). The opening ICP was 28 mm Hg. The EVD is draining slightly cloudy "
     "CSF."),
    (5, "Day 12 1000", "The EVD was removed on Day 8, and a repeat CT shows normal ventricles. The client is alert and oriented and is walking. There have "
     "been no seizures since Day 2. The client reports not being able to hear well in the right ear. There are dark, dry areas of skin on two toes of "
     "the left foot. The client's roommates and boyfriend received ciprofloxacin on Day 2. Discharge is planned for Day 14."),
], both([
    sec("Reason for visit", "The client is a 19-year-old female university student. The client's roommate states that the client has had a fever, a severe "
        "headache, and vomiting since this morning and has become more confused over the last 2 hours."),
    sec("Current symptoms", "The client states, “My neck hurts when I bend it.” The client covers the eyes because the room lights hurt."),
    sec("Immunizations", "The client is not sure whether the meningococcal vaccine was received at school."),
    sec("Social history", "The client lives in a university residence. A friend on the same floor had a “bad cold” last week."),
    sec("Menstrual history", "The last menstrual period was 2 weeks ago."),
], [
    sec("Neurological", "The client is drowsy, opens the eyes to voice, and is oriented to person only (GCS 13: E3 V4 M6). The neck is stiff, with pain on "
        "flexion, and the Kernig and Brudzinski signs are positive. The pupils are equal, 4 mm, and reactive."),
    sec("Skin", "There is a nonblanching petechial rash on the legs and trunk."),
    sec("Circulation", "The hands and feet are cool, and capillary refill is 4 seconds."),
    sec("Respiratory", "The lungs are clear."),
    sec("Abdomen", "The abdomen is soft and nontender."),
]))
F.swap(C, [
    ("brought in by her roommate", "brought in by a roommate"), ("low glucose on her results", "low glucose on the client's results"),
    ("She is also at risk for [[drop2]]", "The client is also at risk for [[drop2]]"),
    ("until she has received 24 hours", "until the client has received 24 hours"), ("Place her in a negative-pressure room", "Place the client in a "
     "negative-pressure room"),
    ("Check her capillary glucose while she receives dexamethasone", "Check the capillary glucose during dexamethasone therapy"),
    ("would worsen her shock; she needs fluids", "would worsen the shock; the client needs fluids"),
    ("Turn the client onto her side", "Turn the client onto the side"), ("between her teeth in case", "between the client's teeth in case"),
    ("monitor her airway and breathing closely", "monitor the airway and breathing closely"),
    ("Prepare her for a repeat lumbar puncture", "Prepare the client for a repeat lumbar puncture"),
    ("because she has received 8 hours of antibiotics", "because the client has received several hours of antibiotics"),
    ("Prepare her for the STAT head CT", "Prepare the client for the STAT head CT"), ("after the seizure she is postictal", "after the seizure the client "
     "is postictal"),
    ("Her worsening headache", "The worsening headache"), ("so she goes for the STAT CT", "so the client goes for the STAT CT"),
    ("she needs an urgent audiology assessment", "the client needs an urgent audiology assessment"),
])
F.notes[C] = (SPLIT + "The Day 1 2215 note mentioned medications given at 2218 and 2220, so the note is now timed 2220. On screen 5, a wrong choice said “8 "
              "hours of antibiotics” (it was about 7 and a half); it now says “several hours”. She/her was removed. " + OTHERS)

# ------------------------------------------------------------------ Case Study 4 (glioblastoma, seizures)
C = "case_1782410000004"
docs = F.passage(C, both([
    sec("Reason for visit", "The client is a 57-year-old female who had a seizure at home. The client's husband gave the history."),
    sec("Seizure", "The client's husband states that they were watching television when the client {0:suddenly stopped talking and stared straight ahead}. "
        "The client {1:was smacking the lips}, was picking at a shirt with the right hand, and did not answer. About a minute later, the client's whole "
        "body stiffened and then jerked for about 2 minutes. The client {2:bit the tongue} and {3:was incontinent of urine}."),
    sec("Past 6 weeks", "The client has had {4:headaches that are worst on waking and with coughing or bending over}. The client {5:vomited on waking twice "
        "this week without feeling nauseated}. The client's husband describes the client as “irritable and forgetful” and “not herself” and reports that "
        "the client has trouble finding words."),
], [
    sec("Neurological", "The client is drowsy but rousable, is oriented to person and place, and is slow to answer. The right hand grip is slightly weaker "
        "(4/5) than the left."),
    sec("Eyes", "The emergency physician's fundoscopic examination shows {6:bilateral papilledema}."),
    sec("Blood glucose", "The {7:point-of-care glucose is 6.1 mmol/L}."),
]), keep=["Vital Signs"])
F.notes_tab(C, "nn", [
    (0, "1910", "The client arrived in the emergency department with the client's husband after a seizure at home. The health history and physical "
     "assessment were completed, and vital signs were taken."),
    (4, "Day 3 1500", "The client returned from the operating room after a craniotomy and subtotal resection of the left frontotemporal tumor. The client is "
     "awake and oriented. The mild word-finding difficulty is unchanged from before surgery. The dressing is dry."),
    (4, "Day 4 0710", "The nurse was called to the room by a nursing assistant. The client is having a generalized tonic-clonic seizure that started at "
     "0705 and is still continuing. The lips are dusky, and there is frothy saliva. The side rails are up and padded, and the IV saline lock is "
     "patent."),
    (5, "Day 9 1000", "The client has had no further seizures since Day 4, when levetiracetam was increased to 1,000 mg every 12 hours. The client rates the "
     "headache 2/10 and has had no vomiting. The incision is clean and dry, and the staples are intact. There are white patches on the tongue and "
     "inner cheeks that wipe off and leave red, sore areas. The client now takes dexamethasone 4 mg by mouth twice daily, with a planned taper. The "
     "client was referred to the cancer centre for radiation and temozolomide. The nurse is reviewing the discharge teaching."),
    (5, "Day 9 1030", "The client states, “I'll stop the dexamethasone once my headaches are gone.” The client also states, “I won't drive until my doctor "
     "tells me it's safe.” The client's husband states, “If she has a seizure, I'll turn her on her side, time it, and call 911 if it lasts 5 "
     "minutes.”"),
], docs)
F.swap(C, [
    (OLD_STEM_VS, STEM_VS), ("brought in by her husband after", "brought in by the client's husband after"),
    ("Her drowsiness may be postictal", "The drowsiness may be postictal"), ("documents these as her baseline", "documents these as the client's baseline"),
    ("why her chest, abdomen and pelvis were scanned", "why the chest, abdomen and pelvis were scanned"),
    ("so the nurse monitors her for [[drop3]]", "so the nurse monitors the client for [[drop3]]"), ("picking at her clothing", "picking at clothing"),
    ("at 30 degrees with her head in line with her body", "at 30 degrees with the head in line with the body"),
    ("Encourage her to cough forcefully every hour to keep her lungs clear", "Encourage the client to cough forcefully every hour to keep the lungs clear"),
    ("teach her not to strain or hold her breath", "teach the client not to strain or hold the breath"),
    ("Check her capillary glucose as ordered", "Check the capillary glucose as ordered"),
    ("Lay her flat with her legs raised when she has a headache", "Lay the client flat with the legs raised during a headache"),
    ("Apply wrist restraints if she becomes restless", "Apply wrist restraints if the client becomes restless"),
    ("protects her if she has another seizure", "protects the client if another seizure occurs"),
    ("Check her capillary blood glucose", "Check the capillary blood glucose"), ("Monitor her breathing and level", "Monitor the breathing and level"),
    ("tongue blade between her teeth", "tongue blade between the client's teeth"), ("Turn the client onto her side", "Turn the client onto the side"),
    ("Restrain her arms and legs", "Restrain the arms and legs"), ("watches her breathing and level", "watches the breathing and level"),
    ("and she understands this", "and the client understands this"),
])
F.notes[C] = SPLIT + HIGHLIGHT + "She/her was removed. " + SAME

# ------------------------------------------------------------------ Case Study 5 (spinal cord injury)
C = "case_1782410000005"
docs = F.passage(C, both([
    sec("Reason for visit", "The client is a 22-year-old male who dove headfirst off a dock into about 1 metre of water at 1340 and struck the head on the "
        "bottom."),
    sec("Before arrival", "{0:Friends pulled the client out of the water, keeping the head in line with the body.} The client arrived by ambulance with a "
        "cervical collar and spinal motion restriction."),
    sec("Current symptoms", "The client states, “I can't feel or move my legs.”"),
], [
    sec("Neurological", "{1:The client is alert and " + X4 + ".}"),
    sec("Movement", "The client can shrug the shoulders and bend the elbows but cannot straighten the elbows or move the fingers. The legs are flaccid, "
        "with no reflexes. There is no anal sphincter tone."),
    sec("Sensation", "There is no sensation below the clavicles or in the arms and hands, except in the outer arms and thumbs."),
    sec("Respiratory", "{2:Breathing is diaphragmatic: the abdomen rises while the chest barely moves.} {3:The client speaks in short sentences.} {4:The "
        "cough is weak.}"),
    sec("Skin", "{5:The skin is warm, dry, and pink below the injury.} {6:There is a 3-cm abrasion on the forehead.}"),
]), keep=["Vital Signs"])
F.label(C, "Week 5 1420", "Week 5 1430", [("Nurses' Notes from Week 5 1420 and", "Nurses' Notes from Week 5 1430 and")])
F.notes_tab(C, "nn", [
    (0, "Day 1 1430", "The client arrived by ambulance after a diving injury. The health history and physical assessment were completed, and vital signs "
     "were taken."),
    (2, "Day 1 1630", "The vital capacity is 1.1 L (predicted 4.8 L). The client is using the neck muscles to breathe and reports feeling “tired of "
     "breathing.” Oxygen was applied at 4 L/min by nasal cannula."),
    (3, "Day 2 0800", "The client had an anterior cervical decompression and fusion of C5–C6 overnight and was admitted to the intensive care unit. A hard "
     "cervical collar is in place. The client remains on oxygen at 4 L/min, and the vital capacity is 1.3 L."),
    (4, "Week 5 1400", "The client is in the rehabilitation unit. Spinal shock resolved in Week 3, and reflexes and spasticity have returned in the legs. "
     "The client is lying in bed and reports a sudden pounding headache, blurred vision, and nasal stuffiness. The face and neck are flushed and "
     "sweating. The skin below the clavicles is pale and cool, with goosebumps. The client is wearing an abdominal binder and leg straps for the "
     "urine drainage bag. No new urine has drained into the catheter bag for 3 hours."),
    (5, "Week 5 1430", "The catheter tubing was found kinked under the client's thigh. It was straightened, and 900 mL of urine drained. The BP was 128/76 mm "
     "Hg at 1415 and 104/64 mm Hg at 1425. The headache is resolving."),
    (5, "Week 10 1000", "Discharge planning is in progress. The nurse is reviewing teaching with the client and the client's brother, who will help with "
     "care at home."),
], docs)
F.swap(C, [
    (OLD_STEM_VS, STEM_VS), ("the friends kept his head in line", "the friends kept the head in line"),
    ("His injury spares [[drop1]]", "The injury spares [[drop1]]"), ("His breathing may get worse", "The client's breathing may get worse"),
    ("his heart rate will rise", "the heart rate will rise"), ("signal that he may need intubation", "signal that the client may need intubation"),
    ("He cannot expand the chest", "The client cannot expand the chest"), ("he is using his neck muscles to help him breathe", "the client is using the neck "
     "muscles to help with breathing"),
    ("to 90 degrees to ease his breathing", "to 90 degrees to ease breathing"), ("to wash his neck while he lies alone", "to wash the neck while the client "
     "is lying down, without help from a second person"),
    ("Turn him at least every 2 hours", "Turn the client at least every 2 hours"), ("He cannot feel pressure or move", "The client cannot feel pressure or "
     "move"),
    ("(1) Sit him up and lower his legs", "(1) Sit the client up and lower the legs"), ("Sit the client upright and lower his legs", "Sit the client upright "
     "and lower the legs"),
    ("means he cannot feel pressure or injury", "means that the client cannot feel pressure or injury"),
])
F.notes[C] = (SPLIT + HIGHLIGHT + "The Week 5 1420 note mentioned a BP taken at 1425, so the note is now timed 1430. He/his was removed; the brother's "
              "statements still say “he”. " + OTHERS)

# ------------------------------------------------------------------ Case Study 6 (Parkinson disease, delirium, subdural hematoma)
C = "case_1782410000006"
F.notes_tab(C, "nn", [
    (0, "Day 1 1400", "The client arrived in the emergency department with the client's wife because of increasing confusion. The health history and "
     "physical assessment were completed, and vital signs were taken."),
    (4, "Day 2 1400", "The surgery was postponed to 1600 because of an emergency case. The 0700 and 1100 doses of carbidopa-levodopa were not given "
     "because the client was NPO. The client is now rigid throughout and cannot turn in bed or swallow saliva well. The client is more confused, and "
     "the skin is hot and sweaty. The pupils are equal and reactive, and the left arm drift is unchanged."),
    (5, "Day 3 0900", "Levodopa was restarted by nasogastric tube at 1530 on Day 2, and the rigidity and fever settled overnight. Burr-hole drainage of the "
     "subdural hematoma was done at 0730 today. The creatine kinase (CK) level is falling."),
    (5, "Day 8 1000", "The client is alert, oriented, and attentive and can name the months backward. The headache is gone, and the strength of the left arm "
     "is equal to the right. The client is taking carbidopa-levodopa by mouth on time. Discharge home is planned for tomorrow, with a home care "
     "referral. Apixaban stays on hold until the neurosurgery follow-up. The nurse is reviewing the discharge teaching with the client and the "
     "client's wife."),
], [("pa_nn_1", "Physical Assessment", [
    sec("Mental status", "The client is drowsy, is easily distracted, and cannot name the days of the week backward. The client is oriented to person only."),
    sec("Movement", "There is a resting tremor of the right hand (“pill-rolling”) that stops when the client reaches for a cup. There is cogwheel rigidity "
        "in both arms, and movements are slow and small. The gait is shuffling, with reduced arm swing, and the client uses a walker. There is no "
        "muscle twitching or wasting."),
    sec("Face and voice", "The face is masklike, and the voice is soft and monotone."),
    sec("Strength", "There is new, mild weakness of the left arm, with a downward drift."),
])])
history(C, "hp", [
    sec("Reason for visit", "The client is a 76-year-old male. The client's wife states that over the last 10 days the client has become increasingly confused "
        "and sleepy and has had daily headaches. She states, “Some hours he's his usual self, and other times he doesn't know where he is.” The client "
        "is up at night, pulling at clothes."),
    sec("Fall", "Four weeks ago, the client fell in the kitchen and hit the head on a cupboard door, without losing consciousness."),
    sec("Usual function", "Before this, the client managed medications and finances independently."),
    sec("Medical history", "The client has Parkinson disease (diagnosed 9 years ago), atrial fibrillation, and benign prostatic hyperplasia and has had "
        "cataract surgery. The last bowel movement was 4 days ago."),
    sec("Medications", "The client takes carbidopa-levodopa 25/100 mg, 2 tablets by mouth at 0700, 1100, 1500, and 1900; apixaban 5 mg by mouth twice daily; "
        "and polyethylene glycol 17 g by mouth daily."),
    sec("Family history", "The client's mother had Alzheimer disease."),
    sec("Social history", "The client is a retired engineer and lives with the client's wife in a two-storey house."),
])
F.swap(C, [
    ("brought in by his wife", "brought in by the client's wife"), ("asks whether her husband is “getting dementia.”", "asks whether the client is “getting "
     "dementia.”"),
    ("and his risk was increased by", "and the client's risk was increased by"), ("his cataract surgery", "the cataract surgery"),
    ("his levodopa therapy", "the levodopa therapy"), ("such as his fall 4 weeks ago", "such as the fall 4 weeks ago"),
    ("including while he is NPO", "including while the client is NPO"), ("haloperidol if he becomes agitated", "haloperidol if the client becomes agitated"),
    ("Reorient him with a clock and calendar, his glasses and hearing aids, and his wife's presence", "Reorient the client with a clock and calendar, any "
     "glasses or hearing aids, and the presence of the client's wife"),
    ("at night so he does not get out of bed", "at night so that the client does not get out of bed"),
    ("Have him sit and dangle his legs before standing", "Have the client sit and dangle the legs before standing"),
    ("all night to keep him oriented", "all night to keep the client oriented"), ("Encourage him to drink water", "Encourage the client to drink water"),
    ("because he cannot swallow safely", "because the client cannot swallow safely"), ("Cool him (fever", "Cool the client (fever"),
    ("He cannot swallow his saliva safely", "The client cannot swallow saliva safely"), ("(he also rises slowly and sits", "(the client also rises slowly "
     "and sits"),
    ("but his cognition has returned", "but the client's cognition has returned"),
])
F.notes[C] = (SPLIT + "The History and Physical tab is now the Health History. On screen 4, one correct action said “his glasses and hearing aids”, which are not "
              "in the chart; it now says “any glasses or hearing aids”. He/his was removed; the wife's "
              "statements still say “he”. " + OTHERS)

# ------------------------------------------------------------------ Case Study 7 (TIA)
C = "case_1782410000007"
docs = F.passage(C, [
    ("nn", "Nurses' Notes", [note_rows([("1030", "The client came to the clinic for a blood pressure check. The client reports that at about 0730 this morning, "
     "while brushing the teeth, {0:the right hand suddenly went numb and weak and the client dropped the toothbrush}. The client also reports that "
     "{1:words came out jumbled for about 15 minutes}. The client then felt “back to normal” and did not call anyone. The client {6:stopped taking "
     "amlodipine 2 months ago because of ankle swelling} and did not tell the provider. The client {7:smokes 1 pack of cigarettes per day} and takes "
     "metformin for type 2 diabetes. The client {9:brought a grandson to the clinic for immunizations}.")])]),
    ("pa_nn_1", "Physical Assessment", [
        sec("Neurological", "The client is {2:alert and " + X4 + "}. {3:Speech is clear.} {4:The smile is symmetrical.} {5:The hand grips are equal and "
            "strong.}"),
        sec("Blood glucose", "The {8:capillary glucose is 7.8 mmol/L}."),
    ])], keep=["Vital Signs"])
F.notes_tab(C, "nn", [
    (0, "1030", re.search(r'nurse-note-text">(.*?)</span>', docs[0][2][0]).group(1)),
    (4, "Day 4 1000", "The client returned to the clinic after 1 night in hospital. The diagnosis was a transient ischemic attack (TIA). The ECG showed "
     "atrial fibrillation. CT and CT angiography showed no stroke and no carotid narrowing. The new medications are apixaban 5 mg by mouth twice "
     "daily, perindopril 4 mg by mouth daily (replaces amlodipine), and atorvastatin 40 mg by mouth daily. The client was referred to the "
     "stroke prevention clinic, to be seen in 2 weeks. The client asks the nurse to “go over the new pills and what I need to change.”"),
    (5, "Month 3 1000", "The client is seen for a follow-up visit. The client states, “I quit smoking 6 weeks ago with the patch.” The client walks for 30 "
     "minutes on most days with a neighbour. The client reports missing the evening apixaban “a few times a week because I forget.” The client "
     "describes the FAST signs correctly and states that the response would be to call 9-1-1. The HbA1c today is 8.4%. The client reports no "
     "bleeding or bruising."),
], docs[1:])
for s in F.item[C]["screens"]:
    for t in s["leftContent"]["tabs"]:
        if t["id"] == "hx":
            t["content"] = "".join([
                sec("Medical history", "The client has had hypertension for 8 years and type 2 diabetes for 5 years. The last HbA1c was 8.6%. The client has "
                    "obesity (BMI 33)."),
                sec("Family history", "The client's father had a stroke at age 70."),
                sec("Social history", "The client lives with a daughter and the daughter's family and cares for a grandson after school. The client has "
                    "smoked 1 pack of cigarettes per day for 40 years, walks “only to the bus stop,” and eats take-out meals 4 to 5 times a week."),
                sec("Medications", "The client takes metformin 1,000 mg by mouth twice daily. The client stopped amlodipine 10 mg daily 2 months ago."),
            ])
F.swap(C, [
    (OLD_STEM_VS, "The nurse reviews the Nurses' Notes, the Physical Assessment, and the Vital Signs. <b>Highlight</b>"),
    ("her normal neurological assessment today", "the normal neurological assessment today"),
    ("arranges for her to be assessed", "arranges for the client to be assessed"), ("appointment with her primary care provider", "appointment with the "
     "primary care provider"),
    ("teaches her to rest and call the clinic", "teaches the client to rest and call the clinic"), ("restarts her amlodipine from her supply at home",
     "restarts the amlodipine from the client's supply at home"),
    ("Telling her to call the clinic", "Telling the client to call the clinic"), ("if symptoms return, she calls 9-1-1", "if symptoms return, the client "
     "calls 9-1-1"),
    ("include before she leaves the clinic", "include before the client leaves the clinic"), ("Give her an aspirin", "Give the client an aspirin"),
    ("Teach her and her daughter the FAST", "Teach the client and the client's daughter the FAST"),
    ("Tell her she should not drive herself to", "Tell the client not to drive to"),
    ("Send a list of her medications, including the amlodipine she stopped", "Send a list of the client's medications, including the amlodipine that was "
     "stopped"),
    ("Ask her to come back to the clinic tomorrow if she still feels well", "Ask the client to come back to the clinic tomorrow if still feeling well"),
    ("Reassure her that no further testing is needed because her symptoms are gone", "Reassure the client that no further testing is needed because the "
     "symptoms are gone"),
    ("so she does not drive", "so the client does not drive"), ("she and her family must not wait", "the client and family must not wait"),
    ("do not mean she is safe; she needs", "do not mean that the client is safe; the client needs"),
    ("Stopping her antihypertensive on her own is", "Stopping an antihypertensive without telling the provider is"),
    ("she reports side effects", "the client reports side effects"), ("her BP is now within the target", "the BP is now within the target"),
    ("she has stopped smoking, she is active on most days, and she can recognize", "the client has stopped smoking, is active on most days, and can "
     "recognize"),
    ("leave her unprotected", "leave the client unprotected"), ("and says she would call 9-1-1", "and would call 9-1-1"),
])
F.notes[C] = ("The notes are now in full sentences, and the examination findings in the first note are in a Physical Assessment tab (on every screen). "
              + HIGHLIGHT + "She/her was removed. " + SAME)

# ------------------------------------------------------------------ Case Study 8 (multiple sclerosis)
C = "case_1782410000008"
F.notes_tab(C, "nn", [
    (0, "Day 1 1400", "The client was admitted to the medical unit with a relapse of multiple sclerosis. The health history and physical assessment were "
     "completed. The client is tearful and states, “I've stopped seeing my friends. I feel like a burden to my husband.”"),
    (4, "Day 3 0200", "The client is awake, sitting on the edge of the bed, and crying. The client reports not sleeping since the steroid was started and "
     "feeling “wired.” The client states, “What's the point? I'm going to end up in a wheelchair and my son will grow up with a useless mother.”"),
    (5, "Day 7 1000", "The client's leg strength is improving, and the client walks on the unit with a 4-wheeled walker and stand-by assistance. The double "
     "vision has resolved. The client performs clean intermittent self-catheterization every 6 hours, with residuals of 150 to 250 mL, and drinks "
     "about 2 L a day. The client has started counselling through the MS clinic, and the depression screen shows mild symptoms. Discharge home is "
     "planned for tomorrow. The nurse is reviewing the discharge teaching with the client and the client's husband."),
], both([
    sec("Reason for admission", "The client is a 34-year-old female with relapsing-remitting multiple sclerosis. For 5 days, the legs have felt weak and "
        "stiff, and the client has had double vision when looking to the left. The client reports that the weakness is much worse after a hot shower."),
    sec("Bladder", "The client has had urinary urgency with leaking and gets up to void 4 times a night. The client limits drinking to about 800 mL a day “so "
        "I don't have accidents.”"),
    sec("Sensation", "The client reports numbness of the fingertips of both hands that has not changed for 2 years."),
    sec("Fatigue", "The client needs to rest after dressing."),
    sec("Social history", "The client works as a dental hygienist, is married, and has a 4-year-old son."),
], [
    sec("Mobility", "The client walks with a wide, unsteady gait, holds on to furniture, and needed help to walk to the bathroom."),
    sec("Vision", "The client wears glasses for reading."),
    sec("Urinary", "The bladder scan after voiding shows 350 mL."),
]))
F.swap(C, [
    ("Limits her fluid intake to about", "Limits fluid intake to about"), ("States she has stopped seeing friends", "Has stopped seeing friends"),
    ("double vision put her at high risk", "double vision put the client at high risk"), ("means her bladder is not emptying", "means that the bladder is "
     "not emptying"),
    ("in 2 years is her baseline", "in 2 years is the client's baseline"),
    ("The nurse also addresses her [[drop2]], which increases her risk of [[drop3]]", "The nurse also addresses the client's [[drop2]], which increases the "
     "risk of [[drop3]]"),
    ("the numbness of her fingertips", "the numbness of the fingertips"), ("her normal vital signs", "the normal vital signs"),
    ("her leg weakness, unsteady gait", "leg weakness, unsteady gait"), ("her job as a dental hygienist", "the client's job as a dental hygienist"),
    ("a pressure injury on her heels", "a pressure injury on the heels"), ("that can worsen her MS symptoms", "that can worsen the MS symptoms"),
    ("set back her recovery and independence", "set back the client's recovery and independence"),
    ("Her weakness, gait, double vision", "The weakness, gait, double vision"), ("as urgent as her physical safety", "as urgent as physical safety"),
    ("about her mood and coping, and involve her husband if she wishes", "about mood and coping, and involve the client's husband if the client wishes"),
    ("Apply a heating pad to her stiff legs", "Apply a heating pad to the stiff legs"), ("Encourage her to stay in bed", "Encourage the client to stay in "
     "bed"),
    ("to keep her bladder empty", "to keep the bladder empty"), ("supports her mental health", "supports the client's mental health"),
    ("she stays as active as she safely can", "the client stays as active as is safe"),
    ("Stay with her and listen to her concerns", "Stay with the client and listen to the client's concerns"),
    ("until the provider sees her in the morning", "until the provider sees the client in the morning"),
    ("Encourage her to walk the hallway alone until she feels tired", "Encourage the client to walk the hallway alone until tired"),
    ("Ask her directly whether she is having thoughts of harming herself or ending her life", "Ask the client directly about thoughts of self-harm or "
     "suicide"),
    ("Tell her that steroids always cause these feelings, so she should try to ignore them", "Tell the client that steroids always cause these feelings and "
     "to try to ignore them"),
    ("Help her back to bed", "Help the client back to bed"), ("Staying with her and listening shows respect and lets her express her fears", "Staying with "
     "the client and listening shows respect and lets the client express fears"),
    ("dismissing her feelings", "dismissing the client's feelings"), ("supports her coping", "supports coping"), ("when she feels well", "when the client "
     "feels well"),
])
F.notes[C] = (SPLIT + "On screen 5, the correct action is now “Ask the client directly about thoughts of self-harm or suicide”. She/her was removed; the "
              "husband's statements still say “she”. " + SAME)

# ------------------------------------------------------------------ Case Study 9 (epilepsy)
C = "case_1782410000009"
docs = F.passage(C, both([
    sec("Reason for admission", "The client is a 20-year-old female university student who had a tonic-clonic seizure in the university library "
        "today."),
    sec("Medical history", "The client was diagnosed with epilepsy at age 15. The last seizure before today was 14 months ago."),
    sec("Medications", "The client takes levetiracetam 750 mg by mouth twice daily. The client {0:ran out of levetiracetam 3 days ago and has not had time to "
        "refill it}."),
    sec("Past week", "The client has been {1:studying for final exams and sleeping about 4 hours a night for the past week}."),
    sec("Before the seizure", "The client {2:drank 5 beers at a friend's party last night}. The client {3:skipped breakfast and lunch today} and {4:had a "
        "coffee before going to the library}. The library has {5:ordinary overhead lighting}."),
    sec("Social history", "The client {6:exercises at the campus gym 3 times a week}."),
], [
    sec("Neurological", "The client is alert and oriented."),
    sec("Mouth", "The {7:tongue is sore, with a small bite on the right side}."),
    sec("Muscles", "The client reports aching muscles."),
]))
F.label(C, "Day 2 0610", "Day 2 0608", [("Nurses' Notes from Day 2 0610", "Nurses' Notes from Day 2 0608")])
F.notes_tab(C, "nn", [
    (0, "Day 1 1600", "The client was brought in by ambulance and admitted for observation after a seizure. The health history and physical assessment were "
     "completed, and vital signs were taken."),
    (4, "Day 2 0608", "The client called out, “I smell burning rubber.” The whole body then stiffened, and now both arms and legs are jerking "
     "rhythmically. The client is lying in bed and is unresponsive. There is frothy saliva at the mouth. The nurse was called to the room at 0607 by "
     "the client in the next bed."),
    (5, "Day 2 0614", "The seizure stopped at 0609, after 2 minutes. The client was turned to the left side, saliva was suctioned from the mouth, and oxygen "
     "was applied at 2 L/min by nasal cannula. The SpO₂ is 96%. The client is postictal and drowsy. The provider was notified."),
    (5, "Day 2 0630", "The client is drowsy and oriented to person only."),
    (5, "Day 2 0715", "The client is " + X4 + "."),
    (5, "Day 3 1000", "The client has had no further seizures. The pharmacist arranged a 3-month supply of levetiracetam and automatic refills. The client will "
     "be discharged today. The nurse is reviewing the teaching with the client, and the client's university roommate is present."),
], docs)
F.swap(C, [
    (OLD_STEM, STEM), ("The client's roommate has witnessed several of her seizures", "The client's university roommate has witnessed several of the client's "
     "seizures"),
    ("she has a sore tongue", "the client has a sore tongue"), ("her vital signs are abnormal", "the vital signs "
     "are abnormal"),
    ("her levetiracetam levels are low", "the levetiracetam level is low"), ("she exercises at the gym", "the client exercises at the gym"),
    ("taking her antiseizure medication", "taking the antiseizure medication"),
    ("until her medication level is restored, she may have another seizure", "until the medication level is restored, the client may have another seizure"),
    ("a tonic-clonic seizure she could fall, strike her head or limbs", "a tonic-clonic seizure the client could fall, strike the head or limbs"),
    ("are not problems for her", "are not problems for this client"), ("Take her temperature with", "Take the temperature with"),
    ("Have her shower with", "Have the client shower with"), ("that could injure her, such as", "that could injure the client, such as"),
    ("Apply wrist restraints while she sleeps", "Apply wrist restraints while the client sleeps"), ("because she could bite down", "because the client could "
     "bite down"),
    ("turning her onto her side lets", "turning the client onto the side lets"), ("protects her head", "protects the head"),
    ("and her movements are not restrained", "and the client's movements are not restrained"), ("until she is fully awake", "until the client is fully awake"),
    ("(asking her name and location)", "(asking for name and location)"), ("Give her sips of water", "Give sips of water"),
    ("Hold her arms and legs still", "Hold the arms and legs still"), ("Turn her onto her side and protect her head", "Turn the client onto the side and "
     "protect the head"),
    ("oral airway between her teeth", "oral airway between the teeth"), ("advises when she may drive", "advises when the client may drive"),
    ("or if she is injured or does not wake up) keep her safe", "or if the client is injured or does not wake up) help keep the client safe"),
    ("she follows the pharmacist's instructions, usually taking the missed dose when she remembers", "the client follows the pharmacist's instructions, "
     "usually taking the missed dose when remembered"),
])
F.notes[C] = (SPLIT + HIGHLIGHT + "The seizure in the library is now “today” (it said this morning), because skipping lunch is one of the findings that "
              "contributed to it. The Day 2 0610 note described a seizure in progress, but the next note says that it stopped at 0609, so the note is now "
              "timed 0608. The person who called the nurse was “the roommate in the next bed”; this is now “the client in the next bed”, so that it is not "
              "confused with the university roommate. She/her was removed; the roommate's statements still say “she”. " + OTHERS)

# ------------------------------------------------------------------ Case Study 10 (ALS)
C = "case_1782410000010"
F.notes_tab(C, "nn", [
    (0, "Week 1 1000", "The nurse visited the client at home. The health history and physical assessment were completed. The client's wife states, “I haven't "
     "slept a full night in weeks; I'm afraid he'll choke when I'm asleep.”"),
    (4, "Week 10 1400", "The client uses BiPAP at night, and a gastrostomy tube was placed in Week 6. The client has completed an advance directive, which "
     "states that the client wants noninvasive ventilation and comfort care and does not want intubation or CPR. Today, the client's wife called the "
     "nurse to the bedroom. The client is anxious and is sitting slumped in a recliner. Breathing is fast and shallow, and the client is using the "
     "neck muscles to breathe. Saliva is pooling in the mouth. The client whispers, “Can't breathe.” There are coarse crackles in the right lung."),
    (5, "Week 12 1000", "The nurse visited the client at home. The client was treated at home with antibiotics through the gastrostomy tube, and the fever "
     "has resolved. The client sleeps 6 hours with BiPAP and no longer wakes with headaches. The weight is 64 kg and has been stable for 4 weeks on "
     "gastrostomy feeds. The client uses an eye-gaze communication device to choose activities and talk with the grandchildren. A respite worker "
     "comes 2 afternoons a week. The client's wife gives the tube feeding while the client lies flat “so he can nap.” There is a red area over the "
     "sacrum that does not blanch."),
], both([
    sec("Reason for visit", "The client is a 58-year-old male who was diagnosed with amyotrophic lateral sclerosis (ALS) 14 months ago."),
    sec("Eating and drinking", "The client's wife reports that the client coughs and clears the throat during most meals. Meals now take about an hour, and the "
        "client often stops eating because of tiredness."),
    sec("Sleep", "The client sleeps in a recliner because of shortness of breath when lying flat, wakes with headaches, and dozes during the day."),
    sec("Daily activities", "The client uses a power wheelchair and needs help with buttons and cutting food. The client does the crossword daily."),
    sec("Social history", "The client is a retired electrician and lives with the client's wife in a bungalow."),
], [
    sec("Weight", "64 kg (68 kg two months ago)."),
    sec("Neurological", "The client is alert. The hands are weak, and twitching is visible in both forearms and the tongue. Sensation is intact."),
    sec("Speech and voice", "Speech is slow and slurred but understandable. The voice sounds wet and gurgly after drinking water."),
    sec("Respiratory", "The cough is weak."),
]))
F.swap(C, [
    ("Sleeps in a recliner because he is short of breath lying flat", "Sleeps in a recliner because of shortness of breath when lying flat"),
    ("shows he is not meeting his nutritional needs", "shows that nutritional needs are not being met"), ("His wife's exhaustion", "The wife's exhaustion"),
    ("Meals take an hour, and he stops eating because he is tired", "Meals take an hour, and the client stops eating because of tiredness"),
    ("and he wakes with headaches and is sleepy", "and the client wakes with headaches and is sleepy"),
    ("followed by his [[drop1]]. Because his [[drop2]] are", "followed by the [[drop1]]. Because [[drop2]] are"),
    ("involves him directly in decisions about his care", "involves the client directly in decisions about care"),
    ("Involving him in decisions", "Involving the client in decisions"), ("He can make his own decisions", "The client can make decisions"),
    ("while he can still speak", "while the client can still speak"), ("with the client, his wife and the ALS", "with the client, the client's wife, and the "
     "ALS"),
    ("connect his wife with", "connect the client's wife with"), ("Have him drink thin liquids", "Have the client drink thin liquids"),
    ("so he does not become upset", "so that the client does not become upset"), ("to rebuild his muscles", "to rebuild the muscles"),
    ("while his speech is still", "while speech is still"), ("Sit him fully upright", "Sit the client fully upright"),
    ("takes away his chance to plan", "takes away the client's chance to plan"), ("Apply his BiPAP mask", "Apply the BiPAP mask"),
    ("Have his wife call 9-1-1", "Have the client's wife call 9-1-1"), ("saliva from his mouth", "saliva from the mouth"), ("Lay him flat to rest", "Lay the "
     "client flat to rest"),
    ("Stay with him and explain each action", "Stay with the client and explain each action"), ("Give him a glass of water", "Give a glass of water"),
    ("Reposition him upright with his head supported", "Reposition the client upright with the head supported"),
    ("He is in respiratory distress", "The client is in respiratory distress"),
    ("His BiPAP supports ventilation and is within his stated wishes", "BiPAP supports ventilation and is within the client's stated wishes"),
    ("that matches his goals", "that matches the client's goals"), ("Staying with him and explaining", "Staying with the client and explaining"),
    ("against his advance directive", "against the advance directive"), ("respects his documented wishes", "respects the client's documented wishes"),
    ("if that fits his goals", "if that fits the client's goals"), ("He cannot swallow safely", "The client cannot swallow safely"),
    ("Wife gives tube feedings while he lies flat", "Wife gives tube feedings while the client lies flat"),
    ("his weight is stable; he communicates and takes part", "the weight is stable; the client communicates and takes part"),
    ("his wife has regular respite", "the client's wife has regular respite"), ("reteaches his wife", "reteaches the client's wife"),
    ("pressure injury: he needs", "pressure injury: the client needs"),
])
F.notes[C] = SPLIT + "He/his was removed; the wife's quotations still say “he”. " + SAME

# ------------------------------------------------------------------ Case Study 11 (normal pressure hydrocephalus)
C = "case_1782410000011"
docs = F.passage(C, both([
    sec("Reason for visit", "The client is a 74-year-old female. The client's daughter reports changes in walking, bladder control, and thinking over the past 8 "
        "months."),
    sec("Walking", "The client {0:has started walking with short, shuffling steps, with the feet wide apart, “as if her feet are stuck to the floor,”} and has "
        "{1:fallen twice at home}."),
    sec("Bladder", "The client {2:has urgency, has been incontinent several times, and now wears pads}."),
    sec("Thinking", "The client {3:has become slower to answer and less interested in the usual activities, and forgets appointments}."),
    sec("Other symptoms", "The client {7:reports no headache}."),
    sec("Medical history", "The client {5:had cataract surgery 3 years ago}."),
    sec("Social history", "The client lives alone in a two-storey house, and the client's daughter visits daily."),
], [
    sec("Neurological", "The client is alert and oriented to person, place, and time. {6:There is no tremor at rest.}"),
    sec("Hearing", "The client {4:wears hearing aids in both ears}."),
    sec("Mobility", "The Timed Up and Go test takes {8:28 seconds} (more than 12 seconds indicates a high fall risk)."),
]))
F.notes_tab(C, "nn", [
    (0, "Day 1 0930", "The client arrived at the neurology clinic with the client's daughter. The health history and physical assessment were completed, and "
     "vital signs were taken."),
    (3, "Day 15 1500", "The client was admitted to the neurosurgical unit after insertion of a right ventriculoperitoneal (VP) shunt with a programmable "
     "valve behind the right ear. There are small incisions on the right side of the head and on the abdomen. The client is alert and oriented to "
     "person, place, and time. The pupils are equal and reactive, and the client moves all limbs equally."),
    (4, "Week 6 1100", "The home care nurse visited the client. The client's daughter reports that the client walked much better for the first 4 weeks after "
     "surgery. Over the last 3 days, the client has been sleepy, has had a headache, and has been shuffling and incontinent again. The client vomited "
     "twice this morning. The client is drowsy but rousable and is oriented to person only. The pupils are equal and reactive. The incisions are "
     "healed, with no redness. Four days ago, the client had an MRI of the knee at the hospital. The client's daughter is not sure whether the shunt "
     "valve was checked afterwards."),
    (5, "Week 6 1700", "In the emergency department, the valve setting was found to have changed after the MRI. The neurosurgeon reset the valve. The "
     "drowsiness, headache, and vomiting are resolving."),
    (5, "Month 3 1000", "The client is seen in the clinic for follow-up. The Timed Up and Go test takes 14 seconds, and there have been no falls since surgery. "
     "The client is continent with a toileting schedule. The client's daughter states that the client is “more like herself” and has started going to "
     "the book club again. The nurse is reviewing the teaching with the client and the client's daughter."),
], docs)
F.swap(C, [
    (OLD_STEM, STEM), ("accompanied by her daughter", "accompanied by the client's daughter"), ("are part of her history", "are part of the client's history"),
    ("asks whether her mother has dementia", "asks whether the client has dementia"), ("suggests she will benefit", "suggests that the client will benefit"),
    ("Until her shunt surgery", "Until the shunt surgery"), ("because she [[drop1]]", "because the client [[drop1]]"),
    ("which can increase her risk of falling", "which can increase the risk of falling"), ("her lack of headache", "the lack of headache"),
    ("her hearing aids", "the hearing aids"), ("her urinary urgency", "the urinary urgency"), ("her daughter's daily visits", "the daughter's daily visits"),
    ("Her gait, two recent falls", "The gait, two recent falls"), ("sends her rushing", "sends the client rushing"),
    ("Her slowed thinking makes it harder for her to remember safety measures, so her daughter is", "Slowed thinking makes it harder for the client to "
     "remember safety measures, so the client's daughter is"),
    ("behind her ear every hour", "behind the ear every hour"), ("Have her lie on her right side", "Have the client lie on the right side"),
    ("Walk with her using a gait belt", "Walk with the client using a gait belt"), ("Restrict her fluid intake", "Restrict fluid intake"),
    ("neurological check with her baseline before", "neurological check with the baseline before"), ("Include her daughter in teaching", "Include the "
     "client's daughter in teaching"),
    ("neurological checks with her baseline detects", "neurological checks with the baseline detects"), ("address her fall risk", "address the fall risk"),
    ("Her daughter will help", "The client's daughter will help"), ("she is positioned off", "the client is positioned off"),
    ("Give her a large meal to settle her stomach before she leaves", "Give the client a large meal to settle the stomach before leaving"),
    ("Tell the daughter to watch her mother and call if she is not better", "Tell the client's daughter to watch the client and call if there is no "
     "improvement"),
    ("Keep her lying down with the head of the bed raised and stay with her until", "Keep the client lying down with the head of the bed raised and stay "
     "with the client until"),
    ("Return of her gait", "Return of the gait"), ("setting of her programmable valve", "setting of the programmable valve"), ("is contacted and she is "
     "assessed", "is contacted and the client is assessed"),
    ("Keeping her in bed with the head raised and staying with her prevents falls and aspiration if she vomits", "Keeping the client in bed with the head "
     "raised and staying at the bedside prevents falls and aspiration during vomiting"),
    ("She is vomiting and drowsy, so she is not given food (aspiration risk, and she may need", "The client is vomiting and drowsy, so no food is given "
     "(aspiration risk, and the client may need"),
    ("her walking has improved, but she should keep using her walker", "walking has improved, but the client should keep using the walker"),
])
F.notes[C] = (SPLIT + HIGHLIGHT + "In Week 6, the MRI of the knee is now “four days ago” (it said two days, but the symptoms had started 3 days ago, and the MRI is "
              "their cause). She/her was removed; the daughter's statements still say “she”. " + OTHERS)

# ------------------------------------------------------------------ Stand-alone 9 (increased ICP after craniotomy)
C = "standalone_1783070000009"
F.notes_tab(C, "nn_1783070000009", [
    (0, "1000", "The client returned from the operating room. The client is sleepy but easily arousable and oriented and answers questions appropriately. The "
     "client moves all extremities, and sensory perception is intact. The head of the bed is at 30°, and the head is midline. There is no drainage on "
     "the head dressing. The Glasgow Coma Scale (GCS) score is 15. The pupils are equal, round, and reactive to light and accommodation.<br>The client "
     "is receiving oxygen at 2 L/min by nasal cannula, and SpO<sub>2</sub> is 96%. T 37.2° C, HR 82 beats/min and regular, RR 20 breaths/min, BP "
     "130/80 mm Hg. The cardiac monitor shows normal sinus rhythm."),
    (0, "1500", "The evening nurse assessed the client 5 hours after surgery. The client is difficult to arouse, opens the eyes only to firm stimulation, and "
     "is oriented to name only. Speech is slurred and hesitant, with difficulty finding words. There is new weakness of the left arm and leg, and the "
     "left hand grip is weaker. The response to light touch is decreased on the left side. Both pupils are sluggish to react to light. The client "
     "reports nausea and a headache rated 7/10 and has vomited once (non-projectile). There is periorbital edema and ecchymosis around both eyes. The "
     "head dressing is intact, with a dime-sized area of dark red, dried drainage, which was marked and dated for comparison according to agency "
     "practice. The head of the bed is at 30°, and the head is midline. The GCS score is 12.<br>The client is receiving oxygen at 2 L/min by nasal "
     "cannula, and SpO<sub>2</sub> is 95%. T 38.1° C, HR 58 beats/min and regular, RR 10 breaths/min and irregular, BP 168/62 mm Hg. The cardiac "
     "monitor shows sinus bradycardia."),
])
F.swap(C, [
    ("2 months of progressively worsening headaches and blurred vision; MRI revealed a right frontal brain mass. Admitted for elective open craniotomy via "
     "supratentorial approach for tumor resection.", "The client has had 2 months of progressively worsening headaches and blurred vision. An MRI showed a "
     "right frontal brain mass. The client was admitted for an elective open craniotomy (supratentorial approach) to remove the tumor."),
    ("Hypertension, well-controlled with lisinopril. No known bleeding disorder. No known drug allergies.", "The client has hypertension that is well "
     "controlled with lisinopril. The client has no known bleeding disorder and no known drug allergies."),
])
F.notes[C] = ("The notes and the Health History are in full sentences. At 1500 the monitor said “NSR” with a heart rate of 58 beats/min, which is not normal sinus "
              "rhythm (60 to 100); it now says sinus bradycardia. " + OTHERS)

for n, a, b in (("04", "keeps her safe", "keeps the client safe"), ("10", "within his advance directive", "within the advance directive")):
    it = F.item["case_17824100000" + n]
    assert a in it["description"]
    it["description"] = it["description"].replace(a, b)

F.finish("1017_unit7_charting_patch.json", "2026-12-26T17:49:00.000Z")
