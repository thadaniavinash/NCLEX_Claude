"""NURS 1017 Unit 1: professional charting (user request, 25 Dec 2026; same style as build_unit1_charting_fixes.py).

- Nurses' Notes in complete, professional sentences; "the client" instead of he/she.
- The long admission entries of Case Studies 2 and 3 are split: a short timed note + a Health History tab.
- Clinical facts, times and answer keys are unchanged.
Reads cases-data.js, writes drafts/1017_unit1_charting_patch.json (workflow `patch`).
Run once, on the bank as it was before the patch: python3 drafts/build_1017_unit1_charting_fixes.py
"""
import copy, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
import bank
from unit6_common import note_rows
from nurs1021_common import sec

OUT = os.path.join(HERE, "1017_unit1_charting_patch.json")
FLAGGED = "2026-12-25T23:30:00.000Z"
cases, standalone = bank.load()
rows = {"cases": cases, "standalone": standalone}
before = {i["id"]: copy.deepcopy(i) for r in rows.values() for i in r}
item = {i["id"]: i for r in rows.values() for i in r}
notes = {}


def swap(it, pairs):
    """Replace text everywhere in the item's screens; every pair must be found."""
    for a, b in pairs:
        n = 0

        def walk(v):
            nonlocal n
            if isinstance(v, str):
                n += v.count(a)
                return v.replace(a, b)
            if isinstance(v, list):
                return [walk(x) for x in v]
            if isinstance(v, dict):
                return {k: walk(x) for k, x in v.items()}
            return v
        it["screens"] = walk(it["screens"])
        assert n, (it["id"], a)


def chart(it, intro, tab_id, rows_, history=None):
    for s in it["screens"]:
        left = s["leftContent"]
        assert left["intro"] == it["screens"][0]["leftContent"]["intro"] or left["intro"] == intro
    for s in it["screens"]:
        left = s["leftContent"]
        left["intro"] = intro
        i = next(k for k, t in enumerate(left["tabs"]) if t["id"] == tab_id)
        left["tabs"][i]["content"] = note_rows(rows_)
        if history:
            left["tabs"].insert(i + 1, {"id": "hx_" + tab_id, "title": "Health History", "content": "".join(history)})


# ------------------------------------------------------------------ Case Study 1 (campus outbreak)
C = item["case_1781534070850"]
chart(C, "The campus clinic nurse is caring for a 19-year-old student who visits the campus health centre on Monday "
      "morning. The client reports feeling well the previous day and attending a catered dinner in the residence at 1800. "
      "At approximately 0200 this morning, the client developed nausea, two episodes of vomiting, three loose stools, mild "
      "abdominal cramping, and fatigue. Two roommates who attended the same dinner have sent text messages saying that they "
      "have similar symptoms. The client has no chronic health conditions, takes no regular medications, and has not "
      "travelled recently.",
      "nn_1781534070850", [
          ("1000", "The client is alert, answers questions appropriately, and appears tired. The lips are mildly dry. The "
           "client is able to sit and walk without assistance. The client reports no chronic illness, current medications, "
           "recent travel, or known allergies. The client reports a mild left ankle sprain 6 months ago, which has "
           "resolved. The client states feeling worried about a midterm examination scheduled for next week."),
          ("1015", "The clinic records were reviewed. They show no visits for similar symptoms during the previous 7 days."),
      ])
q = C["screens"][0]["question"]
assert q["preamble"] == q["stem"]
q["preamble"] = "The nurse has reviewed the Nurses' Notes and the Vital Signs."
notes[C["id"]] = ("The 1000 and 1015 Nurses' Notes and the introduction are in full sentences, without he/she; times are written "
                  "1800 and 0200. Screen 1 showed its question twice; the first copy is now “The nurse has reviewed the "
                  "Nurses' Notes and the Vital Signs.”.")

