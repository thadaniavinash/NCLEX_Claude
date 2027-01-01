"""NURS 1021 Unit 5 (Leukemias and Lymphomas): 30 SATA questions on the 9 learning outcomes. python3 drafts/sata/unit5.py -> set_1021_u5_sata.json"""
from satakit import *
import unit5_figs
unit5_figs.main()
O, H = 'oncology/', 'hematology/'; P = H + 'myeloproliferative-disorders/'; L = O + 'leukemias/'; Z = O + 'lymphomas/'
R = dict(sec=('Secondary Erythrocytosis', P + 'secondary-erythrocytosis'), pv=('Polycythemia Vera', P + 'polycythemia-vera'), leu=('Overview of Leukemia', L + 'overview-of-leukemia'), all=('Acute Lymphoblastic Leukemia', L + 'acute-lymphoblastic-leukemia-all'),
         cll=('Chronic Lymphocytic Leukemia', L + 'chronic-lymphocytic-leukemia-cll'), aml=('Acute Myeloid Leukemia', L + 'acute-myeloid-leukemia-aml'), cml=('Chronic Myeloid Leukemia', L + 'chronic-myeloid-leukemia-cml'),
         tls=('Tumor Lysis Syndrome (in Management of Adverse Effects of Cancer Therapy)', O + 'principles-of-cancer-therapy/management-of-adverse-effects-of-cancer-therapy'),
         mm=('Multiple Myeloma', H + 'plasma-cell-disorders/multiple-myeloma'), hl=('Hodgkin Lymphoma', Z + 'hodgkin-lymphoma'), nhl=('Non-Hodgkin Lymphomas', Z + 'non-hodgkin-lymphomas'))
Y, N = True, False
plain = lambda s: re.sub(r'</?b>', '', s) if s else s  # table cells and notes are plain text
def T(name, title, head, rows, note=None): return fig(table('sata5-' + name, title, head, [[plain(c) for c in r] for r in rows], plain(note)), '', '')
def M(name, title, letters, note=None, col='blue'): return fig(mnemonic('sata5-' + name, title, letters, note, col), '', '')
def F(name, alt, cap): return fig('sata5-' + name, alt, cap)
HCT = lambda cap: F('hct', 'Three tubes of centrifuged blood: normal, with little plasma, and with many red blood cells', cap)
EPO = lambda cap: F('epo', 'Flow chart that compares primary polycythemia, with low erythropoietin, and secondary polycythemia, with high erythropoietin', cap)
SMEAR = lambda cap: F('smears', 'Blood smears of AML, ALL, CML and CLL', cap)
MARROW = lambda cap: F('marrow', 'Normal bone marrow beside a marrow that is filled with blasts', cap)
TREE = lambda cap: F('tree', 'Maturation of blood cells from the stem cell, with the malignancy that arises at each stage', cap)
MYEL = lambda cap: F('myeloma', 'Malignant plasma cells, activated osteoclasts on bone, a lytic lesion, calcium and M protein', cap)
NODES = lambda cap: F('nodes', 'Two maps of the lymph nodes: adjacent groups in Hodgkin lymphoma, distant groups in non-Hodgkin lymphoma', cap)
REED = lambda cap: F('reed', 'Lymph node with a large cell that has two nuclei, surrounded by lymphocytes and eosinophils', cap)

# ------------------------------------------------------------------ 1
outcome('Primary and secondary polycythemia')
q('Causes of secondary polycythemia', 'etiology',
  ('The nurse is reviewing the health histories of several clients who have a high red blood cell count.', 'Which of the following are causes of <b>secondary</b> polycythemia?'),
  [(Y, 'Severe chronic obstructive pulmonary disease (COPD)', 'Chronic hypoxemia makes the kidneys release more erythropoietin.'),
   (Y, 'Residence at a high altitude', 'The partial pressure of oxygen is low, so the body makes more red blood cells to carry it.'),
   (Y, 'Cigarette smoking', 'Carbon monoxide occupies hemoglobin (carboxyhemoglobin), and the tissues become hypoxic.'),
   (Y, 'Renal cell carcinoma that secretes erythropoietin', 'The level of erythropoietin is high although the tissues have enough oxygen. This is an inappropriate response.'),
   (N, 'JAK2 mutation in a hematopoietic stem cell', 'This causes <b>primary</b> polycythemia (polycythemia vera). The marrow multiplies without a signal.'),
   (N, 'Chronic kidney disease', 'The damaged kidneys make <b>less</b> erythropoietin. The result is anemia.'),
   (N, 'Vitamin B₁₂ deficiency', 'DNA synthesis is impaired, which causes megaloblastic anemia.')],
  'Secondary polycythemia is a response to <b>more erythropoietin</b>. The cause is chronic tissue hypoxia, a tumour that makes the hormone, or the use of erythropoietin or androgens, for example by athletes (doping).',
  EPO('The direction of erythropoietin separates the two forms.')
  + T('secprev', 'Prevention of secondary polycythemia', ['Level', 'Examples'], [['Primary', 'No smoking, prevention of COPD, no use of erythropoietin or androgens without a prescription'], ['Secondary', 'Complete blood count and oxygen saturation in people with chronic lung disease or obstructive sleep apnea'], ['Tertiary', 'Correction of the hypoxemia to prevent complications of viscous blood']]),
  'For each option, ask: does it cause hypoxia or add erythropoietin? If yes, it is secondary.', R['sec'])
q('Features that separate primary from secondary polycythemia', 'tests',
  ('The nurse is comparing polycythemia vera with secondary polycythemia.', 'Which of the following findings are typical of polycythemia vera and <b>not</b> of secondary polycythemia?'),
  [(Y, 'Serum erythropoietin level below the reference range', 'The stem cell multiplies by itself. The high red cell mass suppresses the release of the hormone.'),
   (Y, 'High white blood cell and platelet counts', 'The mutation affects a stem cell that forms all three cell lines (panmyelosis).'),
   (Y, 'JAK2 mutation', 'It is present in about 95% of clients with polycythemia vera.'),
   (Y, 'Splenomegaly', 'The spleen enlarges because it stores and forms blood cells. This is not a feature of a simple response to hypoxia.'),
   (N, 'High hemoglobin level', 'This occurs in <b>both</b> forms, so it does not separate them.'),
   (N, 'Low oxygen saturation', 'Hypoxemia suggests a <b>secondary</b> cause, such as COPD or sleep apnea.'),
   (N, 'Erythropoietin level above the reference range', 'This is the typical finding of secondary polycythemia.')],
  'Both forms have too many red blood cells. In primary polycythemia, the <b>marrow</b> is the problem. In secondary polycythemia, the marrow is normal and obeys erythropoietin.',
  T('pvsec', 'Primary or secondary?', ['', 'Polycythemia vera (primary)', 'Secondary'], [['Cause', 'JAK2 mutation', 'Hypoxemia, erythropoietin-secreting tumour'], ['Erythropoietin', 'Low (sometimes normal)', 'High (sometimes normal)'], ['White blood cells, platelets', 'Usually high', 'Normal'], ['Spleen', 'Often enlarged', 'Not enlarged'], ['Oxygen saturation', 'Normal', 'Often low']], 'Memory aid: in polycythemia vera, the marrow works without permission, so the erythropoietin level is low.'),
  'The stem asks for a difference. Delete every finding that both disorders share before you choose.', R['sec'])
