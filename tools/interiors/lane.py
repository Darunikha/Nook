"""Little Lane, Melbourne: an old brick corner down a bluestone lane. The teal door, the serving window and one arched window look east on the lane; two more arched iron windows are south over the long bench; books and pictures west, the counter north."""
from kit import *
W, D, H = 6.8, 7.0, 3.35
BRICK, TEAL, DEEP, IRON_, TIMBER, HONEY, FLOOR, CREAMY, GREEN, TERRA, ROSE, MUST, BEAM, STONE_, SAGE = '#b0563f', '#2f6a66', '#24524f', '#3a4446', '#a5673c', '#c98f55', '#b17a4c', '#f3e7d0', '#4f8a6a', '#bf6a45', '#e08a80', '#dba544', '#8a5836', '#84909a', '#9fb39a'
SUN = dict(dir=(-.66, .34, -.6), power=2.9, color='#ffe9c6', angle=4); SKY = ('#eceef0', 1.3); FILL = 125; LAMPS = 10
BOUNDS = [(.9, 6.1, .8, 6.2), (7.4, 9.2, .3, 6.2)]
E_ARCH = (.5, 2.15, .62, 2.8, .8); E_WIN = (2.75, 5.0, 1.04, 2.5); E_DOOR = (5.55, 6.5, 0, 2.45); S_ARCH = [(1.45, 3.15, .62, 2.85, .82), (3.75, 5.45, .62, 2.85, .82)]
TONES = ['#8d4438', '#2f6a66', '#c98f45', '#5f6f4d', '#e0cba2', '#56707a', '#b8643c', '#7a4a5a', '#d9a58c', '#39504a']
def put_at(x, y, z, f, *a, **k):
    with at(x, y, z): f(*a, **k)
def arch_window(q):
    """a round-headed iron window in a ring of bricks, on a teal board"""
    a, b, z, t, r = q; window(a, b, z, t, IRON_, 4, 3, arch=r, depth=.24, sill=False, trim=0, bar=.032); m, R = (a + b) / 2, (b - a) / 2; zs = t - r
    tube([(m + R * .5 * math.cos(pi * i / 12), .13, zs + r * .52 * math.sin(pi * i / 12)) for i in range(13)], .014, IRON_, n=1, res=6)
    for k in (.25, .5, .75): c, s = math.cos(pi * k), math.sin(pi * k); tube([(m + R * .5 * c, .13, zs + r * .52 * s), (m + R * .96 * c, .13, zs + r * .96 * s)], .013, IRON_, n=1, res=6)
    brick_arch(a, b, zs, r, shade(BRICK, .92)); box(b - a + .24, .34, .07, m, -.02, z - .07, TEAL, .014)
def teal_door(w, h, left=True):
    """two tall panes over two panels, hinge at x = 0"""
    box(w, .055, .92, w / 2, 0, 0, TEAL, .008)
    for s in (-1, 1): [box(w / 2 - .17, .022, .62, w * q, s * .03, .16, DEEP, .014) for q in (.27, .73)]
    for u in (.06, w / 2, w - .06): box(.12 if u != w / 2 else .07, .055, h - .92, u, 0, .92, TEAL, .006)
    box(w, .055, .13, w / 2, 0, h - .13, TEAL, .006)
    for s in (-1, 1): lathe([(0, 0), (.026, .004), (.026, .03), (0, .045)], w - .07, s * .05, 1.02, BRASS, 12)
