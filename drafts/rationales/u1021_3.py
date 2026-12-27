from posekit import *
A, N, T, V, W, X, Z = 'case_1780591712513', 'case_1786030000001', 'case_1790769567553', 'case_1790776800002', 'case_1790776800008', 'case_1790776800009', 'case_1790776800020'
def panels(g, y, h, L, draw, ty, w=None):
    n = len(L); W_ = (568 - 11 * (n - 1)) / n
    for i, (t, col, txt) in enumerate(L):
        x = 16 + i * (W_ + 11); g.rect(x, y, W_, h, '#fff', C[col][2]); g.t(x + W_ / 2, y + 23, t, 15.5, True, C[col][0], 'middle'); draw(i, x + W_ / 2, y); g.para(x + W_ / 2, y + ty, txt, W_ - 16, 14, False, INK, 'middle')
    g.y = y + h + 8
def asthma():
    g = Svg('Inside the airway'); y = g.y
    def d(i, cx, y0):
        cy = y0 + 106; import math as m
        mu, lin, lum = ((66, 54, 42), (66, 50, 30), (68, 44, 13))[i]; g.circle(cx, cy, mu, '#c9736d', '#7a2c28', 3); [g.line(f'M{cx+(mu-5)*m.cos(a/8*m.pi):.1f},{cy+(mu-5)*m.sin(a/8*m.pi):.1f} A{mu-5},{mu-5} 0 0 1 {cx+(mu-5)*m.cos((a+.7)/8*m.pi):.1f},{cy+(mu-5)*m.sin((a+.7)/8*m.pi):.1f}', '#7a2c28', 2) for a in range(16)]; g.circle(cx, cy, lin, '#f3b8ae' if i < 2 else '#ea7d78', '#a5453f', 2); g.circle(cx, cy, lum, '#eaf5fc', '#a5453f', 2)
        if i: g.o.append(P(f'M{cx-lum+2},{cy+4} C{cx-lum/3},{cy-6} {cx+lum/4},{cy+8} {cx+lum-2},{cy+2} C{cx+lum-4},{cy+lum} {cx-lum+4},{cy+lum} {cx-lum+2},{cy+4} Z', '#d9c95a', '#8a7a1c', 1.6))
    panels(g, y, 250, [('Normal', 'green', 'Relaxed muscle, thin lining, wide opening'), ('Asthma, mild attack', 'amber', 'Muscle tightens, lining swells, mucus: wheeze'), ('Severe attack', 'red', 'Almost closed. No wheeze = no air moving')], d, 184)
    return g.save('asthma-airway', 'A silent chest is worse than a wheeze: call for help at once.')
def alveoli():
    g = Svg('Air sacs: healthy, emphysema, pneumonia'); y = g.y
    def d(i, cx, y0):
        t = y0 + 40
        if i == 1: B = [(-32, 78, 34), (30, 74, 36), (-4, 122, 32)]
        else: B = [(-40, 62, 18), (-12, 52, 18), (18, 54, 18), (44, 70, 18), (-46, 92, 18), (46, 100, 18), (-26, 116, 18), (4, 124, 18), (30, 122, 16)]
        fl = '#eaf5fc' if i < 2 else '#e8cf77'; g.line(f'M{cx},{t-2} V{t+44}', '#8d3b3c', 17); 
        for a, b, r in B: g.circle(cx + a, t + b, r + 2.4, '#b5534e')
        g.circle(cx, t + 86, 30, fl if i != 1 else '#eaf5fc'); g.line(f'M{cx},{t-2} V{t+80}', '#fbeeea', 11)
        for a, b, r in B: g.circle(cx + a, t + b, r, fl, None if i == 1 else '#d99a92', 1.6)
        if i != 1: g.circle(cx, t + 86, 21, fl); g.line(f'M{cx},{t+40} V{t+80}', fl, 9)
        if i == 2:
            for a, b in ((-38, 66), (-10, 58), (20, 60), (42, 78), (-44, 98), (0, 90), (-16, 104), (16, 104), (44, 104), (-24, 118), (6, 126), (28, 122), (-20, 82), (22, 84)): g.circle(cx + a, t + b, 3.4, '#8f6bb0', '#5b3a7a', 1)
        if i == 1: g.line(f'M{cx-32},{t+78} H{cx+30}', '#eaf5fc', 30)
    panels(g, y, 262, [('Healthy', 'green', 'Many small sacs: a large surface for oxygen'), ('Emphysema (COPD)', 'amber', 'Walls destroyed: big floppy sacs trap air'), ('Pneumonia', 'purple', 'Sacs full of fluid and white cells: crackles')], d, 196)
    return g.save('alveoli', 'Trapped air pushes the ribs out: barrel chest. In pneumonia, turn, cough and deep breathe to open the sacs.')
