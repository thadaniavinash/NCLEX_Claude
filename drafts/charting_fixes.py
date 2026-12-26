"""Shared steps for rewriting charts in the approved charting style, unit by unit (see CLAUDE.md, "Charting style").

Used by build_1017_unit<n>_charting_fixes.py (from Unit 2 on). Each script reads cases-data.js, edits items through a
Fixer, and writes a patch for the workflow (`patch`). finish() refuses any change to an answer key.
"""
import copy, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
import bank
from unit6_common import note_rows
from nurs1021_common import sec  # noqa: F401 (used by the unit scripts)

KEY_FIELDS = ("correct", "correctIndex", "correctIndices", "type", "limit", "maxCorrectSelections")


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, (list, dict)):
        for x in (v.values() if isinstance(v, dict) else v):
            yield from strings(x)


def key(v):
    """Everything that decides the score."""
    if isinstance(v, dict):
        marked = {"highlight key": sum(h["content"].count("|correct}") for h in v["highlightTabs"])} if v.get("highlightTabs") else {}
        return {**marked, **{k: key(x) for k, x in v.items() if k not in ("highlightTabs", "highlightReasons")
                             and (k in KEY_FIELDS or isinstance(x, (list, dict)))}}
    return [key(x) for x in v] if isinstance(v, list) else v if not isinstance(v, str) else None


class Fixer:
    def __init__(self):
        cases, standalone = bank.load()
        self.rows = {"cases": cases, "standalone": standalone}
        self.item = {i["id"]: i for r in self.rows.values() for i in r}
        self.before = copy.deepcopy(self.item)
        self.notes = {}

    def swap(self, iid, pairs):
        """Replace text everywhere in the item's screens; every pair must be found."""
        it = self.item[iid]
        for a, b in pairs:
            n = 0

            def walk(v):
                nonlocal n
                if isinstance(v, str):
                    n += v.count(a)
                    return v.replace(a, b)
                if isinstance(v, list):
                    return [walk(x) for x in v]
                return {k: walk(x) for k, x in v.items()} if isinstance(v, dict) else v
            it["screens"] = walk(it["screens"])
            assert n, (iid, a)

    def intro(self, iid, text):
        screens = self.item[iid]["screens"]
        assert len({s["leftContent"]["intro"] for s in screens}) == 1, iid
        for s in screens:
            s["leftContent"]["intro"] = text

    def notes_tab(self, iid, tab_id, entries, docs=()):
        """entries: [(first screen, label, text)]; docs: [(tab id, title, [paragraphs])] placed after the notes.
        tab_id None: the tab titled Nurses' Notes (older cases give it another id on each screen)."""
        for n, s in enumerate(self.item[iid]["screens"]):
            tabs = s["leftContent"]["tabs"]
            i = next(k for k, t in enumerate(tabs) if t["id"] == tab_id or (tab_id is None and t["title"] == "Nurses' Notes"))
            new = [(label, text) for first, label, text in entries if n >= first]
            old_labels = re.findall(r'nurse-note-time">(.*?):</span>', tabs[i]["content"])
            assert old_labels == [label for label, _ in new], (iid, n, old_labels)
            tabs[i]["content"] = note_rows(new)
            tabs[i + 1:i + 1] = [{"id": d, "title": t, "content": "".join(p)} for d, t, p in docs]

    def label(self, iid, old, new, preambles):
        """Changes the time label of a note (and its preambles, as swap pairs) before notes_tab()."""
        self.swap(iid, [(f'nurse-note-time">{old}:</span>', f'nurse-note-time">{new}:</span>')] + preambles)

    def passage(self, iid, docs, keep=(), screen=0):
        """Rebuilds the highlight passage of a screen (index, first by default) from docs, [(tab id, title, [html])], where {n:text} marks the text that replaces
        phrase n of the old passage (counted over all its tabs); its answer and reason stay. keep: titles of old passage tabs left as they
        are, placed last. Returns docs without the marks."""
        q = self.item[iid]["screens"][screen]["question"]
        tabs = q["highlightTabs"]
        old = re.findall(r"\{([^{}|]*)(\|correct)?\}", "".join(t["content"] for t in tabs))
        reasons = {r["phrase"]: r["reason"] for r in q["highlightReasons"]}
        new, seen, pattern = [], [], r"\{(\d+):([^{}]*)\}"

        def mark(m):
            phrase, correct = old[int(m[1])]
            seen.append(int(m[1]))
            new.append({"phrase": m[2], "reason": reasons[html.unescape(phrase)]})
            return "{" + m[2] + correct + "}"
        kept = [t for t in tabs if t["title"] in keep]
        assert len(kept) == len(keep), iid
        q["highlightTabs"] = [{"id": f"hp{n}", "title": t, "content": re.sub(pattern, mark, "".join(p))} for n, (_, t, p) in enumerate(docs, 1)] + kept
        for t in kept:
            for phrase, _ in re.findall(r"\{([^{}|]*)(\|correct)?\}", t["content"]):
                seen.append(next(i for i, o in enumerate(old) if o[0] == phrase))
                new.append({"phrase": phrase, "reason": reasons[html.unescape(phrase)]})
        assert sorted(seen) == list(range(len(old))), (iid, seen)
        q["highlightReasons"] = new
        return [(i, t, [re.sub(pattern, r"\2", x) for x in p]) for i, t, p in docs]

    def finish(self, out, flagged):
        patch = []
        for row, items in self.rows.items():
            for it in items:
                old, iid = self.before[it["id"]], it["id"]
                if iid not in self.notes:
                    assert it == old, iid
                    continue
                text = " ".join(re.sub(r"<[^>]+>", " ", x) for x in strings(it["screens"]))
                for bad in (r"\b(he|she|his|her|him|hers)\b", r"\b(H/O|c/o|s/p|status-post|WNL|pt|VS|RA)\b",
                            r"(?<![Tt]he )\b[Cc]lient (?!Finding|Instruction)(\w+s|is|has|was|in|transferred)\b"):
                    for m in re.finditer(bad, text, re.I if "he|she" in bad else 0):
                        print("CHECK", it["title"], "...", text[max(0, m.start() - 50):m.end() + 40])

                def add(path, a, b):
                    if a != b:
                        patch.append({"row": row, "id": iid, "path": path, "before": a, "after": b})
                for i, (s, o) in enumerate(zip(it["screens"], old["screens"])):
                    assert key(s["question"]) == key(o["question"]), iid
                    for f in ("intro", "tabs"):
                        add(["screens", i, "leftContent", f], o["leftContent"].get(f), s["leftContent"].get(f))
                    for f in s["question"]:
                        add(["screens", i, "question", f], o["question"].get(f), s["question"][f])
                add(["description"], old.get("description"), it.get("description"))
                n = f"Charting by Claude, {int(flagged[8:10])} Dec 2026; please check:\n" + self.notes[iid]
                prev = (old.get("authorReview") or {}).get("note")
                it["authorReview"] = {"note": prev + "\n\n" + n if prev else n, "flaggedAt": flagged}
                add(["authorReview"], old.get("authorReview"), it["authorReview"])
        with open(os.path.join(HERE, out), "w", encoding="utf-8") as f:
            json.dump(patch, f, indent=1, ensure_ascii=False)
        print(len(patch), "changes to", len({p["id"] for p in patch}), "items")
        if "--apply" in sys.argv:  # local testing only: never commit the result
            bank.save(self.rows["cases"], self.rows["standalone"])
