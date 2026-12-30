/* The drawing, seen from where it was drawn. For every place where you stand or sit there is one painting that goes all the way round
   (tools/interiors/stand.py). It is thrown from there on to the real room like a slide on to furniture: from that spot you see the pen
   and the washes exactly as they were laid, and as you move the room is as solid as ever. What the painter could not see from there
   shows the room's own paint. On the way between two places one drawing gives way to the other. */
import { Scene, Mesh, ShaderMaterial, CubeCamera, WebGLCubeRenderTarget, HalfFloatType, RedFormat, NearestFilter, DoubleSide, Vector3 } from 'three';

const LOW = -62, HIGH = 52, RAD = Math.PI / 180, SIDE = 1024; // degrees up that the pictures reach, as in stand.py
export const STAND = `uniform sampler2D standA, standB; uniform samplerCube reachA, reachB; uniform vec4 placeA, placeB; uniform float over;
  float close(vec4 place) { return 1. - smoothstep(.55, 1.5, distance(cameraPosition, place.xyz)); } // far from where it was made a drawing pulls out of shape
  float sees(samplerCube reach, vec3 d, float r) {
    // a line drawn round a chair lies half on what is behind it, so a spot counts as seen when it is seen from a hair to either side
    vec3 a = normalize(cross(d, abs(d.y) > .9 ? vec3(1., 0., 0.) : vec3(0., 1., 0.))), b = cross(a, d); float w = 2.2 / ${SIDE}.;
    float m = max(textureCube(reach, d).r, max(max(textureCube(reach, d + a * w).r, textureCube(reach, d - a * w).r), max(textureCube(reach, d + b * w).r, textureCube(reach, d - b * w).r)));
    return smoothstep(.09 + .02 * r, .04 + .01 * r, r - m);
  }
  vec4 thrown(sampler2D pic, samplerCube reach, vec4 place, vec3 at) {
    vec3 d = at - place.xyz; float r = length(d); d /= r; float turn = atan(-d.x, -d.z) - place.w; turn -= 6.2831853 * floor(turn / 6.2831853 + .5);
    vec2 p = vec2(.5 - turn / 6.2831853, (asin(clamp(d.y, -1., 1.)) - ${(LOW * RAD).toFixed(5)}) / ${((HIGH - LOW) * RAD).toFixed(5)}), dx = dFdx(p), dy = dFdy(p); dx.x -= floor(dx.x + .5); dy.x -= floor(dy.x + .5);
    vec4 c = textureGrad(pic, p, dx, dy); c.a *= sees(reach, d, r) * step(0., p.y) * step(p.y, 1.); return c;
  }
  vec3 drawn(vec3 c, vec3 at) {
    if (over < 1.) { vec4 a = thrown(standA, reachA, placeA, at); c = mix(c, a.rgb, a.a * close(placeA)); }
    if (over > 0.) { vec4 b = thrown(standB, reachB, placeB, at); c = mix(c, b.rgb, b.a * over * close(placeB)); }
    return c;
  }`;

/** `load(n)` gives the picture of place n; `places` are the poses it was painted from */
export function standPictures(gl, load, places) {
  const scene = new Scene(), low = { value: null }, span = { value: null };
  const far = new ShaderMaterial({ uniforms: { low, span }, side: DoubleSide, vertexShader: 'attribute vec4 q; uniform vec3 low, span; varying vec3 vP; void main() { vec4 p = viewMatrix * vec4(low + q.xyz / 65535. * span, 1.); vP = p.xyz; gl_Position = projectionMatrix * p; }', fragmentShader: 'varying vec3 vP; void main() { gl_FragColor = vec4(length(vP), 0., 0., 1.); }' });
  const slot = () => { const t = new WebGLCubeRenderTarget(SIDE, { type: HalfFloatType, format: RedFormat, minFilter: NearestFilter, magFilter: NearestFilter, generateMipmaps: false }); return { n: -1, reach: t, eye: new CubeCamera(.03, 80, t), pic: null }; };
  let a = slot(), b = slot(), target = 0, wanted = 0, over = 1, wake = () => {}, closed = false; const got = new Map();
  const u = { standA: { value: null }, standB: { value: null }, reachA: { value: a.reach.texture }, reachB: { value: b.reach.texture }, placeA: { value: null }, placeB: { value: null }, over: { value: 1 } };
  const place = places.map((v) => { const d = new Vector3(...v.look).sub(new Vector3(...v.eye)); return [...v.eye, Math.atan2(-d.x, -d.z)]; });
  const fetchOne = (n) => { if (!got.has(n)) got.set(n, load(n).catch((e) => { got.delete(n); throw e; })); return got.get(n); };
  const show = () => { u.standA.value = a.pic; u.standB.value = b.pic; u.reachA.value = a.reach.texture; u.reachB.value = b.reach.texture; u.placeA.value = place[Math.max(0, a.n)]; u.placeB.value = place[Math.max(0, b.n)]; u.over.value = over; };
  /** measure how far the eye reaches from there, and put the picture in the lantern */
  function put(s, n, pic) { if (s.pic && s.pic !== pic && s.pic !== (s === a ? b : a).pic) s.pic.dispose(); s.n = n; s.pic = pic; s.eye.position.set(...places[n].eye); s.eye.updateMatrixWorld(); if (scene.children.length) s.eye.update(gl, scene); }
  let first = null;
  return {
    uniforms: u,
    async first(n) { first = await fetchOne(n); a.n = b.n = n; a.pic = b.pic = first; show(); },
    shape(geometry, l, s) { low.value = l; span.value = s; const m = new Mesh(geometry, far); m.frustumCulled = false; scene.add(m); if (scene.children.length === 2) { put(b, 0, first); over = 1; show(); } },
    woken(f) { wake = f; },
    go(n, now) {
      wanted = n; if (b.n === n) { target = 1; return; }
      if (a.n === n && over < 1) { [a, b] = [b, a]; over = 1 - over; target = 1; show(); return; }
      fetchOne(n).then((pic) => {
        if (closed || wanted !== n || b.n === n) return;
        // whichever drawing shows more stays; the new one takes the other lantern
        if (over >= .5) [a, b] = [b, a]; put(b, n, pic); over = now ? 1 : 0; target = 1; show(); wake();
      }).catch((e) => console.warn('Nook could not fetch a drawing', e)); // the room's own paint still shows
    },
    /** one drawing gives way to the next around the middle of the way */
    step(dt, along, still) { if (over >= target) return false; if (still) over = 1; else if (along > .4) over = Math.min(1, over + dt / .8); u.over.value = over * over * (3 - 2 * over); return over < 1; },
    dispose() { closed = true; far.dispose(); a.reach.dispose(); b.reach.dispose(); got.forEach((p) => p.then((t) => t.dispose()).catch(() => {})); },
  };
}