# ------------------------------------------------------------------ Case Study 2 (allostatic overload)
C = item["case_1782350000001"]
chart(C, "The occupational health nurse is assessing a 44-year-old male client, a high school vice-principal, who visits the "
      "employee health clinic on Tuesday morning reporting physical and psychological distress that has increased over "
      "recent weeks.",
      "nn_1", [
          ("0830", "The client arrived at the employee health clinic. The client appears exhausted, with dark circles under the "
           "eyes and a clenched jaw. The client reports headaches, poor sleep, and burning epigastric discomfort. The health "
           "history was obtained."),
      ], [
          sec("Reason for visit", "The client reports persistent, band-like headaches across the forehead and the back of the "
              "head, fatigue that worsens by midday, and severe insomnia. The client reports waking nightly at around 0300 "
              "with racing thoughts. The client also reports gnawing, burning epigastric discomfort that is getting worse and "
              "intensifies shortly after drinking espresso."),
          sec("Work and stress", "The client reports working 65–70 hours a week for the past 4 months because of "
              "administrative restructuring, student disciplinary hearings, and upcoming provincial accreditation reviews."),
          sec("Caffeine", "Over the past 2 weeks, the client has increased caffeine intake from 1 morning coffee to 5–6 "
              "espresso shots daily to stay focused and make up for lost sleep."),
          sec("Medications", "Over the past 2 weeks, the client has been taking ibuprofen 800 mg orally 3 to 4 times daily on "
              "an empty stomach. The ibuprofen was prescribed at a walk-in clinic for the headaches."),
          sec("Medical history", "The client reports no history of chronic illness."),
          sec("Social history", "The client reports no tobacco or illicit drug use. The client drinks 1–2 beers on some "
              "weekends and has had none recently."),
          sec("Family history", "The client's father was diagnosed with essential hypertension at age 48 and had an acute "
              "myocardial infarction at age 58."),
      ])
swap(C, [
    ("indicates that he has progressed to", "indicates that the client has progressed to"),
    ("permanent sequelae of his gastrointestinal lining", "permanent sequelae of the gastrointestinal lining"),
    ("clinical remission of his acute manifestations", "clinical remission of the acute manifestations"),
    ("random non-fasting; client last ate 3 hours ago", "random non-fasting; the client last ate 3 hours ago"),
    ("Moderate tenderness localized to the epigastrium on palpation; no guarding, no rebound tenderness, bowel sounds "
     "normoactive in all 4 quadrants",
     "There is moderate tenderness over the epigastrium on palpation, with no guarding or rebound tenderness. Bowel sounds "
     "are normal in all 4 quadrants."),
    ("Marked palpatory hypertonicity and tenderness of bilateral upper trapezius, splenius capitis, and suboccipital muscles",
     "The upper trapezius, splenius capitis, and suboccipital muscles are markedly tense and tender on palpation on both "
     "sides."),
    ("Epigastric burning completely resolved; no abdominal tenderness on palpation; tension headaches absent over the past 14 "
     "days; client reports sleeping 7 hours nightly and feeling refreshed.",
     "The epigastric burning has resolved completely, and there is no abdominal tenderness on palpation. The client reports "
     "no tension headaches over the past 14 days, sleeping 7 hours nightly, and feeling refreshed."),
    ("Client stopped the ibuprofen; reduced caffeine to 1 morning cup; completed 4-week course of prescribed oral omeprazole "
     "20 mg daily; attending twice-weekly stress-reduction and mindfulness sessions.",
     "The client stopped the ibuprofen, reduced caffeine to 1 cup of coffee in the morning, completed the 4-week course of "
     "prescribed oral omeprazole 20 mg daily, and is attending stress-reduction and mindfulness sessions twice a week."),
    ("No gastrointestinal bleeding or ulceration occurred; no residual organ damage or permanent tissue lesions.",
     "No gastrointestinal bleeding or ulceration occurred. There is no residual organ damage or permanent tissue lesion."),
])
notes[C["id"]] = ("The long 0830 note is now a short note plus a Health History tab (on every screen), in full sentences and "
                  "without he/she; the examination and follow-up findings are full sentences too. The introduction now says "
                  "“male client”, because screen 2 asks about sex as a predisposing factor.")

# ------------------------------------------------------------------ Case Study 3 (rheumatoid arthritis)
C = item["case_1782350000002"]
chart(C, "The nurse in the outpatient rheumatology clinic is caring for a 29-year-old female client who has progressive joint "
      "swelling, morning stiffness, severe fatigue, and pain in both hands and wrists.",
      "nn_2", [
          ("0900", "The client arrived at the clinic with a spouse for assessment of symptoms in both hands and wrists. The "
           "client states that morning stiffness now lasts more than 2.5 hours before the fingers can bend enough to hold a "
           "coffee cup. The health history was obtained, and the physical assessment was completed."),
      ], [
          sec("8 months ago", "The family physician ordered routine blood work because the client reported non-specific "
              "fatigue. The antinuclear antibody (ANA) was positive and the rheumatoid factor (RF) was elevated. The client "
              "reports having no joint pain, no swelling, and normal physical function at that time."),
          sec("3 weeks ago", "The client had a 10-day period of vague, generalized malaise, mild muscle aches, and mild "
              "fatigue, and describes it as a feeling of “coming down with something”. The client had no joint symptoms."),
          sec("5 days ago", "After a severe acute viral upper respiratory infection, the client woke suddenly with intense, "
              "throbbing pain, redness, warmth, and marked swelling in both wrists and in the second and third "
              "metacarpophalangeal (MCP) joints of both hands."),
          sec("Medical history", "The client reports no previous chronic illness and took no regular medications before this "
              "flare."),
          sec("Social history", "The client reports not smoking and not drinking alcohol."),
          sec("Family history", "The client's maternal grandmother had severe rheumatoid arthritis that caused deformities of "
              "the hand joints."),
      ])
