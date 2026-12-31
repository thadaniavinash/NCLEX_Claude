"""Specific clinical examples and current-practice corrections in the rationale tables (user request, 31 Dec 2026).
Edits the live tables in place (never rebuilds them). "--apply" also changes cases-data.js."""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import bank  # noqa: E402
ops = []   # (table title, what, ...)
def add(t, row, col, text): ops.append((t, 'add', row, col, text))      # text added at the end of a cell
def put(t, row, col, old, new): ops.append((t, 'put', row, col, old, new))  # a cell's wording corrected
def row(t, *cells): ops.append((t, 'row', cells))
def li(t, col, text): ops.append((t, 'li', col, text))
def swap(t, old, new): ops.append((t, 'swap', old, new))
def note(t, text): ops.append((t, 'note', text))
cap_ops = []
def cap(img, text): cap_ops.append((img, text))

# ---------------- NURS 1017 Unit 1
t = 'Endemic, outbreak, epidemic or pandemic?'
add(t, 'Endemic', 2, '; malaria in sub-Saharan Africa'); add(t, 'Outbreak', 2, '; measles in an under-immunized community')
add(t, 'Epidemic', 2, '; Ebola virus disease in West Africa, 2014 to 2016'); add(t, 'Pandemic', 2, '; influenza A (H1N1), 2009')
note('Predisposing or precipitating factor?', 'Other examples: atopy predisposes to asthma and pollen precipitates an attack; the HbSS genotype predisposes to a vaso-occlusive crisis and dehydration precipitates it.')
t = 'Terminology applied to this case'
add(t, 'Iatrogenic', 2, '. Another example: catheter-associated urinary tract infection')
add(t, 'Idiopathic', 2, '. Example: idiopathic pulmonary fibrosis'); add(t, 'Complication', 2, '. Another example: diabetic retinopathy')
swap('Levels of prevention: clinical examples', 'RF and anti-CCP testing of first-degree relatives', 'RF and anti-CCP testing of first-degree relatives (used mainly in research; not a routine screening program)')
note('Terms describing disease outcomes', 'Other examples: remission in leukemia or multiple sclerosis; cure of bacterial pneumonia with an antibiotic; hemiparesis as a sequela of stroke.')
# ---------------- Unit 2
t = 'Reversible or irreversible injury?'
li(t, 0, 'Examples: alcohol-related steatosis; brief myocardial ischemia (stable angina)'); li(t, 1, 'Examples: myocardial infarction (troponin leaks into the blood); acetaminophen-induced hepatic necrosis (ALT rises)')
t = 'Cellular response to a misfolded protein'
row(t, 'Clinical example', 'Heat-shock proteins increase with fever, ischemia and inflammation', 'Cystic fibrosis: the misfolded CFTR protein (F508del) is degraded before it reaches the cell membrane')
note(t, 'Misfolded protein that is not removed can accumulate and cause disease: beta-amyloid and tau in Alzheimer disease, alpha-synuclein in Parkinson disease.')
t = 'Types of gangrene'
li(t, 0, 'Example: toes in peripheral arterial disease (diabetes, smoking)'); li(t, 1, 'Example: infected diabetic foot ulcer or pressure injury'); li(t, 2, 'Example: contaminated crush injury; bowel or biliary surgery')
# ---------------- Unit 3
row('Comparison of three aneuploidies', 'Nursing surveillance', 'Echocardiogram, thyroid function, hearing and vision', 'BP in all four limbs, echocardiogram, growth hormone and estrogen therapy', 'Testosterone therapy, bone density, fertility referral')
t = 'TORCH infections'
add(t, 'T', 1, '. Chorioretinitis, hydrocephalus, intracranial calcifications'); add(t, 'O', 1, '. Congenital syphilis: rash, rhinitis, osteochondritis')
note('Transmission of cytomegalovirus (CMV)', 'For comparison: droplet precautions for influenza and pertussis; airborne precautions for measles, varicella and tuberculosis.')
t = 'In-frame and out-of-frame dystrophin deletions'
add(t, 'Becker', 2, '. Later onset; most clients still walk at age 15'); add(t, 'Duchenne', 2, '. Onset at age 2 to 3; wheelchair by about age 12')
t = 'Genotype or phenotype?'
li(t, 0, 'Another example: BRCA1 pathogenic variant'); li(t, 1, 'Another example: breast or ovarian cancer (not every carrier develops it)')
t = 'Teratogens and their effects'
row(t, 'ACE inhibitor (lisinopril)', 'Reduces fetal renal perfusion', 'Oligohydramnios, renal failure, skull hypoplasia'); row(t, 'Warfarin', 'Crosses the placenta; inhibits vitamin K-dependent proteins', 'Nasal hypoplasia, stippled epiphyses, fetal hemorrhage')
# ---------------- Unit 4
t = 'Tumour nomenclature'
swap(t, 'Benign glandular: adenoma', 'Benign glandular: adenoma (colonic polyp)'); swap(t, 'Malignant: carcinoma', 'Malignant: carcinoma (squamous cell carcinoma of the lung)')
swap(t, 'Malignant glandular: adenocarcinoma', 'Malignant glandular: adenocarcinoma (colon, breast, prostate)'); swap(t, 'Benign: osteoma, lipoma, leiomyoma', 'Benign: osteoma, lipoma, leiomyoma (uterine fibroid)')
note('Reducing lymphedema risk after axillary node dissection', 'Use the other arm whenever possible and follow agency policy. In clients without lymphedema, recent studies found little or no added risk from a blood pressure measurement or venipuncture, so emergency care is never delayed.')
t = 'CAUTION: warning signs of cancer'
for r, x in [('C', ': colorectal or bladder cancer'), ('A', ': skin or oral cancer'), ('U', ': hematuria, rectal bleeding, postmenopausal bleeding (endometrial cancer)'), ('T', ': breast or testicular cancer, lymphoma'),
             ('I', ': gastric or esophageal cancer'), ('O', ': melanoma'), ('N', ': lung or laryngeal cancer')]: add(t, r, 1, x)
