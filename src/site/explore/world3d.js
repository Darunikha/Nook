/* The world as a miniature on a table.

   The ground is a real relief model: country outlines cut out and raised (cliffs), hills pushed up from a height map, and a
   painted sheet laid over the top (tools/illustrations/world). Trees, landmarks and boats are painted cut-outs that stand on it
   and turn to face you, like the pieces of a paper theatre. Café pins are ordinary buttons laid over the canvas, so they can be
   reached with a keyboard and read aloud. */
import { Scene, PerspectiveCamera, WebGLRenderer, ShaderMaterial, BufferGeometry, BufferAttribute, PlaneGeometry, Mesh, LineSegments, Texture, DataTexture, RedFormat, NearestFilter, LinearFilter, LinearMipmapLinearFilter, NoColorSpace, LinearSRGBColorSpace, Vector2, Vector3, Vector4, DoubleSide } from 'three';
import world from '../data/world.json';
import scenery from '../data/scenery.json';
import atlas from '../data/scenery-atlas.json';

const files = import.meta.glob('../../art/world/*.{webp,png}', { eager: true, query: '?url', import: 'default' });
const url = (name) => files[`../../art/world/${name}`];

const RAD = Math.PI / 180, U = 20 / 360, TOP = .34, FOV = 30, CLOUDS = 5;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t;

/** Where a place is on the table: x to the right, z toward you. The same sum is in tools/illustrations/world/1_land.py. */
export function locate(lat, lng) {
  const y = 1.25 * Math.log(Math.tan(Math.PI / 4 + lat * .8 * RAD / 2)) / RAD;
  return { x: (lng - (world.lon0 + world.lon1) / 2) * U, z: ((world.yTop + world.yFoot) / 2 - y) * U };
}
export const countryByName = new Map(world.countries.map((c) => [c.name, c]));
const countryById = new Map(world.countries.map((c) => [c.id, c]));
export const CONTINENT_VIEWS = { Europe: [54, 14, 8], Asia: [34, 92, 13], Africa: [3, 19, 11.5], 'North America': [45, -98, 13], 'South America': [-20, -60, 11.5], Oceania: [-27, 146, 9.5] };

const load = async (name) => { const img = new Image(); img.src = url(name); await img.decode(); return img; };
function pixels(img, w = img.width, h = img.height) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingEnabled = false; x.drawImage(img, 0, 0, w, h);
  const px = x.getImageData(0, 0, w, h).data, one = new Uint8Array(w * h);
  for (let i = 0; i < one.length; i++) one[i] = px[i * 4];
  return { w, h, data: one };
}

const COMMON = `
  uniform float time; uniform vec4 clouds[${CLOUDS}];
  float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float noise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
  // the shadow of each cloud slides over whatever is below it
  float overcast(vec2 p) { float s = 0.; for (int i = 0; i < ${CLOUDS}; i++) { vec2 d = (p - clouds[i].xy) / vec2(clouds[i].z, clouds[i].z * .5); s += exp(-dot(d, d) * 2.2) * clouds[i].w; } return 1. - min(s, 1.) * .2; }`;
const GROUND = 'varying vec2 vUv; varying vec3 at; void main() { vUv = uv; at = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }';
const SEA = `${COMMON} uniform sampler2D map, shore; varying vec2 vUv; varying vec3 at;
  void main() {
    vec2 sway = vec2(noise(at.xz * 2.2 + time * .16), noise(at.xz * 2.2 + 40. - time * .13)) - .5;
    vec4 c = texture2D(map, vUv + sway * .0022);
    float d = texture2D(shore, vUv + sway * .003).r, broken = noise(at.xz * 7. + 3.);
    float wave = smoothstep(.86, 1., sin(d * 15. - time * .75 + broken * 2.6)) * smoothstep(.02, .1, d) * (1. - smoothstep(.35, .95, d)) * smoothstep(.3, .62, broken);
    float glint = smoothstep(.72, .95, noise(at.xz * vec2(3., 9.) + vec2(time * .12, time * .05))) * .07;
    vec3 rgb = mix(c.rgb, vec3(.98, .95, .89), wave * .55 + glint) * overcast(at.xz);
    gl_FragColor = vec4(rgb, c.a);
  }`;
