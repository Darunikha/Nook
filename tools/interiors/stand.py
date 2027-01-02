"""python stand.py <café> <work folder> <paintings folder> <art folder> [only these seats]
Joins the paintings made from each seat into one picture all the way round it, <art folder>/stand-<n>.webp: 360 degrees wide, from LOW to HIGH
degrees up. The page lays it on the real room from where you sit, so what you see is the drawing itself and not a blend of several."""
import json, os, sys
import cv2, numpy as np
from align import painting, srgb, straight
NAME, W, PAINT, ART = sys.argv[1:5]; LOW, HIGH, WIDE = -62, 52, 5120; TALL = round(WIDE / 360 * (HIGH - LOW)); views = json.load(open(f'{W}/stand/views.json')); TRIM = .045
def round_(v, im, yaw0):
    """the painting as seen on the inside of a ball, and where it reaches"""
    e, l = np.array(v['eye']), np.array(v['look']); f = (l - e) / np.linalg.norm(l - e); r = np.cross(f, [0, 0, 1]); r /= np.linalg.norm(r); u = np.cross(r, f); h, w = im.shape[:2]; t = np.tan(np.radians(v['fov'] / 2))
    a = yaw0 - np.radians((np.arange(WIDE) + .5) / WIDE * 360 - 180); p = np.radians(HIGH - (np.arange(TALL) + .5) / TALL * (HIGH - LOW)); a, p = np.meshgrid(a, p); d = np.stack([np.cos(a) * np.cos(p), np.sin(a) * np.cos(p), np.sin(p)], -1)
    z = d @ f; x = d @ r / np.maximum(z, .05) / t / (w / h); y = -(d @ u) / np.maximum(z, .05) / t; ok = (z > .05) & (abs(x) < 1 - TRIM * 2) & (abs(y) < 1 - TRIM * 2)
    return cv2.remap(im, ((x + 1) / 2 * w - .5).astype('f4'), ((y + 1) / 2 * h - .5).astype('f4'), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), ok
os.makedirs(ART, exist_ok=True)
for n in sorted({v['stand'] for v in views} & ({int(x) for x in sys.argv[5:]} or set(range(9)))):
    vs = [v for v in views if v['stand'] == n]; d = np.array(vs[0]['look']) - vs[0]['eye']; yaw0 = np.arctan2(d[1], d[0]); I, M = [], []
    for v in vs:
        q = f"s{n}{v['k']}"; f = f'{PAINT}/{NAME}_{q}.png'
        if not os.path.exists(f): print('missing', q); continue
        im = straight(painting(f, NAME, f'{W}/stand/{q}.png'), srgb(f'{W}/stand/{q}.png'), local=(NAME, q) != ('salt', 's40'))   # a lone post against the sky must not be bent
        a, m = round_(v, im, yaw0); I.append(a); M.append(m)
    inner = cv2.erode(np.pad(M[0].astype('u1'), 1), np.ones((3, 3), 'u1'), iterations=70)[1:-1, 1:-1] > 0; M = [M[0]] + [m & ~inner for m in M[1:]]   # straight ahead there is one unbroken drawing
    # one light for all: the first picture stays as it is, the others are brought to it a little at a time, where they show the same thing
    small = [cv2.resize(cv2.GaussianBlur(a, (0, 0), 12), None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA) for a in I]; sm = [cv2.resize(m.astype('u1'), (s.shape[1], s.shape[0]), interpolation=cv2.INTER_NEAREST) > 0 for m, s in zip(M, small)]
    k = len(I); A, B = [], []
    for i in range(k):
        for j in range(i):
            o = sm[i] & sm[j] & (small[i].min(-1) > .06) & (small[j].min(-1) > .06) & (small[i].mean(-1) < .93)
            if o.sum() < 200: continue
            r = np.zeros(k); r[i], r[j] = 1, -1; g = np.sqrt(o.sum()); A.append(r * g); B.append(np.median(np.log(small[j][o]) - np.log(small[i][o]), 0) * g)
    for i in range(k): r = np.zeros(k); r[i] = 1e4 if i == 0 else 25; A.append(r); B.append(np.zeros(3))
    G = np.clip(np.exp(np.linalg.lstsq(np.array(A), np.array(B), rcond=None)[0]), .75, 1.3); print('stand', n, 'light', G.mean(1).round(2), flush=True)
    if NAME in ('hoshino', 'mua', 'tango', 'jacaranda', 'riad', 'lastpage', 'cedar', 'buna', 'flores', 'lane', 'alpen'): G = np.clip(G.mean(1, keepdims=True) * (G / G.mean(1, keepdims=True)) ** .5, .8, 1.25); I = [np.clip(a * g, 0, 1) for a, g in zip(I, G.astype('f4'))]   # a dark room: lifting its shadows would stain them with colour
    else: I = [np.clip(1 - (1 - a) * (1 + (1 - g) * 1.0) if (g > 1).all() else a * g, 0, 1) for a, g in zip(I, G.astype('f4'))]
    # cut along lines where neighbours agree, then blend across the cut
    q = .25; si = [cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA).astype('f4') * 255 for a in I]; ms = [cv2.UMat(cv2.resize(m.astype('u1') * 255, (s.shape[1], s.shape[0]), interpolation=cv2.INTER_NEAREST)) for m, s in zip(M, si)]
    ms = cv2.detail_GraphCutSeamFinder('COST_COLOR_GRAD').find(si, [(0, 0)] * k, ms)
    near = np.stack([cv2.GaussianBlur(cv2.resize((c.get() if hasattr(c, 'get') else c), (WIDE, TALL), interpolation=cv2.INTER_LINEAR).astype('f4'), (0, 0), 2) * m + m * .01 for c, m in zip(ms, M)]); pick = near.argmax(0); some = np.stack(M).any(0)
    bl = cv2.detail_MultiBandBlender(0, 4); bl.prepare((0, 0, WIDE, TALL))
    for i, a in enumerate(I): bl.feed((a * 255).astype('i2'), ((pick == i) & M[i]).astype('u1') * 255, (0, 0))
    out, _ = bl.blend(None, None); out = np.clip(out, 0, 255).astype('u1'); al = cv2.distanceTransform(some.astype('u1'), cv2.DIST_L2, 5); al = (np.clip(al / 60, 0, 1) * 255).astype('u1')
    # past its edge the picture fades into the room's own paint
    from scipy.ndimage import distance_transform_edt as edt
    j = edt(~some, return_distances=False, return_indices=True); out = out[j[0], j[1]]
    from PIL import Image
    pic = Image.fromarray(np.dstack([out, al])); pic.save(f'{ART}/stand-{n}.webp', quality=88, method=6, exact=True); pic.resize((WIDE // 2, TALL // 2), Image.LANCZOS).save(f'{ART}/stand-{n}-small.webp', quality=86, method=6, exact=True); print(n, os.path.getsize(f'{ART}/stand-{n}.webp') // 1024, 'KB', round(float(some.mean()) * 100), '% covered', flush=True)
