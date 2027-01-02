"""reading pictures, and lining a painting up with the photograph it was painted from"""
import cv2, numpy as np
from stand_say import SAY
def srgb(p): return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype('f4') / 255
def painting(f, cafe, photo):
    """a painting; the views that are mostly sky (stand_say.py, strip) are left blank wherever the room has nothing"""
    im = srgb(f); top = SAY.get(cafe, {}).get('strip', {}).get(photo[-7:-4])
    if top is None: return im
    im = np.concatenate([np.ones((top, *im.shape[1:]), 'f4'), im]); some = cv2.dilate((np.load(photo[:-4] + '_z.npy') < 1e3).astype('u1'), np.ones((9, 9), 'u1')); return np.where(cv2.resize(some, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST)[..., None] > 0, im, 1).astype('f4')
def settle(im, guide):
    """the painter's hand wanders by a few pixels: slide the paint back under the shapes it was painted from"""
    h, w = im.shape[:2]; guide = cv2.resize(guide, (w, h), interpolation=cv2.INTER_CUBIC)
    def lines(a):
        g = cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), (0, 0), 1.2); e = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)); e = e / (cv2.GaussianBlur(e, (0, 0), 24) + .02); return (np.clip(cv2.GaussianBlur(e, (0, 0), 1.6) / 3, 0, 1) * 255).astype('u1')
    a, b = lines(guide), lines(im); d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setPatchSize(16); d.setPatchStride(4); f = d.calc(a, b, None); far = np.linalg.norm(f, axis=2, keepdims=True); trust = cv2.GaussianBlur(a.astype('f4') / 255, (0, 0), 3)[..., None] * (far < 14) + 1e-4
    f = cv2.GaussianBlur(f * trust, (0, 0), 9) / cv2.GaussianBlur(trust, (0, 0), 9)[..., None]; f *= np.minimum(1, 16 / (np.linalg.norm(f, axis=2, keepdims=True) + 1e-6)); X, Y = np.meshgrid(np.arange(w, dtype='f4'), np.arange(h, dtype='f4')); out = cv2.remap(im, X + f[..., 0].astype('f4'), Y + f[..., 1].astype('f4'), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    c = lambda q: float(np.corrcoef(a.ravel(), lines(np.clip(q, 0, 1)).ravel())[0, 1]); was, now = c(im), c(out); print(f'lined up by {np.linalg.norm(f, axis=2).mean():.1f} px, match {was:.2f} -> {now:.2f}', flush=True); return np.clip(out, 0, 1) if now > was else im

def straight(im, guide, big=2, local=True):
    """the same, for paintings that are looked at directly: the whole sheet is stretched evenly first and only then nudged, very gently, so
    that a straight shelf stays straight. Comes back `big` times as large, a little crisper"""
    h, w = im.shape[:2]; guide = cv2.resize(guide, (w, h), interpolation=cv2.INTER_AREA)
    def lines(a, s=1.2, t=1.6):
        g = cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 1), cv2.COLOR_RGB2GRAY), (0, 0), s); e = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)); e = e / (cv2.GaussianBlur(e, (0, 0), 24) + .02); return (np.clip(cv2.GaussianBlur(e, (0, 0), t) / 3, 0, 1) * 255).astype('u1')
    X, Y = np.meshgrid(np.arange(w, dtype='f4'), np.arange(h, dtype='f4')); x, y = X / w * 2 - 1, Y / h * 2 - 1; terms = np.stack([np.ones_like(x), x, y, x * y, x * x, y * y, x ** 3, y ** 3, x * x * y, x * y * y], -1); F = np.zeros((h, w, 2), 'f4'); a = lines(guide); score = lambda f: float(np.corrcoef(a.ravel(), lines(cv2.remap(im, X + f[..., 0], Y + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)).ravel())[0, 1])
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setPatchSize(16); d.setPatchStride(4); was = now = score(F)
    def step(f, keep):
        nonlocal F, now
        q = score(F + f)
        if q > now and np.abs(F + f).max() < 45: F = F + f; now = q
    for turn in range(6 if local else 4):
        b = lines(cv2.remap(im, X + F[..., 0], Y + F[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)); f = d.calc(a, b, None); t = (a.astype('f4') / 255) ** 1.5; s = slice(None, None, 6)
        if turn < 4:   # one smooth stretch for the whole sheet
            n = 3 if turn == 0 else 10; A = terms[s, s, :n].reshape(-1, n); B = f[s, s].reshape(-1, 2); k = t[s, s].ravel()
            for _ in range(8): sol = np.linalg.lstsq(A * k[:, None], B * k[:, None], rcond=None)[0]; k = t[s, s].ravel() / (1 + (np.linalg.norm(A @ sol - B, axis=1) / 2) ** 2)
            step((terms[..., :n] @ sol).astype('f4'), n)
        else:
            t = t * (np.linalg.norm(f, axis=2) < 7) + 1e-4; g = cv2.GaussianBlur(f * t[..., None], (0, 0), 34) / cv2.GaussianBlur(t, (0, 0), 34)[..., None]; step(g.astype('f4'), 0)
    print(f'lined up by {np.linalg.norm(F, axis=2).mean():.1f} px, match {was:.2f} -> {now:.2f}', flush=True)
    if big == 0: return now, was   # only asked how well it fits
    F = cv2.resize(F, None, fx=big, fy=big, interpolation=cv2.INTER_CUBIC); X, Y = np.meshgrid((np.arange(w * big, dtype='f4') + .5) / big - .5, (np.arange(h * big, dtype='f4') + .5) / big - .5)
    out = cv2.remap(im, X + F[..., 0], Y + F[..., 1], cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); return np.clip(out + (out - cv2.GaussianBlur(out, (0, 0), 1.6)) * .7, 0, 1)
