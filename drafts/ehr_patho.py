"""Pathophysiology questions added to every EHR scenario (user request, Dec 2026).

Two kinds per scenario, appended by ehr_common.finish() to the checkpoint named here:
  1. Clinical manifestations: a matrix multiple-response question (NCLEX format) matching manifestations,
     findings or risk factors with the disease or condition they are associated with (each row may have
     more than one answer). Usually in the first checkpoint, or in the checkpoint of the change when the
     conditions compared are the ones that develop during the shift.
  2. Health teaching: the client (or family) asks a question, and the nurse answers it with the etiology,
     risk factors or pathogenesis of the condition (select all that apply). In the end-of-shift checkpoint.
"""

MR_STEM = ('For each clinical manifestation, specify the condition or conditions it is associated with. '
           'Each manifestation may be associated with more than one condition.')


def mr(columns, rows, explanation, header='Clinical manifestation', stem=MR_STEM):
    return {'step': 1, 'question': {
        'type': 'matrix_mr', 'preamble': '', 'stem': stem,
        'matrix': {'firstColumnHeader': header, 'columns': columns,
                   'rows': [{'text': t, 'correctIndices': list(c)} for t, c in rows]},
        'explanation': explanation}}


def teach(stem, options, explanation):
    return {'step': 4, 'question': {
        'type': 'select_all', 'preamble': '', 'stem': stem + ' <b>Select all that apply.</b>',
        'options': [{'text': t, 'correct': c} for t, c in options],
        'explanation': explanation}}


