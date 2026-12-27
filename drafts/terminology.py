"""Lay wording -> medical and nursing terms (user decision, 27 Dec 2026: the readers are BScN nursing students).
Used by build_terminology_fixes.py (question bank) and the EHR generators' fix script. Rules run in order on the text outside HTML
tags and outside client quotations; the first letter keeps its case. Teaching addressed to the client ("Report ...", "you") stays plain."""
import re

RULES = [l.split('=>') for l in r'''
Swollen optic discs are=>Papilledema (optic disc edema) is
swelling of the optic discs=>edema of the optic discs
swollen lymph nodes behind the ears=>postauricular lymphadenopathy (enlarged nodes behind the ears)
swollen nodes behind the ears=>postauricular lymphadenopathy
shortness of breath or breathlessness=>dyspnea
Shortness of breath lying flat \(orthopnea\)=>Orthopnea (dyspnea when lying flat)
shortness of breath when bending forward=>dyspnea when bending forward
shortness of breath is worse when bending forward=>dyspnea is worse when bending forward
(?:shortness of breath|short of breath)(?: when)? lying flat=>orthopnea
waking with shortness of breath in the middle of the night=>paroxysmal nocturnal dyspnea
Awakening at night with shortness of breath=>Paroxysmal nocturnal dyspnea
waking at night short of breath=>paroxysmal nocturnal dyspnea
reports shortness of breath, which is getting worse, when=>reports worsening dyspnea when
shortness of breath on exertion that is getting worse=>worsening exertional dyspnea
shortness of breath=>dyspnea
short of breath=>dyspneic
breathlessness=>dyspnea
breathless=>dyspneic
is breathing rapidly=>is tachypneic
breathes very fast=>is tachypneic
[Dd]eep, fast breathing=>deep, rapid (Kussmaul) respirations
fast breathing=>tachypnea
fast pulse=>tachycardia
the pulse speeds up=>tachycardia develops
a faster heart rate=>tachycardia
(?:a )?slow heart rate(?! and)=>bradycardia
(?:is|has been) getting worse=>is worsening
are getting worse=>are worsening
had been getting worse=>had been worsening
getting worse=>worsening
get worse=>worsen
sensation is normal \(numbness and tingling would=>sensation is normal (paresthesia would
(?<!\()numbness,? and tingling=>paresthesia (numbness and tingling)
(?<!\()tingling and numbness=>paresthesia (numbness and tingling)
numbness/tingling=>paresthesia
(?<!\()numbness or tingling=>paresthesia (numbness or tingling)
red cell(s?)\b(?! distribution)=>red blood cell\1
white cell(s?)\b=>white blood cell\1
dangerously low blood pressure=>profound hypotension
(?:a |an )?low blood pressure=>hypotension
(?:a |an )?high blood pressure=>hypertension
low BP\b=>hypotension
heart attack=>myocardial infarction
from the gut=>from the intestine
gut mucosal=>intestinal mucosal
the gut\b=>the intestine
kidney failure=>renal failure
liver failure=>hepatic failure
liver injury=>hepatic injury
liver damage=>hepatic injury
pus\b=>purulent exudate
daily burning behind the breastbone \(heartburn\)=>daily retrosternal burning (pyrosis, heartburn)
(?<!pyrosis \()(?<!pyrosis, )heartburn=>pyrosis (heartburn)
heartburn, pain when swallowing=>pyrosis (heartburn), odynophagia
pain when swallowing=>odynophagia (pain when swallowing)
painful swallowing=>odynophagia
an itchy red rash=>a pruritic erythematous rash
itchy red rash=>pruritic erythematous rash
itchy watery eyes=>pruritic, watery eyes
intense itching=>intense pruritus
itchy=>pruritic
itching=>pruritus
relieve itch\b=>relieve pruritus
itch\b=>pruritus
urticaria \(hives\)=>urticaria (hives)
(?<!\()hives=>urticaria
bruised brain tissue=>contused brain tissue
(?<!\()(?<!easy )bruising(?! easily)=>ecchymosis
several bruises=>several ecchymoses
bruises=>ecchymoses
a nosebleed this morning lasted=>an episode of epistaxis (nosebleed) this morning lasted
a prolonged nosebleed=>prolonged epistaxis
(?<!\()nosebleeds?=>epistaxis
bleeding gums=>gingival bleeding
the gums bleed when=>gingival bleeding occurs when
painful mouth sores=>painful oral ulcers
mouth sores=>oral ulcers
mouth ulcers=>oral ulcers
crusted sores=>crusted lesions
sores around the mouth=>lesions around the mouth
the sores are=>the lesions are
open weeping sores=>open, weeping lesions
sore muscles=>myalgia
(?:muscle|generalized muscle) aches=>myalgia
reports aching muscles=>reports myalgia
varicella \(chickenpox\)=>varicella (chickenpox)
chickenpox \(varicella\)=>varicella (chickenpox)
herpes zoster / shingles=>herpes zoster (shingles)
recombinant shingles vaccine=>recombinant zoster vaccine
shingles vaccine=>zoster vaccine
(?<!varicella \()chickenpox=>varicella
shingles cannot be caught directly as shingles=>herpes zoster cannot be transmitted as herpes zoster
(?<!zoster \()shingles=>herpes zoster
drooping eyelids and weakness=>ptosis (drooping eyelids) and weakness
drooping eyelids and double vision=>ptosis and diplopia
the eyelids droop only=>ptosis occurs only
both eyelids are drooping=>bilateral ptosis is present
both eyelids droop \(ptosis\)=>bilateral ptosis is present
the left eyelid droops more=>the left ptosis increases
reduces swelling of the eyelid=>reduces edema of the eyelid
double vision=>diplopia
sensitivity to light=>photophobia
light sensitivity=>photophobia
pain in bright light=>photophobia
photophobia: light sensitivity=>photophobia
big toe=>great toe
shaking chills=>rigors (shaking chills)
shaking rigors=>rigors
chills, shaking, and=>chills, rigors, and
began sweating profusely=>became profusely diaphoretic
sweats profusely around the forehead during=>has profuse diaphoresis of the forehead during
excessive sweating=>diaphoresis
flushed and sweating=>flushed and diaphoretic
hot and sweaty=>hot and diaphoretic
(?<!and )sweating(?! profusely)(?=[ ,.:;)])=>diaphoresis
there is no muscle twitching or wasting=>there are no fasciculations or muscle atrophy
twitching is visible in=>fasciculations are visible in
twitching of the forearm muscles=>fasciculations of the forearm muscles
muscle twitching \(fasciculations\) and wasting=>fasciculations (muscle twitching) and muscle atrophy
blood in the stools and black stools=>hematochezia (blood in the stools) and melena (black, tarry stools)
black or bloody stools=>melena or hematochezia
black or tarry stools=>melena
blood in the urine=>hematuria
has seen red streaks of blood in the sputum=>has had hemoptysis (blood-streaked sputum)
short stature and no menstrual periods=>short stature and primary amenorrhea
no breast development and no menstrual periods=>no breast development and no menarche
\(Tanner stage 1\) and no menstrual periods=>(Tanner stage 1) and primary amenorrhea
absent breast development and menstrual periods are=>absent breast development and amenorrhea are
for heavy periods=>for menorrhagia (heavy menstrual bleeding)
menstrual periods have become heavier=>menstrual flow has become heavier
menstrual periods (?:remain|are still) heavy=>menorrhagia persists
breast lump:=>breast mass:
breast lump=>breast mass
a new lump in the right breast=>a new mass in the right breast
separate lump=>separate mass
over the lump=>over the mass
crusts or scabs=>crusts
because of stomach upset=>because of dyspepsia (stomach upset)
skin peeling in sheets=>desquamation (peeling) in sheets
with skin peeling=>with desquamation
scaling and peeling=>scaling and desquamation
fine scaling and peeling=>fine scaling and desquamation
redness and peeling=>erythema and desquamation (peeling)
epidermal peeling=>epidermal desquamation
less peeling=>less desquamation
less erythema, peeling and=>less erythema, desquamation and
broken arm=>fractured arm
bone broken into=>bone fractured into
leaking capillaries let=>increased capillary permeability lets
leaky lung capillaries=>increased pulmonary capillary permeability
swelling comes from leaky vessels=>cerebral edema comes from increased vascular permeability
makes the blood-brain barrier leaky=>increases blood-brain barrier permeability
a leaky blood-brain barrier lets fluid into=>a disrupted blood-brain barrier allows fluid into
makes the brain swell=>causes cerebral edema
the swelling temporal lobe=>the edematous temporal lobe
two kinds of swelling=>two kinds of cerebral edema
with leaking and=>with incontinence and
uses up platelets=>consumes platelets
builds up=>accumulates
build up=>accumulate
trouble finding words=>word-finding difficulty
trouble concentrating=>difficulty concentrating
trouble with stairs=>difficulty climbing stairs
goosebumps=>piloerection (goosebumps)
nasal stuffiness=>nasal congestion
eye protrusion=>exophthalmos (eye protrusion)
hunger, thirst,=>polyphagia, polydipsia,
excessive hunger and thirst=>polyphagia and polydipsia
has been very thirsty and has passed large amounts of urine, including at night=>has had polydipsia (excessive thirst) and polyuria (large urine volumes), including nocturia
thirst and frequent urination=>polydipsia and polyuria
frequent urination, thirst and dehydration=>polyuria, polydipsia and dehydration
getting up twice a night to urinate=>nocturia twice a night
nighttime trips to the bathroom=>nocturia
reports not eating well=>reports poor nutritional intake
pounding headache=>throbbing headache
cracks at the corners of the mouth and a smooth, sore tongue=>angular cheilitis (cracks at the corners of the mouth) and glossitis (smooth, sore tongue)
clot-dissolving treatment=>thrombolytic therapy
to cough up greenish mucus and=>to expectorate greenish sputum and
to cough up purulent=>to expectorate purulent
thick, sticky, grey-white mucus=>thick, tenacious, grey-white sputum
thick, yellow mucus=>thick, yellow sputum
soot-tinged mucus=>soot-tinged secretions
a runny nose with=>rhinorrhea with
a runny nose=>rhinorrhea (runny nose)
(?<!\()runny nose=>rhinorrhea (runny nose)
yellowing of the eyes=>scleral icterus (yellowing of the eyes)
the skin of the face, chest and abdomen is yellow, and the sclerae are yellow=>the skin of the face, chest and abdomen is jaundiced, and the sclerae are icteric
the skin is yellowed, deeply=>the skin has a yellow discolouration and is deeply
bluish hands and feet=>cyanotic hands and feet
feet are slightly bluish=>feet are slightly cyanotic
excessive bruising, noticeable paleness=>excessive bruising, noticeable paleness (pallor)
radial pulse is faint=>radial pulse is weak
faint pulse=>weak pulse
light-headed(ness)?=>lightheaded\1
blurry=>blurred
seizure (pills|medicines)=>antiseizure medications
blood thinners?=>anticoagulant
appears (?:tired|exhausted)=>appears fatigued
being tired most days=>fatigue most days
feeling too tired to eat=>being too fatigued to eat
feeling tired=>feeling fatigued
the legs get tired=>the legs fatigue
the jaw becomes tired while=>the jaw fatigues while
(rest when|until) tired=>\1 fatigued
profound exhaustion=>profound fatigue
reports exhaustion=>reports profound fatigue
(?<!you )tiredness=>fatigue
the newborn is sleepy=>the newborn is lethargic
remains sleepy=>remains lethargic
sleepiness, poor feeding=>lethargy, poor feeding
poor feeding or sleepiness=>poor feeding or lethargy
is sleepy during the day=>is somnolent during the day
feeling sleepy after=>drowsiness after
sleepy=>drowsy
sleepiness=>somnolence
whether the baby can=>whether the infant can
picture of the baby=>picture of the fetus
until after the baby is born=>until after the birth
bring the baby=>bring the infant
baby visits=>infant visits
cousin of the baby=>cousin of the fetus
as the tissue swells=>as the tissue becomes edematous
as the tissue beneath swells=>as the underlying tissue becomes edematous
as its? swells=>as edema develops
bone cannot swell=>bone cannot expand
if the knee swells=>if knee swelling develops
when they lack oxygen=>when they are hypoxic
facial puffiness=>facial edema
periorbital puffiness=>periorbital edema
a small swelling is present=>a small area of edema is present
brain swelling=>cerebral edema
cerebral swelling=>cerebral edema
joint pain, swelling of the legs=>joint pain, edema of the legs
a red, hot,=>an erythematous, hot,
red, hot,=>erythematous, hot,
red, warm=>erythematous, warm
red and swollen=>erythematous and edematous
swollen, red, and hot=>edematous, erythematous, and hot
swollen, red=>edematous, erythematous
red, swollen=>erythematous, edematous
(?<!eye )redness=>erythema
reddened=>erythematous
red bumps and clustered, fluid-filled blisters=>erythematous papules and clustered, fluid-filled vesicles
clusters of blisters yesterday=>clusters of vesicles yesterday
Small blisters appeared 2 days ago, burst=>Small vesicles appeared 2 days ago, ruptured
there is no muscle twitching, and the=>there are no fasciculations, and the
tingling, pain, or muscle twitching=>tingling, pain, or fasciculations
there is no twitching \(fasciculations suggest=>there are no fasciculations (these suggest
twitching muscles \(fasciculations\)=>fasciculations
muscles weaken, waste and twitch=>muscles weaken, atrophy and fasciculate
ankle swelling=>ankle edema
enzymes are leaking from=>enzymes are being released from
damaged muscle leaks creatine kinase \(CK\) into=>damaged muscle releases creatine kinase (CK) into
hepatocytes are leaking enzymes=>hepatocytes are releasing enzymes
slightly yellow eyes are normal=>mild scleral icterus is usual
the tongue is smooth, red and sore=>glossitis is present (the tongue is erythematous, smooth and sore)
the client has a sore tongue=>the client has glossitis (sore tongue)
the tongue is no longer sore=>the glossitis has resolved
Small, pale \(microcytic, hypochromic\) red=>Microcytic, hypochromic (small, pale) red
on the end joints \(DIP\)=>at the distal interphalangeal (DIP) joints
knuckle joints \(MCP\) and middle finger joints \(PIP\)=>metacarpophalangeal (MCP) and proximal interphalangeal (PIP) joints
difficulty finding words=>word-finding difficulty
had slurred speech=>had dysarthria (slurred speech)
confusion, slurred speech=>confusion, dysarthria (slurred speech)
^slurred speech$=>dysarthria (slurred speech)
speech is slow and slurred=>speech is slow and dysarthric (slurred)
heel cords \(Achilles contractures\)=>Achilles tendons (contractures)
heel cords=>Achilles tendons
clammy=>diaphoretic
weeks of thirst=>weeks of polydipsia
forcing 60-minute feeds exhausts the infant=>forcing 60-minute feeds fatigues the infant
leaking of fluid=>leakage of fluid
plasma leaks out of the capillaries=>plasma shifts out of the capillaries into the interstitium
broken skin=>non-intact skin
arm swelling=>arm edema
would be red or purple and warm=>would be erythematous or violaceous and warm
taking it with food or calcium blocks its absorption=>taking it with food or calcium impairs its absorption
taking alendronate with coffee blocks its absorption=>taking alendronate with coffee impairs its absorption
Broken sleep=>Interrupted sleep
jerky movements=>choreiform movements
a small, scarred spleen=>a small, fibrotic spleen
a swollen and red joint=>a swollen, erythematous joint
feeling faint \(pre-syncope from=>feeling faint (presyncope from
cold sores/genital ulcers=>herpes labialis/genital ulcers
too much water inside them=>excess intracellular water
the urine is bloody=>there is gross hematuria
Fainting \(syncope\)=>Syncope (fainting)
avoid injuring gingival bleeding=>avoid injuring the gingivae
to reduce lymphedema swelling=>to reduce lymphedema
with edema around the eyes=>with periorbital edema
evidence of clots=>evidence of thrombi
venous clots=>venous thrombi
(additional|eventually) clot formation=>\1 thrombus formation
a clot accumulates over it=>a thrombus forms over it
the clot totally blocks=>the thrombus completely occludes
the clot blocking=>the thrombus occluding
one or more clots in a pulmonary blood vessel=>one or more emboli in the pulmonary circulation
(show|showed)( a| no) clot=>\1\2 thrombus
suspected blood clot=>suspected thrombus
risk of (?:blood )?clots, stroke=>risk of thrombosis, stroke
dissolves the clot once=>dissolves the thrombus once
dislodge a clot=>dislodge a thrombus
infection or a clot and=>infection or thrombosis and
pneumonia and blood clots=>pneumonia and venous thromboembolism
risk of blood clots=>risk of venous thromboembolism
shows the clot in=>shows the thrombus in
the clot most likely came=>the embolus most likely came
source of clots=>source of emboli
can form a clot=>can cause thrombus formation
arterial clot grows=>arterial hematoma expands
evacuation of the clot=>evacuation of the hematoma
the clot breaks down=>the hematoma liquefies
the clot clears on its own=>the thrombus dissolves spontaneously
makes blood clot more easily=>promotes thrombosis
against clots from=>against thromboembolism from
bleed into the fracture site and a clot forms=>bleed into the fracture site and a hematoma forms
the clot becomes the framework=>the hematoma becomes the framework
(invade|grow into) the clot=>\1 the hematoma
forms a clot between=>forms a hematoma between
tiny clots block=>microthrombi occlude
(?<!fibrin )clots in small vessels=>microthrombi in small vessels
clots forming in small=>microthrombi forming in small
breaks the clots down=>lyses the clots
block small vessels=>occlude small vessels
blocked small vessels=>occluded small vessels
weeks of heavy urination and a day of vomiting have emptied the circulation=>weeks of polyuria and a day of vomiting have depleted the circulating volume
letting the kidneys clear more of it=>increasing its renal clearance
the dead tissue and=>the necrotic tissue and
dead (tissue|bone|cells)=>necrotic \1
infected, dying tissue=>infected, necrotic tissue
so bone dies \(ischemic necrosis\)=>causing ischemic necrosis of bone
before it dies=>before infarction occurs
fibers die and are replaced=>fibers undergo necrosis and are replaced
(which|many) die in the marrow=>\1 undergo apoptosis in the marrow
can (also )?harm the kidneys=>can \1cause nephrotoxicity
damage the kidneys=>cause renal damage
renal calculi \(kidney stones\)=>renal calculi (kidney stones)
urate kidney stones=>urate renal calculi (kidney stones)
(?<!\()kidney stones=>renal calculi (kidney stones)
kidney tubules=>renal tubules
kidney tubule=>renal tubule
kidney function=>renal function
kidney monitoring=>renal monitoring
kidney inflammation=>glomerulonephritis (kidney inflammation)
damaged kidneys make too little=>impaired kidneys produce insufficient
too little vitamin B12 to make DNA=>insufficient vitamin B12 for DNA synthesis
too little iron to make hemoglobin=>insufficient iron for hemoglobin synthesis
too little iron is available to make hemoglobin=>insufficient iron is available for hemoglobin synthesis
too little (folate|vitamin B12) in the diet=>inadequate dietary intake of \1
releases too little FSH=>secretes insufficient FSH
streak ovaries make too little estrogen=>streak ovaries produce insufficient estrogen
too few beta-globin chains are made, so cells contain too little hemoglobin=>beta-globin synthesis is reduced, so cells contain insufficient hemoglobin
with too few beta chains=>with reduced beta-chain synthesis
missed or too little cholinesterase=>missed or insufficient cholinesterase
too few receptors=>insufficient receptors
(?<!too much or )too little=>insufficient
the marrow becomes empty and fatty, so it makes too few red blood cells, white blood cells and platelets=>the marrow becomes hypocellular and is replaced by adipose tissue, so production of red blood cells, white blood cells and platelets is inadequate (pancytopenia)
with an empty marrow=>with a hypocellular marrow
only then are red blood cells made small and pale=>only then do red blood cells become microcytic and hypochromic (small and pale)
makes small, pale red blood cells=>produces microcytic, hypochromic (small, pale) red blood cells
small, pale red blood cells=>microcytic, hypochromic red blood cells
normal-sized red=>normocytic red
large red blood cells with=>macrocytic red blood cells with
red blood cells are large because=>red blood cells are macrocytic because
red blood cells are small because=>red blood cells are microcytic because
cells are uniformly small=>cells are uniformly microcytic
that survive are small and pale=>that survive are microcytic and hypochromic
stomach acid=>gastric acid
stomach irritation=>gastric irritation
stomach-protecting=>gastroprotective
stomach disorders=>gastric disorders
stomach pH=>gastric pH
blood loss from the stomach=>gastric blood loss
the lining of the esophagus and stomach=>the esophageal and gastric mucosa
speeds up=>accelerates
speed up=>accelerate
eye doctor=>ophthalmologist
getting up at night to urinate also show=>nocturia also show
getting up at night to urinate=>nocturia
waking 4 to 5 times a night to urinate=>nocturia 4 to 5 times a night
frequent urination=>urinary frequency
urinates small=>voids small
(difficulty) urinating=>\1 voiding
(able|unable) to urinate=>\1 to void
foul-smelling=>malodorous
purulent, foul drainage=>purulent, malodorous drainage
the chest is sunken \(pectus excavatum\)=>pectus excavatum (sunken sternum) is present
masklike face and a soft, monotone voice=>hypomimia (masklike face) and hypophonia (soft, monotone voice)
gives a hypomimia=>causes hypomimia
platelets and clotting factors are used up faster than the body can replace them=>platelets and clotting factors are consumed faster than they can be replaced
clotting is switched on throughout the circulation instead of only at a wound=>coagulation is activated systemically instead of only at a site of injury
high CO₂ widens brain blood vessels=>hypercapnia dilates cerebral blood vessels
one-sided=>unilateral
with jumbled speech that cleared=>with impaired speech that resolved
(?<!fetal )(?<!known in )(?<!internal )medicine(s?)=>medication\1
'''.strip('\n').split('\n')]
# joints are described as swollen (a clinical finding; "swollen joint count"), cells swell (hydropic swelling)
KEEP_SWELL = re.compile(r'joint|knee|both hands|MCP|PIP|DIP|wrists?|cell|hydropic|oncosis|mitochond|organelle|endothelial|boggy|Increased swelling/bone|hypoosmolar|ribosome|osmo', re.I)
TEACH = re.compile(r'^(Report|Go to|Take|Stop taking|Seek|Drink|Expect)\b|\byou\b|\byour\b', re.I)
COMPILED = [(re.compile((r'(?<![\w-])' + a if a[0].isalpha() or a[0] in '[(' and not a.startswith('(?<') else a) + r'(?![a-z])', re.I), b) for a, b in RULES]


