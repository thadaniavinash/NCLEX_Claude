"""NURS 1017 Unit 3: professional charting (user request, 26 Dec 2026; see charting_fixes.py).

Clinical facts, times and answer keys are unchanged. Run once, on the bank as it was before the patch:
python3 drafts/build_1017_unit3_charting_fixes.py  ->  drafts/1017_unit3_charting_patch.json
"""
from charting_fixes import Fixer, sec

F = Fixer()
SPO2 = "SpO<sub>2</sub>"

# ------------------------------------------------------------------ Case Study 1 (Down syndrome)
C = "case_1782370000001"
F.notes_tab(C, None, [
    (0, "0100", "The newborn was admitted from labor and delivery on day of life 1 for monitoring during the transition period. The "
     "birth history and physical assessment were completed. The pediatric hospitalist was notified of the findings."),
    (1, "1200", "The newborn remains stable on room air on day of life 1. Pre- and post-ductal " + SPO2 + " remain 95% to 97%. "
     "The newborn took 20 mL of expressed breast milk from a specialty (Haberman) feeder and needed frequent rest periods because "
     "of a weak suck and tongue protrusion. There was no emesis or coughing during the feeding. The cardiac murmur is unchanged. "
     "The mother expresses grief and anxiety about the preliminary diagnosis of Down syndrome and asks how sex chromosome "
     "disorders differ from autosomal disorders."),
    (2, "1400 (DOL 1)", "The newborn was placed at the mother's breast for a feeding and was unable to maintain suction for longer "
     "than 30 seconds before falling asleep. During the feeding, the respiratory rate increased from 48 to 68 breaths/min, with "
     "mild subcostal retractions and nasal flaring. Pre-ductal " + SPO2 + " decreased briefly to 92% on room air and returned to "
     "95% when the feeding was paused and the newborn was held upright. Breath sounds are clear bilaterally, without crackles or "
     "wheezes. The liver edge is palpable 1.5 cm below the right costal margin, which is unchanged from baseline."),
    (3, "1600 (DOL 1)", "A lactation and feeding assessment was completed. The newborn has a weak non-nutritive suck on a pacifier. "
     "When a bottle of expressed breast milk was offered, the protruding tongue pushed the nipple outward. With jaw and chin "
     "support in an elevated side-lying position, the newborn took 25 mL over 20 minutes. The respiratory rate remained stable at "
     "50 breaths/min, and " + SPO2 + " was 96%. The parents observed the feeding and stated that they were relieved to learn "
     "effective feeding strategies."),
    (4, "0800 (DOL 2)", "The newborn has voided 4 times and passed 2 meconium stools over the past 24 hours. Today's weight is "
     "3,060 g, a loss of 60 g (1.9% of birth weight), which is within the expected newborn range of 7% to 10% or less. The newborn "
     "is taking 30 to 35 mL of fortified expressed breast milk every 3 hours from the specialty feeder without cyanosis or choking. "
     "The apical pulse is regular at 142 beats/min, and the grade 3/6 murmur persists. Respirations are unlabored at 48 "
     "breaths/min. The mother demonstrates the correct jaw-support technique during feedings."),
    (5, "1100 (DOL 3)", "Discharge teaching was completed with both parents. The parents demonstrated correct bottle feeding with the "
     "specialty nipple and the newborn's head elevated. The newborn took 45 mL without choking or desaturation. The parents "
     "described the signs of heart failure that they need to report promptly: sweating during feedings, fast breathing, grunting, "
     "and poor weight gain. Written information about the local Down syndrome association and early childhood intervention services "
     "was provided. Appointments were confirmed for newborn follow-up in 48 hours and pediatric cardiology in 14 days. Vital signs "
     "are stable on room air."),
], [("hx_nn_1", "Birth History", [
    sec("Mother", "The mother is 41 years old and has had three pregnancies and three births (G3P3)."),
    sec("Pregnancy", "A prenatal ultrasound at 20 weeks showed a thickened nuchal fold. The parents declined diagnostic "
        "amniocentesis."),
    sec("Birth measurements", "Birth weight is 3,120 g (40th percentile), length is 48 cm (35th percentile), and head circumference "
        "is 32 cm (10th percentile)."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Neuromuscular", "The newborn is awake. Marked generalized muscular hypotonia is present, with little resistance to passive "
        "extension of the elbows and knees."),
    sec("Head and face", "The head is short, with a flattened occiput (brachycephaly). The nasal bridge is flat. The eyes slant "
        "upward and have prominent epicanthal folds. The ears are small and low-set."),
    sec("Mouth and feeding", "The tongue protrudes and pushes against the nipple. The newborn had difficulty latching during the "
        "first bottle-feeding attempt."),
    sec("Hands", "The fingers are short and broad. There is a single continuous transverse crease across both palms."),
    sec("Cardiovascular", "A grade 3/6 harsh pansystolic murmur is heard at the lower left sternal border, without a heave. "
        "Peripheral pulses are 2+ bilaterally. Acrocyanosis is present in the extremities, and the trunk and lips are pink."),
])])
F.swap(C, [
    ("nursing interventions for the newborn and his parents", "nursing interventions for the newborn and the parents"),
])
F.notes[C] = ("The long 0100 note is now a short note plus Birth History and Physical Assessment tabs (on every screen); the other "
              "notes are in full sentences. The 1400 note said that SpO₂ fell to 91%, but the Vital Signs table shows 92%; the note "
              "now says 92%.")

