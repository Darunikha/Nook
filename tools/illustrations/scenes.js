/* Nook's postcard scenes. Units are pixels on the finished sheet. */
const { rr, rnd, poly, box, oval, many, arch, wash, clear, shade, glow, ink, L, R, C, E, A, leaves, flowers, pot, planter, panes, shutter, stones, chair, cup, table, word, lamp, books, finish } = P;
const PINKS = ['#f3a9b8', '#d9607f'], GERANIUM = ['#ee7d63', '#cf3d3c'], WISTERIA = ['#c9a3d8', '#8e63ad'];
const range = (n, f) => Array.from({ length: n }, (_, i) => f(i));

function paris() {
  // sky, and the far end of the street
  wash(box(0, 0, 1000, 1000), '#bcd6e2', { b: '#f6dcc0', k: .75, edge: 0, scale: 260 });
  wash(poly(128, 620, 150, 420, 160, 300, 166, 190, 172, 300, 182, 420, 206, 620, 184, 620, 167, 520, 150, 620), '#a9a3b4', { k: .8 });
  L(152, 420, 181, 420, { w: 1.6, a: .6 }); L(142, 505, 192, 505, { w: 1.6, a: .6 }); L(166, 190, 166, 160, { w: 1.5, a: .6 });
  for (let i = 0; i < 6; i++) { L(151 + i, 430 + i * 14, 182 + i, 442 + i * 14, { w: 1, a: .4 }); L(182 + i, 430 + i * 14, 151 - i, 442 + i * 14, { w: 1, a: .4 }); }
  wash(poly(0, 560, 60, 530, 110, 560, 110, 980, 0, 980), '#e8b98e', { b: '#d99a86' }); wash(poly(96, 640, 180, 610, 262, 640, 262, 960, 96, 960), '#f0d2a2', { b: '#e2b17e' });
  wash(poly(90, 640, 180, 580, 268, 640), '#8894a6'); ink([[92, 640], [180, 582], [262, 640]], { w: 1.6 });
  for (const [x, y] of [[20, 610], [64, 610], [20, 720], [64, 720], [122, 680], [172, 680], [222, 680], [122, 780], [172, 780], [222, 780]]) { wash(box(x, y, 22, 48), '#7f8797', { over: true, k: .8 }); R(x, y, 22, 48, { w: 1.2, a: .7 }); }
  // the building
  wash(box(262, 210, 660, 780), '#f3dfba', { b: '#eec49a', over: true, fleck: .06 });
  wash(poly(248, 212, 300, 40, 890, 40, 936, 212), '#8391a8', { b: '#6b7793', over: true });
  ink([[248, 212], [300, 40], [890, 40], [936, 212]], { w: 2.4 }); for (let i = 0; i < 6; i++) L(292 - i * 7 + 4, 70 + i * 25, 898 + i * 6, 70 + i * 25, { w: 1.1, a: .4, skip: .4 });
  for (const x of [380, 555, 730]) { // dormers
    wash(arch(x - 8, 66, 86, 140), '#f6ead2', { over: true, k: .8 }); wash(arch(x + 8, 88, 54, 112), '#5f6f80', { b: '#93a7ac', over: true }); A(x - 8, 66, 86, 140, 1, { w: 2.2 }); A(x + 8, 88, 54, 112, 1, { w: 1.7 }); L(x + 35, 90, x + 35, 200, { w: 1.6 }); L(x + 8, 146, x + 62, 146, { w: 1.4 });
  }
  wash(box(246, 206, 692, 22), '#f3e2c2', { over: true, k: .9 }); R(246, 206, 692, 22); L(246, 219, 938, 219, { w: 1.2 });
  shade(box(262, 228, 660, 24), .5);
  for (const x of [330, 545, 760]) {
    wash(box(x - 6, 276, 102, 214), '#fbf1dd', { over: true, k: .7 }); wash(box(x + 5, 290, 80, 196), '#54687a', { b: '#a9b9b4', over: true, k: 1 }); wash(many(poly(x + 7, 292, x + 34, 292, x + 14, 470, x + 7, 470), poly(x + 83, 292, x + 56, 292, x + 74, 470, x + 83, 470)), '#fff6e4', { over: true, k: .6 });
    R(x - 6, 276, 102, 214); R(x + 5, 290, 80, 196, { w: 1.6 }); L(x + 45, 290, x + 45, 486, { w: 2.4 }); L(x + 5, 350, x + 85, 350, { w: 1.6 }); L(x + 5, 420, x + 85, 420, { w: 1.4 });
    shutter(x - 54, 284, 44, 204, '#90a9a5', '#6f8f90'); shutter(x + 100, 284, 44, 204, '#90a9a5', '#6f8f90'); shade(box(x + 144, 290, 10, 198), .5);
    L(x - 58, 452, x + 150, 452, { w: 3 }); L(x - 58, 508, x + 150, 508, { w: 4 }); for (let q = x - 52; q < x + 150; q += 16) { L(q, 452, q, 508, { w: 1.7 }); E(q + 8, 480, 5, 12, { w: 1.2 }); }
    leaves([[x - 20, 462, 38, 17], [x + 45, 466, 44, 18], [x + 110, 462, 36, 17], [x - 34, 492, 14, 26]], { size: 6 }); flowers([[x - 20, 455, 34, 12], [x + 45, 458, 40, 14], [x + 112, 456, 32, 12]], ...(x === 545 ? PINKS : GERANIUM), { size: 6 });
  }
  L(262, 228, 262, 985, { w: 2.4 }); L(921, 228, 921, 985, { w: 2.4 }); stones(268, 250, 40, 290, { sz: 24 }); stones(880, 250, 38, 290, { sz: 24 });
  // shopfront
  wash(box(284, 562, 616, 420), '#3f7672', { b: '#2f5f63', over: true, k: 1.1 }); wash(box(272, 556, 640, 62), '#477f78', { b: '#38696a', over: true, k: 1.1 });
  R(272, 556, 640, 62, { w: 2.6 }); R(284, 618, 616, 366, { w: 2.4 }); word('CAFÉ LILAS', 592, 590, 42, { color: '#fbeecb', sp: 9 });
  const shop = (x, w) => {
    wash(box(x, 690, w, 200), '#fbd58e', { b: '#f0a75c', over: true }); shade(box(x, 690, w, 34), .5);
    for (const q of [768, 830]) { L(x, q, x + w, q, { w: 2, a: .8 }); for (let p = x + 12; p < x + w - 12; p += rr(20, 28)) { const c = ['#c97b58', '#f0cf9a', '#a65d46', '#dc9a96', '#7d9473'][Math.floor(rnd() * 5)], h = rr(12, 26); wash(rnd() < .5 ? box(p, q - h, 14, h) : oval(p + 7, q - 9, 10, 8), c, { over: true, k: 1 }); ink(P.ring(p + 7, q - 9, 9, 8, 2.5, 6.5), { w: 1.1 }); } }
    flowers([[x + w * .3, 874, w * .22, 14], [x + w * .74, 870, w * .18, 14]], ...PINKS, { size: 7 }); R(x, 690, w, 200, { w: 2.6 }); L(x + w / 2, 690, x + w / 2, 890, { w: 2.4 });
    for (let i = 0; i < 2; i++) { R(x + i * w / 2 + 8, 904, w / 2 - 16, 66, { w: 1.5 }); }
  };
  shop(308, 190); shop(690, 190);
  wash(box(526, 690, 138, 294), '#5d938a', { b: '#417672', over: true, k: 1.1 }); wash(many(box(540, 706, 50, 190), box(600, 706, 50, 190)), '#fbdc9b', { b: '#d98f58', over: true }); R(526, 690, 138, 294, { w: 2.4 }); R(540, 706, 50, 190, { w: 1.7 }); R(600, 706, 50, 190, { w: 1.7 }); L(595, 692, 595, 984, { w: 2 }); panes(540, 706, 50, 190, 1, 4, { w: 1.4 }); panes(600, 706, 50, 190, 1, 4, { w: 1.4 }); R(542, 910, 46, 58, { w: 1.3 }); R(602, 910, 46, 58, { w: 1.3 }); E(590, 846, 3, 8, { w: 2.4, color: '#e8c779' });
  glow(403, 780, 130); glow(785, 780, 130); glow(595, 790, 110);
  // awning
  const aw = range(16, (i) => i), X0 = 280, X1 = 904, Y0 = 626, Y1 = 712, sw = (X1 - X0 + 44) / 16, tw = (X1 - X0) / 16;
  const stripe = (i) => poly(X0 + tw * i, Y0, X0 + tw * (i + 1), Y0, X0 - 22 + sw * (i + 1), Y1, X0 - 22 + sw * i, Y1), flap = (i) => (c) => { const x = X0 - 22 + sw * i; c.moveTo(x, Y1); c.lineTo(x + sw, Y1); c.lineTo(x + sw, Y1 + 14); c.quadraticCurveTo(x + sw / 2, Y1 + 34, x, Y1 + 14); c.closePath(); };
  shade(box(284, 712, 616, 58), .75); wash(many(aw.filter((i) => i % 2).flatMap((i) => [stripe(i), flap(i)])), '#fdf3e2', { over: true, k: .6 }); wash(many(aw.filter((i) => !(i % 2)).flatMap((i) => [stripe(i), flap(i)])), '#dd8f8b', { b: '#c96f72', over: true, k: 1.05 });
  for (const i of [...aw, 16]) L(X0 + tw * i, Y0, X0 - 22 + sw * i, Y1 + 12, { w: 1.3 }); L(X0, Y0, X1, Y0, { w: 2.2 }); L(X0 - 22, Y1, X1 + 22, Y1, { w: 1.7 }); for (const i of aw) C(X0 - 22 + sw * i, Y1 + 13, X0 - 14 + sw * i, Y1 + 28, X0 - 30 + sw * (i + 1), Y1 + 28, X0 - 22 + sw * (i + 1), Y1 + 13, { w: 1.7 });
  // pavement
  wash(box(0, 960, 1000, 290), '#efd9b4', { b: '#d8bba4', over: true, k: .95, scale: 200, fleck: .05, fade: (x, y) => (y < 984 && x > 262 && x < 922 ? 0 : 1) });
  clear(box(284, 960, 616, 24)); wash(box(284, 958, 616, 27), '#35686a', { k: 1.1, over: true }); L(262, 985, 922, 985, { w: 2.8 });
  shade(poly(262, 986, 922, 986, 980, 1034, 300, 1034), .5, { soft: 4 }); stones(20, 1010, 960, 225, { sz: 34, persp: 1.7, gap: .38 });
  // boxes, table, tree
  for (const x of [262, 872]) { leaves([[x, 906, 44, 48], [x - 8, 868, 30, 28]], { size: 8 }); flowers([[x, 890, 36, 34]], ...(x < 500 ? PINKS : WISTERIA), { size: 7 }); pot(x, 952, 66, 62); }
  chair(330, 1168, 1.22); chair(560, 1162, 1.22, '#4b3a30', -1); table(446, 1050, 170, 128, 1.1); cup(420, 1036, .95); cup(478, 1040, .95);
  wash(box(690, 1040, 84, 118), '#4d4a45', { b: '#39403d', over: true, k: 1.15 }); ink([[684, 1172], [690, 1034], [776, 1034], [784, 1172]], { w: 5, color: '#8a5a3a' }); L(690, 1158, 778, 1158, { w: 5, color: '#8a5a3a' }); word('café crème', 733, 1070, 23, { color: '#fff3dc', font: 'Caveat', sp: 0, weight: 600 }); word('& a quiet', 733, 1098, 22, { color: '#f4c9c2', font: 'Caveat', sp: 0, weight: 600 }); word('table', 733, 1122, 22, { color: '#f4c9c2', font: 'Caveat', sp: 0, weight: 600 });
  const trunk = (o) => { C(938, 1200, 960, 960, 900, 700, 962, 420, o); C(930, 760, 900, 620, 850, 560, 790, 500, { ...o, w: o.w * .5 }); C(940, 600, 960, 500, 890, 360, 860, 270, { ...o, w: o.w * .5 }); };
  trunk({ w: 34, color: '#7b5a48', a: 1 }); trunk({ w: 9, color: '#4d382e', a: .5 }); 
  leaves([[930, 250, 110, 96], [850, 160, 90, 62], [960, 420, 74, 90], [810, 330, 58, 44], [806, 512, 62, 34]], { tones: ['#f7c6cd', '#ec95a8', '#c76480'], size: 9, density: .75, loops: .7 }); flowers([[930, 250, 116, 104], [840, 150, 96, 64], [958, 430, 74, 92], [800, 332, 60, 44], [800, 508, 64, 34]], '#f8bcc8', '#de7f98', { size: 9, density: .55 });
  flowers([[880, 1200, 90, 24], [640, 1206, 110, 18]], '#f8bcc8', '#de7f98', { size: 5, density: .12 });
  finish(34);
}

