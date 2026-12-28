import numpy as np, cv2, os
from PIL import Image, ImageFilter
from letter import letter, FIX
FIX['buenosaires_23'] = ([(230,589),(405,529),(407,560),(232,613)], 'EL ÚLTIMO TANGO', (228,184,80))
for n, (q, t, c) in FIX.items(): Image.fromarray(letter(np.asarray(Image.open(f'out/{n}.png').convert('RGB')), q, t, c, font='segoeuib' if n == 'hanoi_3' else 'candarab')).save(f'out/{n}F.png')
PICK = dict(paris='t2_12', kyoto='kyoto_2F', edinburgh='edinburgh_2', tuscany='tuscany_3', naxos='naxos_3', reykjavik='reykjavik_3F', hanoi='hanoi_3F', jaipur='jaipur_3', tokyo='tokyo_2', newyork='newyork_23', mexico='mexico_3', vancouver='vancouver_1F', buenosaires='buenosaires_23F', cartagena='cartagena_1', melbourne='melbourne_21', marrakech='marrakech_1', capetown='capetown_21', sydney='sydney_2', queenstown='queenstown_1', addis='addis_2')
OUT = 'C:/nook/src/art'; os.makedirs('cards', exist_ok=True)
for n, p in PICK.items():
    a = np.asarray(Image.open(f'out/{p}.png').convert('RGB')).astype('float32'); h, w = a.shape[:2]; r = w / h
    # even out the paper (it drifts from corner to corner), then make it white so the card's own paper shows
    pts = [(slice(0, 24), slice(0, 24)), (slice(0, 24), slice(-24, None)), (slice(-24, None), slice(0, 24)), (slice(-24, None), slice(-24, None))]
    c = np.float32([np.median(a[s].reshape(-1, 3), 0) for s in pts]); paper = cv2.resize(c.reshape(2, 2, 3), (w, h), interpolation=cv2.INTER_LINEAR)
    a = np.clip(a / (paper - 3) * 255, 0, 255)
    m = cv2.GaussianBlur((255 - a.min(2)), (0, 0), 6) > 14; m = cv2.morphologyEx(m.astype('uint8'), cv2.MORPH_OPEN, np.ones((45, 45), 'uint8'))
    ys, xs = np.nonzero(m); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); pad = w * .022; cw = max(x1 - x0 + 2 * pad, (y1 - y0 + 2 * pad) * r); cw = min(cw, w); ch = cw / r
    X = min(max(0, (x0 + x1 - cw) / 2), w - cw); Y = min(max(0, (y0 + y1 - ch) / 2), h - ch)
    im = Image.fromarray(a.astype('uint8')); W, H = (1000, 1250) if r < 1 else (1500, 1000)
    big = im.resize((W, H), Image.LANCZOS, box=(X, Y, X + cw, Y + ch)).filter(ImageFilter.UnsharpMask(1.2, 45, 2))
    for s in (W, 550 if r < 1 else 825, 240 if r < 1 else 300):
        o = big if s == W else big.resize((s, round(H * s / W)), Image.LANCZOS); f = f'{OUT}/{n}-{s}.webp'; o.save(f, quality=82, method=6)
    big.save(f'cards/{n}.png'); print(n, round(cw / w, 2), os.path.getsize(f'{OUT}/{n}-{W}.webp') // 1024, 'KB')
S = Image.new('RGB', (2000, 1700), 'white'); x = y = 0
for n in PICK:
    im = Image.open(f'cards/{n}.png'); im = im.resize((round(im.width * 410 / im.height), 410))
    if x + im.width > 2000: x = 0; y += 420
    S.paste(im, (x, y)); x += im.width + 6
S.save('s1.png')
