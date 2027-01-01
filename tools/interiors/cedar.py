"""Cedar & Salt, Vancouver: a red-cedar cabin with a stone chimney. The door and the long window are south, the fire is west, the big windows and the open porch door look east over the firs; the ridge runs south to north."""
from kit import *
W, D, H = 7.6, 6.8, 3.5
CEDAR_, DEEP, BEAM, FLOOR, STONE, GREEN, MOSS, CREAMY, RED, HONEY, WOOD, RUST, INK = '#b9683f', '#95502f', '#744630', '#a9744a', '#a39a8c', '#66836a', '#8d9a68', '#f1e4cb', '#b0463e', '#c48a54', '#96603a', '#c07a48', '#4a4a44'
EAVE, RIDGE = 2.78, 4.6
SUN = dict(dir=(-.72, .3, -.56), power=3.0, color='#ffe6bd', angle=4); SKY = ('#e9ece6', 1.2); FILL = 112; LAMPS = 10
BOUNDS = [(.9, 6.9, .6, 6.2), (8.2, 9.9, .6, 6.2)]
E_WIN = [(.4, 2.35, .78, 2.5), (4.2, 6.4, .78, 2.5)]; E_DOOR = (2.8, 3.75, 0, 2.3); S_DOOR = (1.3, 2.25, 0, 2.2); S_WIN = (3.0, 6.5, .82, 2.4)
inset = lambda z: max(0, (z - EAVE) / (RIDGE - EAVE) * W / 2)
TONES = ['#8d4438', '#66836a', '#c08a4e', '#5f6f4d', '#8a7a5c', '#d2b287', '#56707a', '#b8643c', '#e0cba2', '#6d4a3a']
PLAID = '#b0463e'

def big(a, b, z, t, n):
    """a wide window in a heavy timber frame"""
    window(a, b, z, t, BEAM, n, 2, depth=.24, sill=False, trim=0, bar=.05)
    for u in (a - .07, b + .07): box(.14, .09, t - z + .1, u, -.02, z - .05, BEAM, .014, wob=.005)
    box(b - a + .5, .1, .17, (a + b) / 2, -.025, t, BEAM, .018, wob=.005); box(b - a + .34, .42, .07, (a + b) / 2, -.02, z - .07, HONEY, .016)
def glass_door(w, h, c=DEEP, dark=BEAM):
    """a timber door, glass above and boards below, hinge at x = 0"""
    box(w, .055, .78, w / 2, 0, 0, c, .008); box(w - .24, .024, .5, w / 2, -.03, .14, dark, .014); box(w - .24, .024, .5, w / 2, .03, .14, dark, .014)
    for u in (.06, w - .06): box(.12, .055, h - .78, u, 0, .78, c, .006)
    box(w, .055, .12, w / 2, 0, h - .12, c, .006); box(.035, .035, h - .9, w / 2, 0, .78, c, .004); box(w - .2, .035, .035, w / 2, 0, .78 + (h - .9) / 2, c, .004)
    for s in (-1, 1): tube([(w - .07, s * .04, .95), (w - .07, s * .09, 1.0), (w - .07, s * .09, 1.1), (w - .07, s * .04, 1.15)], .012, IRON, n=2)
def plaid(w, L, x=0, y=0, z=0, turn=0, top=.34, run=.55):
    """a checked woollen blanket thrown over the back of a seat: it falls behind, and forward over the seat"""
    def P(a, b):
        s = b * L; X = (a - .5) * w
        if s < .5: p = (.1, -.5 + s)
        elif s < .68: q = (s - .5) / .18 * pi; p = (.1 - .1 * (1 - math.cos(q)), .05 * math.sin(q))
        else: q = s - .68; p = (-.1 - q * .22, -q)
        return Vector((X + .012 * math.sin(b * 9), p[0] + .01 * math.sin(X * 24), p[1]))
    nu, nv = 10, 16
    with at(x, y, z, turn):
        for i in range(nu):
            for j in range(nv):
                c = '#7c2f2c' if (i % 3 == 1) and (j % 3 == 1) else '#933a35' if (i % 3 == 1) != (j % 3 == 1) else PLAID
                if i % 3 == 2 and j % 3 == 2: c = '#d8b48c'
                sheet(lambda a, b, i=i, j=j: P((i + a) / nu, (j + b) / nv), 1, 2, c, thick=.012, wob=.0005)
