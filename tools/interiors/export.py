"""python export.py <café> <work folder> <art folder>: packs a painted room for the web.
room.bin   for each layer: 4 x uint16 per corner (position, seat), 2 x uint16 texture place, then uint32 triangles
room.json  everything else: how to unpack it, leaves, lamps, panes, seats and where you stand when you come in. Three's axes: y is up."""
import json, os, sys, numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None; W, OUT = sys.argv[2:4]; os.makedirs(OUT, exist_ok=True); T = json.load(open(f'{W}/things.json')); T['sprigs'] = [s for s in T['sprigs'] if s[0]]; r3 = lambda p: [round(p[0], 3), round(p[2], 3), round(-p[1], 3)]
if sys.argv[1] == 'limone':   # the lemon trees are filled in, and no rose hangs right in front of anybody's nose
    import random, math; Q = random.Random(4); near = lambda p: min(math.dist(p, e['eye']) for e in T['seats']) < 1.25; T['sprigs'] = [s for s in T['sprigs'] if not (s[0] == 'redrose' and near(s[1]))]
    for s in T['sprigs']: s[3] = s[3] * .62 if s[0] == 'fern' else s[3]   # low enough to see the counter from the settle
    for x, y, h, r in ((11.3, .55, 1.9, .52), (11.3, 4.35, 1.75, .52), (8.75, 6.6, 1.7, .52), (6.4, -.75, 1.7, .5)):
        for i in range(46): d = [Q.uniform(-1, 1) for _ in range(3)]; T['sprigs'].append(['citrus' if i % 6 else 'lemon', [x + d[0] * r * .5, y + d[1] * r * .5, .4 + h * .66 + d[2] * r * .6], [d[0] * .6, d[1] * .6, .8], Q.uniform(.26, .36), Q.uniform(.8, 1), .5])
if sys.argv[1] == 'thalassa':   # the olive twigs on the settee's table stay small enough to see over
    for s in T['sprigs']:
        if s[0] == 'olive' and abs(s[1][0] - 1.36) < .3 and abs(s[1][1] - 2.0) < .3: s[3] = .17
if sys.argv[1] == 'mua':   # the lotus stays small enough to see the street over
    for s in T['sprigs']:
        if s[0] == 'tulip': s[3] *= .62
if sys.argv[1] == 'hlyja':   # outdoors there is snow on every branch
    for s in T['sprigs']:
        if s[1][0] > 6.6 and s[0] in ('fir', 'berry'): s[0] = 'snow' + s[0]
L = {n: np.load(f'{W}/{n}.npz') for n in ('shell', 'stuff')}
# the paper of the garden parasol is thin: seen from below it glows red, where the light bake left it black. (x, y, reach, lowest, highest)
PARASOL = {'komorebi_out': (4.6, -1.65, 1.6, 1.7, 2.75)}
if sys.argv[1] in PARASOL:
    x, y, reach, a, b = PARASOL[sys.argv[1]]; z = L['stuff']; pic = np.asarray(Image.open(f'{W}/stuff_paint.png').convert('RGB')).astype(int); N = len(pic); q = z['tri']; c = z['co'][z['lv'][q]].mean(1); w = z['uv'][q].mean(1); col = pic[((1 - w[:, 1]) * N).astype(int).clip(0, N - 1), (w[:, 0] * N).astype(int).clip(0, N - 1)]
    near = (np.hypot(c[:, 0] - x, c[:, 1] - y) < reach) & (c[:, 2] > a) & (c[:, 2] < b); dark = near & (col.sum(1) < 190); red = near & (col[:, 0] > 120) & (col[:, 0] > col[:, 2] * 1.7); pick = w[red][np.argmin(np.abs(col[red] - [150, 56, 50]).sum(1))]; z = dict(z); z['uv'] = z['uv'].copy(); z['uv'][q[dark].ravel()] = pick; L['stuff'] = z; print('parasol', dark.sum(), 'of', near.sum())
