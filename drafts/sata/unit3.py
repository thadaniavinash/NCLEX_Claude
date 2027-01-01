"""NURS 1021 Unit 3 (Respiratory Disorders): 30 SATA questions, two or so for each of the 15 learning outcomes. python3 drafts/sata/unit3.py -> set_1021_u3_sata.json"""
from satakit import *
import unit3_figs
unit3_figs.main()
P = 'pulmonary-disorders/'; PL = P + 'mediastinal-and-pleural-disorders/'; RF = 'critical-care-medicine/respiratory-failure-and-mechanical-ventilation/'; AB = 'nephrology/acid-base-regulation-and-disorders/'; PC = 'pediatrics/'
R = dict(hv=('Hyperventilation Syndrome', P + 'symptoms-of-pulmonary-disorders/hyperventilation-syndrome'), racid=('Respiratory Acidosis', AB + 'respiratory-acidosis'), ralk=('Respiratory Alkalosis', AB + 'respiratory-alkalosis'),
         ahrf=('Acute Hypoxemic Respiratory Failure and Acute Respiratory Distress Syndrome', RF + 'acute-hypoxemic-respiratory-failure-ahrf-including-acute-respiratory-distress-syndrome-ards'), vf=('Ventilatory Failure', RF + 'ventilatory-failure'),
         ptx=('Pneumothorax', PL + 'pneumothorax'), tptx=('Tension Pneumothorax', 'injuries-poisoning/thoracic-trauma/tension-pneumothorax'), pleff=('Pleural Effusion', PL + 'pleural-effusion'), ph=('Pulmonary Hypertension', P + 'pulmonary-hypertension/pulmonary-hypertension'),
         pe=('Pulmonary Embolism', P + 'pulmonary-embolism/pulmonary-embolism-pe'), copd=('Chronic Obstructive Pulmonary Disease', P + 'chronic-obstructive-pulmonary-disease-and-related-disorders/chronic-obstructive-pulmonary-disease-copd'),
         asthma=('Asthma', P + 'asthma-and-related-disorders/asthma'), abron=('Acute Bronchitis', P + 'acute-bronchitis/acute-bronchitis'), cf=('Cystic Fibrosis', PC + 'cystic-fibrosis-cf/cystic-fibrosis'), croup=('Croup', PC + 'respiratory-disorders-in-young-children/croup'),
         epi=('Epiglottitis', 'ear-nose-and-throat-disorders/oral-and-pharyngeal-disorders/epiglottitis'), cap=('Community-Acquired Pneumonia', P + 'pneumonia/community-acquired-pneumonia'), covid=('COVID-19', 'infectious-diseases/covid-19/covid-19'), tb=('Tuberculosis', 'infectious-diseases/mycobacteria/tuberculosis-tb'))
Y, N = True, False
PH, CO2, O2, HCO = ('pH, arterial blood', '7.38–7.46'), ('PCO₂, arterial blood', '32–45 mm Hg'), ('PO₂, arterial blood', '83–116 mm Hg'), ('Bicarbonate (HCO₃), arterial blood', '22–27 mmol/L')
def abg(ph, co2, o2, hco): return labs([(*PH, ph), (*CO2, f'{co2} mm Hg'), (*O2, f'{o2} mm Hg'), (*HCO, f'{hco} mmol/L')])
def T(name, title, head, rows, note=None): return fig(table('sata3-' + name, title, head, rows, note), '', '')
def CMP(name, title, cols, note=None): return fig(compare('sata3-' + name, title, cols, note), '', '')
def M(name, title, letters, note=None, col='blue'): return fig(mnemonic('sata3-' + name, title, letters, note, col), '', '')

# ------------------------------------------------------------------ 1
outcome('Hyperventilation and hypoventilation')
q('Manifestations of hyperventilation', 'manifestations',
  ('The nurse is assessing a client who has been hyperventilating for 30 minutes during an episode of acute anxiety.', 'Based on the laboratory results, which of the following findings would the nurse expect?'),
  [(Y, 'Tingling around the mouth and in the fingers', 'Alkalosis lowers the ionized calcium level, which makes the sensory nerves hyperexcitable (paresthesia).'),
   (Y, 'Light-headedness', 'A low PaCO₂ constricts the cerebral arteries and reduces blood flow to the brain.'),
   (Y, 'Carpopedal spasm', 'Low ionized calcium also makes the motor nerves hyperexcitable. This is a form of tetany.'),
   (N, 'Warm, flushed skin with a bounding pulse', 'Vasodilation is an effect of a <b>high</b> PaCO₂.'),
   (N, 'Increasing drowsiness with asterixis', 'These findings indicate CO₂ retention (hypercapnia) from hypoventilation.'),
   (N, 'Central cyanosis', 'The PaO₂ is within the reference range. Hyperventilation does not cause hypoxemia.')],
  'Rapid, deep breathing removes CO₂ faster than the body produces it. The PaCO₂ falls and the pH rises: <b>acute respiratory alkalosis</b>. The nervous system reacts first.',
  fig('sata3-hypervent', 'Flow chart from hyperventilation to a low PaCO₂, a high pH, cerebral vasoconstriction and low ionized calcium', 'The same loss of CO₂ explains both the light-headedness and the tingling.'),
  'Decide first whether the PaCO₂ is low or high. Low CO₂: tingling, twitching, tetany. High CO₂: sleepy, flushed, flapping.', R['hv'], tabs=[abg('7.52', 26, 106, 21)])
q('Causes of hypoventilation', 'etiology',
  ('The nurse is reviewing clients on a medical unit for the risk of hypoventilation and respiratory acidosis.', 'Which of the following conditions increase this risk?'),
  [(Y, 'Opioid toxicity', 'Opioids depress the respiratory centre in the medulla. Breathing becomes slow and shallow.'),
   (Y, 'Brainstem stroke', 'Damage to the medulla and pons impairs the drive to breathe.'),
   (Y, 'Myasthenic crisis', 'The drive is normal, but the diaphragm and intercostal muscles are too weak to respond.'),
   (Y, 'Severe obesity with daytime somnolence', 'The weight of the chest wall and abdomen limits lung expansion, and the response to CO₂ is blunted (obesity hypoventilation syndrome).'),
   (N, 'Diabetic ketoacidosis', 'Metabolic acidosis <b>stimulates</b> breathing. Deep, rapid Kussmaul respirations remove CO₂.'),
   (N, 'High fever', 'Fever raises the metabolic rate and the respiratory rate.'),
   (N, 'Recent arrival at a high altitude', 'Low inspired oxygen stimulates the chemoreceptors and causes <b>hyperventilation</b>.')],
  'Hypoventilation means that alveolar ventilation is too low to remove the CO₂ that the body produces. The PaCO₂ rises and the pH falls: <b>respiratory acidosis</b>.',
  T('hypovent', 'Where can breathing fail? Follow the signal from the brain to the alveolus', ['Level', 'Problem', 'Examples'], [['Brain', 'The drive is depressed', 'Opioid or sedative toxicity, brainstem stroke, head injury'], ['Nerve and muscle', 'The signal or the muscle is weak', 'Myasthenia gravis, Guillain-Barré syndrome, high spinal cord injury'], ['Chest wall', 'The chest cannot expand', 'Severe obesity, kyphoscoliosis, flail chest'], ['Airway and lung', 'Air cannot move out', 'Severe COPD, severe asthma, obstructive sleep apnea']], 'A problem at any level raises the PaCO₂.'),
  'Ask of each option: “Will this client breathe less, or more?” Acidosis, fever and altitude make a person breathe more.', R['racid'])

