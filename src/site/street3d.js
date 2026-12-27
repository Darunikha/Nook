/* The café street as a small 3D stage set.

   Nothing here is redrawn: the painting itself is the paint on every surface. tools/illustrations/street3d worked out how
   far away each brushstroke is and lifted the picture into four pieces, each with its own relief:
     far (the end of the lane and the sky), walls (houses and road), mid (lamp, balcony, pots, a chair), front (table, chair, baskets).
   Each vertex is pushed out along the line of sight it was painted on, so from straight ahead the set lines up into exactly
   the original picture, and from anywhere else you see round things. */
import { Scene, PerspectiveCamera, WebGLRenderer, ShaderMaterial, BufferGeometry, BufferAttribute, Mesh, Texture, Vector2, NoColorSpace, LinearMipmapLinearFilter, LinearSRGBColorSpace } from 'three';

const files = import.meta.glob('../art/street3d/*.webp', { eager: true, query: '?url', import: 'default' });
const url = (name) => files[`../art/street3d/${name}.webp`];

const W = 1376, H = 768, FOV = 35, MAX_NEARNESS = 7;
const TILE = { far: [0, 0], walls: [1, 0], mid: [0, 1], front: [1, 1] }; // where each piece sits in depth.webp
const distance = (nearness) => 1 / (.227 + .115 * nearness);
const PIVOT = distance(2.5); // the view turns about a point a little way down the lane
const RAD = Math.PI / 180;

const load = async (src) => { const img = new Image(); img.src = src; await img.decode(); return img; };

function texture(img, anisotropy) {
  const t = new Texture(img);
  t.colorSpace = NoColorSpace; t.generateMipmaps = true; t.minFilter = LinearMipmapLinearFilter; t.anisotropy = anisotropy; t.needsUpdate = true;
  return t;
}

/** Read the relief map into a sampler: nearness(piece, u, v), with v measured from the top. */
function relief(img) {
  const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
  const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(img, 0, 0);
  const px = x.getImageData(0, 0, c.width, c.height).data, w = c.width / 2, h = c.height / 2;
  return (piece, u, v) => {
    const [tx, ty] = TILE[piece], fx = Math.min(w - 1.001, u * w), fy = Math.min(h - 1.001, v * h), x0 = Math.floor(fx), y0 = Math.floor(fy), a = fx - x0, b = fy - y0;
    const at = (i, j) => px[((ty * h + y0 + j) * c.width + tx * w + x0 + i) * 4];
    return ((at(0, 0) * (1 - a) + at(1, 0) * a) * (1 - b) + (at(0, 1) * (1 - a) + at(1, 1) * a) * b) / 255 * MAX_NEARNESS;
  };
}

/** Which grid cells of a piece have any paint in them, so empty air costs nothing. */
function painted(img, cols, rows) {
  const c = document.createElement('canvas'); c.width = cols; c.height = rows;
  const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, cols, rows);
  const px = x.getImageData(0, 0, cols, rows).data;
  return (i, j) => { for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) { const p = i + a, q = j + b; if (p >= 0 && q >= 0 && p < cols && q < rows && px[(q * cols + p) * 4 + 3] > 2) return true; } return false; };
}

function build(piece, img, near, step) {
  const cols = Math.round(W / step), rows = Math.round(H / step), has = piece === 'walls' ? () => true : painted(img, cols, rows);
  const half = Math.tan(FOV / 2 * RAD), id = new Int32Array((cols + 1) * (rows + 1)).fill(-1), pos = [], uv = [], index = [];
  const vertex = (i, j) => {
    const k = j * (cols + 1) + i;
    if (id[k] < 0) {
      const u = i / cols, v = j / rows, z = distance(near(piece, u, v));
      id[k] = pos.length / 3;
      pos.push((u * 2 - 1) * half * W / H * z, (1 - v * 2) * half * z, -z); uv.push(u, 1 - v);
    }
    return id[k];
  };
  for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) if (has(i, j)) { const a = vertex(i, j), b = vertex(i + 1, j), c = vertex(i, j + 1), d = vertex(i + 1, j + 1); index.push(a, c, b, b, c, d); }
  const g = new BufferGeometry();
  g.setAttribute('position', new BufferAttribute(new Float32Array(pos), 3)); g.setAttribute('uv', new BufferAttribute(new Float32Array(uv), 2)); g.setIndex(new BufferAttribute(new Uint32Array(index), 1));
  return g;
}

const VERTEX = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }';
/* The painted light stays as painted. As you lean, a soft light leans too: rounded things turn toward it, and whatever
   stands in front leaves a faint shadow on what is behind. Both vanish when you look straight on. */
