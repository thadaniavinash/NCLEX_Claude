"""Sorts the 56 stand-alone questions that belonged to no unit ("Others") by the NCLEX-RN test plan's Client Needs (user request, 27 Dec 2026).

Names: NCSBN 2026 plan (the 2023 plan with "Safety and Infection Control" renamed); content lists: NCSBN 2023 plan. The course stays "Others".
python3 drafts/build_nclex_topics.py  ->  drafts/nclex_topics_patch.json
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import bank

# The last digits of each id (standalone_...); 796380 is GI Disorders (MCQ).
TOPICS = {
    "Management of Care": [1, 3, 4, 5, 7, 9, 10, 11, 26, 33, 34, 41, 43, 45, 48, 49, 52],
    "Safety and Infection Prevention and Control": [2, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 39, 40, 53, 54],
    "Health Promotion and Maintenance": [23],
    "Psychosocial Integrity": [25, 27, 28, 38, 42, 44],
    "Basic Care and Comfort": [6, 55],
    "Pharmacological and Parenteral Therapies": [29, 30, 31, 32, 35, 36, 37, 46, 51],
    "Reduction of Risk Potential": [8, 24, 796380],
    "Physiological Adaptation": [47, 50],
}
topic = {n: t for t, ns in TOPICS.items() for n in ns}
assert len(topic) == sum(map(len, TOPICS.values())) == 56

cases, standalone = bank.load()
patch = []
for i in [i for i in standalone if i["unit"] == "Others"]:
    t = topic.pop(int(i["id"][-6:]))
    print(f"{t:45}", i["title"])
    for f in ("unit", "topic", "disorder"):
        patch.append({"row": "standalone", "id": i["id"], "path": [f], "before": i[f], "after": t})
        i[f] = t
assert not topic, topic
json.dump(patch, open(os.path.join(HERE, "nclex_topics_patch.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(patch), "changes")
if "--apply" in sys.argv:  # local testing only
    bank.save(cases, standalone)
