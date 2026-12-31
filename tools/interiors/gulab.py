"""Gulab, Jaipur: rose-pink rooms behind scalloped arches and carved screens. The teal doors are south, the window under the saffron awning is east at the corner, the carved bay window is north of it."""
from kit import *
W, D, H = 7.2, 6.6, 3.6
ROSE, DEEP, PALE, TEAL, DTEAL, WOOD, DARK, BRASS_, POT, SAFFRON, CREAMY, MAG = '#dd8f80', '#c06c62', '#ecb7a4', '#4c9494', '#336f74', '#8f5636', '#5e3524', '#b98d45', '#bf6b45', '#e59a45', '#f3e3cb', '#b8476a'
SUN = dict(dir=(-.70, .30, -.52), power=3.4, color='#ffdcae', angle=3); SKY = ('#fbe6dc', 1.15); FILL = 95; LAMPS = 9
BOUNDS = [(.5, 6.7, .5, 6.0), (7.2, 7.75, 3.75, 5.3)]

def plain_arch(u0, u1, z1, rise):
    m, w = (u0 + u1) / 2, (u1 - u0) / 2; return lambda u: z1 - rise + rise * .9 * math.sqrt(max(0, 1 - ((u - m) / w) ** 2))
def painted_vine(u, z, h, s=1):
    """white flowers painted on the plaster, as on the front of the house"""
    tube([(u, -.002, z), (u + .05 * s, -.002, z + h * .25), (u - .04 * s, -.002, z + h * .5), (u + .05 * s, -.002, z + h * .75), (u, -.002, z + h)], .006, CREAMY, res=4, n=4)
    for i in range(6): q = (i + .5) / 6; five_petals(.04, CREAMY, -.006, u + (.07 if i % 2 else -.07) * s, z + h * q, th=.002)
def bolster(c, x, y, z, L=.6, r=.1, turn=0):
    with at(x, y, z + r, turn): tube([(-L / 2, 0, 0), (-L / 2 + .04, 0, 0), (L / 2 - .04, 0, 0), (L / 2, 0, 0)], [r * .55, r, r, r * .55], c, res=18, n=3); [lathe([(0, -.0), (.03, 0), (0, .02)], s * L / 2, 0, 0, SAFFRON, 10) for s in (-1, 1)]
def teal_door(w, h):
    """half of the double door with its glass, hinge at x = 0"""
    for u in (.05, w - .05): box(.1, .055, h, u, 0, 0, TEAL, .007)
    for z, t in ((0, .14), (.62, .1), (1.42, .1), (h - .11, .11)): box(w - .18, .052, t, w / 2, 0, z, TEAL, .007)
    box(w - .2, .02, .5, w / 2, 0, .13, DTEAL, .004); box(w - .32, .04, .34, w / 2, 0, .21, TEAL, .014); lathe([(0, 0), (.026, .004), (.026, .03), (0, .05)], w - .05, -.085, 1.06, BRASS_, 14); tube([(w - .05, -.06, .92), (w - .05, -.08, 1.0), (w - .05, -.06, 1.1)], .012, BRASS_, n=2)
    box(.05, .02, h, w, .035, 0, TEAL, .002)
def niche(u0, u1, z0, z1, rise, depth=.3, lobes=7):
    """the back and sides of a recess behind a scalloped opening"""
    m = (u0 + u1) / 2; box(u1 - u0 + .3, .04, z1 - z0 + .3, m, depth, z0 - .1, DEEP, .001); box(u1 - u0 + .3, depth, .04, m, depth / 2 + .02, z0 - .04, PALE, .004); [box(.04, depth + .04, z1 - z0 + .2, u, depth / 2 + .04, z0 - .04, DEEP, .001) for u in (u0 - .03, u1 + .03)]

