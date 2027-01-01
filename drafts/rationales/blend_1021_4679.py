import sys
from blend import run
QUAD = 'The abdominal organs divided into four quadrants, with the common causes of pain in each quadrant labelled.'
U4 = dict(name='1021_unit4', A={14: 'case_1790776800014'}, PICS=[], POINT={
 (14, 1): 'The viral load can rise within weeks when treatment stops, before the CD4 count falls much. A low CD4 count must be confirmed with a repeat test.',
 (14, 2): 'Ask about the reason for stopping without judgment: cost, adverse effects, access, housing, stigma or depression. The reason decides the plan.',
 (14, 4): 'Clients with severe <i>Pneumocystis</i> pneumonia can get worse in the first days of treatment. Reassess the oxygenation often, and expect an ordered corticosteroid when the hypoxemia is marked.',
 (14, 5): 'New floaters, blurred vision or a loss of part of the visual field needs same-day assessment: cytomegalovirus retinitis can cause blindness.'}, TIP={
 (14, 1): 'Know one number: CD4 below 200 cells/µL = high risk of opportunistic infection. Then choose the other white cell result.',
 (14, 2): 'Separate the disease, the count and the treatment: having HIV, a low CD4 count and stopping the drugs are risks. Taking the drugs is protective.',
 (14, 3): 'Use ABC for the first blank, then treat the cause. Immunity matters, but it takes months to recover.',
 (14, 4): 'Match the drug to the organism: <i>Pneumocystis</i> = trimethoprim/sulfamethoxazole. Vancomycin treats gram-positive bacteria.',
 (14, 5): 'The client already has HIV, so another HIV test is not needed: the viral load is the test to follow.',
 (14, 6): 'Look for “I can stop” and for the wrong test. Precautions continue after the symptoms resolve.'})
