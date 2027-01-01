"""NURS 1021 Unit 9 (Reproductive Disorders): 38 SATA questions on the learning outcomes. python3 drafts/sata/unit9.py -> set_1021_u9_sata.json"""
from satakit import *
import unit9_figs
unit9_figs.main()
CU, GU, GO, GY, STI = 'pediatrics/congenital-anomalies-of-the-kidney-and-urinary-tract/', 'genitourinary-disorders/', 'oncology/gynecologic-tumors/', 'gynecology-and-obstetrics/', 'infectious-diseases/sexually-transmitted-infections-stis/'
R = dict(urethra=('Urethral Anomalies', CU + 'urethral-anomalies'), crypt=('Cryptorchidism', CU + 'cryptorchidism'), priap=('Priapism', GU + 'symptoms-of-genitourinary-disorders/priapism'), tors=('Testicular Torsion', GU + 'penile-and-scrotal-disorders/testicular-torsion'),
         bph=('Benign Prostatic Hyperplasia (BPH)', GU + 'benign-prostate-disease/benign-prostatic-hyperplasia'), prost=('Prostate Cancer', 'oncology/genitourinary-cancers/prostate-cancer'), sti=('Overview of Sexually Transmitted Infections', STI + 'overview-of-sexually-transmitted-infections'),
         gono=('Gonorrhea', STI + 'gonorrhea'), chlam=('Urogenital Chlamydial Infections', STI + 'urogenital-chlamydial-infections'), syph=('Syphilis', STI + 'syphilis'), amen=('Amenorrhea', GY + 'abnormal-uterine-bleeding/amenorrhea'), dysm=('Dysmenorrhea', GY + 'abnormal-uterine-bleeding/dysmenorrhea'),
         pid=('Pelvic Inflammatory Disease (PID)', GY + 'vaginitis-cervicitis-and-pelvic-inflammatory-disease/pelvic-inflammatory-disease-pid'), endo=('Endometriosis', GY + 'endometriosis/endometriosis'), cerv=('Cervical Cancer', GO + 'cervical-cancer'), endoca=('Endometrial Cancer', GO + 'endometrial-cancer'),
         ovar=('Ovarian, Fallopian Tube, and Peritoneal Cancer', GO + 'ovarian-fallopian-tube-and-peritoneal-cancer'), mass=('Breast Masses', GY + 'breast-disorders/breast-masses'), breast=('Breast Cancer', 'oncology/breast-cancer/breast-cancer'))
Y, N = True, False
plain = lambda s: re.sub(r'</?b>', '', s) if s else s
def T(name, title, head, rows, note=None): return fig(table('sata9-' + name, title, head, [[plain(c) for c in r] for r in rows], plain(note)), '', '')
def M(name, title, letters, note=None, col='blue'): return fig(mnemonic('sata9-' + name, title, letters, note, col), '', '')
def F(name, alt, cap): return fig('sata9-' + name, alt, cap)
def P3(name, title, a, b, c, note=None): return T(name, title, ['Level', 'Examples'], [['Primary', a], ['Secondary', b], ['Tertiary', c]], note)
DOR = lambda cap: F('dorsal', 'Cross-section of the penis with the dorsal side, the ventral side and the urethra labelled', cap)
DES = lambda cap: F('descent', 'Path of testicular descent with the abdominal, inguinal, high scrotal and normal positions', cap)
TOR = lambda cap: F('torsion', 'Normal testis beside a dark, horizontal testis on a twisted spermatic cord', cap)
BPH = lambda cap: F('bph', 'Normal prostate beside an enlarged prostate that compresses the urethra, with a thick bladder wall and wide ureters', cap)
ZONE = lambda cap: fig('sa-prostate', 'Cross-sections of a normal prostate, benign prostatic hyperplasia around the urethra, and cancer at the edge', cap)
GERM = lambda cap: F('germs', 'Gonococci in pairs inside a neutrophil beside a chlamydial inclusion inside an epithelial cell', cap)
SYPH = lambda cap: F('syph', 'Timeline of primary, secondary, latent and tertiary syphilis', cap)
AXIS = lambda cap: F('axis', 'Flow chart from hypothalamus to pituitary, ovary and uterus with causes of amenorrhea at each level', cap)
PROS = lambda cap: F('prosta', 'Flow chart: prostaglandins cause uterine contractions, ischemia and systemic manifestations', cap)
PIDF = lambda cap: F('pid', 'Uterus, tubes and ovaries with infection that ascends from the cervix and an abscess at one ovary', cap)
ENDO = lambda cap: fig('real-endometriosis', 'Uterus, tubes and ovaries with endometrial implants in the pelvis and a cyst in one ovary', cap)
CIN = lambda cap: F('cin', 'Cervical epithelium: normal, CIN 1, CIN 3 and invasive carcinoma through the basement membrane', cap)
HPV = lambda cap: F('hpv', 'Flow chart: most HPV infections clear; persistent infection inactivates p53 and RB', cap)
GYN = lambda cap: F('gyn', 'Uterus, tubes and ovaries with an endometrial, a cervical and an ovarian cancer', cap)
ESTR = lambda cap: F('estro', 'Flow chart: obesity and anovulation lead to unopposed estrogen, hyperplasia and endometrial adenocarcinoma', cap)
DUCT = lambda cap: F('duct', 'Normal breast duct, ductal carcinoma in situ and invasive carcinoma that reaches a lymph vessel', cap)
SKIN = lambda cap: F('skin', 'Skin dimpling from a shortened ligament beside peau d’orange from blocked lymph vessels', cap)

# ------------------------------------------------------------------ congenital disorders
outcome('Congenital disorders: hypospadias, epispadias and cryptorchidism')
q('Hypospadias', 'manifestations',
  ('The nurse is assessing a male newborn who has hypospadias.', 'Which of the following findings are expected?'),
  [(Y, 'The urethral meatus is on the ventral side of the penis.', 'The opening can lie anywhere from the glans to the perineum.'),
   (Y, 'The foreskin forms a hood on the dorsal side only.', 'The foreskin does not fuse on the ventral side, so it is incomplete.'),
   (Y, 'The penis curves downward (chordee).', 'Fibrous or short ventral tissue causes a ventral curvature.'),
   (N, 'The urethral meatus is on the dorsal side of the penis.', 'This is <b>epispadias</b>.'),
   (N, 'The bladder is exposed through the lower abdominal wall.', 'This is <b>bladder exstrophy</b>, which is associated with epispadias.'),
   (N, 'The foreskin is trapped behind the glans and is edematous.', 'This is <b>paraphimosis</b>, an acquired emergency.')],
  'In <b>hypospadias</b>, the urethral folds do not fuse completely during early fetal development. The urethra opens on the underside (ventral side), and the foreskin is incomplete there. Severe forms deflect the urinary stream.',
  DOR('The ventral side is the side of the urethra.')
  + M('hypo', 'Word link', [('HYPO', 'Below', 'Opening on the VENTRAL (under) side'), ('EPI', 'Above', 'Opening on the DORSAL (upper) side')], 'Compare: HYPOdermic = under the skin. EPIdermis = on top.', 'blue'),
  'Two options contradict each other (ventral and dorsal), so only one can be correct. Translate the prefix first: hypo = below.', R['urethra'])
q('Epispadias compared with hypospadias', 'pathogenesis',
  ('The student nurse is studying epispadias and hypospadias.', 'Which of the following statements are correct?'),
  [(Y, 'Hypospadias is much more common than epispadias.', 'Hypospadias affects about 1 in 250 male newborns. Epispadias is rare.'),
   (Y, 'Epispadias is often associated with bladder exstrophy.', 'Both result from a defect in the closure of the lower abdominal wall.'),
   (Y, 'Epispadias may cause urinary incontinence.', 'In severe forms, the bladder neck and the urinary sphincter are also affected.'),
   (Y, 'Epispadias can also occur in females.', 'The urethra then opens near the clitoris or higher.'),
   (N, 'Epispadias results from incomplete fusion of the urethral folds on the ventral side.', 'This is the pathogenesis of <b>hypospadias</b>.'),
   (N, 'Both disorders are acquired after a urinary tract infection.', 'Both are <b>congenital</b>.')],
  'The two disorders have different origins. <b>Hypospadias</b> is a failure of ventral fusion. <b>Epispadias</b> belongs to the exstrophy-epispadias complex, a defect of the midline closure.',
  T('hypoepi', 'Two congenital defects of the urethra', ['', 'Hypospadias', 'Epispadias'], [['Opening', 'Ventral', 'Dorsal'], ['Frequency', 'Common', 'Rare'], ['Origin', 'Urethral folds do not fuse', 'Abdominal wall and bladder do not close normally'], ['Associated with', 'Chordee, cryptorchidism, inguinal hernia', 'Bladder exstrophy, urinary incontinence']], 'Hypospadias with testes that cannot be palpated: a disorder of sex development, such as congenital adrenal hyperplasia, is possible.'),
  'Link EPIspadias with EXstrophy and incontinence. Both defects lie at the front and top, near the bladder.', R['urethra'])