def build():
    # the floor: pale pink stone in squares, small teal stones where four meet
    tiles(W, D, ['#ecc9b0', '#e6bda3', '#efd2bb'], .55, tone=.05); nx, ny = round(W / .55), round(D / .55)
    flat([[(i * W / nx + .075 * math.cos(k * pi / 2), j * D / ny + .075 * math.sin(k * pi / 2), .003) for k in range(4)] for i in range(1, nx) for j in range(1, ny)], TEAL)
    shop = (3.75, 5.85, .5, 2.62); bay = (.95, 2.75, .46, 2.75)          # u = D - y along the east wall
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(*shop), cusped(bay[0], bay[1], bay[2], bay[3], .75)], .32, ROSE)
        a, b, z, t = shop; window(a, b, z, t, TEAL, 3, 1, depth=.3, trim=.11, inner=TEAL, sill=False); jali(a + .05, b - .05, t - .5, t - .05, DEEP, .115, .17); box(b - a, .05, .05, (a + b) / 2, .17, t - .55, TEAL, .006)
        cusp_trim(bay[0], bay[1], bay[2], bay[3], .75, PALE, box_=(.16, .07)); painted_vine(.42, .9, 1.7); painted_vine(3.25, .9, 1.7, -1); painted_vine(6.25, .9, 1.7)
        with at(3.25, -.02, 2.72): pass
    # the carved bay: three sides of lattice and open arches hanging over the street
    x0, x1, y0, y1 = W + .32, W + 1.12, D - bay[1], D - bay[0]
    with at(0, 0, 0):
        box(x1 - W + .1, y1 - y0 + .24, .1, (W + x1) / 2 + .05, (y0 + y1) / 2, .36, DEEP, .012); box(x1 - W + .1, y1 - y0 + .24, .12, (W + x1) / 2 + .05, (y0 + y1) / 2, 2.86, DEEP, .012); box(.34, y1 - y0 + .1, .1, W + .16, (y0 + y1) / 2, 2.8, ROSE, .004)
        with at(x1, y1, 0, -pi / 2):      # the front of the bay
            L = y1 - y0; slab([(0, .4), (L, .4), (L, 2.9), (0, 2.9)], [cusped(L / 2 - .42, L / 2 + .42, .98, 2.55, .5, 5)] + [cusped(a_, b_, .98, 2.55, .32, 5) for a_, b_ in ((.08, .44), (L - .44, L - .08))], .07, DEEP, up=0)
            for a_, b_ in ((.08, .44), (L - .44, L - .08)): jali(a_, b_, .98, 2.55, PALE, .1, .035, plain_arch(a_, b_, 2.55, .32), r=.009)
            cusp_trim(L / 2 - .42, L / 2 + .42, .98, 2.55, .5, PALE, 5, r=.016); jali(L / 2 - .42, L / 2 + .42, 2.02, 2.55, PALE, .1, .035, plain_arch(L / 2 - .42, L / 2 + .42, 2.55, .5), r=.009); GLASS.append([[x1, y0 + .9, 1.0], [x1, y1 - .9, 1.0], [x1, y1 - .9, 2.0], [x1, y0 + .9, 2.0]]); box(.84, .03, .03, L / 2, .02, 2.0, PALE, .004)
        for y, t in ((y1, 0), (y0, pi)):
            with at(W + .3 if t == 0 else x1, y, 0, t): q = x1 - W - .3; slab([(0, .4), (q, .4), (q, 2.9), (0, 2.9)], [cusped(.12, q - .1, .98, 2.55, .4, 5)], .07, DEEP, up=0); jali(.12, q - .1, .98, 2.55, PALE, .1, .035, plain_arch(.12, q - .1, 2.55, .4), r=.009)
    with wall('s', W, D):      # u = W - x: the doors stand near the corner, as in the street
        door = (1.15, 2.65, 0, 2.5); slab(outline(-.3, W + .3, 0, H), [cusped(door[0], door[1], .001, 2.72, .72), cusped(4.25, 5.55, .85, 2.55, .55)], .34, ROSE)
        cusp_trim(door[0], door[1], 0, 2.72, .72, PALE, box_=(.17, .07)); cusp_trim(4.25, 5.55, .85, 2.55, .55, PALE, box_=(.14, .06)); box(1.6, .3, .05, 4.9, .02, .81, PALE, .012)
        with at(1.9, .2, 0):
            box(1.75, .06, .9, 0, .05, 2.14, DTEAL, .003); box(1.7, .08, .09, 0, 0, 2.1, TEAL, .008)
            for i in range(5): q = pi * (i + .5) / 5; tube([(0, .0, 2.2), (.6 * math.cos(q), 0, 2.2 + .44 * math.sin(q))], .014, TEAL, n=1)
            with at(-.72, 0, 0): teal_door(.72, 2.1)
            with at(.72, 0, 0): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); teal_door(.72, 2.1)
        jali(4.28, 5.52, .87, 2.5, PALE, .13, .17, plain_arch(4.28, 5.52, 2.53, .55)); GLASS.append([[W - 5.5, -.17, .9], [W - 4.3, -.17, .9], [W - 4.3, -.17, 2.2], [W - 5.5, -.17, 2.2]]); painted_vine(3.45, .9, 1.7); painted_vine(6.35, .9, 1.7, -1); painted_vine(.45, .9, 1.7)
    with wall('s', W, D): box(1.7, .44, .05, 1.9, .19, -.045, PALE, .006)
    for y in (y0 - .04, y1 + .04): box(.14, .14, 2.6, W + .34, y, .34, DEEP, .008)
    with wall('n', W, D):
        k = (1.0, 3.7, 1.12, 2.9); slab(outline(-.3, W + .3, 0, H), [cusped(*k, .85, 9), cusped(4.9, 5.9, .5, 2.55, .55)], .1, ROSE); niche(*k, .8); niche(4.9, 5.9, .5, 2.55, .5)
        cusp_trim(*k, .85, PALE, 9, box_=(.16, .07)); cusp_trim(4.9, 5.9, .5, 2.55, .55, PALE, box_=(.14, .06)); painted_vine(.45, 1.0, 1.6); painted_vine(4.35, 1.0, 1.6, -1); painted_vine(6.65, .9, 1.7)
        for z in (1.6, 2.08):
            box(2.62, .26, .03, 2.35, .16, z - .03, DARK, .004)
            with at(1.12, .28, z), put(dens=.8): crockery(2.46, .2, 'jjvt' if z < 2 else 'jvj', ('#f0e0c8', BRASS_, '#c06c50', '#5a9a98', '#f0e0c8', '#a8563c'))
        for u, h, r in ((1.5, .3, .1), (2.3, .36, .12), (3.1, .28, .1)):
            with at(u, .16, 1.12): vase(BRASS_ if u != 2.3 else '#c06c50', h, r)
        with put(layer='shell'): box(3.2, .44, .86, 2.4, -.22, 0, WOOD, .012); box(3.3, .5, .05, 2.4, -.25, .86, DARK, .014); [box(.56, .024, .62, .8 + (i + .5) * 3.2 / 5, -.45, .14, shade(WOOD, 1.12), .012) for i in range(5)]
        with at(5.4, .18, .5): amphora(.8, '#c2744c')
        with at(5.1, .1, .5): vase(BRASS_, .3, .1)
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [cusped(.75, 3.75, .001, 2.85, .8, 9), cusped(4.55, 5.45, 1.05, 2.4, .5, 5)], .1, ROSE); niche(.75, 3.75, 0, 2.85, .8, .42); niche(4.55, 5.45, 1.05, 2.4, .5, .3)
        cusp_trim(.75, 3.75, 0, 2.85, .8, PALE, 9, box_=(.16, .07)); cusp_trim(4.55, 5.45, 1.05, 2.4, .5, PALE, 5, box_=(.12, .055)); painted_vine(.32, .9, 1.7); painted_vine(4.18, .9, 1.7); painted_vine(5.95, .9, 1.7, -1)
        box(.82, .26, .03, 5.0, .16, 1.66, DARK, .004)
        with at(4.64, .27, 1.69), put(dens=.8): book_row(.7, .26, .17, ['#8d3f4c', '#3f7f80', '#d99a45', '#a8563c', '#efe0c0', '#6d5270'])
        with at(4.75, .15, 1.09): vase('#5a9a98', .24, .08)
        with at(5.2, .15, 1.09): book_pile(4, ['#8d3f4c', '#3f7f80', '#d99a45'])
        for u, z, w, h, c in ((1.5, 1.35, .46, .6, '#d99a6a'), (2.25, 1.35, .6, .8, '#7fa8a0'), (3.0, 1.35, .46, .6, '#c98088')):
            with at(u, .395, z): frame(w, h, BRASS_, CREAMY, c)
    with at(0, 0, H):
        box(W + .8, D + .8, .04, W / 2, D / 2, .1, PALE, 0)
        for i in range(6): box(.12, D + .1, .14, .7 + i * (W - 1.4) / 5, D / 2, -.03, vary(DEEP, .04), .014)
        for side, L in (('n', W), ('s', W), ('e', D), ('w', D)):
            with wall(side, W, D): cornice(0, L, 0, PALE); [five_petals(.055, CREAMY, -.03, (i + .5) * L / round(L / .42), -.36, th=.003) for i in range(round(L / .42))]; box(L, .02, .02, L / 2, -.012, -.45, CREAMY, .003); box(L, .02, .02, L / 2, -.012, -.28, CREAMY, .003)
    skirting(W, D, DEEP, (('s', 1.1, 2.7), ('w', .75, 3.75)))
    # ---- outside: the paving, the saffron awning and its marigolds
    with at(7.5, -5, -.03): flags(4.2, 17, '#ddc0a8', row=.55, tone=.08)
    box(9, 30, .03, 16.1, 3, -.07, '#ddc0a8', 0)
    with at(-1.2, -3.5, -.03): flags(8.7, 3.14, '#ddc0a8', row=.55, tone=.08)
    with wall('e', W, D), at(0, .32, 0): slab(outline(-1.3, D + .32, 0, 5.2), [outline(*shop), outline(bay[0] - .02, bay[1] + .02, .3, 3.0)], .04, ROSE); striped_awning(3.5, 6.1, 3.15, 1.25, .5, (SAFFRON, CREAMY), y=.05)
    # ---- furniture
    with put(layer='stuff'):
        with at(2.5, 4.75, 0):       # the counter
            with put(layer='shell'):
                box(3.1, .62, .96, 0, 0, 0, PALE, .012); box(3.18, .68, .1, 0, 0, 0, DEEP, .012); box(3.32, .8, .06, 0, 0, .96, WOOD, .018)
                for i in range(5):
                    u = (i + .5) * 3.0 / 5 - 1.5
                    with at(u, -.31, 0): slab([(-.27, .16), (.27, .16), (.27, .88), (-.27, .88)], [cusped(-.2, .2, .2, .8, .22, 5)], .02, ROSE, up=0); tube([(p, -.012, q) for p, q in cusped(-.2, .2, .2, .8, .22, 5)], .008, CREAMY, closed=True, n=1, res=5); five_petals(.09, TEAL, -.008, 0, .45, th=.003)
                for s in (-1, 1): box(.02, .44, .6, s * 1.555, 0, .2, ROSE, .008)
            with at(-.85, .02, 1.02): pastry_case(1.15, .54, .5, '#5e3a28')
            with at(.38, .04, 1.02): espresso('#c9b27a', TEAL)
            with at(.98, -.08, 1.02): teapot(BRASS_, 1.5)
            for u, y in ((1.2, -.2), (1.3, -.1), (1.22, .02)):
                with at(u, y, 1.02): cup('#b9623f', '#c9945c', 1, False, False)
            with at(1.42, .12, 1.02): vase(BRASS_, .22, .075); [sprig('marigold', (.03 * math.cos(i * 1.3), .03 * math.sin(i * 1.3), .2), (.7 * math.cos(i * 1.3), .7 * math.sin(i * 1.3), 1), .17, 1, .3) for i in range(6)]
        with at(1.3, 6.35, .91): jar(BRASS_, .22, .08, BRASS_)
        with at(3.4, 6.36, .91): teapot(BRASS_, 1.4)
        with seat(1):                           # inside the carved bay: a cushioned ledge you sit on, the street through the lattice
            with put(layer='shell'): box(1.1, 1.78, .1, W + .56, (y0 + y1) / 2, .44, '#c9785e', .01)
            for y in (y0 + .48, y1 - .48): soft(.98, .84, .13, W + .5, y, .53, vary('#dd6f6a', .03), e=5, puff=.14)
            bolster(TEAL, W + .52, y1 - .16, .66, .8, .11); bolster(SAFFRON, W + .52, y0 + .16, .66, .8, .11)
            cushion('#f0dfc0', W + .92, y0 + .52, .64, .42, -pi / 2 + .1); cushion(MAG, W + .9, y1 - .5, .64, .4, -pi / 2 - .1); cushion(SAFFRON, W + .35, y0 + .34, .64, .36, .2, .3)
            with at(W + .3, (y0 + y1) / 2 + .02, .66): box(.4, .3, .02, 0, 0, .08, WOOD, .006); [box(.03, .03, .08, a * .16, b * .11, 0, WOOD, .004) for a in (-1, 1) for b in (-1, 1)]
            with at(W + .24, (y0 + y1) / 2 + .07, .76): cup('#b9623f', '#c9945c', 1, False, False)
            with at(W + .37, (y0 + y1) / 2 + .02, .76, .3): book_pile(1, ['#3f7f80'])
        with seat(2), at(4.35, 2.55, 0):         # the round marble table in the middle of the rug
            round_table(.5, .75, '#f0e2d0', DARK, .035)
            for a, c in ((.2, TEAL), (2.2, '#d9607a'), (4.35, SAFFRON)):
                with at(.78 * math.sin(a), .78 * math.cos(a), 0, -a): chair(DARK, c, 'cross')
            with at(.08, .2, .75): vase(BRASS_, .17, .06); [sprig('marigold', (.03 * math.cos(i * 1.3), .03 * math.sin(i * 1.3), .16), (.75 * math.cos(i * 1.3), .75 * math.sin(i * 1.3), 1), .16, 1, .3) for i in range(6)]
            with at(-.25, .05, .75): cup('#b9623f', '#c9945c', 1, True, False)
            with at(-.02, -.22, .75, .1): open_book('#8d3f4c', 1)
            with at(.32, -.02, .75, .4): book_pile(3, ['#3f7f80', '#d99a45', '#8d3f4c'])
        rug(3.0, 2.3, '#b85a5a', '#2f6f78', 4.35, 2.5); [five_petals(.13, '#e8b46a', 0, 0, 0, th=.002) for _ in ()]
        flat([[(4.35 + x + .16 * math.cos(k * pi / 2), 2.5 + y + .16 * math.sin(k * pi / 2), .0195) for k in range(4)] for x in (-.8, 0, .8) for y in (-.45, .45)], '#e8b46a')
        with seat(3), at(.36, 2.25, 0, pi / 2):    # the long divan under the big scalloped arch
            with put(layer='shell'): box(2.86, .74, .38, 0, 0, 0, TEAL, .014); [box(.62, .02, .24, (i - 1.5) * .7, -.375, .07, DTEAL, .012) for i in range(4)]
            for i in range(3): soft(.945, .72, .15, (i - 1) * .95, 0, .37, vary('#d9706c', .03), e=5, puff=.14)
            for u, c, s in ((-1.15, '#f0dfc0', .5), (-.62, MAG, .44), (-.12, '#f0dfc0', .5), (.42, SAFFRON, .44), (.9, TEAL, .44), (1.22, '#f0dfc0', .46)): cushion(c, u, .2, .53, s, rr(-.1, .1), -.3)
            bolster(SAFFRON, -1.28, -.12, .53, .5, .1, pi / 2)
        with at(1.35, 2.35, 0): round_table(.36, .62, BRASS_, BRASS_)
        with at(1.42, 2.5, .62): teapot(BRASS_, 1.1)
        with at(1.22, 2.18, .62): cup('#b9623f', '#c9945c', 1, True, False)
        with at(1.5, 2.2, .62, .8): book_pile(2, ['#8d3f4c', '#d99a45'])
        with seat(4):                           # the bench in the shop window, as you see it from outside
            with at(W - .36, D - 4.8, 0, -pi / 2):
                with put(layer='shell'): box(2.2, .68, .4, 0, 0, 0, TEAL, .014); [box(.62, .02, .26, (i - 1) * .7, -.345, .07, DTEAL, .012) for i in range(3)]
                for i in range(2): soft(1.08, .66, .14, (i - .5) * 1.09, 0, .39, vary('#c8584f', .03), e=5, puff=.14)
                for u, c, s in ((-.86, '#f0dfc0', .46), (-.4, '#e8a860', .4), (.3, '#f0dfc0', .46), (.8, MAG, .42)): cushion(c, u, .19, .53, s, rr(-.1, .1), -.3)
            with at(6.02, 1.75, 0): round_table(.36, .7, WOOD, DARK)
            with at(6.1, 1.92, .7): vase(BRASS_, .15, .055); [sprig('rose' if i % 2 else 'white', (.02 * math.cos(i * 1.3), .02 * math.sin(i * 1.3), .14), (.7 * math.cos(i * 1.3), .7 * math.sin(i * 1.3), 1), .15, 1, .3) for i in range(5)]
            with at(5.9, 1.62, .7): cup('#b9623f', '#c9945c', 1, True, False)
            with at(5.52, 1.0, 0, -pi * .75): chair(DARK, '#d9607a', 'loop')
        with at(2.2, .95, 0):                    # a small table by the lattice window
            round_table(.36, .74, '#f0e2d0', DARK)
            with at(-.66, .05, 0, pi / 2): chair(DARK, TEAL, 'loop')
            with at(.66, .1, 0, -pi / 2): chair(DARK, SAFFRON, 'loop')
            with at(.05, .1, .74): candle(.12, .03)
            with at(-.15, -.04, .74): cup('#f0e0c8')
        for x, y, d, s in ((4.35, 2.55, .95, 1.15), (1.9, 3.35, .8, .95), (6.0, 4.3, .8, .9), (3.1, 1.2, .72, .85), (1.7, 4.75, .85, .85), (3.3, 4.75, .85, .85)):
            with at(x, y, 0): brass_lantern(H - .02, d, s, .9 * s)
        with at(7.78, (y0 + y1) / 2, 0): brass_lantern(2.86, .22, .5, .35)
        # ---- marigolds and green things
        with wall('e', W, D): garland([(3.8, -.03, 2.72), (4.3, -.05, 2.5), (4.8, -.04, 2.7), (5.3, -.05, 2.5), (5.8, -.03, 2.72)], .12, .07); garland([(1.0, -.05, 2.9), (1.45, -.06, 2.74), (1.85, -.05, 2.92), (2.25, -.06, 2.74), (2.7, -.05, 2.9)], .11, .07)
        with wall('n', W, D): garland([(1.1, -.05, 3.02), (1.75, -.07, 2.86), (2.35, -.05, 3.04), (2.95, -.07, 2.86), (3.6, -.05, 3.02)], .12, .07); [garland([(u, -.05, 3.0), (u + .01, -.05, 2.6), (u, -.05, 2.25)], .1, .07) for u in (.9, 3.8)]
        with wall('s', W, D): garland([(1.1, -.05, 2.86), (1.5, -.07, 2.74), (1.9, -.05, 2.9), (2.3, -.07, 2.74), (2.7, -.05, 2.86)], .12, .07); [garland([(u, -.05, 2.86), (u, -.05, 2.5), (u, -.05, 2.1)], .1, .07) for u in (1.02, 2.78)]
        with at(6.75, 6.15, 0): tall_plant(.22, .4, BRASS_, 1.2, 9, .5)
        with at(.42, 4.25, 0): tall_plant(.2, .38, POT, 1.1, 8, .45)
        with at(.42, .38, 0): tall_plant(.18, .36, BRASS_, 1.0, 7, .4)
        with at(4.45, 6.25, 0): pot(.2, .4, POT); bush('leaf', .24, .5, 30, .22, .34, 'marigold', 16, .15)
        with at(3.55, .38, 0): pot(.2, .4, BRASS_); bush('leaf', .24, .5, 30, .22, .34, 'marigold', 16, .15)
        with at(6.75, 3.15, 0): pot(.18, .36, POT); bush('leaf', .22, .44, 26, .2, .3, 'marigold', 14, .15)
        with at(1.62, .06, .86): pot(.08, .14, BRASS_, False); bush('leaf', .12, .2, 14, .13, .12, 'rose', 5, .12)
        with at(2.75, .06, .86): pot(.08, .14, BRASS_, False); bush('leaf', .12, .2, 14, .13, .12, 'marigold', 6, .11)
        for y in (.4, 3.35): trail([(7.68, y, .0), (7.72, y + .1, 1.0), (7.68, y - .1, 2.0), (7.72, y + .1, 3.0), (7.7, y, 3.8)], 'bloom', .05, .3, .13)
        with at(7.95, 3.3, 0): pot(.24, .44, BRASS_); bush('leaf', .32, .7, 36, .26, .36, 'rose', 10, .18)
        with at(8.75, 1.2, 0): round_table(.36, .72, WOOD, DARK)
        for a in (.4, 2.6):
            with at(8.75 + .66 * math.sin(a), 1.2 + .66 * math.cos(a), 0, -a): chair('#6b4a2c', '#c96a68', 'loop')