# sign writing goes on top of the paint, each word dipped in the nearest colour the painter used
for pts, tris, c in json.load(open(f'{W}/letters.json')) if os.path.exists(f'{W}/letters.json') else []:
    z = dict(L['shell']); small = np.asarray(Image.open(f'{W}/shell_paint.png').convert('RGB').resize((512, 512), Image.BOX)).astype(float); want = np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float); rough = np.asarray(Image.open(f'{W}/shell_paint.png').convert('RGB').resize((128, 128), Image.BOX).resize((512, 512), Image.NEAREST)).astype(float)
    y, x = np.unravel_index(np.argmin(np.abs(small - want).sum(2) + .6 * np.abs(small - rough).sum(2)), (512, 512)); print('letters', c, 'use', small[y, x].astype(int)); n, m, t = len(z['co']), len(z['lv']), np.array(tris)
    z['co'] = np.concatenate([z['co'], np.array(pts, z['co'].dtype)]); z['lv'] = np.concatenate([z['lv'], (n + t.ravel()).astype(z['lv'].dtype)]); z['uv'] = np.concatenate([z['uv'], np.tile(np.array([(x + .5) / 512, 1 - (y + .5) / 512], z['uv'].dtype), (t.size, 1))]); z['tri'] = np.concatenate([z['tri'], (m + np.arange(t.size)).reshape(-1, 3).astype(z['tri'].dtype)]); z['seat'] = np.concatenate([z['seat'], np.zeros(len(t), z['seat'].dtype)]); L['shell'] = z
allp = np.concatenate([z['co'] for z in L.values()]); allp = np.stack([allp[:, 0], allp[:, 2], -allp[:, 1]], 1); lo, hi = allp.min(0), allp.max(0); blob = b''; meta = {}; boxes = {}
GAIN = {'komorebi': 1.3}   # brighter lamplight where the lanterns are soft
# plain wood behind joinery whose parts do not quite meet, so no daylight shows through: (left, right, foot, top, north)
BACKING = {'buna': [(3.56, 4.44, 0, 2.05, .135, [4.1, .2, 1.3])], 'komorebi_out': [(-.345, .345, 1.5, 2.28, -.142, [-.6, -.17, 1.7])], 'rain': [(.74, 1.86, 0, .98, 6.32), (1.85, 2.06, 0, 2.15, 6.21), (1.95, 5.45, 0, .83, 6.21)]}
def back(z, a, b, f, t, y, like=None):   # like: where to take its colour from, when not from what is nearest
    z = dict(z); mid = z['co'][z['lv'][z['tri']]].mean(1); on = np.argmin(np.abs(mid - (like or [(a + b) / 2, y, (f + t) / 2])).sum(1)); n, m = len(z['co']), len(z['lv']); k = np.array([0, 1, 2, 0, 2, 3, 2, 1, 0, 3, 2, 0])
    z['co'] = np.concatenate([z['co'], np.array([(a, y, f), (b, y, f), (b, y, t), (a, y, t)], z['co'].dtype)]); z['lv'] = np.concatenate([z['lv'], (n + k).astype(z['lv'].dtype)]); z['uv'] = np.concatenate([z['uv'], np.repeat(z['uv'][z['tri'][on]].mean(0)[None], 12, 0).astype(z['uv'].dtype)])
    z['tri'] = np.concatenate([z['tri'], (m + np.arange(12)).reshape(4, 3).astype(z['tri'].dtype)]); z['seat'] = np.concatenate([z['seat'], np.zeros(4, z['seat'].dtype)]); return z
# the far road only helps the painter: on the page the view outside carries on down to the kerb instead. Where the road starts, eastwards
ROAD = {'mua': 10.38, 'gulab': 11.58}
if sys.argv[1] in ROAD: z = dict(L['shell']); q = z['co'][z['lv'][z['tri']]]; on = ~((q[:, :, 0].min(1) > ROAD[sys.argv[1]]) & (q[:, :, 2].max(1) < .1)); print('road', (~on).sum()); z['tri'] = z['tri'][on]; z['seat'] = z['seat'][on]; L['shell'] = z
# modelled flames give way to the painted fire the page draws there: (left, right, front, back, above)
HEARTH = {'rain': (3.15, 3.65, .1, .31, .285), 'cedar': (.09, .33, 2.7, 3.2, .285), 'alpen': (1.7, 2.2, 6.64, 6.88, .285)}
if sys.argv[1] in HEARTH:
    a, b, c, d, e = HEARTH[sys.argv[1]]; z = dict(L['shell']); m = z['co'][z['lv'][z['tri']]].mean(1); on = ~((m[:, 0] > a) & (m[:, 0] < b) & (m[:, 1] > c) & (m[:, 1] < d) & (m[:, 2] > e) & (m[:, 2] < .6)); z['tri'] = z['tri'][on]; z['seat'] = z['seat'][on]; L['shell'] = z