const LAND = `${COMMON} uniform sampler2D map, ids; uniform vec2 px; uniform float chosen, hovered, choice, dim; varying vec2 vUv; varying vec3 at;
  float is(vec2 p, float id) { return 1. - step(.5, abs(floor(texture2D(ids, vec2(p.x, 1. - p.y)).r * 255. + .5) - id)); }
  float blend(vec2 p, float id) { vec2 t = p / px - .5, f = fract(t), b = (floor(t) + .5) * px; return mix(mix(is(b, id), is(b + vec2(px.x, 0.), id), f.x), mix(is(b + vec2(0., px.y), id), is(b + px, id), f.x), f.y); }
  float soft(vec2 p, float id) { vec2 e = px * 1.1; return smoothstep(.36, .64, (blend(p + e, id) + blend(p - e, id) + blend(p + vec2(e.x, -e.y), id) + blend(p + vec2(-e.x, e.y), id)) * .25); }
  void main() {
    vec4 c = texture2D(map, vUv);
    if (c.a < .25) discard;
    vec3 rgb = c.rgb * overcast(at.xz);
    if (hovered > .5) rgb = mix(rgb, rgb * 1.02 + vec3(.075, .06, .03), soft(vUv, hovered));
    if (chosen > .5) {
      float inside = soft(vUv, chosen); vec2 e = px * 2.6;
      float ring = inside * (1. - blend(vUv + vec2(e.x, 0.), chosen) * blend(vUv - vec2(e.x, 0.), chosen) * blend(vUv + vec2(0., e.y), chosen) * blend(vUv - vec2(0., e.y), chosen));
      vec3 lit = rgb * 1.03 + vec3(.09, .06, .02), rest = mix(rgb, vec3(.93, .88, .78), .34);
      rgb = mix(rgb, mix(rest, lit, inside), choice); rgb = mix(rgb, vec3(.66, .33, .24), ring * .85 * choice);
    }
    gl_FragColor = vec4(rgb, smoothstep(.3, .7, c.a));
  }`;
/* cliffs: rough columns of rock with a pen line between them, grass at the lip and a wet, darker foot */
const CLIFF_VERTEX = 'attribute float light; varying vec2 vUv; varying float vLight; varying vec3 at; void main() { vUv = uv; vLight = light; at = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }';
const CLIFF = `${COMMON} varying vec2 vUv; varying float vLight; varying vec3 at;
  void main() {
    float x = vUv.x * 8.5 + noise(vec2(vUv.x * 5., 1.)) * 1.6, col = floor(x), f = fract(x), y = vUv.y, tone = hash(vec2(col, 3.));
    vec3 rgb = mix(vec3(.60, .44, .31), vec3(.80, .62, .44), tone * .55 + y * .5);
    rgb *= .92 + .16 * noise(vec2(vUv.x * 40., y * 5.)); rgb *= mix(.8, 1.06, smoothstep(0., .55, f)) * vLight;
    float aa = fwidth(x) * .8, crack = 1. - smoothstep(.05, .05 + aa + .03, min(f, 1. - f)); crack *= smoothstep(.0, .2, y + hash(vec2(col, 9.)) * .5 - .1);
    float ledge = 1. - smoothstep(.0, .05, abs(y - .3 - tone * .4)); 
    rgb = mix(rgb, vec3(.30, .21, .15), max(crack * .62, ledge * .28) * (1. - smoothstep(.35, .9, aa)));
    float lip = smoothstep(.80 + .1 * tone, .86 + .1 * tone, y); rgb = mix(rgb, vec3(.66, .62, .37) * (vLight * .5 + .5), lip * .8);
    rgb = mix(rgb, vec3(.36, .33, .30), (1. - smoothstep(.0, .2, y)) * .55);
    gl_FragColor = vec4(rgb * overcast(at.xz), 1.);
  }`;
const STANDEE_VERTEX = `attribute vec2 corner, sway; uniform float time, still, grow; varying vec2 vUv; varying vec2 ground;
  void main() { vUv = uv; ground = position.xz; vec4 p = modelViewMatrix * vec4(position, 1.); float lift = corner.y;
    p.xy += corner * grow; p.x += lift * lift * sway.x * (sin(time * 1.15 + sway.y) + .45 * sin(time * 2.3 + sway.y * 1.7)) * still;
    p.z += .06; gl_Position = projectionMatrix * p; }`;
const STANDEE = `${COMMON} uniform sampler2D map; varying vec2 vUv; varying vec2 ground; void main() { vec4 c = texture2D(map, vUv); if (c.a < .06) discard; gl_FragColor = vec4(c.rgb * mix(1., overcast(ground), .7), c.a); }`;
const MOVER_VERTEX = `uniform vec4 frame; uniform vec2 size, foot; uniform float turn, flip, grow; varying vec2 vUv;
  void main() { vUv = frame.xy + vec2(uv.x, uv.y) * frame.zw; vec4 p = modelViewMatrix * vec4(0., 0., 0., 1.); vec2 o = vec2((uv.x - foot.x) * flip, uv.y - foot.y) * size * grow; p.xy += mat2(cos(turn), sin(turn), -sin(turn), cos(turn)) * o; gl_Position = projectionMatrix * p; }`;
const MOVER = 'uniform sampler2D map; uniform float fade; varying vec2 vUv; void main() { vec4 c = texture2D(map, vUv); c.a *= fade; if (c.a < .01) discard; gl_FragColor = c; }';

/**
 * Build the world inside `stage`. Resolves once the first frame is drawn; rejects if this device can't.
 * on: { country(name | null), hover(name | null, x, y), cafe(slug), preview(cafe | null, el), group(cafes) }
 */
