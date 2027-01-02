/* A painted room you can stand in. The geometry is real; its surfaces carry a watercolour painted from many viewpoints and laid
   back on to them (tools/interiors), so the light and shade are already in the paint and nothing here needs a lamp.
   This file only draws and moves: it knows nothing about cafés, pages or storage. */
import { Scene, PerspectiveCamera, WebGLRenderer, ShaderMaterial, BufferGeometry, InstancedBufferGeometry, InstancedBufferAttribute, BufferAttribute, Mesh, Points, Texture, LinearMipmapLinearFilter, LinearFilter, Vector3, Color, Box3, Raycaster, Vector2, Vector4, DoubleSide, AdditiveBlending, CylinderGeometry, PlaneGeometry } from 'three';
import { inkPass } from './ink.js';
import { standPictures, STAND } from './stand.js';

const files = import.meta.glob('../../art/cafes/**/*.{webp,bin,json}', { query: '?url', import: 'default', eager: true });
const url = (name) => { const u = files[`../../art/cafes/${name}`]; if (!u) throw new Error(`Missing ${name}`); return u; };
const RAD = Math.PI / 180, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t, ease = (t) => t * t * t * (t * (t * 6 - 15) + 10);
const get = async (name, signal, as) => { const r = await fetch(url(name), { signal }); if (!r.ok) throw new Error(`${name}: ${r.status}`); return r[as](); };