for args in BACKING.get(sys.argv[1], []): L['shell'] = back(L['shell'], *args)
for n, z in L.items():
    tri = z['tri']; p = z['co'][z['lv']][tri.ravel()]; p = np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1); q = np.round((p - lo) / (hi - lo) * 65535).astype('u2'); uv = np.round(np.clip(z['uv'][tri.ravel()], 0, 1) * 65535).astype('u2'); se = np.repeat(z['seat'], 3).astype('u2'); v = np.concatenate([q, se[:, None], uv], 1); u, inv = np.unique(v, axis=0, return_inverse=True)
    # corners in the order the triangles use them, so the graphics card can reuse its work
    inv = inv.ravel(); first = np.full(len(u), len(inv)); np.minimum.at(first, inv, np.arange(len(inv))); order = np.argsort(first); rank = np.empty_like(order); rank[order] = np.arange(len(order)); u = u[order]; ix = rank[inv].astype('u4')
    meta[n] = dict(at=len(blob), corners=len(u), triangles=len(ix) // 3); blob += u[:, :4].tobytes() + u[:, 4:].tobytes() + ix.tobytes()
    for s in set(se.tolist()) - {0}: k = p[se == s]; a, b = k.min(0), k.max(0); o = boxes.get(s); boxes[s] = (np.minimum(o[0], a), np.maximum(o[1], b)) if o else (a, b)
open(f'{OUT}/room.bin', 'wb').write(blob); kinds = sorted({s[0] for s in T['sprigs']}); sp = [[kinds.index(k), *r3(p), *r3(u), s, t, w] for k, p, u, s, t, w in T['sprigs']]; look = lambda v: dict(eye=r3(v['eye']), look=r3(v['look']), fov=v['fov'])
for s in T['seats']:   # a seat with nothing of its own (stools that belong to a counter) is where its label is
    if s['n'] not in boxes: c = np.array(r3(s['spot'])); boxes[s['n']] = (c - [.9, .8, .6], c + [.9, .3, .6])
seats = [dict(id=s['id'], n=s['n'], name=s['name'], kind=s['kind'], note=s['note'], spot=r3(s['spot']), box=[[round(float(c), 3) for c in e] for e in boxes[s['n']]], **look(s)) for s in T['seats']]
json.dump(dict(low=[round(float(c), 4) for c in lo], high=[round(float(c), 4) for c in hi], layers=meta, kinds=kinds, sprigs=sp, lamps=[[*r3(p), w, k] for p, w, k, r in T['lights']], glass=[[r3(p) for p in g] for g in T['glass']], steam=[r3(p) for p in T['steam']], sun=r3(T['sun']) if T['sun'] else None, arrive=look(T['arrive']), seats=seats, **(dict(door=look(T['door'])) if T.get('door') else {})), open(f'{OUT}/room.json', 'w', encoding='utf8'), separators=(',', ':'), ensure_ascii=False)
for n in L:
    im = Image.open(f'{W}/{n}_paint.png').convert('RGB'); im.resize((4096, 4096), Image.LANCZOS).save(f'{OUT}/{n}-4096.webp', quality=84, method=6); im.resize((2048, 2048), Image.LANCZOS).save(f'{OUT}/{n}-2048.webp', quality=84, method=6)
    if os.path.exists(f'{W}/{n}_lamp.png'): lamp = np.asarray(Image.open(f'{W}/{n}_lamp.png').convert('RGB').filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.GaussianBlur(1.5)).resize((1024, 1024), Image.LANCZOS)) * GAIN.get(sys.argv[1], 1); lamp = np.maximum(lamp, np.asarray(Image.open(f'{W}/{n}_glow.png').convert('RGB').resize((1024, 1024), Image.LANCZOS)).astype(int) * 1.15) if os.path.exists(f'{W}/{n}_glow.png') else lamp; Image.fromarray(lamp.clip(0, 255).astype('u1')).save(f'{OUT}/{n}-lamp.webp', quality=80, method=6)
print({f: os.path.getsize(f'{OUT}/{f}') // 1024 for f in os.listdir(OUT)}, 'KB', meta)