def chair_(k=0): chair(TIMBER, (None, TEAL, GREEN)[k % 3], ('loop', 'bars')[k % 2])
def picture(w, h, k=0, c=None):
    """small local pictures: a flower, a bird, a tram, an arch"""
    frame(w, h, c or (TIMBER, IRON_, HONEY)[k % 3], CREAMY); F = lambda P, c, y=-.0165: flat([[(x * w, y, (.5 + z) * h) for x, z in P]], c); oval = lambda x, z, a, b, n=12: [(x + a * math.cos(2 * pi * i / n), z + b * math.sin(2 * pi * i / n)) for i in range(n)]; k %= 4
    F([(-.38, -.38), (.38, -.38), (.38, .38), (-.38, .38)], ('#f2dcc4', '#dfe8e0', '#e6dfc6', '#f0d4c4')[k], -.0155)
    if k == 0:
        F([(-.02, -.36), (.02, -.36), (.03, .06), (-.01, .06)], GREEN)
        for s in (-1, 1): F([(0, -.2), (s * .2, -.1), (s * .24, .0), (s * .06, -.1)], GREEN)
        for i in range(5): a = 2 * pi * i / 5 + .3; F(oval(.14 * math.cos(a), .14 + .1 * math.sin(a), .1, .075), ROSE)
        F(oval(0, .14, .05, .04), MUST, -.0175)
    elif k == 1: F(oval(-.02, .02, .19, .11), '#c9824e'); F(oval(.17, .1, .08, .065), '#c9824e'); F([(.24, .1), (.33, .08), (.24, .06)], IRON_); F([(-.16, .06), (-.35, .16), (-.3, -.02)], '#8a5836'); F([(-.08, .06), (.08, .05), (-.12, .28)], TEAL, -.0175); F([(-.3, -.2), (.34, -.17), (.34, -.2), (-.3, -.23)], BEAM)
    elif k == 2:
        F([(-.34, -.18), (.34, -.18), (.34, .02), (-.34, .02)], GREEN); F([(-.34, .02), (.34, .02), (.34, .17), (-.34, .17)], MUST); F([(-.3, .17), (.3, .17), (.24, .23), (-.24, .23)], BEAM); [F([(x, .035), (x + .1, .035), (x + .1, .14), (x, .14)], CREAMY, -.0175) for x in (-.29, -.13, .03, .19)]; [F(oval(x, -.2, .055, .045), IRON_, -.0175) for x in (-.2, .2)]; F([(-.38, -.25), (.38, -.25), (.38, -.265), (-.38, -.265)], IRON_)
    else: F([(-.26, -.38), (.26, -.38), (.26, .06)] + [(.26 * math.cos(pi * i / 10), .06 + .24 * math.sin(pi * i / 10)) for i in range(11)], TERRA); F([(-.13, -.38), (.13, -.38), (.13, .0)] + [(.13 * math.cos(pi * i / 10), .0 + .14 * math.sin(pi * i / 10)) for i in range(11)], TEAL, -.0175)
def lights(a, b, sag=.35, n=8, r=.02):
    """a string of small warm bulbs from a to b"""
    a, b = Vector(a), Vector(b); P = [a.lerp(b, i / 12) - Vector((0, 0, sag * 4 * (i / 12) * (1 - i / 12))) for i in range(13)]; tube(P, .0055, IRON_, n=1, res=5)
    for i in range(n): t = (i + .5) / n; p = a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t))); lathe([(0, 0), (.014, 0), (.014, -.035), (r * 1.5, -.065), (r * 1.3, -.095), (0, -.11)], p.x, p.y, p.z, '#ffe3a4', 10, glow=3.2)
def hang(x, y, z, drop, kind='fern', L=.0):
    with at(x, y, z - drop):
        lathe([(0, 0), (.1, .01), (.15, .12), (.165, .18), (.15, .18), (0, .14)], 0, 0, 0, TERRA, 22); [tube([(.155 * math.cos(a), .155 * math.sin(a), .18), (0, 0, min(.55, drop - .02)), (0, 0, drop)], .004, IRON_, n=1, res=5) for a in (.3, 2.4, 4.5)]
        bush(kind, .34, .3, 38, .32 if kind == 'fern' else .18, .14, droop=.35)
        if L: [trail([(.12 * math.cos(a), .12 * math.sin(a), .16), (.21 * math.cos(a), .21 * math.sin(a), 0), (.2 * math.cos(a), .2 * math.sin(a), -rr(.5, 1) * L)], 'ivy', .045, .14, .035) for a in [i * 2 * pi / 5 for i in range(5)]]
def crate_seat(k=0):
    """an upturned fruit crate with a cushion, as by the mural"""
    crate(.62, .5, .42, '#c0935c'); box(.64, .52, .03, 0, 0, .42, '#c0935c', .006); soft(.56, .46, .16, 0, 0, .44, (CREAMY, ROSE, GREEN)[k % 3], e=3, puff=.2)
