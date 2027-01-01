"""NURS 1021 Unit 2 (Cardiovascular Disorders): 37 SATA questions, 12 of them with a rhythm strip. python3 drafts/sata/unit2.py -> set_1021_u2_sata.json"""
from satakit import *
import unit2_strips, unit2_figs
unit2_strips.build(); unit2_figs.main()
V = 'cardiovascular-disorders/'; CAD = V + 'coronary-artery-disease/'; AR = V + 'specific-cardiac-arrhythmias/'; VA = V + 'valvular-disorders/'; CM = V + 'cardiomyopathies/'; PV = V + 'peripheral-venous-disorders/'; PE = V + 'myocarditis-and-pericarditis/'
R = dict(athero=('Atherosclerosis', V + 'arteriosclerosis/atherosclerosis'), angina=('Stable Angina', CAD + 'angina-pectoris'), ua=('Unstable Angina', CAD + 'unstable-angina'), mi=('Acute Myocardial Infarction', CAD + 'acute-myocardial-infarction-mi'),
         comp=('Complications of Acute Coronary Syndromes', CAD + 'complications-of-acute-coronary-syndromes'), acs=('Overview of Acute Coronary Syndromes', CAD + 'overview-of-acute-coronary-syndromes-acs'), vf=('Ventricular Fibrillation', AR + 'ventricular-fibrillation-vf'),
         af=('Atrial Fibrillation', AR + 'atrial-fibrillation'), vt=('Ventricular Tachycardia', AR + 'ventricular-tachycardia-vt'), pvc=('Ventricular Premature Beats', AR + 'ventricular-premature-beats-vpb'), arr=('Overview of Arrhythmias', V + 'overview-of-arrhythmias-and-conduction-disorders/overview-of-arrhythmias'),
         avb=('Atrioventricular Block', AR + 'atrioventricular-block'), hf=('Overview of Heart Failure', V + 'heart-failure/overview-of-heart-failure'), chf=('Chronic Heart Failure', V + 'heart-failure/chronic-heart-failure'), rhf=('Right Heart Failure and Cor Pulmonale', V + 'heart-failure/right-heart-failure-and-cor-pulmonale'),
         shock=('Shock', 'critical-care-medicine/shock-and-fluid-resuscitation/shock'), sepsis=('Sepsis and Septic Shock', 'critical-care-medicine/sepsis-and-septic-shock/sepsis-and-septic-shock'), pad=('Peripheral Artery Disease', V + 'peripheral-arterial-disorders/peripheral-arterial-disease'),
         cvi=('Chronic Venous Insufficiency and Post-Thrombotic Syndrome', PV + 'chronic-venous-insufficiency-and-postphlebitic-syndrome'), dvt=('Deep Venous Thrombosis', PV + 'deep-venous-thrombosis-dvt'), aaa=('Abdominal Aortic Aneurysms', V + 'diseases-of-the-aorta-and-its-branches/abdominal-aortic-aneurysms-aaa'),
         a_s=('Aortic Stenosis', VA + 'aortic-stenosis'), ms=('Mitral Stenosis', VA + 'mitral-stenosis'), rf=('Rheumatic Fever', 'pediatrics/miscellaneous-bacterial-infections-in-infants-and-children/rheumatic-fever'), peri=('Pericarditis', PE + 'pericarditis'),
         tamp=('Cardiac Tamponade', 'injuries-poisoning/thoracic-trauma/cardiac-tamponade'), hcm=('Hypertrophic Cardiomyopathy', CM + 'hypertrophic-cardiomyopathy'), dcm=('Dilated Cardiomyopathy', CM + 'dilated-cardiomyopathy'), htn=('Hypertension', V + 'hypertension/hypertension'))
Y, N = True, False
def ecg(n, alt, cap): return dict(image=f'files/rationale/ecg-strip-{n}.svg'), fig(f'ecg-strip-{n}-marked', alt, cap)
FIVE = fig(table('sata2-five', 'Five steps for every rhythm strip', ['Step', 'Question', 'Normal'], [['1. Rate', 'QRS complexes in 6 seconds × 10', '60 to 100 beats/min'], ['2. Rhythm', 'Are the distances between R waves equal?', 'Regular'], ['3. P wave', 'Is there one P wave before every QRS complex?', 'Yes, upright in lead II'], ['4. PR interval', 'From the start of the P wave to the start of the QRS complex', '0.12 to 0.20 second (3 to 5 small squares)'], ['5. QRS complex', 'Narrow or wide?', 'Less than 0.12 second (3 small squares)']], 'Same five steps, same order, every time.'), '', '')
BLOCKS = lambda: fig(table('sata2-blocks', 'The heart block poem', ['Block', 'Memory aid', 'What the strip shows'], [['First-degree', 'If the R is far from P, then you have a FIRST DEGREE', 'PR longer than 0.20 second; every P wave is conducted'], ['Second-degree, Mobitz I', 'Longer, longer, longer, DROP: then you have a WENCKEBACH', 'PR lengthens until a QRS complex is missing'], ['Second-degree, Mobitz II', 'If some Ps don’t get through, then you have a MOBITZ TWO', 'PR constant; a QRS complex is suddenly missing'], ['Third-degree', 'If Ps and Qs don’t agree, then you have a THIRD DEGREE', 'P waves and QRS complexes are unrelated']], None), '', '')

# ------------------------------------------------------------------ 1
outcome('Coronary heart disease and atherosclerosis')
q('Modifiable risk factors for coronary heart disease', 'prevention',
  ('The nurse is planning a community presentation on the primary prevention of coronary heart disease.', 'Which of the following <b>modifiable</b> risk factors should the nurse include?'),
  [(Y, 'Hypertension', 'High pressure injures the endothelium. Blood pressure can be lowered, so hypertension is modifiable.'),
   (Y, 'Elevated low-density lipoprotein (LDL) cholesterol', 'LDL enters the injured intima and is oxidized, which starts the plaque.'),
   (Y, 'Cigarette smoking', 'Smoking causes oxidative injury to the endothelium and promotes thrombosis.'),
   (Y, 'Sedentary lifestyle', 'Inactivity contributes to obesity, insulin resistance, hypertension and low HDL cholesterol.'),
   (Y, 'Type 2 diabetes mellitus', 'Chronic hyperglycemia damages the endothelium. Type 2 diabetes can often be prevented, and its control reduces the risk.'),
   (N, 'First-degree male relative with a myocardial infarction at age 48', 'A family history of premature disease (male relative before age 55, female before age 65) is an important risk factor, but it cannot be changed.'),
   (N, 'Postmenopausal status', 'Risk rises after menopause. Age and menopause are not modifiable.'),
   (N, 'Elevated high-density lipoprotein (HDL) cholesterol', 'HDL carries cholesterol back to the liver. A <b>low</b> HDL level is the risk factor.')],
  'Every modifiable risk factor in this list leads to the same first step of atherosclerosis: <b>endothelial injury</b>. Primary prevention removes the cause before a plaque forms.',
  fig(table('sata2-prev', 'Levels of prevention in coronary heart disease', ['Level', 'Goal', 'Examples'], [['Primary', 'Prevent the disease', 'Smoking cessation, physical activity, healthy diet, control of weight'], ['Secondary', 'Detect it early', 'Screening of blood pressure, lipids and glucose in adults without symptoms'], ['Tertiary', 'Limit its complications', 'Cardiac rehabilitation after a myocardial infarction']], 'Cannot change: age, sex, family history. Can change: what you eat, smoke, weigh and do.'), '', ''),
  'Underline the key word “modifiable” first. Then sort: born with it or growing older = not modifiable.', R['athero'])
q('Pathogenesis of atherosclerosis', 'pathogenesis',
  ('The student nurse is studying how an atherosclerotic plaque develops and ruptures.', 'Which of the following statements are accurate?'),
  [(Y, 'Injury to the endothelium is the initiating event.', 'Shear stress from hypertension, tobacco smoke, hyperglycemia and high LDL cholesterol injure the endothelium.'),
   (Y, 'Macrophages that ingest oxidized LDL become foam cells.', 'Foam cells form the fatty streak, the earliest visible lesion.'),
   (Y, 'Smooth muscle cells migrate into the intima and form a fibrous cap.', 'They move from the tunica media and produce collagen, which covers the lipid core.'),
   (Y, 'A plaque with a thin cap and a large lipid core is likely to rupture.', 'These are the two features of a vulnerable plaque. Inflammation breaks down the collagen of the cap.'),
   (Y, 'Plaque rupture exposes material that triggers a thrombus.', 'Platelets adhere and coagulation begins. This is the usual cause of an acute coronary syndrome.'),
   (N, 'Plaques form mainly in the veins.', 'Atherosclerosis affects medium and large <b>arteries</b>, especially at branch points.'),
   (N, 'Symptoms usually begin as soon as the fatty streak forms.', 'Fatty streaks can be present in childhood. Ischemic symptoms usually appear only when the lumen is narrowed by about 70%, or when a plaque ruptures.')],
  'Atherosclerosis is a <b>chronic inflammatory response to endothelial injury</b>, not a simple deposit of fat. It is one type of arteriosclerosis (hardening of the arteries).',
  fig('sata2-plaque', 'Flow chart from endothelial injury, LDL oxidation, macrophages, foam cells and the fibrous cap to a stable or a vulnerable plaque', 'How a plaque develops, and why some plaques rupture.'),
  'Put the options in order of time: injury, fat, foam cell, cap, rupture. A statement that does not fit into the sequence is a distractor.', R['athero'])