def cap(new, old):
    first = next((c for c in old if c.isalpha()), '')
    return new[0].upper() + new[1:] if first.isupper() and new[:1].isalpha() else new[0].lower() + new[1:] if first.islower() and new[:1].isupper() and not new[1:2].isupper() and not new.startswith('Achilles') else new


def plain(t):
    """One run of text: outside tags and quotations."""
    for rx, b in COMPILED:
        t = rx.sub(lambda m: cap(m.expand(b), m.group(0)), t)
    out = []
    for s in re.split(r'(?<=[.;!?])(\s+)', t):
        if not KEEP_SWELL.search(s):
            s = re.sub(r'\bswelling\b', 'edema', s); s = re.sub(r'\bSwelling\b', 'Edema', s)
            s = re.sub(r'\bswollen\b', 'edematous', s); s = re.sub(r'\bSwollen\b', 'Edematous', s)
        out.append(s)
    t = ''.join(out)
    t = re.sub(r'\b([Aa]) (?=(?:edematous|erythematous|infant)\b)', r'\1n ', t)
    return re.sub(r'\b([Aa])n (?=(?:pruritic|varicella)\b)', r'\1 ', t)


def convert(text):
    if 'Test Bank Project' in text: return text
    if TEACH.search(re.sub(r'“[^”]*”', '', text)) and '<' not in text and len(text) < 260:
        return text
    straight = len(re.findall(r'(?:^|>)[^<]*', text)) and sum(p.count('"') for p in re.findall(r'(?:^|>)([^<]*)', text))
    quoted, res, buf = False, [], ''
    def flush():
        nonlocal buf
        if buf: res.append(plain(buf)); buf = ''
    for tok in re.findall(r'<[^>]+>|[^<]+|<', text):
        if tok.startswith('<') and len(tok) > 1:
            flush(); res.append(tok)
            if re.match(r'</(p|li|td|div)|<br', tok): quoted = False
            continue
        for part in re.split(r'([“”]|"(?=.))' if straight and straight % 2 == 0 else r'([“”])', tok):
            if part == '“': flush(); res.append(part); quoted = True
            elif part == '”': flush(); res.append(part); quoted = False
            elif part == '"': flush(); res.append(part); quoted = not quoted
            elif quoted: res.append(part)
            else: buf += part
        flush()
    return ''.join(res)