def hang(x, y, z, drop, kind='fern', L=.0, c='#8a6a4a'):
    with at(x, y, z - drop):
        lathe([(0, 0), (.1, .01), (.16, .12), (.17, .18), (.15, .18), (0, .14)], 0, 0, 0, c, 22); [tube([(.16 * math.cos(a), .16 * math.sin(a), .18), (0, 0, min(.55, drop - .02)), (0, 0, drop)], .004, IRON, n=1, res=5) for a in (.3, 2.4, 4.5)]
        bush(kind, .36, .3, 40, .34 if kind == 'fern' else .18, .14, droop=.35)
        if L: [trail([(.12 * math.cos(a), .12 * math.sin(a), .16), (.22 * math.cos(a), .22 * math.sin(a), 0), (.22 * math.cos(a), .22 * math.sin(a), -rr(.5, 1) * L)], 'ivy', .045, .14, .035) for a in [i * 2 * pi / 5 for i in range(5)]]
def put_at(x, y, z, f, *a):
    with at(x, y, z): f(*a)
def chair_(): dining(WOOD, GREEN)

def build():
    planks(W, D, FLOOR, .17, 1.8, 'x', tone=.1); box(W, D, .02, W / 2, D / 2, -.055, '#5a3c28', 0)
    gable = [(-.3, 0), (W + .3, 0), (W + .3, EAVE - .1), (W / 2, RIDGE + .06), (-.3, EAVE - .1)]
    hole = lambda q: (q[0], q[1], q[2], q[3])
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, EAVE), [outline(*q) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3])], .3, DEEP, up=.05); laps(0, D, 0, EAVE, CEDAR_, [hole(q) for q in E_WIN] + [hole(E_DOOR)])
        big(*E_WIN[0], 3); big(*E_WIN[1], 3); a, b, _, t = E_DOOR
        for u in (a - .06, b + .06): box(.13, .36, t, u, .1, 0, BEAM, .014, wob=.005)
        box(b - a + .4, .36, .17, (a + b) / 2, .1, t, BEAM, .018); box(b - a, .36, .04, (a + b) / 2, .14, -.035, BEAM, .006)
        with at(a + .03, .3, .01, pi - 1.5): glass_door(b - a - .06, t - .04)
        for u in (2.57, 3.98):
            with at(u, -.03, 1.7): sconce(IRON, .5)
    with wall('s', W, D):          # u = W - x
        slab(gable, [outline(*S_WIN), outline(S_DOOR[0], S_DOOR[1], .001, S_DOOR[3]), outline(3.25, 4.35, 2.98, 3.72)], .3, DEEP, up=0); laps(0, W, 0, RIDGE, CEDAR_, [hole(S_WIN), hole(S_DOOR), (3.25, 4.35, 2.98, 3.72)], roof=inset)
        big(*S_WIN, 5); big(3.25, 4.35, 2.98, 3.72, 2); a, b, _, t = S_DOOR
        for u in (a - .06, b + .06): box(.13, .36, t, u, .1, 0, BEAM, .014, wob=.005)
        box(b - a + .4, .36, .17, (a + b) / 2, .1, t, BEAM, .018)
        with at(a + .02, .12, .01): glass_door(b - a - .04, t - .03)
        with at(.62, -.03, 1.35): frame(.52, .68, HONEY, CREAMY, MOSS)
        with at(2.62, -.03, 1.3): frame(.34, .46, HONEY, CREAMY, '#7d9aa0')
    with wall('n', W, D):          # the coffee wall
        slab(gable, [], .2, DEEP, up=0); laps(0, W, 0, RIDGE, CEDAR_, roof=inset)
        box(3.5, .44, .88, 3.85, -.24, 0, WOOD, .012); box(3.6, .52, .05, 3.85, -.27, .88, HONEY, .016)
        for i in range(6): u = 2.1 + (i + .5) * 3.5 / 6; box(.5, .024, .64, u, -.47, .13, HONEY, .014); lathe([(0, 0), (.013, .004), (.013, .02), (0, .028)], u + .18, -.485, .5, IRON, 10)
        for z, k in ((1.42, 'jcb'), (1.84, 'vjc'), (2.26, 'jbv')):
            with at(3.5, -.02, z): shelf(2.5, .26, HONEY, .042)
            with at(2.3, -.155, z), put(dens=.8): crockery(2.38, .18, k if z < 2 else 'jjv', (CREAMY, GREEN, '#d8b48c', MOSS, '#e7d3a6', RUST, '#7d9aa0'))
        with at(5.25, -.02, 1.35): chalkboard(.72, 1.1, HONEY, '#3f4a44')
        with at(3.8, -.04, 3.05): wreath(.34)
        for u, z_, w, h, c in ((6.15, 1.5, .5, .66, GREEN), (6.85, 1.3, .46, .6, '#7d9aa0'), (6.85, 2.0, .46, .5, RUST), (1.55, 1.5, .46, .6, MOSS)):
            with at(u, -.03, z_): frame(w, h, BEAM, CREAMY, c)
        with at(.8, -.03, 1.4): frame(.5, .66, HONEY, CREAMY, '#7d9aa0')
    with wall('w', W, D):          # u = y: the fire, its chimney, and books on both sides
        slab(outline(-.3, D + .3, 0, EAVE), [], .2, DEEP, up=.05); laps(0, D, 0, EAVE, CEDAR_)
        with at(2.95, -.01, 0): fireplace(1.9, 1.28, .32, STONE, BEAM)
        box(1.5, .28, 2.3, 2.95, -.14, 1.36, shade(STONE, .8), .01); stones(2.2, 3.7, 1.38, 3.55, STONE, -.28, row=.22, out=.05, cw=(.2, .44))
        for u, t in ((2.2, pi / 2), (3.7, -pi / 2)):
            with at(u, -.14, 0, t): stones(-.14, .14, 1.38, 3.5, STONE, 0, row=.22, out=.04, cw=(.18, .3))
        with at(1.15, -.02, 0): bookcase(1.6, 2.42, .36, WOOD, 6, .9, tones=TONES)
        with at(4.85, -.02, 0): bookcase(1.7, 2.42, .36, WOOD, 6, .9, tones=TONES)
        with at(2.95, -.34, 1.85): frame(.72, .56, BEAM, '#dfe0cf', '#6f8a86')
        for u, h, c in ((2.3, .22, GREEN), (2.52, .15, CREAMY), (3.62, .24, RUST)):
            with at(u, -.37, 1.38): vase(c, h, .06)
        with at(2.72, -.38, 1.38): candle(.13, .035)
        with at(3.42, -.38, 1.38): candle(.1, .035)
        with at(6.3, -.02, 1.3): frame(.56, .72, BEAM, CREAMY, GREEN)
    # ---- the roof: boards on rafters, three heavy frames
    hyp = math.hypot(W / 2 + .2, (RIDGE - EAVE) * (W / 2 + .2) / (W / 2)); tl = math.atan2(RIDGE - EAVE, W / 2); z0 = EAVE - .2 * math.tan(tl)
    for x, t in ((-.2, -pi / 2), (W + .2, pi / 2)):
        with at(x, D / 2, z0 + .08, t, 1, tl):
            n = round(hyp / .17)
            for i in range(n): box(D + .5, hyp / n - .005, .035, 0, (i + .5) * hyp / n, .03, vary('#c98f5a', .08), .004)
            box(D + .9, hyp + .08, .03, 0, hyp / 2, .09, '#a8713f', 0)
            for i in range(9): box(.1, hyp, .13, -D / 2 + .2 + i * (D - .4) / 8, hyp / 2, -.1, vary(BEAM, .05), .014, wob=.004)
    box(.2, D + .1, .24, W / 2, D / 2, RIDGE - .24, BEAM, .02, wob=.005)
    for y in (1.5, 3.55, 5.6):
        with at(0, y, 0): truss(W, EAVE - .06, RIDGE - EAVE - .1, BEAM, .17)
    for x in (.06, W - .06): box(.14, D, .18, x, D / 2, EAVE - .1, BEAM, .016)
    # ---- outside: the porch to the east, its posts, rail and roof, and the step at the front
    box(2.75, 10.8, .03, W + 1.67, 3.4, -.07, '#5a3c28', 0); box(W + 1.5, 1.72, .03, W / 2 - .45, -1.14, -.07, '#5a3c28', 0)
    with at(W + .3, -2.0, 0): planks(2.75, 10.8, '#a5754e', .17, 1.9, 'y', tone=.12)
    with at(-1.2, -2.0, 0): planks(W + 1.5, 1.72, '#a5754e', .17, 1.9, 'x', tone=.12)
    with wall('e', W, D), at(0, .3, 0, pi):
        [box(2.3, .03, 3.1, u, .02, 0, DEEP, .002) for u in (-D - 1.15, 1.15)]; laps(-D - 2, 2, 0, 3.12, '#a9563a', [(-q[1], -q[0], q[2], q[3]) for q in E_WIN + [E_DOOR]])
        for q in E_WIN: a, b, z, t = -q[1], -q[0], q[2], q[3]; [box(.14, .05, t - z + .1, u, -.03, z - .05, BEAM, .012) for u in (a - .06, b + .06)]; box(b - a + .4, .06, .15, (a + b) / 2, -.03, t, BEAM, .014); box(b - a + .34, .12, .07, (a + b) / 2, -.05, z - .08, BEAM, .014)
        a, b = -E_DOOR[1], -E_DOOR[0]; [box(.14, .05, 2.3, u, -.03, 0, BEAM, .012) for u in (a - .06, b + .06)]; box(b - a + .4, .06, .15, (a + b) / 2, -.03, 2.3, BEAM, .014)
    PX = W + 2.9
    for y in (-1.9, 1.05, 4.45, 7.6):
        box(.18, .18, 2.5, PX, y, 0, BEAM, .03, wob=.006)
        if y > -1:
            for s in (-1, 1): log((PX, y + s * .05, 1.95), (PX, y + s * .5, 2.42), .045, BEAM)
    box(.18, 10.6, .2, PX, 3.0, 2.44, BEAM, .02, wob=.005)
    with at(W + .3, 3.0, 2.98, -pi / 2, 1, -.155):
        for i in range(16): box(10.6, .186, .035, 0, .09 + i * .19, .0, vary('#b98352', .08), .004)
        for i in range(12): box(.09, 3.05, .12, -5.1 + i * .93, 1.53, -.12, vary(BEAM, .05), .012)
        box(10.8, 3.2, .03, 0, 1.56, .05, '#6f8a78', 0)
    for y0, y1 in ((-1.9, 1.05), (1.05, 4.45), (4.45, 7.6)):
        log((PX, y0, .92), (PX, y1, .92), .05, WOOD); log((PX, y0, .2), (PX, y1, .2), .04, WOOD); n = 13
        for i in range(1, n): y = y0 + i * (y1 - y0) / n; log((PX, y, .2), (PX, y, .9), .022, vary(WOOD, .08))
    # ---- furniture
    with put(layer='stuff'):
        with at(3.85, 5.2, 0):      # the counter
            with put(layer='shell'):
                box(3.1, .6, .98, 0, 0, 0, WOOD, .012); box(3.34, .82, .085, 0, 0, .98, HONEY, .03, wob=.006); box(3.14, .64, .1, 0, 0, 0, BEAM, .012)
                with at(0, -.3, .1):
                    n = 20
                    for i in range(n): box(3.06 / n - .006, .028, .84, -1.53 + (i + .5) * 3.06 / n, -.012, .02, vary(CEDAR_, .09), .005)
                for s in (-1, 1): box(.03, .5, .82, s * 1.56, 0, .12, CEDAR_, .014)
            with at(-.85, .02, 1.065): pastry_case(1.2, .56, .5, BEAM)
            with at(.28, .05, 1.065): espresso('#77746c', BEAM)
            with at(.9, -.02, 1.065): cake_dome('#b0643c')
            with at(1.34, .06, 1.065): bouquet(GREEN, ('lupin', 'white', 'fir'), 8, .2, .065, .26, .1)
            for u in (.6, 1.12):
                with at(u, -.26, 1.065): cup(CREAMY)
        for x in (3.45, 4.25, 5.05):
            with at(x, 4.45, 0, rr(-.4, .4)): stool(.7, WOOD, GREEN)
        for u, h, c in ((2.3, .24, CREAMY), (2.56, .18, MOSS), (5.3, .22, RUST)):
            with at(u, 6.52, .93): jar(c, h, .075)
        # round the fire
        rug(2.5, 2.7, '#a04c42', '#dcc497', 1.95, 2.95); flat([[(1.95 + x + .13 * math.cos(k * pi / 2), 2.95 + y + .17 * math.sin(k * pi / 2), .0195) for k in range(4)] for x in (-.85, .85) for y in (-.96, -.48, 0, .48, .96)], GREEN); flat([[(1.95 + x + .06 * math.cos(k * pi / 2), 2.95 + y + .08 * math.sin(k * pi / 2), .021) for k in range(4)] for x in (-.85, .85) for y in (-.96, -.48, 0, .48, .96)], '#e0b872')
        with seat(1):
            with at(3.05, 2.95, 0, -pi / 2): button_sofa(1.95, GREEN, WALNUT, [(-.6, CREAMY, .42), (-.25, RUST, .38), (.62, MOSS, .42)])
            with at(3.05, 2.95, 0, -pi / 2): plaid(.62, 1.36, .5, .42, .96)
            with at(1.85, 2.95, 0): low_table(.6, 1.05, .38, HONEY)
            with at(1.8, 3.2, .38, .2): book_pile(3, TONES)
            with at(1.95, 2.72, .38): cup(GREEN)
            with at(1.75, 2.9, .38): candle(.09, .034)
        with at(1.62, 1.35, 0, pi + .45): armchair('#8f9a72', WALNUT, CREAMY, False); plaid(.5, 1.25, .0, .4, .98)
        with at(1.62, 4.55, 0, -.45): armchair('#d9c6a2', WALNUT, GREEN, False)
        with at(.66, 4.02, 0): basket(.2, .3); 
        with at(.62, 1.88, 0, pi / 2): firewood(5, .05, .34)
        with at(2.75, 4.55, 0): shade_lamp(1.58, '#f4dfae', BEAM, k=1.1, r=.24)
        # the cushioned seat under the long window
        with at(2.85, .32, 0, pi):
            with put(layer='shell'): box(3.3, .56, .42, 0, 0, 0, WOOD, .014); [box(.74, .024, .28, (i - 1.5) * .81, -.285, .07, HONEY, .014) for i in range(4)]
            for i in range(3): soft(1.09, .56, .13, (i - 1) * 1.09, 0, .41, vary('#dfd3b4', .03), e=5, puff=.15)
            for u, c, s in ((-1.4, GREEN, .42), (-1.0, RUST, .38), (.2, CREAMY, .38), (1.05, MOSS, .42), (1.42, RED, .38)): cushion(c, u, .16, .54, s, rr(-.12, .12), -.26)
        # the long table
        with seat(3), at(4.9, 2.75, 0, pi / 2):
            plank_table(1.7, .86, .75, HONEY, BEAM, 4)
            for x, y, t in ((-.45, .76, .06), (.48, .76, -.08), (-.48, -.76, pi - .1), (.46, -.76, pi + .1)):
                with at(x, y, 0, t): chair_()
            with at(0, .04, .75): bouquet(CREAMY, ('lupin', 'white', 'fir'), 8, .2, .065, .26, .1)
            with at(-.4, .12, .75): candle(.12, .036)
            with at(.52, .16, .75, .3): book_pile(3, TONES)
            with at(-.55, -.18, .75, .1): open_book(GREEN, 1)
            with at(.35, -.2, .75): cup(CREAMY)
            with at(.6, -.16, .75, -.2): open_book(RED, .9)
        # the desk in the window
        with seat(2):
            with at(7.14, 5.38, 0, pi / 2): plank_table(1.95, .62, .76, HONEY, BEAM, 3)
            with at(6.6, 5.55, 0, pi / 2 + .05): chair_()
            with at(6.62, 4.8, 0, pi / 2 - .12): chair_()
            with at(7.24, 6.12, .76): shade_lamp(.46, '#f4dfae', GREEN, True, .8, .15)
            with at(7.08, 5.5, .76, -pi / 2): open_book(GREEN, 1.05)
            with at(7.24, 4.7, .76, .3): book_pile(5, TONES)
            with at(7.1, 5.12, .76): cup(CREAMY)
            with at(7.28, 5.05, .76): pot(.07, .11, CREAMY, False); bush('fern', .12, .16, 14, .16, .1)
        with at(6.85, 1.3, 0):
            round_table(.4, .75, HONEY, BEAM)
            with at(-.05, .7, 0, .05): chair_()
            with at(-.7, -.1, 0, pi / 2 + .1): chair_()
            with at(.08, .06, .75): bud_vase(GREEN, .15, 'lupin', 3, .28)
        with at(6.95, .5, 0): tall_plant(.22, .42, '#8a6a4a', 1.3, 9, .5)
        with at(.6, 6.3, 0): tall_plant(.24, .46, '#8a6a4a', 1.45, 10, .55)
        with at(6.6, 6.35, 0): pot(.17, .3, GREEN); fir_tree(1.3, .42, 80)
        with at(.55, .45, 0): pot(.2, .36, '#8a6a4a'); bush('fern', .36, .6, 34, .42, .28)
        for u in (1.3, 2.4, 3.5, 4.4):
            with at(u, -.06, .82): pot(.07, .12, (GREEN, '#a9643f')[int(u) % 2], False); bush(('fern', 'leaf')[int(u) % 2], .12, .18, 14, .15, .1)
        with at(7.66, 1.6, .78): pot(.07, .12, GREEN, False); bush('fern', .12, .18, 14, .15, .1)
        with at(7.66, .7, .78): pot(.07, .12, '#a9643f', False); bush('leaf', .12, .18, 14, .15, .1)
        for x, y, z, d, s in ((1.95, 2.95, 4.0, 1.25, 1.15), (4.9, 2.4, 4.0, 1.35, 1.05), (4.9, 3.2, 4.0, 1.15, .95), (3.05, 5.05, 4.1, 1.45, .9), (4.65, 5.05, 4.1, 1.45, .9), (6.75, 1.4, 3.1, .6, .85), (6.7, 5.2, 3.1, .6, .85)):
            with at(x, y, 0): tin_lantern(z, d, s * 1.15, 1.1 * s)
        hang(2.6, 1.5, EAVE - .1, .5, 'ivy', .7); hang(5.9, 5.6, EAVE - .1, .5, 'fern'); hang(6.3, 3.55, EAVE - .1, .45, 'ivy', .6); hang(1.3, 5.6, EAVE - .1, .45, 'ivy', .7)
        # ---- the porch
        with seat(4):
            with at(8.75, 2.45, 0, pi / 2 + .06): adirondack('#b0603c'); plaid(.44, 1.0, 0, .32, 1.02)
            with at(8.75, 4.0, 0, pi / 2 - .1): adirondack('#b0603c'); cushion(GREEN, 0, .05, .4, .38, .1, -.4)
            with at(9.05, 3.24, 0): low_table(.5, .5, .48, HONEY)
            with at(9.05, 3.3, .48): cup(GREEN)
            with at(9.1, 3.1, .48, .4): open_book(RED, .8)
        with at(8.25, 5.9, 0, pi / 2): firewood(7, .055, .36)
        with at(8.5, .3, 0): pot(.24, .42, '#8a6a4a'); bush('fern', .3, .5, 26, .36, .32); [sprig('lupin', (rr(-.14, .14), rr(-.14, .14), .46), (rr(-.25, .25), rr(-.25, .25), 1), rr(.5, .66), 1, .4) for _ in range(7)]
        with at(10.1, 6.6, 0): pot(.24, .42, '#8a6a4a'); bush('leaf', .3, .5, 26, .3, .32); [sprig('lupin', (rr(-.14, .14), rr(-.14, .14), .46), (rr(-.25, .25), rr(-.25, .25), 1), rr(.5, .66), 1, .4) for _ in range(7)]
        for y in (1.6, 3.9, 6.2): hang(10.3, y, 2.42, .42, 'fern')
        for y0, y1 in ((-1.9, 1.05), (1.05, 4.45), (4.45, 7.6)):    # a string of little lights
            P = [(PX - .14, y0 + (y1 - y0) * t, 2.4 - .5 * t * (1 - t)) for t in [i / 8 for i in range(9)]]; tube(P, .005, INK, n=1, res=5)
            for p in P[::2]: lathe([(0, 0), (.022, -.02), (.03, -.05), (.02, -.075), (0, -.082)], p[0], p[1], p[2], '#ffe3a4', 10, glow=3)

