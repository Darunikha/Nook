"""Clean a sign board and letter it again, in perspective, so it sits in the painting."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
def letter(a, quad, text, color, font='candarab', ink_dark=True, thr=26, pad=.12, wob=1.0, lines=1):
    a = a.copy(); q = np.float32(quad); W = int(max(np.hypot(*(q[1]-q[0])), np.hypot(*(q[2]-q[3])))) * 4; H = int(max(np.hypot(*(q[3]-q[0])), np.hypot(*(q[2]-q[1])))) * 4
    M = cv2.getPerspectiveTransform(q, np.float32([[0,0],[W,0],[W,H],[0,H]])); board = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_CUBIC)
    base = cv2.medianBlur(board, 5); med = np.median(base.reshape(-1, 3), 0); d = np.abs(base.astype(float) - med).max(2); mask = cv2.dilate((d > thr).astype('uint8') * 255, np.ones((9, 9)))
    small = cv2.inpaint(cv2.resize(board, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.resize(mask, (W // 4, H // 4), interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA)
    if (cv2.resize(mask, (W // 4, H // 4)) > 0).mean() > .6: small[:] = med
    rng = np.random.default_rng(3); g = cv2.GaussianBlur(rng.normal(0, 1, (H // 4, W // 4)).astype('float32'), (0, 0), 1.2); g2 = cv2.GaussianBlur(rng.normal(0, 1, (H // 4, W // 4)).astype('float32'), (0, 0), 14)
    small = np.clip(small + (g / g.std() * 4 + g2 / g2.std() * 5)[..., None], 0, 255).astype('uint8'); clean = cv2.resize(small, (W, H), interpolation=cv2.INTER_CUBIC).astype(float)
    s = 10
    while True:
        f = ImageFont.truetype(f'C:/Windows/Fonts/{font}.ttf', s); b = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), text, font=f)
        if b[2] - b[0] > W * (1 - pad * 2) or b[3] - b[1] > H * (1 - pad * 1.6): break
        s += 2
    t = Image.new('L', (W, H)); ImageDraw.Draw(t).text(((W - b[2] - b[0]) / 2, (H - b[3] - b[1]) / 2), text, 255, font=f); t = np.asarray(t).astype('float32')
    n = lambda k: (lambda z: z / z.std())(cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype('float32'), (0, 0), k)); Y, X = np.mgrid[0:H, 0:W].astype('float32')
    t = cv2.remap(t, X + n(14) * 1.8 * wob, Y + n(14) * 1.8 * wob, cv2.INTER_LINEAR); t = cv2.GaussianBlur(t, (0, 0), .9) / 255 * np.clip(.93 + n(9) * .05, 0, 1)
    clean = clean * (1 - t[..., None]) + np.array(color, float) * t[..., None]
    edge = np.minimum.reduce([X, Y, W - 1 - X, H - 1 - Y]); al = np.clip(edge / 8, 0, 1).astype('float32'); inv = np.linalg.inv(M); hw = (a.shape[1], a.shape[0])
    k = 1; back = cv2.warpPerspective(cv2.GaussianBlur(clean, (0, 0), 1.0), inv, hw, flags=cv2.INTER_AREA); m = cv2.warpPerspective(al, inv, hw, flags=cv2.INTER_AREA)[..., None]
    return np.clip(a * (1 - m) + back * m, 0, 255).astype('uint8')
FIX = {
 'kyoto_2': ([(341,594),(484,567),(488,597),(346,622)], 'KOMOREBI', (45,30,22)),
 'hanoi_3': ([(292,511),(465,449),(469,502),(295,563)], 'MƯA NHỎ', (232,206,130)),
 'reykjavik_3': ([(272,621),(421,589),(425,629),(274,657)], 'HLÝJA', (40,42,52)),
 'vancouver_1': ([(704,782),(830,773),(830,799),(706,814)], 'CEDAR & SALT', (50,32,24)),
}
if __name__ == '__main__':
    out = []
    for n, (q, t, c) in FIX.items():
        a = np.asarray(Image.open(f'out/{n}.png').convert('RGB')); b = letter(a, q, t, c, font='segoeuib' if n == 'hanoi_3' else 'candarab'); Image.fromarray(b).save(f'out/{n}F.png')
        x, y = np.min(q, 0).astype(int) - 40; X, Y = np.max(q, 0).astype(int) + 40; out.append(Image.fromarray(b[y:Y, x:X]).resize(((X - x) * 3, (Y - y) * 3)))
    S = Image.new('RGB', (1700, 900), 'white'); p = [(0, 0), (850, 0), (0, 450), (850, 450)]
    for i, o in enumerate(out): S.paste(o, p[i])
    S.save('s2.png')
