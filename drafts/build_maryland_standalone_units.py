"""Gives the 17 Maryland stand-alone questions the course and unit of their case studies (user request, 27 Dec 2026). They stay hidden.

python3 drafts/build_maryland_standalone_units.py  ->  drafts/maryland_standalone_units_patch.json
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import bank

cases, standalone = bank.load()
number = lambda i: (re.match(r"University of Maryland - CS(\d+)\b", i["title"]) or [None, None])[1]
case = {number(c): c for c in cases if number(c)}
patch = []
for i in standalone:
    if number(i):
        c = case[number(i)]
        assert i["unit"] == "Others" and i["draft"] and c["unit"] != "Others", i["title"]
        print(i["title"], "->", c["course"], "|", c["unit"])
        for f in ("course", "unit", "topic", "disorder"):
            if i.get(f) != c.get(f):
                patch.append({"row": "standalone", "id": i["id"], "path": [f], "before": i.get(f), "after": c[f]})
                i[f] = c[f]
json.dump(patch, open(os.path.join(HERE, "maryland_standalone_units_patch.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(patch), "changes")
if "--apply" in sys.argv:  # local testing only
    bank.save(cases, standalone)
