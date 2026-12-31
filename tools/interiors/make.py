"""blender --background --python make.py -- <café> <work folder> <step ...>
build   model the room, throw away what can never be seen, lay it out flat for painting
guide   light it and photograph it from every painting position
stand   photograph it all round from the entrance and from every seat
bake    light it for real into the texture, by day and by lamplight"""
import sys, os, json, time, traceback, importlib
ARG = sys.argv[sys.argv.index('--') + 1:]; NAME, OUT, STEPS = ARG[0], ARG[1], ARG[2:]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.makedirs(OUT, exist_ok=True)
LOG = open(os.path.join(OUT, 'log.txt'), 'a', encoding='utf8')
def log(*a): print(*a, file=LOG, flush=True)
import bpy, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
import kit; kit.LETTERS.clear(); cafe = importlib.import_module(NAME); T0 = time.time()
P = lambda f: os.path.join(OUT, f)
LAYERS = ('shell', 'stuff')

def hexlin(c): return [(q / 12.92 if q <= .04045 else ((q + .055) / 1.055) ** 2.4) for q in (int(c[i:i + 2], 16) / 255 for i in (1, 3, 5))]
def build():
    bpy.ops.wm.read_factory_settings(use_empty=True); kit.MATS.clear(); cafe.build()
    obs = [o for o in bpy.data.objects if o.type == 'MESH']; log(NAME, len(obs), 'pieces', len(kit.SPRIGS), 'sprigs', round(time.time() - T0), 's')
    groups = {L: [o for o in obs if o['layer'] == L] for L in LAYERS}   # sorted before joining: joining deletes the pieces
    for L in LAYERS:
        g = groups[L]
        for o in g:
            me = o.data; a = me.attributes.new('seat', 'INT', 'FACE'); a.data.foreach_set('value', [o['seat']] * len(me.polygons)); a = me.attributes.new('dens', 'FLOAT', 'FACE'); a.data.foreach_set('value', [o['dens']] * len(me.polygons))
        with bpy.context.temp_override(active_object=g[0], selected_editable_objects=g, selected_objects=g): bpy.ops.object.join()
        g[0].name = L
    # what nobody can ever see goes
    trees = []; pts = []
    for x0, x1, y0, y1 in cafe.BOUNDS:
        for i in range(5):
            for j in range(4): pts += [Vector((x0 + (x1 - x0) * i / 4, y0 + (y1 - y0) * j / 3, z)) for z in ((1.0, 1.7) if (i + j) % 2 else (1.35,))]
    vs, fs, off = [], [], 0
    for L in LAYERS:
        me = bpy.data.objects[L].data; vs += [v.co.copy() for v in me.vertices]; fs += [[i + off for i in p.vertices] for p in me.polygons]; off += len(me.vertices)
    tree = BVHTree.FromPolygons(vs, fs)
    import bmesh, random; R = random.Random(1)
    for L in LAYERS:
        me = bpy.data.objects[L].data; bm = bmesh.new(); bm.from_mesh(me); dead = []; tot = len(bm.faces); dens = bm.faces.layers.float['dens']
        for f in bm.faces:
            c = f.calc_center_median(); n = f.normal; seen = False; big = f.calc_area() > .003; tests = [c] + ([c.lerp(v.co, t) for v in f.verts for t in (.45, .85)] if big else [])
            if f.calc_area() > .06:   # a wide wall or floor: look all over it, it is mostly behind things
                v = [q.co for q in f.verts]
                for k in range(90): a = R.choice(range(len(v) - 1)); s, t = R.random(), R.random(); s, t = (1 - s, 1 - t) if s + t > 1 else (s, t); tests.append(v[0] + (v[a] - v[0]) * s + (v[a + 1] - v[0]) * t)
            for q in tests:
                q = q + n * .002
                for p in pts:
                    d = p - q
                    if d.dot(n) <= 0: continue
                    l = d.length; h = tree.ray_cast(q, d / l, l)
                    if h[0] is None: seen = True; break
                if seen: break
            if not seen and abs(f[dens] - .99) > .001 and f.calc_area() < 3 and max(e.calc_length() for e in f.edges) < .5: dead.append(f)   # a long sliver of wall is easily missed, and leaves a slit
        bmesh.ops.delete(bm, geom=dead, context='FACES'); bm.to_mesh(me); bm.free(); log(L, tot, '->', len(me.polygons), 'faces', round(time.time() - T0), 's')
        o = bpy.data.objects[L]; bpy.context.view_layer.objects.active = o; o.select_set(True); me.uv_layers.new(name='UV')
        with bpy.context.temp_override(active_object=o, object=o, selected_objects=[o], selected_editable_objects=[o]):
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.1, island_margin=0, scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True, rotate_method='CARDINAL', margin_method='FRACTION', margin=.0007, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
        o.select_set(False); log(L, 'laid out', round(time.time() - T0), 's')
        me.calc_loop_triangles(); t = len(me.loop_triangles); lt = np.empty(t * 3, 'i4'); me.loop_triangles.foreach_get('loops', lt); lv = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', lv); co = np.empty(len(me.vertices) * 3, 'f4'); me.vertices.foreach_get('co', co); uv = np.empty(len(me.loops) * 2, 'f4'); me.uv_layers[0].data.foreach_get('uv', uv)
        tp = np.empty(t, 'i4'); me.loop_triangles.foreach_get('polygon_index', tp); se = np.empty(len(me.polygons), 'i4'); me.attributes['seat'].data.foreach_get('value', se); nr = np.empty(len(me.loops) * 3, 'f4'); me.corner_normals.foreach_get('vector', nr)
        np.savez(P(L + '.npz'), co=co.reshape(-1, 3), tri=lt.reshape(-1, 3), lv=lv, uv=uv.reshape(-1, 2), seat=se[tp], nrm=nr.reshape(-1, 3))
    json.dump(cafe.VIEWS, open(P('views.json'), 'w')); json.dump(kit.LETTERS, open(P('letters.json'), 'w'))
    json.dump(dict(sprigs=kit.SPRIGS, lights=kit.LIGHTS, glass=kit.GLASS, steam=kit.STEAM, arrive=cafe.ARRIVE, seats=cafe.SEATS, door=getattr(cafe, 'DOOR', None), sun=(cafe.SUN or {}).get('dir')), open(P('things.json'), 'w'))
    bpy.ops.wm.save_as_mainfile(filepath=P('room.blend'))

