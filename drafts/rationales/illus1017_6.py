"""NURS 1017 Unit 6, SAMPLE (1 Jan 2027, for the author's review; nothing is published): painted illustrations with editable labels in place of the weaker
drawings, five checked clinical additions, and one "Exam strategy" line per screen. Tables, flow charts, memory aids and every word stay.
    ILLUS=<folder with the clean pictures> python3 illus1017_6.py [--apply]"""
import re, sys
from illuskit import *  # noqa: F401,F403
import bank
from sakit import strategy
FOOT = {}
def ra():
    g = Svg('Healthy joint and rheumatoid joint'); heading(g, 16, 278, 'Healthy joint', 'green'); heading(g, 306, 278, 'Rheumatoid arthritis', 'red'); g.y += 32
    h, f = picture(g, 'ra', 12, g.y, 576, (20, 120, 1536, 920)); num(g, f(368, 525), 1, 'green'); num(g, f(100, 470), 2, 'green')
    for n, q in ((3, (845, 395)), (4, (1130, 562)), (5, (1338, 410)), (6, (1215, 492))): num(g, f(*q), n, 'red')
    g.y += h + 8; keylist(g, [('Articular cartilage', 'smooth, covers the bone ends'), ('Synovial membrane', 'one thin layer'), ('Proliferating synovium', 'inflamed, thickened: feels boggy'), ('Pannus', 'grows across the cartilage'), ('Marginal erosion', 'osteoclasts resorb bone at the joint margin'), ('Cartilage loss', 'uniform joint-space narrowing')], col=['green', 'green', 'red', 'red', 'red', 'red'])
    return g.save('il-ra-joint', 'Inflammation starts in the synovium and destroys cartilage and bone from the margins inward.')
def hand():
    g = Svg('Hand in rheumatoid arthritis: synovitis of the MCP joints'); y = g.y; h, f = picture(g, 'hand', 150, y, 290, (14, 14, 616, 616))
    p = f(290, 275); name(g, 16, p[1] - 92, 'MCP joints', 134, col=C['red'][0], sub='erythematous, warm, boggy swelling'); lead(g, (156, p[1] - 68), f(212, 250), C['red'][0])
    p = f(238, 395); name(g, 16, p[1] - 6, 'PIP joints', 130, sub='also typical; the swelling here is mild'); lead(g, (92, p[1] + 4), p); p = f(345, 60); name(g, 446, p[1] - 8, 'Wrist', 138, sub='commonly involved, on both sides'); lead(g, (442, p[1] + 3), p)
    p = f(478, 440); name(g, 446, p[1] - 6, 'DIP joints', 138, sub='usually spared: bony DIP nodes (Heberden) suggest osteoarthritis'); lead(g, (442, p[1] + 4), p); g.y += h; return g.save('il-ra-hand', 'The same joints on the other hand are affected: symmetric synovitis of small joints.')
def fractures():
    g = Svg('Types of fracture'); h, f = picture(g, 'fractures', 12, g.y, 576); g.y += h + 4; yy = []
    for cx, t, s in ((155, 'Transverse', 'straight across the shaft'), (437, 'Oblique', 'at an angle'), (727, 'Spiral', 'around the shaft: twisting force'), (1010, 'Comminuted', 'more than two fragments'), (1300, 'Greenstick', 'incomplete: child’s bone'), (1595, 'Open', 'communicates with a skin wound')):
        x = min(max(f(cx, 0)[0], 60), 540); yy.append(name(g, x, g.y, t, 94, 'middle', 14, C['red'][0] if t == 'Comminuted' else None, s))
    g.y = max(yy) + 2; return g.save('il-fractures', 'This client: a closed, comminuted femur fracture. The bones above are examples of each pattern, not the client’s femur. Open fracture: cover with a sterile dressing. Do not attempt to reduce the bone.')
def osteo():
    g = Svg('Chronic osteomyelitis of a long bone'); y = g.y; h, f = picture(g, 'osteomyelitis', 20, y, 560, (0, 0, 1536, 1024))
    a, b = f(466, 331), f(486, 573); name(g, a[0] - 4, a[1] - 22, 'Infected marrow', 130, 'end', sub='purulent exudate under pressure'); name(g, b[0] - 4, b[1] - 12, 'Sequestrum', 150, 'end', sub='necrotic bone: no blood supply, antibiotics cannot reach it')
    a, b = f(1096, 449), f(1206, 678); name(g, a[0], a[1] - 14, 'Involucrum', 150, sub='new bone around the dead bone'); name(g, b[0], b[1] - 14, 'Sinus tract', 126, sub='drains exudate to the skin')
    g.y += h; return g.save('il-osteomyelitis', 'Rigid bone cannot expand: exudate raises the pressure, compresses the vessels and causes ischemic necrosis. In this client the infection spread from a plantar ulcer. Treatment therefore requires 4 to 6 weeks or more of antibiotics, often with surgical debridement of necrotic bone.')