ARRIVE = dict(eye=(5.9, .75, 1.62), look=(2.3, 4.6, 1.4), fov=64)
SEATS = [dict(id='fireside-sofa', n=1, name='The fireside sofa', kind='Armchair', note='A blanket, a slow fire, and absolutely nobody asking if you are finished.', spot=(3.05, 2.95, 1.0), eye=(2.95, 2.55, 1.2), look=(.4, 3.1, 1.16), fov=68),
         dict(id='window-desk', n=2, name='The desk at the window', kind='Study table', note='Tall trees for company. They are very good at being quiet.', spot=(6.9, 5.4, 1.15), eye=(6.5, 5.0, 1.32), look=(7.9, 5.15, 1.2), fov=68),
         dict(id='long-table', n=3, name='The long table', kind='Study table', note='One big slab of cedar, rings of a hundred years and a few coffee cups.', spot=(4.9, 2.75, 1.15), eye=(5.75, 2.3, 1.38), look=(1.2, 3.3, 1.35), fov=64),
         dict(id='porch-chair', n=4, name='The porch chair', kind='Outdoor table', note='Ferns, wet cedar, a lake like a mirror. Bring the blanket.', spot=(8.75, 2.45, .95), eye=(8.55, 2.5, 1.22), look=(12.0, 3.1, 1.3), fov=68)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(1.0, 5.6, 1.6), look=(6.4, 1.8, 1.4), fov=70), dict(eye=(9.9, 6.3, 1.6), look=(8.2, 1.8, 1.4), fov=70)]
