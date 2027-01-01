"""NURS 1021 Unit 7 (Urinary Disorders): 34 SATA questions on the 11 learning outcomes. python3 drafts/sata/unit7.py -> set_1021_u7_sata.json"""
from satakit import *
import unit7_figs
unit7_figs.main()
K = 'nephrology/'; GL = K + 'glomerular-disorders/'
R = dict(ua=('Evaluation of the Patient With Renal Issues', K + 'approach-to-the-patient-with-renal-issues/evaluation-of-the-patient-with-renal-issues'), prot=('Proteinuria', K + 'symptoms-of-nephrologic-disorders/proteinuria'), hema=('Hematuria', K + 'symptoms-of-nephrologic-disorders/hematuria'),
         pkd=('Autosomal Dominant Polycystic Kidney Disease (ADPKD)', K + 'cystic-kidney-disease/autosomal-dominant-polycystic-kidney-disease-adpkd'), cyst=('Overview of Cystic Kidney Disease', K + 'cystic-kidney-disease/overview-of-cystic-kidney-disease'),
         rcc=('Renal Cell Carcinoma', 'oncology/genitourinary-cancers/renal-cell-carcinoma'), uti=('Bacterial Urinary Tract Infections', 'infectious-diseases/urinary-tract-infections/bacterial-urinary-tract-infections'), stone=('Urinary Calculi', 'genitourinary-disorders/urinary-calculi/urinary-calculi'), obs=('Obstructive Uropathy', 'genitourinary-disorders/obstructive-uropathy/obstructive-uropathy'),
         glom=('Overview of Glomerular Disorders', GL + 'overview-of-glomerular-disorders'), pign=('Postinfectious Glomerulonephritis', GL + 'postinfectious-glomerulonephritis-pign'), nephrotic=('Overview of Nephrotic Syndrome', GL + 'overview-of-nephrotic-syndrome'), nephritic=('Overview of Nephritic Syndrome', GL + 'overview-of-nephritic-syndrome'),
         aki=('Acute Kidney Injury (AKI)', K + 'acute-kidney-injury/acute-kidney-injury-aki'), atn=('Acute Tubular Necrosis (ATN)', K + 'tubulointerstitial-diseases/acute-tubular-necrosis-atn'), ckd=('Chronic Kidney Disease', K + 'chronic-kidney-disease/chronic-kidney-disease'))
Y, N = True, False
plain = lambda s: re.sub(r'</?b>', '', s) if s else s
def T(name, title, head, rows, note=None): return fig(table('sata7-' + name, title, head, [[plain(c) for c in r] for r in rows], plain(note)), '', '')
def M(name, title, letters, note=None, col='blue'): return fig(mnemonic('sata7-' + name, title, letters, note, col), '', '')
def F(name, alt, cap): return fig('sata7-' + name, alt, cap)
def P3(name, title, a, b, c, note=None): return T(name, title, ['Level', 'Examples'], [['Primary', a], ['Secondary', b], ['Tertiary', c]], note)
CAST = lambda cap: F('casts', 'Six urinary casts: hyaline, red blood cell, white blood cell, muddy brown granular, fatty and waxy', cap)
PKD = lambda cap: F('pkd', 'Cross-sections of a normal kidney, a kidney with large cysts and a kidney with dilated collecting ducts', cap)
RCC = lambda cap: F('rcc', 'Kidney with a yellow tumour in the upper pole that grows into the renal vein', cap)
UTI = lambda cap: F('uti', 'Urinary tract with bacteria that ascend from the urethra to the kidney', cap)
STO = lambda cap: F('stones', 'Urinary tract with calculi in the renal pelvis, the ureter and the bladder', cap)
FIL = lambda cap: F('filter', 'Glomerular filter in three panels: normal, nephrotic with albumin in the urine, nephritic with red blood cells in the urine', cap)
AKI = lambda cap: F('aki', 'Urinary tract with three marked sites: the arteries, the kidney and the outflow tract', cap)
TUB = lambda cap: fig('real-tubule', 'Normal renal tubules beside injured tubules with debris in the lumen', cap)
UPR = 'Negative'

# ------------------------------------------------------------------ 1
outcome('Abnormal constituents of urine')
q('Abnormal constituents of urine', 'tests',
  ('The nurse is reviewing the results of several urinalyses.', 'Which of the following constituents are <b>abnormal</b> in the urine of an adult?'),
  [(Y, 'Glucose', 'The proximal tubule normally reabsorbs all filtered glucose. It appears when the blood glucose is above about 10 mmol/L.'),
   (Y, 'Protein in a large amount', 'The glomerular filter normally retains albumin. Persistent proteinuria is a marker of glomerular injury.'),
   (Y, 'Ketones', 'They appear when fat is the main source of energy, for example in diabetic ketoacidosis or starvation.'),
   (Y, 'Nitrites', 'Many gram-negative bacteria change urinary nitrate to nitrite.'),
   (N, 'Urea', 'Urea is the <b>normal</b> end product of protein metabolism. The kidneys excrete it.'),
   (N, 'Creatinine', 'Creatinine is a <b>normal</b> waste product of muscle. It is abnormal only when it accumulates in the blood.'),
   (N, 'Sodium', 'Sodium is a <b>normal</b> constituent. Its amount varies with intake and aldosterone.')],
  'Normal urine contains water, urea, creatinine, uric acid and electrolytes. An abnormal constituent means that <b>too much was filtered</b>, <b>the filter leaks</b>, or <b>something was added</b> along the urinary tract.',
  T('urine', 'Abnormal constituents and their meaning', ['Constituent', 'Term', 'Possible causes'], [['Glucose', 'Glucosuria', 'Diabetes mellitus'], ['Protein', 'Proteinuria', 'Glomerular disease, diabetic kidney disease, preeclampsia'], ['Red blood cells', 'Hematuria', 'Calculi, glomerulonephritis, cancer, infection'], ['Leukocytes', 'Pyuria', 'Urinary tract infection'], ['Bacteria, nitrites', 'Bacteriuria', 'Urinary tract infection'], ['Ketones', 'Ketonuria', 'Ketoacidosis, starvation'], ['Bilirubin', 'Bilirubinuria', 'Hepatitis, biliary obstruction'], ['Hemoglobin, myoglobin', 'Pigmenturia', 'Hemolysis, rhabdomyolysis']], 'Memory aid: waste belongs in the urine (urea, creatinine). Nutrients and cells do not.'),
  'Sort each option: waste product, nutrient or cell. Only waste products and electrolytes are expected.', R['ua'])
q('Casts in the urine sediment', 'tests',
  ('The nurse is comparing the microscopic findings of urine with the disorders that cause them.', 'Which of the following matches are correct?'),
  [(Y, 'Red blood cell casts: glomerulonephritis', 'Red blood cells pass through the damaged glomerulus and are moulded in the tubule.'),
   (Y, 'White blood cell casts: pyelonephritis', 'The leukocytes come from the infected kidney and not from the bladder.'),
   (Y, 'Muddy brown granular casts: acute tubular necrosis', 'They consist of necrotic tubular cells.'),
   (Y, 'Fatty casts: nephrotic syndrome', 'Lipids are filtered together with protein.'),
   (N, 'White blood cell casts: cystitis', 'Casts form only in the <b>renal tubules</b>. Cystitis causes leukocytes without casts.'),
   (N, 'Hyaline casts: always a sign of kidney failure', 'A few hyaline casts can be <b>normal</b>, for example after exercise or in concentrated urine.')],
  'A cast is a cylinder of protein (uromodulin) that forms in the distal tubule and collecting duct. Cells that are present at that moment are trapped in it.',
  CAST('The content of the cast names the injured part of the kidney.'),
  'Cast = kidney. If an option links a cast with the bladder or the urethra, it is incorrect.', R['ua'])
