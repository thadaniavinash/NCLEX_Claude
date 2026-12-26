"""NURS 1021 Unit 2 Case Study 1: adds the assessment findings that screen 1 asks about (approved by the user, 26 Dec 2026).

Run once, on the bank as it was before the patch: python3 drafts/build_1021_u2c1_findings.py -> drafts/1021_u2c1_findings_patch.json
"""
from charting_fixes import Fixer, sec

F = Fixer()
C = "cardio-case-1"
CARDIO = "<p><b>Cardiovascular:</b> The cardiac monitor shows sinus tachycardia. "
F.swap(C, [
    ("<p><b>Respiratory:</b> Respirations are shallow", sec("Neurological", "The client is alert and oriented to person, place, and time.")
     + "<p><b>Respiratory:</b> Respirations are shallow"),
    (CARDIO, CARDIO + "An S3 heart sound is heard. Pedal pulses are 2+ bilaterally, and capillary refill is less than 3 seconds. "),
    ("heart sounds (risk of S3 due to heart failure secondary to MI and hypertension)",
     "heart sounds (an S3, which is consistent with heart failure in a client with a previous MI and hypertension)"),
    ("Client orientation is normal and peripheral perfusion (pedal pulses/capillary refill) is not the primary acute concern compared to "
     "airway/breathing/cardiovascular status.", "The client is alert and oriented, and the pedal pulses (2+) and capillary refill (less than 3 seconds) are "
     "normal, so these findings do not require follow-up."),
])
F.notes[C] = ("The findings that screen 1 asks about were added to the Physical Assessment tab, as you approved: alert and oriented to person, place, and time; an S3; "
              "pedal pulses 2+ bilaterally; capillary refill less than 3 seconds. The screen 1 rationale now refers to them. This settles the “To decide” point "
              "above. The answers are the same.")
F.finish("1021_u2c1_findings_patch.json", "2026-12-26T19:20:00.000Z")