# ------------------------------------------------------------------ 2
outcome('Hypoxia, hypoxemia and acute respiratory failure')
q('Early manifestations of hypoxia', 'manifestations',
  ('The nurse is assessing a client who was admitted 2 hours ago with pneumonia.', 'Which of the following findings are <b>early</b> manifestations of hypoxia?'),
  [(Y, 'Restlessness', 'The brain is very sensitive to a lack of oxygen. A change in behaviour is often the first sign.'),
   (Y, 'Heart rate of 112 beats/min', 'Sympathetic stimulation raises the heart rate to deliver more oxygen to the tissues.'),
   (Y, 'Respiratory rate of 26 breaths/min', 'The peripheral chemoreceptors respond to a falling PaO₂ by stimulating ventilation.'),
   (N, 'Cyanosis of the lips and tongue', 'Central cyanosis is a <b>late</b> sign. It appears only when a large amount of hemoglobin has lost its oxygen.'),
   (N, 'Heart rate of 44 beats/min', 'Bradycardia is late. It indicates that the myocardium itself lacks oxygen and that cardiac arrest may follow.'),
   (N, 'No response to voice', 'Stupor and coma are late signs of severe cerebral hypoxia.')],
  '<b>Hypoxemia</b> is a low level of oxygen in the arterial blood. <b>Hypoxia</b> is a lack of oxygen in the tissues. The early findings are those of sympathetic compensation. The late findings show that compensation has failed.',
  fig('sata3-hypoxia', 'Flow chart of the early, later and late findings of hypoxia', 'From compensation to decompensation.'),
  'The stem says “early”. Early = fast and restless. Late = blue and slow.', R['ahrf'])
q('Manifestations of hypercapnic respiratory failure', 'manifestations',
  ('The nurse is assessing a client with severe chronic obstructive pulmonary disease (COPD) who has had increasing dyspnea for 2 days.', 'Based on the laboratory results, which of the following findings would the nurse expect from the change in the PaCO₂?'),
  [(Y, 'Headache', 'CO₂ dilates the cerebral arteries, which raises intracranial pressure.'),
   (Y, 'Drowsiness', 'CO₂ crosses the blood-brain barrier rapidly and depresses the brain (CO₂ narcosis).'),
   (Y, 'Flapping tremor of the outstretched hands', 'Asterixis is a sign of metabolic encephalopathy. It is seen in hypercapnia as well as in liver failure.'),
   (Y, 'Warm, flushed skin', 'CO₂ dilates the peripheral blood vessels.'),
   (N, 'Tingling around the mouth', 'Circumoral paresthesia accompanies a <b>low</b> PaCO₂ and alkalosis.'),
   (N, 'Carpopedal spasm', 'Tetany is a manifestation of acute alkalosis.'),
   (N, 'Deep, rapid Kussmaul respirations', 'Kussmaul respirations compensate for <b>metabolic</b> acidosis, such as diabetic ketoacidosis.')],
  'The pH is low and the PaCO₂ is very high: respiratory acidosis and <b>hypercapnic (type 2) respiratory failure</b>. The high bicarbonate level shows that the kidneys have been compensating for a long time.',
  T('types', 'Two types of acute respiratory failure', ['', 'Type 1: hypoxemic', 'Type 2: hypercapnic'], [['Arterial blood gas', 'PaO₂ below 60 mm Hg; PaCO₂ normal or low', 'PaCO₂ above 45 to 50 mm Hg with a pH below 7.35'], ['What fails', 'Gas exchange: “the lung”', 'Ventilation: “the pump”'], ['Causes', 'Pneumonia, ARDS, pulmonary edema, pulmonary embolism', 'COPD, severe asthma, opioid toxicity, myasthenia gravis'], ['Early findings', 'Restlessness, tachypnea, tachycardia', 'Headache, drowsiness, flushed skin, asterixis']], 'Both can be present at the same time, as in this client.')
  + fig('sata3-respfail', 'Flow chart from increased respiratory effort to CO₂ narcosis', 'How an exhausted client develops hypercapnia.'),
  'Two columns on your note board: LOW CO₂ excites, HIGH CO₂ sedates. Then sort each option.', R['vf'], tabs=[abg('7.24', 78, 52, 33)])

# ------------------------------------------------------------------ 3
outcome('Pneumothorax and tension pneumothorax')
q('Risk factors for primary spontaneous pneumothorax', 'etiology',
  ('The nurse is assessing a client with a <b>primary</b> spontaneous pneumothorax.', 'Which of the following risk factors would the nurse expect to find in the health history?'),
  [(Y, 'Tall, thin body build', 'In a tall chest, the pleural pressure is more negative at the apex. This favours the formation of subpleural blebs.'),
   (Y, 'Smoking of tobacco or cannabis', 'Smoke inflames the small airways and greatly increases the risk of a ruptured bleb.'),
   (Y, 'A sibling who had a spontaneous pneumothorax', 'Apical blebs can be inherited.'),
   (N, 'Advanced emphysema', 'A ruptured bulla in a diseased lung is a <b>secondary</b> spontaneous pneumothorax.'),
   (N, 'Cystic fibrosis', 'An underlying lung disease makes the pneumothorax secondary.'),
   (N, 'A rib fracture on the same side', 'This is a <b>traumatic</b> pneumothorax.'),
   (N, 'Insertion of a central venous catheter', 'This is an <b>iatrogenic</b> pneumothorax, a form of traumatic pneumothorax.')],
  'A primary spontaneous pneumothorax occurs <b>without known lung disease and without trauma</b>. A small apical bleb ruptures, often at rest, classically in tall, thin men in their teens or 20s.',
  T('ptxtypes', 'Types of pneumothorax', ['Type', 'Cause', 'Typical client'], [['Primary spontaneous', 'Rupture of an apical bleb, no known lung disease', 'Tall, thin man aged 15 to 30 who smokes'], ['Secondary spontaneous', 'Rupture in a diseased lung', 'COPD, cystic fibrosis, Pneumocystis pneumonia'], ['Traumatic', 'Blunt or penetrating injury, or a procedure', 'Rib fracture, stab wound, central line insertion, thoracentesis'], ['Tension', 'Any type in which air enters but cannot leave', 'Most common with positive-pressure ventilation']], 'Primary prevention: not smoking.'),
  'The word “primary” decides this question. If a disease or an injury explains the air, it is not primary.', R['ptx'])
q('Manifestations of pneumothorax', 'manifestations',
  ('The nurse is assessing a client with sudden dyspnea. A chest radiograph shows a large left-sided pneumothorax.', 'Which of the following findings would the nurse expect on the <b>left</b> side?'),
  [(Y, 'Decreased breath sounds', 'The collapsed lung moves little air, and the air in the pleural space blocks the sound.'),
   (Y, 'Hyperresonance to percussion', 'Air under the chest wall vibrates like a drum.'),
   (Y, 'Decreased tactile fremitus', 'Vibrations of the voice travel poorly through air.'),
   (Y, 'Sharp pain that increases with a deep breath', 'The parietal pleura is rich in pain fibres. Pain that worsens on inspiration is called pleuritic.'),
   (N, 'Dullness to percussion', 'Dullness indicates fluid or consolidation: pleural effusion or pneumonia.'),
   (N, 'Bronchial breath sounds', 'These are heard over consolidated lung, which conducts sound well.'),
   (N, 'Coarse crackles', 'Crackles come from fluid or secretions in the airways and alveoli, not from air in the pleural space.')],
  'The pressure in the pleural space is normally negative and holds the lung open. When air enters, the pressure is lost and the lung <b>recoils and collapses</b>.',
  fig('sata3-pleura', 'Chest with air in the left pleural space and a collapsed lung, beside a chest with fluid at the left base', 'Pneumothorax compared with pleural effusion.'),
  'Percuss in your mind. Air = drum (hyperresonant). Fluid or consolidation = solid (dull).', R['ptx'])