def light(day=True, lamps=True):
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
    sc = bpy.context.scene; w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = hexlin(cafe.SKY[0]) + [1]; b.inputs[1].default_value = cafe.SKY[1] if day else 0
    def lamp(kind, **k):
        l = bpy.data.lights.new(kind, kind); o = bpy.data.objects.new(kind, l); bpy.context.collection.objects.link(o)
        for a, v in k.items(): setattr(l, a, v)
        return o
    if day:
        if cafe.SUN: o = lamp('SUN', energy=cafe.SUN['power'], color=hexlin(cafe.SUN['color']), angle=np.radians(cafe.SUN['angle'])); o.rotation_euler = Vector(cafe.SUN['dir']).to_track_quat('-Z', 'Y').to_euler()
        x0, x1, y0, y1 = cafe.BOUNDS[0]; o = lamp('AREA', shape='RECTANGLE', size=x1 - x0, size_y=y1 - y0, energy=cafe.FILL, color=hexlin('#fff8ee')); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, cafe.H - .35); o.visible_camera = False
    if lamps:
        for p, c, k, r in json.load(open(P('things.json')))['lights']: o = lamp('POINT', energy=(getattr(cafe, 'LAMPS', 9) if day else 26) * k, color=hexlin(c), shadow_soft_size=r); o.location = p
    for m in bpy.data.materials:
        e = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        if 'g' not in m: m['g'] = e.default_value
        e.default_value = m['g']
def cycles(spp):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type == 'OPTIX'
    c = sc.cycles; c.device = 'GPU'; c.samples = spp; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.diffuse_bounces = 4; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = getattr(cafe, 'EXPOSURE', 0); return sc