q('Risk factors for cryptorchidism', 'etiology',
  ('The nurse is reviewing the birth history of a male infant with an undescended testis.', 'Which of the following are risk factors for cryptorchidism?'),
  [(Y, 'Preterm birth', 'About 30% of preterm male infants are affected, compared with about 3% at term.'),
   (Y, 'Low birth weight', 'It is a risk factor at any gestational age.'),
   (Y, 'A brother with cryptorchidism', 'A family history increases the risk.'),
   (Y, 'Hypospadias', 'The same disturbance of androgens can cause both disorders.'),
   (N, 'Birth after 41 weeks of gestation', 'The testes descend in the last trimester, so late birth gives <b>more</b> time for descent.'),
   (N, 'Neonatal circumcision', 'Circumcision has no effect on the descent of the testes.'),
   (N, 'Breastfeeding', 'Breastfeeding is not associated with cryptorchidism.')],
  'The testes develop in the abdomen and pass through the inguinal canal from about <b>week 28</b>, guided by the gubernaculum and androgens. An infant who is born early has not finished this process. In most cases, no single cause is found.',
  DES('The descent is usually complete by the end of the third trimester.')
  + T('cryptdesc', 'Undescended, ectopic or retractile?', ['Term', 'Where is the testis?'], [['Undescended', 'On the normal path: abdomen, inguinal canal or high scrotum'], ['Ectopic', 'Away from the normal path: thigh, perineum'], ['Retractile', 'Normal. The cremaster muscle pulls it up, and it returns to the scrotum']]),
  'Remember when descent happens (third trimester). Anything that shortens the third trimester is a risk factor.', R['crypt'])
q('Consequences of cryptorchidism', 'manifestations',
  ('The student nurse is studying why an undescended testis needs attention.', 'Which of the following disorders are associated with cryptorchidism?'),
  [(Y, 'Reduced fertility', 'The higher temperature in the abdomen or groin damages the germ cells.'),
   (Y, 'Testicular cancer', 'The risk is higher, particularly when the testis is in the abdomen.'),
   (Y, 'Testicular torsion', 'The testis is not well fixed and can rotate.'),
   (Y, 'Inguinal hernia', 'The processus vaginalis often stays open.'),
   (N, 'Priapism', 'Priapism is a disorder of penile blood flow.'),
   (N, 'Benign prostatic hyperplasia', 'This disorder is related to <b>age</b> and androgens.'),
   (N, 'Prostate cancer', 'The cancer associated with cryptorchidism is <b>testicular</b>.')],
  'The scrotum is 2 to 4 °C cooler than the body. Sperm production needs this temperature. An empty scrotum on one side is the typical finding. The risks are lower after early correction, but they do not disappear.',
  M('hitt', 'Consequences of cryptorchidism: HITT', [('H', 'Hernia', 'Inguinal: open processus vaginalis'), ('I', 'Infertility', 'Germ cells are too warm'), ('T', 'Torsion', 'Poor fixation'), ('T', 'Tumour', 'Testicular cancer, usually after puberty')], 'The undescended testis takes a HITT.', 'red')
  + P3('cryptprev', 'Prevention and cryptorchidism', 'No smoking and no alcohol during pregnancy; prenatal care that lowers the risk of preterm birth', 'Palpation of the testes at birth and at every well-baby visit', 'Correction in the first 18 months of life; teaching about testicular cancer in adolescence'),
  'All correct options concern the testis or the groin. Two distractors concern the prostate, which is a different organ.', R['crypt'])

# ------------------------------------------------------------------ priapism, torsion, BPH
outcome('Priapism, testicular torsion and benign prostatic hyperplasia')
q('Ischemic priapism', 'manifestations',
  ('The nurse is assessing a client with sickle cell disease who has had ischemic priapism for 5 hours.', 'Which of the following statements about this condition are correct?'),
  [(Y, 'The erection is painful.', 'The pain is caused by ischemia of the smooth muscle.'),
   (Y, 'The erection is not related to sexual stimulation.', 'This is part of the definition of priapism.'),
   (Y, 'The venous outflow from the corpora cavernosa is blocked.', 'Sickled red blood cells obstruct the venous drainage (low-flow priapism).'),
   (Y, 'Permanent erectile dysfunction may result.', 'Ischemia for more than 4 hours can lead to fibrosis.'),
   (N, 'The blood in the corpora cavernosa is bright red and well oxygenated.', 'The trapped blood is <b>dark, hypoxic and acidotic</b>. Bright red blood is typical of nonischemic priapism.'),
   (N, 'The cause is an arterial fistula after perineal trauma.', 'This causes <b>nonischemic</b> (high-flow) priapism, which is usually painless.')],
  'In <b>ischemic priapism</b>, blood enters the corpora cavernosa but cannot leave. Oxygen falls, and the tissue becomes ischemic, as in a compartment syndrome. Other causes include leukemia, cocaine and spinal cord compression. Many cases are idiopathic.',
  F('priap', 'Cross-sections of the penis: flaccid state with open veins, and priapism with the corpora full of dark blood', 'The corpora cavernosa are rigid. The glans stays soft.')
  + T('priaptypes', 'Two types of priapism', ['', 'Ischemic (low flow)', 'Nonischemic (high flow)'], [['Frequency', 'Most cases', 'Rare'], ['Problem', 'Venous outflow is blocked', 'Too much arterial inflow'], ['Pain', 'Severe', 'None or mild'], ['Typical cause', 'Sickle cell disease, leukemia, cocaine', 'Perineal trauma with an arterial fistula'], ['Urgency', 'Emergency', 'Not an emergency']]),
  'The stem gives sickle cell disease. Think: sickled cells obstruct small vessels, blood is trapped, and oxygen falls. Every correct option follows from this.', R['priap'])
q('Manifestations of testicular torsion', 'manifestations',
  ('The nurse is assessing a 14-year-old client with suspected testicular torsion.', 'Which of the following findings are expected?'),
  [(Y, 'Sudden, severe pain in one testis', 'The blood supply stops abruptly.'),
   (Y, 'Nausea and vomiting', 'Visceral nerve fibres from the testis cause these reflex manifestations.'),
   (Y, 'A testis that is high in the scrotum and horizontal', 'The twisted cord becomes shorter and pulls the testis up.'),
   (Y, 'Absent cremasteric reflex on the affected side', 'Stroking the inner thigh does not elevate the testis.'),
   (N, 'Pain that has increased gradually over several days', 'A gradual onset is typical of <b>epididymitis</b>.'),
   (N, 'Purulent urethral discharge', 'This suggests <b>urethritis</b>, for example gonorrhea.'),
   (N, 'A painless scrotal swelling that transmits light', 'This is a <b>hydrocele</b>, a collection of fluid.')],
  '<b>Testicular torsion</b> is rotation of the testis on the spermatic cord. The veins close first, then the artery. The testis becomes edematous, then infarcted. It is an emergency.',
  TOR('Edema and a dark colour are the result of venous congestion and infarction.')
  + T('scrotum', 'Scrotal swelling: four patterns', ['Disorder', 'Onset', 'Pain', 'Typical finding'], [['Testicular torsion', 'Sudden', 'Severe', 'High, horizontal testis; absent cremasteric reflex'], ['Epididymitis', 'Gradual', 'Moderate', 'Fever, dysuria, discharge; the reflex is present'], ['Hydrocele', 'Slow', 'None', 'Transmits light'], ['Testicular cancer', 'Slow', 'Usually none', 'Firm mass that does not transmit light']]),
  'Sudden + severe + adolescent = torsion until proven otherwise. “Gradual” and “painless” describe the opposite.', R['tors'])
q('Pathogenesis of testicular torsion', 'pathogenesis',
  ('The student nurse is studying the etiology and pathogenesis of testicular torsion.', 'Which of the following statements are correct?'),
  [(Y, 'Abnormal fixation of the testis to the tunica vaginalis is a major risk factor.', 'The testis hangs freely like the clapper in a bell (bell-clapper deformity).'),
   (Y, 'It is most common between the ages of 12 and 18 years.', 'There is a second, smaller peak in infancy.'),
   (Y, 'Venous obstruction occurs before arterial obstruction.', 'Veins have thinner walls and a lower pressure.'),
   (N, 'Bacteria ascend from the urethra to the testis.', 'This is the pathogenesis of <b>epididymitis</b>.'),
   (N, 'The torsion always follows trauma.', 'Most cases are <b>spontaneous</b>, often during sleep.'),
   (N, 'The testis can survive without blood flow for at least 24 hours.', 'The chance of saving the testis falls quickly after about <b>6 hours</b>.')],
  'Torsion is a <b>mechanical</b> and <b>vascular</b> disorder. The twisted cord strangulates the vessels: venous congestion, edema, arterial obstruction, ischemia, and infarction.',
  TOR('Follow the spermatic cord from the top of each panel to the testis.')
  + M('twist', 'Testicular torsion: TWIST', [('T', 'Teenager', '12 to 18 years'), ('W', 'Within 6 hours', 'The best chance to save the testis'), ('I', 'Ischemia', 'Veins first, then the artery'), ('S', 'Sudden, severe', 'Pain on one side'), ('T', 'Tipped testis', 'High and horizontal, no cremasteric reflex')], None, 'red'),
  'Be careful with “always” and with long time limits in an ischemic disorder. Both are usually wrong.', R['tors'])
q('Manifestations of benign prostatic hyperplasia', 'manifestations',
  ('The nurse is taking the history of a 68-year-old client with benign prostatic hyperplasia (BPH).', 'Which of the following findings are expected?'),
  [(Y, 'Hesitancy', 'The bladder needs more time to overcome the resistance of the urethra.'),
   (Y, 'A weak urinary stream', 'The urethra is narrow.'),
   (Y, 'Nocturia', 'The bladder does not empty completely, so it is full again sooner.'),
   (Y, 'Dribbling after voiding', 'Urine stays behind the obstruction.'),
   (Y, 'A sensation of incomplete emptying', 'The post-void residual volume is high.'),
   (N, 'Pain in the lumbar spine and pelvis', 'Bone pain in an older male suggests metastatic <b>prostate cancer</b>.'),
   (N, 'A hard, irregular nodule on rectal examination', 'This suggests <b>cancer</b>. In BPH, the prostate is enlarged, smooth and rubbery.')],
  'The enlarged prostate compresses the urethra. This causes <b>voiding</b> symptoms (hesitancy, weak stream). The bladder wall responds to the extra work and causes <b>storage</b> symptoms (frequency, urgency, nocturia). Together they are called lower urinary tract symptoms (LUTS).',
  BPH('Voiding symptoms come from number 1. Storage symptoms come from numbers 2 and 3.')
  + M('funwise', 'Lower urinary tract symptoms: FUN WISE', [('F', 'Frequency', 'Storage'), ('U', 'Urgency', 'Storage'), ('N', 'Nocturia', 'Storage'), ('W', 'Weak stream', 'Voiding'), ('I', 'Intermittency', 'Voiding'), ('S', 'Straining', 'Voiding'), ('E', 'Emptying incomplete', 'Voiding')], None, 'amber'),
  'Ask of each option: does it describe the FLOW of urine? Bone pain and a hard nodule do not. They describe cancer.', R['bph'])