def sharp(a): return (a[0], a[1], a[2], a[3], 0)

def build():
    planks(W, D, FLOOR, .15, 1.8, 'y', tone=.11); box(W + .66, D + .66, .05, W / 2, D / 2, -.058, '#6b4630', 0)   # wider than the room: no daylight under the walls
    skirting(W, D, DEEP, [('e', E_DOOR[0] - .12, E_DOOR[1] + .12)])
    with wall('e', W, D):          # u = D - y: arched window, serving window, door
        holes = [E_ARCH, sharp(E_WIN), sharp(E_DOOR)]; slab(outline(-.3, D + .3, 0, H), [outline(*E_ARCH), outline(*E_WIN), outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3])], .3, shade(BRICK, .8)); bricks(0, D, 0, H, BRICK, holes=holes)
        arch_window(E_ARCH); a, b, z, t = E_WIN; window(a, b, z, t, TIMBER, 3, 1, depth=.24, sill=False, trim=0, bar=.05)
        for u in (a - .07, b + .07): box(.14, .08, t - z + .12, u, -.02, z - .06, TIMBER, .014)
        box(b - a + .42, .09, .15, (a + b) / 2, -.025, t, TIMBER, .016); panelling(a - .2, b + .2, z - .1, TEAL, 5)
        a, b, _, t = E_DOOR
        for u in (a - .06, b + .06): box(.13, .36, t, u, .1, 0, TEAL, .012)
        box(b - a + .36, .36, .16, (a + b) / 2, .1, t, TEAL, .014); box(b - a, .36, .04, (a + b) / 2, .14, -.035, STONE_, .006)
        with at(a + .03, .3, .01, pi - 1.45): teal_door(b - a - .06, t - .04)
        for u in (2.45, 5.28): put_at(u, -.03, 1.85, sconce, BRASS, .5)
        put_at(1.32, -.03, .0, box, 1.75, .03, .54, 0, 0, 0, TEAL, .012)
    with wall('s', W, D):          # u = W - x
        slab(outline(-.3, W + .3, 0, H), [outline(*q) for q in S_ARCH], .3, shade(BRICK, .8)); bricks(0, W, 0, H, BRICK, holes=S_ARCH); [arch_window(q) for q in S_ARCH]
        put_at(.62, -.02, 1.45, chalkboard, .62, .98, TIMBER, '#3a4644'); put_at(6.15, -.03, 1.5, picture, .5, .66, 0)
    with wall('n', W, D):          # the coffee wall, and a corner with a bench
        slab(outline(-.3, W + .3, 0, H), [], .2, shade(BRICK, .8)); bricks(0, W, 0, H, BRICK)
        box(3.3, .44, .88, 2.15, -.24, 0, TEAL, .012); box(3.4, .52, .05, 2.15, -.27, .88, HONEY, .016)
        for i in range(6): u = .5 + (i + .5) * 3.3 / 6; box(.47, .024, .64, u, -.47, .13, DEEP, .014); lathe([(0, 0), (.013, .004), (.013, .02), (0, .028)], u + .17, -.485, .5, BRASS, 10)
        for z, k in ((1.42, 'jcb'), (1.84, 'vjc'), (2.26, 'jjv')):
            with at(1.9, -.02, z): shelf(2.5, .26, HONEY, .042)
            with at(.7, -.155, z), put(dens=.8): crockery(2.38, .18, k, (CREAMY, '#dfe5dc', SAGE, CREAMY, MUST, TEAL, '#e7d3a6'))
        put_at(3.72, -.02, 1.3, chalkboard, .72, 1.2, TIMBER, '#3a4644')
        for u, z_, w, h, k in ((4.62, 1.5, .52, .7, 1), (5.3, 1.72, .5, .5, 2), (5.95, 1.48, .5, .68, 0), (4.65, 2.34, .44, .44, 3), (5.3, 2.36, .56, .42, 2), (5.95, 2.34, .42, .5, 1)): put_at(u, -.03, z_, picture, w, h, k)
    with wall('w', W, D):          # u = y: books, pictures, a cabinet with records
        slab(outline(-.3, D + .3, 0, H), [], .2, shade(BRICK, .8)); bricks(0, D, 0, H, BRICK)
        put_at(1.5, -.02, 0, bookcase, 1.7, 2.5, .34, TIMBER, 6, .88, tones=TONES); put_at(4.55, -.02, 0, bookcase, 1.5, 2.5, .34, TIMBER, 6, .88, tones=TONES)
        for u, z_, w, h, k in ((2.72, 1.28, .5, .64, 0), (3.35, 1.3, .6, .5, 2), (2.72, 2.08, .5, .42, 3), (3.35, 2.0, .5, .62, 1), (5.75, 1.55, .5, .66, 3), (6.3, 1.9, .4, .5, 0)): put_at(u, -.03, z_, picture, w, h, k)
    # ---- the ceiling: boards, timber beams, iron rods
    with at(0, 0, H + .02), put(dens=.99): planks(W, D, '#d3a878', .17, 2.0, 'y', z=.06, tone=.06)
    box(W + .5, D + .5, .03, W / 2, D / 2, H + .1, '#c99c6a', 0)
    for i in range(5): box(W + .1, .17, .24, W / 2, .75 + i * 1.4, H - .22, vary(BEAM, .05), .016, wob=.005)
    for y in (.06, D - .06): box(W, .12, .2, W / 2, y, H - .2, BEAM, .014)
    # ---- outside: the lane
    with at(W + .3, -2.4, -.06): flags(3.4, 11.8, STONE_, row=.34, tone=.13)
    box(3.5, 11.8, .03, W + 1.95, 3.5, -.12, '#5b636b', 0); [box(.09, b - a, .2, W + .34, (a + b) / 2, -.12, DEEP, .008) for a, b in ((-2.4, D - E_DOOR[1] - .06), (D - E_DOOR[0] + .06, 9.3))]
    with wall('e', W, D), at(0, .3, 0, pi):        # its teal front, u runs the other way
        neg = lambda q: (-q[1], -q[0], q[2], q[3]); box(3.35, .05, 3.1, 1.66, .0, 0, shade(BRICK, .8), .002); box(2.2, .05, 3.1, -D - 1.1, .0, 0, shade(BRICK, .8), .002)
        bricks(-D - 2.2, 3.3, 0, 3.6, BRICK, y=-.03, holes=[(-E_ARCH[1], -E_ARCH[0], *E_ARCH[2:]), (*neg(E_WIN), 0), (*neg(E_DOOR), 0), (-E_WIN[1] - .32, -E_WIN[0] + .32, 0, E_WIN[2], 0)]); a, b, zs = -E_ARCH[1], -E_ARCH[0], E_ARCH[3] - E_ARCH[4]; brick_arch(a, b, zs, E_ARCH[4], shade(BRICK, .92), y=-.035); box(b - a + .24, .16, .07, (a + b) / 2, -.06, E_ARCH[2] - .07, TEAL, .012)
        a, b, z, t = neg(E_WIN); n = 15
        for i in range(n): box((b - a + .6) / n - .008, .03, z - .1, a - .3 + (i + .5) * (b - a + .6) / n, -.045, 0, vary(TEAL, .06), .006)
        box(b - a + .7, .4, .06, (a + b) / 2, -.2, z - .08, HONEY, .016); [box(.14, .06, t - z + .1, u, -.05, z - .03, TIMBER, .012) for u in (a - .06, b + .06)]; box(b - a + .4, .07, .15, (a + b) / 2, -.05, t, TIMBER, .014)
        for u in (a + .2, (a + b) / 2, b - .2): box(.05, .26, .2, u, -.16, z - .28, TEAL, .01)
        a2, b2 = -E_DOOR[1], -E_DOOR[0]; [box(.14, .07, 2.5, u, -.05, 0, TEAL, .012) for u in (a2 - .06, b2 + .06)]; box(b2 - a2 + .4, .08, .18, (a2 + b2) / 2, -.05, 2.45, TEAL, .014); box(b2 - a2 + .5, .5, .07, (a2 + b2) / 2, -.28, -.05, STONE_, .014)
        box(b - a2 + .3, .14, .22, (a2 + b) / 2, -.08, 2.98, TEAL, .016)
    with at(W + .36, 0, 0, -pi / 2): striped_awning(-5.25, -.35, 2.98, 1.05, .5, (CREAMY, '#3f8266'), 24)
    # ---- furniture
    with put(layer='stuff'):
        with at(2.25, 5.35, 0):      # the counter
            with put(layer='shell'):
                box(3.1, .6, .98, 0, 0, 0, TEAL, .012); box(3.34, .82, .085, 0, 0, .98, HONEY, .03, wob=.006); box(3.14, .64, .1, 0, 0, 0, DEEP, .012); n = 20
                with at(0, -.3, .1): [box(3.06 / n - .006, .028, .84, -1.53 + (i + .5) * 3.06 / n, -.012, .02, vary(TEAL, .07), .005) for i in range(n)]
                for s in (-1, 1): box(.03, .5, .82, s * 1.56, 0, .12, DEEP, .014)
            put_at(-.85, .02, 1.065, pastry_case, 1.2, .56, .5, TIMBER); put_at(.28, .05, 1.065, espresso, '#8d9694', TEAL); put_at(.9, -.02, 1.065, cake_dome, '#c98a4a'); put_at(1.36, .06, 1.065, bouquet, MUST, ('geranium', 'white', 'fern'), 8, .18, .06, .22, .1)
            for u in (.6, 1.12): put_at(u, -.26, 1.065, cup, CREAMY)
        for x in (1.75, 2.55, 3.35):
            with at(x, 4.6, 0, rr(-.4, .4)): stool(.7, TIMBER, HONEY)
        for u, h, c in ((.75, .24, CREAMY), (1.0, .18, TEAL), (3.5, .22, MUST)): put_at(u, 6.72, .93, jar, c, h, .075)
        # the arched window in the corner: a teal bench and a round table
        with seat(1):
            with at(5.35, 6.62, 0): banquette(2.3, TEAL, TIMBER, .96); [cushion(c, u, .1, .5, s, rr(-.15, .15), -.28) for u, c, s in ((-.9, ROSE, .4), (-.48, CREAMY, .36), (.35, MUST, .38), (.86, GREEN, .42))]
            with at(5.85, 5.62, 0):
                round_table(.42, .75, HONEY, IRON_); put_at(.14, .14, .75, bud_vase, CREAMY, .15, 'geranium', 3, .26); put_at(-.16, .12, .75, cup, TEAL)
                with at(.02, -.14, .75, -pi / 2 + .25): open_book(TERRA, .95)
            with at(5.75, 4.9, 0, pi + .15): chair_(1)
        # the long bar at the serving window
        with seat(2):
            with at(6.5, 3.13, 0, pi / 2): box(2.3, .46, .055, 0, 0, .98, HONEY, .018, wob=.005); [box(.06, .06, .98, u, .16, 0, IRON_, .008) for u in (-1.05, 0, 1.05)]
            for y, t in ((2.4, .2), (3.15, -.3), (3.9, .1)):
                with at(5.98, y, 0, t): stool(.72, TIMBER, HONEY)
            put_at(6.5, 2.35, 1.035, book_pile, 4, TONES); put_at(6.52, 4.05, 1.035, pot, .08, .13, TERRA, False)
            with at(6.52, 4.05, 1.035): bush('fern', .14, .18, 16, .18, .12)
            with at(6.44, 3.3, 1.035, pi / 2 + pi + .1): open_book(TEAL, 1.0)
            put_at(6.46, 2.92, 1.035, cup, CREAMY)
        # armchairs among the books
        rug(2.1, 2.5, '#a9483c', '#e0cba2', 1.5, 3.0); flat([[(1.5 + x + .12 * math.cos(k * pi / 2), 3.0 + y + .16 * math.sin(k * pi / 2), .0195) for k in range(4)] for x in (-.7, .7) for y in (-.9, -.45, 0, .45, .9)], TEAL)
        with seat(3):
            with at(1.0, 2.35, 0, pi / 2 + .5): armchair('#3f7a70', WALNUT, MUST, True)
            with at(1.0, 3.72, 0, pi / 2 - .45): armchair('#b8643c', WALNUT, CREAMY, False)
            with at(1.55, 3.05, 0): round_table(.3, .5, TIMBER, IRON_); put_at(.05, .08, .5, book_pile, 3, TONES); put_at(-.12, -.06, .5, cup, CREAMY); put_at(.1, -.14, .5, candle, .09, .03)
            with at(.42, 3.03, 0): shade_lamp(1.6, '#f4dfae', BRASS, k=1.1, r=.23)
        with at(.45, 5.72, 0, pi / 2): box(.9, .42, .7, 0, 0, 0, TIMBER, .012); [box(.4, .02, .5, s * .21, -.22, .1, HONEY, .01) for s in (-1, 1)]; put_at(0, 0, .7, record_player, '#8a4f33')
        # the long bench under the south windows, two small tables
        with at(3.45, .36, 0, pi):
            with put(layer='shell'): box(4.5, .56, .4, 0, 0, 0, TEAL, .014); [box(.68, .024, .26, (i - 2.5) * .74, -.285, .07, DEEP, .014) for i in range(6)]
            for i in range(4): soft(1.11, .56, .13, (i - 1.5) * 1.12, 0, .39, vary('#8fa88f', .03), e=5, puff=.15)
            for u, c, s in ((-2.0, MUST, .42), (-1.55, CREAMY, .36), (-.25, ROSE, .4), (.2, TEAL, .38), (1.45, CREAMY, .4), (1.9, TERRA, .42)): cushion(c, u, .15, .52, s, rr(-.12, .12), -.26)
        for x, k in ((2.35, 0), (4.55, 1)):
            with at(x, 1.22, 0):
                round_table(.4, .75, HONEY, IRON_); put_at(.1, .1, .75, bud_vase, (TEAL, CREAMY)[k], .15, 'geranium' if k else 'white', 3, .24); put_at(-.14, .04, .75, cup, (CREAMY, TEAL)[k])
                with at(.02, -.18, .75, .3): open_book((TEAL, ROSE)[k], .85) if k == 0 else book_pile(3, TONES)
                with at(-.02, .74, 0, .08): chair_(k)
        # a shared table in the middle
        with at(3.9, 3.05, 0, pi / 2):
            plank_table(1.7, .8, .75, HONEY, TIMBER, 4); [(put_at_turn(x, y, t, k)) for k, (x, y, t) in enumerate(((-.45, .74, .06), (.46, .74, -.08), (-.46, -.74, pi - .1), (.46, -.74, pi + .1)))]
            put_at(0, .05, .75, bouquet, CREAMY, ('geranium', 'white', 'fern', 'yellow'), 9, .2, .065, .24, .12); put_at(.52, .14, .75, book_pile, 3, TONES); put_at(-.35, -.2, .75, cup, TEAL)
            with at(-.56, .14, .75, .15): open_book(TERRA, .95)
        put_at(6.3, 1.75, 0, tall_plant, .2, .4, TERRA, 1.15, 9, .42); put_at(.5, .5, 0, tall_plant, .24, .46, TEAL, 1.5, 10, .5)
        with at(.42, 4.0 + 2.5, 0): pot(.2, .36, TERRA); bush('fern', .34, .55, 32, .4, .28)
        for y in (4.95, 5.5, 6.15): put_at(6.86, y, .62, pot, .07, .12, (TERRA, CREAMY, TEAL)[int(y * 2) % 3], False); put_at(6.86, y, .62, bush, ('leaf', 'fern')[int(y * 2) % 2], .12, .18, 14, .15, .1)
        for x in (1.75, 2.9, 4.0, 5.0): put_at(x, -.06, .62, pot, .07, .12, (TERRA, TEAL)[int(x) % 2], False); put_at(x, -.06, .62, bush, ('fern', 'leaf')[int(x) % 2], .12, .18, 14, .15, .1)
        for x, y, d, r in ((1.35, 5.3, .75, .25), (2.3, 5.3, .75, .25), (3.25, 5.3, .75, .25), (3.9, 2.65, .8, .27), (3.9, 3.55, .8, .27), (2.35, 1.2, .8, .22), (4.55, 1.2, .8, .22), (5.85, 5.6, .8, .22), (6.3, 3.15, .55, .2)):
            with at(x, y, 0): dome_lamp(H - .03, d, BRASS, r, .8)
        for a, b in (((.1, 1.5, H - .25), (W - .1, 4.1, H - .25)), ((.1, 4.4, H - .25), (W - .1, 1.9, H - .25)), ((.1, 4.5, H - .25), (W - .1, 6.5, H - .25))): lights(a, b, .22, 11)
        hang(1.0, 4.95, H - .05, .7, 'ivy', .8); hang(6.2, 4.55, H - .05, .7, 'fern'); hang(5.75, .6, H - .05, .7, 'ivy', .7); hang(3.15, .6, H - .05, .65, 'fern')
        # ---- the lane
        with seat(4):
            with at(8.35, 2.35, 0):
                round_table(.34, .7, HONEY, IRON_); put_at(-.08, .1, .7, cup, CREAMY); put_at(.14, .12, .7, bud_vase, TEAL, .13, 'geranium', 2, .22)
                with at(.02, -.12, .7, -pi / 2 + .1): open_book(MUST, .8)
            with at(7.75, 2.25, 0, pi / 2): crate_seat(0)
            with at(8.4, 3.1, 0, .1): crate_seat(1)
        with at(8.95, 2.55, 0, pi / 2): crate_seat(2)
        for y in (3.2, 3.95): put_at(7.6, y, 0, stool, .74, TIMBER, HONEY)
        with at(7.5, 5.7, 0, pi / 2 + .04, 1, .1): bicycle('#2f5f5c')
        for x, y, c in ((7.4, 1.72, TERRA), (7.45, 6.75, TEAL), (9.7, .6, TERRA), (9.75, 5.4, TERRA)):
            with at(x, y, 0): pot(.22, .38, c); bush(('fern', 'leaf')[int(y) % 2], .3, .5, 28, .34, .3, 'geranium', 8, .2)
        for y in (.15, 4.75): hang(7.95, y, 2.52, .5, 'fern', .5)
        for a, b in (((W + .4, -2.0, 3.05), (10.6, 1.2, 3.5)), ((W + .4, 2.0, 3.1), (10.6, .2, 3.5)), ((W + .4, 2.2, 3.1), (10.6, 5.2, 3.5)), ((W + .4, 6.4, 3.1), (10.6, 4.2, 3.5)), ((W + .4, 6.6, 3.1), (10.6, 8.6, 3.5))): lights(a, b, .22, 8, .026)