q('Progression to tension pneumothorax', 'manifestations',
  ('The nurse is assessing a client with a right-sided pneumothorax.', 'Which of the following findings indicate that a <b>tension</b> pneumothorax has developed?'),
  [(Y, 'Blood pressure of 78/50 mm Hg', 'The venae cavae are compressed, so venous return and cardiac output fall (obstructive shock).'),
   (Y, 'Distended jugular veins', 'Blood cannot enter the compressed right side of the heart. This sign may be absent in a client with hypovolemia.'),
   (Y, 'Trachea deviated to the left', 'The pressure pushes the mediastinum <b>away</b> from the affected side. This is a late sign.'),
   (N, 'Trachea deviated to the right', 'The trachea is pulled <b>toward</b> the affected side when volume is lost, as in atelectasis.'),
   (N, 'Decreased breath sounds on the right side', 'This is present in any right-sided pneumothorax and does not show progression.'),
   (N, 'Pleuritic chest pain on the right side', 'Pain occurs in a simple pneumothorax as well.')],
  'In a tension pneumothorax, the tissue acts as a <b>one-way valve</b>: air enters with each breath and cannot leave. The problem is no longer only in the lung. The circulation fails.',
  fig('sata3-tension', 'Chest with trapped air that pushes the trachea, heart and great veins to the opposite side', 'The pressure pushes everything to the opposite side.'),
  'All six options can occur in a chest disorder. Choose only those that show a failing <b>circulation</b> or a <b>shift</b>.', R['tptx'])

# ------------------------------------------------------------------ 4
outcome('Pleural effusion')
q('Manifestations of pleural effusion', 'manifestations',
  ('The nurse is assessing a client with a large right-sided pleural effusion.', 'Which of the following findings would the nurse expect over the <b>right</b> lower chest?'),
  [(Y, 'Dullness to percussion', 'Fluid does not vibrate, so the percussion note is dull.'),
   (Y, 'Decreased tactile fremitus', 'Fluid separates the lung from the chest wall and blocks the vibration of the voice.'),
   (Y, 'Diminished breath sounds', 'The compressed lung moves less air, and the fluid blocks the sound.'),
   (N, 'Hyperresonance to percussion', 'Hyperresonance indicates air: pneumothorax or emphysema.'),
   (N, 'Increased tactile fremitus', 'Fremitus is increased over <b>consolidation</b>, where the alveoli are filled but the bronchi are open.'),
   (N, 'Inspiratory stridor', 'Stridor indicates obstruction of the upper airway.'),
   (N, 'Loud expiratory wheezes', 'Wheezes indicate narrowed bronchi, as in asthma.')],
  'A pleural effusion is an accumulation of fluid <b>between the two pleural layers, outside the lung</b>. It compresses the lung from below and causes dyspnea. Pleuritic pain occurs when the pleura is inflamed.',
  T('chest', 'Dull on percussion: is it in the lung or outside it?', ['', 'Percussion', 'Breath sounds', 'Tactile fremitus'], [['Pleural effusion (outside)', 'Dull', 'Decreased', 'Decreased'], ['Lobar pneumonia (inside)', 'Dull', 'Bronchial, crackles', 'Increased'], ['Pneumothorax', 'Hyperresonant', 'Decreased', 'Decreased'], ['Emphysema', 'Hyperresonant', 'Decreased', 'Decreased on both sides']], 'Effusion and pneumonia are both dull. Fremitus separates them.')
  + fig('sata3-pleura', 'Chest with air in the left pleural space beside a chest with fluid at the left base', 'Fluid settles at the base. Air rises.'),
  'Look for opposite pairs: dull or hyperresonant, increased or decreased fremitus. Only one of each pair can be correct.', R['pleff'])
q('Causes of an exudative pleural effusion', 'etiology',
  ('The nurse is reviewing the results of a thoracentesis. The pleural fluid is an <b>exudate</b>.', 'Which of the following conditions could have caused this effusion?'),
  [(Y, 'Bacterial pneumonia', 'Inflammation of the adjacent pleura makes its capillaries permeable (parapneumonic effusion).'),
   (Y, 'Lung cancer', 'Tumour cells inflame the pleura and block the lymphatic vessels that drain it.'),
   (Y, 'Tuberculosis', 'The immune reaction to the bacilli in the pleura causes a fluid that is rich in protein and lymphocytes.'),
   (N, 'Heart failure', 'High hydrostatic pressure pushes out a fluid that is low in protein: a <b>transudate</b>. It is the most common cause of transudates.'),
   (N, 'Cirrhosis with ascites', 'Low albumin and ascites that passes through the diaphragm cause a transudate.'),
   (N, 'Nephrotic syndrome', 'Loss of albumin in the urine lowers the oncotic pressure: a transudate.')],
  'A <b>transudate</b> is caused by pressure: the capillary is healthy. An <b>exudate</b> is caused by inflammation or cancer: the capillary leaks protein and cells.',
  CMP('trans', 'Transudate or exudate?', [('Transudate', 'Pressure problem', 'blue', ['Clear, low in protein', 'Often in both pleural spaces', 'Heart failure, cirrhosis, nephrotic syndrome']), ('Exudate', 'Pleural problem', 'red', ['High in protein and LDH, may be cloudy', 'Often on one side', 'Pneumonia, cancer, tuberculosis, pulmonary embolism'])], 'Special fluids: pus = empyema, blood = hemothorax, lymph (milky) = chylothorax.'),
  'Link the first letters: <b>EX</b>udate = <b>EX</b>tra protein from infection or cancer. Transudate = transferred by pressure: heart, liver, kidney.', R['pleff'])

# ------------------------------------------------------------------ 5
outcome('Pulmonary hypertension')
q('Manifestations of pulmonary hypertension', 'manifestations',
  ('The nurse is assessing a client with advanced pulmonary arterial hypertension.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Dyspnea on exertion', 'The narrowed vessels cannot carry the extra blood flow that activity requires. This is usually the first symptom.'),
   (Y, 'Fatigue', 'Cardiac output does not increase enough to supply the muscles.'),
   (Y, 'Syncope while climbing stairs', 'The right ventricle cannot fill the left side of the heart, so blood flow to the brain falls. This indicates severe disease.'),
   (Y, 'Edema of both ankles', 'Right ventricular failure raises the venous pressure.'),
   (Y, 'A loud pulmonic component of the second heart sound', 'High pressure closes the pulmonic valve forcefully.'),
   (N, 'Pink, frothy sputum', 'Pulmonary edema comes from a failing <b>left</b> ventricle.'),
   (N, 'Inspiratory stridor', 'Stridor indicates obstruction of the upper airway.'),
   (N, 'Purulent sputum', 'Purulent sputum indicates an airway or lung infection.')],
  'Pulmonary hypertension is a <b>mean pulmonary artery pressure above 20 mm Hg at rest</b>. The right ventricle is a thin-walled pump for a low-pressure system. It hypertrophies, dilates and finally fails.',
  fig('sata3-ph', 'Flow chart from narrowed pulmonary arterioles to right ventricular failure', 'Why the findings are those of a failing right heart.')
  + T('phgroups', 'Five groups of causes', ['Group', 'Cause', 'Example'], [['1', 'Disease of the small pulmonary arteries', 'Idiopathic or hereditary, systemic sclerosis, HIV, methamphetamine'], ['2', 'Left-sided heart disease (most common)', 'Heart failure, mitral stenosis'], ['3', 'Lung disease or chronic hypoxemia', 'COPD, interstitial lung disease, sleep apnea'], ['4', 'Obstructed pulmonary arteries', 'Chronic thromboembolic disease'], ['5', 'Several or unclear mechanisms', 'Sickle cell disease, sarcoidosis']], 'Prevention is the prevention and early detection of the cause.'),
  'Translate the diagnosis: pulmonary hypertension = right-sided failure. Then reject everything that belongs to the left heart or to infection.', R['ph'])