# ---------- Simulated EHR scenarios (called by ehr_common.finish() and build_ehr_pneumonia.py) ----------
# Finding chips in the EHR's forms (ehr/js/charting.js, newborn.js, transfusion.js, careplan.js and the studio's copies).
CHIPS = {
    'Numbness or tingling': 'Paresthesia (numbness or tingling)', 'Short of breath': 'Dyspnea', 'Neck veins distended': 'Jugular venous distension',
    'Bleeding gums': 'Gingival bleeding', 'Sore, smooth tongue': 'Glossitis (smooth, sore tongue)', 'Black or bloody stool': 'Melena or hematochezia',
    'Blood in urine': 'Hematuria', 'Bruising': 'Ecchymosis', 'IV site without redness or swelling': 'IV site without erythema or edema', 'Tired': 'Fatigued',
    'Decreased urine output': 'Oliguria (decreased urine output)', 'Joint pain': 'Arthralgia (joint pain)',
    'No redness': 'No erythema', 'No swelling': 'No edema', 'Redness': 'Erythema', 'Swelling': 'Edema',
    'Sleepy, hard to wake for feeds': 'Drowsy, difficult to wake for feeds', 'Sleepy, rouses for care': 'Drowsy, rouses for care',
    'Lethargic, hard to rouse': 'Lethargic, difficult to rouse', 'Floppy, poor tone': 'Hypotonia (poor muscle tone)', 'Arching or stiff': 'Hypertonia or arching (opisthotonos)',
    'Hives or itching': 'Urticaria or pruritus', 'Shortness of breath': 'Dyspnea', 'Fever or chills': 'Fever or chills',
}
EHR_FIX = [l.split('=>') for l in r'''
\b([Aa]) (epistaxis|tachycardia)=>\2
(later|and|Managing) a epistaxis=>\1 epistaxis
the urticaria fade\b=>the urticaria fades
the urticaria have faded=>the urticaria has faded
the urticaria worsen=>the urticaria worsens
Edematous lymph nodes=>Lymphadenopathy (enlarged lymph nodes)
This client: (?:Tired|Worn out)([ ,])=>This client: Fatigue\1
Fatigue, dyspneic on the stairs=>Fatigue, dyspnea on the stairs
Fatigue after a few metres=>Fatigued after a few metres
Pale but less tired after=>Pale but less fatigued after
\btired and dyspneic=>fatigued and dyspneic
Mild tiredness=>Mild fatigue
At 1100: gingival bleeding and IV sites=>At 1100: gingival bleeding, oozing IV sites
irritates and dries gingival bleeding=>irritates and dries the bleeding gingivae
pounding heart=>palpitations
a palpitations=>palpitations
sweep germs out=>clear microorganisms
\(periods stopped\)=>(amenorrhea)
Microclots in DIC=>Microthrombi in DIC
can block small vessels=>can occlude small vessels
dark urine and yellow eyes=>dark urine and scleral icterus
hematuria or stool=>hematuria, melena or hematochezia
Microcytic, hypochromic red blood cells \(microcytic, hypochromic\)=>Microcytic, hypochromic red blood cells
failing kidneys make insufficient, so=>failing kidneys produce insufficient erythropoietin, so
kidneys make insufficient erythropoietin=>kidneys produce insufficient erythropoietin
tissue that gets insufficient oxygen makes=>tissue that receives insufficient oxygen produces
for somnolence, a weak suck=>for lethargy, a weak suck
Somnolence with a weak suck=>Lethargy with a weak suck
in a well baby=>in a healthy newborn
makes too few cells of every kind=>produces insufficient cells of every line
makes too few red blood cells=>produces insufficient red blood cells
the marrow is empty and fatty=>the marrow is hypocellular and replaced by adipose tissue
too few beta chains=>insufficient beta-globin chains
to accumulate tolerance=>to build up tolerance
faster (heart|respiratory) rate=>increased \1 rate
a fast heart rate=>tachycardia
a lack of (thiamine|vitamin B12)=>\1 deficiency
a lack of vitamin B12 or folate=>vitamin B12 or folate deficiency
numb feet=>numbness of the feet
gums that bleed when brushing=>gingival bleeding with brushing
distended neck veins=>jugular venous distension
full neck veins=>jugular venous distension
normal neck veins=>no jugular venous distension
neck veins flat=>no jugular venous distension
bleeding into the brain or the intestine=>intracranial or gastrointestinal bleeding
is starved of oxygen=>becomes ischemic
A new (hypotension)=>New \1
a (hypotension)\b=>\1
\ba bruise\b=>an ecchymosis
\b(\d cm|large|routine|new|New|Old) bruise\b=>\1 ecchymosis
\bA new ecchymosis after a routine=>A new ecchymosis after a routine
Gums no longer bleeding=>No further gingival bleeding
Gums no longer ooze=>Gingival oozing has stopped
[Gg]ums not bleeding=>No gingival bleeding
Gums ooze=>Gingivae ooze
No bleeding from the gums=>No gingival bleeding
The gums are bleeding=>Gingival bleeding is present
The gums are pink, without bleeding=>The gingivae are pink, without bleeding
bleeding from the gums, IV=>bleeding from the gingivae, IV
Bleeding from the gums, IV=>Bleeding from the gingivae, IV
Bleeding from the gums and nose, and heavy menstrual periods=>Gingival bleeding, epistaxis and menorrhagia (heavy menstrual bleeding)
gum and nose bleeds, heavy periods=>gingival bleeding, epistaxis, menorrhagia
\(nose, gums, heavy periods\)=>(epistaxis, gingival bleeding, menorrhagia)
IV sites and the gums=>IV sites and the gingivae
IV sites, gums, skin=>IV sites, gingivae, skin
puncture sites, gums and skin=>puncture sites, gingivae and skin
check gums, skin=>check gingivae, skin
no oral sores or gum bleeding=>no oral ulcers or gingival bleeding
The mouth has no sores=>There are no oral ulcers
([,;:] |and )heavy periods=>\1menorrhagia (heavy menstrual bleeding)
\bvery tired\b=>severely fatigued
\bVery tired\b=>Severely fatigued
\bmore tired\b=>more fatigued
\btired\b=>fatigued
\bTired\b=>Fatigued
[Ss]mooth, sore, red tongue=>Glossitis (smooth, sore, red tongue)
A Glossitis=>Glossitis
a Glossitis=>glossitis
[Ss]ore, smooth, red tongue=>Glossitis (sore, smooth, red tongue)
smooth, red, sore tongue=>glossitis (smooth, red, sore tongue)
[Aa] smooth, sore tongue \(glossitis\)=>Glossitis (a smooth, sore tongue)
[Ss]mooth, sore tongue(?!\))=>glossitis (smooth, sore tongue)
a glossitis=>glossitis
the sore tongue=>the glossitis
a sore tongue=>glossitis (sore tongue)
Sore tongue=>Glossitis
[,] sore tongue=>, glossitis
stings and dries the sore mouth=>irritates and dries the inflamed oral mucosa
large-cell anemia=>macrocytic anemia
black stools and Hb=>melena and Hb
[Oo]ne black,? tarry stool=>One episode of melena (black, tarry stool)
[Bb]lack,? tarry stool at=>Melena at
Rectal: black tarry stool=>Rectal: melena
[Bb]lack, tarry stools$=>Melena (black, tarry stools)
a near-faint and black stools=>presyncope (near-faint) and melena (black, tarry stools)
admitted with black stools=>admitted with melena (black, tarry stools)
black stools for 3 days=>melena for 3 days
black stools, takes=>melena, takes
after black stools=>after melena
black or maroon stool=>melena or maroon stool
[Nn]ear-faint=>Presyncope (near-faint)
vomiting blood=>hematemesis
(?<=with )numbness of the feet has=>numbness of the feet has
swollen nodes=>lymphadenopathy
no periods for a year=>amenorrhea for a year
[Pp]eriods stopped (?:a year|12 months) ago=>Amenorrhea for 12 months
periods stopped, transfused=>amenorrhea, transfused
missed periods=>amenorrhea
\(stool colour, periods, NSAID use\)=>(stool colour, menstrual blood loss, NSAID use)
makes blood thicker, not thinner=>causes hemoconcentration, not hemodilution
cracks at the corners of the mouth=>angular cheilitis (cracks at the corners of the mouth)
cracks at the mouth corners=>angular cheilitis
cracked mouth corners=>angular cheilitis
spoon-shaped nails=>koilonychia (spoon-shaped nails)
no jugular venous distension and heart size=>normal jugular venous pressure and heart size
numbness, poor balance=>paresthesia, impaired balance
helps platelets stick to the injured vessel=>mediates platelet adhesion to the injured vessel
breaks? down \(jaundice, gallstones\)=>hemolyze (jaundice, cholelithiasis)
if the baby will not wake=>if the newborn will not wake
light pad under the baby=>light pad under the newborn
in a later baby=>in a later newborn
a first baby=>a firstborn
a increased=>an increased
(?:a )?presyncope \([Pp]resyncope \(near-faint\)\)=>presyncope (near-faint)
\ba [Pp]resyncope=>presyncope
At 1015 Presyncope=>At 1015 presyncope
[Gg]lossitis \((?:smooth, red|a smooth|smooth), glossitis\)=>glossitis (smooth, sore tongue)
glossitis \(smooth, sore tongue\) hurts=>Glossitis (smooth, sore tongue) hurts
a new hypotension=>new hypotension
cool, diaphoretic, pale skin=>cool, pale, diaphoretic skin
\(koilonychia \(spoon-shaped nails\), angular cheilitis, glossitis \(sore tongue\), pica\)=>(koilonychia, angular cheilitis, glossitis, pica)
Spoon-shaped nails,=>Koilonychia (spoon-shaped nails),
damp with sweat at times=>damp with diaphoresis at times
is sweaty at times=>is diaphoretic at times
sweats at times=>is diaphoretic at times
tires quickly=>fatigues quickly
Yellow skin and sclerae=>Jaundice and scleral icterus
Yellow skin now down to=>Jaundice now extends to
Yellow skin (from|to)=>Jaundice \1
([Cc])ool,? (?:and )?clammy, pale skin=>\1ool, pale, diaphoretic skin
\bclammy\b=>diaphoretic
stomach lining=>gastric mucosa
stomach or duodenal lining=>gastric or duodenal mucosa
stomach ulcers and=>gastric ulcers and
stomach or bowel surgery=>gastric or bowel surgery
An irregular heartbeat=>Arrhythmias
slow blood flow \(bed rest\), vessel injury \(surgery\) and blood that clots too easily=>venous stasis (bed rest), endothelial injury (surgery) and hypercoagulability
small, pale cells=>microcytic, hypochromic (small, pale) cells
red blood cells are small and pale and break down early=>red blood cells are microcytic and hypochromic and hemolyze early
seeing things or=>hallucinations or
with a macrocytic anemia=>with macrocytic anemia
has a macrocytic anemia=>has macrocytic anemia
scratch marks=>excoriations (scratch marks)
sudden faintness=>sudden syncope
fainting are likely=>syncope are likely
nearly fainted=>had presyncope
speeds the heart=>increases the heart rate
watches for new clots=>watches for new thrombi
'''.strip('\n').split('\n')]
EHR_FIX = [(re.compile(a), b) for a, b in EHR_FIX]
NOTE = ' Terminology (27 Dec 2026): everyday words were replaced with medical and nursing terms (for example erythema, edema, dyspnea, ecchymosis, epistaxis, urticaria, red blood cells); no finding, order, value or answer was changed.'


