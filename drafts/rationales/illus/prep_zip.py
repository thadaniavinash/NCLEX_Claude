"""Prepares the label-free originals (NGN_V4_Images.zip, pictures numbered in order of first use): paper tint to white, sides mirrored to match the client.
ILLUS_IN = folder with 001.png ... 126.png, ILLUS = output folder."""
import cv2, numpy as np, os
I, O = os.environ['ILLUS_IN'] + '/', os.environ['ILLUS'] + '/'
def white(a):
    f = a.astype(np.float32); k = np.clip((f.min(2) - 236) / 12, 0, 1)[..., None]; return (f * (1 - k) + 255 * k).clip(0, 255).astype(np.uint8)
NAMES = {12: 'marfan', 13: 'fasd', 14: 'gowers', 15: 'cushing', 17: 'rbc', 18: 'sickle', 26: 'macule', 27: 'papule', 28: 'plaque', 29: 'wheal', 30: 'vesicle', 31: 'bulla', 32: 'pustule', 33: 'wheal2',
  34: 'scale', 35: 'crust', 36: 'fissure', 37: 'erosion', 38: 'lichen', 39: 'scar', 40: 'melanoma', 42: 'malar', 43: 'impetigo', 45: 'psoriasis', 47: 'nines', 49: 'burn1', 50: 'burn2', 51: 'burn3', 52: 'burn4',
  55: 'inhalation', 58: 'zoster', 59: 'eye', 79: 'heart', 80: 'brain', 82: 'kernig', 83: 'recovery', 84: 'vent_n', 85: 'vent_h', 86: 'parkinson', 87: 'droop', 88: 'myelin', 89: 'graves', 90: 'dvt', 91: 'hemarthrosis',
  98: 'pallor', 99: 'marrow_n', 100: 'marrow_a', 102: 'newborn', 104: 'dyspnea', 108: 'cor_n', 109: 'cor_p', 110: 'cor_t', 111: 'alv_n', 112: 'alv_p', 113: 'air_n', 114: 'air_a', 115: 'spacer', 116: 'pursed',
  117: 'abdomen', 118: 'abdpain', 119: 'spleen', 120: 'ulcer', 121: 'gerd', 122: 'jaundice', 123: 'cirrhosis'}
FLIP = {'zoster', 'dvt'}   # the rash is on this client's left, the thrombosis on this client's right
for n, name in NAMES.items():
    a = white(cv2.imread(f'{I}{n:03d}.png')); cv2.imwrite(f'{O}{name}.png', cv2.flip(a, 1) if name in FLIP else a)
cv2.imwrite(O + 'droop_left.png', cv2.flip(cv2.imread(O + 'droop.png'), 1))
# intracranial hemorrhage: two scans from the picture, and a third (intracerebral) on the unaffected half mirrored
s = cv2.imread(f'{I}081.png'); mid = 451; cv2.imwrite(O + 'bleed_epi.png', s[:, 60:842]); cv2.imwrite(O + 'bleed_sub.png', s[:, 930:1712]); r = s[:, mid:842]; c = np.hstack([cv2.flip(r, 1), r]); h, w = c.shape[:2]
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); rng = np.random.default_rng(3); ang = np.arctan2(yy - 470, xx - w * .31); wob = sum(a * np.sin(k * ang + p) for k, a, p in ((2, .06, .4), (3, .07, 1.7), (5, .035, .2), (7, .025, 2.2)))
d = np.sqrt(((xx - w * .31) / 66) ** 2 + ((yy - 470) / 88) ** 2) / (1 + wob); m = np.clip((1.04 - d) / .07, 0, 1); e = np.clip((1.42 - d) / .3, 0, 1) * (1 - m); tex = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 5); tex = tex / tex.std() * 5 + rng.normal(0, 3, (h, w))
f = c.astype(np.float32); f = f * (1 - .45 * e[..., None]); f = f * (1 - m[..., None]) + (186 + tex)[..., None] * m[..., None]; cv2.imwrite(O + 'bleed_ich.png', f.clip(0, 255).astype(np.uint8))
# coronary artery with a partially occluding thrombus: part of the lumen stays open
a = cv2.imread(O + 'cor_t.png').astype(np.float32); h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); t = np.arctan2(yy - 232, xx - 408); wb = .07 * np.sin(3 * t + .6) + .05 * np.sin(5 * t + 2)
d = np.sqrt(((xx - 408) / 78) ** 2 + ((yy - 232) / 74) ** 2) / (1 + wb); m = np.clip((1 - d) / .035, 0, 1)[..., None]; r = (np.clip((1.16 - d) / .16, 0, 1) * (1 - m[..., 0]))[..., None]
a = a * (1 - .45 * r); a = a * (1 - m) + 255 * m; cv2.imwrite(O + 'cor_u.png', a.clip(0, 255).astype(np.uint8))