function kyoto() {
  wash(box(0, 0, 1000, 560), '#f8d9ac', { b: '#f2bfa6', k: .7, edge: 0, scale: 300 });
  wash((c) => { c.moveTo(0, 420); c.bezierCurveTo(140, 250, 260, 270, 380, 380); c.bezierCurveTo(560, 210, 780, 240, 1000, 400); c.lineTo(1000, 1000); c.lineTo(0, 1000); }, '#a5b3b4', { b: '#c9b7a6', k: .65 });
  wash((c) => { c.moveTo(0, 500); c.bezierCurveTo(200, 380, 300, 460, 460, 470); c.bezierCurveTo(700, 380, 860, 400, 1000, 480); c.lineTo(1000, 1000); c.lineTo(0, 1000); }, '#8ba07c', { b: '#a9a377', k: .7 });
  // upper storey
  wash(box(196, 330, 610, 170), '#efdcb8', { b: '#e0be92', over: true }); R(196, 330, 610, 170);
  for (const x of [240, 430, 620]) { wash(box(x, 372, 140, 84), '#6d5038', { b: '#4e3a2c', over: true, k: 1 }); R(x, 372, 140, 84, { w: 2.4 }); for (let q = x + 10; q < x + 138; q += 11) { wash(box(q, 376, 5, 76), '#f6c878', { over: true, k: 1, rough: 2 }); L(q, 374, q, 454, { w: 1.1 }); } }
  const roof = (x0, x1, y, h, dip) => {
    const top = (c) => { c.moveTo(x0, y); c.quadraticCurveTo((x0 + 90), y - dip, x0 + 110, y - h); c.lineTo(x1 - 110, y - h); c.quadraticCurveTo(x1 - 90, y - dip, x1, y); c.lineTo(x1 - 6, y + 20); c.quadraticCurveTo((x0 + x1) / 2, y + 30, x0 + 6, y + 20); c.closePath(); };
    wash(top, '#6f7f8b', { b: '#4f5d6d', over: true, k: 1.1, fleck: .05 });
    const e = (t) => x0 + (x1 - x0) * t; ink([[x0 + 110, y - h], [x1 - 110, y - h]], { w: 7, color: '#3c434b' }); C(x0, y, x0 + 60, y - dip * .7, x0 + 98, y - h * .7, x0 + 110, y - h, { w: 3 }); C(x1, y, x1 - 60, y - dip * .7, x1 - 98, y - h * .7, x1 - 110, y - h, { w: 3 });
    const n = Math.round((x1 - x0) / 23); for (let i = 1; i < n; i++) { const t = i / n, u = x0 + 110 + (x1 - x0 - 220) * t; C(u, y - h + 3, u + (e(t) - u) * .3, y - h * .5, u + (e(t) - u) * .75, y - h * .2, e(t), y + 12, { w: 1.5, a: .75 }); }
    for (let i = 0; i < n; i++) { const a = e(i / n) + 3, b = e((i + 1) / n) + 3; C(a, y + 14, a + 5, y + 28, b - 5, y + 28, b, y + 14, { w: 2 }); } for (const q of [.3, .55, .78]) L(x0 + 110 * (1 - q), y - h * (1 - q), x1 - 110 * (1 - q), y - h * (1 - q), { w: 1, a: .45, skip: .45 });
  };
  roof(120, 882, 326, 152, 34); shade(box(196, 348, 610, 22), .7);
  // ground floor
  wash(box(160, 560, 690, 440), '#a26c43', { b: '#7d5033', over: true, k: 1.05 }); shade(box(160, 600, 690, 46), .85);
  const shoji = (x, w, y = 664, h = 250) => { wash(box(x, y, w, h), '#ffe7af', { b: '#f8bd6d', over: true, k: .95 }); R(x, y, w, h, { w: 4, color: '#4c3425' }); panes(x, y, w, h, 4, 6, { w: 2.2, color: '#4c3425' }); };
  shoji(196, 150); shoji(674, 142); glow(270, 780, 150); glow(745, 780, 150);
  wash(box(196, 922, 150, 66), '#7b4e33', { over: true, k: 1.1 }); wash(box(674, 922, 142, 66), '#7b4e33', { over: true, k: 1.1 }); for (let i = 1; i < 7; i++) { L(196 + i * 21, 922, 196 + i * 21, 988, { w: 1.2 }); L(674 + i * 20, 922, 674 + i * 20, 988, { w: 1.2 }); }
  wash(box(380, 650, 260, 344), '#f3bd72', { b: '#8e4f30', over: true, k: 1.1, scale: 90 }); // the room beyond
  L(384, 850, 638, 850, { w: 3 }); L(384, 760, 638, 760, { w: 2 }); for (let p = 396; p < 620; p += 24) { wash(rnd() < .5 ? box(p, 736, 13, 23) : box(p, 744, 17, 15), ['#7d9a96', '#c46a4d', '#f4e6cb', '#6d7a50'][Math.floor(rnd() * 4)], { over: true }); R(p, 740, 14, 19, { w: 1.1 }); }
  wash(box(384, 852, 256, 110), '#74482f', { over: true, k: 1.05 }); for (const x of [430, 510, 590]) { L(x, 912, x, 990, { w: 4 }); wash(oval(x, 908, 25, 9), '#b4483c', { over: true }); E(x, 908, 25, 9); } cup(470, 836, .9); cup(560, 836, .9); glow(510, 760, 170);
  for (const x of [160, 356, 648, 834]) { wash(box(x, 590, 18, 410), '#6b4630', { over: true, k: 1.15 }); L(x, 590, x, 1000, { w: 2.2 }); L(x + 18, 590, x + 18, 1000, { w: 2.2 }); }
  // noren curtain
  for (let i = 0; i < 4; i++) { const x = 378 + i * 67; wash((c) => { c.moveTo(x, 640); c.lineTo(x + 64, 640); c.quadraticCurveTo(x + 68, 720, x + 62 + rr(-4, 4), 776); c.quadraticCurveTo(x + 30, 784, x + 2, 774); c.closePath(); }, '#3e5c80', { b: '#2d4467', over: true, k: 1.15 }); ink([[x + 64, 642], [x + 65, 710], [x + 62, 776], [x + 30, 780], [x + 2, 774], [x, 642]], { w: 1.8 }); word('純喫茶店'[i], x + 32, 706, 44, { color: '#fbf1dc', font: '"Yu Mincho", "MS Mincho", serif', sp: 0 }); }
  L(360, 640, 664, 640, { w: 6, color: '#8a6440' });
  roof(78, 928, 566, 74, 26);
  // sign over the door
  wash(box(384, 588, 250, 44), '#d6a56c', { b: '#b77f4c', over: true, k: 1 }); R(384, 588, 250, 44, { w: 2.4 }); word('KOMOREBI', 509, 611, 28, { sp: 7 });
  // ground, stepping stones
  wash(box(0, 994, 1000, 256), '#dfcdb0', { b: '#b9b093', over: true, k: .95, scale: 180, fleck: .05 }); L(130, 1000, 880, 1000, { w: 3 }); shade(box(150, 1000, 710, 30), .6, { soft: 4 });
  for (const [x, y, a, b] of [[506, 1034, 118, 16], [500, 1088, 92, 23], [524, 1150, 106, 28], [488, 1214, 120, 30]]) { shade(oval(x + 7, y + 8, a, b), .6); wash(oval(x, y, a, b), '#c3bfb8', { b: '#9b9c9e', over: true, k: .9 }); E(x, y, a, b, { w: 2.2 }); stones(x - a * .6, y - b * .5, a * 1.2, b, { sz: 18, gap: .8 }); }
  // paper lantern
  L(340, 588, 340, 624, { w: 2 }); wash(oval(338, 682, 36, 58), '#e6654a', { b: '#c43f37', over: true, k: 1.05 }); for (let i = -4; i < 5; i++) { const q = i / 5; E(338, 682 + q * 56, 36 * Math.sqrt(1 - q * q), 5, { w: 1.2, from: 0, to: 3.14 }); } E(338, 682, 36, 58, { w: 2.2 }); wash(many(box(320, 618, 36, 9), box(320, 738, 36, 9)), '#3b322c', { over: true, k: 1.2 }); word('珈', 338, 666, 32, { font: '"Yu Mincho", serif', sp: 0 }); word('琲', 338, 702, 32, { font: '"Yu Mincho", serif', sp: 0 }); glow(338, 682, 100);
  // plants and fence
  for (let i = 0; i < 9; i++) { const x = 8 + i * 17; wash(box(x, 884, 13, 176), '#c5b16d', { b: '#94934f', over: true }); L(x, 884, x, 1060, { w: 1.6 }); L(x + 13, 884, x + 13, 1060, { w: 1.6 }); L(x, rr(930, 1000), x + 13, rr(930, 1000), { w: 1.2 }); } L(4, 920, 166, 920, { w: 5, color: '#5d4633' }); L(4, 1022, 166, 1022, { w: 5, color: '#5d4633' });
  leaves([[74, 1080, 80, 44], [180, 1080, 52, 34]], { size: 8 }); leaves([[846, 1052, 66, 46], [930, 1076, 74, 52]], { size: 8 }); flowers([[850, 1040, 54, 30], [930, 1064, 60, 34]], '#b9c3ea', '#7a86c4', { size: 8 }); pot(716, 1010, 50, 52, '#6f8a94'); leaves([[716, 968, 38, 40]], { size: 7 });
  // maple
  const t = (o) => { C(920, 1060, 890, 820, 960, 620, 900, 330, o); C(918, 600, 860, 500, 800, 440, 744, 250, { ...o, w: o.w * .5 }); C(912, 470, 960, 380, 960, 300, 990, 210, { ...o, w: o.w * .5 }); }; t({ w: 26, color: '#6b4a38', a: 1 }); t({ w: 6, color: '#33241c', a: .5 });
  leaves([[900, 250, 104, 88], [790, 170, 108, 62], [950, 420, 58, 84], [700, 226, 60, 34], [930, 110, 80, 60]], { tones: ['#f6b257', '#e5743c', '#b8402f'], size: 9 });
  leaves([[54, 120, 74, 50], [120, 66, 80, 32]], { tones: ['#f6b257', '#e5743c', '#b8402f'], size: 9 }); leaves([[460, 1120, 420, 70]], { tones: ['#f6b257', '#e5743c', '#b8402f'], size: 6, density: .012, over: false, loops: 3 });
  finish(34);
}

