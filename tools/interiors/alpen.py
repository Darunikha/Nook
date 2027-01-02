"""Alpenglow, Queenstown: a stone and timber lodge by the lake. The ridge runs west to east, so the whole east gable is glass over the water; the hearth and the counter share the north wall, books are west, the front door and a cushioned window seat south, and the deck with its fire bowl lies east."""
from kit import *
W, D, H = 7.8, 7.0, 3.5
STONE, MORTAR, BEAM, HONEY, WOOD, FLOOR, CREAMY, WOOL, TEAL, LILAC, PLUM, ROSE, MOSS, RUST, SLATE = '#8f8d92', '#6c6a70', '#8a5734', '#c68d55', '#a5693c', '#b27d4e', '#f1e6d2', '#ece2cf', '#5d817a', '#a48fb8', '#765f86', '#d78f96', '#8a9668', '#b96b48', '#5b6068'
EAVE, RIDGE = 2.75, 4.95
SUN = dict(dir=(-.78, .22, -.42), power=2.8, color='#ffd3b4', angle=5); SKY = ('#eadfe6', 1.25); FILL = 125; LAMPS = 10
BOUNDS = [(.9, 7.1, .7, 6.3), (8.5, 10.9, .6, 6.4)]
E_WIN = [(.45, 2.75, .6, 2.45), (4.25, 6.55, .6, 2.45)]; E_DOOR = (3.0, 4.0, 0, 2.3); S_WIN = (1.5, 4.9, .84, 2.35); S_DOOR = (6.0, 6.95, 0, 2.2)
slope = lambda u: EAVE + (RIDGE - EAVE) * min(u, D - u) / (D / 2)
GABLE = [[(1.55, 2.92), (3.3, 2.92), (3.3, slope(3.3) - .5), (1.55, slope(1.55) - .5)], [(D - 1.55, 2.92), (D - 1.55, slope(1.55) - .5), (D - 3.3, slope(3.3) - .5), (D - 3.3, 2.92)]]
inset = lambda z: max(0, (z - EAVE) / (RIDGE - EAVE) * D / 2)
TONES = ['#765f86', '#5d817a', '#c08a4e', '#6b7a5a', '#8a7a5c', '#d2b287', '#56707a', '#b96b48', '#e0cba2', '#6d4a3a']
def put_at(x, y, z, f, *a, **k):
    with at(x, y, z): f(*a, **k)
def big(a, b, z, t, n, deep=.4):
    """a wide window in a heavy timber frame on a stone sill"""
    window(a, b, z, t, BEAM, n, 1, depth=.24, sill=False, trim=0, bar=.05)
    for u in (a - .08, b + .08): box(.16, .1, t - z + .1, u, -.03, z - .05, BEAM, .016, wob=.006)
    box(b - a + .6, .13, .2, (a + b) / 2, -.04, t, BEAM, .022, wob=.007); box(b - a + .36, deep, .08, (a + b) / 2, .18 - deep / 2, z - .08, HONEY, .018, wob=.004)
def rafters(y):
    """boards along the slope of a gable wall, over the stepped ends of its cladding"""
    L = math.hypot(D / 2, RIDGE - EAVE); tl = math.atan2(RIDGE - EAVE, D / 2)
    for s in (-1, 1):
        with at(D / 2 + s * D / 4, y, (EAVE + RIDGE) / 2 - .2, 0, 1, 0, s * tl): box(L + .1, .1, .24, 0, 0, 0, BEAM, .016, wob=.004)
def lodge_door(w, h):
    """boards below, two panes above, hinge at x = 0"""
    box(w, .055, .95, w / 2, 0, 0, WOOD, .008); [box(.15, .02, .72, .13 + i * (w - .26) / 4, s * .03, .12, vary(HONEY, .06), .008) for i in range(5) for s in (-1, 1)]
    for u in (.06, w - .06): box(.12, .055, h - .95, u, 0, .95, WOOD, .006)
    box(w, .055, .13, w / 2, 0, h - .13, WOOD, .006); box(.035, .035, h - 1.05, w / 2, 0, .95, WOOD, .004)
    for s in (-1, 1): tube([(w - .07, s * .04, .98), (w - .07, s * .09, 1.02), (w - .07, s * .09, 1.14), (w - .07, s * .04, 1.18)], .012, IRON, n=2)
