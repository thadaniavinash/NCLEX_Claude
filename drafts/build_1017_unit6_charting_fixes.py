"""NURS 1017 Unit 6: professional charting (user request, 26 Dec 2026; see charting_fixes.py).

Clinical facts, times and answer keys are unchanged unless a review note says so. Run once, on the bank as it was before the
patch: python3 drafts/build_1017_unit6_charting_fixes.py  ->  drafts/1017_unit6_charting_patch.json
"""
import re
from charting_fixes import Fixer, sec

F = Fixer()
STEM = "The nurse reviews the Nurses' Notes. <b>Highlight</b>"
SPLIT = ("The first note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other notes are in full "
         "sentences. ")
HIGHLIGHT = ("The passage students highlight on screen 1 is now in those two tabs, with the same phrases, answers and reasons in the new "
             "wording. ")


def passage(iid, docs):
    """docs: Health History and Physical Assessment with the phrases of the highlight question on screen 1 marked {n:text}, n being the
    phrase's place in the old passage. Whether it is correct, and its reason, come from there. Returns the tabs without the marks."""
    q = F.item[iid]["screens"][0]["question"]
    old = re.findall(r"\{([^{}|]*)(\|correct)?\}", q["highlightTabs"][0]["content"])
    reasons = {r["phrase"]: r["reason"] for r in q["highlightReasons"]}
    new, seen = [], []

    def mark(m):
        phrase, correct = old[int(m[1])]
        seen.append(int(m[1]))
        new.append({"phrase": m[2], "reason": reasons[phrase]})
        return "{" + m[2] + correct + "}"
    pattern = r"\{(\d+):([^{}]*)\}"
    q["highlightTabs"] = [{"id": f"ht{n}", "title": t, "content": re.sub(pattern, mark, "".join(p))} for n, (_, t, p) in enumerate(docs, 1)]
    assert sorted(seen) == list(range(len(old))), (iid, seen)
    q["highlightReasons"] = new
    F.swap(iid, [(STEM, "The nurse reviews the client's history and assessment. <b>Highlight</b>")])
    return [(i, t, [re.sub(pattern, r"\2", x) for x in p]) for i, t, p in docs]


def both(hx, pa):
    return [("hx_nn_1", "Health History", hx), ("pa_nn_1", "Physical Assessment", pa)]


# ------------------------------------------------------------------ Case Study 1 (rheumatoid arthritis)
C = "case_1782400000001"
F.notes_tab(C, "ra_nn", [
    (0, "Day 1 0900", "The client arrived at the rheumatology clinic after a referral from the primary care provider. The health history was "
     "completed, and vital signs were taken."),
    (0, "Day 1 0920", "The physical assessment was completed. The client rates the pain in the hands 6/10. Blood tests and X-rays were ordered "
     "by the rheumatologist."),
    (1, "Day 3 1400", "The client returned to review the laboratory and X-ray results with the rheumatologist and the nurse. The client asks, "
     "“My mother had arthritis too. Is this the same thing she had?”"),
    (3, "Day 3 1430", "The rheumatologist confirmed a diagnosis of seropositive rheumatoid arthritis of the hands and wrists and osteoarthritis "
     "of the right knee. The treatment plan was discussed (see Orders). The baseline CBC, ALT, albumin, creatinine, hepatitis B and C "
     "serology, and chest X-ray do not show a reason to avoid methotrexate. The client states, “I just want my hands back. I can’t "
     "afford to lose my job.”"),
    (4, "Day 26 0830", "The client arrived at the clinic without an appointment and reports a sore throat, painful mouth sores, and feeling hot "
     "and shaky since yesterday. There are several shallow ulcers on the oral mucosa, and the gums bleed easily. The client brought the pill "
     "bottles and explained that the pharmacy had changed the brand of the methotrexate tablets. The client reports taking methotrexate 15 mg "
     "“every morning with my prednisone” for the past 5 days, with the last dose at 0700 today. The provider was notified, and the client "
     "was admitted to the medical unit (see Orders)."),
    (5, "Day 180 0900", "The client is seen for a 6-month follow-up visit. Methotrexate was restarted at 15 mg once weekly (Mondays) after the "
     "blood counts recovered, with teaching by the pharmacist and a weekly pill organizer. Prednisone was tapered and stopped. Morning "
     "stiffness now lasts about 15 minutes. One joint is swollen (right 2nd MCP), compared with 10 on Day 1. The client works full time, "
     "reports no alcohol since Day 26, and now smokes 10 cigarettes per day. The bone mineral density results were reviewed (see Diagnostic "
     "Results)."),
    (5, "Day 180 0920", "The client states, “I take my methotrexate every Monday, and the pill organizer means I can’t take it twice.” Later in "
     "the visit, the client states, “My hands are so much better that I’ll stop the methotrexate when I finish this bottle. I don’t want to "
     "take it forever.”"),
], both([
    sec("Reason for visit", "The client is a 54-year-old female who was referred by the primary care provider for pain and swelling in both "
        "hands."),
    sec("Joint symptoms", "The client reports 4 months of pain and swelling in both hands and wrists, with morning stiffness that lasts about 2 "
        "hours. The client states, “My hands feel like they are stuck in tight gloves until lunchtime.” Opening jars and doing up buttons are "
        "difficult. The right knee “aches after long walks” and has done so since a soccer injury at age 30."),
    sec("General health", "The client reports fatigue, a nap most afternoons, feeling feverish at times, and an unintended weight loss of 3 kg."),
    sec("Medications", "The client takes ibuprofen 400 mg three times daily, with partial relief, and amlodipine 5 mg daily."),
    sec("Medical history", "The client has hypertension and reached menopause at age 50."),
    sec("Family history", "The client's mother had “arthritis in her knees” in her 70s."),
    sec("Social history", "The client works as a bank teller, has smoked 20 cigarettes per day for 30 years, and drinks 1 to 2 glasses of wine "
        "most evenings."),
], [
    sec("Hands and wrists", "Both wrists and the 2nd and 3rd metacarpophalangeal (MCP) and proximal interphalangeal (PIP) joints of both hands "
        "are swollen, warm, and tender, and feel boggy (spongy) on palpation. The distal interphalangeal (DIP) joints are not swollen. The "
        "client cannot make a full fist, and the grip is weak in both hands."),
    sec("Right elbow", "There is a firm, nontender, movable 1-cm subcutaneous nodule over the olecranon."),
    sec("Right knee", "There is crepitus on flexion. The knee is not warm, and there is no effusion."),
    sec("Skin", "The skin is intact, with no rash."),
    sec("Respiratory", "The lungs are clear."),
]))
F.swap(C, [
    ("Mother had arthritis of the knees in her 70s", "Mother had arthritis of the knees at an older age"),
    ("The mother's knee arthritis in her 70s is most likely", "The mother's knee arthritis at an older age is most likely"),
    ("reflects her treated hypertension", "reflects the client's treated hypertension"),
    ("question about how her condition differs", "question about how this condition differs"),
    ("Her right knee findings are", "The right knee findings are"), ("In her hands, joint destruction", "In the hands, joint destruction"),
    ("not evidence that she has it", "not evidence that the client has it"),
    ("her mother's knee arthritis was most likely OA too, which answers her question", "the mother's knee arthritis was most likely OA too, "
     "which answers the client's question"),
    ("Her statement about taking it every Monday with a pill organizer shows she understands", "The statement about taking it every Monday "
     "with a pill organizer shows that the client understands"),
    ("she has halved her smoking", "the client has halved the number of cigarettes"),
    ("stopping it on her own would", "stopping it without the provider's advice would"),
])
F.notes[C] = (SPLIT + "The Day 3 note said that the baseline CBC was normal, but the hemoglobin was 108 g/L and the platelets were 428; it now "
              "says that the baseline tests do not show a reason to avoid methotrexate. She/her was removed from the questions and "
              "rationales. The other facts and the answers are the same.")

