"""python harbour.py <work folder> <paintings folder> [--again sNN ...]
Salt Light only, once after painting and before stand.py: some of its views came out paler than others. What colour the first views give each thing in
the model is learnt from them, and every view is brought towards it, then all are deepened a little: cream boards, sea green, awning blue.
The untouched paintings are kept in <paintings folder>/old3/salt_raw."""
import glob, os, shutil, sys
import cv2, numpy as np
from align import painting, srgb, straight
W, OUT = sys.argv[1:3]; RAW = f'{OUT}/old3/salt_raw'; os.makedirs(RAW, exist_ok=True); again = sys.argv[4:] if '--again' in sys.argv else []
for f in glob.glob(f'{OUT}/salt_s??.png'):
    b = os.path.basename(f)
    if not os.path.exists(f'{RAW}/{b}') or b[5:8] in again: shutil.copy(f, f'{RAW}/{b}')
def pair(q):
    g = srgb(f'{W}/stand/{q}.png').astype('f4'); p = painting(f'{RAW}/salt_{q}.png', 'salt', f'{W}/stand/{q}.png').astype('f4')
    return cv2.resize(g, (p.shape[1], p.shape[0]), interpolation=cv2.INTER_AREA), p
def soft(a, r=9): return cv2.GaussianBlur(a, (0, 0), r)
def terms(c):
    r, g, b = [c[..., i] for i in range(3)]; return np.stack([np.ones_like(r), r, g, b, r * r, g * g, b * b, r * g, g * b, r * b, r ** 3, g ** 3, b ** 3], -1)
A, B = [], []
for q in ('s00', 's12', 's13', 's14', 's11'):
    if not os.path.exists(f'{RAW}/salt_{q}.png'): continue
    g, p = pair(q); A.append(terms(soft(g))[::6, ::6].reshape(-1, 13)); B.append(soft(p)[::6, ::6].reshape(-1, 3))
A, B = np.concatenate(A), np.concatenate(B); K = np.linalg.solve(A.T @ A + np.eye(13) * len(A) * 1e-5, A.T @ B)
for f in sorted(glob.glob(f'{RAW}/salt_s??.png')):
    q = f[-7:-4]; g, p = pair(q); out = (g.min(-1) > .96).astype('f4'); want = np.clip(terms(soft(g)) @ K, .1, 1).astype('f4')
    k = np.clip((want / np.maximum(soft(p), .05)) ** .7, .55, 1.2).astype('f4')
    k = np.stack([cv2.ximgproc.guidedFilter(g, k[..., i], 16, 4e-3) if hasattr(cv2, 'ximgproc') else cv2.GaussianBlur(k[..., i], (0, 0), 6) for i in range(3)], -1)
    m = p * k; l = m.mean(-1, keepdims=True); m = np.clip(l + (m - l) * 1.1, 0, 1); m = np.clip(m, 0, 1) ** 1.12 * np.array([1, .988, .97], 'f4')
    if q[1] == '4':   # on the deck, what is white in the model stays white: no blue railings
        cold = np.clip((p[..., 2] - p[..., 0]) * 14, 0, 1) * np.clip((g[..., 0] - g[..., 2]) * 40 + 1, 0, 1) * (g.min(-1) > .3); cold = soft(cold, 1.2)[..., None] * .8; l = m.mean(-1, keepdims=True); m = m * (1 - cold) + np.clip(l + (1 - l) * .45, 0, 1) * np.array([1, .99, .965], 'f4') * cold
    o = soft(out, 3)[..., None]; m = m * (1 - o) + p * o
    im = (np.clip(m, 0, 1) * 255 + .5).astype('u1'); cv2.imwrite(f'{OUT}/salt_{q}.png', im[..., ::-1])
print('done')