t = 'Oncogenes and tumour suppressor genes'
li(t, 0, 'Other examples: HER2 in breast cancer, BCR-ABL1 in chronic myeloid leukemia'); li(t, 1, 'Other examples: BRCA1 and BRCA2 in breast and ovarian cancer, RB1 in retinoblastoma')
t = 'Serum tumour markers'
row(t, 'CA 19-9', 'Pancreatic cancer', 'Cholangitis, pancreatitis, biliary obstruction'); row(t, 'hCG', 'Germ cell tumour, gestational trophoblastic disease', 'Pregnancy')
add('TNM staging system', 'M: Metastasis', 2, ' (M1c2, multiple organ systems, in the 9th edition)')
t = 'Cancer cachexia and starvation'
li(t, 0, 'Examples: pancreatic, gastric and lung cancer; also advanced heart failure and COPD'); li(t, 1, 'Examples: anorexia nervosa, food insecurity, prolonged NPO status')
row('Comparing SIADH and diabetes insipidus', 'Causes', 'Small cell lung cancer, pneumonia, brain injury, SSRIs, carbamazepine, opioids', 'Central: pituitary surgery, head trauma. Nephrogenic: lithium, hypercalcemia')
t = 'Paraneoplastic endocrine syndromes'
add(t, 'SIADH', 0, ': small cell lung cancer'); add(t, 'Hypercalcemia', 0, ': squamous cell lung cancer, renal cancer'); add(t, 'Cushing syndrome', 0, ': small cell lung cancer, bronchial carcinoid')
t = 'CHILDREN: warning signs of childhood cancer'
for i, x in [(2, ': brain tumour'), (3, ': osteosarcoma, leukemia'), (4, ': neuroblastoma, Wilms tumour, lymphoma'), (5, ': retinoblastoma'), (6, ': leukemia, lymphoma'), (7, ': leukemia'), (8, ': leukemia')]: ops.append((t, 'addn', i, 1, x))
# ---------------- Unit 5
t = 'Integumentary changes of ageing'
put(t, 'Fewer Langerhans cells', 0, 'Fewer Langerhans cells', 'Fewer Langerhans cells, slower epidermal turnover'); put(t, 'Fewer Langerhans cells', 1, 'Delayed healing, higher cancer risk', 'Higher infection and skin cancer risk; delayed healing')
t = 'Bacterial, viral and fungal skin infections'
for r, p, d in [('Impetigo', ': Staphylococcus aureus, group A streptococcus', ': mupirocin, cephalexin'), ('Cellulitis', ': beta-hemolytic streptococci, Staphylococcus aureus', ': cephalexin, cefazolin'),
                ('Herpes zoster', ': varicella-zoster virus', ': valacyclovir'), ('Herpes labialis', ': herpes simplex virus type 1', ': valacyclovir'), ('Tinea', ': Trichophyton species', ': terbinafine, clotrimazole')]: add(t, r, 1, p); add(t, r, 3, d)