# ------------------------------------------------------------------ Case Study 2 (femur fracture, shoulder dislocation)
C = "case_1782400000002"
docs = passage(C, both([
    sec("Reason for admission", "The client is a 22-year-old male who arrived by ambulance 30 minutes after a motorcycle collision. The client was "
        "wearing a helmet and did not lose consciousness."),
    sec("Current symptoms", "{4:The client reports numbness over the outer side of the left upper arm.}"),
], [
    sec("Neurological", "The client is alert and oriented to person, place, time, and situation."),
    sec("Skin", "{7:The skin is pale, cool, and diaphoretic.} {6:There are abrasions on the left forearm and left knee.}"),
    sec("Right leg", "{0:The right thigh is swollen and deformed, and the right leg is shortened and externally rotated.} {1:The skin over the "
        "right thigh is intact.} {2:The right foot is warm and pink, the pedal pulses are 2+, and capillary refill is 2 seconds.}"),
    sec("Left arm", "{3:The left shoulder has a squared-off contour, and the client holds the arm slightly away from the body and cannot move it.} "
        "{5:The left radial pulse is 2+.}"),
    sec("Vital signs", "{8:T 36.6° C}, {9:P 116 beats/min}, {10:RR 22 breaths/min}, {11:BP 100/62 mm Hg}, {12:SpO₂ 97% on room air}."),
]))
F.notes_tab(C, "nn", [
    (0, "Day 1 1540", "The client arrived by ambulance after a motorcycle collision. The health history and physical assessment were completed. "
     "The provider was notified of the findings, and X-rays were ordered."),
    (1, "Day 1 1620", "The right leg was immobilized in a traction splint. The right foot remains warm, and the pedal pulses are 2+. The client "
     "states that the left shoulder “popped partly out” twice while playing hockey last year and that both times it “slid back in on its "
     "own.”"),
    (2, "Day 1 2100", "The client returned to the orthopedic unit after intramedullary nailing of the right femur. The left shoulder was reduced in "
     "the emergency department at 1700, and the left arm is in a sling. Sensation over the outer side of the left upper arm is decreased but "
     "improving."),
    (2, "Day 3 0300", "The client is restless and confused and is oriented to person only. The client states, “I can't catch my breath.” Breathing "
     "is rapid and shallow, and there are fine crackles in both lung bases. There are pinpoint red-purple spots (petechiae) on the anterior "
     "chest, both axillae, and the conjunctivae. The right foot is warm, the pedal pulses are 2+, and the dressing on the right thigh is dry. "
     "The client rates the pain 4/10."),
    (4, "Day 6 1000", "The fat embolism syndrome has resolved with supportive care, and the client was transferred back from the intensive care "
     "unit on Day 5. The client is alert and oriented, and SpO₂ is 97% on room air. The client walks with crutches, with partial weight "
     "bearing on the right leg as prescribed. Discharge is planned for tomorrow. The client asks, “How long until my leg is back to normal? "
     "What is actually happening in the bone?”"),
    (5, "Day 180 1000", "The client is seen in the orthopedic clinic 6 months after the injury. The left shoulder has full range of motion, with no "
     "further dislocations, and sensation over the outer side of the left upper arm is normal. The client reports aching at the fracture site "
     "with full weight on the right leg and takes ibuprofen 400 mg three times a day on most days. The client started smoking 10 cigarettes a "
     "day during the recovery “because I was bored.” The right foot is warm, the pedal pulses are 2+, and there is no calf swelling or "
     "tenderness. The client walks with crutches as instructed."),
], docs)
F.swap(C, [
    ("shoulder that he cannot move:", "shoulder that the client cannot move:"), ("as in his hockey injuries", "as in this client's hockey injuries"),
    ("but his foot is warm with strong pulses and his pain is 4/10", "but the foot is warm with strong pulses and the pain is 4/10"),
    ("His blood pressure is stable", "The blood pressure is stable"), ("also explains his confusion", "also explains the confusion"),
    ("to expand his lungs", "to expand the lungs"), ("so the nurse stays with him and calls", "so the nurse stays with the client and calls"),
    ("shows whether he is improving", "shows whether the client is improving"), ("while he deteriorates", "while the client deteriorates"),
    ("to teach him how a fracture heals", "to explain how a fracture heals"), ("Factors slowing his healing", "Factors slowing the healing"),
])
F.notes[C] = SPLIT + HIGHLIGHT + "He/his was removed from the questions and rationales. The facts and answers are the same."

