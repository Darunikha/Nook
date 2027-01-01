"""Protea, Cape Town: a whitewashed farmhouse under thatch. The green half door is south at the western end, the arched glazed doors open east on the terrace and Table Mountain; the ridge runs west to east."""
from kit import *
W, D, H = 7.6, 6.6, 3.5
WHITE, CREAMY, GREEN, DEEP, STRAW, POLE, WOOD, HONEY, TERRA, PINK, BLUE, SAGE, SAND = '#f8f0e2', '#f6ecd8', '#5f9080', '#47766a', '#cfa765', '#8f6440', '#b07a48', '#c9935a', '#c67d55', '#d9818a', '#8aa6b4', '#8fa684', '#d9c09a'
EAVE, RIDGE = 2.72, 4.55
SUN = dict(dir=(-.62, .42, -.6), power=3.6, color='#ffefcf', angle=3); SKY = ('#e9f1f6', 1.35); FILL = 150; LAMPS = 6
BOUNDS = [(.6, 7.0, .5, 6.1), (8.3, 11.6, .6, 6.4)]
E_DOOR = (2.45, 4.15, 0, 2.95); E_WIN = [(.5, 1.75, .82, 2.5), (4.85, 6.1, .82, 2.5)]; S_DOOR = (5.75, 6.7, 0, 2.16); S_WIN = [(.9, 2.2, .86, 2.2), (3.25, 4.55, .86, 2.2)]
roof_at = lambda y: EAVE + (RIDGE - EAVE) * (1 - abs(y - D / 2) / (D / 2))

def print_(w, h, kind=0, c=POLE):
    """a pressed flower in a wooden frame"""
    frame(w, h, c, CREAMY); P, s = (PINK, '#6f8fc4', '#e3a35a', '#c9657a')[kind % 4], min(w, h) * .5; m = h * .54
    flat([[(-.004, -.0155, h * .16), (.004, -.0155, h * .16), (.004, -.0155, m), (-.004, -.0155, m)]] + [[(0, -.0155, h * (.24 + .07 * i)), (q * s * .34, -.0155, h * (.33 + .07 * i)), (q * s * .5, -.0155, h * (.44 + .07 * i)), (q * s * .16, -.0155, h * (.38 + .07 * i))][::int(q)] for i in range(2) for q in (1., -1.)], SAGE)
    flat([[(s * .07 * math.cos(a) * 1.3, -.0165, m + s * .07 * math.sin(a)), (s * .42 * math.cos(a - .13), -.0165, m + s * .36 * math.sin(a - .13)), (s * .52 * math.cos(a), -.0165, m + s * .46 * math.sin(a)), (s * .42 * math.cos(a + .13), -.0165, m + s * .36 * math.sin(a + .13))] for a in [.15 + i * (pi - .3) / 6 for i in range(7)]], P)
    flat([[(s * .15 * math.cos(k * pi / 6), -.0175, m + s * .07 + s * .15 * math.sin(k * pi / 6)) for k in range(12)]], '#f3dcc0')
def arched(a, b, z, t, rise):
    window(a, b, z, t, DEEP, 2, 3, arch=rise, depth=.3, sill=False, trim=0); box(b - a + .24, .5, .07, (a + b) / 2, .0, z - .07, WOOD, .014)
def leaf_(w=.82, h=2.06):
    """one glazed half of the terrace door, hinge at x = 0"""
    box(w, .05, .62, w / 2, 0, 0, GREEN, .008); box(w - .24, .024, .36, w / 2, -.03, .13, DEEP, .012); box(w - .24, .024, .36, w / 2, .03, .13, DEEP, .012)
    for u in (.05, w - .05): box(.1, .05, h - .62, u, 0, .62, GREEN, .006)
    box(w, .05, .1, w / 2, 0, h - .1, GREEN, .006); box(.03, .03, h - .7, w / 2, 0, .62, GREEN, .004)
    for z in (1.1, 1.54): box(w - .16, .03, .03, w / 2, 0, z, GREEN, .004)
    for s in (-1, 1): lathe([(0, 0), (.022, .004), (.022, .03), (0, .04)], w - .06, s * .05, .98, BRASS, 12)