# ------------------------------------------------------------------ 6
outcome('Pulmonary embolism')
q('Manifestations of pulmonary embolism', 'manifestations',
  ('The nurse is assessing a client who had a hip fracture 6 days ago and now has a suspected pulmonary embolism.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Dyspnea that began suddenly', 'An embolus obstructs the pulmonary artery within seconds. Sudden dyspnea is the most common symptom.'),
   (Y, 'Heart rate of 118 beats/min', 'Hypoxemia, pain and strain on the right ventricle stimulate the sympathetic nervous system.'),
   (Y, 'Sharp chest pain on inspiration', 'Pleuritic pain indicates that a small area of the lung near the pleura has infarcted.'),
   (Y, 'Swelling and tenderness of one calf', 'The source is usually a deep vein thrombosis (DVT) in the leg or pelvis.'),
   (N, 'Anteroposterior chest diameter equal to the transverse diameter', 'A barrel chest develops over years in emphysema.'),
   (N, 'Thick, green sputum', 'Purulent sputum suggests a bacterial infection. Hemoptysis may occur in pulmonary embolism.'),
   (N, 'Loud inspiratory stridor', 'The obstruction is in the blood vessels, not in the upper airway.')],
  'The embolus stops perfusion, but ventilation continues: <b>dead space</b>. The lung sounds may be normal although the client has severe dyspnea. A massive embolus causes syncope, hypotension and cardiac arrest.',
  fig('sata3-pe', 'Lungs with an embolus in the pulmonary artery and an area of infarction', 'A thrombus from the leg obstructs the pulmonary artery.')
  + fig('sata3-vq', 'Three alveoli: matched, shunt and dead space', 'Dead space (pulmonary embolism) compared with shunt (pneumonia, ARDS).'),
  'Sudden dyspnea + a reason to clot + clear lungs = think of pulmonary embolism.', R['pe'])
q('Risk factors for pulmonary embolism', 'prevention',
  ('The nurse is identifying clients who need measures for the primary prevention of venous thromboembolism.', 'Which of the following clients have an increased risk of pulmonary embolism?'),
  [(Y, 'A client who had a total hip arthroplasty 2 days ago', 'Surgery injures the vessels, activates coagulation and is followed by immobility: all three parts of the Virchow triad.'),
   (Y, 'A client who gave birth 10 days ago', 'Coagulation factors remain elevated for about 6 weeks after birth.'),
   (Y, 'A client with metastatic pancreatic cancer', 'Many tumours release procoagulant substances.'),
   (Y, 'A client with a factor V Leiden mutation', 'Factor V resists inactivation by protein C. This is the most common inherited thrombophilia.'),
   (N, 'A client with severe hemophilia A', 'A deficiency of factor VIII causes bleeding, not thrombosis.'),
   (N, 'A client with well-controlled asthma', 'Controlled asthma is not a recognized risk factor.'),
   (N, 'A client with immune thrombocytopenia and petechiae', 'The main risk is bleeding.'),
   (N, 'A client who walks 5 km every day', 'Activity of the calf muscles promotes venous return.')],
  'Most emboli start as a deep vein thrombosis. Prevention of pulmonary embolism is therefore <b>prevention of DVT</b>.',
  M('virchow', 'Virchow triad: why does a thrombus form in a vein?', [('S', 'Stasis', 'Bed rest, long travel, paralysis, heart failure'), ('H', 'Hypercoagulability', 'Cancer, pregnancy and postpartum period, estrogen, factor V Leiden'), ('E', 'Endothelial injury', 'Surgery, trauma, central venous catheter')], 'SHE: one part is enough for a risk. Two or three parts multiply it.', 'red'),
  'Test each client against the three parts of the Virchow triad. No part = not a risk.', R['pe'])

# ------------------------------------------------------------------ 7
outcome('Chronic obstructive pulmonary disease (COPD)')
q('Manifestations of emphysema', 'manifestations',
  ('The nurse is assessing a client with COPD in which emphysema is the main component.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Increased anteroposterior diameter of the chest', 'Trapped air hyperinflates the lungs and produces a barrel chest.'),
   (Y, 'Breathing through pursed lips', 'Clients do this spontaneously. The back pressure keeps the small airways open during expiration.'),
   (Y, 'Diminished breath sounds', 'Destroyed alveoli move little air, and hyperinflated lungs conduct sound poorly.'),
   (Y, 'Hyperresonance to percussion', 'The lungs contain too much air.'),
   (Y, 'Recent weight loss and a thin build', 'The work of breathing and systemic inflammation consume energy, and dyspnea limits eating.'),
   (N, 'Increased tactile fremitus', 'Fremitus is <b>decreased</b> over hyperinflated lungs. It is increased over consolidation.'),
   (N, 'Shortened expiratory phase', 'Expiration is <b>prolonged</b>, because the small airways collapse during expiration.'),
   (N, 'Inspiratory stridor', 'COPD affects the small airways and the alveoli, not the larynx.')],
  'In emphysema, elastase destroys the alveolar walls. The lung loses <b>surface area</b> for gas exchange and <b>elastic recoil</b> for expiration, so air is trapped.',
  fig('real-alveoli', 'Normal alveoli, pulmonary edema, consolidation and emphysema', 'Emphysema (lower right): a few large air spaces replace many small alveoli.'),
  'Every correct finding comes from one picture: a lung that is too full of air.', R['copd'])
q('Manifestations of chronic bronchitis with advanced COPD', 'manifestations',
  ('The nurse is assessing a client with COPD in which chronic bronchitis is the main component. The client has had severe hypoxemia for several years.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Productive cough on most days for 3 months in each of the past 2 years', 'This is the definition of chronic bronchitis.'),
   (Y, 'Hematocrit above the reference range', 'Chronic hypoxemia stimulates the kidneys to release erythropoietin (secondary polycythemia).'),
   (Y, 'Edema of both ankles', 'Hypoxemia constricts the pulmonary arterioles. The right ventricle fails: cor pulmonale.'),
   (Y, 'Bluish discolouration of the lips', 'Mucus and edema reduce ventilation of perfused alveoli, which causes hypoxemia and cyanosis.'),
   (N, 'Complete relief of the airflow obstruction between episodes', 'Obstruction that reverses fully is characteristic of <b>asthma</b>.'),
   (N, 'Cough that began 5 days ago with a sore throat', 'This is acute bronchitis.'),
   (N, 'Sweat with a high chloride concentration', 'This finding is diagnostic of cystic fibrosis.')],
  'Smoke enlarges the mucous glands, increases the goblet cells and destroys the cilia. Mucus remains in the airway and obstructs it. Years of hypoxemia then affect the <b>blood</b> (polycythemia) and the <b>right ventricle</b> (cor pulmonale).',
  fig('sata3-copd', 'Flow chart of the two ways in which inhaled smoke obstructs the airways', 'Chronic bronchitis and emphysema usually occur together.')
  + CMP('cbvse', 'Two components of COPD', [('Chronic bronchitis', 'Airway disease', 'blue', ['Defined by the history: productive cough', 'Mucus, inflamed walls, loss of cilia', 'Early hypoxemia, cyanosis, cor pulmonale']), ('Emphysema', 'Alveolar disease', 'amber', ['Defined by the structure: destroyed walls', 'Loss of recoil, air trapping', 'Barrel chest, pursed lips, weight loss'])], 'The old terms “blue bloater” and “pink puffer” describe the extremes. Most clients have features of both.'),
  'Follow the hypoxemia: low oxygen → more red blood cells, narrowed pulmonary vessels, right heart failure.', R['copd'])