# ------------------------------------------------------------------ Case Study 2 (preconception genetic counselling)
C = "case_1782370000002"
F.notes_tab(C, None, [
    (0, "0900", "The client and the client's partner arrived for preconception genetic risk assessment. The family history and "
     "physical assessment were completed. The couple requests genetic carrier screening and counseling about inheritance before "
     "conceiving."),
    (1, "1030", "The carrier screening results were received. The partner is a carrier of cystic fibrosis (heterozygous for the "
     "ΔF508 mutation; genotype Cc) and a carrier of hemophilia A (heterozygous, X<sup>H</sup>X<sup>h</sup>). The client is also a "
     "carrier of cystic fibrosis (heterozygous for the ΔF508 mutation; genotype Cc). The client's echocardiogram shows dilation of "
     "the aortic root (4.4 cm, Z-score +3.4) with mild aortic regurgitation, consistent with clinical Marfan syndrome. Targeted "
     "FBN1 sequencing is pending. The nurse is preparing to explain Punnett square probabilities and recurrence risks to the "
     "couple."),
    (2, "1115", "The nurse reviewed Punnett square diagrams with the couple. The couple asked, “If our first baby is born with "
     "cystic fibrosis, does that mean our next three children are guaranteed to be healthy?” The nurse explained that the 25% risk "
     "applies independently to every pregnancy. The couple also asked how being a healthy carrier of a recessive gene differs from "
     "having a dominant gene, as in Marfan syndrome. The client is very concerned about the aortic root dilation and the risk of "
     "sudden death."),
    (3, "1300", "The cardiology service was contacted about the client's echocardiogram findings. The congenital cardiology team "
     "scheduled an urgent outpatient consultation for tomorrow morning to start a beta-blocker or angiotensin receptor blocker and "
     "to arrange CT angiography of the thoracic and abdominal aorta. The couple states that they did not know that Marfan syndrome "
     "affects the cardiovascular system. The nurse reviewed activity safety guidelines and discussed preconception options with the "
     "couple."),
    (4, "1430", "Discharge counseling was completed. The client received a written emergency action plan for aortic symptoms. An "
     "ophthalmology consultation was confirmed for a slit-lamp examination of the position of the lenses. The partner received "
     "brochures about the timing of prenatal screening and the early signs of cystic fibrosis and hemophilia in infants. The couple "
     "described the genetic mechanisms accurately and thanked the nurse for the clear explanations."),
    (5, "1530", "The final review was completed. The client and the partner accurately described the probability of passing on each "
     "disorder. The couple has decided to consult a reproductive endocrinologist about in vitro fertilization with "
     "preimplantation genetic diagnosis, while the client begins treatment for Marfan syndrome with cardiology. A follow-up "
     "genetics appointment was booked in 6 weeks to review the full FBN1 gene sequencing and to discuss testing of the client's "
     "siblings."),
], [("hx_nn_1", "Family History", [
    sec("Partner (27-year-old female)", "The partner is healthy and has never been pregnant. The partner's biological brother (24 "
        "years old) has severe hemophilia A (factor VIII deficiency), with frequent hemarthrosis that requires recombinant factor "
        "replacement. The partner's mother has never had bleeding symptoms. A maternal first cousin has cystic fibrosis."),
    sec("Client (29-year-old male)", "A paternal first cousin has cystic fibrosis. The client's father died suddenly at age 38 from "
        "a ruptured thoracic aortic aneurysm. The father was 196 cm (6 ft 5 in) tall and had severe scoliosis."),
]), ("pa_nn_1", "Physical Assessment (the client)", [
    sec("General", "The client is 198 cm (6 ft 6 in) tall and weighs 77 kg (170 lb). BMI is 19.6 kg/m²."),
    sec("Musculoskeletal", "The fingers are long and slender (arachnodactyly). The chest is sunken (pectus excavatum). The joints "
        "are hypermobile bilaterally."),
    sec("Cardiovascular", "A soft, high-pitched, grade 2/6 decrescendo diastolic murmur is heard best at the right second "
        "intercostal space. The client reports no chest pain, palpitations, or dyspnea, and has never had an echocardiogram."),
])])
F.swap(C, [
    ("is conducting an intake assessment for the partner (27 years old) and the client (29 years old), who are planning their first "
     "pregnancy.", "is completing an intake assessment for the client, a 29-year-old male, and the client's partner, a 27-year-old "
     "female. The couple is planning a first pregnancy."),
    ("198 cm (6'6\") / 77 kg", "198 cm (6 ft 6 in) / 77 kg (170 lb)"),
    ("Educate the partner that if she conceives a male fetus, early newborn screening",
     "Teach the partner that, if the fetus is male, early newborn screening"),
    ("placing him at risk for fatal", "placing the client at risk for fatal"),
    ("if he develops sudden, severe tearing chest, back, or neck pain", "for sudden, severe, tearing chest, back, or neck pain"),
    ("when the partner states that her future daughters", "when the partner states that any future daughters"),
    ("will never inherit the defective factor VIII gene from her", "will never inherit the defective factor VIII gene from their "
     "mother"),
])
F.notes[C] = ("The long 0900 note is now a short note plus Family History and Physical Assessment tabs (on every screen); the other "
              "notes are in full sentences. Heights are written “198 cm (6 ft 6 in)”, and the client's weight also shows pounds. The "
              "questions no longer use he/she for the client or the partner. “Pediatric/adult congenital cardiology team” is now "
              "“congenital cardiology team”.")