# ------------------------------------------------------------------ 2
outcome('Stable and unstable angina')
q('Chronic stable angina', 'manifestations',
  ('The nurse is assessing a client with chronic stable angina.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Substernal pressure while climbing stairs', 'Exertion raises the oxygen demand above what the fixed narrowing can supply.'),
   (Y, 'Discomfort that radiates to the left arm or jaw', 'The heart and these areas share sensory pathways in the spinal cord, so the discomfort is referred.'),
   (Y, 'Relief within a few minutes of rest', 'Rest lowers the demand. The ischemia is reversible.'),
   (Y, 'The same amount of activity causes each episode', 'A predictable threshold is what makes the angina “stable”.'),
   (N, 'Chest pressure that awakens the client from sleep', 'Angina at rest indicates unstable angina, an acute coronary syndrome.'),
   (N, 'Episodes that have become longer and more frequent', 'An accelerating (crescendo) pattern is unstable angina.'),
   (N, 'Sharp pain that increases with deep inspiration', 'Pleuritic pain points to pericarditis, pleuritis or pulmonary embolism.')],
  'In stable angina, a <b>fixed plaque</b> limits coronary flow. Supply is sufficient at rest and insufficient when demand rises. No myocardial cells die.',
  fig(compare('sata2-angina', 'Supply and demand of the myocardium', [('Supply falls', None, 'blue', ['Atherosclerosis, coronary spasm', 'Anemia: less hemoglobin', 'Hypoxemia', 'Tachycardia: shorter diastole, less coronary filling']), ('Demand rises', None, 'red', ['Exertion, emotion, eating (a heavy meal): the three Es', 'Tachycardia, for example in hyperthyroidism', 'Hypertension, aortic stenosis: more wall tension'])], 'Angina begins when demand is higher than supply.'), '', ''),
  'Ask two questions: what brings it on, and what takes it away? Predictable on both counts = stable.', R['angina'])
q('Unstable angina compared with stable angina', 'manifestations',
  ('The nurse is assessing a client with a 3-year history of stable angina.', 'Which of the following findings indicate that the client has developed unstable angina?'),
  [(Y, 'Chest pain while watching television', 'Pain at rest means that supply has fallen: a plaque has ruptured and a thrombus partly occludes the artery.'),
   (Y, 'Chest pain that now occurs several times a day', 'Increasing frequency is a defining feature.'),
   (Y, 'Chest pain after walking 20 metres instead of 200 metres', 'A lower threshold shows that the narrowing has worsened.'),
   (N, 'Serial troponin values that rise above the reference range', 'A rise shows myocardial necrosis, which means <b>myocardial infarction</b>. In unstable angina the troponin does not rise above the limit.'),
   (N, 'Chest pressure only when shovelling heavy snow', 'Pain with heavy, unusual exertion that resolves with rest fits stable angina.'),
   (N, 'Persistent ST elevation with new Q waves', 'These changes indicate STEMI.')],
  'Unstable angina and myocardial infarction share one cause: <b>plaque rupture with thrombosis</b>. In unstable angina the occlusion is incomplete or brief, so there is ischemia without necrosis.',
  fig('sata2-coronary', 'Cross-sections of a normal coronary artery, a stable plaque and a ruptured plaque with thrombus', 'Stable plaque: fixed narrowing. Ruptured plaque: thrombus, unstable angina or infarction.'),
  'Think “new, more, or at rest”. Any one of the three makes angina unstable. If troponin rises, it is no longer angina.', R['ua'])

# ------------------------------------------------------------------ 3
outcome('Acute coronary syndrome and myocardial infarction')
q('Manifestations of acute myocardial infarction', 'manifestations',
  ('The nurse is assessing a 72-year-old female client with diabetes mellitus. An acute myocardial infarction is suspected.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Crushing substernal pressure not relieved by rest', 'Complete or prolonged occlusion causes severe pain that rest does not relieve.'),
   (Y, 'Dyspnea without chest pain', 'Older clients and clients with diabetes may have no pain. Dyspnea reflects a sudden rise in left ventricular pressure.'),
   (Y, 'Nausea and epigastric discomfort', 'This is common in females and in inferior infarction, and is easily mistaken for indigestion.'),
   (Y, 'Cool, pale, diaphoretic skin', 'Sympathetic activation constricts the skin vessels and stimulates the sweat glands.'),
   (Y, 'Unusual fatigue during the previous week', 'Prodromal symptoms such as fatigue, dyspnea and sleep disturbance can occur days to weeks before the event.'),
   (N, 'Chest pain relieved by sitting up and leaning forward', 'This is typical of acute pericarditis.'),
   (N, 'Chest pain reproduced by pressing on the costal cartilage', 'Reproducible tenderness suggests a musculoskeletal cause such as costochondritis.'),
   (N, 'Retrosternal burning that occurs only when lying down after meals', 'This pattern suggests gastroesophageal reflux.')],
  'When coronary occlusion lasts longer than about 20 minutes, myocardial cells begin to die, from the subendocardium outward. About 20% of infarctions are <b>silent</b>, and more in diabetes, because autonomic neuropathy blunts the pain.',
  fig(compare('sata2-mi', 'Typical and atypical presentation', [('Typical', None, 'red', ['Substernal pressure, longer than 20 minutes', 'Radiates to arm, jaw, back', 'Diaphoresis, nausea, anxiety']), ('Often in females, older adults, diabetes', 'chest pain can be mild or absent', 'purple', ['Dyspnea, unusual fatigue', 'Epigastric discomfort, nausea', 'Syncope, new confusion'])], 'Chest pain is still the most common symptom in both sexes.'), '', ''),
  'Look at who the client is: older, female, diabetes. Keep the atypical findings. Drop pain that changes with position, touch or meals.', R['mi'])
q('Interpreting cardiac biomarkers', 'tests',
  ('The nurse is caring for a male client admitted 1 hour after the onset of severe chest pain. The nurse reviews the Laboratory Results.', 'Which of the following interpretations are correct?'),
  [(Y, 'The rising troponin I indicates acute myocardial injury.', 'The pattern of a rise (and later a fall) above the limit is the key criterion for acute infarction, together with symptoms or ECG changes.'),
   (Y, 'The normal result at 0800 did not exclude a myocardial infarction.', 'Troponin takes hours to rise after the cells die. One early normal result is not enough, so tests are repeated.'),
   (Y, 'The troponin I may remain elevated for a week or longer.', 'It returns to baseline in about 5 to 14 days.'),
   (N, 'The results are consistent with unstable angina.', 'In unstable angina there is no necrosis, so the troponin does not rise above the limit.'),
   (N, 'The troponin I should be normal again by the next morning.', 'It usually peaks at about 24 hours.'),
   (N, 'The elevated CK alone would confirm a myocardial infarction.', 'CK also rises after intramuscular injection, a fall, a seizure or strenuous exercise.')],
  'Dying myocardial cells release their contents into the blood. <b>Troponin</b> is the preferred biomarker. CK-MB clears within 2 to 3 days, so it was used in the past to recognize a second infarction.',
  fig('sata2-markers', 'Curves of myoglobin, CK-MB and troponin over 10 days after the onset of chest pain', 'Troponin rises within hours, peaks at about 24 hours and stays elevated longest.'),
  'Read results across time, not one by one. Rising troponin = cells are dying now. Normal and staying normal = no infarction.', R['mi'],
  tabs=[trend(['0800', '1100', '1400'], [('Troponin I', '≤ 45 ng/L', ['18 ng/L', '260 ng/L', '1950 ng/L']), ('Creatine kinase (CK)', '30–250 IU/L', ['120 IU/L', '310 IU/L', '840 IU/L']), ('Potassium (K)', '3.5–5.1 mmol/L', ['4.2 mmol/L', '4.3 mmol/L', '4.2 mmol/L'])])])
im, f = ecg(1, 'The same rhythm strip with the baseline marked: the ST segment starts well above it', 'Compare the ST segment with the flat line between the T wave and the next P wave.')
q('Rhythm strip with chest pain (1)', 'manifestations',
  ('The nurse is caring for a client with crushing chest pain. The rhythm strip shown is recorded, and a 12-lead ECG confirms the same change in two contiguous leads.', 'Which of the following statements about this client are accurate?'),
  [(Y, 'The ST segment is elevated.', 'The J point and the ST segment lie 3 to 4 small squares above the baseline.'),
   (Y, 'A coronary artery is most likely completely occluded.', 'Persistent ST elevation reflects transmural (full-thickness) ischemia, usually from an occlusive thrombus.'),
   (Y, 'The troponin level is expected to rise.', 'Myocardial cells are dying. The ECG changes before the troponin does.'),
   (N, 'The rhythm is ventricular tachycardia.', 'There is a P wave before every narrow QRS complex, at about 80 beats/min. This is sinus rhythm.'),
   (N, 'The findings are typical of chronic stable angina.', 'Stable angina may cause brief ST depression during exertion, not persistent ST elevation at rest.'),
   (N, 'The PR interval is prolonged.', 'The PR interval is about 0.16 second, which is normal.')],
  'ST elevation in two contiguous leads with ischemic symptoms defines <b>ST-elevation myocardial infarction (STEMI)</b>. Leads II, III and aVF look at the inferior wall, which the right coronary artery usually supplies.',
  f + fig(table('sata2-acs', 'The three acute coronary syndromes', ['', 'ECG', 'Troponin', 'Occlusion'], [['Unstable angina', 'Normal, or ST depression, T-wave inversion', 'Normal', 'Partial or brief'], ['NSTEMI', 'ST depression or T-wave inversion', 'HIGH', 'Partial or brief'], ['STEMI', 'ST ELEVATION', 'HIGH', 'Usually complete']], 'E for Elevation, E for Emergency. ST depression: the wall is partly deprived.'), '', ''),
  'Find the baseline first (the flat line before the P wave). Then look at where the ST segment starts: above, on, or below it.', R['mi'], image=im['image'])
im, f = ecg(2, 'The same rhythm strip with the baseline marked: the ST segment lies below it', 'The ST segment sags below the baseline in every complex.')
q('Rhythm strip with chest pain (2)', 'manifestations',
  ('The nurse is caring for a client who has had chest pressure at rest for 40 minutes. The rhythm strip is shown. The troponin I has risen from 30 to 620 ng/L (reference range: ≤ 45 ng/L).', 'Which of the following statements are accurate?'),
  [(Y, 'The strip shows ST depression.', 'The ST segment lies about 2 small squares below the baseline.'),
   (Y, 'The findings are consistent with NSTEMI.', 'Symptoms and a rising troponin without ST elevation define a non-ST-elevation myocardial infarction.'),
   (N, 'The findings are consistent with STEMI.', 'The ST segment is below the baseline, not above it.'),
   (N, 'ST depression shows that no myocardial cells have died.', 'The ECG shows ischemia. The troponin shows that cells have died.'),
   (N, 'The strip shows atrial fibrillation.', 'P waves are present and the rhythm is regular.')],
  'NSTEMI and unstable angina look alike at the bedside. <b>Troponin is the dividing line</b>: normal in unstable angina, elevated in NSTEMI.',
  f, 'Use two steps: the ST segment (elevated or not) separates STEMI from the others; the troponin (elevated or not) separates NSTEMI from unstable angina.', R['acs'], image=im['image'])