function edinburgh() {
  wash(box(0, 0, 1000, 1000), '#6f83a8', { b: '#a99bb6', k: 1, edge: 0, scale: 240 });
  wash((c) => { c.moveTo(0, 470); c.lineTo(30, 420); c.lineTo(66, 400); c.lineTo(66, 330); c.lineTo(108, 330); c.lineTo(108, 366); c.lineTo(150, 366); c.lineTo(150, 300); c.lineTo(196, 300); c.lineTo(196, 390); c.lineTo(250, 420); c.lineTo(300, 520); c.lineTo(300, 960); c.lineTo(0, 960); }, '#6a6f8e', { b: '#565f7f', k: .85 });
  for (const [x, y] of [[84, 350], [166, 330], [166, 356], [40, 500], [90, 560], [150, 520], [44, 640], [120, 650], [180, 610]]) wash(box(x, y, 9, 15), '#ffd987', { over: true });
  wash(poly(0, 640, 60, 580, 130, 640, 130, 990, 0, 990), '#77738a', { b: '#5f6078', over: true }); wash(poly(120, 690, 186, 630, 250, 690, 250, 980, 120, 980), '#8b8094', { b: '#6f6a83', over: true });
  for (const [x, y] of [[24, 700], [76, 700], [24, 800], [76, 800], [146, 750], [200, 750], [146, 840], [200, 840]]) { wash(box(x, y, 25, 42), '#ffd987', { b: '#f2a95c', over: true }); R(x, y, 25, 42, { w: 1.4 }); L(x + 12, y, x + 12, y + 42, { w: 1.2 }); }
  // tenement
  wash(poly(240, 240, 240, 1000, 920, 1000, 920, 240, 752, 240, 752, 120, 668, 20, 580, 120, 580, 240), '#b0a5a6', { b: '#8d8799', over: true, k: 1.05, fleck: .04 });
  ink([[240, 1000], [240, 240], [580, 240], [580, 120], [668, 20], [752, 120], [752, 240], [920, 240], [920, 1000]], { w: 2.8 }); wash(poly(222, 244, 300, 150, 580, 150, 580, 244), '#58607a', { over: true, k: 1.1 }); wash(poly(752, 150, 880, 150, 938, 244, 752, 244), '#58607a', { over: true, k: 1.1 }); ink([[222, 244], [300, 150], [580, 150]], { w: 2.4 }); ink([[752, 150], [880, 150], [938, 244]], { w: 2.4 }); L(222, 244, 580, 244, { w: 3 }); L(752, 244, 938, 244, { w: 3 });
  for (const x of [360, 830]) { wash(box(x, 70, 62, 86), '#a1929a', { over: true }); R(x, 70, 62, 86); for (const q of [8, 26, 44]) { wash(box(x + q, 50, 11, 22), '#b8705a', { over: true }); R(x + q, 50, 11, 22, { w: 1.4 }); } }
  stones(250, 260, 660, 330, { sz: 30, gap: .55 });
  const win = (x, y, w, h) => { wash(box(x - 9, y - 11, w + 18, h + 24), '#d8ccc2', { over: true, k: .9 }); wash(box(x, y, w, h), '#ffdc8c', { b: '#eb9a53', over: true, k: 1.05 }); wash(many(poly(x, y, x + w * .36, y, x + w * .14, y + h, x, y + h), poly(x + w, y, x + w * .64, y, x + w * .86, y + h, x + w, y + h)), '#b96e6b', { k: .8 }); R(x - 9, y - 11, w + 18, h + 24, { w: 2 }); R(x, y, w, h, { w: 2.6 }); panes(x, y, w, h, 2, 4, { w: 2.2 }); glow(x + w / 2, y + h / 2, h * .85); };
  win(300, 330, 88, 190); win(452, 330, 88, 190); win(632, 330, 92, 190); win(800, 330, 82, 190); win(642, 146, 52, 82);
  // bookshop café front
  wash(box(256, 606, 648, 392), '#7d3942', { b: '#5e2d3a', over: true, k: 1.2 }); wash(box(244, 594, 672, 66), '#8a3f48', { b: '#6a323f', over: true, k: 1.15 }); R(244, 594, 672, 66, { w: 3 }); R(256, 660, 648, 338, { w: 2.6 }); word('RAIN & PAGES', 580, 630, 42, { color: '#fbe3ad', sp: 7 });
  const shop = (x, w) => { wash(box(x, 690, w, 222), '#ffdf97', { b: '#f3a656', over: true }); for (const y of [700, 762]) books(x + 6, y, w - 12, 58); R(x, 690, w, 222, { w: 3 }); L(x, 828, x + w, 828, { w: 1.6, a: .5 }); L(x + w / 2, 690, x + w / 2, 912, { w: 2.4 }); wash(box(x + 12, 884, w - 24, 26), '#8a5738', { over: true }); cup(x + w * .28, 872, 1.05); books(x + w * .56, 850, w * .3, 34); L(x + w * .28, 860, x + w * .28, 860); lamp(x + w * .25, 800, .8); glow(x + w / 2, 800, 190); for (let i = 0; i < 2; i++) R(x + i * w / 2 + 9, 926, w / 2 - 18, 56, { w: 1.5 }); };
  shop(282, 216); shop(666, 216);
  wash(box(524, 690, 116, 306), '#a14f51', { b: '#7c3a42', over: true, k: 1.15 }); wash(box(542, 710, 80, 170), '#ffd98b', { b: '#e08b4b', over: true }); R(524, 690, 116, 306, { w: 2.8 }); R(542, 710, 80, 170, { w: 2 }); panes(542, 710, 80, 170, 2, 3, { w: 1.7 }); R(544, 900, 76, 76, { w: 1.5 }); E(632, 852, 4, 5, { w: 3, color: '#f0cd7b' }); wash(box(560, 780, 44, 26), '#fff6e2', { over: true, k: .4 }); R(560, 780, 44, 26, { w: 1.5 }); word('open', 582, 792, 20, { font: 'Caveat', sp: 0, weight: 600 }); glow(582, 800, 120);
  // wet street with light pulled down into it
  wash(box(0, 990, 1000, 260), '#77809f', { b: '#8f86a2', over: true, k: 1.1, scale: 160 }); wash(box(0, 1000, 1000, 250), '#8d93b2', { k: .55, edge: 0 });
  L(0, 1000, 1000, 1000, { w: 3 }); L(0, 1034, 1000, 1034, { w: 2.2 }); 
  const drip = (x, w, c, d) => { wash(many(range(13, (i) => oval(x + rr(-w * .3, w * .3), 1048 + i * 14, w * rr(.18, .42) * (1 - i / 22), 5))), c, { b: d, k: .95, rough: 9, over: true, edge: .1 }); };
  drip(390, 210, '#fbc774', '#e78f58'); drip(774, 210, '#fbc774', '#e78f58'); drip(582, 100, '#f4a860', '#b95b4c'); drip(150, 80, '#fbc774', '#e78f58'); stones(10, 1050, 980, 190, { sz: 36, persp: 1.5, gap: .6 });
  // street lamp, table, sign, pots
  L(172, 1090, 172, 560, { w: 11, color: '#3a3b46', wob: .8 }); wash(poly(152, 1100, 158, 1040, 186, 1040, 192, 1100), '#3a3b46', { over: true, k: 1.2 }); C(140, 600, 160, 580, 184, 580, 204, 600, { w: 5, color: '#3a3b46' }); lamp(172, 470, 2.1); glow(172, 530, 190, '255,205,120', .8);
  leaves([[270, 1000, 44, 36]], { size: 8, tones: ['#8fa679', '#5b7d5c', '#33564c'] }); pot(270, 1030, 60, 54); leaves([[892, 990, 46, 44]], { size: 8, tones: ['#8fa679', '#5b7d5c', '#33564c'] }); flowers([[892, 976, 38, 26]], '#c79ad0', '#8a5fa4', { size: 7 }); pot(892, 1030, 64, 56);
  chair(690, 1158, 1.12, '#3c3532'); chair(850, 1152, 1.05, '#3c3532', -1); table(772, 1056, 134, 104, 1); cup(772, 1042, .95);
  // a red umbrella left by the door
  L(500, 1046, 512, 900, { w: 4, color: '#4a3428' }); wash(poly(494, 1036, 498, 924, 516, 908, 526, 930, 510, 1034), '#d2524a', { b: '#a83a3e', over: true, k: 1.1 }); ink([[494, 1036], [498, 924], [516, 908], [526, 930], [510, 1034], [494, 1036]], { w: 2 }); L(500, 1030, 512, 916, { w: 1.3 }); C(514, 906, 516, 880, 536, 882, 532, 900, { w: 5, color: '#8a5a3a' });
  const c = P.ctx(); c.save(); c.strokeStyle = '#f2f4fb'; for (let i = 0; i < 260; i++) { const x = rr(0, 1000), y = rr(0, 1200), l = rr(14, 44); c.globalAlpha = rr(.14, .5); c.lineWidth = rr(.8, 1.9); c.beginPath(); c.moveTo(x, y); c.lineTo(x - l * .17, y + l); c.stroke(); } c.restore();
  finish(34);
}

