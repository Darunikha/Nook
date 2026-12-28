"""cut(path) -> RGBA of the little building, white paper round it gone"""
import cv2, numpy as np
from PIL import Image
def cut(p, low=238, sat=12, holes=False):
    a = np.asarray(Image.open(p).convert('RGB')).astype('float32'); h, w = a.shape[:2]
    corner = np.median(np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3)]), 0); a = np.clip(a / corner * 255, 0, 255)
    paper = ((a.min(2) > low) & (a.max(2) - a.min(2) < sat)).astype('uint8'); n, l, st, _ = cv2.connectedComponentsWithStats(paper, connectivity=4)
    edge = set(np.unique(np.concatenate([l[0], l[-1], l[:, 0], l[:, -1]]))) - {0}; out = np.isin(l, list(edge))
    if holes: out |= np.isin(l, [i for i in range(1, n) if st[i, 4] > 260 and a[l == i].min(1).mean() > 249])
    solid = (~out).astype('uint8')
    solid = cv2.morphologyEx(solid, cv2.MORPH_OPEN, np.ones((3, 3), 'uint8')); n, l, st, _ = cv2.connectedComponentsWithStats(solid, connectivity=8); big = st[1:, 4].max()
    keep = np.isin(l, [i for i in range(1, n) if st[i, 4] > max(60, big * .0004)]) ; main = l == 1 + st[1:, 4].argmax()
    near = cv2.dilate(main.astype('uint8'), np.ones((41, 41), 'uint8')) > 0; keep &= near
    al = np.clip((cv2.GaussianBlur(keep.astype('float32'), (0, 0), 1.2) - .5) / .4, 0, 1)
    ys, xs = np.nonzero(al > .1); m = 4; s = (slice(max(0, ys.min() - m), ys.max() + m), slice(max(0, xs.min() - m), xs.max() + m))
    return Image.fromarray(np.dstack([a * np.array([.985, .965, .93]), al * 255]).astype('uint8')[s])
def board(items, f, H=430, bg=(178, 178, 116), W=2000):
    from PIL import ImageDraw
    S = Image.new('RGB', (W, 2600), bg); d = ImageDraw.Draw(S); x = y = 0
    for n, i in items:
        i = i.resize((round(i.width * H / i.height), H), Image.LANCZOS)
        if x + i.width > W: x = 0; y += H + 18
        S.paste(i, (x, y), i if i.mode == 'RGBA' else None); d.text((x + 4, y + H + 2), n, fill='black'); x += i.width + 10
    S.crop((0, 0, W, y + H + 18)).save(f)
