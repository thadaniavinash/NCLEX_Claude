"""NURS 1021 Unit 8 (Fluid, Electrolytes, and Acid-Base Imbalances): 37 SATA questions on the 16 learning outcomes. python3 drafts/sata/unit8.py -> set_1021_u8_sata.json"""
from satakit import *
import unit8_figs
unit8_figs.main()
B = 'nephrology/'; FL, EL, AB = B + 'fluid-metabolism/', B + 'electrolyte-disorders/', B + 'acid-base-regulation-and-disorders/'
R = dict(water=('Water and Sodium Balance', FL + 'water-and-sodium-balance'), deplete=('Volume Depletion', FL + 'volume-depletion'), overload=('Volume Overload', FL + 'volume-overload'), edema=('Edema', 'cardiovascular-disorders/symptoms-of-cardiovascular-disorders/edema'),
         hypona=('Hyponatremia', EL + 'hyponatremia'), hyperna=('Hypernatremia', EL + 'hypernatremia'), hypok=('Hypokalemia', EL + 'hypokalemia'), hyperk=('Hyperkalemia', EL + 'hyperkalemia'), hypoca=('Hypocalcemia', EL + 'hypocalcemia'), hyperca=('Hypercalcemia', EL + 'hypercalcemia'),
         reg=('Acid-Base Regulation', AB + 'acid-base-regulation'), dis=('Acid-Base Disorders', AB + 'acid-base-disorders'), macid=('Metabolic Acidosis', AB + 'metabolic-acidosis'), malk=('Metabolic Alkalosis', AB + 'metabolic-alkalosis'), racid=('Respiratory Acidosis', AB + 'respiratory-acidosis'), ralk=('Respiratory Alkalosis', AB + 'respiratory-alkalosis'))
Y, N = True, False
plain = lambda s: re.sub(r'</?b>', '', s) if s else s
def T(name, title, head, rows, note=None): return fig(table('sata8-' + name, title, head, [[plain(c) for c in r] for r in rows], plain(note)), '', '')
def M(name, title, letters, note=None, col='blue'): return fig(mnemonic('sata8-' + name, title, letters, note, col), '', '')
def F(name, alt, cap): return fig('sata8-' + name, alt, cap)
def P3(name, title, a, b, c, note=None): return T(name, title, ['Level', 'Examples'], [['Primary', a], ['Secondary', b], ['Tertiary', c]], note)
STRIP = lambda n, alt, cap: fig(f'ecg-strip-{n}-marked', alt, cap)
COMP = lambda cap: F('compart', 'Plasma, interstitial fluid and intracellular fluid with their volumes and main ions', cap)
HORM = lambda cap: F('hormones', 'Flow chart: high osmolality leads to ADH and thirst; low volume leads to renin, angiotensin II and aldosterone', cap)
STAR = lambda cap: F('starling', 'Capillary with arrows for four pressures and a lymph vessel', cap)
TON = lambda cap: F('tonic', 'Three cells: swollen in hypotonic plasma, unchanged in isotonic plasma, shrunken in hypertonic plasma', cap)
TANK = lambda cap: F('tanks', 'Extracellular and intracellular fluid levels in four states: normal, volume deficit, dehydration, volume excess', cap)
BRAIN = lambda cap: F('brain', 'Brain sections: swollen in hyponatremia, normal, shrunken in hypernatremia', cap)
KECG = lambda cap: F('kecg', 'ECG beats: U wave in hypokalemia, normal, peaked T wave in hyperkalemia, sine wave in severe hyperkalemia', cap)
CAQ = lambda cap: F('caecg', 'ECG beats with a short, a normal and a long QT interval', cap)
CAN = lambda cap: F('sol', 'Flow chart: low calcium makes nerves excitable; high calcium makes them slow', cap)
BAL = lambda cap: F('balance', 'Scale with 20 parts bicarbonate and 1 part carbonic acid', cap)
TUB = lambda cap: F('tubule', 'Renal tubular cell that secretes hydrogen ions into the urine and returns bicarbonate to the blood', cap)
VENT = lambda cap: F('vent', 'Flow chart: hypoventilation leads to respiratory acidosis, hyperventilation to respiratory alkalosis', cap)
ABG = lambda cap: F('abg', 'Flow chart with four steps to read an arterial blood gas', cap)
PH, PC, HC = ('pH, arterial blood', '7.38–7.46'), ('PCO₂, arterial blood', '32–45 mm Hg'), ('Bicarbonate (HCO₃), arterial blood', '22–27 mmol/L')
RNG = 'The ranges here are those of the Medical Council of Canada. Many textbooks give a pH of 7.35 to 7.45. Always use the range printed with the result.'

# ------------------------------------------------------------------ 1
outcome('Distribution of body fluids in the adult')
q('Body fluid compartments', 'pathogenesis',
  ('The student nurse is studying the distribution of body fluids in the adult.', 'Which of the following statements are correct?'),
  [(Y, 'About two thirds of the body water is inside the cells.', 'The intracellular fluid is the largest compartment.'),
   (Y, 'Sodium is the main cation of the extracellular fluid.', 'It is the major determinant of plasma osmolality.'),
   (Y, 'Older adults have a lower percentage of body water than young adults.', 'Muscle mass, which contains much water, decreases with age.'),
   (Y, 'Adipose tissue contains less water than muscle.', 'The percentage of body water is therefore lower in obesity.'),
   (N, 'Plasma is the largest part of the extracellular fluid.', 'Plasma is only about <b>one quarter</b>. Three quarters are interstitial fluid.'),
   (N, 'Potassium is the main cation of the plasma.', 'Potassium is the main cation <b>inside</b> the cells.'),
   (N, 'Body water makes up about 90% of an adult’s weight.', 'It is about <b>60%</b> in males and <b>50%</b> in females.')],
  'Body water is divided into the <b>intracellular fluid (ICF)</b> and the <b>extracellular fluid (ECF)</b>. The ECF consists of interstitial fluid and plasma. Small reserves explain why older adults become dehydrated quickly.',
  COMP('The wall of the capillary separates plasma from interstitial fluid. The cell membrane separates interstitial fluid from the cells.')
  + T('ions', 'Main ions', ['Compartment', 'Main cation', 'Main anions'], [['Intracellular', 'Potassium', 'Phosphate, proteins'], ['Extracellular', 'Sodium', 'Chloride, bicarbonate']], 'Memory aid: PISO = Potassium Inside, Sodium Outside.'),
  'Learn one rule: 60-40-20. Water is 60% of the weight, 40% inside the cells and 20% outside.', R['water'])

# ------------------------------------------------------------------ 2
outcome('Homeostatic mechanisms that control fluid balance')
q('ADH and thirst', 'pathogenesis',
  ('The nurse is caring for a client who has had nothing to drink for 18 hours.', 'Which of the following responses of the body are expected?'),
  [(Y, 'Osmoreceptors in the hypothalamus are stimulated.', 'The plasma osmolality rises when water intake is too low.'),
   (Y, 'The posterior pituitary releases more antidiuretic hormone (ADH).', 'ADH is made in the hypothalamus and stored in the posterior pituitary.'),
   (Y, 'The collecting ducts reabsorb more water.', 'ADH inserts water channels (aquaporins) into the cells of the ducts.'),
   (Y, 'The urine becomes concentrated.', 'Less water leaves the body, so the urine is dark and its specific gravity is high.'),
   (N, 'The sensation of thirst is suppressed.', 'High osmolality <b>stimulates</b> thirst.'),
   (N, 'The urine output increases.', 'The output <b>decreases</b>, because water is conserved.')],
  'The body controls the <b>concentration</b> of the plasma with <b>thirst</b> (water in) and <b>ADH</b> (water out). Both respond to a rise in osmolality of only 1% to 2%.',
  HORM('Follow the left column: osmolality, ADH, water.')
  + T('adhdis', 'When ADH is wrong', ['', 'Too much ADH (SIADH)', 'Too little ADH (diabetes insipidus)'], [['Urine', 'Small volume, concentrated', 'Large volume, dilute'], ['Serum sodium', 'Low', 'High if water is not replaced'], ['Hallmark', 'Confusion, seizures', 'Polyuria, polydipsia']]),
  'ADH = Anti-Diuresis = less urine. An option with more urine contradicts the name of the hormone.', R['water'])
q('Aldosterone and natriuretic peptides', 'pathogenesis',
  ('The nurse is reviewing how the body responds to a loss of blood volume.', 'Which of the following statements about the hormonal response are correct?'),
  [(Y, 'The kidneys release renin.', 'The juxtaglomerular cells respond to low perfusion and to sympathetic stimulation.'),
   (Y, 'Angiotensin II constricts the blood vessels.', 'It also stimulates thirst and the release of aldosterone.'),
   (Y, 'Aldosterone promotes the reabsorption of sodium and water.', 'Water follows the sodium, and the volume increases.'),
   (Y, 'Aldosterone promotes the excretion of potassium.', 'The distal nephron exchanges sodium for potassium.'),
   (N, 'The atria release more atrial natriuretic peptide (ANP).', 'ANP is released when the atria are <b>stretched</b> by a high volume. It promotes the excretion of sodium.'),
   (N, 'The adrenal medulla is the source of aldosterone.', 'Aldosterone is made in the adrenal <b>cortex</b>.')],
  'The body controls the <b>volume</b> with sodium. The renin-angiotensin-aldosterone system (RAAS) <b>saves</b> sodium when the volume is low. Natriuretic peptides <b>waste</b> sodium when the volume is high.',
  HORM('Follow the right column: volume, renin, aldosterone.')
  + M('asp', 'Three hormones of fluid balance: AAA', [('A', 'ADH', 'Saves WATER'), ('A', 'Aldosterone', 'Saves SODIUM and water, wastes potassium'), ('A', 'ANP', 'Wastes sodium and water')], None, 'blue'),
  'Low volume switches on everything that saves fluid. ANP does the opposite, so it does not belong in this list.', R['water'])