# ------------------------------------------------------------------ Case Study 3 (alcohol, CMV, cleft lip)
C = "case_1782370000003"
F.notes_tab(C, None, [
    (0, "0630", "The newborn was admitted to the special care nursery after a spontaneous vaginal delivery at 37 weeks and 1 day of "
     "gestation. The birth history and physical assessment were completed. The pediatrician was notified of the findings."),
    (1, "0900", "The newborn remains under a radiant warmer. Glucose gel 40% was given orally for a blood glucose of 2.4 mmol/L, and "
     "the repeat blood glucose at 0730 was 2.9 mmol/L. The newborn was fed with a specialty (Pigeon) cleft feeder and took 15 mL "
     "slowly over 25 minutes. The newborn rested often, and milk leaked from the left side of the mouth because of the cleft lip. "
     "The newborn is very jittery and startles strongly in response to sound. The mother is at the bedside and is tearful. The "
     "mother states, “I had no idea I was pregnant for the first two months. Did I cause all of this?” The nurse listened and "
     "provided nonjudgmental emotional support."),
    (2, "1100", "The newborn has frequent tremors and is irritable when handled. The axillary temperature is stable at 36.6° C under "
     "the warmer. The platelet count is 68 × 10<sup>9</sup>/L. The petechial rash is being monitored closely, and there is no "
     "bleeding from the mucous membranes or the umbilical cord. The automated auditory brainstem response (AABR) hearing screen was "
     "completed at the bedside, and the result was “refer” (not passed) in both ears. The pediatric infectious disease team started "
     "IV ganciclovir for symptomatic congenital CMV infection. A cleft lip feeding specialist was consulted."),
    (3, "1300", "The newborn was fed with a squeezable bottle while the mother was present. The newborn was held upright at 60 "
     "degrees with the head supported, and the cheeks were held gently forward to help the lips close. The bottle was squeezed "
     "lightly in time with the newborn's sucking. The newborn took 28 mL over 20 minutes without coughing or nasal regurgitation, "
     "and was burped twice, with small amounts of milk brought up. The mother soothed and swaddled the newborn gently and made eye "
     "contact, and the nurse praised the mother's technique."),
    (4, "0800 (DOL 2)", "The newborn is resting comfortably in a quiet room in the nursery. IV ganciclovir was infused over 1 hour "
     "through a peripheral IV in the right forearm, without extravasation or redness. The morning platelet count is 72 × "
     "10<sup>9</sup>/L, and there are no new petechiae. The newborn is taking 30 to 35 mL per feeding from the specialty cleft "
     "bottle. Today's weight is 2,120 g, a loss of 30 g (1.4%), which is within the expected range. The mother is staying at the "
     "bedside, learning infant cues, and providing skin-to-skin care when the newborn is calm and alert."),
    (5, "1400 (DOL 3)", "Discharge teaching was completed with the mother. The mother demonstrated the correct feeding and burping "
     "technique with the specialty cleft bottle, and the newborn took 40 mL with minimal fatigue and no nasal regurgitation. The "
     "mother stated that no amount of alcohol is known to be safe during pregnancy, and discussed ways to avoid alcohol and other "
     "substances and to obtain primary health care for future pregnancies. The nurse reviewed safe handling of cat litter (having "
     "another person clean the litter box, or wearing gloves and washing the hands) and cooking meat thoroughly. Written referrals "
     "were provided for early childhood intervention, pediatric infectious disease (follow-up of oral valganciclovir therapy), the "
     "craniofacial and plastic surgery clinic, and audiology for a repeat diagnostic auditory brainstem response test. Vital signs "
     "are stable on room air."),
], [("hx_nn_1", "Birth History", [
    sec("Birth", "Apgar scores were 6 at 1 minute and 8 at 5 minutes. Birth weight is 2,150 g (&lt; 5th percentile; small for "
        "gestational age), length is 44 cm (&lt; 5th percentile), and head circumference is 29.5 cm (&lt; 3rd percentile)."),
    sec("Prenatal care", "Prenatal care began late, at 24 weeks of gestation."),
    sec("Alcohol and cannabis", "The mother reports drinking 3 to 4 alcoholic beverages several evenings per week and occasionally "
        "smoking cannabis during the first 8 to 10 weeks of gestation, before knowing about the pregnancy."),
    sec("Exposure to cats", "The mother adopted a rescue kitten and cleaned the litter box without gloves during early pregnancy."),
]), ("pa_nn_1", "Physical Assessment", [
    sec("Neurological", "The newborn is irritable and tremulous and has a high-pitched cry."),
    sec("Head and face", "Microcephaly is present. The palpebral fissures are short, and the midface is flat. The philtrum is long "
        "and smooth, without ridges, and the vermilion border of the upper lip is thin."),
    sec("Mouth", "There is a cleft of the left upper lip that extends to the left nostril sill. The hard palate is intact."),
    sec("Abdomen", "The liver edge is firm and palpable 3.0 cm below the right costal margin. The spleen tip is palpable 2.0 cm "
        "below the left costal margin."),
    sec("Skin", "Multiple scattered, non-blanching, violet-colored petechiae and purpuric macules (a “blueberry muffin” appearance) "
        "are present on the trunk and face."),
])])
F.swap(C, [
    ("is admitting the newborn, a male newborn born at 37 weeks and 1 day gestation to a 23-year-old mother.",
     "is admitting a male newborn who was born at 37 weeks and 1 day of gestation to a 23-year-old mother."),
    ("for the newborn and his mother", "for the newborn and the mother"),
])
F.notes[C] = ("The long 0630 note is now a short note plus Birth History and Physical Assessment tabs (on every screen); the other "
              "notes are in full sentences. “Marijuana” is now “cannabis”. “Learning infant cues” was kept (clinical wording).")