U6 = dict(name='1021_unit6', A={1: 'case_1781741217820', 2: 'case_1786060000002', 3: 'case_1786060000003', 12: 'case_1790776800012', 16: 'case_1790776800016'}, PICS=[
 (1, 1, 'quadrants', 'il-quadrants', QUAD, None, None), (2, 1, 'quadrants', 'il-quadrants', QUAD, None, None),
 (2, 2, None, 'il-spleen', 'The spleen with its capsule, red pulp, splenic artery and splenic vein labelled.', 'A very vascular organ with a thin capsule, close to the left lower ribs.', 'Why the spleen bleeds'),
 (3, 1, None, 'il-ulcer', 'A peptic ulcer as seen at endoscopy, with the erythematous margin, the ulcer base and a vessel in the base labelled.', 'A vessel in the base of the ulcer explains how epigastric pain can become hemorrhage.', 'Peptic ulcer at endoscopy'),
 (12, 3, 'gerd-valve', 'il-gerd', 'The gastroesophageal junction with a relaxed lower esophageal sphincter and gastric contents flowing back into the esophagus.', None, None),
 (16, 1, None, 'il-cirrhosis', 'A cirrhotic liver with regenerative nodules beside a client with jaundice and spider angiomas.', 'The nodules and fibrous tissue explain the findings on the body.', 'The cirrhotic liver')], POINT={
 (1, 1): 'The pain of appendicitis can move from the umbilicus to the right lower quadrant, and it may be atypical in older, pregnant or immunosuppressed clients.',
 (1, 5): 'Sudden relief of pain is not improvement in appendicitis. Reassess the abdomen, the vital signs and the perfusion, and call the surgeon.',
 (2, 2): 'Splenic bleeding can be delayed by hours or days. Continue to monitor after a first normal assessment.',
 (2, 4): 'A normal blood pressure does not exclude major blood loss, especially in a young client. Tachycardia and a narrow pulse pressure come first.',
 (2, 6): 'After splenectomy, any fever is an emergency: the client seeks care at once and tells staff that the spleen has been removed.',
 (3, 1): 'Sudden severe pain with a rigid abdomen suggests perforation: keep the client NPO and call for urgent surgical assessment.',
 (3, 2): 'The timing of pain with meals is a clue, not proof: it cannot reliably tell a gastric ulcer from a duodenal ulcer.',
 (3, 3): 'Hemoglobin and hematocrit can be normal in the first hours of an acute hemorrhage. Trust the pulse, the pressure and the skin.',
 (12, 2): 'In a client with epigastric pain, consider myocardial ischemia first, especially in women, older adults and clients with diabetes.',
 (12, 3): 'Dysphagia, bleeding, anemia, persistent vomiting or weight loss are not simple reflux: report them for prompt investigation.',
 (16, 4): 'The goal of lactulose is 2 to 3 soft stools a day. Watery stools cause dehydration and hypokalemia, which make the encephalopathy worse.'}, TIP={
 (1, 1): 'In a highlight item, mark every abnormal finding that fits an acute abdomen. A normal pulse oximetry reading may sit inside a phrase that is still abnormal because of the fever.',
 (1, 2): 'Obstruction and appendicitis both change appetite, bowel pattern and digestion. A ruptured spleen mainly causes pain and bleeding.',
 (1, 3): 'Follow the chain: rupture → peritonitis → fluid shift → septic shock. Anemia and cardiac arrest are not the direct next step.',
 (1, 4): 'Suspected appendicitis: nothing by mouth, no heat, no enema, no laxative. Find the cause first, with the CT.',
 (1, 5): 'Rupture needs three things: decompress the stomach, treat the infection, operate soon. Analgesia matters, but it does not stop sepsis.',
 (1, 6): 'Expected progress = the client takes part in recovery. Rigidity and rebound tenderness are never an expected finding.',
 (2, 1): 'Pain in the left shoulder after abdominal trauma is referred pain (Kehr sign). Do not read it as a shoulder injury.',
 (2, 2): 'Think about what lies under the injured ribs: lung above, spleen below, bowel beside it. Stroke and aneurysm do not come from this injury.',
 (2, 3): 'Three real problems, one first: use ABC. Breathing comes before pain and laboratory results.',
 (2, 4): 'Percussion on an injured chest and spleen can restart bleeding. Every other order prepares for shock or surgery.',
 (2, 5): 'The surgeon explains risks and obtains consent; the nurse witnesses and verifies. The client is 17, so check the local consent rules.',
 (2, 6): 'Worsening is not always a vital sign. Refusing the spirometer because of pain and using the maximum PCA dose show uncontrolled pain.',
 (3, 1): 'Ask which finding explains the pain, which shows it is getting worse, and which will make treatment fail (no home, no storage).',
 (3, 2): 'The two blanks accept the two conditions linked with <i>H. pylori</i>. Pancreatitis and cholecystitis have a different pain and different tests.',
 (3, 3): 'The evidence for low volume is in the circulation: low pressure and fast pulse. Hematemesis is the cause, not the measure.',
 (3, 4): 'GI bleeding = NPO, large-bore IV, crossmatch, oxygen. Anything by mouth is contraindicated.',
 (3, 5): 'Keep the parameters that measure bleeding and perfusion. A client who is NPO has no oral intake to monitor.',
 (3, 6): 'Compare each value with admission. When every value has moved into the normal range, every row can have the same answer.',
 (12, 1): 'Acute beats chronic: choose what started now. The chronic cough is a clue to the diagnosis, not the urgent finding.',
 (12, 2): 'Chronic cough belongs only to reflux. Epigastric pain and vomiting fit all three, so they do not decide.',
 (12, 3): 'Add up the pattern: after meals, at night when supine, chronic cough. That is acid moving up, not a stone or an ulcer.',
 (12, 4): 'Choose actions that answer this client’s problem: vomiting → antiemetic and electrolytes; acid → proton pump inhibitor; recurrence → teaching.',
 (12, 5): 'Less in the stomach, less pressure, less acid. Left side, not right, and never ASA for stomach pain.',
 (12, 6): 'Chocolate, coffee and mint relax the sphincter. Three options share one effect, so the fourth is the answer.',
 (16, 1): 'Edema and a low albumin are expected in cirrhosis. Choose what threatens the airway, the breathing or the brain.',
 (16, 2): 'Water in the abdomen = girth, flanks, edema, dyspnea. Ammonia in the brain = agitation and sleepiness.',
 (16, 3): 'New confusion + cirrhosis = hepatic encephalopathy. The evidence has to come from the neurologic assessment.',
 (16, 4): '“Contraindicated” is stronger than “not indicated”: NSAIDs, sedatives and the supine position harm this client.',
 (16, 5): 'Look for the orders that act on breathing, ammonia and fluid. Then ask what you would clarify before giving them.',
 (16, 6): 'First decide the trend, then the timing: a client who is alert again can take part in teaching and talk about alcohol.'})