function tuscany() {
  wash(box(0, 0, 1500, 560), '#fbd99a', { b: '#f6b98c', k: .85, edge: 0, scale: 330 }); clear(oval(1030, 236, 44)); wash(oval(1030, 236, 44), '#fdeab8', { k: .8 }); glow(1030, 236, 260, '255,236,180', .7);
  const hill = (pts, a, b, k = .9) => { const f = (c) => { c.moveTo(0, 1000); c.lineTo(0, pts[0]); for (let i = 1; i < pts.length; i++) { const w = 1500 / (pts.length - 1), x = w * (i - 1); c.bezierCurveTo(x + w / 2, pts[i - 1], x + w / 2, pts[i], x + w, pts[i]); } c.lineTo(1500, 1000); c.closePath(); }; wash(f, a, { b, over: true, k }); for (let i = 1; i < pts.length; i++) { const w = 1500 / (pts.length - 1), x = w * (i - 1); C(x, pts[i - 1], x + w / 2, pts[i - 1], x + w / 2, pts[i], x + w, pts[i], { w: 1.7, a: .65, skip: .2 }); } };
  hill([420, 360, 410, 340, 400], '#a9b4bd', '#c4b4b4', .7); hill([470, 450, 400, 470, 430], '#b6b98a', '#d7b984', .8); hill([500, 520, 470, 500, 540], '#c3b264', '#97a35d'); hill([600, 610, 600, 560, 590], '#dcb45c', '#a7a853'); 
  for (let i = 0; i < 9; i++) C(820 + i * 62, 590 - i * 2, 860 + i * 56, 640, 900 + i * 60, 680, 880 + i * 74, 760, { w: 1.4, a: .45, skip: .3 }); 
  // white road up to a far farm
  wash((c) => { c.moveTo(880, 820); c.bezierCurveTo(1000, 700, 1300, 700, 1180, 600); c.bezierCurveTo(1110, 545, 1200, 510, 1240, 470); c.lineTo(1250, 470); c.bezierCurveTo(1230, 520, 1150, 545, 1226, 600); c.bezierCurveTo(1390, 710, 1130, 730, 1060, 830); c.closePath(); }, '#fdeed0', { over: true, k: .7 });
  const cyp = (x, y, h) => { leaves([[x, y - h * .5, h * .085, h * .47], [x, y - h * .28, h * .115, h * .27]], { size: Math.max(3.2, h * .035), tones: ['#7d9556', '#4f7147', '#2f4f3c'], density: .9, loops: .6 }); L(x, y, x, y - h * .06, { w: 4 }); shade(poly(x, y, x + h * .3, y + 5, x + h * .3, y + 11, x, y + 7), .5); };
  wash(box(1196, 432, 66, 40), '#ecc08a', { over: true }); wash(poly(1188, 434, 1229, 412, 1270, 434), '#c2643f', { over: true }); R(1196, 434, 66, 38, { w: 1.5 }); ink([[1188, 434], [1229, 412], [1270, 434]], { w: 1.6 }); 
  cyp(1290, 474, 84); cyp(1176, 474, 76); cyp(1262, 520, 96); cyp(1124, 572, 122); cyp(1262, 592, 140); cyp(1372, 660, 190); cyp(1010, 704, 176);
  // farmhouse
  wash(box(70, 260, 560, 560), '#ecc68c', { b: '#dba06c', over: true, fleck: .06 }); wash(box(350, 180, 190, 100), '#eccb98', { b: '#dba06c', over: true }); R(350, 176, 190, 90); wash(poly(332, 180, 445, 116, 558, 180), '#c9683f', { b: '#a94f36', over: true, k: 1.05 }); ink([[332, 180], [445, 116], [558, 180], [332, 180]], { w: 2.4 }); wash(many(arch(384, 200, 38, 56), arch(464, 200, 38, 56)), '#6a5a52', { over: true }); A(384, 200, 38, 56); A(464, 200, 38, 56);
  wash(poly(36, 276, 90, 214, 610, 214, 668, 276), '#cf7044', { b: '#ab5036', over: true, k: 1.1, fleck: .05 }); ink([[36, 276], [90, 214], [610, 214], [668, 276], [36, 276]], { w: 2.6 }); for (let i = 1; i < 28; i++) L(90 + i * 18.6, 216, 36 + i * 22.6, 278, { w: 1.4, a: .7 }); for (let i = 0; i < 28; i++) C(36 + i * 22.6, 276, 40 + i * 22.6, 290, 54 + i * 22.6, 290, 58 + i * 22.6, 276, { w: 1.7 }); shade(box(70, 288, 560, 24), .6);
  L(70, 288, 70, 820, { w: 2.4 }); L(630, 288, 630, 820, { w: 2.6 }); stones(76, 300, 550, 500, { sz: 32, gap: .66 });
  for (const x of [150, 330, 510]) { wash(box(x - 26, 340, 52, 92), '#5d5a58', { b: '#8b8172', over: true }); R(x - 26, 340, 52, 92); panes(x - 26, 340, 52, 92, 2, 3, { w: 1.5 }); shutter(x - 60, 336, 33, 100, '#8ea174', '#6d8560'); shutter(x + 27, 336, 33, 100, '#8ea174', '#6d8560'); leaves([[x, 442, 40, 14]], { size: 6 }); flowers([[x, 436, 36, 11]], ...GERANIUM, { size: 6 }); planter(x - 38, 450, 76, 20); }
  wash(arch(130, 590, 110, 230, .9), '#7c4d33', { b: '#5e3a2a', over: true, k: 1.1 }); A(130, 590, 110, 230, .9, { w: 2.8 }); A(118, 576, 134, 244, .9, { w: 1.7 }); L(185, 592, 185, 820); for (const q of [660, 730]) L(132, q, 238, q, { w: 1.3 });
  wash(arch(330, 610, 96, 150, .8), '#ffd98a', { b: '#e9994f', over: true }); A(330, 610, 96, 150, .8, { w: 2.6 }); L(378, 612, 378, 760); L(330, 690, 426, 690); L(318, 762, 438, 762, { w: 4 }); glow(378, 690, 100);
  wash(box(262, 640, 46, 74), '#fff3da', { over: true, k: .6 }); R(262, 640, 46, 74, { w: 1.7 }); word('vino', 285, 660, 18, { font: 'Caveat', sp: 0 }); word('caffè', 285, 682, 18, { font: 'Caveat', sp: 0 });
  // terrace
  wash((c) => { c.moveTo(0, 812); c.lineTo(640, 806); c.bezierCurveTo(800, 806, 900, 820, 1080, 850); c.lineTo(1500, 880); c.lineTo(1500, 1000); c.lineTo(0, 1000); }, '#efd3a0', { b: '#dcae80', over: true, k: .95 }); stones(10, 836, 1080, 160, { sz: 44, persp: 1.4, gap: .42 }); L(0, 814, 640, 808, { w: 2.4 }); C(640, 808, 820, 806, 900, 820, 1080, 850, { w: 2.2 }); L(1080, 850, 1500, 880, { w: 2.2 });
  // pergola
  for (const [x, y] of [[490, 822], [850, 836], [610, 946], [1010, 962]]) { L(x, y, x, 566, { w: 14, color: '#8c6543', wob: 1.2 }); L(x - 6, y, x - 6, 566, { w: 1.4 }); L(x + 7, y, x + 7, 566, { w: 1.8 }); }
  for (const [a, b, c, d] of [[470, 566, 870, 566], [580, 580, 1040, 580], [480, 562, 620, 582], [600, 562, 750, 582], [730, 562, 880, 582], [850, 562, 1026, 582]]) L(a, b, c, d, { w: 11, color: '#94693f' });
  leaves([[560, 552, 110, 32], [720, 546, 110, 34], [900, 556, 120, 34], [1026, 586, 44, 50], [606, 614, 24, 50], [840, 606, 26, 38], [486, 600, 30, 58]], { size: 9 }); 
  const g = []; for (const x of [600, 690, 780, 910, 980]) for (let i = 0; i < 12; i++) g.push([x + rr(-12, 12) * (1 - i / 14), 594 + i * 3.6]); wash(many(g.map(([x, y]) => oval(x, y, 6.5))), '#8d6aa8', { b: '#5d4580', over: true, k: 1.1 }); for (const [x, y] of g) E(x, y, 6.5, 6.5, { w: 1.1 });
  shade(oval(810, 916, 230, 34), .5, { soft: 6 }); chair(690, 934, 1.18, '#6b4630'); chair(938, 940, 1.18, '#6b4630', -1); table(814, 822, 200, 118, 1.15); cup(770, 806, 1.05); wash(poly(836, 812, 868, 800, 902, 812, 868, 826), '#fffaf0', { over: true, k: .3 }); ink([[836, 812], [868, 802], [902, 812], [868, 826], [836, 812]], { w: 1.8 }); L(868, 802, 868, 826, { w: 1.6 });
  // lemon tree and lavender
  L(1190, 900, 1196, 790, { w: 9, color: '#7b5a48' }); leaves([[1196, 740, 74, 66], [1150, 762, 40, 34], [1240, 770, 42, 34]], { size: 9 }); const le = range(15, () => [1196 + rr(-74, 74), 748 + rr(-52, 56)]); wash(many(le.map(([x, y]) => oval(x, y, 9, 7, .5))), '#fbd84e', { b: '#f0b02f', over: true, k: 1.1 }); for (const [x, y] of le) E(x, y, 9, 8, { w: 1.4 }); pot(1192, 896, 92, 78);
  leaves([[70, 880, 84, 56], [300, 850, 50, 34], [1420, 930, 110, 50]], { size: 8 }); flowers([[70, 850, 74, 44], [1420, 902, 100, 34]], '#bda3dc', '#8062ac', { size: 6, density: 1.2 }); flowers([[300, 838, 42, 22]], ...PINKS, { size: 7 }); pot(300, 876, 62, 56);
  finish(36);
}