def chip(t):
    return '|'.join(CHIPS.get(x, x) for x in t.split('|'))


def professional(scenario):
    """Whole scenario, except names used as keys, words quoted from people, and teaching content (plain language for the client)."""
    def fix(t, path):
        if path[0] in ('id', 'authorReview', 'shift') or path[-1] in ('id', 'by', 'author', 'type', 'status', 'section', 'tab', 'discipline', 'image'):
            return t
        if path[-1] == 'acceptRegex':
            return t.replace('nosebleed', 'nosebleed|epistaxis')
        if chip(t) != t:
            return chip(t)
        if path[0] == 'teaching' and path[-1] == 'content':
            return re.sub(r'\b(red|white) cell(s?)\b', r'\1 blood cell\2', re.sub(r'\b(red|white) blood cell', r'\1 cell', t))
        n = convert(t)
        parts = re.split(r'(“[^”]*”)', n)
        for i in range(0, len(parts), 2):
            for rx, b in EHR_FIX:
                parts[i] = rx.sub(b, parts[i])
            parts[i] = re.sub(r'(?<=[a-z,] )(Glossitis|Presyncope|Melena|Amenorrhea|No gingival|One episode)', lambda m: m.group(0)[0].lower() + m.group(0)[1:], parts[i])
            parts[i] = re.sub(r'(?<=; )(Glossitis|Presyncope|Melena|Amenorrhea|No gingival|One episode)', lambda m: m.group(0)[0].lower() + m.group(0)[1:], parts[i])
        n = ''.join(parts)
        return n[:1].upper() + n[1:] if t[:1].isupper() else n[:1].lower() + n[1:] if t[:1].islower() else n
    def walk(o, path=()):
        if isinstance(o, dict):
            return {k: walk(v, path + (k,)) for k, v in o.items()}
        if isinstance(o, list):
            return [walk(v, path) for v in o]
        return fix(o, path) if isinstance(o, str) else o
    out = walk(scenario)
    out['version'] = scenario['version'] + 1
    ar = out['authorReview']
    if isinstance(ar, dict):
        ar['note'] = ar['note'] + NOTE
    else:
        out['authorReview'] = ar + NOTE
    return out