# ------------------------------------------------------------------ Case Study 3 (osteomyelitis)
C = "case_1782400000003"
F.notes_tab(C, "nn", [
    (0, "Day 1 0930", "The nurse visited the client at home for care of a foot ulcer. The health history and physical assessment were completed. The "
     "dressing was changed."),
    (1, "Day 1 1500", "The client was admitted to the medical unit from the clinic. The right great toe is red, swollen, and warm. The ulcer was "
     "dressed, and blood cultures were drawn. A bone biopsy of the proximal phalanx is scheduled."),
    (3, "Day 3 1000", "The bone biopsy grew methicillin-sensitive <i>Staphylococcus aureus</i>. The blood cultures are negative. A peripherally "
     "inserted central catheter (PICC) was placed in the left arm for 6 weeks of IV antibiotic therapy at home. The client and the client's "
     "husband will learn to give the infusions. The client does not bear weight on the right foot and uses an offloading boot and a walker, as "
     "prescribed."),
    (5, "Day 42 1000", "The nurse visited the client at home at the end of 6 weeks of IV antibiotics. The ulcer measures 0.8 × 0.6 cm, with pink "
     "granulation tissue and no drainage. The redness and swelling of the toe have resolved. The fasting glucose readings are 6 to 8 mmol/L. "
     "The client's husband demonstrated scrubbing the hub for 15 seconds before connecting the infusion. The client states, “I walk to the "
     "mailbox in socks so the foot can breathe.” The left upper arm is red, swollen, and tender along the PICC, and its circumference is 3 cm "
     "larger than that of the right arm."),
], both([
    sec("Reason for visit", "The client is a 61-year-old female who has had a plantar ulcer under the right great toe for 7 weeks."),
    sec("Ulcer", "The client states, “It doesn't hurt at all, so I didn't think it was getting worse.” The client has been walking barefoot "
        "around the house “to let the foot breathe.” The client's husband helps with the daily dressing changes."),
    sec("Medical history", "The client has had type 2 diabetes for 18 years and has peripheral neuropathy."),
    sec("Medications", "Metformin 1,000 mg twice daily."),
    sec("Blood glucose", "The capillary blood glucose readings have been 14 to 18 mmol/L for the past week. They are usually 6 to 9 mmol/L."),
], [
    sec("Right foot", "The ulcer measures 2.0 × 1.5 cm and is deeper than at the last visit. Bone is visible at its base. There is purulent, "
        "foul-smelling drainage on the dressing. The great toe is red and swollen, and the redness and swelling extend 2 cm onto the "
        "forefoot."),
    sec("Left foot", "The skin is intact, with no calluses."),
    sec("Circulation", "The dorsalis pedis pulse is 1+ in the right foot and 2+ in the left foot."),
]))
F.swap(C, [
    ("her blood pressure is acceptable", "the blood pressure is acceptable"), ("metformin is her usual medication", "metformin is the client's "
     "usual medication"),
    ("the most immediate threat to her life", "the most immediate threat to life"),
    ("preparing the client and her husband for discharge", "preparing the client and the client's husband for discharge"),
])
F.notes[C] = (SPLIT + "On Day 42, the reported remark about walking to the mailbox in socks is now a full quotation (“I walk to the mailbox in socks "
              "so the foot can breathe”). She/her was removed. The facts and answers are the same.")