function naxos() {
  wash(box(0, 0, 1500, 500), '#a9d5ea', { b: '#d8ebea', k: .85, edge: 0, scale: 280 }); wash(many(oval(520, 226, 120, 24), oval(560, 200, 60, 34), oval(620, 204, 60, 28), oval(440, 236, 70, 16), oval(900, 170, 100, 16), oval(950, 154, 50, 20)), '#ffffff', { over: true, soft: 9, rough: 14 }); wash(many(oval(520, 236, 100, 14), oval(910, 140, 110, 10)), '#cfd8e6', { k: .5, soft: 5 });
  wash((c) => { c.moveTo(280, 430); c.bezierCurveTo(400, 350, 470, 372, 560, 400); c.bezierCurveTo(640, 372, 740, 400, 800, 432); c.closePath(); }, '#b3a9bd', { b: '#c7b2a8', k: .75 });
  wash(box(0, 428, 1500, 380), '#3f9fbd', { b: '#7cc7c8', over: true, k: 1.05, scale: 200, fleck: .12 }); wash(box(0, 428, 1500, 60), '#3a7fae', { k: .5, edge: 0, soft: 8 }); for (let i = 0; i < 70; i++) { const x = rr(200, 1000), y = rr(446, 780), l = rr(14, 46); C(x, y, x + l * .3, y - 4, x + l * .6, y + 4, x + l, y, { w: 1.3, a: .4, color: '#22566e' }); }
  // boat
  wash(poly(596, 470, 596, 380, 640, 462), '#fffaf0', { over: true, k: .4 }); wash(poly(590, 464, 590, 398, 566, 464), '#e69a8b', { over: true }); ink([[596, 468], [596, 380], [640, 462], [598, 464]], { w: 1.8 }); ink([[590, 464], [590, 398], [566, 464], [590, 464]], { w: 1.5 }); wash(poly(560, 470, 646, 470, 630, 486, 574, 486), '#a8543f', { over: true }); ink([[560, 470], [646, 470], [630, 486], [574, 486], [560, 470]], { w: 1.8 });
  // village down the slope
  wash((c) => { c.moveTo(1500, 220); c.bezierCurveTo(1330, 270, 1180, 380, 1060, 560); c.bezierCurveTo(1000, 660, 930, 720, 900, 800); c.lineTo(1500, 800); c.closePath(); }, '#d8b58a', { b: '#a9a26c', over: true });
  const house = (x, y, w, h, dome) => { if (dome) { wash((c) => { c.moveTo(x + w * .14, y); c.ellipse(x + w / 2, y, w * .36, w * .36, 0, Math.PI, 0); c.closePath(); }, '#4a86bd', { b: '#2f659d', over: true, k: 1.1 }); E(x + w / 2, y, w * .36, w * .36, { from: Math.PI, to: 6.283, w: 2 }); L(x + w / 2, y - w * .36, x + w / 2, y - w * .36 - 20, { w: 2 }); L(x + w / 2 - 6, y - w * .36 - 13, x + w / 2 + 6, y - w * .36 - 13, { w: 2 }); } wash(box(x, y, w, h), '#fdf6ea', { b: '#f3e2cf', over: true, k: .7 }); shade(box(x + w * .72, y, w * .28, h), .42); R(x, y, w, h, { w: 1.9 }); wash(box(x + w * .16, y + h * .2, w * .16, h * .24), '#4f89b8', { over: true, k: 1.1 }); R(x + w * .16, y + h * .2, w * .16, h * .24, { w: 1.4 }); wash(arch(x + w * .44, y + h * .36, w * .2, h * .64), '#4f89b8', { over: true, k: 1.1 }); A(x + w * .44, y + h * .36, w * .2, h * .64, 1, { w: 1.5 }); };
  house(1330, 262, 120, 100, 1); house(1230, 336, 100, 84); house(1380, 350, 110, 110); house(1140, 420, 108, 88, 1); house(1260, 430, 126, 104); house(1050, 540, 104, 86); house(1168, 520, 116, 106); house(1296, 540, 140, 130, 1); house(980, 640, 110, 90); house(1100, 640, 120, 110); house(1236, 660, 140, 120); leaves([[1130, 520, 34, 18], [1250, 540, 26, 16], [1050, 640, 32, 16], [1390, 480, 34, 22], [1220, 652, 26, 18]], { size: 6 });
  // terrace: wall, parapet, floor
  wash(box(0, 806, 1500, 194), '#f3e3cb', { b: '#e3c4a4', over: true, k: .85 }); for (let i = -6; i < 16; i++) L(750 + (i * 120 - 510) * .82, 830, 750 + (i * 120 - 510) * 1.3, 1000, { w: 1.5, a: .45 }); for (const y of [856, 900, 956]) L(0, y, 1500, y, { w: 1.4, a: .45, skip: .2 });
  wash(box(250, 706, 1250, 122), '#fdf7ec', { b: '#f6e6d2', over: true, k: .65 }); wash(box(240, 690, 1260, 24), '#fffaf2', { over: true, k: .5 }); R(240, 690, 1262, 24); L(240, 828, 1500, 828, { w: 2.4 }); shade(box(250, 714, 1250, 14), .4); shade(poly(250, 828, 1500, 828, 1500, 856, 300, 856), .35);
  wash(box(0, 0, 262, 850), '#fef8ee', { b: '#f4e0cb', over: true, k: .7, fleck: .05 }); shade(poly(196, 0, 262, 0, 262, 850, 196, 850), .3, { soft: 10 }); L(262, 0, 262, 846, { w: 2.6 }); L(0, 848, 262, 846, { w: 2.2 });
  wash(arch(52, 420, 130, 428), '#4b8cbc', { b: '#336d9f', over: true, k: 1.15 }); A(52, 420, 130, 428, 1, { w: 2.8 }); A(38, 404, 158, 444, 1, { w: 1.7 }); L(117, 424, 117, 846); for (const q of [540, 660, 760]) L(54, q, 180, q, { w: 1.5 }); E(108, 640, 4, 4, { w: 3, color: '#f2d38a' });
  wash(box(48, 316, 196, 56), '#f3d9ab', { b: '#dfae78', over: true, k: 1 }); R(48, 316, 196, 56, { w: 2.4 }); word('THALASSA', 147, 346, 26, { sp: 4, color: '#2f5f8b' });
  // pergola canopy and bougainvillea
  for (const y of [40, 92]) L(0, y, 1020, y + 6, { w: 13, color: '#b98d62' }); for (let i = 0; i < 9; i++) L(120 + i * 105, 20, 96 + i * 108, 118, { w: 9, color: '#a67a52' }); L(1000, 40, 1000, 692, { w: 15, color: '#b98d62' }); L(993, 50, 993, 690, { w: 1.7 }); L(1008, 50, 1008, 690, { w: 1.9 });
  const bou = [[110, 80, 130, 64], [320, 60, 150, 46], [540, 58, 120, 40], [236, 170, 56, 90], [276, 292, 36, 66], [770, 62, 120, 38], [970, 90, 86, 62], [1004, 200, 38, 70]]; leaves(bou, { size: 9, density: .8 }); flowers(bou.map(([x, y, a, b]) => [x, y + 6, a * 1.04, b * 1.04]), '#ee6fa0', '#c23a78', { size: 9, density: .85 });
  // table for one with the sea in front
  shade(oval(640, 944, 270, 26), .4, { soft: 6 }); chair(452, 948, 1.55, '#3f77a3'); chair(850, 948, 1.55, '#3f77a3', -1); table(650, 838, 280, 134, 1.2); cup(596, 816, 1.45); wash(poly(660, 834, 706, 816, 758, 826, 714, 848), '#fffaf0', { over: true, k: .35 }); ink([[660, 834], [706, 818], [758, 826], [714, 848], [660, 834]], { w: 2 }); L(708, 818, 712, 846, { w: 1.7 }); for (let i = 0; i < 4; i++) L(674 + i * 9, 832 - i * 3.4, 706 + i * 0, 838 - i * 4, { w: .9, a: .5 }); 
  wash(box(626, 782, 20, 40), '#9ccbd2', { over: true, k: .8 }); R(626, 782, 20, 40, { w: 1.6 }); leaves([[636, 764, 20, 20]], { size: 5 }); flowers([[636, 756, 20, 14]], '#fff0b8', '#f0b73c', { size: 6 });
  leaves([[1130, 716, 66, 60], [1190, 748, 40, 34]], { size: 9 }); flowers([[1130, 696, 60, 42]], ...GERANIUM, { size: 8 }); pot(1140, 780, 92, 84); leaves([[1400, 760, 60, 70]], { size: 9, tones: ['#b6c290', '#7f9a72', '#4f7358'] }); pot(1400, 830, 96, 92, '#5f9ac0'); leaves([[292, 800, 34, 46]], { size: 8 }); flowers([[292, 784, 30, 30]], ...PINKS, { size: 7 }); pot(296, 840, 60, 60);
  finish(36);
}

