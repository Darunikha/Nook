"""python project.py <café> <work folder> <paintings folder> [size]
Lays the paintings back on to the model. Every spot of the texture looks for the paintings that can see it and takes its colour from the best;
spots no painting can see use the baked light, tinted to match the paint. Writes <layer>_paint.png."""
import os, sys, json, math
import numpy as np, cv2, torch, torch.nn.functional as F, ast
NAME, W, PAINT = sys.argv[1:4]; N = int(sys.argv[4]) if len(sys.argv) > 4 else 4096; dev = os.environ.get('DEV', 'cuda')
P = lambda f: os.path.join(W, f); views = json.load(open(P('views.json')))

def atlas(L):
    """where in the room is each texel, and which way does it face"""
    z = np.load(P(L + '.npz')); tri = z['tri']; co = z['co'][z['lv']]; uv = z['uv'] * N; uv[:, 1] = N - uv[:, 1]; nr = z['nrm']
    pos = np.zeros((N, N, 3), 'f4'); nor = np.zeros((N, N, 3), 'f4'); m = np.zeros((N, N), bool)
    for t in tri:
        a, b, c = uv[t]; x0, y0 = np.floor(np.minimum(np.minimum(a, b), c) - 1).astype(int); x1, y1 = np.ceil(np.maximum(np.maximum(a, b), c) + 1).astype(int); x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, N), min(y1, N)
        d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(d) < 1e-9 or x1 <= x0 or y1 <= y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); v = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; w = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d; u = 1 - v - w
        L1, L2, L3 = (np.linalg.norm(q) for q in (c - b, a - c, b - a)); ar = abs(d); e = .8; ok = (u > -e * L1 / ar) & (v > -e * L2 / ar) & (w > -e * L3 / ar); s = (slice(y0, y1), slice(x0, x1)); inside = (u >= 0) & (v >= 0) & (w >= 0); ok &= inside | ~m[s]
        if not ok.any(): continue
        k = np.stack([u[ok], v[ok], w[ok]], 1).astype('f4'); pos[s][ok] = k @ co[t]; nor[s][ok] = k @ nr[t]; m[s] |= ok
    return pos, nor, m