q('Interpretation of a urinalysis', 'tests',
  ('The nurse is reviewing the urinalysis of a client who reports pain with urination.', 'Which of the following conclusions does the urinalysis support?'),
  [(Y, 'Bacteria are likely present in the urine.', 'The nitrite test is positive. Bacteria such as <i>Escherichia coli</i> change nitrate to nitrite.'),
   (Y, 'Neutrophils are present in the urine.', 'Leukocyte esterase is an enzyme of neutrophils. It indicates pyuria.'),
   (Y, 'Red blood cells may be present because the mucosa is inflamed.', 'The test for blood is positive. Hematuria is common in cystitis.'),
   (N, 'The client has glomerular disease with heavy proteinuria.', 'The protein result is negative.'),
   (N, 'The client has hyperglycemia above the renal threshold.', 'The glucose result is negative.'),
   (N, 'The kidneys have lost the ability to concentrate urine.', 'The specific gravity is within the reference range and near the upper limit, so the urine is concentrated.')],
  'A test strip gives quick evidence. <b>Nitrite</b> is specific for bacteria, and <b>leukocyte esterase</b> shows inflammation. A negative nitrite test does not exclude infection, because some organisms, such as <i>Enterococcus</i>, do not produce nitrite.',
  T('dip', 'Reading the test strip', ['Result', 'Suggests', 'Ask'], [['Nitrite and leukocyte esterase', 'Urinary tract infection', 'Dysuria, frequency, fever?'], ['Protein', 'Glomerular injury', 'Edema, frothy urine, hypertension?'], ['Blood', 'Calculus, infection, glomerular disease, cancer', 'Is there pain? Are there clots or casts?'], ['Glucose, ketones', 'Diabetes mellitus', 'Polyuria, polydipsia?'], ['High specific gravity', 'Concentrated urine', 'Low fluid intake, vomiting?']]),
  'Use only the evidence that is given. Each negative result removes one option.', R['ua'],
  tabs=[labs([('Nitrite, urine', UPR, 'Positive'), ('Leukocyte esterase, urine', UPR, 'Positive'), ('Blood, urine', UPR, 'Positive'), ('Protein, urine', UPR, UPR), ('Glucose, urine', UPR, UPR), ('Specific gravity, urine', '1.005–1.030', '1.026')])])

# ------------------------------------------------------------------ 2
outcome('Common clinical manifestations of kidney disease')
q('Common manifestations of kidney disease', 'manifestations',
  ('The nurse is assessing a client for possible kidney disease.', 'Which of the following findings are common manifestations of kidney disease?'),
  [(Y, 'Periorbital edema in the morning', 'Retained sodium and water collect in loose tissue while the client is supine.'),
   (Y, 'Frothy urine', 'A high concentration of protein makes the urine frothy.'),
   (Y, 'Hypertension', 'The blood volume rises, and the renin-angiotensin-aldosterone system is activated.'),
   (Y, 'Pain between the 12th rib and the spine', 'This is the costovertebral angle. An enlarged or inflamed kidney stretches its capsule.'),
   (N, 'Pain that begins after a meal with a high fat content', 'This suggests biliary colic.'),
   (N, 'Yellow sclerae', 'Jaundice points to hemolysis or to liver or biliary disease.'),
   (N, 'Heat intolerance with weight loss', 'This suggests hyperthyroidism.')],
  'The kidneys <b>filter</b>, <b>balance</b> (water, electrolytes, acid), and <b>produce hormones</b> (erythropoietin, renin, calcitriol). Many kidney diseases are silent until late, so abnormal urine or hypertension may be the only early sign.',
  M('wet', 'What healthy kidneys do: A WET BED', [('A', 'Acid-base balance', 'Failure: metabolic acidosis'), ('W', 'Water balance', 'Failure: edema, hypertension'), ('E', 'Electrolyte balance', 'Failure: hyperkalemia, hyperphosphatemia'), ('T', 'Toxin removal', 'Failure: uremia, pruritus, nausea'), ('B', 'Blood pressure control', 'Failure: hypertension'), ('E', 'Erythropoietin', 'Failure: anemia'), ('D', 'Vitamin D activation', 'Failure: hypocalcemia, bone pain')], None, 'blue'),
  'Link each option with a function of the kidney. If no function explains the finding, look for another organ.', R['ua'])
q('Mechanisms of kidney manifestations', 'pathogenesis',
  ('The student nurse is studying why kidney disease affects the whole body.', 'Which of the following statements are correct?'),
  [(Y, 'A decreased glomerular filtration rate leads to azotemia.', 'Urea and creatinine are not removed and accumulate in the blood.'),
   (Y, 'Low renal blood flow stimulates the release of renin.', 'Angiotensin II and aldosterone then raise the blood pressure.'),
   (Y, 'Loss of albumin in the urine promotes edema.', 'The plasma oncotic pressure falls, and fluid moves into the tissues.'),
   (Y, 'A lack of erythropoietin causes fatigue and pallor.', 'The bone marrow receives less stimulation, and anemia develops.'),
   (N, 'Retention of hydrogen ions causes metabolic alkalosis.', 'It causes metabolic <b>acidosis</b>.'),
   (N, 'A normal creatinine level excludes kidney disease.', 'The remaining nephrons compensate. The creatinine may stay within the reference range until about <b>half</b> of the filtration is lost.')],
  'Most manifestations come from <b>retention</b> (water, sodium, potassium, acid, urea), <b>leakage</b> (protein, red blood cells) or <b>lack of hormones</b> (erythropoietin, calcitriol).',
  F('htn', 'Flow chart from fewer nephrons to sodium retention and renin release, then hypertension and further nephron loss', 'Hypertension is both a cause and a result of kidney disease.'),
  'Ask of every option: retained, leaked or not produced? Then check whether the direction is right (acidosis, not alkalosis).', R['ua'])

# ------------------------------------------------------------------ 3
outcome('Polycystic kidney disease')
q('Manifestations of ADPKD', 'manifestations',
  ('The nurse is assessing a 42-year-old client with autosomal dominant polycystic kidney disease (ADPKD).', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Hypertension', 'The cysts compress vessels, and the kidney releases renin. Hypertension often appears before the GFR falls.'),
   (Y, 'Chronic flank pain', 'The enlarged kidneys stretch the capsule.'),
   (Y, 'Episodes of gross hematuria', 'A cyst bleeds or a calculus moves.'),
   (Y, 'Palpable masses on both sides of the abdomen', 'The kidneys can become several times larger than normal.'),
   (Y, 'Recurrent urinary tract infections', 'Urine drains poorly around the cysts.'),
   (N, 'Small, shrunken kidneys on ultrasound', 'This is typical of most other forms of chronic kidney disease. In ADPKD, the kidneys are <b>enlarged</b>.'),
   (N, 'Hallmark symptoms at birth', 'ADPKD usually causes symptoms in <b>adults</b>. The recessive form appears in infants.')],
  'Tubular cells grow abnormally and secrete fluid. The cysts separate from the nephrons, enlarge and compress normal tissue. About half of clients never develop symptoms.',
  PKD('Middle panel: large cysts replace the normal tissue.')
  + T('pkdex', 'ADPKD outside the kidney', ['Site', 'Finding'], [['Brain', 'Cerebral (berry) aneurysm: sudden, severe headache if it ruptures'], ['Liver', 'Cysts; liver function is usually normal'], ['Heart', 'Mitral valve prolapse, aortic regurgitation'], ['Urinary tract', 'Calculi, infection of cysts']]),
  'Remember “large kidneys”. Most diseases that end in kidney failure shrink the kidney, but polycystic disease enlarges it.', R['pkd'])
q('Inheritance and extrarenal findings of ADPKD', 'etiology',
  ('The nurse is talking with a client with autosomal dominant polycystic kidney disease (ADPKD) who plans to have children.', 'Which of the following statements about ADPKD are correct?'),
  [(Y, 'Each child of an affected parent has a 50% risk.', 'One mutated allele is enough to cause an autosomal dominant disorder.'),
   (Y, 'Most cases are caused by a mutation in the PKD1 gene.', 'The gene codes for polycystin 1. Mutations in PKD2 cause most other cases.'),
   (Y, 'A family history of cerebral aneurysm increases the concern about an aneurysm.', 'Cerebral aneurysms are more common in ADPKD and cluster in families.'),
   (N, 'Only male children can inherit the disorder.', 'The genes lie on autosomes (chromosomes 16 and 4). All sexes are affected <b>equally</b>.'),
   (N, 'Two mutated alleles are needed for the disorder to appear.', 'This describes an autosomal <b>recessive</b> disorder.'),
   (N, 'A diet low in fibre is the main cause.', 'The cause is <b>genetic</b>.')],
  'Because the disorder is inherited, there is no primary prevention of the mutation. Prevention aims to <b>delay the loss of kidney function</b> and to detect complications early.',
  P3('pkdprev', 'Prevention in ADPKD', 'Genetic counselling before pregnancy', 'Ultrasound of adult relatives who choose testing; regular blood pressure measurement', 'Blood pressure control, no smoking, avoidance of NSAIDs; imaging for an aneurysm when the family history is positive', 'Memory aid: Dominant = one copy Does it. Recessive = Requires two.'),
  'Change the mode of inheritance into numbers: dominant 50%, recessive 25% when both parents are carriers.', R['pkd'])