const FRAGMENT = `
  uniform sampler2D map, depth, front, mid; uniform vec2 tile, lean; uniform float behindFront, behindMid; varying vec2 vUv;
  float near(vec2 p) { p.y = 1. - p.y; p = clamp(p, .003, .997); p = (p + tile) * .5; return texture2D(depth, vec2(p.x, 1. - p.y)).r; }
  void main() {
    vec4 c = texture2D(map, vUv);
    if (c.a < .004) discard;
    vec2 e = vec2(.0045, .008);
    vec2 slope = vec2(near(vUv + vec2(e.x, 0.)) - near(vUv - vec2(e.x, 0.)), near(vUv + vec2(0., e.y)) - near(vUv - vec2(0., e.y)));
    slope /= 1. + 14. * length(slope);
    float light = clamp(dot(slope, lean) * 1.5, -.07, .07);
    float amount = min(1., length(lean) * 1.6);
    float shade = behindFront * texture2D(front, vUv + lean * vec2(.009, .014), 5.).a + behindMid * texture2D(mid, vUv + lean * vec2(.005, .009), 4.6).a;
    vec3 tint = mix(vec3(1.), vec3(.72, .68, .76), clamp(shade, 0., 1.) * .42 * amount);
    float paint = 1. - smoothstep(.93, 1., min(c.r, min(c.g, c.b)));   // bare paper takes no light
    gl_FragColor = vec4(mix(c.rgb, c.rgb * (1. + light) * tint, paint), c.a);
  }`;