def chair_(k=0): dining(WOOD, (TEAL, LILAC)[k % 2])
def peaks(w, h, k=0):
    """a small watercolour of the mountains at dusk"""
    frame(w, h, (BEAM, HONEY)[k % 2], CREAMY); F = lambda P, c, y: flat([[(x * w, y, z * h) for x, z in P]], c); F([(-.38, .14), (.38, .14), (.38, .86), (-.38, .86)], ('#ecc3c0', '#d9cfe2')[k % 2], -.0155)
    F([(-.38, .34), (-.2, .62), (-.08, .48), (.1, .74), (.24, .52), (.38, .62), (.38, .3), (-.38, .3)], ('#8d7ba6', '#7d8fa6')[k % 2], -.0162); F([(.03, .64), (.1, .74), (.17, .63), (.1, .66)], '#f6efee', -.0168); F([(-.24, .56), (-.2, .62), (-.15, .56)], '#f6efee', -.0168); F([(-.38, .14), (.38, .14), (.38, .34), (-.38, .34)], '#6fb0ae', -.0168)
def lights(a, b, sag=.35, n=8, r=.02):
    a, b = Vector(a), Vector(b); P = [a.lerp(b, i / 12) - Vector((0, 0, sag * 4 * (i / 12) * (1 - i / 12))) for i in range(13)]; tube(P, .0055, IRON, n=1, res=5)
    for i in range(n): t = (i + .5) / n; p = a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t))); lathe([(0, 0), (.014, 0), (.014, -.035), (r * 1.5, -.065), (r * 1.3, -.095), (0, -.11)], p.x, p.y, p.z, '#ffe3a4', 10, glow=3.2)
def lupins(r=.24, h=.4, c=SLATE, n=8, size=.66):
    pot(r, h, c); bush('fern', r * 1.1, size * .6, 16, .28, h * .8); [sprig('lupin', (r * .7 * (i / n) * math.cos(i * 2.4), r * .7 * (i / n) * math.sin(i * 2.4), h * .9), (math.cos(i * 2.4) * .25, math.sin(i * 2.4) * .25, 1), size * rr(.8, 1.1), rr(.92, 1.06), .5) for i in range(n)]
def fire_bowl(r=.62, h=.46):
    """a ring of round stones with embers in it; the flames are the page's own"""
    with put(layer='shell'):
        for j in range(3):
            n = 13
            for i in range(n): a = 2 * pi * (i + .5 * (j % 2)) / n; soft(2 * pi * r / n * 1.02, .2, h / 3 * 1.04, r * math.cos(a) * .9, r * math.sin(a) * .9, j * h / 3, vary(STONE, .12), e=3.4, turn=a + pi / 2)
        for i in range(11): a = 2 * pi * i / 11; box(2 * pi * r / 11 * 1.1, .25, .06, r * .9 * math.cos(a), r * .9 * math.sin(a), h, vary('#a29fa2', .07), .016, turn=a + pi / 2, wob=.006)
        disc(r * .78, .04, 0, 0, h * .55, '#4a4040')
    for i in range(5): a = i * 1.3; tube([(-.26 * math.cos(a), -.26 * math.sin(a), h * .72 + i * .016), (.26 * math.cos(a), .26 * math.sin(a), h * .78 + i * .02)], .042, '#5a4030', n=1, res=9)
    for i in range(6): a = i * 1.05; soft(.1, .1, .07, .15 * math.cos(a), .15 * math.sin(a), h * .7, '#e8743a', e=2, glow=1.6)
    lamp_at(0, 0, h + .3, 1.6, .12, '#ff9d55')
