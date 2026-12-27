from bodykit import *
A, B, D = 'case_1782360000001', 'case_1782360000002', 'case_1782360000003'
CE, ED, NU, ND = '#f8d6c3', '#a4644a', '#7a5aa8', '#4d3576'
def cell(g, x, y, w, h, f=CE, n=6, nx=0, ny=0, r=7, nf=NU, sw=1.8): g.rect(x, y, w, h, f, ED, r, sw); g.o.append(f'<ellipse cx="{x+w/2+nx}" cy="{y+h/2+ny}" rx="{n}" ry="{n*.9:.1f}" fill="{nf}"/>')
def adapt():
    g = Svg('How cells adapt to stress'); top = g.y
    def panel(i, name, what, eg, draw, col):
        w = 278; x = 16 + (i % 2) * (w + 12); y = top + (i // 2) * 214; s, l, b = C[col]; g.rect(x, y, w, 204, '#fff', b); g.rect(x, y, w, 30, s); g.rect(x, y + 18, w, 12, s, None, 0); g.t(x + w / 2, y + 21, name, 16, True, '#fff', 'middle')
        draw(x + 14, y + 42, w - 28); yy = g.para(x + w / 2, y + 128, what, w - 16, 14.5, True, INK, 'middle'); g.para(x + w / 2, yy + 1, eg, w - 16, 13.5, False, SUB, 'middle')
    base = lambda x, y, w: g.line(f'M{x-4},{y+78} H{x+w+4}', '#8a7a5c', 4)
    def normal(x, y, w): base(x, y, w); [cell(g, x + 8 + i * 48, y + 32, 42, 44) for i in range(5)]
    def atro(x, y, w): base(x, y, w); [cell(g, x + 45 + i * 33, y + 50, 28, 26, n=4.5) for i in range(5)]
    def hyper(x, y, w): base(x, y, w); [cell(g, x + 2 + i * 82, y + 4, 76, 72, n=11) for i in range(3)]
    def plas(x, y, w): base(x, y, w); [cell(g, x + 8 + i * 34, y + 10 + j * 34, 30, 31, n=5) for i in range(7) for j in range(2)]
    def meta(x, y, w):
        base(x, y, w)
        for i in range(5):
            cell(g, x + 2 + i * 21, y + 22, 20, 54, '#cfe6f5', 5, 0, 14, 5)
            for c in range(4): g.line(f'M{x+6+i*21+c*4},{y+22} v-9', '#5b7f99', 1.5)
        g.arrow(x + 112, y + 50, x + 136, y + 50)
        for j in range(3): [cell(g, x + 142 + i * 28 + (j % 2) * -4 + 2, y + 24 + j * 18, 27, 16, n=4) for i in range(4)]
    def dys(x, y, w):
        base(x, y, w); Z = [(0, 34, 40, 42, 14, 8), (38, 46, 30, 30, 9, 0), (66, 20, 46, 56, 18, -6), (110, 40, 34, 36, 12, 4), (142, 28, 28, 48, 9, 0), (168, 38, 46, 38, 16, 6), (212, 22, 34, 54, 12, -8), (22, 4, 42, 34, 14, 0), (110, 4, 36, 36, 13, 4), (166, 2, 44, 36, 15, 0)]
        [cell(g, x + a, y + b, c, h, '#f6c3b4', n, 0, o, 11, ND) for a, b, c, h, n, o in Z]
    panel(0, 'Normal', 'Regular size, shape and layers', '', normal, 'grey'); panel(1, 'Atrophy', 'Cells get smaller', 'Calf muscle after 10 weeks in a cast', atro, 'blue')
    panel(2, 'Hypertrophy', 'Cells get bigger', 'Left ventricle working against hypertension', hyper, 'teal'); panel(3, 'Hyperplasia', 'More cells', 'Uterus in pregnancy, enlarged prostate', plas, 'green')
    panel(4, 'Metaplasia', 'One mature type replaces another', 'Smoker’s airway: ciliated to squamous', meta, 'amber'); panel(5, 'Dysplasia', 'Disordered size, shape and layers', 'Precancerous change, not a true adaptation', dys, 'red')
    g.y = top + 3 * 214 - 10; return g.save('u2-cell-adaptation', 'Memory aid: A-trophy = away (smaller). Hyper-TROPHY = a bigger prize (size). Hyper-PLASIA = plenty (number). META = change of type.')
def pump():
    g = Svg('Why an injured cell swells'); top = g.y
    for i in (0, 1):
        x = 16 + i * 290; w = 278; bad = i; s = C['red' if bad else 'green'][0]; g.t(x + w / 2, top + 14, 'No ATP: the pump stops' if bad else 'Healthy cell: ATP runs the pump', 15.5, True, s, 'middle'); y = top + 44
        r = (112, 92) if bad else (92, 74); cx, cy = x + w / 2, y + 100; g.o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r[0]}" ry="{r[1]}" fill="{"#dcecf8" if bad else CE}" stroke="{ED}" stroke-width="5"/><ellipse cx="{cx+18}" cy="{cy+22}" rx="26" ry="22" fill="{NU}" opacity=".85"/>'); g.t(cx + 18, cy + 27, 'nucleus', 12, False, '#fff', 'middle')
        px, py = cx - r[0], cy - 6; g.rect(px - 15, py - 22, 30, 44, '#98a2b3' if bad else '#2f7d8c', O, 8, 2); g.t(px, py + 5, 'off' if bad else 'on', 13, True, '#fff', 'middle')
        if bad:
            for a, b in ((-40, -46), (-8, -58), (28, -44), (-62, 14), (-34, 44), (66, -16), (-14, -12)): g.t(cx + a, cy + b, 'Na⁺', 14.5, True, C['blue'][0], 'middle')
            for a in (-30, 6, 42): g.arrow(cx + a, cy - r[1] - 26, cx + a, cy - r[1] + 14, '#3b8fd0', 3.4, 11)
            g.t(cx + 56, cy - r[1] - 6, 'water', 14, True, '#1d5f9e')
        else:
            g.t(cx - 30, cy - 34, 'K⁺', 14.5, True, C['purple'][0], 'middle'); g.t(cx + 20, cy - 38, 'K⁺', 14.5, True, C['purple'][0], 'middle'); g.t(cx + 62, cy - 14, 'K⁺', 14.5, True, C['purple'][0], 'middle'); g.t(cx - 38, cy + 30, 'ATP', 15, True, C['amber'][0], 'middle')
            for q in ((cx - 70, cy - 78), (cx + 74, cy - 72), (cx + 90, cy + 74), (cx - 84, cy + 78)): g.t(*q, 'Na⁺', 14.5, True, C['blue'][0], 'middle')
        g.para(cx, y + 206, 'Sodium stays in, water follows: swelling' if bad else 'Moves 3 sodium out, 2 potassium in', w - 10, 14.5, False, INK, 'middle')
    g.y = top + 284; return g.save('u2-pump', 'Still reversible: the membrane and the nucleus are intact. Restore ATP and the pump clears the water.')