def vertebra():
    g = Svg('Vertebral compression fracture and kyphosis'); y = g.y; h, f = picture(g, 'vertebra', 118, y, 284, (0, 0, 515, 627)); H, k = picture(g, 'woman', 440, y + 50, 120)
    a = f(200, 290); name(g, 16, a[1] - 20, 'Anterior wedging', 100, sub='the front of the vertebral body collapses'); lead(g, (104, a[1] - 8), a, C['red'][0])
    b = f(210, 428); name(g, 16, b[1] - 6, 'Vertebral body below', 92, sub='height preserved'); lead(g, (104, b[1] + 4), b)
    c = f(337, 90); g.t(f(130, 0)[0], y + 12, 'anterior', 13.5, False, SUB, 'end'); g.t(402, y + 12, 'posterior', 13.5, False, SUB, 'start')
    c = f(338, 165); name(g, 400, c[1] - 24, 'Spinal cord', 90, size=14); lead(g, (398, c[1] - 15), c)
    name(g, 510, y + H + 52, 'Thoracic kyphosis', 136, 'middle', sub='and loss of height'); g.y += max(h + 4, H + 50 + 50)
    return g.save('il-vertebra', 'Red flags for spinal cord or cauda equina compression: leg weakness, saddle anesthesia (perineal numbness) and urinary retention. Notify the provider immediately.')