q('Complications of myocardial infarction', 'manifestations',
  ('The nurse is assessing a client 4 days after a large myocardial infarction.', 'Which of the following findings suggest a complication of the infarction?'),
  [(Y, 'New, loud systolic murmur with pulmonary edema', 'A ruptured papillary muscle causes sudden, severe mitral regurgitation. A ruptured septum also causes a new systolic murmur.'),
   (Y, 'Pericardial friction rub', 'Necrosis that reaches the epicardium inflames the pericardium, usually 1 to 4 days after the infarction.'),
   (Y, 'Hypotension with distended jugular veins and muffled heart sounds', 'This is cardiac tamponade, for example after rupture of the ventricular free wall.'),
   (Y, 'Crackles in both lungs and an S3 heart sound', 'The damaged left ventricle is failing.'),
   (Y, 'Sudden left-sided weakness', 'A mural thrombus on the injured wall, or atrial fibrillation, can send an embolus to the brain.'),
   (N, 'Troponin that is falling but still above the reference range', 'This is expected on day 4. A new <b>rise</b> would suggest reinfarction.'),
   (N, 'Heart rate of 76 beats/min with regular rhythm', 'This is a normal finding.')],
  'The type of complication depends on time. Dysrhythmias dominate the first 48 hours. The dead muscle is softest at about <b>3 to 7 days</b>, when rupture is most likely, because macrophages have removed the necrotic tissue and the scar has not yet formed.',
  fig(table('sata2-micomp', 'Complications of infarction by time', ['Time', 'What happens in the muscle', 'Complication'], [['First 48 hours', 'Ischemic, electrically unstable cells', 'Ventricular fibrillation, AV block, cardiogenic shock'], ['1 to 4 days', 'Inflammation reaches the epicardium', 'Pericarditis: friction rub'], ['3 to 7 days', 'Soft, necrotic tissue', 'Rupture: new murmur or tamponade'], ['Weeks', 'Scar; immune response', 'Ventricular aneurysm, heart failure, Dressler syndrome (pericarditis)']], 'NEW murmur after an infarction = something has torn.'), '', ''),
  'Look for the word “new”. New murmur, new rub, new neurological deficit: each one points to a complication.', R['comp'])

# ------------------------------------------------------------------ 4
outcome('Sudden cardiac death')
im, f = ecg(3, 'The same strip, marked: no P waves, QRS complexes or T waves, and no two waves alike', 'Ventricular fibrillation: chaotic electrical activity without any organized contraction.')
q('Rhythm strip: sudden collapse', 'manifestations',
  ('The nurse finds a client who has collapsed in the hallway. The monitor displays the rhythm shown.', 'Which of the following statements about this rhythm are accurate?'),
  [(Y, 'No P waves, QRS complexes or T waves can be identified.', 'The tracing is a chaotic baseline with waves of changing size and shape.'),
   (Y, 'The client has no palpable pulse.', 'The ventricles quiver and eject no blood. Cardiac output is zero.'),
   (Y, 'Acute myocardial ischemia is a common cause.', 'Ischemic heart disease is the leading cause. Cardiomyopathy is another.'),
   (Y, 'It is a common initial rhythm in sudden cardiac death.', 'Sudden cardiac death often begins with ventricular tachycardia that degenerates into ventricular fibrillation.'),
   (N, 'The client is likely to report palpitations and mild dyspnea.', 'A client in ventricular fibrillation is unresponsive. These symptoms fit atrial fibrillation.'),
   (N, 'The atria are fibrillating while the ventricles contract normally.', 'That describes atrial fibrillation, in which QRS complexes are present.')],
  'In <b>ventricular fibrillation</b>, many small re-entry circuits fire at once. Sudden cardiac death is an unexpected death from a cardiac cause, usually within 1 hour of the onset of symptoms.',
  f + fig(table('sata2-scd', 'Who is at risk of sudden cardiac death?', ['Group', 'Cause'], [['Adults over about 35 years', 'Coronary heart disease, previous infarction, heart failure with a low ejection fraction'], ['Young athletes', 'Hypertrophic cardiomyopathy, inherited channel disorders (long QT syndrome), myocarditis'], ['Any age', 'Severe aortic stenosis, hypokalemia, hypomagnesemia, hypoxemia']], 'V-fib: no output, no pulse, no time.'), '', ''),
  'Look at the client before the monitor. An organized contraction is impossible without a QRS complex, so there is no pulse.', R['vf'], image=im['image'])

# ------------------------------------------------------------------ 5
outcome('Cardiac dysrhythmias')
im, f = ecg(4, 'The same strip, marked: unequal distances between R waves and a quivering baseline', 'Atrial fibrillation with a ventricular rate of about 90 beats/min.')
q('Rhythm strip: irregular pulse', 'manifestations',
  ('The nurse is assessing a 78-year-old client with hypertension who reports palpitations. The rhythm strip is shown.', 'Which of the following findings are associated with this rhythm?'),
  [(Y, 'Absent P waves with an irregular, wavy baseline', 'The atria quiver instead of contracting. The small irregular waves are fibrillatory (f) waves.'),
   (Y, 'Irregularly irregular pulse', 'The AV node lets impulses through at random, so the distances between beats follow no pattern.'),
   (Y, 'Radial pulse slower than the apical pulse', 'This is a pulse deficit. Some early beats eject too little blood to reach the wrist.'),
   (Y, 'Fatigue and dyspnea on exertion', 'Loss of the atrial contraction reduces ventricular filling by up to about 20% to 30%, so the cardiac output falls.'),
   (Y, 'Increased risk of ischemic stroke', 'Blood stagnates in the left atrial appendage, a thrombus forms, and an embolus can reach the brain.'),
   (N, 'Prolonged PR interval', 'Without P waves there is no PR interval to measure.'),
   (N, 'Wide, bizarre QRS complexes', 'The QRS complexes are narrow because the impulse still travels through the normal ventricular pathway.')],
  '<b>Atrial fibrillation</b> is the most common sustained dysrhythmia. Risk factors are older age, hypertension, heart failure, coronary heart disease, mitral valve disease, hyperthyroidism, heavy alcohol intake, obstructive sleep apnea and recent cardiac surgery.',
  f + FIVE, 'Irregularly irregular + no P waves = atrial fibrillation. Then follow the blood: stasis in the atrium, thrombus, embolus, stroke.', R['af'], image=im['image'])
im, f = ecg(5, 'The same strip, marked: wide, regular complexes at about 170 beats/min', 'Monomorphic ventricular tachycardia.')
q('Rhythm strip: palpitations and syncope', 'manifestations',
  ('The nurse is caring for a client who had a myocardial infarction 2 days ago and now reports feeling faint. The monitor displays the rhythm shown.', 'Which of the following statements about this rhythm are accurate?'),
  [(Y, 'The QRS complexes are wide.', 'The impulse arises in the ventricle and spreads from cell to cell, outside the fast conduction pathway.'),
   (Y, 'The rate is faster than 100 beats/min.', 'There are 16 to 17 complexes in 6 seconds: about 170 beats/min.'),
   (Y, 'The rhythm can cause hypotension and syncope.', 'The ventricles have too little time to fill, so the stroke volume falls.'),
   (Y, 'The rhythm can deteriorate into ventricular fibrillation.', 'This is a frequent path to sudden cardiac death.'),
   (Y, 'The client may or may not have a pulse.', 'Some clients remain awake with a pulse. Others lose cardiac output completely.'),
   (N, 'A P wave is related to each QRS complex.', 'Atrial and ventricular activity are dissociated. The P waves are hidden.'),
   (N, 'The rhythm is sinus tachycardia.', 'Sinus tachycardia has narrow QRS complexes, each preceded by a P wave.')],
  '<b>Ventricular tachycardia</b> is three or more consecutive ventricular complexes at more than 100 beats/min. The usual cause is re-entry around a scar or an area of ischemia.',
  f + fig(compare('sata2-vtvf', 'V-tach or V-fib?', [('Ventricular tachycardia', 'organized', 'amber', ['Wide, regular, each complex alike', 'Pulse present or absent', 'Palpitations, hypotension, syncope']), ('Ventricular fibrillation', 'chaotic', 'red', ['No complexes, no pattern', 'Never a pulse', 'Unresponsive'])], 'Tachycardia = a row of identical hills. Fibrillation = a scribble.'), '', ''),
  'Wide and fast is ventricular until proved otherwise.', R['vt'], image=im['image'])
im, f = ecg(6, 'The same strip, marked: two early wide complexes, each followed by a pause', 'Sinus rhythm with two premature ventricular complexes.')
q('Rhythm strip: skipped beats', 'manifestations',
  ('The nurse is assessing a client who reports “skipped beats”. The rhythm strip is shown.', 'Which of the following statements are accurate?'),
  [(Y, 'Two of the QRS complexes occur earlier than expected.', 'The third and the sixth complexes are premature.'),
   (Y, 'The early complexes are wide and have no preceding P wave.', 'They arise in the ventricle, so the atria are not activated first.'),
   (Y, 'A compensatory pause follows each early complex.', 'The next sinus impulse finds the ventricle refractory. The client feels the pause as a skipped beat.'),
   (Y, 'Hypokalemia can cause this finding.', 'Hypokalemia, hypomagnesemia, hypoxia and ischemia make ventricular cells more irritable.'),
   (N, 'The early complexes originate in the sinoatrial node.', 'A sinus beat has a P wave and a narrow QRS complex.'),
   (N, 'The finding always indicates serious heart disease.', 'Premature ventricular complexes are very common in healthy people. Frequent or consecutive ones are more concerning.')],
  '<b>Premature ventricular complexes (PVCs)</b> come from an irritable focus in the ventricle. Three or more in a row at more than 100 beats/min are ventricular tachycardia.',
  f + fig(mnemonic('sata2-pvc', 'PVC: read the letters', [('P', 'Premature', 'Earlier than the next expected beat'), ('V', 'Ventricular and very wide', 'No P wave in front'), ('C', 'Compensatory pause', 'A rest before the next normal beat')], None, 'red'), '', ''),
  'March out the normal beats with the edge of a paper. Whatever comes early is ectopic; narrow or wide tells you from where.', R['pvc'], image=im['image'])