// a table by the window, kept for whoever comes back
function seat() {
  wash(box(0, 0, 1100, 800), '#eecfa2', { b: '#e0ac86', k: .8, scale: 260, fleck: .04 });
  wash(arch(300, 50, 470, 500, .8), '#fbefd8', { over: true, k: .8 }); wash(arch(326, 78, 418, 458, .8), '#cfe3e2', { b: '#f8dcae', over: true, k: .8 });
  wash((c) => { c.moveTo(326, 420); c.bezierCurveTo(430, 340, 560, 390, 744, 340); c.lineTo(744, 536); c.lineTo(326, 536); }, '#b5c08c', { b: '#8fa577' });
  for (const [x, h, c] of [[372, 90, '#eab08c'], [440, 120, '#f0d29a'], [610, 104, '#dd9a8c'], [676, 80, '#efc68e']]) { wash(box(x, 500 - h, 56, h), c, { over: true }); wash(poly(x - 7, 500 - h, x + 28, 468 - h, x + 63, 500 - h), '#b9603f', { over: true }); R(x, 500 - h, 56, h, { w: 1.4 }); ink([[x - 7, 500 - h], [x + 28, 468 - h], [x + 63, 500 - h]], { w: 1.5 }); R(x + 10, 518 - h, 12, 20, { w: 1.2 }); R(x + 34, 518 - h, 12, 20, { w: 1.2 }); }
  leaves([[400, 510, 80, 30], [560, 506, 90, 34], [700, 512, 50, 30]], { size: 8 }); A(300, 50, 470, 500, .8, { w: 2.8 }); A(326, 78, 418, 458, .8, { w: 2.2 }); L(535, 80, 535, 536, { w: 6, color: '#8d6848' }); L(326, 300, 744, 300, { w: 5, color: '#8d6848' }); wash(box(280, 536, 510, 24), '#b98256', { over: true }); R(280, 536, 510, 24, { w: 2.4 });
  // shelves of books either side
  for (const y of [120, 234, 348]) { books(58, y, 190, 84); books(840, y, 196, 84); wash(many(box(46, y + 84, 214, 12), box(828, y + 84, 220, 12)), '#a06b45', { over: true, k: 1.1 }); R(46, y + 84, 214, 12, { w: 1.8 }); R(828, y + 84, 220, 12, { w: 1.8 }); }
  glow(535, 190, 200, '255,220,150', .5);
  // table
  shade(poly(130, 640, 970, 640, 990, 800, 110, 800), .5); wash(poly(150, 590, 950, 590, 1080, 700, 20, 700), '#c98d5b', { b: '#ab7044', over: true, k: 1.05 }); wash(box(20, 700, 1060, 34), '#9c6540', { over: true, k: 1.1 }); ink([[150, 590], [950, 590], [1080, 700], [20, 700], [150, 590]], { w: 2.8 }); L(20, 734, 1080, 734, { w: 2.6 }); for (let i = 0; i < 7; i++) C(120 + i * 130, 604 + (i % 3) * 26, 160 + i * 130, 600 + (i % 3) * 26, 200 + i * 130, 610 + (i % 3) * 26, 250 + i * 130, 604 + (i % 3) * 26, { w: 1.2, a: .4 });
  shade(oval(560, 672, 170, 14), .5, { soft: 3 }); wash(poly(398, 660, 560, 640, 566, 676, 392, 692), '#fffaf0', { over: true, k: .35 }); wash(poly(560, 640, 716, 656, 730, 690, 566, 676), '#fffaf0', { over: true, k: .35 }); ink([[398, 660], [560, 642], [716, 656], [730, 690], [566, 677], [392, 692], [398, 660]], { w: 2.4 }); L(560, 642, 566, 677, { w: 2 }); for (let i = 0; i < 3; i++) { L(416, 666 + i * 7, 546, 652 + i * 7, { w: 1, a: .5 }); L(580, 652 + i * 7, 690, 663 + i * 7, { w: 1, a: .5 }); } L(664, 690, 752, 646, { w: 6, color: '#c0564a' });
  cup(300, 640, 2.3); C(292, 600, 276, 574, 310, 560, 296, 530, { w: 2, a: .4 }); C(312, 602, 300, 578, 330, 566, 316, 540, { w: 1.7, a: .35 });
  wash(poly(816, 580, 866, 580, 876, 660, 806, 660), '#9fc0b8', { b: '#7aa39c', over: true }); ink([[816, 580], [806, 660], [876, 660], [866, 580]], { w: 2.2 }); leaves([[840, 530, 54, 52]], { size: 8 }); flowers([[840, 514, 52, 46]], ...PINKS, { size: 9 });
  finish(34);
}