# ------------------------------------------------------------------ Case Study 4 (osteoporosis, compression fracture)
C = "case_1782400000004"
docs = passage(C, both([
    sec("Reason for visit", "The client is a 72-year-old female who has had sudden, severe mid-back pain since lifting a bag of potting soil 2 days "
        "ago. The pain is rated 8/10. It is worse when sitting or standing and is eased by lying down."),
    sec("Medical history", "{0:The client reached menopause at age 44.}"),
    sec("Medications", "{1:The client has taken prednisone 10 mg daily for the past 2 years for polymyalgia rheumatica.} {2:The client takes "
        "amlodipine for hypertension.}"),
    sec("Diet", "{6:The client avoids milk and cheese because “dairy upsets my stomach.”}"),
    sec("Lifestyle", "{4:The client smokes 10 cigarettes per day.} {5:The client drinks 1 glass of wine on weekends.} {7:The client walks a dog for "
        "30 minutes every day.}"),
    sec("Family history", "{8:The client's mother fractured a hip at age 75.}"),
], [
    sec("Body measurements", "{3:Weight 48 kg, height 158 cm (BMI 19.2).}"),
    sec("Back", "There is tenderness over the lower thoracic spine, and the thoracic curvature is increased."),
    sec("Neurological", "Strength is 5/5 in both legs, and sensation is intact."),
    sec("Urinary", "The client voided without difficulty."),
]))
F.notes_tab(C, "nn", [
    (0, "Day 1 1030", "The client arrived in the emergency department with sudden mid-back pain. The health history and physical assessment were "
     "completed. An X-ray was ordered by the provider."),
    (3, "Day 2 0900", "The client was admitted to the medical unit for pain control and mobilization. The client rates the pain 5/10 with movement "
     "after analgesia. Strength is 5/5 and sensation is intact in both legs, and the client is voiding without difficulty. Physiotherapy begins "
     "today. The client states, “I'm afraid to move. What if I break something else?”"),
    (4, "Day 4 1000", "The client is walking in the hallway with a walker and rates the pain 3/10. Discharge is planned for tomorrow. Alendronate 70 "
     "mg by mouth once weekly, calcium carbonate 500 mg by mouth twice daily, and vitamin D₃ 2,000 IU by mouth daily have been prescribed. The "
     "nurse is beginning discharge teaching."),
    (5, "Day 90 1000", "The client is seen in the clinic 3 months after discharge. The client rates the pain 2/10 and walks for 20 minutes on most "
     "days. Strength and sensation are normal in both legs, and the client is voiding without difficulty. The client reports heartburn and "
     "pain when swallowing for the past week. The client now smokes 5 cigarettes per day."),
    (5, "Day 90 1015", "The client states, “I take my alendronate with my morning coffee to save time.” The client also states, “I took out the "
     "hallway rugs and put in night lights,” “I have a fortified soy drink or canned salmon most days,” and “I bend over from the waist to fill "
     "my dog's dish; it's quicker.”"),
], docs)
F.swap(C, [
    ("Her normal serum calcium", "The client's normal serum calcium"), ("Her low vitamin D level", "The low vitamin D level"),
    ("normal bone density for her age", "normal bone density for the client's age"),
    ("means she does not need calcium in her diet", "means that dietary calcium is not needed"),
    ("shows that her bones are healthy", "shows that the bones are healthy"),
    ("Use a soft, deep chair that she sinks into for comfort", "Have the client sit in a soft, deep chair for comfort"),
    ("calcium-rich foods she tolerates, such as", "calcium-rich foods that the client tolerates, such as"),
    ("by rolling onto her side and pushing up with her arms", "by rolling onto the side and pushing up with the arms"),
    ("to strengthen her back", "to strengthen the back"),
    ("Teach her to bend at the waist", "Teach the client to bend at the waist"),
    ("pain is controlled and she is walking regularly", "pain is controlled and the client is walking regularly"),
    ("Her vitamin D is now", "The vitamin D level is now"),
    ("She has made her home safer and includes calcium-rich foods she tolerates", "The client has made the home safer and includes calcium-rich "
     "foods that are tolerated"),
    ("suggests she may not stay upright", "suggests that the client may not stay upright"),
    ("together with her new heartburn", "together with the new heartburn"), ("Her reduced smoking", "The reduced smoking"),
])
F.notes[C] = SPLIT + HIGHLIGHT + "She/her was removed from the questions, options and rationales. The facts and answers are the same."