def tension():
    g = Svg('Tension pneumothorax (left side)'); y = g.y
    def d(i, cx, y0):
        t = y0 + 42; sh = (0, 13)[i]
        g.o.append(P(f'M{cx-22},{t} C{cx-26},{t+26} {cx-92},{t+20} {cx-104},{t+58} V{t+206} C{cx-60},{t+184} {cx+60},{t+184} {cx+104},{t+206} V{t+58} C{cx+92},{t+20} {cx+26},{t+26} {cx+22},{t} Z', SKIN, O, 3)); g.o.append(P(f'M{cx-12},{t+42} C{cx-60},{t+40} {cx-88},{t+90} {cx-88},{t+176} C{cx-60},{t+164} {cx-30},{t+162} {cx-12},{t+170} Z', '#fbeeea', '#8d4652', 2)); g.o.append(P(f'M{cx+12},{t+42} C{cx+60},{t+40} {cx+88},{t+90} {cx+88},{t+176} C{cx+60},{t+164} {cx+30},{t+162} {cx+12},{t+170} Z', '#fbeeea' if i == 0 else '#cfe6f7', '#8d4652', 2))
        k = 1 if i == 0 else .8; g.o.append(P(f'M{cx-15-sh},{t+50} C{cx-54*k-(6 if i else 0)},{t+46} {cx-84},{t+94} {cx-84},{t+168} C{cx-60},{t+158} {cx-36},{t+156} {cx-16-sh*1.6},{t+162} Z', '#efaeb0', '#8d4652', 2))
        g.o.append(P(f'M{cx+15},{t+50} C{cx+56},{t+46} {cx+84},{t+94} {cx+84},{t+168} C{cx+60},{t+158} {cx+36},{t+156} {cx+16},{t+162} Z' if i == 0 else f'M{cx+4},{t+72} C{cx+24},{t+70} {cx+34},{t+90} {cx+28},{t+112} C{cx+20},{t+120} {cx+8},{t+116} {cx+2},{t+108} Z', '#efaeb0', '#8d4652', 2))
        g.line(f'M{cx},{t-6} C{cx},{t+20} {cx-sh*1.3},{t+30} {cx-sh*1.3},{t+58}', '#7d8ca0', 9); g.line(f'M{cx},{t-6} C{cx},{t+20} {cx-sh*1.3},{t+30} {cx-sh*1.3},{t+58}', '#dfe8f0', 5)
        hx = cx + 6 - sh * 1.9; g.o.append(P(f'M{hx},{t+160} C{hx-26},{t+142} {hx-28},{t+116} {hx-10},{t+110} C{hx-2},{t+108} {hx+4},{t+112} {hx+6},{t+118} C{hx+12},{t+110} {hx+26},{t+110} {hx+30},{t+122} C{hx+32},{t+138} {hx+16},{t+152} {hx},{t+160} Z', '#c8363c', '#6e1518', 2))
        if i: [g.arrow(a, b, a - 24, b + e, C['blue'][0], 3, 9) for a, b, e in ((cx + 76, t + 100, -4), (cx + 80, t + 140, 0))]; g.t(cx + 56, t + 88, 'AIR', 13.5, True, C['blue'][0], 'middle')
    panels(g, y, 298, [('Normal', 'green', 'Trachea in the middle, both lungs full'), ('Tension', 'red', 'Air gets in but not out: lung collapses, trachea and heart are pushed AWAY')], d, 254)
    return g.save('tension', 'The great veins are squeezed: low BP, bulging neck veins, then arrest. Treat before any X-ray.')
