"""Painted illustrations in the stand-alone questions and question sets: (id, old figure or None, new figure, alt, caption or None = keep the caption). No word of a rationale is removed."""
import re, sys, os, json
from figkit import fig, bank, ROOT
MARK = '<p class="rationale-strategy">'; WHEN = '2027-01-02T00:30:00.000Z'
MY = 'A normal myelinated axon, in which the impulse jumps from node to node, above a demyelinated axon, in which the impulse slows or fails.'
COR = 'Cross-sections of a coronary artery: normal lumen, stable plaque, ruptured plaque with a partial thrombus, and complete occlusion by thrombus.'
ALV = 'Air-filled alveoli beside alveoli filled with exudate in pneumonia.'
DVT = 'A leg with deep vein thrombosis beside the unaffected leg: edema, erythema and warmth of the calf.'
DY = 'A client in acute respiratory distress sitting upright and leaning on the arms, with diaphoresis, anxious expression and use of accessory muscles labelled.'
FAST = 'A client with drooping of the {} side of the mouth, beside the FAST assessment: face, arms, speech, time.'
SIC = 'Biconcave, flexible red blood cells beside rigid, sickled red blood cells, with the steps from polymerization to ischemia.'
L = [
 (1783050000008, 'skin-lesions', 'il-lesions', 'Eight primary skin lesions (macule, papule, plaque, nodule, vesicle, bulla, pustule, wheal) and six secondary lesions (scale, crust, fissure, erosion, lichenification, scar).', None),
 (1783050000004, 'sa-nines', 'il-nines-36', 'Front and back of an adult with the rule of nines percentages; the whole right arm, the front of the trunk and the front of the right leg are marked, total 36%.', None),
 (1783070000006, 'real-aphasia', 'il-brain-lobes', 'The left cerebral hemisphere with the lobes, the Broca area and the Wernicke area labelled.', None),
 (1783070000002, 'real-myelin', 'il-myelin-2', MY, None), (1783070000003, 'real-myelin', 'il-myelin-2', MY, None), (1785040000023, 'sata4-myelin', 'il-myelin-2', MY, None),
 (1783060000006, 'real-gout', 'il-podagra', 'Acute gout of the right great toe, with a magnified view of the joint showing inflamed synovium, urate crystals and neutrophils.', None),
 (1790776801061, 'real-coronary', 'il-coronary', COR, None), (1785020000004, 'sata2-coronary', 'il-coronary-2', COR, None),
 (1785010000011, 'marrow-empty', 'il-marrow', 'Bone marrow with normal cellularity beside a hypocellular marrow replaced by fat in aplastic anemia.', None),
 (1785030000016, 'sata3-airway', 'il-asthma-2', 'Cross-sections of a normal bronchus and a bronchus in an asthma exacerbation with bronchospasm, mucosal edema and mucus.', None),
 (1790300000011, 'real-alveoli', 'il-alveoli-2', ALV, None), (1785030000026, 'real-alveoli', 'il-alveoli-2', ALV, 'Consolidation (right): exudate and neutrophils replace the air.'),
 (1790776801121, 'real-hiatal', 'il-gerd', 'The gastroesophageal junction with a relaxed lower esophageal sphincter and gastric contents flowing back into the esophagus.', 'The sphincter stays relaxed, so gastric acid reaches the unprotected esophagus.'),
 (1783030000003, None, 'il-gowers', 'Gowers sign in four steps: a child rises from the floor by pushing the hands up the thighs.', 'How weakness of the hip and thigh muscles looks when the child stands up.'),
 (1783030000004, None, 'il-marfan', 'A client with Marfan syndrome: the eyes, mouth, aorta, lungs, spine and chest, hands and limbs labelled.', 'The findings that should make the nurse think of the aorta.'),
 (1783030000006, None, 'il-sickling', SIC, 'The change in shape behind the steps SICKLE and STICK.'), (1785010000022, None, 'il-sickling', SIC, 'Flexible cells pass through the capillary; rigid cells obstruct it and break easily.'),
 (1783050000011, None, 'il-inhalation-2', 'A client with inhalation injury: facial burns, soot in the mouth, and the findings of the larynx, lungs and brain labelled.', 'Confusion is the finding that points to hypoxia or carbon monoxide.'),
 (1783060000005, None, 'il-vertebra', 'A vertebral compression fracture with anterior wedging, beside an older adult with thoracic kyphosis.', 'What prevention avoids: compression fractures, kyphosis and loss of height.'),
 (1783070000010, None, 'il-fast', FAST.format('right'), 'This client has the facial droop, the arm weakness and the speech deficit, all from the left hemisphere.'),
 (1790776801211, None, 'il-graves', 'Client with Graves disease: bilateral exophthalmos, lid retraction and stare, with dry eyes and the neck to inspect labelled.', 'Protruding eyes point to Graves disease. Fever, tachycardia and agitation point to the storm.'),
 (1790776801131, None, 'il-dyspnea', DY, 'Orthopnea explains why this client sleeps in a recliner.'), (1785020000020, None, 'il-dyspnea-2', DY, 'Left-sided failure at the bedside.'),
 (1784060000004, None, 'il-cirrhosis', 'A cirrhotic liver with regenerative nodules beside a client with jaundice and spider angiomas.', 'Other findings of the same disease: jaundice and spider angiomas.'),
 (1790776801101, None, 'il-dvt-2', DVT, 'The source of the embolus: the deep vein thrombosis.'), (1785020000029, None, 'il-dvt-2', DVT, 'One leg, not both: compare the two calves.'),
 (1785010000006, None, 'il-hemarthrosis-2', 'A normal knee joint beside a knee with hemarthrosis, in which blood distends the joint capsule.', 'Blood distends the joint capsule, which explains the warmth, the tension and the flexed position.'),
 (1785010000025, None, 'il-newborn-jaundice-2', 'A newborn with jaundice of the face and sclerae, with the progression of jaundice described.', 'The time of onset separates pathological from physiological jaundice.'),
 (1785020000011, None, 'il-af-stroke-2', 'The heart with the left atrial appendage and the route to the brain numbered: atrial fibrillation, stasis, embolization, arterial occlusion.', 'From the rhythm to the stroke.'),
 (1785040000021, None, 'il-facial-rash', 'The malar rash of lupus, which spares the nasolabial folds, beside impetigo with honey-coloured crusts around the mouth.', 'The malar rash (left) beside impetigo, which can be mistaken for it.')]
