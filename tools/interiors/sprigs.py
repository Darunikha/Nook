"""python sprigs.py <paintings folder> <art folder> kind=file:keep[:cut] ...: cuts the painted leaves off their white paper and packs them on one sheet, stems at the bottom centre. `keep` is how much of the height to keep, from the top, so long stems can go; `cut` is how strong the paint must be to count (higher for inked ones, so the loose wash around them goes)"""
import sys, json, cv2, numpy as np
from scipy import ndimage as nd
G, OUT = sys.argv[1:3]; C = 512; kinds = []; cells = []
for a in sys.argv[3:]:
    k, f = a.split('='); f, keep, *cut = f.split(':'); flower = k in ('geranium', 'peony', 'rose', 'white', 'lilac', 'blossom', 'bloom', 'azalea', 'hydrangea', 'jacaranda', 'orange', 'protea', 'agapanthus', 'maple', 'lupin', 'daisy', 'bougain', 'whitebou', 'hibiscus', 'lily'); im = cv2.cvtColor(cv2.imread(f'{G}/{f}.png'), cv2.COLOR_BGR2RGB).astype('f4') / 255; paper = np.median(np.concatenate([im[:12].reshape(-1, 3), im[:, :12].reshape(-1, 3), im[:, -12:].reshape(-1, 3)]), 0)
    im = im * np.float32([.74, .97, .66]) + np.float32([.26, .03, .34]) * im.min(2, keepdims=True) ** 3 if cut and k == 'bamboo' else im
    d = np.clip(paper - im, 0, 1).max(2) + .5 * (im.max(2) - im.min(2)); solid = cv2.GaussianBlur(d, (0, 0), .8) > (float(cut[0]) if cut else .05 if flower else .085); lab, n = nd.label(~solid); edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    size = nd.sum(~solid, lab, range(n + 1)); warm = f.startswith('wm_'); pale = nd.mean(d, lab, range(1, n + 1)); bg = np.isin(lab, list(edge) + [i for i in range(1, n + 1) if size[i] > (150 if not flower else 90 if k in ('daisy', 'lily') and pale[i - 1] < .035 else 1e9) or (warm and size[i] > 25 and pale[i - 1] < .03)]) ; m = ~bg; lab, n = nd.label(nd.binary_dilation(m, iterations=3)); size = nd.sum(m, lab, range(n + 1)); m &= np.isin(lab, [i for i in range(1, n + 1) if size[i] > .04 * m.sum()])
    top, low = np.where(m.any(1))[0][[0, -1]]; m[int(top + (low - top) * float(keep)):] = False; lab, n = nd.label(m); m = lab == 1 + np.argmax(nd.sum(m, lab, range(1, n + 1)))
    alpha = cv2.GaussianBlur(nd.binary_erosion(m).astype('f4'), (0, 0), .9); col = im.copy(); ix = nd.distance_transform_edt(~nd.binary_erosion(m, iterations=3), return_distances=False, return_indices=True); near = cv2.GaussianBlur(col[ix[0], ix[1]], (0, 0), 1.); e = nd.binary_erosion(m, iterations=2)[..., None]; col = np.where(e, col, near)
    if warm and not flower: col = col * np.float32([.86, .84, .8])   # deeper greens, to sit in lamplight
    ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); foot = xs[ys > y1 - 8].mean(); half = max(foot - x0, x1 - foot, (y1 - y0) / 2) + 4; s = (C - 12) / max(2 * half, y1 - y0 + 8)
    M = np.float32([[s, 0, C / 2 - foot * s], [0, s, C - 4 - y1 * s]]); q = cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC; al = cv2.warpAffine(alpha, M, (C, C), flags=q); co = cv2.warpAffine(col, M, (C, C), flags=q, borderMode=cv2.BORDER_REPLICATE); kinds.append(k); cells.append(np.dstack([co, al])); print(k, round(s, 2), 'covers', round(float(al.mean()), 2))
rows = -(-len(cells) // 4); sheet = np.zeros((rows * C, 4 * C, 4), 'f4')
for i, c in enumerate(cells): sheet[i // 4 * C:(i // 4 + 1) * C, i % 4 * C:(i % 4 + 1) * C] = c
from PIL import Image
Image.fromarray((sheet.clip(0, 1) * 255).astype('u1'), 'RGBA').save(f'{OUT}/sprigs.webp', quality=88, method=6, exact=True); json.dump(dict(kinds=kinds, rows=rows), open(f'{OUT}/sprigs.json', 'w'))
