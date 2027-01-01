"""NURS 1021 Unit 6 (Gastrointestinal Disorders): 37 SATA questions on the 18 learning outcomes. python3 drafts/sata/unit6.py -> set_1021_u6_sata.json"""
from satakit import *
import unit6_figs
unit6_figs.main()
G, B = 'gastrointestinal-disorders/', 'hepatic-and-biliary-disorders/'; SY = G + 'symptoms-of-gastrointestinal-disorders/'; PU = G + 'gastritis-and-peptic-ulcer-disease/'; IB = G + 'inflammatory-bowel-disease-ibd/'; LV = B + 'approach-to-the-patient-with-liver-disease/'; BI = B + 'gallbladder-and-bile-duct-disorders/'
R = dict(pain=('Acute Abdominal Pain', G + 'acute-abdomen-and-surgical-gastroenterology/acute-abdominal-pain'), nv=('Nausea and Vomiting', SY + 'nausea-and-vomiting'), const=('Constipation', SY + 'constipation'), diar=('Diarrhea', SY + 'diarrhea'),
         dys=('Dysphagia', G + 'esophageal-and-swallowing-disorders/dysphagia'), gerd=('Gastroesophageal Reflux Disease (GERD)', G + 'esophageal-and-swallowing-disorders/gastroesophageal-reflux-disease-gerd'),
         eros=('Erosive Gastritis', PU + 'erosive-gastritis'), auto=('Autoimmune Metaplastic Atrophic Gastritis', PU + 'autoimmune-metaplastic-atrophic-gastritis'), hp=('Helicobacter pylori Infection', PU + 'helicobacter-pylori-infection'), pud=('Peptic Ulcer Disease', PU + 'peptic-ulcer-disease'),
         ge=('Overview of Gastroenteritis', G + 'gastroenteritis/overview-of-gastroenteritis'), cd=('Crohn Disease', IB + 'crohn-disease'), uc=('Ulcerative Colitis', IB + 'ulcerative-colitis'), ibs=('Irritable Bowel Syndrome (IBS)', G + 'irritable-bowel-syndrome-ibs/irritable-bowel-syndrome-ibs'),
         divs=('Colonic Diverticulosis', G + 'diverticular-disease/colonic-diverticulosis'), divt=('Colonic Diverticulitis', G + 'diverticular-disease/colonic-diverticulitis'), crc=('Colorectal Cancer', G + 'tumors-of-the-gastrointestinal-tract/colorectal-cancer'),
         chol=('Cholelithiasis', BI + 'cholelithiasis'), acc=('Acute Cholecystitis', BI + 'acute-cholecystitis'), ap=('Acute Pancreatitis', G + 'pancreatitis/acute-pancreatitis'), cp=('Chronic Pancreatitis', G + 'pancreatitis/chronic-pancreatitis'),
         jau=('Jaundice', LV + 'jaundice'), cir=('Cirrhosis', B + 'fibrosis-and-cirrhosis/cirrhosis'), port=('Portal Hypertension', LV + 'portal-hypertension'), asc=('Ascites', LV + 'ascites'), hep=('Overview of Acute Viral Hepatitis', B + 'hepatitis/overview-of-acute-viral-hepatitis'), hepc=('Hepatitis C, Acute', B + 'hepatitis/hepatitis-c-acute'))
Y, N = True, False
plain = lambda s: re.sub(r'</?b>', '', s) if s else s  # table cells and notes are plain text
def T(name, title, head, rows, note=None): return fig(table('sata6-' + name, title, head, [[plain(c) for c in r] for r in rows], plain(note)), '', '')
def M(name, title, letters, note=None, col='blue'): return fig(mnemonic('sata6-' + name, title, letters, note, col), '', '')
def F(name, alt, cap): return fig('sata6-' + name, alt, cap)
IBDF = lambda cap: F('ibd', 'Colon and cross-section of the bowel wall in Crohn disease, with patches of deep inflammation, and in ulcerative colitis, with continuous superficial inflammation', cap)
DIAR = lambda cap: F('diarrhea', 'Four panels of the intestinal epithelium: osmotic, secretory, exudative and motility diarrhea', cap)
DYS = lambda cap: F('dysph', 'Flow chart that separates oropharyngeal from esophageal dysphagia', cap)
GALL = lambda cap: F('gall', 'Liver, gallbladder, bile ducts, pancreas and duodenum with gallstones at four sites', cap)
JAU = lambda cap: F('jaund', 'Hemolysis in a vessel, a damaged liver, and a stone in the common bile duct', cap)
PANC = lambda cap: F('pancr', 'Swollen, hemorrhagic pancreas beside a shrunken pancreas with calcifications', cap)
CIRR = lambda cap: fig('real-cirrhosis', 'Nodular liver, distended portal vein, esophageal varices and an enlarged spleen', cap)
DIV = lambda cap: F('divert', 'Sigmoid colon with several pouches, one of them inflamed', cap)

# ------------------------------------------------------------------ 1
outcome('Causes of abdominal pain, nausea and vomiting, constipation, and diarrhea')
q('Location of abdominal pain', 'etiology',
  ('The nurse is assessing several clients who report acute abdominal pain.', 'Which of the following disorders match the usual location of the pain?'),
  [(Y, 'Acute cholecystitis: right upper quadrant, may radiate to the right scapula', 'The gallbladder lies under the liver. Irritation of the diaphragm is felt near the scapula or shoulder.'),
   (Y, 'Acute pancreatitis: epigastric region, radiates to the back', 'The pancreas lies behind the peritoneum, in front of the spine.'),
   (Y, 'Diverticulitis: left lower quadrant', 'Most diverticula form in the sigmoid colon.'),
   (Y, 'Appendicitis: around the umbilicus, then the right lower quadrant', 'Visceral pain is vague at first. It becomes localized when the parietal peritoneum is irritated.'),
   (N, 'Duodenal ulcer: suprapubic region', 'The pain of a peptic ulcer is <b>epigastric</b>.'),
   (N, 'Acute hepatitis: left lower quadrant', 'The liver lies in the <b>right upper</b> quadrant.'),
   (N, 'Splenic injury: right lower quadrant', 'The spleen lies in the <b>left upper</b> quadrant. The pain may be referred to the left shoulder (Kehr sign).')],
  '<b>Visceral</b> pain comes from a stretched or ischemic organ. It is dull and hard to localize. <b>Parietal</b> pain comes from an irritated peritoneum. It is sharp, localized and worse with movement.',
  F('quad', 'Abdominal organs divided into four quadrants with the disorders that cause pain in each', 'Name the organ under the quadrant, and then name its disorder.'),
  'Picture the organ first. An option that puts the pain far from the organ is usually wrong, unless it describes a known pattern of radiation.', R['pain'])
q('Causes and effects of vomiting', 'pathogenesis',
  ('The nurse is caring for a client who has vomited repeatedly for 2 days.', 'Which of the following statements about the causes and effects of vomiting are correct?'),
  [(Y, 'Prolonged vomiting can cause metabolic alkalosis.', 'Hydrochloric acid is lost with the gastric contents.'),
   (Y, 'Prolonged vomiting can cause hypokalemia.', 'Volume loss raises aldosterone, and the kidneys excrete potassium. Some potassium is also lost in the emesis.'),
   (Y, 'Vomitus that looks like coffee grounds suggests gastrointestinal bleeding.', 'Gastric acid changes hemoglobin to a dark brown pigment.'),
   (Y, 'Feculent vomitus suggests a bowel obstruction.', 'Intestinal contents collect above the blockage and flow backward.'),
   (N, 'Bilious vomitus shows that the obstruction is above the duodenum.', 'Bile enters in the duodenum. Green vomitus shows that the obstruction is <b>below</b> the entry of the bile duct.'),
   (N, 'Vomiting and regurgitation are the same process.', 'Regurgitation is effortless. Vomiting is the <b>forceful</b> contraction of the abdominal muscles and diaphragm.')],
  'The <b>vomiting centre</b> in the medulla receives signals from the bowel, the vestibular system, the cortex and the chemoreceptor trigger zone. This is why disorders outside the bowel, such as raised intracranial pressure, migraine or ketoacidosis, also cause vomiting.',
  T('vomit', 'What the vomitus suggests', ['Appearance', 'Meaning', 'Example'], [['Undigested food', 'Did not reach or leave the stomach', 'Achalasia, gastric outlet obstruction'], ['Green or yellow (bile)', 'Obstruction beyond the bile duct', 'Small bowel obstruction'], ['Bright red', 'Active upper gastrointestinal bleeding', 'Esophageal varices, arterial bleeding from an ulcer'], ['Coffee grounds', 'Blood altered by acid', 'Gastritis, slowly bleeding ulcer'], ['Brown, feculent odour', 'Obstruction low in the bowel', 'Distal small bowel obstruction']], 'Memory aid: vomiting loses acid = alkalosis. Diarrhea loses bicarbonate = acidosis.'),
  'Ask what is lost. Acid from the stomach leads to alkalosis; bicarbonate from the bowel leads to acidosis.', R['nv'])
q('Causes of constipation', 'etiology',
  ('The nurse is reviewing the health history of an 80-year-old client with constipation.', 'Which of the following factors can cause or contribute to constipation?'),
  [(Y, 'Low intake of fibre and fluids', 'The stool is small and dry, so it stimulates peristalsis poorly.'),
   (Y, 'Parkinson disease', 'The nerves that control the bowel are affected, and mobility is reduced.'),
   (Y, 'Hypothyroidism', 'A low metabolic rate slows the motility of the colon.'),
   (Y, 'Hypercalcemia', 'A high calcium level reduces the excitability of smooth muscle and nerves.'),
   (Y, 'A tumour in the descending colon', 'The lumen becomes narrower. Constipation of recent onset in an older adult is a warning sign.'),
   (N, 'Hyperthyroidism', 'This <b>increases</b> motility and causes frequent stools.'),
   (N, 'Lactose intolerance', 'Undigested lactose holds water in the bowel and causes osmotic <b>diarrhea</b>.')],
  'Constipation results from <b>slow transit</b>, <b>obstruction</b> or <b>difficult evacuation</b>. Immobility and a weaker urge to defecate add to the risk in older adults. Liquid stool can leak around a fecal impaction and look like diarrhea.',
  T('const', 'Causes of constipation', ['Mechanism', 'Examples'], [['Lifestyle', 'Low fibre, low fluid intake, immobility, ignoring the urge to defecate'], ['Obstruction', 'Colorectal cancer, stricture'], ['Neurological', 'Parkinson disease, multiple sclerosis, spinal cord injury'], ['Metabolic and endocrine', 'Hypothyroidism, hypercalcemia, hypokalemia, diabetes mellitus'], ['Medications', 'Opioids, anticholinergics, iron']])
  + T('constprev', 'Prevention', ['Level', 'Examples'], [['Primary', 'Fibre-rich foods, adequate fluids, regular physical activity'], ['Secondary', 'Monitoring of bowel movements in hospital and long-term care; investigation of a new change in bowel habits'], ['Tertiary', 'Prevention of fecal impaction in clients with a spinal cord injury']]),
  'Sort the options by speed: does the factor slow the bowel, block it or speed it up?', R['const'])