q('Risk factors and primary prevention of COPD', 'prevention',
  ('The nurse is preparing a presentation on the primary prevention of COPD.', 'Which of the following risk factors should the nurse include?'),
  [(Y, 'Cigarette smoking', 'Smoking is the most important risk factor. Stopping at any age slows the loss of lung function.'),
   (Y, 'Occupational exposure to mineral dust', 'Dusts and chemical fumes cause chronic inflammation of the airways, also in people who do not smoke.'),
   (Y, 'Smoke from indoor cooking with wood or coal', 'Biomass smoke is a major cause of COPD worldwide.'),
   (Y, 'Alpha-1 antitrypsin deficiency', 'Without this protein, elastase digests the alveolar walls. Emphysema appears early, typically in the lower lobes.'),
   (N, 'High intake of dietary sodium', 'Sodium is related to hypertension, not to COPD.'),
   (N, 'Previous deep vein thrombosis', 'This is a risk factor for pulmonary embolism.'),
   (N, 'Carrying one copy of the sickle cell gene', 'Sickle cell trait is not a risk factor for COPD.')],
  'COPD develops when inhaled irritants reach susceptible lungs. An <b>imbalance between proteases and antiproteases</b> destroys lung tissue.',
  T('copdprev', 'Levels of prevention in COPD', ['Level', 'Goal', 'Examples'], [['Primary', 'Prevent the disease', 'Never smoking or vaping, respirators at work, clean cooking fuel'], ['Secondary', 'Detect it early', 'Spirometry in people who smoke and have a cough or dyspnea; testing for alpha-1 antitrypsin deficiency'], ['Tertiary', 'Limit its complications', 'Vaccination against influenza and pneumococcus, pulmonary rehabilitation']], 'Anti-trypsin = anti-elastase = protection of the alveolar wall.'),
  'Ask: “Does this reach the alveoli as smoke or dust, or does it remove their protection?” If neither, reject it.', R['copd'])

# ------------------------------------------------------------------ 8
outcome('Asthma')
q('Manifestations of an asthma exacerbation', 'manifestations',
  ('The nurse is assessing a client with a moderate exacerbation of asthma.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'High-pitched expiratory wheezes', 'Air vibrates in the narrowed bronchi. They narrow further during expiration.'),
   (Y, 'Chest tightness', 'Bronchospasm and air trapping cause this sensation.'),
   (Y, 'Prolonged expiration', 'Air leaves slowly through the narrowed airways.'),
   (Y, 'Cough that is worse at night', 'Airway tone and inflammation vary over the day and are worst in the early morning.'),
   (N, 'Clubbing of the fingers', 'Clubbing indicates a chronic disease such as cystic fibrosis, bronchiectasis or lung cancer.'),
   (N, 'Dullness over one lower lobe', 'Dullness suggests consolidation or effusion. In asthma, trapped air makes the chest hyperresonant.'),
   (N, 'Drooling with difficulty swallowing', 'These findings indicate epiglottitis.')],
  'Three changes narrow the airway: <b>bronchospasm, mucosal edema and mucus</b>. The obstruction is variable and usually reversible, which separates asthma from COPD.',
  fig('sata3-airway', 'Cross-sections of a normal airway and of an airway in a mild and in a severe exacerbation', 'The lumen becomes smaller as the exacerbation worsens.')
  + fig('sata3-asthma', 'Flow chart of the early and late phases of an asthma attack', 'Early phase: mast cells. Late phase: eosinophils.'),
  'Asthma is an <b>expiratory</b> problem: wheeze and long expiration. Inspiratory noise (stridor) points to the upper airway.', R['asthma'])
q('Triggers of asthma', 'prevention',
  ('The nurse is identifying the triggers of a client with asthma.', 'Which of the following exposures are recognized triggers of an exacerbation?'),
  [(Y, 'Cat dander', 'Inhaled allergens bind to immunoglobulin E (IgE) on mast cells.'),
   (Y, 'Ibuprofen', 'Aspirin and other nonsteroidal anti-inflammatory drugs (NSAIDs) shift arachidonic acid toward leukotrienes, which are potent bronchoconstrictors. The risk is highest in clients with nasal polyps.'),
   (Y, 'The common cold', 'Viral infections, especially with rhinovirus, are the most common trigger of severe exacerbations.'),
   (Y, 'Running outdoors in winter', 'Cold, dry air cools and dries the airway and stimulates mast cells.'),
   (Y, 'Second-hand tobacco smoke', 'Irritants cause bronchospasm without an allergic reaction.'),
   (N, 'A diet high in saturated fat', 'This is a risk factor for atherosclerosis.'),
   (N, 'Sitting still during a long flight', 'Immobility is a risk factor for venous thromboembolism.'),
   (N, 'A low intake of dietary iron', 'This leads to iron deficiency anemia.')],
  'Airways in asthma are <b>hyperresponsive</b>: they react to stimuli that do not affect other people. Avoiding personal triggers prevents exacerbations. <b>Atopy</b>, a genetic tendency to form IgE, is the strongest risk factor for the disease.',
  M('triggers', 'ASTHMA: common triggers', [('A', 'Allergens', 'Dust mites, animal dander, pollen, mould'), ('S', 'Sports', 'Exercise, above all in cold, dry air'), ('T', 'Temperature', 'Cold air, sudden changes in the weather'), ('H', 'Hazards at work', 'Flour, paint, cleaning products'), ('M', 'Microbes', 'Viral respiratory infections'), ('A', 'Aspirin and NSAIDs, air pollution', 'Also tobacco smoke')], None, 'teal'),
  'If the option does not reach the airway and is not an NSAID, it is probably a distractor.', R['asthma'])
q('Life-threatening asthma', 'manifestations',
  ('The nurse is reassessing a client with a severe exacerbation of asthma at 1000.', 'Based on the assessment and the laboratory results, which of the following findings indicate impending respiratory failure?'),
  [(Y, 'Wheezes that are no longer audible, with very faint breath sounds', 'A silent chest means that almost no air is moving.'),
   (Y, 'Rise in the PaCO₂ from 0800 to 1000', 'The PaCO₂ is low early in an attack because of hyperventilation. A normal or rising value means that the client is tiring.'),
   (Y, 'New drowsiness', 'Hypoxemia and CO₂ retention depress the brain.'),
   (N, 'Loud wheezes in all lung fields', 'Loud wheezes show that air is still moving.'),
   (N, 'Cough that wakes the client at night', 'Nocturnal cough shows poor control, not respiratory failure.'),
   (N, 'Ability to speak in full sentences', 'This shows that the client has sufficient respiratory reserve.')],
  'In severe asthma the lungs are hyperinflated and every breath is hard work. When the respiratory muscles <b>tire</b>, ventilation falls, CO₂ accumulates and the wheeze disappears.',
  T('asthmaabg', 'PaCO₂ tells the story of a severe attack', ['Stage', 'PaCO₂', 'What is happening'], [['Early', 'Low', 'The client hyperventilates and blows off CO₂'], ['Worsening', 'Normal', 'The client is tiring. “Normal” is a warning sign'], ['Respiratory failure', 'High', 'The muscles are exhausted']], 'A quiet, sleepy client with asthma is worse, not better.'),
  'On the NCLEX, a change toward “normal” can be bad news. Compare the trend, not one value.', R['asthma'],
  tabs=[trend(['0800', '1000'], [(*PH, ['7.48', '7.31']), (*CO2, ['30 mm Hg', '48 mm Hg']), (*O2, ['74 mm Hg', '56 mm Hg']), (*HCO, ['22 mmol/L', '24 mmol/L'])])])

# ------------------------------------------------------------------ 9
outcome('Acute bronchitis')
q('Manifestations of acute bronchitis', 'manifestations',
  ('The nurse is assessing a client with uncomplicated acute bronchitis.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Cough that has continued for 2 weeks after a cold', 'Inflamed bronchi remain sensitive. The cough usually lasts 2 to 3 weeks.'),
   (Y, 'Scattered wheezes', 'Inflammation and mucus narrow the bronchi. Wheezes and rhonchi may be heard.'),
   (N, 'Temperature of 39.8° C with shaking chills', 'High fever and rigors suggest pneumonia or influenza. Fever in acute bronchitis is absent or mild.'),
   (N, 'Increased tactile fremitus over the right lower lobe', 'This finding indicates consolidation: pneumonia.'),
   (N, 'SpO₂ of 86% on room air', 'The alveoli are not affected, so hypoxemia is not expected.'),
   (N, 'Productive cough for 3 months in each of the past 2 years', 'This is chronic bronchitis.')],
  'Acute bronchitis is an inflammation of the <b>tracheobronchial tree without pneumonia</b>. More than 95% of cases are viral and follow an upper respiratory infection. Yellow or green sputum does not prove a bacterial infection.',
  T('abron', 'Three causes of a cough', ['', 'Acute bronchitis', 'Pneumonia', 'Chronic bronchitis'], [['Duration', '2 to 3 weeks', 'Days', '3 months a year, 2 years in a row'], ['Location', 'Large airways', 'Alveoli', 'Airways'], ['Fever', 'None or mild', 'High, chills', 'None, unless there is an exacerbation'], ['Chest', 'Clear or scattered wheezes', 'Crackles and dullness over one area', 'Wheezes, prolonged expiration'], ['Cause', 'Virus', 'Bacteria or virus', 'Smoke']], 'Prevention: hand hygiene, not smoking, vaccination against influenza.'),
  'Ask: “airway or alveolus?” High fever, hypoxemia and focal findings belong to the alveolus.', R['abron'])

