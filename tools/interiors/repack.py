"""python repack.py <work folder> [layer]: shares the texture out again, so that ground lying far outside the room does not eat the sharpness of what you sit next to.
Moves each island of the texture (never bends it) and carries the baked pictures along. Run once, between make.py and project.py."""
import sys, os, json, numpy as np, cv2
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
W = sys.argv[1]; views = json.load(open(f'{W}/views.json')); eyes = np.array([v['eye'] for v in views]); PAD = 4 / 4096
for L in sys.argv[2:] or ['shell']:
    z = dict(np.load(f'{W}/{L}.npz')); uv = z['uv'].astype('f8'); tri = z['tri']; n = len(uv); p = z['co'][z['lv']]
    key = np.unique(np.round(np.concatenate([uv * 16384, z['lv'][:, None]], 1)).astype('i8'), axis=0, return_inverse=True)[1].ravel(); m = key.max() + 1; e = np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]]]); C = connected_components(coo_matrix((np.ones(len(e)), (key[e[:, 0]], key[e[:, 1]])), (m, m)), False)[1][key]; k = C.max() + 1
    lo = np.full((k, 2), 9.); hi = -lo; np.minimum.at(lo, C, uv); np.maximum.at(hi, C, uv); size = hi - lo
    a = p[tri]; area = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1) / 2; big = np.zeros(k); np.add.at(big, C[tri[:, 0]], area); near = np.full(k, 99.); np.minimum.at(near, C, np.min([np.linalg.norm(p - q, axis=1) for q in eyes], 0)); low = np.full(k, 9.); np.minimum.at(low, C, p[:, 2]); high = np.full(k, -9.); np.maximum.at(high, C, p[:, 2])
    nr = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); mid = a.mean(1); vn = z['nrm'][tri].mean(1); nr = nr * np.sign((nr * vn).sum(1))[:, None]; seen = np.zeros(k, bool)
    for q in eyes: seen[C[tri[((q - mid) * nr).sum(1) > 0][:, 0]]] = True
    give = np.where(~seen, .2, np.where(big > 40, .36, np.where(near < 1.4, 1.5, np.where(near < 3, 1.15, 1.))))   # turned away from everywhere you can be; enormous ground; right beside you
    def pack(s):
        w = np.minimum(size * (give * s)[:, None], 1) + 2 * PAD; turn = w[:, 1] > w[:, 0]; w[turn] = w[turn][:, ::-1]; at = np.zeros((k, 2)); sky = [(0., 0., 1.)]   # skyline: (x, height, width)
        for i in np.lexsort((-w[:, 0], -w[:, 1])):
            best = None
            for j, (x, _, _) in enumerate(sky):
                if x + w[i, 0] > 1: break
                h = 0; r = x + w[i, 0]
                for (x2, y2, w2) in sky[j:]:
                    if x2 >= r - 1e-9: break
                    h = max(h, y2)
                if best is None or h < best[0] - 1e-9: best = (h, x)
            if best is None or best[0] + w[i, 1] > 1: return None
            h, x = best; at[i] = x, h; r = x + w[i, 0]; new = []
            for (x2, y2, w2) in sky:
                if x2 + w2 <= x + 1e-9 or x2 >= r - 1e-9: new.append((x2, y2, w2)); continue
                if x2 < x - 1e-9: new.append((x2, y2, x - x2))
                if x2 + w2 > r + 1e-9: new.append((r, y2, x2 + w2 - r))
            sky = sorted(new + [(x, h + w[i, 1], w[i, 0])])
        return at, turn
    a, b = .3, 6.
    for _ in range(12):
        s = (a + b) / 2; q = pack(s)
        if q: a, good = s, q
        else: b = s
    at, turn = good; sc = give * a; print(L, k, 'islands; the room is', round(a, 2), 'times as sharp')
    q = (uv - lo[C]) * sc[C][:, None]; t = turn[C]; q[t] = np.stack([q[t][:, 1], size[C[t], 0] * sc[C[t]] - q[t][:, 0]], 1); new = q + at[C] + PAD; z['uv'] = new.astype(z['uv'].dtype)
    # carry the baked pictures: for every new texel, where it was
    N = 2048; mx = np.zeros((N, N), 'f4'); my = np.zeros((N, N), 'f4')
    for i in range(k):
        w = size[i] * sc[i]; w = w[::-1] if turn[i] else w; x0, y0 = np.floor(at[i] * N).astype(int); x1, y1 = np.ceil((at[i] + w + 2 * PAD) * N).astype(int); X, Y = np.meshgrid((np.arange(x0, min(x1, N)) + .5) / N, (np.arange(y0, min(y1, N)) + .5) / N); X = X - at[i, 0] - PAD; Y = Y - at[i, 1] - PAD
        if turn[i]: X, Y = size[i, 0] * sc[i] - Y, X
        mx[y0:y1, x0:x1] = lo[i, 0] + X / sc[i]; my[y0:y1, x0:x1] = lo[i, 1] + Y / sc[i]
    for f in ('day', 'lamp', 'glow'):
        g = f'{W}/{L}_{f}.png'
        if os.path.exists(g): im = cv2.imread(g); h = im.shape[0]; cv2.imwrite(g, cv2.remap(im, (mx * h - .5)[::-1], ((1 - my) * h - .5)[::-1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    np.savez(f'{W}/{L}.npz', **z)