q('Autosomal dominant and recessive forms compared', 'pathogenesis',
  ('The student nurse is comparing the two forms of polycystic kidney disease.', 'Which of the following statements describe the autosomal <b>recessive</b> form (ARPKD)?'),
  [(Y, 'It usually becomes apparent in infancy or childhood.', 'Enlarged kidneys may be seen on prenatal ultrasound.'),
   (Y, 'The collecting ducts are dilated.', 'The cysts are small and uniform, and the kidney keeps its smooth shape.'),
   (Y, 'Liver fibrosis can cause portal hypertension.', 'The bile ducts develop abnormally. This is called congenital hepatic fibrosis.'),
   (Y, 'Both parents are usually healthy carriers.', 'Each child has a 25% risk.'),
   (N, 'It is more common than the dominant form.', 'It is <b>rare</b>: about 1 in 10 000, compared with about 1 in 1000 for the dominant form.'),
   (N, 'It usually causes the first symptoms after the age of 40 years.', 'This describes the <b>dominant</b> form.')],
  'In ARPKD, the gene for <b>fibrocystin</b> is mutated. This protein is important for the collecting ducts and the bile ducts, so the kidney <b>and</b> the liver are affected.',
  PKD('Compare the last two panels: round cysts of all sizes, or fine, radial ducts.')
  + T('pkdcomp', 'ADPKD or ARPKD?', ['', 'ADPKD', 'ARPKD'], [['Age', 'Adult', 'Infant, child'], ['Gene', 'PKD1, PKD2', 'PKHD1'], ['Risk for a child', '50%', '25% if both parents are carriers'], ['Cysts', 'Large, irregular', 'Small, dilated collecting ducts'], ['Other organs', 'Cerebral aneurysm, liver cysts', 'Liver fibrosis, portal hypertension']]),
  'Memory aid: aDult = Dominant. Recessive = Really young.', R['cyst'])

# ------------------------------------------------------------------ 4
outcome('Renal cell carcinoma')
q('Manifestations of renal cell carcinoma', 'manifestations',
  ('The nurse is assessing a 68-year-old client with advanced renal cell carcinoma.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Painless hematuria', 'This is the most common manifestation. The tumour erodes into the collecting system.'),
   (Y, 'Persistent flank pain', 'The tumour stretches the capsule or invades nearby tissue.'),
   (Y, 'A palpable mass in the flank', 'This is a late finding of a large tumour.'),
   (Y, 'Bone pain and a persistent cough', 'These suggest metastases to bone and lungs.'),
   (N, 'Urgency and frequency with cloudy urine', 'This suggests cystitis.'),
   (N, 'Red blood cell casts in the urine', 'Casts show <b>glomerular</b> bleeding. Blood from a tumour does not form casts.'),
   (N, 'Early symptoms in most clients', 'Most tumours are <b>silent</b> and are found by chance on imaging.')],
  'The classic triad is <b>hematuria, flank pain and a palpable mass</b>, but few clients have all three. The tumour can grow into the renal vein and spread through the blood.',
  RCC('The normal tissue keeps working, so the creatinine can be normal.')
  + T('rccpara', 'Paraneoplastic findings', ['Substance from the tumour', 'Finding'], [['Erythropoietin', 'Erythrocytosis'], ['PTH-related peptide', 'Hypercalcemia: constipation, confusion'], ['Renin', 'Hypertension'], ['Cytokines', 'Fever, weight loss, anemia']]),
  'Painless hematuria in an older adult means cancer until proven otherwise. Colicky pain with hematuria points to a calculus.', R['rcc'])
q('Risk factors for renal cell carcinoma', 'etiology',
  ('The nurse is reviewing health histories at a community clinic.', 'Which of the following factors increase the risk of renal cell carcinoma?'),
  [(Y, 'Cigarette smoking', 'It approximately doubles the risk.'),
   (Y, 'Obesity', 'Hormonal changes and chronic inflammation contribute.'),
   (Y, 'Long-term dialysis with acquired cystic kidney disease', 'Cells that line the acquired cysts can become malignant.'),
   (Y, 'Von Hippel-Lindau disease', 'A tumour suppressor gene is lost, and the tumour forms many blood vessels.'),
   (N, 'A single episode of cystitis', 'Infection of the bladder is not a risk factor.'),
   (N, 'Female sex', 'The disease is about twice as common in <b>males</b>.')],
  'Renal cell carcinoma is an <b>adenocarcinoma</b> of tubular cells and accounts for about 90% of malignant kidney tumours in adults. Most are diagnosed between 65 and 74 years of age. Hypertension and a first-degree relative with the disease also raise the risk.',
  P3('rccprev', 'Prevention of renal cell carcinoma', 'No smoking, healthy body weight, blood pressure control', 'Investigation of every painless hematuria; regular imaging in von Hippel-Lindau disease. There is no screening of the general population.', 'Imaging after treatment to detect recurrence or metastases')
  + T('rccwilms', 'Two kidney cancers', ['', 'Renal cell carcinoma', 'Wilms tumour (nephroblastoma)'], [['Age', 'Older adult', 'Child, usually under 5 years'], ['Origin', 'Tubular cells', 'Embryonic kidney tissue'], ['First finding', 'Hematuria or incidental finding', 'Abdominal mass found by a parent']]),
  'Smoking and obesity are risk factors that can be changed. They appear in many cancer questions.', R['rcc'])

# ------------------------------------------------------------------ 5
outcome('Urinary tract infections: acute cystitis and acute pyelonephritis')
q('Manifestations of acute cystitis', 'manifestations',
  ('The nurse is assessing a 26-year-old client with acute uncomplicated cystitis.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Burning during urination', 'Urine irritates the inflamed mucosa (dysuria).'),
   (Y, 'Frequent voiding of small volumes', 'The inflamed bladder is stimulated by a small amount of urine.'),
   (Y, 'Suprapubic discomfort', 'The bladder lies behind the pubic symphysis.'),
   (Y, 'Cloudy or pink urine', 'Leukocytes make the urine cloudy, and red blood cells make it pink.'),
   (N, 'Fever of 39.2° C with rigors', 'Systemic findings suggest <b>pyelonephritis</b>.'),
   (N, 'Costovertebral angle tenderness', 'The <b>kidney</b> is inflamed in this case.'),
   (N, 'Generalized edema', 'This suggests nephrotic syndrome or another glomerular disorder.')],
  'In cystitis, the infection is limited to the <b>bladder mucosa</b>. Symptoms are local and begin suddenly. Older adults may have few urinary symptoms.',
  UTI('Number 2: the infection is still in the bladder.')
  + T('utilevel', 'Lower or upper urinary tract?', ['', 'Cystitis', 'Pyelonephritis'], [['Site', 'Bladder', 'Kidney and renal pelvis'], ['Dysuria, frequency, urgency', 'Typical', 'Possible'], ['Pain', 'Suprapubic', 'Flank, costovertebral angle'], ['Fever, rigors, vomiting', 'Absent or mild', 'Typical'], ['White blood cell casts', 'No', 'Yes']]),
  'Local or systemic? The word “uncomplicated” removes fever and flank pain.', R['uti'])
q('Risk factors for urinary tract infection', 'etiology',
  ('The nurse is identifying clients with an increased risk of urinary tract infection.', 'Which of the following factors increase the risk?'),
  [(Y, 'An indwelling urinary catheter', 'It bypasses the defences of the urethra, and bacteria form a biofilm.'),
   (Y, 'Prostatic hyperplasia', 'The bladder does not empty completely, and the residual urine supports bacterial growth.'),
   (Y, 'Use of a spermicide', 'It reduces the lactobacilli of the vagina, so <i>E. coli</i> can multiply.'),
   (Y, 'Vesicoureteral reflux in a child', 'Infected urine flows back to the kidney during voiding.'),
   (Y, 'Low estrogen level after menopause', 'The mucosa becomes thin, and the vaginal pH rises.'),
   (N, 'A long urethra', 'A long urethra <b>protects</b>. The short female urethra is a risk factor.'),
   (N, 'Voiding soon after sexual intercourse', 'Voiding flushes bacteria from the urethra. It is a common preventive measure.')],
  '<i>Escherichia coli</i> causes about 80% of infections in clients with a normal urinary tract. Most infections <b>ascend</b>. The natural defences are urine flow, complete emptying, an intact mucosa and a normal vaginal flora.',
  P3('utiprev', 'Prevention of urinary tract infection', 'Adequate fluids, regular and complete emptying of the bladder, perineal hygiene from front to back, no unnecessary catheters', 'One urine culture early in pregnancy, because untreated bacteriuria can lead to pyelonephritis', 'Investigation of reflux or obstruction in recurrent infections, to prevent renal scars')
  + M('flow', 'Defences of the urinary tract: FLOW', [('F', 'Flush', 'Regular voiding removes bacteria'), ('L', 'Lactobacilli', 'Keep the vaginal pH low'), ('O', 'Open tract', 'No calculus, no prostatic obstruction, no reflux'), ('W', 'Wall', 'Intact mucosa, no catheter')], None, 'green'),
  'A factor is a risk when it slows the flow, lets bacteria in or changes the normal flora.', R['uti'])