def protea_pot(r=.2, h=.34, c=TERRA, n=5, size=.5, kind='protea'):
    pot(r, h, c); bush('leaf', r * 1.35, size * 1.1, 22, .22, h * .8)
    for i in range(n): a = i * 2.4; e = (i / n) ** .5 * r * .9; sprig(kind, (e * math.cos(a), e * math.sin(a), h + size * .15), (math.cos(a) * .3, math.sin(a) * .3, 1), size * rr(.85, 1.15), rr(.92, 1.05), .4)
def hanging(x, y, z, drop, L=.7, kind='ivy', c=SAND):
    with at(x, y, z - drop):
        lathe([(0, 0), (.09, .01), (.15, .1), (.16, .17), (.14, .17), (0, .13)], 0, 0, 0, c, 24); [tube([(.15 * math.cos(a), .15 * math.sin(a), .17), (0, 0, min(.55, drop - .02)), (0, 0, drop)], .005, '#b99a6a', n=1, res=5) for a in (.3, 2.4, 4.5)]
        bush(kind, .26, .26, 32, .18, .14); [trail([(.11 * math.cos(a), .11 * math.sin(a), .16), (.21 * math.cos(a), .21 * math.sin(a), .0), (.22 * math.cos(a), .22 * math.sin(a), -.3), (.2 * math.cos(a + .2), .2 * math.sin(a + .2), -rr(.7, 1) * L)], kind, .045, .15, .035) for a in [i * 2 * pi / 6 for i in range(6)]]
def wooden_chair(): dining(WOOD, BLUE)
def dutch(y0, y1, s=1.0):
    """the curly outline of a Cape gable, from one shoulder to the other"""
    m = (y0 + y1) / 2; h = (y1 - y0) / 2; half = [(1, 0), (1, 3.15), (.86, 3.15), (.8, 3.35), (.84, 3.6), (.78, 3.85), (.62, 3.98), (.5, 4.15), (.46, 4.45), (.5, 4.68), (.42, 4.9), (.28, 4.98), (.25, 5.15), (.18, 5.36), (.07, 5.47)]
    P = [(m + h * a, z) for a, z in half]; return [(m - h * a, z) for a, z in half][:1] + P + [(m - h * a, z) for a, z in half[::-1]][:-1]