# ------------------------------------------------------------------ 2
outcome('Causes of dysphagia')
q('Oropharyngeal dysphagia', 'manifestations',
  ('The nurse is assessing a client who has difficulty swallowing after a stroke.', 'Which of the following findings would be consistent with <b>oropharyngeal</b> dysphagia?'),
  [(Y, 'Difficulty starting to swallow', 'The voluntary phase depends on the brain and the cranial nerves.'),
   (Y, 'Coughing or choking during meals', 'Food or fluid enters the larynx before the airway closes.'),
   (Y, 'Regurgitation of fluid through the nose', 'The soft palate does not close the nasopharynx.'),
   (Y, 'A wet, gurgling voice after drinking', 'Fluid remains on the vocal cords, which suggests aspiration.'),
   (Y, 'Repeated episodes of pneumonia', 'Material from the mouth is aspirated into the lungs.'),
   (N, 'Food that sticks behind the lower sternum', 'This describes <b>esophageal</b> dysphagia.'),
   (N, 'Retrosternal burning after a large meal', 'This describes pyrosis, the main symptom of gastroesophageal reflux.')],
  'Oropharyngeal dysphagia is a problem of <b>moving food from the mouth into the esophagus</b>. The usual causes are neurological or muscular. The main danger is aspiration.',
  DYS('The timing and the site of the difficulty show which step has failed.')
  + T('dysox', 'Causes of oropharyngeal dysphagia', ['Group', 'Examples'], [['Neurological', 'Stroke, Parkinson disease, multiple sclerosis, amyotrophic lateral sclerosis (ALS)'], ['Muscular', 'Myasthenia gravis, muscular dystrophy, polymyositis'], ['Structural', 'Head and neck cancer, Zenker diverticulum']]),
  'Trouble at the first second of the swallow = oropharyngeal. Trouble several seconds later, behind the sternum = esophageal.', R['dys'])
q('Esophageal dysphagia', 'etiology',
  ('The nurse is comparing the causes of esophageal dysphagia.', 'Which of the following statements are correct?'),
  [(Y, 'Dysphagia for solids only suggests a mechanical obstruction.', 'Liquids still pass through the narrow lumen.'),
   (Y, 'In achalasia, the lower esophageal sphincter does not relax.', 'Neurons of the myenteric plexus are lost. Peristalsis is also absent, and the esophagus dilates.'),
   (Y, 'Chronic reflux can lead to a peptic stricture.', 'Repeated injury heals with fibrosis, which narrows the lumen.'),
   (Y, 'Progressive dysphagia with weight loss suggests esophageal cancer.', 'The tumour narrows the lumen within weeks to months, first for solids and then for liquids.'),
   (N, 'Achalasia typically affects solids only.', 'It is a motility disorder, so it affects <b>solids and liquids</b>.'),
   (N, 'Dysphagia means that swallowing is painful.', 'Painful swallowing is <b>odynophagia</b>. Dysphagia is difficulty with swallowing.'),
   (N, 'Dysphagia is an expected change of healthy aging.', 'Dysphagia always needs an explanation, at any age.')],
  'In the esophagus, there are two kinds of failure: the <b>tube is narrow</b> (stricture, ring, tumour), or the <b>muscle does not move the food</b> (achalasia, esophageal spasm, systemic sclerosis).',
  DYS('Follow the blue side of the chart.')
  + T('dysterm', 'Words that are easily confused', ['Term', 'Meaning'], [['Dysphagia', 'Difficulty with swallowing'], ['Odynophagia', 'Pain with swallowing'], ['Pyrosis', 'Retrosternal burning (heartburn)'], ['Dyspepsia', 'Discomfort or burning in the epigastrium, early satiety'], ['Dysphasia', 'Impaired language, for example after a stroke']], 'Memory aid: dysphaGia = Gullet. DysphaSia = Speech.'),
  'Read “solids” and “liquids” with care. Solids only = a narrow tube. Both = a weak pump.', R['dys'])

# ------------------------------------------------------------------ 3
outcome('Gastroesophageal reflux disease')
q('Manifestations of GERD', 'manifestations',
  ('The nurse is assessing a client with gastroesophageal reflux disease (GERD).', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Retrosternal burning after meals', 'Pyrosis (heartburn) is the hallmark. Acid irritates the esophageal mucosa.'),
   (Y, 'Symptoms that are worse in the supine position', 'Gravity no longer keeps the gastric contents in the stomach.'),
   (Y, 'Chronic nocturnal cough', 'Acid reaches the larynx or triggers a vagal reflex in the airways.'),
   (Y, 'Hoarseness in the morning', 'Acid irritates the vocal cords during sleep.'),
   (N, 'Pain in the right upper quadrant on deep inspiration', 'This describes the Murphy sign of acute cholecystitis.'),
   (N, 'Diarrhea that contains mucus and blood', 'This suggests inflammation of the colon, such as ulcerative colitis.')],
  'In GERD, the lower esophageal sphincter is <b>incompetent</b> or relaxes at the wrong time. The esophagus has no thick mucous layer, so acid, pepsin and bile injure it.',
  fig('il-gerd', 'Gastroesophageal junction with acid that flows from the stomach into the esophagus', 'Typical symptoms arise in the esophagus. Cough, hoarseness and wheezing arise in the airway.')
  + T('gerdhrt', 'Esophageal or cardiac pain?', ['', 'GERD', 'Myocardial ischemia'], [['Quality', 'Burning', 'Pressure, tightness'], ['Trigger', 'Large meal, bending, supine position', 'Exertion, emotional stress'], ['Associated findings', 'Regurgitation, sour taste', 'Diaphoresis, dyspnea, pain in the arm or jaw']], 'The two can feel the same. Chest pain is considered cardiac until proven otherwise.'),
  'Choose findings of the esophagus <b>and</b> of the airway. Students often miss the cough and the hoarseness.', R['gerd'])
q('Risk factors and complications of GERD', 'etiology',
  ('The student nurse is studying the risk factors and complications of gastroesophageal reflux disease (GERD).', 'Which of the following statements are correct?'),
  [(Y, 'Obesity increases intra-abdominal pressure and promotes reflux.', 'The stomach is compressed, and its contents are pushed upward.'),
   (Y, 'Smoking and alcohol decrease the tone of the lower esophageal sphincter.', 'Smoking also reduces saliva, which normally neutralizes acid.'),
   (Y, 'In Barrett esophagus, columnar epithelium replaces squamous epithelium.', 'This is metaplasia, an adaptation to chronic acid injury.'),
   (Y, 'Long-standing reflux increases the risk of esophageal adenocarcinoma.', 'The sequence is metaplasia, dysplasia and then cancer.'),
   (N, 'GERD occurs because the lower esophageal sphincter does not relax.', 'This describes <b>achalasia</b>. In GERD, the sphincter relaxes too much or too often.'),
   (N, 'Helicobacter pylori infection is the main cause of GERD.', 'This organism is a main cause of <b>gastritis and peptic ulcers</b>.')],
  'Reflux occurs when the pressure below is higher than the barrier above. Anything that <b>raises gastric or abdominal pressure</b> or <b>lowers sphincter tone</b> increases the risk, including pregnancy, large meals and fatty foods.',
  F('barrett', 'Stomach and lower esophagus with red columnar mucosa above the junction', 'Barrett esophagus is a complication of long-standing reflux.')
  + T('gerdprev', 'Prevention of GERD and its complications', ['Level', 'Examples'], [['Primary', 'Healthy body weight, no smoking, small meals, no food shortly before bedtime'], ['Secondary', 'Investigation of dysphagia, bleeding or weight loss in a client with long-standing reflux'], ['Tertiary', 'Endoscopic surveillance of Barrett esophagus to detect dysplasia']]),
  'Opposites are common distractors: GERD = sphincter too loose; achalasia = sphincter too tight.', R['gerd'])

# ------------------------------------------------------------------ 4
outcome('Gastritis')
q('Acute erosive gastritis', 'etiology',
  ('The nurse is caring for several clients in the intensive care unit and on a medical unit.', 'Which of the following clients have an increased risk of <b>acute erosive</b> gastritis?'),
  [(Y, 'A client who takes ibuprofen every day for back pain', 'Nonsteroidal anti-inflammatory drugs (NSAIDs) reduce prostaglandins, which maintain mucus, bicarbonate and blood flow.'),
   (Y, 'A client with extensive burns', 'Low blood flow to the mucosa causes stress gastritis.'),
   (Y, 'A client in septic shock who is receiving mechanical ventilation', 'Hypoperfusion weakens the mucosal defence.'),
   (Y, 'A client who drinks large amounts of alcohol', 'Alcohol directly injures the mucosa.'),
   (N, 'A client with antibodies to parietal cells', 'This causes <b>chronic</b> atrophic gastritis.'),
   (N, 'A client with lactose intolerance', 'This is a deficiency of an enzyme in the small bowel. The stomach is not inflamed.'),
   (N, 'A client with diverticulosis', 'Diverticula affect the colon and do not increase the risk of gastritis.')],
  'The gastric mucosa is protected by <b>mucus, bicarbonate, prostaglandins and blood flow</b>. Erosive gastritis begins when one of these defences fails. Erosions can appear within 12 hours.',
  F('gastr', 'Flow chart that compares acute erosive gastritis with chronic gastritis', 'Left side: injury to the barrier within hours or days.')
  + T('gastprev', 'Prevention of acute gastritis', ['Level', 'Examples'], [['Primary', 'Avoidance of unnecessary NSAIDs, limited alcohol intake'], ['Secondary', 'Assessment of emesis, gastric aspirate and stool for blood in critically ill clients'], ['Tertiary', 'Avoidance of the causative agent after an episode']]),
  'Look for a sudden insult: NSAIDs, alcohol, shock, burns or trauma. Words such as “antibodies” point to a chronic disorder.', R['eros'])