# ------------------------------------------------------------------ Case Study 5 (myasthenia gravis)
C = "case_1782400000005"
F.notes_tab(C, "nn", [
    (0, "Day 1 1500", "The client arrived at the neurology clinic for evaluation of drooping eyelids and weakness. The health history and physical "
     "assessment were completed, and vital signs were taken."),
    (1, "Day 14 1000", "The client returned to discuss the test results. The neurologist confirmed a diagnosis of generalized myasthenia gravis. The "
     "client asks, “What is actually wrong with my muscles?”"),
    (2, "Day 240 1900", "Eight months after the first visit, the client was admitted to the medical unit with community-acquired pneumonia. The "
     "client takes pyridostigmine 60 mg by mouth four times a day and reports missing two doses yesterday because “it was hard to swallow the "
     "pills.”"),
    (2, "Day 241 0600", "The client is anxious and reports difficulty getting enough air. The client speaks 3 to 4 words at a time in a soft, nasal "
     "voice. Saliva is pooling in the mouth, and the cough is weak and does not clear the secretions. Neck flexion is weak, and the client "
     "cannot lift the head off the pillow. Both eyelids are drooping. The client is using the accessory neck muscles to breathe. There is no "
     "diarrhea, abdominal cramping, or sweating, and the pupils are 4 mm."),
    (2, "Day 241 0610", "The forced vital capacity (FVC) is 1.1 L (it was 2.4 L on admission), and the negative inspiratory force is −18 cm H₂O."),
    (4, "Day 255 1000", "The client was intubated in the intensive care unit on Day 241, was extubated on Day 249, and has been transferred back to "
     "the medical unit. The client passed the swallowing assessment and is eating a soft diet. The pneumonia has resolved. Pyridostigmine 60 "
     "mg by mouth four times a day was resumed. Discharge is planned for tomorrow. The client states, “I never want to go through that again. "
     "What can I do?”"),
    (5, "Day 285 1000", "The client is seen in the clinic 1 month after discharge. The FVC is 2.6 L. The client swallows thin liquids without coughing "
     "during the visit. The client reports that the eyelids droop only late in the evening and that double vision is rare. The client also "
     "reports choking on liquids at supper on 2 evenings this week, with a weak voice by bedtime."),
    (5, "Day 285 1015", "The client states, “I wear my medical alert bracelet,” and “I got my flu shot, and I stay away from people with colds.” The "
     "client also states, “I sometimes skip my bedtime dose when I feel strong,” and “I started a hot yoga class to build up my strength.”"),
], both([
    sec("Reason for visit", "The client is a 34-year-old female who has had drooping eyelids and weakness for 3 months."),
    sec("Eyes", "The client reports drooping eyelids and double vision that are mild in the morning and worse by late afternoon, especially after "
        "reading or working at a computer."),
    sec("Chewing and speech", "The jaw becomes tired while chewing meat, and the client rests partway through meals. The voice becomes soft and "
        "nasal during long phone calls."),
    sec("Arms", "The arms tire during blow-drying of the hair but recover after a short rest."),
    sec("Other symptoms", "The client reports no numbness, tingling, pain, or muscle twitching with the weakness. The client has occasional low back "
        "pain after gardening on weekends."),
    sec("Social history", "The client works as an accountant, has two children aged 4 and 7, and drinks 3 cups of coffee a day."),
], [
    sec("Eyes", "Both eyelids droop (ptosis), and the left eyelid droops more after 60 seconds of looking upward. The pupils are equal and "
        "reactive."),
    sec("Sensation", "Sensation is intact in all limbs."),
]))
F.swap(C, [
    ("Arm weakness while blow-drying her hair that recovers", "Arm weakness while blow-drying the hair that recovers"),
    ("Jaw tires while chewing, so she rests partway through meals", "Jaw tires while chewing, requiring rests partway through meals"),
    ("her coffee intake is moderate, and her heart rate and blood pressure are normal", "the coffee intake is moderate, and the heart rate and "
     "blood pressure are normal"),
    ("Also note what she denies:", "Also note what the client does not have:"),
    ("shows how serious her condition is, is [[drop2]]", "shows how serious the client's condition is, is [[drop2]]"),
    ("her anxiety", "the client's anxiety"), ("She has missed doses and has none", "The client has missed doses and has none"),
    ("the oxygen she is receiving masks", "the oxygen that the client is receiving masks"),
    ("through a straw to keep her hydrated", "through a straw to keep the client hydrated"), ("to rest her breathing muscles", "to rest the "
     "breathing muscles"),
    ("until her swallowing is assessed", "until swallowing is assessed"), ("Stay with the client and reassure her while", "Stay with and reassure "
     "the client while"),
    ("means she may soon need", "means that the client may soon need"), ("because she cannot clear her secretions", "because the client cannot "
     "clear secretions"),
    ("track her breathing muscle strength", "track the breathing muscle strength"), ("Staying with her reduces", "Staying with the client "
     "reduces"),
    ("her vital capacity has recovered to a safe level, her ocular symptoms are mild", "the vital capacity has recovered to a safe level, the "
     "ocular symptoms are mild"),
    ("and she has taken steps", "and the client has taken steps"), ("this puts her at risk", "this puts the client at risk"),
    ("exposes her to heat", "exposes the client to heat"),
])
F.notes[C] = SPLIT + "She/her was removed from the questions, options and rationales. The facts and answers are the same."

