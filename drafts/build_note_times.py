"""Three notes mentioned a time later than their own (user request, 25 Dec 2026): each later finding gets its own timed entry.
Writes drafts/note_times_patch.json (workflow `patch`)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import bank

END = '</span></p>'
row = lambda t, s: f'<p class="nurse-note-row"><span class="nurse-note-time">{t}:</span><span class="nurse-note-text">{s}</span></p>'
CASES = {
    'case_1786010000004': ([(' Blood work was drawn at 1015.' + END, END + row('Day 1 1015', 'Blood work was drawn.'))], 6,
                           'the blood draw is now its own Day 1 1015 entry (it was inside the 0930 note).'),
    'case_1786010000008': ([(' Blood work was drawn at 0845.' + END, END + row('Day 1 0845', 'Blood work was drawn.'))], 6,
                           'the blood draw is now its own Day 1 0845 entry (it was inside the 0830 note).'),
    'case_1782410000009': ([('Postictal: drowsy, oriented to person only at 0630, oriented × 4 at 0715. Provider notified.' + END,
                             'Postictal and drowsy. Provider notified.' + END + row('Day 2 0630', 'The client is drowsy and oriented to person only.')
                             + row('Day 2 0715', 'The client is oriented × 4.')),
                            ("from Day 2 0614 and Day 3 1000", "from Day 2 0614, 0630 and 0715 and Day 3 1000")], 2,
                           'the 0630 and 0715 findings are now their own entries (they were inside the Day 2 0614 note), and the screen 6 preamble names them.'),
}
patch = []
for item in bank.load()[0]:
    if item['id'] not in CASES:
        continue
    subs, expected, what = CASES[item['id']]

    def walk(o, path):
        count = 0
        if isinstance(o, str):
            new = o
            for a, b in subs:
                new = new.replace(a, b)
            if new != o:
                patch.append({'row': 'cases', 'id': item['id'], 'path': path, 'before': o, 'after': new})
                return 1
            return 0
        pairs = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()
        for k, v in pairs:
            if k != 'authorReview':
                count += walk(v, path + [k])
        return count

    found = walk(item, [])
    assert found == expected, (item['id'], found)
    old = item.get('authorReview')
    note = 'Note times: ' + what
    patch.append({'row': 'cases', 'id': item['id'], 'path': ['authorReview'], 'before': old,
                  'after': {'note': f"{old['note']}\n\n{note}" if old else note, 'flaggedAt': '2026-12-25T22:00:00.000Z'}})
json.dump(patch, open(os.path.join(HERE, 'note_times_patch.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(patch), 'fields in', len({p['id'] for p in patch}), 'items')