def death():
    g = Svg('Two ways a cell can die'); top = g.y; xs = [112, 300, 488]
    for row, (nm, sub, col) in enumerate((('NECROSIS', 'accidental, messy', 'red'), ('APOPTOSIS', 'programmed, tidy', 'blue'))):
        y = top + row * 204; s, l, b = C[col]; g.rect(16, y, W - 32, 194, l, b); g.t(30, y + 23, nm, 16, True, s); g.t(136, y + 23, sub, 14.5, False, s); cy = y + 92
        blob = lambda cx, r, f=CE, sw=3.5, dash=None: g.o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{ED}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
        if row == 0:
            blob(xs[0], 40); g.circle(xs[0], cy, 14, NU); blob(xs[1], 52, '#fbe6da'); g.circle(xs[1], cy, 17, '#a58cc6'); blob(xs[2], 46, '#fbe6da', 3.5, '22 14')
            for a in range(9): t = a * .7; g.circle(xs[2] + 62 * math.cos(t), cy + 48 * math.sin(t), 4, C['red'][0])
            for a, bb in ((-10, -6), (8, 6), (2, -14), (-6, 12)): g.circle(xs[2] + a, cy + bb, 5, NU)
            T = ['Injury: no blood flow, toxins, infection', 'Cell swells, organelles swell', 'Membrane bursts, contents spill: INFLAMMATION']
        else:
            blob(xs[0], 40); g.circle(xs[0], cy, 14, NU); blob(xs[1], 28, '#f0bfa4'); g.circle(xs[1], cy, 11, ND)
            for a, bb, r in ((-46, -22, 11), (-50, 12, 13), (-24, 26, 10)): g.circle(xs[2] + a, cy + bb, r, CE, ED, 3); g.circle(xs[2] + a, cy + bb, 4, NU)
            g.o.append(f'<path d="M{xs[2]-8},{cy-34} C{xs[2]+36},{cy-52} {xs[2]+74},{cy-24} {xs[2]+66},{cy+14} C{xs[2]+58},{cy+44} {xs[2]+10},{cy+46} {xs[2]-4},{cy+22} C{xs[2]+14},{cy+12} {xs[2]+14},{cy-8} {xs[2]-8},{cy-34} Z" fill="#bfe0c4" stroke="{C["green"][0]}" stroke-width="3"/>'); g.circle(xs[2] + 38, cy, 11, C['green'][0])
            T = ['Signal: DNA damage, cell no longer needed', 'Cell shrinks, chromatin condenses', 'Neat packages eaten by a macrophage: NO inflammation']
        for i in (0, 1): g.arrow(xs[i] + 58, cy, xs[i + 1] - 62, cy)
        for x, t in zip(xs, T): g.para(x, y + 150 - (4 if len(wrap(t, 14, 178)) > 2 else 0) - 4, t, 178, 14, False, INK, 'middle', 1.18)
    g.y = top + 400; return g.save('u2-necrosis-apoptosis', 'Memory aid: necrosis is a building collapse. Apoptosis is a planned demolition with the debris taken away.')