async function picture(name, signal, gl, mips = true) {
  const blob = await get(name, signal, 'blob'), t = new Texture();
  try { t.image = await createImageBitmap(blob, { imageOrientation: 'flipY', premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); t.flipY = false; } catch { const img = new Image(); img.src = URL.createObjectURL(blob); await img.decode(); URL.revokeObjectURL(img.src); t.image = img; }
  t.generateMipmaps = mips; t.minFilter = mips ? LinearMipmapLinearFilter : LinearFilter; t.anisotropy = Math.min(8, gl.capabilities.getMaxAnisotropy()); t.needsUpdate = true;
  return t;
}

const NOISE = `float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float noise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }`;
/* evening is a glaze over the painting: everything cools and deepens, except where the lamps reach */
const DUSK = `uniform float evening, flicker; vec3 dusk(vec3 c, vec3 lamp) { vec3 l = vec3(.45, .44, .55) + lamp * vec3(.92, .82, .62) * flicker; return c * mix(vec3(1.), min(l, vec3(1.12, 1.04, .92)), evening); }`;
const WALL_V = `attribute vec4 q; uniform vec3 low, span; uniform float loose; varying vec2 vUv; varying float vSeat; varying vec3 vAt; void main() { vUv = uv; vSeat = q.w; vec3 p = low + q.xyz / 65535. * span; vAt = p; /* nothing made by hand is quite straight */ p += loose * (sin(p.yzx * vec3(5.1, 4.3, 5.7) + p.zxy * 3.1) + .5 * sin(p.zxy * 11.3 + p.yzx * 7.)); gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`;
const WALL_F = `uniform sampler2D map, lamp; uniform float seats[8]; uniform float time; varying vec2 vUv; varying float vSeat; varying vec3 vAt; ${NOISE} ${DUSK}
  #ifdef STANDS
  ${STAND}
  #endif
  void main() {
    vec3 c = texture2D(map, vUv).rgb;
    #ifdef STANDS
    c = drawn(c, vAt);
    #endif
    c = dusk(c, texture2D(lamp, vUv).rgb);
    float g = 0.; int s = int(vSeat + .5); for (int i = 1; i < 8; i++) if (i == s) g = seats[i];
    // the chosen corner is warmed with a wash of yellow, as if the brush had gone over it again
    float bloom = .75 + .25 * noise(vAt.xz * 9. + vAt.y * 7.); c = mix(c, min(c * vec3(1.14, 1.06, .86) + vec3(.10, .065, .0), 1.), g * bloom);
    gl_FragColor = vec4(c, 1.);
  }`;
const LEAF_V = `attribute vec3 at, up; attribute vec4 look; attribute float glow; uniform float time, still; varying vec2 vUv; varying float vTint, vNear, vGlow; varying vec3 vAt;
  void main() {
    vGlow = glow; vNear = smoothstep(.32, .6, distance(cameraPosition, at)); vec3 u = normalize(up), v = normalize(cameraPosition - at), r = normalize(cross(u, v) + vec3(1e-4, 0., 1e-4)); vec2 c = position.xy; float lift = c.y;
    vec3 p = at + (r * c.x + u * c.y) * look.y; float w = sin(time * .9 + at.x * 2.1 + at.z * 1.7) + .5 * sin(time * 2.1 + at.x * 5. + at.y * 3.);
    p += r * w * lift * lift * look.y * .055 * look.w * still; vUv = vec2(mod(look.x, 4.) + c.x + .5, floor(look.x / 4.) + c.y); vTint = look.z; vAt = at; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.);
  }`;
const LEAF_F = `uniform sampler2D map; uniform vec2 grid; varying vec2 vUv; varying float vTint, vNear, vGlow; varying vec3 vAt; ${DUSK}
  void main() { vec4 c = texture2D(map, vec2(vUv.x, grid.y - 1. - floor(vUv.y) + fract(vUv.y)) / grid); c.a = clamp((c.a - .68) / max(fwidth(c.a), .06) + .5, 0., 1.) * vNear; if (c.a < .4) discard; gl_FragColor = vec4(dusk(c.rgb * vTint, vec3(vGlow)), c.a); }`;
const SKY_V = `varying vec2 vUv; varying vec3 vDir; void main() { vUv = uv; vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`;
const SKY_F = `uniform sampler2D map, ground; uniform vec3 mist; uniform float evening, time, rain, lit, aurora, centre, reach, lift, haze, fold; varying vec2 vUv; varying vec3 vDir; ${NOISE}
  void main() {
    float a = atan(vDir.x, -vDir.z) - centre; a = mod(a + 3.14159265, 6.2831853) - 3.14159265; float r = length(vDir.xz), y = vDir.y / r; vec2 p = vec2(1. - abs(1. - mod(a / reach + .5, 2.)), .5 + lift + y / (reach / ASPECT));
    float foot = p.y;
    if (fold > 0. && p.y < .08) p.y = abs(mod(.08 - p.y, .16) - .08); // the street at its foot carries on towards you
    // the painting carries on, mirrored, all the way round, and runs out into paper above and below
    float inside = smoothstep(1., .8, p.y) * max(fold, smoothstep(-.01, .1, p.y)); vec3 c = mix(mist, texture2D(map, clamp(p, .002, .998)).rgb, inside); c = mix(c, mist, haze * inside * (1. - evening)); // the air between
    #ifdef GROUND // below the painting's foot the street lies flat, with its own painted paving
    if (foot < .13 && vDir.y < 0.) c = mix(c, texture2D(ground, abs(mod((cameraPosition.xz - vDir.xz * (cameraPosition.y + .08) / vDir.y) / GROUND, 2.) - 1.)).rgb, smoothstep(.12, .05, foot));
    #endif
    if (aurora > 0. && p.y > .8) { // a night sky goes on overhead: the painting folds over, then loose washes and stars up to the top
      vec2 q = vDir.xz / max(vDir.y, .01); float w = noise(q * 1.7 + 3.) * .5 + noise(q * 4.3) * .3 + noise(q * 13.) * .2, veil = smoothstep(.45, .85, noise(vec2(q.x * .9 + q.y * .5, q.y * 2.6 - q.x) + 9.)) * (.6 + .4 * noise(q * 6.));
      vec3 over = mix(mist * vec3(.62, .68, .86), mist * vec3(1.12, 1.1, 1.14), w); over = mix(over, vec3(.42, .78, .74), veil * .5); vec2 g = q * 16., i = floor(g); float star = step(.93, hash(i)) * smoothstep(.13, .03, length(fract(g) - .3 - .4 * vec2(hash(i + 3.), hash(i + 8.)))); over = mix(over, vec3(.96, .97, 1.), star * .85);
      c = mix(texture2D(map, clamp(vec2(p.x, 1. - abs(1. - p.y)), .002, .998)).rgb, over, smoothstep(1., 1.32, p.y + (w - .5) * .12)); inside = 1.;
    }
    if (rain > 0.) { vec2 s = vec2(a * 26. + y * 1.6, y * 2.2 + time * 1.9); float col = floor(s.x), f = fract(s.x), l = fract(s.y + hash(vec2(col, 1.)) * 9.); float streak = smoothstep(.16, .0, abs(f - .5)) * smoothstep(.0, .5, l) * smoothstep(.56, .5, l) * step(.45, hash(vec2(col, 4.))); c = mix(c, vec3(.93, .95, .95), streak * .28 * rain); }
    vec3 night = c * vec3(.4, .46, .6) + vec3(.04, .045, .07); float warm = smoothstep(.13, .32, c.r - c.b) * smoothstep(.5, .85, c.r); night = mix(night, c * vec3(1.06, .9, .66), warm * lit); // lit windows and street lamps stay lit
    // northern lights: the painted greens and violets keep shining after dark, and drift
    if (aurora > 0.) { float high = smoothstep(.56 + lift, .74 + lift, p.y) * inside, w = noise(vec2(a * 7. + time * .11, time * .07)) * .6 + noise(vec2(a * 19. - time * .16, time * .11 + 7.)) * .4, green = smoothstep(.02, .3, c.g - c.r); c *= 1. + aurora * high * green * (w - .45) * .5; night = mix(night, c * vec3(.74, .92, .86) * (.8 + .5 * w), aurora * high * (.3 + .7 * green)); }
    gl_FragColor = vec4(mix(c, night, evening), 1.);
  }`;
/* rain on glass: beads that sit and a few that run, drawn as light and dark touches */
const PANE_V = `varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`;
const PANE_F = `uniform float time, evening, rain, still; varying vec2 vUv; ${NOISE}
  void main() {
    vec2 p = vUv; float light = 0., dark = 0.;
    for (int k = 0; k < 2; k++) { float s = k == 0 ? 11. : 19.; vec2 g = p * s, i = floor(g), f = fract(g) - .5; vec2 o = vec2(hash(i + float(k) * 7.), hash(i + 31.)) - .5; float r = .05 + .11 * hash(i + 5.); vec2 d = f - o * .6; float in_ = smoothstep(r, r * .7, length(d * vec2(1.15, .9))) * step(.52, hash(i + 13.)); light += in_ * smoothstep(-.02, .1, d.y / r * .1 + .03); dark += in_ * smoothstep(0., -.08, d.y); }
    float c = floor(p.x * 7.), h = hash(vec2(c, 2.)), x = fract(p.x * 7.) - .5 + (noise(vec2(p.y * 3.2, c)) - .5) * .42, t = fract(time * (.035 + .05 * h) + h * 7.), head = 2.4 - t * 3.1, on = step(.35, h); float dy = p.y - head;
    float trail = on * smoothstep(.055, .0, abs(x)) * smoothstep(0., .06, dy) * smoothstep(1.1, .0, dy) * .6, drop = on * smoothstep(.10, .05, length(vec2(x, dy * 3.2)));
    float a = clamp(light * .5 + dark * .34 + trail * .42 + drop * .8, 0., 1.) * rain; vec3 col = mix(vec3(.36, .43, .48), vec3(.95, .97, .97), clamp((light + trail + drop) / (light + dark + trail + drop + .001), 0., 1.)); col *= mix(1., .62, evening);
    float wash = noise(p * 1.7 + 3.) * .07; gl_FragColor = vec4(mix(vec3(.96, .97, .95), col, step(.01, a)), max(a * .8, wash));
  }`;
const BEAM_V = `attribute vec2 edge; attribute float phase; varying vec2 vE; varying float vP, vFace; uniform vec3 sun; void main() { vE = edge; vP = phase; vec4 w = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * w; vFace = smoothstep(.3, 1.6, -w.z); }`;
const BEAM_F = `uniform float time, strength, evening; varying vec2 vE; varying float vP, vFace; ${NOISE} void main() { float a = smoothstep(0., .22, vE.x) * smoothstep(1., .78, vE.x) * pow(1. - vE.y, 1.5) * smoothstep(0., .05, vE.y); a *= .55 + .45 * noise(vec2(vE.x * 5. + vP * 9. + time * .03, vP)); gl_FragColor = vec4(vec3(1., .88, .62) * a * .15 * strength * (1. - evening) * vFace, 1.); }`;
const GLOW_V = `attribute vec3 at; attribute vec4 warm; uniform float size, time, still; varying vec2 vUv; varying vec4 vWarm; void main() { vUv = position.xy; vWarm = warm; vWarm.a *= 1. - .05 * still * (sin(time * 5.3 + at.x * 9.) + sin(time * 8.1 + at.z * 7.)); vec4 p = viewMatrix * vec4(at, 1.); p.xy += position.xy * size * (.7 + .3 * warm.a); p.z += .12; gl_Position = projectionMatrix * p; }`;
const GLOW_F = `uniform float evening, byDay; varying vec2 vUv; varying vec4 vWarm; void main() { float d = length(vUv); float a = pow(max(0., 1. - d), 2.6); gl_FragColor = vec4(vWarm.rgb * a * min(vWarm.a, 1.5) * mix(byDay, .42, evening), 1.); }`;
/* a painted fire: three tongues of wash, pale at the heart, that lean and lick; the pen outlines them like everything else */
const FIRE_V = `uniform vec3 hearth; uniform vec2 broad; varying vec2 vUv; void main() { vUv = uv; vec3 r = normalize(cross(vec3(0., 1., 0.), vec3(cameraPosition.x - hearth.x, 0., cameraPosition.z - hearth.z))); gl_Position = projectionMatrix * viewMatrix * vec4(hearth + r * position.x * broad.x + vec3(0., (position.y + .5) * broad.y, 0.), 1.); }`;
const FIRE_F = `uniform float time, still; varying vec2 vUv; ${NOISE}
  float tongue(vec2 p, float x, float w, float h, float n) { float t = time * still, y = p.y / (h * (.9 + .1 * sin(t * (3.1 + n) + n * 5.))); if (y > 1.) return -1.; float sway = (noise(vec2(y * 2.4 - t * 1.5, n * 9.)) - .5) * .34 * y + sin(y * 4. + n * 2.) * .05 * y; return (w * (1. - y) * pow(y + .12, .45) * 1.5 - abs(p.x - x - sway)) / w; }
  void main() {
    vec2 p = vec2(vUv.x - .5, vUv.y); float a = max(max(tongue(p, 0., .17, .98, 1.), tongue(p, -.2, .13, .66, 2.)), max(tongue(p, .2, .13, .74, 3.), tongue(p, .07, .11, .5, 4.))); if (a < 0.) discard;
    a += (noise(vUv * 9. - vec2(0., time * still * 1.2)) - .5) * .22; vec3 c = mix(vec3(.80, .30, .13), vec3(.94, .52, .18), smoothstep(.05, .25, a)); c = mix(c, vec3(.99, .76, .34), smoothstep(.28, .42, a)); c = mix(c, vec3(1., .93, .70), smoothstep(.52, .72, a));
    gl_FragColor = vec4(c, 1.);
  }`;
/* what drifts down outside: petals that turn as they fall, or thin strokes of rain. They follow you, so there are always some about; house is where none falls, as for the snow below */
const FALL_V = `attribute vec4 at; uniform float time, rain; uniform vec4 house; varying vec2 vUv; varying float vP, vA; void main() { vUv = position.xy + .5; vP = at.w; float speed = mix(.35 + at.w * .25, 7. + at.w * 3., rain); vec3 p = at.xyz; p.y -= time * speed; p.xz += (1. - rain) * vec2(sin(time * .7 + at.w * 40.) * .4 + time * .18, cos(time * .5 + at.w * 23.) * .3); p.x -= rain * p.y * .06;
    vec3 b = vec3(12., 6., 12.); p = mod(p - cameraPosition + b * .5, b) - b * .5 + cameraPosition; vec4 v = viewMatrix * vec4(p, 1.); float s = time * (1.2 + at.w) + at.w * 50.; vec2 c = position.xy; c = mix(mat2(cos(s), sin(s), -sin(s), cos(s)) * c * vec2(.05, .034 * (.35 + .65 * abs(sin(s * 1.3)))), c * vec2(.0055, .34), rain); v.xy += c; vA = smoothstep(.6, 1.6, -v.z) * smoothstep(7., 5., -v.z) * step(.05, p.y) * smoothstep(.0, .1, max(max(house.x - p.x, p.x - house.y), max(house.z - p.z, p.z - house.w))); gl_Position = projectionMatrix * v; }`;
const FALL_F = `uniform float evening, rain; varying vec2 vUv; varying float vP, vA; void main() { vec2 p = vUv - .5; float petal = smoothstep(.5, .4, length(p * vec2(1., 1.15 + p.x * .8))), drop = smoothstep(.5, .1, abs(p.x)) * smoothstep(.5, .1, abs(p.y)); vec3 c = mix(mix(vec3(.93, .66, .70), vec3(1., .86, .85), vP), vec3(.88, .88, .95), rain) * mix(1., .62, evening * (1. - rain)); gl_FragColor = vec4(c, mix(petal * .95, drop * .34, rain) * vA); }`;
/* snow: soft dabs that wander down everywhere but indoors. house is the room's own floor: x from, x to, z from, z to */
const SNOW_V = `attribute vec4 at; uniform float time; uniform vec4 house; varying vec2 vUv; varying float vA; void main() { vUv = position.xy + .5; vec3 p = at.xyz; p.y -= time * (.42 + at.w * .3); p.xz += vec2(sin(time * .5 + at.w * 40.) * .3 + time * .12, cos(time * .4 + at.w * 23.) * .3);
    vec3 b = vec3(16., 6., 16.); p = mod(p - cameraPosition + b * .5, b) - b * .5 + cameraPosition; float outdoors = max(max(house.x - p.x, p.x - house.y), max(house.z - p.z, p.z - house.w)); vec4 v = viewMatrix * vec4(p, 1.); v.xy += position.xy * (.022 + .03 * at.w); vA = smoothstep(.5, 1.4, -v.z) * smoothstep(8., 6., -v.z) * step(.02, p.y) * smoothstep(.0, .15, outdoors); gl_Position = projectionMatrix * v; }`;
const SNOW_F = `uniform float evening; varying vec2 vUv; varying float vA; void main() { float d = smoothstep(.5, .22, length(vUv - .5)); if (d * vA < .01) discard; gl_FragColor = vec4(mix(vec3(1.), vec3(.74, .8, .95), evening), d * vA * .92); }`;
/* a cloth or a scroll, hung after the room was painted. Cloth stirs a little at the hem */
const HANG_V = `uniform float time, still, soft; varying vec2 vUv; void main() { vUv = uv; vec3 p = position; float low = 1. - uv.y; p.z += soft * (sin(uv.x * 19.) * .014 * (.3 + low) + sin(time * .9 + uv.x * 5.) * .02 * low * low * still); gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.); }`;
const HANG_F = `uniform sampler2D map; uniform float lampNear, soft; varying vec2 vUv; ${DUSK} void main() { vec4 c = texture2D(map, vUv); if (c.a < .5) discard; c.rgb *= 1. - soft * .1 * (.5 + .5 * cos(vUv.x * 19.)); gl_FragColor = vec4(dusk(c.rgb, vec3(lampNear)), 1.); }`;
const STEAM_V = `attribute vec3 at; attribute float phase; uniform float time; varying vec2 vUv; varying float vP, vNear; void main() { vUv = position.xy + .5; vP = phase; vec4 p = viewMatrix * vec4(at + vec3(0., (position.y + .5) * .22, 0.), 1.); vNear = smoothstep(5., 1.6, -p.z); p.x += position.x * .09; gl_Position = projectionMatrix * p; }`;
const STEAM_F = `uniform float time, evening; varying vec2 vUv; varying float vP, vNear; ${NOISE} void main() { float y = vUv.y, x = vUv.x - .5 + (noise(vec2(y * 3.4 - time * .5, vP)) - .5) * .7 * y; float a = smoothstep(.17, .0, abs(x)) * smoothstep(0., .15, y) * smoothstep(1., .35, y) * (.35 + .65 * noise(vec2(x * 7., y * 4. - time * .8 + vP))); gl_FragColor = vec4(vec3(1., .98, .94) * mix(1., .75, evening), a * .34 * vNear); }`;
const MOTE_V = `attribute float phase; uniform float time, px; varying float vA; void main() { vec3 p = position; p += vec3(sin(time * .11 + phase * 9.), sin(time * .07 + phase * 17.) * .7, cos(time * .09 + phase * 5.)) * .35; vec4 v = viewMatrix * vec4(p, 1.); vA = (.4 + .6 * sin(time * .6 + phase * 30.)) * smoothstep(.5, 1.4, -v.z); gl_PointSize = px * (1.4 + phase * 2.) / max(.6, -v.z); gl_Position = projectionMatrix * v; }`;
const MOTE_F = `uniform float evening, strength; varying float vA; void main() { float d = length(gl_PointCoord - .5); gl_FragColor = vec4(vec3(1., .93, .74) * smoothstep(.5, .1, d) * max(vA, 0.) * .3 * strength * (1. - evening * .7), 1.); }`;

/** Opens a room on a canvas. `onProgress(0..1)`, `onMove()` runs after every drawn frame. */
export async function openRoom(canvas, config, { still = false, signal, onProgress = () => {}, onMove = () => {}, onLost = () => {} }) {
  const gl = new WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
  const small = Math.min(innerWidth, innerHeight) < 600 || (navigator.deviceMemory || 8) < 4 || gl.capabilities.maxTextureSize < 4096, size = small ? 2048 : 4096, dir = config.folder, leaves = config.leaves || 'sprigs';
  let done = 0; const parts = config.ground ? 10 : 9, tick = (p) => p.then((v) => { onProgress(++done / parts); return v; });
  const trash = [], keep = (x) => { trash.push(x); return x; }, ink = keep(inkPass(gl, small, config.pen)), dispose = () => { trash.forEach((t) => t.dispose()); gl.dispose(); };
  let R, bin, atlas, maps;
  try {
    [R, bin, atlas, ...maps] = await Promise.all([tick(get(`${dir}/room.json`, signal, 'json')), tick(get(`${dir}/room.bin`, signal, 'arrayBuffer')), tick(get(`${leaves}.json`, signal, 'json')), ...[`${dir}/shell-${size}.webp`, `${dir}/stuff-${size}.webp`, `${dir}/shell-lamp.webp`, `${dir}/stuff-lamp.webp`, `${leaves}.webp`, `${dir}/view.webp`, ...(config.ground ? [`${dir}/ground.webp`] : [])].map((f) => tick(picture(f, signal, gl)))]);
  } catch (e) { dispose(); throw e; }
  maps.forEach(keep); const [shell, stuff, shellLamp, stuffLamp, sprigs, outside, ground] = maps;

  const scene = new Scene(), camera = new PerspectiveCamera(R.arrive.fov, 1, .06, 80), u = { time: { value: 0 }, still: { value: still ? 0 : 1 }, evening: { value: 0 }, flicker: { value: 1 }, seats: { value: new Array(8).fill(0) } };
  const low = new Vector3(...R.low), span = new Vector3(...R.high).sub(low); scene.background = new Color(0xffffff);
  const mat = (vertexShader, fragmentShader, uniforms, more = {}) => keep(new ShaderMaterial({ vertexShader, fragmentShader, uniforms: { ...u, ...uniforms }, ...more }));
  const add = (geo, m, order = 0) => { const o = new Mesh(keep(geo), m); o.frustumCulled = false; o.renderOrder = order; scene.add(o); return o; };

  const stands = config.stands ? standPictures(gl, (n) => picture(`${dir}/stand-${n}${small ? '-small' : ''}.webp`, signal, gl), [R.arrive, ...R.seats]) : null; if (stands) trash.push(stands);
  if (stands) { try { await stands.first(0); } catch (e) { dispose(); throw e; } }
  for (const [name, map, lamp] of [['shell', shell, shellLamp], ['stuff', stuff, stuffLamp]]) {
    const { at, corners: n, triangles: t } = R.layers[name], g = new BufferGeometry();
    g.setAttribute('q', new BufferAttribute(new Uint16Array(bin, at, n * 4), 4)); g.setAttribute('uv', new BufferAttribute(new Uint16Array(bin, at + n * 8, n * 2), 2, true)); g.setIndex(new BufferAttribute(new Uint32Array(bin.slice(at + n * 12, at + n * 12 + t * 12)), 1));
    add(g, mat(WALL_V, WALL_F, { map: { value: map }, lamp: { value: lamp }, low: { value: low }, span: { value: span }, loose: { value: name === 'stuff' ? config.loose ?? .006 : 0 }, ...stands?.uniforms }, { side: DoubleSide, ...(stands ? { defines: { STANDS: 1 } } : {}) })); stands?.shape(g, low, span);
  }
  { // the painted view, on a drum far outside the windows
    const [c, w] = config.view, aspect = outside.image.width / outside.image.height, g = new CylinderGeometry(40, 40, 90, 72, 1);
    const o = add(g, mat(SKY_V, SKY_F.replace('ASPECT', aspect.toFixed(4)), { map: { value: outside }, mist: { value: hex(config.mist) }, rain: { value: config.rain ? 1 : 0 }, lit: { value: config.lit ?? 0 }, aurora: { value: config.aurora ?? 0 }, centre: { value: c * RAD }, reach: { value: w * RAD }, lift: { value: config.horizon - .5 }, haze: { value: config.haze ?? .24 }, fold: { value: config.fold ? 1 : 0 }, ...(ground ? { ground: { value: ground } } : {}) }, { side: DoubleSide, depthWrite: false, ...(config.ground ? { defines: { GROUND: config.ground.toFixed(2) } } : {}) }), -5);
    o.onBeforeRender = () => { o.position.copy(camera.position); o.updateMatrixWorld(); o.modelViewMatrix.multiplyMatrices(camera.matrixWorldInverse, o.matrixWorld); };
  }
  const quad = (y0) => { const g = new InstancedBufferGeometry(); g.setAttribute('position', new BufferAttribute(new Float32Array([-.5, y0, 0, .5, y0, 0, .5, y0 + 1, 0, -.5, y0 + 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); return g; };
  if (R.sprigs.length) {
    const n = R.sprigs.length, at = new Float32Array(n * 3), up = new Float32Array(n * 3), look = new Float32Array(n * 4), glow = new Float32Array(n).fill(.62), g = quad(0);
    R.sprigs.forEach(([k, x, y, z, a, b, c, s, t, w], i) => { at.set([x, y, z], i * 3); up.set([a, b, c], i * 3); look.set([atlas.kinds.indexOf(R.kinds[k]), s * 1.25, t, w], i * 4); });
    g.setAttribute('at', new InstancedBufferAttribute(at, 3)); g.setAttribute('up', new InstancedBufferAttribute(up, 3)); // with their own sheet of leaves, plants are lit by the lamps they stand near, and gardens go dark at night
    if (config.leaves) R.sprigs.forEach(([k, x, y, z], i) => { const d = Math.min(9, ...R.lamps.map(([a, b, c]) => Math.hypot(a - x, b - y, c - z))); glow[i] = ({ blossom: .12, ivy: .4 }[R.kinds[k]] ?? .72) * (1 - clamp((d - 1.2) / 3.2, 0, 1)) + .04; });
    g.setAttribute('glow', new InstancedBufferAttribute(glow, 1)); g.setAttribute('look', new InstancedBufferAttribute(look, 4)); g.instanceCount = n;
    add(g, mat(LEAF_V, LEAF_F, { map: { value: sprigs }, grid: { value: new Vector2(4, atlas.rows) }, }, { side: DoubleSide, alphaToCoverage: true }), 1);
  }
  if (R.glass.length) {
    const pos = [], uv = [], ix = [], bp = [], be = [], bf = [], bi = [];
    for (const [i, q] of R.glass.entries()) {
      const w = Math.hypot(q[1][0] - q[0][0], q[1][2] - q[0][2]), h = q[2][1] - q[1][1], b = pos.length / 3; q.forEach((p) => pos.push(...p)); uv.push(i * 3.1, 0, i * 3.1 + w, 0, i * 3.1 + w, h, i * 3.1, h); ix.push(b, b + 1, b + 2, b, b + 2, b + 3);
      if (!R.sun || !config.beams) continue;
      // sheets of sunlit air, from each pane down to the floor
      const s = new Vector3(...R.sun), mid = new Vector3(...q[0]).add(new Vector3(...q[2])).multiplyScalar(.5), centre = low.clone().addScaledVector(span, .5), inward = new Vector3(q[1][0] - q[0][0], 0, q[1][2] - q[0][2]).cross(new Vector3(0, 1, 0)); if (inward.dot(centre.sub(mid)) < 0) inward.negate(); if (inward.dot(s) <= .02) continue;
      for (let k = 0; k < 5; k++) { const v = (k + .5) / 5, z = bp.length / 3, L = (q[0][1] + h * v) / -s.y; for (const [e, d] of [[0, 0], [1, 0], [1, 1], [0, 1]]) { bp.push(mix(q[0][0], q[1][0], e) + s.x * L * d, (q[0][1] + h * v) + s.y * L * d, mix(q[0][2], q[1][2], e) + s.z * L * d); be.push(e, d); bf.push(i + v); } bi.push(z, z + 1, z + 2, z, z + 2, z + 3); }
    }
    const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('uv', new BufferAttribute(new Float32Array(uv), 2)); g.setIndex(ix);
    if (config.rain) add(g, mat(PANE_V, PANE_F, { rain: { value: 1 } }, { side: DoubleSide, transparent: true, depthWrite: false }), 3); else g.dispose();
    if (bi.length) { const b = new BufferGeometry(); b.setAttribute('position', new BufferAttribute(new Float32Array(bp), 3)); b.setAttribute('edge', new BufferAttribute(new Float32Array(be), 2)); b.setAttribute('phase', new BufferAttribute(new Float32Array(bf), 1)); b.setIndex(bi); add(b, mat(BEAM_V, BEAM_F, { strength: { value: config.beams } }, { side: DoubleSide, transparent: true, depthWrite: false, blending: AdditiveBlending }), 4); }
  }
  for (const h of config.hangings || []) {
    const o = add(new PlaneGeometry(...h.size, 40, 8), mat(HANG_V, HANG_F, { map: { value: null }, soft: { value: h.cloth ? 1 : 0 }, lampNear: { value: .5 } }, { side: DoubleSide })); o.position.set(...h.at); o.rotation.y = (h.turn || 0) * RAD; o.visible = false;
    picture(`${dir}/${h.image}.webp`, signal, gl).then((t) => { keep(t); o.material.uniforms.map.value = t; o.visible = true; wake(); }).catch(() => {}); // the room is complete without it
  }
  if (R.lamps.length) {
    const g = quad(-.5), n = R.lamps.length, at = new Float32Array(n * 3), warm = new Float32Array(n * 4); R.lamps.forEach(([x, y, z, c, k], i) => { at.set([x, y, z], i * 3); const h = hex(c); warm.set([h.r, h.g, h.b, k], i * 4); });
    g.attributes.position.array.forEach((v, i, a) => { a[i] = v * 2; }); g.setAttribute('at', new InstancedBufferAttribute(at, 3)); g.setAttribute('warm', new InstancedBufferAttribute(warm, 4)); g.instanceCount = n;
    add(g, mat(GLOW_V, GLOW_F, { size: { value: config.halo ?? .62 }, byDay: { value: config.lamplight ?? .1 } }, { transparent: true, depthWrite: false, blending: AdditiveBlending }), 5);
  }
  for (const [x, y, z, w, h] of !config.fire ? [] : Array.isArray(config.fire[0]) ? config.fire : [config.fire]) { add(new PlaneGeometry(1, 1), mat(FIRE_V, FIRE_F, { hearth: { value: new Vector3(x, y, z) }, broad: { value: new Vector2(w, h) } }, { side: DoubleSide }), 1); }
  if (R.steam.length && !still) { const g = quad(-.5), n = R.steam.length; g.setAttribute('at', new InstancedBufferAttribute(new Float32Array(R.steam.flat()), 3)); g.setAttribute('phase', new InstancedBufferAttribute(new Float32Array(R.steam.map((_, i) => i * 3.7)), 1)); g.instanceCount = n; add(g, mat(STEAM_V, STEAM_F, {}, { transparent: true, depthWrite: false }), 6); }
  if (config.beams && !still) {
    const n = 110, p = new Float32Array(n * 3), f = new Float32Array(n); for (let i = 0; i < n; i++) { p.set([low.x + span.x * Math.random(), .3 + 2.3 * Math.random(), low.z + span.z * Math.random()], i * 3); f[i] = Math.random(); }
    const g = new BufferGeometry(); g.setAttribute('position', new BufferAttribute(p, 3)); g.setAttribute('phase', new BufferAttribute(f, 1)); const o = new Points(keep(g), mat(MOTE_V, MOTE_F, { px: { value: 14 }, strength: { value: config.beams * 2 } }, { transparent: true, depthWrite: false, blending: AdditiveBlending })); o.frustumCulled = false; o.renderOrder = 5; scene.add(o);
  }

  if (config.fall && !still) {
    const n = config.fall === 'rain' ? 420 : 70, g = quad(-.5), at = new Float32Array(n * 4); for (let i = 0; i < n; i++) at.set([Math.random() * 12, Math.random() * 6, Math.random() * 12, Math.random()], i * 4);
    g.setAttribute('at', new InstancedBufferAttribute(at, 4)); g.instanceCount = n; add(g, mat(FALL_V, FALL_F, { rain: { value: config.fall === 'rain' ? 1 : 0 }, house: { value: new Vector4(...(config.dry || [1, 0, 1, 0].map((v) => v * 1e3))) } }, { transparent: true, depthWrite: false, side: DoubleSide }), 7);
  }
  if (config.snow && !still) {
    const n = small ? 320 : 640, g = quad(-.5), at = new Float32Array(n * 4); for (let i = 0; i < n; i++) at.set([Math.random() * 16, Math.random() * 6, Math.random() * 16, Math.random()], i * 4);
    g.setAttribute('at', new InstancedBufferAttribute(at, 4)); g.instanceCount = n; add(g, mat(SNOW_V, SNOW_F, { house: { value: new Vector4(...config.snow) } }, { transparent: true, depthWrite: false }), 7);
  }

  // ---- standing, looking, walking
  const pose = (v) => { const n = Math.max(0, R.seats.indexOf(v) + 1), e = new Vector3(...v.eye), d = new Vector3(...v.look).sub(e); return { eye: e, yaw: Math.atan2(-d.x, -d.z), pitch: Math.atan2(d.y, Math.hypot(d.x, d.z)), fov: v.fov, n }; };
  const SWAY = config.stands ? .045 : .07, TURN = (config.turn ?? 115) * RAD, UP = (config.up ?? 24) * RAD, DOWN = -34 * RAD;
  let here = pose(R.arrive), turn = 0, nod = 0, zoom = 1, turnTo = 0, nodTo = 0, zoomTo = 1, lean = [0, 0], leanTo = [0, 0], flight = null, evening = 0, eveningTo = 0, glow = new Array(8).fill(0), glowTo = new Array(8).fill(0), W = 1, H = 1, raf = 0, last = 0, clock = 0, shown = true, resting = false, pace = 16, drawn = 0, fine = 1;
  const back = pose(R.arrive); back.eye.addScaledVector(new Vector3(Math.sin(back.yaw), 0, Math.cos(back.yaw)), .55); // half a step behind, for coming in
  const nearest = (a) => Math.atan2(Math.sin(a), Math.cos(a));
  function fly(to, seconds) {
    stands?.go(to.n ?? 0, still || !seconds);
    if (still || !seconds) { here = to; turn = nod = turnTo = nodTo = 0; zoom = zoomTo = 1; return Promise.resolve(); }
    flight?.end(); const from = { eye: here.eye.clone(), yaw: here.yaw + turn, pitch: here.pitch + nod, fov: here.fov * zoom }; turn = nod = turnTo = nodTo = 0; zoom = zoomTo = 1;
    return new Promise((end) => { flight = { from, to, t: 0, d: seconds, swing: nearest(to.yaw - from.yaw), rise: Math.min(.35, from.eye.distanceTo(to.eye) * .1), end }; });
  }
  function frame(now) {
    raf = 0; const gap = now - last, dt = Math.min(.05, gap / 1000 || .016); last = now; clock += dt;
    // on a slower machine, draw a little smaller rather than stutter
    if (gap > 4 && gap < 120) { pace += (gap - pace) * .05; if (++drawn > 60 && pace > 28 && fine > .8) { fine *= .86; drawn = 0; pace = 16; resize(); } }
    const k = 1 - Math.exp(-dt * 7), slow = 1 - Math.exp(-dt * 2.2);
    if (flight) {
      const f = flight; f.t = Math.min(1, f.t + dt / f.d); const e = ease(f.t), look = ease(clamp(f.t * 1.12, 0, 1));
      here = { eye: f.from.eye.clone().lerp(f.to.eye, e), yaw: f.from.yaw + f.swing * look, pitch: mix(f.from.pitch, f.to.pitch, look), fov: mix(f.from.fov, f.to.fov, e) }; here.eye.y += Math.sin(Math.PI * e) * f.rise;
      if (f.t >= 1) { here = f.to; flight = null; f.end(); }
    }
    turn += (turnTo - turn) * k; nod += (nodTo - nod) * k; zoom += (zoomTo - zoom) * k; lean = lean.map((v, i) => v + (leanTo[i] - v) * slow); evening += (eveningTo - evening) * (still ? 1 : 1 - Math.exp(-dt * 1.4)); glow = glow.map((v, i) => v + (glowTo[i] - v) * (still ? 1 : 1 - Math.exp(-dt * 5)));
    const yaw = here.yaw + turn - lean[0] * 5 * RAD, pitch = clamp(here.pitch + nod - lean[1] * 3 * RAD, -55 * RAD, 50 * RAD), tall = clamp(1.25 / camera.aspect, 1, 1.55);
    camera.position.copy(here.eye); camera.position.x += Math.cos(yaw) * lean[0] * SWAY; camera.position.z -= Math.sin(yaw) * lean[0] * SWAY; camera.position.y -= lean[1] * SWAY * .43;
    camera.rotation.set(pitch, yaw, 0, 'YXZ'); camera.fov = clamp(here.fov * zoom * (camera.aspect < 1.25 ? Math.min(tall, 1.22) : 1), 18, 82); camera.updateProjectionMatrix(); camera.updateMatrixWorld();
    u.time.value = still ? 3 : clock; u.evening.value = evening; u.flicker.value = still ? 1 : 1 + .018 * Math.sin(clock * 6.1) + .012 * Math.sin(clock * 9.7); u.seats.value = glow.map((v) => v * (still ? .8 : .78 + .22 * Math.sin(clock * 2.4)));
    const fading = stands?.step(dt, flight ? ease(flight.t) : 1, still);
    ink.draw(scene, camera, evening); onMove();
    // a still room is only drawn when something changes
    const moving = flight || fading || Math.abs(turnTo - turn) + Math.abs(nodTo - nod) + Math.abs(zoomTo - zoom) + Math.abs(leanTo[0] - lean[0]) + Math.abs(leanTo[1] - lean[1]) > 1e-4 || evening !== eveningTo || glow.some((v, i) => Math.abs(v - glowTo[i]) > .001);
    if (shown && (!still || moving)) wake();
  }
  const wake = () => { if (!raf && shown) raf = requestAnimationFrame(frame); };
  function resize() { W = canvas.clientWidth || 1; H = canvas.clientHeight || 1; gl.setPixelRatio(Math.min(devicePixelRatio, small ? 1.75 : 2, Math.sqrt(4.2e6 / (W * H))) * fine); gl.setSize(W, H, false); ink.size(canvas.width, canvas.height, gl.getPixelRatio()); camera.aspect = W / H; wake(); }
  const watch = new ResizeObserver(resize), visible = () => { shown = !document.hidden && !resting; last = performance.now(); wake(); }, lost = (e) => { e.preventDefault(); cancelAnimationFrame(raf); shown = false; onLost(); };
  document.addEventListener('visibilitychange', visible); canvas.addEventListener('webglcontextlost', lost); watch.observe(canvas); resize();
  stands?.woken(wake); gl.compile(scene, camera); const v = new Vector3(), ray = new Raycaster(), boxes = R.seats.map((s) => ({ s, box: new Box3(new Vector3(...s.box[0]), new Vector3(...s.box[1])) })), hit = new Vector3();

  return {
    seats: R.seats, camera,
    /** the doorway: a step behind the first view, and then in */
    enter: () => { here = back; wake(); return fly(pose(R.arrive), 2.6); },
    arrive: () => { const p = fly(pose(R.arrive), 2.2); wake(); return p; },
    sit: (seat) => { const p = fly(pose(seat), clamp(1.3 + here.eye.distanceTo(new Vector3(...seat.eye)) * .28, 1.6, 3)); wake(); return p; },
    /** up to the front door, for the scenes outside */
    toDoor: () => { const p = R.door ? fly(pose(R.door), 3.4) : Promise.resolve(); wake(); return p; },
    /** stop drawing for a while, and start again */
    rest(r) { resting = r; visible(); },
    highlight(n) { glowTo = glowTo.map((_, i) => (i === n ? 1 : 0)); wake(); },
    light(e, now) { eveningTo = e; if (now) evening = e; wake(); },
    look(dx, dy) { if (flight) return; const s = camera.fov * RAD / H; turnTo = clamp(turnTo + dx * s, -TURN, TURN); nodTo = clamp(nodTo + dy * s, DOWN - Math.min(0, here.pitch), UP); wake(); },
    lean(x, y) { if (still) return; leanTo = [clamp(x, -1, 1), clamp(y, -1, 1)]; wake(); },
    zoom(f) { if (flight) return; zoomTo = clamp(zoomTo * f, .5, 1.18); wake(); },
    zoomed: () => zoomTo,
    /** where a point of the room is on the screen; null when it is behind you */
    place(p) { v.set(...p).applyMatrix4(camera.matrixWorldInverse); if (v.z > -.35) return null; const far = -v.z; v.applyMatrix4(camera.projectionMatrix); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, far }; },
    /** the seat under a point of the screen */
    seatAt(x, y) { ray.setFromCamera(new Vector2(x / W * 2 - 1, 1 - y / H * 2), camera); let best = null, d = 1e9; for (const { s, box } of boxes) { if (box.containsPoint(ray.ray.origin)) continue; if (ray.ray.intersectBox(box, hit)) { const q = hit.distanceTo(ray.ray.origin); if (q < d) { d = q; best = s; } } } return best; },
    close() { shown = false; cancelAnimationFrame(raf); watch.disconnect(); document.removeEventListener('visibilitychange', visible); canvas.removeEventListener('webglcontextlost', lost); flight?.end(); flight = null; scene.clear(); dispose(); },
  };
}
// painted colours are used as they are, without conversion to light
const hex = (s) => { const n = parseInt(s.slice(1), 16), c = new Color(); c.r = (n >> 16) / 255; c.g = (n >> 8 & 255) / 255; c.b = (n & 255) / 255; return c; };