t = 'Hypersensitivity reactions: ACID'
add(t, 'C', 1, ', hemolytic disease of the newborn, myasthenia gravis'); add(t, 'I', 1, ', poststreptococcal glomerulonephritis'); add(t, 'A', 1, ', allergic asthma')
# ---------------- Unit 6
note('Methotrexate safety', 'Ask about other drugs: trimethoprim/sulfamethoxazole and NSAIDs can increase methotrexate toxicity.')
note('Factors delaying fracture healing', 'Other examples: diabetes, long-term corticosteroid therapy, infection, protein malnutrition.')
put('PICC complications: prevention, recognition, response', 'Upper limb DVT', 2, 'Do not flush forcefully; report the same day', 'Compare the circumference of both arms; report the same day. Anticipate ultrasound and an anticoagulant. Do not remove the line without an order')
add('Risk factors for osteoporosis: ACCESS', 'C', 1, ' (prednisone)')
note('Risk factors for osteoporosis: ACCESS', 'Other examples: hyperthyroidism, rheumatoid arthritis, celiac disease, antiseizure medication.')
t = 'Pharmacological management of gout'
swap(t, 'NSAID, colchicine or corticosteroid, as ordered', 'NSAID (naproxen), colchicine or corticosteroid (prednisone), as ordered')
swap(t, 'Do not start or stop allopurinol', 'Already taking allopurinol: continue it. If not, the provider decides when to start it'); li(t, 1, 'Low-dose colchicine or an NSAID, as ordered, for the first 3 to 6 months: prevents attacks while crystals dissolve')
row('Uveitis or conjunctivitis?', 'Causes', 'Ankylosing spondylitis, sarcoidosis, herpes simplex or zoster', 'Adenovirus, Staphylococcus aureus, seasonal allergy')
t = 'Fracture complications by time of onset'
add(t, 'Hours', 1, ' (tibia, forearm)'); add(t, '1 to 3 days', 1, ' (femur, pelvis)'); add(t, 'Days to weeks', 1, ' (hip, pelvis)'); ops.append((t, 'exact', 'Weeks', 1, ' (open fracture)')); put(t, 'Months', 1, 'avascular necrosis', 'avascular necrosis (femoral neck, scaphoid)')
# ---------------- Unit 7
t = 'Nursing care after a left hemisphere stroke'
add(t, 'Right homonymous hemianopia', 1, '; later, teach scanning to the right'); put(t, 'Dysphagia', 1, 'Upright, chin tuck, food', 'Upright, chin tuck if the speech-language pathologist recommends it, food')
row('Interpreting cerebrospinal fluid results', 'Common pathogens', 'Streptococcus pneumoniae, Neisseria meningitidis; Listeria monocytogenes in older adults', 'Enterovirus, herpes simplex virus type 2')
t = 'Types of cerebral edema'
add(t, 'Vasogenic', 2, ' (example: glioblastoma, brain abscess)'); add(t, 'Cytotoxic', 2, ' (example: after cardiac arrest)')
row('Comparing spinal, neurogenic and hypovolemic shock', 'Example', 'Flaccid paralysis and areflexia after an acute cord injury at any level', 'Injury at T6 or above', 'Ruptured spleen, GI hemorrhage, femur fracture')
t = 'Functional level after spinal cord injury'
add(t, 'C5 to C6', 2, '; can eat with adaptive devices'); add(t, 'C7 to C8', 2, '; can transfer and use a manual wheelchair'); add(t, 'T1 to T6', 2, '; independent in a wheelchair'); add(t, 'T7 to L', 2, '; some clients walk with braces')
t = 'Differentiating delirium, dementia and depression'
put(t, 'Reversible?', 2, 'No', 'Rarely. Exclude vitamin B12 deficiency, hypothyroidism and normal pressure hydrocephalus')
row(t, 'Examples of causes', 'Pneumonia, urinary retention, opioids, alcohol withdrawal', 'Alzheimer disease, vascular disease, Lewy body disease', 'Bereavement, chronic illness, stroke, Parkinson disease')
row(t, 'Assessment tool', 'Confusion Assessment Method (CAM)', 'Montreal Cognitive Assessment (MoCA)', 'Geriatric Depression Scale, PHQ-9')
t = 'Precipitating factors for DELIRIUM'
add(t, 'D', 1, ': opioids, benzodiazepines, diphenhydramine, oxybutynin')
add('Modifiable risk factors for stroke', 'Atrial fibrillation', 1, ' (apixaban, dabigatran or warfarin)')
note('Stroke risk after a TIA', 'A low score does not exclude risk: motor or speech symptoms in the last 48 hours require emergency assessment at any score.')
note('Classification of seizures', 'The 2025 ILAE classification uses “consciousness” (awareness and responsiveness): focal preserved consciousness seizure and focal impaired consciousness seizure.')
t = 'ALS: upper and lower motor neuron degeneration'
li(t, 0, 'Example: stiff gait, spastic dysarthria'); li(t, 1, 'Example: footdrop, difficulty fastening buttons, tongue fasciculations')
# ---------------- Unit 11
note('Sick day management: SICK', 'In type 2 diabetes, dehydration may require holding SADMANS drugs as instructed: Sulfonylureas, ACE inhibitors, Diuretics, Metformin, ARBs, NSAIDs, SGLT2 inhibitors.')
t = 'Comparing DKA and HHS'
row(t, 'Precipitating factors', 'Infection, insulin omission, new diagnosis, myocardial infarction, SGLT2 inhibitor (empagliflozin)', 'Pneumonia, urinary tract infection, stroke, corticosteroid, limited access to fluids'); row(t, 'Serum osmolality', 'Usually 320 mmol/kg or less', 'Above 320 mmol/kg')
t = 'Comparing thyroid storm and myxedema coma'
row(t, 'Precipitating factors', 'Infection, surgery, childbirth, stopping the antithyroid drug', 'Infection, cold exposure, opioids or sedatives, stopping levothyroxine'); row(t, 'Drugs anticipated', 'Propranolol, antithyroid drug, iodine, hydrocortisone', 'IV levothyroxine, hydrocortisone')
# ---------------- NURS 1021 Unit 1
t = 'Comparing anticoagulants'
put(t, 'Antidote', 3, 'Andexanet or prothrombin complex concentrate', 'Prothrombin complex concentrate (andexanet alfa is no longer marketed in Canada or the United States)')
add(t, 'Nursing focus', 2, '; antibiotics and many other drugs change the INR')
t = 'Blood products: contents and indications'
add(t, 'Red blood cells', 2, ': GI hemorrhage; hemoglobin below 70 g/L in a stable adult'); add(t, 'Platelets', 2, ', often below 50 × 10⁹/L'); add(t, 'Plasma', 2, ': liver disease, massive hemorrhage'); add(t, 'Cryoprecipitate', 2, ': DIC, postpartum hemorrhage')
note(t, 'Many Canadian hospitals give fibrinogen concentrate instead of cryoprecipitate.')
row('Differentiating microcytic anemias', 'Causes', 'Menorrhagia, GI bleeding, pregnancy', 'Inherited globin gene variant', 'Rheumatoid arthritis, chronic infection, CKD')
t = 'Teaching: oral iron therapy'
swap(t, 'Empty stomach, 30 minutes before food', 'Empty stomach: 30 to 60 minutes before, or 2 hours after, food'); li(t, 0, 'One dose a day or every other day, as ordered: extra doses raise hepcidin and are poorly absorbed')
put('Neutropenic precautions at home', '4', 1, 'raw foods', 'raw or undercooked meat, fish and eggs, unwashed fruit and vegetables')
add('Vitamin B12 or folate deficiency?', 'Usual cause', 1, ', gastrectomy, long-term metformin'); add('Vitamin B12 or folate deficiency?', 'Usual cause', 2, ', methotrexate')
add('Sickle cell crises compared', 'Vaso-occlusive', 1, '. Triggers: infection, dehydration, cold exposure')
swap('Neonatal jaundice by time of onset', 'Hemolytic (Rh, ABO)', 'Hemolytic (Rh, ABO, G6PD deficiency)'); put('Neonatal jaundice by time of onset', 'Hemolytic', 2, 'Antibody-mediated hemolysis', 'Antibody-mediated hemolysis or an erythrocyte enzyme deficiency')
row('Differential assessment of unilateral calf pain', 'Risk factors', 'Recent surgery, prolonged travel, malignancy, estrogen therapy', 'Sprinting, sudden change of direction', 'Tinea pedis, skin breakdown, lymphedema')
put('Anticoagulant teaching: BLEED', 'D', 1, 'no NSAIDs', 'no NSAIDs (ibuprofen, naproxen) or ASA unless prescribed')
# ---------------- Units 2 and 3
note('Mechanism of drugs used in heart failure', 'Long-term therapy for heart failure with reduced ejection fraction combines four classes: sacubitril/valsartan (or an ACE inhibitor or ARB), a beta blocker (bisoprolol, carvedilol), spironolactone and an SGLT2 inhibitor (dapagliflozin, empagliflozin).')
note('Heart failure self-management zones', 'Thresholds vary: some Canadian programs use 2 kg (4 lb) in 2 days or 2.5 kg (5 lb) in a week. Teach the numbers in the client’s own plan.')
t = 'Pneumonia, influenza or urinary tract infection?'
row(t, 'Common pathogens', 'Streptococcus pneumoniae', 'Influenza A and B viruses', 'Escherichia coli'); note(t, 'Confusion alone does not establish a urinary tract infection: assess for dysuria, frequency, suprapubic or flank pain and fever, and for other causes of delirium.')
add('Acute asthma medications: AIM, with oxygen', 'A', 1, '. Named salbutamol in Canada')
t = 'Latent and active tuberculosis (TB)'
put(t, 'Treatment', 1, '3 to 9 months', '3 to 4 months in most clients: weekly isoniazid and rifapentine, or daily rifampin'); put(t, 'Treatment', 2, 'At least 6 months, 4 drugs', 'At least 6 months: 4 drugs for 2 months, then usually isoniazid and rifampin for 4 months')
add('First-line TB drugs: RIPE', 'Rifampin', 2, ' Also lowers warfarin and apixaban levels.')
put('Preventing ventilator-associated pneumonia (VAP)', '2', 1, 'teeth and gingivae, every 2 to 4 hours', 'brush the teeth and gingivae at least daily; moisten the mouth every 2 to 4 hours. Routine chlorhexidine is no longer recommended')
row('Chest trauma: three causes of obstructive or hypovolemic shock', 'Causes', 'Stab wound, rib fracture, mechanical ventilation', 'Penetrating chest trauma, cardiac surgery', 'Rib fractures, gunshot wound')
# ---------------- Unit 6, 7
row('Comparing three acute abdominal conditions', 'Causes', 'Fecalith, lymphoid hyperplasia', 'Adhesions, hernia, colorectal cancer, volvulus', 'Blunt trauma; infectious mononucleosis')
note('Postoperative fever: the 5 Ws', 'Fever in the first 48 hours is most often an inflammatory response to surgery. Studies do not show that atelectasis itself causes fever, but it causes hypoxemia and can lead to pneumonia, so breathing exercises remain a priority.')
li('Overwhelming post-splenectomy infection (OPSI)', 0, 'Examples: Streptococcus pneumoniae, Neisseria meningitidis, Haemophilus influenzae type b')
t = 'H. pylori eradication: adherence is essential'
put(t, '2', 1, 'antibiotics, sometimes bismuth (black stools expected)', 'usual first choice: bismuth, tetracycline and metronidazole with the PPI (black stools expected with bismuth)'); add(t, '5', 1, '; the PPI is held for 2 weeks before it')
add('Precipitating factors for hepatic encephalopathy', '5', 1, '; examples: lorazepam, morphine'); swap('Precipitating factors for hepatic encephalopathy', 'Protein is NOT restricted:', 'Protein is NOT restricted (1.2 to 1.5 g/kg a day):')
# ---------------- captions of drawings
cap('parkland.svg', 'The American Burn Association (2023) suggests starting at 2 mL/kg/% TBSA in adults to limit over-resuscitation: calculate with the formula in the order, then titrate to urine output.')
cap('storm-drugs.svg', 'Propylthiouracil is often preferred in thyroid storm because it also blocks the conversion of T4 to T3. IV hydrocortisone is usually ordered as well.')
cap('sepsis-hour.svg', 'Surviving Sepsis Campaign 2026: antibiotic ideally within 1 hour, at least 30 mL/kg of crystalloid within the first 3 hours, and a mean arterial pressure of 60 to 65 mm Hg is acceptable from age 65.')
cap('tb-resist.svg', 'The World Health Organization now recommends a 6-month all-oral regimen for many clients with drug-resistant TB.')