q('Chronic gastritis', 'pathogenesis',
  ('The student nurse is studying chronic gastritis.', 'Which of the following statements are correct?'),
  [(Y, 'Helicobacter pylori is the most common cause.', 'The infection is often acquired in childhood and persists for decades.'),
   (Y, 'Autoimmune gastritis can lead to vitamin B₁₂ deficiency.', 'Parietal cells are destroyed, so intrinsic factor is not produced.'),
   (Y, 'Chronic gastritis increases the risk of gastric cancer.', 'Atrophy and intestinal metaplasia can progress to dysplasia.'),
   (Y, 'Loss of parietal cells decreases the secretion of acid.', 'The gastrin level rises as the body tries to compensate.'),
   (N, 'Neutrophils and erosions are the typical microscopic findings.', 'These are typical of <b>acute</b> gastritis. Lymphocytes and plasma cells dominate in chronic gastritis.'),
   (N, 'Autoimmune gastritis causes iron overload.', 'Low acid <b>reduces</b> the absorption of iron, so iron deficiency may occur.')],
  'Chronic gastritis is a slow <b>loss of glands</b>. H. pylori and autoimmune destruction of parietal cells are the two main mechanisms. Manifestations come from what is lost: acid and intrinsic factor.',
  F('gastr', 'Flow chart that compares acute erosive gastritis with chronic gastritis', 'Right side: loss of function over years.')
  + M('abgast', 'Chronic gastritis: A and B', [('A', 'Autoimmune', 'Antibodies to parietal cells, body of the stomach, pernicious anemia'), ('B', 'Bacterial', 'H. pylori, usually begins in the antrum, peptic ulcers')], None, 'purple'),
  'If parietal cells are lost, two products disappear: hydrochloric acid and intrinsic factor. Work out the effects from there.', R['auto'])

# ------------------------------------------------------------------ 5
outcome('Peptic ulcer disease')
q('Manifestations of a duodenal ulcer', 'manifestations',
  ('The nurse is assessing a client with a duodenal ulcer.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Gnawing or burning epigastric pain', 'Acid stimulates exposed nerve endings in the ulcer.'),
   (Y, 'Pain that appears 2 to 3 hours after a meal', 'Acid enters the duodenum when the food no longer buffers it.'),
   (Y, 'Pain that awakens the client at night', 'Acid secretion continues while the stomach is empty.'),
   (Y, 'Temporary relief of pain after eating', 'Food buffers the acid, and the pylorus closes.'),
   (Y, 'Black, tarry stools', 'Melena indicates bleeding. It is the most common type of complication.'),
   (N, 'Pain in the left lower quadrant that is relieved by defecation', 'This pattern suggests irritable bowel syndrome.'),
   (N, 'Greasy, foul-smelling stools that float', 'Steatorrhea suggests fat malabsorption, for example in chronic pancreatitis.')],
  'The classic pattern of a duodenal ulcer is <b>pain, food, relief</b>. The pattern of a gastric ulcer is less consistent, and food may make the pain worse. Many clients, above all older adults, have no pain until the ulcer bleeds.',
  fig('il-ulcer', 'Endoscopic view of a round ulcer with a pale base and a red margin', 'An eroded vessel in the base explains melena and hematemesis.')
  + T('gudu', 'Gastric or duodenal ulcer?', ['', 'Gastric ulcer', 'Duodenal ulcer'], [['Main problem', 'Weak mucosal defence', 'Excess acid'], ['Pain and food', 'Variable; food may aggravate it', 'Food relieves it; returns after 2 to 3 hours'], ['Night pain', 'Less common', 'Common'], ['Weight', 'May decrease', 'Stable or increased'], ['Cancer risk', 'Biopsy excludes gastric cancer', 'Rarely malignant']], 'Memory aid: Duodenal = Decreases with food. Gastric = Greater with food.'),
  'Link the time of the pain to the stomach: empty stomach = duodenal ulcer; full stomach = often a gastric ulcer.', R['pud'])
q('Etiology and pathogenesis of peptic ulcers', 'pathogenesis',
  ('The nurse is explaining the etiology and pathogenesis of peptic ulcer disease to a nursing student.', 'Which of the following statements should the nurse include?'),
  [(Y, 'Most peptic ulcers are caused by Helicobacter pylori or NSAIDs.', 'Both weaken the mucosal defence, and acid then injures the wall.'),
   (Y, 'Infection of the antrum increases the secretion of gastrin and acid.', 'The excess acid enters the duodenum and causes a duodenal ulcer.'),
   (Y, 'NSAIDs inhibit the synthesis of protective prostaglandins.', 'Mucus, bicarbonate and blood flow decrease.'),
   (Y, 'An ulcer extends through the muscularis mucosae.', 'A more superficial defect is an erosion.'),
   (N, 'Spicy food is the main cause of peptic ulcers.', 'Spicy food may cause discomfort, but it does not cause ulcers.'),
   (N, 'Duodenal ulcers often become malignant.', 'They are almost always benign. <b>Gastric</b> ulcers need a biopsy to exclude cancer.')],
  'A peptic ulcer forms when <b>attack</b> (acid, pepsin, H. pylori) is stronger than <b>defence</b> (mucus, bicarbonate, prostaglandins, blood flow, cell renewal).',
  F('hp', 'Flow chart: antral infection leads to duodenal ulcer, and infection of the body of the stomach leads to gastric ulcer and cancer', 'The site of the infection decides which ulcer develops.')
  + T('pudprev', 'Prevention of peptic ulcer disease', ['Level', 'Examples'], [['Primary', 'No smoking, avoidance of unnecessary NSAIDs, safe water and hand hygiene to limit the spread of H. pylori'], ['Secondary', 'Urea breath test or stool antigen test in a client with dyspepsia'], ['Tertiary', 'Test that confirms the eradication of H. pylori, to prevent a new ulcer']]),
  'Beliefs about spicy food and stress are classic distractors. Two causes lead the list: H. pylori and NSAIDs.', R['hp'])
q('Perforation of a peptic ulcer', 'manifestations',
  ('The nurse is caring for a client with a peptic ulcer. The nurse suspects a <b>perforation</b>.', 'Which of the following findings would be consistent with this complication?'),
  [(Y, 'Sudden, severe epigastric pain that spreads over the whole abdomen', 'Gastric contents spill into the peritoneal cavity.'),
   (Y, 'A rigid, boardlike abdomen', 'The muscles contract over the inflamed peritoneum.'),
   (Y, 'Pain in the shoulder', 'The irritated diaphragm shares nerve roots with the shoulder (referred pain).'),
   (Y, 'The client lies still with the knees flexed', 'Any movement stretches the peritoneum and increases the pain.'),
   (N, 'Loud, high-pitched bowel sounds', 'Peritonitis causes a paralytic ileus, so bowel sounds are <b>decreased or absent</b>.'),
   (N, 'Gradual relief of pain after a meal', 'This is the usual pattern of an uncomplicated duodenal ulcer.'),
   (N, 'Large-volume vomiting of food eaten several hours earlier', 'This suggests <b>gastric outlet obstruction</b>.')],
  'Perforation first causes a <b>chemical</b> peritonitis and then a <b>bacterial</b> peritonitis. Tachycardia and hypotension follow as fluid shifts into the peritoneal cavity.',
  F('wall', 'Three sections of the gastric wall: erosion, ulcer and perforation', 'The manifestations depend on the depth of the defect.')
  + F('ileus', 'Three loops of bowel: normal peristalsis, paralytic ileus and mechanical obstruction', 'Peritonitis causes the middle picture: the bowel does not contract, so bowel sounds are absent.')
  + T('pudcomp', 'Complications of peptic ulcer disease', ['Complication', 'Hallmark findings'], [['Hemorrhage', 'Hematemesis, coffee-ground emesis, melena, tachycardia, orthostatic hypotension'], ['Perforation', 'Sudden severe pain, rigid abdomen, free air under the diaphragm'], ['Penetration', 'Constant pain that radiates to the back (ulcer erodes into the pancreas)'], ['Gastric outlet obstruction', 'Early satiety, bloating, large-volume vomiting hours after meals']]),
  'Sudden + severe + rigid = perforation. The client with peritonitis lies still; the client with colic cannot find a comfortable position.', R['pud'])

# ------------------------------------------------------------------ 6
outcome('Dumping syndrome')
q('Dumping syndrome', 'manifestations',
  ('The nurse is assessing a client 20 minutes after a meal. The client had a partial gastrectomy 4 weeks ago.', 'Which of the following findings would be consistent with <b>early</b> dumping syndrome?'),
  [(Y, 'Abdominal cramps and distension', 'Hyperosmolar chyme draws water into the small bowel, which stretches.'),
   (Y, 'Diarrhea', 'The extra fluid and intestinal hormones increase motility.'),
   (Y, 'Tachycardia and palpitations', 'The plasma volume falls, and the sympathetic nervous system responds.'),
   (N, 'Hypoglycemia caused by excess insulin', 'This is the mechanism of <b>late</b> dumping, 1 to 3 hours after a meal.'),
   (N, 'Constipation with hard stools', 'Gastric emptying is too rapid, so diarrhea is expected.')],
  'Without a working pylorus or a large gastric reservoir, food enters the small bowel <b>too quickly</b>. Early dumping is a fluid shift. Late dumping is a fall in blood glucose.',
  F('dump', 'Flow chart of early dumping, with a fluid shift, and late dumping, with hypoglycemia', 'Use the time after the meal to choose the branch.')
  + T('dumprisk', 'Who is at risk, and what prevents it?', ['Question', 'Answer'], [['Who?', 'Clients after gastrectomy, gastric bypass or surgery on the pylorus or vagus nerve'], ['What triggers it?', 'Large meals, simple sugars, fluids taken with meals'], ['What helps to prevent it?', 'Small, frequent meals with protein and few simple sugars; fluids between meals']]),
  'The clock gives the answer. Minutes after the meal = water. Hours after the meal = glucose.', R['pud'])