# ------------------------------------------------------------------ Case Study 4 (Duchenne muscular dystrophy)
C = "case_1782370000004"
F.notes_tab(C, None, [
    (0, "0915", "The client was brought to the clinic by the mother (29 years old) because a preschool teacher reports that the client "
     "“falls more than the other children and cannot keep up on the playground.” The mother states that the client walked "
     "independently at 18 months and has never been able to run well. In the past 6 months, the client has begun to walk on the toes "
     "and needs to hold the railing with both hands to climb stairs. The mother adds that the client has a mild expressive speech "
     "delay and sees a speech therapist."),
    (0, "0930", "The client's gait is wide-based and waddling, with an exaggerated lumbar lordosis. When asked to stand up from "
     "sitting on the floor, the client rolls to a prone position, pushes up onto the hands and feet, and “walks” the hands up the "
     "thighs to reach a standing position. The timed rise from the floor is 7 seconds. Both calves are enlarged and feel firm and "
     "rubbery on palpation. The client is unable to hop on one foot. The heel cords are tight bilaterally, and ankle dorsiflexion is "
     "limited to neutral. Fine motor skills and hand grip are appropriate for age. There is no muscle tenderness, rash, or joint "
     "swelling."),
    (0, "0940", "The mother reports that a maternal uncle of the client died at age 20 of “heart and breathing failure from a muscle "
     "disease” that began when the uncle was a young child. The client has a healthy 2-year-old sister. The mother and the mother's "
     "partner are planning another pregnancy within the next year. The client's immunizations are up to date for age. The primary "
     "care provider was notified of the findings."),
    (1, "1400", "Day 10: The client and the mother returned to the clinic to review the laboratory results with the provider. The "
     "provider explained that a markedly elevated creatine kinase with a normal GGT suggests that the enzymes are leaking from "
     "damaged skeletal muscle rather than from the liver, and that genetic testing has confirmed Duchenne muscular dystrophy. The "
     "mother is tearful and asks, “Did I cause this? My brother had the same thing.” A referral was made to the neuromuscular "
     "clinic. The mother consented to carrier testing."),
    (2, "1000", "Week 3: The mother and the mother's partner came for a genetic counseling visit. The result of the mother's carrier "
     "testing is available (see the Family Genetics tab). The couple asks what the results mean for the client's sister and for a "
     "future pregnancy. The mother states, “Everyone keeps asking about my son's liver. Is his liver failing too?”"),
    (3, "1100", "Month 2: The client (now 4 years 3 months old, 17.6 kg) was seen at the neuromuscular clinic. The client remains "
     "able to walk, and the timed rise from the floor is 7.4 seconds. The neurologist plans to start daily oral glucocorticoid "
     "therapy to slow the loss of muscle strength and discussed the multidisciplinary care plan. The chart shows that the client "
     "received 1 dose of varicella vaccine at 12 months. The varicella IgG titer is pending."),
    (4, "1615", "One year later: The client, now 5 years old, was brought to the emergency department after tripping at the park and "
     "falling onto an outstretched right hand. The right distal forearm is swollen and angulated. The X-ray shows a displaced "
     "fracture of the distal radius. The right radial pulse is 2+, capillary refill is less than 2 seconds, and the fingers are warm "
     "and move freely. The client rates the pain 6/10 on the FACES scale. The client has taken prednisone 13 mg daily for the past "
     "10 months, and the last dose was at 0730 today. The client last ate at 1230. The orthopedic surgeon plans a closed reduction "
     "under procedural sedation."),
    (5, "0930", "18 months after starting prednisone: The client (now 5 years 10 months old) was seen at the neuromuscular clinic for "
     "routine follow-up. The client walks independently. The mother reports that falls have decreased from several per day to about "
     "1 per week since prednisone was started. The client attends kindergarten with an individualized education program (IEP). The "
     "mother is concerned because the client “is always hungry,” has “grown out of his clothes sideways,” and has more frequent "
     "temper outbursts."),
])
F.swap(C, [
    ("a 4-year-old boy brought in by his mother for frequent falls", "a 4-year-old boy brought in by the mother for frequent falls"),
    ("Uses his hands to push up on his thighs to rise from the floor", "Uses the hands to push up on the thighs to rise from the "
     "floor"),
    ("a side effect of his vaccinations", "a side effect of vaccinations"),
    ("care and teaching for the client and his family", "care and teaching for the client and the family"),
    ("closed reduction of his forearm fracture", "closed reduction of the forearm fracture"),
    ("for the next several days while he is recovering", "for the next several days during recovery"),
    ("holding his motor function steady", "holding motor function steady"),
    ("His weight gain, slowed growth in height", "The client's weight gain, slowed growth in height"),
    ("stop physical therapy until his weight improves", "stop physical therapy until the client's weight improves"),
    ("can be stopped at home once his weight returns to normal", "can be stopped at home once the client's weight returns to normal"),
])
F.notes[C] = ("The notes are in full sentences and no longer use he/she for the client (the mother's own words are kept). The three "
              "admission entries were already short, so they stay as timed notes. The questions no longer use he/she for the client.")