q('Relative polycythemia', 'pathogenesis',
  ('The nurse is caring for a client with a hematocrit of 0.57 L/L (reference range: 0.38–0.50 L/L) after 3 days of severe diarrhea.', 'Which of the following statements about this type of polycythemia are correct?'),
  [(Y, 'The plasma volume is decreased.', 'Water is lost, and the cells become more concentrated (hemoconcentration).'),
   (Y, 'The total red blood cell mass is normal.', 'The marrow has not made more cells. This is why the condition is also called pseudopolycythemia.'),
   (Y, 'Extensive burns can cause the same change.', 'Plasma leaks out of the capillaries, and the red blood cells remain.'),
   (Y, 'The hematocrit falls when the plasma volume is normal again.', 'The cells are diluted to their usual concentration.'),
   (N, 'The bone marrow contains a malignant clone.', 'This describes polycythemia vera, which is an absolute polycythemia.'),
   (N, 'The kidneys release erythropoietin because of hypoxemia.', 'This describes secondary polycythemia, which is also absolute.'),
   (N, 'The spleen is enlarged because it stores the extra cells.', 'There are no extra cells in relative polycythemia.')],
  'The hematocrit is a <b>fraction</b>: red blood cells divided by whole blood. It rises when the cells increase (absolute) or when the plasma decreases (relative).',
  HCT('Compare the height of the red layer, not only the percentage.'),
  'Look for fluid loss in the stem: diarrhea, burns or diuretics. Fluid loss points to relative polycythemia.', R['sec'])

# ------------------------------------------------------------------ 2
outcome('Polycythemia vera')
q('Manifestations of polycythemia vera', 'manifestations',
  ('The nurse is assessing a 62-year-old client with polycythemia vera.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Ruddy, plethoric face', 'The skin vessels are overfilled with red blood cells.'),
   (Y, 'Generalized pruritus after a hot shower', 'Aquagenic pruritus is a hallmark and may be the earliest symptom.'),
   (Y, 'Headache, dizziness and tinnitus', 'Viscous blood flows slowly through the cerebral vessels.'),
   (Y, 'Fullness in the left upper quadrant of the abdomen', 'The spleen is enlarged and presses on the stomach.'),
   (Y, 'Red, warm and painful palms and feet', 'This is erythromelalgia. Platelets clump in small vessels.'),
   (N, 'Pale conjunctivae', 'Pallor indicates <b>anemia</b>, which is the opposite problem.'),
   (N, 'Spoon-shaped nails', 'Koilonychia is a finding of iron deficiency anemia.')],
  'The high red cell mass makes the blood <b>viscous</b> and the vessels <b>full</b>. Most manifestations follow from slow flow, overfilled vessels or an enlarged spleen.',
  F('visc', 'Flow chart from increased blood cells to viscous blood, full vessels and high cell turnover', 'Each manifestation belongs to one of three branches.')
  + M('pvmn', 'Polycythemia vera: PRISM', [('P', 'Plethora', 'Ruddy face and palms'), ('R', 'Rubbing the skin', 'Pruritus after warm water'), ('I', 'Ischemia and thrombosis', 'Stroke, deep vein thrombosis'), ('S', 'Splenomegaly', 'Early satiety, left upper quadrant fullness'), ('M', 'Mind and eyes', 'Headache, dizziness, tinnitus, blurred vision')], None, 'red'),
  'Too many cells = red and sluggish. Too few cells = pale and breathless. Discard the pale options.', R['pv'])
q('Pathogenesis of polycythemia vera', 'pathogenesis',
  ('The student nurse is studying the pathogenesis of polycythemia vera.', 'Which of the following statements are correct?'),
  [(Y, 'It is a myeloproliferative neoplasm that arises from one stem cell.', 'All the extra cells belong to one clone.'),
   (Y, 'An acquired JAK2 mutation is present in most clients.', 'JAK2 passes on the signal of erythropoietin. The mutation leaves the signal switched on.'),
   (Y, 'Red blood cells are produced without the need for erythropoietin.', 'This is why the serum level of the hormone is usually low.'),
   (Y, 'The cells mature and look normal.', 'The problem is the number of cells, not their maturity.'),
   (N, 'The bone marrow is replaced by immature blasts.', 'This describes <b>acute leukemia</b>.'),
   (N, 'Chronic hypoxemia starts the disorder.', 'Hypoxemia causes secondary polycythemia.'),
   (N, 'Only the red blood cell line is affected.', 'White blood cells and platelets usually increase as well.')],
  'Polycythemia vera is a slow, clonal disorder of the stem cell. The peak incidence is between 50 and 70 years. There is <b>no known primary prevention</b>, because the mutation is acquired by chance during life.',
  TREE('Polycythemia vera arises in the myeloid line from cells that mature.') + EPO('Left side: the order comes from the marrow itself.'),
  'Keep two questions apart: do the cells mature? Who gives the order? In polycythemia vera, they mature, and nobody gives the order.', R['pv'])
q('Complications of polycythemia vera', 'manifestations',
  ('The nurse is planning the assessment of a client with untreated polycythemia vera.', 'For which of the following complications is the client at increased risk?'),
  [(Y, 'Ischemic stroke', 'Slow, viscous blood clots in the arteries. Thrombosis is the main cause of death.'),
   (Y, 'Deep vein thrombosis', 'Venous stasis and active platelets promote thrombus formation.'),
   (Y, 'Gout', 'The rapid turnover of cells releases nucleic acids, which are broken down to uric acid.'),
   (Y, 'Gastrointestinal bleeding', 'The platelets function poorly, and peptic ulcers are common.'),
   (Y, 'Acute myeloid leukemia', 'The abnormal clone changes into acute leukemia in a small number of clients.'),
   (N, 'Multiple myeloma', 'Myeloma arises from plasma cells, which belong to the lymphoid line.'),
   (N, 'Pernicious anemia', 'This is an autoimmune disorder of the stomach and has no relation to polycythemia vera.')],
  'The client can <b>clot and bleed</b>. The blood is viscous, but the platelets may not function well. Later, the marrow may become fibrotic (myelofibrosis) or change into acute leukemia.',
  T('pvcomp', 'Complications and their mechanisms', ['Complication', 'Mechanism', 'What may be found'], [['Arterial thrombosis', 'Viscosity, active platelets', 'Facial droop, chest pain, transient vision loss'], ['Venous thrombosis', 'Stasis', 'Unilateral calf swelling; hepatic vein thrombosis (Budd-Chiari syndrome)'], ['Bleeding', 'Abnormal platelets, acquired von Willebrand disease', 'Melena, epistaxis, ecchymoses'], ['Hyperuricemia', 'High cell turnover', 'Gout, kidney stones'], ['Transformation', 'New mutations in the clone', 'Myelofibrosis, acute myeloid leukemia']]),
  'Do not delete bleeding because you chose thrombosis. In this disorder, both are possible.', R['pv'])