q('Manifestations of acute pyelonephritis', 'manifestations',
  ('The nurse is assessing a 31-year-old client with acute pyelonephritis.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Fever with rigors', 'Bacteria and cytokines cause a systemic inflammatory response.'),
   (Y, 'Tenderness over the costovertebral angle', 'The swollen kidney stretches its capsule.'),
   (Y, 'Nausea and vomiting', 'The kidney and the gastrointestinal tract share autonomic nerve pathways.'),
   (Y, 'White blood cell casts in the urine', 'They show that the infection is in the kidney.'),
   (Y, 'Leukocytosis', 'The bone marrow releases more neutrophils.'),
   (N, 'Anuria', 'One kidney is usually affected, and the other still works. Anuria suggests obstruction or severe kidney injury.'),
   (N, 'Cola-coloured urine 2 weeks after pharyngitis', 'This suggests poststreptococcal <b>glomerulonephritis</b>.')],
  'Bacteria reach the renal pelvis and the interstitium. Neutrophils fill the tubules, and the tissue becomes edematous. The infection can spread to the blood (<b>urosepsis</b>). Repeated infections can leave scars.',
  UTI('Number 4: the infection has reached the kidney.')
  + M('pyelo', 'Pyelonephritis: FLANK', [('F', 'Fever', 'With rigors'), ('L', 'Leukocyte casts', 'The kidney is the source'), ('A', 'Angle tenderness', 'Costovertebral angle'), ('N', 'Nausea', 'And vomiting'), ('K', 'Kidney infection', 'Usually ascending, usually E. coli')], None, 'red'),
  'Look for the word that moves the infection upward: flank, costovertebral angle, rigors or casts.', R['uti'])
q('Pathogenesis of ascending infection', 'pathogenesis',
  ('The student nurse is studying how bacteria cause pyelonephritis.', 'Which of the following statements are correct?'),
  [(Y, 'Most infections ascend from the lower urinary tract.', 'Bacteria from the bowel colonize the perineum and move upward.'),
   (Y, 'Fimbriae allow <i>Escherichia coli</i> to attach to the urothelium.'.replace('<i>', '').replace('</i>', ''), 'Attached bacteria are not flushed away by the urine.'),
   (Y, 'A calculus that obstructs the ureter increases the risk.', 'Stasis lets bacteria multiply, and the calculus can protect them.'),
   (Y, 'Pregnancy increases the risk of pyelonephritis.', 'Progesterone relaxes the ureters, and the uterus compresses them.'),
   (N, 'Most infections reach the kidney through the blood.', 'The hematogenous route is <b>less common</b>. An example is Staphylococcus aureus in endocarditis.'),
   (N, 'A single uncomplicated episode usually leads to chronic kidney disease.', 'Most adults recover <b>completely</b>. Scars are linked with reflux, obstruction or repeated infections.')],
  'The steps are <b>colonize, ascend, attach, inflame</b>. Anything that causes stasis or backward flow helps the bacteria.',
  UTI('Follow the numbers from 1 to 4.')
  + T('pyelochron', 'Acute or chronic pyelonephritis?', ['', 'Acute', 'Chronic'], [['Cause', 'Ascending bacterial infection', 'Repeated infection with reflux or obstruction'], ['Kidney', 'Enlarged, edematous', 'Small, scarred'], ['Manifestations', 'Sudden fever, flank pain', 'Few symptoms, hypertension, falling GFR']]),
  'Words such as “most” and “usually” must match the frequent route: ascending, not hematogenous.', R['uti'])

# ------------------------------------------------------------------ 6
outcome('Nephrolithiasis and urolithiasis')
q('Manifestations of a ureteral calculus', 'manifestations',
  ('The nurse is assessing a client with a calculus that is obstructing the left ureter.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Severe flank pain that comes in waves', 'The ureter contracts against the calculus (renal colic).'),
   (Y, 'Pain that radiates to the groin', 'The lower ureter and the genital region share sensory nerves.'),
   (Y, 'Restlessness and frequent changes of position', 'No position relieves the pain of colic.'),
   (Y, 'Blood in the urine', 'The calculus injures the mucosa.'),
   (Y, 'Diaphoresis, nausea and vomiting', 'Severe visceral pain stimulates the autonomic nervous system.'),
   (N, 'Lying still with a rigid abdomen', 'This suggests <b>peritonitis</b>.'),
   (N, 'Dull pain behind the sternum during exertion', 'This suggests myocardial ischemia.')],
  'A calculus in the kidney is often silent. Pain starts when it <b>enters the ureter</b>, which stretches and contracts. Calculi of 5 mm or less usually pass spontaneously.',
  STO('Number 2: the calculus is stuck in the ureter. Number 3: the system above it is dilated.')
  + T('colicper', 'Movement and pain', ['', 'Renal colic', 'Peritonitis'], [['Behaviour', 'Cannot lie still', 'Lies still'], ['Pain', 'Waves of 20 to 60 minutes', 'Constant'], ['Abdomen', 'Soft', 'Rigid'], ['Source', 'A hollow tube contracts', 'The peritoneum is inflamed']]),
  'Colic moves, peritonitis freezes. The behaviour of the client helps to choose between two severe pains.', R['stone'])
q('Risk factors and prevention of calculi', 'prevention',
  ('The nurse is assessing several clients for the risk of calcium calculi.', 'Which of the following factors increase the risk?'),
  [(Y, 'Work in a hot environment with little fluid intake', 'The urine becomes concentrated, and crystals form.'),
   (Y, 'Primary hyperparathyroidism', 'The blood calcium rises, and more calcium is excreted in the urine.'),
   (Y, 'A diet high in sodium', 'The kidneys excrete calcium together with sodium.'),
   (Y, 'A previous calculus', 'Recurrence is common.'),
   (N, 'A high urinary citrate level', 'Citrate binds calcium and <b>prevents</b> crystals. A low level is a risk factor.'),
   (N, 'A normal intake of calcium from food', 'Dietary calcium binds oxalate in the bowel and is <b>protective</b>. A very low intake increases the risk.'),
   (N, 'An intake of 2.5 to 3 L of fluid per day', 'Dilute urine <b>lowers</b> the risk.')],
  'Calculi need <b>supersaturation</b> (too much solute or too little water), <b>crystals</b>, and too few <b>inhibitors</b> such as citrate. Other risk factors are male sex, family history, obesity, gout and bowel disease with malabsorption.',
  P3('stoneprev', 'Prevention of calculi', 'Enough fluid to produce at least 2 to 2.5 L of urine per day, less sodium, moderate animal protein, normal dietary calcium', 'Analysis of a passed calculus and a search for its metabolic cause', 'Long-term fluid and diet plan to prevent recurrence and chronic kidney disease')
  + M('stonemn', 'Why crystals form: DRY', [('D', 'Dehydration', 'Heat, exercise, low fluid intake'), ('R', 'Retained urine', 'Stasis: obstruction, immobility'), ('Y', 'Yield of solute is high', 'Calcium, oxalate, uric acid, sodium')], None, 'amber'),
  'The calcium option is a common trap. Less dietary calcium means more free oxalate and more calculi.', R['stone'])
q('Types of calculi and effects of obstruction', 'pathogenesis',
  ('The student nurse is studying the types of urinary calculi and the effects of obstruction.', 'Which of the following statements are correct?'),
  [(Y, 'Most calculi contain calcium.', 'Calcium oxalate is the most common type.'),
   (Y, 'Struvite calculi are associated with bacteria that split urea.', 'Proteus makes the urine alkaline. The calculus can fill the renal pelvis (staghorn calculus).'),
   (Y, 'Uric acid calculi form in acidic urine.', 'Gout and a high intake of purines increase the risk.'),
   (Y, 'Hydronephrosis is dilation of the renal pelvis and calyces.', 'Urine collects above the obstruction.'),
   (N, 'Obstruction of one ureter usually causes anuria.', 'The other kidney <b>continues to produce urine</b>. Anuria needs bilateral obstruction or a single kidney.'),
   (N, 'Kidney damage is always reversible, even after months of obstruction.', 'Long-standing pressure causes tubular <b>atrophy and fibrosis</b>.')],
  'The type of calculus shows the cause. Obstruction raises the pressure in the tubules. This pressure opposes filtration, so the <b>GFR falls</b>, and stasis invites infection.',
  T('stonetype', 'Types of calculi', ['Type', 'Urine', 'Risk factors'], [['Calcium (about 85%)', 'Any pH', 'High urinary calcium or oxalate, low citrate, hyperparathyroidism'], ['Struvite', 'Alkaline', 'Infection with Proteus or Klebsiella'], ['Uric acid', 'Acidic', 'Gout, high purine intake, type 2 diabetes'], ['Cystine', 'Acidic', 'Inherited cystinuria']])
  + STO('Number 3: hydroureter and hydronephrosis above the calculus.'),
  'Memory aid: struvite = “infection stone”. Uric acid = acid urine.', R['obs'])