# ------------------------------------------------------------------ Case Study 5 (Turner syndrome)
C = "case_1782370000005"
F.notes_tab(C, "nn", [
    (0, "0900", "The client arrived with the mother for an endocrine evaluation. The health history and physical assessment were "
     "completed. The pediatric endocrinologist was notified of the findings."),
    (1, "1030 (Week 2)", "The client and the mother returned to review the test results. The endocrinologist explained that the "
     "karyotype confirms Turner syndrome and that the echocardiogram shows a narrowing of the aorta and a bicuspid aortic valve. "
     "The mother asks, “How is my daughter's missing X different from conditions like Klinefelter syndrome? Did my husband or I pass "
     "a bad gene to her?”"),
    (2, "1115 (Week 2)", "The pediatric cardiologist reviewed the echocardiogram, which shows moderate coarctation of the aorta with "
     "a bicuspid aortic valve. The repeat right arm BP is 140/86 mm Hg. The client reports that the legs get tired when climbing "
     "stairs. The bone age X-ray shows a bone age of 12.5 years, with open growth plates. The client asks quietly about being "
     "able to have children in the future."),
    (3, "1300 (Week 2)", "An interprofessional care conference was held. The cardiologist plans transcatheter treatment of the "
     "coarctation and lifelong follow-up of the bicuspid aortic valve. The endocrinologist plans daily growth hormone injections "
     "while the growth plates are open, then low-dose estrogen increased slowly over about 2 years, with a progestin added later. "
     "The client was told that pregnancy with the client's own eggs is very unlikely, and is quiet and tearful."),
    (4, "0930 (Week 6)", "The client returned to start endocrine therapy and for teaching before the coarctation procedure next week. "
     "The client is alert and cooperative. The mother asks whether the client can start “full adult-strength estrogen right away so "
     "she can catch up with her friends,” and whether the client's 11-year-old sister needs testing to see if the sister “carries "
     "the Turner gene.”"),
    (5, "1000 (Month 12)", "The client returned for follow-up 12 months after a transcatheter stent was placed for the coarctation. "
     "The client has had 12 months of growth hormone and 6 months of low-dose transdermal estradiol. The client is smiling and "
     "reports joining a Turner syndrome teen group. The client self-administers the growth hormone injection each evening and rotates "
     "the sites. There are no skin changes at the injection sites. The client wants to understand the diagnosis before "
     "moving to adult care."),
], [("hx_nn", "Health History", [
    sec("Growth and puberty", "The mother reports that the client has always been the shortest student in the class. The client has "
        "not had a menstrual period or any breast development."),
    sec("School", "The client is a strong student but reports difficulty with geometry and other visual-spatial math problems."),
    sec("Other history", "The client has no history of headaches, changes in vision, eating concerns, or strenuous athletic "
        "training."),
]), ("pa_nn", "Physical Assessment", [
    sec("Growth", "Height is 142 cm (below the 3rd percentile). Weight is 44 kg (15th percentile)."),
    sec("Neck and chest", "The neck is short and broad, with bilateral webbing and a low posterior hairline. The chest is broad, with "
        "widely spaced nipples."),
    sec("Extremities", "The carrying angle is increased at both elbows (cubitus valgus)."),
    sec("Sexual maturity rating", "Breast development is Tanner stage 1, and pubic hair is Tanner stage 2."),
    sec("Cardiovascular", "A grade 2/6 systolic ejection murmur is heard at the upper left sternal border and between the scapulae. "
        "Brachial pulses are 3+. Femoral pulses are 1+ bilaterally and are delayed compared with the radial pulses."),
])])
F.swap(C, [
    ("the client, a 15-year-old female client referred by her primary care provider for short stature",
     "the client, a 15-year-old female referred by a primary care provider for short stature"),
    ("the client and her mother return to review", "the client and the mother return to review"),
    ("Her absent breast development and menstrual periods are caused by", "The client's absent breast development and menstrual "
     "periods are caused by"),
    ("disturbed body image related to her short stature", "disturbed body image related to short stature"),
    ("Her arm BP is rising (140/86 mm Hg) and her legs tire with exertion.", "The client's arm BP is rising (140/86 mm Hg), and the "
     "legs tire with exertion."),
    ("The horseshoe kidney (normal creatinine), her growth window and her body image all matter, but they are not a threat to her "
     "circulation now.", "The horseshoe kidney (normal creatinine), the growth window and body image all matter, but they are not a "
     "threat to the circulation now."),
    ("and her weight (15th percentile)", "and the client's weight (15th percentile)"),
    ("testosterone injections to speed up her growth", "testosterone injections to speed up growth"),
    ("once estrogen therapy starts, her ovaries will begin releasing eggs", "once estrogen therapy starts, the ovaries will begin "
     "releasing eggs"),
    ("Teach the client and her mother how to give", "Teach the client and the mother how to give"),
    ("acknowledging it and offering peer support helps her cope", "acknowledging this and offering peer support helps the client "
     "cope"),
    ("increased slowly to protect her final height", "increased slowly to protect final height"),
    ("another cause of her short stature", "another cause of the short stature"),
    ("is not caused by a gene her sister could carry", "is not caused by a gene the client's sister could carry"),
    ("Her short stature is explained by the 45,X karyotype", "The client's short stature is explained by the 45,X karyotype"),
    ("so her sister's risk is not increased and she does not need testing", "so the sister's risk is not increased and the sister "
     "does not need testing"),
    ("can now be stopped because she has reached adult height", "can now be stopped because the client has reached adult height"),
    ("When the client explains that her 45,X chromosome makeup is her [[drop1]] and her short stature is her phenotype, she shows "
     "understanding. Before she moves to adult care, the nurse confirms she understands that she needs [[drop2]].",
     "The client shows understanding by explaining that the 45,X chromosome makeup is the [[drop1]] and the short stature is the "
     "phenotype. Before the move to adult care, the nurse confirms that the client understands the need for [[drop2]]."),
    ("follow-up only if she plans a pregnancy", "follow-up only when planning a pregnancy"),
    ("endocrine follow-up only, since her heart is repaired", "endocrine follow-up only, since the heart is repaired"),
    ("She is still growing, so growth hormone continues", "The client is still growing, so growth hormone continues"),
    ("even after a good repair, she remains at risk", "even after a good repair, the client remains at risk"),
])
F.notes[C] = ("The long 0900 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other "
              "notes are in full sentences. "
              "The questions no longer use he/she for the client; please read the reworded "
              "sentences of the screen 6 drop-down question once.")

# ------------------------------------------------------------------ Case Study 6 (sickle cell disease)
C = "case_1782370000006"
F.notes_tab(C, "nn", [
    (0, "1400", "The client arrived with both parents. The health history and physical assessment were completed. The client rates the "
     "pain 8/10 on the FACES scale and refuses to walk."),
    (0, "1415", "The family history was obtained. Both parents are healthy and have sickle cell trait (HbAS). The mother states that a "
     "44-year-old maternal uncle of the client was recently diagnosed with Huntington disease and asks whether the client could get "
     "it too. The father states that a paternal aunt's 9-year-old son has hemophilia B. The pediatrician and the hematology service "
     "were notified."),
    (1, "1500", "The laboratory results were reviewed with the hematology service. The client is to be admitted to the pediatric unit "
     "for IV fluids, pain management, and fever monitoring. The parents ask how the inheritance of sickle cell disease differs from "
     "that of Huntington disease and hemophilia B."),
    (2, "1600", "The client was transferred to the pediatric unit. The pain remains 8/10 despite acetaminophen given at home this "
     "morning. The client reports no chest pain, and the lungs are clear. The spleen is not palpable. Blood cultures were drawn, and "
     "IV access was established. The parents ask, “Since we both carry the trait, what is the chance another baby would have sickle "
     "cell disease like our son?”"),
    (3, "1630", "The hematology admission orders were received. The chest X-ray is clear, without infiltrates. The client cries when "
     "the legs are moved and asks for a warm blanket."),
    (4, "2200", "The client rates the pain 4/10 on the FACES scale and is resting with a warm blanket. Oxygen is being given at 1 L/min "
     "by nasal cannula. The client completed 10 incentive spirometer breaths with coaching. Urine output is 1.8 mL/kg/hour. The lungs "
     "are clear. There is no chest pain or sudden pallor. The client is awake and alert on the sedation scale."),
    (5, "Day 3 1000", "The client is walking in the hallway without guarding and rates the pain 1/10 while taking oral ibuprofen. The "
     "client has been afebrile for 24 hours, and the blood cultures are negative so far. The hematologist recommends starting daily "
     "oral hydroxyurea. The parents declined this medication last year and now agree to it. The client will be discharged home today, "
     "with hematology follow-up in 2 weeks. The nurse is reviewing the discharge plan with the parents."),
], [("hx_nn", "Health History", [
    sec("Reason for visit", "Over the past 12 hours, the client has had worsening deep, throbbing pain in both thighs, both knees, and "
        "the lower back."),
    sec("Recent illness", "The client has had a runny nose and a mild cough for 2 days and has been drinking very little."),
    sec("Medical history", "Sickle cell disease (HbSS) was diagnosed by newborn screening."),
]), ("pa_nn", "Physical Assessment", [
    sec("General", "The client is irritable and is guarding both legs."),
    sec("Eyes and mouth", "Mild scleral icterus and pale conjunctivae are present. The mother states that this is “how his eyes usually "
        "look.” The oral mucous membranes are dry."),
    sec("Respiratory", "The lungs are clear to auscultation bilaterally. The client reports no chest pain."),
    sec("Circulation", "Capillary refill is 3 seconds."),
    sec("Abdomen", "The abdomen is soft and non-tender. The spleen is not palpable."),
    sec("Neurological", "There are no focal neurologic deficits."),
])])
F.swap(C, [
    ("brought in by his parents for severe leg", "brought in by both parents for severe leg"),
    ("reviews the client's family history with his parents", "reviews the client's family history with the parents"),
    ("(his usual: 86 g/L)", "(client's usual: 86 g/L)"),
    ("The mild icterus and pallor are his usual signs of chronic hemolysis; his hemoglobin will be compared with his baseline.",
     "The mild icterus and pallor are the client's usual signs of chronic hemolysis; the hemoglobin will be compared with the "
     "client's baseline."),
    ("although both of his parents are healthy", "although both parents are healthy"),
    ("hemoglobin below his usual level", "hemoglobin below the client's usual level"),
    ("is left for him to decide as an adult", "is left for the client to decide as an adult"),
    ("his HbSS genotype does not change", "the HbSS genotype does not change"),
    ("and his usual mild icterus can be managed", "and the usual mild icterus can be managed"),
    ("It does not change his genes.", "It does not change the client's genes."),
])
F.notes[C] = ("The long 1400 note is now a short note plus Health History and Physical Assessment tabs (on every screen); the other "
              "notes are in full sentences. The questions no longer use he/she for the client (the mother's own words are kept).")