NOTE = 'Rationale tables (31 Dec 2026): specific clinical examples were added and the content was checked against current guidelines and references. The answer key was not changed.\nChanges: '
esc = lambda s: html.escape(s, quote=False)
plain = lambda h: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))).strip()
CELL = re.compile(r'(<t[dh][^>]*>)(.*?)(</t[dh]>)', re.S)
used, log = set(), {}
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
def edit(block, op):
    """block = the table and its note. Returns the new block."""
    kind = op[1]
    if kind == 'swap': return one(block, esc(op[2]), esc(op[3]))
    if kind == 'note':
        m = re.search(r'(<p class="rationale-table-note"[^>]*>)(.*?)(</p>)', block, re.S)
        if m: return block[:m.end(2)] + ' ' + esc(op[2]) + block[m.end(2):]
        return block + '<p class="rationale-table-note">' + esc(op[2]) + '</p>'
    if kind == 'li':
        uls = [m.start() for m in re.finditer('</ul>', block)]; i = uls[op[2]]
        return block[:i] + '<li>' + esc(op[3]) + '</li>' + block[i:]
    rows = list(re.finditer(r'<tr>.*?</tr>', block, re.S))
    if kind == 'row':
        r = rows[-1]; n = iter(op[2]); assert len(CELL.findall(r[0])) == len(op[2]), op
        return block[:r.end()] + CELL.sub(lambda m: m[1] + esc(next(n)) + m[3], r[0]) + block[r.end():]
    if kind == 'addn': r = rows[op[2] - 1 + 0]
    else:
        first = lambda r: plain(CELL.findall(r[0])[0][1])
        f = [r for r in rows if (first(r) == op[2] if kind == 'exact' or len(op[2]) < 3 else first(r).startswith(op[2]))]
        assert len(f) == 1 or (op[2] in 'CACA' and f), (op, len(f)); r = f[0]
    cells = list(CELL.finditer(r[0])); c = cells[op[3]]
    new = c[2] + esc(op[4]) if kind in ('add', 'addn', 'exact') else one(c[2], esc(op[4]), esc(op[5]))
    return block[:r.start() + c.start(2)] + new + block[r.start() + c.end(2):]

