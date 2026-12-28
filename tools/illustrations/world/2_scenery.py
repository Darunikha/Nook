"""Pack the little painted pieces that stand on the map into one sheet.

    python 2_scenery.py

cutouts/ holds trees, boats and so on, cut from the reference painting of the map; cafes/ holds one little building for every
café, painted from the same picture as its postcard (../cafes); sheets/ holds landmarks painted by
world-scenes.js (python ../render.py pyramids taj clock). Writes src/art/world/scenery.webp, compass.webp and
src/site/data/scenery-atlas.json. Where the pieces stand is src/site/data/scenery.json. Needs numpy, opencv-python and Pillow.
"""
import glob, json, os
import cv2, numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
KINDS = dict(palm=['palm3', 'palm4'], cherry=['cherry1'], pines=['pines'], oak=['oak'], cypress=['cypress'], leafy=['leafy'])
TALL = dict(eiffel=680, liberty=480, pagoda=400, torii=320, opera=280, plane=200, balloon=340, clock=420, taj=380, pyramids=280)
SHEET, DEEP = 2048, 4096

def trim(a):
    ys, xs = np.nonzero(a[..., 3] > 12); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
pieces = {}
for f in glob.glob(os.path.join(HERE, 'cutouts', '*.png')): pieces[os.path.basename(f)[:-4]] = np.asarray(Image.open(f).convert('RGBA')).copy()
for f in glob.glob(os.path.join(HERE, 'cafes', '*.png')): pieces['cafe_' + os.path.basename(f)[:-4]] = np.asarray(Image.open(f).convert('RGBA')).copy()
for f in glob.glob(os.path.join(HERE, 'sheets', '*.png')):      # bare paper around a landmark becomes transparent
    a = np.asarray(Image.open(f).convert('RGB')).astype('float32'); paper = (a.min(2) > 236).astype('uint8'); m = np.pad(paper, 1, constant_values=1); cv2.floodFill(m, None, (0, 0), 2)
    ink = cv2.GaussianBlur((m[1:-1, 1:-1] != 2).astype('float32'), (0, 0), 1.1); warm = a * np.array([.985, .965, .93]); pieces[os.path.basename(f)[:-4]] = np.dstack([warm, np.clip((ink - .45) / .4, 0, 1) * 255]).astype('uint8')
for old in ('cherry2', 'cherry3', 'peaks', 'boat2'): pieces.pop(old, None)
compass = trim(pieces.pop('compass')); Image.fromarray(compass).resize((240, round(240 * compass.shape[0] / compass.shape[1])), Image.LANCZOS).save(os.path.join(ROOT, 'src', 'art', 'world', 'compass.webp'), quality=86, method=6)

def deepen(a):      # fine pen lines average out to grey when a building is drawn small, so the cafés get a little more ink and colour
    c = a[..., :3].astype('float32'); g = c.mean(2, keepdims=True); c = g + (c - g) * 1.16; c = 255 * (np.clip(c, 0, 255) / 255) ** 1.32 * np.array([1., .975, .92]); return np.dstack([np.clip(c, 0, 255), a[..., 3]]).astype('uint8')
ready = []
for n, a in pieces.items():
    a = trim(deepen(a) if n.startswith('cafe_') else a); h = 420 if n.startswith('cafe_') else TALL.get(n, 270 if not n.startswith("cloud") else 190); h = round(h * .9); w = max(1, round(a.shape[1] * h / a.shape[0]))
    al = a[..., 3:].astype('float32') / 255; k = cv2.resize((a[..., :3] * al).astype('float32'), (w, h), interpolation=cv2.INTER_AREA); q = cv2.resize(al, (w, h), interpolation=cv2.INTER_AREA)[..., None]
    rgb = k / np.maximum(q, 1e-3); solid = (q[..., 0] > .6).astype('uint8'); _, l = cv2.distanceTransformWithLabels(1 - solid, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); ys, xs = np.nonzero(solid); lut = np.zeros((l.max() + 1, 3), 'float32'); lut[l[ys, xs]] = rgb[ys, xs]
    ready.append((n, np.dstack([np.where(solid[..., None] > 0, rgb, lut[l]), q * 255])))
ready.sort(key=lambda t: -t[1].shape[0]); sheet = np.zeros((DEEP, SHEET, 4), 'float32'); x = y = 12; row = 0; where = {}
for n, a in ready:
    h, w = a.shape[:2]
    if x + w + 12 > SHEET: x = 12; y += row + 24; row = 0
    big = cv2.copyMakeBorder(a, 10, 10, 10, 10, cv2.BORDER_REPLICATE); big[:10, :, 3] = big[-10:, :, 3] = 0; big[:, :10, 3] = big[:, -10:, 3] = 0
    sheet[y - 10:y + h + 10, x - 10:x + w + 10] = big; where[n] = [x, y, w, h]; x += w + 24; row = max(row, h)
H = int(np.ceil((y + row + 12) / 64) * 64); assert H <= DEEP, H
p = os.path.join(ROOT, 'src', 'art', 'world', 'scenery.webp'); Image.fromarray(np.clip(sheet[:H], 0, 255).astype('uint8')).save(p, quality=86, method=6, exact=True)
json.dump(dict(size=[SHEET, H], kinds=KINDS, pieces=where), open(os.path.join(ROOT, 'src', 'site', 'data', 'scenery-atlas.json'), 'w'), separators=(',', ':')); print(len(where), 'pieces', SHEET, H, os.path.getsize(p) // 1024, 'KB')