# ------------------------------------------------------------------ 3
outcome('Movement of fluids and electrolytes between the compartments')
q('Capillary and interstitial pressures', 'pathogenesis',
  ('The student nurse is studying the forces that move fluid between the capillaries and the interstitial space.', 'Which of the following changes promote the movement of fluid <b>out</b> of the capillaries?'),
  [(Y, 'A rise in capillary hydrostatic pressure', 'The blood pushes more fluid through the wall.'),
   (Y, 'A fall in the plasma albumin level', 'Less osmotic pull holds the fluid in the vessel.'),
   (Y, 'Leakage of protein into the interstitial space', 'The protein pulls fluid into the tissue.'),
   (N, 'A rise in capillary osmotic pressure', 'It pulls fluid <b>into</b> the capillary.'),
   (N, 'A rise in interstitial hydrostatic pressure', 'The tissue pushes fluid back <b>into</b> the capillary.'),
   (N, 'A fall in venous pressure', 'The hydrostatic pressure falls, so <b>less</b> fluid leaves.')],
  'At the arterial end, hydrostatic pressure is higher than osmotic pressure, and fluid leaves. At the venous end, the relation is reversed, and most fluid returns. The <b>lymph vessels</b> collect the rest.',
  STAR('Compare arrow 1 with arrow 2. The balance of these two decides the direction.'),
  'Translate the words: hydrostatic = push, osmotic = pull. Then ask on which side of the wall the force acts.', R['edema'])
q('Osmosis and cell volume', 'pathogenesis',
  ('The nurse is explaining to a nursing student how water moves between the extracellular fluid and the cells.', 'Which of the following statements should the nurse include?'),
  [(Y, 'Water moves toward the side with the higher concentration of solute.', 'This movement through the cell membrane is called osmosis.'),
   (Y, 'Cells swell when the extracellular fluid is hypotonic.', 'Water enters the cells, as in hyponatremia.'),
   (Y, 'Cells shrink when the serum sodium level is high.', 'The extracellular fluid is hypertonic and draws water out of the cells.'),
   (N, 'The sodium-potassium pump moves sodium into the cell without energy.', 'It uses energy (ATP) to move 3 sodium ions <b>out</b> and 2 potassium ions in.'),
   (N, 'Loss of isotonic fluid makes the cells shrink immediately.', 'The osmolality does not change, so there is <b>no osmotic gradient</b>. Only the extracellular volume falls.'),
   (N, 'Hydrostatic pressure is the main force that moves water into the cells.', '<b>Osmotic</b> pressure is the main force at the cell membrane. Hydrostatic pressure acts at the capillary wall.')],
  'Two borders have two rules. At the <b>capillary wall</b>, hydrostatic and oncotic pressures compete. At the <b>cell membrane</b>, osmolality decides, and sodium is the main solute outside the cell.',
  TON('Brain cells react most, because the skull leaves little space.')
  + T('borders', 'Two borders, two rules', ['Border', 'Between', 'Main force'], [['Capillary wall', 'Plasma and interstitial fluid', 'Hydrostatic against oncotic pressure (albumin)'], ['Cell membrane', 'Interstitial and intracellular fluid', 'Osmolality (sodium)']]),
  'Memory aid: hypO = the cell becomes big and rOund. HypeR = the cell shRinks.', R['water'])

# ------------------------------------------------------------------ 4
outcome('Extracellular fluid volume deficit')
q('Manifestations of extracellular fluid volume deficit', 'manifestations',
  ('The nurse is assessing a client who has had vomiting and diarrhea for 3 days.', 'Which of the following findings would be consistent with an extracellular fluid volume deficit?'),
  [(Y, 'Dizziness when standing up', 'Too little blood returns to the heart, and the blood pressure falls (orthostatic hypotension).'),
   (Y, 'Heart rate of 118 beats/min', 'Sympathetic stimulation compensates for the low stroke volume.'),
   (Y, 'Urine output of 15 mL/h', 'The kidneys receive less blood and conserve sodium and water.'),
   (Y, 'Loss of 2.5 kg of body weight in 3 days', 'One kilogram corresponds to about 1 L of fluid.'),
   (Y, 'Flat neck veins in the supine position', 'The venous volume is low.'),
   (N, 'Crackles in the lung bases', 'These suggest fluid volume <b>excess</b>.'),
   (N, 'Bounding peripheral pulses', 'The pulses are <b>weak</b> when the volume is low.')],
  'In a volume deficit, <b>sodium and water are lost together</b>. The plasma volume falls, and organ perfusion is at risk. Skin turgor and dry mouth are less reliable in older adults.',
  TANK('Second panel: the extracellular fluid falls, and the cells keep their volume.')
  + T('volcomp', 'Volume deficit or volume excess?', ['', 'Deficit', 'Excess'], [['Weight', 'Falls', 'Rises'], ['Pulse', 'Fast, weak', 'Bounding'], ['Blood pressure', 'Low, orthostatic fall', 'Normal or high'], ['Neck veins', 'Flat', 'Distended'], ['Lungs', 'Clear', 'Crackles'], ['Urine', 'Little, concentrated', 'Depends on the kidneys'], ['Hematocrit', 'Rises (not in hemorrhage)', 'Falls']]),
  'Tachycardia comes early, and hypotension comes late. Weight is the best measure of a change in fluid.', R['deplete'])
q('Causes of extracellular fluid volume deficit', 'etiology',
  ('The nurse is identifying clients with an increased risk of extracellular fluid volume deficit.', 'Which of the following clients are at increased risk?'),
  [(Y, 'A client with burns over 30% of the body', 'Plasma leaks through the damaged capillaries, and water evaporates from the wounds.'),
   (Y, 'A client with diabetic ketoacidosis', 'Glucose in the urine draws water and sodium with it (osmotic diuresis).'),
   (Y, 'A client with acute pancreatitis and ascites', 'Fluid moves into a third space, where it cannot support the circulation.'),
   (Y, 'A client with adrenal insufficiency', 'The lack of aldosterone causes loss of sodium in the urine.'),
   (N, 'A client with heart failure', 'The kidneys retain sodium and water, so the risk is fluid <b>excess</b>.'),
   (N, 'A client with nephrotic syndrome and weight gain', 'The total extracellular fluid is <b>increased</b>.')],
  'Fluid can leave by five routes: <b>gastrointestinal tract, kidney, skin, blood loss and third space</b>. In third spacing, the body weight may stay the same or rise, although the circulating volume is low.',
  P3('volprev', 'Prevention of fluid volume deficit', 'Oral rehydration at the start of vomiting or diarrhea; fluids during heat and exercise; rotavirus vaccine for infants', 'Daily weight, intake and output, and orthostatic blood pressure in clients at risk', 'Early recognition of hypovolemic shock and acute kidney injury')
  + M('drains', 'Where the fluid goes: DRAINS', [('D', 'Diarrhea', 'And vomiting, fistulas'), ('R', 'Renal loss', 'Diuretics, adrenal insufficiency, ketoacidosis'), ('A', 'Accidents', 'Trauma with hemorrhage'), ('I', 'Integument', 'Burns, heavy sweating'), ('N', 'Not in the vessels', 'Third spacing: ascites, peritonitis, pancreatitis'), ('S', 'Severe lack of intake', 'Of salt and water')], None, 'amber'),
  'Do not count only what leaves the body. Fluid in the peritoneum is also lost for the circulation.', R['deplete'])

# ------------------------------------------------------------------ 5
outcome('Extracellular fluid volume excess')
q('Manifestations of extracellular fluid volume excess', 'manifestations',
  ('The nurse is assessing a client with decompensated heart failure.', 'Which of the following findings would be consistent with an extracellular fluid volume excess?'),
  [(Y, 'Weight gain of 3 kg in 4 days', 'The retained fluid weighs about 1 kg per litre.'),
   (Y, 'Distended jugular veins at 45 degrees', 'The venous pressure is high.'),
   (Y, 'Crackles on inspiration', 'Fluid enters the alveoli (pulmonary edema).'),
   (Y, 'Pitting edema of both lower legs', 'A high hydrostatic pressure pushes fluid into the tissue.'),
   (N, 'Increased hematocrit', 'The hematocrit <b>decreases</b>, because the plasma is diluted.'),
   (N, 'Orthostatic hypotension with a weak pulse', 'These suggest a volume <b>deficit</b>. In excess, the pulse is bounding.')],
  'In a volume excess, <b>sodium and water are retained together</b>. The fluid appears first in the vessels, then in the tissues and lungs. Edema becomes visible only after several litres have been retained.',
  TANK('Fourth panel: only the extracellular fluid expands.')
  + M('wet8', 'Volume excess: WET LUNGS', [('W', 'Weight', 'Rises quickly'), ('E', 'Edema', 'Dependent, pitting'), ('T', 'Tense neck veins', 'Jugular venous distension'), ('L', 'Lungs', 'Crackles, dyspnea, orthopnea')], None, 'blue'),
  'Sudden weight gain is fluid, not fat. About 1 kg in a day equals 1 L.', R['overload'])