# ------------------------------------------------------------------ 3
outcome('Acute lymphoblastic leukemia (ALL)')
q('Manifestations of bone marrow failure in ALL', 'manifestations',
  ('The nurse is assessing a 4-year-old child with newly diagnosed acute lymphoblastic leukemia (ALL).', 'Which of the following findings are caused by <b>bone marrow failure</b>?'),
  [(Y, 'Pallor and fatigue', 'The marrow makes too few red blood cells (anemia).'),
   (Y, 'Petechiae on the lower extremities', 'The marrow makes too few platelets (thrombocytopenia).'),
   (Y, 'Repeated epistaxis', 'Bleeding from mucous membranes is typical of a low platelet count.'),
   (Y, 'Fever with recurrent infections', 'The marrow makes too few neutrophils, so bacteria multiply.'),
   (N, 'Enlarged liver and spleen', 'This is caused by <b>infiltration</b> of the organs by lymphoblasts.'),
   (N, 'Enlarged, painless cervical lymph nodes', 'This is also caused by infiltration.'),
   (N, 'Headache with vomiting', 'This suggests that the blasts have infiltrated the meninges.')],
  'Lymphoblasts crowd the marrow, and the normal cells disappear. The result is <b>pancytopenia</b>. All the other manifestations come from blasts that infiltrate organs.',
  MARROW('The blasts take the space of the normal cells.')
  + T('pancyt', 'From the count to the finding', ['Cells that are missing', 'Findings'], [['Red blood cells', 'Pallor, fatigue, tachycardia, dyspnea on exertion'], ['Neutrophils', 'Fever, recurrent or severe infection'], ['Platelets', 'Petechiae, ecchymoses, epistaxis, bleeding gums']], 'Every other finding is infiltration: nodes, liver, spleen, bone, meninges.'),
  'The stem asks about one mechanism. Sort the options into two groups: cells that are <b>missing</b> and organs that are <b>full</b>.', R['all'])
q('Infiltration of organs in ALL', 'manifestations',
  ('The nurse is caring for a child with acute lymphoblastic leukemia (ALL).', 'Which of the following findings suggest that leukemic cells have <b>infiltrated</b> tissues outside the blood?'),
  [(Y, 'Bone pain with refusal to walk', 'The expanding marrow and the blasts under the periosteum cause pain. A limp is a common first sign.'),
   (Y, 'Headache, vomiting and nuchal rigidity', 'Blasts enter the meninges and raise the intracranial pressure.'),
   (Y, 'Drooping of one side of the face', 'Meningeal infiltration can cause palsy of a cranial nerve.'),
   (Y, 'Abdominal fullness with a palpable spleen and liver', 'Blasts accumulate in the organs of the mononuclear phagocyte system.'),
   (Y, 'Painless swelling of one testis', 'The testis is a sanctuary site, where blasts can survive.'),
   (N, 'Ecchymoses after minor trauma', 'This is caused by thrombocytopenia, not by infiltration.'),
   (N, 'Oral candidiasis', 'This is an infection caused by reduced immunity.')],
  'Involvement of the <b>central nervous system</b> is more common in ALL than in the other leukemias. The brain and the testes are called sanctuary sites, and a relapse often starts there.',
  T('infil', 'Where lymphoblasts go', ['Site', 'Finding'], [['Bone and periosteum', 'Bone pain, limp, refusal to walk'], ['Lymph nodes, liver, spleen', 'Painless enlargement, early satiety'], ['Meninges, cranial nerves', 'Headache, vomiting, nuchal rigidity, facial palsy, diplopia'], ['Thymus (T-cell ALL)', 'Mediastinal mass: cough, dyspnea'], ['Testis', 'Painless, firm enlargement']], 'In a child with unexplained bone pain and bruising, leukemia must be excluded.'),
  'Infiltration makes things larger, painful or compressed. Cytopenia makes the client pale, bleeding or infected.', R['all'])
q('Etiology and epidemiology of ALL', 'etiology',
  ('The nurse is answering questions from the parents of a child with acute lymphoblastic leukemia (ALL).', 'Which of the following statements by the nurse are correct?'),
  [(Y, '“ALL is the most common cancer in childhood.”', 'It accounts for about 75% of leukemias in children.'),
   (Y, '“The highest incidence is between 2 and 5 years of age.”', 'A second, smaller peak occurs in adults after the age of 50.'),
   (Y, '“Children with Down syndrome have a higher risk.”', 'Trisomy 21 increases the risk of both ALL and AML.'),
   (Y, '“The genetic changes are acquired in a precursor of the lymphocytes.”', 'The cell stops maturing and multiplies. Both B-cell and T-cell forms exist.'),
   (N, '“Your other children can catch the disease.”', 'Leukemia is not contagious.'),
   (N, '“You could have prevented it with a healthier diet.”', 'No measure of primary prevention is known for most children. This statement also adds to the parents’ guilt.'),
   (N, '“The disease develops slowly over many years.”', 'ALL is <b>acute</b>. The manifestations develop within days to weeks.')],
  'Most children with ALL have <b>no known risk factor</b>. Ionizing radiation and some genetic syndromes increase the risk. Lymphoblasts are ≥ 20% of the cells in the bone marrow.',
  T('ages', 'Typical age at diagnosis', ['Leukemia', 'Typical client', 'Course'], [['ALL', 'Child of 2 to 5 years', 'Days to weeks'], ['AML', 'Adult over 60 years', 'Days to weeks'], ['CML', 'Middle-aged or older adult, mean 66 years', 'Years, then a blast phase'], ['CLL', 'Older adult, mean 70 years', 'Many years']], 'Memory aid: ALL = “all kids”. CLL = “comes late in life”.'),
  'Parents often ask, “Did we cause this?” Options that blame the family or call cancer contagious are wrong.', R['all'])

# ------------------------------------------------------------------ 4
outcome('Chronic lymphocytic leukemia (CLL)')
q('Manifestations of CLL', 'manifestations',
  ('The nurse is assessing a 71-year-old client with chronic lymphocytic leukemia (CLL).', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Painless enlargement of the cervical lymph nodes', 'Lymphadenopathy is the most common physical finding. It is present in more than 50% of clients.'),
   (Y, 'No symptoms, with a high lymphocyte count on a routine test', 'Many clients have no symptoms when the disease is found.'),
   (Y, 'Recurrent pneumonia', 'The malignant B cells do not make effective antibodies (hypogammaglobulinemia).'),
   (Y, 'Drenching night sweats and weight loss', 'These constitutional symptoms occur in a minority of clients, usually in progressive disease.'),
   (Y, 'Palpable spleen', 'The lymphocytes accumulate in the spleen.'),
   (N, 'Gingival hypertrophy', 'Infiltration of the gums is typical of some forms of <b>AML</b>.'),
   (N, 'Lytic lesions of the skull', 'This is a finding of multiple myeloma.')],
  'CLL is the most common leukemia in adults in the Western world. It is <b>indolent</b>: the cells multiply slowly but live too long. Bone marrow failure is a late finding.',
  F('cll', 'Flow chart from the accumulation of B lymphocytes to lymphadenopathy, infection, autoimmune cytopenia and marrow failure', 'The large number of lymphocytes does not protect the client.'),
  'Older adult + lymphadenopathy + lymphocytosis + few complaints = think of CLL.', R['cll'])
q('Laboratory findings in CLL', 'tests',
  ('The nurse is reviewing the laboratory results of a 68-year-old male client who has fatigue and painless lymphadenopathy.', 'Which of the following results are consistent with chronic lymphocytic leukemia (CLL)?'),
  [(Y, 'White blood cell count', 'The total is high because of the lymphocytes.'),
   (Y, 'Lymphocytes', 'CLL is suspected when the count stays above 5 × 10⁹/L (reference range for a male: 0.8–3.5 × 10⁹/L).'),
   (Y, 'Hemoglobin', 'The anemia results from marrow infiltration or autoimmune hemolysis.'),
   (Y, 'Immunoglobulin G', 'Normal B cells are replaced, so the level of antibodies is low.'),
   (N, 'Neutrophils', 'The result is within the reference range.'),
   (N, 'Platelets', 'The result is within the reference range. Thrombocytopenia occurs in late disease.'),
   (N, 'Blasts', 'No blasts are present. Blasts of 20% or more would indicate <b>acute</b> leukemia.')],
  'CLL is a clone of <b>small, mature-looking B lymphocytes</b>. They are fragile, and some burst when the smear is made. These are called smudge cells.',
  SMEAR('CLL, lower right: many small lymphocytes and a smudge cell.'),
  'Look for two things in the differential count: which cell is high, and whether there are blasts. High lymphocytes without blasts = chronic lymphocytic.', R['cll'],
  tabs=[labs([('White blood cell (WBC) count', '3.5–10.5 × 10⁹/L', '48.6 × 10⁹/L'), ('Lymphocytes', 'Male: 0.8–3.5 × 10⁹/L', '43.1 × 10⁹/L'), ('Neutrophils, absolute', '2.0–7.5 × 10⁹/L', '4.2 × 10⁹/L'), ('Blasts', '0%', '0%'), ('Hemoglobin', 'Male: 125–170 g/L', '108 g/L'), ('Platelet count', '130–380 × 10⁹/L', '176 × 10⁹/L'), ('Immunoglobulin G (IgG)', '7.0–16.0 g/L', '3.9 g/L')])])