swap(C, [
    ("Bilateral symmetric boggy swelling, erythema, and palpable warmth of the 2nd and 3rd MCP joints and bilateral carpal "
     "joints. No gross structural deformities present.",
     "There is symmetrical, boggy swelling with erythema and palpable warmth of the 2nd and 3rd MCP joints and the wrists on "
     "both sides. There are no visible joint deformities."),
    ("Client rates bilateral hand/wrist joint pain as 8/10 on numeric scale; wrist flexion measured at 30° bilaterally "
     "(limited by pain and edema).",
     "The client rates the pain in both hands and wrists as 8/10 on a numeric scale. Wrist flexion is 30° on both sides, "
     "limited by pain and edema."),
    ("and she remains stable on methotrexate", "and the client remains stable on methotrexate"),
    ("Client has resumed full-time employment as an accountant with ergonomic keyboard modifications. She reports high quality "
     "of life and independent self-care.",
     "The client has returned to full-time work as an accountant, using an ergonomic keyboard. The client reports a high "
     "quality of life and independent self-care."),
    ("clinical status at her 6-month follow-up visit", "clinical status at the 6-month follow-up visit"),
    ("achieved remission, her autoimmune disorder", "achieved remission, the autoimmune disorder"),
    ("unrelated to her medical treatment", "unrelated to the medical treatment"),
])
notes[C["id"]] = ("The long 0900 note is now a short note plus a Health History tab set out by date (on every screen), in full "
                  "sentences and without he/she. The assessment and follow-up findings are full sentences too.")

# ------------------------------------------------------------------ Stand-alone questions
def one(iid, pairs, note, intro=None):
    swap(item[iid], pairs)
    if intro:
        item[iid]["screens"][0]["leftContent"]["intro"] = intro
    notes[iid] = note


one("standalone_1783010000002", [
    ("<p><strong>Chief Complaint:</strong> Client reports severe shortness of breath and pleuritic chest soreness.<br>"
     "<strong>Triage Vitals:</strong> T 37.8° C, P 108 beats/min, RR 26 breaths/min, BP 142/86 mm Hg, SpO2 89% on room air."
     "<br><strong>Physical Assessment:</strong> Tachypneic with intercostal retractions; coarse expiratory wheezes audible "
     "bilaterally.</p>",
     sec("Reason for visit", "The client reports severe shortness of breath and chest soreness that is worse with breathing.")
     + sec("Vital signs", "T 37.8° C, P 108 beats/min, RR 26 breaths/min, BP 142/86 mm Hg, SpO<sub>2</sub> 89% on room air")
     + sec("Physical assessment", "The client is breathing rapidly, with intercostal retractions. Coarse expiratory wheezes "
           "are heard on both sides.")),
    ("Client states, 'I have felt short of breath for the past three days.'",
     "The client states, “I have felt short of breath for the past three days.”"),
    ("Client describes a sharp", "The client describes a sharp"),
    ("Client reports feeling dizzy", "The client reports feeling dizzy"),
], "The triage notes and the answer choices are in full sentences; the facts are the same.")

ST3 = item["standalone_1783010000003"]
old3 = ST3["screens"][0]["leftContent"]["tabs"][0]["content"]
one("standalone_1783010000003", [
    (old3, note_rows([("1400", "The client is writhing on the stretcher and rates the abdominal pain as 10/10. The abdomen is "
        "mildly distended but soft, with minimal tenderness on palpation; the pain is severely out of proportion to the "
        "physical findings. The skin is pale and diaphoretic. The client passed dark liquid stool that tested positive for "
        "occult blood. Vital signs: T 38.3° C, HR 124 beats/min (atrial fibrillation), RR 28 breaths/min, BP 92/58 mm Hg.")])),
], "The 1400 nurses' note is in full sentences; the findings are the same.",
    intro="A 76-year-old client with a history of atrial fibrillation and peripheral vascular disease has severe, diffuse "
          "periumbilical abdominal pain that began suddenly 4 hours ago.")

