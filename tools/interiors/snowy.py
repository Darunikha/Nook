"""python snowy.py <sheet, no extension> <new sheet, no extension> <kind>=<new kind> ...: the same leaves in the cold, a little bluer, with snow lying on them"""
import json, sys, cv2, numpy as np
from PIL import Image
C = 512; im = np.asarray(Image.open(sys.argv[1] + '.webp').convert('RGBA')).astype('f4') / 255; ks = json.load(open(sys.argv[1] + '.json'))['kinds']; cells = []; names = []
for a in sys.argv[3:]:
    k, n = a.split('='); i = ks.index(k); c = im[i // 4 * C:(i // 4 + 1) * C, i % 4 * C:(i % 4 + 1) * C].copy(); al = c[..., 3]; body = cv2.GaussianBlur(cv2.morphologyEx(al, cv2.MORPH_CLOSE, np.ones((17, 17))), (0, 0), 2)
    blob = cv2.GaussianBlur(np.random.default_rng(3).normal(size=(C, C)).astype('f4'), (0, 0), 7); blob /= blob.std(); y = np.mgrid[:C, :C][0]
    top = body - np.roll(body, 26, 0); lie = np.clip(top * 1.5 + blob * .42 - .1, 0, 1) * (al > .5); lie = cv2.GaussianBlur((lie > .3).astype('f4'), (0, 0), 1.3); shade = np.clip(cv2.GaussianBlur(np.roll(lie, -7, 0), (0, 0), 3), 0, 1)[..., None]
    col = c[..., :3] * np.float32([.78, .9, 1.02]); snow = np.float32([.80, .85, .96]) * (1 - shade) + np.float32([.97, .98, 1.]) * shade; ink = np.clip((c[..., :3].mean(2) - .1) / .16, .35, 1)[..., None]
    c[..., :3] = col * (1 - lie[..., None]) + snow * lie[..., None] * (.75 + .25 * ink); cells.append(c); names.append(n)
rows = -(-len(cells) // 4); out = np.zeros((rows * C, 4 * C, 4), 'f4')
for i, c in enumerate(cells): out[i // 4 * C:(i // 4 + 1) * C, i % 4 * C:(i % 4 + 1) * C] = c
Image.fromarray((out.clip(0, 1) * 255).astype('u1'), 'RGBA').save(sys.argv[2] + '.webp', quality=90, method=6, exact=True); json.dump(dict(kinds=names, rows=rows), open(sys.argv[2] + '.json', 'w'))
