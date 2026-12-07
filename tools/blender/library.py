"""Path-traced still of the Nook library (test view).

Run with Blender 4.5:  blender -b --factory-startup --python library.py -- <assets dir> <output.png> [draft]
Assets are CC0 downloads from Poly Haven (models/, tex/, hdri/).
"""
import bpy, bmesh, math, os, random, sys, traceback
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
ASSETS, OUT = argv[0], argv[1]
DRAFT = 'draft' in argv[2:]
LOG = open(os.path.splitext(OUT)[0] + '.log', 'w')
rnd = random.Random(7)


def log(*a):
    LOG.write(' '.join(str(x) for x in a) + '\n')
    LOG.flush()


# ---------------------------------------------------------------- materials
def mat(name, color=(.5, .5, .5), rough=.5, metal=0.0, emit=None, emit_s=0.0, trans=0.0, ior=1.45, sheen=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['IOR'].default_value = ior
    b.inputs['Transmission Weight'].default_value = trans
    b.inputs['Sheen Weight'].default_value = sheen
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = emit_s
    return m


def pbr(name, tex, scale=1.0, tint=(1, 1, 1), sat=1.0, val=1.0, rough_mul=1.0, bump=1.0, sheen=0.0, coat=0.0):
    """Scanned texture set, box-projected in object space (metres)."""
    m = mat(name, sheen=sheen)
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    b = nt.nodes['Principled BSDF']
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = .25
    tc, mp = N('ShaderNodeTexCoord'), N('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale,) * 3
    L(tc.outputs['Object'], mp.inputs['Vector'])

    def img(kind, data):
        p = os.path.join(ASSETS, 'tex', f'{tex}_{kind}.jpg')
        if not os.path.exists(p):
            return None
        n = N('ShaderNodeTexImage')
        n.image = bpy.data.images.load(p, check_existing=True)
        if data:
            n.image.colorspace_settings.name = 'Non-Color'
        n.projection, n.projection_blend = 'BOX', .25
        L(mp.outputs['Vector'], n.inputs['Vector'])
        return n

    d = img('diff', False)
    if d:
        hsv = N('ShaderNodeHueSaturation')
        hsv.inputs['Saturation'].default_value = sat
        hsv.inputs['Value'].default_value = val
        L(d.outputs['Color'], hsv.inputs['Color'])
        mix = N('ShaderNodeMix')
        mix.data_type, mix.blend_type = 'RGBA', 'MULTIPLY'
        mix.inputs['Factor'].default_value = 1
        L(hsv.outputs['Color'], mix.inputs[6])
        mix.inputs[7].default_value = (*tint, 1)
        L(mix.outputs[2], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (*tint, 1)
    r = img('rough', True)
    if r:
        mul = N('ShaderNodeMath')
        mul.operation = 'MULTIPLY'
        mul.inputs[1].default_value = rough_mul
        L(r.outputs['Color'], mul.inputs[0])
        L(mul.outputs[0], b.inputs['Roughness'])
    nm = img('nor', True)
    if nm:
        n = N('ShaderNodeNormalMap')
        n.inputs['Strength'].default_value = bump * .6
        L(nm.outputs['Color'], n.inputs['Color'])
        L(n.outputs['Normal'], b.inputs['Normal'])
    return m


def recolor(m, hue=.5, sat=1.0, val=1.0):
    """Copy of an imported material with its base colour shifted."""
    m = m.copy()
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b or not b.inputs['Base Color'].is_linked:
        return m
    src = b.inputs['Base Color'].links[0].from_socket
    h = nt.nodes.new('ShaderNodeHueSaturation')
    h.inputs['Hue'].default_value = hue
    h.inputs['Saturation'].default_value = sat
    h.inputs['Value'].default_value = val
    nt.links.new(src, h.inputs['Color'])
    nt.links.new(h.outputs['Color'], b.inputs['Base Color'])
    return m


def upholster(root, color):
    """Tint only the pale fabric of a scanned chair."""
    for o in root.children:
        for slot in o.material_slots:
            m = slot.material.copy()
            slot.link = 'OBJECT'
            slot.material = m
            nt = m.node_tree
            N, L = nt.nodes.new, nt.links.new
            b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
            src = b.inputs['Base Color'].links[0].from_socket
            lum, rng, mix = N('ShaderNodeRGBToBW'), N('ShaderNodeMapRange'), N('ShaderNodeMix')
            L(src, lum.inputs['Color'])
            rng.inputs['From Min'].default_value, rng.inputs['From Max'].default_value = .05, .14
            L(lum.outputs['Val'], rng.inputs['Value'])
            mix.data_type, mix.blend_type = 'RGBA', 'MULTIPLY'
            L(rng.outputs['Result'], mix.inputs['Factor'])
            L(src, mix.inputs[6])
            mix.inputs[7].default_value = (*color, 1)
            L(mix.outputs[2], b.inputs['Base Color'])


# ---------------------------------------------------------------- geometry
def link(o):
    bpy.context.scene.collection.objects.link(o)
    return o


def mesh_obj(name, bm, m, smooth=False):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return link(bpy.data.objects.new(name, me))


def box(size, loc, m, bevel=.006, rz=0.0, ry=0.0, rx=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = mesh_obj('box', bm, m)
    o.location, o.rotation_euler = loc, (rx, ry, rz)
    if bevel:
        mod = o.modifiers.new('b', 'BEVEL')
        mod.width, mod.segments = min(bevel, min(size) * .3), 3
    return o


def lathe(profile, loc, m, seg=64):
    """Surface of revolution from (radius, height) pairs."""
    bm = bmesh.new()
    rings = [[bm.verts.new((r * math.cos(a), r * math.sin(a), z))
              for a in (i / seg * math.tau for i in range(seg))] for r, z in profile]
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj('lathe', bm, m, smooth=True)
    o.location = loc
    return o


def tube(points, radius, m, res=12):
    cu = bpy.data.curves.new('t', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', radius, 6
    cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(points) - 1)
    for bp, p in zip(sp.bezier_points, points):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = 'AUTO'
    cu.resolution_u = res
    cu.materials.append(m)
    return link(bpy.data.objects.new('t', cu))


def light(kind, loc, color, energy, size=.1, rot=(0, 0, 0), size_y=None):
    d = bpy.data.lights.new(kind, kind)
    d.color, d.energy = color, energy
    if kind == 'AREA':
        d.size = size
        if size_y:
            d.shape, d.size_y = 'RECTANGLE', size_y
    else:
        d.shadow_soft_size = size
    o = link(bpy.data.objects.new(kind, d))
    o.location, o.rotation_euler = loc, rot
    o.visible_camera = False
    return o


# ---------------------------------------------------------------- models
CACHE = {}


def load(name):
    """Import a glTF once; returns {part name: (mesh, world matrix)} kept for instancing."""
    if name not in CACHE:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(ASSETS, 'models', name, name + '.gltf'))
        new = [o for o in bpy.data.objects if o not in before]
        bpy.context.view_layer.update()
        CACHE[name] = {o.name: (o.data, o.matrix_world.copy()) for o in new if o.type == 'MESH'}
        for o in new:
            bpy.data.objects.remove(o)
    return CACHE[name]


def place(name, loc, rz=0.0, scale=1.0, tint=None, parts=None):
    root = link(bpy.data.objects.new(name, None))
    root.location, root.rotation_euler, root.scale = loc, (0, 0, rz), (scale,) * 3
    for pn, (me, mw) in load(name).items():
        if parts and not any(p in pn for p in parts):
            continue
        o = link(bpy.data.objects.new(pn, me))
        o.parent = root
        o.matrix_basis = mw
        if tint:
            for slot in o.material_slots:
                src = slot.material
                slot.link = 'OBJECT'
                slot.material = recolor(src, *tint)
    return root


# ---------------------------------------------------------------- books
BOOKS = []


def init_books():
    """Each scanned volume, centred on its base, in several faded cloth and leather colours."""
    tones = [(.5, .85, .8), (.46, .8, .7), (.53, .75, .9), (.40, .6, .65), (.62, .45, .75),
             (.78, .35, .8), (.5, .35, 1.25), (.48, .6, 1.0), (.30, .35, .7), (.52, 1.0, .55)]
    src_mats = {}
    for pn, (me, mw) in sorted(load('book_encyclopedia_set_01').items()):
        base = me.copy()
        base.transform(mw)
        xs, ys, zs = ([v.co[i] for v in base.vertices] for i in range(3))
        base.transform(__import__('mathutils').Matrix.Translation(
            (-(min(xs) + max(xs)) / 2, -(min(ys) + max(ys)) / 2, -min(zs))))
        dims = (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))
        for t in rnd.sample(range(len(tones)), 4):
            me2 = base.copy()
            for i, m in enumerate(me2.materials):
                key = (m.name, t)
                if key not in src_mats:
                    src_mats[key] = recolor(m, *tones[t])
                me2.materials[i] = src_mats[key]
            BOOKS.append((me2, dims))


def book(loc, thick, height, depth, lean=0.0, flat=False, rz=0.0):
    me, (w, d, h) = BOOKS[rnd.randrange(len(BOOKS))]
    o = link(bpy.data.objects.new('book', me))
    o.scale = (thick / w, depth / d, height / h)
    o.location = loc
    o.rotation_euler = (0, -math.pi / 2 if flat else lean, rz)
    return o


def fill_shelf(x0, x1, y, z, clear, face=0.0, axis='x'):
    """Books along one shelf: uneven groups, leaning ends, flat stacks and gaps."""
    def at(u, back=0.0, up=0.0):
        return (u, y + back, z + up) if axis == 'x' else (y - back, u, z + up)
    rz = face
    x = x0 + rnd.uniform(.005, .05)
    while x < x1 - .05:
        r = rnd.random()
        if r < .09:                                   # flat stack
            length = rnd.uniform(.17, .23)
            if x + length > x1:
                break
            up = 0.0
            for _ in range(rnd.randint(2, 5)):
                t = rnd.uniform(.022, .045)
                u = x + length / 2 + rnd.uniform(-.012, .012)
                o = book(at(u, 0, up + t / 2), t, length * rnd.uniform(.88, 1), rnd.uniform(.14, .19), flat=True, rz=rz)
                o.location = at(u + length / 2 * (1 if axis == 'x' else 1), 0, up + t / 2)
                up += t
            x += length + rnd.uniform(.01, .05)
        elif r < .14:                                 # breathing space
            x += rnd.uniform(.05, .16)
        else:
            height = min(clear - .02, rnd.uniform(.19, .33))
            run = rnd.randint(1, 7)
            thick = rnd.uniform(.018, .05)
            for i in range(run):
                t = thick * rnd.uniform(.8, 1.2)
                h = min(clear - .015, height * rnd.uniform(.93, 1.05))
                if x + t > x1:
                    return
                book(at(x + t / 2, rnd.uniform(-.012, .018)), t, h, rnd.uniform(.14, .2), rz=rz)
                x += t + .0012
            if rnd.random() < .28 and x + .1 < x1:     # one leaning against the run
                t, h, a = rnd.uniform(.02, .035), height * .94, rnd.uniform(.16, .3)
                u = x + h * math.sin(a) + t / 2
                if u < x1:
                    book(at(u), t, h, .16, lean=-a if axis == 'x' else a, rz=rz)
                    x = u + t
            x += rnd.uniform(0, .02)


def bookcase(x0, x1, y, top, wood, axis='x', face=0.0):
    """Built-in case. Runs along X (back at +Y) or along Y (side walls)."""
    depth = .3
    out = 1 if axis == 'x' else (1 if y > 0 else -1)

    def bx(u, v, z, su, sv, sz, bevel=.004):
        if axis == 'x':
            box((su, sv, sz), (u, y + v, z), wood, bevel)
        else:
            box((sv, su, sz), (y + v * out, u, z), wood, bevel)
    n = max(1, round((x1 - x0) / 1.05))
    w = (x1 - x0) / n
    mid = (x0 + x1) / 2
    bx(mid, depth / 2, top / 2, x1 - x0, .02, top)
    for i in range(n + 1):
        bx(x0 + i * w, 0, top / 2, .055, depth, top)
        bx(x0 + i * w, -depth / 2 - .008, top / 2, .075, .018, top)
    levels = [.12]
    for h in (.42, .38, .36, .34, .34, .32, .32, .32, .32):
        if levels[-1] + h < top - .2:
            levels.append(levels[-1] + h)
    for z in levels:
        bx(mid, 0, z, x1 - x0, depth, .032)
    for k, dz in enumerate((0, .05, .1)):               # stepped crown moulding
        bx(mid, -.015 * k, top - .1 + dz, x1 - x0 + .03 * k, depth + .03 * k, .05)
    bx(mid, -.02, .06, x1 - x0 + .02, depth + .02, .12)
    for i in range(n):
        for z, nz in zip(levels, levels[1:] + [top - .14]):
            a, b = x0 + i * w + .035, x0 + (i + 1) * w - .035
            if nz - z < .2:
                continue
            if axis == 'x':
                fill_shelf(a, b, y - .02, z + .016, nz - z - .032, face)
            else:
                fill_shelf(a, b, y + .02 * out, z + .016, nz - z - .032, face, 'y')


# ---------------------------------------------------------------- scene
def arch_prism(cx, w, z0, spring, y, depth, name):
    bm = bmesh.new()
    pts = [(cx - w / 2, z0), (cx + w / 2, z0)]
    pts += [(cx + w / 2 * math.cos(a), spring + w / 2 * math.sin(a)) for a in (i / 32 * math.pi for i in range(33))]
    front = [bm.verts.new((x, y - depth / 2, z)) for x, z in pts]
    back = [bm.verts.new((x, y + depth / 2, z)) for x, z in pts]
    bm.faces.new(front)
    bm.faces.new(back[::-1])
    for i in range(len(pts)):
        bm.faces.new((front[i], back[i], back[(i + 1) % len(pts)], front[(i + 1) % len(pts)]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, mat(name))


def window_wall(Y, trim, plaster, glass):
    wall = box((7.6, .34, 5.2), (0, Y + .17, 2.6), plaster, 0)
    wins = [(-1.28, 1.02, 2.22), (.0, 1.24, 2.52), (1.28, 1.02, 2.22)]
    z0 = .62
    for i, (cx, w, spring) in enumerate(wins):
        cut = arch_prism(cx, w, z0, spring, Y + .17, .8, f'cut{i}')
        cut.hide_render = cut.hide_viewport = True
        mod = wall.modifiers.new(f'w{i}', 'BOOLEAN')
        mod.object, mod.operation, mod.solver = cut, 'DIFFERENCE', 'EXACT'
        r = w / 2
        arc = lambda rad, y: [(cx + rad * math.cos(a), y, spring + rad * math.sin(a)) for a in (k / 12 * math.pi for k in range(13))]
        for rad, th, y in ((r + .035, .045, Y - .01), (r - .02, .026, Y + .13)):
            tube(arc(rad, y), th, trim)
            for s in (-1, 1):
                box((th * 2, th * 2, spring - z0), (cx + s * rad, y, (spring + z0) / 2), trim)
        for s in (-1, 0, 1):                              # mullions
            top = spring + math.sqrt(max(0, r * r - (s * w / 4) ** 2))
            box((.022 if s else .036, .03, top - z0), (cx + s * w / 4, Y + .14, (top + z0) / 2), trim, .004)
        z = z0 + .42
        while z <= spring + .01:
            box((w, .03, .022), (cx, Y + .14, z), trim, .004)
            z += .42
        tube(arc(r * .52, Y + .14), .011, trim)
        box((w + .14, .46, .06), (cx, Y + .02, z0 - .03), trim, .012)
        box((w, .004, spring + r - z0), (cx, Y + .16, (spring + r + z0) / 2), glass, 0).visible_shadow = False
    for x in (-2.0, -.69, .69, 2.0):                      # pilasters
        box((.12, .1, 3.25), (x, Y - .05, 1.625), trim, .02)
        box((.18, .14, .12), (x, Y - .06, 3.25), trim, .02)
    box((7.4, .22, .12), (0, Y - .08, 3.42), trim, .03)
    box((7.4, .1, .5), (0, Y - .04, .27), trim, .02)


def notebook(loc, rz, paper, ink, leather, brass):
    root = link(bpy.data.objects.new('notebook', None))
    root.location, root.rotation_euler = loc, (0, 0, rz)
    W, D = .19, .26

    def lift(u):                                         # u: 0 at the gutter, 1 at the fore edge
        return .006 + .016 * math.sin(math.pi * min(1, u * 1.6) / 2) * (1 - .55 * u * u)
    cover = box((W * 2 + .02, D + .016, .006), (0, 0, .003), leather, .002)
    cover.parent = root
    for s in (-1, 1):
        bm = bmesh.new()
        n = 24
        rows = [[bm.verts.new((s * (.004 + W * i / n), y, lift(i / n))) for i in range(n + 1)] for y in (-D / 2, D / 2)]
        base = [[bm.verts.new((s * (.004 + W * i / n), y, .006)) for i in range(n + 1)] for y in (-D / 2, D / 2)]
        for i in range(n):
            bm.faces.new((rows[0][i], rows[0][i + 1], rows[1][i + 1], rows[1][i]))
            for k in (0, 1):
                bm.faces.new((base[k][i], base[k][i + 1], rows[k][i + 1], rows[k][i]))
        bm.faces.new((base[0][n], base[1][n], rows[1][n], rows[0][n]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh_obj('page', bm, paper).parent = root
        for j in range(11):                              # ruled lines and a few written ones
            y = D / 2 - .04 - j * .019
            pts = [(s * (.014 + W * .9 * i / 10), y, lift(.05 + .9 * i / 10) + .0004) for i in range(11)]
            tube(pts, .00022, ink).parent = root
    for j in range(13):
        y = -D / 2 + .015 + j * (D - .03) / 12
        tube([(-.008, y, .018), (0, y, .029), (.008, y, .018)], .0016, brass).parent = root


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene

    wood = pbr('wood', 'dark_wood', .75, (.86, .76, .7), sat=.72, val=1.15, bump=.7, coat=.12)
    trim = pbr('trim', 'dark_wood', 1.3, (.7, .6, .55), sat=.72, bump=.5, coat=.15)
    desk = pbr('desk', 'wood_table_001', .85, (.9, .78, .68), sat=.78, rough_mul=.95, coat=.18)
    floor = pbr('floor', 'old_wooden_floor_02', .55, (.78, .68, .62), sat=.8, val=.95, coat=.1)
    plaster = pbr('plaster', 'white_plaster_02', .6, (.56, .42, .42), bump=.6)
    rug = pbr('rug', 'wool_boucle', 2.4, (.36, .13, .15), sat=.25, val=1.5, rough_mul=1.2, sheen=.3)
    rug_edge = pbr('rugedge', 'wool_boucle', 2.4, (.62, .46, .36), sat=.2, val=1.6, sheen=.3)
    throw = pbr('throw', 'knitted_fleece', 3.0, (.9, .55, .56), sat=.1, val=1.9, sheen=.4)
    leather = pbr('leather', 'brown_leather', 4.0, (.8, .6, .55), bump=.6)
    paper = mat('paper', (.74, .66, .52), .82)
    ink = mat('ink', (.17, .12, .12), .6)
    brass = mat('brass', (.53, .36, .15), .32, 1.0)
    glaze = mat('glaze', (.68, .47, .45), .16)
    glass = mat('glass', (.92, .93, .95), .02, trans=1.0, ior=1.45)
    pane = mat('pane', (1, 1, 1), .03, trans=1.0, ior=1.01)
    tea = mat('tea', (.16, .055, .012), .05)
    wax = mat('wax', (.76, .66, .5), .45)
    wax.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = .5
    wax.node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value = .02
    flame = mat('flame', (0, 0, 0), 1, emit=(1.0, .5, .13), emit_s=14)
    petal = mat('petal', (.78, .52, .53), .6, sheen=.4)
    petal2 = mat('petal2', (.8, .72, .62), .6, sheen=.4)
    stem = mat('stem', (.09, .13, .045), .65)

    init_books()
    log('books ready', len(BOOKS))
    WALL = 4.7

    box((7.6, 9, .1), (0, 1.6, -.05), floor, 0)
    box((7.6, 9, .1), (0, 1.6, 5.25), plaster, 0)
    box((.2, 9, 5.2), (-3.75, 1.6, 2.6), plaster, 0)
    box((.2, 9, 5.2), (3.75, 1.6, 2.6), plaster, 0)
    box((7.6, .2, 5.2), (0, -2.9, 2.6), plaster, 0)
    for y in (-.4, 1.7, 3.7):
        box((7.5, .2, .22), (0, y, 5.1), trim, .02)
    window_wall(WALL, trim, plaster, pane)

    # shelves: unequal on the two sides on purpose
    bookcase(-3.55, -2.07, WALL - .2, 3.85, wood)
    bookcase(2.07, 3.55, WALL - .2, 3.3, wood)
    bookcase(.2, 4.5, -3.45, 3.9, wood, 'y', math.pi / 2)
    bookcase(1.55, 4.5, 3.45, 3.0, wood, 'y', -math.pi / 2)
    log('shelves ready')

    # rug, lying a little askew
    box((3.1, 2.1, .012), (.25, 2.9, .006), rug_edge, .004, rz=.07)
    box((2.86, 1.86, .006), (.25, 2.9, .014), rug, .002, rz=.07)

    # reading corner
    chair = place('ArmChair_01', (.62, 3.45, .02), rz=-.42, scale=1.05)
    upholster(chair, (1.0, .52, .55))
    place('throw_pillows_01', (.66, 3.47, .52), rz=-.42, scale=.46, tint=(.5, .55, 1.15), parts=['01'])
    place('side_table_tall_01', (1.5, 3.55, .018), rz=.3, scale=.85)
    place('vintage_oil_lamp', (1.5, 3.55, .665), scale=.62)
    light('POINT', (1.5, 3.55, 1.04), (1.0, .56, .27), 26, .06)
    place('vintage_grandfather_clock_01', (-1.98, 4.25, 0), rz=.22)
    place('potted_plant_01', (2.15, 3.95, 0), rz=2.1, scale=1.1)
    place('potted_plant_02', (-1.15, 4.15, 0), rz=.7, scale=.85)
    place('potted_plant_04', (.12, 4.68, .62), rz=1.1)
    place('wooden_ladder_02', (-3.05, 2.35, 0), rz=math.pi / 2 + .1, scale=1.25)
    for i, (x, z) in enumerate(((-.72, 0), )):
        for k in range(6):
            book((x + rnd.uniform(-.03, .03) + .13, 3.9 + rnd.uniform(-.02, .02), .02 + k * .04 + .019), .038, .27 - k * .012, .19,
                 flat=True, rz=rnd.uniform(-.18, .18))

    # chandelier, off centre and mostly out of frame
    place('Chandelier_01', (-.55, 3.1, 4.75), scale=1.1)
    light('POINT', (-.55, 3.1, 3.9), (1.0, .66, .4), 38, .25)

    # ---- the reading table in front of the viewer
    TOP = .76
    box((2.3, .86, .055), (0, .93, TOP - .028), desk, .012)
    box((2.12, .72, .09), (0, .95, TOP - .1), trim, .008)
    for x in (-1.02, 1.02):
        for y in (.62, 1.27):
            box((.075, .075, TOP - .055), (x, y, (TOP - .055) / 2), trim, .016)

    notebook((.03, .84, TOP), -.06, paper, ink, leather, brass)
    pen = mat('pen', (.045, .022, .02), .22)
    tube([(.23, .74, TOP + .027), (.28, .87, TOP + .027)], .0055, pen)
    tube([(.23, .74, TOP + .027), (.222, .719, TOP + .027)], .003, brass)

    lamp = place('desk_lamp_arm_01', (-.8, 1.12, TOP + .086), rz=1.0, scale=.82)
    for o in lamp.children:
        for slot in o.material_slots:
            slot.link = 'OBJECT'
            slot.material = brass
    light('POINT', (-.62, .98, TOP + .46), (1.0, .62, .32), 7, .045)
    light('AREA', (-.6, .93, TOP + .5), (1.0, .66, .36), 6, .16, rot=(0, math.radians(28), 0))

    up = 0.0
    for t, length, a in ((.05, .27, .12), (.038, .25, -.07), (.044, .22, .2)):
        o = book((-.66 + length / 2, .93, TOP + up + t / 2), t, length, .17, flat=True, rz=a)
        up += t
    place('round_spectacles', (-.55, .93, TOP + up + .019), rz=.6)

    # mug of tea on a leather coaster
    mx, my = -.34, .98
    lathe([(0, 0), (.056, 0), (.058, .005), (0, .006)], (mx, my, TOP), leather)
    lathe([(0, .008), (.03, .008), (.037, .014), (.042, .09), (.0425, .098), (.0395, .098), (.038, .088), (.033, .022), (0, .02)],
          (mx, my, TOP), glaze)
    lathe([(0, .08), (.0375, .08)], (mx, my, TOP), tea)
    tube([(mx + .039, my, TOP + .08), (mx + .068, my, TOP + .068), (mx + .063, my, TOP + .04), (mx + .037, my, TOP + .031)], .0062, glaze)

    # candle in a glass
    cx, cy = .5, .88
    lathe([(0, 0), (.048, 0), (.052, .01), (.052, .088), (.0512, .09), (.0505, .088), (.05, .012), (0, .009)], (cx, cy, TOP), pane)
    lathe([(0, .011), (.04, .011), (.041, .055), (.033, .058), (0, .052)], (cx, cy, TOP), wax)
    tube([(cx, cy, TOP + .052), (cx + .001, cy, TOP + .066)], .0011, ink)
    lathe([(0, 0), (.0055, .006), (.0058, .012), (.0034, .022), (0, .036)], (cx, cy, TOP + .063), flame, 24)
    light('POINT', (cx, cy, TOP + .084), (1.0, .5, .2), 2.2, .012)

    # a small, loose bunch of flowers
    vx, vy = -.52, 1.2
    lathe([(0, 0), (.04, 0), (.056, .045), (.046, .11), (.027, .14), (.031, .16), (.028, .16), (.024, .14), (.042, .11),
           (.051, .045), (.037, .007), (0, .007)], (vx, vy, TOP), glass)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
    bud = bpy.data.meshes.new('bud')
    bm.to_mesh(bud)
    bm.free()
    for i in range(26):
        ex, ey = rnd.gauss(0, .06), rnd.gauss(0, .045)
        ez = TOP + rnd.uniform(.22, .37) - abs(ex) * .4
        tube([(vx + ex * .08, vy + ey * .08, TOP + .015), (vx + ex * .25, vy + ey * .25, TOP + .15), (vx + ex, vy + ey, ez)], .0012, stem)
        pm = petal if rnd.random() < .45 else petal2
        for _ in range(rnd.randint(5, 11)):
            me = bud.copy()
            me.materials.append(pm)
            o = link(bpy.data.objects.new('bloom', me))
            o.location = (vx + ex + rnd.gauss(0, .012), vy + ey + rnd.gauss(0, .012), ez + rnd.gauss(0, .009))
            o.scale = (rnd.uniform(.0045, .0085),) * 2 + (rnd.uniform(.003, .006),)

    place('tea_set_01', (.86, 1.08, TOP), rz=-.5, parts=['teapot'], tint=(.5, .8, 1.0)).location.x += .3
    place('brass_candleholders', (1.2, 1.2, TOP), scale=.8, parts=['holder_01'])
    for k, (dx, a) in enumerate(((0, .5), (.012, .38), (-.008, .62))):
        box((.15, .105, .0016), (.7 + dx, .97, TOP + .001 + k * .0017), paper, .0004, rz=a)
    log('table ready')

    # ---- sky outside, and the light it throws in
    world = bpy.data.worlds.new('sky')
    sc.world = world
    world.use_nodes = True
    nt = world.node_tree
    env, mp, tc = nt.nodes.new('ShaderNodeTexEnvironment'), nt.nodes.new('ShaderNodeMapping'), nt.nodes.new('ShaderNodeTexCoord')
    env.image = bpy.data.images.load(os.path.join(ASSETS, 'hdri', 'garden_nook.hdr'))
    mp.inputs['Rotation'].default_value = (math.radians(-3), 0, math.radians(100))
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
    bg = nt.nodes['Background']
    nt.links.new(env.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = .62
    dusk = nt.nodes.new('ShaderNodeMix')
    dusk.data_type, dusk.blend_type = 'RGBA', 'MULTIPLY'
    dusk.inputs['Factor'].default_value = 1
    nt.links.new(env.outputs['Color'], dusk.inputs[6])
    dusk.inputs[7].default_value = (.95, .62, .86, 1)
    nt.links.new(dusk.outputs[2], bg.inputs['Color'])
    for x in (-1.28, 0, 1.28):
        light('AREA', (x, WALL - .12, 2.1), (.74, .62, .95), 36, 1.0, rot=(math.radians(-90), 0, 0), size_y=2.6)
    light('AREA', (.9, -1.6, 2.5), (1.0, .78, .66), 55, 2.2, rot=(math.radians(68), 0, math.radians(22)))
    light('POINT', (-2.4, 1.6, 2.5), (1.0, .6, .34), 48, .12)
    light('POINT', (2.5, 2.9, 2.35), (1.0, .64, .4), 40, .12)
    light('POINT', (-2.2, 3.7, 2.7), (1.0, .62, .36), 24, .1)
    light('POINT', (2.3, 4.0, 2.4), (1.0, .62, .36), 20, .1)

    # ---- camera: seated at the table
    cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam')))
    cam.location = (.02, -.36, 1.5)
    cam.rotation_euler = (math.pi / 2, 0, 0)
    cam.data.lens = 21.5
    cam.data.shift_y = -.118
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = 2.0
    cam.data.dof.aperture_fstop = 2.8
    sc.camera = cam

    # ---- render
    sc.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == 'OPTIX'
    c = sc.cycles
    c.device = 'GPU'
    c.samples = 48 if DRAFT else 384
    c.use_adaptive_sampling = True
    c.use_denoising = True
    c.denoiser = 'OPENIMAGEDENOISE'
    c.sample_clamp_indirect = 6
    sc.render.resolution_x, sc.render.resolution_y = (960, 540) if DRAFT else (1920, 1080)
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Medium High Contrast'
    sc.view_settings.exposure = .45
    sc.render.image_settings.file_format = 'PNG'
    sc.render.filepath = OUT
    log('rendering', len(sc.collection.objects), 'objects')
    bpy.ops.render.render(write_still=True)
    log('done')


try:
    build()
except Exception:
    log(traceback.format_exc())
LOG.close()