q('Causes of extracellular fluid volume excess', 'etiology',
  ('The student nurse is studying the causes and pathogenesis of extracellular fluid volume excess.', 'Which of the following statements are correct?'),
  [(Y, 'Retention of sodium by the kidneys is the key event.', 'Water follows the sodium.'),
   (Y, 'In heart failure, low renal blood flow activates aldosterone.', 'The kidneys react as if the volume were low, although the body already has too much fluid.'),
   (Y, 'Cirrhosis can cause ascites and peripheral edema.', 'Portal hypertension, low albumin and aldosterone act together.'),
   (Y, 'Rapid infusion of isotonic fluid can cause it in an older adult.', 'The heart and the kidneys have less reserve to handle the load.'),
   (N, 'It always causes hypernatremia.', 'Sodium and water are retained in similar amounts. The serum sodium level can be <b>normal, low or high</b>.'),
   (N, 'Diabetes insipidus is a typical cause.', 'It causes loss of <b>water</b>.')],
  'The typical causes are failure of the <b>heart, liver or kidneys</b>, and too much intravenous fluid. The body retains sodium because the kidneys sense a low effective circulating volume.',
  P3('exprev', 'Prevention of fluid volume excess', 'Control of hypertension and coronary artery disease to prevent heart failure; less dietary sodium; careful infusion rates', 'Daily weight at home in clients with heart failure, to detect fluid retention early', 'Early recognition of pulmonary edema; avoidance of NSAIDs, which promote sodium retention')
  + HORM('In heart failure, the right column stays switched on although the total volume is high.'),
  'Separate the amount of sodium (volume) from the concentration of sodium (laboratory value). They are not the same.', R['overload'])

# ------------------------------------------------------------------ 6
outcome('Clinical dehydration')
q('Clinical dehydration', 'tests',
  ('The nurse is caring for an 84-year-old client with fever and a low fluid intake. The client is confused and has dry mucous membranes.', 'Which of the following conclusions do the findings and the laboratory results support?'),
  [(Y, 'The client has lost more water than sodium.', 'The sodium level and the serum osmolality are high.'),
   (Y, 'Water has moved out of the cells.', 'The extracellular fluid is hypertonic and draws water from the cells.'),
   (Y, 'The confusion may be caused by shrinkage of brain cells.', 'The brain is sensitive to changes in osmolality.'),
   (Y, 'The high hematocrit results from a loss of plasma water.', 'This is hemoconcentration. The number of red blood cells has not increased.'),
   (N, 'The client has retained too much sodium and water.', 'This would cause edema and weight gain, and the hematocrit would be low.'),
   (N, 'The serum is diluted by an excess of antidiuretic hormone.', 'In this case, the sodium level and the osmolality would be <b>low</b>.')],
  'Clinical dehydration is a <b>combination</b>: a deficit of extracellular volume <b>and</b> hypernatremia. Both the vessels and the cells lose fluid. Therefore, the client has manifestations of hypovolemia and of brain cell shrinkage.',
  TANK('Third panel: both compartments shrink.')
  + T('dehyd', 'Two problems that are often confused', ['', 'Volume deficit alone', 'Clinical dehydration'], [['Lost', 'Salt and water in proportion', 'More water than salt'], ['Serum sodium', 'Usually normal (can be low)', 'High'], ['Cells', 'Unchanged', 'Shrink'], ['Typical findings', 'Tachycardia, orthostatic hypotension', 'The same, with thirst, confusion and dry mucous membranes'], ['Example', 'Hemorrhage', 'Fever without enough water']]),
  'The sodium level decides. A volume deficit with a high sodium level = clinical dehydration.', R['water'],
  tabs=[labs([('Sodium (Na)', '136–146 mmol/L', '156 mmol/L'), ('Osmolality, serum', '275–295 mmol/kg', '328 mmol/kg'), ('Hematocrit (Hct)', 'Female: 0.35–0.45 L/L', '0.52 L/L'), ('Urea', '2.1–8.0 mmol/L', '14.6 mmol/L')])])
q('Risk factors and prevention of dehydration', 'prevention',
  ('The nurse is reviewing clients with an increased risk of clinical dehydration.', 'Which of the following factors increase the risk?'),
  [(Y, 'Age over 75 years', 'Thirst is weaker, the kidneys concentrate urine less well, and total body water is lower.'),
   (Y, 'Infancy', 'Infants have a large body surface for their weight, a high turnover of water, and cannot ask for a drink.'),
   (Y, 'Dementia', 'The client may forget to drink or may be unable to express thirst.'),
   (Y, 'Tube feeding with a concentrated formula and little water', 'The solute load draws water into the urine and the bowel.'),
   (Y, 'Dysphagia after a stroke', 'Intake is reduced, and the client may avoid fluids.'),
   (N, 'Syndrome of inappropriate antidiuretic hormone secretion (SIADH)', 'The kidneys <b>retain</b> water.'),
   (N, 'Free access to water and a normal sensation of thirst', 'These <b>protect</b> against dehydration.')],
  'A healthy adult drinks when the osmolality rises. Dehydration develops when a person <b>does not feel thirst, cannot reach water, or loses water faster</b> than it is replaced.',
  P3('dehprev', 'Prevention of dehydration', 'Fluids offered regularly to infants, older adults and clients with dementia; water during heat waves; enough free water with tube feeding', 'Monitoring of weight, urine colour and serum sodium in residents of long-term care homes during fever or heat', 'Early recognition of delirium, falls and acute kidney injury'),
  'For each client, ask three questions: Do they feel thirst? Can they reach water? Do they lose water quickly?', R['hyperna'])

# ------------------------------------------------------------------ 7
outcome('Edema')
q('Causes of edema', 'pathogenesis',
  ('The nurse is matching clients with edema to the main mechanism of their edema.', 'Which of the following matches are correct?'),
  [(Y, 'Deep vein thrombosis: increased capillary hydrostatic pressure', 'The blood cannot leave the limb, and pressure builds up behind the thrombus.'),
   (Y, 'Cirrhosis with low albumin: decreased plasma oncotic pressure', 'The liver makes too little albumin.'),
   (Y, 'Severe burn: increased capillary permeability', 'Inflammatory mediators open gaps in the wall, and protein escapes.'),
   (Y, 'Removal of axillary lymph nodes: lymphatic obstruction', 'Fluid and protein remain in the tissue (lymphedema).'),
   (N, 'Right-sided heart failure: increased plasma oncotic pressure', 'The mechanism is increased <b>hydrostatic</b> pressure. A high oncotic pressure would reduce edema.'),
   (N, 'Nephrotic syndrome: dehydration of the cells', 'The mechanism is <b>loss of albumin</b> and retention of sodium.')],
  'Edema is an <b>excess of interstitial fluid</b>. Every cause changes one of the four forces at the capillary wall or the lymph drainage.',
  F('edema', 'Four panels: higher hydrostatic pressure, lower oncotic pressure, more permeable capillaries, blocked lymph vessel', 'In each panel, one arrow, the wall or the lymph vessel has changed.'),
  'Link the organ with the force: heart and veins = pressure, liver and kidney = albumin, inflammation = leaky wall, cancer surgery = lymph.', R['edema'])
q('Manifestations of edema', 'manifestations',
  ('The nurse is assessing several clients with edema.', 'Which of the following findings are correctly explained?'),
  [(Y, 'A client on bed rest has edema over the sacrum, because fluid collects in dependent areas.', 'Gravity raises the hydrostatic pressure in the lowest part of the body.'),
   (Y, 'A finger leaves an indentation, because the pressure moves interstitial fluid aside.', 'This is pitting edema.'),
   (Y, 'One swollen, painful, warm leg suggests a local cause such as deep vein thrombosis.', 'Edema on one side indicates a local obstruction or inflammation.'),
   (N, 'Chronic lymphedema usually pits deeply, because the fluid contains no protein.', 'The fluid is <b>rich in protein</b>. The tissue becomes fibrotic and firm, and edema is often <b>non-pitting</b> in later stages.'),
   (N, 'Edema of both legs in heart failure is caused by an infection of the skin.', 'It is caused by a high <b>venous pressure</b>.')],
  'The pattern shows the cause. <b>Generalized or bilateral</b> edema suggests the heart, kidney or liver. <b>Localized</b> edema suggests a vein, a lymph vessel, an infection or an allergy.',
  T('edpattern', 'Reading the pattern', ['Pattern', 'Think of'], [['Both legs, pitting', 'Heart failure, kidney disease, cirrhosis, venous insufficiency'], ['Periorbital, in the morning', 'Nephrotic syndrome, glomerulonephritis'], ['One leg, sudden, painful', 'Deep vein thrombosis, cellulitis'], ['One arm after surgery for breast cancer', 'Lymphedema'], ['Lips, tongue, throat', 'Angioedema: threatens the airway'], ['Non-pitting, puffy skin', 'Myxedema (hypothyroidism), lymphedema']], 'Prevention: movement and elevation of the legs, compression in venous insufficiency, less sodium, and skin care in lymphedema.')
  + STAR('Every pattern goes back to one of these forces.'),
  'One side = local cause. Both sides = systemic cause.', R['edema'])

# ------------------------------------------------------------------ 8
outcome('Hyponatremia and hypernatremia')
q('Manifestations of hyponatremia', 'manifestations',
  ('The nurse is caring for a client with a serum sodium level of 116 mmol/L (reference range: 136–146 mmol/L) that developed within 24 hours.', 'Which of the following findings would be consistent with this result?'),
  [(Y, 'Headache', 'Water enters the brain cells, and the intracranial pressure rises.'),
   (Y, 'Nausea and vomiting', 'These are early signs of cerebral edema.'),
   (Y, 'Confusion and lethargy', 'Swollen neurons do not function normally.'),
   (Y, 'Generalized seizure', 'Seizures, coma and brain herniation can occur in severe, acute hyponatremia.'),
   (Y, 'Muscle cramps', 'The altered sodium gradient affects nerves and muscles.'),
   (N, 'Intense thirst with sticky mucous membranes', 'These suggest <b>hypernatremia</b>.'),
   (N, 'Shrinkage of the brain cells', 'The brain cells <b>swell</b> in hyponatremia.')],
  'Hyponatremia means <b>too much water for the amount of sodium</b>. The plasma is hypotonic, and water moves into the cells. The manifestations are mainly neurological. They are more severe when the sodium falls <b>quickly</b>, because the brain has no time to adapt.',
  BRAIN('Left panel: the skull cannot expand, so the swollen brain is compressed.')
  + M('salt', 'Hyponatremia: SALT LOSS', [('S', 'Stupor, seizures', 'And coma'), ('A', 'Anorexia', 'Nausea, vomiting'), ('L', 'Lethargy', 'Headache, confusion'), ('T', 'Tendon reflexes decreased', 'Weakness, cramps')], None, 'blue'),
  'Low sodium = swollen brain. Think of raised intracranial pressure: headache, vomiting, confusion, seizures.', R['hypona'])