cases, single = bank.load(); by = {q['id'].split('_')[1]: q for q in single}; patch = []; text = lambda h: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', re.sub(r'<figure.*?</figure>', '', h, flags=re.S))).strip()
for i, was, new, alt, cap in L:
    it = by[str(i)]; q = it['screens'][0]['question']; b = q['explanation']; assert b.count(MARK) == 1 and new not in b, i
    if was:
        m = [f for f in re.findall(r'<figure.*?</figure>', b, re.S) if f'files/rationale/{was}.svg' in f]; assert len(m) == 1, (i, was)
        c = cap or re.search(r'<figcaption[^>]*>(.*?)</figcaption>', m[0], re.S)[1]; a = b.replace(m[0], fig(new, alt, c))
    else: a = b.replace(MARK, fig(new, alt, cap) + MARK)
    assert text(a) == text(b), i; o = it.get('authorReview')
    rev = {'note': ('One drawing of the rationale was replaced with' if was else 'Added to the rationale:') + ' one of your illustrations (labels editable). No word of the rationale, the question, the options or the answer key was changed.' + ('\n\n' + o['note'] if o and o.get('note') else ''), 'flaggedAt': WHEN}
    patch += [{'row': 'standalone', 'id': it['id'], 'path': ['screens', 0, 'question', 'explanation'], 'before': b, 'after': a}, {'row': 'standalone', 'id': it['id'], 'path': ['authorReview'], 'before': o, 'after': rev}]; q['explanation'] = a; it['authorReview'] = rev
json.dump(patch, open(os.path.join(ROOT, 'drafts', 'blend_standalone_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
if '--apply' in sys.argv: bank.save(cases, single)
print(len(L), 'questions', sum(1 for x in L if x[1]), 'replaced', len(patch), 'changes')