// a row of rooftops along the foot of the page
function rooftops() {
  const cols = [['#e9a78c', '#d98472'], ['#f0c98a', '#e2a65e'], ['#b7c39a', '#93a77d'], ['#e8b9ae', '#d1908a'], ['#f3dfba', '#e5c08e'], ['#a9bfc0', '#84a1a5'], ['#dba270', '#c0794f']];
  let x = -20, i = 0;
  while (x < 2420) {
    const w = rr(120, 200), h = rr(150, 250), y = 380 - h, [a, b] = cols[i % 7], kind = i % 3; i++;
    wash(box(x, y, w, h), a, { b, over: true, fleck: .05 });
    if (kind === 0) { wash(poly(x - 12, y, x + w / 2, y - 66, x + w + 12, y), '#bb6241', { b: '#97503a', over: true, k: 1.05 }); ink([[x - 12, y], [x + w / 2, y - 66], [x + w + 12, y], [x - 12, y]], { w: 2.2 }); }
    else { const q = kind === 1 ? '#7d899c' : '#c0704b'; wash(poly(x - 12, y, x + 20, y - 46, x + w - 20, y - 46, x + w + 12, y), q, { over: true, k: 1.05 }); ink([[x - 12, y], [x + 20, y - 46], [x + w - 20, y - 46], [x + w + 12, y], [x - 12, y]], { w: 2.2 }); wash(box(x + w * .66, y - 76, 22, 40), '#b57f66', { over: true }); R(x + w * .66, y - 76, 22, 40, { w: 1.7 }); }
    L(x, y, x, 380, { w: 2 }); L(x + w, y, x + w, 380, { w: 2 }); shade(box(x, y, w, 12), .5);
    const n = w > 160 ? 3 : 2; for (let r = 0; r < 2; r++) for (let c = 0; c < n; c++) { const X = x + w * (c + .5) / n - 13, Y = y + 28 + r * 74; if (Y > 320) continue; const lit = rnd() < .45; wash(box(X, Y, 26, 42), lit ? '#ffd987' : '#6d7a88', { b: lit ? '#f2ae5e' : '#8d9a9d', over: true }); R(X, Y, 26, 42, { w: 1.8 }); L(X + 13, Y, X + 13, Y + 42, { w: 1.2 }); if (rnd() < .6) { leaves([[X + 13, Y + 46, 20, 7]], { size: 5 }); flowers([[X + 13, Y + 43, 18, 6]], ...(rnd() < .5 ? PINKS : GERANIUM), { size: 5 }); } }
    x += w + 2;
  }
  leaves(range(16, (k) => [k * 160 + rr(-30, 30), 374, rr(50, 90), rr(24, 44)]), { size: 9 }); flowers(range(9, (k) => [k * 280 + 80, 366, 50, 24]), ...PINKS, { size: 7 });
}

const SCENES = {
  paris: { w: 1000, h: 1250, seed: 11, paint: paris }, kyoto: { w: 1000, h: 1250, seed: 23, paint: kyoto }, edinburgh: { w: 1000, h: 1250, seed: 37, paint: edinburgh },
  tuscany: { w: 1500, h: 1000, seed: 41, paint: tuscany }, naxos: { w: 1500, h: 1000, seed: 53, paint: naxos },
  seat: { w: 1100, h: 800, seed: 61, paint: seat }, rooftops: { w: 2400, h: 400, seed: 71, paint: rooftops },
};