q('Causes of hyponatremia', 'etiology',
  ('The nurse is reviewing the laboratory results of a client with small cell lung cancer and syndrome of inappropriate antidiuretic hormone secretion (SIADH).', 'Which of the following statements are correct?'),
  [(Y, 'The tumour can produce antidiuretic hormone (ADH).', 'Small cell lung cancer is a classic cause of SIADH.'),
   (Y, 'The sodium level is low because water dilutes the plasma.', 'This is dilutional hyponatremia. The body has not lost much sodium.'),
   (Y, 'The urine is concentrated although the serum is dilute.', 'Healthy kidneys would excrete the surplus water. ADH prevents this.'),
   (Y, 'Edema is usually absent.', 'The water spreads over all compartments, and most of it enters the cells.'),
   (N, 'The client will have polyuria with dilute urine.', 'This describes <b>diabetes insipidus</b>, in which ADH is missing or has no effect.'),
   (N, 'The high urine osmolality shows that the client is dehydrated.', 'The serum osmolality is low, so the client has <b>too much</b> water.')],
  'Hyponatremia is sorted by volume. <b>Low volume</b>: vomiting, diarrhea, thiazide diuretics, adrenal insufficiency. <b>Normal volume</b>: SIADH, primary polydipsia. <b>High volume</b>: heart failure, cirrhosis, kidney failure.',
  T('hypona3', 'Three groups of hyponatremia', ['Extracellular volume', 'What happens', 'Examples'], [['Low', 'Sodium is lost; water is drunk or retained', 'Diarrhea, vomiting, thiazide diuretics, adrenal insufficiency'], ['Normal', 'Water is retained', 'SIADH (lung cancer, stroke, meningitis), marathon runners who drink too much water'], ['High', 'Much water and some sodium are retained', 'Heart failure, cirrhosis, kidney failure']], 'Prevention: fluids with electrolytes in long exercise or diarrhea, and sodium monitoring in older adults who take thiazide diuretics.')
  + TON('Left panel: the effect on every cell.'),
  'SIADH = Soaked Inside: little urine, low sodium. Diabetes insipidus = Dry Inside: much urine, high sodium.', R['hypona'],
  tabs=[labs([('Sodium (Na)', '136–146 mmol/L', '121 mmol/L'), ('Osmolality, serum', '275–295 mmol/kg', '252 mmol/kg'), ('Osmolality, urine', '38–1400 mOsm/kg H₂O', '580 mOsm/kg H₂O'), ('Potassium (K)', '3.5–5.1 mmol/L', '4.1 mmol/L')])])
q('Manifestations of hypernatremia', 'manifestations',
  ('The nurse is caring for a client with a serum sodium level of 161 mmol/L (reference range: 136–146 mmol/L).', 'Which of the following findings would be consistent with this result?'),
  [(Y, 'Intense thirst', 'This is the major symptom in a client who is alert.'),
   (Y, 'Dry, sticky mucous membranes', 'Water has left the tissues.'),
   (Y, 'Restlessness and irritability', 'Shrinking brain cells become irritable. Confusion and seizures can follow.'),
   (Y, 'Muscle twitching with brisk reflexes', 'The neuromuscular excitability is increased.'),
   (N, 'Papilledema due to swelling of the brain', 'The brain <b>shrinks</b>. Swelling occurs in hyponatremia, or if hypernatremia is corrected too quickly.'),
   (N, 'Positive Trousseau sign as the hallmark', 'This sign suggests <b>hypocalcemia</b>.'),
   (N, 'Absence of thirst in most clients who are alert', 'Thirst is normally <b>strong</b>. Its absence suggests damage to the hypothalamus.')],
  'Hypernatremia means <b>too little water for the amount of sodium</b>. The plasma is hypertonic, and water leaves the cells. When the brain shrinks, bridging veins can tear and cause intracranial bleeding.',
  BRAIN('Right panel: the brain pulls away from the skull and stretches the bridging veins.')
  + M('fried', 'Hypernatremia: FRIED', [('F', 'Flushed skin, fever', 'Low-grade'), ('R', 'Restless', 'Irritable, confused'), ('I', 'Increased thirst', 'The major symptom'), ('E', 'Excitable muscles', 'Twitching, brisk reflexes'), ('D', 'Dry mucous membranes', 'Decreased urine output, except in diabetes insipidus')], None, 'red'),
  'Both sodium disorders cause confusion and seizures. Thirst and dryness separate high sodium from low sodium.', R['hyperna'])
q('Causes of hypernatremia', 'etiology',
  ('The nurse is identifying clients with an increased risk of hypernatremia.', 'Which of the following clients are at increased risk?'),
  [(Y, 'A client with diabetes insipidus who cannot reach water', 'Large volumes of dilute urine are lost and not replaced.'),
   (Y, 'A client in a coma with a fever', 'The loss of water is increased, and the client cannot drink.'),
   (Y, 'An infant fed with incorrectly mixed, concentrated formula', 'The sodium load is high for the amount of water.'),
   (Y, 'A client with severe hyperglycemia and polyuria', 'Osmotic diuresis removes more water than sodium.'),
   (N, 'A client with SIADH', 'Water is retained, and the risk is <b>hyponatremia</b>.'),
   (N, 'A client who drinks 10 L of water per day', 'The plasma is diluted, and the risk is <b>hyponatremia</b>.'),
   (N, 'A client with cirrhosis and ascites', 'Water retention usually causes <b>hyponatremia</b>.')],
  'Hypernatremia is less common than hyponatremia, because <b>thirst</b> is a strong defence. It usually needs two conditions: loss of water <b>and</b> no access to water or an impaired sensation of thirst.',
  F('nacause', 'Flow chart: hypernatremia from too little water intake or too much water loss', 'Two questions find the cause: Does water come in? Does water go out?')
  + P3('hnprev', 'Prevention of hypernatremia', 'Water offered regularly to clients who cannot ask or reach for it; correct preparation of infant formula', 'Sodium monitoring in clients with tube feeding, fever, brain injury or polyuria', 'Recognition of seizures and intracranial bleeding'),
  'Look for a client who loses water and cannot drink. One without the other rarely causes hypernatremia.', R['hyperna'])

# ------------------------------------------------------------------ 9
outcome('Hypokalemia and hyperkalemia')
q('Manifestations of hypokalemia', 'manifestations',
  ('The nurse is assessing a client with a serum potassium level of 2.4 mmol/L (reference range: 3.5–5.1 mmol/L).', 'Which of the following findings would be consistent with this result?'),
  [(Y, 'Weakness of the leg muscles', 'The muscle cells are hyperpolarized and respond poorly.'),
   (Y, 'Hypoactive bowel sounds and constipation', 'The smooth muscle of the bowel is affected. Paralytic ileus can develop.'),
   (Y, 'U waves on the electrocardiogram', 'Repolarization of the ventricles is delayed.'),
   (Y, 'Shallow respirations', 'Severe hypokalemia weakens the respiratory muscles.'),
   (Y, 'Polyuria', 'The kidneys lose the ability to concentrate urine.'),
   (N, 'Tall, peaked T waves', 'These are typical of <b>hyperkalemia</b>.'),
   (N, 'Carpopedal spasm as the hallmark', 'This is typical of <b>hypocalcemia</b>.')],
  'Potassium sets the resting potential of cells. When the extracellular potassium is low, the cell is <b>harder to excite</b>, so muscles become weak and slow. In the heart, arrhythmias occur, and the toxicity of digoxin increases.',
  KECG('First panel: the T wave is flat and a U wave follows.')
  + M('sixl', 'Hypokalemia: everything is LOW and SLOW', [('L', 'Lethargy', 'Fatigue, weakness'), ('O', 'Output of urine is high', 'Dilute polyuria'), ('W', 'Weak muscles', 'Legs first, then respiratory muscles'), ('S', 'Slow bowel', 'Constipation, ileus'), ('L', 'Low T wave', 'With U wave and ST depression'), ('O', 'Oxygen at risk', 'Shallow respirations'), ('W', 'Wild rhythm', 'Ventricular arrhythmias')], None, 'blue'),
  'Low potassium slows skeletal and smooth muscle. The exception is the heart, where extra beats appear.', R['hypok'])