# ------------------------------------------------------------------ 10
outcome('Cystic fibrosis')
q('Manifestations of cystic fibrosis', 'manifestations',
  ('The nurse is assessing a 2-year-old child for manifestations of cystic fibrosis.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Bulky, oily, foul-smelling stools', 'Mucus blocks the pancreatic ducts. Without lipase, fat is not digested (steatorrhea).'),
   (Y, 'Parents who report that the child’s skin tastes salty', 'The sweat glands cannot reabsorb chloride, so sodium chloride remains in the sweat.'),
   (Y, 'Poor weight gain with a large appetite', 'The child eats well but does not absorb fat and protein.'),
   (Y, 'Three episodes of pneumonia in 1 year', 'Thick mucus traps bacteria such as <i>Staphylococcus aureus</i> and, later, <i>Pseudomonas aeruginosa</i>.'),
   (Y, 'History of meconium ileus at birth', 'Thick meconium obstructs the ileum. This is the earliest manifestation, in about 20% of affected newborns.'),
   (N, 'Sweat with a low chloride concentration', 'Sweat chloride is <b>high</b>: 60 mmol/L or more on two tests confirms the diagnosis.'),
   (N, 'Jaundice within 24 hours of birth', 'Early jaundice suggests hemolytic disease of the newborn.'),
   (N, 'Drooling with a muffled voice', 'These findings indicate epiglottitis.')],
  'The CFTR gene codes for a <b>chloride channel</b>. When the channel is defective, secretions lose water and become viscous in the lungs, pancreas and intestine. In the sweat glands the effect is the opposite: salt stays in the sweat.',
  fig('sa-f-cftr', 'Flow chart from the CFTR mutation to the lungs, pancreas and sweat glands', 'One defective channel, several organs.'),
  'Two rules explain nearly everything: mucus is too <b>thick</b>, sweat is too <b>salty</b>.', R['cf'])
q('Inheritance of cystic fibrosis', 'pathogenesis',
  ('The nurse is caring for a child with newly diagnosed cystic fibrosis. Both parents are healthy.', 'Which of the following statements about the inheritance of this disease are accurate?'),
  [(Y, 'Each parent carries one altered copy of the gene.', 'The disease is autosomal recessive. An affected child has received an altered copy from each parent.'),
   (Y, 'Each future pregnancy has a 25% chance of an affected child.', 'The risk is the same for every pregnancy and does not depend on the children already born.'),
   (N, 'The next three children will not be affected.', 'The chance of 1 in 4 is not a turn-taking rule.'),
   (N, 'Only sons can have the disease.', 'This describes X-linked recessive inheritance, as in hemophilia A. The CFTR gene is on chromosome 7.'),
   (N, 'The parents will develop mild disease in later life.', 'One normal copy of the gene is usually sufficient. Carriers are generally healthy.'),
   (N, 'Each future pregnancy has a 50% chance of an affected child.', 'The chance of having a child who is a <b>carrier</b> is 50%. A 50% chance of disease is typical of autosomal dominant inheritance.')],
  'Cystic fibrosis is <b>autosomal recessive</b>. Newborn screening in every Canadian province and territory detects most affected children before they have symptoms (secondary prevention).',
  T('punnett', 'Two carrier parents (F = normal gene, f = altered gene)', ['', 'F (parent 1)', 'f (parent 1)'], [['F (parent 2)', 'FF: unaffected, not a carrier', 'Ff: healthy carrier'], ['f (parent 2)', 'Ff: healthy carrier', 'ff: cystic fibrosis']], 'In each pregnancy: 25% unaffected, 50% carrier, 25% affected.'),
  'Draw the four boxes before you read the options. Be careful with “next child” statements: genes have no memory.', R['cf'])

# ------------------------------------------------------------------ 11
outcome('Acute respiratory distress syndrome (ARDS)')
q('Manifestations of ARDS', 'manifestations',
  ('The nurse is assessing a client who was admitted yesterday with sepsis. The client received 30% oxygen at 0800 and 80% oxygen at 1200.', 'Based on the laboratory results, the nurse suspects acute respiratory distress syndrome (ARDS). Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'PaO₂ that falls despite the higher oxygen concentration', 'Refractory hypoxemia is the hallmark. Blood passes flooded alveoli and never meets oxygen (shunt).'),
   (Y, 'Diffuse crackles in both lungs', 'Protein-rich fluid fills the alveoli throughout both lungs.'),
   (Y, 'Bilateral opacities on the chest radiograph', 'Widespread opacities in both lungs are a diagnostic criterion.'),
   (Y, 'Respiratory rate of 36 breaths/min', 'Hypoxemia and stiff lungs cause tachypnea. It explains the low PaCO₂ in the early stage.'),
   (N, 'Opacity limited to the right lower lobe', 'One affected lobe suggests lobar pneumonia, which can itself lead to ARDS.'),
   (N, 'Severe left ventricular failure as the explanation for the edema', 'This is <b>cardiogenic</b> pulmonary edema. In ARDS the edema is not explained by heart failure.'),
   (N, 'Hyperresonance with a tracheal shift', 'These findings indicate a tension pneumothorax.')],
  'Severe inflammation makes the <b>alveolar-capillary membrane</b> permeable. Fluid fills the alveoli, surfactant is lost and the alveoli collapse. The lungs become stiff. Onset is within 1 week of the cause.',
  fig('sata3-ards', 'Normal alveolus beside an alveolus in ARDS with a hyaline membrane and fluid', 'Leaking capillary, hyaline membrane, loss of surfactant.')
  + M('ards', 'ARDS: four features', [('A', 'Acute onset', 'Within 1 week of the cause'), ('R', 'Refractory hypoxemia', 'The PaO₂ stays low although more oxygen is given'), ('D', 'Diffuse bilateral opacities', 'Both lungs are affected'), ('S', 'Source is not the heart', 'Noncardiogenic pulmonary edema')], None, 'purple'),
  'Look at the two times in the table: more oxygen in, less oxygen in the blood. That pattern is ARDS until proven otherwise.', R['ahrf'],
  tabs=[trend(['0800', '1200'], [(*PH, ['7.49', '7.46']), (*CO2, ['29 mm Hg', '31 mm Hg']), (*O2, ['68 mm Hg', '54 mm Hg']), (*HCO, ['22 mmol/L', '22 mmol/L'])])])
