/* The last touch on a painted room: a pen goes round everything, and shade gathers where things meet. Both are worked out from how
   far away each spot is, so the line follows the real shapes as you move, and walls, chairs and leaves are all drawn by one hand. */
import { Scene, OrthographicCamera, Mesh, PlaneGeometry, ShaderMaterial, WebGLRenderTarget, DepthTexture, UnsignedIntType, Vector2, Matrix4, Vector3 } from 'three';

const COMMON = `uniform sampler2D depth; uniform vec2 texel, reach; uniform float near, far; varying vec2 vUv;
  // one over the distance: on any flat surface it changes evenly across the screen, so only folds and outlines stand out
  float q(vec2 p) { return (far - texture2D(depth, p).r * (far - near)) / (near * far); }`;
/* shade: how much of what is close by stands in front. It is soft, so half the size will do */
const SHADE = `${COMMON}
  void main() {
    vec2 at = (floor(vUv / texel) + .5) * texel; float c = q(at), z = 1. / c, dark = 0.; vec2 size = .42 / (z * reach * 2.);
    if (z < 30.) for (int i = 0; i < TAPS; i++) { float f = (float(i) + .6) / float(TAPS), t = .4 + float(i) * 2.399963; vec2 o = floor(vec2(cos(t), sin(t)) * f * size / texel + .5) * texel; float q1 = q(at + o), q2 = q(at - o), bend = (q1 + q2 - 2. * c) * z * z; dark += clamp(bend / (.42 * f) * 1.5, 0., 1.) * smoothstep(.9, .3, (q1 - c) * z * z) * smoothstep(.9, .3, (q2 - c) * z * z); }
    gl_FragColor = vec4(vec3(dark / float(TAPS) * smoothstep(30., 14., z)), 1.);
  }`;
const FRAG = `${COMMON} uniform sampler2D paint, dusk; uniform vec3 eye; uniform mat4 out_; uniform float pen, line, shade, deep, rich, tone, evening;
  float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float noise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
  // the same between pixels; blended by hand, as rounding to the nearest pixel would leave marks on flat floors
  float s(vec2 p) { vec2 g = p / texel - .5, i = floor(g), f = g - i; p = (i + .5) * texel; return mix(mix(q(p), q(p + vec2(texel.x, 0.)), f.x), mix(q(p + vec2(0., texel.y)), q(p + texel), f.x), f.y); }
  float side(float v) { return v > 0. ? v : -v * .45; }
  float wide(vec2 d, float c) { vec2 w = floor(d * 2.2 / texel + .5) * texel; return side(2. * c - q(vUv + w) - q(vUv - w)) / c; }
  float fold(vec2 d, float c) { return side(2. * c - s(vUv + d) - s(vUv - d)) / c; }
  void main() {
    float c = q(vUv), z = 1. / c, away = smoothstep(2.5, 8., z), ink = 0.;
    vec2 n = vUv * 2. - 1.; vec3 at = eye + mat3(out_) * vec3(n * reach, -1.) * z; vec2 w = at.xz + at.y * vec2(.83, 1.31);
    // the pen leans harder in some places than in others, and more lightly far away
    float r = max(1., pen * mix(.8, 1.1, noise(w * 5.)) * mix(1., .7, smoothstep(2., 7., z))), angle = r * texel.y * reach.y * 2., least = mix(.8, 4., away);
    vec2 a = vec2(texel.x, 0.) * r, b = vec2(0., texel.y) * r, e = (a + b) * .7, f = (a - b) * .7;
    // a line must still hold a little further out: otherwise it is only a crack between two books, thinner than the pen, and would come out as dots.
    // Most of a room is flat, and stops here
    vec4 far4 = vec4(wide(a, c), wide(b, c), wide(e, c), wide(f, c));
    if (max(max(far4.x, far4.y), max(far4.z, far4.w)) > least * angle) { vec4 by = min(far4, vec4(fold(a, c), fold(b, c), fold(e, c), fold(f, c))) / angle; ink = smoothstep(least, mix(4.5, 11., away), max(max(by.x, by.y), max(by.z, by.w))) * (.62 + .38 * noise(w * 23. + 7.)) * line * smoothstep(34., 9., z) * mix(1., .55, smoothstep(1.8, 5., z)); }
    vec3 col = texture2D(paint, vUv).rgb; float l = dot(col, vec3(.3, .59, .11));
    col = mix(vec3(l), col, 1. + rich); col = max(col, 0.); if (tone > 0.) col = pow(col, 1. + tone * vec3(.75, 1., 1.15)); // richer washes, with the paper left bright
    col = mix(col, col * col * (3. - 2. * col), deep);
    col *= mix(vec3(1.), vec3(.42, .33, .33), clamp(texture2D(dusk, vUv).r * shade, 0., .8));
    col = mix(col, mix(vec3(.17, .115, .095), vec3(.09, .065, .075), evening), clamp(ink, 0., .92));
    gl_FragColor = vec4(col, 1.);
  }`;

/** Draws a scene through the pen. `look`: line 0..1, shade 0..1, deep (contrast) 0..1, rich (colour) 0.., tone (body in the washes) 0.. */
export function inkPass(gl, small, { line = .8, shade = .9, deep = .15, rich = .08, tone = 0 } = {}) {
  const target = new WebGLRenderTarget(1, 1, { samples: small ? 4 : 2 }); target.depthTexture = new DepthTexture(1, 1, UnsignedIntType); const half = new WebGLRenderTarget(1, 1, { depthBuffer: false });
  const u = { paint: { value: target.texture }, depth: { value: target.depthTexture }, dusk: { value: half.texture }, texel: { value: new Vector2() }, reach: { value: new Vector2() }, eye: { value: new Vector3() }, out_: { value: new Matrix4() }, near: { value: .06 }, far: { value: 80 }, pen: { value: 1 }, line: { value: line }, shade: { value: shade }, deep: { value: deep }, rich: { value: rich }, tone: { value: tone }, evening: { value: 0 } };
  const paper = (fragmentShader) => new ShaderMaterial({ uniforms: u, vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader, depthTest: false, depthWrite: false });
  const pen = paper(FRAG), soft = paper(SHADE.replaceAll('TAPS', small ? '10' : '16')), geo = new PlaneGeometry(2, 2), sheet = new Scene(), flat = new OrthographicCamera(-1, 1, 1, -1, 0, 1), page = new Mesh(geo, pen); page.frustumCulled = false; sheet.add(page);
  return {
    size(w, h, ratio) { target.setSize(w, h); half.setSize(Math.ceil(w / 2), Math.ceil(h / 2)); u.texel.value.set(1 / w, 1 / h); u.pen.value = Math.max(.8, ratio * 1.05); },
    draw(scene, camera, evening) {
      const t = Math.tan(camera.fov * Math.PI / 360); u.reach.value.set(t * camera.aspect, t); u.eye.value.copy(camera.position); u.out_.value.copy(camera.matrixWorld); u.near.value = camera.near; u.far.value = camera.far; u.evening.value = evening;
      gl.setRenderTarget(target); gl.render(scene, camera); page.material = soft; gl.setRenderTarget(half); gl.render(sheet, flat); page.material = pen; gl.setRenderTarget(null); gl.render(sheet, flat);
    },
    dispose() { target.depthTexture.dispose(); target.dispose(); half.dispose(); pen.dispose(); soft.dispose(); geo.dispose(); },
  };
}