# ------------------------------------------------------------------ Case Study 6 (osteoarthritis, knee arthroplasty)
C = "case_1782400000006"
docs = passage(C, both([
    sec("Reason for visit", "The client is a 68-year-old male who has had 3 years of {0:right knee pain that worsens with walking and climbing stairs "
        "and eases with rest}. The pain is worse by the end of the day."),
    sec("Stiffness", "{1:Morning stiffness in the knee lasts about 15 minutes.}"),
    sec("General health", "{7:The client reports a good appetite and no weight loss.}"),
    sec("Medications", "{8:The client takes ramipril 10 mg daily for hypertension.}"),
    sec("Social history", "The client is a retired carpenter who knelt on job sites for 40 years. The client lives with a wife in a two-storey "
        "house."),
], [
    sec("Body measurements", "{4:Weight 102 kg, BMI 33.}"),
    sec("Vital signs", "{6:The temperature is 36.7° C.}"),
    sec("Right knee", "The knee is slightly enlarged and bony, with a small, cool effusion. Flexion is limited to 100°. {2:Grating (crepitus) is felt "
        "and heard when the knee bends.}"),
    sec("Hands", "{3:There are hard, bony enlargements on the end joints (DIP) of both index fingers.} {5:The MCP joints and wrists are not swollen or "
        "warm.}"),
]))
F.notes_tab(C, "nn", [
    (0, "Day 1 1000", "The client arrived at the clinic for assessment of right knee pain. The health history and physical assessment were completed. "
     "An X-ray and blood tests were ordered by the provider."),
    (2, "Day 60 1000", "The client is seen for a follow-up visit. The client reports that the knee “gave way” on the stairs last week and that "
     "grabbing the railing prevented a fall. The client does not use a cane. The client takes two 500-mg acetaminophen tablets every 4 hours "
     "while awake (six times a day) “because the label dose doesn't touch the pain,” and a night-time cold and flu tablet that contains "
     "acetaminophen 650 mg. The client drinks 3 beers most evenings. The client reports no abdominal pain or dark stools."),
    (4, "Day 400 0800", "One year later, conservative care no longer controlled the pain, and the client had a right total knee arthroplasty "
     "yesterday. It is postoperative day 1. The dressing on the right knee is dry and intact. The right foot is warm, the pedal pulses are 2+, "
     "and sensation and movement are intact. The client rates the pain 4/10 with movement after IV analgesia. Sequential compression devices "
     "are on both legs. The physiotherapist will help the client walk with a walker this morning."),
    (5, "Day 442 1000", "The client is seen in the clinic 6 weeks after surgery. The right knee bends to 105° and extends fully. The incision has "
     "healed, with no redness or drainage. The client walks with a cane in the left hand and has had no falls. The weight is 96 kg (it was 102 "
     "kg). The right calf is warm, swollen, and tender, and its circumference is 3 cm larger than that of the left calf. The client reports "
     "that the calf started aching 2 days ago."),
    (5, "Day 442 1015", "The client states, “I check labels and keep track of my acetaminophen.” The client also states, “I still sleep with a pillow "
     "under my right knee; it feels better.”"),
], docs)
F.swap(C, [
    ("The client lives with a wife in a two-storey house.", "The client and the client's wife live in a two-storey house."),
    ("Ramipril treats his hypertension", "Ramipril treats the hypertension"), ("explaining the client's X-ray to him.", "explaining the X-ray to "
     "the client."),
    ("his morning stiffness lasts 15 minutes", "the morning stiffness lasts 15 minutes"),
    ("he takes about 6.6 g of acetaminophen a day, drinks alcohol daily, and his ALT is elevated", "the client takes about 6.6 g of acetaminophen "
     "a day, drinks alcohol most evenings, and has an elevated ALT"),
    ("his blood pressure is 144/88 mm Hg", "the blood pressure is 144/88 mm Hg"), ("his age alone", "age alone"),
    ("His raised ALT", "The raised ALT"), ("he is not taking NSAIDs and denies dark stools", "the client is not taking NSAIDs and reports no dark "
     "stools"),
    ("puts him at high risk of a fall", "puts the client at high risk of a fall"), ("lets him take part in", "lets the client take part in"),
    ("do not change his postoperative care", "do not change the postoperative care"), ("Walks with a cane in his left hand", "Walks with a cane in "
     "the left hand"),
])
F.notes[C] = (SPLIT + HIGHLIGHT + "On screen 3, the correct option now says “drinks alcohol most evenings” (it said daily), to match the chart. He/his "
              "was removed. The facts and answers are the same.")