q('Causes of hypokalemia', 'etiology',
  ('The nurse is reviewing clients with a risk of hypokalemia.', 'Which of the following conditions can cause hypokalemia?'),
  [(Y, 'Prolonged vomiting', 'The loss of volume stimulates aldosterone, and alkalosis promotes potassium loss in the urine.'),
   (Y, 'Chronic diarrhea', 'The stool contains much potassium.'),
   (Y, 'Use of a loop or thiazide diuretic', 'More sodium reaches the distal nephron, where it is exchanged for potassium.'),
   (Y, 'Primary hyperaldosteronism', 'Aldosterone promotes the excretion of potassium.'),
   (Y, 'Hypomagnesemia', 'The kidneys waste potassium when magnesium is low.'),
   (N, 'End-stage kidney disease', 'Potassium is <b>retained</b>.'),
   (N, 'Extensive crush injury', 'Damaged cells release potassium, which causes <b>hyperkalemia</b>.')],
  'Potassium can be low for three reasons: <b>lost</b> (bowel, kidney), <b>shifted into the cells</b> (insulin, alkalosis, beta-adrenergic stimulation) or <b>not eaten</b> (rarely the only cause).',
  T('kshift', 'Potassium moves between blood and cells', ['Into the cells (serum potassium falls)', 'Out of the cells (serum potassium rises)'], [['Insulin', 'Lack of insulin'], ['Alkalosis', 'Acidosis'], ['Beta-adrenergic stimulation (stress)', 'Beta-blockers'], ['Rapid cell growth', 'Cell death: burns, crush injury, tumour lysis']], 'About 98% of the body’s potassium is inside the cells. A small shift causes a large change in the blood.')
  + P3('hkprev', 'Prevention of hypokalemia', 'Potassium-rich foods (bananas, potatoes, legumes, tomatoes) for clients with normal kidneys; no misuse of laxatives', 'Potassium measurement in clients who take diuretics or have persistent vomiting or diarrhea', 'ECG in moderate or severe hypokalemia, to detect arrhythmias'),
  'Sort each condition: lost, shifted or not eaten. Destroyed cells and failed kidneys always mean high potassium.', R['hypok'])
q('Manifestations of hyperkalemia', 'manifestations',
  ('The nurse is caring for a client with hyperkalemia.', 'Which of the following statements about the manifestations are correct?'),
  [(Y, 'Muscle weakness can ascend from the legs to the trunk.', 'The cells stay partly depolarized and cannot fire again.'),
   (Y, 'Peaked T waves are an early sign on the electrocardiogram.', 'Repolarization is faster.'),
   (Y, 'Widening of the QRS complex warns of cardiac arrest.', 'Conduction slows, and the rhythm can change to ventricular fibrillation or asystole.'),
   (Y, 'The client may have no symptoms before an arrhythmia occurs.', 'Hyperkalemia is often silent until it is severe.'),
   (N, 'U waves are the typical finding on the electrocardiogram.', 'They are typical of <b>hypokalemia</b>.'),
   (N, 'A positive Chvostek sign is expected.', 'It suggests <b>hypocalcemia</b>.')],
  'A high extracellular potassium brings the resting potential closer to the threshold. The cells are <b>excited at first</b> (paresthesia, cramps, diarrhea) and then <b>cannot repolarize</b> (weakness, paralysis, bradycardia).',
  KECG('Third and fourth panels: first the T wave, then the P wave and the QRS complex.')
  + M('murder', 'Hyperkalemia: MURDER', [('M', 'Muscle weakness', 'Ascending'), ('U', 'Urine: oliguria or anuria', 'Kidney failure is the usual cause'), ('R', 'Respiratory weakness', 'Late'), ('D', 'Decreased cardiac contractility', 'Hypotension'), ('E', 'ECG changes', 'Peaked T, loss of P, wide QRS'), ('R', 'Reflexes', 'Increased early, absent late')], None, 'red'),
  'The heart decides the priority. In any potassium question, the ECG finding is the most dangerous one.', R['hyperk'])
q('Causes of hyperkalemia', 'etiology',
  ('The student nurse is studying the causes of hyperkalemia.', 'Which of the following statements are correct?'),
  [(Y, 'Kidney failure is the most common cause of sustained hyperkalemia.', 'Healthy kidneys can excrete a large potassium load.'),
   (Y, 'Rhabdomyolysis releases potassium from damaged muscle.', 'Tumour lysis syndrome and severe burns act in the same way.'),
   (Y, 'Adrenal insufficiency reduces the excretion of potassium.', 'Aldosterone is missing.'),
   (Y, 'A hemolyzed blood sample can give a falsely high result.', 'This is pseudohyperkalemia. Red blood cells break in the tube.'),
   (Y, 'In diabetic ketoacidosis, potassium moves out of the cells.', 'Insulin is missing. The serum level can be high although the total body potassium is low.'),
   (N, 'Insulin moves potassium from the cells into the blood.', 'Insulin moves potassium <b>into</b> the cells.'),
   (N, 'Loop diuretics reduce the excretion of potassium.', 'They <b>increase</b> it. Potassium-sparing diuretics, ACE inhibitors and NSAIDs can raise the level.')],
  'Potassium can be high for three reasons: <b>not excreted</b> (kidney, aldosterone), <b>released from cells</b> (shift, cell death) or <b>too much taken in</b> (salt substitutes, infusion), usually with poor kidney function.',
  T('hyperkc', 'Causes of hyperkalemia', ['Group', 'Examples'], [['Not excreted', 'Acute kidney injury, chronic kidney disease, adrenal insufficiency, potassium-sparing diuretics, ACE inhibitors'], ['Released from cells', 'Crush injury, burns, hemolysis, tumour lysis, acidosis, lack of insulin'], ['Too much intake', 'Salt substitutes with potassium chloride, rapid infusion, stored blood'], ['False result', 'Hemolyzed sample, long tourniquet time, fist clenching']])
  + P3('hyprev', 'Prevention of hyperkalemia', 'Avoidance of salt substitutes and NSAIDs in chronic kidney disease', 'Potassium measurement in kidney disease and in clients who take ACE inhibitors or potassium-sparing diuretics', 'ECG in clients with hyperkalemia, to detect conduction changes early'),
  'First exclude a false result, then think of the kidneys.', R['hyperk'])
q('Potassium on a rhythm strip', 'tests',
  ('The nurse is reviewing a rhythm strip of a client with acute kidney injury who missed a dialysis session.', 'Which of the following conclusions does the strip support?'),
  [(Y, 'The T waves are tall, narrow and peaked.', 'They are as high as the QRS complexes.'),
   (Y, 'The client may have hyperkalemia.', 'Peaked T waves with kidney failure are typical.'),
   (Y, 'The client is at risk of ventricular fibrillation or asystole.', 'Conduction slows further when potassium continues to rise.'),
   (N, 'The client has prominent U waves.', 'No extra wave follows the T wave. U waves suggest hypokalemia.'),
   (N, 'The strip shows atrial fibrillation.', 'The rhythm is regular, and a P wave comes before every QRS complex.'),
   (N, 'The strip proves that the potassium level is normal.', 'The ECG <b>cannot</b> exclude an imbalance, and this strip is not normal.')],
  'The T wave represents <b>repolarization</b>, which depends on potassium. The T wave becomes narrow and pointed, “like a tent”. If potassium rises further, the P wave disappears and the QRS complex widens.',
  STRIP(13, 'Marked rhythm strip with arrows to tall, peaked T waves', 'This strip: peaked T waves.') + STRIP(14, 'Marked rhythm strip with flat T waves and U waves', 'For comparison, hypokalemia: a flat T wave and a U wave.'),
  'Imagine potassium sitting under the T wave. Much potassium lifts it to a peak. Little potassium lets it go flat.', R['hyperk'], image='files/rationale/ecg-strip-13.svg')

# ------------------------------------------------------------------ 10
outcome('Hypocalcemia and hypercalcemia')
q('Manifestations of hypocalcemia', 'manifestations',
  ('The nurse is assessing a client 24 hours after a total thyroidectomy. The ionized calcium level is 0.92 mmol/L (reference range: 1.14–1.28 mmol/L).', 'Which of the following findings would be consistent with this result?'),
  [(Y, 'Tingling around the mouth and in the fingers', 'Paresthesia is usually the first symptom.'),
   (Y, 'Carpal spasm when a blood pressure cuff is inflated on the arm', 'This is a positive Trousseau sign.'),
   (Y, 'Twitching of the face when the facial nerve is tapped', 'This is a positive Chvostek sign.'),
   (Y, 'Stridor', 'Laryngospasm can close the airway.'),
   (Y, 'Prolonged QT interval', 'The plateau of the cardiac action potential is longer.'),
   (N, 'Decreased deep tendon reflexes', 'The reflexes are <b>increased</b>. Decreased reflexes suggest hypercalcemia.'),
   (N, 'Constipation with polyuria', 'These suggest <b>hypercalcemia</b>.')],
  'Calcium stabilizes the membranes of nerves and muscles. When it is low, sodium channels open too easily, and the cells fire <b>without a stimulus</b>. After thyroidectomy, the parathyroid glands may be injured or removed.',
  CAN('Follow the left column.') + CAQ('Right panel: the QT interval is long.')
  + M('cats', 'Hypocalcemia: CATS go numb', [('C', 'Convulsions', 'Seizures'), ('A', 'Arrhythmias', 'Long QT interval'), ('T', 'Tetany', 'Trousseau and Chvostek signs'), ('S', 'Spasm and stridor', 'Laryngospasm')], 'Numbness and tingling come first.', 'blue'),
  'Trousseau = Tourniquet (blood pressure cuff on the arm). Chvostek = Cheek.', R['hypoca'])