q('Immune complications of CLL', 'pathogenesis',
  ('The nurse is explaining to a colleague why clients with chronic lymphocytic leukemia (CLL) have problems with immunity.', 'Which of the following statements are correct?'),
  [(Y, 'The malignant B cells do not produce effective antibodies.', 'They look mature but do not become functional plasma cells.'),
   (Y, 'A low level of immunoglobulins increases the risk of bacterial infections.', 'Hypogammaglobulinemia develops in up to two-thirds of clients. Infection is a major cause of death.'),
   (Y, 'Autoantibodies may destroy red blood cells.', 'The result is autoimmune hemolytic anemia with a positive direct antiglobulin (Coombs) test.'),
   (Y, 'Herpes zoster can occur because immunity is reduced.', 'The defect also affects T cells, which normally keep the virus latent.'),
   (N, 'The high lymphocyte count protects the client against viruses.', 'The cells belong to one clone and do not function.'),
   (N, 'The client is at risk because the cells are blasts.', 'Blasts are the cells of acute leukemia. The cells of CLL look mature.'),
   (N, 'The disease often changes into acute myeloid leukemia.', 'This is a risk in <b>CML</b>. CLL can change into an aggressive lymphoma (Richter transformation) in about 2% to 10% of cases.')],
  'CLL is a paradox: <b>many lymphocytes, little immunity</b>. The client cannot fight infections and may also attack their own blood cells.',
  F('cll', 'Flow chart from the accumulation of B lymphocytes to lymphadenopathy, infection, autoimmune cytopenia and marrow failure', 'Follow the amber and the red boxes: too few good antibodies, and some harmful ones.')
  + T('cllprev', 'Levels of prevention in CLL', ['Level', 'Examples'], [['Primary', 'No proven measure; the cause is unknown, and some cases occur in families'], ['Secondary', 'No screening program; most early cases are found on a complete blood count that is done for another reason'], ['Tertiary', 'Influenza, pneumococcal and recombinant herpes zoster vaccines, and early recognition of infection']]),
  'Count is not the same as function. Do not choose an option that assumes that leukemic cells work.', R['cll'])

# ------------------------------------------------------------------ 5
outcome('Acute myeloid leukemia (AML)')
q('Risk factors for AML', 'etiology',
  ('The nurse is preparing a health education session about the risk factors for acute myeloid leukemia (AML).', 'Which of the following should the nurse include?'),
  [(Y, 'Occupational exposure to benzene', 'Benzene damages the DNA of stem cells. It is found in petroleum products and some industrial solvents.'),
   (Y, 'Previous chemotherapy or radiation therapy', 'Alkylating agents and ionizing radiation can cause a second cancer years later.'),
   (Y, 'Cigarette smoking', 'Tobacco smoke contains benzene and other carcinogens.'),
   (Y, 'Myelodysplastic syndrome', 'This clonal marrow disorder often develops into AML.'),
   (Y, 'Down syndrome', 'Genetic syndromes such as trisomy 21 and Fanconi anemia increase the risk.'),
   (N, 'Iron deficiency anemia', 'This is caused by a lack of iron, not by a malignant clone.'),
   (N, 'Seasonal influenza', 'Influenza does not cause AML. Some other viruses are linked to lymphoid cancers.')],
  'AML is the most common <b>acute</b> leukemia in adults, and the risk increases with age. Mutations accumulate in a stem cell until it cannot mature beyond the blast stage.',
  T('amlprev', 'Levels of prevention in AML', ['Level', 'Examples'], [['Primary', 'No smoking, protective equipment and ventilation where benzene is used, avoidance of unnecessary radiation'], ['Secondary', 'No population screening; blood counts in people with myelodysplastic syndrome or earlier chemotherapy'], ['Tertiary', 'Prevention of infection and bleeding in people with AML']], 'Only a small number of cases have a known, avoidable cause.'),
  'Ask whether the factor can damage DNA in the marrow. Chemicals, radiation and an abnormal clone can. A nutritional deficiency cannot.', R['leu'])
q('Findings that point to AML rather than ALL', 'manifestations',
  ('The nurse is assessing a 66-year-old client with acute leukemia. The type of leukemia is not yet known.', 'Which of the following findings are more typical of acute myeloid leukemia (AML) than of acute lymphoblastic leukemia (ALL)?'),
  [(Y, 'Auer rods in the cytoplasm of the blasts', 'These red, needle-shaped inclusions are pathognomonic for AML.'),
   (Y, 'Swollen gums that cover part of the teeth', 'Gingival hypertrophy is caused by blasts of the monocyte line. A dentist may notice it first.'),
   (Y, 'The age of the client', 'AML is mainly a disease of older adults. ALL is mainly a disease of children.'),
   (Y, 'Blasts that stain positive for myeloperoxidase', 'This enzyme belongs to the granules of myeloid cells.'),
   (N, 'Petechiae and epistaxis', 'Thrombocytopenia occurs in <b>both</b> types.'),
   (N, 'Fever with a low neutrophil count', 'Neutropenia occurs in both types.'),
   (N, 'Mediastinal mass', 'Infiltration of the thymus suggests T-cell ALL.')],
  'Both acute leukemias cause pancytopenia, and the bedside findings overlap. The <b>blast</b> gives the answer: its granules, its stains and its surface markers.',
  SMEAR('Compare AML and ALL in the upper row.')
  + T('amlall', 'AML or ALL?', ['', 'AML', 'ALL'], [['Typical age', 'Older adults', 'Children of 2 to 5 years'], ['Blast', 'Large, more cytoplasm, granules, Auer rods', 'Smaller, little cytoplasm, no Auer rods'], ['Typical infiltration', 'Gums, skin', 'Lymph nodes, meninges, testes, thymus'], ['Stain or marker', 'Myeloperoxidase', 'Terminal deoxynucleotidyl transferase (TdT)']], 'AML = Auer rods, Adults. ALL = Adenopathy, Little people.'),
  '“More typical of” means that shared findings are wrong, even when they are true for the disease.', R['aml'])