def camera(v, w, h):
    sc = bpy.context.scene; o = bpy.data.objects.get('cam')
    if not o: o = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(o)
    sc.camera = o; o.location = v['eye']; o.rotation_euler = (Vector(v['look']) - Vector(v['eye'])).to_track_quat('-Z', 'Y').to_euler(); o.data.sensor_fit = 'VERTICAL'; o.data.angle = np.radians(v['fov']); o.data.clip_start = .03; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100
def guide():
    bpy.ops.wm.open_mainfile(filepath=P('room.blend')); light(); sc = cycles(48); os.makedirs(P('guide'), exist_ok=True); vl = sc.view_layers[0]; vl.use_pass_z = True; sc.use_nodes = True; nt = sc.node_tree; nt.nodes.clear(); rl = nt.nodes.new('CompositorNodeRLayers'); fo = nt.nodes.new('CompositorNodeOutputFile'); fo.base_path = P('guide'); fo.format.file_format = 'OPEN_EXR'; fo.format.color_depth = '32'; fo.format.color_mode = 'RGB'; nt.links.new(rl.outputs['Depth'], fo.inputs[0]); co = nt.nodes.new('CompositorNodeComposite'); nt.links.new(rl.outputs['Image'], co.inputs[0])
    only = [int(s[1:]) for s in STEPS if s[0] == '#']
    for i, v in enumerate(cafe.VIEWS):
        if only and i not in only: continue
        camera(v, 1536, 1024)
        for L in LAYERS if i < 4 else LAYERS[1:]: # the room is photographed without its furniture, but keeps the furniture's shadows
            bpy.data.objects['stuff'].visible_camera = L == 'stuff'; fo.file_slots[0].path = f'{L}{i}_z'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = P(f'guide/{L}{i}.png'); bpy.ops.render.render(write_still=True); log('guide', L, i, round(time.time() - T0), 's')
def stand_views():
    """all round from every place where somebody stands or sits: straight ahead first, then in steps to the left"""
    out = []
    for n, s in enumerate([cafe.ARRIVE] + cafe.SEATS):
        e = Vector(s['eye']); d = Vector(s['look']) - e; yaw = np.arctan2(d.y, d.x); pitch = np.arctan2(d.z, np.hypot(d.x, d.y))
        for k in range(5):
            a = yaw + k * 2 * np.pi / 5; p = pitch if k == 0 else np.radians(-6); out.append(dict(stand=n, k=k, eye=list(e), look=[e.x + float(np.cos(a) * np.cos(p)), e.y + float(np.sin(a) * np.cos(p)), e.z + float(np.sin(p))], fov=(62 if n == 0 else s['fov'] + 10) if k == 0 else 70, size=([1408, 768] if n == 0 else [1344, 832]) if k == 0 else [1248, 832]))
        for k, p in ((5, 42), (6, -50)):   # the ceiling, and the floor in front
            p = np.radians(p); out.append(dict(stand=n, k=k, eye=list(e), look=[e.x + float(np.cos(yaw) * np.cos(p)), e.y + float(np.sin(yaw) * np.cos(p)), e.z + float(np.sin(p))], fov=76, size=[1248, 832]))
    return out
def stand():
    """photograph what is seen from every seat, with everything in place"""
    bpy.ops.wm.open_mainfile(filepath=P('room.blend')); light(); sc = cycles(64); os.makedirs(P('stand'), exist_ok=True); vs = stand_views(); json.dump(vs, open(P('stand/views.json'), 'w')); vl = sc.view_layers[0]; vl.use_pass_z = True; sc.use_nodes = True; nt = sc.node_tree; nt.nodes.clear(); rl = nt.nodes.new('CompositorNodeRLayers'); fo = nt.nodes.new('CompositorNodeOutputFile'); fo.base_path = P('stand'); fo.format.file_format = 'OPEN_EXR'; fo.format.color_depth = '32'; fo.format.color_mode = 'RGB'; nt.links.new(rl.outputs['Depth'], fo.inputs[0]); co = nt.nodes.new('CompositorNodeComposite'); nt.links.new(rl.outputs['Image'], co.inputs[0])
    only = [s[1:] for s in STEPS if s[0] == '#']
    for v in vs:
        n = f"s{v['stand']}{v['k']}"
        if only and n[1:] not in only: continue
        camera(v, *v['size']); fo.file_slots[0].path = n + '_z'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = P(f'stand/{n}.png'); bpy.ops.render.render(write_still=True); log('stand', n, round(time.time() - T0), 's')