im, f = ecg(7, 'The same strip, marked: a P wave before every narrow QRS complex at 130 beats/min', 'Sinus tachycardia.')
q('Rhythm strip: causes of a fast rhythm', 'etiology',
  ('The nurse is caring for an adult client whose rhythm strip is shown.', 'Which of the following conditions could be the cause of this rhythm?'),
  [(Y, 'Fever', 'Each degree Celsius raises the metabolic rate and the heart rate.'),
   (Y, 'Hypovolemia', 'The stroke volume falls, so the heart rate rises to maintain the cardiac output.'),
   (Y, 'Anemia', 'Less hemoglobin carries less oxygen. A faster rate delivers it more quickly.'),
   (Y, 'Hyperthyroidism', 'Thyroid hormone increases the metabolic rate and the sensitivity to catecholamines.'),
   (Y, 'Acute pain', 'Pain activates the sympathetic nervous system.'),
   (N, 'Hypothyroidism', 'A low metabolic rate causes bradycardia.'),
   (N, 'Increased vagal tone', 'Vagal (parasympathetic) stimulation slows the sinoatrial node.'),
   (N, 'Complete blockage of the atrioventricular node', 'This causes a slow ventricular rate, with P waves unrelated to the QRS complexes.')],
  'The strip shows <b>sinus tachycardia</b>: a rate above 100 beats/min (here 130) with a P wave before every narrow QRS complex. It is a normal response to a stressor and points to a cause that must be found.',
  f, 'Name the rhythm first. Then ask “does this condition need more cardiac output, or activate the sympathetic system?” If yes, it fits.', R['arr'], image=im['image'])
im, f = ecg(8, 'The same strip, marked: a P wave before every QRS complex, slow and regular', 'Sinus bradycardia.')
q('Rhythm strip: a slow rhythm', 'manifestations',
  ('The nurse is assessing a client whose rhythm strip is shown.', 'Which of the following statements are accurate?'),
  [(Y, 'The rhythm is sinus bradycardia.', 'Every narrow QRS complex follows a P wave with a normal PR interval, at about 40 beats/min.'),
   (Y, 'The rhythm can be a normal finding in an endurance athlete.', 'Training increases the stroke volume and the vagal tone, so fewer beats are needed.'),
   (Y, 'The client may experience dizziness or syncope.', 'Cardiac output = heart rate × stroke volume. If the stroke volume cannot rise, the output falls.'),
   (Y, 'Hypothyroidism can cause this rhythm.', 'A low metabolic rate slows the sinoatrial node.'),
   (N, 'The rhythm is third-degree AV block.', 'Every P wave is conducted, with a constant PR interval.'),
   (N, 'The client must have symptoms at this heart rate.', 'Many clients have none. Symptoms depend on the cardiac output, not on the number alone.')],
  '<b>Sinus bradycardia</b> is a sinus rhythm slower than 60 beats/min. Other causes are vagal stimulation (straining, vomiting), hypothermia and increased intracranial pressure.',
  f + fig(compare('sata2-brady', 'Fast or slow sinus rhythm?', [('Sinus tachycardia', 'above 100 beats/min', 'red', ['Fever, pain, anxiety', 'Hypovolemia, anemia, hypoxia', 'Hyperthyroidism', 'Heart failure, pulmonary embolism']), ('Sinus bradycardia', 'below 60 beats/min', 'blue', ['Athletes, sleep', 'Vagal stimulation', 'Hypothyroidism, hypothermia', 'Inferior infarction, increased intracranial pressure'])], 'Same normal complexes: only the speed differs.'), '', ''),
  'P, QRS, P, QRS: if each pair looks normal, the rhythm is sinus and only the rate gives it its name.', R['arr'], image=im['image'])

# ------------------------------------------------------------------ 6
outcome('Conduction disturbances: first-, second- and third-degree AV block')
im, f = ecg(9, 'The same strip, marked: a PR interval of 0.34 second in every beat', 'First-degree AV block.')
q('Rhythm strip: AV conduction (1)', 'manifestations',
  ('The nurse is reviewing the rhythm strip shown. The client has no symptoms.', 'Which of the following statements are accurate?'),
  [(Y, 'The PR interval is longer than 0.20 second.', 'It measures 8 to 9 small squares, about 0.34 second.'),
   (Y, 'The PR interval is the same in every beat.', 'A constant, long PR interval is the hallmark of first-degree block.'),
   (Y, 'Every P wave is followed by a QRS complex.', 'Conduction is delayed, not blocked. No beat is dropped.'),
   (N, 'The ventricular rhythm is irregular.', 'The distances between R waves are equal.'),
   (N, 'The atria and the ventricles beat independently.', 'This describes third-degree block.'),
   (N, 'The QRS complexes are wide because the impulse starts in the ventricle.', 'The complexes are narrow. The impulse starts in the sinoatrial node.')],
  'In <b>first-degree AV block</b>, every impulse reaches the ventricles but is slowed, usually in the AV node. Causes include high vagal tone, athletic training, ischemia, myocarditis and rheumatic fever.',
  f + BLOCKS(), 'Count the small squares from the start of P to the start of QRS. More than 5 = prolonged. Then check whether any QRS complex is missing.', R['avb'], image=im['image'])
im, f = ecg(10, 'The same strip, marked: the PR interval lengthens in three beats, then a P wave has no QRS complex', 'Second-degree AV block, Mobitz type I (Wenckebach).')
q('Rhythm strip: AV conduction (2)', 'manifestations',
  ('The nurse is reviewing the rhythm strip shown.', 'Which of the following findings are present?'),
  [(Y, 'PR interval that lengthens from beat to beat', 'The AV node tires and conducts each impulse more slowly.'),
   (Y, 'P wave that is not followed by a QRS complex', 'After the third conducted beat, one impulse is not conducted at all.'),
   (Y, 'Shortest PR interval directly after the pause', 'The node has rested, and the cycle starts again.'),
   (N, 'Constant PR interval before the dropped beat', 'This would be Mobitz type II.'),
   (N, 'No relationship between P waves and QRS complexes', 'In each group the P waves are conducted. Complete dissociation is third-degree block.'),
   (N, 'Premature wide QRS complexes', 'The QRS complexes are narrow and none of them comes early.')],
  'This is <b>second-degree AV block, Mobitz type I (Wenckebach)</b>. The block is nearly always in the AV node. It can be caused by high vagal tone or an inferior infarction, often causes no symptoms, and usually progresses slowly if at all.',
  f + BLOCKS(), 'When a QRS complex is missing, look back at the PR intervals before the gap. Growing = type I. Constant = type II.', R['avb'], image=im['image'])
im, f = ecg(11, 'The same strip, marked: constant PR intervals, and every third P wave without a QRS complex', 'Second-degree AV block, Mobitz type II, with 3:2 conduction.')
q('Rhythm strip: AV conduction (3)', 'manifestations',
  ('The nurse is caring for a client with an anterior myocardial infarction who reports light-headedness. The rhythm strip is shown.', 'Which of the following statements are accurate?'),
  [(Y, 'The PR interval of the conducted beats is constant.', 'There is no warning before the QRS complex disappears.'),
   (Y, 'Some P waves are not followed by a QRS complex.', 'Every third impulse is blocked.'),
   (Y, 'The block is usually below the AV node.', 'It lies in the bundle of His or the bundle branches, which an anterior infarction can damage.'),
   (Y, 'The rhythm can progress suddenly to third-degree block.', 'This is why type II is more dangerous than type I.'),
   (N, 'The PR interval lengthens until a beat is dropped.', 'This describes Mobitz type I (Wenckebach).'),
   (N, 'The finding is normal in a well-trained athlete.', 'Type II is always pathological. Type I and first-degree block can be normal in athletes.'),
   (N, 'The dropped beats are caused by failure of the sinoatrial node.', 'The P waves continue at regular intervals, so the sinoatrial node is working.')],
  'This is <b>second-degree AV block, Mobitz type II</b>. The conduction system below the AV node fails abruptly, usually because of structural disease such as infarction or fibrosis.',
  f + BLOCKS(), 'Type II has two strikes against it: two (or more) P waves for some QRS complexes, and a high risk of complete block.', R['avb'], image=im['image'])
im, f = ecg(12, 'The same strip, marked: regular P waves and regular wide QRS complexes that are unrelated', 'Third-degree (complete) AV block with a ventricular escape rhythm.')
q('Rhythm strip: AV conduction (4)', 'manifestations',
  ('The nurse is assessing a client who had a syncopal episode. The rhythm strip is shown.', 'Which of the following findings are consistent with this rhythm?'),
  [(Y, 'P waves and QRS complexes that are unrelated', 'No atrial impulse reaches the ventricles (AV dissociation).'),
   (Y, 'More P waves than QRS complexes', 'The atria beat about 80 times and the ventricles about 30 times a minute.'),
   (Y, 'Wide QRS complexes', 'An escape pacemaker in the ventricle has taken over and the impulse spreads slowly.'),
   (Y, 'Heart rate of 20 to 40 beats/min at the radial pulse', 'This is the intrinsic rate of the ventricles.'),
   (Y, 'Hypotension and confusion', 'The very slow rate lowers the cardiac output and the cerebral perfusion.'),
   (N, 'Irregularly irregular radial pulse', 'This is found in atrial fibrillation. Here the escape rhythm is slow and regular.'),
   (N, 'PR interval that is prolonged but constant', 'This describes first-degree block. Here the PR distance is different every time.')],
  'In <b>third-degree (complete) AV block</b>, atria and ventricles each follow their own pacemaker. Transient loss of output causes syncope (Stokes-Adams attacks). Causes include infarction, fibrosis of the conduction system with age, and damage during cardiac surgery.',
  f + BLOCKS(), 'March out the P waves, then the QRS complexes, separately. If both are regular but do not match, the block is complete.', R['avb'], image=im['image'])