q('Interpreting a complete blood count in AML', 'tests',
  ('The nurse is reviewing the laboratory results of a female client with newly diagnosed acute myeloid leukemia (AML).', 'Which of the following manifestations should the nurse expect from these results?'),
  [(Y, 'Dyspnea on exertion', 'The hemoglobin level is low, so less oxygen reaches the tissues.'),
   (Y, 'Petechiae', 'The platelet count is very low. Spontaneous bleeding is possible.'),
   (Y, 'Bleeding gums', 'Mucosal bleeding is typical of severe thrombocytopenia.'),
   (Y, 'Fever without an obvious source', 'The absolute neutrophil count is very low. Infection may cause fever but little pus or erythema.'),
   (N, 'Protection from infection by the high white blood cell count', 'Most of the cells are blasts, which cannot ingest bacteria. Look at the neutrophils.'),
   (N, 'Plethoric face', 'This is a finding of polycythemia vera. This client is anemic.'),
   (N, 'Aquagenic pruritus', 'This is also a finding of polycythemia vera.')],
  'In AML, the white blood cell count may be high, normal or low. The <b>neutrophil count</b> shows the risk of infection. Blasts of <b>20% or more</b> in the blood or bone marrow support the diagnosis of acute leukemia.',
  MARROW('Many cells in the marrow, but few useful cells in the blood.'),
  'Read three lines and connect each to a finding: hemoglobin = fatigue, neutrophils = infection, platelets = bleeding.', R['aml'],
  tabs=[labs([('White blood cell (WBC) count', '3.5–10.5 × 10⁹/L', '38.0 × 10⁹/L'), ('Blasts', '0%', '82%'), ('Neutrophils, absolute', '2.0–7.5 × 10⁹/L', '0.4 × 10⁹/L'), ('Hemoglobin', 'Female: 115–155 g/L', '71 g/L'), ('Platelet count', '130–380 × 10⁹/L', '14 × 10⁹/L')])])
q('Tumour lysis syndrome', 'tests',
  ('The nurse is reviewing the results of a male client with acute leukemia and a very high blast count.', 'Which of the following changes between 0800 and 2000 are consistent with tumour lysis syndrome?'),
  [(Y, 'Potassium', 'Potassium is the main cation inside cells. It is released when the blasts break down.'),
   (Y, 'Phosphate', 'Blasts contain more phosphate than normal cells.'),
   (Y, 'Calcium', 'Calcium <b>falls</b> because it binds to the phosphate.'),
   (Y, 'Uric acid', 'Nucleic acids from the cell nuclei are broken down to uric acid.'),
   (Y, 'Creatinine', 'Crystals of uric acid and calcium phosphate obstruct the renal tubules.'),
   (N, 'Sodium', 'The result did not change. Sodium is mainly an extracellular ion.'),
   (N, 'Glucose', 'The result stays within the reference range and is not part of the syndrome.')],
  'Tumour lysis syndrome occurs when <b>many malignant cells break down at the same time</b>. It can occur spontaneously, but it is most common soon after treatment starts. The dangers are dysrhythmias, seizures and acute kidney injury.',
  F('tls', 'Flow chart from cell breakdown to high potassium, uric acid and phosphate, low calcium and kidney injury', 'The contents of the cells enter the blood.')
  + M('tlspuck', 'Tumour lysis syndrome: PUCK', [('P', 'Phosphate ↑', 'Binds calcium'), ('U', 'Uric acid ↑', 'Crystals in the tubules, oliguria'), ('C', 'Calcium ↓', 'Tetany, paresthesia, seizures'), ('K', 'Potassium (K⁺) ↑', 'Peaked T waves, dysrhythmias')], 'Only the C goes down.', 'red'),
  'Ask of each substance: is it inside the cell? If yes, it rises. Calcium is the exception.', R['tls'],
  tabs=[trend(['0800', '2000'], [('Potassium (K)', '3.5–5.1 mmol/L', ['4.6 mmol/L', '6.3 mmol/L']), ('Phosphate (PO₄)', '0.81–1.58 mmol/L', ['1.40 mmol/L', '2.60 mmol/L']), ('Calcium, total', '2.12–2.52 mmol/L', ['2.24 mmol/L', '1.78 mmol/L']), ('Uric acid', 'Male: 208–400 µmol/L', ['392 µmol/L', '790 µmol/L']), ('Creatinine', 'Male: 49–93 µmol/L', ['88 µmol/L', '176 µmol/L']), ('Sodium (Na)', '136–146 mmol/L', ['139 mmol/L', '139 mmol/L']), ('Glucose, random', '4.0–11.0 mmol/L', ['5.8 mmol/L', '6.1 mmol/L'])])])

# ------------------------------------------------------------------ 6
outcome('Chronic myeloid leukemia (CML)')
q('Pathogenesis of CML', 'pathogenesis',
  ('The student nurse is studying the pathogenesis of chronic myeloid leukemia (CML).', 'Which of the following statements are correct?'),
  [(Y, 'Parts of chromosomes 9 and 22 change places.', 'This reciprocal translocation, t(9;22), creates the Philadelphia chromosome.'),
   (Y, 'The BCR::ABL fusion gene codes for an active tyrosine kinase.', 'The enzyme sends a growth signal that never stops.'),
   (Y, 'The granulocytes can still mature.', 'The blood therefore contains every stage, from myeloblast to neutrophil.'),
   (Y, 'The abnormal cells resist normal cell death.', 'Reduced apoptosis adds to the large number of cells.'),
   (N, 'The Philadelphia chromosome is inherited from a parent.', 'The change is <b>acquired</b> in one stem cell. It is not passed on to children.'),
   (N, 'The cells stop at the blast stage from the beginning.', 'This describes acute leukemia. In CML, blasts increase only in the later phases.'),
   (N, 'An excess of erythropoietin starts the disease.', 'Erythropoietin is the cause of secondary polycythemia.')],
  'CML is defined by <b>BCR::ABL</b>. Ionizing radiation increases the risk, but most clients have no known risk factor.',
  F('phil', 'Chromosomes 9 and 22 before and after the translocation, with the BCR::ABL fusion gene on the short chromosome 22', 'The new, short chromosome 22 is the Philadelphia chromosome.'),
  'Link the words: Philadelphia, 9 and 22, BCR::ABL, tyrosine kinase, CML. If you recognize one, you know the rest.', R['cml'])
q('Manifestations of the chronic phase of CML', 'manifestations',
  ('The nurse is assessing a 64-year-old client in the chronic phase of chronic myeloid leukemia (CML).', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Early satiety', 'The large spleen presses on the stomach.'),
   (Y, 'Pain in the left upper quadrant and the left shoulder', 'The spleen stretches its capsule and irritates the diaphragm. Shoulder pain is referred pain.'),
   (Y, 'Fatigue and unintentional weight loss', 'A large mass of dividing cells increases the metabolic rate.'),
   (Y, 'Night sweats', 'This is also caused by the high metabolic rate.'),
   (Y, 'A white blood cell count that is found to be very high on a routine test', 'Many clients have no symptoms at the time of diagnosis.'),
   (N, 'Severe infection caused by a lack of neutrophils', 'Neutrophils are plentiful and mostly functional in the chronic phase.'),
   (N, 'Lytic lesions of the vertebrae', 'This is a finding of multiple myeloma.')],
  'About 85% of clients are diagnosed in the <b>chronic phase</b>. The hallmark finding is <b>splenomegaly</b>, and the blood shows neutrophils, basophils and eosinophils at all stages.',
  SMEAR('CML, lower left: many granulocytes of different ages, including an eosinophil (orange granules) and a basophil (dark granules).'),
  'For CML, connect three findings: older adult, very high granulocyte count, large spleen.', R['cml'])