# ------------------------------------------------------------------ 7
outcome('Gastroenteritis')
q('Viral and bacterial gastroenteritis', 'pathogenesis',
  ('The nurse is caring for a client with acute gastroenteritis.', 'Which of the following statements about gastroenteritis are correct?'),
  [(Y, 'Norovirus spreads by the fecal-oral route and causes outbreaks in closed settings.', 'Cruise ships, schools and long-term care homes are typical settings.'),
   (Y, 'Viral gastroenteritis usually causes watery diarrhea without blood.', 'The virus affects enterocytes of the small bowel and rarely causes ulcers.'),
   (Y, 'Fever with bloody diarrhea suggests an invasive bacterial infection.', 'Shigella, Salmonella and Campylobacter can invade and ulcerate the mucosa.'),
   (Y, 'Escherichia coli O157:H7 can lead to hemolytic-uremic syndrome.', 'Shiga toxin damages the endothelium: hemolytic anemia, thrombocytopenia and acute kidney injury.'),
   (N, 'Severe watery diarrhea usually causes metabolic alkalosis.', 'Stool contains bicarbonate, so its loss causes metabolic <b>acidosis</b>.'),
   (N, 'Most cases in adults are caused by bacteria.', '<b>Viruses</b> are the most common cause.'),
   (N, 'Vomiting that starts 2 hours after a meal is typical of norovirus.', 'This suggests a <b>toxin</b> already present in the food, such as that of Staphylococcus aureus. Norovirus needs 24 to 48 hours.')],
  'Organisms cause gastroenteritis in three ways: they <b>damage villi</b> (viruses), <b>release toxins</b> (S. aureus, Vibrio cholerae) or <b>invade the mucosa</b> (Shigella, Campylobacter).',
  T('georg', 'Organisms and typical sources', ['Organism', 'Source or setting', 'Typical finding'], [['Norovirus', 'Person to person, contaminated food', 'Sudden vomiting and watery diarrhea'], ['Rotavirus', 'Unvaccinated young children', 'Watery diarrhea, dehydration'], ['Staphylococcus aureus', 'Food kept at room temperature', 'Vomiting within hours'], ['Campylobacter, Salmonella', 'Undercooked poultry, eggs', 'Fever, possibly bloody diarrhea'], ['E. coli O157:H7', 'Undercooked ground beef, unpasteurized milk', 'Bloody diarrhea, hemolytic-uremic syndrome'], ['Clostridioides difficile', 'Recent antibiotics, hospital stay', 'Watery diarrhea, leukocytosis, colitis'], ['Giardia', 'Untreated lake or stream water', 'Bloating, greasy stools, may become chronic']])
  + T('geprev', 'Prevention of gastroenteritis', ['Level', 'Examples'], [['Primary', 'Rotavirus vaccine in infancy, hand hygiene with soap and water, safe food temperatures, pasteurized milk, safe water'], ['Secondary', 'Early recognition of dehydration, reporting of an outbreak'], ['Tertiary', 'Replacement of fluid and electrolytes to prevent shock and kidney injury']]),
  'Use the incubation time. Hours = a toxin in the food. One or two days = a virus or bacterium that first has to multiply.', R['ge'])

# ------------------------------------------------------------------ 8
outcome('Types of diarrhea')
q('Osmotic and secretory diarrhea', 'pathogenesis',
  ('The nurse is comparing the mechanisms of diarrhea.', 'Which of the following statements describe <b>osmotic</b> diarrhea?'),
  [(Y, 'Unabsorbed solutes hold water in the lumen of the bowel.', 'Water follows the solutes by osmosis.'),
   (Y, 'Lactose intolerance is an example.', 'Lactase is deficient, so lactose stays in the lumen.'),
   (Y, 'Large amounts of sorbitol in sugar-free gum can cause it.', 'The small bowel absorbs sorbitol poorly.'),
   (Y, 'It usually stops when the client fasts.', 'No new solute enters the bowel.'),
   (N, 'Fever and pus in the stool are typical findings.', 'These suggest <b>exudative</b> diarrhea. The mucosa is intact in osmotic diarrhea.'),
   (N, 'It continues at night and during fasting.', 'This is typical of <b>secretory</b> diarrhea, because the cells secrete fluid without food.'),
   (N, 'The toxin of Vibrio cholerae is the classic cause.', 'This toxin makes the cells secrete chloride and water: <b>secretory</b> diarrhea.')],
  'In osmotic diarrhea, something in the <b>lumen pulls</b> water. In secretory diarrhea, the <b>cells push</b> electrolytes and water into the lumen.',
  DIAR('Compare the first two panels: solute pulls, toxin pushes.')
  + T('osmsec', 'Osmotic or secretory?', ['', 'Osmotic', 'Secretory'], [['Cause', 'Unabsorbed solute', 'Toxin, hormone, bile acids'], ['Effect of fasting', 'Stops', 'Continues'], ['Stool volume', 'Moderate', 'Often very large'], ['Examples', 'Lactose intolerance, sorbitol, magnesium', 'Cholera, enterotoxigenic E. coli, hormone-secreting tumour']]),
  'Ask: what happens if the client stops eating? Diarrhea that stops is osmotic.', R['diar'])
q('Exudative and motility-related diarrhea', 'manifestations',
  ('The nurse is assessing a client with diarrhea.', 'Which of the following findings suggest an <b>exudative</b> (inflammatory) diarrhea?'),
  [(Y, 'Blood in the stool', 'The damaged mucosa bleeds.'),
   (Y, 'Mucus and pus in the stool', 'Leukocytes and protein leak through the injured epithelium.'),
   (Y, 'Fever', 'Inflammatory cytokines raise the set point of the hypothalamus.'),
   (Y, 'Tenesmus', 'The inflamed rectum causes a constant urge to defecate, although it is empty.'),
   (N, 'Very large volumes of clear, watery stool', 'This suggests <b>secretory</b> diarrhea, as in cholera.'),
   (N, 'Diarrhea that follows milk products only', 'This suggests osmotic diarrhea caused by lactose intolerance.'),
   (N, 'Frequent loose stools with heat intolerance, tremor and weight loss', 'This suggests hyperthyroidism, which causes diarrhea by <b>rapid transit</b>.')],
  'Exudative diarrhea means that the <b>mucosal barrier is broken</b>. Typical causes are ulcerative colitis, Crohn disease and invasive bacteria. In diarrhea caused by altered motility, the mucosa is intact, but there is no time to absorb water.',
  DIAR('Compare the third and fourth panels: broken barrier, rapid transit.')
  + T('diartype', 'Four types of diarrhea', ['Type', 'Mechanism', 'Examples'], [['Osmotic', 'Solute retains water', 'Lactose intolerance, sorbitol'], ['Secretory', 'Cells secrete fluid', 'Cholera, rotavirus'], ['Exudative', 'Inflamed mucosa leaks', 'Ulcerative colitis, Shigella'], ['Altered motility', 'Rapid transit', 'Hyperthyroidism, irritable bowel syndrome, after gastrectomy']]),
  'Blood, pus or fever = the mucosa is damaged = exudative. Clear water without fever points to another type.', R['diar'])

# ------------------------------------------------------------------ 9
outcome('Inflammatory bowel disease (Crohn disease, ulcerative colitis)')
q('Manifestations of ulcerative colitis', 'manifestations',
  ('The nurse is assessing a client during a flare of ulcerative colitis.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Bloody diarrhea with mucus', 'The ulcerated mucosa of the colon bleeds. This is the hallmark.'),
   (Y, 'Tenesmus and urgency', 'The rectum is almost always inflamed.'),
   (Y, 'Cramping in the lower abdomen before defecation', 'The inflamed colon contracts strongly.'),
   (N, 'Greasy, foul-smelling stools', 'Fat is digested and absorbed in the small bowel, which is not affected in ulcerative colitis.'),
   (Y, 'Painful, swollen joints', 'Arthritis is an extraintestinal manifestation of inflammatory bowel disease.'),
   (N, 'Perianal fistulas', 'Fistulas need transmural inflammation, which is typical of <b>Crohn disease</b>.'),
   (N, 'Vitamin B₁₂ deficiency due to ileal disease', 'Ulcerative colitis affects the colon. The terminal ileum is a typical site of <b>Crohn disease</b>.')],
  'Ulcerative colitis begins in the <b>rectum</b> and spreads proximally without gaps. It affects the mucosa and submucosa, so bleeding is prominent, but fistulas are not expected.',
  IBDF('Right side: inflammation continues from the rectum.')
  + T('uccomp', 'Complications of ulcerative colitis', ['Complication', 'Findings'], [['Toxic colitis (toxic megacolon)', 'Fever, tachycardia, distended and tender abdomen, fewer bowel sounds'], ['Perforation', 'Rigid abdomen, signs of sepsis'], ['Colorectal cancer', 'Risk rises with the duration and extent of the disease'], ['Hemorrhage', 'Hypotension, tachycardia, falling hemoglobin']]),
  'Think “rectum and red”: rectal urgency and red blood. Fistula, stricture or ileum belongs to Crohn disease.', R['uc'])
q('Manifestations of Crohn disease', 'manifestations',
  ('The nurse is assessing a client with Crohn disease of the terminal ileum.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Cramping pain in the right lower quadrant', 'The terminal ileum lies in this quadrant. The pain can mimic appendicitis.'),
   (Y, 'Chronic diarrhea without visible blood', 'The inflamed ileum absorbs less. Gross bleeding is unusual unless the colon is involved.'),
   (Y, 'Weight loss', 'Malabsorption, anorexia and inflammation reduce body mass.'),
   (Y, 'Numbness and tingling of the feet', 'Vitamin B₁₂ is absorbed in the terminal ileum. Its deficiency damages peripheral nerves.'),
   (Y, 'Drainage from an opening near the anus', 'This suggests a perianal fistula, a result of transmural inflammation.'),
   (N, 'Inflammation limited to the rectum', 'This describes ulcerative proctitis. Crohn disease often <b>spares</b> the rectum.'),
   (N, 'Continuous inflammation of the whole colon', 'This describes ulcerative colitis. Crohn disease has <b>skip areas</b>.')],
  'Crohn disease can affect any part of the tract from <b>mouth to anus</b>, most often the terminal ileum and the colon. The inflammation is <b>transmural</b>, which leads to fistulas, abscesses and strictures.',
  IBDF('Left side: patches of disease with normal bowel between them.')
  + M('crohnmn', 'Crohn disease: SKIP', [('S', 'Skip areas', 'Diseased segments between normal bowel'), ('K', 'Knobbly mucosa', 'Cobblestone appearance'), ('I', 'Ileum', 'Most common site: vitamin B₁₂ deficiency, pain in the right lower quadrant'), ('P', 'Penetrating', 'Transmural: fistula, abscess, stricture')], None, 'purple'),
  'The stem names the terminal ileum. Ask what the ileum absorbs (vitamin B₁₂, bile salts) and where it lies (right lower quadrant).', R['cd'])