# ------------------------------------------------------------------ 7
outcome('Heart failure, left- and right-sided')
q('Left-sided heart failure', 'manifestations',
  ('The nurse is assessing a client with left-sided heart failure.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Crackles in the lung bases', 'Blood backs up into the pulmonary veins, hydrostatic pressure rises and fluid enters the alveoli.'),
   (Y, 'Orthopnea', 'Lying flat returns blood from the legs to congested lungs.'),
   (Y, 'Waking at night with dyspnea', 'Paroxysmal nocturnal dyspnea develops several hours after lying down, as edema fluid is reabsorbed.'),
   (Y, 'S3 heart sound', 'Rapid filling of a dilated, overfilled ventricle causes the extra sound.'),
   (Y, 'Fatigue and decreased exercise tolerance', 'This is the forward effect: too little blood reaches the muscles.'),
   (N, 'Jugular venous distention', 'This shows congestion of the systemic veins, which is a sign of right-sided failure.'),
   (N, 'Enlarged, tender liver', 'Hepatic congestion is a sign of right-sided failure.'),
   (N, 'Ascites', 'Raised pressure in the abdominal veins is a sign of right-sided failure.')],
  'The left ventricle pumps into the body and receives blood from the lungs. When it fails, blood <b>backs up into the lungs</b> (backward effect) and the organs receive too little (forward effect).',
  fig('hf-body', 'Body map of left-sided findings in the lungs and heart and right-sided findings in the neck, liver, abdomen and lower limbs', 'Left = Lungs. Right = Rest of the body.'),
  'For each option ask “lungs or the rest of the body?” Lungs and low output = left.', R['chf'])
q('Right-sided heart failure', 'manifestations',
  ('The nurse is assessing a client with cor pulmonale due to chronic obstructive pulmonary disease (COPD).', 'Which of the following findings indicate right-sided heart failure?'),
  [(Y, 'Jugular venous distention', 'The right ventricle cannot accept the returning blood, so the superior vena cava and neck veins fill.'),
   (Y, 'Pitting edema of both ankles', 'Raised venous pressure pushes fluid out of the capillaries, and gravity collects it in the lowest areas.'),
   (Y, 'Enlarged, tender liver', 'Blood backs up through the inferior vena cava into the hepatic veins.'),
   (Y, 'Anorexia and early satiety', 'The congested liver and intestine, and ascites, cause abdominal fullness.'),
   (Y, 'Weight gain of 3 kg in 1 week', 'One kilogram of rapid weight gain is about one litre of retained fluid.'),
   (N, 'Pink, frothy sputum', 'This is a sign of acute pulmonary edema from left-sided failure.'),
   (N, 'Swelling of one calf only', 'Unilateral edema suggests deep vein thrombosis. Heart failure causes bilateral edema.'),
   (N, 'Barrel-shaped chest', 'This is a sign of the COPD itself (hyperinflation), not of heart failure.')],
  'Chronic hypoxia constricts the pulmonary arteries and raises the afterload of the right ventricle. Right ventricular enlargement and failure due to lung disease is called <b>cor pulmonale</b>. Overall, the most common cause of right-sided failure is <b>left-sided failure</b>.',
  fig(compare('sata2-hfsides', 'Follow the blood backward', [('Left ventricle fails', 'blood backs up into the lungs', 'red', ['Causes: coronary heart disease, hypertension, aortic and mitral valve disease', 'Crackles, orthopnea, paroxysmal nocturnal dyspnea', 'Pink, frothy sputum when severe']), ('Right ventricle fails', 'blood backs up into the body', 'blue', ['Causes: left-sided failure, COPD, pulmonary hypertension, right ventricular infarction', 'Jugular venous distention, edema, ascites', 'Enlarged liver, weight gain'])], 'Both sides: fatigue, tachycardia, decreased urine output.'), '', ''),
  'Start at the failing chamber and walk backward: right ventricle, right atrium, venae cavae, then neck, liver, abdomen and ankles.', R['rhf'])
q('Compensation and remodelling in heart failure', 'pathogenesis',
  ('The student nurse is studying how the body responds to a decreased cardiac output in heart failure.', 'Which of the following statements are accurate?'),
  [(Y, 'Sympathetic activation increases the heart rate and contractility.', 'Baroreceptors detect the lower pressure. In the long term, the extra work and oxygen demand harm the myocardium.'),
   (Y, 'The kidneys release renin because their perfusion is reduced.', 'Renin starts the renin-angiotensin-aldosterone system (RAAS).'),
   (Y, 'Aldosterone causes sodium and water retention, which increases preload.', 'This helps at first and later causes congestion and edema.'),
   (Y, 'Angiotensin II constricts arterioles, which increases afterload.', 'The weak ventricle has to pump against a higher resistance. Angiotensin II also promotes fibrosis.'),
   (Y, 'The stretched ventricles release B-type natriuretic peptide (BNP).', 'BNP promotes the loss of sodium and water, but too weakly to balance the other systems. A high level supports the diagnosis.'),
   (N, 'Ventricular hypertrophy permanently corrects the cardiac output.', 'A thick wall is stiffer and needs more oxygen. Remodelling makes the failure worse.'),
   (N, 'The ejection fraction is low in all clients with heart failure.', 'In heart failure with preserved ejection fraction, the ventricle contracts well but fills poorly (diastolic dysfunction).')],
  'The body reacts as if blood had been lost: it raises the rate, the resistance and the volume. In a failing heart this starts a <b>vicious circle</b>.',
  fig('sata2-hfloop', 'Flow chart: low cardiac output activates the sympathetic nervous system and RAAS, which raise preload and afterload and worsen the ventricle', 'Compensation helps for hours and harms over months.') +
  fig(compare('sata2-ef', 'Two kinds of left ventricular failure', [('Systolic', 'reduced ejection fraction (40% or less)', 'red', ['Cannot SQUEEZE', 'Infarction, dilated cardiomyopathy, myocarditis']), ('Diastolic', 'preserved ejection fraction (50% or more)', 'blue', ['Cannot RELAX and fill', 'Long-standing hypertension, older age, hypertrophic or restrictive cardiomyopathy'])], None), '', ''),
  'Connect hormone and effect: aldosterone = volume (preload), angiotensin II = vessels (afterload). Be suspicious of “all” and “permanently”.', R['hf'])

# ------------------------------------------------------------------ 8
outcome('Shock: hypovolemic, cardiogenic and distributive')
q('Early and late hypovolemic shock', 'manifestations',
  ('The nurse is assessing a client with a ruptured spleen after a motor vehicle collision. The blood pressure is 112/90 mm Hg.', 'Which of the following findings would be consistent with the <b>compensatory</b> stage of hypovolemic shock?'),
  [(Y, 'Heart rate of 118 beats/min', 'Baroreceptors detect the lower volume and activate the sympathetic system. Tachycardia is an early sign.'),
   (Y, 'Cool, pale, clammy skin', 'Vasoconstriction directs blood from the skin to the heart and brain.'),
   (Y, 'Narrowed pulse pressure', 'Here it is 22 mm Hg (normal about 40). Vasoconstriction raises the diastolic pressure while the stroke volume falls.'),
   (Y, 'Decreased urine output', 'Renal vasoconstriction, aldosterone and antidiuretic hormone conserve fluid.'),
   (Y, 'Restlessness and anxiety', 'Catecholamines and a slight reduction in cerebral perfusion cause an early change in mental status.'),
   (N, 'Blood pressure of 72/40 mm Hg', 'Marked hypotension shows that compensation has failed: the progressive stage.'),
   (N, 'Warm, flushed skin with a bounding pulse', 'This is typical of early septic (distributive) shock.'),
   (N, 'Jugular venous distention', 'In hypovolemia the neck veins are flat. Distention suggests cardiogenic or obstructive shock.')],
  'Less volume means less preload, less stroke volume and less cardiac output. In the compensatory stage the blood pressure is maintained by a higher rate and resistance. <b>Hypotension is a late sign</b>: in adults it usually appears after a loss of about 30% of the blood volume.',
  fig('sata2-bleed', 'Flow chart of hypovolemia: loss of volume, sympathetic response, fluid retention, then failure of compensation', 'The signs in order of appearance.') +
  fig(table('sata2-stages', 'Stages of shock', ['Stage', 'What happens', 'Findings'], [['Compensatory', 'Sympathetic system, RAAS and ADH maintain perfusion', 'Tachycardia, cool skin, narrow pulse pressure, normal systolic pressure'], ['Progressive', 'Compensation fails; anaerobic metabolism', 'Hypotension, confusion, oliguria, rising lactate'], ['Refractory', 'Irreversible cell damage', 'Multiple organ failure, no response to treatment']], None), '', ''),
  'The word “compensatory” decides the answer. Choose signs of the body fighting back, not signs that it has lost.', R['shock'])
q('Cardiogenic shock after infarction', 'manifestations',
  ('The nurse is caring for a client with an extensive anterior myocardial infarction. Cardiogenic shock is suspected.', 'Which of the following findings would be consistent with cardiogenic shock?'),
  [(Y, 'Crackles throughout both lungs', 'The left ventricle cannot empty. Blood backs up and causes pulmonary edema.'),
   (Y, 'Jugular venous distention', 'Filling pressures are high because the heart cannot pump the returning blood forward.'),
   (Y, 'Cool, mottled extremities with delayed capillary refill', 'Cardiac output is low and the vessels constrict.'),
   (Y, 'Urine output of 15 mL/h', 'The kidneys are poorly perfused. The expected minimum is about 0.5 mL/kg/h.'),
   (N, 'Warm, dry, flushed skin', 'This indicates vasodilation, as in early septic shock.'),
   (N, 'Flat neck veins when supine', 'Flat veins point to hypovolemic shock.'),
   (N, 'Decreased systemic vascular resistance', 'The resistance is <b>increased</b> by compensatory vasoconstriction. Low resistance defines distributive shock.')],
  'In cardiogenic shock the <b>pump fails</b> while the blood volume is adequate. The most common cause is a large infarction of the left ventricle. Others are dysrhythmia, myocarditis and acute valve rupture.',
  fig(compare('sata2-cardhypo', 'Both are cold and hypotensive: look at the neck and the lungs', [('Cardiogenic', 'the pump', 'red', ['Distended neck veins', 'Crackles, dyspnea, S3', 'Preload HIGH']), ('Hypovolemic', 'the volume', 'blue', ['Flat neck veins', 'Clear lungs', 'Preload LOW'])], 'Cold and wet = cardiogenic. Cold and dry = hypovolemic.'), '', ''),
  'All shock shares hypotension, tachycardia and oliguria. Find the finding that is unique to the type: congestion means the pump has failed.', R['shock'])