q('Progression to the blast phase of CML', 'manifestations',
  ('The nurse is assessing a client who has had chronic myeloid leukemia (CML) for 5 years.', 'Which of the following findings suggest progression to the <b>blast phase</b>?'),
  [(Y, 'Blasts are 34% of the white blood cells.', 'Blasts of 20% or more in the blood or bone marrow define the blast phase.'),
   (Y, 'New petechiae and bleeding gums', 'The marrow is replaced by blasts, and the platelet count falls.'),
   (Y, 'High fever with signs of sepsis', 'The blasts replace functional neutrophils.'),
   (Y, 'Spleen that enlarges rapidly', 'Worsening splenomegaly is a sign of progression.'),
   (Y, 'New bone pain', 'Blasts accumulate in the bone and other tissues.'),
   (N, 'Blasts are 2% of the white blood cells.', 'A low percentage is typical of the chronic phase.'),
   (N, 'The Philadelphia chromosome is present.', 'It is present from the start in more than 90% of clients. It does not show progression.')],
  'In the blast phase, the cells lose the ability to mature. CML then <b>behaves like an acute leukemia</b>: about two-thirds of cases are myeloid and about one-third are lymphoid.',
  T('cmlphase', 'The three phases of untreated CML', ['Phase', 'Blasts', 'Findings'], [['Chronic', 'Below 10%', 'Few or no symptoms, splenomegaly; lasts about 5 to 6 years'], ['Accelerated', '10% to 19%', 'Anemia, abnormal platelet count, more basophils, larger spleen, fever, weight loss'], ['Blast', '20% or more', 'Infection, bleeding, bone pain: like acute leukemia']], 'The number to remember is 20%. It is the same for AML, ALL and the blast phase of CML.'),
  'Look for what is <b>new</b>. Findings that were present from the start do not show progression.', R['cml'])
q('Comparison of the four leukemias', 'pathogenesis',
  ('The student nurse is studying the differences between the four main types of leukemia.', 'Which of the following statements are correct?'),
  [(Y, 'Acute leukemias consist mainly of immature blasts.', 'The cells stop maturing. Blasts are 20% or more of the cells in the marrow.'),
   (Y, 'Chronic leukemias consist mainly of cells that look mature.', 'The cells mature but are too many and live too long.'),
   (Y, 'Without treatment, acute leukemias are fatal within weeks to months.', 'The marrow fails quickly.'),
   (Y, 'The Philadelphia chromosome can also occur in ALL.', 'It occurs mainly in adults with ALL. It is typical of CML, but it is not limited to CML.'),
   (N, 'Auer rods are found in CLL.', 'Auer rods are found in AML.'),
   (N, 'ALL is the most common leukemia in older adults.', 'In older adults, CLL and AML are the most common. ALL is the most common in children.'),
   (N, 'Lymphoid leukemias arise from precursors of platelets.', 'Platelets belong to the <b>myeloid</b> line. Lymphoid leukemias arise from precursors of B and T cells.')],
  'Two questions classify every leukemia. <b>How mature</b> is the cell (acute or chronic)? <b>Which line</b> does it belong to (myeloid or lymphoid)?',
  TREE('Find the stage and the line, and you have the name.')
  + T('four', 'The four leukemias in one table', ['', 'Main cell', 'Hallmark'], [['ALL', 'Lymphoblast', 'Child, bone pain, meningeal signs, lymphadenopathy'], ['AML', 'Myeloblast', 'Older adult, Auer rods, gingival hypertrophy'], ['CLL', 'Mature B lymphocyte', 'Older adult, lymphadenopathy, infections, smudge cells'], ['CML', 'Granulocytes at all stages', 'Philadelphia chromosome, marked splenomegaly']]),
  'Translate the name word by word: acute = blasts, chronic = mature; lympho = B and T cells, myelo = the rest.', R['leu'])

# ------------------------------------------------------------------ 7
outcome('Plasma cell myeloma (multiple myeloma)')
q('Manifestations of multiple myeloma', 'manifestations',
  ('The nurse is assessing a 69-year-old client with multiple myeloma.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Persistent back pain', 'Lytic lesions weaken the vertebrae. Bone pain is the most common symptom.'),
   (Y, 'Fracture of a rib after a cough', 'A fracture after minimal force is a pathologic fracture.'),
   (Y, 'Fatigue and pallor', 'Plasma cells crowd the marrow, and the kidneys make less erythropoietin.'),
   (Y, 'Recurrent pneumonia', 'The abnormal antibody is useless, and normal antibodies are few.'),
   (Y, 'Constipation, polyuria and confusion', 'These are manifestations of <b>hypercalcemia</b>.'),
   (N, 'Marked enlargement of the lymph nodes and spleen', 'This is unusual in myeloma. It suggests CLL or lymphoma.'),
   (N, 'Gingival hypertrophy', 'This suggests AML.')],
  'Myeloma is a malignant clone of <b>plasma cells</b> in the bone marrow. It damages organs in four ways, which the acronym CRAB describes.',
  M('crab', 'Multiple myeloma: CRAB', [('C', 'Calcium ↑', 'Constipation, polyuria, thirst, confusion'), ('R', 'Renal failure', 'High creatinine, foamy urine'), ('A', 'Anemia', 'Fatigue, pallor, dyspnea'), ('B', 'Bone lesions', 'Back or rib pain, pathologic fracture')], 'Add I for infection: normal antibodies are few.', 'purple')
  + MYEL('One cell, four results.'),
  'Test each option against CRAB and infection. If it fits no letter, it is probably wrong.', R['mm'])
q('Bone destruction in multiple myeloma', 'pathogenesis',
  ('The student nurse is studying how multiple myeloma damages the skeleton.', 'Which of the following statements are correct?'),
  [(Y, 'Cytokines from the plasma cells activate osteoclasts.', 'Osteoclasts dissolve the bone.'),
   (Y, 'The activity of osteoblasts is suppressed.', 'The lost bone is not replaced. This is why the lesions look like punched-out holes.'),
   (Y, 'Calcium is released from the bone into the blood.', 'The result is hypercalcemia, which can injure the kidneys.'),
   (Y, 'The spine, skull, ribs and pelvis are common sites.', 'These bones contain active red marrow, where the plasma cells grow.'),
   (Y, 'Collapse of a vertebra can compress the spinal cord.', 'New weakness of the legs or loss of bladder control is an emergency.'),
   (N, 'Parathyroid hormone is high and starts the bone loss.', 'This describes primary hyperparathyroidism. In myeloma, the high calcium level suppresses the hormone.'),
   (N, 'New, dense bone forms around each lesion.', 'Dense (osteoblastic) lesions suggest another disorder, such as metastatic prostate cancer.')],
  'Normal bone is in balance: osteoclasts remove it and osteoblasts build it. Myeloma <b>speeds up removal and stops building</b>.',
  MYEL('Follow numbers 2 to 5.'),
  'Osteo<b>c</b>lasts <b>c</b>hew bone; osteo<b>b</b>lasts <b>b</b>uild it. Myeloma favours the cells that chew.', R['mm'])