def drainage():
    g = Svg('The chest drainage system'); y = g.y; bx, by = 40, y + 46; g.line(f'M{bx+70},{y+4} C{bx+150},{y} {bx+240},{y+6} {bx+268},{by}', '#7d8ca0', 9); g.line(f'M{bx+70},{y+4} C{bx+150},{y} {bx+240},{y+6} {bx+268},{by}', '#e6eef5', 5); g.t(bx + 62, y + 9, 'from client', 14, True, INK, 'end')
    g.rect(bx, by, 330, 176, '#f5f8fb', O, 10, 3)
    for x, w, h, lv, c in ((8, 84, 'Suction', 92, '#8fc3ea'), (100, 92, 'Water seal', 128, '#8fc3ea'), (200, 122, 'Collection', 112, '#c8484c')): g.rect(bx + x, by + 30, w, 138, '#fff', '#7d8ca0', 4, 2); g.o.append(f'<rect x="{bx+x+2}" y="{by+lv}" width="{w-4}" height="{166-lv}" fill="{c}"/>'); g.t(bx + x + w / 2, by + 21, h, 14, True, INK, 'middle')
    g.line(f'M{bx+146},{by+32} V{by+146}', '#7d8ca0', 7); g.line(f'M{bx+146},{by+32} V{by+146}', '#e6f2fb', 4); g.arrow(bx + 172, by + 104, bx + 172, by + 74, C['blue'][0], 2.6, 8); g.arrow(bx + 172, by + 74, bx + 172, by + 112, C['blue'][0], 2.6, 8)
    for i in range(4): g.line(f'M{bx+206},{by+60+i*26} h14', '#7d8ca0', 1.8)
    for i, (h, t, col) in enumerate((('Moves with breathing', 'Tidaling: normal', 'green'), ('Bubbles nonstop', 'Air leak: look', 'amber'), ('Stops moving', 'Kink, clot, or lung is full', 'blue'))): s, l, b = C[col]; g.rect(386, y + i * 76, 198, 68, l, b); g.para(396, y + 6 + i * 76, h, 180, 15, True, s); g.para(396, y + 28 + i * 76, t, 182, 14, False, INK, lh=1.1)
    g.y = y + 236; return g.save('chest-drain', 'Below the chest, upright, no clamping, no stripping. Call: over 100 mL/h after the first hours, or bright red. Tube out: cover, tape 3 sides. Unit breaks: end in sterile water.')