q('Early septic shock', 'manifestations',
  ('The nurse is assessing a client with urosepsis who is developing septic shock.', 'Which of the following findings would be expected in the <b>early (warm)</b> phase?'),
  [(Y, 'Warm, flushed skin', 'Inflammatory mediators and nitric oxide dilate the vessels.'),
   (Y, 'Bounding peripheral pulses', 'A high cardiac output meets a low resistance.'),
   (Y, 'Hypotension', 'Blood pressure = cardiac output × systemic vascular resistance. The resistance has fallen.'),
   (Y, 'New confusion', 'This is often the first sign in an older adult.'),
   (N, 'Cool, mottled extremities', 'These appear in the late (cold) phase, when the cardiac output falls.'),
   (N, 'Bradycardia', 'Tachycardia is expected. Hypotension with <b>bradycardia</b> suggests neurogenic shock.'),
   (N, 'Increased systemic vascular resistance', 'The resistance is decreased. This is the defining feature of distributive shock.')],
  'In <b>distributive shock</b> the volume is normal but the “container” is too large: vasodilation and leaking capillaries cause a relative hypovolemia. Microthrombi and impaired mitochondria add to the cellular hypoxia, so lactate rises.',
  fig(table('sata2-dist', 'Three types of distributive shock', ['Type', 'Cause', 'Distinguishing finding'], [['Septic', 'Infection: cytokines, nitric oxide', 'Fever, warm skin, source of infection'], ['Anaphylactic', 'IgE-mediated release of histamine', 'Urticaria, angioedema, wheezing, stridor within minutes'], ['Neurogenic', 'Spinal cord injury, usually above T4–T6: loss of sympathetic tone', 'BRADYcardia with warm, dry skin below the injury']], 'Septic is hot, anaphylactic is itchy and wheezy, neurogenic is slow.'), '', ''),
  'Warm + hypotensive = distributive. Then use the heart rate: fast = septic or anaphylactic, slow = neurogenic.', R['sepsis'])
q('Matching the cause to the type of shock', 'etiology',
  ('The nurse is reviewing clients at risk for shock.', 'Which of the following clients are correctly matched with the type of shock for which they are at risk?'),
  [(Y, 'Client with burns to 40% of the body surface: hypovolemic shock', 'Plasma leaks through damaged capillaries. Hypovolemic shock does not require bleeding.'),
   (N, 'Client with severe vomiting and diarrhea: distributive shock', 'Loss of water and electrolytes lowers the volume: <b>hypovolemic</b> shock.'),
   (Y, 'Client with an acute, large left ventricular infarction: cardiogenic shock', 'Loss of contracting muscle lowers the stroke volume.'),
   (Y, 'Client stung by a wasp, with wheezing and urticaria: distributive shock', 'Anaphylactic shock is a distributive shock: histamine dilates the vessels.'),
   (N, 'Client with a complete spinal cord injury at C6: cardiogenic shock', 'Neurogenic shock is a <b>distributive</b> shock: sympathetic tone is lost below the injury, and the vessels dilate.'),
   (N, 'Client with a ruptured ectopic pregnancy: cardiogenic shock', 'Internal bleeding causes <b>hypovolemic</b> shock.'),
   (N, 'Client with gram-negative bacteremia: hypovolemic shock', 'Septic shock is <b>distributive</b>. Fluid leaks as well, but the primary problem is vasodilation.')],
  'The circulation needs three things: a <b>pump</b> (heart), <b>volume</b> (blood) and <b>vessels</b> with normal tone. Each type of shock is the failure of one of them. Obstructive shock (for example, cardiac tamponade or massive pulmonary embolism) is a mechanical blockage.',
  fig(table('sata2-shock', 'Hemodynamics of shock', ['', 'Hypovolemic', 'Cardiogenic', 'Distributive (early septic)'], [['What fails', 'Volume', 'Pump', 'Vessels'], ['Preload', 'Low', 'HIGH', 'Low'], ['Cardiac output', 'Low', 'Low', 'Normal or HIGH'], ['Systemic vascular resistance', 'High', 'High', 'LOW'], ['Skin', 'Cool, clammy', 'Cool, clammy', 'WARM, flushed'], ['Neck veins', 'Flat', 'Distended', 'Flat']], 'Each column has its own “odd one out”. In cardiogenic shock it is the preload; in distributive shock it is the resistance.'), '', ''),
  'Translate each client into pump, volume or vessels before reading the type of shock.', R['shock'])

# ------------------------------------------------------------------ 9
outcome('Alterations in blood flow: peripheral arterial disease, venous insufficiency, edema')
q('Peripheral arterial disease', 'manifestations',
  ('The nurse is assessing the lower limbs of a client with chronic peripheral arterial disease.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Cramping calf pain when walking that stops with rest', 'This is intermittent claudication, the hallmark: the muscle needs more oxygen than the narrowed artery can deliver.'),
   (Y, 'Thin, shiny skin with little hair', 'Chronic ischemia deprives the skin and hair follicles of nutrients.'),
   (Y, 'Weak or absent pedal pulses', 'Little blood passes the narrowing.'),
   (Y, 'Pallor when the leg is elevated and dark redness when it hangs down', 'Gravity has to help the blood reach the foot. The redness is called dependent rubor.'),
   (Y, 'Painful, pale, “punched-out” ulcer on the tip of a toe', 'Arterial ulcers form at the most distal points and over pressure points, where the perfusion is lowest.'),
   (N, 'Brown pigmentation around the ankles', 'Hemosiderin staining is a sign of chronic venous insufficiency.'),
   (N, 'Shallow, moist ulcer above the medial malleolus', 'This is the typical location and appearance of a venous ulcer.'),
   (N, 'Leg heaviness that is relieved by elevation', 'This is typical of venous disease. Elevation makes arterial pain worse.')],
  'Atherosclerosis narrows the arteries of the legs. The strongest risk factors are <b>smoking and diabetes</b>. Pain at rest, especially at night, shows that the limb is threatened.',
  fig(table('sata2-artven', 'Arterial or venous?', ['', 'Arterial: blood cannot get IN', 'Venous: blood cannot get OUT'], [['Pain', 'Claudication; worse with elevation', 'Heaviness, aching; better with elevation'], ['Pulses', 'Weak or absent', 'Present (edema can make them difficult to feel)'], ['Skin', 'Cool, pale, shiny, hairless', 'Warm, thick, brown pigmentation'], ['Edema', 'Usually absent', 'Present'], ['Ulcer', 'Toes, heel: round, pale, dry, painful', 'Medial ankle: shallow, irregular, moist']], 'Hang an Artery down, lift a Vein up.'), '', ''),
  'Picture a garden hose that is blocked before the foot (arterial) or after it (venous). Cold, pale and pulseless belongs to the first.', R['pad'])
q('Chronic venous insufficiency', 'manifestations',
  ('The nurse is assessing a client with chronic venous insufficiency of the right leg.', 'Which of the following findings would be consistent with this condition?'),
  [(Y, 'Edema that increases during the day', 'Standing raises the venous pressure, and fluid leaves the capillaries.'),
   (Y, 'Reddish brown pigmentation above the ankle', 'Red blood cells leak out and break down. The iron (hemosiderin) stains the skin.'),
   (Y, 'Varicose veins', 'Incompetent valves let blood flow back, and the superficial veins dilate.'),
   (Y, 'Shallow, moist ulcer near the medial malleolus', 'The venous pressure is highest here.'),
   (Y, 'Aching that improves when the legs are elevated', 'Elevation lets gravity drain the veins.'),
   (N, 'Cool foot with absent pulses', 'This indicates arterial disease.'),
   (N, 'Calf pain after walking one block that stops within minutes of standing still', 'This is arterial claudication. Standing makes venous discomfort worse.'),
   (N, 'Gangrene of the toes', 'Gangrene results from arterial occlusion.')],
  'Veins rely on <b>valves and the calf muscle pump</b>. When the valves fail, the pressure in the lower leg stays high. Risk factors are a previous deep vein thrombosis, older age, obesity, pregnancy and prolonged standing.',
  fig('sata2-edema', 'Flow chart from failed valves and venous hypertension to edema, brown pigmentation, stasis dermatitis and a venous ulcer', 'Why the changes appear at the ankle.') +
  fig(table('sata2-edemacause', 'Four causes of edema', ['Mechanism', 'Example'], [['Increased hydrostatic pressure', 'Venous insufficiency, right-sided heart failure, deep vein thrombosis'], ['Decreased oncotic pressure (low albumin)', 'Liver failure, nephrotic syndrome, malnutrition'], ['Increased capillary permeability', 'Inflammation, burns, sepsis, anaphylaxis'], ['Lymphatic obstruction', 'Lymph node removal, tumour']], 'Pushed out, not pulled back, leaking out, or not drained.'), '', ''),
  'Venous = Volume that cannot leave: swollen, warm, brown, better when raised.', R['cvi'])