def main():
    cases, single = bank.load(); patch = []
    for it in cases:
        touched = []
        for n, s in enumerate(it['screens']):
            q = s['question']; b = a = q.get('explanation') or ''
            for k, op in enumerate(ops):
                pat = r'<p class="rationale-table-title"[^>]*><b>' + re.escape(esc(op[0])) + r'</b></p>(<table class="rationale-table">.*?</table>(?:<p class="rationale-table-note"[^>]*>.*?</p>)?)'
                m = re.search(pat, a, re.S)
                if not m: continue
                if op[1] == 'swap' and esc(op[2]) not in m[1] and op[0].startswith('Levels of'): continue
                a = a[:m.start(1)] + edit(m[1], op) + a[m.end(1):]; used.add(k)
                if (n + 1, op[0]) not in touched: touched.append((n + 1, op[0]))
            for k, (img, text) in enumerate(cap_ops):
                m = re.search(r'<img[^>]*src="files/rationale/' + re.escape(img) + r'"(?:(?!</figure>).)*?</figcaption>', a, re.S)
                if not m: continue
                i = m.end() - len('</figcaption>'); a = a[:i] + ' ' + esc(text) + a[i:]; used.add(('cap', k)); touched.append((n + 1, 'caption of the drawing'))
            if a != b: patch.append({'row': 'cases', 'id': it['id'], 'path': ['screens', n, 'question', 'explanation'], 'before': b, 'after': a}); q['explanation'] = a
        if touched:
            old = it.get('authorReview'); rev = {'note': NOTE + '; '.join(f'screen {n}, {t}' for n, t in touched) + '.' + ('\n\n' + old['note'] if old else ''), 'flaggedAt': '2026-12-31T18:00:00.000Z'}
            patch.append({'row': 'cases', 'id': it['id'], 'path': ['authorReview'], 'before': old, 'after': rev}); it['authorReview'] = rev
    miss = [ops[k][:3] for k in range(len(ops)) if k not in used] + [c[0] for k, c in enumerate(cap_ops) if ('cap', k) not in used]
    assert not miss, miss
    json.dump(patch, open(os.path.join(HERE, 'table_examples_patch.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(patch), 'changes in', len({p['id'] for p in patch}), 'cases;', len({o[0] for o in ops}), 'tables,', len(cap_ops), 'captions')
    if '--apply' in sys.argv: bank.save(cases, single)
if __name__ == '__main__': main()
