"""Puts the registered symbol on the first NCLEX / NCLEX-RN in each text field of the bank (user request, 2 Jan 2027).

python3 drafts/build_registered_mark.py  ->  drafts/registered_mark_patch.json   (--apply: local testing only)
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import bank

MARK = re.compile(r"\bNCLEX(-RN|-PN)?\b(?![®_/.])(?![^<]*>)")  # not inside a tag or an address
cases, standalone = bank.load()
patch = []

def walk(node, row, item, path):
    for k, v in (node.items() if isinstance(node, dict) else enumerate(node)):
        if k == "authorReview":
            continue
        if isinstance(v, (dict, list)):
            walk(v, row, item, path + [k])
        elif isinstance(v, str) and "NCLEX" in v and "NCLEX®" not in v and "NCLEX-RN®" not in v:
            new = MARK.sub(lambda m: m.group(0) + "®", v, count=1)
            if new != v:
                patch.append({"row": row, "id": item["id"], "path": path + [k], "before": v, "after": new})
                node[k] = new

for row, items in (("cases", cases), ("standalone", standalone)):
    for item in items:
        walk(item, row, item, [])
json.dump(patch, open(os.path.join(HERE, "registered_mark_patch.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(patch), "changes in", len({p["id"] for p in patch}), "items")
if "--apply" in sys.argv:
    bank.save(cases, standalone)
