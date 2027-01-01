"""Drawings of the Unit 2 SATA set (files/rationale/sata2-*.svg). Pathophysiology only."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '..', 'rationales')]
from realkit import *
from figkit import flow, OUT as OUTDIR
def markers():
    g = Svg('Cardiac biomarkers after the onset of pain'); x0, x1, y0, y1 = 56, 582, 64, 290; X = lambda h: x0 + (x1 - x0) * h / 240; Y = lambda v: y1 - (y1 - y0) * v
    g.t(16, 56, 'Level in the blood', 13.5, True, '#3f4a5a')
    g.line(f'M{x0} {y0}V{y1}H{x1}', '#98a2b3', 1.6); g.line(f'M{x0} {Y(.06):.1f}H{x1}', '#2b6b36', 1.6, '6 5'); g.t(X(154), Y(.06) - 5, 'upper limit of the reference range', 13, False, C['green'][0], 'end')
    def curve(pts, col): g.line(smooth([(X(h), Y(v)) for h, v in pts]), C[col][0], 3.4)
    curve([(0, .02), (2, .1), (4, .45), (8, .62), (14, .4), (20, .14), (26, .04), (34, .02)], 'amber'); curve([(0, .02), (4, .06), (10, .45), (20, .76), (32, .58), (48, .25), (64, .07), (80, .02)], 'blue'); curve([(0, .01), (4, .07), (10, .55), (20, .97), (36, .82), (72, .48), (120, .27), (170, .14), (215, .06), (240, .03)], 'red')
    for d in range(0, 11, 1): g.t(X(d * 24), y1 + 19, str(d), 13.5, False, INK, 'middle')
    g.t((x0 + x1) / 2, y1 + 40, 'Days after the onset of chest pain', 13.5, True, '#3f4a5a', 'middle')
    g.para(330, 78, 'Troponin: rises in hours, stays high for 1 to 2 weeks', 250, 14, True, C['red'][0]); g.para(330, 120, 'CK-MB: normal again after 2 to 3 days', 250, 14, True, C['blue'][0]); g.para(330, 162, 'Myoglobin: first to rise, first to go, not specific', 250, 14, True, C['amber'][0])
    for y, c in ((90, 'red'), (132, 'blue'), (174, 'amber')): g.line(f'M304 {y}H324', C[c][0], 3.4)
    g.y = y1 + 46; return g.save('sata2-markers', 'Troponin is specific to cardiac muscle. The pattern to look for is a rise and/or fall over several hours.')
def murmurs():
    g = Svg('When does the murmur sound?'); y = g.y
    rows = (('Aortic stenosis', 'sys', 'diamond', 'Systole: blood is forced through a narrow aortic valve', 'red'), ('Mitral regurgitation', 'sys', 'flat', 'Systole: blood leaks back into the left atrium', 'purple'), ('Aortic regurgitation', 'dia', 'fall', 'Diastole: blood leaks back into the left ventricle', 'blue'), ('Mitral stenosis', 'dia', 'rumble', 'Diastole: blood is forced through a narrow mitral valve', 'teal'))
    for t, ph, sh, note, col in rows:
        c = C[col][0]; b = y + 46; g.t(16, y + 20, t, 15, True, c); g.para(16, y + 24, note, 200, 13, False, '#334155')
        a0, a1, a2 = 236, 372, 566; g.line(f'M{a0 - 10} {b}H{a2 + 14}', '#98a2b3', 1.4)
        for x in (a0, a1, a2): g.rect(x - 4, b - 24, 8, 48, '#1f2937', None, 2)
        L, R_ = (a0 + 8, a1 - 8) if ph == 'sys' else (a1 + 8, a2 - 10)
        if sh == 'flat': e = lambda u: 15
        elif sh == 'diamond': e = lambda u: 3 + 19 * (1 - abs(2 * u - 1))
        elif sh == 'fall': e = lambda u: 20 * (1 - u) + 2
        else: L += 26; e = lambda u: 5 + 5 * abs(2 * u - 1) + (8 if u > .8 else 0)
        n = int((R_ - L) / 3.2); r = random.Random(4); g.line(''.join(f'M{L + k * 3.2:.1f} {b - e(k / n) * r.uniform(.7, 1):.1f}V{b + e(k / n) * r.uniform(.7, 1):.1f}' for k in range(n + 1)), c, 1.7)
        y += 94
    for x, l in ((236, 'S1'), (372, 'S2'), (566, 'S1')): g.t(x, y + 2, l, 14, True, INK, 'middle')
    g.t(304, y + 2, 'systole', 13, False, '#3f4a5a', 'middle', True); g.t(469, y + 2, 'diastole', 13, False, '#3f4a5a', 'middle', True); g.y = y + 8
    return g.save('sata2-murmurs', 'In systole the aortic valve should be open and the mitral valve closed. In diastole it is the reverse.')
def cardio():
    g = Real('Left ventricle in cross-section'); cy = 142; xs = (90, 230, 370, 510)
    for x, t, o, i, col, note in zip(xs, ('Normal', 'Dilated', 'Hypertrophic', 'Restrictive'), (46, 60, 58, 48), (27, 48, 15, 24), ('green', 'blue', 'red', 'amber'), ('Wall and chamber normal', 'Large chamber, thin wall: weak contraction (systolic)', 'Thick wall, small chamber: poor filling; outflow may be blocked', 'Stiff wall, normal size: poor filling (diastolic)')):
        g.t(x, 60, t, 15.5, True, C[col][0], 'middle'); g.organ(ring(x, cy, o, o, 18, .025, 3), '#a8453d' if t != 'Restrictive' else '#b0735f'); g.path(ring(x + (5 if t == 'Hypertrophic' else 0), cy, i, i, 14, .05, 5), '#4a0f12', '#2c0709', 1.5)
        if t == 'Restrictive':
            r = random.Random(2)
            for k in range(26):
                a = k * .2417; q = 24 + r.uniform(5, 20); g.ell(x + q * math.cos(a), cy + q * math.sin(a), 3.2, 2, '#f1e3c4', '#a8895a', .5, k * 30)
        g.para(x, 212, note, 128, 13, False, '#334155', 'middle')
    g.y = 282; return g.save('sata2-cardiomyopathy', 'Dilated = cannot squeeze. Hypertrophic and restrictive = cannot relax and fill.')
def plaque():
    return flow('sata2-plaque', 'From endothelial injury to a plaque', [('Endothelial injury', 'Smoking, hypertension, diabetes, high LDL cholesterol', 'red'), ('LDL enters the intima and is oxidized', 'Starts an inflammatory response', 'amber'), ('Monocytes enter and become macrophages', None, 'purple'), ('Foam cells form the fatty streak', 'Macrophages filled with oxidized LDL', 'amber'), ('Smooth muscle cells migrate from the media', 'They produce collagen: the fibrous cap', 'blue'), [('Thick cap, small lipid core', 'Stable plaque: fixed narrowing', 'green'), ('Thin cap, large lipid core', 'Vulnerable plaque: rupture and thrombosis', 'red')]], 'Remember the order: Injury, LDL, Monocyte, Macrophage, Foam cell, Fibrous cap.')
def hfloop(): return flow('sata2-hfloop', 'Compensation that harms the heart', [('Cardiac output falls', 'For example, after a large myocardial infarction', 'red'), [('Sympathetic nervous system', 'Tachycardia, vasoconstriction', 'purple'), ('RAAS and ADH', 'Angiotensin II, aldosterone, water retention', 'blue')], ('Preload and afterload rise', 'More volume to pump against more resistance', 'amber'), ('Ventricular wall tension rises', 'Hypertrophy, dilation and fibrosis (remodelling)', 'red')], 'Early: the blood pressure is maintained. Later: edema, congestion and a weaker ventricle.', 'repeats')
def rheum(): return flow('sata2-rheumatic', 'From pharyngitis to a scarred valve', [('Group A streptococcal pharyngitis', 'Untreated', 'amber'), ('Antibodies form against the M protein', None, 'purple'), ('Cross-reaction 2 to 3 weeks later', 'The same antibodies bind to heart, joints, skin and brain', 'red'), ('Acute rheumatic fever', 'Inflammation of the valves (valvulitis)', 'red'), ('Scarred, fused leaflets 10 to 20 years later', 'Mitral stenosis is the classic result', 'grey')], 'The bacteria are not in the heart. The immune response causes the damage (molecular mimicry).')
def edema(): return flow('sata2-edema', 'Venous insufficiency: pressure builds in the lower leg', [('Valves do not close', 'After a DVT, with age, pregnancy or obesity', 'purple'), ('Venous reflux and venous hypertension', 'Blood pools in the lower leg when standing', 'blue'), [('Fluid leaves the capillaries', 'Pitting edema, heaviness', 'teal'), ('Red blood cells leave the capillaries', 'Hemosiderin: brown pigmentation', 'amber')], ('Chronic inflammation and fibrosis', 'Stasis dermatitis, lipodermatosclerosis', 'red'), ('Venous ulcer', 'Above the medial malleolus: shallow, moist', 'red')], 'The arteries are open, so the foot is warm and the pulses are present.')
def bleed(): return flow('sata2-bleed', 'How the body hides a loss of volume', [('Volume is lost', 'Hemorrhage, burns, vomiting, diarrhea', 'red'), ('Sympathetic response', 'Tachycardia, vasoconstriction, cool skin', 'purple'), ('Kidneys retain water', 'Urine output falls', 'blue'), ('Compensation fails', 'Hypotension, confusion, rising lactate', 'red')], 'Hypotension is LATE. A rising heart rate and a narrowing pulse pressure are the early warning.')
def reuse(src, name, swaps):
    """A drawing of the bank without its lines on treatment (this set is pathophysiology only)."""
    t = open(os.path.join(OUTDIR, src + '.svg'), encoding='utf-8').read()
    for a, b in swaps: assert t.count(a) == 1, (src, a); t = t.replace(a, b)
    open(os.path.join(OUTDIR, name + '.svg'), 'w', encoding='utf-8').write(t)
def main():
    reuse('real-coronary', 'sata2-coronary', [('Aspirin and clopidogrel stop platelets from adding to the thrombus. Reperfusion', 'Platelets adhere to the exposed lipid core and a thrombus forms within minutes.'), ('opens the artery. Oxygen only if the reading is below 90%.', 'Partial occlusion: unstable angina or NSTEMI. Complete: usually STEMI.')])
    reuse('real-tamponade', 'sata2-tamponade', [('Beck triad: hypotension, distended jugular veins, muffled heart sounds. Call for', 'Beck triad: hypotension, distended jugular veins, muffled heart sounds.'), ('help: pericardiocentesis relieves the pressure.', 'The heart is compressed from outside, so it cannot fill.')])
    reuse('real-aaa', 'sata2-aaa', [('mass: do NOT palpate it.', 'mass and sometimes a bruit.'), ('Most aneurysms lie below them. After', 'Most aneurysms lie below them.'), ('repair, watch urine output and', 'The abdominal aorta has few vasa'), ('creatinine.', 'vasorum here.')])
    for f in (bleed, markers, murmurs, cardio, plaque, hfloop, rheum, edema): f()
if __name__ == '__main__': main()
