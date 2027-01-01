"""The joinery shop: walls, windows, furniture and small things that every Nook café is built from. Runs inside Blender.

Units are metres, z is up. `with at(x, y, z, turn):` moves everything built inside it. A piece belongs to a layer:
`shell` (the room itself) or `stuff` (what stands in it); they are painted separately so that nothing in front leaves a ghost on
what is behind. `with seat(n):` marks pieces that light up when that seat is chosen.
Furniture faces -y: someone sitting on a chair at the origin looks toward -y, and its back is at +y."""
import math, random
from contextlib import contextmanager
import bpy, bmesh
from mathutils import Vector, Matrix, noise

pi = math.pi
S = dict(m=Matrix(), layer='shell', seat=0, dens=1.0)
SPRIGS = []       # leaves and flowers: [kind, position, up, facing, size, tint, sway]
LIGHTS = []       # lamps: [position, warmth, power, radius]
GLASS = []        # window panes, four corners each: rain runs down them and sun comes through them
STEAM = []        # hot cups
MATS = {}
rnd = random.Random(7)
rr = rnd.uniform

@contextmanager
def at(x=0, y=0, z=0, turn=0, scale=1, tilt=0, roll=0):
    old = S['m']; S['m'] = old @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Rotation(roll, 4, 'Y') @ Matrix.Scale(scale, 4)
    try: yield
    finally: S['m'] = old
@contextmanager
def put(**k):
    old = {q: S[q] for q in k}; S.update(k)
    try: yield
    finally: S.update(old)
seat = lambda n: put(seat=n)

def mat(c, rough=.75, glow=0, metal=0):
    """a colour, '#rrggbb'"""
    key = (c, rough, glow, metal)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(c); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    v = [(int(c[i:i + 2], 16) / 255) for i in (1, 3, 5)]; lin = [(q / 12.92 if q <= .04045 else ((q + .055) / 1.055) ** 2.4) for q in v] + [1]
    b.inputs['Base Color'].default_value = lin; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = .25
    if glow: b.inputs['Emission Color'].default_value = lin; b.inputs['Emission Strength'].default_value = glow
    MATS[key] = m; return m

def emit(bm, c, smooth=True, angle=38, wob=.0035, **k):
    me = bpy.data.meshes.new('p'); M = S['m']
    for v in bm.verts:
        p = M @ v.co; v.co = p + noise.noise_vector(p * 2.3) * wob
    if M.determinant() < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(angle))
    o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o); me.materials.append(mat(c, **k) if isinstance(c, str) else c)
    o['layer'] = S['layer']; o['seat'] = S['seat']; o['dens'] = S['dens']
    return o

def shade(c, k):
    """a little lighter or darker, so no two boards match"""
    v = [min(255, max(0, round(int(c[i:i + 2], 16) * k))) for i in (1, 3, 5)]; return '#%02x%02x%02x' % tuple(v)
vary = lambda c, a=.07: shade(c, round(rr(1 - a, 1 + a) * 40) / 40)

def box(w, d, h, x=0, y=0, z=0, c='#b58a5e', b=.008, turn=0, tilt=0, roll=0, taper=1, seg=2, **k):
    """centred on x, y and standing on z"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        t = taper if v.co.z < 0 else 1; v.co = Vector((v.co.x * w * t, v.co.y * d * t, v.co.z * h))
    b = min(b, w * .3, d * .3, h * .3)
    if b > .0008: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg, profile=.6, affect='EDGES')
    R = Matrix.Translation((x, y, z + h / 2)) @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Rotation(roll, 4, 'Y')
    bm.transform(R); return emit(bm, c, **k)

def lathe(prof, x=0, y=0, z=0, c='#ffffff', seg=24, wob=.0015, **k):
    """turn a profile [(radius, height), ...] on a wheel"""
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(prof + [(0, prof[-1][1]), (0, prof[0][1])], prof[1:] + [(0, prof[-1][1]), (0, prof[0][1]), prof[0]])) < 0: prof = prof[::-1]   # so the outside faces out
    bm = bmesh.new(); rows = []
    for r, h in prof: rows.append([bm.verts.new((x, y, z + h))] if r < 1e-5 else [bm.verts.new((x + r * math.cos(i * 2 * pi / seg), y + r * math.sin(i * 2 * pi / seg), z + h)) for i in range(seg)])
    for a, b in zip(rows, rows[1:]):
        for i in range(seg):
            j = (i + 1) % seg; f = [a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]; f = list(dict.fromkeys(f))
            if len(f) > 2: bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces) if prof[0][0] < 1e-5 and prof[-1][0] < 1e-5 else None
    return emit(bm, c, wob=wob, **k)
def disc(r, h, x=0, y=0, z=0, c='#b58a5e', b=.008, seg=32, **k):
    b = min(b, h * .45); return lathe([(0, 0), (r - b, 0), (r, b), (r, h - b), (r - b, h), (0, h)], x, y, z, c, seg, **k)

def smooth_path(pts, n=6, closed=False):
    P = [Vector(p) for p in pts]; out = []; m = len(P)
    for i in range(m if closed else m - 1):
        g = lambda q: P[q % m] if closed else P[max(0, min(m - 1, q))]
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for s in range(n): t = s / n; out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed: out.append(P[-1])
    return out
def tube(pts, r=.01, c='#3a3029', res=8, closed=False, n=6, flat=1, wob=.001, **k):
    """bend a rod through some points; r may be one radius or one for each point"""
    P = smooth_path(pts, n, closed) if n > 1 else [Vector(p) for p in pts]; m = len(P); bm = bmesh.new(); rings = []; nrm = None
    for i, p in enumerate(P):
        t = ((P[(i + 1) % m] - P[i - 1]) if closed else (P[min(m - 1, i + 1)] - P[max(0, i - 1)])).normalized()
        nrm = (t.orthogonal() if nrm is None else nrm - t * nrm.dot(t)).normalized(); bi = t.cross(nrm)
        q = r if not isinstance(r, (list, tuple)) else (lambda f: r[int(f)] * (1 - f % 1) + r[min(len(r) - 1, int(f) + 1)] * (f % 1))(i / max(1, m - 1) * (len(r) - 1))
        rings.append([bm.verts.new(p + (nrm * math.cos(a * 2 * pi / res) + bi * math.sin(a * 2 * pi / res) * flat) * q) for a in range(res)])
    for i in range(m if closed else m - 1):
        a, b = rings[i], rings[(i + 1) % m]
        for j in range(res): bm.faces.new((a[j], a[(j + 1) % res], b[(j + 1) % res], b[j]))
    if not closed: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    return emit(bm, c, angle=60, wob=wob, **k)

def soft(w, d, h, x=0, y=0, z=0, c='#8a5a4a', e=3.2, n=9, puff=.0, turn=0, tilt=0, roll=0, **k):
    """upholstery: a box with no hard edges. e is how square it is"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=n, use_grid_fill=True)
    for v in bm.verts:
        q = v.co; L = (abs(q.x) ** e + abs(q.y) ** e + abs(q.z) ** e) ** (1 / e); s = max(abs(q.x), abs(q.y), abs(q.z)); p = q / L * s
        if puff: p.z += puff * max(0, 1 - p.x ** 2) * max(0, 1 - p.y ** 2) * (1 if q.z > 0 else -.3)
        v.co = Vector((p.x * w / 2, p.y * d / 2, p.z * h / 2))
    bm.transform(Matrix.Translation((x, y, z + h / 2)) @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Rotation(roll, 4, 'Y')); return emit(bm, c, angle=80, wob=.006, **k)

def sheet(f, nu, nv, c, both=True, thick=.004, **k):
    """cloth or paper: f(u, v) gives a point, u and v run 0..1"""
    bm = bmesh.new(); g = [[bm.verts.new(f(i / nu, j / nv)) for i in range(nu + 1)] for j in range(nv + 1)]
    for j in range(nv):
        for i in range(nu): bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]))
    if both: bm.normal_update(); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    return emit(bm, c, angle=70, **k)

# ---------- the building ----------
def outline(u0, u1, z0, z1, arch=0, n=14):
    """an opening, with a rounded head of the given rise"""
    if not arch: return [(u0, z0), (u1, z0), (u1, z1), (u0, z1)]
    m, w = (u0 + u1) / 2, (u1 - u0) / 2; return [(u0, z0), (u1, z0)] + [(m + w * math.cos(pi * i / n), z1 - arch + arch * math.sin(pi * i / n)) for i in range(n + 1)]