def deck_chair(c=HONEY, wool=True):
    """a slatted timber armchair with a sheepskin, as out by the fire"""
    adirondack(c)
    if wool: fleece(.56, .8, WOOL, .1, 0, -.06, .33)

def build():
    planks(W, D, FLOOR, .18, 1.9, 'x', tone=.1); box(W + .66, D + .66, .05, W / 2, D / 2, -.058, '#6b4630', 0); skirting(W, D, BEAM, [('e', E_DOOR[0] - .14, E_DOOR[1] + .14), ('s', S_DOOR[0] - .14, S_DOOR[1] + .14), ('n', .85, 3.05)]); gable = [(-.3, 0), (D + .3, 0), (D + .3, EAVE - .1), (D / 2, RIDGE + .06), (-.3, EAVE - .1)]
    with wall('e', W, D):          # u = D - y: glass from side to side and up into the gable
        slab(gable, [outline(*q) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3])] + GABLE, .3, MORTAR, up=0); S_ = [*E_WIN, E_DOOR]; stones(0, .4, 0, 2.7, STONE, 0, row=.25, out=.04, cw=(.2, .4)); stones(D - .4, D, 0, 2.7, STONE, 0, row=.25, out=.04, cw=(.2, .4))
        for q in E_WIN: stones(q[0], q[1], 0, q[2] - .09, STONE, 0, row=.25, out=.04, cw=(.24, .5))
        steps = [(a, b, z / 10, z / 10 + .1) for z in range(29, 47) for P in GABLE for a, b in [(max(min(p[0] for p in P), min(q for q in [i * .05 for i in range(141)] if slope(q) - .5 > z / 10) if slope(D / 2) - .5 > z / 10 else 9), min(max(p[0] for p in P), D - min(q for q in [i * .05 for i in range(141)] if slope(q) - .5 > z / 10) if slope(D / 2) - .5 > z / 10 else -9))] if b > a]
        laps(0, D, 2.62, RIDGE, HONEY, steps, h=.1, roof=inset); big(*E_WIN[0], 3); big(*E_WIN[1], 3); box(D, .14, .24, D / 2, -.05, 2.62, BEAM, .022, wob=.006)
        for P in GABLE:
            C = [(x, .12, z) for x, z in P]; tube(C, .05, BEAM, closed=True, n=1, res=8); m = (P[0][0] + P[1][0]) / 2 if P[0][0] != P[1][0] else (P[0][0] + P[2][0]) / 2; box(.07, .07, slope(m) - .5 - 2.92, m, .12, 2.92, BEAM, .01)
        rafters(-.07)
        for P in GABLE:
            (x0, z1), (x1, z2) = P[2], P[3]; t = math.atan2(z2 - z1, x1 - x0); t = t - pi if t > pi / 2 else t + pi if t < -pi / 2 else t
            with at((x0 + x1) / 2, -.055, (z1 + z2) / 2 - .05, 0, 1, 0, -t): box(math.dist((x0, z1), (x1, z2)) + .16, .07, .17, 0, 0, 0, BEAM, .014, wob=.004)
        box(.18, .12, RIDGE - 2.9, D / 2, -.04, 2.8, BEAM, .018); a, b, _, t = E_DOOR
        for u in (a - .07, b + .07): box(.15, .36, t, u, .1, 0, BEAM, .014, wob=.005)
        box(b - a + .44, .36, .2, (a + b) / 2, .1, t, BEAM, .018); box(b - a, .36, .04, (a + b) / 2, .14, -.035, STONE, .006)
        with at(a + .03, .3, .01, pi - 1.5): lodge_door(b - a - .06, t - .04)
    with wall('s', W, D):          # u = W - x
        slab(outline(-.3, W + .3, 0, EAVE), [outline(*S_WIN), outline(S_DOOR[0], S_DOOR[1], .001, S_DOOR[3])], .3, MORTAR, up=.05); stones(0, W, 0, EAVE, STONE, 0, row=.25, out=.04, holes=[(S_WIN[0] - .1, S_WIN[1] + .1, S_WIN[2] - .1, S_WIN[3] + .12), (S_DOOR[0] - .1, S_DOOR[1] + .1, 0, S_DOOR[3] + .12)], cw=(.24, .5))
        big(*S_WIN, 4, .25); a, b, _, t = S_DOOR
        for u in (a - .07, b + .07): box(.15, .36, t, u, .08, 0, BEAM, .014, wob=.005)
        box(b - a + .44, .36, .2, (a + b) / 2, .08, t, BEAM, .018)
        with at(a + .02, .12, .01): lodge_door(b - a - .04, t - .03)
        put_at(5.42, -.06, 1.5, sconce, IRON, .5); put_at(.75, -.07, 1.35, peaks, .6, .62, 0)
    with wall('n', W, D):          # the hearth at the left, then the coffee counter
        slab(outline(-.3, W + .3, 0, EAVE), [], .2, MORTAR, up=.05); stones(0, W, 0, EAVE, STONE, 0, row=.25, out=.04, cw=(.24, .5))
        put_at(1.95, -.03, 0, fireplace, 2.0, 1.28, .28, '#96949a', BEAM); box(1.6, .26, 1.9, 1.95, -.13, 1.36, MORTAR, .01); stones(1.15, 2.75, 1.38, 3.6, '#96949a', -.27, row=.23, out=.05, cw=(.2, .46))
        for u, t in ((1.15, pi / 2), (2.75, -pi / 2)):
            with at(u, -.13, 0, t): stones(-.14, .14, 1.38, 3.5, '#96949a', 0, row=.23, out=.04, cw=(.18, .3))
        put_at(1.95, -.33, 1.72, peaks, .86, .62, 0)
        for u, h, c in ((1.2, .24, TEAL), (1.42, .15, CREAMY), (2.66, .22, LILAC)): put_at(u, -.4, 1.38, vase, c, h, .06)
        put_at(1.2, -.4, 1.56, bush, 'fern', .1, .2, 10, .2, 0); [put_at(2.66, -.4, 1.58, sprig, 'lupin', (0, 0, 0), (x, -.1, 1), .34, 1, .3) for x in (-.3, 0, .3)]; put_at(1.66, -.42, 1.38, candle, .13, .035); put_at(2.42, -.42, 1.38, candle, .1, .035)
        box(3.3, .44, .88, 5.35, -.26, 0, WOOD, .012); box(3.4, .52, .05, 5.35, -.29, .88, HONEY, .016)
        for i in range(6): u = 3.7 + (i + .5) * 3.3 / 6; box(.47, .024, .64, u, -.49, .13, HONEY, .014); lathe([(0, 0), (.013, .004), (.013, .02), (0, .028)], u + .17, -.505, .5, IRON, 10)
        for z, k in ((1.4, 'jcb'), (1.82, 'vjc'), (2.24, 'jbv')):
            with at(5.05, -.04, z): shelf(2.5, .26, HONEY, .042)
            with at(3.85, -.175, z), put(dens=.8): crockery(2.38, .18, k, (CREAMY, TEAL, '#d8b48c', LILAC, '#e7d3a6', MOSS, '#a9b4bb'))
        put_at(6.95, -.05, 1.32, chalkboard, .74, 1.1, HONEY, '#45484c'); put_at(3.25, -.06, 1.5, sconce, IRON, .5)
    with wall('w', W, D):          # u = y: books to the eaves, boards above
        slab(gable, [], .2, MORTAR, up=0); stones(0, D, 0, EAVE, STONE, 0, row=.25, out=.04, cw=(.24, .5)); laps(0, D, EAVE, RIDGE, HONEY, roof=inset); rafters(-.07); box(D, .14, .2, D / 2, -.05, EAVE - .08, BEAM, .02, wob=.006)
        for u in (1.95, 3.7): put_at(u, -.05, 0, bookcase, 1.6, 2.45, .36, WOOD, 6, .88, tones=TONES)
        put_at(5.35, -.07, 1.3, peaks, .6, .78, 1); put_at(.62, -.07, 1.35, peaks, .5, .62, 1); put_at(3.5, -.05, 3.35, wreath, .36)
    # ---- the roof: boards on rafters, three heavy frames
    hyp = math.hypot(D / 2 + .2, (RIDGE - EAVE) * (D / 2 + .2) / (D / 2)); tl = math.atan2(RIDGE - EAVE, D / 2); z0 = EAVE - .2 * math.tan(tl)
    for y, t in ((-.2, 0), (D + .2, pi)):
        with at(W / 2, y, z0 + .08, t, 1, tl):
            n = round(hyp / .17)
            for i in range(n): box(W + .5, hyp / n - .005, .035, 0, (i + .5) * hyp / n, .03, vary('#cf9a63', .08), .004)
            box(W + .9, hyp + .08, .03, 0, hyp / 2, .09, '#a8713f', 0)
            for i in range(10): box(.1, hyp, .13, -W / 2 + .2 + i * (W - .4) / 9, hyp / 2, -.1, vary(BEAM, .05), .014, wob=.004)
    box(W + .1, .2, .24, W / 2, D / 2, RIDGE - .24, BEAM, .02, wob=.005)
    for x in (1.7, 3.9, 6.1):
        with at(x, 0, 0, pi / 2): truss(D, EAVE - .06, RIDGE - EAVE - .1, BEAM, .18)
    for y in (.06, D - .06): box(W, .14, .18, W / 2, y, EAVE - .1, BEAM, .016)
    # ---- outside: the deck, and the stone front seen from it
    box(4.0, 11.2, .05, W + 2.15, 3.5, -.08, '#5a3c28', 0); [box(.08, b - a, .1, W + .36, (a + b) / 2, -.03, BEAM, .008) for a, b in ((-2.1, D - E_DOOR[1] - .08), (D - E_DOOR[0] + .08, 9.0))]
    with at(W + .3, -2.1, 0): planks(3.9, 11.2, '#b3835a', .17, 1.9, 'x', tone=.12)
    with at(-1.0, -2.1, 0): planks(W + 1.3, 1.8, '#b3835a', .17, 1.9, 'x', tone=.12)
    with wall('e', W, D), at(0, .3, 0, pi):
        neg = lambda q: (-q[1], -q[0], q[2], q[3]); stones(-D - 1.0, 1.0, 0, 2.7, STONE, -.01, row=.25, out=.05, holes=[(-q[1] - .1, -q[0] + .1, q[2] - .1, q[3] + .12) for q in (*E_WIN, E_DOOR)], cw=(.24, .5)); [box(1.0, .05, 2.75, u, .03, 0, MORTAR, .002) for u in (-D - .5, .5)]
        for q in E_WIN: a, b, z, t = neg(q); [box(.15, .09, t - z + .1, u, -.06, z - .05, BEAM, .012) for u in (a - .07, b + .07)]; box(b - a + .4, .28, .08, (a + b) / 2, -.12, z - .09, '#a29fa2', .016)
        a, b = -E_DOOR[1], -E_DOOR[0]; [box(.15, .09, 2.35, u, -.06, 0, BEAM, .012) for u in (a - .07, b + .07)]
        laps(-D, 0, 2.66, RIDGE, '#b87d4a', [(-b, -a, e, f) for a, b, e, f in steps], h=.1, y=-.03, roof=inset); box(D + 1.9, .16, .28, -D / 2, -.1, 2.45, BEAM, .024, wob=.006)
        for s in (-1, 1):
            u = -D / 2 + s * (D / 4 + .3)
            with at(u, -.5, EAVE + .78, 0, 1, 0, s * tl): box(hyp + .7, .18, .24, 0, 0, 0, HONEY, .02, wob=.005); box(hyp + .7, 1.3, .05, 0, .3, .24, '#a8713f', .004)
    for x, y in ((11.65, -1.9), (11.65, .9), (11.65, 6.3), (11.65, 8.9)): box(.16, .16, rr(.72, .9), x, y, 0, '#7a5a42', .03, wob=.008)
    # ---- furniture
    with put(layer='stuff'):
        with at(5.3, 5.5, 0):      # the counter
            with put(layer='shell'):
                box(3.1, .6, .98, 0, 0, 0, WOOD, .012); box(3.34, .82, .085, 0, 0, .98, HONEY, .03, wob=.006); box(3.14, .64, .1, 0, 0, 0, BEAM, .012); n = 20
                with at(0, -.3, .1): [box(3.06 / n - .006, .028, .84, -1.53 + (i + .5) * 3.06 / n, -.012, .02, vary(HONEY, .08), .005) for i in range(n)]
                for s in (-1, 1): box(.03, .5, .82, s * 1.56, 0, .12, WOOD, .014)
            put_at(-.85, .02, 1.065, pastry_case, 1.2, .56, .5, BEAM); put_at(.28, .05, 1.065, espresso, '#83838a', BEAM); put_at(.9, -.02, 1.065, cake_dome, '#b0643c'); put_at(1.36, .06, 1.065, bouquet, LILAC, ('lupin', 'white', 'fir'), 7, .18, .06, .24, .1)
            for u in (.6, 1.12): put_at(u, -.26, 1.065, cup, CREAMY)
        for x in (4.75, 5.55, 6.35):
            with at(x, 4.75, 0, rr(-.4, .4)): stool(.7, WOOD, TEAL)
        for u, h, c in ((3.95, .24, CREAMY), (4.2, .18, MOSS), (6.75, .22, LILAC)): put_at(u, 6.7, .93, jar, c, h, .075)
        # round the fire
        rug(2.5, 2.2, '#8a7396', '#e2d3bb', 1.95, 4.75); flat([[(1.95 + x + .15 * math.cos(k * pi / 2), 4.75 + y + .13 * math.sin(k * pi / 2), .0195) for k in range(4)] for y in (-.74, .74) for x in (-.96, -.48, 0, .48, .96)], ROSE)
        with seat(1):
            with at(3.0, 5.05, 0, pi + .95): armchair(TEAL, WALNUT, ROSE, False); throw(.5, 1.0, '#b9838c', CREAMY, 0, .42, 1.07)
            with at(.95, 5.05, 0, pi - .95): armchair('#9a8577', WALNUT, CREAMY, False); fleece(.56, .74, WOOL, .1, 0, -.06, .5)
            with at(1.95, 4.6, 0): round_table(.3, .46, HONEY, BEAM); put_at(-.1, .06, .46, book_pile, 3, TONES); put_at(.1, -.08, .46, cup, LILAC); put_at(.06, .14, .46, candle, .09, .032)
            with at(1.95, 5.5, 0): soft(.62, .5, .36, 0, 0, .02, WOOL, e=2.5, puff=.15); fleece(.66, .56, WOOL, 0, 0, 0, .37)
        put_at(3.1, 6.2, 0, basket, .2, .32)
        with at(.72, 6.35, 0, .2): firewood(6, .055, .36)
        put_at(.62, 4.22 + .5, 0, shade_lamp, 1.58, '#f4dfae', BEAM, k=1.1, r=.24)
        # the cushioned seat under the south window
        with at(4.6, .34, 0, pi):
            with put(layer='shell'): box(3.5, .58, .42, 0, 0, 0, WOOD, .014); [box(.78, .024, .28, (i - 1.5) * .86, -.295, .07, HONEY, .014) for i in range(4)]
            for i in range(3): soft(1.16, .58, .13, (i - 1) * 1.16, 0, .41, vary('#d9cdb8', .03), e=5, puff=.15)
            for u, c, s in ((-1.5, LILAC, .42), (-1.08, CREAMY, .38), (.95, ROSE, .38), (1.45, TEAL, .42)): cushion(c, u, .16, .54, s, rr(-.12, .12), -.26)
            fleece(.7, .62, WOOL, .1, -.35, -.02, .53)
        with at(4.75, 1.32, 0):
            round_table(.44, .72, HONEY, BEAM); put_at(.16, .1, .72, bud_vase, CREAMY, .15, 'lupin', 3, .28); put_at(-.16, .1, .72, cup, TEAL)
            with at(-.02, -.18, .72, pi + .15): open_book(PLUM, .95)
            with at(.1, .76, 0, .1): chair_(1)
        # the long table in the middle
        with at(4.15, 3.05, 0, .0):
            plank_table(1.9, .88, .75, HONEY, BEAM, 4)
            for k, (x, y, t) in enumerate(((-.5, .76, .06), (.5, .76, -.08), (-.5, -.78, pi - .1), (.5, -.78, pi + .1))):
                with at(x, y, 0, t): chair_(k)
            put_at(.05, .05, .75, bouquet, TEAL, ('lupin', 'white', 'fir'), 8, .2, .065, .25, .1); put_at(-.35, .16, .75, candle, .12, .036); put_at(.62, .18, .75, book_pile, 3, TONES); put_at(.38, -.22, .75, cup, CREAMY)
            with at(-.55, -.2, .75, .1): open_book(TEAL, 1)
        # the tables at the lake windows
        with seat(2):
            with at(7.3, 4.7, 0, pi / 2): plank_table(1.9, .62, .76, HONEY, BEAM, 3)
            for y, t, k in ((5.1, .06, 0), (4.25, -.1, 1)):
                with at(6.72, y, 0, pi / 2 + t): chair_(k)
            put_at(7.4, 3.97, .76, shade_lamp, .46, '#f4dfae', LILAC, True, .8, .15); put_at(7.42, 5.48, .76, book_pile, 4, TONES); put_at(7.24, 4.45, .76, cup, CREAMY)
            with at(7.22, 4.85, .76, -pi / 2): open_book(PLUM, 1.05)
            put_at(7.44, 4.3, .76, bud_vase, TEAL, .14, 'lupin', 3, .24)
        with at(6.95, 1.55, 0):
            round_table(.42, .75, HONEY, BEAM); put_at(.08, .06, .75, bud_vase, LILAC, .15, 'white', 3, .26); put_at(-.16, -.1, .75, cup, TEAL)
            for dx, dy, t, k in ((-.05, .72, .05, 0), (-.72, -.1, pi / 2 + .1, 1)):
                with at(dx, dy, 0, t): chair_(k)
        put_at(7.25, .5, 0, tall_plant, .22, .42, SLATE, 1.25, 9, .48); put_at(.5, .55, 0, tall_plant, .24, .46, '#8a6a4a', 1.35, 10, .5)
        with at(3.48, 6.35, 0): pot(.17, .34, SLATE); bush('fern', .32, .5, 30, .36, .28)
        for y in (.75, 1.5, 2.3, 5.0, 5.9): put_at(W + .06, y, .6, pot, .07, .12, (TEAL, SLATE)[int(y * 2) % 2], False); put_at(W + .06, y, .6, bush, ('fern', 'leaf')[int(y * 2) % 2], .12, .18, 14, .15, .1)
        for u in (3.2, 4.2, 5.2, 6.0): put_at(u, -.06, .84, pot, .07, .12, (LILAC, SLATE)[int(u) % 2], False); put_at(u, -.06, .84, bush, ('white', 'fern')[int(u) % 2], .12, .18, 12, .16, .1)
        for x, y, z, d, s in ((1.7, 4.9, 2.7, .55, 1.05), (3.9, 2.55, 2.7, .6, 1.1), (3.9, 3.6, 2.7, .6, 1.1), (6.1, 2.6, 2.7, .6, 1.0), (4.6, 5.35, 2.66, .5, .9), (6.1, 5.3, 2.66, .5, .9), (4.75, 1.3, 2.66, .5, .9)): put_at(x, y, 0, woven, z, d, .25 * s, .24 * s, '#c79a5c', 1.0 * s)
        # ---- the deck and its fire
        with seat(4):
            put_at(10.35, 3.35, 0, fire_bowl)
            with at(9.1, 2.55, 0, pi / 2 + .5): deck_chair()
            with at(9.25, 4.3, 0, pi / 2 - .55): deck_chair()
            with at(8.95, 3.4, 0): low_table(.5, .5, .46, HONEY); put_at(.1, .08, .46, cup, LILAC)
            with at(8.9, 3.32, .46, -pi / 2): open_book(TEAL, .8)
        with at(10.5, 5.2, 0, -.05): deck_chair()
        with at(9.0, .55, 0):
            round_table(.42, .74, HONEY, BEAM); put_at(.05, .05, .74, bud_vase, TEAL, .14, 'lupin', 3, .26)
            for dx, dy, t, k in ((-.02, .72, .05, 0), (.7, -.1, -pi / 2, 1)):
                with at(dx, dy, 0, t): chair_(k)
        with at(8.45, 6.4, 0, pi / 2): firewood(7, .055, .38)
        for x, y, s in ((8.45, 1.55, .6), (8.45, 5.55, .6), (11.3, 6.9, .7), (11.35, .2, .7)): put_at(x, y, 0, lupins, .23, .38, SLATE, 7, s)
        for i in range(46):      # lupins and grasses along the edge of the deck
            y = -1.9 + i * .235 + rr(-.08, .08); x = 11.95 + rr(-.1, .35); g = -.15
            if i % 3 == 0: sprig('lupin', (x, y, g), (rr(-.15, .1), rr(-.15, .15), 1), rr(.55, .8), rr(.92, 1.06), .7)
            sprig('leaf' if i % 4 else 'fern', (x - .05, y + .1, g), (rr(-.3, .2), rr(-.3, .3), 1), rr(.3, .45), rr(.9, 1.05), .6)
        for a, b in (((W + .45, -.8, 2.55), (11.65, .9, 2.6)), ((W + .45, 7.6, 2.55), (11.65, 6.3, 2.6)), ((11.65, .9, 2.6), (11.65, 6.3, 2.6))): lights(a, b, .22, 9, .026)
        for y in (.9, 6.3): box(.09, .09, 2.7, 11.65, y, 0, '#7a5a42', .02, wob=.005)
        for a, b in (((1.7, .2, 2.68), (1.7, 6.5, 2.68)), ((6.1, .2, 2.68), (6.1, 6.8, 2.68))): lights(a, b, .16, 13)

