from blend import run
A = {n: f'case_178236000000{n}' for n in (1, 2, 3)}
PICS = []
POINT = {
 (1, 3): 'Dysplasia raises the risk of cancer, but progression is variable and not inevitable: the pathology grade decides the surveillance and the treatment.',
 (1, 4): 'Reassess after the exposure stops: persistent symptoms or findings mean that tissue injury is continuing.',
 (2, 4): 'The full triad of Wernicke encephalopathy (confusion, ataxia, ocular motor abnormalities) is often absent. Any one of these findings in an undernourished client needs an urgent report.',
 (2, 5): 'This client is not hypoglycemic, so thiamine comes first. In confirmed hypoglycemia, glucose is never delayed: give it immediately as ordered, with thiamine at the same time or promptly afterward.',
 (3, 1): 'Pain out of proportion to the visible wound, or rapid spread within hours, needs emergency surgical assessment even when the skin looks only mildly affected.',
 (3, 4): 'Fluid resuscitation, antibiotics and source control proceed together. Draw blood cultures first only if this does not delay the antibiotics.',
 (3, 5): 'Reperfusion carries potassium, acid and myoglobin into the circulation: monitor the cardiac rhythm, serum potassium, urine output and creatinine, and report dark urine or oliguria promptly.'}
TIP = {
 (1, 1): 'Look for a change in cell size, number or type that developed <b>over time under stress</b>. Acute events (fever, shock, pulmonary edema) are illness, not adaptation.',
 (1, 2): 'Turn each description into one word before you look at the columns: thicker = hypertrophy, smaller = atrophy, replaced = metaplasia, disordered = dysplasia.',
 (1, 3): 'Read the whole paragraph first: it moves from reversible to malignant. Each blank must be one step further along: metaplasia, dysplasia, anaplasia.',
 (1, 4): 'The plan should remove a stressor (smoke, acid, pressure) or watch the tissue. Treatment meant for invasive cancer is too much for low-grade dysplasia.',
 (1, 5): '“Non-essential” is not “harmful.” Ask two questions: does it help this client? If not, could it hurt? Stopping acid suppression or giving false reassurance could hurt.',
 (1, 6): 'Use the tissue’s normal lining as the anchor: normal bronchi are ciliated columnar. Recovery always returns to the normal tissue, never to a new one.',
 (2, 1): 'Membrane and nucleus intact = reversible. Any word that describes a broken nucleus or membrane (karyorrhexis, lysis, saponified fat) means the cell is already dead.',
 (2, 2): 'Match one key word per row: pump = hydropic swelling, fatty acids = lipid accumulation, refold = chaperone, tagged = ubiquitin-proteasome.',
 (2, 3): 'Follow cause and effect: no ATP, so no pump, so sodium and water stay inside. If a choice breaks this chain, it is wrong.',
 (2, 4): 'With an injured liver, check every drug for hepatotoxicity first. Scheduled acetaminophen 4 g per day is the unsafe option; nutrition, thiamine and withdrawal monitoring protect the client.',
 (2, 5): 'When two correct treatments appear in one option, check the <b>order</b>. Dextrose is not wrong in itself; dextrose before thiamine is what makes it contraindicated here.',
 (2, 6): 'Falling AST and bilirubin show recovery, and only reversible injury recovers. Eliminate every choice that contains necrosis or carcinoma.',
 (3, 1): 'Separate dry from wet: dry = black, shrivelled, clear line. Wet or gas = odour, crepitus, spreading, and systemic signs. Normal pulses or symptoms that resolve do not fit dead tissue.',
 (3, 2): 'Link the organ to the pattern: heart and limb = coagulative, brain and abscess = liquefactive, pancreas and breast = fat, tuberculosis = caseous. The brain is the exception to “ischemia = coagulative.”',
 (3, 3): 'Dry becomes wet, so coagulative becomes liquefactive. For apoptosis, remember “quiet”: programmed, shrinking, no inflammation.',
 (3, 4): 'In septic shock, keep what restores perfusion, treats the infection or removes its source. Heat, soaking and compression on ischemic tissue cause more necrosis.',
 (3, 5): 'After an amputation, ask what protects the wound and the perfusion. An instruction that exposes an insensate diabetic foot to injury is contraindicated.',
 (3, 6): 'Necrosis = membrane ruptures = inflammation. Apoptosis = tidy packages = phagocytosis. Put the two lists side by side and the blanks fill themselves.'}
if __name__ == '__main__': run('1017_unit2', A, PICS, POINT, TIP, 'Checked against: thiamine and glucose, Merck Manual Professional (Wernicke encephalopathy).')