# ------------------------------------------------------------------ 7
outcome('Glomerular diseases and glomerulonephritis')
q('Glomerular injury', 'pathogenesis',
  ('The nurse is explaining glomerular disease to a nursing student.', 'Which of the following statements should the nurse include?'),
  [(Y, 'Proteinuria is the hallmark of glomerular disease.', 'The barrier that retains albumin is damaged.'),
   (Y, 'Immune complexes in the glomerulus can activate complement.', 'Complement attracts neutrophils, which injure the capillary wall.'),
   (Y, 'Diabetes mellitus and systemic lupus erythematosus can cause secondary glomerular disease.', 'The kidney is injured by a disease of the whole body.'),
   (Y, 'Red blood cells of glomerular origin are often deformed.', 'They are squeezed through the damaged wall (dysmorphic red blood cells).'),
   (N, 'Bacteria must be present in the glomerulus to cause glomerulonephritis.', 'The injury is usually <b>immune-mediated</b>. In poststreptococcal disease, the infection is often over.'),
   (N, 'Chronic glomerulonephritis causes enlarged, smooth kidneys.', 'The kidneys become <b>small and scarred</b>.')],
  'The filter has three layers: <b>endothelium, basement membrane and podocytes</b>. Injury makes it <b>leak</b> (protein, red blood cells), <b>slow</b> (low GFR) or both.',
  FIL('Blue = albumin. Gold = immune complexes.')
  + T('glomcause', 'Causes of glomerular disease', ['Group', 'Examples'], [['Immune', 'Poststreptococcal glomerulonephritis, IgA nephropathy, lupus nephritis'], ['Metabolic', 'Diabetic kidney disease'], ['Vascular', 'Hypertensive nephrosclerosis, vasculitis'], ['Infections', 'Hepatitis B, hepatitis C, HIV'], ['Hereditary', 'Alport syndrome']]),
  'Two words help with every glomerular question: leak and slow. Protein or blood in the urine = leak. High creatinine = slow.', R['glom'])
q('Manifestations of poststreptococcal glomerulonephritis', 'manifestations',
  ('The nurse is assessing an 8-year-old client with acute poststreptococcal glomerulonephritis.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Cola-coloured urine', 'Acid in the urine changes hemoglobin to a brown pigment.'),
   (Y, 'Periorbital edema', 'The kidneys retain sodium and water.'),
   (Y, 'Blood pressure above the expected range for age', 'The blood volume is increased.'),
   (Y, 'Decreased urine output', 'The glomeruli are inflamed, and the GFR falls.'),
   (Y, 'A sore throat 2 weeks earlier', 'The latency after pharyngitis is about 1 to 3 weeks.'),
   (N, 'Dysuria with urgency', 'These suggest a <b>lower urinary tract infection</b>. Glomerular disease is usually painless.'),
   (N, 'Bright red urine with clots', 'Clots come from the <b>lower tract</b>. Glomerular blood does not clot, because it passes through the tubules with urokinase.')],
  'The most common cause of acute glomerulonephritis in children is an immune response after a <b>group A streptococcal</b> infection of the throat or the skin. Most children recover completely.',
  F('pign', 'Flow chart from streptococcal infection through immune complexes to hematuria and low GFR', 'The latency gives the immune system time to form antibodies.')
  + M('coke', 'Poststreptococcal glomerulonephritis: COLA', [('C', 'Cola-coloured urine', 'Hematuria, red blood cell casts'), ('O', 'Oliguria', 'Low GFR'), ('L', 'Load of fluid', 'Periorbital edema, hypertension'), ('A', 'After a streptococcal infection', '1 to 3 weeks after pharyngitis, often later after impetigo')], None, 'red'),
  'The time gives the diagnosis. Hematuria 1 to 2 days after a cold = IgA nephropathy. Hematuria 1 to 3 weeks later = poststreptococcal.', R['pign'])
q('Etiology, tests and course of poststreptococcal glomerulonephritis', 'etiology',
  ('The student nurse is studying acute poststreptococcal glomerulonephritis.', 'Which of the following statements are correct?'),
  [(Y, 'Impetigo can precede the disorder.', 'Some streptococcal strains infect the skin. The latency is then often longer.'),
   (Y, 'The complement C3 level is usually low.', 'Complement is consumed in the glomeruli. It returns to normal within about 6 to 8 weeks.'),
   (Y, 'A raised antistreptolysin O titre supports a recent streptococcal infection.', 'It is an antibody to a streptococcal toxin.'),
   (Y, 'Crowded living conditions increase the risk.', 'Streptococci spread easily from person to person.'),
   (N, 'It is a type I hypersensitivity reaction.', 'It is an immune complex reaction (<b>type III</b>).'),
   (N, 'Most children progress to end-stage kidney disease.', 'Most children <b>recover</b>. The prognosis is less favourable in older adults.')],
  'Streptococcal antigens bind in the glomerulus, and antibodies and complement follow. The deposits are seen as “humps” under the podocytes.',
  F('pign', 'Flow chart from streptococcal infection through immune complexes to hematuria and low GFR', 'Complement is used in the third step, so the C3 level falls.')
  + P3('pignprev', 'Prevention of poststreptococcal glomerulonephritis', 'Hand hygiene, respiratory etiquette, less crowding, care of skin lesions', 'Urinalysis and blood pressure measurement after a streptococcal infection with edema or dark urine', 'Monitoring of blood pressure, protein and creatinine until they are normal'),
  'Immune complexes use complement. So a low C3 level points to an immune complex disease.', R['pign'])

# ------------------------------------------------------------------ 8
outcome('Nephrotic syndrome')
q('Manifestations of nephrotic syndrome', 'manifestations',
  ('The nurse is reviewing the laboratory results of a client with nephrotic syndrome.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'The results show heavy proteinuria.', 'The loss is more than 3 to 3.5 g in 24 hours, which is the nephrotic range.'),
   (Y, 'The low albumin level explains the generalized edema.', 'The oncotic pressure falls, and the kidneys also retain sodium.'),
   (Y, 'The cholesterol level is high because the liver makes more lipoproteins.', 'The liver responds to the low oncotic pressure.'),
   (Y, 'The client may describe the urine as frothy.', 'Protein lowers the surface tension of the urine.'),
   (N, 'Cola-coloured urine is the hallmark.', 'This is typical of <b>nephritic</b> syndrome.'),
   (N, 'The client is dehydrated because the skin is dry and tight.', 'Tight skin over swollen tissue indicates <b>edema</b>.'),
   (N, 'The results exclude kidney disease because the creatinine level is normal.', 'The filter leaks, but it can still clear creatinine.')],
  'Nephrotic syndrome has four parts: <b>heavy proteinuria, hypoalbuminemia, edema and hyperlipidemia</b>. All of them follow from the loss of protein through injured podocytes.',
  M('pale', 'Nephrotic syndrome: PALE', [('P', 'Proteinuria', 'More than 3 to 3.5 g in 24 hours'), ('A', 'Albumin is low', 'In the blood'), ('L', 'Lipids are high', 'In the blood and in the urine'), ('E', 'Edema', 'Periorbital, ankles, ascites')], None, 'purple')
  + FIL('Middle panel: the feet of the podocytes are flattened, and albumin passes.'),
  'NephrOtic = prOtein. Look for the letter O: prOtein loss, lOw albumin, high chOlesterol.', R['nephrotic'],
  tabs=[labs([('Urine protein, 24-h specimen', '&lt; 0.2 g/24 h', '6.8 g/24 h'), ('Albumin', '34–50 g/L', '19 g/L'), ('Cholesterol, total', '3.5–5.2 mmol/L', '9.1 mmol/L'), ('Creatinine', 'Female: 22–75 µmol/L', '68 µmol/L')])])