q('Pathogenesis and complications of BPH', 'pathogenesis',
  ('The student nurse is studying the pathogenesis of benign prostatic hyperplasia (BPH).', 'Which of the following statements are correct?'),
  [(Y, 'The nodules develop in the area around the urethra.', 'They grow in the periurethral (transition) zone.'),
   (Y, 'Dihydrotestosterone stimulates the growth of prostate cells.', '5-alpha-reductase converts testosterone to this more potent hormone inside the prostate.'),
   (Y, 'Residual urine increases the risk of urinary tract infection.', 'Urine that does not move is a good medium for bacteria. Calculi can form as well.'),
   (Y, 'Long-standing obstruction can cause hydronephrosis.', 'The back pressure reaches the ureters and the kidneys.'),
   (N, 'BPH is a precursor of prostate cancer.', 'BPH is <b>not</b> premalignant. Both are common with age, so a client may have both.'),
   (N, 'The severity of the symptoms depends only on the size of the prostate.', 'A small nodule close to the urethra may obstruct more than a large one farther away.'),
   (N, 'BPH is most common in males younger than 40 years.', 'The frequency rises with <b>age</b>. Most males older than 80 years have histologic BPH.')],
  '<b>Hyperplasia</b> is an increase in the number of cells. Age and androgens are the main factors. The consequences follow the urine upward: urethra, bladder, ureters, kidneys.',
  BPH('Read the numbers from 1 to 4. The effect moves from the prostate to the kidney.')
  + T('bphcx', 'Complications of BPH', ['Level', 'Complication'], [['Urethra', 'Acute urinary retention: sudden inability to void, suprapubic distension'], ['Bladder', 'Hypertrophy and diverticula of the wall, infection, calculi, hematuria'], ['Kidneys', 'Hydronephrosis, chronic kidney disease']], 'BPH = Benign, Presses on the pipe, Hyperplasia.'),
  '“Only” makes a statement very strict. Location matters as well as size, so this option is incorrect.', R['bph'])

# ------------------------------------------------------------------ prostate cancer
outcome('Prostate cancer')
q('Risk factors for prostate cancer', 'etiology',
  ('The student nurse is preparing a presentation on prostate cancer.', 'Which of the following are risk factors?'),
  [(Y, 'Age over 65 years', 'Age is the strongest risk factor. The disease is rare before 50 years.'),
   (Y, 'African or Caribbean ancestry', 'The incidence and the mortality are higher in Black males.'),
   (Y, 'A father or brother with prostate cancer', 'One affected first-degree relative about doubles the risk.'),
   (Y, 'A BRCA2 gene mutation', 'BRCA genes repair DNA. A mutation also raises the risk of breast, ovarian and pancreatic cancer.'),
   (N, 'Benign prostatic hyperplasia', 'It is common at the same age, but it is not a precursor of cancer.'),
   (N, 'Cryptorchidism', 'It is a risk factor for <b>testicular</b> cancer.')],
  'Prostate cancer is the most common cancer in Canadian males, apart from nonmelanoma skin cancer. About 95% are <b>adenocarcinomas</b>, which grow under the influence of androgens. Most arise in the <b>peripheral zone</b>, far from the urethra.',
  ZONE('The position explains the symptoms: cancer is usually far from the urethra, so it is silent early.')
  + P3('prostprev', 'Prevention and prostate cancer', 'No proven primary prevention. Regular physical activity, no smoking and a healthy weight are advised for general health', 'Discussion of the benefits and harms of prostate-specific antigen (PSA) testing; earlier for clients with a family history, a BRCA2 mutation or African or Caribbean ancestry', 'Monitoring of bone health; rehabilitation for urinary incontinence and erectile dysfunction', 'PSA screening for everyone is not recommended in Canada, because it also finds cancers that would never cause harm.'),
  'Three risk factors cannot be changed: age, ancestry and family. Ask which organ an option affects: cryptorchidism concerns the testis.', R['prost'])
q('Advanced prostate cancer', 'manifestations',
  ('The nurse is assessing a 74-year-old male client with newly diagnosed prostate cancer and reviews the laboratory results.', 'Which of the following findings are consistent with advanced disease?'),
  [(Y, 'Back pain that is worse at night', 'The cancer often metastasizes to the lumbar spine and the pelvis.'),
   (Y, 'The alkaline phosphatase level', 'Osteoblasts release this enzyme. It rises with osteoblastic metastases.'),
   (Y, 'New weakness of both legs', 'This suggests compression of the spinal cord by a vertebral metastasis.'),
   (Y, 'The creatinine level', 'The cancer can obstruct the ureters, and the glomerular filtration rate falls.'),
   (Y, 'The hemoglobin level', 'Anemia is common when metastases replace bone marrow and with chronic disease.'),
   (N, 'A soft, smooth prostate on rectal examination', 'The prostate is typically <b>hard, irregular or fixed</b>.'),
   (N, 'Painless swelling of one testis', 'This suggests <b>testicular cancer</b> or a hydrocele.')],
  'Prostate cancer spreads to the pelvic lymph nodes and, through the vertebral veins, to the <b>bones</b>. The metastases are mainly <b>osteoblastic</b>: new, but weak, bone is formed. The very high PSA level also suggests metastatic disease.',
  T('prostmet', 'Where the cancer goes, what the nurse finds', ['Site', 'Findings'], [['Urethra and bladder', 'Weak stream, hematuria, urinary retention (late)'], ['Ureters', 'Flank pain, high creatinine'], ['Spine, pelvis, ribs, femur', 'Bone pain, pathologic fracture, high alkaline phosphatase'], ['Spinal cord', 'Leg weakness, sensory loss, urinary retention or incontinence'], ['Bone marrow', 'Anemia: fatigue, pallor']], 'Older male + new back pain = think of bone metastases.')
  + ZONE('Compare the smooth enlargement of BPH with the hard mass of cancer.'),
  'For every abnormal result, ask “from which organ?”. Alkaline phosphatase = bone. Creatinine = kidney.', R['prost'],
  tabs=[labs([('Prostate-specific antigen (PSA)', '< 3.1 µg/L', '148 µg/L'), ('Alkaline phosphatase', '50–136 IU/L', '412 IU/L'), ('Hemoglobin (Hgb)', '125–170 g/L', '96 g/L'), ('Creatinine', '49–93 µmol/L', '186 µmol/L')])])

# ------------------------------------------------------------------ STIs
outcome('Sexually transmitted infections: gonorrhea, chlamydia and syphilis')
q('Risk factors for sexually transmitted infections', 'prevention',
  ('The nurse is teaching a class of college students about sexually transmitted infections (STIs).', 'Which of the following factors increase the risk of chlamydia, gonorrhea and syphilis?'),
  [(Y, 'Age under 25 years', 'Chlamydia is most common in this age group. Immature cervical epithelium is more easily infected.'),
   (Y, 'A new sexual partner in the past 3 months', 'Each new partner adds the risks of earlier contacts.'),
   (Y, 'A previous STI', 'Infection does not give lasting immunity, so reinfection is common.'),
   (Y, 'Inconsistent use of condoms', 'Condoms reduce contact with infected fluids and mucous membranes.'),
   (N, 'Use of an oral contraceptive together with condoms', 'The condom protects against STIs. The contraceptive does not replace it.'),
   (N, 'Immunization against human papillomavirus (HPV)', 'The vaccine <b>protects</b> against HPV. It does not change the risk of bacterial STIs.'),
   (N, 'Sharing a toilet seat with an infected person', 'These bacteria survive only a short time outside the body.')],
  'Chlamydia, gonorrhea and syphilis are <b>bacterial</b> and reportable in Canada. Many infected persons have no manifestations and transmit the infection without knowing it.',
  P3('stiprev', 'Prevention of bacterial STIs', 'Condoms and dental dams; fewer partners; testing of both partners before unprotected contact', 'Yearly testing of sexually active persons under 30 years for chlamydia and gonorrhea; testing for syphilis in every pregnancy; notification and testing of partners', 'Follow-up of clients with pelvic inflammatory disease, infertility or neurosyphilis')
  + T('threebugs', 'Three bacterial STIs', ['', 'Bacterium', 'Hallmark'], [['Chlamydia', 'Chlamydia trachomatis, obligate intracellular', 'Usually SILENT'], ['Gonorrhea', 'Neisseria gonorrhoeae, gram-negative diplococcus', 'PURULENT discharge'], ['Syphilis', 'Treponema pallidum, spirochete', 'PAINLESS chancre, then a RASH']]),
  'Read each option to the end. “Together with condoms” changes the risk.', R['sti'])