PATHO = {
    # ------------------------------------------------------------------ pneumonia
    'pneumonia-day-shift': [
        ('cj2', mr(['Bacterial pneumonia', 'Sepsis', 'Heart failure'], [
            ('Fever with a cough of thick, rust-coloured sputum', [0]),
            ('Crackles on auscultation', [0, 2]),
            ('Low blood pressure, a fast pulse and a lactate above 2 mmol/L', [1]),
            ('New confusion in an older adult', [0, 1]),
            ('Sharp chest pain on deep breathing', [0]),
            ('Distended neck veins and swollen ankles', [2]),
        ], '<b>Bacterial pneumonia:</b> bacteria fill the alveoli with fluid, white cells and blood (consolidation): fever, a productive cough (rust-coloured with pneumococcus), crackles, and sharp pleuritic pain when the inflamed pleura rubs on breathing. In older adults, new confusion may be the first or only sign.<br><br><b>Sepsis:</b> the body’s response to the infection injures its own tissues: the vessels dilate and leak, so the blood pressure falls and the pulse rises; poorly perfused tissue makes lactate; the brain is poorly perfused (new confusion).<br><br><b>Heart failure:</b> the heart cannot move the blood forward, so it backs up into the lungs (crackles, shortness of breath) and the veins (distended neck veins, ankle edema). Crackles alone do not tell infection from fluid; the nurse looks at the whole picture, which is why fluid boluses are given with the lungs checked during and after.')),
        ('cj4', teach('Before discharge teaching, the client asks, “Why did I get pneumonia, and how do I keep from getting it again?” Which statements should the nurse include in the response?', [
            ('“Pneumonia happens when germs reach the air sacs of the lungs faster than the lungs can clear them.”', True),
            ('“Pneumonia is caused by going out in the cold with wet hair.”', False),
            ('“High blood glucose weakens the white cells that fight infection, so keeping your diabetes in range helps protect you.”', True),
            ('“Your years of smoking damaged the tiny hairs that sweep germs out of the airways, so staying smoke-free matters.”', True),
            ('“Once the antibiotics are finished, you are immune to pneumonia.”', False),
            ('“The pneumococcal vaccine and the yearly flu vaccine lower your risk.”', True),
            ('“You can stop the antibiotics as soon as the fever is gone.”', False),
        ], 'Teaching that explains <i>why</i> (the pathogenesis and the client’s own risk factors) helps the client act on it. Pneumonia develops when microorganisms reach the alveoli and overcome the lung’s defences: the cough reflex, the mucus and cilia that sweep germs out, and the white cells. This client has two risk factors that weaken those defences: diabetes (high glucose impairs white cell function) and a 30 pack-year smoking history (damaged cilia). Age over 65 is a third. Vaccines (pneumococcal, influenza) prevent the most common causes, and the client’s pneumococcal vaccine status is unknown.<br><br>Cold or wet hair does not cause pneumonia. One episode does not give immunity. Stopping antibiotics early lets the infection return and encourages resistant bacteria.')),
    ],
    # ------------------------------------------------------------------ hemophilia
    'hemophilia-iliopsoas-bleed': [
        ('cj1', mr(['Hemophilia A', 'von Willebrand disease', 'Immune thrombocytopenia'], [
            ('Bleeding into joints and deep muscles', [0]),
            ('Petechiae and purpura', [2]),
            ('Bleeding from the gums and nose, and heavy menstrual periods', [1, 2]),
            ('Prolonged bleeding after surgery or a tooth extraction', [0, 1, 2]),
            ('A normal platelet count', [0, 1]),
            ('A low platelet count', [2]),
        ], '<b>Hemophilia A:</b> factor VIII is missing, so the platelet plug forms but a firm fibrin clot does not: bleeding is deep (joints, muscles) and goes on or restarts hours later. The platelet count is normal and the aPTT is prolonged.<br><br><b>von Willebrand disease:</b> von Willebrand factor helps platelets stick to the injured vessel and carries factor VIII, so bleeding is mostly from the skin and mucous membranes (nose, gums, heavy periods); the platelet count is normal.<br><br><b>Immune thrombocytopenia:</b> antibodies destroy platelets, so the count is low and the bleeding is in the skin and mucous membranes (petechiae, purpura, gum and nose bleeds, heavy periods).<br><br>All three bleed longer after surgery or dental work, which is why the nurse asks about bleeding history before procedures.')),
        ('cj4', teach('The client’s partner asks, “We want children some day. Will they have hemophilia?” Which statements should the nurse include in the response?', [
            ('“The gene for hemophilia A is on the X chromosome.”', True),
            ('“Each of your children has a 50% chance of having severe hemophilia.”', False),
            ('“Your sons get your Y chromosome, so they will not inherit hemophilia from you.”', True),
            ('“Your daughters get your X chromosome, so all of them will be carriers.”', True),
            ('“Hemophilia is caused by low platelets, which can be fixed with platelet transfusions.”', False),
            ('“A genetic counsellor can explain the options and testing before a pregnancy.”', True),
        ], 'Hemophilia A is X-linked recessive. A father passes an X chromosome to every daughter and a Y chromosome to every son. So, if the partner is not a carrier, all daughters of a father with hemophilia are carriers (usually without severe bleeding) and no sons are affected. A carrier mother, by contrast, gives each son a 50% chance of hemophilia. The cause is too little factor VIII, not low platelets. Referral to genetic counselling is part of the nurse’s teaching.')),
    ],
    # ------------------------------------------------------------------ DIC 1: sepsis
    'dic-sepsis-cholangitis': [
        ('cj2', mr(['Acute cholangitis', 'Sepsis', 'Disseminated intravascular coagulation (DIC)'], [
            ('Fever with shaking chills', [0, 1]),
            ('Jaundice with right upper quadrant pain', [0]),
            ('Oozing from IV sites and the gums', [2]),
            ('Cool, dusky fingertips', [1, 2]),
            ('Low blood pressure with a high lactate', [1]),
            ('A low fibrinogen with a very high D-dimer', [2]),
        ], '<b>Acute cholangitis:</b> a blocked bile duct (often a stone) becomes infected: fever with chills, jaundice and right upper quadrant pain (Charcot’s triad).<br><br><b>Sepsis:</b> bacteria from the bile enter the blood; the response dilates and injures the vessels: fever and chills, low blood pressure, a high lactate, and poor perfusion of the skin (cool, mottled or dusky fingers).<br><br><b>DIC:</b> the infection switches on clotting everywhere; tiny clots block small vessels (dusky fingertips, falling urine output) while platelets and fibrinogen are used up and the clots are broken down (high D-dimer), so the client oozes from every puncture site.')),
        ('cj4', teach('The client’s daughter asks, “How can an infection make someone bleed like this?” Which statements should the nurse include in the response?', [
            ('“The infection switched on clotting in the small blood vessels all through the body.”', True),
            ('“The antibiotics thinned the blood.”', False),
            ('“The many tiny clots used up the platelets and clotting proteins, so there were not enough left to stop bleeding.”', True),
            ('“The tiny clots can also block blood flow to organs such as the kidneys, so we watch the urine closely.”', True),
            ('“This is an inherited bleeding disorder, so the family should be tested.”', False),
            ('“Draining the infected bile duct treats the cause, which lets the clotting system recover.”', True),
        ], 'The nurse explains the pathogenesis of DIC in plain words: sepsis triggers widespread clotting in small vessels (thrombosis), which consumes platelets and clotting factors (bleeding) and blocks blood flow to organs (kidney injury, dusky fingers). DIC is always caused by another condition, so treating the cause (antibiotics and ERCP to drain the duct) is what stops it; blood products support the client meanwhile. The antibiotics did not cause the bleeding, and DIC is not inherited.')),
    ],
    # ------------------------------------------------------------------ DIC 2: abruption
    'dic-placental-abruption': [
        ('cj1', mr(['Placental abruption', 'Placenta previa', 'DIC'], [
            ('Painless, bright red vaginal bleeding in the third trimester', [1]),
            ('Sudden abdominal or back pain with a firm, tender uterus', [0]),
            ('Dark red bleeding that can be hidden behind the placenta', [0]),
            ('Oozing from the incision and IV sites; blood that does not clot', [2]),
            ('A falling fibrinogen and platelet count with a rising D-dimer', [2]),
            ('Heavy bleeding that can lead to hypovolemic shock', [0, 1, 2]),
        ], '<b>Placental abruption:</b> the placenta separates early from the uterine wall; the bleeding behind it causes pain and a firm, tender uterus, and the blood can stay hidden, so shock may be worse than the visible bleeding.<br><br><b>Placenta previa:</b> the placenta lies over or near the cervix; as the cervix changes, vessels tear and bleed bright red, without pain.<br><br><b>DIC:</b> the separated placenta releases tissue factor into the mother’s blood, which sets off clotting everywhere and uses up fibrinogen and platelets: blood that does not clot and oozing from every wound. All three can bleed enough to cause hypovolemic shock.')),
        ('cj4', teach('The client asks, “Why did my placenta come away early? Could it happen again?” Which statements should the nurse include in the response?', [
            ('“High blood pressure in pregnancy can damage the blood vessels that hold the placenta to the wall of the uterus.”', True),
            ('“Having had an abruption raises the chance in a future pregnancy, so early prenatal care is important.”', True),
            ('“It cannot happen again because you had a cesarean birth.”', False),
            ('“Smoking, cocaine use and a blow to the abdomen are other known causes.”', True),
            ('“It was caused by lifting your groceries late in the pregnancy.”', False),
            ('“The bleeding behind the placenta released substances that started clotting all through your body, which used up your clotting factors.”', True),
        ], 'The client’s gestational hypertension is the main risk factor here: hypertension damages the small spiral arteries that anchor the placenta. Other risk factors are a previous abruption (the risk in a later pregnancy is clearly higher), smoking, cocaine, abdominal trauma, multiple pregnancy and sudden loss of a large amount of amniotic fluid. A cesarean does not protect a future pregnancy. Everyday lifting is not a cause, and saying so relieves guilt. Explaining how the abruption led to DIC helps the client understand the blood products and the close monitoring.')),
    ],
    # ------------------------------------------------------------------ DIC 3: post-op
    'dic-postop-bowel-surgery': [
        ('cj2', mr(['Sepsis', 'DIC', 'Hypovolemic shock'], [
            ('Fever with a high white blood cell count', [0]),
            ('A low fibrinogen with a very high D-dimer', [1]),
            ('Petechiae and oozing from the stoma and puncture sites', [1]),
            ('A fast pulse with a falling blood pressure', [0, 2]),
            ('A rising lactate', [0, 2]),
            ('Bright red drain output with a falling hemoglobin', [1, 2]),
        ], '<b>Sepsis</b> (from the peritonitis): fever and a high WBC; dilated, leaky vessels lower the blood pressure and raise the pulse; tissue that gets too little oxygen makes lactate.<br><br><b>DIC:</b> the infection and the surgery trigger clotting everywhere, using up fibrinogen and platelets (petechiae, oozing) while clots are broken down (high D-dimer); the bleeding from the surgical bed fills the drain.<br><br><b>Hypovolemic shock:</b> the blood lost into the drain lowers the circulating volume: a fast pulse, a falling blood pressure and a rising lactate. In this client sepsis, DIC and blood loss feed each other, so the nurse watches all three together.')),
        ('cj4', teach('The client asks, “Why was my heparin stopped? Won’t I get a blood clot now?” Which statements should the nurse include in the response?', [
            ('“Surgery, lying in bed and an infection all raise the risk of clots in the leg veins.”', True),
            ('“The heparin was stopped because your blood is not clotting well right now and you have been bleeding.”', True),
            ('“The heparin caused your bleeding, so you can never have it again.”', False),
            ('“Moving your feet and ankles often, and getting up as soon as it is allowed, helps blood flow in your legs.”', True),
            ('“Drinking less fluid will keep clots from forming.”', False),
            ('“Tell us right away about pain or swelling in a calf, chest pain or sudden shortness of breath.”', True),
        ], 'The three causes of venous clots (Virchow’s triad) are slow blood flow (bed rest), vessel injury (surgery) and blood that clots too easily (infection, surgery). This client has all three, yet heparin is on hold because DIC is causing bleeding: the provider weighs the two risks, and mechanical measures and early movement protect the legs meanwhile. The bleeding comes from DIC, not from an allergy to heparin, so heparin may be restarted later. Dehydration makes blood thicker, not thinner. Teaching the signs of DVT and pulmonary embolism lets the client report them early.')),
    ],
    # ------------------------------------------------------------------ DIC 4: hemolytic reaction
    'dic-hemolytic-transfusion-reaction': [
        ('cj2', mr(['Acute hemolytic reaction', 'Febrile non-hemolytic reaction', 'Allergic or anaphylactic reaction', 'Circulatory overload (TACO)'], [
            ('Fever and chills', [0, 1]),
            ('Back or flank pain with dark red urine', [0]),
            ('Hives and itching', [2]),
            ('Wheezing and swelling of the lips or throat', [2]),
            ('A falling blood pressure', [0, 2]),
            ('Crackles, a high blood pressure and distended neck veins', [3]),
        ], '<b>Acute hemolytic reaction:</b> the client’s antibodies destroy the donor red cells inside the vessels: fever and chills, back or flank pain, a feeling of doom, a falling blood pressure, and dark urine from free hemoglobin.<br><br><b>Febrile non-hemolytic reaction:</b> white cells and cytokines in the unit cause fever and chills, but the blood pressure is stable and there is no hemolysis.<br><br><b>Allergic reaction:</b> antibodies to plasma proteins release histamine: hives and itching (mild); in anaphylaxis, wheeze, swelling of the airway and a falling blood pressure.<br><br><b>TACO:</b> too much volume too fast: crackles, a high blood pressure and distended neck veins. Because fever can be the first sign of a hemolytic reaction, the nurse stops any transfusion when a reaction is suspected.')),
        ('cj4', teach('The client asks, “How could the wrong blood hurt me so badly?” Which statements should the nurse include in the response?', [
            ('“Your blood already contained antibodies against blood group A, which you do not have.”', True),
            ('“The antibodies attacked the donor red cells and broke them open inside your blood vessels.”', True),
            ('“You reacted because it was your first transfusion; a second one will be safer.”', False),
            ('“Hemoglobin released from the broken cells can injure the kidneys, which is why we measure your urine every hour.”', True),
            ('“Group O blood would have caused the same reaction.”', False),
            ('“The damage to the red cells also set off clotting through your body, which used up clotting factors.”', True),
        ], 'A group O person has naturally occurring anti-A and anti-B antibodies from early childhood, without ever being transfused. Group A cells given to this group O client were destroyed at once inside the vessels (intravascular hemolysis). Free hemoglobin and the drop in blood pressure injure the kidneys, and the cell debris triggers DIC. Group O red cells have neither A nor B antigens, so they would have been safe; and this reaction does not depend on earlier transfusions. The nurse answers honestly; the full disclosure of the error is made by the surgeon, as the chart records.')),
    ],
    # ------------------------------------------------------------------ aplastic anemia
    'aplastic-anemia-transfusion': [
        ('cj1', mr(['Aplastic anemia', 'Acute leukemia', 'Immune thrombocytopenia'], [
            ('Fatigue, pallor and shortness of breath on exertion', [0, 1]),
            ('Petechiae and bleeding gums', [0, 1, 2]),
            ('Fever and repeated infections', [0, 1]),
            ('Swollen lymph nodes, an enlarged liver and spleen, and bone pain', [1]),
            ('A low platelet count with normal red and white cell counts', [2]),
            ('An empty, fatty bone marrow on biopsy', [0]),
        ], '<b>Aplastic anemia:</b> the stem cells in the marrow fail, so the marrow is empty and fatty and all three cell lines fall: anemia (fatigue, pallor, breathlessness), neutropenia (fever, infections) and thrombocytopenia (petechiae, bleeding gums).<br><br><b>Acute leukemia:</b> the marrow is packed with abnormal blast cells that crowd out normal cells, so the same three problems appear, plus signs of leukemic cells spreading: swollen nodes, an enlarged liver and spleen, and bone pain.<br><br><b>Immune thrombocytopenia:</b> antibodies destroy platelets only, so the client bleeds but the red and white cells are normal.')),
        ('cj4', teach('The client asks, “What caused this? And why does my sibling’s marrow fix it?” Which statements should the nurse include in the response?', [
            ('“In most people no single cause is found; the immune system attacks the stem cells in the bone marrow.”', True),
            ('“It was caused by not eating enough iron.”', False),
            ('“Some medicines, chemicals such as benzene, radiation and some viruses can damage the marrow.”', True),
            ('“The transplant replaces your damaged marrow with healthy stem cells that can make all three kinds of blood cells.”', True),
            ('“Aplastic anemia spreads from person to person, so visitors must stay away.”', False),
            ('“Because your marrow makes so few white cells, an infection can become serious within hours.”', True),
        ], 'Most acquired aplastic anemia is immune-mediated: T cells attack the marrow’s stem cells; known triggers include some drugs, benzene and other chemicals, radiation and viral hepatitis. A transplant from a matched sibling gives new stem cells that make red cells, white cells and platelets, and can cure it. It is not caused by diet and is not contagious; visitors are screened for infections to protect the client, not the other way round. Linking the neutropenia to the risk of infection explains why a fever is reported at once.')),
    ],
    # ------------------------------------------------------------------ CKD anemia
    'ckd-anemia-taco': [
        ('cj1', mr(['Anemia of CKD', 'Hyperkalemia', 'Fluid volume excess'], [
            ('Pallor and feeling cold', [0]),
            ('Tiredness and muscle weakness', [0, 1]),
            ('Peaked T waves on the ECG', [1]),
            ('Crackles, ankle edema and a weight above the dry weight', [2]),
            ('Shortness of breath on exertion', [0, 2]),
            ('An irregular pulse', [1]),
        ], 'Three common problems of kidney failure, each with its own manifestations:<br><br><b>Anemia of CKD:</b> too little erythropoietin, so fewer red cells carry oxygen: pallor, cold intolerance, tiredness and breathlessness on exertion.<br><br><b>Hyperkalemia:</b> the kidneys cannot excrete potassium; potassium changes the electrical charge of muscle and heart cells: muscle weakness, peaked T waves and dangerous arrhythmias (an irregular pulse).<br><br><b>Fluid volume excess:</b> the kidneys cannot excrete water and salt: weight gain above the dry weight, edema, crackles and breathlessness. This is why a transfusion in this client is given slowly, with close watching of the lungs.')),
        ('cj4', teach('The client asks, “Why do my kidneys make me anemic, and why do I need the darbepoetin shot?” Which statements should the nurse include in the response?', [
            ('“Healthy kidneys make a hormone, erythropoietin, that tells the bone marrow to make red cells.”', True),
            ('“The dialysis machine destroys your red cells, and that is the main cause of the anemia.”', False),
            ('“Darbepoetin works like that hormone, so missing doses lets your hemoglobin fall.”', True),
            ('“The marrow also needs iron to make red cells, which is why you get iron at dialysis.”', True),
            ('“Eating more red meat will correct the anemia, so you will not need the shots.”', False),
            ('“Darbepoetin can raise your blood pressure, so it is checked before each dose.”', True),
        ], 'The kidneys sense oxygen in the blood and release erythropoietin, which stimulates red cell production; failing kidneys make too little, so the marrow slows down. Erythropoiesis-stimulating agents such as darbepoetin replace the signal, and iron is given with them because the new red cells need it (the client missed doses, and the hemoglobin fell). Dialysis causes small blood losses but is not the main cause, and diet alone cannot replace the hormone. ESAs raise the blood pressure and the risk of clots, so the blood pressure is checked before each dose and the target hemoglobin is kept moderate.')),
    ],
    # ------------------------------------------------------------------ thalassemia
    'thalassemia-transfusion-day': [
        ('cj1', mr(['Beta-thalassemia major', 'Iron overload', 'Sickle cell disease'], [
            ('Prominent cheekbones and forehead', [0]),
            ('Jaundice and gallstones', [0, 2]),
            ('Bronze-grey skin, diabetes and missed periods', [1]),
            ('Episodes of severe pain from blocked blood flow', [2]),
            ('Small, pale red cells (low MCV)', [0]),
            ('An irregular heartbeat and heart failure', [1]),
            ('Fatigue and pallor', [0, 2]),
        ], '<b>Beta-thalassemia major:</b> too few beta chains, so the red cells are small and pale and break down early (jaundice, pigment gallstones); the marrow expands to compensate, widening the facial bones.<br><br><b>Iron overload:</b> each unit of red cells adds iron the body cannot excrete; it deposits in the skin (bronze colour), the pancreas (diabetes), the pituitary (missed periods, delayed puberty) and the heart (arrhythmias, heart failure, the main cause of death). This is what chelation prevents.<br><br><b>Sickle cell disease:</b> sickled cells break down (jaundice, gallstones) and block small vessels (pain crises). Both hemoglobin disorders cause anemia with fatigue and pallor.')),
        ('cj4', teach('The client asks, “If I have children, will they have thalassemia like me?” Which statements should the nurse include in the response?', [
            ('“Thalassemia major happens when a child inherits a beta-thalassemia gene from each parent.”', True),
            ('“Each of your children has a 50% chance of thalassemia major, no matter who your partner is.”', False),
            ('“If your partner does not carry the gene, your children will be carriers but will not have thalassemia major.”', True),
            ('“Your partner can have a blood test to find out whether they carry the gene.”', True),
            ('“Thalassemia is caused by all the transfusions you have had.”', False),
            ('“Taking an iron pill will help your body make normal hemoglobin.”', False),
        ], 'Beta-thalassemia is autosomal recessive. The client has two altered beta genes and passes one to every child. With a partner who is not a carrier, every child is a carrier (thalassemia trait: mild or no anemia); with a carrier partner, each child has a 50% chance of thalassemia major. A blood test (CBC and hemoglobin electrophoresis) shows whether a partner carries the gene, and genetic counselling helps the couple plan. Transfusions treat the disease and do not cause it; iron does not help and adds to the iron overload.')),
    ],
    # ------------------------------------------------------------------ iron deficiency
    'iron-deficiency-gi-bleed': [
        ('cj1', mr(['Iron deficiency anemia', 'Peptic ulcer disease', 'Hypovolemic shock'], [
            ('Spoon-shaped nails, cracks at the corners of the mouth, craving ice', [0]),
            ('Burning upper abdominal pain', [1]),
            ('Black, tarry stools', [1]),
            ('Dizziness on standing', [0, 2]),
            ('Cool, clammy skin with a fast pulse and a low blood pressure', [2]),
            ('Fatigue and pallor', [0, 2]),
        ], '<b>Iron deficiency anemia:</b> without iron, rapidly growing tissues suffer (spoon-shaped nails, cracks at the mouth corners, a sore tongue, pica); fewer, smaller red cells cause fatigue, pallor and dizziness on standing.<br><br><b>Peptic ulcer disease:</b> acid erodes the stomach or duodenal lining: burning upper abdominal pain; when the ulcer bleeds, blood digested on its way through the bowel makes black, tarry stools (melena).<br><br><b>Hypovolemic shock:</b> a large, fast blood loss lowers the circulating volume; the body constricts the skin vessels and speeds the heart: cool, clammy, pale skin, a fast pulse, a low blood pressure and dizziness on standing.')),
        ('cj4', teach('The client asks, “How did the naproxen give me an ulcer, and why am I so low in iron?” Which statements should the nurse include in the response?', [
            ('“Naproxen blocks prostaglandins, which protect the stomach lining with mucus and good blood flow.”', True),
            ('“Ulcers are mainly caused by stress and spicy food.”', False),
            ('“Taking naproxen with aspirin, being over 65 and taking it for a long time all raise the risk.”', True),
            ('“The ulcer bled slowly for months, and each loss of blood took iron with it until your stores ran out.”', True),
            ('“Now that the ulcer is clipped, the naproxen is safe to restart.”', False),
            ('“A bacterium, H. pylori, is another common cause of ulcers, and it can be treated.”', True),
        ], 'NSAIDs inhibit COX-1, which makes the prostaglandins that keep the stomach lining protected (mucus, bicarbonate and blood flow), so acid can erode it. Risk rises with age over 65, combined NSAIDs and aspirin, long use, high doses, and anticoagulants or steroids. H. pylori infection is the other major cause. Most iron in the body is in the red cells, so slow, hidden blood loss empties the iron stores before the anemia shows. Stress and spicy food can worsen symptoms but are not the cause. NSAIDs are avoided for good after an NSAID ulcer.')),
    ],
    # ------------------------------------------------------------------ megaloblastic
    'megaloblastic-anemia-alcohol': [
        ('cj2', mr(['Folate deficiency', 'Vitamin B12 deficiency', 'Wernicke encephalopathy'], [
            ('Large red cells (MCV above 100 fL)', [0, 1]),
            ('A smooth, sore, red tongue', [0, 1]),
            ('A raised methylmalonic acid level', [1]),
            ('Confusion, nystagmus and an unsteady, wide-based gait together', [2]),
            ('A raised homocysteine level', [0, 1]),
            ('Common with heavy alcohol use and a poor diet', [0, 2]),
            ('Caused by a lack of intrinsic factor (pernicious anemia)', [1]),
        ], '<b>Folate and B12 deficiency</b> both stop DNA synthesis in dividing cells: large red cells and a smooth, sore tongue. Both raise homocysteine; only B12 deficiency raises methylmalonic acid, because B12 alone is needed to convert it. Folate deficiency is common with alcohol use and a poor diet; B12 deficiency comes mainly from poor absorption (pernicious anemia, with no intrinsic factor; stomach or bowel surgery; metformin), and it also damages nerves.<br><br><b>Wernicke encephalopathy:</b> a lack of thiamine (common with heavy alcohol use and a poor diet) starves brain cells of energy: confusion, eye movement problems and ataxia.')),
        ('cj4', teach('With the client’s permission, the brother joins the teaching and asks, “Why does drinking cause all this?” Which statements should the nurse include in the response?', [
            ('“Alcohol reduces how much folate the gut absorbs and the liver stores.”', True),
            ('“Heavy drinking often replaces meals, so less folate from green vegetables, legumes and fortified grains is eaten.”', True),
            ('“The anemia will go away on its own once the drinking stops, without vitamins.”', False),
            ('“The brain needs thiamine to use glucose for energy; without it brain cells are damaged.”', True),
            ('“Eating too many leafy greens caused the vitamin shortage.”', False),
            ('“Stopping alcohol and eating foods rich in folate help keep it from coming back.”', True),
        ], 'Alcohol lowers folate absorption, storage and use, and heavy drinkers often eat poorly, so folate deficiency develops within months. Thiamine is a coenzyme the brain needs to turn glucose into energy; without it, brain cells in the areas controlling memory, eye movements and balance are damaged (Wernicke encephalopathy). Supplements correct the deficiency faster than diet alone, and the anemia does not correct itself without them. Leafy greens are a source of folate, not a cause of deficiency. Prevention means stopping or reducing alcohol and eating folate-rich foods, and the nurse links the teaching to support for the alcohol use disorder.')),
    ],
    # ------------------------------------------------------------------ sickle cell
    'sickle-cell-aplastic-crisis': [
        ('cj1', mr(['Vaso-occlusive crisis', 'Acute chest syndrome', 'Aplastic crisis'], [
            ('Severe pain in the back, arms and legs', [0]),
            ('Fever, chest pain, a low SpO₂ and a new infiltrate on the chest X-ray', [1]),
            ('A sudden fall in hemoglobin with reticulocytes near zero', [2]),
            ('Can be triggered by an infection', [0, 1, 2]),
            ('Shortness of breath', [1, 2]),
            ('Fatigue, pallor and a fast heart rate', [2]),
        ], '<b>Vaso-occlusive crisis:</b> sickled cells block small vessels, so tissue downstream is starved of oxygen: severe pain, often in the back, limbs and chest; triggered by infection, dehydration, cold or stress.<br><br><b>Acute chest syndrome:</b> sickling in the lung vessels (often after infection, fat embolism from bone, or shallow breathing from pain): fever, chest pain, hypoxemia, shortness of breath and a new infiltrate. It is a leading cause of death, which is why incentive spirometry is used.<br><br><b>Aplastic crisis:</b> an infection, usually parvovirus B19, stops red cell production; red cells that live only 10–20 days are not replaced: a sudden fall in hemoglobin with almost no reticulocytes, fatigue, pallor, a fast heart rate and breathlessness on exertion.')),
        ('cj4', teach('The client asks, “How did my child’s rash make me this sick?” Which statements should the nurse include in the response?', [
            ('“The virus that caused the rash infects the cells in your marrow that make red cells and stops them for about a week.”', True),
            ('“Your red cells live only 10 to 20 days instead of 120, so a week without new cells drops your hemoglobin quickly.”', True),
            ('“The rash means you are now allergic to your child.”', False),
            ('“The virus spreads by droplets from coughs and sneezes, so the precautions protect others, especially anyone who is pregnant.”', True),
            ('“This crisis happened because the hydroxyurea was put on hold.”', False),
            ('“Once your hemoglobin recovers, your marrow will start making red cells again.”', True),
        ], 'Parvovirus B19 (fifth disease, “slapped cheek” in children) infects red cell precursors in the marrow and stops production for about 7–10 days. In most people this goes unnoticed, but with sickle cell disease the red cells survive only 10–20 days, so the hemoglobin falls fast. The infection usually resolves and production restarts; reticulocytes rise first. It spreads by respiratory droplets, and infection in pregnancy can cause fetal anemia, hence the precautions and the advice to the pregnant sister. Hydroxyurea was held because it also suppresses the marrow; holding it did not cause the crisis.')),
    ],
    # ------------------------------------------------------------------ HDN (ABO)
    'hdn-abo-phototherapy': [
        ('cj1', mr(['ABO hemolytic disease', 'Rh hemolytic disease', 'Physiologic jaundice'], [
            ('Jaundice within the first 24 hours of life', [0, 1]),
            ('A positive direct antiglobulin (Coombs) test', [0, 1]),
            ('Can affect a first baby', [0, 2]),
            ('Severe anemia, an enlarged liver and spleen, and generalized swelling (hydrops)', [1]),
            ('Jaundice that appears on day 2 or 3 in a well, feeding newborn', [2]),
            ('Prevented by giving Rh immune globulin to the mother', [1]),
        ], '<b>ABO hemolytic disease:</b> a group O mother has anti-A and anti-B IgG that cross the placenta, so it can affect a first baby; the newborn’s red cells are coated with antibody (positive DAT) and destroyed, causing early jaundice (first 24 hours), usually with mild anemia.<br><br><b>Rh hemolytic disease:</b> an Rh-negative mother makes anti-D after exposure to Rh-positive blood (usually an earlier pregnancy), so first babies are rarely affected; the hemolysis can be severe (anemia, enlarged liver and spleen, hydrops). Rh immune globulin prevents the mother from making anti-D.<br><br><b>Physiologic jaundice:</b> every newborn breaks down fetal red cells and has an immature liver, so the bilirubin rises after 24 hours in a well baby; the DAT is negative.')),
        ('cj4', teach('The mother asks, “Did I do something wrong? Will this happen to my next baby?” Which statements should the nurse include in the response?', [
            ('“Your blood group O has antibodies against group A, and some crossed the placenta and broke down your baby’s red cells.”', True),
            ('“When red cells break down, they release bilirubin, which makes the skin yellow.”', True),
            ('“Nothing you did during the pregnancy caused this.”', True),
            ('“An Rh immune globulin shot will prevent it in your next pregnancy.”', False),
            ('“It can happen again if your next baby is group A or B, so tell your care team about this baby.”', True),
            ('“Breastfeeding caused the jaundice, so it is best to stop.”', False),
        ], 'Explaining the cause in plain words relieves guilt and helps the parents understand the treatment: maternal anti-A antibodies crossed the placenta, the coated red cells were destroyed, and the released bilirubin is more than the newborn liver can clear, so it builds up in the skin (and, at very high levels, the brain). Nothing the mother did caused it. It can recur in a later baby with group A or B blood, so the next newborn’s bilirubin is watched closely. Rh immune globulin prevents only Rh disease. Frequent breastfeeding helps the newborn pass bilirubin in the stool and should continue.')),
    ],
}