q('Crohn disease and ulcerative colitis compared', 'pathogenesis',
  ('The student nurse is comparing the pathology of Crohn disease with that of ulcerative colitis.', 'Which of the following features are typical of <b>Crohn disease</b> and not of ulcerative colitis?'),
  [(Y, 'Transmural inflammation', 'All layers of the wall are affected.'),
   (Y, 'Noncaseating granulomas', 'They are not found in every client, but they strongly support the diagnosis.'),
   (Y, 'Skip areas', 'Diseased segments alternate with normal bowel.'),
   (Y, 'Strictures of the small bowel', 'Deep inflammation heals with fibrosis and narrows the lumen.'),
   (N, 'Involvement that begins in the rectum', 'This is typical of <b>ulcerative colitis</b>.'),
   (N, 'Periods of exacerbation and remission', '<b>Both</b> disorders follow this course.'),
   (N, 'Increased risk of colorectal cancer', 'The risk is increased in <b>both</b> disorders when the colon is affected.')],
  'In both disorders, a genetically susceptible person has an abnormal immune response to intestinal bacteria. The cause is not fully known, so there is <b>no proven primary prevention</b>. Smoking increases the risk and severity of Crohn disease.',
  T('ibdcomp', 'Crohn disease or ulcerative colitis?', ['', 'Crohn disease', 'Ulcerative colitis'], [['Site', 'Mouth to anus; ileum and colon', 'Colon; begins in the rectum'], ['Pattern', 'Skip areas', 'Continuous'], ['Depth', 'Transmural', 'Mucosa and submucosa'], ['Stool', 'Usually not grossly bloody', 'Bloody, with mucus'], ['Typical complications', 'Fistula, abscess, stricture, malabsorption', 'Toxic colitis, hemorrhage'], ['Colorectal cancer risk', 'Increased if the colon is affected', 'Increased']])
  + IBDF('Compare the thickness of the wall in the two cross-sections.'),
  'The stem says “and not of”. Delete the features that both disorders share, such as remissions and cancer risk.', R['cd'])

# ------------------------------------------------------------------ 10
outcome('Irritable bowel syndrome')
q('Irritable bowel syndrome', 'manifestations',
  ('The nurse is interviewing a 28-year-old client with irritable bowel syndrome (IBS).', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Recurrent abdominal pain that is related to defecation', 'This is the central criterion. The pain often improves after a bowel movement.'),
   (Y, 'Periods of diarrhea that alternate with constipation', 'The motility of the colon changes.'),
   (Y, 'Abdominal bloating', 'The client feels normal amounts of gas as discomfort (visceral hypersensitivity).'),
   (N, 'Blood in the stool', 'This is a <b>red flag</b>. It suggests inflammation, cancer or another organic disorder.'),
   (N, 'Diarrhea that awakens the client from sleep', 'This is also a red flag. Symptoms of IBS rarely disturb sleep.')],
  'IBS is a disorder of <b>gut-brain interaction</b>. The bowel works abnormally, but laboratory tests, imaging and biopsies are normal. It often begins in young adults and may follow an enteric infection.',
  F('ibs', 'Flow chart from triggers to visceral hypersensitivity and altered motility', 'The mucosa is normal, so findings of inflammation are absent.')
  + T('ibsibd', 'IBS or IBD?', ['', 'IBS', 'IBD'], [['Mucosa', 'Normal', 'Inflamed, ulcerated'], ['Blood in the stool', 'No', 'Common in ulcerative colitis'], ['Fever, weight loss', 'No', 'Possible'], ['Nocturnal diarrhea', 'Rare', 'Common in a flare'], ['Cancer risk', 'Not increased', 'Increased when the colon is affected']], 'Memory aid: the D in IBD stands for Disease that you can see. The S in IBS stands for Syndrome.'),
  'Blood, fever, weight loss, anemia and nocturnal symptoms never belong to IBS. Delete them first.', R['ibs'])

# ------------------------------------------------------------------ 11
outcome('Diverticular disease')
q('Diverticulosis', 'etiology',
  ('The student nurse is studying colonic diverticulosis.', 'Which of the following statements are correct?'),
  [(Y, 'Diverticula are pouches of mucosa and submucosa that protrude through the muscular layer.', 'They form at weak points, where blood vessels enter the wall.'),
   (Y, 'The sigmoid colon is the most common site in Western countries.', 'Its lumen is narrow, so the pressure is highest there.'),
   (Y, 'The prevalence increases with age.', 'About half of people aged 60 years and older have diverticula.'),
   (Y, 'It can cause sudden, painless rectal bleeding.', 'A vessel in the wall of the pouch ruptures. The bleeding can be heavy.'),
   (N, 'Nuts and seeds must be avoided because they block the pouches.', 'Studies show <b>no association</b> between nuts or seeds and diverticular disease.'),
   (N, 'Fever and leukocytosis are expected.', 'These findings suggest <b>diverticulitis</b>, in which a pouch is inflamed.')],
  'High pressure inside the colon pushes the mucosa through the muscle. Associated factors are <b>low fibre intake, red meat, obesity, physical inactivity, smoking and NSAIDs</b>.',
  DIV('Diverticulosis is an anatomical change. Diverticulitis is inflammation.')
  + T('divprev', 'Prevention of diverticular disease', ['Level', 'Examples'], [['Primary', 'Dietary fibre, regular physical activity, healthy weight, no smoking'], ['Secondary', 'Assessment of painless rectal bleeding, which also needs the exclusion of colorectal cancer'], ['Tertiary', 'Prevention of a new episode after diverticulitis, for example by avoiding NSAIDs']]),
  'Read the ending of the word: -osis = the pouches are present; -itis = a pouch is inflamed.', R['divs'])
q('Acute diverticulitis', 'manifestations',
  ('The nurse is assessing a 64-year-old client with acute diverticulitis of the sigmoid colon.', 'Which of the following findings would be consistent with this diagnosis or its complications?'),
  [(Y, 'Constant pain in the left lower quadrant', 'The inflamed sigmoid colon irritates the local peritoneum.'),
   (Y, 'Fever of 38.4° C', 'Inflammation and bacteria release pyrogens.'),
   (Y, 'A change in bowel habits', 'The inflamed segment causes constipation or diarrhea.'),
   (Y, 'Air bubbles in the urine', 'Pneumaturia suggests a fistula between the colon and the bladder.'),
   (N, 'Painless, heavy rectal bleeding', 'This is typical of a ruptured vessel in <b>diverticulosis</b>. It is uncommon when a pouch is inflamed.'),
   (N, 'Pain that is relieved by eating', 'This pattern suggests a duodenal ulcer.'),
   (N, 'Jaundice with pale stools', 'This suggests an obstruction of the common bile duct.')],
  'Diverticulitis develops in about <b>1% to 5%</b> of people with diverticulosis. A small perforation or local inflammation spreads around the colon. Complications are abscess, fistula, obstruction and free perforation.',
  DIV('Number 2 shows the inflamed pouch.')
  + T('divcomp', 'Complications of diverticulitis', ['Complication', 'Findings'], [['Abscess', 'Persistent fever, tender mass'], ['Fistula to the bladder', 'Pneumaturia, fecaluria, recurrent urinary tract infections'], ['Obstruction', 'Distension, vomiting, no stool or flatus'], ['Free perforation', 'Diffuse pain, rigid abdomen, sepsis']]),
  'Some clinicians call it “left-sided appendicitis”. Move the fever and the pain of appendicitis to the left side, and you have the picture.', R['divt'])

# ------------------------------------------------------------------ 12
outcome('Colorectal cancer')
q('Risk factors for colorectal cancer', 'etiology',
  ('The nurse is reviewing the health histories of clients at a primary care clinic.', 'Which of the following factors increase the risk of colorectal cancer?'),
  [(Y, 'Adenomatous polyps', 'Most colorectal cancers arise from adenomas.'),
   (Y, 'Ulcerative colitis for 15 years', 'Chronic inflammation leads to dysplasia. The risk rises with the duration.'),
   (N, 'Hemorrhoids', 'They do not become malignant. Their bleeding can hide the bleeding of a tumour, which delays the diagnosis.'),
   (Y, 'Familial adenomatous polyposis', 'An inherited APC mutation causes hundreds of adenomas. Cancer develops in almost all untreated clients.'),
   (Y, 'A diet high in red and processed meat and low in fibre', 'Carcinogens form in the bowel and stay in contact with the mucosa for longer.'),
   (N, 'Irritable bowel syndrome', 'IBS causes no structural change and does <b>not</b> increase the risk.'),
   (N, 'Regular physical activity', 'Physical activity <b>lowers</b> the risk.')],
  'The change from normal mucosa to cancer takes <b>years</b>, which is why screening works. Other risk factors are age over 50 years, obesity, smoking and heavy alcohol intake.',
  F('polyp', 'Mucosa of the colon with a small adenoma, a stalked large adenoma and an invasive tumour', 'Each step adds a genetic change.')
  + T('crcprev', 'Prevention of colorectal cancer', ['Level', 'Examples'], [['Primary', 'Fibre-rich diet, less red and processed meat, physical activity, no smoking, little alcohol'], ['Secondary', 'Fecal immunochemical test (FIT), usually every 2 years from age 50 for average risk in Canada; colonoscopy for high risk; removal of adenomas'], ['Tertiary', 'Follow-up after treatment to detect recurrence or metastasis']], 'Programs differ by province and territory. Check the local age range.'),
  'IBS and IBD look alike on paper. Only IBD increases the risk of cancer.', R['crc'])