U7 = dict(name='1021_unit7', A={11: 'case_1790776800011'}, PICS=[], POINT={
 (11, 1): 'Cloudy effluent with abdominal pain is peritonitis until proved otherwise, even without a fever. Save the bag and send a sample for cell count and culture before the first antibiotic.',
 (11, 2): 'A normal ECG does not make severe hyperkalemia safe. Report the value and repeat it as ordered.',
 (11, 3): 'The client cannot excrete extra fluid. During resuscitation, listen to the lungs and check the oxygenation after each bolus.'}, TIP={
 (11, 1): 'High BUN and creatinine are this client’s baseline. Select the five findings of infection: fever, tenderness, exit site, and white cells in two places.',
 (11, 2): 'Infection markers (CRP, WBC, neutrophils) = peritonitis. Waste products, electrolytes and anemia = kidney failure.',
 (11, 3): 'Infection in the peritoneum with a raised serum WBC is already spreading. Choose the complication that can kill today.',
 (11, 4): 'Read every order for what the kidneys cannot do: no potassium in the IV, and care with drugs that the kidneys clear. One antibiotic does not cover both gram-positive and gram-negative organisms.',
 (11, 5): 'Assess, teach, give complex treatment = RN. Routine care of a stable client = practical nurse. Measure and report = UAP.',
 (11, 6): 'Gentle, clean, secured. “Scrub vigorously” and “remove the crusts” injure the skin and open a path for infection.'})
U9 = dict(name='1021_unit9', A={17: 'case_1790776800017'}, PICS=[], POINT={
 (17, 1): 'Calculate the shock index at 1415: heart rate ÷ systolic pressure = 124 ÷ 95 = 1.3. Above about 0.9 supports shock. It does not show where the bleeding is.',
 (17, 3): 'Visible blood is only part of the loss. Look at the dressing, the drain and the bedding, and assess the abdomen and flanks for concealed bleeding.',
 (17, 4): 'After a radical prostatectomy the catheter protects the new anastomosis. Do not remove, replace or irrigate it without the surgeon’s direction; check the tubing outside the body first.'}, TIP={
 (17, 1): 'Read the trend, not one value. Pulse up + pressure down + new confusion = the client is losing volume.',
 (17, 2): 'Only one row separates them: bright red urine = bleeding. Fluid overload raises the pressure; it does not lower it.',
 (17, 3): 'Shock is proved by the circulation. Confusion and a low SpO₂ are results of it, so choose the cardiovascular assessment.',
 (17, 4): 'Restore volume and oxygen, measure the loss, protect the surgical site. Enemas and catheter removal can tear the repair.',
 (17, 5): '“Immediately” = oxygen and volume. Blood work and reporting follow within minutes, but they do not perfuse the brain.',
 (17, 6): 'Improving means keep doing what works. Discharge is too early while the client was in shock a short time ago.'})
if __name__ == '__main__':
    for u in (U4, U6, U7, U9): run(**u)