def build():
    tiles(W, D, [TERRA, '#d08a62', '#bd744e'], .36, tone=.07)
    gable = lambda L: [(-.3, 0), (L + .3, 0), (L + .3, EAVE - .06), (L / 2, RIDGE + .1), (-.3, EAVE - .06)]
    with wall('e', W, D):
        slab(gable(D), [outline(*q, .42) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3], .85)], .4, WHITE, up=0); [arched(*q, .42) for q in E_WIN]
        a, b, _, t = E_DOOR; m = (a + b) / 2; r = (b - a) / 2; z = t - .85
        with at(0, .18, 0):        # the fanlight over the open doors
            box(b - a, .1, .1, m, 0, z - .05, GREEN, .008); tube([(m + (r - .03) * math.cos(q), 0, z + .82 * math.sin(q)) for q in [pi * i / 18 for i in range(19)]], .04, GREEN, n=1)
            [tube([(m, 0, z), (m + (r - .03) * math.cos(q), 0, z + .82 * math.sin(q))], .014, GREEN, n=1, res=6) for q in [pi * i / 6 for i in range(1, 6)]]; tube([(m + r * .45 * math.cos(q), 0, z + .38 * math.sin(q)) for q in [pi * i / 12 for i in range(13)]], .014, GREEN, n=1)
            for s, u in ((-1, a), (1, b)): box(.07, .12, z, u - s * .035, 0, 0, GREEN, .006)
        GLASS.append([[round(q, 3) for q in S['m'] @ Vector(p)] for p in ((a, .18, z), (b, .18, z), (b, .18, t), (a, .18, t))])
        box(b - a, .5, .04, m, .2, -.035, '#b56c48', .008)
        with at(a + .03, .36, .01, pi - .72): leaf_()
        with at(b - .03, .36, .01, .72): leaf_()
        for u in (2.0, 4.55):
            with at(u, -.01, 1.72): sconce(IRON, .5)
        for u, z_, w, h, k in ((3.3, 3.22, .5, .62, 0), (2.55, 3.18, .36, .46, 1), (4.05, 3.18, .36, .46, 2)):
            with at(u, -.004, z_): print_(w, h, k)
    with wall('s', W, D):          # u = W - x
        slab(outline(-.4, W + .4, 0, EAVE), [outline(S_DOOR[0], S_DOOR[1], .001, S_DOOR[3])] + [outline(*q) for q in S_WIN], .4, WHITE, up=.1)
        for a, b, z, t in S_WIN:
            window(a, b, z, t, DEEP, 2, 3, depth=.3, sill=False, trim=0); box(b - a + .24, .5, .07, (a + b) / 2, .0, z - .07, WOOD, .014); box(b - a + .3, .1, .12, (a + b) / 2, -.01, t, WOOD, .014)
            tube([(a - .1, -.09, t + .02), (b + .1, -.09, t + .02)], .012, IRON, n=1)
        a, b, _, t = S_DOOR; box(b - a + .3, .12, .14, (a + b) / 2, -.01, t, WOOD, .014); box(b - a, .5, .04, (a + b) / 2, .2, -.035, '#b56c48', .008)
        for s, u in ((-1, a), (1, b)): box(.06, .3, t, u - s * .03, .14, 0, DEEP, .006)
        with at(a + .05, .12, .01): half_door(b - a - .1, t - .03, GREEN, DEEP)
        for u, z_, w, h, k in ((2.72, 1.3, .42, .56, 3), (5.12, 1.05, .4, .52, 1), (5.12, 1.65, .4, .5, 0), (7.15, 1.2, .46, .6, 2)):
            with at(u, -.004, z_): print_(w, h, k)
    with wall('n', W, D):          # wooden shelves of stoneware behind the counter, pressed flowers either side
        slab(outline(-.4, W + .4, 0, EAVE), [], .3, WHITE, up=.1)
        box(3.7, .44, .88, 3.85, -.22, 0, WOOD, .012); box(3.8, .5, .05, 3.85, -.25, .88, HONEY, .014); glazed(2.0, 5.7, .94, 1.3, CREAMY, .12)
        for i in range(6): u = 2.0 + (i + .5) * 3.7 / 6; box(.53, .024, .64, u, -.45, .13, HONEY, .014); lathe([(0, 0), (.013, .004), (.013, .02), (0, .028)], u + .2, -.465, .5, BRASS, 10)
        for z, k in ((1.42, 'jcb'), (1.82, 'vjc'), (2.22, 'jbv')):
            with at(3.55, 0, z): shelf(2.7, .26, HONEY, .038)
            with at(2.26, -.135, z), put(dens=.8): crockery(2.58, .18, k if z < 2 else 'jjv', (CREAMY, '#d8b48c', SAGE, '#e7d3a6', BLUE, '#cf9a78'))
        for u, z_, w, h, k in ((.45, 1.1, .46, .6, 1), (.45, 1.82, .46, .6, 0), (1.05, 1.0, .46, .6, 2), (1.05, 1.74, .46, .62, 3), (1.62, 1.42, .42, .54, 0), (1.62, 2.06, .42, .46, 1), (6.02, 1.42, .42, .54, 2), (6.02, 2.06, .42, .46, 3), (6.6, 1.05, .46, .6, 0), (6.6, 1.78, .46, .62, 1), (7.17, 1.15, .42, .56, 3), (7.17, 1.84, .42, .54, 2)):
            with at(u, -.004, z_): print_(w, h, k)
        with at(5.35, -.004, 1.42): chalkboard(.56, .92, WOOD, '#47584f')
    with wall('w', W, D):          # a whitewashed bench along the wall, botanical pictures up into the gable
        slab(gable(D), [], .3, WHITE, up=0)
        for u, z_, w, h, k in ((1.6, 1.28, .56, .74, 1), (2.45, 1.22, .66, .86, 0), (3.3, 1.28, .56, .74, 2), (4.15, 1.22, .66, .86, 3), (2.0, 2.28, .5, .6, 3), (2.9, 2.32, .62, .78, 0), (3.8, 2.28, .5, .6, 1), (2.9, 3.3, .46, .56, 2), (5.05, 1.35, .46, .6, 0)):
            with at(u, -.004, z_): print_(w, h, k)
    # ---- the roof: round poles, laths and straw
    run = math.hypot(D / 2 + .25, (RIDGE - EAVE) * (D / 2 + .25) / (D / 2)); tl = math.atan2(RIDGE - EAVE, D / 2); z0 = EAVE - .25 * math.tan(tl)
    for y, t in ((-.25, 0), (D + .25, pi)):
        with at(W / 2, y, z0 + .1, t, 1, tl):
            with put(dens=.99): thatch(run, W + .1, STRAW, .1)
            box(W + .9, run + .1, .04, 0, run / 2, .07, '#a9824c', 0)
            for i in range(9): v = .35 + i * (run - .5) / 8; tube([(-W / 2, v, -.06), (W / 2, v, -.06)], .018, vary('#a87a4c', .06), n=1, res=7)
            for i in range(9): u = -W / 2 + .22 + i * (W - .44) / 8; log((u, 0, -.12), (u, run, -.12), .05, vary(POLE, .06))
    log((-.1, D / 2, RIDGE - .12), (W + .1, D / 2, RIDGE - .12), .075, POLE)
    for x in (1.35, 3.8, 6.25):
        log((x, -.1, EAVE - .02), (x, D + .1, EAVE - .02), .088, POLE); log((x, D / 2, EAVE), (x, D / 2, RIDGE - .1), .065, POLE)
        for s in (-1, 1): log((x, D / 2, EAVE + .12), (x, D / 2 + s * 1.35, roof_at(D / 2 + 1.35) - .1), .045, POLE)
    for y in (.02, D - .02): log((-.05, y, EAVE - .02), (W + .05, y, EAVE - .02), .075, POLE)
    # ---- outside: the terrace, the gable, the low white wall
    with at(W + .4, -2.0, -.04): flags(4.3, 10.6, '#e0c6a8', row=.5, tone=.08)
    with at(-1.4, -3.0, -.04): flags(9.4, 2.6, '#e0c6a8', row=.5, tone=.08)
    with wall('e', W, D), at(0, .4, 0):
        slab([(u, z) for u, z in dutch(-.75, D + .75)], [outline(*q, .42) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3], .85)], .08, CREAMY, up=0)
        P = dutch(-.75, D + .75); tube([(u, .05, z) for u, z in P[2:-1]], .07, '#fbf3e4', n=1, res=8)
        with at(0, .1, 0, pi):
            for a, b, z, t in E_WIN:
                for u, s in ((-a + .04, 1), (-b - .46, 1)):
                    with at(u, 0, z): shutter(.42, t - z - .3, GREEN)
            for u in (-2.1, -4.5):
                with at(u, 0, 2.0): box(.16, .16, .3, 0, -.14, 0, '#4a463c', .01); box(.11, .11, .2, 0, -.14, .05, '#ffe0a0', .004, glow=1.6); tube([(0, 0, .36), (0, -.14, .42), (0, -.14, .3)], .012, IRON, n=2)
    for y in (2.3,): box(.34, 10.6, .62, 12.35, y + 1.0, -.04, CREAMY, .03); box(.46, 10.7, .07, 12.35, y + 1.0, .58, '#fbf3e4', .02)
    box(4.5, .3, .62, 10.2, -2.0, -.04, CREAMY, .03); box(4.5, .3, .62, 10.2, 8.6, -.04, CREAMY, .03)
    # ---- furniture
    with put(layer='stuff'):
        with at(3.75, 4.85, 0):      # the counter
            with put(layer='shell'):
                box(3.3, .6, .98, 0, 0, 0, WOOD, .012); box(3.5, .8, .075, 0, 0, .98, HONEY, .022); box(3.34, .64, .1, 0, 0, 0, shade(WOOD, .85), .012)
                with at(0, -.3, .1): [(box(.56, .03, .74, (i - 2) * .64, -.012, .06, HONEY, .016), box(.42, .03, .58, (i - 2) * .64, -.022, .14, shade(WOOD, 1.06), .014)) for i in range(5)]
                for s in (-1, 1): box(.03, .46, .74, s * 1.655, 0, .16, HONEY, .014)
            with at(-.95, .02, 1.055): pastry_case(1.2, .56, .5, '#7a5236')
            with at(.22, .05, 1.055): espresso('#8b8a84', WOOD)
            with at(.84, -.02, 1.055): cake_dome('#c98a4a')
            with at(1.36, .04, 1.055): bouquet(CREAMY, ('protea', 'protea', 'white'), 7, .24, .08, .3, .13)
            for u in (.55, 1.08):
                with at(u, -.25, 1.055): cup(CREAMY)
        for x in (3.3, 4.15, 5.0):
            with at(x, 4.1, 0, rr(-.4, .4)): stool(.7, WOOD, BLUE)
        for u, h, c in ((2.2, .24, CREAMY), (2.45, .18, '#d8b48c'), (5.45, .22, SAGE)):
            with at(u, 6.32, .93): jar(c, h, .075)
        # the long table under the woven lamps
        rug(3.0, 2.1, '#c4705c', '#e6cfa2', 3.9, 2.5); flat([[(3.9 + x + .13 * math.cos(k * pi / 2), 2.5 + y + .13 * math.sin(k * pi / 2), .0195) for k in range(4)] for x in (-1.15, -.69, -.23, .23, .69, 1.15) for y in (-.66, .66)], '#6f9aa0'); flat([[(3.9 + x + .07 * math.cos(k * pi / 2), 2.5 + y + .07 * math.sin(k * pi / 2), .021) for k in range(4)] for x in (-1.15, -.69, -.23, .23, .69, 1.15) for y in (-.66, .66)], '#e9b877')
        with seat(2), at(3.9, 2.5, 0):
            plank_table(1.85, .88, .75, HONEY, WOOD, 5)
            for x, y, t in ((-.5, .76, .06), (.5, .76, -.08), (-.5, -.76, pi - .1), (.52, -.76, pi + .1)):
                with at(x, y, 0, t): wooden_chair()
            with at(-.08, .1, .75): bouquet('#9fbcc0', ('protea',), 5, .21, .07, .32, .12)
            with at(-.62, .1, .75, .3): book_pile(3, [GREEN, TERRA, SAND, PINK])
            with at(.42, .16, .75): lathe([(0, 0), (.1, .0), (.17, .035), (.16, .035), (0, .012)], 0, 0, 0, CREAMY, 26); pastries(4, .2, .14)
            with at(.72, -.08, .75): cup(CREAMY)
            with at(.38, -.2, .75, -.1): open_book(GREEN, 1)
            with at(-.45, -.2, .75, .1): open_book(TERRA, 1)
        # the whitewashed bench, all cushions
        with seat(3), at(.42, 2.9, 0, pi / 2):
            with put(layer='shell'): box(3.9, .7, .42, 0, 0, 0, WHITE, .05); box(3.96, .76, .045, 0, -.01, .4, HONEY, .014)
            for i in range(3): soft(1.27, .66, .14, (i - 1) * 1.28, -.01, .43, vary('#dfe0cf', .03), e=5, puff=.15)
            for u, c, s in ((-1.68, BLUE, .46), (-1.2, PINK, .42), (-.72, SAND, .4), (.5, SAGE, .44), (1.02, '#e6b98a', .4), (1.6, PINK, .46)): cushion(c, u, .18, .57, s, rr(-.12, .12), -.28)
        with at(1.42, 2.45, 0): round_table(.4, .66, HONEY, WOOD)
        with at(1.5, 2.62, .66): bud_vase('#d8b48c', .15, 'agapanthus', 3, .32)
        with at(1.28, 2.32, .66): cup(CREAMY)
        with at(1.56, 2.28, .66, .5): book_pile(2, [BLUE, TERRA])
        with at(2.02, 1.95, 0, -pi / 2 - .5): wooden_chair()
        # by the arched window, with the mountain in it
        with seat(1), at(6.72, 1.2, 0):
            round_table(.44, .75, HONEY, WOOD)
            with at(-.06, .74, 0, .1): wooden_chair()
            with at(-.72, -.2, 0, pi / 2 + .3): wooden_chair()
            with at(.16, .12, .75): bouquet(CREAMY, ('protea', 'white'), 4, .18, .06, .27, .09)
            with at(-.16, .1, .75): cup(SAGE)
            with at(-.05, -.2, .75, .15): open_book(BLUE, .95)
        with at(6.65, 5.3, 0):
            round_table(.4, .75, HONEY, WOOD)
            with at(-.05, -.7, 0, pi - .1): wooden_chair()
            with at(-.6, .42, 0, .9): wooden_chair()
            with at(.05, .05, .75): bud_vase(BLUE, .15, 'protea', 1, .3)
        for x, y, r, h, n, k in ((7.05, 2.25, .2, .36, 4, 'protea'), (7.05, 4.35, .2, .36, 4, 'agapanthus')):
            with at(x, y, 0): protea_pot(r, h, TERRA if k == 'protea' else CREAMY, n, .5, k)
        with at(7.1, 6.1, 0): tall_plant(.22, .42, SAND, 1.35, 9, .5)
        with at(.55, 5.95, 0): tall_plant(.25, .46, TERRA, 1.5, 10, .55)
        with at(1.3, 5.9, 0): basket(.22, .3); bush('fern', .3, .4, 26, .3, .25)
        with at(.5, .5, 0): tall_plant(.22, .42, CREAMY, 1.3, 9, .5)
        with at(2.15, .36, 0): plank_table(.7, .38, .72, WOOD, WOOD, 3)
        with at(2.0, .36, .72): book_pile(5, [GREEN, TERRA, SAND, BLUE, PINK])
        with at(2.34, .36, .72): bouquet('#d8b48c', ('agapanthus', 'white'), 6, .2, .065, .28, .1)
        for a, b, _, _ in S_WIN:
            with at(W - a - .25, -.05, .86): pot(.08, .13, TERRA, False); bush('leaf', .12, .2, 14, .14, .1, 'geranium', 4, .1)
            with at(W - b + .28, -.05, .86): pot(.07, .12, CREAMY, False); bush('fern', .12, .16, 14, .18, .1)
        for a, b, _, _ in E_WIN:
            with at(W + .05, D - a - .25, .82): pot(.08, .13, CREAMY, False); bush('leaf', .12, .2, 14, .14, .1)
        # woven lamps and hanging baskets, from the poles
        for x, y, z, d, r in ((3.3, 2.75, 4.0, 1.12, .36), (4.5, 2.5, 4.0, 1.22, .33), (1.5, 2.6, 4.0, 1.5, .3), (6.5, .75, 3.1, .75, .25), (3.1, 4.8, 3.6, 1.35, .25), (4.6, 4.8, 3.6, 1.35, .25), (6.5, 5.2, 3.4, 1.25, .25)):
            with at(x, y, 0): woven(z, d, r, r * .8, '#cf9f5c', 1.0)
        for x, y, d, L in ((1.35, 1.1, .45, .8), (1.35, 4.9, .45, .8), (3.8, .9, .4, .6), (6.25, 3.3, .35, .55), (6.25, 6.0, .5, .8), (3.8, 3.65, .3, .5)): hanging(x, y, EAVE - .05, d, L)
        # ---- the terrace
        with seat(4), at(9.75, 3.2, 0):
            plank_table(1.25, .84, .75, HONEY, WOOD, 4)
            for x, y, t in ((.1, .76, .08), (.12, -.76, pi - .1), (-.95, -.06, pi / 2)):
                with at(x, y, 0, t): wooden_chair()
            with at(.28, .1, .75): bouquet(CREAMY, ('protea', 'agapanthus'), 5, .2, .065, .28, .1)
            with at(-.2, .14, .75): cup(CREAMY)
            with at(-.22, -.18, .75, -pi / 2 + .1): open_book(GREEN, .95)
            with at(.34, -.22, .75): lathe([(0, 0), (.09, .0), (.14, .03), (.13, .03), (0, .012)], 0, 0, 0, CREAMY, 26); pastries(3, .16, .1)
        with at(10.25, 3.85, 0): striped_parasol(1.5, 2.72, ('#eba597', CREAMY), 14)
        for x, y, r in ((10.4, -.9, 1.3), (10.5, 7.0, 1.3)):
            with at(x, y, 0): striped_parasol(r, 2.5, ('#eba597', CREAMY), 14)
            with at(x + .1, y - .5, 0): round_table(.42, .75, HONEY, WOOD); put_at(.05, .05, .75, bud_vase, BLUE, .15, 'protea', 2, .28)
            for dx, dy, t in ((-.6, -.6, 1.2), (.75, -.4, -1.3)):
                with at(x + dx, y + dy, 0, t): wooden_chair()
        for x, y, c, k, n in ((8.45, 1.9, TERRA, 'protea', 6), (8.45, 4.55, TERRA, 'protea', 6), (11.9, 1.9, CREAMY, 'agapanthus', 7), (11.9, 4.6, TERRA, 'protea', 6), (11.9, 2.7, TERRA, 'protea', 5), (11.9, 6.0, CREAMY, 'agapanthus', 7), (8.45, 6.3, CREAMY, 'agapanthus', 6), (8.45, .1, TERRA, 'protea', 6), (11.9, .2, TERRA, 'agapanthus', 7)):
            with at(x, y, 0): protea_pot(.25, .42, c, n, .62, k)
        for i in range(9):
            with at(-.6 + i * .95, -2.45 + rr(-.2, .2), -.1): bush('leaf', .5, .8, 26, .32, 0); [sprig(('protea', 'agapanthus')[i % 2], (rr(-.35, .35), rr(-.2, .3), .5), (rr(-.3, .3), rr(-.2, .3), 1), rr(.45, .6), 1, .4) for _ in range(5)]