def peek():
    """quick small pictures from every painting position, on the processor, to check the layout"""
    bpy.ops.wm.open_mainfile(filepath=P('room.blend')); light(); sc = cycles(10); sc.cycles.device = 'CPU'; os.makedirs(P('peek'), exist_ok=True); sc.cycles.max_bounces = 3; sc.render.threads_mode = 'FIXED'; sc.render.threads = 8
    only = [int(s[1:]) for s in STEPS if s[0] == '#']
    for i, v in enumerate(cafe.VIEWS):
        if only and i not in only: continue
        camera(v, 600, 400); sc.render.filepath = P(f'peek/{i:02d}.png'); bpy.ops.render.render(write_still=True); log('peek', i, round(time.time() - T0), 's')
def dusk(): bake(('lamp', False, 1024), spp=400)   # lamplight again, by itself, with less grain
def scout():
    """the same views, small and quick, on the processor: enough to describe them by while the graphics card is busy"""
    bpy.ops.wm.open_mainfile(filepath=P('room.blend')); light(); sc = cycles(8); sc.cycles.device = 'CPU'; sc.cycles.max_bounces = 3; sc.render.threads_mode = 'FIXED'; sc.render.threads = 10; os.makedirs(P('scout'), exist_ok=True); sc.render.image_settings.file_format = 'PNG'
    for v in stand_views(): n = f"s{v['stand']}{v['k']}"; camera(v, 468, 312); sc.render.filepath = P(f'scout/{n}.png'); bpy.ops.render.render(write_still=True); log('scout', n, round(time.time() - T0), 's')
def bake(*only, spp=32):
    bpy.ops.wm.open_mainfile(filepath=P('room.blend')); sc = cycles(spp); size = 2048
    def into(o, name, n, fl):
        im = bpy.data.images.new(name, n, n, float_buffer=fl, alpha=False); im.colorspace_settings.name = 'Non-Color' if fl else 'sRGB'
        for s in o.material_slots: t = s.material.node_tree; k = t.nodes.get('bk') or t.nodes.new('ShaderNodeTexImage'); k.name = 'bk'; k.image = im; t.nodes.active = k
        return im
    for L in LAYERS:
        o = bpy.data.objects[L]; bpy.context.view_layer.objects.active = o; [q.select_set(q == o) for q in bpy.data.objects]
        for what, day, n in only or (('day', True, size), ('lamp', False, 1024)):
            if not day: sc.cycles.samples = 400
            light(day); im = into(o, what, n, False); sc.render.bake.margin = 6; sc.render.bake.use_clear = True
            if day: bpy.ops.object.bake(type='COMBINED')
            else: sc.render.bake.use_pass_direct = sc.render.bake.use_pass_indirect = True; sc.render.bake.use_pass_color = False; bpy.ops.object.bake(type='DIFFUSE')
            im.filepath_raw = P(f'{L}_{what}.png'); im.file_format = 'PNG'; im.save()
            if not day: im = into(o, 'glow', n, False); sc.cycles.samples = 8; bpy.ops.object.bake(type='EMIT'); im.filepath_raw = P(f'{L}_glow.png'); im.file_format = 'PNG'; im.save()   # shades and flames shine by themselves
            log('bake', L, what, round(time.time() - T0), 's')
try:
    for s in STEPS:
        if s in ('build', 'peek', 'guide', 'stand', 'bake', 'dusk', 'scout'): globals()[s]()
    log('done', STEPS, round(time.time() - T0), 's')
except Exception: log('FAILED', traceback.format_exc())