q('Causes and complications of nephrotic syndrome', 'etiology',
  ('The student nurse is studying the causes and complications of nephrotic syndrome.', 'Which of the following statements are correct?'),
  [(Y, 'Minimal change disease is the most common cause in children.', 'Light microscopy is normal. The podocyte changes are seen only with an electron microscope.'),
   (Y, 'Diabetes mellitus is a common secondary cause in adults.', 'High glucose damages the basement membrane and the podocytes.'),
   (Y, 'Loss of antithrombin increases the risk of renal vein thrombosis.', 'Natural anticoagulants are lost in the urine, and the liver makes more clotting factors.'),
   (Y, 'Loss of immunoglobulins increases the risk of infection.', 'Cellulitis and spontaneous bacterial peritonitis are typical examples.'),
   (N, 'Bleeding is the most frequent complication.', 'The client is in a <b>hypercoagulable</b> state, so thrombosis is the risk.'),
   (N, 'The edema is caused by a high level of albumin in the blood.', 'The albumin level is <b>low</b>.')],
  'Nephrotic syndrome is a pattern, and it has many causes. It can be <b>primary</b> (kidney only) or <b>secondary</b> to a systemic disease, infection or medication.',
  F('nephrotic', 'Flow chart from podocyte injury to loss of albumin, antithrombin and IgG, and to edema, thrombosis and infection', 'Name the lost protein, and you can predict the complication.')
  + T('nephcause', 'Causes of nephrotic syndrome', ['Group', 'Examples'], [['Primary', 'Minimal change disease, membranous nephropathy, focal segmental glomerulosclerosis'], ['Secondary', 'Diabetic kidney disease, systemic lupus erythematosus, amyloidosis, hepatitis B, HIV, NSAIDs']])
  + P3('nephprev', 'Prevention', 'Good control of blood glucose and blood pressure; hepatitis B vaccine', 'Yearly urine albumin to creatinine ratio (ACR) in adults with type 2 diabetes', 'Early recognition of thrombosis (unilateral leg edema, dyspnea) and of infection'),
  'Ask which protein is lost: albumin = edema, antithrombin = thrombosis, IgG = infection.', R['nephrotic'])

# ------------------------------------------------------------------ 9
outcome('Nephritic syndrome')
q('Manifestations of nephritic syndrome', 'manifestations',
  ('The nurse is assessing a client with nephritic syndrome.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Hematuria with red blood cell casts', 'This is the hallmark of an inflamed glomerulus.'),
   (Y, 'Hypertension', 'Sodium and water are retained because the GFR is low.'),
   (Y, 'Increasing creatinine and urea levels', 'Fewer waste products are filtered (azotemia).'),
   (Y, 'Oliguria', 'Inflammatory cells and swelling narrow the capillaries.'),
   (N, 'Massive proteinuria with very low albumin', 'This is typical of <b>nephrotic</b> syndrome. Proteinuria in nephritic syndrome is usually moderate.'),
   (N, 'Polyuria with glucosuria', 'This suggests diabetes mellitus.'),
   (N, 'Hypotension due to fluid loss', 'Fluid is <b>retained</b>.')],
  'Nephritic syndrome means <b>inflammation</b> of the glomeruli. The capillary wall breaks, so red blood cells pass. The swollen glomerulus filters less, so fluid and waste are retained.',
  FIL('Right panel: neutrophils and immune complexes open a gap in the wall.')
  + M('pharaoh', 'Nephritic syndrome: HARP', [('H', 'Hematuria and hypertension', 'Cola-coloured urine, fluid retention'), ('A', 'Azotemia', 'High urea and creatinine'), ('R', 'Red blood cell casts', 'Proof of a glomerular source'), ('P', 'Proteinuria, moderate', 'Usually below the nephrotic range')], None, 'red'),
  'The ending -itic stands for inflammation. Inflammation brings blood, high pressure and a low GFR.', R['nephritic'])
q('Nephrotic and nephritic syndrome compared', 'pathogenesis',
  ('The nurse is comparing clients with nephrotic syndrome and clients with nephritic syndrome.', 'Which of the following features suggest <b>nephritic</b> rather than nephrotic syndrome?'),
  [(Y, 'Dysmorphic red blood cells in the urine', 'They were deformed on the way through the broken capillary wall.'),
   (Y, 'Recent onset of hypertension with oliguria', 'The GFR falls quickly.'),
   (Y, 'A history of impetigo 3 weeks earlier', 'This suggests poststreptococcal glomerulonephritis, a typical cause.'),
   (N, 'Lipids in the urine', 'Lipiduria is typical of <b>nephrotic</b> syndrome.'),
   (N, 'Generalized edema with a very low albumin level', 'This is typical of <b>nephrotic</b> syndrome.'),
   (N, 'Some protein in the urine', 'Protein is present in <b>both</b> syndromes, so it does not separate them.'),
   (N, 'An increased risk of renal vein thrombosis', 'The loss of antithrombin is typical of <b>nephrotic</b> syndrome.')],
  'The two syndromes are the ends of a <b>spectrum</b>. Some disorders, such as lupus nephritis, can show features of both. Causes of nephritic syndrome include poststreptococcal glomerulonephritis, IgA nephropathy, lupus nephritis and vasculitis.',
  T('notritic', 'Nephrotic or nephritic?', ['', 'Nephrotic', 'Nephritic'], [['Main problem', 'The filter leaks protein', 'The filter is inflamed'], ['Urine', 'Frothy; fatty casts', 'Cola-coloured; red blood cell casts'], ['Proteinuria', 'Massive', 'Moderate'], ['Serum albumin', 'Very low', 'Normal or slightly low'], ['Edema', 'Severe', 'Mild to moderate'], ['Blood pressure', 'Often normal', 'High'], ['GFR', 'Often normal at first', 'Low'], ['Typical cause', 'Minimal change disease, diabetes', 'Poststreptococcal, IgA nephropathy']], 'Prevention: early care of streptococcal skin and throat infections, hepatitis B vaccine, and control of autoimmune disease.'),
  'The stem says “rather than”. Delete the features that both syndromes share, such as some protein and edema.', R['nephritic'])

# ------------------------------------------------------------------ 10
outcome('Acute kidney injury (prerenal, intrarenal, and postrenal)')
q('Causes of prerenal acute kidney injury', 'etiology',
  ('The nurse is caring for clients with an increased risk of acute kidney injury.', 'Which of the following conditions can cause <b>prerenal</b> acute kidney injury?'),
  [(Y, 'Postpartum hemorrhage', 'The blood volume falls, and the kidneys receive less blood.'),
   (Y, 'Severe vomiting and diarrhea', 'Fluid loss causes hypovolemia.'),
   (Y, 'Heart failure with a low cardiac output', 'The total fluid volume may be high, but the kidneys are underperfused.'),
   (Y, 'Septic shock', 'Vasodilation and capillary leakage lower the effective blood volume.'),
   (N, 'Prostatic hyperplasia with urinary retention', 'The outflow is blocked: <b>postrenal</b>.'),
   (N, 'Acute glomerulonephritis', 'The glomeruli are injured: <b>intrarenal</b>.'),
   (N, 'Rhabdomyolysis with myoglobin in the tubules', 'Myoglobin injures the tubules: <b>intrarenal</b>.')],
  'In prerenal injury, the kidney is healthy but receives <b>too little blood</b>. It is the most common type in the community. If perfusion is restored quickly, function returns. If not, acute tubular necrosis follows.',
  AKI('Number 1: everything before the kidney.')
  + P3('akiprev', 'Prevention of acute kidney injury', 'Fluid replacement in vomiting, burns or hemorrhage; avoidance of nephrotoxins; hydration before contrast media in clients at risk', 'Monitoring of urine output and creatinine in clients with shock, sepsis or major surgery', 'Follow-up of kidney function after an episode, because the risk of chronic kidney disease is increased'),
  'Ask where the problem is: the pipe IN (prerenal), the filter (intrarenal) or the pipe OUT (postrenal).', R['aki'])
q('Causes and effects of postrenal acute kidney injury', 'etiology',
  ('The student nurse is studying <b>postrenal</b> acute kidney injury.', 'Which of the following statements are correct?'),
  [(Y, 'Prostatic hyperplasia is a common cause in older males.', 'The enlarged gland compresses the urethra.'),
   (Y, 'A calculus can cause it in a client with a single kidney.', 'No other kidney can compensate.'),
   (Y, 'Cancer of the cervix can cause it.', 'The tumour can compress both ureters.'),
   (Y, 'A distended, palpable bladder suggests obstruction at the outlet.', 'Urine collects above the pubic symphysis.'),
   (N, 'The cause is a low blood flow to the kidneys.', 'This describes <b>prerenal</b> injury.'),
   (N, 'It is the most common type of acute kidney injury.', 'It is the <b>least</b> common type, about 5% to 10% of cases.')],
  'Urine cannot leave, so the pressure rises backward into Bowman’s space and opposes filtration. The obstruction must affect <b>both</b> kidneys, the bladder outlet or a single kidney. Early relief of the obstruction usually restores function.',
  AKI('Number 3: everything after the kidney.')
  + T('akicomp', 'Three types of acute kidney injury', ['', 'Prerenal', 'Intrarenal', 'Postrenal'], [['Problem', 'Low perfusion', 'Injury of kidney tissue', 'Obstruction'], ['Examples', 'Hemorrhage, burns, heart failure, sepsis', 'Acute tubular necrosis, glomerulonephritis, interstitial nephritis', 'Prostatic hyperplasia, calculi, pelvic tumour'], ['Helpful finding', 'Hypotension, tachycardia, concentrated urine', 'Casts in the urine', 'Palpable bladder, hydronephrosis']]),
  'Two kidneys give a reserve. One blocked ureter alone rarely causes kidney failure, unless the client has only one kidney.', R['aki'])
