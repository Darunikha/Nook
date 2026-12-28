"""Paint the miniature world: country shapes in, coloured land, sea, relief and lookup maps out.

    python 1_land.py path/to/ne_110m_admin_0_countries.geojson

Country shapes are Natural Earth 1:110m (public domain). Writes src/art/world/*.webp and src/site/data/world.json.
Needs numpy, opencv-python, scipy and Pillow.
"""
import json, os, sys
import cv2, numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
OUT = os.path.join(ROOT, 'src', 'art', 'world'); os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(12)

# ---- a gentle table-top projection: x follows longitude, y opens the poles only a little. World units are x -10..10
SPAN, TOP, FOOT = 20., 80., -57.
def fy(lat): r = np.radians(lat * .8); return np.degrees(1.25 * np.log(np.tan(np.pi / 4 + r / 2)))
Y1, Y0 = fy(TOP), fy(FOOT)
MX, MY = 14., 12.     # sea margin round the land, in degrees
LON0, LON1 = -172. - MX, 190. + MX
W = 4096; PX = W / (LON1 - LON0); H = int(round((Y1 - Y0 + 2 * MY) * PX / 32)) * 32
def proj(lon, lat):
    lon = np.asarray(lon, float)
    return (lon - LON0) * PX, (Y1 + MY - fy(np.asarray(lat, float))) * PX

data = json.load(open(sys.argv[1], encoding='utf8'))
feats = [f for f in data['features'] if f['properties']['NAME'] not in ('Antarctica', 'Fr. S. Antarctic Lands')]
RENAME = {'United States of America': 'United States', 'Dem. Rep. Congo': 'DR Congo', 'Central African Rep.': 'Central African Republic', 'S. Sudan': 'South Sudan', 'W. Sahara': 'Western Sahara', 'Dominican Rep.': 'Dominican Republic', 'Bosnia and Herz.': 'Bosnia and Herzegovina', 'Eq. Guinea': 'Equatorial Guinea', 'Falkland Is.': 'Falkland Islands', 'Solomon Is.': 'Solomon Islands', 'N. Cyprus': 'Northern Cyprus', 'Turkey': 'Türkiye'}

def rings(f):
    wrap = f['properties']['NAME'] in ('Russia', 'Fiji')      # both cross the date line; keep them in one piece
    def flat(r): a = np.array(r, float).T[:2]; return (np.where(a[0] < 0, a[0] + 360, a[0]) if wrap else a[0]), a[1]
    g = f['geometry']; ps = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    return [[np.stack(proj(*flat(r)), 1) for r in p] for p in ps]

ids = np.zeros((H, W), 'uint8'); countries = []
for i, f in enumerate(feats, 1):
    p = f['properties']; biggest = None
    for poly in rings(f):
        for ring in poly[:1]:
            cv2.fillPoly(ids, [np.round(ring * 16).astype('int32')], i, shift=4)
            a = abs(cv2.contourArea(ring.astype('float32')))
            if biggest is None or a > biggest[0]: biggest = (a, ring)
    r = biggest[1]; M = cv2.moments(r.astype('float32')); c = (M['m10'] / M['m00'], M['m01'] / M['m00']) if M['m00'] else r.mean(0)
    size = float(max(np.ptp(r[:, 0]), np.ptp(r[:, 1])))
    countries.append(dict(id=i, name=RENAME.get(p['NAME'], p['NAME']), code=p['ISO_A2_EH'], continent={'Seven seas (open ocean)': 'Africa'}.get(p['CONTINENT'], p['CONTINENT']), at=c, size=size))