export async function createWorld(stage, { on, still = false, signal }) {
  const canvas = document.createElement('canvas');
  canvas.tabIndex = 0; canvas.setAttribute('role', 'application');
  canvas.setAttribute('aria-label', 'The world map. Arrow keys turn it, plus and minus move closer and further away, and Escape goes back. Cafés are listed as buttons after the map.');
  const renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'low-power' }); // throws without WebGL
  renderer.outputColorSpace = LinearSRGBColorSpace; renderer.setClearColor(0, 0);
  const coarse = matchMedia('(pointer: coarse)').matches, big = !coarse && renderer.capabilities.maxTextureSize >= 4096, aniso = Math.min(coarse ? 4 : 8, renderer.capabilities.getMaxAnisotropy());
  let images;
  try { images = await Promise.all([load(`land-${big ? 4096 : 2048}.webp`), load('sea.webp'), load('shore.webp'), load('relief.webp'), load('countries.png'), load('scenery.webp')]); } catch (e) { renderer.dispose(); throw e; }
  if (signal?.aborted) { renderer.dispose(); throw new DOMException('left', 'AbortError'); }
  const [landImg, seaImg, shoreImg, reliefImg, idImg, sceneryImg] = images;

  const paint = (img, mip = true) => { const t = new Texture(img); t.colorSpace = NoColorSpace; t.generateMipmaps = mip; t.minFilter = mip ? LinearMipmapLinearFilter : LinearFilter; t.anisotropy = mip ? aniso : 1; t.needsUpdate = true; return t; };
  const ids = pixels(idImg, big ? 4096 : 2048, big ? idImg.height : idImg.height / 2), hills = pixels(reliefImg);
  const idMap = new DataTexture(ids.data, ids.w, ids.h, RedFormat); idMap.minFilter = idMap.magFilter = NearestFilter; idMap.unpackAlignment = 1; idMap.needsUpdate = true;
  const height = (x, z) => { // of the ground, anywhere on the table
    const u = clamp((x / world.width + .5) * hills.w - .5, 0, hills.w - 1.01), v = clamp((z / world.depth + .5) * hills.h - .5, 0, hills.h - 1.01), i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, g = (p, q) => hills.data[(j + q) * hills.w + i + p];
    return TOP + ((g(0, 0) * (1 - a) + g(1, 0) * a) * (1 - b) + (g(0, 1) * (1 - a) + g(1, 1) * a) * b) / 210 * .42;
  };
  const countryAt = (x, z) => { const i = Math.floor((x / world.width + .5) * ids.w), j = Math.floor((z / world.depth + .5) * ids.h); return i < 0 || j < 0 || i >= ids.w || j >= ids.h ? null : countryById.get(ids.data[j * ids.w + i]) || null; };

  const scene = new Scene(), camera = new PerspectiveCamera(FOV, 1, .5, 90), trash = [renderer, idMap];
  const time = { value: 0 }, cloudAt = { value: Array.from({ length: CLOUDS }, () => new Vector4(0, 0, 1, 0)) }, shared = { time, clouds: cloudAt }, grow = { value: 1 }; // the pieces shrink a little as you come close, so they never hide a small country
  const tex = { land: paint(landImg), sea: paint(seaImg), shore: paint(shoreImg, false), scenery: paint(sceneryImg) }; trash.push(...Object.values(tex));
  const add = (g, m, order, Kind = Mesh) => { const o = new Kind(g, m); o.renderOrder = order; o.frustumCulled = false; scene.add(o); trash.push(g, m); return o; };

  /* sea, cliffs, land */
  const seaG = new PlaneGeometry(world.width * 1.0, world.depth); seaG.rotateX(-Math.PI / 2);
  add(seaG, new ShaderMaterial({ vertexShader: GROUND, fragmentShader: SEA, transparent: true, depthWrite: false, uniforms: { ...shared, map: { value: tex.sea }, shore: { value: tex.shore } } }), 0);
  {
    const pos = [], uv = [], light = [], index = [];
    for (const ring of world.coast) {
      let run = 0; const n = ring.length / 2;
      for (let i = 0; i < n; i++) {
        const j = (i + 1) % n, x0 = ring[i * 2], z0 = ring[i * 2 + 1], x1 = ring[j * 2], z1 = ring[j * 2 + 1], len = Math.hypot(x1 - x0, z1 - z0), k = pos.length / 3;
        const nx = -(z1 - z0) / (len || 1), nz = (x1 - x0) / (len || 1), l = .93 + .13 * (nx * -.75 + nz * .5);
        pos.push(x0, 0, z0, x1, 0, z1, x0, TOP, z0, x1, TOP, z1); uv.push(run, 0, run + len, 0, run, 1, run + len, 1); light.push(l, l, l, l); index.push(k, k + 1, k + 2, k + 2, k + 1, k + 3); run += len;
      }
    }
    const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('uv', new BufferAttribute(new Float32Array(uv), 2)); g.setAttribute('light', new BufferAttribute(new Float32Array(light), 1)); g.setIndex(index);
    add(g, new ShaderMaterial({ vertexShader: CLIFF_VERTEX, fragmentShader: CLIFF, side: DoubleSide, uniforms: shared }), 1);
  }
  const landG = new PlaneGeometry(world.width, world.depth, coarse ? 220 : 340, coarse ? 108 : 168); landG.rotateX(-Math.PI / 2);
  { const p = landG.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, height(p.getX(i), p.getZ(i))); }
  const landU = { ...shared, map: { value: tex.land }, ids: { value: idMap }, px: { value: new Vector2(1 / ids.w, 1 / ids.h) }, chosen: { value: 0 }, hovered: { value: 0 }, choice: { value: 0 } };
  add(landG, new ShaderMaterial({ vertexShader: GROUND, fragmentShader: LAND, transparent: true, uniforms: landU }), 2);

  /* everything that stands on the land goes in one mesh, drawn back to front */
  const standing = scenery.standing.map(([kind, lng, lat, tall], i) => {
    const names = atlas.kinds[kind] || [kind], piece = atlas.pieces[names[i % names.length]], { x, z } = locate(lat, lng);
    return piece && { x, z, y: height(x, z) - .02, tall, wide: tall * piece[2] / piece[3], piece, tree: Boolean(atlas.kinds[kind]) };
  }).filter(Boolean);
  const standG = new BufferGeometry(), order = new Uint16Array(standing.length * 6);
  {
    const n = standing.length * 4, pos = new Float32Array(n * 3), uv = new Float32Array(n * 2), corner = new Float32Array(n * 2), sway = new Float32Array(n * 2);
    standing.forEach((s, i) => { const [u, v, w, h] = s.piece; [[-.5, 0], [.5, 0], [-.5, 1], [.5, 1]].forEach(([a, b], k) => { const q = i * 4 + k; pos.set([s.x, s.y, s.z], q * 3); uv.set([(u + (a + .5) * w) / atlas.size[0], 1 - (v + (1 - b) * h) / atlas.size[1]], q * 2); corner.set([a * s.wide, b * s.tall], q * 2); sway.set([s.tree ? .035 / s.tall : 0, i * 1.7], q * 2); }); });
    for (const [name, a, k] of [['position', pos, 3], ['uv', uv, 2], ['corner', corner, 2], ['sway', sway, 2]]) standG.setAttribute(name, new BufferAttribute(a, k));
    standG.setIndex(new BufferAttribute(order, 1));
  }
  add(standG, new ShaderMaterial({ vertexShader: STANDEE_VERTEX, fragmentShader: STANDEE, transparent: true, depthWrite: false, uniforms: { ...shared, map: { value: tex.scenery }, still: { value: still ? 0 : 1 }, grow } }), 3);
  let sorted = NaN;
  function sortStanding() {
    if (Math.abs(view.az - sorted) < .02) return;
    sorted = view.az; const s = Math.sin(view.az), c = Math.cos(view.az);
    standing.map((p, i) => [p.x * s + p.z * c, i]).sort((a, b) => a[0] - b[0]).forEach(([, i], k) => order.set([i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 2, i * 4 + 1, i * 4 + 3], k * 6));
    standG.index.needsUpdate = true;
  }

  /* boats, clouds, a balloon and an aeroplane */
  const quad = new PlaneGeometry(1, 1); trash.push(quad);
  function mover(name, tall, foot, layer, depthTest = true) {
    const [u, v, w, h] = atlas.pieces[name], uniforms = { map: { value: tex.scenery }, frame: { value: new Vector4(u / atlas.size[0], 1 - (v + h) / atlas.size[1], w / atlas.size[0], h / atlas.size[1]) }, size: { value: new Vector2(tall * w / h, tall) }, foot: { value: new Vector2(...foot) }, turn: { value: 0 }, flip: { value: 1 }, fade: { value: 1 }, grow };
    const m = add(quad, new ShaderMaterial({ vertexShader: MOVER_VERTEX, fragmentShader: MOVER, transparent: true, depthWrite: false, depthTest, uniforms }), layer); m.u = uniforms; return m;
  }
  const boats = scenery.boats.map(([name, lng, lat, tall, drift], i) => ({ m: mover(name, tall, [.5, .08], 2.5), ...locate(lat, lng), drift, i }));
  const clouds = scenery.clouds.map(([name, lng, lat, tall, up, speed]) => ({ m: mover(name, tall, [.5, .5], 6, false), ...locate(lat, lng), up, speed, tall }));
  const balloon = { m: mover('balloon', 1.25, [.5, 0], 7, false), ...locate(...scenery.balloon) };
  const from = locate(...scenery.flight[0]), to = locate(...scenery.flight[1]), plane = mover('plane', .62, [.5, .5], 7, false);
  const arc = (t, v = new Vector3()) => v.set(mix(from.x, to.x, t), 1.1 + Math.sin(t * Math.PI) * 1.1, mix(from.z, to.z, t) - Math.sin(t * Math.PI) * .9);
  {
    const pos = [], along = []; for (let i = 0; i < 46; i++) for (const t of [i / 46, (i + .55) / 46]) { pos.push(...arc(t)); along.push(t); }
    const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('along', new BufferAttribute(new Float32Array(along), 1));
    plane.trail = add(g, new ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, uniforms: { done: { value: 0 } }, vertexShader: 'attribute float along; varying float a; void main() { a = along; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: 'uniform float done; varying float a; void main() { if (a > done - .025) discard; gl_FragColor = vec4(.46, .34, .27, .75 * smoothstep(done - .75, done - .2, a) * (1. - smoothstep(1., 1.12, done))); }' }), 6.5, LineSegments);
  }
  const p0 = new Vector3(), p1 = new Vector3();
  function animate(t) {
    time.value = t; grow.value = clamp(.42 + view.d * .045, .5, 1);
    for (const b of boats) { const s = t * .05 * b.drift + b.i; b.m.position.set(b.x + Math.sin(s) * .5, Math.sin(t * .9 + b.i * 2) * .018 - .01, b.z + Math.cos(s * .7) * .16); b.m.u.turn.value = Math.sin(t * .8 + b.i) * .05; }
    const half = world.width / 2 + 1.6;
    clouds.forEach((c, i) => {
      const x = ((c.x + t * c.speed + half) % (half * 2) + half * 2) % (half * 2) - half, edge = clamp((half - Math.abs(x)) / 1.6, 0, 1), near = clamp((view.d - 5) / 5, 0, 1); // clouds part as you come down
      c.m.position.set(x, c.up + Math.sin(t * .2 + i) * .06, c.z); c.m.u.fade.value = edge * near * .94; cloudAt.value[i].set(x + .5, c.z + .55, c.tall * 1.5, edge);
    });
    balloon.m.position.set(balloon.x + Math.sin(t * .07) * .7, 1.3 + Math.sin(t * .35) * .12, balloon.z + Math.cos(t * .06) * .3); balloon.m.u.turn.value = Math.sin(t * .4) * .03; balloon.m.u.fade.value = clamp((view.d - 6) / 4, 0, 1);
    const f = still ? .62 : (t * .022 + .3) % 1.25; plane.trail.material.uniforms.done.value = f; plane.visible = f < 1; plane.trail.visible = view.d > 6;
    arc(f, plane.position); p0.copy(plane.position).project(camera); arc(f + .01, p1).project(camera);
    const dx = (p1.x - p0.x) * camera.aspect, dy = p1.y - p0.y; plane.u.flip.value = dx < 0 ? -1 : 1; plane.u.turn.value = Math.atan2(dy, Math.abs(dx)) * (dx < 0 ? -1 : 1) - .5 * (dx < 0 ? -1 : 1);
    plane.u.fade.value = clamp(Math.min(f, 1 - f) * 14, 0, 1) * clamp((view.d - 6) / 4, 0, 1);
  }

  /* the camera circles a point on the table */
  const view = { x: 0, z: 0, d: 20, az: 0, el: 56 * RAD, ox: 0, oy: 0 }, goal = { ...view }, spin = { az: 0, el: 0 };
  let W = 1, H = 1, homeD = 20, flight = null, inset = { right: 0, bottom: 0 };
  const home = () => ({ ...(W / H < 1.15 ? { x: .4, z: .5 } : { x: .05, z: .1 }), d: homeD, az: 0, el: 56 * RAD });
  function measure() {
    W = stage.clientWidth || 1; H = stage.clientHeight || 1;
    const t = Math.tan(FOV / 2 * RAD), a = W / H, was = homeD;
    homeD = clamp(Math.max(world.width * (a < 1.15 ? .24 : .5) / (t * a), world.depth * .46 / t), 9, 34);
    camera.aspect = a; renderer.setPixelRatio(Math.min(devicePixelRatio, coarse ? 1.75 : 2)); renderer.setSize(W, H);
    if (Math.abs(goal.d - was) < .01) Object.assign(goal, home());
    aimOffset(); wake(true);
  }
  const aimOffset = () => { goal.ox = inset.right / 2; goal.oy = inset.bottom / 2; };
  const hold = () => { const s = goal.d / homeD, ex = world.width / 2 * (1 - s * .55), ez = world.depth / 2 * (1 - s * .5); goal.x = clamp(goal.x, -ex, ex); goal.z = clamp(goal.z, -ez, ez); goal.d = clamp(goal.d, 3.2, homeD * 1.06); goal.el = clamp(goal.el, 26 * RAD, 78 * RAD); };
  function place() {
    camera.position.set(view.x + Math.sin(view.az) * Math.cos(view.el) * view.d, Math.sin(view.el) * view.d + TOP, view.z + Math.cos(view.az) * Math.cos(view.el) * view.d);
    camera.lookAt(view.x, TOP, view.z); camera.setViewOffset(W, H, view.ox, view.oy, W, H); camera.updateMatrixWorld(); // also sets the projection
  }
  const ease = (t) => (t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
  function fly(to, quick = false) {
    const az = to.az ?? 0; goal.az = Math.atan2(Math.sin(goal.az), Math.cos(goal.az)); view.az = goal.az;
    Object.assign(goal, to, { az }); spin.az = spin.el = 0; hold(); aimOffset();
    if (still || quick) { Object.assign(view, goal); flight = null; } else {
      const far = Math.hypot(goal.x - view.x, goal.z - view.z);
      flight = { a: { ...view }, t: 0, lasts: clamp(.9 + far * .06 + Math.abs(goal.d - view.d) * .03, .9, 2), hop: Math.max(0, far - 3) * .35 }; // rise a little on long journeys
    }
    wake(true);
  }

  /* ---------- pins ---------- */
  const layer = document.createElement('div'); layer.className = 'pins';
  const pins = new Map(); let shown = [], focus = null, regroup = 0, groupedAt = '';
  const MUG = '<svg viewBox="0 0 40 52" aria-hidden="true"><path class="drop" d="M20 50.500C15 40 3.500 31 3.500 18.800 3.500 9.400 10.700 2 20 2s16.500 7.400 16.500 16.800C36.500 31 25 40 20 50.500z"/><circle cx="20" cy="18.800" r="11.500"/><path class="mug" d="M13.500 15.500h11.300c.3 5.200-1.200 9.300-5.700 9.300s-5.900-4.100-5.600-9.300zM24.700 16.800c3.900-.8 4.200 4.800-.8 4.900M16.800 12.700c-.8-1.200.8-1.700 0-3M20.800 12.700c-.8-1.200.8-1.700 0-3"/></svg>';
  function project(x, y, z) { p0.set(x, y, z).project(camera); return { x: (p0.x + 1) / 2 * W, y: (1 - p0.y) / 2 * H, z: p0.z }; }
  function group() { // pins that would touch are drawn as one, with a number on it
    const reach = coarse ? 46 : 40, heaps = [];
    for (const c of shown) { const s = project(c.x, c.y, c.z), h = heaps.find((q) => Math.abs(q.sx - s.x) < reach && Math.abs(q.sy - s.y) < reach * .9); if (h) { h.list.push(c); const n = h.list.length; h.sx += (s.x - h.sx) / n; h.sy += (s.y - h.sy) / n; } else heaps.push({ list: [c], sx: s.x, sy: s.y }); }
    const keep = new Set();
    for (const { list } of heaps) {
      const key = list.map((c) => c.cafe.slug).sort().join('+'); keep.add(key);
      if (pins.has(key)) continue;
      const el = document.createElement('button'), n = list.length, one = list[0].cafe, nations = [...new Set(list.map((c) => c.nation))];
      el.type = 'button'; el.className = n > 1 ? 'pin many' : 'pin';
      el.innerHTML = n > 1 ? `${MUG}<b>${n}</b><span class="tag">${nations.length === 1 ? nations[0] : `${n} cafés`}</span>` : `${MUG}<span class="tag"></span>`;
      if (n === 1) { el.dataset.postcard = one.slug; el.setAttribute('aria-haspopup', 'dialog'); el.setAttribute('aria-label', `${one.name}, ${one.city}, ${one.country}`); el.lastChild.textContent = one.name; } else el.setAttribute('aria-label', `${n} cafés near here: ${list.map((c) => c.cafe.city).join(', ')}. Move closer`);
      const pin = { el, list, x: 0, y: 0, z: 0 }; for (const c of list) { pin.x += c.x / n; pin.y += c.y / n; pin.z += c.z / n; }
      if (n > 1) el.addEventListener('click', () => { if (nations.length === 1 && focus !== nations[0]) on.country(nations[0]); else frame(list.map((c) => c.cafe)); });
      const enter = () => on.preview(list.map((c) => c.cafe), el), out = () => on.preview(null, el);
      el.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') enter(); }); el.addEventListener('pointerleave', out);
      el.addEventListener('focus', () => { if (el.matches(':focus-visible')) enter(); }); el.addEventListener('blur', out);
      layer.append(el); pins.set(key, pin);
    }
    let lost = false;
    for (const [key, pin] of pins) if (!keep.has(key)) { if (document.activeElement === pin.el) lost = true; on.preview(null, pin.el); pin.el.remove(); pins.delete(key); }
    if (lost) canvas.focus({ preventScroll: true });
  }
  function placePins() {
    layer.classList.toggle('close', view.d < 9);
    for (const { el, x, y, z, list } of pins.values()) {
      const s = project(x, y, z), out = s.x < -30 || s.x > W + 30 || s.y < 0 || s.y > H + 50 || s.z > 1;
      el.style.visibility = out ? 'hidden' : ''; if (out) continue;
      el.style.transform = `translate(${s.x.toFixed(1)}px, ${s.y.toFixed(1)}px)`; el.style.zIndex = Math.round(s.y); el.classList.toggle('aside', Boolean(focus) && !list.some((c) => c.nation === focus));
    }
  }
  function frame(cafes, near = coarse ? 3.7 : 4.4) {
    const at = cafes.map((c) => locate(...c.coords)), xs = at.map((p) => p.x), zs = at.map((p) => p.z), span = (v) => Math.max(...v) - Math.min(...v), t = Math.tan(FOV / 2 * RAD);
    fly({ x: (Math.max(...xs) + Math.min(...xs)) / 2, z: (Math.max(...zs) + Math.min(...zs)) / 2, d: Math.max(near, span(xs) * .75 / (t * Math.min(camera.aspect, 1.6)), span(zs) * .9 / t), el: 46 * RAD });
  }

  /* ---------- drawing, only while something moves and someone can see it ---------- */
  let raf = 0, last = 0, clock = 0, seen = true, awake = true, dead = false, compassTo = null;
  function draw() { place(); sortStanding(); animate(clock); renderer.render(scene, camera); if (compassTo) compassTo(view.az); }
  function tick(now) {
    raf = 0; if (dead) return;
    const dt = clamp((now - last) / 1000, .001, .05); last = now; if (!still) clock += dt;
    if (flight) {
      flight.t = Math.min(1, flight.t + dt / flight.lasts); const e = ease(flight.t);
      for (const k in goal) view[k] = mix(flight.a[k], goal[k], e); view.d += Math.sin(e * Math.PI) * flight.hop;
      if (flight.t === 1) flight = null;
    } else {
      if (!held.size) { goal.az += spin.az * dt; goal.el += spin.el * dt; const f = Math.exp(-dt * 4); spin.az *= f; spin.el *= f; hold(); }
      const e = still ? 1 : 1 - Math.exp(-dt * 11); for (const k in goal) view[k] += (goal[k] - view[k]) * e;
    }
    const c = landU.chosen.value ? 1 : 0; landU.choice.value = still ? c : landU.choice.value + (c - landU.choice.value) * (1 - Math.exp(-dt * 5));
    draw();
    const pose = [view.x, view.z, view.d, view.az, view.el].map((v) => v.toFixed(2)).join();
    if ((pose !== groupedAt && now - regroup > 160) || regroup === 0) { group(); regroup = now; groupedAt = pose; }
    placePins();
    if (!still || flight || held.size || pose !== groupedAt || Object.keys(goal).some((k) => Math.abs(goal[k] - view[k]) > .002)) wake();
  }
  function wake(fresh) { if (fresh) regroup = regroup && Math.min(regroup, 1); if (!raf && seen && awake && !document.hidden && !dead) { raf = requestAnimationFrame(tick); } }

  /* ---------- hands: mouse, touch, wheel, keys ---------- */
  const held = new Map(); let travelled = 0, pinch = null, wasPanning = false;
  const groundAt = (px, py) => { p1.set(px / W * 2 - 1, 1 - py / H * 2, .5).unproject(camera).sub(camera.position); if (p1.y > -.01) return null; const k = (TOP - camera.position.y) / p1.y; return { x: camera.position.x + p1.x * k, z: camera.position.z + p1.z * k }; };
  const spot = (e) => { const b = canvas.getBoundingClientRect(); return { x: e.clientX - b.left, y: e.clientY - b.top }; };
  function pan(dx, dy) { const k = view.d * Math.tan(FOV / 2 * RAD) * 2 / H, s = Math.sin(view.az), c = Math.cos(view.az), f = dy * k / Math.sin(view.el); goal.x -= dx * k * c + f * s; goal.z -= -dx * k * s + f * c; hold(); }
  const TURN = .0052;
  let onPin = false; // a drag may begin on a pin; it only counts as a press if the hand stays put
  const press = (e) => {
    if (held.size > 1) return;
    onPin = e.currentTarget === layer; if (!onPin) canvas.setPointerCapture(e.pointerId); held.set(e.pointerId, spot(e)); if (held.size === 1) travelled = 0; else travelled = 99;
    wasPanning = e.button === 2 || e.button === 1 || e.shiftKey; spin.az = spin.el = 0; if (flight) { flight = null; Object.assign(goal, { x: view.x, z: view.z, d: view.d, az: view.az, el: view.el }); } pinch = null; stage.classList.add('held'); if (!onPin) on.preview(null); wake();
  };
  const move = (e) => {
    const p = spot(e), was = held.get(e.pointerId);
    if (!was) { if (e.pointerType === 'mouse') hover(p); return; }
    const dx = p.x - was.x, dy = p.y - was.y; travelled += Math.abs(dx) + Math.abs(dy); held.set(e.pointerId, p);
    if (onPin && travelled > 6) { onPin = false; canvas.setPointerCapture(e.pointerId); on.preview(null); }
    if (held.size === 2) { // two fingers: pinch, twist and slide
      const [a, b] = [...held.values()], now = { d: Math.hypot(a.x - b.x, a.y - b.y), t: Math.atan2(b.y - a.y, b.x - a.x), x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      if (pinch) { goal.d *= pinch.d / Math.max(20, now.d); let q = now.t - pinch.t; if (q > Math.PI) q -= Math.PI * 2; if (q < -Math.PI) q += Math.PI * 2; goal.az += q; pan(now.x - pinch.x, now.y - pinch.y); }
      pinch = now;
    } else if (travelled > 4) {
      if (wasPanning) pan(dx, dy); else { goal.az -= dx * TURN; goal.el += dy * TURN * .8; const k = 1 / Math.max(8, e.timeStamp - (held.at || 0)) * 1000; spin.az = clamp(-dx * TURN * k, -3, 3) * .5; spin.el = clamp(dy * TURN * k, -2, 2) * .3; }
      hold();
    }
    held.at = e.timeStamp; wake();
  };
  const release = (e) => {
    if (!held.delete(e.pointerId)) return;
    pinch = null; if (held.size) return;
    stage.classList.remove('held'); if (still || e.timeStamp - (held.at || 0) > 60) spin.az = spin.el = 0;
    if (e.type === 'pointerup' && !onPin && travelled < 6 && e.button === 0) { const p = spot(e), g = groundAt(p.x, p.y); on.country(g ? countryAt(g.x, g.z)?.name || null : null); }
    wake();
  };
  for (const el of [canvas, layer]) { el.addEventListener('pointerdown', press); el.addEventListener('pointermove', move); el.addEventListener('pointerup', release); el.addEventListener('pointercancel', release); }
  canvas.addEventListener('contextmenu', (e) => e.preventDefault());
  let over = null;
  function hover(p) { const g = groundAt(p.x, p.y), c = g && countryAt(g.x, g.z); if ((c || null) !== over) { over = c || null; landU.hovered.value = c ? c.id : 0; canvas.style.cursor = c ? 'pointer' : ''; wake(); } on.hover(c ? c.name : null, p.x, p.y); }
  canvas.addEventListener('pointerleave', () => { over = null; landU.hovered.value = 0; on.hover(null); wake(); });
  function zoom(k, at) { // toward the pointer
    const was = goal.d; goal.d *= k; hold(); if (at && goal.d < was) { const g = groundAt(at.x, at.y); if (g) { const m = 1 - goal.d / was; goal.x += (g.x - goal.x) * m; goal.z += (g.z - goal.z) * m; } } else if (goal.d > was) { const m = clamp((goal.d - was) / Math.max(.01, homeD - was), 0, 1), h = home(); goal.x += (h.x - goal.x) * m; goal.z += (h.z - goal.z) * m; }
    if (flight) flight = null; hold(); wake();
  }
  stage.addEventListener('wheel', (e) => {
    if (e.target.closest('.map-panel, .map-preview')) return;
    const out = e.deltaY > 0; // all the way out, or already scrolled down the page: the wheel belongs to the page again
    if (!e.ctrlKey && ((out && goal.d >= homeD * .995) || (!out && scrollY > 4))) return;
    e.preventDefault(); zoom(Math.exp(clamp(e.deltaY * (e.deltaMode ? 24 : 1), -140, 140) * (e.ctrlKey ? .008 : .0019)), spot(e));
  }, { passive: false });
  canvas.addEventListener('keydown', (e) => {
    const step = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
    if (step) { if (e.shiftKey) pan(-step[0] * 60, -step[1] * 60); else { goal.az += step[0] * .16; goal.el -= step[1] * .1; } hold(); } else if (e.key === '+' || e.key === '=') zoom(.8); else if (e.key === '-' || e.key === '_') zoom(1.25); else return;
    e.preventDefault(); wake();
  });

  stage.prepend(canvas, layer);
  const sized = new ResizeObserver(measure); sized.observe(stage);
  const eyes = new IntersectionObserver(([e]) => { seen = e.isIntersecting; wake(); }); eyes.observe(stage);
  const back = () => wake(); document.addEventListener('visibilitychange', back);
  canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); on.lost?.(); });
  measure(); Object.assign(goal, home()); Object.assign(view, goal);
  if (!still) { view.d *= 1.25; view.el = 66 * RAD; view.az = -.22; flight = { a: { ...view }, t: 0, lasts: 2.2, hop: 0 }; } // unfold
  draw();

  return {
    show(cafes) { shown = cafes.map((cafe) => { const p = locate(...cafe.coords); return { cafe, nation: cafe.nation || cafe.country, ...p, y: height(p.x, p.z) }; }); regroup = 0; wake(); },
    /** Look at one country (or none), without moving. */
    choose(name) { focus = name; const c = countryByName.get(name); if (c) landU.chosen.value = c.id; else { landU.chosen.value = 0; landU.choice.value = 0; } wake(true); },
    toCountry(name, cafes) {
      const c = countryByName.get(name); if (!c) return;
      const p = cafes.length ? cafes.map((q) => locate(...q.coords)) : [{ x: c.x, z: c.z }], ax = p.reduce((s, q) => s + q.x, 0) / p.length, az = p.reduce((s, q) => s + q.z, 0) / p.length, d = clamp(c.size * 2.3, 4.6, 12.5);
      fly({ x: mix(c.x, ax, .45), z: mix(c.z, az, .45), d: camera.aspect < 1 ? d * 1.25 : d, el: 45 * RAD });
    },
    toCafes: frame,
    toContinent(name) { const [lat, lng, d] = CONTINENT_VIEWS[name], p = locate(lat, lng); fly({ ...p, d: camera.aspect < 1 ? d * 1.2 : d, el: 48 * RAD }); },
    toWorld() { fly(home()); },
    zoom: (k) => zoom(k),
    inset(next) { inset = { ...inset, ...next }; aimOffset(); wake(); },
    compass(f) { compassTo = f; },
    pause() { awake = false; }, resume() { awake = true; measure(); wake(true); },
    pose: () => ({ ...view, homeD, pins: pins.size, chosen: landU.chosen.value }),
    dispose() { dead = true; cancelAnimationFrame(raf); sized.disconnect(); eyes.disconnect(); document.removeEventListener('visibilitychange', back); trash.forEach((t) => t.dispose()); renderer.forceContextLoss(); canvas.remove(); layer.remove(); },
  };
}
