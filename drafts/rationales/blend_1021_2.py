from blend import run
A = {1: 'cardio-case-1', 6: 'case_1790776800006', 13: 'case_1790776800013'}
PICS = [(1, 3, None, 'il-dyspnea', 'A client in acute respiratory distress sitting upright in bed and leaning on the arms, with diaphoresis, anxious expression and use of accessory muscles labelled.', 'What the nurse sees at the bedside before any test result is available.', 'Recognizing acute dyspnea'),
 (6, 2, 'coronary', 'il-coronary', 'Cross-sections of a coronary artery: normal lumen, stable plaque, ruptured plaque with a partial thrombus, and complete occlusion by thrombus.', None, None)]
POINT = {
 (1, 3): 'Give oxygen for hypoxemia and titrate it to the ordered SpO₂. Persistent severe distress or a falling level of consciousness means that noninvasive or invasive ventilation is needed.',
 (1, 5): 'Nitroglycerin and a diuretic need a blood pressure check first: hypotension changes the plan. Ask also about a recent phosphodiesterase-5 inhibitor.',
 (6, 1): 'A normal first troponin does not exclude infarction. Obtain the 12-lead ECG within 10 minutes of first contact, and repeat both as ordered.',
 (6, 5): 'Primary percutaneous coronary intervention is preferred when it can be done in time. Fibrinolysis is used when the expected delay is more than 120 minutes and there is no contraindication.',
 (13, 3): 'A digoxin level within the therapeutic range does not exclude toxicity when the potassium is low. Assess the apical rhythm, nausea and visual changes.',
 (13, 5): 'Record the exact time of the last enalapril dose: the 36 hours are counted from it. New edema of the tongue, lips or face is an emergency.'}
TIP = {
 (1, 1): 'Choose the assessments that describe breathing and circulation now. Normal orientation, pulses and capillary refill need no follow-up.',
 (1, 2): 'Left = Lungs. Right = Rest of the body (neck veins, liver, abdomen, legs).',
 (1, 3): 'Position first, because it takes seconds and needs no order; then oxygen. Reject anything that adds volume.',
 (1, 4): 'Ask which organ the test examines: heart, lungs, liver and blood are affected by heart failure; the brain is not.',
 (1, 5): '“Question” means find the unsafe order. A drug that raises heart rate and oxygen demand harms a failing heart.',
 (1, 6): 'The stem asks for statements that are <b>not</b> appropriate. Mark every correct statement first; what remains is the answer.',
 (6, 1): 'Look for proof of injury: ST elevation and troponin. Cholesterol is a risk factor, and platelets and white cells do not diagnose infarction.',
 (6, 2): 'Two questions separate the three: is troponin raised (STEMI, NSTEMI) and is the ST segment elevated (STEMI only)? Pain and risk factors fit all.',
 (6, 3): 'ST elevation = full-thickness injury = complete blockage. Choose the type from the ECG, then the cause that matches it.',
 (6, 4): 'The artery is blocked and the heart is overworked: open it, thin the blood, slow the rate, treat the pain. A fluid bolus adds work.',
 (6, 5): 'Know two clocks: fibrinolytic within 30 minutes, balloon within 90 minutes. Match the clock to the treatment in the option.',
 (6, 6): 'Judge the pulse by direction <b>and</b> target. A faster pulse after treatment is a decline, even when the pain is better.',
 (13, 1): 'Select the findings that show fluid: crackles, edema, weight, breathlessness at night. Frequent voiding is expected with a diuretic.',
 (13, 2): 'Think about the disease and the drug together: heart failure keeps fluid, and furosemide loses potassium. Hyperkalemia is the opposite problem.',
 (13, 3): 'Look for the value that can stop the heart. Low potassium with digoxin is dangerous today; cholesterol is dangerous in years.',
 (13, 4): 'Check the numbers in each option. The report limit is 1 to 1.5 kg in a day or about 2 kg in a week, so “0.5 kg” is too small to report.',
 (13, 5): 'Compare the new drug with the current list. Two drugs that act on bradykinin (ACE inhibitor + sacubitril) cause angioedema.',
 (13, 6): 'Go back to the first visit for every row. New pink sputum and sleeping upright mean that fluid is now in the alveoli.'}
if __name__ == '__main__': run('1021_unit2', A, PICS, POINT, TIP)