q('Gonococcal urethritis', 'manifestations',
  ('The nurse is assessing a male client with gonococcal urethritis.', 'Which of the following findings are expected?'),
  [(Y, 'Purulent, yellow-green urethral discharge', 'Many neutrophils migrate to the infected mucosa.'),
   (Y, 'Dysuria', 'Urine passes over the inflamed mucosa.'),
   (Y, 'Onset 2 to 14 days after exposure', 'The incubation period is short.'),
   (Y, 'Erythema of the urethral meatus', 'It is a sign of acute inflammation.'),
   (N, 'A painless ulcer with a firm base', 'This is the chancre of primary <b>syphilis</b>.'),
   (N, 'A cluster of painful vesicles', 'This is typical of <b>genital herpes</b>.'),
   (N, 'A rash on the palms and soles', 'This is typical of secondary <b>syphilis</b>.')],
  '<b>Neisseria gonorrhoeae</b> is a gram-negative diplococcus. It attaches to columnar epithelium with pili and causes an intense neutrophil response. In some clients, the infection is asymptomatic.',
  GERM('On a Gram stain, gonococci appear as pairs of pink “coffee beans” inside neutrophils.')
  + T('lesion', 'What does the nurse see?', ['Infection', 'Finding', 'Pain'], [['Gonorrhea', 'Thick, purulent discharge', 'Dysuria'], ['Chlamydia', 'Thin, clear to mucopurulent discharge, or nothing', 'Mild or none'], ['Primary syphilis', 'One firm ulcer', 'None'], ['Genital herpes', 'Cluster of vesicles, then shallow ulcers', 'Painful']]),
  'Sort by lesion type. Gonorrhea gives DISCHARGE. Ulcers, vesicles and a rash belong to other infections.', R['gono'])
q('Complications of untreated gonorrhea', 'manifestations',
  ('The student nurse is studying the complications of untreated gonorrhea.', 'Which of the following complications can occur?'),
  [(Y, 'Pelvic inflammatory disease', 'The bacteria ascend from the cervix to the uterus and the tubes in 10% to 20% of females.'),
   (Y, 'Epididymitis', 'The bacteria ascend from the urethra to the epididymis.'),
   (Y, 'Conjunctivitis in the newborn', 'The eyes are infected in the birth canal. This is called ophthalmia neonatorum and can cause blindness.'),
   (Y, 'Septic arthritis', 'The bacteria can spread through the blood to the joints, often one knee.'),
   (N, 'Aneurysm of the ascending aorta', 'This is a complication of tertiary <b>syphilis</b>.'),
   (N, 'Cervical cancer', 'The cause is persistent infection with high-risk <b>HPV</b>.')],
  'Gonococci spread in two ways. They <b>ascend</b> along the mucosa to the tubes or the epididymis. Rarely (less than 1%), they enter the <b>blood</b>: disseminated gonococcal infection with migratory joint pain, tenosynovitis and a few pustules on the limbs.',
  T('gonocx', 'How far can gonorrhea spread?', ['Route', 'Complication'], [['Upward in females', 'Endometritis, salpingitis, tubo-ovarian abscess, infertility, ectopic pregnancy'], ['Upward in males', 'Epididymitis, sometimes infertility'], ['To the newborn', 'Purulent conjunctivitis 2 to 5 days after birth'], ['Through the blood', 'Arthritis, tenosynovitis, skin pustules; rarely endocarditis or meningitis']])
  + GERM('The neutrophil response also causes the scars.'),
  'Name the organism behind each option. The aorta belongs to syphilis, and cervical cancer belongs to HPV.', R['gono'])
q('Pathogenesis of chlamydia', 'pathogenesis',
  ('The student nurse is studying infection with Chlamydia trachomatis.', 'Which of the following statements are correct?'),
  [(Y, 'It is the most common reportable bacterial STI in Canada.', 'The highest rates are in persons under 25 years.'),
   (Y, 'The organism can multiply only inside human cells.', 'It is an obligate intracellular bacterium.'),
   (Y, 'Most infected females have no manifestations.', 'The infection persists and may be found only by screening.'),
   (Y, 'Coinfection with gonorrhea is common.', 'The two organisms share the same route and the same risk factors.'),
   (N, 'The organism is a virus.', 'It is a <b>bacterium</b>, although it lives inside cells as viruses do.'),
   (N, 'A person who has recovered is immune for life.', 'Reinfection is common.')],
  'The infectious form (elementary body) enters columnar epithelial cells, multiplies in an <b>inclusion</b>, and leaves to infect other cells. The inflammation is mild but long-lasting. It can scar the tubes before the client notices anything.',
  GERM('Chlamydiae multiply inside the blue inclusion, hidden from the immune response.')
  + M('silent', 'Chlamydia: SILENT', [('S', 'Screening finds it', 'No manifestations in most females'), ('I', 'Intracellular', 'Multiplies only in human cells'), ('L', 'Long-lasting', 'Mild, chronic inflammation'), ('E', 'Ectopic pregnancy', 'Scarred tubes'), ('N', 'Newborn', 'Conjunctivitis and pneumonia'), ('T', 'Together with gonorrhea', 'Coinfection')], None, 'purple'),
  'Know the class of each organism. Chlamydia, gonorrhea and syphilis are bacterial. HPV, herpes and HIV are viral.', R['chlam'])
q('Manifestations of chlamydial infection', 'manifestations',
  ('The nurse is assessing a 20-year-old female client with a positive test for chlamydia.', 'Which of the following findings may be present?'),
  [(Y, 'No symptoms', 'This is the most common presentation.'),
   (Y, 'Mucopurulent cervical discharge', 'The infected endocervix is inflamed.'),
   (Y, 'Bleeding after intercourse', 'The inflamed cervix is friable (bleeds easily when touched).'),
   (Y, 'Dysuria with urinary frequency', 'The urethra may be infected as well.'),
   (N, 'A firm, painless ulcer on the labia', 'This suggests primary <b>syphilis</b>.'),
   (N, 'Cauliflower-like growths on the vulva', 'These are anogenital warts, caused by <b>HPV</b> types 6 and 11.'),
   (N, 'Frothy, yellow-green vaginal discharge with erythema of the vagina', 'This is typical of <b>trichomoniasis</b>.')],
  'When manifestations occur, they come from <b>cervicitis</b> and <b>urethritis</b>. Lower abdominal pain or dyspareunia suggests that the infection has reached the upper genital tract.',
  T('chlamwho', 'Chlamydia in different clients', ['Client', 'Possible findings', 'Long-term risk'], [['Female', 'None, cervicitis, postcoital bleeding, dysuria', 'PID, infertility, ectopic pregnancy'], ['Male', 'None, clear to mucopurulent discharge, dysuria', 'Epididymitis, reactive arthritis'], ['Newborn', 'Conjunctivitis at 5 to 14 days, pneumonia at 1 to 3 months', 'Respiratory illness']])
  + GERM('The infected columnar cells of the endocervix are the source of the discharge.'),
  '“No symptoms” may look like a trick, but in chlamydia it is the most typical answer.', R['chlam'])
q('Primary syphilis', 'manifestations',
  ('The nurse is assessing a client with primary syphilis.', 'Which of the following findings are expected?'),
  [(Y, 'A painless ulcer at the site of exposure', 'This is the chancre. It can be genital, anal or oral.'),
   (Y, 'An ulcer with a firm base', 'The firm base is caused by infiltration with plasma cells and lymphocytes.'),
   (Y, 'Firm, nontender inguinal lymph nodes', 'The spirochetes reach the regional lymph nodes within hours.'),
   (N, 'A maculopapular rash on the palms', 'This occurs in <b>secondary</b> syphilis.'),
   (N, 'Several painful, shallow ulcers', 'This is typical of <b>genital herpes</b>.'),
   (N, 'Loss of coordination of gait', 'This may occur years later in <b>late neurosyphilis</b> (tabes dorsalis).')],
  '<b>Treponema pallidum</b> enters through mucous membranes or broken skin. The chancre appears about 3 weeks later (range about 10 to 90 days) and heals by itself in 3 to 12 weeks. The bacteria have already spread. Many clients never notice the lesion.',
  SYPH('The chancre heals, but the infection continues.')
  + M('chancre', 'The chancre: four times “one or no”', [('1', 'One lesion', 'Usually single'), ('0', 'No pain', 'Nerves are damaged by ischemia'), ('0', 'No pus', 'Clean base'), ('0', 'No scar', 'Usually heals by itself')], None, 'red'),
  'Syphilis = painLESS. Herpes = painFUL. This one contrast answers many questions.', R['syph'])
q('Secondary syphilis', 'manifestations',
  ('The nurse is assessing a client who had a painless genital ulcer 2 months ago and now has secondary syphilis.', 'Which of the following findings are expected?'),
  [(Y, 'A rash on the palms and soles that does not itch', 'The rash is symmetrical and is caused by spirochetes in the skin.'),
   (Y, 'Generalized lymphadenopathy', 'The infection is now systemic.'),
   (Y, 'Moist, flat papules in the perianal area', 'These are condylomata lata. They contain many spirochetes and are very contagious.'),
   (Y, 'Patchy loss of hair', 'The hair follicles are affected (“moth-eaten” alopecia).'),
   (Y, 'Fever and malaise', 'They reflect the spread of the bacteria in the blood.'),
   (N, 'An aneurysm of the ascending aorta', 'This develops <b>years</b> later, in tertiary syphilis.'),
   (N, 'Purulent urethral discharge', 'This is typical of <b>gonorrhea</b>.')],
  'In the <b>secondary stage</b>, the spirochetes spread in the blood and cause manifestations in many organs. The lesions disappear without treatment, and the client may believe that the disease is cured.',
  SYPH('The second stage is the most contagious.')
  + T('wartlata', 'Two lesions that are easily confused', ['', 'Condylomata lata', 'Condylomata acuminata'], [['Cause', 'Syphilis', 'HPV types 6 and 11'], ['Look', 'Flat, moist papules', 'Raised, cauliflower-like warts'], ['Memory aid', 'LATA = FLAT, like a plate', 'ACUMINATA = pointed']]),
  'Few rashes involve the palms and soles. Secondary syphilis is the classic one.', R['syph'])