q('Laboratory findings in multiple myeloma', 'tests',
  ('The nurse is reviewing the laboratory results of a 70-year-old male client with back pain.', 'Which of the following results are consistent with multiple myeloma?'),
  [(Y, 'Calcium', 'The destroyed bone releases calcium.'),
   (Y, 'Creatinine', 'Light chains block and injure the renal tubules. Hypercalcemia adds to the injury.'),
   (Y, 'Hemoglobin', 'The anemia is usually normocytic.'),
   (Y, 'Total protein', 'The level is high because of the monoclonal antibody (M protein).'),
   (Y, 'Urine light chains', 'These are Bence Jones proteins, which are small parts of the antibody.'),
   (N, 'White blood cell count', 'The result is within the reference range. Plasma cells stay in the marrow and are rarely seen in the blood.'),
   (N, 'Platelet count', 'The result is within the reference range. Thrombocytopenia occurs in advanced disease.')],
  'The malignant clone makes <b>one antibody</b>, usually IgG or IgA. It appears as a narrow peak (M spike) on protein electrophoresis. At least 10% of the cells in the marrow are plasma cells.',
  T('mmlab', 'From the result to CRAB', ['Result', 'Letter', 'Mechanism'], [['Calcium high', 'C', 'Osteoclasts release calcium from bone'], ['Creatinine high, light chains in the urine', 'R', 'Casts of light chains block the tubules'], ['Hemoglobin low', 'A', 'Marrow is crowded; less erythropoietin'], ['Lytic lesions on the radiograph', 'B', 'Osteoclasts active, osteoblasts suppressed'], ['Total protein high, M spike', 'The cause', 'One clone makes one antibody']], 'A urine dipstick detects albumin. It can miss Bence Jones protein.')
  + MYEL('M protein and light chains: number 6.'),
  'An older adult with back pain, anemia and a high calcium level: think of myeloma before you think of muscle strain.', R['mm'],
  tabs=[labs([('Hemoglobin', 'Male: 125–170 g/L', '92 g/L'), ('White blood cell (WBC) count', '3.5–10.5 × 10⁹/L', '5.9 × 10⁹/L'), ('Platelet count', '130–380 × 10⁹/L', '188 × 10⁹/L'), ('Calcium, total', '2.12–2.52 mmol/L', '2.98 mmol/L'), ('Creatinine', 'Male: 49–93 µmol/L', '187 µmol/L'), ('Protein, total', 'Age ≥ 30 y: 65–78 g/L', '104 g/L'), ('Urine free light chains (Bence Jones protein)', 'Not detected', 'Detected')])])

# ------------------------------------------------------------------ 8
outcome('Hodgkin lymphoma')
q('Manifestations of Hodgkin lymphoma', 'manifestations',
  ('The nurse is assessing a 24-year-old client with a new diagnosis of Hodgkin lymphoma.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Painless, rubbery lymph nodes in the neck', 'This is the most common first finding. The nodes are not tender.'),
   (Y, 'Generalized pruritus without a rash', 'Cytokines cause intense pruritus, which may occur early.'),
   (Y, 'Dry cough with a mediastinal mass on the chest radiograph', 'The enlarged nodes press on the airways.'),
   (Y, 'Pain in the lymph nodes after drinking alcohol', 'This finding is rare, but it strongly suggests Hodgkin lymphoma.'),
   (Y, 'Night sweats and fever', 'Inflammatory cytokines reset the temperature.'),
   (N, 'Tender, warm lymph nodes with a sore throat', 'Tender nodes suggest an <b>infection</b>.'),
   (N, 'Lytic bone lesions with light chains in the urine', 'This suggests multiple myeloma.')],
  'Hodgkin lymphoma is a malignancy of germinal centre B cells. Its hallmark is the <b>Reed-Sternberg cell</b>. It usually starts in one group of nodes and spreads to the next group.',
  REED('The diagnosis is made on a biopsy of a lymph node.')
  + T('nodecheck', 'Reading a lymph node', ['', 'Infection', 'Lymphoma', 'Metastatic carcinoma'], [['Tenderness', 'Tender', 'Not tender', 'Not tender'], ['Consistency', 'Soft, warm', 'Rubbery', 'Hard'], ['Mobility', 'Mobile', 'Mobile, later matted', 'Fixed']], 'These are typical findings, not rules. A node that stays enlarged for weeks needs investigation.'),
  'Painless is more worrying than painful. A tender node usually means infection.', R['hl'])
q('B symptoms', 'manifestations',
  ('The nurse is taking the health history of a client with lymphoma.', 'Which of the following statements by the client describe a <b>B symptom</b>?'),
  [(Y, '“I lost 9 kg (20 lb) in 4 months, and I was not on a diet. I used to weigh 75 kg (165 lb).”', 'This is a loss of 12% of body weight. The criterion is an unintentional loss of more than 10% in 6 months.'),
   (Y, '“I change my pyjamas every night because they are soaked.”', 'Night sweats are a B symptom when they are drenching.'),
   (Y, '“My temperature has been above 38° C several times, and I do not have an infection.”', 'Unexplained fever above 38° C is a B symptom.'),
   (N, '“My skin is very itchy.”', 'Pruritus is common in Hodgkin lymphoma, but it is not one of the three B symptoms.'),
   (N, '“I have no energy.”', 'Fatigue is common but nonspecific. It is not part of the definition.'),
   (N, '“The lump in my neck does not hurt.”', 'This describes lymphadenopathy, a local finding.')],
  'B symptoms are <b>fever, drenching night sweats and weight loss</b>. They indicate more extensive disease and a less favourable prognosis. The stage receives the letter <b>B</b> if one or more are present and the letter A if they are absent.',
  M('bsym', 'The three B symptoms: fever, night sweats, weight loss', [('F', 'Fever', 'Above 38° C, without infection'), ('N', 'Night sweats', 'Drenching: the clothes or sheets must be changed'), ('W', 'Weight loss', 'More than 10% in 6 months, unintentional')], 'The letter B is a label for the stage. It does not stand for B cells.', 'amber'),
  'There are only three B symptoms. Check the details: above 38° C, drenching, more than 10% in 6 months.', R['hl'])
q('Etiology and pathogenesis of Hodgkin lymphoma', 'etiology',
  ('The student nurse is studying the etiology and pathogenesis of Hodgkin lymphoma.', 'Which of the following statements are correct?'),
  [(Y, 'The incidence has two peaks, in young adults and in older adults.', 'The first peak is between 15 and 40 years. The second is after 60 years.'),
   (Y, 'Previous infection with the Epstein-Barr virus is a risk factor.', 'The virus is found in the malignant cells in up to half of cases.'),
   (Y, 'HIV infection increases the risk.', 'Reduced immunity allows virus-infected B cells to multiply.'),
   (Y, 'The Reed-Sternberg cell is a malignant B cell with two nuclei.', 'Most of the other cells in the node are reactive and not malignant.'),
   (Y, 'The disease usually spreads to the adjacent group of lymph nodes.', 'The spread is contiguous and therefore predictable.'),
   (N, 'The disease arises from plasma cells in the bone marrow.', 'This describes multiple myeloma.'),
   (N, 'The disease can be passed on by close contact.', 'Lymphoma is not contagious.')],
  'Most people who have had the Epstein-Barr virus never develop lymphoma. <b>No specific primary prevention</b> exists for most clients, but prevention of HIV reduces the risk. Smoking is also associated with Hodgkin lymphoma.',
  NODES('Hodgkin lymphoma, left: one group of nodes and then the next.') + REED('The malignant cell is often only about 1% of the cells in the node.'),
  'Young adult + painless node + adjacent spread + Reed-Sternberg cell = Hodgkin.', R['hl'])
q('Compression by a mediastinal mass', 'manifestations',
  ('The nurse is caring for a client with lymphoma and a large mediastinal mass.', 'Which of the following findings suggest compression of the <b>superior vena cava</b>?'),
  [(Y, 'Edema of the face and neck', 'Blood from the head cannot drain into the right atrium.'),
   (Y, 'Edema of both arms', 'The veins of the arms also drain into the superior vena cava.'),
   (Y, 'Distended veins over the neck and chest wall', 'The blood uses collateral veins to pass the blockage.'),
   (Y, 'Headache that is worse when the client bends forward', 'Venous congestion raises the pressure in the cerebral veins.'),
   (N, 'Pitting edema of both ankles', 'The legs drain into the <b>inferior</b> vena cava. Bilateral ankle edema suggests heart failure or a low albumin level.'),
   (N, 'Jaundice', 'This suggests compression of the bile duct by abdominal nodes.'),
   (N, 'Unilateral calf swelling', 'This suggests deep vein thrombosis or blocked lymph vessels of the leg.')],
  'Superior vena cava syndrome is an <b>oncologic emergency</b> when the airway or the brain is affected. It occurs in both types of lymphoma and in lung cancer.',
  F('svc', 'Enlarged mediastinal lymph nodes that compress the superior vena cava and the bronchi, above the heart', 'The congestion is above the level of the mass.')
  + T('compress', 'What an enlarged node can compress', ['Structure', 'Finding'], [['Superior vena cava', 'Edema of the face, neck and arms, distended chest veins'], ['Trachea or bronchus', 'Cough, dyspnea, wheeze or stridor'], ['Recurrent laryngeal nerve', 'Hoarseness'], ['Bile duct', 'Jaundice'], ['Ureter', 'Hydronephrosis, flank pain'], ['Spinal cord', 'Back pain, leg weakness, loss of bladder control']]),
  'Name the area that drains into the vein. Superior = head, neck and arms. Inferior = abdomen and legs.', R['hl'])