q('Causes of hypocalcemia', 'etiology',
  ('The student nurse is studying the causes and pathogenesis of hypocalcemia.', 'Which of the following statements are correct?'),
  [(Y, 'Hypoparathyroidism lowers the release of calcium from bone.', 'Parathyroid hormone (PTH) is missing, so the kidneys also lose calcium.'),
   (Y, 'In chronic kidney disease, less active vitamin D is produced.', 'The bowel absorbs less calcium, and the retained phosphate binds calcium.'),
   (Y, 'Hypomagnesemia can cause hypocalcemia.', 'Low magnesium reduces the release and the effect of PTH.'),
   (Y, 'In acute pancreatitis, calcium binds to fatty acids in the necrotic tissue.', 'Calcium soaps form (saponification).'),
   (N, 'Alkalosis increases the ionized calcium level.', 'Albumin binds more calcium, so the ionized level <b>falls</b>. This explains tetany in hyperventilation.'),
   (N, 'A low albumin level always causes tetany.', 'Only the <b>total</b> calcium is low. The ionized calcium, which is the active form, is normal.')],
  'About half of the serum calcium is <b>ionized</b> (active), and most of the rest is bound to albumin. PTH and active vitamin D raise the calcium level through the <b>bone, kidney and bowel</b>.',
  T('pth', 'What raises the calcium level?', ['Organ', 'Parathyroid hormone (PTH)', 'Active vitamin D'], [['Bone', 'Releases calcium and phosphate', 'Supports the release'], ['Kidney', 'Keeps calcium, excretes phosphate, activates vitamin D', 'Keeps calcium'], ['Bowel', 'Indirect, through vitamin D', 'Absorbs calcium']], 'Calcium and phosphate usually move in opposite directions.')
  + P3('caprev', 'Prevention of hypocalcemia', 'Enough calcium and vitamin D in the diet; vitamin D supplements for breastfed infants and for older adults', 'Calcium measurement after thyroid or parathyroid surgery, in kidney disease and in malabsorption', 'Early recognition of laryngospasm, seizures and a long QT interval'),
  'Ask which step fails: no PTH, no active vitamin D, no magnesium, or calcium that is bound.', R['hypoca'])
q('Manifestations of hypercalcemia', 'manifestations',
  ('The nurse is assessing a client with multiple myeloma. The total calcium level is 3.4 mmol/L (reference range: 2.12–2.52 mmol/L).', 'Which of the following findings would be consistent with this result?'),
  [(Y, 'Constipation', 'The smooth muscle of the bowel is less excitable.'),
   (Y, 'Muscle weakness with decreased reflexes', 'A high calcium level raises the threshold of nerve cells.'),
   (Y, 'Polyuria and thirst', 'Calcium reduces the effect of ADH on the kidney, and dehydration follows.'),
   (Y, 'Confusion and lethargy', 'The central nervous system is depressed.'),
   (N, 'Hyperactive reflexes with tetany', 'These suggest <b>hypocalcemia</b>.'),
   (N, 'Prolonged QT interval', 'The QT interval is <b>shortened</b>.'),
   (N, 'Diarrhea with abdominal cramps', 'These are more typical of hypocalcemia or hyperkalemia. Hypercalcemia <b>slows</b> the bowel.')],
  'Too much calcium makes nerves and muscles <b>slow</b>. Calcium also precipitates in the kidney and causes calculi. The loss of water through polyuria raises the calcium level further.',
  CAN('Follow the right column.') + CAQ('Left panel: the QT interval is short.')
  + T('stones8', 'Hypercalcemia: bones, stones, groans, thrones and psychiatric overtones', ['Word', 'Findings'], [['Bones', 'Bone pain, fractures'], ['Stones', 'Renal calculi, flank pain'], ['Groans', 'Nausea, constipation, abdominal pain'], ['Thrones', 'Polyuria'], ['Psychiatric overtones', 'Depression, confusion, stupor, coma']]),
  'High calcium = a sedative for nerves and muscles. Every option with excitement is incorrect.', R['hyperca'])
q('Causes of hypercalcemia', 'etiology',
  ('The nurse is reviewing the causes of hypercalcemia with a nursing student.', 'Which of the following statements should the nurse include?'),
  [(Y, 'Primary hyperparathyroidism is the most common cause in outpatients.', 'The source is usually a benign adenoma of one parathyroid gland.'),
   (Y, 'Cancer is a common cause in hospitalized clients.', 'Examples are lung, breast and kidney cancer, and multiple myeloma.'),
   (Y, 'Some tumours produce a peptide that acts like parathyroid hormone.', 'PTH-related peptide releases calcium from the bone.'),
   (Y, 'Prolonged immobility can contribute.', 'Bone without mechanical load releases calcium.'),
   (Y, 'Too much vitamin D can raise the calcium level.', 'The bowel absorbs more calcium.'),
   (N, 'Removal of the parathyroid glands is a typical cause.', 'It causes <b>hypocalcemia</b>.'),
   (N, 'Increased excretion of calcium by the kidneys is the usual mechanism.', 'The usual mechanism is <b>bone resorption</b>.')],
  'Two causes explain about 90% of cases: <b>primary hyperparathyroidism</b> and <b>malignancy</b>. In hyperparathyroidism, the rise is slow and often without symptoms. In malignancy, it is usually fast and severe.',
  T('hypercac', 'Two main causes', ['', 'Primary hyperparathyroidism', 'Malignancy'], [['Typical client', 'Female after menopause, outpatient', 'Hospitalized, advanced cancer'], ['Source', 'Adenoma of one gland', 'PTH-related peptide or bone metastases'], ['PTH level', 'High or inappropriately normal', 'Low'], ['Course', 'Slow, often silent', 'Fast, severe']], 'Prevention: safe doses of vitamin D and calcium supplements, mobility, adequate fluids, and calcium monitoring in clients with cancer.'),
  'Use the setting as a hint: outpatient = parathyroid, hospital = cancer.', R['hyperca'])

# ------------------------------------------------------------------ 11
outcome('Regulation of acid-base homeostasis')
q('Mechanisms that regulate the pH', 'pathogenesis',
  ('The student nurse is studying how the body keeps the pH of the blood within a narrow range.', 'Which of the following statements are correct?'),
  [(Y, 'Chemical buffers act within seconds.', 'They bind or release hydrogen ions immediately.'),
   (Y, 'The lungs regulate the amount of carbonic acid.', 'They change the excretion of carbon dioxide within minutes to hours.'),
   (Y, 'The kidneys excrete hydrogen ions and regenerate bicarbonate.', 'This takes hours to days, but it has a lasting effect.'),
   (Y, 'The ratio of bicarbonate to carbonic acid is normally about 20 to 1.', 'The ratio, and not the absolute amounts, decides the pH.'),
   (N, 'The lungs can excrete lactic acid and ketoacids.', 'The lungs excrete only <b>volatile</b> acid as carbon dioxide. The kidneys excrete metabolic acids.'),
   (N, 'A low pH means a low concentration of hydrogen ions.', 'A low pH means a <b>high</b> concentration of hydrogen ions.')],
  'Metabolism produces acid all the time. Three lines of defence protect the pH: <b>buffers</b> (bicarbonate, hemoglobin, proteins, phosphate), <b>lungs</b> and <b>kidneys</b>.',
  BAL('Kidneys control the left side. Lungs control the right side.') + TUB('For every hydrogen ion that leaves, one bicarbonate ion returns to the blood.'),
  'Link the speed with the organ: seconds = buffers, minutes = lungs, days = kidneys.', R['reg'])
q('Compensation', 'pathogenesis',
  ('The nurse is explaining compensation in acid-base disorders to a nursing student.', 'Which of the following statements should the nurse include?'),
  [(Y, 'In metabolic acidosis, the lungs compensate with hyperventilation.', 'Less carbon dioxide means less carbonic acid.'),
   (Y, 'In chronic respiratory acidosis, the kidneys retain bicarbonate.', 'Renal compensation needs about 3 to 5 days.'),
   (N, 'In metabolic alkalosis, the client compensates with rapid, deep breathing.', 'The client breathes more <b>slowly or less deeply</b> and retains carbon dioxide. The need for oxygen limits this response.'),
   (Y, 'Compensation moves the pH toward normal but does not remove the cause.', 'The disorder persists until the cause is corrected.'),
   (N, 'Compensation usually makes the pH overshoot to the opposite side.', 'Compensation <b>never overshoots</b>. An overshoot suggests a second disorder.'),
   (N, 'The kidneys compensate for hyperventilation by retaining bicarbonate.', 'They <b>excrete</b> bicarbonate in respiratory alkalosis.')],
  'The system that is <b>not</b> the cause compensates. A respiratory disorder is compensated by the kidneys, and a metabolic disorder by the lungs. Compensation moves PCO₂ and bicarbonate in the <b>same direction</b>.',
  T('compens', 'Primary change and compensation', ['Disorder', 'pH', 'Primary change', 'Compensation'], [['Metabolic acidosis', '↓', 'HCO₃⁻ ↓', 'PCO₂ ↓ (hyperventilation)'], ['Metabolic alkalosis', '↑', 'HCO₃⁻ ↑', 'PCO₂ ↑ (hypoventilation)'], ['Respiratory acidosis', '↓', 'PCO₂ ↑', 'HCO₃⁻ ↑ (kidneys, days)'], ['Respiratory alkalosis', '↑', 'PCO₂ ↓', 'HCO₃⁻ ↓ (kidneys, days)']], 'The two arrows in each row always point in the same direction.')
  + BAL('Compensation restores the ratio, not the amounts.'),
  'Read the last two columns of the table. If one goes up, the other must go up as well.', R['dis'])

