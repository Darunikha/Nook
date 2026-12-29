/* The last touch on a painted room: a pen goes round everything, and shade gathers where things meet. Both are worked out from how
   far away each spot is, so the line follows the real shapes as you move, and walls, chairs and leaves are all drawn by one hand. */
import { Scene, OrthographicCamera, Mesh, PlaneGeometry, ShaderMaterial, WebGLRenderTarget, DepthTexture, UnsignedIntType, Vector2, Matrix4, Vector3 } from 'three';

const FRAG = `uniform sampler2D paint, depth; uniform vec2 texel, reach; uniform vec3 eye; uniform mat4 out_; uniform float near, far, pen, line, shade, deep, rich, evening; varying vec2 vUv;
  float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float noise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
  // one over the distance: on any flat surface it changes evenly across the screen, so only folds and outlines stand out
  float q(vec2 p) { return (far - texture2D(depth, p).r * (far - near)) / (near * far); }
  // the same between pixels; blended by hand, as rounding to the nearest pixel would leave marks on flat floors
  float s(vec2 p) { vec2 g = p / texel - .5, i = floor(g), f = g - i; p = (i + .5) * texel; return mix(mix(q(p), q(p + vec2(texel.x, 0.)), f.x), mix(q(p + vec2(0., texel.y)), q(p + texel), f.x), f.y); }
  float fold(vec2 p, vec2 d, float c) { float v = (2. * c - s(p + d) - s(p - d)) / c; return v > 0. ? v : -v * .45; }
  void main() {
    float c = q(vUv), z = 1. / c; vec2 n = vUv * 2. - 1.; vec3 at = eye + mat3(out_) * vec3(n * reach, -1.) * z; float open = smoothstep(30., 14., z);
    vec2 w = at.xz + at.y * vec2(.83, 1.31); float slow = noise(w * 5.), fast = noise(w * 23. + 7.);
    // the pen leans harder in some places than in others, and more lightly far away
    vec2 p = vUv; float r = pen * mix(.7, 1.05, slow) * mix(1., .7, smoothstep(2., 7., z)), angle = r * texel.y * reach.y * 2.;
    vec2 a = vec2(texel.x, 0.) * r, b = vec2(0., texel.y) * r; float e = max(max(fold(p, a, c), fold(p, b, c)), max(fold(p, (a + b) * .7, c), fold(p, (a - b) * .7, c))) / angle;
    float ink = smoothstep(mix(.8, 4., smoothstep(2.5, 8., z)), mix(4.5, 11., smoothstep(2.5, 8., z)), e) * (.62 + .38 * fast) * line * smoothstep(34., 9., z);
    // shade: how much of what is close by stands in front
    float dark = 0., turn = .4; vec2 size = .42 / (z * reach * 2.);
    for (int i = 0; i < TAPS; i++) { float f = (float(i) + .6) / float(TAPS), t = turn + float(i) * 2.399963; vec2 o = vec2(cos(t), sin(t)) * f * size; o = floor(o / texel + .5) * texel; float q1 = q(vUv + o), q2 = q(vUv - o), bend = (q1 + q2 - 2. * c) * z * z; dark += clamp(bend / (.42 * f) * 1.5, 0., 1.) * smoothstep(.9, .3, (q1 - c) * z * z) * smoothstep(.9, .3, (q2 - c) * z * z); }
    dark = dark / float(TAPS) * open;
    vec3 col = texture2D(paint, vUv).rgb; float l = dot(col, vec3(.3, .59, .11));
    col = mix(vec3(l), col, 1. + rich); col = max(col, 0.); col = mix(col, col * col * (3. - 2. * col), deep);
    col *= mix(vec3(1.), vec3(.42, .33, .33), clamp(dark * shade, 0., .8));
    col = mix(col, mix(vec3(.17, .115, .095), vec3(.09, .065, .075), evening), clamp(ink, 0., .92));
    gl_FragColor = vec4(col, 1.);
  }`;

/** Draws a scene through the pen. `look`: line 0..1, shade 0..1, deep (contrast) 0..1, rich (colour) 0.. */
export function inkPass(gl, small, { line = .8, shade = .9, deep = .15, rich = .08 } = {}) {
  const target = new WebGLRenderTarget(1, 1, { samples: 4 }); target.depthTexture = new DepthTexture(1, 1, UnsignedIntType);
  const u = { paint: { value: target.texture }, depth: { value: target.depthTexture }, texel: { value: new Vector2() }, reach: { value: new Vector2() }, eye: { value: new Vector3() }, out_: { value: new Matrix4() }, near: { value: .06 }, far: { value: 80 }, pen: { value: 1 }, line: { value: line }, shade: { value: shade }, deep: { value: deep }, rich: { value: rich }, evening: { value: 0 } };
  const mat = new ShaderMaterial({ uniforms: u, vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: FRAG.replaceAll('TAPS', small ? '10' : '18'), depthTest: false, depthWrite: false }), geo = new PlaneGeometry(2, 2), sheet = new Scene(), flat = new OrthographicCamera(-1, 1, 1, -1, 0, 1), page = new Mesh(geo, mat); page.frustumCulled = false; sheet.add(page);
  return {
    size(w, h, ratio) { target.setSize(w, h); u.texel.value.set(1 / w, 1 / h); u.pen.value = Math.max(.8, ratio * 1.05); },
    draw(scene, camera, evening) {
      const t = Math.tan(camera.fov * Math.PI / 360); u.reach.value.set(t * camera.aspect, t); u.eye.value.copy(camera.position); u.out_.value.copy(camera.matrixWorld); u.near.value = camera.near; u.far.value = camera.far; u.evening.value = evening;
      gl.setRenderTarget(target); gl.render(scene, camera); gl.setRenderTarget(null); gl.render(sheet, flat);
    },
    dispose() { target.depthTexture.dispose(); target.dispose(); mat.dispose(); geo.dispose(); },
  };
}