# ------------------------------------------------------------------ Case Study 7 (teratogens)
C = "case_1782370000007"
F.notes_tab(C, "nn", [
    (0, "0900", "The client arrived for a first prenatal visit. This morning's dating ultrasound shows a single live intrauterine "
     "pregnancy at 10 weeks and 2 days. The health history was obtained."),
    (0, "0920", "The client reports that the partner's nephew (the partner's sister's son) was born with spina bifida. The client is "
     "anxious and asks, “Did these medicines and that rash change my baby's DNA? Should I stop my seizure pills right now?” The "
     "maternal-fetal medicine specialist was notified."),
    (1, "1100", "The prenatal laboratory results were reviewed with the maternal-fetal medicine specialist, who explained the possible "
     "effects of each exposure to the client and plans a detailed fetal assessment. The client has had no seizures."),
    (2, "1145", "The client is tearful and asks, “Should I throw away my valproic acid tonight so I don't hurt the baby any more? And "
     "if the baby has a birth defect from the acne pills or the rubella, will the baby pass it on to their own children?” The nurse "
     "stayed with the client and answered the questions."),
    (3, "1330", "The neurology consultation was completed. The neurologist is starting a supervised change from valproic acid to "
     "levetiracetam, with seizure precautions and close follow-up. The maternal-fetal medicine specialist prescribed folic acid 4 mg "
     "PO daily and plans a maternal serum alpha-fetoprotein (MSAFP) test at 16 weeks and a detailed anatomy ultrasound and fetal "
     "echocardiogram at 18 to 20 weeks. A genetic counsellor will meet with the client and the partner."),
    (4, "1015 (14 weeks)", "The client has remained seizure-free during the change to levetiracetam and is taking folic acid 4 mg "
     "daily. The fetal heart rate is 152 beats/min by Doppler. The client asks for “a CT scan for a clearer picture of the baby.” The "
     "client also asks whether a chromosome test is needed to see if the isotretinoin damaged the client's own chromosomes."),
    (5, "1400 (20 weeks)", "The test results were reviewed with the client and the partner. The client remains seizure-free on "
     "levetiracetam. The nurse is reviewing what the client has learned about the causes of congenital anomalies and about planning a "
     "future pregnancy."),
], [("hx_nn", "Health History", [
    sec("Pregnancy", "This is the client's first pregnancy. A home pregnancy test was positive 4 weeks ago. The client did not take "
        "folic acid before conception and started a prenatal vitamin with iron at 10 weeks."),
    sec("Seizure disorder", "The client has juvenile myoclonic epilepsy, which is controlled with valproic acid 500 mg PO twice daily. "
        "The client has been seizure-free for 2 years."),
    sec("Skin", "The client took isotretinoin 40 mg PO daily for severe cystic acne until 6 weeks of gestation and stopped when the "
        "pregnancy test was positive."),
    sec("Infection and immunization", "The client works at a preschool and has never received the MMR vaccine. At 5 weeks of "
        "gestation, during a confirmed rubella outbreak at work, the client had 3 days of low-grade fever, swollen lymph nodes behind "
        "the ears, and a fine pink rash."),
    sec("Lifestyle", "The client reports no use of alcohol, tobacco, or drugs. BMI is 23.2 kg/m²."),
])])
F.swap(C, [
    ("first prenatal visit for the client, a 28-year-old client (G1P0) at 10 weeks", "first prenatal visit for the client, who is 28 "
     "years old (G1P0) and at 10 weeks"),
    ("returns to review her test results", "returns to review the test results"),
    ("she had none, while taking a folate antagonist", "the client took none, while taking a folate antagonist"),
    ("Her rubella infection, isotretinoin and valproic acid all overlapped it.", "The rubella infection, isotretinoin and valproic "
     "acid all overlapped it."),
    ("Her level is therapeutic and her folate is low.", "The client's level is therapeutic, and the folate is low."),
    ("reassuring her that the risk ended", "reassuring the client that the risk ended"),
    ("advising her not to stop it on her own and arranging", "advising the client not to stop it without the neurologist and "
     "arranging"),
    ("advising her to skip doses on days she feels well to lower fetal exposure", "advising the client to skip doses on good days to "
     "lower fetal exposure"),
    ("advising her to stop it tonight", "advising the client to stop it tonight"),
    ("folic acid 4 mg daily and keep her MSAFP,", "folic acid 4 mg daily and keep the MSAFP,"),
    ("follows the neurologist's medication change plan rather than stopping on her own", "follows the neurologist's medication change "
     "plan rather than stopping without supervision"),
    ("respecting her own decisions", "respecting the client's own decisions"),
    ("The client shows understanding of her partner's family history when she describes spina bifida as [[drop0]].",
     "The client shows understanding of the partner's family history by describing spina bifida as [[drop0]]."),
    ("the client states she will [[drop1]]. She correctly explains that", "the client plans to [[drop1]]. The client correctly "
     "explains that"),
    ("rely on an early ultrasound in her next pregnancy", "rely on an early ultrasound in the next pregnancy"),
    ("stop her seizure medicine as soon as she has a positive pregnancy test", "stop the seizure medicine as soon as a pregnancy test "
     "is positive"),
    ("take folic acid and review her seizure medicine with neurology", "take folic acid and review the seizure medicine with "
     "neurology"),
    ("get the MMR vaccine early in her next pregnancy", "get the MMR vaccine early in the next pregnancy"),
    ("will happen again in each of her future pregnancies", "will happen again in each future pregnancy"),
])
F.notes[C] = ("The long 0900 note is now a short note plus a Health History tab (on every screen); the other notes are in full "
              "sentences. The questions no longer use he/she for the client; the screen 3 answer now says “not to stop it without the "
              "neurologist” (it said “on her own”).")