# ------------------------------------------------------------------ Case Study 7 (fibromyalgia)
C = "case_1782400000007"
F.notes_tab(C, "nn", [
    (0, "Day 1 1400", "The client arrived at the clinic for assessment of widespread pain and fatigue. The health history and physical assessment were "
     "completed. The client states, “Everyone thinks I'm making this up.” Blood tests were ordered by the provider."),
    (1, "Day 10 1000", "The client returned for the test results. The provider explained that the blood tests are normal and that the diagnosis is "
     "fibromyalgia. The client asks, “If all my tests are normal, why do I hurt so much?”"),
    (2, "Day 40 1500", "The client is seen for a follow-up visit and is tearful. The client rates the pain 8/10. The client has missed 6 days of work "
     "this month and no longer goes to a book club. The client sleeps 4 to 5 hours a night and naps for 3 hours in the afternoon. The client "
     "states, “My family thinks it's all in my head. Some days I think everyone would be better off without me.” The Patient Health "
     "Questionnaire-9 (PHQ-9) score is 17 (moderately severe depression)."),
    (4, "Day 40 1600", "The client reports no plan or intent for self-harm and agreed to a safety plan with the provider. An appointment with the "
     "mental health team is booked in 2 days. The client's sister is driving the client home and will stay overnight. The client asks, “Is there "
     "anything I can do myself for the pain and tiredness?”"),
    (5, "Day 130 1000", "The client is seen for a follow-up visit 3 months later. The client rates the pain 4/10 (it was 8/10). The client sleeps about "
     "7 hours and wakes rested on 4 nights a week. The client walks for 20 minutes, 5 days a week, and has returned to work part-time. The "
     "PHQ-9 score is 6. The client reports no thoughts of self-harm and sees a counsellor every 2 weeks."),
    (5, "Day 130 1015", "The client states, “On good days I clean the whole house, and then I'm in bed for 2 days.” The client also states, “I drink 5 "
     "cups of coffee a day, the last one around 8 at night,” and “I still don't see my friends; I never know how I'll feel.”"),
], both([
    sec("Reason for visit", "The client is a 42-year-old female who has had widespread pain and fatigue for 8 months."),
    sec("Pain", "The client reports aching pain “all over”, on both sides of the body, above and below the waist, including the neck, shoulders, back, "
        "and hips. The pain is rated 7/10. The client reports that a hug or a tight waistband hurts."),
    sec("Sleep", "The client wakes unrefreshed, even after 9 hours in bed."),
    sec("Concentration", "The client has trouble concentrating and forgets appointments at work, which the client calls “brain fog”."),
    sec("Other symptoms", "The client has abdominal cramping with alternating diarrhea and constipation, and tension headaches 3 to 4 times a week. "
        "The client reports no fever, night sweats, or weight loss."),
    sec("Medications", "The client takes a multivitamin daily."),
    sec("Social history", "The client works as a dental hygienist and recently separated from a partner."),
], [
    sec("Joints", "There is no swelling or redness. All joints have full range of motion."),
    sec("Muscles", "Strength is 5/5 in all limbs."),
]))
F.swap(C, [
    ("a normal heart rate and blood pressure, and her job", "a normal heart rate and blood pressure, and the client's job"),
    ("protects her muscles from injury", "protects the muscles from injury"), ("has no effect on her pain", "has no effect on the pain"),
    ("Her long afternoon naps [[drop2]]", "The client's long afternoon naps [[drop2]]"),
    ("her pain rating of 8/10", "the pain rating of 8/10"),
    ("her statement that everyone would be better off without her and her PHQ-9 score of 17", "the statement “everyone would be better off without "
     "me” and the PHQ-9 score of 17"),
    ("are needed to restore her energy", "are needed to restore energy"), ("have no effect on her symptoms", "have no effect on the symptoms"),
    ("worsen her night-time sleep", "worsen night-time sleep"), ("the loss of her relationship", "the loss of a relationship"),
    ("Ask the client directly whether she is thinking about ending her life and whether she has a plan",
     "Ask the client directly about thoughts of suicide and whether there is a plan"),
    ("Promise to keep her suicidal thoughts a secret if she asks", "Promise to keep the suicidal thoughts a secret if the client asks"),
    ("Report her statement and PHQ-9 score to the provider before she leaves the clinic", "Report the client's statement and PHQ-9 score to the "
     "provider before the client leaves the clinic"),
    ("Tell her that everyone feels", "Tell the client that everyone feels"), ("Give her the 9-8-8", "Give the client the 9-8-8"),
    ("Stay with her, or make sure someone stays with her, until", "Stay with the client, or make sure that someone does, until"),
    ("The provider must know before she leaves", "The provider must know before the client leaves"),
    ("dismisses her distress", "dismisses the client's distress"),
    ("her inflammatory markers were normal and repeating them does not address her current risk", "the inflammatory markers were normal, and "
     "repeating them does not address the current risk"),
    ("Telling her to ignore", "Telling the client to ignore"), ("shows she is not yet pacing herself", "shows that the client is not yet pacing "
     "activities"),
])
F.notes[C] = (SPLIT + "On screen 3, the correct option now quotes the client (“everyone would be better off without me”). On screen 4, “ending her "
              "life” is now “thoughts of suicide”. She/her was removed. The facts and answers are the same.")

# ------------------------------------------------------------------ Case Study 8 (gout)
C = "case_1782400000008"
F.notes_tab(C, "nn", [
    (0, "Day 1 0730", "The client arrived at the urgent care clinic with sudden, severe pain in the right foot. The health history and physical assessment "
     "were completed. The provider ordered blood tests and will aspirate fluid from the joint."),
    (3, "Day 1 1000", "The provider discussed the diagnosis of acute gout with the client and prescribed an anti-inflammatory medication for the attack. "
     "The client asks what can be done at home to ease the pain."),
    (4, "Day 28 1000", "The client is seen for a follow-up visit. The attack resolved in 5 days. The provider started allopurinol 100 mg by mouth daily, to "
     "be increased gradually to lower the uric acid level, and replaced hydrochlorothiazide with another antihypertensive. The nurse is beginning "
     "to teach the client about preventing future attacks."),
    (5, "Day 120 1000", "The client is seen for a follow-up visit 4 months after the attack and has had no further attacks. The weight is 107 kg (it was "
     "112 kg). The client drinks about 2.5 L of water a day. The nodule (tophus) on the left ear is slightly smaller. The client has had an itchy "
     "red rash on both forearms for 2 days and is still taking allopurinol."),
    (5, "Day 120 1015", "The client states, “I take my allopurinol every morning,” and “I switched from cola to water and low-fat milk.” The client also "
     "states, “I still have 6 or 7 beers on Saturday nights with my friends.”"),
], both([
    sec("Reason for visit", "The client is a 58-year-old male who woke at 0300 with severe pain in the right big toe. The pain is rated 9/10, and the "
        "client reports that even the touch of the bedsheet was unbearable."),
    sec("Before the attack", "The client attended a wedding yesterday, drank 6 beers, and ate shrimp and other seafood."),
    sec("Earlier attacks", "The client had two similar attacks in the left big toe in the past year. Each went away on its own in about a week."),
    sec("Medical history", "The client has hypertension, obesity, and chronic kidney disease. The client reports no morning stiffness in the hands."),
    sec("Medications", "Hydrochlorothiazide 25 mg daily."),
    sec("Diet", "The client drinks 2 cans of regular cola on most days."),
], [
    sec("Weight", "112 kg (BMI 35)."),
    sec("Right foot", "The joint at the base of the great toe is red, hot, swollen, and shiny. The skin is intact. The client cannot bear weight on "
        "the foot."),
    sec("Left ear", "There is a firm, chalky, nontender nodule on the rim of the ear."),
    sec("Hands", "The joints are not swollen."),
]))
F.swap(C, [
    ("severe pain in his right foot", "severe pain in the right foot"),
    ("Sudden, severe pain that woke him at 0300", "Sudden, severe pain that woke the client at 0300"),
    ("and his normal breathing and oxygen saturation", "and the normal breathing and oxygen saturation"),
    ("his serum uric acid is high", "the serum uric acid is high"), ("raise his uric acid because they", "raise the uric acid level because they"),
    ("that prevents him from walking", "that prevents walking"),
    ("his skin is intact, and his kidney disease is", "the skin is intact, and the kidney disease is"),
    ("because he has chronic kidney disease", "because the client has chronic kidney disease"),
    ("He has had no further attacks", "The client has had no further attacks"), ("dehydrates him, and is", "causes dehydration, and is"),
    ("His kidney function remains", "The kidney function remains"),
])
F.notes[C] = (SPLIT + "The Day 120 visit is now “4 months after the attack” (it said “the first attack”, but there were two earlier ones). “The skin is "
              "intact” was added to the assessment of the right foot, because the screen 3 rationale relies on it. He/his was removed. The other "
              "facts and the answers are the same.")