# ------------------------------------------------------------------ 12
outcome('Metabolic acidosis')
q('Manifestations of metabolic acidosis', 'manifestations',
  ('The nurse is assessing a client with severe metabolic acidosis due to diabetic ketoacidosis.', 'Which of the following findings would be consistent with this acid-base disorder?'),
  [(Y, 'Deep, rapid respirations', 'Kussmaul respirations remove carbon dioxide.'),
   (Y, 'Headache and drowsiness', 'Acidosis depresses the central nervous system.'),
   (Y, 'Nausea, vomiting and abdominal pain', 'These are common in severe acidosis.'),
   (Y, 'Hypotension', 'The heart contracts less strongly, and the vessels respond less to catecholamines.'),
   (N, 'Tingling fingers with carpopedal spasm', 'These suggest <b>alkalosis</b>, in which ionized calcium falls.'),
   (N, 'Slow, shallow respirations as compensation', 'This is the response to metabolic <b>alkalosis</b>.'),
   (N, 'Increased alertness and euphoria', 'Consciousness <b>decreases</b>. Stupor and coma can follow.')],
  'In metabolic acidosis, bicarbonate is low because <b>acid is gained</b> or <b>base is lost</b>. The low pH stimulates the respiratory centre. The deep respirations are a <b>compensation</b> and not a lung disease.',
  T('acidcns', 'Acidosis or alkalosis at the bedside', ['', 'Acidosis', 'Alkalosis'], [['Nervous system', 'Depressed: drowsiness, stupor, coma', 'Irritable: paresthesia, tetany, seizures'], ['Ionized calcium', 'Rises', 'Falls'], ['Potassium', 'Often high', 'Often low'], ['Heart', 'Weak contraction, arrhythmias', 'Arrhythmias'], ['Respirations in the metabolic form', 'Deep and rapid (Kussmaul)', 'Slow and shallow']], 'Memory aid: ACIDosis = the brain is Asleep. ALKalosis = the muscles are Alert.')
  + BAL('The left side loses weight: bicarbonate is used up or lost.'),
  'Kussmaul = the body blows off acid. In a client with diabetes, this is a sign of ketoacidosis.', R['macid'])
q('Causes of metabolic acidosis', 'etiology',
  ('The nurse is reviewing the results of a client with vomiting, polyuria and deep respirations.', 'Which of the following statements are correct?'),
  [(Y, 'The anion gap is increased.', 'Sodium minus chloride minus bicarbonate is 134 − 97 − 9 = 28, which is above the reference range.'),
   (Y, 'Ketoacidosis, lactic acidosis and kidney failure can cause this pattern.', 'Acids that are not measured accumulate.'),
   (Y, 'The low bicarbonate level shows that buffers have been used up.', 'Bicarbonate binds the surplus hydrogen ions.'),
   (N, 'Diarrhea is the most likely cause of this anion gap.', 'Diarrhea causes loss of bicarbonate with a <b>normal</b> anion gap, because chloride rises.'),
   (N, 'The results are typical of hyperventilation due to anxiety.', 'Anxiety causes respiratory alkalosis. The bicarbonate level would be nearly normal and the anion gap would not be high.')],
  'The anion gap separates two groups. A <b>high</b> gap means that an acid has been <b>added</b>. A <b>normal</b> gap means that bicarbonate has been <b>lost</b> (diarrhea, renal tubular acidosis).',
  M('mudpiles', 'High anion gap: MUDPILES', [('M', 'Methanol', ''), ('U', 'Uremia', 'Kidney failure'), ('D', 'Diabetic ketoacidosis', 'Also alcohol and starvation'), ('P', 'Propylene glycol', ''), ('I', 'Iron, isoniazid', ''), ('L', 'Lactic acidosis', 'Shock, sepsis, hypoxia'), ('E', 'Ethylene glycol', 'Antifreeze'), ('S', 'Salicylates', 'Acetylsalicylic acid overdose')], None, 'red')
  + P3('maprev', 'Prevention of metabolic acidosis', 'Education about type 1 diabetes and sick days; safe storage of antifreeze and medications', 'Ketone testing when the blood glucose is high; lactate measurement in suspected sepsis', 'Monitoring of bicarbonate in chronic kidney disease'),
  'Ask: was acid added, or was base lost? Diarrhea is the classic example of lost base.', R['macid'],
  tabs=[labs([('Sodium (Na)', '136–146 mmol/L', '134 mmol/L'), ('Chloride (Cl)', '98–107 mmol/L', '97 mmol/L'), ('Bicarbonate (HCO₃)', '21–32 mmol/L', '9 mmol/L'), ('Anion gap', '5–12 mmol/L', '28 mmol/L'), ('Glucose, random', '4.0–11.0 mmol/L', '29.6 mmol/L')])])

# ------------------------------------------------------------------ 13
outcome('Metabolic alkalosis')
q('Causes of metabolic alkalosis', 'etiology',
  ('The student nurse is studying the causes and pathogenesis of metabolic alkalosis.', 'Which of the following conditions can cause this disorder?'),
  [(Y, 'Persistent vomiting', 'Hydrochloric acid is lost with the gastric juice.'),
   (Y, 'Continuous nasogastric suction', 'It removes gastric acid in the same way.'),
   (Y, 'Use of loop or thiazide diuretics', 'The volume falls, aldosterone rises, and the kidneys excrete hydrogen ions and potassium.'),
   (Y, 'Excessive intake of bicarbonate antacids', 'Base is added to the blood.'),
   (Y, 'Primary hyperaldosteronism', 'Aldosterone promotes the excretion of hydrogen ions.'),
   (N, 'Severe diarrhea', 'Bowel fluid contains bicarbonate. Its loss causes metabolic <b>acidosis</b>.'),
   (N, 'Shock with lactic acid production', 'It causes metabolic <b>acidosis</b>.')],
  'Metabolic alkalosis starts with <b>loss of acid</b> or <b>gain of base</b>. It persists because the kidneys keep bicarbonate when volume, chloride or potassium is low.',
  F('malk', 'Flow chart: vomiting leads to loss of acid and volume, retention of bicarbonate, hypokalemia and hypoventilation', 'The low volume and the low potassium keep the alkalosis going.')
  + P3('mkprev', 'Prevention of metabolic alkalosis', 'Moderate use of antacids; early recognition of eating disorders with self-induced vomiting', 'Measurement of potassium, chloride and bicarbonate in clients with gastric suction or diuretics', 'Detection of arrhythmias that result from hypokalemia'),
  'Where does the fluid come from? Above the pylorus = acid is lost = alkalosis. Below it = base is lost = acidosis.', R['malk'])
q('Manifestations of metabolic alkalosis', 'manifestations',
  ('The nurse is assessing a client with severe metabolic alkalosis after several days of vomiting.', 'Which of the following findings would be consistent with this disorder?'),
  [(Y, 'Slow, shallow respirations', 'Hypoventilation retains carbon dioxide as compensation.'),
   (Y, 'Tingling in the fingers and toes', 'More calcium binds to albumin, and the ionized calcium falls.'),
   (Y, 'Muscle weakness with U waves on the electrocardiogram', 'Hypokalemia often accompanies metabolic alkalosis.'),
   (N, 'Kussmaul respirations', 'They are typical of metabolic <b>acidosis</b>.'),
   (N, 'A fruity odour of the breath', 'It suggests <b>ketoacidosis</b>.')],
  'The findings come from three sources: the <b>alkalosis</b> itself (paresthesia, tetany, confusion), the <b>hypokalemia</b> (weakness, arrhythmias) and the <b>volume deficit</b> (orthostatic hypotension).',
  T('malkman', 'Three sources of the findings', ['Source', 'Mechanism', 'Findings'], [['Alkalosis', 'Ionized calcium falls', 'Paresthesia, cramps, tetany, seizures'], ['Hypokalemia', 'Potassium enters the cells and is lost in the urine', 'Weakness, ileus, U waves, arrhythmias'], ['Volume deficit', 'Loss of gastric fluid', 'Tachycardia, orthostatic hypotension'], ['Compensation', 'Hypoventilation', 'Slow, shallow respirations, risk of hypoxemia']])
  + F('malk', 'Flow chart: vomiting leads to loss of acid and volume, retention of bicarbonate, hypokalemia and hypoventilation', 'The last row shows two consequences at the bedside.'),
  'Alkalosis behaves like hypocalcemia, with tingling and tetany. Look for hypokalemia as well.', R['malk'])

# ------------------------------------------------------------------ 14
outcome('Respiratory acidosis')
q('Manifestations of respiratory acidosis', 'manifestations',
  ('The nurse is assessing a client with acute respiratory acidosis.', 'Which of the following findings would be consistent with this disorder?'),
  [(Y, 'Headache', 'Carbon dioxide dilates the cerebral vessels, and the intracranial pressure rises.'),
   (Y, 'Increasing drowsiness', 'Carbon dioxide depresses the brain. Coma can follow (CO₂ narcosis).'),
   (Y, 'Flapping tremor of the outstretched hands', 'Asterixis is a sign of hypercapnia.'),
   (N, 'Light-headedness with tingling around the mouth', 'These suggest respiratory <b>alkalosis</b>.'),
   (N, 'A low partial pressure of carbon dioxide', 'The partial pressure is <b>high</b>, because ventilation is insufficient.')],
  'In respiratory acidosis, the lungs <b>do not remove enough carbon dioxide</b>. It crosses the blood-brain barrier quickly, so the manifestations are mainly neurological. In the chronic form, the kidneys retain bicarbonate, and the client may have only morning headache and daytime sleepiness.',
  VENT('Follow the left column.')
  + T('racute', 'Acute or chronic?', ['', 'Acute', 'Chronic'], [['Example', 'Opioid overdose, airway obstruction', 'COPD, obesity hypoventilation syndrome'], ['Bicarbonate', 'Nearly normal', 'High (renal compensation)'], ['pH', 'Very low', 'Slightly low'], ['Findings', 'Anxiety, drowsiness, coma', 'Morning headache, sleepiness, memory problems']]),
  'High CO₂ = vasodilation = headache, flushed skin, sleepiness. Low CO₂ = vasoconstriction = dizziness, tingling.', R['racid'])