def srgb(p): return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype('f4') / 255
def settle(im, guide):
    """the painter's hand wanders by a few pixels: slide the paint back under the shapes it was painted from"""
    h, w = im.shape[:2]; guide = cv2.resize(guide, (w, h), interpolation=cv2.INTER_CUBIC)
    def lines(a):
        g = cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), (0, 0), 1.2); e = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)); e = e / (cv2.GaussianBlur(e, (0, 0), 24) + .02); return (np.clip(cv2.GaussianBlur(e, (0, 0), 1.6) / 3, 0, 1) * 255).astype('u1')
    a, b = lines(guide), lines(im); d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); d.setPatchSize(16); d.setPatchStride(4); f = d.calc(a, b, None); far = np.linalg.norm(f, axis=2, keepdims=True); trust = cv2.GaussianBlur(a.astype('f4') / 255, (0, 0), 3)[..., None] * (far < 14) + 1e-4
    f = cv2.GaussianBlur(f * trust, (0, 0), 9) / cv2.GaussianBlur(trust, (0, 0), 9)[..., None]; f *= np.minimum(1, 16 / (np.linalg.norm(f, axis=2, keepdims=True) + 1e-6)); X, Y = np.meshgrid(np.arange(w, dtype='f4'), np.arange(h, dtype='f4')); out = cv2.remap(im, X + f[..., 0].astype('f4'), Y + f[..., 1].astype('f4'), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    c = lambda q: float(np.corrcoef(a.ravel(), lines(np.clip(q, 0, 1)).ravel())[0, 1]); was, now = c(im), c(out); print(f'lined up by {np.linalg.norm(f, axis=2).mean():.1f} px, match {was:.2f} -> {now:.2f}', flush=True); return np.clip(out, 0, 1) if now > was else im
def blur(t, s): k = int(s * 3) * 2 + 1; g = torch.exp(-(torch.arange(k, device=t.device) - k // 2) ** 2 / (2 * s * s)); g = g / g.sum(); c = t.shape[1]; t = F.conv2d(F.pad(t, (k // 2,) * 2 + (0, 0), 'replicate'), g.view(1, 1, 1, k).expand(c, 1, 1, k), groups=c); return F.conv2d(F.pad(t, (0, 0) + (k // 2,) * 2, 'replicate'), g.view(1, 1, k, 1).expand(c, 1, k, 1), groups=c)

def wash(X, N):
    """pigment that settled unevenly, for the spots no painting reached: soft blooms, streaks and grain"""
    g = torch.Generator(dev).manual_seed(3); T3 = torch.rand(1, 1, 48, 48, 48, device=dev, generator=g); out = 0
    for f, a in ((.9, .10), (2.7, .09), (8., .06), (26., .05)):
        out = out + a * (torch.cat([F.grid_sample(T3, (((p * f / 24) % 2) - 1)[None, None, None], mode='bilinear', padding_mode='reflection', align_corners=True)[0, 0, 0, 0] for p in X.split(2000000)]) - .5) * 2
    return (1 + out)[:, None] * torch.tensor([1., 1., 1.], device=dev) + out[:, None] * torch.tensor([.12, 0., -.18], device=dev)
for L in ('shell', 'stuff'):
    c = P(f'{L}_atlas{N}.npz')
    if os.path.exists(c) and os.path.getmtime(c) > os.path.getmtime(P(L + '.npz')): z = np.load(c); pos, nor, m = z['pos'], z['nor'], z['m']
    else: pos, nor, m = atlas(L); np.savez(c, pos=pos, nor=nor, m=m)
    idx = np.flatnonzero(m.ravel()); X = torch.tensor(pos.reshape(-1, 3)[idx]).to(dev); Nn = F.normalize(torch.tensor(nor.reshape(-1, 3)[idx]).to(dev), dim=1); n = len(idx); hi = torch.zeros(n, 3, device=dev); hw = torch.zeros(n, 1, device=dev); lo = torch.zeros(n, 3, device=dev); lw = torch.zeros(n, 1, device=dev)
    # the furnished paintings show the room too, wherever nothing stands in front of it
    for i, v, Q in [(i, v, Q) for Q in (('shell', 'stuff') if L == 'shell' else ('stuff',)) for i, v in enumerate(views)]:
        f = f'{PAINT}/{NAME}_{Q}{i}.png'
        if not os.path.exists(f): continue
        im = torch.tensor(settle(srgb(f), srgb(P(f'guide/{Q}{i}.png')))).permute(2, 0, 1)[None].to(dev); H, Wd = im.shape[2:]; z = np.load(P(f'guide/{Q}{i}_z.npy')); z = torch.tensor(np.minimum(z, 1e3).astype('f4'))[None, None].to(dev); gh, gw = z.shape[2:]
        # does the paint agree with the photograph it was painted from? Where the painter made something up, look elsewhere
        gd = F.interpolate(torch.tensor(srgb(P(f'guide/{Q}{i}.png'))).permute(2, 0, 1)[None].to(dev), (H, Wd), mode='area'); a, b = blur(gd, 7), blur(im, 7); q = lambda t: torch.cat([t, t * t, t[:, :1] * t[:, 1:2], t[:, 1:2] * t[:, 2:], t[:, :1] * t[:, 2:], torch.ones_like(t[:, :1])], 1).flatten(2)[0].T
        A, B = q(a), b.flatten(2)[0].T; keep = torch.ones(len(A), device=dev)
        for _ in range(6): sol = torch.linalg.lstsq((A * keep[:, None]).T @ A + 1e-2 * torch.eye(A.shape[1], device=dev), (A * keep[:, None]).T @ B).solution; off = (A @ sol - B).norm(dim=1); keep = 1 / (1 + (off / .1) ** 2)
        agree = torch.exp(-((off - .13).clamp(min=0) / .09) ** 2).reshape(1, 1, H, Wd); agree = blur(-F.max_pool2d(-agree, 9, 1, 4), 4)
        # stay off silhouettes: the paint there may belong to what is behind
        r = 2 if Q == L else 6; near = -F.max_pool2d(-z, 2 * r + 1, 1, r); far = F.max_pool2d(z, 2 * r + 1, 1, r)
        eye = torch.tensor(v['eye'], device=dev, dtype=torch.float32); fw = F.normalize(torch.tensor(v['look'], device=dev, dtype=torch.float32) - eye, dim=0); rt = F.normalize(torch.linalg.cross(fw, torch.tensor([0., 0, 1], device=dev)), dim=0); up = torch.linalg.cross(rt, fw); d = X - eye; dz = d @ fw; T = math.tan(math.radians(v['fov']) / 2); x = d @ rt / dz.clamp(min=.01) / (T * gw / gh); y = -(d @ up) / dz.clamp(min=.01) / T
        g = torch.stack([x, y], 1)[None, None]; S = lambda t, mode='bilinear': F.grid_sample(t, g, mode=mode, padding_mode='border', align_corners=False)[0, :, 0].T
        dist = d.norm(dim=1); cos = -(Nn * d).sum(1) / dist; tol = .012 + .012 * dz / cos.clamp(min=.15); zz = S(z, 'nearest')[:, 0]; vis = (dz > .05) & (x.abs() < .995) & (y.abs() < .995) & (cos > .06) & ((zz - dz).abs() < tol)
        edge = ((1 - torch.maximum(x.abs(), y.abs())) / .34).clamp(0, 1); edge = edge * edge * (3 - 2 * edge); clean = (((dz - S(near, 'nearest')[:, 0]) < tol * 3) * .97 + .03) * (((S(far, 'nearest')[:, 0] - dz) < .25) * .85 + .15)
        w = vis * (cos.clamp(min=0) ** 1.5) / (dist ** 1.6 + .3) * (edge * .985 + .015) * clean * (S(agree)[:, 0] * .98 + .02) * (1 if Q == L else .08 if i < 4 else .8); w = w[:, None]
        low = blur(im, 20); lo += S(low) * w; lw += w; h = (w * 3) ** 6 * 1e3; hi += S(im - low) * h; hw += h
    got = lw[:, 0] > 1e-5; col = lo / lw.clamp(min=1e-9) + hi / hw.clamp(min=1e-30); sure = ((lw[:, 0] - .001) / (.016 if L == 'stuff' else .006)).clamp(0, 1)
    print(L, 'texels', n, 'painted', round(float(got.float().mean()) * 100, 1), '%', flush=True)
    b = P(f'{L}_day.png')
    if os.path.exists(b):
        base = cv2.resize(srgb(b), (N, N), interpolation=cv2.INTER_CUBIC).reshape(-1, 3)[idx]; base = torch.tensor(base).to(dev); q = lambda t: torch.cat([t, t * t, t[:, :1] * t[:, 1:2], t[:, 1:2] * t[:, 2:], t[:, :1] * t[:, 2:], torch.ones_like(t[:, :1])], 1)
        s = (sure > .9).nonzero()[:, 0]; s = s[torch.randperm(len(s), device=dev)[:400000]]; A = q(base[s]); sol = torch.linalg.lstsq(A.T @ A + 1e-2 * torch.eye(A.shape[1], device=dev), A.T @ col[s]).solution; tint = (q(base) @ sol).clamp(.08, 1); tint = torch.minimum(torch.maximum(tint, base * .62), base * 1.35 + .05) * wash(X, Nn); col = torch.where(got[:, None], col, tint); col = col * sure[:, None] + tint * (1 - sure[:, None]); hole = torch.zeros_like(got)
    else: hole = ~got
    out = np.zeros((N * N, 3), 'f4'); out[idx] = col.clamp(0, 1).cpu().numpy(); out = out.reshape(N, N, 3); full = np.zeros(N * N, bool); full[idx] = ~hole.cpu().numpy(); full = full.reshape(N, N)
    from scipy.ndimage import distance_transform_edt as edt
    j = edt(~full, return_distances=False, return_indices=True); out = out[j[0], j[1]]; cv2.imwrite(P(f'{L}_paint.png'), cv2.cvtColor((out * 255 + .5).astype('u1'), cv2.COLOR_RGB2BGR)); print(L, 'done', flush=True)