q('Latent and tertiary syphilis', 'pathogenesis',
  ('The student nurse is studying the course of untreated syphilis.', 'Which of the following statements are correct?'),
  [(Y, 'Clients with latent syphilis have no manifestations but have positive serologic tests.', 'The bacteria remain in the tissues.'),
   (Y, 'About one third of untreated clients develop late complications.', 'The others remain in the latent stage or have no further disease.'),
   (Y, 'Tertiary syphilis can cause an aneurysm of the ascending aorta.', 'Inflammation of the vasa vasorum weakens the aortic wall and can cause aortic regurgitation.'),
   (Y, 'Gummas can destroy skin, bone and internal organs.', 'Gummas are granulomatous lesions of tertiary syphilis.'),
   (N, 'The disappearance of the chancre means that the infection is cured.', 'The chancre heals by itself, and the infection <b>continues</b>.'),
   (N, 'The nervous system is affected only in the tertiary stage.', '<b>Neurosyphilis</b> can occur at any stage, for example as meningitis, uveitis or hearing loss.'),
   (N, 'Tertiary syphilis is the most contagious stage.', 'The primary and secondary stages are contagious. The tertiary stage is not.')],
  'The basic lesion of syphilis is <b>obliterative endarteritis</b>: small arteries are inflamed and closed. This explains the damage to the aorta, the brain and the bones years later.',
  SYPH('Look at the time scale on the left: weeks, months, years.')
  + T('tertiary', 'Tertiary syphilis', ['Form', 'Findings'], [['Cardiovascular', 'Aneurysm of the ascending aorta, aortic regurgitation'], ['Gummatous', 'Destructive nodules of skin, bone, liver'], ['Late neurosyphilis', 'Dementia, tabes dorsalis (ataxia, lightning pain), pupils that accommodate but do not react to light']]),
  '“Only” and “cured” are strong words. In syphilis, no manifestations does not mean no disease.', R['syph'])
q('Congenital syphilis', 'manifestations',
  ('The nurse is assessing a 3-week-old infant with early congenital syphilis.', 'Which of the following findings are expected?'),
  [(Y, 'Persistent nasal discharge', 'The rhinitis (“snuffles”) contains many spirochetes and may be bloody.'),
   (Y, 'A rash on the palms and soles', 'The rash may form bullae and then peel.'),
   (Y, 'An enlarged liver and spleen', 'The infection spreads through the blood to all organs.'),
   (Y, 'Jaundice', 'It results from hepatitis and hemolysis.'),
   (N, 'Notched permanent incisors', 'Hutchinson teeth are a <b>late</b> sign, visible when the permanent teeth erupt.'),
   (N, 'Hearing loss at the age of 10 years', 'This is a <b>late</b> manifestation, after the age of 2 years.')],
  '<b>Treponema pallidum</b> crosses the placenta at <b>any time</b> in pregnancy. The risk is highest (50% to 70%) when the mother has primary, secondary or early latent syphilis. It can cause stillbirth, preterm birth and neonatal death. More than half of infected newborns look healthy at birth.',
  T('congsyph', 'Congenital syphilis by age', ['Before 2 years: early', 'After 2 years: late'], [['Snuffles', 'Hutchinson teeth (notched incisors)'], ['Rash, bullae on palms and soles', 'Interstitial keratitis'], ['Hepatosplenomegaly, jaundice, anemia', 'Hearing loss'], ['Painful bones; the infant does not move the limb', 'Saddle nose, sabre shins']], 'Hutchinson triad: teeth, eyes, ears.')
  + P3('congprev', 'Prevention of congenital syphilis', 'Condoms; testing and care of partners before pregnancy', 'Syphilis serology in the first trimester of every pregnancy, repeated at 28 to 32 weeks and at birth where the risk is high', 'Hearing, vision and developmental follow-up of the child', 'Congenital syphilis has risen sharply in Canada since 2018. It is preventable.'),
  'Use the age in the stem: 3 weeks. An infant has no permanent teeth, so this option cannot be correct.', R['syph'])

# ------------------------------------------------------------------ menstrual disorders
outcome('Menstrual disorders: primary and secondary amenorrhea, dysmenorrhea')
q('Primary amenorrhea', 'etiology',
  ('The nurse is caring for a 16-year-old client who has never had a menstrual period.', 'Which of the following can cause primary amenorrhea?'),
  [(Y, 'Turner syndrome', 'The ovaries are replaced by streaks of fibrous tissue, so estrogen is low.'),
   (Y, 'Absence of the uterus and upper vagina from birth', 'This is Müllerian agenesis. The ovaries work normally.'),
   (Y, 'Imperforate hymen', 'Menstrual blood cannot leave. The client may have pain every month.'),
   (Y, 'Anorexia nervosa', 'Low energy intake suppresses gonadotropin-releasing hormone (GnRH) before the first period.'),
   (N, 'Endometriosis', 'It requires menstruation and causes painful, often heavy, periods.'),
   (N, 'Intrauterine adhesions after curettage', 'This is Asherman syndrome, a cause of <b>secondary</b> amenorrhea.'),
   (N, 'Menopause', 'It is the physiologic end of menstruation, so menses have occurred before.')],
  '<b>Primary amenorrhea</b> is the absence of menses by age <b>15</b> in a client with normal growth and secondary sex characteristics. Assessment starts at age <b>13</b> if there is no breast development. Genetic and anatomic causes are frequent.',
  AXIS('Each level can fail. Turner syndrome: ovary. Imperforate hymen: outflow tract. Anorexia: hypothalamus.')
  + T('amendef', 'Primary or secondary?', ['', 'Primary', 'Secondary'], [['Definition', 'Menses have never started', 'Menses have stopped for 3 months (regular cycles) or 6 months (irregular cycles)'], ['Frequent causes', 'Turner syndrome, Müllerian agenesis, imperforate hymen, delayed puberty', 'PREGNANCY, PCOS, stress, weight loss, high prolactin, thyroid disease']]),
  'Primary = never started. Any option that needs earlier menses (menopause, curettage) is excluded.', R['amen'])
q('Functional hypothalamic amenorrhea', 'tests',
  ('The nurse is caring for a 21-year-old client who runs long distances and has had no menses for 7 months. The body mass index is 17 kg/m². The nurse reviews the laboratory results.', 'Which of the following conclusions are correct?'),
  [(Y, 'The client has secondary amenorrhea.', 'Menses were present before and have been absent for more than 3 months.'),
   (Y, 'Pregnancy is not the cause.', 'The β-hCG level is in the nonpregnant range.'),
   (Y, 'The hypothalamus and pituitary do not stimulate the ovaries enough.', 'FSH and estradiol are both low.'),
   (Y, 'The client is at risk of low bone density.', 'Low estrogen increases bone resorption.'),
   (N, 'The ovaries have failed.', 'In primary ovarian insufficiency, FSH would be <b>high</b>.'),
   (N, 'A prolactin-secreting adenoma is the most likely cause.', 'The prolactin level is normal.')],
  'The body needs energy to ovulate. With low intake or high expenditure, the hypothalamus releases less GnRH. FSH, LH and estrogen fall, and ovulation stops. This is <b>functional hypothalamic amenorrhea</b>.',
  AXIS('Start at the top: too little energy, less GnRH, less FSH, less estrogen.')
  + T('fsh', 'FSH shows the level of the problem', ['Level', 'FSH', 'Estradiol', 'Example'], [['Hypothalamus or pituitary', 'Low or normal', 'Low', 'Weight loss, strenuous exercise, stress'], ['Ovary', 'High', 'Low', 'Turner syndrome, primary ovarian insufficiency, menopause'], ['Uterus', 'Normal', 'Normal', 'Intrauterine adhesions']], 'Low energy availability, menstrual dysfunction and low bone density together: the female athlete triad.'),
  'Look at FSH first. HIGH = the ovary does not answer. LOW = the brain does not call.', R['amen'],
  tabs=[labs([('Human chorionic gonadotropin (β-hCG)', 'Nonpregnant: < 5 IU/L', '< 1 IU/L'), ('Follicle-stimulating hormone (FSH)', 'Midfollicular phase: 3.9–8.8 IU/L', '1.6 IU/L'), ('Estradiol (E2)', 'Follicular phase: 50–100 pmol/L', '28 pmol/L'), ('Prolactin', 'Premenopausal: 3–27 µg/L', '12 µg/L')])])
q('Primary dysmenorrhea', 'manifestations',
  ('The nurse is assessing a 17-year-old client with primary dysmenorrhea.', 'Which of the following findings are expected?'),
  [(Y, 'Crampy suprapubic pain that begins with menses or just before', 'Prostaglandins are highest when the endometrium breaks down.'),
   (Y, 'Pain that radiates to the lower back and thighs', 'The uterus shares spinal nerve segments with these areas.'),
   (Y, 'Nausea and diarrhea on the first day of menses', 'Prostaglandins also stimulate the smooth muscle of the bowel.'),
   (Y, 'Onset within 1 to 2 years after menarche', 'The pain begins when the cycles become ovulatory.'),
   (N, 'A fixed, tender mass beside the uterus', 'The pelvic examination is <b>normal</b> in primary dysmenorrhea.'),
   (N, 'Pain that continues throughout the cycle', 'The pain lasts <b>1 to 3 days</b>.'),
   (N, 'Fever', 'Fever suggests infection, such as <b>pelvic inflammatory disease</b>.')],
  '<b>Primary dysmenorrhea</b> is painful menstruation without pelvic disease. <b>Prostaglandin F2-alpha</b> causes strong contractions and vasoconstriction. The myometrium becomes ischemic, and ischemia causes pain.',
  PROS('The left column explains the cramps. The right column explains the nausea and diarrhea.')
  + P3('dysprev', 'Prevention and primary dysmenorrhea', 'Regular exercise; no smoking', 'Questions about pain and missed school days at each health visit of an adolescent', 'Recognition of a change in the pattern, which can point to endometriosis'),
  '“Primary” means no pelvic disease. So an abnormal examination (a mass) or fever does not fit.', R['dysm'])