one("standalone_1783010000006", [
    ("Client reports progressive foot throbbing and chills starting 24 hours ago. Inspection reveals mixed chronic ischemic and "
     "acute infectious changes to the right forefoot.",
     "The client reports chills and throbbing in the foot that began 24 hours ago and are getting worse. Inspection shows both "
     "chronic ischemic changes and acute infectious changes in the right forefoot."),
    ("Client presents for scheduled foot check.", "The client arrived for a scheduled foot check."),
    ("Right second toe displays dry, dark brown, shriveled tissue with a distinct line of demarcation and no drainage",
     "The right second toe has dry, dark brown, shriveled tissue with a distinct line of demarcation and no drainage"),
    ("The adjacent third toe is swollen, tense, and oozing malodorous purulent fluid",
     "The adjacent third toe is swollen and tense, with foul-smelling purulent drainage"),
    ("Crepitus is palpated along the dorsal forefoot with audible subcutaneous bubbling",
     "Crepitus is palpated along the top of the forefoot, with audible crackling under the skin"),
    ("Temperature is 36.6° C, heart rate 74 beats/min",
     "The temperature is 36.6° C and the heart rate is 74 beats/min"),
    ("Surrounding metatarsal skin is hot, violaceous, and rapidly extending red streaks are observed ascending the ankle",
     "The surrounding skin is hot and purplish, with red streaks spreading rapidly up the ankle"),
    ("Capillary refill in left foot is 2 seconds", "Capillary refill in the left foot is 2 seconds"),
], "The clinic note and the highlight passage are in full sentences; the same three phrases are correct. The reasons shown after "
   "Submit follow the new wording.")

one("standalone_1783010000007", [("Heart Rate (bpm)", "Heart Rate"), ("Respiratory Rate (/min)", "Respiratory Rate"),
                                 ("Blood Pressure (mm Hg)", "Blood Pressure")],
    "In the Vital Signs Trend, the units are now only beside the values (blood pressure in mm Hg).")
swap(item["standalone_1783010000007"], [("110/68 (MAP 82)", "110/68 mm Hg (MAP 82)"), ("94/56 (MAP 69)", "94/56 mm Hg (MAP 69)"),
                                        ("78/44 (MAP 55)", "78/44 mm Hg (MAP 55)")])

# ------------------------------------------------------------------ checks and patch
def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, dict)):
        for x in (v.values() if isinstance(v, dict) else v):
            yield from strings(x)


def key(v):
    """Everything that decides the score."""
    if isinstance(v, dict):
        return {k: key(x) for k, x in v.items() if k in ("correct", "correctIndex", "correctIndices", "type", "limit",
                "maxCorrectSelections") or isinstance(x, (list, dict))}
    return [key(x) for x in v] if isinstance(v, list) else v if not isinstance(v, str) else None


patch = []
for row, items in rows.items():
    for it in items:
        old = before[it["id"]]
        if it["id"] not in notes:
            assert it == old
            continue
        for s, o in zip(it["screens"], old["screens"]):
            assert key(s["question"]) == key(o["question"]), it["id"]
        text = " ".join(re.sub(r"<[^>]+>", " ", x) for x in strings(it["screens"]))
        for bad in (r"\b(he|she|his|her|him|hers)\b", r"\b(H/O|c/o|s/p|WNL|pt)\b", r"(?<![Tt]he )\bClient (?!Finding)\w+s\b"):
            m = re.search(bad, text)
            if m:
                print("CHECK", it["title"], text[max(0, m.start() - 50):m.end() + 40])
        n = "Charting by Claude, 25 Dec 2026; please check:\n" + notes[it["id"]]
        prev = (old.get("authorReview") or {}).get("note")
        it["authorReview"] = {"note": prev + "\n\n" + n if prev else n, "flaggedAt": FLAGGED}

        def add(path, a, b):
            if a != b:
                patch.append({"row": row, "id": it["id"], "path": path, "before": a, "after": b})
        for i, (s, o) in enumerate(zip(it["screens"], old["screens"])):
            for f in ("intro", "tabs"):
                add(["screens", i, "leftContent", f], o["leftContent"].get(f), s["leftContent"].get(f))
            for f in s["question"]:
                add(["screens", i, "question", f], o["question"].get(f), s["question"][f])
        add(["authorReview"], old.get("authorReview"), it["authorReview"])
json.dump(patch, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(patch), "changes to", len({p["id"] for p in patch}), "items")
if "--apply" in sys.argv:  # local testing only: never commit the result
    bank.save(cases, standalone)