q('Causes of respiratory acidosis', 'etiology',
  ('The nurse is identifying clients with an increased risk of respiratory acidosis.', 'Which of the following clients are at increased risk?'),
  [(Y, 'A client who has taken an overdose of an opioid', 'The respiratory centre is depressed.'),
   (Y, 'A client with Guillain-Barré syndrome and ascending paralysis', 'The diaphragm and the intercostal muscles become weak.'),
   (Y, 'A client with an exacerbation of COPD', 'Air is trapped, and gas exchange is impaired.'),
   (Y, 'A client with severe kyphoscoliosis', 'The chest wall cannot expand.'),
   (Y, 'A client with an asthma attack who is becoming exhausted', 'The respiratory muscles tire, and the PCO₂ rises. This is a sign of danger.'),
   (N, 'A client with a panic attack', 'Hyperventilation causes respiratory <b>alkalosis</b>.'),
   (N, 'A client with prolonged diarrhea', 'The loss of bicarbonate causes <b>metabolic</b> acidosis.')],
  'Every cause leads to <b>hypoventilation</b>. The problem can be in the <b>brain</b> (drive), the <b>nerves and muscles</b> (pump), the <b>chest wall</b> or the <b>airways and lungs</b>.',
  T('hypovent', 'Where does ventilation fail?', ['Level', 'Examples'], [['Brain: no drive', 'Opioids, sedatives, head injury, stroke'], ['Nerve and muscle: no pump', 'Guillain-Barré syndrome, myasthenia gravis, ALS, spinal cord injury'], ['Chest wall: no movement', 'Kyphoscoliosis, flail chest, severe obesity'], ['Airway and lung: no flow', 'COPD, severe asthma, aspiration, obstructive sleep apnea']])
  + P3('raprev', 'Prevention of respiratory acidosis', 'No smoking; safe opioid use and naloxone kits; influenza and pneumococcal vaccines in COPD', 'Monitoring of sedation and respiratory rate in clients who receive opioids; sleep study in suspected sleep apnea', 'Avoidance of too much oxygen in chronic hypercapnia (target SpO₂ 88% to 92%)'),
  'A tired client with asthma and a “normal” or rising PCO₂ is getting worse, not better.', R['racid'])

# ------------------------------------------------------------------ 15
outcome('Respiratory alkalosis')
q('Manifestations of respiratory alkalosis', 'manifestations',
  ('The nurse is assessing a client with acute respiratory alkalosis due to a panic attack.', 'Which of the following findings would be consistent with this disorder?'),
  [(Y, 'Light-headedness', 'A low carbon dioxide level constricts the cerebral vessels.'),
   (Y, 'Tingling around the mouth and in the hands', 'The ionized calcium level falls.'),
   (Y, 'Carpopedal spasm', 'This is tetany due to low ionized calcium.'),
   (Y, 'Rapid, deep respirations', 'Hyperventilation is the cause of the disorder and not a compensation.'),
   (N, 'Warm, flushed skin with asterixis', 'These suggest <b>hypercapnia</b>.'),
   (N, 'Bradypnea with pinpoint pupils', 'These suggest opioid toxicity, which causes respiratory <b>acidosis</b>.'),
   (N, 'Decreased neuromuscular excitability', 'The excitability is <b>increased</b>.')],
  'In respiratory alkalosis, the lungs <b>remove too much carbon dioxide</b>. Cerebral blood flow falls, and nerves become excitable. The chronic form usually causes no symptoms, because the kidneys excrete bicarbonate.',
  VENT('Follow the right column.')
  + M('tingle', 'Respiratory alkalosis: TINGLE', [('T', 'Tachypnea', 'The cause'), ('I', 'Ionized calcium falls', 'Albumin binds more calcium'), ('N', 'Numbness', 'Mouth, fingers'), ('G', 'Giddiness', 'Cerebral vasoconstriction'), ('L', 'Low PCO₂', 'High pH'), ('E', 'Excitable muscles', 'Cramps, carpopedal spasm')], None, 'blue'),
  'Alkalosis of any kind lowers ionized calcium. Therefore, tingling and spasm fit every form of alkalosis.', R['ralk'])
q('Causes of respiratory alkalosis', 'etiology',
  ('The nurse is caring for a client with rapid breathing and respiratory alkalosis.', 'Which of the following conditions can cause this disorder?'),
  [(Y, 'Pulmonary embolism', 'Hypoxemia and receptors in the lung stimulate breathing.'),
   (Y, 'A recent ascent to high altitude', 'The low oxygen pressure increases ventilation.'),
   (Y, 'Early sepsis with fever', 'Endotoxins and fever stimulate the respiratory centre.'),
   (Y, 'Severe acute pain', 'Pain increases the respiratory rate.'),
   (Y, 'Early salicylate toxicity', 'Salicylates stimulate the respiratory centre directly. Metabolic acidosis follows.'),
   (N, 'Myasthenic crisis', 'Weak respiratory muscles cause respiratory <b>acidosis</b>.'),
   (N, 'Sedation with benzodiazepines', 'It causes hypoventilation and respiratory <b>acidosis</b>.')],
  'Every cause leads to <b>hyperventilation</b>. Anxiety is common, but it is a diagnosis of exclusion. <b>Hypoxemia, pulmonary embolism and sepsis</b> must be considered first.',
  T('hypervent', 'Why does the client hyperventilate?', ['Trigger', 'Examples'], [['Hypoxemia', 'Pneumonia, pulmonary embolism, high altitude, severe anemia'], ['Stimulation of the brain', 'Fever, sepsis, salicylates, head injury, pregnancy (progesterone)'], ['Emotion and pain', 'Panic attack, acute pain'], ['Ventilator', 'Rate or volume set too high']], 'Prevention: slow ascent to altitude, prevention of venous thromboembolism, control of pain and anxiety, and safe storage of acetylsalicylic acid.'),
  'Anxiety is a possible answer, but never the first assumption. Check the oxygen first.', R['ralk'])

# ------------------------------------------------------------------ 16
outcome('Interpretation of arterial blood gas values and expected compensation')
q('Matching blood gas results to disorders', 'tests',
  ('The nurse is reviewing the arterial blood gas results of four clients.', 'Which of the following interpretations are correct?'),
  [(Y, 'Client A has metabolic acidosis.', 'The pH and the bicarbonate are both low (equal direction = metabolic).'),
   (Y, 'Client B has respiratory alkalosis.', 'The pH is high and the PCO₂ is low (opposite direction = respiratory).'),
   (Y, 'Client C has respiratory acidosis.', 'The pH is low and the PCO₂ is high.'),
   (Y, 'Client D has metabolic alkalosis.', 'The pH and the bicarbonate are both high.'),
   (N, 'Client A shows no compensation.', 'The PCO₂ is low, because the client hyperventilates. This is respiratory <b>compensation</b>.'),
   (N, 'Client C has had this disorder for several weeks.', 'The bicarbonate is still within its range. The kidneys have <b>not yet</b> compensated, so the disorder is acute.')],
  'Read every blood gas in the same order: <b>pH, cause, compensation, oxygen</b>. The value that explains the pH names the disorder. The other value shows whether the body compensates.',
  ABG('Use the same four steps every time.')
  + T('rome', 'The four clients', ['Client', 'pH', 'PCO₂', 'HCO₃⁻', 'Interpretation'], [['A', '↓', '↓', '↓↓', 'Metabolic acidosis, partly compensated'], ['B', '↑', '↓↓', 'Normal', 'Respiratory alkalosis, uncompensated (acute)'], ['C', '↓', '↑↑', 'Normal', 'Respiratory acidosis, uncompensated (acute)'], ['D', '↑', '↑', '↑↑', 'Metabolic alkalosis, partly compensated']], RNG),
  'ROME: Respiratory Opposite, Metabolic Equal. Compare the arrow of the pH with the arrow of the PCO₂ and of the bicarbonate.', R['dis'],
  tabs=[trend(['Client A', 'Client B', 'Client C', 'Client D'], [(*PH, ['7.24', '7.55', '7.21', '7.50']), (*PC, ['24 mm Hg', '26 mm Hg', '70 mm Hg', '50 mm Hg']), (*HC, ['10 mmol/L', '22 mmol/L', '27 mmol/L', '38 mmol/L'])])])
q('Chronic respiratory acidosis and compensation', 'tests',
  ('The nurse is reviewing the arterial blood gas results of a client with long-standing COPD who feels as usual.', 'Which of the following conclusions are correct?'),
  [(Y, 'The client has respiratory acidosis.', 'The pH is low, and the PCO₂ is high.'),
   (Y, 'The kidneys have retained bicarbonate.', 'The bicarbonate is above its range, which shows metabolic compensation.'),
   (Y, 'The disorder is partly compensated.', 'The pH has moved toward normal but is still below the range.'),
   (Y, 'The disorder has probably been present for more than several days.', 'Renal compensation needs about 3 to 5 days.'),
   (N, 'The primary disorder is metabolic alkalosis.', 'The bicarbonate is high, but the pH is <b>low</b>. In primary alkalosis, the pH would be high.'),
   (N, 'The lungs are compensating for a problem of the kidneys.', 'The reverse is true: the <b>kidneys</b> compensate for the lungs.')],
  'The pH always points to the <b>primary</b> disorder. Here it is acidic, so the high PCO₂ is the cause and the high bicarbonate is the response.',
  T('partly', 'How far has compensation progressed?', ['Stage', 'pH', 'Other value'], [['Uncompensated', 'Abnormal', 'Normal'], ['Partly compensated', 'Abnormal', 'Abnormal, same direction as the primary change'], ['Fully compensated', 'Within the range (uncommon: consider a second disorder)', 'Abnormal, same direction as the primary change']], RNG)
  + ABG('Step 3 is the important one in this question.'),
  'When PCO₂ and bicarbonate are both high, the pH decides: low pH = the PCO₂ is the cause, high pH = the bicarbonate is the cause.', R['racid'],
  tabs=[labs([(*PH, '7.34'), (*PC, '58 mm Hg'), (*HC, '30 mmol/L'), ('PO₂, arterial blood', '83–116 mm Hg', '62 mm Hg')])])
write('NURS 1021', 8, 'Fluid, Electrolytes, and Acid-Base Imbalances', when='2027-01-02T23:00:00.000Z')