q('Secondary dysmenorrhea', 'etiology',
  ('The nurse is taking the history of a 34-year-old client with painful menses.', 'Which of the following findings suggest secondary rather than primary dysmenorrhea?'),
  [(Y, 'The pain began after many years of painless menses.', 'A late onset suggests acquired pelvic disease.'),
   (Y, 'The pain begins several days before the menses.', 'In primary dysmenorrhea, the pain begins with the menses or just before.'),
   (Y, 'The client has pain during intercourse.', 'Dyspareunia suggests endometriosis or pelvic inflammatory disease.'),
   (Y, 'The pain has become worse every year.', 'Primary dysmenorrhea tends to <b>improve</b> with age and after childbirth.'),
   (N, 'The pain is greatest on the first day and disappears by the third day.', 'This is the pattern of <b>primary</b> dysmenorrhea.'),
   (N, 'The pain began at the age of 13 years, 6 months after menarche.', 'This is typical of <b>primary</b> dysmenorrhea.')],
  '<b>Secondary dysmenorrhea</b> is caused by a pelvic disorder. <b>Endometriosis</b> is the most common cause. Others are adenomyosis, uterine leiomyomas (fibroids), pelvic inflammatory disease, cervical stenosis and a copper intrauterine device.',
  T('dyscompare', 'Two types of dysmenorrhea', ['', 'Primary', 'Secondary'], [['Cause', 'Prostaglandins', 'Pelvic disease'], ['Onset', 'Adolescence, soon after menarche', 'Often after 25 years'], ['Timing', 'First 1 to 3 days of menses', 'Days before menses, may continue after'], ['Course', 'Improves with age', 'Progresses'], ['Pelvic examination', 'Normal', 'May be abnormal'], ['Other findings', 'Nausea, diarrhea, headache', 'Dyspareunia, infertility, heavy or irregular bleeding']])
  + M('late', 'Secondary dysmenorrhea: LATE', [('L', 'Later onset', 'After years of painless menses'), ('A', 'Abnormal examination', 'Mass, tenderness, fixed uterus'), ('T', 'Timing is longer', 'Before and after the menses'), ('E', 'Escalates', 'Worse every year')], None, 'purple'),
  'The stem asks for what is different from primary. Exclude every option that describes the typical adolescent pattern.', R['dysm'])

# ------------------------------------------------------------------ PID
outcome('Pelvic inflammatory disease')
q('Manifestations of pelvic inflammatory disease', 'manifestations',
  ('The nurse is assessing a 22-year-old client with acute pelvic inflammatory disease (PID).', 'Which of the following findings are expected?'),
  [(Y, 'Pain in both lower abdominal quadrants', 'Both tubes are usually inflamed.'),
   (Y, 'Pain when the cervix is moved', 'Cervical motion tenderness is a hallmark. The movement stretches inflamed tissue.'),
   (Y, 'Mucopurulent cervical discharge', 'The infection usually begins in the cervix.'),
   (Y, 'Temperature of 38.6° C', 'Fever is part of the systemic inflammatory response.'),
   (Y, 'Bleeding between menses', 'The inflamed endometrium bleeds irregularly.'),
   (N, 'Painless vaginal bleeding after menopause', 'This suggests <b>endometrial cancer</b>. PID is rare after menopause.'),
   (N, 'A painless, firm ulcer on the cervix', 'This suggests primary <b>syphilis</b>.')],
  'PID is an infection of the <b>upper</b> genital tract: endometrium, tubes, ovaries and pelvic peritoneum. Gonorrhea usually causes acute, severe disease. Chlamydia often causes mild disease that is easily missed.',
  PIDF('The numbers follow the infection from the cervix upward.')
  + M('pain', 'PID: PAINFUL', [('P', 'Pelvic pain', 'Both sides'), ('A', 'Adnexal tenderness', 'Tubes and ovaries'), ('I', 'Irregular bleeding', 'Endometritis'), ('N', 'Neisseria and chlamydia', 'Frequent causes'), ('F', 'Fever', 'Above 38.3° C in many clients'), ('U', 'Uterine and cervical motion tenderness', 'Hallmark'), ('L', 'Leukorrhea', 'Mucopurulent discharge')], None, 'red'),
  'PID is an acute inflammation, so expect pain, tenderness, fever and discharge. Painless options do not fit.', R['pid'])
q('Etiology and complications of pelvic inflammatory disease', 'pathogenesis',
  ('The student nurse is studying the etiology and complications of pelvic inflammatory disease (PID).', 'Which of the following statements are correct?'),
  [(Y, 'The microorganisms ascend from the cervix and vagina.', 'The route is upward: cervix, endometrium, tubes, peritoneum.'),
   (Y, 'Several microorganisms are often involved.', 'Gonococci, chlamydiae, Mycoplasma genitalium and vaginal bacteria may be found together.'),
   (Y, 'Scarring of the tubes increases the risk of ectopic pregnancy.', 'The damaged cilia do not move the fertilized ovum to the uterus.'),
   (Y, 'Infertility can follow an infection that caused no symptoms.', 'Subclinical PID damages the tubes as well.'),
   (N, 'PID is most common after menopause.', 'It is most common in sexually active clients <b>under 25 years</b>.'),
   (N, 'The infection usually reaches the tubes through the blood.', 'The infection <b>ascends</b> along the mucosa.')],
  'The inflammation damages the ciliated cells and heals with <b>scars and adhesions</b>. The risk of infertility rises with every episode. Other complications are tubo-ovarian abscess, peritonitis, perihepatitis (Fitz-Hugh-Curtis syndrome) and chronic pelvic pain.',
  PIDF('Number 3 explains infertility and ectopic pregnancy. Number 5 explains chronic pain.')
  + P3('pidprev', 'Prevention of PID', 'Condoms; fewer sexual partners; no vaginal douching', 'Yearly testing for chlamydia and gonorrhea in sexually active clients under 30 years', 'Testing of partners; early assessment of pain in a later pregnancy because of the risk of ectopic pregnancy'),
  'Two options give the opposite of a known fact: the age group and the direction of spread. Ascending = upward from the cervix.', R['pid'])

# ------------------------------------------------------------------ endometriosis
outcome('Endometriosis')
q('Manifestations of endometriosis', 'manifestations',
  ('The nurse is assessing a 29-year-old client with endometriosis.', 'Which of the following findings are expected?'),
  [(Y, 'Dysmenorrhea that has become worse over several years', 'The implants cause more inflammation and adhesions over time.'),
   (Y, 'Deep pain during intercourse', 'Implants on the uterosacral ligaments and in the cul-de-sac are stretched.'),
   (Y, 'Painful bowel movements during menses', 'Dyschezia suggests implants on or near the rectum.'),
   (Y, 'Difficulty becoming pregnant', 'Adhesions, inflammation and ovarian cysts reduce fertility.'),
   (N, 'Absence of menses', 'The tissue depends on estrogen. Clients with endometriosis usually <b>menstruate</b>.'),
   (N, 'Hot flashes', 'They are a sign of <b>low</b> estrogen, as in menopause.'),
   (N, 'Purulent cervical discharge', 'This suggests infection, such as <b>cervicitis</b> or PID.')],
  'In <b>endometriosis</b>, endometrial glands and stroma grow outside the uterus. They respond to the hormones of the cycle and bleed, but the blood cannot leave. The severity of the pain does not match the extent of the disease.',
  ENDO('The blood in the implants irritates the peritoneum every month.')
  + M('threed', 'Endometriosis: the D’s', [('D', 'Dysmenorrhea', 'Painful menses'), ('D', 'Dyspareunia', 'Painful intercourse'), ('D', 'Dyschezia', 'Painful bowel movements'), ('D', 'Dysuria', 'Painful voiding, if the bladder is affected')], 'Many textbooks give the classic triad as dysmenorrhea, dyspareunia and INFERTILITY.', 'purple'),
  'Endometriosis needs estrogen and cycles. Options that describe low estrogen (amenorrhea, hot flashes) do not fit.', R['endo'])
q('Etiology and pathogenesis of endometriosis', 'pathogenesis',
  ('The student nurse is studying the etiology and pathogenesis of endometriosis.', 'Which of the following statements are correct?'),
  [(Y, 'Retrograde menstruation is the most widely accepted theory.', 'Endometrial cells flow back through the tubes and implant in the pelvis.'),
   (Y, 'The ectopic tissue responds to ovarian hormones.', 'It has receptors for estrogen and progesterone.'),
   (Y, 'A mother or sister with endometriosis increases the risk.', 'Heredity is a factor.'),
   (Y, 'The ovaries are a frequent site.', 'A cyst that is filled with old blood is called an endometrioma (chocolate cyst).'),
   (N, 'Several pregnancies increase the risk.', 'Multiple births are <b>protective</b>. Nulliparity increases the risk.'),
   (N, 'It usually becomes more active after menopause.', 'It usually <b>regresses</b>, because estrogen falls.'),
   (N, 'The implants are malignant.', 'Endometriosis is a <b>benign</b>, chronic, inflammatory disorder.')],
  'Many females have retrograde menstruation, but only some develop endometriosis. Genetic, immune and hormonal factors probably allow the cells to implant. Repeated bleeding leads to <b>inflammation, fibrosis and adhesions</b>.',
  ENDO('Compare the three places where the tissue is found.')
  + T('endorisk', 'More cycles, more risk', ['Increases the risk', 'Decreases the risk'], [['Early menarche, late menopause', 'Late menarche'], ['Nulliparity, delayed childbearing', 'Several births'], ['Cycles shorter than 27 days', 'Regular exercise'], ['First-degree relative with endometriosis', 'Prolonged lactation']], 'There is no screening test. Early recognition of severe dysmenorrhea in adolescents shortens the delay in diagnosis.'),
  'Use one rule for risk: more menstrual cycles and more estrogen = more endometriosis.', R['endo'])