def slab(outer, holes, thick, c, up=.22, **k):
    """a wall with openings: x along it, z up, its inner face at y = 0 and its thickness behind"""
    top = max(p[1] for p in outer); outer = [(u, z + up if z == top else z) for u, z in outer]   # on up past the ceiling, so no daylight shows
    cu = bpy.data.curves.new('w', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = thick / 2
    for ring in [outer] + holes:
        s = cu.splines.new('POLY'); s.points.add(len(ring) - 1); s.use_cyclic_u = True
        for p, (a, b) in zip(s.points, ring): p.co = (a, b, 0, 1)
    t = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(t); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(t.evaluated_get(dg))
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(t); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bm.transform(Matrix(((1, 0, 0, 0), (0, 0, -1, thick / 2), (0, 1, 0, 0), (0, 0, 0, 1)))); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return emit(bm, c, smooth=False, wob=0, **k)
@contextmanager
def wall(side, W, D):
    """stand facing a wall from inside: x runs to the right along it, y goes out through it. Sides are n, e, s, w"""
    M = dict(n=(0, D, 0), e=(W, D, -pi / 2), s=(W, 0, pi), w=(0, 0, pi / 2))[side]
    with at(M[0], M[1], 0, M[2]): yield

def window(u0, u1, z0, z1, c='#5f8078', nx=2, nz=3, arch=0, depth=.22, sill=True, trim=.09, inner=None, bar=.022, transom=None):
    """frame, glazing bars, sill and the moulding round it. Glass is drawn by the page"""
    GLASS.append([[round(q, 3) for q in S['m'] @ Vector(p)] for p in ((u0, depth * .55, z0), (u1, depth * .55, z0), (u1, depth * .55, z1), (u0, depth * .55, z1))])
    w, h, m = u1 - u0, z1 - z0, (u0 + u1) / 2; rad = w / 2; y = depth * .55; f = .055; top = lambda u: z1 if not arch else z1 - arch + arch * math.sqrt(max(0, 1 - ((u - m) / rad) ** 2))
    zs = z1 - arch
    for s in (-1, 1): box(f, .07, zs - z0, m + s * (rad - f / 2), y, z0, c, .006)
    box(w, .07, f * 1.3, m, y, z0, c, .006)
    if arch: tube([(m + (rad - f / 2) * math.cos(pi * i / 16), y, zs + (arch - f / 2) * math.sin(pi * i / 16)) for i in range(17)], .034, c, res=8, n=1)
    else: box(w, .07, f, m, y, z1 - f, c, .006)
    for i in range(1, nx): u = u0 + w * i / nx; box(bar if nx < 3 or i != nx / 2 else bar * 1.6, .04, top(u) - z0 - .03, u, y, z0 + .02, c, .004)
    for j in range(1, nz):
        z = z0 + (zs if arch else z1) * 0 + (h - (arch if arch else 0)) * j / nz if arch else z0 + h * j / nz
        box(w - .06, .04, bar * (2 if transom == j else 1), m, y, z - bar / 2, c, .004)
    if arch: box(w - .06, .045, bar * 1.6, m, y, zs - .012, c, .004)
    if trim:
        t = inner or c
        for s in (-1, 1): box(trim, .035, zs - z0, m + s * (rad + trim / 2 - .01), -.012, z0, t, .01); box(trim * .4, .05, zs - z0, m + s * (rad + trim * .8), -.018, z0, t, .008)
        if arch:
            for q, r in ((.45, .036), (.9, .02)): tube([(m + (rad + trim * q) * math.cos(pi * i / 18), -.014, zs + (arch + trim * q) * math.sin(pi * i / 18)) for i in range(19)], r, t, res=8, n=1, flat=.8)
        else: box(w + trim * 2.4, .05, trim, m, -.016, z1 - .01, t, .01); box(w + trim * 2.9, .09, .03, m, -.03, z1 + trim - .01, t, .01)
    if sill: box(w + .24, .2 + depth * .3, .045, m, -.02, z0 - .04, inner or c, .012)
def curtain(u, z0, z1, w, c, pull=.55, side=1, y=-.09, folds=7):
    """a tied-back curtain; side 1 gathers it to the right"""
    def f(a, b):
        z = z1 + (z0 - z1) * b; tie = .62; g = 1 - (1 - pull) * math.exp(-((b - tie) / .2) ** 2) * (1 if b < tie else .8) - (.12 if b > tie else 0)
        x = w * (a if side < 0 else 1 - a) * g; return Vector((u + (x if side < 0 else -x), y + .035 * math.sin(a * folds * 2 * pi) * (.5 + .5 * g), z))
    sheet(f, folds * 6, 22, c); tz = z1 + (z0 - z1) * .62; tube([(u, y - .04, tz + .02), (u + side * -w * pull * .5, y - .07, tz - .02), (u + side * -w * pull, y - .03, tz + .02)], .012, shade(c, .8))
def rail(u0, u1, z, c='#8a6a45', y=-.1):
    tube([(u0, y, z), (u1, y, z)], .013, c, n=1)
    for u in (u0, u1): lathe([(0, -.03), (.02, -.02), (.026, 0), (.02, .02), (0, .03)], u, y, z, c, 12)
def planks(W, D, c, width=.14, length=1.6, along='x', gap=.004, z=0, th=.03, tone=.1):
    n = round((D if along == 'x' else W) / width); wd = (D if along == 'x' else W) / n; L = W if along == 'x' else D
    for i in range(n):
        p = -rr(0, length)
        while p < L:
            q = min(L, p + length * rr(.7, 1.3)); a = max(0, p)
            if q - a > .05:
                k = dict(b=.003, seg=1, wob=.0015)
                if along == 'x': box(q - a - gap, wd - gap, th, (a + q) / 2, (i + .5) * wd, z - th, vary(c, tone), **k)
                else: box(wd - gap, q - a - gap, th, (i + .5) * wd, (a + q) / 2, z - th, vary(c, tone), **k)
            p = q
def tiles(W, D, cs, size=.4, gap=.006, z=0, th=.03, tone=.05):
    nx, ny = round(W / size), round(D / size); box(W, D, .02, W / 2, D / 2, z - .026, '#b7a98a', 0)
    for i in range(nx):
        for j in range(ny): box(W / nx - gap, D / ny - gap, th, (i + .5) * W / nx, (j + .5) * D / ny, z - th, vary(cs[(i + j) % len(cs)], tone), b=.004, seg=1, wob=.0015)
def flags(W, D, c, z=0, th=.04, row=.5, tone=.09):
    """uneven stone flags"""
    box(W, D, .02, W / 2, D / 2, z - .03, '#a89a80', 0); y = 0
    while y < D - .01:
        h = min(D - y, row * rr(.75, 1.25)); h = D - y if D - y - h < .15 else h; x = 0
        while x < W - .01:
            w = min(W - x, rr(.35, .85)); w = W - x if W - x - w < .2 else w; box(w - .012, h - .012, th, x + w / 2, y + h / 2, z - th, vary(c, tone), b=.008, seg=2, wob=.003); x += w
        y += h
def panelling(u0, u1, h, c, n=None, z=0):
    n = n or max(1, round((u1 - u0) / .62)); w = (u1 - u0) / n
    box(u1 - u0, .03, h, (u0 + u1) / 2, -.015, z, c, .002); box(u1 - u0, .05, .13, (u0 + u1) / 2, -.03, z, shade(c, .95), .01); box(u1 - u0, .065, .045, (u0 + u1) / 2, -.035, z + h - .01, shade(c, 1.05), .012)
    for i in range(n):
        m = u0 + (i + .5) * w
        for a, b, x, y in ((w - .16, .022, m, z + .2), (w - .16, .022, m, z + h - .1)): box(a, .03, b, x, -.035, y, c, .008)
        for s in (-1, 1): box(.022, .03, h - .29, m + s * (w / 2 - .09), -.035, z + .2, c, .008)
def cornice(u0, u1, z, c, s=1):
    for w, h, q in ((.05, .1, 0), (.09, .05, .1), (.14, .045, .15), (.19, .035, .195)): box(u1 - u0, w * s, h * s, (u0 + u1) / 2, -w * s / 2, z + (q - .23) * s, c, .012 * s)
def stones(u0, u1, z0, z1, c, y=0, row=.24, out=.03, tone=.12, holes=(), cw=(.28, .7)):
    """a face of rough blocks; anything in holes [(u0, u1, z0, z1)] is left open"""
    z = z0
    while z < z1 - .02:
        h = min(z1 - z, row * rr(.8, 1.2)); u = u0
        while u < u1 - .02:
            w = min(u1 - u, rr(*cw)); w = u1 - u if u1 - u - w < .12 else w; m, q = u + w / 2, z + h / 2
            if not any(a - w * .3 < m < b + w * .3 and e - h * .3 < q < f + h * .3 for a, b, e, f in holes): d = out * rr(.6, 1.3); box(w - .014, d + .03, h - .014, m, y - d / 2 + .015, z + .007, vary(c, tone), b=.014, seg=2, wob=.007)
            u += w
        z += h

# ---------- furniture ----------
WALNUT, OAK, CEDAR, IRON, BRASS, CREAM = '#7a4f33', '#c1935f', '#8d5a38', '#3b3733', '#c39a52', '#f3e8d3'
def chair(c=WALNUT, pad=None, style='loop'):
    """bentwood café chair"""
    r = .2; tube([(r * math.cos(a), r * math.sin(a) * .96, .445) for a in [i * pi / 8 for i in range(16)]], .017, c, closed=True, n=3); lathe([(0, .438), (.188, .438), (.194, .446), (.186, .456), (.08, .45), (0, .449)], 0, 0, 0, shade(c, 1.2) if not pad else c)
    if pad: soft(.37, .36, .06, 0, 0, .445, pad, e=2.4, puff=.25)
    tube([(-.19, .23, 0), (-.175, .185, .3), (-.17, .17, .46), (-.175, .2, .68), (-.13, .245, .87), (0, .26, .93), (.13, .245, .87), (.175, .2, .68), (.17, .17, .46), (.175, .185, .3), (.19, .23, 0)], .0145, c, n=5)
    if style == 'loop': tube([(-.115, .175, .455), (-.125, .2, .62), (-.085, .235, .78), (0, .245, .815), (.085, .235, .78), (.125, .2, .62), (.115, .175, .455)], .0105, c)
    elif style == 'cross': tube([(-.165, .178, .47), (-.06, .2, .64), (.05, .236, .77), (.13, .247, .87)], .0125, c); tube([(.165, .172, .47), (.06, .194, .64), (-.05, .23, .77), (-.13, .243, .87)], .0125, c)
    else:
        for u in (-.09, -.03, .03, .09): tube([(u, .175, .455), (u * 1.1, .212, .66), (u * 1.15, .25, .885 - abs(u) * .3)], .008, c, res=6)
    for s in (-1, 1): tube([(s * .135, -.135, .44), (s * .15, -.16, .22), (s * .165, -.19, 0)], [.017, .015, .012], c)
    tube([(.155 * math.cos(a), .02 + .165 * math.sin(a), .24) for a in [i * pi / 7 for i in range(14)]], .0085, c, closed=True, n=2, res=6)
def round_table(r=.36, h=.74, top=OAK, foot=IRON, th=.03):
    disc(r, th, 0, 0, h - th, top, .01, 40); lathe([(r - .03, 0), (r - .02, .02), (r - .05, .02)], 0, 0, h - th - .02, shade(top, .8), 40)
    lathe([(.05, .13), (.036, .2), (.024, .26), (.022, .42), (.032, .46), (.022, .5), (.024, h - .1), (.06, h - .05), (.13, h - .035)], 0, 0, 0, foot, 16)
    for i in range(3):
        a = i * 2 * pi / 3 + .5; q = lambda d, z: (d * math.cos(a), d * math.sin(a), z)
        tube([q(.02, .17), q(.09, .15), q(.16, .07), q(.25, .03), q(.29, .015)], [.024, .021, .017, .014, .02], foot)
def plank_table(w=1.4, d=.72, h=.75, c=OAK, leg=None, boards=5, th=.045):
    leg = leg or c
    for i in range(boards): box(w * rr(.992, 1), d / boards - .003, th, 0, (i + .5) * d / boards - d / 2, h - th, vary(c, .05), .006)
    for s in (-1, 1): box(w - .22, .025, .09, 0, s * (d / 2 - .08), h - th - .09, leg, .005); box(.025, d - .2, .09, s * (w / 2 - .1), 0, h - th - .09, leg, .005)
    for a in (-1, 1):
        for b in (-1, 1): box(.07, .07, h - th, a * (w / 2 - .1), b * (d / 2 - .08), 0, leg, .008, taper=.72)
def low_table(w=1.1, d=.7, h=.34, c=CEDAR): 
    box(w, d, .035, 0, 0, h - .035, c, .012); box(w - .16, d - .16, .05, 0, 0, h - .085, shade(c, .85), .006)
    for a in (-1, 1):
        for b in (-1, 1): box(.06, .06, h - .03, a * (w / 2 - .09), b * (d / 2 - .09), 0, shade(c, .9), .01)
def stool(h=.66, c=WALNUT, top=None, r=.165):
    if top: disc(r - .005, .02, 0, 0, h - .06, c); soft(r * 2, r * 2, .07, 0, 0, h - .05, top, e=2.3, puff=.15)
    else: lathe([(0, h - .03), (r - .015, h - .035), (r, h - .02), (r - .008, h - .002), (r * .6, h - .008), (0, h - .012)], 0, 0, 0, c, 30)
    for i in range(4):
        a = i * pi / 2 + pi / 4; tube([(r * .62 * math.cos(a), r * .62 * math.sin(a), h - .03), (r * .85 * math.cos(a), r * .85 * math.sin(a), h * .5), (r * 1.12 * math.cos(a), r * 1.12 * math.sin(a), 0)], [.016, .015, .012], c, n=3)
    q = r * .96; tube([(q * math.cos(a), q * math.sin(a), h * .3) for a in [i * pi / 7 for i in range(14)]], .009, c, closed=True, n=2, res=6)
def dining(c='#5a3a28', pad='#a9c2cb', back='splat'):
    """a joined wooden chair with a curved back"""
    for s in (-1, 1):
        tube([(s * .185, -.18, 0), (s * .185, -.185, .43)], .021, c, n=1); tube([(s * .175, .24, 0), (s * .18, .19, .25), (s * .18, .185, .46), (s * .185, .215, .7), (s * .175, .27, .9)], .021, c)
        box(.022, .34, .05, s * .185, 0, .37, c, .005); box(.018, .34, .022, s * .185, .01, .17, c, .004)
    box(.36, .022, .05, 0, -.185, .37, c, .005); box(.36, .022, .05, 0, .185, .37, c, .005); box(.42, .41, .028, 0, -.005, .42, c, .01)
    if pad: soft(.4, .38, .055, 0, -.01, .445, pad, e=3.4, puff=.2)
    tube([(-.19, .262, .86), (-.1, .285, .9), (0, .292, .91), (.1, .285, .9), (.19, .262, .86)], .03, c, flat=.62)
    if back == 'splat':
        box(.36, .018, .035, 0, .2, .53, c, .006, tilt=-.14)
        for u in (-.075, 0, .075): tube([(u * .75, .203, .55), (u * .9, .222, .68), (u * 1.25, .275, .87)], .013, c, res=6)
    else: sheet(lambda a, b: Vector(((a - .5) * .33, .2 + .075 * b + .025 * (1 - (2 * a - 1) ** 2), .62 + .25 * b)), 8, 4, c, thick=.018)
def cat(c='#d08a4e', w='#f4e8d6'):
    """asleep, curled up"""
    pts = [(.125 * math.cos(a), .095 * math.sin(a), .055) for a in [.5 + i * .62 for i in range(8)]]; tube(pts, [.035, .062, .072, .075, .075, .068, .055, .04], c, res=14, n=4)
    soft(.17, .13, .1, 0, 0, .0, w, e=2.2); soft(.1, .09, .08, .12, -.05, .035, c, e=2.1); soft(.05, .04, .035, .155, -.085, .04, w, e=2.1)
    for s in (-1, 1): lathe([(0, 0), (.018, 0), (.003, .034), (0, .035)], .118 + s * .026, -.045 + s * .014, .108, c, 8)
    tube([(-.09, -.085, .03), (-.02, -.13, .025), (.07, -.135, .025), (.13, -.12, .03)], [.024, .022, .02, .012], c, res=10)
def record_player(c='#7a4f33'):
    box(.42, .34, .11, 0, 0, 0, c, .012); disc(.14, .012, -.04, 0, .11, '#3a3836', .003, 40); disc(.045, .002, -.04, 0, .122, '#c4714a', .0005, 24); tube([(.16, .12, .11), (.16, .12, .15), (.15, .0, .15), (.06, -.05, .13)], .006, '#c9c4b8'); lathe([(0, 0), (.022, 0), (.02, .015), (0, .016)], .16, .12, .11, '#c9c4b8', 14)
    box(.42, .02, .32, 0, .2, .1, shade(c, .9), .008, tilt=-.3)
def fireplace(w=1.5, h=1.25, d=.32, c='#a89c8c', timber='#6a4630'):
    """stands against a wall, facing -y"""
    a, b = .42, .78
    for u0, u1 in ((-w / 2, -a), (a, w / 2)): stones(u0, u1, 0, h, c, -.2, row=.2, out=.05, cw=(.18, .4)); box(u1 - u0 - .02, d - .1, h, (u0 + u1) / 2, -(d - .1) / 2, 0, shade(c, .8), .01)
    stones(-a, a, b, h, c, -.2, row=.24, out=.05, cw=(.16, .28)); box(2 * a, .2, h - b, 0, -.1, b, shade(c, .8), .01); box(2 * a, .02, b, 0, -.012, 0, '#3f3530', .002)
    box(w + .24, d + .12, .1, 0, -(d + .12) / 2, h, timber, .018); box(w + .3, .95, .05, 0, -.47, 0, shade(c, .92), .014)
    for i, (x, y, r) in enumerate(((-.1, -.2, .2), (.12, -.17, -.25), (0, -.24, .05))): tube([(x - .2, y - r * .2, .1 + i * .05), (x + .2, y + r * .2, .13 + i * .05)], .045, '#5a4030', n=1, res=10)
    tube([(-.3, -.33, .1), (.3, -.33, .1)], .012, IRON, n=1)
    for s in (-.28, .28): tube([(s, -.34, .05), (s, -.34, .3)], .012, IRON, n=1)
    for x, q, z in ((-.12, .1, .17), (.02, .15, .19), (.14, .1, .18), (-.03, .09, .16)): lathe([(0, 0), (.05, .03), (.06, .08), (.03, q + .06), (0, q + .16)], x, -.2 - (z - .16), z, '#ff9a3c', 10, glow=5)
    lamp_at(0, -.32, .36, 2.2, .1, '#ff9d55')
def barstool(c=IRON, seat='#6b5a50', h=.68):
    """a tall cross-back stool"""
    disc(.18, .03, 0, 0, h - .03, seat, .01, 30)
    for s in (-1, 1): tube([(s * .13, -.13, h - .03), (s * .15, -.17, h * .5), (s * .17, -.2, 0)], .013, c, n=3); tube([(s * .17, .24, 0), (s * .145, .17, h * .6), (s * .15, .16, h), (s * .165, .2, h + .3)], .013, c)
    tube([(-.165, .2, h + .3), (-.1, .215, h + .34), (0, .22, h + .345), (.1, .215, h + .34), (.165, .2, h + .3)], .015, c)
    tube([(-.15, .165, h + .02), (0, .18, h + .17), (.15, .205, h + .32)], .009, c); tube([(.15, .162, h + .02), (0, .176, h + .17), (-.15, .201, h + .32)], .009, c)
    tube([(.165 * math.cos(a), .02 + .18 * math.sin(a), .24) for a in [i * pi / 7 for i in range(14)]], .009, c, closed=True, n=2, res=6)
def armchair(c='#7d4a3c', leg=WALNUT, cushion=None, wings=True):
    soft(.74, .74, .26, 0, .02, .14, c, e=5); soft(.54, .6, .17, 0, -.07, .34, shade(c, 1.07), e=4, puff=.18)
    soft(.62, .24, .72, 0, .33, .32, c, e=3.6, tilt=-.16)
    for u in (-.16, 0, .16):
        for z in (.68, .84): lathe([(0, 0), (.012, -.004), (.014, .004), (0, .01)], u, .228 + (z - .6) * .16, z, shade(c, .75), 10)
    for s in (-1, 1):
        soft(.17, .72, .4, s * .37, -.02, .2, c, e=3.4); soft(.2, .76, .15, s * .375, -.03, .53, shade(c, 1.04), e=2.3)
        if wings: soft(.1, .32, .42, s * .33, .24, .66, c, e=2.8, tilt=-.14, turn=s * .16)
        for y in (-.29, .3): lathe([(.03, .16), (.034, .12), (.02, .07), (.024, .04), (.016, 0)], s * .3, y, 0, leg, 12)
    if cushion: soft(.4, .13, .38, .03, .15, .5, cushion, e=2.6, tilt=-.3, turn=.12)
def banquette(L, c='#5f7f73', wood=WALNUT, back=.98):
    box(L, .5, .3, 0, 0, .02, wood, .01); box(L + .03, .045, back + .05, 0, .29, 0, wood, .01); box(L + .06, .11, .045, 0, .27, back + .04, shade(wood, 1.1), .012); n = max(1, round(L / .62)); w = L / n
    for i in range(n): u = (i + .5) * w - L / 2; soft(w - .006, .54, .17, u, -.02, .31, vary(c, .03), e=5, puff=.14); soft(w - .008, .15, .5, u, .215, .47, vary(c, .03), e=4, tilt=-.1)
def cushion(c, x=0, y=0, z=0, s=.42, turn=0, tilt=-.35): soft(s, .15, s, x, y, z, c, e=2.7, tilt=tilt, turn=turn)

# ---------- light ----------
def lamp_at(x, y, z, k=1, r=.05, warm='#ffd9a0'): p = S['m'] @ Vector((x, y, z)); LIGHTS.append([list(p), warm, k, r])
GLOW = '#ffe6b0'
def pendant(z, drop, kind='tulip', c='#5f8078', k=1):
    """hangs from height z"""
    tube([(0, 0, z), (0, 0, z - drop)], .006, IRON, n=1, res=6); disc(.055, .03, 0, 0, z - .03, BRASS); q = z - drop
    if kind == 'tulip': lathe([(.02, .03), (.032, .0), (.06, -.05), (.115, -.1), (.135, -.16), (.15, -.2), (.144, -.2), (.128, -.16), (.108, -.1), (.055, -.05), (.0, -.01)], 0, 0, q, '#fff0cf', 28, glow=.9); lathe([(.018, .06), (.03, .04), (.036, -.01), (.03, -.03)], 0, 0, q, BRASS, 16); lathe([(0, -.05), (.03, -.08), (.036, -.12), (0, -.15)], 0, 0, q, GLOW, 14, glow=6)
    elif kind == 'dome': lathe([(.02, .05), (.035, .02), (.09, -.01), (.17, -.08), (.2, -.17), (.205, -.18), (.194, -.175), (.16, -.085), (.085, -.02), (0, .0)], 0, 0, q, c, 32); lathe([(0, -.06), (.034, -.09), (.042, -.13), (0, -.17)], 0, 0, q, GLOW, 14, glow=7)
    elif kind == 'paper':
        lathe([(.06, 0)] + [(.2 * math.sin(.32 + 2.5 * i / 16) ** .8 + (.003 if i % 2 else 0), -.36 * i / 16) for i in range(17)] + [(.06, -.36)], 0, 0, q, '#fbe9c6', 40, glow=.42); disc(.065, .02, 0, 0, q - .01, WALNUT); disc(.065, .02, 0, 0, q - .37, WALNUT)
    elif kind == 'lantern':
        T, B, z0, z1 = .105, .072, q - .09, q - .37
        for a in range(4):
            u, v = ((1, 1), (-1, 1), (-1, -1), (1, -1))[a]; u2, v2 = ((-1, 1), (-1, -1), (1, -1), (1, 1))[a]
            tube([(u * T, v * T, z0), (u * B, v * B, z1)], .008, IRON, n=1, res=6); tube([(u * T, v * T, z0), (u2 * T, v2 * T, z0)], .009, IRON, n=1, res=6); tube([(u * B, v * B, z1), (u2 * B, v2 * B, z1)], .009, IRON, n=1, res=6)
        with at(0, 0, 0, pi / 4):
            lathe([(0, .05), (.018, .05), (.014, .025), (.06, .0), (.075, -.03), (.17, -.075), (.172, -.095), (0, -.095)], 0, 0, q, IRON, 4, smooth=False); lathe([(0, -.36), (.112, -.365), (.108, -.385), (.05, -.4), (0, -.41)], 0, 0, q, IRON, 4, smooth=False)
        lathe([(0, -.2), (.012, -.21), (.024, -.255), (.018, -.3), (.012, -.36), (0, -.362)], 0, 0, q, GLOW, 12, glow=7)
    lamp_at(0, 0, q - .24, k, .07)
def shade_lamp(h=1.5, c='#f6dfae', base=BRASS, table=False, k=1, r=.2):
    if table: lathe([(0, 0), (.075, 0), (.08, .015), (.04, .03), (.022, .06), (.045, .11), (.055, .16), (.03, .22), (.012, .25), (.012, h - .16), (0, h - .15)], 0, 0, 0, base, 20)
    else: lathe([(0, 0), (.15, 0), (.155, .02), (.05, .04), (.018, .07), (.014, .6), (.022, .62), (.014, .64), (.012, h - .2), (0, h - .19)], 0, 0, 0, base, 20)
    lathe([(r, h - .27), (r * .97, h - .272), (r * .56, h), (r * .58, h + .004), (r + .004, h - .274)], 0, 0, 0, c, 32, glow=1.1); lathe([(0, h - .16), (.03, h - .13), (0, h - .09)], 0, 0, 0, GLOW, 12, glow=5); lamp_at(0, 0, h - .13, k, .06)
def sconce(c=BRASS, k=.6):
    disc(.05, .02, 0, 0, 0, c) if 0 else box(.09, .025, .16, 0, -.012, -.08, c, .01); tube([(0, -.02, 0), (0, -.1, -.03), (0, -.13, .03)], .008, c); lathe([(.03, 0), (.07, .03), (.085, .1), (.08, .1), (.06, .035), (0, .01)], 0, -.13, .03, '#fff0cf', 20, glow=1.2); lamp_at(0, -.15, .1, k, .04)

# ---------- small things ----------
def cup(c=CREAM, coffee='#7a4a2c', s=1, saucer=True, handle=True):
    if saucer: STEAM.append([round(q, 3) for q in S['m'] @ Vector((0, 0, .06 * s))])
    if saucer: lathe([(0, 0), (.035 * s, 0), (.07 * s, .009), (.072 * s, .012), (.036 * s, .006), (0, .006)], 0, 0, 0, c, 24)
    z = .006 if saucer else 0; lathe([(0, z), (.022 * s, z), (.026 * s, z + .008), (.038 * s, z + .035 * s), (.041 * s, z + .06 * s), (.038 * s, z + .06 * s), (.035 * s, z + .036 * s), (0, z + .02)], 0, 0, 0, c, 24); disc(.0365 * s, .003, 0, 0, z + .049 * s, coffee, .0005, 20)
    if handle: tube([(.037 * s, 0, z + .05 * s), (.06 * s, 0, z + .048 * s), (.06 * s, 0, z + .022 * s), (.032 * s, 0, z + .02 * s)], .0045 * s, c, res=6)
def teapot(c='#5c7a6b', s=1, iron=False):
    lathe([(0, 0), (.045 * s, 0), (.08 * s, .035 * s), (.085 * s, .065 * s), (.065 * s, .105 * s), (.035 * s, .12 * s), (.034 * s, .124 * s), (.012 * s, .134 * s), (.014 * s, .147 * s), (0, .153 * s)], 0, 0, 0, c, 26); tube([(.07 * s, 0, .05 * s), (.11 * s, 0, .07 * s), (.135 * s, 0, .115 * s)], [.018 * s, .012 * s, .009 * s], c)
    if iron: tube([(-.05 * s, 0, .11 * s), (-.05 * s, 0, .17 * s), (0, 0, .2 * s), (.05 * s, 0, .17 * s), (.05 * s, 0, .11 * s)], .005 * s, IRON)
    else: tube([(-.07 * s, 0, .095 * s), (-.125 * s, 0, .095 * s), (-.12 * s, 0, .045 * s), (-.075 * s, 0, .04 * s)], .008 * s, c)
BOOKS = ['#8d4438', '#48635f', '#b98a43', '#5f6f4d', '#6d5270', '#c9a87c', '#3e4f66', '#a5644a', '#d8c39c', '#7a3a3f', '#39504a']
def book(w, d, h, c, x=0, y=0, z=0, turn=0, tilt=0, roll=0):
    """standing, spine toward -y"""
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Rotation(roll, 4, 'Y'); old = S['m']; S['m'] = old @ M
    box(w - .006, d - .008, h - .01, 0, .003, .005, '#efe2c6', .001, seg=1, wob=.0008); t = .003
    for s in (-1, 1): box(t, d, h, s * (w - t) / 2, 0, 0, c, .001, seg=1, wob=.0008)
    box(w, .006, h, 0, -d / 2, 0, c, .002, seg=1, wob=.0008); S['m'] = old
def book_row(L, h=.26, d=.17, tones=BOOKS, full=1):
    """a shelf of books from x = 0 to L"""
    x = 0
    while x < L * full - .02:
        w = rr(.018, .048); q = h * rr(.72, .98)
        if x + w > L: break
        if rnd.random() < .05 and x + .1 < L: book(w, d * rr(.8, .95), q, rnd.choice(tones), x + .055, 0, .003, roll=.24); x += w + .075; continue
        book(w, d * rr(.8, .98), q, rnd.choice(tones), x + w / 2, 0, 0); x += w + .0012
def book_pile(n=4, tones=BOOKS, s=1):
    z = 0
    for i in range(n): t = rr(.022, .045) * s; flip = pi if rnd.random() < .5 else 0; old = S['m']; S['m'] = old @ Matrix.Translation((rr(-.012, .012), rr(-.012, .012), z + t / 2)) @ Matrix.Rotation(rr(-.3, .3) + flip, 4, 'Z') @ Matrix.Rotation(pi / 2, 4, 'Y') @ Matrix.Translation((0, 0, -.12 * s)); book(t, .17 * s, .24 * s * rr(.85, 1), rnd.choice(tones)); S['m'] = old; z += t + .001
    return z
def open_book(c='#8d4438', s=1):
    for q in (-1, 1): sheet(lambda u, v, q=q: Vector((q * u * .15 * s, (v - .5) * .21 * s, .006 + .022 * s * math.sin(min(1, u * 1.25) * pi * .75) * (1 - u * .35))), 10, 2, '#f7edd6', thick=.006, wob=.0005)
    box(.32 * s, .225 * s, .005, 0, 0, 0, c, .001, seg=1)
def jar(c='#d9c7a2', h=.15, r=.05, lid=WALNUT): lathe([(0, 0), (r * .92, 0), (r, .008), (r, h * .76), (r * .8, h * .86), (0, h * .86)], 0, 0, 0, c, 20); lathe([(0, 0), (r * .84, 0), (r * .86, h * .1), (r * .2, h * .13), (0, h * .13)], 0, 0, h * .86, lid, 18)
def bottle(c='#6f8a6a', h=.3, r=.038): lathe([(0, 0), (r * .95, 0), (r, .006), (r, h * .58), (r * .78, h * .68), (r * .34, h * .78), (r * .32, h * .95), (r * .42, h * .955), (r * .42, h), (0, h)], 0, 0, 0, c, 16)
def vase(c='#7fa0a0', h=.2, r=.06, neck=.5): lathe([(0, 0), (r * .6, 0), (r * .95, h * .25), (r, h * .42), (r * .75, h * .7), (r * neck, h * .86), (r * neck * 1.25, h), (r * neck * 1.1, h), (r * neck * .85, h * .85), (0, h * .7)], 0, 0, 0, c, 24)
def pot(r=.14, h=.24, c='#c4714a', saucer=True):
    lathe([(0, 0), (r * .68, 0), (r * .92, h * .78), (r * 1.02, h * .78), (r * 1.05, h * .98), (r * .95, h), (r * .88, h * .9), (0, h * .88)], 0, 0, .012 if saucer else 0, c, 28); disc(r * .84, .005, 0, 0, h * .87, '#5a4030')
    if saucer: lathe([(0, 0), (r * .8, 0), (r * .95, .025), (r * .9, .025), (0, .01)], 0, 0, 0, shade(c, .92), 28)
def frame(w, h, c=WALNUT, inside='#e9dcc0', mount=None):
    """on a wall, centred on x, standing on z = 0"""
    box(w - .02, .012, h - .02, 0, -.008, .01, inside, .001, seg=1)
    if mount: box(w * .55, .014, h * .55, 0, -.0095, h * .225, mount, .001, seg=1)
    for s in (-1, 1): box(.035, .03, h, s * (w / 2 - .0175), -.018, 0, c, .007)
    for z in (0, h - .035): box(w, .03, .035, 0, -.018, z, c, .007)
def shelf(L, d=.2, c=WALNUT, th=.028, brackets=True):
    box(L, d, th, 0, -d / 2, -th, c, .006)
    if brackets:
        for s in (-1, 1): tube([(s * (L / 2 - .12), -.012, -.2), (s * (L / 2 - .12), -.05, -.09), (s * (L / 2 - .12), -d * .85, -.035)], .008, IRON)
def crockery(L, d=.15, kinds='cjbp', tones=(CREAM, '#a9bdb4', '#d9b18c', '#7fa0a0', '#e7d3a6'), y=None, gap=.03):
    x = .05; y = -d * .55 if y is None else y
    while x < L - .06:
        k = rnd.choice(kinds); c = rnd.choice(tones)
        with at(x, y + rr(-.012, .012), 0, rr(-2, 2)):
            if k == 'c': cup(c, saucer=False); w = .09
            elif k == 'j': h = rr(.11, .18); r = rr(.04, .055); jar(c, h, r); w = r * 2 + .01
            elif k == 'b': bottle(rnd.choice(['#6f8a6a', '#a7693f', '#5f7884', '#c9a24e']), rr(.24, .3)); w = .085
            elif k == 'p': 
                for q in range(rnd.randint(3, 6)): lathe([(0, 0), (.05, .002), (.08, .014), (.076, .015), (0, .007)], 0, 0, q * .009, c, 20)
                w = .17
            elif k == 't': teapot(c, .8); w = .2
            else: vase(c, rr(.12, .19), rr(.04, .06)); w = .12
        x += w + gap * rr(.6, 2)
def bookcase(w, h, d=.28, c=WALNUT, n=5, fill=1, cab=0, tones=BOOKS):
    """against a wall: centred on x"""
    with put(layer='shell'):
        box(w, .02, h, 0, -.01, 0, shade(c, .72), .001)
        for s in (-1, 1): box(.035, d, h, s * (w / 2 - .0175), -d / 2, 0, c, .006)
        box(w + .06, d + .04, .05, 0, -d / 2 - .01, h, c, .014); box(w + .02, d + .02, .1, 0, -d / 2, 0, shade(c, .92), .01)
        z0 = .1
        if cab:
            box(w - .06, d - .02, cab - .1, 0, -d / 2, .1, shade(c, .97), .004); k = max(2, round(w / .5))
            for i in range(k): u = (i + .5) * (w - .07) / k - (w - .07) / 2; box((w - .07) / k - .05, .02, cab - .2, u, -d - .005, .15, c, .012); lathe([(0, 0), (.012, .003), (0, .02)], u + .06, -d - .02, cab * .55, BRASS, 10)
            z0 = cab
        for i in range(n): z = z0 + (h - z0) * i / n; box(w - .06, d - .01, .026, 0, -d / 2, z, c, .004)
    step = (h - z0) / n
    for i in range(n):
        z = z0 + step * i + .027
        with at(-w / 2 + .045, -d / 2 - .01, z), put(dens=.8): book_row(w - .1, min(.3, step - .06), d - .08, tones, fill if rnd.random() < .7 else fill * rr(.7, .95))
def espresso(c='#b9b4a6', trim='#7d4a3c'):
    box(.7, .42, .1, 0, 0, .03, shade(c, .7), .02); box(.7, .2, .34, 0, .11, .12, c, .035, seg=4); box(.72, .4, .13, 0, 0, .43, c, .04, seg=4); box(.6, .012, .06, 0, -.205, .465, trim, .005); box(.62, .3, .012, 0, -.03, .125, '#6d6a64', .003)
    for u in (-.18, .18): lathe([(.04, .06), (.042, .02), (.034, 0), (.0, 0)], u, -.09, .36, '#8b877c', 18); tube([(u, -.12, .375), (u, -.25, .365)], [.01, .016], WALNUT, n=2)
    for s in (-1, 1): tube([(s * .31, -.15, .45), (s * .33, -.2, .35), (s * .32, -.2, .22)], .006, '#8b877c')
    for u in (-.24, -.08, .08, .24):
        with at(u, .05, .56): cup(CREAM, saucer=False)
def cake_dome(c='#b98a43', s=1):
    lathe([(0, 0), (.07, 0), (.02, .03), (.02, .09), (.15, .105), (.155, .115), (0, .115)], 0, 0, 0, CREAM, 28); lathe([(0, .115), (.105, .115), (.11, .125), (.105, .19), (.08, .2), (0, .2)], 0, 0, 0, c, 26)
    for i in range(7): a = i * 2 * pi / 7; lathe([(0, 0), (.014, .005), (.012, .022), (0, .027)], .07 * math.cos(a), .07 * math.sin(a), .198, '#a83f3c', 8)
def pastries(n=5, w=.34, d=.2):
    box(w, d, .012, 0, 0, 0, CREAM, .005)
    for i in range(n): x = (i + .5) * w / n - w / 2; tube([(x - .028, -.05, .03), (x - .01, -.015, .045), (x + .01, .02, .045), (x + .028, .055, .03)], [.008, .026, .026, .008], vary('#cf924e', .08), res=8)
def rug(w, d, c, edge, x=0, y=0, round_=False):
    if round_: disc(w / 2, .012, x, y, .001, edge, .004, 48); disc(w / 2 - .12, .013, x, y, .002, c, .004, 48); return
    box(w, d, .012, x, y, .001, edge, .005); box(w - .22, d - .22, .013, x, y, .002, c, .003); box(w - .44, d - .44, .0135, x, y, .003, shade(c, 1.12), .003)

# ---------- green things: only where they grow. The leaves themselves are painted sprigs, placed by the page ----------
def sprig(kind, p, up=(0, 0, 1), size=.2, tint=1., sway=1.):
    M = S['m']; q = M @ Vector(p); u = (M.to_3x3() @ Vector(up)).normalized(); SPRIGS.append([kind, [round(v, 3) for v in q], [round(v, 3) for v in u], round(size, 3), round(tint, 2), round(sway, 2)])
def bush(kind='leaf', r=.25, h=.4, n=40, size=.2, z=0, flower=None, nf=0, fs=.12, droop=0):
    for i in range(n):
        a = i * 2.39996; t = (i + .5) / n; e = t ** .6 * pi * .55; d = Vector((math.cos(a) * math.sin(e), math.sin(a) * math.sin(e), math.cos(e))); p = Vector((d.x * r * .62, d.y * r * .62, z + h * .3 + d.z * h * .5)); up = Vector((d.x, d.y, .55 + d.z * .6 - droop)); sprig(kind, p + Vector((rr(-1, 1), rr(-1, 1), rr(-1, 1))) * r * .1, up, size * rr(.8, 1.2), .72 + .33 * (d.z * .5 + .5) + rr(-.05, .05))
    for i in range(nf if flower else 0): a = rr(0, 2 * pi); e = rr(0, 1.35); d = Vector((math.cos(a) * math.sin(e), math.sin(a) * math.sin(e), math.cos(e))); sprig(flower, (d.x * r * .95, d.y * r * .95, z + h * .34 + d.z * h * .72), (d.x * .5, d.y * .5, 1), fs * rr(.8, 1.2), rr(.92, 1.05))
def trail(pts, kind='ivy', step=.07, size=.13, spread=.05, z=0, tint=1):
    P = smooth_path(pts, 10); acc = 0
    for a, b in zip(P, P[1:]):
        acc += (b - a).length
        while acc > step: acc -= step; q = b + Vector((rr(-1, 1), rr(-1, 1), rr(-1, 1))) * spread; sprig(kind, q, Vector((rr(-1, 1), rr(-1, 1), rr(-.4, .9))) + (b - a).normalized() * .5, size * rr(.7, 1.25), rr(.8, 1.05) * tint, .6)
def bouquet(c='#7fa0a0', kinds=('rose', 'white'), n=9, h=.2, r=.055, size=.12, spread=.12, green='leaf'):
    vase(c, h, r)
    for i in range(n): a = i * 2.4; e = .25 + .75 * (i / n); sprig(green, (math.cos(a) * r * .5, math.sin(a) * r * .5, h), (math.cos(a) * e, math.sin(a) * e, 1), size * 1.5, rr(.8, 1), .5)
    for i in range(n): a = i * 2.4 + .7; e = (i / n) ** .5; sprig(kinds[i % len(kinds)], (math.cos(a) * spread * e, math.sin(a) * spread * e, h + size * (1.05 - e * .5)), (math.cos(a) * e * .6, math.sin(a) * e * .6, 1), size * rr(.85, 1.15), rr(.95, 1.05), .5)
def branch(pts, r=.03, kind='blossom', c='#5a4032', n=26, size=.24, spread=.2):
    tube(pts, [r, r * .7, r * .35], c); P = smooth_path(pts, 10)
    for i in range(n): p = P[int(len(P) * rr(.25, .99))]; d = Vector((rr(-1, 1), rr(-1, 1), rr(-.5, 1))); sprig(kind, p + d * spread, d, size * rr(.75, 1.2), rr(.88, 1.05))

# ---------- pieces for the warm "painted film" cafés: Komorebi and Rain & Pages ----------
def moon_lantern(z, drop, r=.25, k=1):
    """a round ribbed paper lantern, hung from height z"""
    tube([(0, 0, z), (0, 0, z - drop)], .007, IRON, n=1, res=6); q = z - drop; n = 26; e = .3
    lathe([(r * math.sin(e + (pi - 2 * e) * i / n) + (.004 if i % 2 else 0), -r * .92 * (1 - math.cos(e + (pi - 2 * e) * i / n))) for i in range(n + 1)], 0, 0, q, '#ffe3ad', 44, glow=.55)
    for i in (5, 9, 13, 17, 21): a = e + (pi - 2 * e) * i / n; lathe([(r * math.sin(a) + .001, -.004), (r * math.sin(a) + .007, 0), (r * math.sin(a) + .001, .004)], 0, 0, q - r * .92 * (1 - math.cos(a)), '#c99a5c', 44)
    lathe([(0, .02), (r * .33, .02), (r * .34, -.02), (0, -.02)], 0, 0, q - .01, WALNUT, 28); lathe([(0, .02), (r * .33, .02), (r * .34, -.02), (0, -.02)], 0, 0, q - r * 1.8, WALNUT, 28); lamp_at(0, 0, q - r * .9, k, .1)
def five_petals(r, c='#fbeadd', y=-.012, x=0, z=0, turn=0, th=.004):
    """a flat cherry flower on something upright that faces -y"""
    sheet(lambda u, v: Vector((x + r * .64 * u * math.cos(v * 2 * pi), y + .003, z + r * .64 * u * math.sin(v * 2 * pi))), 3, 16, c, thick=th, wob=0)
    for i in range(5):
        a = turn + i * 2 * pi / 5 + pi / 2; f = lambda u, v, a=a: (lambda l, s: Vector((x + r * (l * math.cos(a) - s * math.sin(a)), y, z + r * (l * math.sin(a) + s * math.cos(a)))))(.16 + .84 * u - .1 * max(0, 1 - abs(v - .5) * 5) * max(0, u - .7) / .3, (v - .5) * .92 * math.sin(pi * min(1, .1 + u * .85)) ** .7)
        sheet(f, 8, 6, c, thick=th, wob=0)
def noren(w, h, c='#c4627a', panels=3, bar=True, motif=True, y=-.05):
    """a split door curtain hanging from z = 0"""
    if bar: tube([(-w / 2 - .12, y, .01), (w / 2 + .12, y, .01)], .016, WALNUT, n=1)
    p = w / panels
    for i in range(panels):
        u = -w / 2 + (i + .5) * p; sheet(lambda a, b: Vector((u + (a - .5) * (p - .018), y + .014 * math.sin(a * 9 + i * 2) * (.25 + b), -h * b + .008 * math.sin(a * 5 + i))), 14, 10, vary(c, .03), thick=.006)
        for q in (-.3, .3): box(.05, .008, .06, u + q * p, y, -.025, shade(c, .9), .002)
    if motif: five_petals(min(p, h) * .3, y=y - .024, z=-h * .5)
def pastry_case(w=1.2, d=.5, h=.52, frame='#4a3a32'):
    """a curved glass case, front to -y; the glass itself is left to the painter"""
    box(w, d, .06, 0, 0, 0, frame, .01); box(w - .06, d - .06, .012, 0, 0, .06, '#e8c795', .003); box(w, .16, .035, 0, d / 2 - .08, h - .035, frame, .01); box(w - .04, .02, h - .08, 0, d / 2 - .012, .05, '#b98a5a', .004); box(w - .12, .03, .016, 0, d / 2 - .1, h - .055, '#ffe9bd', .004, glow=5)
    arc = [(d / 2 - .02, h - .02), (.06, h - .02), (-d * .28, h * .88), (-d * .43, h * .62), (-d * .48, h * .3), (-d * .48, .05)]
    for s in (-1, 1): tube([(s * (w / 2 - .015), y, z) for y, z in arc], .017, frame); box(.03, .03, h - .05, s * (w / 2 - .015), d / 2 - .02, .04, frame, .004)
    tube([(-w / 2, -d * .48, .065), (w / 2, -d * .48, .065)], .012, frame, n=1); tube([(-w / 2, -d * .3, h * .87), (w / 2, -d * .3, h * .87)], .007, frame, n=1); box(w - .05, d * .62, .014, 0, .06, h * .5, '#d9b98c', .003)
    cakes = ('#f0c98d', '#e8a3a0', '#a9b26f', '#8a5236', '#f3dfbd', '#d98e6a')
    for lv, n in ((.074, 5), (h * .5 + .014, 6)):
        for i in range(n):
            u = -w / 2 + .12 + i * (w - .24) / (n - 1); c = cakes[(i * 5 + int(lv * 10)) % 6]; y = -.05 if lv < .1 else .06
            if i % 3 == 0: disc(.085, .01, u, y, lv, CREAM, .003, 22); disc(.066, .055, u, y, lv + .01, c, .012, 22); disc(.06, .012, u, y, lv + .064, shade(c, 1.15), .005, 22); soft(.024, .024, .022, u, y, lv + .074, '#b8434a', e=2)
            elif i % 3 == 1: [soft(.062, .062, .05, u + q * .07 - .035, y + p * .07 - .035, lv, c, e=2.2) for q in (0, 1) for p in (0, 1)]
            else: tube([(u - .06, y - .03, lv + .02), (u - .02, y + .005, lv + .035), (u + .02, y + .005, lv + .035), (u + .06, y - .03, lv + .02)], [.01, .03, .03, .01], '#cf924e', res=10)
def parasol(r=1.15, h=2.25, c='#c8444a', n=20):
    """a flat oiled-paper umbrella"""
    tube([(0, 0, 0), (0, 0, h + .1)], .028, WALNUT, n=1); lathe([(0, 0), (.2, 0), (.19, .05), (.05, .08), (0, .08)], 0, 0, 0, IRON, 24)
    lathe([(0, h + .05), (.03, h + .04), (r * .33, h - .07), (r * .66, h - .2), (r, h - .36)][::-1], 0, 0, 0, c, n, smooth=False); lathe([(0, h + .005), (.03, h - .005), (r * .33, h - .115), (r * .66, h - .245), (r, h - .375)], 0, 0, 0, shade(c, .8), n, smooth=False)
    for i in range(n): a = 2 * pi * i / n; tube([(.05 * math.cos(a), .05 * math.sin(a), h + .045), (r * .5 * math.cos(a), r * .5 * math.sin(a), h - .13), (r * 1.01 * math.cos(a), r * 1.01 * math.sin(a), h - .36)], .008, shade(c, .72), n=2, res=5); tube([(.05 * math.cos(a), .05 * math.sin(a), h - .3), (r * .55 * math.cos(a), r * .55 * math.sin(a), h - .2)], .006, WALNUT, n=1, res=5)
    lathe([(0, .12), (.03, .1), (.05, .03), (.06, 0), (0, 0)], 0, 0, h + .03, WALNUT, 14)
def tall_plant(r=.17, h=.32, c='#c9a27a', size=.8, n=7, spread=.5):
    """a big-leaved plant in a pot"""
    pot(r, h, c)
    for i in range(n): a = i * 2.4; e = .12 + spread * (i / n); sprig('broad', (math.cos(a) * r * .45, math.sin(a) * r * .45, h * .85), (math.cos(a) * e, math.sin(a) * e, 1), size * .88 * rr(.8, 1.1), rr(.86, 1.04), .5)
def bud_vase(c='#f1ead9', h=.15, kind='blossom', n=3, size=.24):
    vase(c, h, .045)
    for i in range(n): a = i * 2.3; sprig(kind, (0, 0, h * .85), (.45 * math.cos(a), .45 * math.sin(a), 1), size * rr(.8, 1.1), rr(.95, 1.05), .4)
def dome_lamp(z, drop, c='#4f6a55', r=.24, k=1):
    """an enamel shade with a warm bulb showing"""
    tube([(0, 0, z), (0, 0, z - drop)], .006, IRON, n=1, res=6); disc(.05, .03, 0, 0, z - .03, BRASS); q = z - drop
    lathe([(.02, .06), (.04, .05), (.05, .0), (.1, -.02), (r * .8, -.09), (r, -.19), (r * 1.02, -.2), (r * .97, -.195), (r * .76, -.1), (.08, -.03), (0, -.02)], 0, 0, q, c, 36); lathe([(r * .94, -.186), (r * .74, -.105), (.09, -.04), (0, -.035)], 0, 0, q, '#ffe2a6', 36, glow=.8); lathe([(0, -.08), (.03, -.1), (.055, -.16), (.045, -.2), (0, -.22)], 0, 0, q, GLOW, 18, glow=7); lamp_at(0, 0, q - .27, k, .07)
def gramophone(horn='#c08a4a', c='#6b3f28'):
    box(.36, .36, .17, 0, 0, .02, c, .012); box(.4, .4, .03, 0, 0, 0, shade(c, .85), .008); box(.38, .38, .02, 0, 0, .185, shade(c, 1.12), .008); disc(.15, .014, 0, -.01, .206, '#3a3330', .003, 36); disc(.05, .003, 0, -.01, .22, '#b8543f', .001, 20); tube([(.12, .17, .2), (.13, .2, .34), (.1, .2, .47), (.04, .14, .55), (.0, .06, .62)], [.014, .016, .02, .028, .04], horn)
    with at(0, .06, .6, 0, 1, 1.0): lathe([(0, 0), (.035, 0), (.05, .08), (.085, .17), (.16, .26), (.27, .31), (.285, .32), (.27, .328), (.15, .28), (.07, .2), (.03, .1), (0, .09)], 0, 0, 0, horn, 28)
    tube([(.19, 0, .1), (.27, 0, .1), (.27, 0, .16)], .007, IRON, n=1)
def stone_lantern(s=1, c='#a59c8b'):
    lathe([(0, 0), (.24, 0), (.24, .08), (.2, .14), (.1, .18), (.085, .6), (.1, .66), (.22, .72), (.23, .8), (0, .8)], 0, 0, 0, c, 8, smooth=False)
    for a in range(4):
        with at(0, 0, 0, a * pi / 2): box(.05, .05, .24, .1, .1, .8, c, .008); box(.16, .01, .2, 0, -.09, .82, '#ffe2a0', .001, glow=1.6)
    lathe([(0, 1.03), (.36, 1.03), (.37, 1.07), (.28, 1.13), (.12, 1.22), (.06, 1.25), (.05, 1.29), (.075, 1.33), (.05, 1.39), (0, 1.43)], 0, 0, 0, shade(c, .9), 8, smooth=False); lamp_at(0, -.2, .92, .25, .05)
def cherry(h=3.6, n=150, size=.62, trunk='#6b4636'):
    """a cherry tree in full flower"""
    tube([(0, 0, 0), (.05, .02, .6), (.12, 0, 1.2), (.05, .05, 1.8)], [.17, .13, .115, .1], trunk, res=10)
    for a, r, z in ((.2, 1.5, 3.1), (1.4, 1.2, 3.5), (2.7, 1.6, 3.0), (3.9, 1.3, 3.4), (5.1, 1.5, 3.05)):
        pts = [(.06, .04, 1.6), (.35 * r * math.cos(a), .35 * r * math.sin(a), 2.15), (.72 * r * math.cos(a + .15), .72 * r * math.sin(a + .15), z * .88), (r * math.cos(a), r * math.sin(a), z)]; tube(pts, [.085, .06, .04, .015], trunk); P = smooth_path(pts, 10)
        for i in range(n // 5): q = P[int(len(P) * rr(.35, .99))]; d = Vector((rr(-1, 1), rr(-1, 1), rr(-.55, .8))); sprig('bloom', q + d * .5 - Vector((0, 0, size * .3)), (d.x * .45, d.y * .45, 1), size * rr(.8, 1.3), rr(.88, 1.04) + d.z * .06)

# ---------- the fronts of the cafés, seen from the street: x to the right, y into the building, the front wall at y = 0 facing -y ----------
LETTERS = []      # sign writing: [points, triangles, colour]; laid on after painting, so that it stays readable
def letters(text, h, c, x=0, z=0, y=-.02, font='georgiab.ttf', gap=1.):
    """raised letters on something upright, centred on x, standing on z"""
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = text; cu.size = h; cu.align_x = 'CENTER'; cu.font = bpy.data.fonts.load('C:/Windows/Fonts/' + font); cu.extrude = .006; cu.space_character = gap; cu.resolution_u = 5
    o = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(o); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.calc_loop_triangles()
    LETTERS.append([[list(S['m'] @ Vector((v.co.x + x, y - v.co.z, v.co.y + z))) for v in me.vertices], [list(t.vertices) for t in me.loop_triangles], c]); bpy.data.meshes.remove(me)
def tile_roof(L, run, rise, c='#5d5f6e', eave='#6a3d26', step=.24, row=.3, left=0, right=0):
    """grey clay tiles. The eave runs along x at y = 0, z = 0; the roof climbs to y = run, z = rise. left/right cut the ends on the slant"""
    a = math.atan2(rise, run); S1 = math.hypot(run, rise); n = round(L / step); m = round(S1 / row); w = L / n
    with at(0, 0, 0, 0, 1, a):
        for j in range(m):      # the flat pans, each row lapping the one below
            box(L - (left + right) * j / m, row * 1.12, .03, (left - right) * j / m / 2, (j + .5) * row, .02 + .012 * (j % 2), vary(shade(c, .86), .05), .006, tilt=-.05)
            for i in range(n):
                x = -L / 2 + (i + .5) * w
                if x < -L / 2 + left * j / m or x > L / 2 - right * j / m: continue
                tube([(x, j * row - .02, .065), (x, (j + 1) * row + .02, .05)], [.068, .054], vary(c, .1), n=1, res=9, wob=.004)
        for i in range(n): x = -L / 2 + (i + .5) * w; tube([(x, -.05, .062), (x, .0, .064)], [.076, .076], vary(shade(c, 1.12), .06), n=1, res=12); five_petals(.036, shade(c, .8), -.053, x, .062) if 0 else None
        box(L, .05, .07, 0, .0, -.05, eave, .008)
        for i in range(round(L / .42)): box(.07, S1 * .92, .09, -L / 2 + (i + .5) * .42, S1 * .46 + .06, -.1, shade(eave, .92), .008)
        box(L, S1, .02, 0, S1 / 2, -.02, shade(eave, 1.15), .001)
def box_lantern(drop=.12, w=.27, h=.46, k=.7, motif=True):
    """a paper lantern in a wooden frame, hung from z = 0"""
    tube([(0, 0, .02), (0, 0, -drop)], .008, IRON, n=1, res=6); q = -drop; lathe([(0, .07), (.03, .07), (.05, .03), (w * .86, -.02), (w * .86, -.045), (0, -.045)], 0, 0, q, WALNUT, 4, smooth=False) if 0 else None
    box(w + .09, w + .09, .03, 0, 0, q - .03, WALNUT, .008); box(w * .6, w * .6, .035, 0, 0, q, WALNUT, .01); box(w + .04, w + .04, .035, 0, 0, q - h - .06, WALNUT, .008); box(w - .012, w - .012, h, 0, 0, q - .03 - h, '#ffdf9e', .004, glow=1.0)
    for a in range(4):
        with at(0, 0, q - .03 - h, a * pi / 2):
            box(.026, .026, h, w / 2 - .006, w / 2 - .006, 0, WALNUT, .004); box(w, .014, .014, 0, -w / 2, h * .22, WALNUT, .002); box(w, .014, .014, 0, -w / 2, h * .8, WALNUT, .002)
            if motif and a in (0, 3, 1): five_petals(.07, '#d4646a', -w / 2 - .004, 0, h * .5)
    lamp_at(0, -w, q - h * .6, k, .1)
def easel(w=.66, h=1.12, c='#8f5735', board='#3a3a42'):
    """a folding board on the pavement, its face to -y"""
    for s in (1, -1):
        with at(0, 0, 0, 0 if s > 0 else pi), at(0, -.27, 0, 0, 1, -.2):
            for u in (-1, 1): box(.055, .035, h, u * (w / 2 - .0275), 0, 0, c, .007)
            box(w, .036, .07, 0, 0, h - .07, c, .007); box(w - .06, .034, .05, 0, 0, .16, c, .006); box(w - .09, .018, h - .26, 0, .002, .2, board, .003)
def outdoor_bench(L=1.7, c='#a8703f'):
    for y in (-.12, .0, .12): box(L, .11, .05, 0, y, .42, vary(c, .06), .01)
    for s in (-1, 1): box(.09, .3, .42, s * (L / 2 - .16), 0, 0, shade(c, .85), .012)
    box(L - .4, .05, .07, 0, 0, .2, shade(c, .85), .008)
def shopfloor(x0, x1, y, z1, wall_='#eeb870', wood='#9a5f38', books=False, depth=1.5, glow=.42, back=True):
    """the warm inside, glimpsed through the glass: a lit back wall, shelves with things on them and a lamp or two"""
    L = x1 - x0; m = (x0 + x1) / 2; Y = y + depth; full = (x0, x1, L); box(L, depth, .03, m, y + depth / 2, 0, '#c08a55', .001, glow=glow * .35); box(L, depth, .03, m, y + depth / 2, z1, '#d9a062', .001, glow=glow * .5)
    if not back: x0, x1 = 0, 0
    if isinstance(back, tuple): x0, x1 = back      # one wall behind a front that turns a corner
    L, m = x1 - x0, (x0 + x1) / 2
    if back:
        box(L, .05, z1, m, Y, 0, wall_, .001, glow=glow)
        if back is True: [box(.05, depth, z1, u, y + depth / 2, 0, shade(wall_, .93), .001, glow=glow * .8) for u in (x0, x1)]
    for z in (.95, 1.35, 1.75, 2.15):
        if z > z1 - .25 or not back: continue
        box(L, .24, .035, m, Y - .13, z, wood, .004)
        u = x0 + .1
        while u < x1 - .45:
            l = rr(.3, .7)
            if books and rnd.random() < .7:
                with at(u, Y - .14, z + .036): book_row(min(l, x1 - u - .1), .27, .17)
            else:
                with at(u, Y, z + .036): crockery(min(l + .1, x1 - u - .05), .24, 'cjvt', ('#f0e3cc', '#b5775a', '#8f9a86', '#d3ad7c'))
            u += l + rr(.06, .3)
    for u in [x0 + (i + .5) * wood_gap for wood_gap in (1.5,) for i in range(int(L / 1.5))]: box(.07, .26, z1, u - .75 + (0 if u > x0 + .8 else .04), Y - .13, 0, wood, .006)
    x0, x1, L = full
    for i in range(max(1, round(L / 1.6))): u = x0 + (i + .5) * L / max(1, round(L / 1.6)); tube([(u, y + .7, z1), (u, y + .7, z1 - .5)], .008, IRON, n=1); lathe([(0, 0), (.09, -.02), (.16, -.12), (.17, -.2), (.1, -.32), (0, -.34)], u, y + .7, z1 - .45, '#ffe9b8', 20, glow=2.2)
def street_lamp(h=3.5, c='#3a3a3c'):
    lathe([(0, 0), (.2, 0), (.2, .1), (.15, .16), (.13, .5), (.15, .55), (.1, .62), (.075, .7), (.06, .95), (.075, 1.0), (.055, 1.06), (.045, h - .75), (.07, h - .7), (.05, h - .66), (.045, h - .55), (.11, h - .5), (0, h - .48)], 0, 0, 0, c, 16)
    box(.6, .035, .035, 0, 0, h - .86, c, .008)
    with at(0, 0, h - .5, pi / 4): lathe([(.1, 0), (.19, .42), (.0, .42)], 0, 0, 0, '#ffd98c', 4, smooth=False, glow=1.9); lathe([(.2, .4), (.26, .42), (.25, .47), (.14, .6), (.05, .64), (.04, .7), (.06, .73), (0, .78)], 0, 0, 0, c, 4, smooth=False); [tube([(.105 * math.cos(a * pi / 2), .105 * math.sin(a * pi / 2), 0), (.2 * math.cos(a * pi / 2), .2 * math.sin(a * pi / 2), .42)], .013, c, n=1) for a in range(4)]
    lamp_at(0, -.3, h - .3, 1.2, .1)
def window_box(L=1.5, c='#3f5b4e', flower='hydrangea', n=26, d=.34, h=.38):
    box(L, d, h, 0, 0, 0, c, .012); box(L + .06, d + .06, .05, 0, 0, h - .02, shade(c, 1.1), .01); box(L - .16, .02, h - .16, 0, -d / 2 - .004, .06, shade(c, 1.12), .008); box(L + .04, d + .04, .05, 0, 0, 0, shade(c, .85), .01)
    for i in range(n): x = rr(-L / 2 + .06, L / 2 - .06); y = rr(-d / 2, d / 2); sprig('leaf' if i % 3 else 'fern', (x, y, h), (x * .25, y * 2, 1), rr(.2, .32), rr(.75, 1.)); 
    for i in range(round(n * .8)): x = rr(-L / 2 + .05, L / 2 - .05); y = rr(-d / 2 - .06, d / 2); sprig(flower, (x, y, h + rr(.02, .12)), (x * .2, y * 2 - .2, 1), rr(.15, .23), rr(.92, 1.06))
def sash(u, z, w=.95, h=1.55, c='#d9cdb8', lit=0):
    """an upstairs window in a stone wall"""
    box(w + .3, .1, .14, u, -.05, z - .12, '#a3968a', .02); box(w + .3, .08, .2, u, -.04, z + h, '#a3968a', .02); box(w, .05, h, u, .02, z, '#8f8f9c' if not lit else '#f2c077', .001, glow=lit)
    for s in (-1, 1): box(.07, .09, h, u + s * (w / 2 - .035), -.01, z, c, .008); box(.14, .07, h, u + s * (w / 2 + .06), -.03, z, '#a99c90', .02)
    for q in (0, .5, 1): box(w, .09, .06, u, -.01, z + (h - .06) * q, c, .008)
    box(.03, .06, h, u, 0, z, c, .004)


# ---------- pieces for Casa del Limone, Thalassa and Hlýja ----------
def flat(polys, c, **k):
    """flat patches of colour, each a list of points"""
    bm = bmesh.new()
    for p in polys: bm.faces.new([bm.verts.new(q) for q in p])
    return emit(bm, c, smooth=False, wob=0, **k)
def gingham(w=.8, d=.8, h=.75, drop=.24, cell=.07, tones=('#f6ecdc', '#e0938a', '#bf4f49')):
    """a checked cloth over a table, its corners hanging in points"""
    a, b = w / 2 + .006, d / 2 + .006; cell = a * 2 / round(a * 2 / cell); drop = cell * round(drop / cell); nx, ny = round((w + 2 * drop) / cell), round((d + 2 * drop) / cell); parts = [[], [], []]
    def at_(s, t):
        ds, dt = max(0, abs(s) - a), max(0, abs(t) - b); q = .16 + .05 * math.sin(9 * t if ds else 9 * s); x = min(abs(s), a) + ds * q + dt * .1 * (ds > 0); y = min(abs(t), b) + dt * q + ds * .1 * (dt > 0); return (math.copysign(x, s), math.copysign(y, t), h - math.hypot(ds, dt) * .97)
    g = lambda i, j: at_(-(a + drop) + i * 2 * (a + drop) / nx, -(b + drop) + j * 2 * (b + drop) / ny)
    for i in range(nx):
        for j in range(ny): parts[i % 2 + j % 2].append([g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)])
    for p, c in zip(parts, tones): flat(p, c)
def cloth_table(w=.8, d=.8, h=.75, foot=IRON, tones=('#f6ecdc', '#e0938a', '#bf4f49')):
    round_table(min(w, d) * .4, h - .01, WALNUT, foot); box(w - .12, d - .12, .03, 0, 0, h - .036, WALNUT, .008); gingham(w, d, h, tones=tones)
def lemon(x=0, y=0, z=0, turn=0, s=1, c='#f0c93a'):
    with at(x, y, z + .032 * s, turn, 1, 0, .3): lathe([(0, -.05 * s), (.01 * s, -.045 * s), (.028 * s, -.025 * s), (.034 * s, 0), (.028 * s, .025 * s), (.01 * s, .045 * s), (0, .052 * s)], 0, 0, 0, vary(c, .05), 14)
def lemon_bowl(c='#e9e2cf', r=.15, n=9):
    lathe([(0, 0), (r * .45, 0), (r * .8, .03), (r, .085), (r * .96, .087), (r * .75, .04), (0, .02)], 0, 0, 0, c, 28)
    for i in range(n): a = i * 2.4; q = r * .62 * ((i % 7) / 7) ** .5; lemon(q * math.cos(a), q * math.sin(a), .035 + .045 * (i >= 6), a)
def woven(z, drop, r=.26, h=.26, c='#c79a5c', k=1):
    """a basketwork shade with the light coming through it"""
    tube([(0, 0, z), (0, 0, z - drop)], .007, IRON, n=1, res=6); disc(.05, .03, 0, 0, z - .03, WALNUT); q = z - drop; prof = lambda t: (r * (.2 + .8 * math.sin(min(1, t * 1.08) * pi / 2) ** .8), -h * t)
    lathe([prof(i / 10) for i in range(11)] + [(prof(1)[0] - .012, -h)] + [(prof(i / 10)[0] - .012, prof(i / 10)[1]) for i in range(9, -1, -1)], 0, 0, q, c, 36, glow=.35)
    for i in range(1, 11): a, b = prof(i / 10); tube([(a * math.cos(j * pi / 10), a * math.sin(j * pi / 10), q + b) for j in range(20)], .0065 if i < 10 else .012, shade(c, .8), closed=True, n=2, res=5)
    for j in range(20): f = j * pi / 10; tube([((prof(t / 5)[0] + .004) * math.cos(f), (prof(t / 5)[0] + .004) * math.sin(f), q + prof(t / 5)[1]) for t in range(6)], .0045, shade(c, .85), n=2, res=5)
    lathe([(0, -.05), (.03, -.08), (.045, -.14), (.03, -.18), (0, -.19)], 0, 0, q, GLOW, 14, glow=7); lamp_at(0, 0, q - h - .06, k, .07)
def amphora(h=.6, c='#c98352'):
    r = h * .27; lathe([(0, 0), (r * .42, 0), (r * .5, h * .04), (r * .95, h * .42), (r, h * .56), (r * .8, h * .72), (r * .36, h * .82), (r * .34, h * .92), (r * .5, h * .97), (r * .5, h), (r * .32, h), (r * .26, h * .85), (0, h * .8)], 0, 0, 0, c, 28)
    for s in (-1, 1): tube([(s * r * .36, 0, h * .93), (s * r * .85, 0, h * .92), (s * r * .95, 0, h * .8), (s * r * .8, 0, h * .7)], h * .022, c)
def shutter(w, h, c, n=None):
    """louvred, flat against a wall: hinge at x = 0"""
    for u in (.03, w - .03): box(.06, .035, h, u, 0, 0, c, .005)
    for z in (0, h / 2 - .03, h - .07): box(w - .1, .033, .07, w / 2, 0, z, c, .005)
    for a, b in ((.07, h / 2 - .03), (h / 2 + .04, h - .07)):
        m = max(2, int((b - a) / .055))
        for i in range(m): box(w - .11, .008, .05, w / 2, 0, a + i * (b - a) / m, c, .002, tilt=.55)
def surround(u0, u1, z0, z1, arch, c, w=.17, y=-.012, row=.26, tone=.08):
    """dressed stones round an opening with a rounded head"""
    zs = z1 - arch; m, r = (u0 + u1) / 2, (u1 - u0) / 2
    for s, u in ((-1, u0), (1, u1)):
        n = max(1, round((zs - z0) / row))
        for i in range(n): q = w * (1.25 if i % 2 else .9); box(q, .06, (zs - z0) / n - .012, u + s * q / 2, y, z0 + i * (zs - z0) / n + .006, vary(c, tone), .012, wob=.005)
    n = max(5, round(pi * (r + arch) / 2 / .2) | 1)
    for i in range(n): a = pi * (i + .5) / n; box(w, .06, pi * (r + w / 2) / n - .012, m + (r + w / 2) * math.cos(a), y, zs + (arch + w / 2) * math.sin(a) - (pi * (r + w / 2) / n - .012) / 2, vary(c, tone), .012, roll=-a, wob=.004)
def patches(u0, u1, z0, z1, c, n, holes=(), y=-.004, tight=False):
    """old stones showing here and there through the plaster"""
    k = 0
    for _ in range(n * 6):
        w, h = rr(.18, .4), rr(.12, .2); u, z = rr(u0 + w / 2, u1 - w / 2), rr(z0, z1 - h)
        if any(a - .28 < u < b + .28 and e - .25 < z < f + .2 for a, b, e, f in holes): continue
        for j in range(rnd.randint(1, 2)):
            if tight and j and any(a - .05 < u + w * 1.4 and u + w * .4 < b + .05 and e < z + h * 2 and z < f for a, b, e, f in holes): continue     # the second stone must not hang into a window
            box(w, .02, h, u + j * (w * .9), y, z + j * rr(-.05, h * .6), vary(c, .1), .02, wob=.012)
        k += 1
        if k >= n: break
def reeds(w, d, c='#b99157', step=.035):
    """a mat of canes: w along x, d along y"""
    n = int(w / step)
    for i in range(n): x = -w / 2 + (i + .5) * w / n; tube([(x + rr(-.01, .01), -d / 2 - rr(0, .08), rr(0, .012)), (x + rr(-.01, .01), d / 2 + rr(0, .08), rr(0, .012))], step * .46, vary(c, .13), n=1, res=5)
def log(a, b, r=.06, c='#8a6a48'): a, b = Vector(a), Vector(b); tube([a, a.lerp(b, .3) + Vector((0, 0, rr(-.01, .01))), a.lerp(b, .7) + Vector((0, 0, rr(-.01, .01))), b], [r * 1.05, r, r * .97, r * .92], c, res=12, wob=.006)
def candle(h=.1, r=.03, dish=True):
    if dish: lathe([(0, 0), (r * 1.9, 0), (r * 2.1, .012), (0, .008)], 0, 0, 0, BRASS, 20)
    lathe([(0, .008), (r, .008), (r * .97, h), (r * .8, h - .004), (0, h - .008)], 0, 0, 0, '#f3e7cf', 18); lathe([(0, h), (.006, h + .012), (.0045, h + .026), (0, h + .042)], 0, 0, 0, '#ffd27a', 8, glow=6); lamp_at(0, 0, h + .06, .12, .02, '#ffc878')
def storm_lantern(h=.32, c=IRON):
    """a lantern that stands on the ground, a candle inside"""
    s = h * .28; box(s * 2.3, s * 2.3, .02, 0, 0, 0, c, .004); box(s * 2.3, s * 2.3, .02, 0, 0, h * .66, c, .004); lathe([(s * 1.5, h * .68), (s * .5, h * .86), (0, h * .88)], 0, 0, 0, c, 4, smooth=False); tube([(-s * .5, 0, h * .84), (0, 0, h * 1.05), (s * .5, 0, h * .84)], .005, c)
    for a in (-1, 1):
        for b in (-1, 1): box(.012, .012, h * .66, a * s, b * s, .01, c, .002)
    with at(0, 0, .02): candle(h * .35, s * .45, False)
def stove(pipe=2.9, c='#4a4746'):
    """a cast iron stove with its door to -y and the pipe going up"""
    for a in (-1, 1):
        for b in (-1, 1): lathe([(.03, 0), (.02, .04), (.032, .14), (0, .14)], a * .24, b * .17, 0, c, 12)
    box(.66, .5, .05, 0, 0, .13, c, .012); box(.6, .44, .62, 0, 0, .18, c, .03); box(.7, .54, .05, 0, 0, .8, shade(c, 1.12), .015); box(.5, .03, .44, 0, -.225, .27, shade(c, .85), .012)
    box(.38, .02, .3, 0, -.236, .34, '#ff9a3c', .004, glow=2.4)
    for u, w, z, h in ((-.215, .05, .3, .38), (.215, .05, .3, .38)): box(w, .04, h, u, -.25, z, shade(c, 1.15), .008)
    for z in (.3, .64): box(.48, .04, .045, 0, -.25, z, shade(c, 1.15), .008)
    tube([(.24, -.29, .46), (.24, -.29, .56)], .012, BRASS, n=1); box(.5, .2, .02, 0, -.32, .17, c, .006)
    lathe([(.11, .84), (.11, .88), (.085, .9), (.085, pipe), (0, pipe)], 0, .05, 0, c, 24); [lathe([(.086, z), (.1, z + .01), (.1, z + .04), (.086, z + .05)], 0, .05, 0, shade(c, 1.2), 24) for z in (1.35, 2.1)]
    lamp_at(0, -.42, .5, 1.6, .1, '#ff9d55')
def firewood(n=5, r=.05, L=.36):
    for i in range(n):
        for j in range(n - i): tube([(-(n - i - 1) * r + j * 2 * r, -L / 2, r + i * r * 1.72), (-(n - i - 1) * r + j * 2 * r, L / 2, r + i * r * 1.72)], r * rr(.88, 1), vary('#a9794f', .12), n=1, res=9, wob=.004)
def fleece(w=.62, d=.95, c='#e6d8c0', drop=0, x=0, y=0, z=0, turn=0):
    """a sheepskin: lies on a seat (d along y); past the front edge it hangs down by drop"""
    def f(u, v):
        a = v * 2 * pi; r = u * (1 + .09 * math.sin(3 * a) + .07 * math.sin(7 * a + 1)); X = r * w / 2 * math.cos(a); Y = r * d / 2 * math.sin(a); Z = .045 * (1 - u ** 6) + .014 * noise.noise(Vector((X * 18, Y * 18, 3))) - .03 * u ** 8
        if drop and Y < -d / 2 + drop: Z -= (-d / 2 + drop - Y) * .95; Y = -d / 2 + drop - (-d / 2 + drop - Y) * .2
        return Vector((X, Y, Z))
    with at(x, y, z, turn), put(dens=.99): sheet(f, 12, 48, c, both=False)     # .99: make.py keeps all of it
def throw(w, L, c, stripe=None, x=0, y=0, z=0, turn=0, top=.0, back=.3):
    """a blanket over the back of a chair: it hangs down both sides of a ridge at height z"""
    def f(a, b, u0=0, u1=1): s = (b - .4) * L; X = (u0 + (u1 - u0) * a - .5) * w; return Vector((X + .02 * math.sin(b * 5), (.085 if s > 0 else -.085) * min(1, abs(s) / .07) + .012 * math.sin(X * 26) * min(1, abs(s) * 4), -max(0, abs(s) - .06) + .02 * (1 - min(1, abs(s) / .07))))
    with at(x, y, z, turn):
        if not stripe: sheet(f, 12, 18, c, thick=.012); return
        n = 9
        for i in range(n): sheet(lambda a, b, i=i: (lambda q: q)(f(a, i / n + b / n)), 12, 3, stripe if i in (1, 3, 5, 7) else c, thick=.012)
def corrugated(L, h, c, step=.076, y=0):
    """painted iron sheets, facing -y"""
    n = round(L / step) * 4; sheet(lambda a, b: Vector((-L / 2 + a * L, y - .012 - .012 * math.cos(a * n / 4 * 2 * pi), b * h)), n, 1, c, both=False)
def snow(f, x0, x1, y0, y1, n=26, c='#e3e9f4'):
    """lying snow: f(x, y) is its height"""
    sheet(lambda a, b: Vector((x0 + (x1 - x0) * a, y0 + (y1 - y0) * b, f(x0 + (x1 - x0) * a, y0 + (y1 - y0) * b))), n, n, c, both=False)
def snowcap(w, d, h=.07, x=0, y=0, z=0, c='#e9eef8', turn=0): soft(w, d, h * 2, x, y, z - h, c, e=5, puff=.25, turn=turn)
def fir_tree(h=2.4, r=.75, n=130):
    tube([(0, 0, 0), (.01, 0, h * .9)], [.07, .02], '#6b4a36'); 
    for i in range(n): t = (i + .5) / n; a = i * 2.39996; q = r * (1 - t) ** .85 * rr(.75, 1.05); sprig('fir', (q * .55 * math.cos(a), q * .55 * math.sin(a), .25 + t * (h - .35)), (math.cos(a), math.sin(a), .1 + t * .9), .3 * (1.25 - t * .55), rr(.8, 1.05), .3)
def lemon_tree(h=1.9, r=.55, n=80, tub=True):
    if tub: pot(.25, .42, '#c67a4e'); z = .4
    else: z = 0
    tube([(0, 0, z), (.04, .02, z + h * .25), (-.02, 0, z + h * .45), (.02, 0, z + h * .6)], [.04, .032, .028, .02], '#7a5a40')
    for a in (.5, 2.4, 4.4): tube([(0, 0, z + h * .36), (.18 * math.cos(a), .18 * math.sin(a), z + h * .55), (.3 * math.cos(a), .3 * math.sin(a), z + h * .72)], [.022, .015, .008], '#7a5a40')
    for i in range(n): a = i * 2.39996; e = pi * (i + .5) / n; d = Vector((math.sin(e) * math.cos(a), math.sin(e) * math.sin(a), math.cos(e))); sprig('lemon' if i % 3 == 0 else 'citrus', (d.x * r * .72, d.y * r * .72, z + h * .66 + d.z * r * .8), (d.x, d.y, d.z + .35), rr(.26, .36), rr(.85, 1.05), .5)
def planter(L, d=.3, h=.32, c='#b5714a'): box(L, d, h, 0, 0, 0, c, .015); box(L + .04, d + .04, .05, 0, 0, h - .04, shade(c, 1.08), .012); box(L - .05, d - .05, .01, 0, 0, h - .005, '#5a4030', .002)
def chalkboard(w=1.0, h=1.3, c=WALNUT, board='#3c4442'):
    """blank slate in a frame; two or three soft chalk strokes, no words"""
    frame(w, h, c, board)
    for i in range(6): L = rr(.3, .6) * w; box(L, .004, .012, -w / 2 + .12 + L / 2, -.017, h * (.76 - i * .11), '#cfd3c8', .001); box(.07, .004, .012, w / 2 - .16, -.017, h * (.76 - i * .11), '#cfd3c8', .001) if i % 3 else None
def wreath(r=.24, y=-.05):
    tube([(r * math.cos(a), y, r * math.sin(a)) for a in [i * pi / 8 for i in range(16)]], .03, '#5b5a3c', closed=True, n=2)
    for i in range(44): a = i * 2 * pi / 44; sprig('berry' if i % 5 == 0 else 'fir', ((r + rr(-.03, .03)) * math.cos(a), y - rr(.01, .05), (r + rr(-.03, .03)) * math.sin(a)), (math.cos(a) * .8 - math.sin(a), -.35, math.sin(a) * .8 + math.cos(a)), rr(.13, .18), rr(.85, 1.05), .1)
def iced(c='#b5573a'):
    lathe([(0, 0), (.026, 0), (.034, .12), (.031, .12), (.024, .012), (0, .012)], 0, 0, 0, '#dfe7e6', 20); lathe([(0, .1), (.0315, .1), (.0245, .014), (0, .013)][::-1], 0, 0, 0, c, 20); tube([(.01, 0, .02), (-.02, 0, .17)], .003, '#c9564f', n=1, res=6)
def skirting(W, D, c, gaps=(), h=.09):
    """a low board round the room, open at doorways: gaps [(side, u0, u1)]; it also keeps daylight from under the walls"""
    for side, L in (('n', W), ('e', D), ('s', W), ('w', D)):
        u = 0
        for a, b in sorted((a, b) for q, a, b in gaps if q == side) + [(L, L)]:
            with wall(side, W, D):
                if a - u > .02: box(a - u, .1, h + .08, (u + a) / 2, .035, -.08, c, .006)
            u = b


# ---------- pieces for Mưa Nhỏ, Gulab and Hoshino ----------
def cusped(u0, u1, z0, z1, rise, lobes=7, n=5):
    """an opening with a scalloped head, for slab(); the middle scallop comes to a point"""
    m, w = (u0 + u1) / 2, (u1 - u0) / 2; zs = z1 - rise; P = [(u0, z0), (u1, z0), (u1, zs - .02)]
    for i in range(lobes):
        for j in range(n + 1):
            t = j / n; a = pi * (i + t) / lobes; k = .87 + .13 * math.sin(pi * t); tip = .08 * rise * max(0, 1 - abs(t - .5) * 3) if i == lobes // 2 else 0
            P.append((m + w * k * math.cos(a), zs + (rise * .94) * k * math.sin(a) ** .92 + tip))
    P.append((u0, zs - .02)); return P
def cusp_trim(u0, u1, z0, z1, rise, c, lobes=7, box_=None, y=-.012, r=.024):
    """a moulding that follows the scallops, and the flat square frame round it"""
    P = cusped(u0, u1, z0, z1, rise, lobes)[1:]; tube([(u, y, z) for u, z in P + [(u0, z0)]], r, c, n=1, res=8)
    if box_:
        g, t = box_
        for s, u in ((-1, u0 - g), (1, u1 + g)): box(t, .03, z1 + g - z0, u, y, z0, c, .008)
        box(u1 - u0 + 2 * g + t, .03, t, (u0 + u1) / 2, y, z1 + g - t / 2, c, .008)
        for s, u in ((-1, u0 + .02), (1, u1 - .02)): five_petals(.075, shade(c, 1.12), y - .008, u + s * g * .1, z1 - .04)
def jali(u0, u1, z0, z1, c, step=.12, y=0, top=None, r=.011):
    """a carved screen: thin bars crossing on the slant, cut off at top(u) if the head is round"""
    top = top or (lambda u: z1); w = u1 - u0; h = z1 - z0
    for s in (1, -1):
        k = -h
        while k < w:
            pts = [(u0 + (k + q if s > 0 else w - k - q), z0 + q) for q in [h * i / 40 for i in range(41)]]; pts = [(u, z) for u, z in pts if u0 <= u <= u1 and z <= top(u)]
            if len(pts) > 2: tube([(pts[0][0], y + s * .004, pts[0][1]), (pts[-1][0], y + s * .004, pts[-1][1])], r, c, n=1, res=5)
            k += step * 1.41
def brass_lantern(z, drop, s=1, k=1, c='#b98d45'):
    """eight panes of warm glass in pierced brass"""
    tube([(0, 0, z), (0, 0, z - drop + .1 * s)], .006, IRON, n=1, res=6); disc(.05, .03, 0, 0, z - .03, c); q = z - drop
    lathe([(0, .16 * s), (.018 * s, .15 * s), (.012 * s, .12 * s), (.04 * s, .1 * s), (.1 * s, .05 * s), (.13 * s, 0), (.135 * s, -.02 * s), (0, -.02 * s)], 0, 0, q, c, 8, smooth=False)
    lathe([(0, -.02 * s), (.118 * s, -.02 * s), (.135 * s, -.12 * s), (.105 * s, -.27 * s), (0, -.27 * s)], 0, 0, q, '#ffd488', 8, smooth=False, glow=1.15)
    for i in range(8): a = i * pi / 4; f = lambda r, h: (r * s * math.cos(a), r * s * math.sin(a), q + h * s); tube([f(.12, -.02), f(.137, -.12), f(.107, -.27)], .0075 * s, c, n=1, res=5)
    for r, h in ((.137, -.12), (.124, -.19), (.128, -.065)): tube([(r * s * math.cos(i * pi / 4), r * s * math.sin(i * pi / 4), q + h * s) for i in range(8)], .006 * s, c, closed=True, n=1, res=5)
    lathe([(0, -.27 * s), (.112 * s, -.27 * s), (.1 * s, -.3 * s), (.05 * s, -.34 * s), (.018 * s, -.36 * s), (.024 * s, -.385 * s), (0, -.41 * s)], 0, 0, q, c, 8, smooth=False); lamp_at(0, 0, q - .5 * s, k, .08)
def silk_lantern(z, drop, r=.16, c='#c8463c', k=.6, squash=.95):
    """a Vietnamese silk lantern: upright ribs, a gold collar and a tassel"""
    tube([(0, 0, z), (0, 0, z - drop)], .005, IRON, n=1, res=6); q = z - drop; prof = lambda t: (r * (.28 + .72 * math.sin(pi * t) ** .8), -2 * r * squash * t)
    lathe([prof(i / 14) for i in range(15)], 0, 0, q, c, 32, glow=.55)
    for j in range(16): f = j * pi / 8; tube([((prof(i / 8)[0] + .002) * math.cos(f), (prof(i / 8)[0] + .002) * math.sin(f), q + prof(i / 8)[1]) for i in range(9)], .0032, shade(c, .72), n=1, res=4)
    for h in (0, -2 * r * squash): lathe([(0, .018), (r * .3, .018), (r * .32, 0), (r * .3, -.018), (0, -.018)], 0, 0, q + h, '#c89a4a', 20)
    lathe([(0, 0), (.012, -.01), (.018, -.03), (.01, -.05), (.024, -.17), (0, -.17)], 0, 0, q - 2 * r * squash - .015, '#d8a648', 10); lamp_at(0, 0, q - 2 * r * squash - .12, k, .08)
def square_stool(h=.44, s=.3, c='#8a4f30'):
    """the low wooden stool of a Hanoi pavement"""
    box(s, s, .035, 0, 0, h - .035, c, .01)
    for a in (-1, 1):
        for b in (-1, 1): tube([(a * s * .36, b * s * .36, h - .03), (a * s * .47, b * s * .47, 0)], .018, shade(c, .9), n=1, res=6)
    for a in (-1, 1): box(s * .82, .018, .035, 0, a * s * .41, h * .42, shade(c, .92), .004); box(.018, s * .82, .035, a * s * .41, 0, h * .32, shade(c, .92), .004)
def phin(s=1, glass=True):
    """a little tin filter dripping into a glass of coffee"""
    z = 0
    if glass: lathe([(0, 0), (.03 * s, 0), (.036 * s, .075 * s), (.033 * s, .075 * s), (.027 * s, .01), (0, .01)], 0, 0, 0, '#e4ebe8', 20); lathe([(0, .05 * s), (.033 * s, .05 * s), (.028 * s, .012), (0, .011)][::-1], 0, 0, 0, '#5a3422', 20); z = .077 * s
    lathe([(0, 0), (.055 * s, 0), (.056 * s, .005 * s), (.031 * s, .008 * s), (.033 * s, .058 * s), (.036 * s, .06 * s), (.036 * s, .066 * s), (.01 * s, .072 * s), (.009 * s, .085 * s), (0, .086 * s)], 0, 0, z, '#b9bdb8', 24)
def garland(pts, size=.1, step=.075, kind='marigold'):
    """marigolds on a string"""
    trail(pts, kind, step, size, .012); tube(pts, .004, '#8a6a30', res=4)
def sitting_cat(c='#d5873f', w='#f7ecd9'):
    """waiting, its front to -y"""
    soft(.19, .23, .27, 0, .035, 0, c, e=2.2, tilt=.22); soft(.125, .1, .2, 0, -.05, .05, w, e=2.2, tilt=.12); soft(.15, .13, .125, 0, -.055, .245, c, e=2.2); soft(.075, .04, .05, 0, -.118, .255, w, e=2.1); soft(.018, .01, .012, 0, -.139, .287, '#b0605a', e=2)
    for s in (-1, 1):
        lathe([(0, 0), (.026, 0), (.004, .052), (0, .053)], s * .045, -.045, .35, c, 8); soft(.022, .012, .026, s * .035, -.119, .3, '#3a3024', e=2); tube([(s * .04, -.07, .16), (s * .043, -.1, .05), (s * .043, -.13, .018)], [.026, .021, .024], w, res=10); soft(.09, .15, .1, s * .085, .05, 0, c, e=2.2)
    tube([(.05, .15, .04), (.13, .1, .03), (.15, -.0, .025), (.12, -.08, .025)], [.03, .028, .026, .02], c, res=10)
def dripper(n=3, c='#7a4f33'):
    """coffee cones on a wooden stand, a glass jug under each"""
    L = .2 * n; box(L, .16, .02, 0, 0, 0, c, .004); box(L, .1, .018, 0, .02, .26, c, .004)
    for s in (-1, 1): box(.018, .1, .26, s * (L / 2 - .009), .02, .01, c, .003)
    for i in range(n):
        u = (i + .5) * .2 - L / 2; lathe([(.008, .0), (.02, .012), (.062, .085), (.058, .085), (.0, .02)], u, .01, .265, '#efe6d6', 24); lathe([(0, 0), (.052, 0), (.06, .02), (.055, .06), (.03, .1), (.036, .125), (.032, .125), (.0, .09)], u, .01, .02, '#c9b8a0', 22); lathe([(0, .012), (.054, .012), (.056, .05), (0, .05)], u, .01, .02, '#5a3422', 20)
def glazed(u0, u1, z0, z1, c, size=.16, holes=(), y=-.008, tone=.16):
    """hand-glazed square tiles on a wall"""
    nx, nz = round((u1 - u0) / size), round((z1 - z0) / size); a, b = (u1 - u0) / nx, (z1 - z0) / nz
    for i in range(nx):
        for j in range(nz):
            m, q = u0 + (i + .5) * a, z0 + (j + .5) * b
            if any(e - .01 < m < f + .01 and g - .01 < q < h + .01 for e, f, g, h in holes): continue
            box(a - .007, .016, b - .007, m, y, z0 + j * b + .003, vary(c, tone), .003, seg=1, wob=.001)
def bicycle(c='#4a4844', basket=True):
    """leaning quietly, wheels along x"""
    for x in (-.52, .52):
        tube([(x + .33 * math.cos(a), 0, .34 + .33 * math.sin(a)) for a in [i * pi / 10 for i in range(20)]], .016, c, closed=True, n=1, res=7); lathe([(0, 0), (.02, 0), (.02, .06), (0, .06)], x, 0, .31, c, 8)
        for i in range(8): a = i * pi / 8; tube([(x - .32 * math.cos(a), 0, .34 - .32 * math.sin(a)), (x + .32 * math.cos(a), 0, .34 + .32 * math.sin(a))], .0025, '#a8a49a', n=1, res=4)
    for a, b in (((-.52, .34), (-.05, .32)), ((-.05, .32), (-.2, .82)), ((-.05, .32), (.38, .78)), ((-.17, .76), (.36, .84)), ((.36, .9), (.52, .34)), ((-.52, .34), (-.18, .72))): tube([(a[0], 0, a[1]), (b[0], 0, b[1])], .014, c, n=1, res=7)
    tube([(.35, 0, .88), (.33, 0, 1.0), (.3, -.12, 1.02), (.18, -.24, .98)], .011, c, n=3); tube([(.33, 0, 1.0), (.3, .12, 1.02), (.18, .24, .98)], .011, c, n=3); soft(.26, .17, .07, -.21, 0, .83, '#5a3a28', e=2.4); tube([(-.05, -.06, .32), (.08, -.06, .24)], .01, c, n=1); disc(.09, .01, 0, 0, 0, c) if 0 else None
    if basket: box(.28, .34, .22, .56, 0, .74, '#b98a52', .02, taper=.8)
def striped_awning(u0, u1, z, run, drop, tones, n=None, y=0, lip=.16):
    """a canvas blind over a window, seen from inside its wall: it slopes down and outward"""
    L = u1 - u0; n = n or round(L / .2); w = L / n; a, b = (y, z), (y + run, z - drop)
    for i in range(n):
        c = tones[i % len(tones)]; p, q = u0 + i * w, u0 + (i + 1) * w; sheet(lambda s, t, p=p: Vector((p + s * w, a[0] + run * t, a[1] - drop * t - .03 * math.sin(pi * t))), 1, 5, c, thick=.012, wob=.001); m = (p + q) / 2
        flat([[(p, b[0], b[1]), (q, b[0], b[1]), (q, b[0] + .01, b[1] - lip * .7), (m + w * .3, b[0] + .01, b[1] - lip * .95), (m, b[0] + .01, b[1] - lip), (m - w * .3, b[0] + .01, b[1] - lip * .95), (p, b[0] + .01, b[1] - lip * .7)]], c)
    for u in (u0 + .06, u1 - .06): tube([(u, y, z - drop - .5), (u, y + run, z - drop - .02)], .014, IRON, n=1)
def motif_tiles(W, D, size, base, tones, z=0):
    """printed cement tiles: a star on one, a diamond on the next"""
    tiles(W, D, base, size, .004, z, tone=.05); nx, ny = round(W / size), round(D / size); a, b = W / nx, D / ny; star, dia, eye = [], [], []
    for i in range(nx):
        for j in range(ny):
            x, y = (i + .5) * a, (j + .5) * b; r = min(a, b) / 2; h = z + .0025
            if (i + j) % 2: star.append([(x + r * (.88 if k % 2 == 0 else .3) * math.cos(k * pi / 4), y + r * (.88 if k % 2 == 0 else .3) * math.sin(k * pi / 4), h) for k in range(8)])
            else: dia.append([(x + r * .74 * math.cos(k * pi / 2 + pi / 4), y + r * .74 * math.sin(k * pi / 2 + pi / 4), h) for k in range(4)]); eye.append([(x + r * .3 * math.cos(k * pi / 2), y + r * .3 * math.sin(k * pi / 2), h + .001) for k in range(4)])
    for p, c in zip((star, dia, eye), tones): flat(p, c)
def frieze(L, z, c, y=0, step=.17):
    """a carved edge hanging under a counter top"""
    n = round(L / step); w = L / n
    for i in range(n):
        u = -L / 2 + (i + .5) * w; tube([(u - w * .48, y, z), (u - w * .3, y - .012, z - .075), (u - w * .1, y - .006, z - .05), (u, y - .012, z - .11), (u + w * .1, y - .006, z - .05), (u + w * .3, y - .012, z - .075), (u + w * .48, y, z)], .014, c, res=6, n=3); lathe([(0, 0), (.02, .004), (0, .012)], u, y - .004, z - .035, c, 8)
def chochin(z, drop, r=.13, h=.34, c='#c8493c', k=.6):
    """a tall paper lantern with a black rim, as hangs outside a small Tokyo bar"""
    tube([(0, 0, z), (0, 0, z - drop)], .005, IRON, n=1, res=6); q = z - drop; n = 22
    lathe([(r * (.62 + .38 * math.sin(pi * i / n) ** .6) + (.0035 if i % 2 else 0), -h * i / n) for i in range(n + 1)], 0, 0, q, c, 36, glow=.6)
    for v in (.012, -h - .012): lathe([(0, .014), (r * .66, .014), (r * .68, 0), (r * .66, -.014), (0, -.014)], 0, 0, q + v, '#3a2c28', 24)
    lamp_at(0, 0, q - h - .1, k, .08)

# ---------- El Último Tango, La Jacaranda and Riad Nour ----------
def chandelier(z, drop, r=.42, n=6, k=2.0, c=BRASS):
    """curved brass arms, each with a small glowing glass bell"""
    q = z - drop; tube([(0, 0, z), (0, 0, q + .3)], .008, c, n=1, res=6); lathe([(0, .0), (.07, -.01), (.085, -.035), (.02, -.06), (0, -.06)], 0, 0, z, c, 20)
    lathe([(0, .34), (.02, .33), (.035, .28), (.018, .24), (.03, .2), (.062, .12), (.05, .05), (.022, .02), (.045, -.03), (.055, -.07), (.03, -.11), (.012, -.13), (.02, -.155), (0, -.18)], 0, 0, q, c, 20)
    for i in range(n):
        a = i * 2 * pi / n + .3; f = lambda d, h: (d * math.cos(a), d * math.sin(a), q + h)
        tube([f(.03, .02), f(r * .35, -.09), f(r * .75, -.08), f(r, .02), f(r, .07)], .0095, c, res=8); tube([f(.03, .2), f(r * .2, .24), f(r * .42, .14), f(r * .3, .04)], .006, c, res=6)
        with at(r * math.cos(a), r * math.sin(a), q + .07): lathe([(0, 0), (.04, .004), (.045, .014), (.018, .02), (0, .02)], 0, 0, 0, c, 14); lathe([(.02, .02), (.045, .045), (.055, .09), (.052, .125), (.066, .15), (.06, .15), (.046, .12), (.04, .05), (0, .025)], 0, 0, 0, '#fff0cf', 18, glow=1.25)
    lamp_at(0, 0, q - .3, k, .14)
def bandoneon(c='#4a241c', bellows='#8f3040'):
    """a little squeezebox, resting"""
    for s in (-1, 1): box(.09, .22, .22, s * .19, 0, 0, c, .01); [lathe([(0, 0), (.009, .001), (.008, .008), (0, .01)], s * .19 + (i % 3 - 1) * .024, -.06 + (i // 3) * .04, .22, CREAM, 8) for i in range(12)]; box(.02, .15, .15, s * .236, 0, .035, BRASS, .004)
    for i in range(9): box(.017, .2 if i % 2 else .172, .2 if i % 2 else .172, -.128 + i * .032, 0, .01 if i % 2 else .024, bellows if i % 2 else shade(bellows, .7), .003)
def harlequin(W, D, size, pale, darks, z=0, th=.03):
    """marble squares: a pale one, then one of the darker colours"""
    nx, ny = round(W / size), round(D / size); a, b = W / nx, D / ny; box(W, D, .02, W / 2, D / 2, z - .026, '#a89880', 0); pick = random.Random(4)
    for i in range(nx):
        for j in range(ny): box(a - .005, b - .005, th, (i + .5) * a, (j + .5) * b, z - th, vary(pale if (i + j) % 2 else pick.choice(darks), .05), b=.003, seg=1, wob=.001)
def leaded(u0, u1, z0, z1, c, y=0, step=.16):
    """diamond panes in a door"""
    jali(u0, u1, z0, z1, c, step, y, r=.005)
def leaf_door(w, h, c, dark, glass_from=.95, lead=None, handle=BRASS):
    """half of a double door, hinge at x = 0: panels below, glass above"""
    for u in (.045, w - .045): box(.09, .055, h, u, 0, 0, c, .006)
    for z, t in ((0, .15), (glass_from - .12, .12), (h - .11, .11)): box(w - .16, .052, t, w / 2, 0, z, c, .006)
    box(w - .18, .02, glass_from - .25, w / 2, 0, .14, dark, .004); box(w - .3, .04, glass_from - .45, w / 2, 0, .24, c, .014)
    if lead: leaded(.09, w - .09, glass_from, h - .11, lead)
    else: box(.02, .03, h - glass_from - .1, w / 2, 0, glass_from, c, .003)
    lathe([(0, 0), (.024, .004), (.024, .03), (0, .05)], w - .045, -.08, 1.06, handle, 14); tube([(w - .045, -.06, .9), (w - .045, -.085, 1.0), (w - .045, -.06, 1.1)], .012, handle, n=2); box(.05, .02, h, w, .035, 0, c, .002)
def talavera(u0, u1, z0, z1, size=.3, holes=(), y=-.012, border=None):
    """hand-painted Mexican tiles: a blue flower with a yellow heart, then an orange star with green corners"""
    nx, nz = max(1, round((u1 - u0) / size)), max(1, round((z1 - z0) / size)); a, b = (u1 - u0) / nx, (z1 - z0) / nz; P = {}
    f = lambda c, pts, k=1: P.setdefault((c, k), []).append([(p, y - .0102 - .0012 * k, q) for p, q in pts])
    for i in range(nx):
        for j in range(nz):
            m, q = u0 + (i + .5) * a, z0 + (j + .5) * b
            if any(e - .02 < m < g + .02 and h - .02 < q < k + .02 for e, g, h, k in holes): continue
            box(a - .005, .02, b - .005, m, y, q - b / 2 + .0025, vary('#f3ead2', .03), .003, seg=1, wob=.001); r = min(a, b) / 2
            if (i + j) % 2:
                for t in range(4): w = t * pi / 2 + pi / 4; f('#2f55a4', [(m + r * (.52 * math.cos(w) + .36 * math.cos(s) * math.cos(w) - .17 * math.sin(s) * math.sin(w)), q + r * (.52 * math.sin(w) + .36 * math.cos(s) * math.sin(w) + .17 * math.sin(s) * math.cos(w))) for s in [i_ * pi / 5 for i_ in range(10)]])
                f('#e3a93c', [(m + r * .2 * math.cos(s * pi / 4), q + r * .2 * math.sin(s * pi / 4)) for s in range(8)], 2)
            else:
                f('#d9772f', [(m + r * (.62 if s % 2 == 0 else .24) * math.cos(s * pi / 8), q + r * (.62 if s % 2 == 0 else .24) * math.sin(s * pi / 8)) for s in range(16)]); f('#2f55a4', [(m + r * .19 * math.cos(s * pi / 4), q + r * .19 * math.sin(s * pi / 4)) for s in range(8)], 2)
            for sx in (-1, 1):
                for sz in (-1, 1): f('#4f8a5c' if (i + j) % 2 == 0 else '#e3a93c', [(m + sx * r * .93, q + sz * r * .93), (m + sx * r * .55, q + sz * r * .93), (m + sx * r * .7, q + sz * r * .7), (m + sx * r * .93, q + sz * r * .55)])
    for (c, k), ps in P.items(): flat(ps, c)
    if border: box(u1 - u0, .035, .06, (u0 + u1) / 2, y - .006, z1, border, .01)
def grille(u0, u1, z0, z1, c='#e9e4d8', y=.3, bulge=.0):
    """a wrought iron window guard with scrolls at the top and the foot"""
    n = max(3, round((u1 - u0) / .17)); w = u1 - u0
    for z in (z0 + .06, z0 + .34, z1 - .34, z1 - .08): tube([(u0, y, z), (u1, y, z)], .009, c, n=1, res=6)
    for i in range(n + 1): u = u0 + w * i / n; tube([(u, y, z0), (u, y, z1)], .009, c, n=1, res=6)
    for i in range(n):
        u = u0 + w * (i + .5) / n
        for z in (z0 + .2, z1 - .21): tube([(u + w / n * .36 * math.cos(a), y, z + .1 * math.sin(a)) for a in [k * pi / 5 for k in range(10)]], .007, c, closed=True, n=1, res=5)
def picado(p0, p1, n, tones=('#f6efe4', '#e7a9c4'), s=.27, sag=.16):
    """a string of cut-paper flags"""
    p0, p1 = Vector(p0), Vector(p1); f = lambda t: p0.lerp(p1, t) - Vector((0, 0, sag * 4 * t * (1 - t))); tube([f(i / 14) for i in range(15)], .003, '#6b5a50', n=1, res=5); turn = math.atan2(p1.y - p0.y, p1.x - p0.x)
    for i in range(n):
        q = f((i + .5) / n); w = s; h = s * .82; hole = lambda x, z, r, k=4: [(x + r * math.cos(a * 2 * pi / k + pi / 4 * (k == 4) + pi / 4), z + r * math.sin(a * 2 * pi / k + pi / 4 * (k == 4) + pi / 4)) for a in range(k)]
        with at(q.x, q.y, q.z, turn, 1, rr(-.12, .12)): slab([(-w / 2, 0), (-w / 2, -h)] + [(-w / 2 + w * (j + .5) / 5, -h - (.03 if j % 2 == 0 else 0)) for j in range(5)] + [(w / 2, -h), (w / 2, 0)], [hole(0, -h * .5, w * .13, 6)] + [hole(sx * w * .3, -h * .5 + sz * h * .27, w * .065) for sx in (-1, 1) for sz in (-1, 1)] + [hole(0, -h * .5 + sz * h * .32, w * .055) for sz in (-1, 1)] + [hole(sx * w * .33, -h * .5, w * .05) for sx in (-1, 1)], .003, tones[i % len(tones)], up=0)
def star_lantern(z, drop, r=.2, k=.7, c='#e8b84a'):
    """a pierced tin star, lit from inside"""
    tube([(0, 0, z), (0, 0, z - drop + r * .9)], .005, IRON, n=1, res=6); q = z - drop; g = (1 + 5 ** .5) / 2; D = [Vector(v).normalized() for v in [(0, a, b * g) for a in (-1, 1) for b in (-1, 1)] + [(a, b * g, 0) for a in (-1, 1) for b in (-1, 1)] + [(b * g, 0, a) for a in (-1, 1) for b in (-1, 1)]]
    lathe([(0, -.42 * r)] + [(.42 * r * math.cos(a), .42 * r * math.sin(a)) for a in [-pi / 2 + i * pi / 8 for i in range(1, 8)]] + [(0, .42 * r)], 0, 0, q, '#ffdf96', 14, glow=1.0)
    for d in D: d = d * r; tube([(d.x * .3, d.y * .3, q + d.z * .3), (d.x, d.y, q + d.z)], [r * .25, .002], c, n=1, res=5, glow=.45)
    lamp_at(0, 0, q - r - .12, k, .07)
def jug(c='#bd6a42', h=.24, r=.085):
    """a round-bellied clay jug with a handle"""
    lathe([(0, 0), (r * .6, 0), (r * .98, h * .28), (r, h * .42), (r * .7, h * .68), (r * .52, h * .8), (r * .62, h), (r * .55, h), (r * .45, h * .82), (0, h * .7)], 0, 0, 0, c, 24); tube([(r * .55, 0, h * .88), (r * 1.15, 0, h * .86), (r * 1.3, 0, h * .6), (r * .92, 0, h * .36)], .011, c, res=8)
def sweet_bread(n=6, c='#d59a5a', tones=('#e9b9a0', '#efd9a0', '#c98a5a'), r=.055):
    for i in range(n): a = i * 2.4; d = .032 * (i ** .5) * 1.9; lathe([(0, 0), (r, .004), (r * .98, .02), (r * .6, .045), (0, .052)], d * math.cos(a), d * math.sin(a), .0 if i < 5 else .04, vary(tones[i % len(tones)], .05), 16)
def basket(r=.2, h=.2, c='#b98848'):
    for i in range(7): z = h * i / 7; q = r * (.82 + .18 * i / 6); tube([(q * math.cos(a), q * math.sin(a), z + .014) for a in [k * pi / 9 for k in range(18)]], .016, vary(c, .1), closed=True, n=1, res=7, wob=.002)
    disc(r * .8, .012, 0, 0, .004, shade(c, .8)); tube([(-r, 0, h * .8), (-r * .75, 0, h * 1.5), (0, 0, h * 1.8), (r * .75, 0, h * 1.5), (r, 0, h * .8)], .012, c)
def zellige(x0, x1, y0, y1, size, tones, z=0, skip=None, base='#d9cdb0'):
    """a floor of small glazed lozenges, laid flat; skip(x, y) leaves room for something"""
    nx, ny = round((x1 - x0) / size), round((y1 - y0) / size); a, b = (x1 - x0) / nx, (y1 - y0) / ny; P = {}; pick = random.Random(9); box(x1 - x0, y1 - y0, .04, (x0 + x1) / 2, (y0 + y1) / 2, z - .04, base, 0)
    for i in range(2 * nx + 1):
        for j in range(2 * ny + 1):
            if (i + j) % 2: continue
            x, y = x0 + i * a / 2, y0 + j * b / 2
            if skip and skip(x, y): continue
            c = tones[(i // 2 + j // 2) % 2] if pick.random() > .2 else tones[2 + pick.randrange(len(tones) - 2)]
            P.setdefault(shade(c, pick.choice((.9, 1, 1.08))), []).append([(min(x1, max(x0, x + u)), min(y1, max(y0, y + v)), z + .002) for u, v in ((a * .46, 0), (0, b * .46), (-a * .46, 0), (0, -b * .46))])
    for c, ps in P.items(): flat([p for p in ps if len({(round(q[0], 4), round(q[1], 4)) for q in p}) > 2], c)
def zellige_band(r, z0, z1, n, tones, rows=2):
    """lozenges round something turned"""
    h = (z1 - z0) / rows; P = {}
    for j in range(2 * rows + 1):
        for i in range(n):
            a = 2 * pi * (i + .5 * (j % 2)) / n; z = z0 + j * h / 2; w = pi / n * .92; f = lambda t, q: (r * math.cos(t), r * math.sin(t), min(z1, max(z0, q))); P.setdefault(tones[(i + j) % len(tones)], []).append([f(a - w, z), f(a, z - h * .47), f(a + w, z), f(a, z + h * .47)])
    for c, ps in P.items(): flat([p for p in ps if len({round(q[2], 4) for q in p}) > 1], c)
def fountain(r=.95, tones=('#3f8f8a', '#2f6f74', '#d9a04e', '#ece2c8')):
    """two round tiled steps, still water, and a glazed bowl in the middle"""
    lathe([(0, 0), (r + .22, 0), (r + .22, .16), (r + .2, .18), (r, .18), (r, .5), (r + .03, .52), (r + .03, .57), (r - .13, .57), (r - .13, .42), (0, .42)], 0, 0, 0, '#d8ccae', 56); zellige_band(r + .223, .02, .15, 44, (tones[0], tones[3], tones[1], tones[3]), 1); zellige_band(r + .003, .2, .5, 30, tones, 2)
    lathe([(r - .13, .575), (r + .035, .575), (r + .035, .59), (r - .13, .59)], 0, 0, 0, tones[0], 56); disc(r - .125, .012, 0, 0, .44, '#8cc3bd', .001, 48)
    for q in (.3, .5, .7): tube([(q * math.cos(a) * (r / .95), q * math.sin(a) * (r / .95), .453) for a in [k * pi / 14 for k in range(28)]], .004, '#d5ebe4', closed=True, n=1, res=4)
    lathe([(0, .4), (.16, .4), (.17, .46), (.09, .52), (.07, .6), (.1, .66), (.23, .74), (.27, .86), (.25, .95), (.29, .99), (.27, 1.0), (.2, .97), (0, .95)], 0, 0, 0, '#dcd0b2', 32); zellige_band(.262, .76, .93, 14, tones, 1); lathe([(0, .95), (.1, .96), (.12, 1.02), (.05, 1.08), (.03, 1.12), (.045, 1.15), (0, 1.2)], 0, 0, 0, tones[0], 20)
    for i in range(6): a = i * pi / 3 + .2; f = lambda d, z: (d * math.cos(a), d * math.sin(a), z); tube([f(.26, .97), f(.36, 1.02), f(.46, .84), f(.5, .46)], [.006, .007, .006, .004], '#dff0ea', res=6)
def pouf(c='#b8474a', stripe='#e6b35a', r=.27, h=.34):
    """a round leather or woven floor seat"""
    lathe([(0, 0), (r * .82, 0), (r * .98, h * .2), (r, h * .5), (r * .97, h * .8), (r * .78, h * .97), (0, h)], 0, 0, 0, c, 32)
    for i in range(12): a = i * pi / 6; tube([(q * r * math.cos(a), q * r * math.sin(a), z * h) for q, z in ((.12, 1.0), (.78, .975), (.975, .8), (1.005, .5), (.985, .2), (.83, .01))], .007, stripe, n=2, res=5)
    for z, q in ((.36, 1.0), (.64, .995)): tube([(q * (r + .003) * math.cos(a), q * (r + .003) * math.sin(a), z * h) for a in [k * pi / 14 for k in range(28)]], .009, stripe, closed=True, n=1, res=5)
def spindles(u0, u1, z, h, c, y=0, step=.11, post=.09):
    """a turned wooden railing"""
    L = u1 - u0; box(L, .075, .06, (u0 + u1) / 2, y, z + h - .06, c, .012); box(L, .05, .05, (u0 + u1) / 2, y, z + .05, c, .008); n = max(2, round(L / step))
    for i in range(1, n): u = u0 + L * i / n; lathe([(0, .08), (.013, .08), (.02, h * .28), (.011, h * .42), (.019, h * .6), (.012, h - .05), (0, h - .05)], u, y, z, c, 8)
    for u in (u0, u1): box(post, post, h + .05, u, y, z, c, .012)
def lacework(u0, u1, z0, z1, rise, c, g=(.24, .26), lobes=7, y=0, tone='#c9b3a4', out=.045):
    """a panel of carved white plaster round a scalloped arch"""
    a, b, t = u0 - g[0], u1 + g[0], z1 + g[1]; zs = z1 - rise - .15; m, w = (u0 + u1) / 2, (u1 - u0) / 2
    with at(0, y - out, 0): slab([(a, zs), (u0 - .001, zs)] + [(p, max(q, zs)) for p, q in reversed(cusped(u0, u1, z0, z1, rise, lobes)[2:])] + [(u1 + .001, zs), (b, zs), (b, t), (a, t)], [], out, c, up=0)
    inside = lambda u, z, e: abs(u - m) < w + e and z < z1 - rise + (rise + e) * math.sqrt(max(0, 1 - ((u - m) / (w + e)) ** 2)); s = .115; nx, nz = int((b - a) / s), int((t - zs) / s)
    dia, ring = [], []
    for i in range(nx):
        for j in range(nz):
            u, z = a + (i + .5) * (b - a) / nx, zs + (j + .5) * (t - zs) / nz
            if inside(u, z, .075): continue
            if (i + j) % 2: five_petals(.048, tone, y - out - .002, u, z, th=.003)
            else: dia.append([(u + .03 * math.cos(k * pi / 2), y - out - .003, z + .03 * math.sin(k * pi / 2)) for k in range(4)])
    flat(dia, tone)
    for p, q in ((a, b),): box(q - p + .05, .03, .035, (p + q) / 2, y - out - .01, t - .015, shade(c, 1.03), .008); [box(.035, .03, t - zs, u, y - out - .01, zs, shade(c, 1.03), .008) for u in (p, q)]
def star_panel(w, h, c, tones, y=0):
    """painted wood or tile with one eight-pointed star after another"""
    n, m = max(1, round(w / .26)), max(1, round(h / .26)); a, b = w / n, h / m; box(w, .02, h, 0, y, 0, c, .003); P = ([], [])
    for i in range(n):
        for j in range(m): u, z, r = -w / 2 + (i + .5) * a, (j + .5) * b, min(a, b) / 2; P[0].append([(u + r * (.9 if k % 2 == 0 else .5) * math.cos(k * pi / 8), y - .012, z + r * (.9 if k % 2 == 0 else .5) * math.sin(k * pi / 8)) for k in range(16)]); P[1].append([(u + r * .34 * math.cos(k * pi / 4), y - .0135, z + r * .34 * math.sin(k * pi / 4)) for k in range(8)])
    for p, t in zip(P, tones): flat(p, t)


# ---------- pieces for Protea, Cedar & Salt and The Last Page ----------
def striped_parasol(r=1.25, h=2.35, tones=('#ec9a8c', '#f6ecd8'), n=12):
    """a canvas café parasol, a stripe to each rib, with a short hanging edge"""
    tube([(0, 0, 0), (0, 0, h + .1)], .026, '#a8764a', n=1); lathe([(0, 0), (.24, 0), (.23, .06), (.06, .1), (0, .1)], 0, 0, 0, '#8d8478', 24); lathe([(0, .14), (.03, .1), (.05, .03), (.05, 0), (0, 0)], 0, 0, h, '#a8764a', 12)
    for i in range(n):
        a0, a1 = 2 * pi * i / n, 2 * pi * (i + 1) / n
        def f(s, t, a0=a0, a1=a1): a = a0 + (a1 - a0) * s; q = r * (.02 + .98 * t) * (1 - .035 * math.sin(pi * s) * t); return Vector((q * math.cos(a), q * math.sin(a), h - .52 * t ** 1.25))
        def g(s, t, a0=a0, a1=a1): a = a0 + (a1 - a0) * s; q = r * (1 - .035 * math.sin(pi * s)); return Vector((q * math.cos(a), q * math.sin(a), h - .52 - t * (.12 + .05 * math.sin(pi * s))))
        sheet(f, 3, 6, tones[i % len(tones)], thick=.01, wob=.001); sheet(g, 4, 1, tones[i % len(tones)], thick=.01, wob=.001)
        tube([(.04 * math.cos(a0), .04 * math.sin(a0), h - .6), (r * .55 * math.cos(a0), r * .55 * math.sin(a0), h - .28)], .007, '#a8764a', n=1, res=5); tube([(r * t * math.cos(a0), r * t * math.sin(a0), h - .52 * max(t, .02) ** 1.25 - .012) for t in (.03, .3, .6, .98)], .008, '#a8764a', n=2, res=5)
def thatch(run, L, c='#c9a061', step=.085, th=.03):
    """a straw slope seen from either side: it starts at the origin along x and climbs along +y; bundles and the odd loose straw"""
    n = round(L / step)
    for i in range(n): x = -L / 2 + (i + .5) * L / n; tube([(x + rr(-.01, .01), 0, 0), (x + rr(-.02, .02), run * .5, 0), (x, run, 0)], step * .62, vary(c, .12), n=1, res=7, flat=.7, wob=.004)
def half_door(w, h, c, dark, glass=True):
    """a farm door in two leaves, one above the other, hinge at x = 0"""
    m = h * .46; box(w, .05, m, w / 2, 0, 0, c, .008); box(w - .2, .024, m - .26, w / 2, -.03, .15, dark, .014); box(w - .32, .024, m - .4, w / 2, -.042, .22, c, .018)
    for a, b in ((m + .015, m + .12), (h - .1, h)): box(w, .05, b - a, w / 2, 0, a, c, .006)
    for u in (.05, w - .05, w / 2): box(.1 if u != w / 2 else .035, .05 if u != w / 2 else .035, h - m - .05, u, 0, m + .03, c, .005)
    box(w - .1, .035, .03, w / 2, 0, m + (h - m) * .55, c, .004); lathe([(0, 0), (.024, .005), (.024, .03), (0, .04)], w - .09, -.07, m + .07, BRASS, 12)
def bricks(u0, u1, z0, z1, c='#b5604a', y=-.004, w=.27, h=.095, holes=(), tone=.16, roof=None):
    """old red brick laid in courses, cut round its openings: holes are (u0, u1, z0, z1, rise of a round head). roof(z) gives how far in from each end a gable has come"""
    n = max(1, round((z1 - z0) / h)); h = (z1 - z0) / n; quads = {}
    for j in range(n):
        z = z0 + j * h; u = u0 - (w / 2 if j % 2 else 0); m = z + h / 2; q = roof(m + h / 2) if roof else 0; lo, hi = u0 + q, u1 - q; cut = []
        for a, b, e, f, r in holes:
            if not e < m < f: continue
            k = 0 if not r or m < f - r else (b - a) / 2 * (1 - math.sqrt(max(0, 1 - ((m - f + r) / r) ** 2))); cut.append((a + k, b - k))
        while u < hi - .01:
            segs = [(max(u, lo), min(u + w, hi))]
            for a, b in cut: segs = [s for p, q in segs for s in ((p, min(q, a)), (max(p, b), q)) if s[1] - s[0] > .03]
            for p, q in segs:
                if q - p > .03: quads.setdefault(rnd.randint(-3, 3), []).append([(p + .005, y, z + .005), (q - .005, y, z + .005), (q - .005, y, z + h - .005), (p + .005, y, z + h - .005)])
            u += w
    for k, v in quads.items(): flat(v, shade(c, 1 + k * tone / 3))
def laps(u0, u1, z0, z1, c, holes=(), h=.17, y=-.012, tone=.08, roof=None):
    """cedar boards lying along a wall, cut round its openings [(u0, u1, z0, z1)]; roof as for bricks"""
    n = max(1, round((z1 - z0) / h)); h = (z1 - z0) / n
    for j in range(n):
        z = z0 + j * h; m = z + h / 2; q = roof(z + h) if roof else 0; segs = [(u0 + q, u1 - q)]
        for a, b, e, f in holes:
            if e < m < f: segs = [s for p, q in segs for s in ((p, min(q, a)), (max(p, b), q)) if s[1] - s[0] > .03]
        for p, q in segs:
            if q - p < .05: continue
            k = rr(.3, .7) * (q - p) + p if q - p > 2.6 else q
            for a, b in ((p, k), (k, q)):
                if b - a > .05: box(b - a - .004, .026, h - .006, (a + b) / 2, y, z, vary(c, tone), .008)
def brick_arch(u0, u1, z, rise, c='#b5604a', y=-.004, d=.24):
    """a ring of bricks on end over a round-headed opening; z is where the curve starts"""
    m, r = (u0 + u1) / 2, (u1 - u0) / 2; L = pi * (r + rise) / 2; n = max(7, round(L / .1))
    for i in range(n):
        a = pi * (i + .5) / n; x, q = m + (r + d / 2 + .01) * math.cos(a), z + (rise + d / 2 + .01) * math.sin(a)
        with at(x, y, q, 0, 1, 0, pi / 2 - a): box(L / n * 1.12, .03, d, 0, 0, -d / 2, vary(c, .14), .005, seg=1, wob=.003)
def button_sofa(L=1.6, c='#4f6f58', leg=WALNUT, cushions=()):
    """a deep old sofa with rolled arms, for two or three"""
    soft(L - .1, .78, .26, 0, .02, .13, c, e=6); n = max(2, round((L - .36) / .62)); w = (L - .36) / n
    for i in range(n): u = (i + .5) * w - (L - .36) / 2; soft(w - .01, .6, .18, u, -.08, .33, shade(c, 1.07), e=4.5, puff=.18); soft(w - .01, .22, .5, u, .27, .46, vary(c, .03), e=3.6, tilt=-.16)
    soft(L - .2, .16, .74, 0, .38, .2, shade(c, .96), e=5, tilt=-.1)
    for s in (-1, 1):
        soft(.19, .78, .42, s * (L / 2 - .1), -.01, .18, c, e=3.4); soft(.23, .82, .17, s * (L / 2 - .1), -.02, .52, shade(c, 1.04), e=2.3)
        for y in (-.3, .32): lathe([(.032, .15), (.036, .11), (.022, .06), (.026, .04), (.018, 0)], s * (L / 2 - .12), y, 0, leg, 12)
    for u, k, s in cushions: cushion(k, u, .1, .5, s, rr(-.15, .15), -.3)
def adirondack(c='#a85f3a'):
    """a slatted garden chair that leans back"""
    for i in range(5): u = (i - 2) * .115; box(.105, .03, .78 - .05 * abs(i - 2), u, .2, .28, vary(c, .07), .01, tilt=-.35)
    for i in range(5): box(.58, .1, .025, 0, -.36 + i * .115, .36 - i * .022, vary(c, .07), .008)
    for s in (-1, 1): box(.13, .74, .028, s * .36, -.05, .56, c, .014); box(.04, .1, .56, s * .32, -.36, 0, c, .008); box(.035, .78, .1, s * .3, .05, .2, shade(c, .9), .008, tilt=-.14); box(.04, .08, .52, s * .33, .3, .04, c, .008)
def pumpkin(r=.14, c='#dd8038'):
    """squat and ribbed, with a stub of stalk"""
    n = 9
    for i in range(n): a = 2 * pi * i / n; soft(r * .95, r * 1.05, r * 1.35, r * .46 * math.cos(a), r * .46 * math.sin(a), 0, vary(c, .06), e=2.1, n=6, turn=a)
    tube([(0, 0, r * 1.2), (.01, 0, r * 1.5), (.03, .01, r * 1.75)], r * .12, '#7f7a46', n=2, res=7)
def crate(w=.5, d=.34, h=.3, c='#b78a58'):
    for i in range(3):
        for s in (-1, 1): box(w, .018, h / 3 - .02, 0, s * (d / 2), i * h / 3, vary(c, .08), .004); box(.018, d, h / 3 - .02, s * (w / 2), 0, i * h / 3, vary(c, .08), .004)
    box(w, d, .016, 0, 0, .0, shade(c, .8), .002); [box(.035, .035, h, a * (w / 2 - .02), b * (d / 2 - .02), 0, shade(c, .9), .004) for a in (-1, 1) for b in (-1, 1)]
def library_ladder(h=2.5, c='#8a5a38', lean=.55):
    """leans against the shelves, its foot toward you"""
    for s in (-1, 1): tube([(s * .21, -lean, .03), (s * .19, 0, h)], .024, c, n=1, res=8)
    for i in range(8): t = (i + .7) / 8.2; box(.39, .075, .026, 0, -lean * (1 - t), h * t, c, .006)
def truss(W, z, rise, c, w=.16):
    """a timber frame across the room: tie beam, two rafters, a post and two struts; it stands in the plane y = 0"""
    box(W, w, w * 1.2, W / 2, 0, z, c, .02, wob=.006); L = math.hypot(W / 2, rise); a = math.atan2(rise, W / 2)
    for s in (-1, 1):
        with at(W / 2 + s * W / 4, 0, z + rise / 2 + w * .6, 0, 1, 0, s * a): box(L + .1, w * .9, w, 0, 0, -w / 2, c, .018, wob=.006)
        with at(W / 2 + s * W * .12, 0, z + rise * .38 + w * .5, 0, 1, 0, -s * a * 1.25): box(W * .25, w * .7, w * .7, 0, 0, -w * .35, c, .014)
    box(w, w * .95, rise, W / 2, 0, z + w, c, .018)
def tin_lantern(z, drop, s=1, k=1, c='#4a3b30'):
    """a square iron lantern with warm glass"""
    tube([(0, 0, z), (0, 0, z - drop)], .007, IRON, n=1, res=6)
    with at(0, 0, z - drop, 0, s):
        lathe([(0, .04), (.05, .02), (.15, -.06), (.15, -.075), (0, -.075)], 0, 0, 0, c, 4, smooth=False); lathe([(.1, -.08), (.1, -.36), (0, -.36)], 0, 0, 0, '#ffdf9c', 4, smooth=False, glow=1.5); lathe([(0, -.36), (.125, -.36), (.125, -.385), (0, -.4)], 0, 0, 0, c, 4, smooth=False)
        for a in range(4): q = a * pi / 2; tube([(.112 * math.cos(q), .112 * math.sin(q), -.07), (.112 * math.cos(q), .112 * math.sin(q), -.37)], .008, c, n=1, res=5); tube([(.072 * math.cos(q + pi / 4) * 1.06, .072 * math.sin(q + pi / 4) * 1.06, -.08), (.072 * math.cos(q + pi / 4) * 1.06, .072 * math.sin(q + pi / 4) * 1.06, -.36)], .005, c, n=1, res=5)
    lamp_at(0, 0, z - drop - .5 * s, k, .08)
def globe_lamp(z, drop, r=.15, k=1):
    """an opal glass bowl under a brass cap, as in the shop windows outside"""
    tube([(0, 0, z), (0, 0, z - drop)], .008, '#4a4038', n=1, res=6); disc(.06, .03, 0, 0, z - .03, '#4a4038'); q = z - drop
    lathe([(0, .05), (.03, .05), (.045, .0), (.11, -.03), (.115, -.045), (0, -.045)], 0, 0, q, '#4a4038', 22); lathe([(r * math.sin(a), -.045 - r * .86 * (math.cos(.62) - math.cos(a))) for a in [.62 + (pi - .62) * i / 12 for i in range(13)]], 0, 0, q, '#ffe6b4', 36, glow=1.5); lamp_at(0, 0, q - r * 2.3, k, .08)
def reading_lamp(c='#3f6b54'):
    """a brass library lamp with a green glass shade, 0.36 high"""
    lathe([(0, 0), (.08, 0), (.078, .015), (.02, .03), (.011, .05), (.011, .27), (0, .28)], 0, 0, 0, BRASS, 20); tube([(-.11, 0, .29), (.11, 0, .29)], .008, BRASS, n=1)
    sheet(lambda s, t: Vector((-.14 + .28 * s, .075 * math.cos(pi * t), .28 + .07 * math.sin(pi * t))), 2, 8, c, thick=.008, glow=.25); box(.2, .03, .02, 0, 0, .285, GLOW, .004, glow=5); lamp_at(0, 0, .22, .45, .05)

# ---------- Addis Ababa, Cartagena, Sydney ----------
def jebena(s=1, c='#3a3436'):
    """the round black clay coffee pot with a long neck, a handle and a spout"""
    lathe([(0, 0), (.055 * s, 0), (.1 * s, .05 * s), (.108 * s, .095 * s), (.085 * s, .145 * s), (.042 * s, .185 * s), (.028 * s, .25 * s), (.037 * s, .3 * s), (.03 * s, .3 * s), (0, .27 * s)], 0, 0, 0, c, 30)
    tube([(.03 * s, 0, .27 * s), (.1 * s, 0, .27 * s), (.135 * s, 0, .2 * s), (.1 * s, 0, .12 * s)], .011 * s, c); tube([(-.085 * s, 0, .12 * s), (-.14 * s, 0, .17 * s), (-.17 * s, 0, .215 * s)], [.02 * s, .014 * s, .01 * s], c); lathe([(0, 0), (.024 * s, 0), (.02 * s, .03 * s), (0, .045 * s)], 0, 0, .295 * s, '#c79a5c', 14)
WEAVE = ('#c8493c', '#e6bd5e', '#4f8060', '#efe0bd', '#c8493c', '#5d4a7a', '#e6bd5e')
def mesob(r=.42, h=.52, base='#cf9f5c', tones=WEAVE):
    """a basket table, woven in coloured rings, wide at the rim and narrow in the waist"""
    f = lambda t: r * (.66 - .5 * t if t < .3 else .51 + .49 * ((t - .3) / .6) ** 1.3 if t < .9 else 1.); n = 15
    for i in range(n):
        a, b = i / n, (i + 1) / n; c = tones[(i // 2) % len(tones)] if i % 2 else base; lathe([(0, a * h), (f(a), a * h), ((f(a) + f(b)) / 2 + .008, (a + b) / 2 * h), (f(b), b * h), (0, b * h)], 0, 0, 0, c, 40)
        if i % 4 == 1: q = (f(a) + f(b)) / 2 + .012; flat([[(q * math.cos(k * pi / 12 - .1), q * math.sin(k * pi / 12 - .1), a * h + .002), (q * math.cos(k * pi / 12 + .1), q * math.sin(k * pi / 12 + .1), a * h + .002), (q * 1.004 * math.cos(k * pi / 12), q * 1.004 * math.sin(k * pi / 12), b * h)] for k in range(24)], '#efe0bd')
    for k, c in ((.97, tones[0]), (.84, base), (.7, tones[2]), (.58, base), (.44, tones[1]), (.3, base)): disc(r * k, .006 + .002 * (1 - k), 0, 0, h, c, .002, 40)
def sefed(r=.24, tones=WEAVE, base='#d3a765'):
    """a flat woven plate hung on a wall, its middle at the origin: rings and a star"""
    ring = lambda q, y: [(q * math.cos(a), y, q * math.sin(a)) for a in [k * pi / 18 for k in range(36)]]
    with at(0, 0, 0, 0, 1, pi / 2): disc(r, .02, 0, 0, 0, base, .008, 40)
    flat([ring(r * .93, -.0215)], tones[0]); flat([ring(r * .82, -.0225)], base)
    flat([[(r * (.78 if k % 2 == 0 else .42) * math.cos(k * pi / 8), -.0235, r * (.78 if k % 2 == 0 else .42) * math.sin(k * pi / 8)) for k in range(16)]], tones[2]); flat([ring(r * .4, -.0245)], tones[1]); flat([ring(r * .22, -.0255)], tones[0])
def kilim(w, h, tones=WEAVE, rod=True):
    """a bright woven cloth hung on a wall from z = 0 downwards, in bands and diamonds"""
    box(w, .012, h, 0, -.014, -h, tones[0], .002); n = max(3, round(h / .2)); q = h / n
    for i in range(n):
        z = -h + i * q; c = tones[(i * 2 + 1) % len(tones)]; flat([[(-w / 2, -.0215, z + .01), (w / 2, -.0215, z + .01), (w / 2, -.0215, z + .03), (-w / 2, -.0215, z + .03)]], c); m = max(2, round(w / .15)); s = w / m; mid = z + .03 + (q - .03) / 2; e = (q - .05) / 2
        flat([[(-w / 2 + (k + .5) * s - s * .44, -.0215, mid), (-w / 2 + (k + .5) * s, -.0215, mid - e), (-w / 2 + (k + .5) * s + s * .44, -.0215, mid), (-w / 2 + (k + .5) * s, -.0215, mid + e)] for k in range(m)], tones[(i * 3 + 2) % len(tones)]); flat([[(-w / 2 + (k + .5) * s - s * .2, -.0225, mid), (-w / 2 + (k + .5) * s, -.0225, mid - e * .45), (-w / 2 + (k + .5) * s + s * .2, -.0225, mid), (-w / 2 + (k + .5) * s, -.0225, mid + e * .45)] for k in range(m)], tones[(i * 3 + 3) % len(tones)])
    for k in range(round(w / .05)): u = -w / 2 + .025 + k * (w - .05) / max(1, round(w / .05) - 1); tube([(u, -.014, -h), (u + rr(-.006, .006), -.016, -h - .07)], .006, tones[3], n=1, res=5)
    if rod: tube([(-w / 2 - .06, -.02, .0), (w / 2 + .06, -.02, .0)], .014, WALNUT, n=1)
def zigzag(u0, u1, z, h=.18, y=-.006, tones=('#f2e6cd', '#c1503f', '#5f8a66')):
    """a band painted along a wall: white teeth between a red and a green line"""
    n = max(1, round((u1 - u0) / .16)); s = (u1 - u0) / n; P = lambda a, b, c, d, e: [(a, e, c), (b, e, c), (b, e, d), (a, e, d)]
    flat([P(u0, u1, z, z + h, y)], tones[0]); flat([P(u0, u1, z, z + h * .14, y - .001), ], tones[2]); flat([P(u0, u1, z + h * .86, z + h, y - .001)], tones[1])
    flat([[(u0 + i * s, y - .001, z + h * .2), (u0 + (i + 1) * s, y - .001, z + h * .2), (u0 + (i + .5) * s, y - .001, z + h * .62)] for i in range(n)], tones[1]); flat([[(u0 + i * s, y - .001, z + h * .8), (u0 + (i + .5) * s, y - .001, z + h * .8), (u0 + i * s, y - .001, z + h * .45)] for i in range(n)], tones[2])
def acacia(h=3.4, spread=2.0, trunk='#8f7a66', n=170, kind='leaf', size=.42):
    """a wide flat-topped tree: bare forking limbs, leaves in layers"""
    log((0, 0, -.1), (.12, .05, h * .45), .13, trunk); tops = []
    for i in range(5):
        a = i * 2 * pi / 5 + .4; m = (.12 + .45 * math.cos(a) * spread / 2, .05 + .45 * math.sin(a) * spread / 2, h * .72); e = (.12 + math.cos(a) * spread * .72, .05 + math.sin(a) * spread * .72, h * rr(.9, 1.)); log((.12, .05, h * .43), m, .07, trunk); log(m, e, .04, trunk); tops.append(e)
    for i in range(n): a, q = rr(0, 2 * pi), rr(0, 1) ** .5 * spread; sprig(kind, (.12 + q * math.cos(a), .05 + q * math.sin(a), h * rr(.94, 1.1) - .12 * (q / spread) ** 2 * h * .3), (math.cos(a) * .5, math.sin(a) * .5, 1), size * rr(.8, 1.2), rr(.8, 1.05), .6)
def white_rail(u0, u1, h=.98, c='#f4f1e8', y=0, n=None):
    """a painted timber railing with flat uprights, standing on z = 0"""
    L = u1 - u0; box(L, .1, .05, (u0 + u1) / 2, y, h - .05, c, .012); box(L, .045, .06, (u0 + u1) / 2, y, h - .17, c, .008); box(L, .045, .06, (u0 + u1) / 2, y, .1, c, .008); n = n or round(L / .13)
    for i in range(1, n): box(.035, .03, h - .28, u0 + L * i / n, y, .14, c, .005)
    for u in (u0, u1): box(.1, .1, h + .06, u, y, 0, c, .014)
def lace_bracket(s=.42, c='#f6f3ea', r=.011):
    """curls of cast iron in the corner under a beam: it runs out along +x and down the post from z = 0"""
    tube([(.02, 0, -s), (.05, 0, -s * .45), (s * .45, 0, -.05), (s, 0, -.02)], r * 1.2, c, n=4, res=6)
    for x, z, q in ((.13, -.13, .085), (.3, -.08, .05), (.08, -.3, .05)): tube([(x * s / .42 + q * (1 - k / 16) * math.cos(k * .62), 0, z * s / .42 + q * (1 - k / 16) * math.sin(k * .62)) for k in range(14)], r * .8, c, n=1, res=5)
def lace_fringe(u0, u1, c='#f6f3ea', d=.17):
    """a strip of cast-iron lace hanging from z = 0"""
    n = round((u1 - u0) / .17); s = (u1 - u0) / n
    for z in (0, -d * .55): tube([(u0, 0, z), (u1, 0, z)], .009, c, n=1, res=6)
    for i in range(n): u = u0 + (i + .5) * s; tube([(u + s * .3 * math.cos(a), 0, -d * .28 + d * .22 * math.sin(a)) for a in [k * pi / 5 for k in range(10)]], .007, c, closed=True, n=1, res=5); tube([(u - s / 2, 0, -d * .55), (u - s * .3, 0, -d * .9), (u, 0, -d), (u + s * .3, 0, -d * .9), (u + s / 2, 0, -d * .55)], .007, c, n=2, res=5)
def ceiling_fan(z, drop, r=.62, c='#7a4f33'):
    tube([(0, 0, z), (0, 0, z - drop)], .014, IRON, n=1); lathe([(0, .05), (.06, .04), (.1, 0), (.1, -.07), (.05, -.11), (0, -.12)], 0, 0, z - drop, BRASS, 24)
    for i in range(5):
        with at(0, 0, z - drop - .03, i * 2 * pi / 5 + .3): box(.14, .03, .012, .14, 0, 0, BRASS, .003); box(r - .16, .13, .014, .16 + (r - .16) / 2, 0, 0, c, .005, tilt=.18)
def fruit(r=.2, n=16, tones=('#d9573f', '#e6a23c', '#f0c93a', '#8fae55', '#e8823c', '#c8493c')):
    """a low basket heaped with mangoes, oranges and papayas"""
    basket_ = lathe([(0, 0), (r * .8, 0), (r, r * .45), (r * .93, r * .45), (r * .76, .02), (0, .02)], 0, 0, 0, '#c0904e', 26); tube([(r * math.cos(a), r * math.sin(a), r * .45) for a in [k * pi / 10 for k in range(20)]], .014, '#a87a3e', closed=True, n=1, res=6)
    for i in range(n): a = i * 2.4; q = (i / n) ** .5 * r * .82; s = rr(.036, .05); soft(s * 2, s * 2, s * rr(1.8, 2.5), q * math.cos(a), q * math.sin(a), r * .28 + (1 - q / r) * r * .5, vary(tones[i % len(tones)], .06), e=2, n=3, tilt=rr(-.5, .5), roll=rr(-.5, .5))
def surfboard(h=2.1, w=.5, c='#f3ead6', stripe='#5b8fb8'):
    """leaning on a wall: its foot at the origin"""
    P = lambda k, t: (k * w / 2 * math.sin(pi * min(1, t * .96 + .04)) ** .55, t * h); ring = [P(1, i / 16) for i in range(17)] + [P(-1, i / 16) for i in range(16, -1, -1)]; slab(ring, [], .05, c, up=0)
    for k in (-.16, .0, .16): flat([[(k * w - .012, -.002, h * .06), (k * w + .012, -.002, h * .06), (k * w + .012, -.002, h * .93), (k * w - .012, -.002, h * .93)]], stripe if k else '#d98d6a')
def loaf(x=0, y=0, z=0, L=.24, r=.055, c='#c98a48', turn=0):
    with at(x, y, z, turn): soft(L, r * 2, r * 1.7, 0, 0, 0, c, e=2.4, n=4); [tube([(k * L * .24 - .02, -r * .55, r * 1.5), (k * L * .24 + .02, r * .55, r * 1.5)], .006, '#eed0a0', n=1, res=5) for k in (-1, 0, 1)]