def noise(cell, seed=None):
    g = (np.random.default_rng(seed) if seed is not None else rng).random((H // cell + 4, W // cell + 4)).astype('float32')
    return cv2.resize(g, ((W // cell + 4) * cell, (H // cell + 4) * cell), interpolation=cv2.INTER_CUBIC)[:H, :W]
def fbm(cell, seed): return noise(cell, seed) * .55 + noise(max(2, cell // 2), seed + 1) * .28 + noise(max(2, cell // 4), seed + 2) * .17
X, Y = np.meshgrid(np.arange(W, dtype='float32'), np.arange(H, dtype='float32'))

# ---- make the coast chunky and hand-cut: swell it, wobble it, drop the crumbs
# small places people should still be able to stand on
ISLETS = json.load(open(os.path.join(HERE, 'islets.json')))
for x in ISLETS:
    px, py = proj(x['lon'], x['lat']); cid = next(c['id'] for c in countries if c['name'] == x['country'])
    blob = (X - px) ** 2 + ((Y - py) * 1.15) ** 2 < (x['r'] * PX) ** 2; ids[blob & (ids == 0)] = cid
d = edt(ids == 0) - edt(ids > 0); d = d + (fbm(26, 31) - .5) * 15 + (fbm(9, 41) - .5) * 5 - 6
land = (cv2.GaussianBlur(d.astype('float32'), (0, 0), 2.2) < 0).astype('uint8')
n, lab, st, _ = cv2.connectedComponentsWithStats(land); land = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 330]).astype('uint8')
n, lab, st, _ = cv2.connectedComponentsWithStats(1 - land); land |= np.isin(lab, [i for i in range(1, n) if st[i, 4] < 500]).astype('uint8')
_, near = edt(ids == 0, return_indices=True); ids = np.where(land > 0, ids[near[0], near[1]], 0).astype('uint8')
inland = edt(land).astype('float32'); offshore = edt(1 - land).astype('float32')

# ---- hills and ranges
RANGES = dict(rockies=[(-152, 63), (-135, 61), (-125, 55), (-117, 50), (-112, 44), (-107, 38), (-106, 33)], sierra=[(-108, 28), (-102, 21), (-97, 17.5)], andes=[(-75, 8), (-76, 2), (-78, -4), (-75, -11), (-69, -16), (-67, -22), (-69.5, -30), (-70.5, -38), (-72, -46)], alps=[(6.5, 45), (10, 46.6), (14, 47)], carp=[(20, 49), (25, 47), (25, 45.4)], cauc=[(40, 43.4), (47, 41.8)], zagros=[(45, 36), (51, 31.5), (56, 28.5)], himalaya=[(70, 36), (77, 34), (84, 29.5), (91, 28.6), (97, 29)], tien=[(70, 41), (78, 42.5), (87, 44)], altai=[(88, 49), (97, 50.5), (108, 52)], urals=[(59, 52), (59, 60), (64, 67)], atlas=[(-8, 31), (-3, 33), (5, 35)], ethiopia=[(38, 14), (38.5, 9), (36.5, 6)], drak=[(27, -31), (30, -27)], kenya=[(35, 1), (36, -3.5)], scand=[(7.5, 60.5), (13, 65), (19, 68.5)], divide=[(145, -20), (150, -28), (148, -36)], nz=[(168.5, -45), (172.5, -42.6)], japan=[(137, 36), (140, 38.5)], verk=[(130, 66), (140, 64), (152, 62)], green=[(-40, 72), (-34, 66)], brazil=[(-44, -20), (-42, -16)])
HEIGHT = dict(himalaya=1., andes=.85, rockies=.72, tien=.6, alps=.62, atlas=.5, ethiopia=.5, scand=.5, green=.35, brazil=.3, divide=.35, urals=.4, verk=.45)
high = np.zeros((H, W), 'float32'); ridge = np.zeros((H, W), 'uint8')
for k, pts in RANGES.items():
    p = np.stack(proj(*np.array(pts, float).T), 1); m = np.ones((H, W), 'uint8'); cv2.polylines(m, [np.round(p).astype('int32')], False, 0, 1); q = edt(m).astype('float32')
    wide = PX * (3.6 if k in ('himalaya', 'rockies', 'andes') else 2.7); bump = np.exp(-(q / wide) ** 2) * HEIGHT.get(k, .45); high = np.maximum(high, bump)
crag = 1 - np.abs(fbm(44, 77) * 2 - 1) * 1.9; crag2 = 1 - np.abs(fbm(20, 87) * 2 - 1) * 1.9
relief = high * (.45 + .5 * np.clip(crag, 0, 1) + .28 * np.clip(crag2, 0, 1)) + (fbm(120, 57) - .42).clip(0) * .16
relief *= np.clip((inland - 4) / 42, 0, 1) ** .8 * land; relief = cv2.GaussianBlur(relief, (0, 0), 2.4)

# ---- colour the land the way the reference does: sand, sage and moss, with washes that wander
def rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], 'float32')
lat = np.interp(np.arange(H), [proj(0, l)[1] for l in range(80, -58, -1)], range(80, -58, -1)).astype('float32')[:, None] * np.ones((1, W), 'float32'); lon = X / PX + LON0
def blob(a, b, ra, rb): return np.exp(-(((lon - a) / ra) ** 2 + ((lat - b) / rb) ** 2))
dry = np.clip(blob(8, 24, 34, 10) + blob(46, 25, 14, 10) + blob(62, 38, 16, 8) + blob(95, 43, 20, 7) * .9 + blob(132, -25, 15, 8) * 1.1 + blob(-111, 34, 9, 8) * .8 + blob(20, -24, 9, 6) * .8 + blob(-69, -26, 5, 12) * .7 + blob(-69, -45, 5, 7) * .6, 0, 1)
wet = np.clip(blob(-61, -5, 15, 11) + blob(20, 0, 14, 8) + blob(108, 4, 24, 11) + blob(-88, 14, 9, 6) * .7 + blob(-82, 37, 11, 9) * .7 + blob(12, 50, 25, 9) * .6 + blob(112, 28, 13, 8) * .6 + blob(95, 60, 60, 8) * .5 + blob(-100, 55, 32, 7) * .5 + blob(172, -42, 8, 8) * .6, 0, 1)
cold = np.clip((lat - 60) / 15, 0, 1) * .9 + blob(-40, 72, 17, 14)
wander = fbm(150, 5) * .6 + fbm(56, 15) * .4
green = np.clip(.47 + (wet - dry) * .62 + (wander - .5) * 2.1, 0, 1)[..., None]
sand, straw, sage, moss = rgb('#e9cf9e'), rgb('#dcc282'), rgb('#b9bd7f'), rgb('#8d9c5e')
c = np.where(green < .5, sand * (1 - green * 2) + straw * green * 2, 0) + np.where((green >= .5) & (green < .75), straw * (3 - green * 4) + sage * (green * 4 - 2), 0) + np.where(green >= .75, sage * (4 - green * 4) + moss * (green * 4 - 3), 0)
snow = np.clip(cold + (wander - .5) * .8, 0, 1)[..., None]; c = c * (1 - snow * .75) + rgb('#f0e6d3') * snow * .75
rock = np.clip(high * 1.25 - .28 + (fbm(30, 95) - .5) * .5, 0, 1)[..., None]; c = c * (1 - rock * .7) + rgb('#b9a183') * rock * .7
gx, gy = cv2.Sobel(relief, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(relief, cv2.CV_32F, 0, 1, ksize=5); lit = np.tanh(-(gx * .62 + gy * .78) * .85)
c = c * (1 + np.where(lit > 0, lit * .16, lit * .25))[..., None]; c = np.where((lit < 0)[..., None], c * (1 + lit[..., None] * np.array([.02, .06, -.02])), c)
cap = np.clip((relief - .74) * 6, 0, 1)[..., None]; c = c * (1 - cap * .8) + rgb('#f8f1e4') * cap * .8
# pigment: slow drift, granulation, dabs of the brush
c *= (1 + (fbm(210, 25) - .5) * .30 + (fbm(34, 35) - .5) * .20 + (noise(3, 45) - .5) * .07)[..., None]
def dabs(img, where, colours, count, size, a):
    ys, xs = np.nonzero(where[::4, ::4]); pick = rng.integers(0, len(ys), count); lay = img.copy()
    for i in pick:
        s = size * rng.uniform(.6, 1.5); col = colours[rng.integers(len(colours))]
        cv2.ellipse(lay, (int(xs[i] * 4), int(ys[i] * 4)), (max(1, int(s)), max(1, int(s * .5))), rng.uniform(-30, 30), 0, 360, col.tolist(), -1, cv2.LINE_AA)
    return img * (1 - a) + lay * a
g1 = green[..., 0]
c = dabs(c, (land > 0) & (g1 > .45) & (snow[..., 0] < .4), [rgb('#7f9153'), rgb('#98a562'), rgb('#a9a765')], 5200, 9, .42)
c = dabs(c, (land > 0) & (g1 < .55), [rgb('#cfa96d'), rgb('#e9d3a4'), rgb('#c59f66')], 3600, 9, .36)
c = cv2.GaussianBlur(c.astype('float32'), (0, 0), 1.1)
rim = np.clip(1 - inland / 9, 0, 1)[..., None]; c = c * (1 - rim * .16) + rgb('#efdcae') * rim * .16

# ---- pen: country borders, broken ridge strokes, tufts, coast
def pen(mask, dens, seed, w): return np.clip(cv2.GaussianBlur(mask.astype('float32'), (0, 0), w) * dens, 0, 1) * np.clip((fbm(18, seed) - .22) * 3.2, .15, 1)
jx = cv2.remap(ids.astype('float32'), X + (fbm(24, 61) - .5) * 9, Y + (fbm(24, 71) - .5) * 9, cv2.INTER_NEAREST); jx = np.where(land > 0, jx, 0)
edge = np.zeros((H, W), bool); edge[:-1] |= jx[:-1] != jx[1:]; edge[:, :-1] |= jx[:, :-1] != jx[:, 1:]; edge &= (inland > 5)
ink = pen(edge, 1.7, 101, 1.0) * .5
crest = (lit < -.42) & (cv2.erode((lit < -.42).astype('uint8'), np.ones((5, 5))) == 0); ink = np.maximum(ink, pen(crest & (high > .16), 1.5, 111, .8) * .55)
tuft = np.zeros((H, W), 'uint8'); ys, xs = np.nonzero(((land > 0) & (inland > 12))[::4, ::4])
for i in rng.integers(0, len(ys), 1500):
    x, y = xs[i] * 4, ys[i] * 4; s = rng.uniform(3, 6)
    if g1[y, x] > .5:
        for k in (-1, 0, 1): cv2.line(tuft, (int(x + k * s * .7), int(y)), (int(x + k * s * 1.3), int(y - s * (1.4 - abs(k) * .4))), 255, 1, cv2.LINE_AA)
    else: cv2.ellipse(tuft, (int(x), int(y)), (int(s * 1.7), int(s * .5)), 0, 190, 350, 255, 1, cv2.LINE_AA)
ink = np.maximum(ink, tuft / 255. * .42); ink = np.maximum(ink, pen(inland * (land > 0) < 2.2, 1.0, 121, .8) * land * .7)
c = c * (1 - ink[..., None]) + rgb('#4b382a') * ink[..., None]
alpha = cv2.GaussianBlur(land.astype('float32'), (0, 0), .9)

# ---- things standing on the land leave soft shadows; their places are shared with the page
PLACES = json.load(open(os.path.join(ROOT, 'src', 'site', 'data', 'scenery.json'), encoding='utf8'))
sh = np.zeros((H, W), 'float32')
for q in PLACES['standing']:
    px, py = proj(q[1], q[2]); r = q[3] * W / (SPAN * (LON1 - LON0) / 360) * .24
    cv2.ellipse(sh, (int(px + r * .55), int(py + r * .12)), (max(2, int(r)), max(1, int(r * .42))), 8, 0, 360, 1., -1, cv2.LINE_AA)
sh = cv2.GaussianBlur(sh, (0, 0), 6)[..., None] * .34; c = c * (1 - sh * np.array([.62, .66, .5]))

# ---- sea
deep = np.clip(offshore / 190, 0, 1); w1 = fbm(300, 201) * .65 + fbm(90, 211) * .35
s = rgb('#a9c3c1') * (1 - deep[..., None]) + rgb('#7ea6ad') * deep[..., None]; s = s * (1 + (w1 - .5) * .42 + (fbm(26, 221) - .5) * .09 + (noise(3, 231) - .5) * .05)[..., None]
drop = cv2.warpAffine(land.astype('float32'), np.float32([[1, 0, 15], [0, 1, 30]]), (W, H)); drop = cv2.GaussianBlur(np.maximum(drop, land), (0, 0), 12); s *= 1 - drop[..., None] * np.array([.40, .33, .27])
foam = np.zeros((H, W), 'uint8'); ys, xs = np.nonzero((offshore > 34)[::4, ::4])
for i in rng.integers(0, len(ys), 520):
    x, y = xs[i] * 4., ys[i] * 4.; n = rng.uniform(16, 52); ph = rng.uniform(0, 6); t = np.linspace(0, 1, 14); pts = np.stack([x + t * n * 1.7, y + np.sin(t * 6 + ph) * n * .09 - t * n * .15], 1)
    for a, b, t_ in zip(pts[:-1], pts[1:], t): cv2.line(foam, tuple(np.int32(a * 8)), tuple(np.int32(b * 8)), 255, 1 + int(2.4 * np.sin(t_ * np.pi)), cv2.LINE_AA, 3)
foam = foam.astype('float32') / 255 * np.clip(fbm(14, 241) * 1.7, 0, 1); s = s * (1 - foam[..., None] * .8) + rgb('#f6f1e6') * foam[..., None] * .8
e = np.minimum(np.minimum(X / 1.5, (W - X) / 1.5), np.minimum(Y, H - Y)); runout = np.clip((e - 18 - fbm(170, 251) * 130 - (fbm(24, 261) - .5) * 34) / 9, 0, 1); poolrim = np.clip(1 - np.abs(e - 26 - fbm(170, 251) * 130 - (fbm(24, 261) - .5) * 34) / 9, 0, 1)
s *= 1 - poolrim[..., None] * .10; fadeout = np.clip((e - 18 - fbm(170, 251) * 130) / 210, .0, 1) ** .6; sea_a = runout * (.42 + .58 * fadeout)

def save(name, a, w, **k):
    h = round(H * w / W); im = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).resize((w, h), Image.LANCZOS); p = os.path.join(OUT, name + '.webp'); im.save(p, method=6, **k); print(name, im.size, os.path.getsize(p) // 1024, 'KB')
bleed = np.where(inland[..., None] > 1, c, c[near2[0], near2[1]]) if (near2 := edt(inland <= 1, return_indices=True)[1]) is not None else c
for w in (4096, 2048): save(f'land-{w}', np.dstack([bleed, alpha * 255]), w, quality=80, exact=True)
save('sea', np.dstack([s, sea_a * 255]), 2048, quality=80, exact=True)
save('relief', relief * 210, 1024, quality=88)
ring = np.clip(offshore * 2.2, 0, 255); save('shore', ring, 1024, quality=85)
Image.fromarray(ids).save(os.path.join(OUT, 'countries.png'), optimize=True); print('countries', os.path.getsize(os.path.join(OUT, 'countries.png')) // 1024, 'KB')

# ---- coast outlines for the cliffs, in world units (x right, z toward the viewer)
U = SPAN / 360; ox, oy = W / 2, H / 2; coast = []
cs, hier = cv2.findContours(cv2.resize(land * 255, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR).__gt__(127).astype('uint8'), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
for q in cs:
    p = cv2.approxPolyDP(q, 3.2, True)[:, 0] / 2.
    if len(p) > 4: coast.append([round(float(v), 3) for xy in p for v in ((xy[0] - ox) / PX * U, (xy[1] - oy) / PX * U)])
world = dict(width=round(W / PX * U, 4), depth=round(H / PX * U, 4), lon0=LON0, lon1=LON1, yTop=round(float(Y1 + MY), 4), yFoot=round(float(Y1 + MY - H / PX), 4), coast=coast,
    countries=[dict(id=q['id'], name=q['name'], code=q['code'], continent=q['continent'], x=round((q['at'][0] - ox) / PX * U, 3), z=round((q['at'][1] - oy) / PX * U, 3), size=round(q['size'] / PX * U, 3)) for q in countries])
p = os.path.join(ROOT, 'src', 'site', 'data', 'world.json'); json.dump(world, open(p, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); print('world.json', os.path.getsize(p) // 1024, 'KB', 'coast points', sum(map(len, coast)) // 2, 'sheet', W, H)
