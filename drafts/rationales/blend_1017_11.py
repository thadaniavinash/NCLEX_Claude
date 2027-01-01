from blend import run
A = {1: 'case_1780489713691', 15: 'case_1790776800015', 21: 'case_1790776800021'}
PICS = [(21, 1, None, 'il-graves', 'Client with Graves disease: bilateral exophthalmos, lid retraction and stare, with dry eyes and the neck to inspect labelled.', 'The eye signs point to Graves disease. They do not show how severe the thyrotoxicosis is.', 'Eye signs of Graves disease')]
POINT = {
 (1, 2): 'Abdominal pain that persists after the acidosis has been corrected needs a surgical assessment: it may be a separate problem, or the cause of the ketoacidosis.',
 (1, 4): 'The glucose falls before the ketones clear. Dextrose is added so that the insulin can continue until the ketoacidosis has resolved.',
 (1, 6): 'In type 1 diabetes the basal insulin is never stopped, even when the client is not eating. Persistent vomiting, rising ketones, deep breathing or drowsiness needs emergency care.',
 (15, 2): 'The two disorders can overlap: a client may have ketosis together with a very high osmolality. Interpret the pH, ketones and osmolality together.',
 (15, 4): 'Slowing respirations with a falling level of consciousness are not improvement: the client is tiring, the PaCO₂ is rising and the pH will fall further.',
 (15, 5): 'The 2024 international consensus report on hyperglycemic crises uses 3.5 mmol/L; older protocols use 3.3 mmol/L. Follow the facility’s order set.',
 (21, 1): 'Look for the precipitating factor: infection, surgery, childbirth, trauma, or antithyroid medication that was stopped.',
 (21, 4): 'When iodide is ordered, it is given at least 1 hour after the thionamide, so that the iodine cannot be used to make more hormone.'}
TIP = {
 (1, 1): 'Use ABC and consciousness to rank: breathing, pulse, pressure, drowsiness. Then add what explains them (glucose) and what would change the care (possible pregnancy).',
 (1, 2): 'General findings (pain, vomiting, tachycardia) fit every column. Only the glucose and the polyuria separate diabetic ketoacidosis from the others.',
 (1, 3): 'The evidence must prove the problem: fast pulse with low pressure proves low volume. Bleeding and peritonitis have no evidence in this chart.',
 (1, 4): 'Remember the order: fluid, potassium, insulin, then dextrose. Dextrose “now” and a drug that lowers potassium are both given at the wrong time.',
 (1, 5): 'When several orders are correct, choose the one that treats shock. Volume comes before insulin, because insulin moves water into the cells and lowers the pressure further.',
 (1, 6): 'Sick day = more checks, more fluid, never less insulin. Any statement with “skip” or “cut out” is wrong.',
 (15, 1): 'Select what shows the severity of the acidosis: breathing, circulation, consciousness, and the history that explains them.',
 (15, 2): 'Ketones and a low pH = ketoacidosis. Very high glucose and osmolality = HHS. Dehydration, and so a raised creatinine, belongs to both.',
 (15, 3): 'Treat in the order that saves life: volume, then insulin. The pH corrects itself once perfusion and insulin are restored.',
 (15, 4): 'Kussmaul breathing is a compensation. An option that slows it is contraindicated; long-term tests and long-acting insulin can wait.',
 (15, 5): 'Before insulin, look at the potassium. Then check the dose in the option against 0.1 units/kg/h: 0.9 units/h for an adult is far too low.',
 (15, 6): 'Choose findings that show perfusion: pressure, pulse, mental status. The capillary glucose must have improved in the chart before you select it.',
 (21, 1): 'All the findings fit hyperthyroidism, so rank them by danger: breathing, heart, temperature. Exophthalmos and hunger have been present for a long time.',
 (21, 2): 'Ask, “Does thyroid hormone change this?” It speeds the heart, the temperature, the mood and the breathing; it does not change the lung sounds.',
 (21, 3): 'Hot, fast and agitated = storm. Cold, slow and drowsy = myxedema. One look at the temperature and the pulse gives the answer.',
 (21, 4): 'Aspirin displaces thyroid hormone from its binding proteins, so choose acetaminophen. Levothyroxine would add more hormone.',
 (21, 5): 'The question asks for two orders: one for breathing (oxygen), one for the heart (ECG). Drugs follow.',
 (21, 6): 'Compare the numbers before and after. If the client reports the same level of anxiety or pain, it is unchanged, even when the vital signs are better.'}
FIX = [(15, 5, '3.3 mmol/L', '3.5 mmol/L')]
if __name__ == '__main__': run('1017_unit11', A, PICS, POINT, TIP, 'The potassium limit for insulin in the figure “Sequence of DKA management” is now 3.5 mmol/L as well. Checked against: Hyperglycemic crises in adults with diabetes, international consensus report, 2024.', fixes=FIX)