# ------------------------------------------------------------------ Case Study 9 (ankylosing spondylitis)
C = "case_1782400000009"
F.notes_tab(C, "nn", [
    (0, "Day 1 0900", "The client arrived at the clinic for assessment of low back pain. The health history and physical assessment were completed. Blood "
     "tests and imaging were ordered by the provider."),
    (1, "Day 10 1000", "The client returned for the test results. The provider made a diagnosis of ankylosing spondylitis. The client reports having a "
     "cousin with lupus and a friend with rheumatoid arthritis and asks, “Is this the same kind of arthritis?”"),
    (3, "Day 10 1030", "The provider prescribed an anti-inflammatory medication and referred the client to physiotherapy. The nurse is planning "
     "teaching about self-management. The client states, “When my back hurts I just want to curl up in bed.”"),
    (4, "Day 220 1100", "The client called the clinic and then came in. The left eye has been red and painful since this morning, with blurred vision and "
     "pain in bright light. Visual acuity is 20/20 in the right eye and 20/50 in the left eye. The left pupil is smaller than the right. There "
     "is no discharge. The client states, “It's just like last year. I thought I'd wait and see if it clears up.”"),
    (5, "Day 365 1000", "The client is seen for a 1-year follow-up visit. The uveitis has resolved, and vision is 20/20 in both eyes. Morning stiffness "
     "lasts about 15 minutes. The increase on the Schober test is 3 cm (it was 2.5 cm), and chest expansion is 4 cm (unchanged). The client swims "
     "twice a week and does the stretching program on most days. The client still smokes 10 cigarettes a day."),
    (5, "Day 365 1015", "The client states, “I sleep with two thick pillows because it's more comfortable.” The client also states, “When my eye got red "
     "again last month, I went to the eye clinic the same day.”"),
], both([
    sec("Reason for visit", "The client is a 27-year-old male who has had low back pain for 8 months. The pain came on gradually, and there was no back "
        "injury."),
    sec("Back pain", "The back is stiff for about an hour each morning and loosens after a hot shower and moving around. The pain is worse after "
        "sitting for a long time and better with exercise. The client wakes in the early morning hours with back pain and has to get up and walk "
        "around."),
    sec("Other pain", "The client reports aching deep in the buttocks, sometimes on the right and sometimes on the left, and pain at the back of both "
        "heels."),
    sec("Eyes", "Last year the client had a painful, red right eye with sensitivity to light, which an eye doctor treated."),
    sec("Other symptoms", "The client reports no numbness or weakness in the legs. Bladder and bowel function are normal."),
    sec("Family history", "The client's father has had “a stiff back” for years."),
    sec("Social history", "The client works in a warehouse and smokes 10 cigarettes a day."),
], [
    sec("Back", "Forward bending of the lower back is reduced. The increase on the Schober test is 2.5 cm (expected 5 cm or more)."),
    sec("Chest", "Chest expansion is 4 cm."),
    sec("Heels", "There is tenderness at the back of both heels, where the Achilles tendons attach."),
]))
F.swap(C, [
    ("His blood pressure is normal", "The blood pressure is normal"), ("reduce chest expansion (his is 4 cm;", "reduce chest expansion (this client's is "
     "4 cm;"),
    ("Advise him to wait a week", "Advise the client to wait a week"), ("for comfort until he is seen", "for comfort until the eye assessment"),
    ("Measure his chest expansion today", "Measure the chest expansion today"), ("Tell him that the eye problem is unrelated to his back condition",
     "Tell the client that the eye problem is unrelated to the back condition"),
    ("Teach him that this eye problem", "Teach the client that this eye problem"), ("light sensitivity while he waits", "light sensitivity while the "
     "client waits"),
    ("he is taught to seek care", "the client is taught to seek care"), ("he exercises regularly", "the client exercises regularly"),
    ("and he recognized a recurrence", "and the client recognized a recurrence"),
])
F.notes[C] = SPLIT + "He/his was removed from the questions, options and rationales. The facts and answers are the same."

F.finish("1017_unit6_charting_patch.json", "2026-12-26T16:10:00.000Z")