# ------------------------------------------------------------------ 9
outcome('Non-Hodgkin lymphoma')
q('Manifestations of non-Hodgkin lymphoma', 'manifestations',
  ('The nurse is assessing a 67-year-old client with non-Hodgkin lymphoma.', 'Which of the following findings would be consistent with this diagnosis?'),
  [(Y, 'Painless enlarged lymph nodes in the neck and both groins', 'Several distant groups of nodes are often involved at the time of diagnosis.'),
   (Y, 'Abdominal pain and vomiting caused by a bowel mass', 'Extranodal disease is common, especially in the gastrointestinal tract.'),
   (Y, 'Fatigue, infections and petechiae', 'The lymphoma has infiltrated the bone marrow and caused pancytopenia.'),
   (Y, 'Palpable liver and spleen', 'The malignant lymphocytes infiltrate these organs.'),
   (N, 'Reed-Sternberg cells in the biopsy', 'This is the hallmark of <b>Hodgkin</b> lymphoma.'),
   (N, 'Auer rods in the blood smear', 'This is a finding of AML.'),
   (N, 'Ruddy face with a very high hematocrit', 'This suggests polycythemia vera.')],
  'Non-Hodgkin lymphoma is a <b>group of many cancers</b> of B cells (about 85%), T cells or natural killer cells. It is often widespread when it is found. B symptoms are less common than in Hodgkin lymphoma and suggest an aggressive type.',
  NODES('Non-Hodgkin lymphoma, right: distant groups and the bowel.')
  + T('nhltypes', 'Indolent or aggressive?', ['', 'Indolent', 'Aggressive'], [['Growth', 'Slow, over months to years', 'Fast, over weeks'], ['Example', 'Follicular lymphoma', 'Diffuse large B-cell lymphoma; Burkitt lymphoma (very aggressive)'], ['Typical finding', 'Nodes that come and go, few symptoms', 'Rapidly growing mass, B symptoms']]),
  'Widespread, several groups of nodes, or an organ outside the nodes: think of non-Hodgkin.', R['nhl'])
q('Risk factors for non-Hodgkin lymphoma', 'etiology',
  ('The nurse is reviewing the health history of several clients.', 'Which of the following are risk factors for non-Hodgkin lymphoma?'),
  [(Y, 'HIV infection', 'Non-Hodgkin lymphoma is one of the most common cancers in people with HIV.'),
   (Y, 'Immunosuppression after a kidney transplant', 'T cells no longer control B cells that carry the Epstein-Barr virus.'),
   (Y, 'Chronic Helicobacter pylori gastritis', 'Constant stimulation of lymphocytes can lead to lymphoma of the stomach.'),
   (Y, 'Sjögren syndrome', 'Chronic autoimmune stimulation of B cells increases the risk. Rheumatoid arthritis has the same effect.'),
   (Y, 'Older age', 'The incidence increases steadily with age.'),
   (N, 'Hemophilia A', 'This inherited lack of factor VIII does not itself cause lymphoma.'),
   (N, 'Seasonal allergic rhinitis', 'This is not an established risk factor.')],
  'Two conditions promote non-Hodgkin lymphoma: <b>immunity that is too weak</b>, as in HIV infection, and <b>lymphocytes that are stimulated for years</b>, as in chronic infection or autoimmunity.',
  T('nhlprev', 'Levels of prevention', ['Level', 'Examples'], [['Primary', 'Prevention of HIV (condoms, sterile injection equipment), hepatitis B immunization, limited exposure to pesticides'], ['Secondary', 'No population screening; testing of a node that stays enlarged for more than 4 weeks'], ['Tertiary', 'Immunizations and early recognition of infection in people with lymphoma']])
  + T('nhlinf', 'Infections linked to lymphoma', ['Organism', 'Lymphoma'], [['Epstein-Barr virus', 'Burkitt lymphoma, Hodgkin lymphoma, lymphoma after a transplant'], ['HIV', 'Aggressive B-cell lymphomas'], ['Helicobacter pylori', 'Gastric lymphoma (MALT lymphoma)'], ['Human T-lymphotropic virus 1', 'Adult T-cell leukemia-lymphoma'], ['Hepatitis C virus', 'Some B-cell lymphomas']]),
  'Ask whether the condition weakens the immune system or stimulates it for years. Both increase the risk.', R['nhl'])
q('Hodgkin and non-Hodgkin lymphoma compared', 'pathogenesis',
  ('The nurse is comparing Hodgkin lymphoma with non-Hodgkin lymphoma.', 'Which of the following statements describe <b>non-Hodgkin</b> lymphoma?'),
  [(Y, 'It is the more common of the two.', 'It occurs about 8 to 9 times as often as Hodgkin lymphoma.'),
   (Y, 'It often spreads in a non-contiguous way.', 'The malignant cells skip groups of nodes, so the spread is hard to predict.'),
   (Y, 'It may arise from B cells, T cells or natural killer cells.', 'Most cases arise from B cells.'),
   (Y, 'Extranodal sites, such as the bowel or the skin, are often involved.', 'Extranodal disease is uncommon in Hodgkin lymphoma.'),
   (N, 'The incidence has one peak in young adults and one in older adults.', 'This bimodal pattern is typical of <b>Hodgkin</b> lymphoma. Non-Hodgkin lymphoma increases with age.'),
   (N, 'The biopsy shows Reed-Sternberg cells.', 'These cells define Hodgkin lymphoma.'),
   (N, 'It usually starts in one group of nodes above the diaphragm and spreads in order.', 'This describes Hodgkin lymphoma.')],
  'The word “Hodgkin” describes <b>one pattern</b>: one marker cell, one starting region and orderly spread. “Non-Hodgkin” contains all the other lymphomas, so it is varied and unpredictable.',
  T('hlnhl', 'Hodgkin or non-Hodgkin?', ['', 'Hodgkin', 'Non-Hodgkin'], [['Marker cell', 'Reed-Sternberg cell', 'None'], ['Age', 'Two peaks: 15 to 40 years and over 60 years', 'Increases with age'], ['Cell of origin', 'B cell', 'B cell (about 85%), T cell, natural killer cell'], ['Spread', 'Contiguous', 'Non-contiguous'], ['Extranodal disease', 'Uncommon', 'Common'], ['B symptoms', 'More common (about 40%)', 'Less common, suggest an aggressive type'], ['Extent at diagnosis', 'Often localized', 'Often widespread']])
  + NODES('Compare the order on the left with the scatter on the right.'),
  'Hodgkin = one cell, one place, one path. If the option says many, scattered or outside the nodes, choose non-Hodgkin.', R['nhl'])
write('NURS 1021', 5, 'Leukemias and Lymphomas', when='2027-01-02T01:00:00.000Z')