# ------------------------------------------------------------------ 10
outcome('Thrombus and embolus formation (deep vein thrombosis)')
q('Deep vein thrombosis and embolism', 'manifestations',
  ('The nurse is assessing a client 5 days after hip arthroplasty.', 'Which of the following findings suggest deep vein thrombosis (DVT) or its most serious complication?'),
  [(Y, 'Right calf 4 cm larger than the left', 'A difference of more than 3 cm supports the diagnosis. The thrombus blocks venous return in one leg.'),
   (Y, 'Warmth and erythema of one calf', 'The thrombus causes local inflammation of the vein wall.'),
   (Y, 'Tenderness along the deep veins of one leg', 'This is one of the typical signs. Many clients with DVT, however, have no symptoms.'),
   (Y, 'Sudden dyspnea with pleuritic chest pain', 'The thrombus may have travelled through the right side of the heart to the lungs: pulmonary embolism.'),
   (N, 'Cold, pale, pulseless foot', 'This indicates acute <b>arterial</b> occlusion.'),
   (N, 'Equal pitting edema of both ankles', 'Bilateral edema suggests a systemic cause such as heart failure.'),
   (N, 'Sudden facial droop and arm weakness', 'An embolus from a leg vein lodges in the lungs, not in the brain (unless there is an opening between the atria). Emboli to the brain usually come from the left side of the heart or the carotid arteries.')],
  'Three factors promote a venous thrombus (<b>Virchow triad</b>): stasis, endothelial injury and hypercoagulability. This client has all three: immobility, surgery on the limb, and the response to tissue injury.',
  fig(table('sata2-virchow', 'Virchow triad', ['Factor', 'Examples'], [['Stasis', 'Bed rest, long flights, paralysis, heart failure'], ['Endothelial injury', 'Surgery, trauma, intravenous catheter, previous DVT'], ['Hypercoagulability', 'Cancer, pregnancy, estrogen, dehydration, inherited thrombophilia such as factor V Leiden']], 'SHE: Stasis, Hypercoagulability, Endothelial injury.') , '', '') +
  fig(compare('sata2-emboli', 'Where does the embolus go?', [('From a leg vein', None, 'blue', ['Inferior vena cava, right side of the heart, pulmonary artery', 'Result: pulmonary embolism']), ('From the left side of the heart', None, 'red', ['Aorta, then any artery', 'Result: stroke, acute limb ischemia, bowel ischemia'])], 'Right goes to the lungs. Left goes to the rest.'), '', ''),
  'One leg = think thrombus. Two legs = think heart, liver or kidney. Then follow the vein to the lungs.', R['dvt'])

# ------------------------------------------------------------------ 11
outcome('Aneurysms')
q('Abdominal aortic aneurysm', 'manifestations',
  ('The nurse is assessing a 74-year-old male client who smokes and has a known abdominal aortic aneurysm.', 'Which of the following findings suggest that the aneurysm is expanding or rupturing?'),
  [(Y, 'New, severe back or flank pain', 'Blood leaks behind the peritoneum and irritates the nerves. Pain is the key warning sign.'),
   (Y, 'Hypotension with tachycardia', 'Blood loss leads to hypovolemic shock.'),
   (Y, 'Syncope', 'A sudden fall in blood pressure reduces the cerebral perfusion.'),
   (N, 'Visible abdominal pulsation that has not changed for 2 years', 'A pulsation is a sign of the aneurysm itself. New pain or tenderness would be concerning.'),
   (N, 'Cramping abdominal pain relieved by a bowel movement', 'This suggests a functional intestinal disorder.'),
   (N, 'Burning epigastric pain relieved by eating', 'This suggests a duodenal ulcer.')],
  'An aneurysm is a permanent dilation of a weakened arterial wall. The wall tension rises with the diameter, so <b>the larger the aneurysm, the higher the risk of rupture</b>. Smoking is the strongest risk factor, followed by older age, male sex, hypertension, family history and connective tissue disorders. Most aneurysms cause no symptoms until they expand.',
  fig('sata2-aaa', 'Dilated abdominal aorta below the renal arteries with a leak on the left side', 'Most abdominal aortic aneurysms lie below the renal arteries.') +
  fig(table('sata2-aneurysm', 'Three look-alikes', ['Term', 'What happens to the wall'], [['True aneurysm', 'All three layers bulge (fusiform: the whole circumference; saccular: one side)'], ['False aneurysm (pseudoaneurysm)', 'A hole in the wall; the blood is held by the surrounding tissue'], ['Dissection', 'The intima tears and blood splits the layers: sudden “tearing” chest or back pain']], 'Berry aneurysm in the circle of Willis: rupture causes a sudden, severe headache.'), '', ''),
  'Separate “has an aneurysm” from “is losing it”. New pain plus signs of shock means rupture.', R['aaa'])

# ------------------------------------------------------------------ 12
outcome('Valvular disease: stenosis and regurgitation')
q('Severe aortic stenosis', 'manifestations',
  ('The nurse is assessing an 80-year-old client with severe aortic stenosis.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Syncope during exertion', 'The narrow valve fixes the cardiac output. When the vessels in the muscles dilate, the blood pressure falls.'),
   (Y, 'Chest pain on exertion', 'The hypertrophied ventricle needs more oxygen than the coronary arteries can deliver, even without coronary disease.'),
   (Y, 'Systolic murmur that radiates to the neck', 'Turbulent flow through the narrow valve is transmitted to the carotid arteries.'),
   (Y, 'Weak, slowly rising carotid pulse', 'Blood leaves the ventricle slowly (pulsus parvus et tardus).'),
   (N, 'Widened pulse pressure with a bounding pulse', 'This is typical of chronic aortic <b>regurgitation</b>: a large stroke volume, then a rapid fall as blood leaks back.'),
   (N, 'Diastolic rumbling murmur at the apex', 'This is the murmur of mitral stenosis.'),
   (N, 'Irregularly irregular pulse with an opening snap', 'Atrial fibrillation and an opening snap after S2 are typical of mitral stenosis.')],
  'The left ventricle pumps against a narrow opening (<b>pressure overload</b>) and becomes hypertrophied. In older adults the usual cause is calcification; in younger adults, a congenital bicuspid valve; rheumatic disease is another cause. The prognosis worsens sharply when symptoms begin.',
  fig(mnemonic('sata2-sad', 'Aortic stenosis makes you SAD', [('S', 'Syncope', 'On exertion: fixed cardiac output'), ('A', 'Angina', 'Thick ventricle, high oxygen demand'), ('D', 'Dyspnea', 'Left ventricle failing: pulmonary congestion')], None, 'red'), '', '') +
  fig('sata2-murmurs', 'Timing of four murmurs between the heart sounds: aortic stenosis and mitral regurgitation in systole, aortic regurgitation and mitral stenosis in diastole', 'Timing of the murmurs.'),
  'Stenosis = narrow opening = weak, slow pulse. Regurgitation = leaking valve = bounding pulse.', R['a_s'])
q('Mitral valve disease and aortic regurgitation', 'pathogenesis',
  ('The student nurse is studying disorders of the heart valves.', 'Which of the following statements are accurate?'),
  [(Y, 'Mitral stenosis is most often a late result of rheumatic fever.', 'The leaflets thicken and fuse over years.'),
   (Y, 'Mitral stenosis increases the risk of atrial fibrillation.', 'The pressure in the left atrium rises and the chamber dilates. A thrombus can form there.'),
   (Y, 'Mitral regurgitation sends blood back into the left atrium during systole.', 'This volume overloads the left atrium and the left ventricle.'),
   (Y, 'Chronic aortic regurgitation causes a wide pulse pressure.', 'The systolic pressure rises with the large stroke volume, and the diastolic pressure falls as blood leaks back.'),
   (N, 'Aortic regurgitation causes a systolic murmur because the valve does not open.', 'The valve does not <b>close</b>. The murmur is diastolic, a high-pitched, blowing decrescendo.'),
   (N, 'Mitral stenosis first causes failure of the left ventricle.', 'The left ventricle is protected and under-filled. Pressure builds up in the left atrium, the lungs and then the right ventricle.')],
  '<b>Stenosis</b> means that a valve does not open fully: the chamber behind it pumps against pressure. <b>Regurgitation</b> means that it does not close fully: the same blood is pumped twice, which overloads the chamber with volume.',
  fig(table('sata2-valves', 'Four valve lesions of the left heart', ['Lesion', 'Common causes', 'Effect', 'Typical findings'], [['Aortic stenosis', 'Calcification, bicuspid valve', 'Pressure overload of the left ventricle', 'Syncope, angina, dyspnea; weak, slow pulse'], ['Aortic regurgitation', 'Bicuspid valve, aortic root dilation (Marfan syndrome), endocarditis', 'Volume overload of the left ventricle', 'Wide pulse pressure, bounding pulse; symptoms late'], ['Mitral stenosis', 'Rheumatic fever', 'Pressure overload of the left atrium', 'Dyspnea, atrial fibrillation, hemoptysis'], ['Mitral regurgitation', 'Mitral valve prolapse, infarction, dilated ventricle', 'Volume overload of the left atrium and ventricle', 'Dyspnea, fatigue, palpitations']], 'Stenosis = Stiff and Shut. Regurgitation = Returns.'), '', '') +
  fig('sata2-murmurs', 'Timing of four murmurs between the heart sounds', 'In systole the aortic valve is open. In diastole the mitral valve is open.'),
  'Ask two questions: which valve should be open now, and is the problem opening or closing? The timing of the murmur follows.', R['ms'])

# ------------------------------------------------------------------ 13
outcome('Rheumatic heart disease')
q('Acute rheumatic fever', 'manifestations',
  ('The nurse is assessing a 9-year-old client who had untreated streptococcal pharyngitis 3 weeks ago.', 'Which of the following findings would be consistent with acute rheumatic fever?'),
  [(Y, 'Joint pain and swelling that move from the knees to the wrists', 'Migratory polyarthritis of the large joints is the most common major manifestation.'),
   (Y, 'New heart murmur', 'Valvulitis, especially of the mitral valve, is the most consistent sign of carditis.'),
   (Y, 'Involuntary, jerking movements of the hands and face', 'Sydenham chorea can appear months after the infection.'),
   (Y, 'Painless nodules over the elbows', 'Subcutaneous nodules occur on the extensor surfaces of large joints, usually with carditis.'),
   (Y, 'Pink rash with clear centres and wavy borders on the trunk', 'This is erythema marginatum. It does not itch and spares the face.'),
   (N, 'Honey-coloured crusts around the mouth', 'This is impetigo, a skin infection.'),
   (N, 'Generalized petechiae with a low platelet count', 'This suggests immune thrombocytopenia or leukemia.'),
   (N, 'Bony swelling of the distal finger joints', 'These nodes are typical of osteoarthritis in older adults.')],
  'Rheumatic fever is a delayed <b>autoimmune</b> response to group A streptococcal pharyngitis. Repeated attacks scar the valves and cause <b>rheumatic heart disease</b>. Primary prevention is the prompt recognition and treatment of streptococcal pharyngitis.',
  fig(mnemonic('sata2-jones', 'Major criteria: JONES', [('J', 'Joints', 'Migratory polyarthritis'), ('O', 'The heart (draw the O as a heart)', 'Carditis: new murmur, friction rub'), ('N', 'Nodules', 'Subcutaneous, painless'), ('E', 'Erythema marginatum', 'Trunk and proximal limbs'), ('S', 'Sydenham chorea', 'Involuntary movements')], 'Minor criteria: fever, arthralgia, raised ESR or CRP, prolonged PR interval. Evidence of a streptococcal infection is also needed.', 'purple'), '', '') +
  fig('sata2-rheumatic', 'Flow chart from streptococcal pharyngitis through cross-reacting antibodies to a scarred mitral valve', 'From infection to valve disease.'),
  'Link the history (streptococcal infection 2 to 3 weeks earlier) with five body areas: joints, heart, nodules, skin, movements.', R['rf'])