ARRIVE = dict(eye=(5.3, .72, 1.62), look=(2.5, 4.7, 1.25), fov=60)
SEATS = [dict(id='jharokha', n=1, name='The carved window', kind='Window seating', note='Built for looking out without being seen. Also ideal for studying.', spot=(7.6, 4.75, 1.1), eye=(6.62, 5.2, 1.32), look=(8.6, 4.0, 1.2), fov=66),
         dict(id='marble-table', n=2, name='The marble table', kind='Study table', note='Under the biggest lantern. The marigolds are this morning\u2019s.', spot=(4.35, 2.55, 1.15), eye=(4.75, 1.6, 1.32), look=(3.2, 4.8, 1.18), fov=62),
         dict(id='divan', n=3, name='The long divan', kind='Sofa corner', note='Cushions to your elbows, tea in a clay cup.', spot=(.5, 2.25, 1.15), eye=(.6, 1.75, 1.26), look=(4.8, 3.1, 1.15), fov=64),
         dict(id='shop-window', n=4, name='The bench in the shop window', kind='Window seating', note='Beneath the saffron awning, with the street at your shoulder.', spot=(6.85, 1.8, 1.1), eye=(6.55, 2.5, 1.28), look=(4.4, .2, 1.1), fov=64)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(1.0, 5.9, 1.6), look=(5.6, 1.6, 1.2), fov=66), dict(eye=(3.2, 1.0, 1.6), look=(7.2, 4.4, 1.3), fov=66)]