def put_at(x, y, z, f, *a):
    with at(x, y, z): f(*a)

ARRIVE = dict(eye=(1.5, .85, 1.6), look=(4.9, 4.5, 1.5), fov=62)
SEATS = [dict(id='mountain-window', n=1, name='The mountain window', kind='Window seating', note='Table Mountain is putting its tablecloth on. You have nowhere else to be.', spot=(6.72, 1.2, 1.1), eye=(5.85, 1.35, 1.32), look=(7.7, 1.1, 1.27), fov=66),
         dict(id='long-table', n=2, name='The long table', kind='Study table', note='Room to spread out, and a protea the size of your head for company.', spot=(3.9, 2.5, 1.15), eye=(3.35, 1.45, 1.36), look=(4.2, 5.0, 1.45), fov=64),
         dict(id='cushioned-bench', n=3, name='The cushioned bench', kind='Reading corner', note='Cool white wall behind you, the whole bright room in front, doors wide open.', spot=(.6, 2.9, 1.0), eye=(.72, 3.3, 1.24), look=(5.4, 2.7, 1.3), fov=66),
         dict(id='terrace-table', n=4, name='Under the parasol', kind='Outdoor table', note='Salt on the breeze, blue bay, and the mountain doing most of the talking.', spot=(9.75, 3.2, 1.1), eye=(8.95, 3.1, 1.32), look=(12.6, 3.35, 1.36), fov=66)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(6.6, 5.9, 1.6), look=(1.2, 1.8, 1.5), fov=70), dict(eye=(11.6, 6.3, 1.7), look=(7.6, 2.4, 1.9), fov=70)]