# ------------------------------------------------------------------ gynecologic cancers
outcome('Cervical, endometrial and ovarian cancer')
q('Risk factors and pathogenesis of cervical cancer', 'etiology',
  ('The student nurse is studying the etiology and pathogenesis of cervical cancer.', 'Which of the following statements are correct?'),
  [(Y, 'Persistent infection with high-risk HPV is the main cause.', 'Types 16 and 18 cause about 70% of cases.'),
   (Y, 'Smoking increases the risk.', 'Smoking weakens the local immune response and makes persistence more likely.'),
   (Y, 'Immunodeficiency increases the risk.', 'Clients with HIV infection or an organ transplant clear HPV less easily.'),
   (Y, 'Most cancers begin in the transformation zone.', 'Columnar epithelium changes to squamous epithelium there.'),
   (Y, 'Precancerous changes usually take years to become invasive.', 'This gives time for screening.'),
   (N, 'Most clients with an HPV infection develop cervical cancer.', 'The immune system clears <b>most</b> infections within 1 to 2 years.'),
   (N, 'HPV types 6 and 11 are the most frequent causes.', 'These low-risk types cause anogenital <b>warts</b>.')],
  'The viral proteins <b>E6 and E7</b> inactivate the tumour suppressors p53 and RB. The cells divide without control: cervical intraepithelial neoplasia (CIN), then invasive carcinoma. About 80% are squamous cell carcinomas.',
  CIN('Invasion begins when the cells break through the basement membrane.')
  + HPV('Persistence is the key step.')
  + P3('cervprev', 'Prevention of cervical cancer', 'HPV immunization, best before the first sexual contact; condoms; no smoking', 'HPV test (every 5 years, age 25 to 69 in Ontario) or Pap test, according to the provincial program', 'Follow-up after CIN or cancer', 'In Ontario, the HPV test replaced the Pap test in March 2025. Most other provinces have changed or are changing.'),
  'Beware of “most clients with HPV”. The infection is very common, but the cancer is uncommon.', R['cerv'])
q('Manifestations of cervical cancer', 'manifestations',
  ('The nurse is caring for a 44-year-old client with invasive cervical cancer.', 'Which of the following findings are consistent with this cancer?'),
  [(Y, 'Vaginal bleeding after intercourse', 'Postcoital bleeding is typically the first sign. The tumour is fragile.'),
   (Y, 'Foul-smelling vaginal discharge', 'The tissue of a larger tumour becomes necrotic and infected.'),
   (Y, 'Flank pain with an elevated creatinine level', 'The tumour can obstruct the ureters, which pass close to the cervix.'),
   (Y, 'Edema of one leg', 'The tumour can obstruct pelvic veins or lymph vessels.'),
   (N, 'A painless genital ulcer that heals in 6 weeks', 'This is a chancre of primary <b>syphilis</b>.'),
   (N, 'Frequent hot flashes with an elevated FSH level', 'This is typical of <b>menopause</b>.')],
  'Precancer and early cancer are usually <b>asymptomatic</b>. Bleeding appears when the tumour ulcerates. Late signs come from local spread to the ureters, bladder, rectum, pelvic nerves and lymph nodes.',
  T('cervstage', 'From silent to late', ['Phase', 'Findings', 'Why?'], [['CIN and early cancer', 'None', 'The epithelium is intact'], ['Invasive', 'Postcoital or irregular bleeding, watery or bloody discharge', 'The surface ulcerates'], ['Advanced', 'Back and pelvic pain, hydronephrosis, leg edema, blood in the urine or stool', 'The tumour grows into the neighbouring organs']])
  + GYN('Number 2: contact with the tumour causes bleeding.'),
  'Draw the pelvis in your mind. The ureters, vessels, bladder and rectum lie next to the cervix, so each can be affected.', R['cerv'])
q('Risk factors for endometrial cancer', 'etiology',
  ('The nurse is reviewing the histories of clients in a gynecology clinic.', 'Which of the following findings increase the risk of endometrial cancer?'),
  [(Y, 'Body mass index of 38 kg/m²', 'Adipose tissue converts androgens to estrogen.'),
   (Y, 'Polycystic ovary syndrome (PCOS)', 'Without ovulation, no progesterone is produced. The condition is now also called polyendocrine metabolic ovarian syndrome.'),
   (Y, 'No pregnancies', 'Each pregnancy interrupts the exposure to unopposed estrogen.'),
   (Y, 'Menopause at the age of 57 years', 'Late menopause means more years of exposure to estrogen.'),
   (Y, 'Lynch syndrome', 'This inherited defect of DNA repair causes colorectal and endometrial cancer.'),
   (N, 'Infection with HPV type 16', 'This causes <b>cervical</b> cancer.'),
   (N, 'Menarche at the age of 16 years', 'Late menarche <b>reduces</b> the exposure to estrogen.')],
  'Endometrial cancer is the most common gynecologic cancer in Canada. Most cases are estrogen-dependent <b>adenocarcinomas</b>. Estrogen stimulates growth, and without <b>progesterone</b> nothing opposes it.',
  ESTR('Two different causes lead to the same hormone imbalance.')
  + P3('endoprev', 'Prevention of endometrial cancer', 'Healthy weight and regular physical activity', 'No screening for clients at average risk; prompt assessment of any bleeding after menopause; genetic counselling for families with Lynch syndrome', 'Follow-up for recurrence; weight management and control of diabetes'),
  'Ask of each option: does it mean MORE estrogen or LESS progesterone? If yes, it is a risk factor.', R['endoca'])
q('Recognizing endometrial cancer', 'manifestations',
  ('The student nurse is studying the clinical features of endometrial cancer.', 'Which of the following statements are correct?'),
  [(Y, 'Bleeding after menopause is the most common first sign.', 'The tumour lies on the inner surface of the uterus and bleeds early.'),
   (Y, 'Before menopause, it may cause bleeding between menses.', 'Heavy or prolonged menses are also possible.'),
   (Y, 'Most cases are found at an early stage.', 'The early bleeding brings the client to the health care provider.'),
   (N, 'A small amount of bleeding 5 years after menopause is a normal finding.', '<b>Any</b> bleeding after menopause is abnormal and needs assessment.'),
   (N, 'It is most common before the age of 40 years.', 'The median age at diagnosis is about <b>60 years</b>.'),
   (N, 'The Pap test is a reliable screening test for it.', 'The Pap test samples the <b>cervix</b>. There is no routine screening test for endometrial cancer.')],
  'Postmenopausal bleeding is often caused by benign atrophy of the endometrium. However, it is regarded as <b>endometrial cancer until proven otherwise</b>. Pelvic pain and weight loss are late signs.',
  GYN('Compare the first sign of each cancer. Number 1 bleeds early.')
  + T('gyncompare', 'Three gynecologic cancers', ['', 'Cervical', 'Endometrial', 'Ovarian'], [['Main cause', 'Persistent high-risk HPV', 'Unopposed estrogen', 'Many ovulations, BRCA mutations'], ['Typical age', '35 to 55 years', '55 to 65 years', '55 to 65 years'], ['First sign', 'Postcoital bleeding', 'Postmenopausal bleeding', 'Bloating, early satiety'], ['Found', 'By screening', 'Early', 'Late'], ['Screening test', 'Yes: HPV or Pap test', 'No', 'No']]),
  'Endometrial = postmenopausal bleeding. Cervical = postcoital bleeding. Both bleed, but the setting is different.', R['endoca'])
q('Manifestations of ovarian cancer', 'manifestations',
  ('The nurse is assessing a 62-year-old client with ovarian cancer. The CA 125 level is 640 kIU/L (reference range: < 35 kIU/L).', 'Which of the following findings are expected?'),
  [(Y, 'Persistent abdominal bloating', 'Ascites and tumour deposits fill the peritoneal cavity.'),
   (Y, 'A feeling of fullness after a small meal', 'Ascites or tumour compresses the stomach and bowel.'),
   (Y, 'Increased abdominal girth with weight loss', 'The fluid accumulates while the client loses muscle and fat.'),
   (Y, 'Urinary frequency', 'The pelvic mass presses on the bladder.'),
   (N, 'Vaginal bleeding after intercourse', 'This is typical of <b>cervical</b> cancer.'),
   (N, 'Dimpling of the skin of the breast', 'This is a sign of <b>breast</b> cancer.'),
   (N, 'Severe pain as the first sign in most clients', 'The early disease is silent or causes only <b>vague</b> abdominal symptoms.')],
  'The ovary lies free in the pelvis, so a tumour can grow without symptoms. The cells spread over the <b>peritoneum</b> and block lymph drainage, which causes <b>ascites</b>. CA 125 supports the diagnosis, but it also rises with endometriosis, PID and menstruation.',
  M('beat', 'Ovarian cancer: BEAT', [('B', 'Bloating', 'That does not go away'), ('E', 'Eating less', 'Early satiety'), ('A', 'Abdominal or pelvic pain', 'On most days'), ('T', 'Toilet changes', 'Urinary frequency, constipation')], 'New, persistent and after the age of 50: the client needs assessment.', 'purple')
  + GYN('Number 3: small tumour deposits are found throughout the pelvis.'),
  'The symptoms sound like a digestive disorder. That is why the diagnosis is late. New and PERSISTENT bloating in an older client is the warning sign.', R['ovar'])