q('Right-sided colon cancer', 'manifestations',
  ('The nurse is reviewing the results of a 67-year-old female client with a tumour in the <b>ascending</b> colon.', 'Which of the following findings would be consistent with a tumour at this site?'),
  [(Y, 'Fatigue and dyspnea on exertion', 'Chronic blood loss causes anemia.'),
   (Y, 'The laboratory results show microcytic anemia with low iron stores', 'Hemoglobin, MCV and ferritin are all below the reference range. This is iron deficiency.'),
   (Y, 'Occult blood in the stool', 'The tumour bleeds slowly, and the blood is mixed with liquid stool.'),
   (Y, 'A palpable mass in the right lower quadrant', 'The right colon is wide, so the tumour can grow large before it obstructs.'),
   (N, 'Early bowel obstruction', 'This is typical of the <b>left</b> colon, where the lumen is narrow and the stool is solid.'),
   (N, 'Narrow, pencil-shaped stools', 'This suggests a tumour of the <b>left</b> colon or rectum.'),
   (N, 'Tenesmus with bright red blood on the stool', 'This is typical of <b>rectal</b> cancer.')],
  'The site decides the presentation. <b>Right = bleeds quietly</b>. <b>Left = obstructs</b>. <b>Rectum = bright red blood and tenesmus</b>. New iron deficiency anemia in an older adult needs an investigation of the bowel.',
  T('crcside', 'Site and presentation', ['', 'Right colon', 'Left colon', 'Rectum'], [['Lumen and stool', 'Wide, liquid stool', 'Narrow, solid stool', 'Storage of stool'], ['Blood', 'Occult', 'Streaks on or in the stool', 'Bright red'], ['Hallmark', 'Iron deficiency anemia, fatigue', 'Change in bowel habits, colicky pain, obstruction', 'Tenesmus, incomplete evacuation']])
  + F('crcliver', 'Flow chart from the colon through the portal vein to the liver', 'Hepatomegaly may be the first sign of metastasis.'),
  'Picture the stool. Liquid stool passes a tumour on the right. Solid stool gets stuck on the left.', R['crc'],
  tabs=[labs([('Hemoglobin (Hgb)', 'Female: 115–155 g/L', '88 g/L'), ('Mean corpuscular volume (MCV)', '80–100 fL', '71 fL'), ('Ferritin', 'Female: 11–307 µg/L', '6 µg/L'), ('White blood cell (WBC) count', '3.5–10.5 × 10⁹/L', '7.2 × 10⁹/L')])])

# ------------------------------------------------------------------ 13
outcome('Cholelithiasis and acute cholecystitis')
q('Risk factors for gallstones', 'etiology',
  ('The nurse is assessing several clients for the risk of cholesterol gallstones.', 'Which of the following factors increase the risk?'),
  [(Y, 'Pregnancy', 'Estrogen increases cholesterol in bile, and progesterone slows the emptying of the gallbladder.'),
   (Y, 'Obesity', 'The liver secretes more cholesterol into the bile.'),
   (Y, 'Rapid weight loss after bariatric surgery', 'Cholesterol is mobilized from fat tissue, and the gallbladder empties less often.'),
   (Y, 'Parenteral nutrition for several weeks', 'Without food in the duodenum, the gallbladder is not stimulated to empty.'),
   (N, 'Lactose intolerance', 'The lack of an intestinal enzyme does not change the composition of bile.'),
   (N, 'Chronic hemolysis, as in sickle cell disease', 'This causes black <b>pigment</b> stones, made of bilirubin. They are not cholesterol stones.'),
   (N, 'A diet high in fibre', 'Fibre is associated with a <b>lower</b> risk.')],
  'Cholesterol stones need three steps: bile that is <b>supersaturated</b> with cholesterol, <b>crystals</b> that form, and <b>stasis</b> that lets them grow. About 80% of people with gallstones have no symptoms.',
  GALL('A stone in the gallbladder is usually silent. Problems begin when it moves.')
  + M('fivef', 'Risk factors: the 5 Fs', [('F', 'Female', 'Effect of estrogen'), ('F', 'Forty', 'The prevalence increases with age'), ('F', 'Fertile', 'Pregnancy'), ('F', 'Fat stores', 'Obesity, or rapid weight loss'), ('F', 'Family', 'Family history')], 'The 5 Fs are a traditional memory aid. Gallstones also occur in males and in people with a healthy weight.', 'green')
  + T('cholprev', 'Prevention of gallstones', ['Level', 'Examples'], [['Primary', 'Healthy weight, gradual weight loss, physical activity, fibre-rich diet'], ['Secondary', 'Ultrasound in a client with biliary colic'], ['Tertiary', 'Early recognition of fever or jaundice, which suggest a complication']]),
  'Read “cholesterol” in the stem. Hemolysis gives pigment stones, so it is a trap here.', R['chol'])
q('Manifestations of acute cholecystitis', 'manifestations',
  ('The nurse is assessing a client with acute cholecystitis.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Steady pain in the right upper quadrant for more than 6 hours', 'The stone stays in the cystic duct. In biliary colic, the pain resolves sooner.'),
   (Y, 'Inspiration stops suddenly during palpation below the right costal margin', 'This is the Murphy sign. The inflamed gallbladder moves down and touches the hand.'),
   (Y, 'Low-grade fever', 'The wall of the gallbladder is inflamed.'),
   (Y, 'Nausea and vomiting', 'Distension of the gallbladder stimulates the vagus nerve.'),
   (Y, 'Pain referred to the right scapula', 'The diaphragm is irritated. This is also called the Boas sign.'),
   (N, 'Deep jaundice with clay-coloured stools', 'This suggests a stone in the <b>common bile duct</b>. In cholecystitis, bile can still leave the liver.'),
   (N, 'Ecchymosis around the umbilicus', 'The Cullen sign suggests hemorrhagic pancreatitis.')],
  'In at least 90% of cases, a gallstone is impacted in the <b>cystic duct</b>. The gallbladder distends, and its wall becomes inflamed and ischemic. Critically ill clients can develop cholecystitis without stones (acalculous).',
  F('chole', 'Flow chart from an impacted stone to distension, ischemia, pain and fever', 'Inflammation begins without bacteria. Infection may follow.')
  + T('colic', 'Biliary colic, cholecystitis or cholangitis?', ['', 'Biliary colic', 'Acute cholecystitis', 'Cholangitis'], [['Site of the stone', 'Cystic duct, for a short time', 'Cystic duct, persistent', 'Common bile duct, with infection'], ['Pain', 'Less than 6 hours', 'More than 6 hours', 'Right upper quadrant'], ['Fever', 'No', 'Yes', 'Yes, with rigors'], ['Jaundice', 'No', 'Usually no', 'Yes']], 'Charcot triad of cholangitis: fever, jaundice and right upper quadrant pain.'),
  'Jaundice means that the main duct is blocked. Do not choose it for uncomplicated cholecystitis.', R['acc'])

# ------------------------------------------------------------------ 14
outcome('Acute and chronic pancreatitis')
q('Acute pancreatitis', 'manifestations',
  ('The nurse is reviewing the laboratory results of a client with acute pancreatitis who is now in the intensive care unit.', 'Which of the following statements about the findings of acute pancreatitis are correct?'),
  [(Y, 'The lipase level supports the diagnosis.', 'A level of more than 3 times the upper limit is a diagnostic criterion. Here it is more than 6 times the upper limit.'),
   (Y, 'The pain is epigastric, radiates to the back and may decrease when the client leans forward.', 'The pancreas lies behind the peritoneum. Leaning forward takes pressure off it.'),
   (Y, 'The calcium level puts the client at risk of tetany.', 'Released fatty acids bind calcium (fat necrosis). The total calcium is below the reference range.'),
   (Y, 'Ecchymosis of the flanks suggests hemorrhagic pancreatitis.', 'This is the Grey Turner sign. Blood tracks through the retroperitoneal tissue.'),
   (N, 'The glucose level shows that the injured pancreas releases too much insulin.', 'The glucose is <b>high</b>, because injured islets release too little insulin and stress hormones rise.'),
   (N, 'Steatorrhea is usually the first manifestation.', 'Steatorrhea is a late finding of <b>chronic</b> pancreatitis.')],
  'Digestive enzymes, above all <b>trypsin</b>, become active inside the pancreas and digest it. The two main causes are <b>gallstones and alcohol</b>. Severe cases can lead to shock, acute respiratory distress syndrome and acute kidney injury.',
  PANC('Left side: the enzymes are active inside the gland.')
  + M('getsmn', 'Causes of acute pancreatitis: GET', [('G', 'Gallstones', 'Most common cause'), ('E', 'Ethanol (alcohol)', 'Second most common cause'), ('T', 'Triglycerides and trauma', 'Very high triglycerides, injury, ERCP')], 'Less common causes: hypercalcemia, infections such as mumps, some medications, genetic mutations.', 'amber'),
  'Predict each value before you read it: enzymes up, glucose up, calcium down.', R['ap'],
  tabs=[labs([('Lipase', '73–393 IU/L', '2640 IU/L'), ('Calcium, total', '2.12–2.52 mmol/L', '1.84 mmol/L'), ('Glucose, random', '4.0–11.0 mmol/L', '14.2 mmol/L'), ('White blood cell (WBC) count', '3.5–10.5 × 10⁹/L', '17.6 × 10⁹/L')])])
q('Chronic pancreatitis', 'manifestations',
  ('The nurse is assessing a client with a 20-year history of heavy alcohol use and chronic pancreatitis.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Greasy, foul-smelling stools that are difficult to flush', 'Lipase is lacking, so fat is not digested (steatorrhea).'),
   (Y, 'Weight loss despite adequate food intake', 'Fat and protein are not absorbed.'),
   (Y, 'Recurrent epigastric pain after meals', 'Ducts are narrow, and the nerves of the pancreas are inflamed.'),
   (Y, 'Hyperglycemia', 'The islets are destroyed late in the disease (pancreatogenic diabetes).'),
   (N, 'Ecchymosis of the flanks', 'The Grey Turner sign suggests severe <b>acute</b> hemorrhagic pancreatitis.'),
   (N, 'A lipase level that is always more than 3 times the upper limit', 'The scarred gland makes few enzymes, so the level is often <b>normal</b>.'),
   (N, 'Complete recovery of the gland after each attack', 'The fibrosis is <b>permanent</b>.')],
  'Repeated or continuous inflammation replaces the gland with <b>scar</b>. First the exocrine function is lost (enzymes), and later the endocrine function (insulin and glucagon). Smoking is an independent risk factor.',
  PANC('Right side: a small, fibrotic gland with calcifications.')
  + T('pancomp', 'Acute or chronic pancreatitis?', ['', 'Acute', 'Chronic'], [['Process', 'Autodigestion, edema, necrosis', 'Fibrosis, calcification'], ['Lipase and amylase', 'High', 'Often normal'], ['Main findings', 'Severe pain, vomiting, shock', 'Pain, steatorrhea, weight loss, diabetes'], ['Recovery', 'Often complete', 'Permanent damage']])
  + T('panprev', 'Prevention of pancreatitis', ['Level', 'Examples'], [['Primary', 'Limited alcohol, no smoking, healthy triglyceride level'], ['Secondary', 'Lipase and imaging in a client with severe epigastric pain; search for gallstones after the first attack'], ['Tertiary', 'No alcohol or smoking after an attack; monitoring of glucose, weight and bone density']]),
  'Acute = enzymes escape (levels high). Chronic = enzymes are missing (stool is greasy).', R['cp'])