q('Acute tubular necrosis', 'pathogenesis',
  ('The nurse is caring for a client with acute tubular necrosis (ATN).', 'Which of the following statements about ATN are correct?'),
  [(Y, 'Prolonged hypotension is a common cause.', 'Ischemia injures the tubular cells, above all in the outer medulla, where the oxygen supply is low.'),
   (Y, 'Iodinated contrast media and aminoglycosides can cause it.', 'They are toxic to tubular cells.'),
   (Y, 'Dead cells form casts that obstruct the tubules.', 'The pressure in the tubule rises, and filtration falls.'),
   (Y, 'Filtrate leaks back through the damaged tubular wall.', 'This is called backleak. It contributes to oliguria and azotemia.'),
   (Y, 'Tubular cells can regenerate.', 'If the basement membrane is intact, function can return within weeks.'),
   (N, 'It is classified as prerenal injury.', 'ATN is the most common form of <b>intrarenal</b> injury. Prolonged prerenal injury can lead to it.'),
   (N, 'Red blood cell casts are its typical finding.', '<b>Muddy brown granular</b> casts are typical. Red blood cell casts suggest glomerulonephritis.')],
  'ATN has two causes: <b>ischemia</b> (shock, sepsis, major surgery) and <b>toxins</b> (medications, contrast media, myoglobin). Three mechanisms lower the GFR: vasoconstriction, obstruction by casts and backleak.',
  TUB('Dead cells fall into the lumen and block it.')
  + CAST('The fourth cast is typical of ATN.'),
  'ATN = tubule. Choose answers about tubular cells, casts of debris and lost concentrating ability.', R['atn'])
q('Phases of acute tubular necrosis', 'manifestations',
  ('The nurse is caring for a client with acute tubular necrosis who is in the <b>oliguric</b> phase.', 'Which of the following findings would be consistent with this phase?'),
  [(Y, 'Peaked T waves on the electrocardiogram', 'The kidneys do not excrete potassium. Hyperkalemia can cause fatal arrhythmias.'),
   (Y, 'Deep, rapid respirations', 'The lungs compensate for metabolic acidosis.'),
   (Y, 'Crackles in the lung bases', 'Fluid overload causes pulmonary edema.'),
   (Y, 'Urine output of less than 400 mL in 24 hours', 'This is the definition of oliguria.'),
   (N, 'Large volumes of dilute urine', 'This describes the <b>diuretic</b> phase.'),
   (N, 'Orthostatic hypotension due to polyuria', 'Hypovolemia is a risk of the <b>diuretic</b> phase.'),
   (N, 'Falling creatinine level', 'The creatinine <b>rises</b> in this phase. It falls during recovery.')],
  'In the oliguric phase, everything that the kidney should excrete is <b>retained</b>: water, potassium, hydrogen ions and urea. Some clients have normal urine volumes, and then creatinine is the better marker.',
  F('phases', 'Flow chart of the four phases of acute tubular necrosis', 'Use the urine volume to recognize the phase.')
  + T('phasecomp', 'Oliguric or diuretic phase?', ['', 'Oliguric', 'Diuretic'], [['Urine', 'Low volume', 'High volume, dilute'], ['Fluid', 'Overload: edema, crackles, hypertension', 'Deficit: hypotension, dry mucous membranes'], ['Potassium', 'High', 'May become low'], ['Creatinine', 'Rises', 'Still high, then falls']]),
  'Oliguric = retains. Diuretic = loses. Decide which of the two the option describes.', R['aki'])
q('Prerenal injury or acute tubular necrosis', 'tests',
  ('The nurse is reviewing the results of a male client with vomiting and hypotension. The client has <b>prerenal</b> acute kidney injury.', 'Which of the following statements are consistent with this type of injury?'),
  [(Y, 'The urine is concentrated because the tubules are still able to reabsorb water.', 'Antidiuretic hormone acts on intact tubules, so the specific gravity is above the reference range.'),
   (Y, 'The urine sodium concentration is expected to be low.', 'Aldosterone makes the tubules retain sodium to restore the blood volume.'),
   (Y, 'Urea has risen more than creatinine in proportion.', 'Slow flow lets the tubules reabsorb more urea. The urea is more than 3 times the upper limit, and the creatinine is less than 2 times.'),
   (Y, 'The injury can be reversed if perfusion is restored early.', 'The nephrons are still intact.'),
   (N, 'Muddy brown granular casts are expected in the urine.', 'They indicate <b>acute tubular necrosis</b>.'),
   (N, 'The urine is as dilute as plasma because the tubules are damaged.', 'This is typical of <b>acute tubular necrosis</b>.')],
  'A healthy tubule that receives too little blood <b>saves salt and water</b>. A damaged tubule cannot. The urine therefore shows whether the tubule still works.',
  T('preatn', 'Prerenal injury or acute tubular necrosis?', ['', 'Prerenal', 'Acute tubular necrosis'], [['Tubules', 'Intact', 'Damaged'], ['Urine', 'Concentrated', 'Similar to plasma'], ['Urine sodium', 'Low (saved)', 'High (lost)'], ['Urea compared with creatinine', 'Urea rises more', 'Both rise together'], ['Sediment', 'Normal or hyaline casts', 'Muddy brown granular casts'], ['If perfusion is restored', 'Rapid recovery', 'Recovery within weeks']], 'Memory aid: prerenal = the kidney is thirsty and saves. ATN = the kidney is broken and wastes.'),
  'Ask: can the tubule still work? If yes, the urine is concentrated and contains little sodium.', R['aki'],
  tabs=[labs([('Urea', '2.1–8.0 mmol/L', '27.4 mmol/L'), ('Creatinine', 'Male: 49–93 µmol/L', '158 µmol/L'), ('Potassium (K)', '3.5–5.1 mmol/L', '4.9 mmol/L'), ('Specific gravity, urine', '1.005–1.030', '1.032')])])

# ------------------------------------------------------------------ 11
outcome('Chronic kidney disease (including the stages and complications)')
q('Causes, risk factors and prevention of chronic kidney disease', 'prevention',
  ('The nurse is teaching a community group about the causes and prevention of chronic kidney disease.', 'Which of the following statements should the nurse include?'),
  [(Y, 'Diabetes mellitus is the leading cause.', 'High glucose damages the glomeruli and the small vessels.'),
   (Y, 'Hypertension can be a cause and a result of kidney disease.', 'High pressure scars the glomeruli, and damaged kidneys raise the pressure further.'),
   (Y, 'People with type 2 diabetes need a yearly urine albumin test.', 'A raised albumin to creatinine ratio (ACR) is an early sign. This is secondary prevention.'),
   (Y, 'Regular use of NSAIDs can harm the kidneys.', 'They reduce the renal blood flow.'),
   (N, 'Early kidney disease always causes flank pain.', 'Early disease is usually <b>silent</b>. This is why testing is important.'),
   (N, 'Lost nephrons grow back when blood glucose is controlled.', 'Nephrons <b>do not regenerate</b>. Good control slows further loss.')],
  'Chronic kidney disease means abnormal kidney structure or function for <b>more than 3 months</b>. Other risk factors are age, family history, glomerulonephritis, polycystic kidney disease, obesity, smoking and previous acute kidney injury. In Canada, First Nations, Inuit and Métis people have higher rates, which reflect unequal access to care and to healthy living conditions.',
  F('hyperf', 'Flow chart from diabetes and hypertension to nephron loss, hyperfiltration and glomerulosclerosis', 'The remaining nephrons work harder and are then lost as well.')
  + P3('ckdprev', 'Prevention of chronic kidney disease', 'Prevention of type 2 diabetes and hypertension: healthy weight, physical activity, less sodium, no smoking', 'Yearly ACR and eGFR in people with diabetes; testing in hypertension or a family history', 'Blood glucose and blood pressure control, avoidance of nephrotoxins, to delay end-stage kidney disease'),
  'In a prevention question, look for what can be changed early: glucose, blood pressure, smoking and nephrotoxins.', R['ckd'])