# ------------------------------------------------------------------ Stand-alone questions
Q = "standalone_1783030000001"
F.swap(Q, [("&lt; 100 mcg/g", "&lt; 100 µg/g")] if "&lt; 100 mcg/g" in str(F.item[Q]["screens"]) else [("< 100 mcg/g", "< 100 µg/g")])
F.notes[Q] = "One unit now matches the other: “100 mcg/g” is written “100 µg/g”. The introduction and the test report are unchanged."

Q = "standalone_1783030000002"
F.swap(Q, [
    ("A 14-year-old female presents to the endocrinology clinic with short stature (height at the 1st percentile) and failure to enter "
     "puberty. Her mother notes no breast budding and no menarche.",
     "A 14-year-old female client is seen at the endocrinology clinic for short stature and delayed puberty. The mother reports that "
     "the client has had no breast development and no menstrual periods."),
    ("<p><strong>Height:</strong> 138 cm (< 1st percentile). <strong>Weight:</strong> 42 kg (15th percentile).<br><strong>Physical "
     "Exam:</strong> Tanner stage 1 breasts and pubic hair; low-set ears; webbed neck; high-arched palate; carrying angle of elbows "
     "increased (cubitus valgus).<br><strong>Serum FSH:</strong> 72 IU/L (markedly elevated due to lack of ovarian negative "
     "feedback).<br><strong>Serum Estradiol:</strong> < 37 pmol/L (undetectable/low).</p>",
     sec("Growth", "Height is 138 cm (&lt; 1st percentile), and weight is 42 kg (15th percentile).")
     + sec("Physical examination", "Breast development and pubic hair are Tanner stage 1. The ears are low-set, the neck is webbed, "
           "and the palate is high-arched. The carrying angle of the elbows is increased (cubitus valgus).")
     + sec("Serum FSH", "72 IU/L (markedly elevated)") + sec("Serum estradiol", "&lt; 37 pmol/L (low)")),
])
F.notes[Q] = ("The introduction and the Endocrine Evaluation are in full sentences. The height is given once (the introduction said “1st "
              "percentile” and the chart “< 1st percentile”), and the explanation of the high FSH was taken out of the chart.")

Q = "standalone_1783030000003"
F.swap(Q, [
    ("A 5-year-old boy is referred by his pediatrician after parents reported that he trips frequently, cannot keep up with peers on "
     "the playground, and struggles to stand up from sitting on the carpet.",
     "A 5-year-old male client is referred by a pediatrician. The parents report that the client trips often, cannot keep up with "
     "other children on the playground, and has difficulty standing up after sitting on the carpet."),
    ("<p><strong>Observation:</strong> Waddling, lordotic gait; when asked to rise from floor, the child turns prone, extends knees, "
     "pushes hands off floor, and places hands on thighs sequentially to push torso upright (Gowers' sign).<br><strong>Physical "
     "Exam:</strong> Enlarged, firm gastrocnemius muscles bilaterally (calf pseudohypertrophy); proximal pelvic girdle weakness "
     "(3/5).<br><strong>Serum Creatine Kinase (CK):</strong> 14,800 U/L (reference 30–200 U/L).</p>",
     sec("Gait and standing", "The gait is waddling and lordotic. When asked to rise from the floor, the client turns prone, extends "
         "the knees, pushes the hands off the floor, and then moves the hands up the thighs to push the trunk upright.")
     + sec("Muscles", "The gastrocnemius muscles are enlarged and firm bilaterally. The pelvic girdle muscles are weak (3/5).")
     + sec("Serum creatine kinase (CK)", "14,800 U/L (reference range: 30–200 U/L)")),
])
F.notes[Q] = ("The introduction and the assessment are in full sentences. The chart no longer names “Gowers' sign” and “calf "
              "pseudohypertrophy”, because both are answers to the question; it describes them instead.")