# ------------------------------------------------------------------ 15
outcome('Types and causes of jaundice (prehepatic, intrahepatic, posthepatic)')
q('Posthepatic jaundice', 'tests',
  ('The nurse is reviewing the laboratory results of a client with jaundice.', 'Which of the following statements are consistent with <b>posthepatic</b> (obstructive) jaundice?'),
  [(Y, 'Most of the bilirubin is conjugated.', 'The liver conjugates bilirubin normally, but bile cannot flow out. In this client, 142 of the 168 µmol/L (reference range for total bilirubin: 3–17 µmol/L) are conjugated.'),
   (Y, 'The alkaline phosphatase level is much higher than expected.', 'Obstructed bile ducts release this enzyme.'),
   (Y, 'The client may report dark urine.', 'Conjugated bilirubin is water-soluble, so the kidneys excrete it.'),
   (Y, 'The client may report pale, clay-coloured stools.', 'Bilirubin does not reach the bowel, so stercobilin is not formed.'),
   (Y, 'The client may report generalized pruritus.', 'Bile salts accumulate in the skin.'),
   (N, 'Hemolysis is the most likely cause.', 'Hemolysis is <b>prehepatic</b>. The bilirubin would be mostly unconjugated.'),
   (N, 'The urine is expected to be free of bilirubin.', 'This is typical of unconjugated bilirubin, which is bound to albumin and is not filtered.')],
  'In posthepatic jaundice, the <b>outflow</b> is blocked. Typical causes are a stone in the common bile duct, cancer of the head of the pancreas and a biliary stricture.',
  JAU('Third panel: a stone blocks the common bile duct.')
  + T('jautest', 'Three types of jaundice', ['', 'Prehepatic', 'Intrahepatic', 'Posthepatic'], [['Examples', 'Hemolysis, transfusion reaction', 'Viral hepatitis, cirrhosis, Gilbert syndrome', 'Gallstone, pancreatic cancer'], ['Main bilirubin', 'Unconjugated', 'Often both', 'Conjugated'], ['Urine', 'No bilirubin', 'Often dark', 'Dark'], ['Stool', 'Normal or darker', 'Normal or paler', 'Pale'], ['Pruritus', 'No', 'Possible', 'Common'], ['Most abnormal test', 'Hemoglobin, reticulocytes', 'ALT, AST', 'Alkaline phosphatase, GGT']]),
  'Follow the bile. If it cannot reach the bowel, the stool is pale and the pigment leaves in the urine.', R['jau'],
  tabs=[labs([('Bilirubin, total', '3–17 µmol/L', '168 µmol/L'), ('Bilirubin, direct (conjugated)', '2–9 µmol/L', '142 µmol/L'), ('Alkaline phosphatase', '50–136 IU/L', '520 IU/L'), ('Alanine aminotransferase (ALT)', '17–63 IU/L', '88 IU/L')])])
q('Causes of unconjugated hyperbilirubinemia', 'etiology',
  ('The student nurse is studying the causes of jaundice.', 'Which of the following conditions cause mainly <b>unconjugated</b> hyperbilirubinemia?'),
  [(Y, 'Sickle cell disease', 'Hemolysis produces more bilirubin than the liver can conjugate.'),
   (Y, 'Hemolytic transfusion reaction', 'Donor red blood cells are destroyed rapidly.'),
   (Y, 'Gilbert syndrome', 'The conjugating enzyme (UGT) is less active. This inherited condition is benign.'),
   (Y, 'Physiological jaundice of the newborn', 'The enzyme is immature, and fetal red blood cells break down.'),
   (N, 'A stone in the common bile duct', 'The bilirubin is already <b>conjugated</b> when it is blocked.'),
   (N, 'Cancer of the head of the pancreas', 'The tumour compresses the common bile duct, so <b>conjugated</b> bilirubin rises.'),
   (N, 'Acute cholecystitis without other complications', 'The cystic duct is blocked, but bile still flows from the liver to the bowel. Jaundice is not expected.')],
  'Bilirubin is unconjugated <b>until the liver cell changes it</b>. So it is unconjugated when too much is made or when the enzyme is weak. Jaundice becomes visible at a total bilirubin of about 2 to 3 times the upper limit, first in the sclerae.',
  JAU('First panel: bilirubin is produced too quickly.')
  + T('bilipath', 'The path of bilirubin', ['Step', 'What happens', 'If it fails'], [['1 Red blood cell', 'Heme becomes unconjugated bilirubin, bound to albumin', 'Hemolysis: unconjugated rises'], ['2 Hepatocyte', 'UGT makes it water-soluble (conjugated)', 'Gilbert syndrome, newborn: unconjugated rises'], ['3 Bile ducts', 'Conjugated bilirubin flows to the bowel', 'Stone, tumour: conjugated rises'], ['4 Bowel', 'Bacteria change it; stercobilin colours the stool', 'No bile: pale stool']], 'Memory aid: Unconjugated = Upstream of the enzyme. Conjugated = Cannot leave.'),
  'Place each option before or after the enzyme in the liver cell. Before = unconjugated. After = conjugated.', R['jau'])

# ------------------------------------------------------------------ 16
outcome('Liver cirrhosis')
q('Etiology and pathogenesis of cirrhosis', 'pathogenesis',
  ('The nurse is explaining the etiology and pathogenesis of cirrhosis to a nursing student.', 'Which of the following statements should the nurse include?'),
  [(Y, 'Chronic alcohol use is a major cause.', 'Alcohol causes fatty change, hepatitis and then fibrosis.'),
   (Y, 'Chronic hepatitis B and hepatitis C are major causes.', 'Inflammation over decades leads to fibrosis.'),
   (Y, 'Fatty liver disease related to obesity and type 2 diabetes can progress to cirrhosis.', 'This is metabolic dysfunction-associated steatotic liver disease (MASLD), which is increasing.'),
   (Y, 'Bands of fibrous tissue surround regenerating nodules.', 'This pattern replaces the normal lobules and defines cirrhosis.'),
   (N, 'Hepatitis A is a common cause.', 'Hepatitis A does <b>not</b> become chronic, so it does not cause cirrhosis.'),
   (N, 'Early cirrhosis always causes jaundice.', 'The liver has a large reserve. Cirrhosis can be <b>silent</b> for years (compensated).')],
  'Repeated injury activates <b>stellate cells</b>, which deposit collagen. Surviving hepatocytes regenerate as nodules. The result is a hard liver that works poorly and blocks blood flow.',
  fig('sa-liver', 'Fatty liver, inflamed liver and nodular cirrhotic liver', 'Alcohol is used as the example. The sequence is similar in other chronic liver diseases.')
  + T('cirprev', 'Prevention of cirrhosis', ['Level', 'Examples'], [['Primary', 'Hepatitis B vaccine, limited alcohol, healthy weight, no shared needles'], ['Secondary', 'Screening for hepatitis B and C, treatment of chronic hepatitis C before fibrosis is advanced'], ['Tertiary', 'No alcohol; surveillance for esophageal varices and hepatocellular carcinoma']]),
  'For each virus, ask: can it become chronic? No chronic infection means no cirrhosis.', R['cir'])
q('Hepatocellular failure in cirrhosis', 'manifestations',
  ('The nurse is assessing a client with decompensated cirrhosis and is reviewing the laboratory results.', 'Which of the following statements correctly link a finding with its mechanism?'),
  [(Y, 'Ecchymoses: the liver makes fewer clotting factors', 'The INR is prolonged. The low platelet count also contributes.'),
   (Y, 'Peripheral edema: the plasma oncotic pressure is low', 'The liver makes too little albumin. In this client, albumin is below the reference range.'),
   (Y, 'Spider angiomas and palmar erythema: estrogen is not broken down', 'The excess estrogen dilates small vessels.'),
   (Y, 'Confusion and asterixis: ammonia reaches the brain', 'The liver does not change enough ammonia to urea.'),
   (Y, 'Gynecomastia: the balance of estrogen and androgens is disturbed', 'Male clients may also have testicular atrophy and loss of body hair.'),
   (N, 'Low platelet count: the liver destroys platelets', 'Platelets are trapped in the enlarged <b>spleen</b>, and the liver makes less thrombopoietin.'),
   (N, 'Yellow sclerae: the liver makes too much bile', 'The liver excretes <b>too little</b> bilirubin, so it accumulates in the blood.')],
  'The healthy liver <b>makes</b> (albumin, clotting factors), <b>clears</b> (bilirubin, ammonia, estrogen) and <b>stores</b> (glycogen, vitamins). Each manifestation is one of these functions that has failed.',
  fig('il-cirrhosis', 'Nodular liver beside a client with yellow sclerae and spider angiomas', 'Look at the sclerae and the chest.')
  + T('cirmech', 'Function lost and finding', ['Function', 'If it fails', 'Findings'], [['Makes albumin', 'Low oncotic pressure', 'Edema, ascites'], ['Makes clotting factors', 'Prolonged INR', 'Ecchymoses, epistaxis'], ['Excretes bilirubin', 'Hyperbilirubinemia', 'Jaundice, dark urine'], ['Breaks down estrogen', 'Excess estrogen', 'Spider angiomas, palmar erythema, gynecomastia'], ['Changes ammonia to urea', 'Ammonia accumulates', 'Confusion, asterixis'], ['Stores glycogen', 'Unstable glucose', 'Hypoglycemia']]),
  'Check both halves of every option. A true finding with a false mechanism is an incorrect answer.', R['cir'],
  tabs=[labs([('Albumin', '34–50 g/L', '24 g/L'), ('International normalized ratio (INR)', '0.9–1.2', '1.9'), ('Bilirubin, total', '3–17 µmol/L', '74 µmol/L'), ('Platelet count', '130–380 × 10⁹/L', '68 × 10⁹/L'), ('Ammonia', '≤ 35 µmol/L', '92 µmol/L')])])