q('Stages of chronic kidney disease', 'tests',
  ('The nurse is reviewing the stages of chronic kidney disease with a nursing student. The reference range for the estimated glomerular filtration rate (eGFR) is 60 mL/min/1.73 m² or higher.', 'Which of the following statements are correct?'),
  [(Y, 'An eGFR of 38 mL/min/1.73 m² for 6 months corresponds to stage 3b.', 'Stage 3b is an eGFR of 30 to 44.'),
   (Y, 'An eGFR of 95 mL/min/1.73 m² with persistent albuminuria corresponds to stage 1.', 'The filtration is normal, but there is a marker of kidney damage.'),
   (Y, 'An eGFR below 15 mL/min/1.73 m² corresponds to stage 5.', 'This is end-stage kidney disease.'),
   (N, 'An eGFR of 50 mL/min/1.73 m² for 3 days confirms chronic kidney disease.', 'The change must persist for <b>more than 3 months</b>. A sudden fall suggests acute kidney injury.'),
   (N, 'An eGFR of 22 mL/min/1.73 m² corresponds to stage 2.', 'Stage 4 is an eGFR of 15 to 29. Stage 2 is 60 to 89 with a marker of damage.'),
   (N, 'Most clients with stage 2 have pruritus, nausea and confusion.', 'Uremic symptoms appear <b>late</b>, usually in stage 5.')],
  'The stage shows <b>how much filtration is left</b>. The amount of albumin in the urine (ACR) is assessed as well, because it predicts how quickly the disease progresses.',
  T('ckdstage', 'Stages of chronic kidney disease', ['Stage', 'eGFR (mL/min/1.73 m²)', 'What to expect'], [['1', '90 or higher, with a marker of damage', 'No symptoms; albuminuria'], ['2', '60 to 89, with a marker of damage', 'No symptoms; hypertension is possible'], ['3a', '45 to 59', 'Often silent; nocturia'], ['3b', '30 to 44', 'Anemia, bone and mineral changes begin'], ['4', '15 to 29', 'Fatigue, edema, metabolic acidosis, hyperkalemia'], ['5', 'Below 15', 'Uremic syndrome; end-stage kidney disease']], 'Memory aid: start at 90 and go down 30, 30, 15: 90, 60, 30, 15. Stage 3 is split at 45.'),
  'Check two things in every option: the number and the time. Chronic means more than 3 months.', R['ckd'])
q('Laboratory findings in advanced chronic kidney disease', 'tests',
  ('The nurse is reviewing the laboratory results of a male client with stage 5 chronic kidney disease.', 'Which of the following statements correctly explain the results?'),
  [(Y, 'The potassium level increases the risk of arrhythmias.', 'The distal nephron excretes too little potassium.'),
   (Y, 'The low hemoglobin level results from a lack of erythropoietin.', 'The anemia is usually normochromic and normocytic.'),
   (Y, 'The low bicarbonate level indicates metabolic acidosis.', 'The kidneys excrete too little acid and regenerate too little bicarbonate.'),
   (Y, 'The phosphate level is high because filtration is low.', 'Phosphate also stimulates the parathyroid glands.'),
   (N, 'The calcium level is low because the kidneys activate too much vitamin D.', 'They activate <b>too little</b>, so the bowel absorbs less calcium.'),
   (N, 'The urea level shows that the liver is failing.', 'Urea accumulates because the <b>kidneys</b> do not excrete it. In liver failure, the urea level is often low.')],
  'In the last stage, the kidney fails at each of its tasks. What is <b>excreted</b> rises (potassium, phosphate, acid, urea). What is <b>produced</b> falls (erythropoietin, active vitamin D).',
  T('ckdlab', 'Up or down?', ['Rises', 'Falls', 'Consequence'], [['Urea, creatinine', 'GFR', 'Uremic syndrome'], ['Potassium', '', 'Peaked T waves, arrhythmias'], ['Phosphate, PTH', 'Calcium', 'Bone pain, fractures, pruritus'], ['Hydrogen ions', 'Bicarbonate', 'Metabolic acidosis'], ['', 'Erythropoietin, hemoglobin', 'Fatigue, pallor, dyspnea on exertion']], 'Memory aid: what goes OUT goes UP. What the kidney MAKES goes DOWN.')
  + F('ckd', 'Healthy kidney beside a small, pale, granular kidney', 'Few nephrons remain, and the kidney is small and scarred.'),
  'Check the mechanism as well as the value. “Low calcium” is true here, but the reason in the option is false.', R['ckd'],
  tabs=[labs([('Potassium (K)', '3.5–5.1 mmol/L', '6.2 mmol/L'), ('Bicarbonate (HCO₃)', '21–32 mmol/L', '16 mmol/L'), ('Phosphate (PO₄)', '0.81–1.58 mmol/L', '2.4 mmol/L'), ('Calcium, total', '2.12–2.52 mmol/L', '1.95 mmol/L'), ('Hemoglobin (Hgb)', 'Male: 125–170 g/L', '91 g/L'), ('Urea', '2.1–8.0 mmol/L', '34 mmol/L')])])
q('Mineral and bone disorder in chronic kidney disease', 'pathogenesis',
  ('The student nurse is studying renal osteodystrophy in clients with chronic kidney disease.', 'Which of the following statements are correct?'),
  [(Y, 'The kidneys produce less calcitriol.', 'This is the active form of vitamin D. Less calcium is absorbed.'),
   (Y, 'Phosphate is retained.', 'The nephrons filter too little of it.'),
   (Y, 'Secondary hyperparathyroidism develops.', 'Low calcium, high phosphate and low calcitriol stimulate the parathyroid glands.'),
   (Y, 'The risk of fractures is increased.', 'PTH releases calcium from the bone, which becomes weak.'),
   (N, 'The parathyroid glands atrophy.', 'They are stimulated constantly and <b>enlarge</b>.'),
   (N, 'Calcium deposits occur only in bone.', 'Calcium and phosphate also deposit in <b>blood vessels and soft tissue</b>, which increases the cardiovascular risk.')],
  'The body defends its blood calcium at the <b>cost of the bone</b>. Typical manifestations are bone pain, fractures and pruritus. Many clients have no symptoms for years.',
  F('mbd', 'Flow chart from kidney failure to low calcitriol and high phosphate, hypocalcemia, hyperparathyroidism and bone disease', 'Follow the chain from the kidney to the parathyroid glands and then to the bone.'),
  'Learn the pattern as three arrows: phosphate ↑, calcium ↓, PTH ↑.', R['ckd'])
q('Uremic syndrome', 'manifestations',
  ('The nurse is assessing a client with end-stage kidney disease who has missed several dialysis sessions.', 'Which of the following findings would be consistent with <b>uremic syndrome</b>?'),
  [(Y, 'Confusion and asterixis', 'Uremic toxins affect the brain (uremic encephalopathy).'),
   (Y, 'Generalized pruritus with dry skin', 'Toxins, phosphate and dry skin contribute.'),
   (Y, 'A pericardial friction rub', 'Uremic toxins inflame the pericardium.'),
   (Y, 'Anorexia with a metallic taste', 'Urea is changed to ammonia in the saliva.'),
   (Y, 'Epistaxis and easy bruising', 'The platelets do not function normally, although their number may be normal.'),
   (N, 'Jaundice', 'This suggests liver disease or hemolysis. The skin in uremia may be sallow (yellow-brown), but the sclerae stay white.'),
   (N, 'Polycythemia', 'Erythropoietin is low, so <b>anemia</b> is expected.')],
  '<b>Azotemia</b> is a laboratory finding: high urea and creatinine. <b>Uremia</b> is the clinical syndrome that follows, when toxins affect almost every organ.',
  T('uremia', 'Uremic syndrome by body system', ['System', 'Findings'], [['Neurological', 'Lethargy, confusion, asterixis, seizures, peripheral neuropathy, restless legs'], ['Cardiovascular', 'Hypertension, pericarditis, heart failure, accelerated atherosclerosis'], ['Respiratory', 'Pulmonary edema, deep respirations (acidosis)'], ['Gastrointestinal', 'Anorexia, nausea, metallic taste, stomatitis, bleeding'], ['Hematological', 'Anemia, platelet dysfunction, infections'], ['Skin', 'Pruritus, pallor or yellow-brown colour, uremic frost (rare)'], ['Musculoskeletal', 'Bone pain, fractures, muscle cramps'], ['Endocrine', 'Secondary hyperparathyroidism, amenorrhea, erectile dysfunction']]),
  'Work from head to toe. Uremia affects every system, so accept findings of many organs, but not those with the wrong direction, such as polycythemia.', R['ckd'])
write('NURS 1021', 7, 'Urinary Disorders', when='2027-01-02T20:00:00.000Z')