Q = "standalone_1783030000004"
F.swap(Q, [
    ("A 24-year-old male with Marfan syndrome (height 198 cm, arm span exceeding height, pectus excavatum) arrives at the emergency "
     "department with sudden-onset, severe, tearing chest pain radiating to his interscapular back.",
     "A 24-year-old male client with Marfan syndrome arrives at the emergency department with sudden, severe, tearing chest pain that "
     "radiates to the back between the shoulder blades. The client is 198 cm (6 ft 6 in) tall and has pectus excavatum and an arm span "
     "that is greater than the height."),
    ("<p><strong>Vitals:</strong> BP Right Arm 168/96 mm Hg, BP Left Arm 138/82 mm Hg; P 104 beats/min regular; RR 22 breaths/min; "
     "SpO2 96% on room air.<br><strong>Cardiovascular:</strong> Decrescendo diastolic murmur audible at right sternal border (aortic "
     "insufficiency); right radial pulse full, left radial pulse diminished.<br><strong>Diagnostics Ordered:</strong> Stat emergent CT "
     "Angiography of chest and echocardiogram.</p>",
     sec("Vital signs", "BP is 168/96 mm Hg in the right arm and 138/82 mm Hg in the left arm. P is 104 beats/min and regular, RR is 22 "
         "breaths/min, and SpO₂ is 96% on room air.")
     + sec("Cardiovascular", "A decrescendo diastolic murmur is heard at the right sternal border. The right radial pulse is full, and "
           "the left radial pulse is diminished.")
     + sec("Diagnostic tests", "A CT angiogram of the chest and an echocardiogram were ordered immediately (stat).")),
])
F.notes[Q] = ("The introduction and the Emergency Presentation tab are in full sentences; the facts are the same. The interpretation of "
              "the murmur (“aortic insufficiency”) was taken out of the chart.")

Q = "standalone_1783030000005"
F.swap(Q, [
    ("A newly married couple presents for preconception genetic counseling. The female partner was diagnosed with Marfan syndrome at "
     "age 16 and has arachnodactyly, mild aortic root dilation, and lens subluxation. Her husband has no chronic medical conditions and "
     "no family history of genetic disease.",
     "A 28-year-old female client and a male partner are seen for preconception genetic counseling. The client was diagnosed with Marfan "
     "syndrome at age 16 and has arachnodactyly, mild aortic root dilation, and lens subluxation. The partner has no chronic medical "
     "conditions and no family history of genetic disease."),
    ("Client's father and paternal grandfather had Marfan syndrome and thoracic aortic surgery.",
     "The client's father and paternal grandfather had Marfan syndrome and thoracic aortic surgery."),
    ("with her unaffected partner", "with an unaffected partner"),
])
F.notes[Q] = "The introduction, one line of the pedigree and the question are in full sentences without he/she; the facts are the same."

Q = "standalone_1783030000006"
F.swap(Q, [
    ("<p><strong>Vitals:</strong> T 38.6° C, P 112 beats/min, RR 24 breaths/min, BP 114/72 mm Hg, SpO2 91% on room "
     "air.<br><strong>Pain Score:</strong> 9/10 excruciating deep bone pain.<br><strong>CBC:</strong> Hemoglobin 68 g/L (baseline 85), "
     "Hematocrit 0.21 L/L, Reticulocyte count 14%, Total Bilirubin 65 µmol/L.</p>",
     sec("Vital signs", "T 38.6° C, P 112 beats/min, RR 24 breaths/min, BP 114/72 mm Hg, SpO₂ 91% on room air.")
     + sec("Pain", "The client reports deep bone pain and rates it 9/10.")
     + sec("Laboratory results", "Hemoglobin 68 g/L (baseline 85 g/L), hematocrit 0.21 L/L, reticulocyte count 14%, total bilirubin 65 "
           "µmol/L.")),
])
F.notes[Q] = "The Admission Assessment is tidied (the pain is in a full sentence); the values are the same."

Q = "standalone_1783030000007"
F.swap(Q, [
    ("A 6-month-old infant presents with developmental regression and skin rash. The child missed routine newborn screening after an "
     "unassisted home birth.",
     "A 6-month-old infant is seen for developmental regression and a skin rash. The infant did not have routine newborn screening after "
     "an unassisted home birth."),
    ("<p><strong>History:</strong> Born at 39 weeks; exclusively breastfed; recently began having repetitive jerking seizures and lost "
     "head control.<br><strong>Consultation:</strong> Genetics and metabolic disorders team consulted for urgent dietary initiation of "
     "phenylalanine-restricted medical formula.</p>",
     sec("History", "The infant was born at 39 weeks of gestation and has been exclusively breastfed. The infant recently began to have "
         "repetitive jerking seizures and lost head control.")
     + sec("Consultation", "The genetics and metabolic disorders team was consulted to start a phenylalanine-restricted medical formula "
           "urgently.")),
])
F.notes[Q] = ("The introduction and the Pediatric Clinic Note are in full sentences; the facts are the same. The highlight passage is "
              "unchanged.")

Q = "standalone_1783030000010"
F.swap(Q, [
    ("A 26-year-old client with cystic acne who is actively attempting to conceive attends a women's health consultation to discuss oral "
     "isotretinoin therapy.",
     "A 26-year-old client with cystic acne, who is planning a pregnancy, attends a women's health consultation to discuss oral "
     "isotretinoin therapy."),
    ("<p><strong>Medication Profile:</strong> Oral isotretinoin 40 mg daily prescribed 2 months ago; enrolment in the Pregnancy "
     "Prevention Program not confirmed.<br><strong>Reproductive Goal:</strong> Discontinuation of contraception; planning conception "
     "within the next several weeks.<br><strong>Nursing Action:</strong> Immediate client education regarding teratogenic risk and "
     "mandatory washout period prior to conception.</p>",
     sec("Medications", "Oral isotretinoin 40 mg daily was prescribed 2 months ago. Enrolment in the Pregnancy Prevention Program has not "
         "been confirmed.")
     + sec("Reproductive plans", "The client plans to stop contraception and to conceive within the next several weeks.")
     + sec("Nursing plan", "The client needs immediate teaching about the teratogenic risk of isotretinoin and the required waiting "
           "period between the last dose and conception.")),
])
F.notes[Q] = ("The introduction and the Maternal Health Record are in full sentences. The introduction said that the client is “actively "
              "attempting to conceive”, but the record says conception is planned within weeks; it now says “planning a pregnancy”.")

F.finish("1017_unit3_charting_patch.json", "2026-12-26T14:30:00.000Z")
