"""Three Maryland changes the user approved on 26 Dec 2026: CS20 bow-tie (decompression instead of a STAT chest X-ray), CS15 bow-tie
(oxygenation as in the case study) and CS2 (weight and BMI in the chart). See charting_fixes.py.

Run once, on the bank as it was before the patch:
python3 drafts/build_maryland_followup_fixes.py  ->  drafts/maryland_followup_patch.json
"""
from charting_fixes import Fixer

F = Fixer()

C = "standalone_1790776801201"  # CS20 bow-tie (tension pneumothorax)
F.swap(C, [
    ("Obtain a STAT chest X-ray", "Prepare for needle decompression and chest tube insertion"),
    ("The nurse calls the rapid response team so emergency treatment (needle decompression and a chest tube) can be given. A STAT chest X-ray can help confirm the diagnosis, but it must not delay "
     "decompression.", "The nurse calls the rapid response team and prepares the equipment and the client for needle decompression, followed by chest tube insertion. Tension pneumothorax is recognized "
     "from the assessment findings, so treatment does not wait for a chest X-ray; the X-ray is obtained after the chest tube is placed."),
])
F.notes[C] = ("The correct action “Obtain a STAT chest X-ray” is now “Prepare for needle decompression and chest tube insertion”, and the rationale explains why the X-ray comes afterwards, as in the CS20 case "
              "study (you approved this change).")

C = "standalone_1790776801151"  # CS15 bow-tie (diabetic ketoacidosis)
F.swap(C, [("89% on room air", "95% on room air"), ("92% on 2 L/min NC", "95% on room air"), ("60 mm Hg</td>", "90 mm Hg</td>"),
           (" Oxygen was started at 2 L/min by nasal cannula.", "")])
F.notes[C] = ("As in the CS15 case study, the pulse oximetry reading is now 95% on room air at 1200 and 1215 (it was 89%, then 92% on 2 L/min), and no oxygen is started. The PaO₂ is 90 mm Hg instead of 60, to match. "
              "The answers are the same (you approved this change).")

C = "case_1790769567553"  # CS2 (tuberculosis)
CELL = '<td style="border:1px solid #ccd8e0; padding:8px; min-width:80px; background:white; color:#1e293b;">'
for s in F.item[C]["screens"]:
    t = next(t for t in s["leftContent"]["tabs"] if t["id"] == "tab_1790891389748")
    assert t["content"].count("</tbody>") == 1
    t["content"] = t["content"].replace("</tbody>", "".join(f"<tr>{CELL}<b>{a}</b></td>{CELL}{b}</td></tr>" for a, b in (
        ("Weight", "95 kg (210 lb)"), ("Body mass index (BMI)", "30"))) + "</tbody>")
F.swap(C, [("Client is overweight", "BMI of 30"), ("Being overweight, the home", "A BMI of 30, the home")])
F.notes[C] = ("Weight 95 kg (210 lb) and BMI 30 were added to the Vital Signs tab on every screen, from the CS2 stand-alone trend (same client). On screen 2, the row “Client is overweight” is now “BMI of 30”, "
              "and the rationale matches. The answers are the same (you approved this change).")

F.finish("maryland_followup_patch.json", "2026-12-27T02:45:00.000Z")
