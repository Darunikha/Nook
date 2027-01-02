"""python coral.py <paintings folder>: brings Mar de Flores' paintings to one turquoise (the teal of the doors in the exterior, where they had turned sky blue) and turns violet shadows to rose. Run once before stand.py; the originals are kept in old3/flores_raw."""
import glob, os, shutil, sys, cv2, numpy as np
G = sys.argv[1]; R = G + '/old3/flores_raw'; os.makedirs(R, exist_ok=True); near = lambda h, a, b, e: np.clip((h - a) / e + 1, 0, 1) * np.clip((b - h) / e + 1, 0, 1)
for f in sorted(glob.glob(G + '/flores_s[0-4][0-6].png')):
    b = R + '/' + os.path.basename(f)
    if not os.path.exists(b) or os.path.getmtime(f) > os.path.getmtime(b) + 1 and '--again' in sys.argv and os.path.basename(f)[7:10] in sys.argv: shutil.copy(f, b)
    if f.endswith('_s00.png'): continue
    im = cv2.imread(b).astype('f4') / 255; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); h, s, v = cv2.split(hsv); k = near(h, 180, 197, 9) * np.clip(s / .15, 0, 1); q = near(h, 265, 338, 18)
    h = h - k * np.clip(h - 176, 0, 24) * .85; s = s * (1 - .06 * k) * (1 - .38 * q); v = v * (1 - .07 * k); h = np.where(q > 0, h + q * (352 - h) * .55, h); out = cv2.cvtColor(cv2.merge([h.clip(0, 359.9), s, v]), cv2.COLOR_HSV2BGR); cv2.imwrite(f, (out.clip(0, 1) * 255).round().astype('u1'))