/** Bring the street in `box` to life. Resolves once the first frame is drawn; rejects if this device can't. */
export async function mountStreet3D(box, { still = false } = {}) {
  const img = box.querySelector('img'), steam = box.querySelector('.steam');
  const canvas = document.createElement('canvas');
  canvas.setAttribute('aria-hidden', 'true');
  const renderer = new WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'low-power' });
  renderer.outputColorSpace = LinearSRGBColorSpace; // the painting's colours go to the screen untouched
  renderer.setClearColor(0xffffff, 1);
  const small = Math.min(innerWidth, screen.width) * Math.min(devicePixelRatio, 2) < 1500 && innerWidth > 640, size = small || renderer.capabilities.maxTextureSize < 4096 ? 1376 : 2064;
  const names = ['far', 'walls', 'mid', 'front'];
  const [depthImg, ...paint] = await Promise.all([load(url('depth')), ...names.map((n) => load(url(`${n}-${size}`)))]);
  const near = relief(depthImg), scene = new Scene(), camera = new PerspectiveCamera(FOV, W / H, .1, 30);
  const maps = paint.map((p) => texture(p, Math.min(4, renderer.capabilities.getMaxAnisotropy()))), depth = texture(depthImg, 1), lean = new Vector2();
  depth.generateMipmaps = false; depth.minFilter = depth.magFilter;
  const coarse = matchMedia('(pointer: coarse)').matches;
  names.forEach((n, i) => {
    const mesh = new Mesh(build(n, paint[i], near, n === 'far' ? 8 : coarse ? 4 : 3), new ShaderMaterial({
      vertexShader: VERTEX, fragmentShader: FRAGMENT, transparent: true, depthTest: false, depthWrite: false,
      uniforms: { map: { value: maps[i] }, depth: { value: depth }, front: { value: maps[3] }, mid: { value: maps[2] }, tile: { value: new Vector2(...TILE[n]) }, lean: { value: lean }, behindFront: { value: n === 'front' ? 0 : 1 }, behindMid: { value: n === 'walls' ? 1 : 0 } },
    }));
    mesh.frustumCulled = false; mesh.renderOrder = i; scene.add(mesh);
  });

  /* fit the view to the flat picture underneath, crop and all, with a little room round the edge for things to move into */
  let fit = 1;
  function resize() {
    const w = box.clientWidth, h = box.clientHeight;
    if (!w || !h) return;
    fit = Math.max(w / W, h / H);
    const iw = W * fit, ih = H * fit, [px, py] = getComputedStyle(img).objectPosition.split(' ').map((v) => parseFloat(v) / 100);
    const mx = Math.round(Math.min(90, w * .06)), top = Math.round(h * .03), foot = Math.round(h * .07);
    renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    renderer.setSize(w + mx * 2, h + top + foot);
    Object.assign(canvas.style, { left: `${-mx}px`, top: `${-top}px` });
    camera.setViewOffset(iw, ih, -(w - iw) * px - mx, -(h - ih) * py - top, w + mx * 2, h + top + foot);
    draw();
  }

  const view = { x: 0, y: 0 }, aim = { x: 0, y: 0 }, drag = { x: 0, y: 0 };
  const cupAt = { u: 408 / W, v: 545 / H }, cupZ = distance(near('front', cupAt.u, cupAt.v));
  function draw() {
    const ax = view.x * RAD, ay = view.y * RAD;
    camera.position.set(Math.sin(ax) * PIVOT, Math.sin(ay) * PIVOT, -PIVOT + Math.cos(ax) * Math.cos(ay) * PIVOT);
    camera.lookAt(0, 0, -PIVOT);
    lean.set(view.x / 4, view.y / 4);
    renderer.render(scene, camera);
    if (steam) { // keep the steam on its cup
      const f = H * fit / 2 / Math.tan(FOV / 2 * RAD), k = f * (1 / cupZ - 1 / PIVOT) * PIVOT;
      steam.style.transform = `translate(${-Math.tan(ax) * k}px, ${Math.tan(ay) * k}px)`;
    }
  }

  let frame = 0, last = 0, seen = true;
  const t0 = performance.now();
  function tick(now) {
    frame = 0;
    const dt = Math.min(.05, (now - last) / 1000 || .016), t = (now - t0) / 1000;
    last = now;
    // a slow breath of movement, so the depth shows before anyone touches it
    const idle = still ? [0, 0] : [Math.sin(t * .42) * 1.15, Math.sin(t * .31 + 1) * .35];
    const tx = Math.max(-4.2, Math.min(4.2, aim.x + drag.x + idle[0])), ty = Math.max(-1.6, Math.min(2.2, aim.y + drag.y + idle[1])), ease = 1 - Math.exp(-dt * 4.5);
    view.x += (tx - view.x) * ease; view.y += (ty - view.y) * ease;
    draw();
    if (!still || Math.abs(tx - view.x) + Math.abs(ty - view.y) > .004) wake();
  }
  function wake() { if (!frame && seen && !document.hidden) frame = requestAnimationFrame(tick); }

  /* moving the pointer leans the view; dragging looks further round, and it settles back when let go */
  let from = null;
  const clean = new AbortController(), on = (target, type, fn) => target.addEventListener(type, fn, { signal: clean.signal });
  on(window, 'pointermove', (e) => {
    if (from) { drag.x = Math.max(-4.5, Math.min(4.5, (from.x - e.clientX) / box.clientWidth * 14)); drag.y = Math.max(-1.4, Math.min(1.8, (e.clientY - from.y) / box.clientHeight * 5)); } else if (e.pointerType === 'mouse' && !still) { const r = box.getBoundingClientRect(); aim.x = Math.max(-1, Math.min(1, ((e.clientX - r.left) / r.width - .5) * 2)) * 2.3; aim.y = Math.max(-1, Math.min(1, (.5 - (e.clientY - r.top) / r.height) * 2)) * .9; } else return;
    wake();
  });
  on(box, 'pointerdown', (e) => { if (e.button) return; from = { x: e.clientX, y: e.clientY }; box.classList.add('held'); });
  const release = () => { if (from) { from = null; drag.x = drag.y = 0; box.classList.remove('held'); wake(); } };
  on(window, 'pointerup', release); on(window, 'pointercancel', release);
  on(document.documentElement, 'pointerleave', () => { aim.x = aim.y = 0; wake(); });
  on(document, 'visibilitychange', wake);
  on(box, 'dragstart', (e) => e.preventDefault());
  const sizes = new ResizeObserver(resize), sight = new IntersectionObserver(([e]) => { seen = e.isIntersecting; wake(); });
  sizes.observe(box); sight.observe(box);

  function dispose() {
    clean.abort(); sizes.disconnect(); sight.disconnect(); cancelAnimationFrame(frame); seen = false;
    scene.traverse((o) => { o.geometry?.dispose(); o.material?.dispose(); }); [...maps, depth].forEach((t) => t.dispose()); renderer.dispose(); canvas.remove();
    box.classList.remove('is-3d'); if (steam) steam.style.transform = '';
  }
  // if the graphics card drops out, the flat painting is still there underneath
  on(canvas, 'webglcontextlost', dispose);

  resize();
  box.append(canvas); if (steam) box.append(steam);
  box.classList.add('is-3d');
  wake();
  return { dispose, look: (x, y) => { still = true; view.x = x; view.y = y; aim.x = x; aim.y = y; drag.x = drag.y = 0; draw(); } };
}
