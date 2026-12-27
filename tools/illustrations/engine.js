// A small ink-and-watercolour painter for Nook's illustrations. Everything is seeded, so a scene always comes out the same.
/* exported P */
const P = (() => {
  let W, H, cv, cx, px, seed = 1;
  const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
  const rr = (a, b) => a + rnd() * (b - a);
  const hex = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));

  // tiling value noise, sampled as a field in 0..1
  const N = 256, grid = new Float32Array(N * N);
  const vn = (x, y) => {
    const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi;
    const u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy), g = (a, b) => grid[((b & 255) << 8) | (a & 255)];
    return (g(xi, yi) * (1 - u) + g(xi + 1, yi) * u) * (1 - v) + (g(xi, yi + 1) * (1 - u) + g(xi + 1, yi + 1) * u) * v;
  };
  const fbm = (x, y) => vn(x, y) * .55 + vn(x * 2.1 + 9, y * 2.1 + 4) * .28 + vn(x * 4.3 + 3, y * 4.3 + 7) * .17;

  function start(w, h, s) {
    W = w; H = h; seed = s;
    for (let i = 0; i < grid.length; i++) grid[i] = rnd();
    cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    cx = cv.getContext('2d', { willReadFrequently: true });
    cx.fillStyle = '#fff'; cx.fillRect(0, 0, W, H);
    document.body.append(cv);
  }
  const layer = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c.getContext('2d', { willReadFrequently: true }); };
  let ma, mb;

  // shapes are functions that add to a path; these make the common ones
  const poly = (...p) => (c) => { c.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); c.closePath(); };
  const box = (x, y, w, h) => poly(x, y, x + w, y, x + w, y + h, x, y + h);
  const oval = (x, y, a, b = a, r = 0) => (c) => { c.moveTo(x + a * Math.cos(r), y + a * Math.sin(r)); c.ellipse(x, y, a, b, r, 0, 7); };
  const many = (...f) => (c) => f.flat().forEach((g) => g(c));
  const arch = (x, y, w, h, k = 1) => (c) => { const r = w / 2; c.moveTo(x, y + h); c.lineTo(x, y + r * k); c.ellipse(x + r, y + r * k, r, r * k, 0, Math.PI, 0); c.lineTo(x + w, y + h); c.closePath(); };

  /* wash: a layer of pigment. It pools at its edges, drifts between two colours, granulates and leaves flecks of bare paper. */
  function wash(shape, a, o = {}) {
    const { b = a, k = .9, edge = .5, fleck = 0, rough = 5, over = false, scale = 130, soft = 0, fade } = o;
    ma ||= layer(); mb ||= layer();
    ma.clearRect(0, 0, W, H); ma.fillStyle = '#000'; ma.filter = soft ? `blur(${soft}px)` : 'none';
    ma.beginPath(); shape(ma); ma.fill(o.rule || 'nonzero'); ma.filter = 'none';
    mb.clearRect(0, 0, W, H); mb.filter = 'blur(5px)'; mb.drawImage(ma.canvas, 0, 0); mb.filter = 'none';
    const m = ma.getImageData(0, 0, W, H).data, bl = mb.getImageData(0, 0, W, H).data, img = cx.getImageData(0, 0, W, H), d = img.data;
    const A = hex(a), B = hex(b), off = rnd() * 200;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const i0 = (y * W + x) * 4;
      if (!bl[i0 + 3]) continue;
      const dx = Math.round((vn(x / 14 + off, y / 14) - .5) * rough), dy = Math.round((vn(x / 14, y / 14 + off) - .5) * rough);
      const sx = Math.min(W - 1, Math.max(0, x + dx)), sy = Math.min(H - 1, Math.max(0, y + dy)), j = (sy * W + sx) * 4;
      const cover = m[j + 3] / 255;
      if (!cover) continue;
      const n = fbm(x / scale + off, y / scale), n2 = fbm(x / 46 + off, y / 46 + 31), gr = vn(x / 1.7, y / 1.7);
      let t = k * (.62 + (n - .5) * 1.1 + (n2 - .5) * .42 + (gr - .5) * .14) + edge * Math.max(0, 1 - bl[j + 3] / 255 - .12) * .85;
      if (fade) t *= fade(x, y);
      if (fleck) t *= 1 - Math.min(1, Math.max(0, (vn(x / 21 + off * 3, y / 9) - (1 - fleck)) * 14));
      t = Math.max(0, Math.min(1.25, t)) * cover;
      const mix = Math.max(0, Math.min(1, (fbm(x / (scale * .8) + 60, y / (scale * .8) + off) - .5) * 3 + .5));
      for (let c = 0; c < 3; c++) {
        const base = over ? d[i0 + c] * (1 - cover) + 255 * cover : d[i0 + c];
        d[i0 + c] = base * Math.max(0, 1 - t * (1 - (A[c] * (1 - mix) + B[c] * mix) / 255));
      }
    }
    cx.putImageData(img, 0, 0);
  }
  const clear = (shape) => wash(shape, '#ffffff', { over: true });
  const shade = (shape, k = .4, o = {}) => wash(shape, '#7d7791', { b: '#8a7f86', k, edge: .15, ...o });
  // light lifts pigment back toward a warm glow
  function glow(x, y, r, c = '255,214,130', a = .55) {
    const g = cx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, `rgba(${c},${a})`); g.addColorStop(1, `rgba(${c},0)`);
    cx.save(); cx.globalCompositeOperation = 'soft-light'; cx.fillStyle = g; cx.fillRect(x - r, y - r, r * 2, r * 2);
    cx.globalCompositeOperation = 'screen'; cx.globalAlpha = .45; cx.fillRect(x - r, y - r, r * 2, r * 2); cx.restore();
  }

  /* ink: a dip-pen line that wavers and changes weight */
  const INK = '#33291f';
  function ink(pts, o = {}) {
    const { w = 2, wob = 1.6, color = INK, a = .9, skip = 0 } = o, off = rnd() * 200;
    cx.save(); cx.strokeStyle = color; cx.lineCap = 'round'; cx.globalAlpha = a;
    let len = 0, last = null;
    for (let i = 0; i < pts.length - 1; i++) {
      const [x1, y1] = pts[i], [x2, y2] = pts[i + 1], L = Math.hypot(x2 - x1, y2 - y1), n = Math.max(1, Math.round(L / 5));
      for (let s = i ? 1 : 0; s <= n; s++) {
        const t = s / n, l = len + L * t;
        const q = [x1 + (x2 - x1) * t + (vn(l / 28 + off, 3) - .5) * wob * 2, y1 + (y2 - y1) * t + (vn(l / 28 + off, 40) - .5) * wob * 2];
        if (last && !(skip && vn(l / 16 + off, 80) < skip)) { cx.lineWidth = w > 10 ? w * (.9 + vn(l / 90 + off, 120) * .2) : w * (.6 + vn(l / 34 + off, 120) * .8); cx.beginPath(); cx.moveTo(...last); cx.lineTo(...q); cx.stroke(); }
        last = q;
      }
      len += L;
    }
    cx.restore();
  }
  const L = (x1, y1, x2, y2, o) => ink([[x1, y1], [x2, y2]], o);
  const R = (x, y, w, h, o) => { L(x - 1, y, x + w + 2, y, o); L(x + w, y - 1, x + w, y + h + 1, o); L(x + w + 1, y + h, x - 2, y + h, o); L(x, y + h + 1, x, y - 2, o); };
  const curve = (x1, y1, a, b, c, d, x2, y2, n = 24) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n, u = 1 - t; return [u * u * u * x1 + 3 * u * u * t * a + 3 * u * t * t * c + t * t * t * x2, u * u * u * y1 + 3 * u * u * t * b + 3 * u * t * t * d + t * t * t * y2]; });
  const C = (x1, y1, a, b, c, d, x2, y2, o) => ink(curve(x1, y1, a, b, c, d, x2, y2), o);
  const ring = (x, y, a, b = a, from = 0, to = Math.PI * 2) => Array.from({ length: 33 }, (_, i) => { const t = from + (to - from) * i / 32; return [x + a * Math.cos(t), y + b * Math.sin(t)]; });
  const E = (x, y, a, b, o = {}) => ink(ring(x, y, a, b, o.from, o.to), o);
  const A = (x, y, w, h, k = 1, o) => ink([[x, y + h], ...ring(x + w / 2, y + w / 2 * k, w / 2, w / 2 * k, Math.PI, Math.PI * 2), [x + w, y + h]], o);

  /* leaves and blossom: dabs in three tones inside a list of blobs [x, y, rx, ry], then loose pen loops */
  function leaves(blobs, o = {}) {
    const { tones = ['#a9b95f', '#6f9147', '#3f6a3c'], size = 7, density = 1, loops = 1, over = true, w = 1.5 } = o;
    const at = ([x, y, a, b = a], pull = 1) => { const t = rnd() * 6.283, r = Math.sqrt(rnd()) * pull; return [x + Math.cos(t) * a * r, y + Math.sin(t) * b * r]; };
    const dabs = (n, s, dy = 0, pull = 1) => { const f = []; for (const bl of blobs) { const m = Math.round(bl[2] * (bl[3] ?? bl[2]) / (s * s) * n * density); for (let i = 0; i < m; i++) { const [x, y] = at(bl, pull); f.push(oval(x, y + dy * (bl[3] ?? bl[2]), s * rr(.7, 1.4), s * rr(.4, .8), rnd() * 3.1)); } } return many(f); };
    wash(dabs(2.3, size * 1.25), tones[0], { b: tones[1], k: 1, over, edge: .35, rough: 6, scale: 60 });
    wash(dabs(1.05, size, .14, .95), tones[1], { b: tones[2], k: .8, edge: .45, scale: 60 });
    wash(dabs(.5, size * .85, .32, .8), tones[2], { k: .95, edge: .3 });
    for (const bl of blobs) {
      const n = Math.round(bl[2] * (bl[3] ?? bl[2]) / (size * size) * .55 * loops * density);
      for (let i = 0; i < n; i++) { const [x, y] = at(bl, 1.08), r = size * rr(.6, 1.15), t = rnd() * 6; ink(ring(x, y, r, r * .6, t, t + rr(2.4, 4.6)).filter((_, q) => q % 4 === 0), { w, wob: 1.4 }); }
    }
  }
  function flowers(blobs, c1, c2, o = {}) {
    const { size = 6, density = 1, w = 1.2, centre } = o, f = [], g = [], e = [];
    for (const [x, y, a, b = a] of blobs) {
      const n = Math.max(3, Math.round(a * b / (size * size) * .42 * density));
      for (let i = 0; i < n; i++) {
        const t = rnd() * 6.283, r = Math.sqrt(rnd()), X = x + Math.cos(t) * a * r, Y = y + Math.sin(t) * b * r, s = size * rr(.75, 1.25);
        for (let p = 0; p < 5; p++) f.push(oval(X + Math.cos(p * 1.257 + t) * s * .6, Y + Math.sin(p * 1.257 + t) * s * .55, s * .55));
        g.push(oval(X, Y + s * .2, s * .36)); e.push([X, Y, s, t]);
      }
    }
    wash(many(f), c1, { b: c2, k: 1.05, over: true, edge: .4, rough: 3, scale: 40 });
    wash(many(g), centre || c2, { k: .9, edge: .2 });
    for (const [x, y, s, t] of e) if (rnd() < .75) ink(ring(x, y, s, s * .9, t, t + rr(2.5, 5)).filter((_, q) => q % 3 === 0), { w, wob: 1.8 });
  }

  /* furniture of a street */
  function pot(x, y, w, h, c = '#c4714a') {
    const p = poly(x - w / 2, y, x + w / 2, y, x + w * .38, y + h, x - w * .38, y + h);
    wash(many(p, box(x - w * .56, y - h * .16, w * 1.12, h * .24)), c, { b: '#a9573a', over: true, k: 1.05 });
    shade(poly(x + w * .05, y, x + w / 2, y, x + w * .38, y + h, x + w * .1, y + h), .5);
    R(x - w * .56, y - h * .16, w * 1.12, h * .24, { w: 1.7 });
    L(x - w / 2, y + h * .08, x - w * .38, y + h); L(x + w / 2, y + h * .08, x + w * .38, y + h); L(x - w * .38, y + h, x + w * .38, y + h, { w: 2.4 });
  }
  function planter(x, y, w, h, c = '#a8643f') {
    wash(poly(x, y, x + w, y, x + w - 5, y + h, x + 5, y + h), c, { b: '#8a5034', over: true, k: 1.05 });
    ink([[x, y], [x + w, y], [x + w - 5, y + h], [x + 5, y + h], [x, y]], { w: 1.8 });
  }
  function panes(x, y, w, h, nx, ny, o = {}) {
    for (let i = 1; i < nx; i++) L(x + w * i / nx, y, x + w * i / nx, y + h, o);
    for (let i = 1; i < ny; i++) L(x, y + h * i / ny, x + w, y + h * i / ny, o);
  }
  function shutter(x, y, w, h, c = '#7f9a94', d = '#5f7f7c') {
    wash(box(x, y, w, h), c, { b: d, over: true, k: 1 }); R(x, y, w, h, { w: 1.8 }); L(x + w * .16, y + 6, x + w * .16, y + h - 6, { w: 1 }); L(x + w * .84, y + 6, x + w * .84, y + h - 6, { w: 1 });
    for (let q = y + 9; q < y + h - 6; q += 7) L(x + w * .18, q, x + w * .82, q + 1, { w: 1, a: .7, wob: .7 });
  }
  function stones(x, y, w, h, o = {}) {
    const { sz = 26, gap = .45, c = INK, persp = 1 } = o; // broken courses, larger toward the viewer
    for (let q = y, i = 0; q < y + h; i++) {
      const f = persp === 1 ? 1 : 1 + (persp - 1) * (q - y) / h, s = sz * f;
      for (let p = x + (i % 2) * s * .6 - s; p < x + w; p += s * rr(1.2, 1.9)) if (rnd() > gap && p > x - 4) {
        const e = Math.min(x + w, p + s * rr(.8, 1.3));
        L(p, q, e, q + rr(-1.5, 1.5), { w: 1.3 * f, a: .6, color: c }); if (rnd() < .55) L(e, q, e + rr(-2, 2), q + s * .5, { w: 1.2 * f, a: .55, color: c });
      }
      q += s * .52;
    }
  }
  function chair(x, y, s = 1, c = '#4b3a30', flip = 1) { // bentwood café chair, y is the floor
    const X = (v) => x + v * s * flip, Y = (v) => y - v * s, o = { w: 3.8 * s, color: c, wob: 1 };
    wash(oval(X(0), Y(62), 31 * s, 9 * s), '#9a6d4b', { over: true });
    E(X(0), Y(62), 31 * s, 9 * s, { w: 2.6 * s, color: c, wob: 1 });
    C(X(-29), Y(62), X(-40), Y(170), X(14), Y(172), X(8), Y(66), o); C(X(-20), Y(64), X(-26), Y(146), X(4), Y(146), X(0), Y(66), { ...o, w: 2.4 * s });
    L(X(-26), Y(58), X(-31), Y(0), o); L(X(27), Y(58), X(32), Y(0), o); L(X(-9), Y(54), X(-11), Y(9), { ...o, w: 2.8 * s }); L(X(13), Y(54), X(14), Y(9), { ...o, w: 2.8 * s });
    C(X(-29), Y(28), X(-10), Y(36), X(12), Y(36), X(30), Y(28), { ...o, w: 2 * s });
  }
  function cup(x, y, s = 1, c = '#fdf6ea') {
    wash(oval(x, y + 9 * s, 20 * s, 5 * s), c, { over: true, k: .6 }); E(x, y + 9 * s, 20 * s, 5 * s, { w: 1.5 });
    const b = poly(x - 12 * s, y - 8 * s, x + 12 * s, y - 8 * s, x + 7 * s, y + 8 * s, x - 7 * s, y + 8 * s);
    wash(b, c, { over: true, k: .5 }); shade(poly(x + 3 * s, y - 8 * s, x + 12 * s, y - 8 * s, x + 7 * s, y + 8 * s, x + 2 * s, y + 8 * s), .3);
    C(x - 12 * s, y - 8 * s, x - 11 * s, y + 10 * s, x + 11 * s, y + 10 * s, x + 12 * s, y - 8 * s, { w: 1.8, wob: .8 });
    wash(oval(x, y - 8 * s, 12 * s, 3.4 * s), '#7a4a2e', { over: true }); E(x, y - 8 * s, 12 * s, 3.4 * s, { w: 1.6, wob: .6 }); E(x + 14 * s, y - 1 * s, 5 * s, 5 * s, { w: 1.7, from: -1.6, to: 1.7, wob: .5 });
  }
  function table(x, y, w, h, s = 1) { // y is the top, h the drop to the floor
    shade(oval(x + 14, y + h + 4, w * .55, 11 * s), .55, { soft: 3 });
    L(x, y + 6, x, y + h - 14 * s, { w: 6 * s, color: '#40332b', wob: .6 });
    C(x, y + h - 18 * s, x - 8 * s, y + h - 4 * s, x - 22 * s, y + h - 6 * s, x - 34 * s, y + h + 2, { w: 4.5 * s, color: '#40332b' }); C(x, y + h - 18 * s, x + 8 * s, y + h - 4 * s, x + 22 * s, y + h - 6 * s, x + 34 * s, y + h + 2, { w: 4.5 * s, color: '#40332b' });
    wash(oval(x, y, w / 2, w * .11), '#e2bf8c', { b: '#cf9f68', over: true }); E(x, y, w / 2, w * .11, { w: 2.2 }); E(x, y + 4 * s, w / 2, w * .11, { w: 2, from: .05, to: 3.09 });
  }
  function word(t, x, y, size, o = {}) {
    cx.save(); cx.translate(x, y); cx.rotate(o.r || 0); cx.font = `${o.weight || 400} ${size}px ${o.font || '"Goudy Bookletter 1911", Georgia, serif'}`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.letterSpacing = `${o.sp ?? 3}px`;
    cx.fillStyle = o.color || INK; cx.globalAlpha = o.a || .92; cx.fillText(t, 0, 0); cx.restore();
  }
  function lamp(x, y, s = 1) { // hanging lantern, y is its top
    const b = poly(x - 13 * s, y + 14 * s, x + 13 * s, y + 14 * s, x + 8 * s, y + 44 * s, x - 8 * s, y + 44 * s);
    wash(b, '#fbd67c', { b: '#f3b54d', over: true, k: 1 }); ink([[x - 13 * s, y + 14 * s], [x + 13 * s, y + 14 * s], [x + 8 * s, y + 44 * s], [x - 8 * s, y + 44 * s], [x - 13 * s, y + 14 * s]], { w: 2.4 }); L(x, y + 14 * s, x, y + 44 * s, { w: 1.4 });
    wash(poly(x - 15 * s, y + 14 * s, x + 15 * s, y + 14 * s, x + 4 * s, y + 2 * s, x - 4 * s, y + 2 * s), '#4d4742', { over: true }); ink([[x - 15 * s, y + 14 * s], [x - 4 * s, y + 2 * s], [x + 4 * s, y + 2 * s], [x + 15 * s, y + 14 * s]], { w: 2 }); E(x, y - 2 * s, 3 * s, 4 * s, { w: 1.6 });
  }
  function books(x, y, w, h, tones = ['#a8544a', '#557a78', '#c99b4c', '#6d7f57', '#8b6a92', '#d8b48a', '#3f5870']) {
    for (let p = x; p < x + w - 4;) { const bw = rr(5, 11), bh = h * rr(.68, .98), c = tones[Math.floor(rnd() * tones.length)]; if (p + bw > x + w) break; wash(box(p, y + h - bh, bw, bh), c, { over: true, k: 1.05, edge: .2, rough: 2 }); L(p, y + h - bh, p, y + h, { w: 1, a: .7 }); L(p, y + h - bh, p + bw, y + h - bh, { w: 1, a: .7 }); p += bw + .5; }
    L(x, y + h, x + w, y + h, { w: 2.4 });
  }

  /* leave the sheet unpainted outside a ragged edge, with a few splashes */
  function finish(m = 30, o = {}) {
    const img = cx.getImageData(0, 0, W, H), d = img.data, { top = 1, right = 1, bottom = 1, left = 1 } = o;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const e = Math.min(left ? x : 1e4, right ? W - x : 1e4, top ? y : 1e4, bottom ? H - y : 1e4);
      if (e > m * 3) continue;
      const lim = m * (.15 + fbm(x / 70 + 11, y / 70 + 5) * 1.7) + (vn(x / 9, y / 9) - .5) * 7;
      const t = Math.max(0, Math.min(1, (e - lim) / 2.4)), i = (y * W + x) * 4, rim = Math.max(0, 1 - Math.abs(e - lim - 5) / 6) * .07;
      for (let c = 0; c < 3; c++) d[i + c] = 255 * (1 - t) + d[i + c] * (1 - rim) * t;
    }
    cx.putImageData(img, 0, 0);
  }
  return { start, rr, rnd, poly, box, oval, many, arch, wash, clear, shade, glow, ink, L, R, C, E, A, curve, ring, leaves, flowers, pot, planter, panes, shutter, stones, chair, cup, table, word, lamp, books, finish, INK, ctx: () => cx };
})();
