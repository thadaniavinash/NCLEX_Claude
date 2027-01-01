from blend import run
A = {1: 'case_1781534070850', 2: 'case_1782350000001', 3: 'case_1782350000002'}
PICS = [(3, 3, 'ra-joint', 'il-ra-joint', 'A healthy joint beside a joint in rheumatoid arthritis with proliferating synovium, pannus, marginal erosions and cartilage loss.', None, None)]
POINT = {
 (1, 1): 'Vomiting and diarrhea are objective when they are witnessed or measured. Otherwise, document them as reported by the client, with the frequency and amount.',
 (1, 2): 'A rate needs a denominator. Here 12 and 13 are counts; to express a proportion, divide by the population at risk (the residents exposed).',
 (1, 5): 'Control measures start while the investigation is still under way. Exclude symptomatic people from handling food, apply the working case definition, and keep a line list.',
 (2, 5): 'Taking an NSAID with food does not eliminate the risk of an ulcer or bleeding: the injury comes mainly from systemic inhibition of prostaglandins.',
 (2, 6): 'Compare follow-up values with this client’s own baseline, not only with the reference range.',
 (3, 1): 'Time the morning stiffness: more than 1 hour supports an inflammatory arthritis.',
 (3, 5): 'Recovery of the adrenal axis varies with the dose and the duration. During a taper, vomiting, severe weakness or hypotension suggests adrenal insufficiency: escalate immediately.'}
TIP = {
 (1, 1): 'For sign-or-symptom items, cover the chart and ask who supplies the information. If only the client can tell you, it is a symptom; then judge every option separately.',
 (1, 2): 'Look for the time words. “New since Monday” is incidence; “currently ill” is prevalence; “between exposure and symptoms” is incubation.',
 (1, 3): 'Words such as “final,” “alone” and “because more than one” go further than the data. Choose the hypothesis that the findings support and that leads to further assessment.',
 (1, 4): 'Name the people the action targets before you read the columns: well people (primary), people being checked (secondary), people already ill (tertiary).',
 (1, 5): 'In “implement now” items, keep the options that contain the spread or collect data. Reject any option that stops surveillance or announces an unproven cause.',
 (1, 6): 'Evaluate each measure on its own. “No new cases” changes only incidence; anyone still ill keeps prevalence above zero. Reject “proves.”',
 (2, 1): 'Numbers and observable appearance are signs. Words such as “burning,” “severe” and “profound” describe an experience: symptoms.',
 (2, 2): 'Ask when it acted. Present for months or years before the illness = predisposing. Started just before the symptoms = precipitating.',
 (2, 3): 'Read the definition inside the sentence and match it: “wear and tread over time” = load; “body systems now failing” = overload; “caused by a prescribed treatment” = iatrogenic.'.replace('tread', 'tear'),
 (2, 4): 'Find the verb. Teach healthy people = primary; screen = secondary; treat or rehabilitate = tertiary. Ignore how advanced the technique sounds.',
 (2, 5): 'Eliminate absolutes first (“abruptly eliminate all”). Then eliminate false reassurance. What remains should remove the cause, teach, or collaborate with the provider.',
 (2, 6): 'Match each term with the follow-up data: no symptoms = remission; recovering = convalescence; values back in range = homeostasis. “Permanent” and “entire” do not fit the data.',
 (3, 1): 'This stem asks for symptoms, not signs. Read the noun in the stem twice: reversing the two is the most common error. A number on a pain scale does not make pain a sign.',
 (3, 2): 'Put the events on a timeline first: antibodies without symptoms, then vague malaise, then the flare. Each blank follows the next stage in order.',
 (3, 3): 'Ask “before, during or because of treatment?” Before the flare = factor; tissue damage = lesion; from treatment = iatrogenic; new problem during the disease = complication.',
 (3, 4): 'Watch who receives the care. A relative without symptoms is screened (secondary); this client already has the disease, so every treatment is tertiary.',
 (3, 5): 'In an exacerbation, choose protection and education. Reject strenuous loading, “cured” and stopping a corticosteroid abruptly: each one is unsafe.',
 (3, 6): 'Separate “controlled” from “cured.” Remission means fewer or no manifestations; a permanent deformity is a sequela; an effect of a prescribed drug is iatrogenic, never idiopathic.'}
if __name__ == '__main__': run('1017_unit1', A, PICS, POINT, TIP)