q('Risk factors for ovarian cancer', 'etiology',
  ('The student nurse is studying the risk factors for epithelial ovarian cancer.', 'Which of the following increase the risk?'),
  [(Y, 'A BRCA1 gene mutation', 'The lifetime risk is about 40%, compared with just over 1% in the general population.'),
   (Y, 'A mother or sister with ovarian cancer', 'A first-degree relative increases the risk.'),
   (Y, 'No pregnancies', 'Ovulation has not been interrupted by pregnancy.'),
   (Y, 'Early menarche and late menopause', 'There are more ovulations during life.'),
   (N, 'Several pregnancies', 'Each pregnancy <b>lowers</b> the risk.'),
   (N, 'Breastfeeding for more than 12 months', 'Breastfeeding suppresses ovulation and <b>lowers</b> the risk.'),
   (N, 'A previous ligation of the uterine tubes', 'Tubal ligation is associated with a <b>lower</b> risk.')],
  'Each ovulation injures the surface of the ovary, which must be repaired. Many high-grade serous cancers begin in the <b>fimbriae of the uterine tube</b>. It is the gynecologic cancer with the highest mortality in Canada, because about two thirds of cases are found at an advanced stage.',
  T('ovarrisk', 'Count the ovulations', ['More ovulations: higher risk', 'Fewer ovulations: lower risk'], [['Early menarche', 'Pregnancy'], ['Late menopause', 'Breastfeeding'], ['Nulliparity', 'Combined oral contraceptives']], 'BRCA mutations, Lynch syndrome and endometriosis also increase the risk.')
  + P3('ovarprev', 'Prevention of ovarian cancer', 'Genetic counselling and risk-reducing surgery for carriers of a BRCA mutation', 'No screening test reduces mortality in clients at average risk', 'Early recognition of bowel obstruction and ascites; palliative care'),
  'Pregnancy, breastfeeding and late menarche protect against ovarian cancer and breast cancer. Learn them once for both.', R['ovar'])

# ------------------------------------------------------------------ breast
outcome('Fibrocystic breast disease and breast cancer')
q('Fibrocystic breast changes', 'manifestations',
  ('The nurse is assessing a 38-year-old client with fibrocystic breast changes.', 'Which of the following findings are expected?'),
  [(Y, 'Tenderness that increases before the menses', 'Estrogen and progesterone cause fluid retention in the breast tissue.'),
   (Y, 'Findings in both breasts', 'The hormonal stimulation affects both breasts.'),
   (Y, 'Smooth, mobile lumps', 'Cysts are round and move when they are palpated.'),
   (Y, 'Nodular tissue in the upper outer quadrants', 'Most of the glandular tissue is in this area.'),
   (N, 'A single, hard, fixed mass', 'This suggests <b>breast cancer</b>.'),
   (N, 'Skin that looks like the peel of an orange', 'Peau d’orange suggests <b>inflammatory breast cancer</b>.'),
   (N, 'Bloody discharge from one nipple', 'This needs assessment for a papilloma or <b>cancer</b>.')],
  '<b>Fibrocystic changes</b> are a benign response of the breast to repeated hormonal stimulation: cysts, fibrosis and adenosis. They are most common between 30 and 50 years and usually subside after menopause. Nonproliferative changes do not increase the risk of cancer. Proliferative changes with <b>atypia</b> do.',
  T('lumps', 'Comparing breast masses', ['', 'Fibrocystic changes', 'Fibroadenoma', 'Breast cancer'], [['Number', 'Several, often in both breasts', 'Usually one', 'One'], ['Feel', 'Nodular, tender cysts', 'Firm, rubbery, smooth', 'Hard, irregular'], ['Mobility', 'Mobile', 'Very mobile', 'Often fixed'], ['Pain', 'Before the menses', 'None', 'Usually none'], ['Cycle', 'Changes', 'Little change', 'No change'], ['Typical age', '30 to 50 years', '15 to 35 years', 'Over 50 years']], 'Palpation cannot exclude cancer. Every new, persistent mass needs assessment.'),
  'The word “fibrocystic” describes cysts that change with the cycle. A mass that does NOT change is a warning sign.', R['mass'])
q('Risk factors for breast cancer', 'etiology',
  ('The nurse is teaching a community group about the risk factors for breast cancer.', 'Which of the following factors increase the risk?'),
  [(Y, 'Increasing age', 'More than 80% of cases in Canada occur after the age of 50 years.'),
   (Y, 'Menarche before the age of 12 years', 'The breast tissue is exposed to estrogen for more years.'),
   (Y, 'First full-term pregnancy after the age of 30 years', 'An early pregnancy matures the breast cells and protects them.'),
   (Y, 'Regular alcohol intake', 'The risk rises with every daily drink, partly through higher estrogen levels.'),
   (Y, 'High breast density on a mammogram', 'Dense tissue contains more glandular cells, and it can hide a tumour.'),
   (N, 'Breastfeeding', 'It <b>lowers</b> the risk.'),
   (N, 'Menopause at the age of 42 years', 'Early menopause <b>lowers</b> the exposure to estrogen.')],
  'Breast cancer is the most common cancer in Canadian females: about 1 in 8 will develop it. The main themes are <b>estrogen exposure</b>, <b>genes</b> (BRCA1, BRCA2) and <b>lifestyle</b>. Most clients have no family history. About 1% of cases occur in males.',
  T('breastrisk', 'Can the risk factor be changed?', ['Cannot be changed', 'Can be changed'], [['Female sex, increasing age', 'Alcohol'], ['BRCA1 or BRCA2 mutation, first-degree relative', 'Obesity after menopause'], ['Early menarche, late menopause', 'Physical inactivity'], ['Dense breast tissue, previous chest radiation', 'Long-term combined hormone therapy after menopause']])
  + P3('breastprev', 'Prevention of breast cancer', 'Less alcohol, regular exercise, healthy weight after menopause, breastfeeding', 'Mammography every 2 to 3 years from 50 to 74 years. Several provinces, including Ontario, now offer it from the age of 40', 'Surveillance after cancer; assessment for lymphedema and depression', 'Carriers of a BRCA mutation begin earlier, with magnetic resonance imaging (MRI) as well.'),
  'Early menarche, late menopause, late or no pregnancy: all mean more estrogen cycles. The opposite of each protects.', R['breast'])
q('Manifestations of breast cancer', 'manifestations',
  ('The nurse is performing a breast assessment.', 'Which of the following findings suggest breast cancer?'),
  [(Y, 'A hard, irregular mass that does not move', 'The tumour grows into the surrounding tissue and becomes fixed.'),
   (Y, 'Dimpling of the skin', 'The tumour shortens a suspensory (Cooper) ligament.'),
   (Y, 'A nipple that has recently turned inward', 'The tumour pulls on the ducts. A lifelong inverted nipple is usually normal.'),
   (Y, 'A scaly, crusted rash of one nipple', 'This suggests Paget disease of the nipple, with an underlying carcinoma.'),
   (Y, 'A firm, fixed lymph node in the axilla', 'The axillary nodes are usually the first site of spread.'),
   (N, 'Tenderness of both breasts before the menses', 'This is typical of <b>fibrocystic changes</b>.'),
   (N, 'A smooth, rubbery, very mobile lump in an 18-year-old client', 'This is typical of a <b>fibroadenoma</b>.')],
  'The classic finding is a <b>painless, hard, irregular</b> mass, most often in the upper outer quadrant. Many cancers are found on a mammogram before they can be palpated. A new change in <b>one</b> breast is always important.',
  SKIN('The mass itself may be too deep to palpate, but the skin shows that it is there.')
  + M('breast', 'Warning signs: BREAST', [('B', 'Breast mass', 'Hard, irregular, painless'), ('R', 'Retraction', 'Skin or nipple'), ('E', 'Edema', 'Peau d’orange'), ('A', 'Axillary mass', 'Lymph nodes'), ('S', 'Scaly nipple', 'Paget disease'), ('T', 'Tumour discharge', 'Bloody, spontaneous, one duct')], None, 'red'),
  'Sort by side and by feel. ONE side, hard and fixed suggests cancer. BOTH sides, tender and mobile suggests a benign disorder.', R['breast'])
q('Pathogenesis and spread of breast cancer', 'pathogenesis',
  ('The student nurse is studying the pathogenesis of breast cancer.', 'Which of the following statements are correct?'),
  [(Y, 'Most breast cancers begin in the ducts.', 'About three quarters of invasive cancers are of ductal origin.'),
   (Y, 'Ductal carcinoma in situ has not broken through the basement membrane.', 'It therefore cannot metastasize, but it can become invasive.'),
   (Y, 'The axillary lymph nodes are usually the first site of spread.', 'They receive most of the lymph from the breast.'),
   (Y, 'Bone, lung, liver and brain are common sites of distant metastasis.', 'Bone pain, dyspnea, jaundice or headache may be the first sign.'),
   (Y, 'Many tumours have receptors for estrogen.', 'Estrogen stimulates the growth of these tumours.'),
   (N, 'Most clients have an inherited BRCA mutation.', 'Only <b>5% to 10%</b> have one. Most cancers are sporadic.'),
   (N, 'Peau d’orange results from an infection of the skin.', 'It results from <b>blocked lymph vessels</b> in the skin.')],
  'Mutations accumulate in the cells of the duct or the lobule. The cells first fill the duct (<b>in situ</b>) and then invade. The number of affected lymph nodes is one of the most important prognostic factors. Tumours without estrogen, progesterone and HER2 receptors are called <b>triple negative</b> and are more aggressive.',
  DUCT('Follow the dark ring. In invasive cancer, it is broken.')
  + M('mets', 'Distant metastases: “BLLB”', [('B', 'Bone', 'Pain, fracture, hypercalcemia'), ('L', 'Lung', 'Dyspnea, pleural effusion'), ('L', 'Liver', 'Jaundice, right upper quadrant pain'), ('B', 'Brain', 'Headache, seizures')], 'Two B’s outside, two L’s inside.', 'red'),
  '“In situ” means “in its place”: no invasion, so no metastasis. The same rule applies to the cervix (CIN 3).', R['breast'])

write('NURS 1021', 9, 'Reproductive Disorders', when='2027-01-03T00:00:00.000Z')