q('Causes of ARDS', 'etiology',
  ('The nurse is reviewing clients in a critical care unit for the risk of ARDS.', 'Which of the following conditions are recognized causes?'),
  [(Y, 'Septic shock', 'Sepsis is the most common indirect cause. Inflammatory mediators reach the lungs through the blood.'),
   (Y, 'Aspiration of gastric contents', 'Acid injures the alveolar epithelium directly.'),
   (Y, 'Severe acute pancreatitis', 'Enzymes and cytokines enter the circulation and injure the pulmonary capillaries.'),
   (N, 'Chronic stable angina', 'Angina does not injure the alveolar-capillary membrane.'),
   (N, 'Acute heart failure after a myocardial infarction', 'The edema is caused by high pressure in the pulmonary veins. This is cardiogenic pulmonary edema.'),
   (N, 'Long-standing seasonal allergic rhinitis', 'The inflammation is limited to the nasal mucosa.')],
  'ARDS is never the first disease. It follows a <b>direct</b> injury to the lung or an <b>indirect</b> injury through the blood. Sepsis and pneumonia cause most cases.',
  CMP('ardscause', 'Two routes to the same injury', [('Direct: through the airway', None, 'blue', ['Pneumonia, including COVID-19', 'Aspiration of gastric contents', 'Near-drowning, smoke inhalation', 'Lung contusion']), ('Indirect: through the blood', None, 'red', ['Sepsis', 'Acute pancreatitis', 'Multiple trauma with shock', 'Multiple blood transfusions'])], 'Prevention is the early recognition of sepsis and the prevention of aspiration.'),
  'Look for severe, acute inflammation anywhere in the body. Chronic or mild conditions are distractors.', R['ahrf'])

# ------------------------------------------------------------------ 12
outcome('Upper respiratory tract infections')
q('Manifestations of croup', 'manifestations',
  ('The nurse is assessing an 18-month-old child with viral croup (laryngotracheobronchitis).', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Barking, seal-like cough', 'Edema of the larynx and trachea changes the sound of the cough.'),
   (Y, 'Hoarse voice', 'The vocal cords are inflamed.'),
   (Y, 'Harsh sound on inspiration', 'Inspiratory stridor comes from the narrowed area below the vocal cords.'),
   (Y, 'Runny nose for 2 days before the cough began', 'Croup usually follows an upper respiratory infection, most often with a parainfluenza virus.'),
   (N, 'Drooling with refusal to swallow', 'Drooling without a barking cough is the hallmark of <b>epiglottitis</b>.'),
   (N, 'Expiratory wheezes as the main finding', 'Wheezing indicates narrowing of the lower airways, as in bronchiolitis or asthma.'),
   (N, 'Cough that is worst at midday', 'Croup is typically worse at <b>night</b>.')],
  'Croup affects mainly children aged 6 months to 3 years. The <b>subglottic</b> airway is the narrowest part of a young child’s airway and is surrounded by a rigid ring of cartilage. A small amount of edema therefore causes severe obstruction.',
  fig('sata3-neck', 'Normal larynx, croup with edema below the vocal cords, and epiglottitis with a swollen epiglottis above them', 'Croup: below the vocal cords. Epiglottitis: above them.')
  + M('croup', 'The three S signs of croup', [('S', 'Seal-like cough', 'Barking'), ('S', 'Stridor', 'On inspiration'), ('S', 'Subglottic edema', 'The “steeple sign” on a radiograph')], None, 'blue'),
  'Listen to the options: a child who <b>barks</b> has croup, a child who <b>drools</b> has epiglottitis.', R['croup'])
q('Manifestations of epiglottitis', 'manifestations',
  ('The nurse is assessing a 4-year-old child in the emergency department.', 'Which of the following findings would be consistent with acute epiglottitis?'),
  [(Y, 'No vaccination against Haemophilus influenzae type b (Hib)', 'Hib was the main cause in children. The vaccine has made epiglottitis rare (primary prevention).'),
   (Y, 'Drooling', 'Swallowing is so painful that the child lets the saliva run out.'),
   (Y, 'Muffled voice', 'The swollen epiglottis lies above the vocal cords, so the voice is muffled, not hoarse.'),
   (Y, 'Sitting upright, leaning forward with the chin extended', 'The tripod position keeps the epiglottis away from the airway.'),
   (Y, 'High fever that began 6 hours ago', 'The onset is abrupt and the child looks severely ill.'),
   (N, 'Barking cough', 'A barking cough indicates croup. In epiglottitis, cough is usually absent.'),
   (N, 'Gradual onset over 3 days with a runny nose', 'This is typical of viral croup.'),
   (N, 'Comfortable breathing in the supine position', 'The supine position lets the epiglottis fall over the airway and worsens the obstruction.')],
  'Epiglottitis is a rapidly progressive infection of the <b>epiglottis and the surrounding tissue</b>. The airway can close completely within hours.',
  T('epi', 'Croup or epiglottitis?', ['', 'Croup', 'Epiglottitis'], [['Cause', 'Parainfluenza virus', 'Bacteria, for example Hib'], ['Age', '6 months to 3 years', 'Usually 2 to 8 years, also adults'], ['Onset', 'Gradual, 1 to 3 days', 'Abrupt, hours'], ['Fever', 'None or mild', 'High'], ['Cough and voice', 'Barking, hoarse', 'No cough, muffled'], ['Swallowing', 'Normal', 'Dysphagia, drooling'], ['Radiograph', 'Steeple sign', 'Thumb sign']], 'The location explains the difference: below or above the vocal cords.')
  + M('fourd', 'The four Ds of epiglottitis', [('D', 'Dysphagia', 'Pain on swallowing'), ('D', 'Drooling', 'Saliva is not swallowed'), ('D', 'Dysphonia', 'Muffled voice'), ('D', 'Distress', 'Tripod position, stridor')], None, 'red'),
  'Count the Ds. An option that describes a slow, mild or comfortable child does not fit.', R['epi'])

# ------------------------------------------------------------------ 13
outcome('Pneumonia')
q('Manifestations of lobar pneumonia', 'manifestations',
  ('The nurse is assessing a client with bacterial pneumonia of the right lower lobe.', 'Which of the following findings would the nurse expect over the affected area or in the history?'),
  [(Y, 'Crackles on inspiration', 'Alveoli that contain fluid open suddenly during inspiration.'),
   (Y, 'Increased tactile fremitus', 'Consolidated (solid) lung conducts vibration better than air does.'),
   (Y, 'Dullness to percussion', 'Exudate has replaced the air in the alveoli.'),
   (Y, 'Cough that produces rust-coloured sputum', 'Red blood cells leak into the alveoli. Rust-coloured sputum is typical of <i>Streptococcus pneumoniae</i>.'),
   (N, 'Hyperresonance to percussion', 'Hyperresonance indicates too much air: pneumothorax or emphysema.'),
   (N, 'Absent breath sounds with a tracheal shift', 'This indicates a tension pneumothorax. Bronchial breath sounds are typical of consolidation.'),
   (N, 'Bulky, oily stools', 'Steatorrhea indicates fat malabsorption, as in cystic fibrosis.')],
  'Bacteria reach the alveoli, usually by micro-aspiration. Neutrophils, fluid and fibrin fill the alveoli: <b>consolidation</b>. The blood that passes these alveoli is not oxygenated (shunt).',
  fig('real-alveoli', 'Normal alveoli, pulmonary edema, consolidation and emphysema', 'Consolidation (lower left): exudate and neutrophils replace the air.')
  + T('pneumage', 'Pneumonia may look different', ['Client', 'Typical presentation'], [['Adult', 'Fever, chills, productive cough, pleuritic pain, dyspnea'], ['Older adult', 'New confusion, falls, tachypnea, loss of appetite; fever and cough may be absent'], ['Infant', 'Irritability, poor feeding, nasal flaring, grunting'], ['“Atypical” pathogen, for example Mycoplasma', 'Gradual onset, dry cough, headache']], 'In an older adult, acute confusion may be the first sign.'),
  'Solid lung = dull, loud, vibrating (bronchial sounds, increased fremitus). Air = hollow and quiet.', R['cap'])