def put_at_turn(x, y, t, k):
    with at(x, y, 0, t): chair_(k)

ARRIVE = dict(eye=(6.0, .95, 1.62), look=(2.5, 4.7, 1.46), fov=66)
SEATS = [dict(id='arched-window', n=1, name='The arched window', kind='Window seating', note='A teal bench, an iron window, the whole lane going by at walking pace.', spot=(5.85, 5.65, 1.1), eye=(5.15, 5.45, 1.3), look=(7.4, 5.72, 1.36), fov=70),
         dict(id='serving-window', n=2, name='The serving window', kind='Study table', note='Front row for the queue. Everyone out there wants what you are already drinking.', spot=(6.3, 3.15, 1.3), eye=(5.8, 3.2, 1.46), look=(7.9, 3.05, 1.36), fov=70),
         dict(id='bookshelf-chair', n=3, name='The chair by the books', kind='Armchair', note='Somebody has underlined the good bits. Underline a few more.', spot=(1.0, 2.5, 1.0), eye=(1.15, 2.3, 1.26), look=(5.4, 4.5, 1.4), fov=70),
         dict(id='lane-crates', n=4, name='The crates in the lane', kind='Outdoor table', note='Bluestone underfoot, little lights overhead, a flat white on a wobbly table.', spot=(8.35, 2.35, 1.0), eye=(8.62, 1.2, 1.3), look=(8.35, 5.4, 1.3), fov=70)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(1.0, 5.9, 1.6), look=(5.8, 1.6, 1.4), fov=70), dict(eye=(9.2, 6.0, 1.6), look=(7.4, 1.8, 1.5), fov=70)]