ARRIVE = dict(eye=(1.25, .95, 1.64), look=(4.6, 5.0, 1.5), fov=68)
SEATS = [dict(id='hearth-armchair', n=1, name='The armchair by the hearth', kind='Armchair', note='A blanket over the back, a fire in front. The sheepskin was here first.', spot=(3.0, 5.05, 1.0), eye=(2.75, 4.95, 1.24), look=(1.55, 6.9, 1.1), fov=70),
         dict(id='lake-window', n=2, name='The lake window', kind='Window seating', note='The water does all the moving, so you do not have to.', spot=(7.1, 4.7, 1.15), eye=(6.5, 4.85, 1.34), look=(8.6, 5.05, 1.28), fov=70),
         dict(id='window-nook', n=3, name='The sheepskin nook', kind='Reading corner', note='Under the long window, one cushion more than strictly necessary.', spot=(4.75, .5, 1.0), eye=(4.7, .62, 1.28), look=(4.35, 5.0, 1.5), fov=70),
         dict(id='fire-bowl', n=4, name='The chair by the fire bowl', kind='Outdoor table', note='When the peaks turn pink, everyone stops typing. House rule.', spot=(9.1, 2.55, .95), eye=(8.75, 2.65, 1.24), look=(11.2, 3.7, 1.14), fov=70)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(6.9, 3.6, 1.6), look=(1.4, 3.2, 1.5), fov=70), dict(eye=(11.0, 5.9, 1.6), look=(8.0, 2.6, 1.5), fov=70)]
