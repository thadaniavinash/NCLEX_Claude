"""Versions of the painted figures for the stand-alone questions: wording without "this client" and, for the question sets, without interventions or medications.
    ILLUS=<clean pictures> python3 illus_sa.py"""
import illus_figs as F
from illus_figs import *  # noqa: F401,F403
from illus_figs import _nbox
_save = Svg.save
def again(fn, new, foot):
    """the same figure under another name with another note"""
    Svg.save = lambda s, name, f=None: _save(s, new, foot)
    try: return fn()
    finally: Svg.save = _save
def swap(fn, new, foot, items, caption=None):
    """the same, with other boxes beside the picture"""
    o = F.rows; F.rows = lambda g, img, w, it, crop=None, cap=None, top=0: o(g, img, w, items, crop, caption or cap, top)
    try: return again(fn, new, foot)
    finally: F.rows = o
def nines3(): return nines('il-nines-36', 'Rule of nines (adult): the client’s burns', {'trunk-f': RED, 'rarm': RED, 'rleg-f': RED}, _nbox('This client (red)', [('Whole right arm', '9', hx(RED)), ('Front of trunk', '18', hx(RED)), ('FRONT of right leg', '9', hx(RED))], '36%', 'Right arm = 4.5 front + 4.5 back. A whole leg would be 18%.'), '“Front only” halves an arm to 4.5% and a leg to 9%. Superficial burns (erythema only) are not counted.')

if __name__ == '__main__':
    nines3()
    again(myelin, 'il-myelin-2', 'Heat and fever slow demyelinated axons further (Uhthoff phenomenon). Damaged fibres also tire with use, so fatigue increases by the afternoon. Manifestations depend on the location: optic nerve (blurred vision), cerebellum (ataxia), spinal cord (bladder, legs).')
    again(coronary, 'il-coronary-2', 'Yellow = plaque, dark red = thrombus, white = open lumen. Platelets adhere to the exposed lipid core and a thrombus forms within minutes: pain that is new, increasing or present at rest.')
    again(asthma, 'il-asthma-2', 'A wheeze needs airflow. A silent chest means that almost no air is moving.')
    again(alveoli, 'il-alveoli-2', 'Exudate blocks gas exchange while blood still flows past (shunt), so SpO₂ falls. Solid lung transmits sound: bronchial breath sounds and increased fremitus.')
    again(hemarthrosis, 'il-hemarthrosis-2', 'Paresthesia (tingling) and warmth precede edema. Typical pattern: one large joint (knee, elbow or ankle), sudden onset.')
    again(dyspnea, 'il-dyspnea-2', 'In the supine position, blood returns from the legs to the lungs. The client sits upright to breathe (orthopnea) and may wake with dyspnea (paroxysmal nocturnal dyspnea).')
    swap(dvt, 'il-dvt-2', 'Sudden dyspnea, pleuritic chest pain, tachycardia or syncope means that the thrombus may have reached the lung.',
         [('Unilateral findings', 'Edema, warmth, pain, erythema or cyanosis', 'red'), ('Distal pulses remain palpable', 'Venous, not arterial, occlusion', 'blue'), ('May be silent', 'Some clients have no leg findings', 'amber'), ('Risk of embolization', 'Vein, right heart, lung: pulmonary embolism', 'purple')], 'Affected leg: edema and erythema. Other leg: normal.')
    swap(newborn, 'il-newborn-jaundice-2', 'In darker skin, jaundice is seen best in the gums, sclerae, palms and soles.',
         [('Begins on the face', 'Seen when the skin is blanched with gentle pressure', 'amber'), ('Progresses to the chest, abdomen, legs', 'Palms and soles last: severe hyperbilirubinemia', 'amber'), ('In the first 24 hours', 'ALWAYS pathological: suggests hemolysis', 'red'), ('With hemolysis', 'Pallor, hepatosplenomegaly, rapid rise in bilirubin', 'purple')])
    swap(af, 'il-af-stroke-2', 'Loss of the atrial contraction = loss of the atrial kick (lower cardiac output) and stasis (thrombus).',
         [('1. Atrial fibrillation', 'Irregularly irregular pulse, no P waves', 'red'), ('2. Atrial stasis', 'A thrombus forms in the left atrial appendage', 'purple'), ('3. Embolization', 'Through the carotid artery to the brain', 'amber'), ('4. Arterial occlusion', 'TIA if transient, stroke if infarction occurs', 'red')])