q('Primary prevention of pneumonia', 'prevention',
  ('The nurse is teaching a group of adults aged 65 years and older about the primary prevention of pneumonia.', 'Which of the following measures should the nurse include?'),
  [(Y, 'Vaccination against pneumococcus', 'It protects against invasive disease caused by Streptococcus pneumoniae, the most common bacterial cause.'),
   (Y, 'Vaccination against influenza every year', 'Influenza damages the respiratory epithelium and is often followed by bacterial pneumonia.'),
   (Y, 'Stopping smoking', 'Smoke destroys the cilia and weakens the alveolar macrophages.'),
   (N, 'Chest radiograph every year', 'A radiograph detects disease. It does not prevent pneumonia and is not recommended as screening.'),
   (N, 'Antibiotics at the first sign of a cold', 'Most colds are viral. Unnecessary antibiotics promote resistant bacteria.'),
   (N, 'Bed rest during the winter months', 'Immobility reduces lung expansion and clearance of secretions, which <b>increases</b> the risk.')],
  'Pneumonia develops when the <b>defences of the airway fail</b>, when a large amount of material is aspirated, or when the organism is very virulent. Primary prevention strengthens the defences.',
  T('pneumrisk', 'Which defence has failed?', ['Defence', 'Lost in', 'Result'], [['Cough and gag reflex', 'Stroke, decreased level of consciousness, alcohol intoxication', 'Aspiration pneumonia'], ['Cilia and mucus', 'Smoking, COPD, cystic fibrosis, viral infection', 'Bacteria remain in the airway'], ['Immune system', 'HIV, chemotherapy, corticosteroids, older age', 'Infection with unusual organisms, such as Pneumocystis jirovecii'], ['Natural barrier', 'Endotracheal tube', 'Ventilator-associated pneumonia']], None),
  'Primary prevention stops the disease before it starts. Cross out anything that only detects disease.', R['cap'])

# ------------------------------------------------------------------ 14
outcome('COVID-19')
q('Manifestations of COVID-19', 'manifestations',
  ('The nurse is assessing a client who had close contact with a person with COVID-19 three days ago.', 'Which of the following findings would be consistent with COVID-19?'),
  [(Y, 'Fever and chills', 'Cytokines raise the set point of the hypothalamus. Fever may be absent.'),
   (Y, 'New loss of smell or taste', 'The virus injures the supporting cells of the olfactory epithelium. This is a characteristic symptom, although it is less common with the recent variants.'),
   (Y, 'Sore throat and dry cough', 'The virus multiplies first in the upper airway.'),
   (Y, 'Muscle aches and fatigue', 'These are systemic effects of the immune response.'),
   (Y, 'Nausea and diarrhea', 'Intestinal cells also carry ACE2 receptors.'),
   (N, 'Night sweats and weight loss over the past 3 months', 'This chronic course suggests tuberculosis or a malignant disease.'),
   (N, 'Clubbing of the fingers', 'Clubbing develops over months to years in chronic lung disease.'),
   (N, 'Drooling with a muffled voice', 'These findings indicate epiglottitis.')],
  'SARS-CoV-2 enters cells through the <b>ACE2 receptor</b>, which is present in the respiratory tract, intestine, heart and blood vessels. This explains the wide range of manifestations. Infected people can transmit the virus <b>before they have symptoms</b>.',
  fig('sata3-covid', 'Flow chart from the ACE2 receptor to the viral phase, the inflammatory phase and the complications', 'Most people have a mild illness. Some develop severe inflammation and thrombosis.')
  + T('covidprev', 'COVID-19: risk and prevention', ['', 'Key points'], [['Transmission', 'Respiratory particles of all sizes at close range, and smaller aerosols that remain in indoor air'], ['Incubation', 'Usually 2 to 10 days; 2 to 4 days with the Omicron variant'], ['Higher risk of severe disease', 'Older age, immunocompromise, chronic heart, lung or kidney disease, diabetes, obesity, pregnancy'], ['Primary prevention', 'Vaccination (reduces severe disease), ventilation, masks, hand hygiene, staying home when ill']], 'Complications: ARDS, pulmonary embolism, myocarditis, post-COVID-19 condition.'),
  'Check the time course. An exposure 3 days ago cannot explain a finding that needs months to develop.', R['covid'])

# ------------------------------------------------------------------ 15
outcome('Pulmonary tuberculosis')
q('Manifestations of active pulmonary tuberculosis', 'manifestations',
  ('The nurse is assessing a client with suspected <b>active</b> pulmonary tuberculosis (TB).', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Cough for 5 weeks with blood-streaked sputum', 'Caseous necrosis erodes the bronchi and blood vessels. A cough of more than 2 to 3 weeks is typical.'),
   (Y, 'Night sweats that soak the bedding', 'Cytokines such as tumour necrosis factor disturb the regulation of temperature.'),
   (Y, 'Unintentional weight loss of 6 kg', 'Chronic inflammation increases the metabolic rate and reduces the appetite (“consumption”).'),
   (Y, 'Low-grade fever in the afternoon', 'The fever is mild and recurrent, because the bacilli multiply slowly.'),
   (N, 'Sudden high fever with chills and rust-coloured sputum', 'This acute onset suggests pneumococcal pneumonia.'),
   (N, 'Barrel chest with pursed-lip breathing', 'These findings indicate emphysema.'),
   (N, 'Wheezing that resolves within an hour', 'Reversible wheezing is typical of asthma.')],
  'In reactivated TB, the bacilli multiply in the <b>apex</b> of the lung, where the oxygen level is high. Granulomas break down and form cavities that open into the airways. The client can then transmit the infection through the air.',
  fig('sa-f-tb', 'Flow chart from inhaled droplet nuclei to a granuloma, latent infection or active disease', 'From inhalation to latent infection or active disease.'),
  'TB is slow: weeks of cough, sweats and weight loss. Anything that starts within hours is a distractor.', R['tb'])
q('Latent tuberculosis infection', 'pathogenesis',
  ('The nurse is caring for a client with latent tuberculosis infection.', 'Which of the following statements about this stage are accurate?'),
  [(Y, 'The client has no symptoms.', 'The immune system contains the bacilli within granulomas.'),
   (Y, 'The client cannot transmit the infection to others.', 'The bacilli are enclosed and are not present in the sputum.'),
   (Y, 'The tuberculin skin test or interferon-gamma release assay is usually positive.', 'Sensitized T lymphocytes react to TB antigens. These tests show infection, but not whether it is active.'),
   (Y, 'The infection can become active disease years later.', 'Living bacilli remain in the body. Reactivation is most likely within 2 years or when cellular immunity declines.'),
   (N, 'The chest radiograph shows a cavity in an upper lobe.', 'A cavity indicates <b>active</b> disease. In latent infection the radiograph is normal or shows an old scar.'),
   (N, 'The sputum culture grows Mycobacterium tuberculosis.', 'A positive culture proves active disease.'),
   (N, 'The bacilli have been eliminated from the body.', 'They are dormant but alive.')],
  'Most people who are infected with TB never develop the disease: the lifetime risk is about <b>5% to 15%</b>. The Canadian Tuberculosis Standards call this stage “TB infection”, as distinct from “TB disease”.',
  T('tbstage', 'Latent infection or active disease?', ['', 'Latent TB infection', 'Active TB disease'], [['Symptoms', 'None', 'Cough, night sweats, weight loss, fever'], ['Skin test or IGRA', 'Usually positive', 'Usually positive, but can be negative'], ['Chest radiograph', 'Normal or old scar', 'Infiltrate or cavity, often in the apex'], ['Sputum', 'Negative', 'Often positive'], ['Contagious', 'No', 'Yes, airborne']], 'Secondary prevention: testing of close contacts and of other people at high risk.')
  + M('tbrisk', 'Who reactivates? HIDES', [('H', 'HIV infection', 'The strongest risk factor'), ('I', 'Immunosuppression', 'Transplantation, TNF inhibitors, corticosteroids'), ('D', 'Diabetes and dialysis', 'T lymphocyte function is impaired'), ('E', 'Extremes of age, malnutrition', 'Cellular immunity is weak'), ('S', 'Silicosis and smoking', 'Alveolar macrophages are damaged')], 'The bacilli HIDE until immunity falls.', 'purple'),
  'Latent = asleep, locked in, not contagious. Any option that describes damage or spread belongs to active disease.', R['tb'])
write('NURS 1021', 3, 'Respiratory Disorders', when='2027-01-01T20:00:00.000Z')