# ------------------------------------------------------------------ 17
outcome('Portal hypertension and its complications (e.g., ascites, gastroesophageal varices)')
q('Manifestations of portal hypertension', 'manifestations',
  ('The nurse is assessing a client with cirrhosis and portal hypertension.', 'Which of the following findings are caused by <b>increased pressure in the portal vein</b>?'),
  [(Y, 'Esophageal varices', 'Portal blood bypasses the liver through thin-walled esophageal veins.'),
   (Y, 'Splenomegaly', 'The splenic vein drains into the portal vein, so blood backs up into the spleen.'),
   (Y, 'Ascites', 'High hydrostatic pressure pushes fluid into the peritoneal cavity.'),
   (Y, 'Dilated veins around the umbilicus', 'Collaterals open in the abdominal wall (caput medusae).'),
   (N, 'Prolonged INR', 'The liver makes fewer clotting factors. This is <b>hepatocellular failure</b>, not high pressure.'),
   (N, 'Palmar erythema', 'This is caused by excess <b>estrogen</b>, a result of hepatocellular failure.'),
   (N, 'Distended jugular veins', 'This indicates high pressure in the <b>right atrium</b>, as in right-sided heart failure.')],
  'The portal vein carries blood from the bowel, spleen and pancreas to the liver. When the liver is scarred, the blood <b>backs up</b> and <b>finds other ways</b> to the heart (collaterals).',
  CIRR('Follow the blue vessels backward from the liver.')
  + T('portcaus', 'Causes of portal hypertension', ['Level', 'Examples'], [['Prehepatic', 'Portal vein thrombosis'], ['Intrahepatic', 'Cirrhosis (most common), schistosomiasis'], ['Posthepatic', 'Hepatic vein thrombosis (Budd-Chiari syndrome), right-sided heart failure, constrictive pericarditis']])
  + M('portmn', 'Portal hypertension: SAVE', [('S', 'Splenomegaly', 'Low platelets'), ('A', 'Ascites', 'Distension, shifting dullness'), ('V', 'Varices', 'Esophagus, stomach, rectum, abdominal wall'), ('E', 'Encephalopathy', 'Ammonia bypasses the liver')], None, 'blue'),
  'Separate the two problems of cirrhosis: blocked flow (portal hypertension) and failed cells (hepatocellular failure). The stem asks for only one.', R['port'])
q('Ascites, varices and encephalopathy', 'pathogenesis',
  ('The student nurse is studying the complications of portal hypertension.', 'Which of the following statements are correct?'),
  [(Y, 'Retention of sodium and water by the kidneys makes ascites worse.', 'The effective circulating volume falls, and the renin-angiotensin-aldosterone system is activated.'),
   (Y, 'Ruptured esophageal varices cause sudden, painless hematemesis.', 'The thin-walled veins bleed under high pressure. The bleeding can be massive.'),
   (Y, 'Gastrointestinal bleeding can precipitate hepatic encephalopathy.', 'Bacteria in the bowel change the protein in blood to ammonia.'),
   (Y, 'Fever and abdominal pain in a client with ascites suggest spontaneous bacterial peritonitis.', 'Bowel bacteria, such as E. coli, infect the fluid.'),
   (N, 'Ascites results from a high level of albumin in the blood.', 'Albumin is <b>low</b>, so the oncotic pressure cannot hold fluid in the vessels.'),
   (N, 'Ammonia is removed by the lungs when the liver fails.', 'The liver changes ammonia to urea. When it fails, ammonia <b>accumulates</b> and reaches the brain.')],
  'Three complications decide the outcome: <b>fluid</b> (ascites), <b>bleeding</b> (varices) and <b>confusion</b> (encephalopathy). Each one can start or worsen another.',
  F('ascites', 'Flow chart from portal hypertension and low albumin to ascites and renal sodium retention', 'Ascites: pushed out, not held in, and then retained.')
  + F('ammonia', 'Flow chart from protein in the bowel to ammonia in the brain', 'Encephalopathy: the toxin comes from the bowel.')
  + T('portprev', 'Prevention of complications', ['Level', 'Examples'], [['Primary', 'Prevention of cirrhosis: hepatitis B vaccine, limited alcohol'], ['Secondary', 'Endoscopy to detect varices before they bleed; daily weight and abdominal girth to detect ascites'], ['Tertiary', 'Avoidance of triggers of encephalopathy, such as constipation, infection and sedatives']]),
  'Ask of every option: push, hold or clear? High pressure pushes fluid out, albumin holds it in, and the liver clears ammonia.', R['asc'])

# ------------------------------------------------------------------ 18
outcome('Acute viral hepatitis A, B and C')
q('Transmission and prevention of viral hepatitis', 'prevention',
  ('The nurse is teaching a community group about the transmission and prevention of hepatitis A, B and C.', 'Which of the following statements should the nurse include?'),
  [(Y, 'Hepatitis A spreads through contaminated food or water.', 'The virus is excreted in the stool (fecal-oral route).'),
   (Y, 'Hepatitis B can be transmitted through sexual contact.', 'The virus is present in blood, semen and vaginal fluids.'),
   (Y, 'Hepatitis B can pass from mother to newborn at birth.', 'Without prevention, the risk is high, and most infected newborns develop chronic infection.'),
   (Y, 'Hepatitis C spreads mainly through contact with infected blood.', 'Shared equipment for drug injection is the most common route.'),
   (Y, 'Vaccines are available against hepatitis A and hepatitis B.', 'This is primary prevention.'),
   (N, 'A vaccine protects against hepatitis C.', 'There is <b>no vaccine</b>, because the virus changes its surface proteins constantly.'),
   (N, 'Hepatitis C spreads through shared dishes and casual contact.', 'Casual contact does <b>not</b> transmit hepatitis B or C.')],
  'Hepatitis A is <b>enteric</b>: it enters by the mouth. Hepatitis B and C are <b>parenteral</b>: they enter by blood, and hepatitis B also by other body fluids.',
  T('hepabc', 'Hepatitis A, B and C', ['', 'Hepatitis A', 'Hepatitis B', 'Hepatitis C'], [['Virus', 'RNA', 'DNA', 'RNA'], ['Route', 'Fecal-oral', 'Blood, sexual contact, birth', 'Blood'], ['Incubation', '2 to 6 weeks', '1 to 6 months', '2 weeks to 6 months'], ['Chronic infection', 'Never', 'About 5% of adults, 90% of newborns', 'Most clients (about 65% to 85%)'], ['Vaccine', 'Yes', 'Yes', 'No']], 'Memory aid: A = Alimentary (by mouth). B = Blood and Body fluids. C = Chronic.')
  + T('hepprev', 'Prevention of viral hepatitis', ['Level', 'Examples'], [['Primary', 'Hepatitis A and B vaccines, hand hygiene, safe water, condoms, sterile needles and tattoo equipment, routine practices'], ['Secondary', 'Screening in pregnancy (HBsAg), testing of people at risk of hepatitis C'], ['Tertiary', 'No alcohol, surveillance for cirrhosis and hepatocellular carcinoma in chronic infection']]),
  'The vowel goes with the bowel: hepAtitis A (and E) spreads by the fecal-oral route.', R['hep'])
q('Clinical course of acute viral hepatitis', 'manifestations',
  ('The nurse is assessing a client in the <b>prodromal</b> (preicteric) phase of acute viral hepatitis.', 'Which of the following findings would be consistent with this phase?'),
  [(Y, 'Anorexia', 'Loss of appetite is often profound in this phase.'),
   (Y, 'Fatigue and malaise', 'Cytokines cause flu-like symptoms.'),
   (N, 'Generalized pruritus with pale stools', 'This indicates cholestasis, which may develop in the <b>icteric</b> phase.'),
   (Y, 'Discomfort in the right upper quadrant', 'The inflamed liver swells and stretches its capsule.'),
   (Y, 'A new dislike of cigarettes in a client who smokes', 'This is a typical early symptom.'),
   (N, 'Yellow sclerae', 'Jaundice defines the <b>icteric</b> phase.'),
   (N, 'Shifting dullness and dilated veins around the umbilicus', 'Ascites and collaterals are signs of <b>cirrhosis</b>, which takes years to develop.')],
  'Acute hepatitis follows four phases: <b>incubation, prodromal, icteric and recovery</b>. Cytotoxic T cells destroy infected hepatocytes, so ALT and AST rise before jaundice appears. Many infections, above all hepatitis C, never cause jaundice.',
  T('hepphase', 'Phases of acute viral hepatitis', ['Phase', 'Duration', 'Findings'], [['Incubation', 'Weeks to months', 'No symptoms; the virus multiplies'], ['Prodromal (preicteric)', 'About 3 to 10 days', 'Anorexia, malaise, nausea, fever, right upper quadrant discomfort; aversion to cigarettes'], ['Icteric', 'Peaks within 1 to 2 weeks', 'Dark urine, then jaundice; enlarged, tender liver; the client often feels better'], ['Recovery', '2 to 4 weeks', 'Jaundice fades, appetite is normal again']], 'Dark urine usually appears before the jaundice.'),
  'The prefix gives the answer: pre-icteric = before jaundice. Delete every option that describes jaundice or chronic disease.', R['hep'])
q('Chronic infection and markers of hepatitis', 'tests',
  ('The nurse is comparing the outcomes and the serological markers of hepatitis A, B and C.', 'Which of the following statements are correct?'),
  [(Y, 'A positive HBsAg test shows a current hepatitis B infection.', 'The surface antigen is part of the virus. If it persists for more than 6 months, the infection is chronic.'),
   (Y, 'A positive anti-HBs test shows immunity to hepatitis B.', 'This antibody appears after recovery or vaccination.'),
   (Y, 'A positive IgM anti-HAV test shows an acute hepatitis A infection.', 'IgM is the early antibody. IgG shows past infection or vaccination.'),
   (Y, 'Most adults with acute hepatitis C develop a chronic infection.', 'The immune system clears the virus in only a minority of clients.'),
   (N, 'Chronic hepatitis A is the leading cause of cirrhosis.', 'Hepatitis A never becomes chronic.'),
   (N, 'Most adults with acute hepatitis B develop a chronic infection.', 'About 95% of healthy adults <b>recover</b>. The risk is highest in newborns.')],
  '<b>Antigen</b> = the virus is present. <b>Antibody</b> = the body has responded. The age at infection decides the outcome of hepatitis B: the younger the client, the higher the risk of chronic infection.',
  T('hbvser', 'Hepatitis B serology', ['Situation', 'HBsAg', 'Anti-HBs', 'Anti-HBc'], [['Acute infection', 'Positive', 'Negative', 'Positive (IgM)'], ['Chronic infection', 'Positive', 'Negative', 'Positive (IgG)'], ['Recovered, immune', 'Negative', 'Positive', 'Positive (IgG)'], ['Vaccinated, immune', 'Negative', 'Positive', 'Negative']], 'The vaccine contains only the surface antigen, so a vaccinated person has no antibody to the core.'),
  'Read the letters: Ag = antigen = infected now. Anti = antibody = protected (for anti-HBs).', R['hep'])
write('NURS 1021', 6, 'Gastrointestinal Disorders', when='2027-01-02T14:00:00.000Z')