[f() for f in (asthma, alveoli, tension, drainage)]
mnemonic('asthma-aim', 'First-hour drugs: AIM, with oxygen', [('A', 'Albuterol', 'relaxes the muscle in minutes: fast pulse and tremor are expected'), ('I', 'Ipratropium', 'opens the airway in a second way'), ('M', 'Methylprednisolone', 'calms the swelling: works in 4 to 6 hours, so give it early')], 'Avoid aspirin, ibuprofen and non-selective beta blockers (propranolol): they can start an attack.', 'blue')
table('peak-flow', 'Peak flow zones for home', ['Zone', 'Peak flow', 'What to do'], [['GREEN', '80 to 100% of personal best', 'Controller every day'], ['YELLOW', '50 to 79%', 'Reliever inhaler, follow the plan, call the clinic'], ['RED', 'Below 50%, or cannot finish a sentence', 'Reliever inhaler NOW, call 9-1-1']], 'Stand, blow hard and fast 3 times, write the BEST number, not the average.', [.7, 1.5, 1.8])
flow('inhaler', 'Using an inhaler with a spacer', [('Shake, breathe out', '', 'blue'), ('One puff, breathe in slowly 3 to 5 seconds', '', 'blue'), ('Hold for 10 seconds', '', 'green'), ('Wait 1 minute, second puff', '', 'blue'), ('Rinse the mouth after a steroid', 'Prevents thrush', 'amber')], 'Two inhalers? Open first (reliever), then calm (steroid).')
table('resp-infections', 'Pneumonia, influenza or UTI?', ['', 'Pneumonia', 'Influenza', 'Urinary infection'], [['Start', 'Over days', 'Sudden', 'Over days'], ['Main signs', 'Productive cough, crackles, low SpO₂', 'Muscle pain, headache, dry cough', 'Burning, frequency'], ['Older adult', 'Confusion, falls', 'Weakness', 'Confusion, new incontinence'], ['Test', 'Chest X-ray', 'Nose swab', 'Urine culture']], 'An older adult may have NO fever and no cough: new confusion can be the first sign.', [.8, 1.4, 1.3, 1.2], ['navy', 'purple', 'blue', 'amber'])
timeline('sepsis-hour', 'Sepsis: the first hour', [('1. Oxygen', 'Airway, breathing', 'and vital signs', 'red'), ('2. Lactate', 'Blood sample', 'over 2 mmol/L: repeat it', 'blue'), ('3. Cultures', 'BEFORE the antibiotic', 'but never delay the antibiotic for them', 'purple'), ('4. Antibiotic', 'Broad-spectrum IV', 'every hour of delay costs lives', 'red'), ('5. Fluid', '30 mL/kg as ordered', 'low BP or lactate 4 or more; listen to the lungs', 'blue')], 'Goal: mean arterial pressure at least 65 mm Hg, urine at least 0.5 mL/kg per hour, clearer mind.', 112)
table('tb-latent', 'Sleeping or active tuberculosis?', ['', 'Latent (sleeping)', 'Active'], [['Feels', 'Well', 'Cough over 3 weeks, night sweats, weight loss, blood in sputum'], ['Skin or blood test', 'Positive', 'Usually positive'], ['Chest X-ray', 'Normal', 'Abnormal'], ['Spreads?', 'No', 'YES, through the air'], ['Treatment', '3 to 9 months', 'At least 6 months, 4 drugs']], None, [1, 1.1, 1.9], ['navy', 'green', 'red'])
compare('tb-airborne', 'Airborne precautions: who wears what?', [('Nurse and visitors', 'Stop breathing it in', 'blue', ['N95 respirator, fit-tested', 'Seal check every time', 'On BEFORE the room, off AFTER leaving']), ('Client', 'Stop sending it out', 'purple', ['Surgical mask outside the room', 'Negative-pressure room, door closed', 'Cough into a tissue'])], 'Airborne diseases: My Chicken Hez TB (Measles, Chickenpox, Herpes zoster if widespread, TB). Report TB to public health.', 14.5)
table('ripe', 'TB drugs: RIPE', ['Drug', 'Watch for', 'Tell the client'], [['Rifampin', 'Liver', 'Orange urine, tears and sweat are harmless. Birth control pills fail.'], ['Isoniazid', 'Liver, numb feet', 'Take vitamin B6. No alcohol.'], ['Pyrazinamide', 'Liver, high uric acid', 'Drink fluids. Report joint pain.'], ['Ethambutol', 'Eyes', 'Report blurred vision or red-green colour loss.']], 'All but ethambutol can harm the liver: report yellow skin, dark urine, nausea.', [1, 1.1, 2.1])
flow('tb-resist', 'Why every dose matters', [('Feels better, skips doses', '', 'amber'), ('Weak bacteria die, strong ones live', '', 'purple'), ('Drug-resistant TB', 'Up to 18 months of treatment', 'red'), ('Directly observed therapy', 'Someone watches each dose, in person or by video', 'green')], 'Ask WHY doses were missed: side effects, cost, routine. Then solve it together.')
table('resp-fail', 'Two kinds of respiratory failure', ['', 'Type 1: oxygen', 'Type 2: ventilation'], [['Blood gas', 'PaO₂ below 60 mm Hg', 'PaCO₂ above 50 mm Hg, pH below 7.35'], ['Causes', 'Pneumonia, edema, ARDS', 'COPD, opioids, weak muscles, tiredness'], ['Early sign', 'Restless, fast breathing', 'Headache, sleepy, flushed'], ['Support', 'Oxygen, pressure support', 'Help the breathing: mask or ventilator']], 'This client has BOTH: SpO₂ 87% on 100% oxygen and PaCO₂ 70 mm Hg.', [.8, 1.4, 1.7], ['navy', 'blue', 'red'])
mnemonic('dope', 'Ventilator alarm and falling SpO₂: DOPE', [('D', 'Displaced tube', 'breath sounds on one side? check the depth mark'), ('O', 'Obstructed', 'secretions, biting, kink: suction'), ('P', 'Pneumothorax', 'no breath sounds, trachea shifted'), ('E', 'Equipment', 'disconnect and use the manual resuscitation bag')], 'Look at the CLIENT first, then the machine.', 'red')
mnemonic('vap', 'Preventing ventilator pneumonia', [('1', 'Head up 30 to 45°', 'unless not allowed'), ('2', 'Mouth care', 'teeth and gums, every 2 to 4 hours'), ('3', 'Suction when needed', 'not by the clock: rising pressure, noisy chest, low SpO₂'), ('4', 'Lighten the sedation daily', 'can the client breathe alone?'), ('5', 'Move early, prevent clots and ulcers', '')], None, 'teal')
table('lung-four', 'Breathless: four causes', ['', 'Asthma', 'COPD', 'Pneumonia', 'Embolism'], [['Start', 'Trigger, sudden', 'Slow, years', 'Days', 'Sudden'], ['Sound', 'Wheeze', 'Wheeze, distant', 'Crackles', 'Often clear'], ['Sputum', 'Clear, thick', 'Daily; green when infected', 'Rust, green', 'None or blood'], ['Clue', 'Allergy', 'Smoking, barrel chest', 'Fever, X-ray', 'One swollen leg']], None, [.7, 1, 1.2, 1, 1.1], ['navy', 'blue', 'amber', 'purple', 'red'], 14)
table('copd-o2', 'Oxygen in COPD: enough, not too much', ['SpO₂', 'What it means', 'What the nurse does'], [['Below 88%', 'Too low: harms heart and brain', 'Increase the oxygen as ordered. Never withhold it'], ['88 to 92%', 'Target', 'Keep the flow, check hourly when unstable'], ['Above 92%', 'CO₂ may rise', 'Lower the flow as ordered; sleepy or headache: blood gas']], 'A Venturi mask gives the most exact amount.', [.8, 1.4, 1.9], ['navy', 'blue', 'green'])
flow('copd-worse', 'When COPD treatment is not working', [('RR 34, pulse 117, SpO₂ 88%, wheeze gone', 'Less air is moving', 'red'), ('Stay, high-Fowler’s, call the provider now', '', 'red'), [('Blood gas', 'Is CO₂ rising?', 'blue'), ('Mask ventilation (BiPAP)', 'Rests the muscles', 'purple')], ('Sleepy, cannot protect the airway', 'Intubation', 'amber')], 'The wheeze disappearing is NOT an improvement when everything else is worse.')
mnemonic('purse', 'Three ways to clear and empty the lungs', [('1', 'Pursed lips', 'in through the nose for 2, out through pursed lips for 4'), ('2', 'Huff cough', 'sit, breathe in, huff “ha, ha” 2 or 3 times'), ('3', 'Flutter valve or Acapella', 'the vibration loosens mucus: every 2 hours in hospital')], 'Pursed lips keep the small airways open so the trapped air can leave.', 'teal')
table('chest-trauma', 'Chest injury: three causes of shock', ['', 'Tension pneumothorax', 'Cardiac tamponade', 'Hemothorax'], [['Neck veins', 'Bulging', 'Bulging', 'Flat'], ['Trachea', 'Pushed AWAY', 'Middle', 'Middle or away'], ['Breath sounds', 'None on that side', 'Normal', 'Reduced'], ['Tapping', 'Hollow (drum)', 'Normal', 'Dull'], ['Heart sounds', 'Normal', 'Muffled', 'Normal'], ['First help', 'Needle, then tube', 'Needle to the heart sac', 'Chest tube, blood']], 'Tamponade = Beck triad: low BP, bulging neck veins, muffled heart sounds.', [.9, 1.3, 1.2, 1], ['navy', 'red', 'purple', 'blue'])
flow('needle', 'Tension pneumothorax: act in this order', [('Call for help, oxygen, sit up if BP allows', '', 'red'), ('Needle decompression', 'A rush of air, then easier breathing', 'red'), ('Chest tube and drainage system', '', 'blue'), ('Chest X-ray', 'Checks the tube and the lung', 'green')], 'Never wait for the X-ray: this is found with the eyes, hands and stethoscope.')
Fig = lambda f, a, cp, h: (head(h), fig(f, a, cp)); alv = 'Three groups of air sacs: healthy, large floppy sacs in emphysema, sacs filled with fluid in pneumonia.'
add(A, 1, *Fig('asthma-airway', 'Three airways cut across: normal, narrowed with mucus, almost closed.', 'Where the wheeze comes from.', 'Look inside the airway'))
add(A, 4, *Fig('asthma-aim', 'AIM: albuterol, ipratropium, methylprednisolone.', 'Two open the airway, one calms the swelling.', 'Memory aid'))
add(A, 6, *Fig('peak-flow', 'Table of green, yellow and red peak flow zones.', 'The plan to take home.', 'Teaching aid'), fig('inhaler', 'Flow chart of inhaler steps with a spacer.', 'Ask the client to show you.'))
add(N, 1, *Fig('alveoli', alv, 'The third picture explains the crackles and the cough.', 'See the lung'))
add(N, 2, *Fig('resp-infections', 'Table comparing pneumonia, influenza and urinary tract infection.', 'What they share and what separates them.', 'Side by side'))
add(N, 3, *Fig('af-clot', 'Drawing of the heart in atrial fibrillation with a clot that can travel to the brain.', 'The other danger of this rhythm.', 'Think ahead'))
add(N, 5, *Fig('sepsis-hour', 'Timeline of the first hour of sepsis: oxygen, lactate, cultures, antibiotic, fluid.', 'Match each priority order to a step.', 'The first hour'))
add(T, 2, *Fig('tb-latent', 'Table comparing latent and active tuberculosis.', 'Only one of them spreads.', 'Side by side'))
add(T, 4, *Fig('tb-airborne', 'What the nurse and the client wear and do under airborne precautions.', 'Two masks, two jobs.', 'Who wears what?'))
add(T, 5, *Fig('ripe', 'Table of rifampin, isoniazid, pyrazinamide and ethambutol with side effects and teaching.', 'Teaching for each drug.', 'Memory aid'))
add(T, 6, *Fig('tb-resist', 'Flow chart: skipped doses lead to resistant TB; directly observed therapy prevents it.', 'Why the review matters even when the client feels better.', 'Follow the steps'))
add(V, 1, *Fig('resp-fail', 'Table comparing type 1 and type 2 respiratory failure.', 'Which kind does the client have?', 'Side by side'))
add(V, 4, *Fig('vap', 'Five steps to prevent ventilator pneumonia.', 'Care once the tube is in.', 'Checklist'))
add(V, 6, *Fig('dope', 'DOPE: displaced tube, obstructed, pneumothorax, equipment.', 'The pulse oximetry reading fell: go through the four letters.', 'Memory aid'))
add(W, 1, *Fig('alveoli', alv, 'The second picture explains the barrel chest.', 'See the lung'))
add(W, 2, *Fig('lung-four', 'Table comparing asthma, COPD, pneumonia and pulmonary embolism.', 'Four causes of breathlessness.', 'Side by side'))
add(W, 4, *Fig('copd-o2', 'Table of pulse oximetry ranges in COPD: below 88, 88 to 92, above 92 percent.', 'The target is a range.', 'How much oxygen?'))
add(W, 6, *Fig('copd-worse', 'Flow chart: worsening signs, stay and call, blood gas and mask ventilation, intubation.', 'What the nurse expects next.', 'Follow the steps'))
add(X, 2, *Fig('alveoli', alv, 'This client has the second AND the third picture.', 'See the lung'))
add(X, 4, *Fig('copd-o2', 'Table of pulse oximetry ranges in COPD: below 88, 88 to 92, above 92 percent.', 'Why a high target is wrong here.', 'How much oxygen?'), fig('purse', 'Three techniques: pursed lips, huff cough, flutter valve.', 'Practise with the client.'))
add(X, 6, *Fig('inhaler', 'Flow chart of inhaler steps with a spacer.', 'Ask the client to show you.', 'Teaching aid'))
add(Z, 1, *Fig('tension', 'Two chests: normal; and air trapped on the left, lung collapsed, trachea and heart pushed to the right.', 'Why breath sounds are absent.', 'See the chest'))
add(Z, 2, *Fig('chest-trauma', 'Table comparing tension pneumothorax, cardiac tamponade and hemothorax.', 'Neck veins, trachea and breath sounds separate them.', 'Side by side'))
add(Z, 4, *Fig('needle', 'Flow chart: call and oxygen, needle decompression, chest tube, X-ray.', 'The X-ray comes last.', 'Act in this order'))
add(Z, 5, *Fig('chest-drain', 'Drawing of a chest drainage system with suction, water seal and collection chambers.', 'What to look at every time you enter the room.', 'Read the system'))
done('1021_unit3')