adapt(); pump(); death()
flow('u2c1-barrett', 'From reflux to cancer risk', [('Normal esophagus', 'Squamous lining', 'green'), 'years of acid reflux', ('Metaplasia (Barrett’s esophagus)', 'Columnar cells with goblet cells tolerate acid better', 'amber'), 'acid continues', ('Dysplasia', 'Disordered cells: precancerous', 'red'), 'not treated', ('Adenocarcinoma', 'Invasive cancer', 'purple')], 'The earlier the injury stops, the more likely the change can be halted or reversed. Barrett’s tissue may stay, so surveillance endoscopy continues.')
bodymap('u2c1-body', 'One client, four cell changes', [('lungs', 'Bronchi: metaplasia', 'Smoke turns ciliated cells into squamous cells. Mucus is no longer swept out.', 'amber'), ('stomach', 'Lower esophagus: metaplasia', 'Acid turns squamous cells into columnar cells. Low-grade dysplasia has begun.', 'red')], [('heart', 'Left ventricle: hypertrophy', 'Muscle cells grow to pump against high blood pressure.', 'teal'), ('legs', 'Right calf: atrophy', 'Muscle cells shrank in a cast, then recovered with use.', 'blue')], 'What the nurse can influence: smoking, reflux, blood pressure and activity.')
table('u2c1-stop', 'Remove the stressor, help the cell recover', ['Stressor', 'Cell change', 'What removes it', 'What to monitor'], [['Tobacco smoke', 'Bronchial metaplasia', 'Smoking cessation', 'Cough, sputum, infections'], ['Stomach acid', 'Barrett’s esophagus', 'PPI every day; head of bed up 15 to 20 cm', 'Trouble swallowing, weight loss, bleeding'], ['High blood pressure', 'Left ventricular hypertrophy', 'Antihypertensives as ordered', 'Blood pressure, echocardiogram']], None, [1.1, 1.2, 1.4, 1.4])
flow('u2c2-fatty', 'How alcohol fills and swells the liver cell', [('Alcohol is broken down in the liver', 'Makes acetaldehyde (toxic) and extra NADH', 'amber'), [('Less ATP', 'Mitochondria are injured', 'red'), ('Fat is not burned', 'And less apolipoprotein to carry it out', 'red')], [('Pump fails: cell swells', 'Hydropic swelling', 'red'), ('Triglycerides build up', 'Steatosis (fatty liver)', 'red')], ('Large, tender liver; high AST and ALT', 'Enzymes leak from injured cells', 'purple'), 'alcohol stops, nutrition is restored', ('Recovery', 'Reversible while the membrane and nucleus are intact', 'green')])
compare('u2c2-reversible', 'Reversible or irreversible injury?', [('Reversible', 'The cell can recover', 'green', ['Cell and organelles swell', 'Fat collects in the cell', 'Ribosomes detach', 'Membrane and nucleus intact']), ('Irreversible', 'The cell will die', 'red', ['Membrane breaks', 'Pyknosis: nucleus shrinks', 'Karyorrhexis: nucleus breaks up', 'Karyolysis: nucleus fades away', 'Enzymes and contents spill out'])], 'Order of nuclear changes: shrink (pyknosis), break (karyorrhexis), dissolve (karyolysis).')
flow('u2c2-thiamine', 'Why thiamine comes before dextrose', [('Long-term alcohol use, poor diet', 'Thiamine (vitamin B1) stores are low', 'amber'), [('Dextrose first', 'Glucose metabolism uses the last of the thiamine', 'red'), ('Thiamine first', 'The brain can use glucose for energy', 'green')], [('Wernicke encephalopathy', 'Confusion, unsteady gait, abnormal eye movements', 'red'), ('Brain is protected', 'Then give the dextrose as ordered', 'green')]], 'Exception: for dangerous hypoglycemia, do not delay glucose. Give thiamine at the same time or right after, as ordered.')
table('u2c2-protein', 'What a cell does with a damaged protein', ['', 'Chaperone (heat-shock) protein', 'Ubiquitin-proteasome'], [['Job', 'Refolds it', 'Destroys it'], ['When', 'Damage can be repaired', 'Damage is too great'], ['Think of', 'A repair shop', 'A recycling plant: ubiquitin is the “discard” tag']], None, [.7, 1.5, 1.5], ['navy', 'teal', 'purple'])
table('u2c3-necrosis', 'Four types of necrosis', ['Type', 'Looks like', 'Classic cause', 'Clue'], [['Coagulative', 'Firm; cell outlines stay as “ghosts”', 'No blood flow (heart, kidney, limb)', 'Myocardial infarction, dry gangrene'], ['Liquefactive', 'Soft, liquid, pus', 'Bacteria; stroke in the brain', 'Abscess, wet gangrene'], ['Fat', 'Chalky white deposits', 'Lipase breaks down fat', 'Acute pancreatitis'], ['Caseous', 'Crumbly, like cheese', 'Mycobacterium tuberculosis', 'Tuberculosis in the lung']], 'The brain is the exception: loss of blood flow there causes liquefactive necrosis, not coagulative.', [1.1, 1.4, 1.5, 1.4])
compare('u2c3-gangrene', 'Three kinds of gangrene', [('Dry', 'Blood flow lost, no infection', 'grey', ['Black, dry, shrivelled', 'Clear line where it stops', 'Spreads slowly']), ('Wet', 'Infection added', 'amber', ['Swollen, moist, foul smell', 'No clear edge', 'Spreads fast: sepsis']), ('Gas', 'Clostridium', 'red', ['Crackles under the skin', 'Severe pain, toxins', 'Emergency surgery'])], 'Act now if a dry area becomes wet, smells, or crackles when touched.', 14)
flow('u2c3-sepsis', 'Gas gangrene to septic shock: what to do first', [('Dead tissue with anaerobic bacteria', 'Toxins enter the blood', 'red'), ('Blood vessels widen and leak', '92/58 mm Hg, 118 beats/min, lactate 4.2 mmol/L', 'red'), [('Perfuse', 'IV crystalloid as ordered', 'blue'), ('Treat', 'Cultures, then IV antimicrobials without delay', 'teal'), ('Remove', 'Prepare for surgery', 'purple')], ('Reassess', 'Mental status, blood pressure, lactate, urine output at least 0.5 mL/kg/h', 'green')], 'Antimicrobials travel in blood. Dead tissue has no blood flow, so it must be removed.')
flow('u2c3-reperfusion', 'Reperfusion injury: when blood flow returns', [('Tissue without oxygen', 'ATP is used up, calcium builds up in the cell', 'grey'), 'blood flow returns', [('Oxygen arrives', 'Free radicals form', 'red'), ('Calcium rushes in', 'Mitochondria are injured', 'red'), ('White cells arrive', 'Inflammation', 'red')], ('More cells die', 'Potassium and acids wash into the blood', 'purple')], 'Watch for: dysrhythmias, high potassium, low urine output, new swelling or pain.')
add(A, 1, head('See the changes'), fig('u2-cell-adaptation', 'Six panels of cells: normal, atrophy with smaller cells, hypertrophy with bigger cells, hyperplasia with more cells, metaplasia with a new cell type, and dysplasia with disordered cells.', 'What each change looks like, with an everyday clinical example.'))
add(A, 2, head('Where they are in this client'), fig('u2c1-body', 'Body map: metaplasia in the bronchi, metaplasia in the lower esophagus, hypertrophy of the left ventricle and atrophy of the right calf.', 'Four changes, four different stressors.'))
add(A, 3, head('Follow the steps'), fig('u2c1-barrett', 'Flow chart from normal esophagus to metaplasia, dysplasia and adenocarcinoma.', 'The same sequence can happen in a smoker’s airway.'))
add(A, 4, head('Link the care to the cell'), fig('u2c1-stop', 'Table linking tobacco smoke, stomach acid and high blood pressure to the cell change, what removes it and what to monitor.', 'Each intervention removes one stressor.'))
add(A, 5, head('Teaching point'), p('Symptoms are a poor guide in Barrett’s esophagus. The changed lining is often less sensitive to acid, so heartburn can fade while the injury continues. Teach the client to take the PPI as prescribed, usually 30 to 60 minutes before a meal, and to keep the endoscopy appointments even when feeling well.'))
add(B, 1, head('Compare the two'), fig('u2c2-reversible', 'Reversible injury: swelling, fat, ribosomes detach, membrane intact. Irreversible: membrane breaks, pyknosis, karyorrhexis, karyolysis.', 'An intact membrane is the dividing line.'))
add(B, 2, head('Repair or recycle'), fig('u2c2-protein', 'Table: chaperone proteins refold a damaged protein; the ubiquitin-proteasome pathway destroys it.', 'Two ways to deal with a damaged protein.'))
add(B, 3, head('See the pump'), fig('u2-pump', 'Two cells. With ATP the sodium-potassium pump works. Without ATP sodium stays in, water follows and the cell swells.', 'Hydropic swelling starts with a loss of ATP.'), fig('u2c2-fatty', 'Flow chart: alcohol breakdown leads to less ATP and unburned fat, then swelling and triglyceride build-up, and recovery when alcohol stops.', 'Two results of one toxin.'))
add(B, 5, head('Follow the two paths'), fig('u2c2-thiamine', 'Flow chart: with low thiamine, giving dextrose first can cause Wernicke encephalopathy; giving thiamine first protects the brain.', 'The order of the two infusions matters.'))
add(B, 6, head('Reading the results'), ul('<b>AST and ALT fall</b> when fewer liver cells are leaking. They measure injury, not how well the liver works.', '<b>Albumin and INR</b> show how well the liver makes proteins. They can take longer to recover.', '<b>Bilirubin falls</b> as liver cells take it up and excrete it again, so the jaundice fades.'))
add(D, 1, head('Tell them apart'), fig('u2c3-gangrene', 'Three columns. Dry gangrene: black, dry, clear line. Wet: swollen, moist, foul smell. Gas: crackles under the skin, severe pain.', 'This client moved from dry to wet and gas gangrene.'))
add(D, 2, head('Side by side'), fig('u2c3-necrosis', 'Table of coagulative, liquefactive, fat and caseous necrosis with appearance, cause and clue.', 'Look for the clue word: ghost, pus, chalk or cheese.'))
add(D, 3, head('See the difference'), fig('u2-necrosis-apoptosis', 'Necrosis: the cell swells, bursts and causes inflammation. Apoptosis: the cell shrinks, breaks into packages and is eaten without inflammation.', 'Necrosis and apoptosis step by step.'))
add(D, 4, head('What to do first'), fig('u2c3-sepsis', 'Flow chart: anaerobic infection, vessels widen and leak, then perfuse, treat and remove, then reassess.', 'Three actions at the same time, then reassess.'))
add(D, 5, head('Why watch the heart and urine output?'), fig('u2c3-reperfusion', 'Flow chart: tissue without oxygen, blood flow returns, free radicals, calcium and white cells cause more cell death.', 'Restored blood flow can cause a second injury.'))
done('1017_unit2')
