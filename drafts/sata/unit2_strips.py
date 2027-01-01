"""The 12 rhythm strips of the Unit 2 set (numbers only, so that a picture's address never names the rhythm)."""
from ecgkit import *
rng = random.Random(21)
def sinus(rr, t0=.12, pr=.16, **k):
    b = []; t = t0
    while t < 6.2: b += [P(t), N(t + pr, rr=rr, **k)]; t += rr
    return b
def build():
    # 1 inferior STEMI: ST elevation
    strip(1, sinus(.72, .10, st=3.6, tw=3.4, r=8))
    marked(1, 'ST elevation: the J point sits above the baseline', 'The ST segment starts 3 to 4 small squares above the dashed baseline and runs into the T wave: “tombstone” shape.', [('line', 0, 'baseline', 'blue'), *[('p', .10 + .72 * i + .16 + .15, 'ST' , 'red', 62) for i in (1, 3, 5, 7)]])
    # 2 ST depression
    strip(2, sinus(.66, .08, st=-2.4, tw=1.6, r=12))
    marked(2, 'ST depression: the ST segment sags below the baseline', 'The ST segment is about 2 small squares below the dashed baseline. Necrosis is shown by the troponin, not by the strip.', [('line', 0, 'baseline', 'blue', .34), *[('span', .08 + .66 * i + .16 + .07, .08 + .66 * i + .16 + .27, 'ST', 'red') for i in (1, 3, 5, 7)]])
    # 3 ventricular fibrillation
    fr = [(2.9, 1.5), (4.1, 3.9), (5.3, 2.0), (6.3, 1.2), (7.9, .8)]; ph = [rng.uniform(0, 6.3) for _ in range(12)]
    strip(3, [], lambda t: (1 + .16 * math.sin(1.7 * t + ph[9]) + .14 * math.sin(4.1 * t + ph[10])) * sum(a * math.sin(2 * math.pi * f * t + ph[i] + 1.3 * math.sin(1.3 * t * (i + 1) + ph[i + 5])) for i, (f, a) in enumerate(fr)))
    marked(3, 'Ventricular fibrillation: chaos', 'No P wave, no QRS complex, no T wave, nothing repeats: the ventricles quiver, so there is no cardiac output and no pulse.', [('top', .2, 2.0, 'no two waves alike', 'red'), ('span', 2.6, 5.4, 'no P, no QRS, no T', 'red', .6)])
    # 4 atrial fibrillation
    rr = [.62, .46, .84, .54, .98, .50, .72, .44, .66]; q = []; t = .22
    for x in rr: q.append(t); t += x
    fa = [(5.9, .42), (6.8, .36), (8.1, .24)]
    strip(4, [N(x, tw=1.7, rr=.6) for x in q if x < 6], lambda t: sum(a * (1 + .5 * math.sin(2.3 * t + i)) * math.sin(2 * math.pi * f * t + i * 2 + 1.1 * math.sin(3.1 * t + i)) for i, (f, a) in enumerate(fa)))
    marked(4, 'Atrial fibrillation: irregularly irregular, no P waves', 'March out the R waves: no two distances match. Between them the baseline quivers (f waves).', [*[('top', q[i] + .04, q[i + 1] + .04, '', c) for i, c in ((2, 'red'), (3, 'blue'), (4, 'red'), (5, 'blue'))], ('span', q[4] + .42, q[5] - .02, 'f waves, no P wave', 'purple')])
    # 5 ventricular tachycardia, 167/min
    T = .36
    strip(5, [(lambda c: lambda t: g(t, c, .062, 15) + g(t, c + .15, .075, -8))(-.1 + T * k) for k in range(18)], lambda t: -2)
    marked(5, 'Ventricular tachycardia: wide, fast, regular', 'About 170 beats/min. Every complex is wide and looks like the next. No P wave comes before the complexes.', [('span', -.1 + T * 4 - .11, -.1 + T * 4 + .13, 'wide QRS', 'red', .7), ('top', -.1 + T * 9, -.1 + T * 10, 'regular', 'blue')])
    # 6 sinus rhythm with premature ventricular complexes
    RR = .80; b = []; pv = {2, 5}
    for k in range(8):
        t0 = .08 + RR * k
        if k in pv: b += [V(t0 - .12)]
        else: b += [P(t0), N(t0 + .16, rr=.8)]
    strip(6, b)
    marked(6, 'Premature ventricular complexes (PVCs)', 'Early, wide, no P wave, then a compensatory pause. The beats between them are normal sinus beats.', [*[('p', .08 + RR * k - .12 + .085, 'PVC', 'red', 46) for k in pv], *[('span', .08 + RR * k + .2, .08 + RR * (k + 1) + .05, 'pause', 'blue') for k in pv]])
    # 7 sinus tachycardia 130/min
    strip(7, sinus(.462, .05, pr=.13, tw=2.2, r=9))
    marked(7, 'Sinus tachycardia: normal complexes, fast', '13 QRS complexes in 6 seconds × 10 = 130 beats/min. A P wave comes before every QRS complex.', [*[('p', .05 + .462 * k + .045, 'P', 'green') for k in (1, 3, 5, 7, 9, 11)]])
    # 8 sinus bradycardia 42/min
    strip(8, sinus(1.43, .5))
    marked(8, 'Sinus bradycardia: normal complexes, slow', '4 QRS complexes in 6 seconds × 10 = about 40 beats/min. Every P wave is followed by a QRS complex.', [*[('p', .5 + 1.43 * k + .045, 'P', 'green') for k in range(4)], ('span', .5 + .2 + 1.43, .5 + .2 + 2.86, 'regular', 'blue')])
    # 9 first-degree block
    strip(9, sinus(.84, .1, pr=.34))
    marked(9, 'First-degree AV block: PR long, nothing dropped', 'PR interval = 8 to 9 small squares, about 0.34 second (normal 0.12 to 0.20). It is the same in every beat.', [*[('span', .1 + .84 * k, .1 + .84 * k + .34, 'PR', 'red') for k in range(7)]])
    # 10 Mobitz I, 4:3
    PP = .78; pr = [.18, .30, .40, None]; b = []; nt = []
    for k in range(8):
        t0 = .06 + PP * k; x = pr[k % 4]; b.append(P(t0))
        if x: b.append(N(t0 + x)); nt.append(('span', t0, t0 + x, 'PR', 'red'))
        else: nt.append(('p', t0 + .045, 'P, no QRS', 'blue'))
    strip(10, b); marked(10, 'Mobitz type I (Wenckebach): longer, longer, longer, drop', 'Watch the red brackets grow until one P wave is not conducted. Then the cycle starts again with a short PR interval.', nt)
    # 11 Mobitz II, every third P wave not conducted
    PP = .74; b = []; nt = []
    for k in range(9):
        t0 = .06 + PP * k; b.append(P(t0))
        if k % 3 != 2: b.append(N(t0 + .18)); nt += [('span', t0, t0 + .18, 'PR', 'green')] if t0 < 5.7 else []
        elif t0 < 5.8: nt.append(('p', t0 + .045, 'P, no QRS', 'blue'))
    strip(11, b); marked(11, 'Mobitz type II: constant PR, sudden drop', 'The green brackets are all the same length. A QRS complex disappears without warning.', nt)
    # 12 complete heart block: atria 79/min, ventricles 33/min
    pp, vv = .76, 1.82; ps = [.10 + pp * k for k in range(8)]; vs = [.62 + vv * k for k in range(3)]
    strip(12, [P(x, 1.7) for x in ps] + [V(x, 9, .95, -3.4) for x in vs])
    marked(12, 'Third-degree (complete) AV block: P and QRS are divorced', 'P waves are regular (about 80/min). QRS complexes are regular (about 30/min). The PR distance is different every time: there is no relationship.', [*[('p', x + .045, 'P', 'blue') for x in ps if not any(-.02 < x - v < .5 for v in vs)], *[('span', v, v + .2, 'QRS', 'red', .5) for v in vs]])
if __name__ == '__main__': build()