# ------------------------------------------------------------------ 14
outcome('Pericarditis and myocarditis')
q('Acute pericarditis', 'manifestations',
  ('The nurse is assessing a client with acute viral pericarditis.', 'Which of the following findings would the nurse expect?'),
  [(Y, 'Sharp chest pain that increases with deep inspiration', 'Breathing and coughing move the inflamed pericardial layers.'),
   (Y, 'Chest pain that decreases when sitting up and leaning forward', 'This position reduces the contact of the heart with the inflamed parietal pericardium.'),
   (Y, 'Scratching sound heard over the left sternal border', 'The pericardial friction rub is the hallmark. It can come and go.'),
   (Y, 'ST elevation in almost all leads of the ECG', 'The inflammation is diffuse. In STEMI, the elevation is limited to the territory of one artery.'),
   (Y, 'Low-grade fever', 'Fever reflects the inflammation or the infection.'),
   (N, 'Chest pressure that occurs only with exertion', 'This describes stable angina.'),
   (N, 'Pain that is relieved by lying flat', 'Lying flat makes the pain of pericarditis worse.'),
   (N, 'Unequal blood pressures in the two arms with tearing back pain', 'This suggests aortic dissection.')],
  'The cause is usually viral or unknown (idiopathic). Others are myocardial infarction, cardiac surgery, uremia, autoimmune disease, cancer and tuberculosis. Two complications can follow: <b>pericardial effusion and tamponade</b>.',
  fig(compare('sata2-perimyo', 'Which layer is inflamed?', [('Pericarditis', 'the sac', 'amber', ['Sharp, pleuritic, positional pain', 'Friction rub', 'Diffuse ST elevation, PR depression']), ('Myocarditis', 'the muscle', 'red', ['Often 1 to 4 weeks after a viral illness', 'Fatigue, dyspnea, S3: new heart failure', 'Dysrhythmias, sudden death; can lead to dilated cardiomyopathy']), ('Endocarditis', 'the valves', 'purple', ['Fever with a new or changed murmur', 'Petechiae, emboli', 'Positive blood cultures'])], 'PERIcarditis: Pleuritic, Eased by leaning forward, Rub, Inflammation of the sac.'), '', ''),
  'Ask whether the pain changes with breathing or position. Pain from ischemia does not.', R['peri'])

# ------------------------------------------------------------------ 15
outcome('Pericardial effusion and cardiac tamponade')
q('Cardiac tamponade', 'manifestations',
  ('The nurse is caring for a client with a pericardial effusion.', 'Which of the following findings indicate that cardiac tamponade is developing?'),
  [(Y, 'Distended jugular veins', 'The compressed heart cannot fill, so blood backs up into the systemic veins.'),
   (Y, 'Muffled heart sounds', 'The fluid around the heart dampens the sound.'),
   (Y, 'Blood pressure falling from 128/76 to 88/70 mm Hg', 'Less filling means less stroke volume. The pulse pressure narrows as well.'),
   (Y, 'Systolic pressure 18 mm Hg lower during inspiration', 'This is pulsus paradoxus: a fall of more than 10 mm Hg.'),
   (N, 'Bounding pulses with warm skin', 'The cardiac output is low, so the pulses are weak and the skin is cool.'),
   (N, 'Flat neck veins', 'Flat veins suggest hypovolemia. In a client with tamponade who has also lost much blood, distention can be absent.'),
   (N, 'Widened pulse pressure', 'The pulse pressure <b>narrows</b>. A wide pulse pressure is found in aortic regurgitation or increased intracranial pressure.')],
  'The <b>speed</b> of accumulation matters more than the amount. The pericardium does not stretch quickly: 150 to 200 mL of blood after trauma can cause tamponade, whereas a litre or more may be tolerated when it collects over months.',
  fig('sata2-tamponade', 'Heart compressed by blood in the pericardial sac, and an arterial pressure tracing that falls during inspiration', 'Tamponade is a form of obstructive shock.') +
  fig(mnemonic('sata2-beck', 'Beck triad: three Ds', [('D', 'Distended jugular veins', None), ('D', 'Distant (muffled) heart sounds', None), ('D', 'Decreased arterial pressure', 'With a narrow pulse pressure')], 'Plus pulsus paradoxus and tachycardia.', 'red'), '', ''),
  'Look for the contradiction: hypotension together with FULL neck veins. That combination means that the heart is obstructed or failing, not empty.', R['tamp'])

# ------------------------------------------------------------------ 16
outcome('Cardiomyopathies: dilated, hypertrophic and restrictive')
q('Comparing the cardiomyopathies', 'pathogenesis',
  ('The student nurse is studying the three types of cardiomyopathy.', 'Which of the following statements are accurate?'),
  [(Y, 'In dilated cardiomyopathy, the ventricles enlarge and contract weakly.', 'The problem is systolic. The ejection fraction is low and emboli can form.'),
   (Y, 'Long-term heavy alcohol use can cause dilated cardiomyopathy.', 'Other causes are viral myocarditis, genetic variants, pregnancy and some chemotherapy drugs.'),
   (Y, 'Hypertrophic cardiomyopathy is usually inherited.', 'Most cases are autosomal dominant variants of sarcomere proteins, so first-degree relatives are at risk.'),
   (Y, 'Syncope during exercise can occur in hypertrophic cardiomyopathy.', 'The thick septum can obstruct the outflow, and dysrhythmias are frequent. It is a cause of sudden cardiac death in young athletes.'),
   (N, 'In restrictive cardiomyopathy, the ventricles are thin and overstretched.', 'They are <b>stiff</b>, of normal size, and fill poorly. Thin and stretched describes the dilated type.'),
   (N, 'Hypertrophic cardiomyopathy is caused by long-standing hypertension.', 'In hypertrophic cardiomyopathy the wall thickens <b>without</b> a cause such as hypertension or aortic stenosis.')],
  'A cardiomyopathy is a disease of the heart muscle itself. All three types can lead to <b>heart failure, dysrhythmia, thromboembolism and sudden death</b>, by different routes.',
  fig('sata2-cardiomyopathy', 'Cross-sections of a normal, dilated, hypertrophic and restrictive left ventricle', 'Compare the thickness of the wall with the size of the chamber.'),
  'Draw the ventricle for each option: big and floppy, thick and narrow, or stiff. Then ask whether it cannot squeeze or cannot fill.', R['hcm'])

# ------------------------------------------------------------------ 17
outcome('Primary and secondary hypertension')
q('Recognizing secondary hypertension', 'etiology',
  ('The nurse is reviewing the health records of clients with hypertension.', 'Which of the following clients are most likely to have <b>secondary</b> hypertension?'),
  [(Y, 'A 10-year-old with leg blood pressure lower than arm blood pressure', 'Coarctation of the aorta narrows the vessel beyond the arteries to the arms.'),
   (Y, 'A 45-year-old with hypokalemia and resistant hypertension', 'Excess aldosterone (primary aldosteronism) retains sodium and excretes potassium.'),
   (Y, 'A 38-year-old with episodes of severe headache, diaphoresis and palpitations', 'A pheochromocytoma releases catecholamines in bursts.'),
   (Y, 'A 60-year-old with chronic kidney disease', 'The damaged kidneys retain sodium and release renin. Renal disease is a leading secondary cause.'),
   (N, 'A 58-year-old with a family history of hypertension and a high-sodium diet', 'Heredity and diet are risk factors for <b>primary</b> hypertension.'),
   (N, 'A 66-year-old with gradually rising blood pressure and no other findings', 'A slow onset with age and no identifiable cause is typical of primary hypertension.')],
  'Primary (essential) hypertension accounts for about 85% to 90% of cases and has no single cause. Suspect a secondary cause when hypertension begins <b>very early, suddenly or severely, or resists treatment</b>. Most clients have no symptoms while the heart, brain, kidneys, retina and arteries are being damaged. Hypertension Canada (2025) defines hypertension in adults as 130/80 mm Hg or higher.',
  fig(table('sata2-htn', 'Organs damaged by hypertension', ['Organ', 'Process', 'Result'], [['Heart', 'High afterload', 'Left ventricular hypertrophy, heart failure, coronary heart disease'], ['Brain', 'Atherosclerosis; weakened small arteries', 'Ischemic or hemorrhagic stroke'], ['Kidneys', 'Nephrosclerosis', 'Chronic kidney disease'], ['Eyes', 'Damaged retinal arterioles', 'Retinopathy, loss of vision'], ['Aorta and limbs', 'Atherosclerosis, weakened wall', 'Aneurysm, dissection, peripheral arterial disease']], 'The silent killer: no symptoms until an organ is damaged.'), '', '') +
  fig(mnemonic('sata2-sechtn', 'Causes of secondary hypertension: ABCDE', [('A', 'Apnea and aldosteronism', None), ('B', 'Bad kidneys', 'Renal parenchymal or renovascular disease'), ('C', 'Coarctation, Cushing syndrome, catecholamines', 'Pheochromocytoma'), ('D', 'Drugs', 'For example, decongestants, NSAIDs, cocaine'), ('E', 'Endocrine disorders', 'Thyroid and parathyroid disease')], None, 'blue'), '', ''),
  'Look for a clue beyond the blood pressure. If the client has a second disease that explains it, the hypertension is secondary.', R['htn'])
write('NURS 1021', 2, 'Cardiovascular Disorders', when='2027-01-01T17:00:00.000Z')