def nmj():
    g = Svg('Neuromuscular junction in myasthenia gravis'); heading(g, 16, 280, 'Normal', 'green'); heading(g, 304, 280, 'Myasthenia gravis', 'red'); g.y += 32; y = g.y
    h, f = picture(g, 'nmj', 12, y, 576, (0, 60, 1536, 985))
    a = f(556, 420); name(g, a[0], a[1] - 10, 'Acetylcholine', 90, size=12.5); a = f(618, 497); name(g, a[0] - 4, a[1] - 7, 'ACh receptors', 90, size=12.5)
    a = f(1418, 470); name(g, a[0] - 8, a[1] - 19, 'Autoantibody', 120, 'middle', 13)
    for (x0, y0, x1, y1), t in (((110, 800, 640, 905), 'Many receptors: strong contraction'), ((1095, 690, 1510, 835), 'Few free receptors: weak, fading contraction')):
        p, q = f(x0, y0), f(x1, y1); g.rect(p[0], p[1], q[0] - p[0], q[1] - p[1], '#fff', '#d0d5dd', 6); n = len(wrap(t, 13.5, q[0] - p[0] - 14, True)); g.para((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - n * 8.6, t, q[0] - p[0] - 14, 13.5, True, INK, 'middle')
    for x, t in ((330, 'Motor nerve ending'), (1098, 'Motor nerve ending')): a = f(x, 92); g.t(a[0] + 30, a[1] + 16, t, 13.5, True, C['blue'][0])
    g.y += h + 2; return g.save('il-nmj', 'Autoantibodies block the receptors and speed their destruction. Pyridostigmine inhibits acetylcholinesterase, so more acetylcholine is available to the remaining receptors.')
def oa():
    g = Svg('Knee joint in osteoarthritis'); y = g.y; h, f = picture(g, 'oa', 168, y, 268)
    p = f(112, 345); name(g, 16, p[1] - 76, 'Articular cartilage', 138, sub='softens, fissures and wears away'); lead(g, (140, p[1] - 42), p)
    p = f(246, 350); name(g, 16, p[1] + 44, 'Narrowed joint space', 138, sub='uneven: most on the side that carries the most load'); lead(g, (122, p[1] + 52), p)
    p = f(345, 300); name(g, 446, p[1] - 78, 'Exposed bone', 140, sub='takes the load, becomes dense (subchondral sclerosis)'); lead(g, (442, p[1] - 62), p)
    p = f(414, 335); name(g, 446, p[1] + 20, 'Osteophyte', 140, sub='bone spur at the joint margin: limits motion'); lead(g, (442, p[1] + 30), p)
    g.y += h + 2; return g.save('il-oa', 'Cartilage is lost first. Bone remodeling and mild synovial inflammation follow, so the ESR and CRP stay normal.')
def cane():
    g = Svg('Cane use: COAL'); y = g.y; h, f = picture(g, 'cane', 18, y + 2, 176); p = f(118, 372); g.o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="17" fill="#d92d20" fill-opacity=".38" stroke="#a32020" stroke-width="1.6"/>')
    name(g, 106, y + h + 6, 'Painful right knee', 180, 'middle', 14.5, C['red'][0]); name(g, 106, y + h + 25, 'Cane in the LEFT hand', 180, 'middle', 14.5, C['green'][0]); yy = y
    for l, t, s in (('C', 'Cane', 'held in the hand opposite the affected leg'), ('O', 'Opposite', 'arm and leg advance together (normal gait)'), ('A', 'Affected leg', 'advances with the cane'), ('L', 'Last', 'the unaffected leg follows')):
        g.rect(210, yy, 374, 54, C['blue'][1], C['blue'][2]); g.rect(210, yy, 40, 54, C['navy'][0]); g.t(230, yy + 35, l, 22, True, '#fff', 'middle'); g.t(262, yy + 23, t, 15.5, True, C['blue'][0]); g.t(262, yy + 42, s, 14, False, SUB); yy += 60
    _box = g.rect(210, yy + 4, 374, 112, C['green'][1], C['green'][2]); yy = name(g, 222, yy + 12, 'Stairs', 350, col=C['green'][0]); yy = g.para(222, yy + 1, 'Up: the unaffected leg first, then the cane and the affected leg.', 352, 14); yy = g.para(222, yy + 1, 'Down: the cane and the affected leg first, then the unaffected leg.', 352, 14)
    g.para(222, yy + 20, 'Fit: handle at the wrist crease, elbow flexed 15 to 30 degrees.', 352, 14); g.y = max(y + h + 48, yy + 62); return g.save('il-cane', None)
def central():
    g = Svg('Central sensitization in fibromyalgia'); y = g.y; h, f = picture(g, 'sensitization', 12, y, 576, (0, 10, 1480, 910))
    for cx, t, s, w in ((226, 'Widespread pain', 'both sides, above and below the waist', 180), (730, 'Overactive pain pathways', 'more excitatory signals (substance P, glutamate)', 210)): name(g, f(cx, 0)[0], y + h + 2, t, w, 'middle', sub=s)
    a = f(1240, 395); g.rect(a[0] - 98, a[1], 192, 136, C['red'][1], C['red'][2]); yy = name(g, a[0] - 2, a[1] + 8, 'Amplified pain', 176, 'middle', col=C['red'][0]); yy = name(g, a[0] - 2, yy + 5, 'Allodynia', 176, 'middle', 14, INK, 'a hug or a waistband hurts'); name(g, a[0] - 2, yy + 5, 'Hyperalgesia', 176, 'middle', 14, INK, 'a painful stimulus hurts more than expected')
    g.y += h + 58; return g.save('il-sensitization', 'The pain is real. Blood tests and X-rays are normal because the abnormality lies in how the central nervous system processes pain. Poor sleep lowers the pain threshold further.')
def podagra():
    g = Svg('Podagra: acute gout of the right great toe'); y = g.y; h, f = picture(g, 'podagra', 52, y, 536, (70, 0, 1536, 1024))
    a = f(170, 183); name(g, 16, a[1] - 42, 'Inflamed synovium', 110); a = f(128, 498); name(g, 16, a[1] - 34, 'Urate crystals', 60); a = f(186, 700); name(g, 16, a[1] - 2, 'Neutrophils', 100, sub='phagocytose the crystals'); a = f(768, 122); name(g, a[0] - 4, a[1] - 42, 'First MTP joint', 170, 'middle', sub='(metatarsophalangeal)')
    g.y += h; return g.save('il-podagra', 'The joint is hot, erythematous, edematous and so tender that a bedsheet hurts. Neutrophils that engulf crystals release interleukin-1 and other mediators: pain peaks in 12 to 24 hours. Attacks often begin at night, when joint temperature is lower (urate is less soluble) and mild dehydration is present; microtrauma from weight bearing can also trigger one.')
def tophi():
    g = Svg('Tophaceous gout: why the target is below 360 µmol/L'); y = g.y; h, f = picture(g, 'tophus', 16, y, 250); p = f(190, 300); name(g, 282, y + 8, 'Tophus', 300, sub='chalky deposit of monosodium urate crystals in and around the joint'); lead(g, (278, y + 18), p)
    yy = y + 76
    for t, s, c in (('Above about 400 µmol/L', 'urate exceeds its solubility: crystals form and deposit', 'red'), ('Below 360 µmol/L (target)', 'crystals dissolve slowly, tophi shrink, attacks stop', 'green')): g.rect(282, yy, 302, 66, C[c][1], C[c][2]); name(g, 294, yy + 8, t, 284, col=C[c][0], sub=s); yy += 76
    g.y = max(y + h, yy); return g.save('il-tophus', 'Allopurinol lowers urate; it does not relieve an acute attack. It is taken every day, also during an attack.')
def spondylitis():
    BN, BO, CT = '#f3e7cb', '#8a7a5c', '#9fc7e6'; g = Svg('Progression of ankylosing spondylitis'); y = g.y; P = lambda d, f, c, w: g.line(d, c, w, None, f)
    for i, (t, s, col) in enumerate((('1. Enthesitis', 'Inflammation at ligament insertions', 'red'), ('2. Syndesmophytes', 'Bony bridges between vertebrae', 'amber'), ('3. Ankylosis', '“Bamboo spine”: rigid, fracture-prone', 'purple'))):
        cx = 74 + i * 122
        for k in range(5):
            yy = y + 6 + k * 42; g.rect(cx - 30, yy, 60, 32, BN, BO, 5, 2)
            if k == 4: continue
            g.rect(cx - 26, yy + 33, 52, 8, CT if i < 2 else BN, None, 2)
            for d in (-1, 1):
                if i == 0: g.circle(cx + d * 30, yy + 37, 6, '#d23c36')
                if i == 1: P(f'M{cx+d*30},{yy+26} C{cx+d*39},{yy+30} {cx+d*36},{yy+34} {cx+d*33},{yy+35} M{cx+d*30},{yy+48} C{cx+d*39},{yy+44} {cx+d*36},{yy+40} {cx+d*33},{yy+39}', 'none', BO, 4)
                if i == 2: P(f'M{cx+d*30},{yy+22} C{cx+d*41},{yy+30} {cx+d*41},{yy+44} {cx+d*30},{yy+52}', BN, BO, 3)
        g.t(cx, y + 234, t, 14.5, True, C[col][0], 'middle'); g.para(cx, y + 238, s, 114, 13.5, False, SUB, 'middle', 1.12)
    h, f = picture(g, 'kyphosis_as', 424, y - 24, 104); name(g, 484, y + h - 20, 'Fixed kyphosis', 196, 'middle', col=C['red'][0], sub='advanced disease: the spine fused while flexed')
    g.y = y + 290; return g.save('il-spondylitis', 'Ankylosis is not inevitable: with treatment, daily extension exercise and an upright posture most clients keep their function. New pain after minor trauma may be a vertebral fracture.')
def drain():
    g = Svg('Closed-suction (Jackson-Pratt) drain'); y = g.y; name(g, 16, y + 2, 'Expanded bulb: no suction', 250, col=C['red'][0], sub='drainage stays in the wound'); h, f = picture(g, 'bulb', 16, y + 42, 262); q = f(222, 300); lead(g, (60, y + 46), q, C['red'][0]); name(g, 222, y + 158, 'Plug', 60); lead(g, (228, y + 156), f(256, 138))
    yy = y + 4
    for i, (t, s) in enumerate((('Open the plug', 'empty the bulb into a graduated container'), ('Compress the bulb fully', 'this pushes the air out'), ('Close the plug while compressed', 'the recoil of the bulb creates negative pressure'), ('Record volume and character', 'report bright red drainage or a sudden stop'))): g.rect(294, yy, 290, 72, C['green'][1] if i in (1, 2) else C['blue'][1], C['green'][2] if i in (1, 2) else C['blue'][2]); num(g, (313, yy + 36), i + 1); name(g, 334, yy + (19 if i == 1 else 10), t, 244, size=14.5, sub=s); yy += 79
    g.y = max(y + 42 + h, yy - 7); return g.save('il-drain', 'An empty bulb with a saturated dressing does not mean that bleeding has stopped: the blood is not reaching the drain.')

# ---------------------------------------------------------------------------------------------------------------- what changes on each screen
A = {n: f'case_178240000000{n}' for n in range(1, 10)}; A[18], A[7.5] = 'case_1790776800018', 'case_1790776800007'
NEWPIC = [  # case, screen, old file (None = a new figure at the end), new file, alt, caption, heading of a new figure
 (1, 2, None, 'il-ra-hand', 'Painted hand with red, swollen knuckles; labels for the wrist, MCP, PIP and DIP joints.', 'MCP synovitis is the pattern to look for; compare with the bony DIP nodes of osteoarthritis.', 'Rheumatoid hand'),
 (1, 3, 'ra-joint', 'il-ra-joint', 'A healthy joint beside a joint in rheumatoid arthritis with proliferating synovium, pannus, marginal erosions and cartilage loss.', None, None),
 (2, 2, 'fracture-types', 'il-fractures', 'Six painted bones: transverse, oblique, spiral, comminuted, greenstick and open fractures.', None, None),
 (3, 3, 'u6-osteomyelitis', 'il-osteomyelitis', 'Long bone cut open: infected marrow, sequestrum, involucrum and a sinus tract to the skin.', None, None),
 (4, 3, 'u6-spine', 'il-vertebra', 'Spine from the side with an anterior wedge compression fracture, beside an older adult with thoracic kyphosis.', None, None),
 (5, 2, 'u6-nmj', 'il-nmj', 'Normal neuromuscular junction beside one in myasthenia gravis, where autoantibodies block the acetylcholine receptors.', None, None),
 (6, 2, 'u6-joints', 'il-oa', 'Knee joint in osteoarthritis: cartilage loss, exposed bone, narrowed joint space and an osteophyte.', 'Osteoarthritis of the knee: cartilage loss, bone remodeling and an osteophyte.', None),
 (6, 4, 'cane', 'il-cane', 'Older adult with a painful right knee walking with a cane in the left hand; COAL: cane, opposite, affected, last; order of the legs on stairs.', None, None),
 (7, 2, 'u6-volume', 'il-sensitization', 'Body with widespread painful areas, overactive pain pathways in the spinal cord and brain, and an amplified pain signal.', 'Explaining this to the client: the nervous system turns up the volume of ordinary signals.', None),
 (8, 1, 'u6-gout', 'il-podagra', 'Right foot with an inflamed first metatarsophalangeal joint; enlarged view with urate crystals, neutrophils and inflamed synovium.', None, None),
 (8, 6, None, 'il-tophus', 'Joint with chalky urate deposits (tophi) and the two urate levels: above 400 crystals form, below 360 they dissolve.', 'Treat to target: the shrinking tophus shows that crystals are dissolving.', 'Urate target'),
 (9, 3, 'u6-bamboo', 'il-spondylitis', 'Three spines: enthesitis, syndesmophytes, ankylosis; and an adult with a fixed thoracic kyphosis.', None, None),
 (18, 4, None, 'il-drain', 'Expanded closed-suction bulb drain and the four steps that restore suction.', 'Restoring suction in a closed-suction drain.', None)]
ADD = {  # checked additions (sources in the review note)
 (2, 3): '<b>Clinical point:</b> the triad may be incomplete. Petechiae appear in only about 20% to 50% of clients, so new hypoxemia and confusion 24 to 72 hours after a long-bone fracture are enough to act on.',
 (4, 2): '<b>Clinical point:</b> the T-score categories apply to postmenopausal women and to men aged 50 and older. For premenopausal women and younger men, the Z-score (comparison with the same age) is used.',
 (4, 5): '<b>Clinical point:</b> the client stays upright for at least 30 minutes <b>and until after the first food of the day</b>, so returning to bed before breakfast is not safe.',
 (5, 4): '<b>Clinical point:</b> do not wait for the SpO₂ to fall or for one exact number. A falling trend in vital capacity, a weak cough, pooled saliva or a voice that fades is enough to call for help.',
 (6, 3): '<b>Clinical point:</b> repeated high doses can injure the liver without early manifestations. The provider checks the acetaminophen level, ALT, AST and INR, and the poison centre can advise on acetylcysteine.',
 (9, 3): '<b>Clinical point:</b> fusion is not inevitable. The severity varies, and with treatment most clients have little or no disability.'}
TIP = {
 (1, 1): 'For “consistent with”, check each finding against one pattern: RA is <b>symmetric, small joints, stiff for more than 1 hour, systemic</b>. One large joint that hurts after use belongs to osteoarthritis, even in the same client.',
 (1, 2): 'In a matrix with more than one answer per row, take one column at a time. Ask of each finding: autoimmune synovium (RA), worn cartilage (OA) or infected bone (osteomyelitis)? A raised ESR or CRP only says “inflammation”, so it can fit more than one column.',
 (1, 3): 'When a client has two diseases, sort the data by joint before filling the blanks: hands and wrists with anti-CCP and erosions, knee with osteophytes. A risk factor such as smoking is not evidence of the disease.',
 (1, 4): 'For methotrexate, look first for the word <b>weekly</b>. Then reject any option that stops a steroid suddenly, gives a live vaccine, or rests a joint in flexion.',
 (1, 5): 'Name the problem before rating the actions: neutrophils 0.4 × 10⁹/L with fever is febrile neutropenia. Anything that breaks the mucosa or brings in infection is contraindicated; a test that changes nothing today is nonessential.',
 (1, 6): 'In an evaluation question, compare each finding with the first visit <b>and</b> with its own target. A value can be new and abnormal (T-score −2.5) although the disease itself is controlled.',
 (2, 1): 'Highlight findings that threaten life or limb now: circulation (pulse, blood pressure, skin), then nerve and joint position. Normal neurovascular findings reassure you; leave them unmarked, because wrong selections can cost points.',
 (2, 2): 'Decide by contact: bone broken = fracture; joint surfaces <b>completely</b> apart = dislocation; <b>partly</b> in contact = <b>sub</b>luxation (sub = under, less than complete).',
 (2, 3): 'Use the time and the place: long-bone fracture + 24 to 72 hours + lungs, brain, skin = fat embolism. For the priority blank, choose oxygenation before pain or infection.',
 (2, 4): 'The client is deteriorating, so keep the options that support airway and breathing, call for help, or limit movement of the limb. Reject any option that lowers the head, delays, or sends the client walking or drinking.',
 (2, 5): 'Anchor the two ends first: bleeding comes first (<b>hematoma</b>) and reshaping comes last (<b>remodeling</b>). Between them the tissue becomes harder at each step: granulation, callus, bone.',
 (2, 6): 'Ask what should be true at 6 months: a femur should show bridging bone and bear weight without pain. Anything that slows union (smoking, low vitamin D, NSAIDs) needs follow-up even if the client feels well.',
 (3, 1): 'With peripheral neuropathy, <b>no pain is not good news</b>. Select what shows infection (purulence, spreading erythema, fever, visible bone) and what feeds it (hyperglycemia, walking barefoot).',
 (3, 2): 'Put each finding in time order: what was there <b>before</b> the infection is a risk factor, what you see <b>at the foot</b> or on its images is local, what shows <b>in the blood or the temperature</b> is systemic.',
 (3, 3): 'Two Latin words decide the blank: <b>sequestrum</b> = separated, dead bone; <b>involucrum</b> = new bone that envelops it. For the priority blank, the infection that reaches the blood (sepsis) outranks the local problem.',
 (3, 4): 'For an insensate foot, reject anything wet, hot or weight-bearing. “Until the fever is gone” is a wrong ending for any antibiotic course, and above all for bone.',
 (3, 5): 'Test each statement against two rules: keep the line <b>clean, dry and free of pressure</b>, and keep the foot <b>free of weight</b>. One word, such as “soak” or “skip”, can make a reasonable sentence wrong.',
 (3, 6): 'Judge trends, not single values: CRP falls before ESR, so an ESR that is still raised but falling counts as effective. One swollen arm on the PICC side is a <b>new</b> problem, not part of the recovery.',
 (4, 1): 'Run through ACCESS and highlight only what the client <b>has</b>. Habits that protect bone, such as daily walking, and amounts below the risk level, such as one glass of wine on weekends, are the distractors.',
 (4, 2): 'The T-score is negative, so read it like a thermometer below zero: −3.1 is <b>lower</b> than −2.5, which means osteoporosis. A normal serum calcium never excludes it.',
 (4, 3): 'Sort by location: pain and shape of the <b>spine</b> are expected; anything new in the <b>legs, saddle area or bladder</b> is the spinal cord or cauda equina and cannot wait.',
 (4, 4): 'Picture the spine in each option. If it bends forward or twists, reject it; if it stays straight (log roll, firm chair, bent knees), keep it. “Strict bed rest” is almost always wrong in osteoporosis.',
 (4, 5): 'Check three words in each alendronate statement: <b>empty, plain, upright</b> (empty stomach, plain water, upright for 30 minutes and until after food). If one is missing, the instruction is not appropriate.',
 (4, 6): 'Link findings that belong together: coffee with the tablet + new pyrosis + odynophagia = esophageal irritation, so teaching has not worked <b>and</b> the provider must know. Partial progress still needs support.',
 (5, 1): 'Look for the word <b>fatigable</b>: weaker with use, better with rest, worse in the evening. Normal sensation fits MG; numbness would point to a nerve.',
 (5, 2): 'Follow the signal from left to right: nerve ending, acetylcholine, <b>receptor</b>, muscle. MG breaks the receptor step. Cold slows the enzyme and helps; heat does the opposite.',
 (5, 3): 'Look for <b>missed doses or infection</b> (myasthenic) versus <b>too much drug with secretions, diarrhea and small pupils</b> (cholinergic). Then choose the measure that changes first: vital capacity, not SpO₂.',
 (5, 4): 'Breathing and swallowing muscles are failing, so keep options that protect the airway, measure vital capacity or bring help. Reject anything by mouth, lying flat, exertion, or reassurance from a normal SpO₂.',
 (5, 5): 'Ask of each instruction: does it put effort and meals at the time of <b>peak strength</b>? Doses on time, main meals early in the day and a cool environment are right; heat, skipped doses and a large evening meal are wrong.',
 (5, 6): 'A mild, predictable symptom at the end of the day is expected in a chronic disease. Choking is not: any change in <b>swallowing or voice</b> means the plan is not effective and is reported.',
 (6, 1): 'Highlight both kinds of answers the question asks for: findings <b>of</b> osteoarthritis (pain with use, brief stiffness, crepitus, bony DIP nodes) and risks <b>for</b> it (weight, years of kneeling). “No swelling” statements are there to exclude RA.',
 (6, 2): 'Match the X-ray to the tissue: <b>space</b> = cartilage, <b>spurs and dense bone</b> = bone remodeling, <b>fluid</b> = synovium.',
 (6, 3): 'Add up every source before you choose: 500 mg × 2 × 6 = 6 g, plus the cold and flu tablet. Above 4 g a day, the liver is the priority even if the client feels well.',
 (6, 4): 'For canes, draw it: painful <b>right</b> knee, cane in the <b>left</b> hand, both move together. “Same side” is the usual wrong option. On stairs: up with the good, down with the bad.',
 (6, 5): 'After knee replacement, the knee rests <b>straight</b> and the client moves <b>early</b>. An option that bends the knee at rest or keeps the client in bed is contraindicated; an X-ray of another joint is nonessential.',
 (6, 6): 'Compare the two sides. A calf that is warm, tender and <b>larger than the other</b> is a possible DVT: not effective and urgent, however good the knee looks.',
 (7, 1): 'Look for pain that is <b>widespread, lasts 3 months or more</b>, and comes with poor sleep, fatigue and poor concentration. Normal strength, normal joints and no fever fit fibromyalgia; they are not reasons to doubt it.',
 (7, 2): 'When every test is normal, the answer lies in <b>processing</b>, not in tissue damage. <b>Allo</b>dynia = pain from something <b>other</b> than a painful stimulus; <b>hyper</b>algesia = <b>more</b> pain than expected.',
 (7, 3): 'An indirect statement such as “better off without me” always outranks pain, sleep and work. For the other blank, look for the habit that the client can change: the long afternoon nap.',
 (7, 4): 'In suicide-risk items, the correct actions are <b>ask directly, stay, tell the team</b>. Promising secrecy and minimizing (“everyone feels this way”) are the classic wrong answers.',
 (7, 5): 'Keep the options that are <b>regular and gradual</b> (same bedtime, low-intensity start, pacing). Reject extremes: complete rest, doing everything on a good day, or ignoring the pain.',
 (7, 6): 'The goal is function, not zero pain, so “less pain and back at work” is effective. Look for the old habits that remain: boom-and-bust, late caffeine, isolation.',
 (8, 1): 'Think <b>sudden, one joint, great toe, at night</b>, plus a trigger (beer, seafood) or a tophus. A normal finding, such as SpO₂ 97%, is true but not evidence of gout.',
 (8, 2): 'Ask whether the finding shows only <b>inflammation</b> (fits both: hot joint, fever, raised CRP) or names the <b>cause</b> (crystals = gout; bacteria = septic arthritis). Only the joint fluid names the cause.',
 (8, 3): 'Most clients with gout <b>underexcrete</b> urate, so look for what slows the kidneys: a thiazide and chronic kidney disease. Once infection is unlikely, severe pain (9/10) is the priority.',
 (8, 4): 'In an acute attack, keep <b>cold, rest, elevation, no pressure</b>. Heat, massage and tight bandages are wrong, and so is aspirin, because salicylate raises uric acid.',
 (8, 5): 'Separate <b>prevention</b> (allopurinol, every day, also during an attack) from <b>relief</b> (anti-inflammatory medication). A rash is the one reason to stop allopurinol at once and call.',
 (8, 6): 'Check uric acid against the target (below 360 µmol/L), then look for anything that can undo it, such as binge drinking. A rash on allopurinol is never a minor finding.',
 (9, 1): 'Ask one question of each finding: does movement make it <b>better</b>? Inflammatory pain improves with exercise and worsens with rest; mechanical pain does the opposite. Young age, night waking and an extra sign such as uveitis add weight.',
 (9, 2): 'Match each disease to its marker and site: <b>AS</b> = HLA-B27, spine and entheses; <b>RA</b> = anti-CCP, small joints; <b>SLE</b> = anti-dsDNA, skin and kidneys. Negative RF and ANA point toward AS.',
 (9, 3): 'Take the words apart: <b>enthes</b>-itis = inflammation where tendon meets bone; <b>ankyl</b>-osis = stiffening by new bone. Then follow the structure to its effect: fused rib joints = less chest expansion.',
 (9, 4): 'Choose whatever keeps the spine <b>straight and moving</b>: extension, swimming, flat sleeping, deep breathing. Curled positions, soft chairs and resting through a flare are wrong, however comfortable they sound.',
 (9, 5): 'Pain + photophobia + blurred vision = uveitis until an eye specialist excludes it. Actions that get the eye seen <b>today</b> are indicated; waiting is contraindicated; routine AS measurements are nonessential now.',
 (9, 6): 'Look for habits that fix the spine in flexion (thick pillows) or speed fusion (smoking): these are not effective even when stiffness and CRP have improved. “No decline” in chest expansion counts as success.',
 (18, 1): 'The question asks for exactly 4, so rank before you choose: bleeding, lost suction and the movement that may have caused it come first. Expected findings after surgery (pain 4/10, slightly low hemoglobin) stay out.',
 (18, 2): 'Name the problem (blood loss), then ask which values are <b>made of red blood cells</b>: hemoglobin and hematocrit fall. HbA1c, INR and WBC answer other questions.',
 (18, 3): 'A saturated dressing calls for assessment at the source: the incision. Choose the option that deals with the new, abnormal finding, not with one that is stable or already managed.',
 (18, 4): 'Check that each intervention matches a finding <b>in this chart</b>: an opioid order for pain of 7 to 10 does not fit pain of 4/10, and a catheter does not fit a client who feels the urge to void.',
 (18, 5): 'Use <b>no BLT</b> (bending, lifting, twisting) as the filter, then remember that walking is encouraged. Reject options that remove the adhesive strips or limit activity in general.',
 (18, 6): 'Listen for the small word that changes the meaning: “only if”, “soak”, “to sleep”. If the statement would bend, load or soak the spine and its incision, there is no understanding.',
 (7.5, 1): 'Select what shows that <b>perfusion or nerve function is failing</b>: severe pain, pallor, coolness, paresthesia, weakness. A pulse that cannot be felt because the cast covers it is not a finding.',
 (7.5, 2): 'Think of the time scale: clots, fat and pressure act within <b>hours to days</b> (acute); bone infection, bone death and failed union take <b>weeks to months</b> (chronic).',
 (7.5, 3): 'In a “because of” sentence, both halves must fit each other. Choose the cause that <b>groups</b> the findings (neurovascular assessment), not one finding alone, such as pain.',
 (7.5, 4): 'Anticipate orders that <b>release pressure or prepare for surgery</b>: cast saw, pressure measurement, NPO, surgical consult. Add what the client needs now: strong analgesia and fluid for the hypotension. Aspirin, walking and the Trendelenburg position would delay or complicate the operation.',
 (7.5, 5): 'Delegate what is <b>routine, stable and measured</b> (height, weight, intake and output). Keep what needs <b>assessment or judgment</b>. Vital signs are usually delegated, but not for an unstable client.',
 (7.5, 6): 'Compare each finding only with the same finding at the onset. Do not let one improvement guide the rest: less pain with a <b>cold, pulseless</b> limb is a decline.'}
SOURCES = ('Checked against: ankylosing spondylitis course and acetaminophen poisoning, Merck Manual Professional; alendronate, Canadian product monographs (Health Canada); T-score and Z-score, International Society for '
           'Clinical Densitometry, 2023; petechiae in fat embolism syndrome, published reviews (the reported share varies, most often 20% to 50%).')
MARK = '<p class="rationale-strategy">'
def build(apply=False, when='2027-01-01T22:00:00.000Z'):
    cases, single = bank.load(); by = {c['id']: c for c in cases}; patch = []; rows = []; text = lambda h: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h))
    for k, i in A.items():
        it = by[i]; o = it.get('authorReview'); assert len(it['screens']) == 6, i
        for n in range(1, 7):
            q = it['screens'][n - 1]['question']; b = a = q['explanation']; assert MARK not in b, (i, n); tail = ''
            for c, s, old, new, alt, cap, hd in NEWPIC:
                if (c, s) != (k, n): continue
                if old:
                    m = re.findall(r'<figure(?:(?!</figure>).)*?files/rationale/' + re.escape(old) + r'\.svg.*?</figure>', a, re.S); assert len(m) == 1, (k, n, old)
                    a = a.replace(m[0], fig(new, alt, cap or re.search(r'<figcaption[^>]*>(.*?)</figcaption>', m[0], re.S)[1]))
                else: tail += (head(hd) if hd else '') + fig(new, alt, cap)
            a += tail + (p(ADD[k, n]) if (k, n) in ADD else '') + strategy(TIP[k, n])
            patch.append({'row': 'cases', 'id': i, 'path': ['screens', n - 1, 'question', 'explanation'], 'before': b, 'after': a}); rows.append((i, it['title'], n, b, a)); q['explanation'] = a
            kept = re.sub(r'<figure.*?</figure>', '', b, flags=re.S); assert re.sub(r'<figure.*?</figure>', '', a, flags=re.S).startswith(kept.rstrip()[:-1]) or text(kept).strip() in text(a), (k, n)
        note = 'Rationales: painted illustrations with editable labels replace the weaker drawings, and every screen has an “Exam strategy” line. New sentences start with “Clinical point”. Every word of the rationales was kept; the questions and answer keys were not changed. ' + SOURCES
        rev = {'note': note + ('\n\n' + o['note'] if o and o.get('note') else ''), 'flaggedAt': when}; patch.append({'row': 'cases', 'id': i, 'path': ['authorReview'], 'before': o, 'after': rev}); it['authorReview'] = rev
    assert len(TIP) == len(rows) == 66
    if apply: bank.save(cases, single)
    return patch, rows
if __name__ == '__main__':
    for f in (ra, hand, spondylitis, fractures, osteo, vertebra, nmj, oa, cane, central, podagra, tophi, drain): f()
    patch, rows = build('--apply' in sys.argv); json.dump(patch, open(os.path.join(os.environ.get('OUTDIR', '.'), 'illus_1017_unit6_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(rows), 'screens,', len(patch), 'changes')
