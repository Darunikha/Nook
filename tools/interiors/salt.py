"""Salt Light, Sydney: cream boards between sandstone corners, on a timber deck over the harbour. The sea-green door is at the north end of the east side, as on the front; big windows look south and east over the water; the counter and its bread shelves stand on the west."""
from kit import *
W, D, H = 7.8, 6.6, 3.05
CREAMY, WHITE, SEA, DEEP, BLUE, NAVY, SAND_, WOOD, HONEY, PALE, TERRA, LILY, FLOOR, ROPE = '#f4ead6', '#fbf7ec', '#8fbcae', '#5f998c', '#5b8fb8', '#3b5f82', '#cf9f66', '#a8743f', '#d2a468', '#e3c08c', '#c8774a', '#ea9a86', '#cf9f6c', '#cbb089'
SUN = dict(dir=(-.55, .5, -.6), power=3.5, color='#fff0d4', angle=3); SKY = ('#e6f0f7', 1.45); FILL = 150; LAMPS = 7
BOUNDS = [(.9, 7.1, .7, 5.9), (8.4, 10.4, -1.2, 6.0)]
E_DOOR = (.75, 1.65, 0, 2.25); E_WIN = [(2.15, 3.95, .72, 2.35), (4.35, 6.05, .72, 2.35)]; S_WIN = [(.7, 2.75, .98, 2.35), (3.3, 5.35, .98, 2.35)]
BOOKS_ = ['#3b5f82', '#8fbcae', '#e3c08c', '#ea9a86', '#5b8fb8', '#f4ead6', '#cf9f66', '#7d8f96']
def put_at(x, y, z, f, *a, **k):
    with at(x, y, z): f(*a, **k)
def big(a, b, z, t, n):
    """a wide shop window in a sea-green frame on a timber sill"""
    window(a, b, z, t, SEA, n, 1, depth=.24, sill=False, trim=0, bar=.05)
    for u in (a - .06, b + .06): box(.13, .06, t - z + .12, u, -.02, z - .05, SEA, .012)
    box(b - a + .42, .08, .15, (a + b) / 2, -.025, t, SEA, .014); box(b - a + .36, .46, .07, (a + b) / 2, -.0, z - .07, HONEY, .016)
def sea_door(w, h):
    """panels below, one tall pane above, hinge at x = 0"""
    box(w, .05, .9, w / 2, 0, 0, SEA, .008); [box(w - .26, .02, .58, w / 2, s * .03, .16, DEEP, .014) for s in (-1, 1)]
    for u in (.055, w - .055): box(.11, .05, h - .9, u, 0, .9, SEA, .006)
    box(w, .05, .11, w / 2, 0, h - .11, SEA, .006)
    for s in (-1, 1): lathe([(0, 0), (.024, .004), (.024, .03), (0, .045)], w - .06, s * .05, 1.05, BRASS, 12)
def quoins(u, z1, y=0, side=1):
    """sandstone blocks up a corner, long and short by turns"""
    z = 0; i = 0
    while z < z1 - .05: h = min(.31, z1 - z); w = (.52, .34)[i % 2]; box(w - .01, .07, h - .012, u + side * w / 2, y - .02, z, vary(SAND_, .1), .016, wob=.006); z += h; i += 1
def rattan(k=0): chair('#c9935a', (None, BLUE, SEA, CREAMY)[k % 4], ('loop', 'bars')[k % 2])
def boat(w=.62, h=.5, k=0):
    """a small framed watercolour of a sail"""
    frame(w, h, HONEY, WHITE); flat([[(-w * .38, -.0155, h * .14), (w * .38, -.0155, h * .14), (w * .38, -.0155, h * .44), (-w * .38, -.0155, h * .44)]], BLUE if k % 2 else SEA); x = (-.08, .1, 0)[k % 3] * w
    flat([[(x, -.0165, h * .42), (x + w * .2, -.0165, h * .42), (x, -.0165, h * .84)], [(x - w * .02, -.0165, h * .42), (x - w * .02, -.0165, h * .76), (x - w * .16, -.0165, h * .42)]], '#dfe8ea'); flat([[(x - w * .18, -.0165, h * .39), (x - w * .11, -.0165, h * .31), (x + w * .14, -.0165, h * .31), (x + w * .22, -.0165, h * .39)]], (LILY, NAVY, TERRA)[k % 3])
def lilies(r=.24, h=.42, c=TERRA, n=6, size=.6):
    pot(r, h, c); bush('leaf', r * 1.2, size * .8, 18, .24, h * .8); [sprig('lily' if i % 3 else 'whitebou', (r * .6 * (i / n) * math.cos(i * 2.4), r * .6 * (i / n) * math.sin(i * 2.4), h * .9), (math.cos(i * 2.4) * .35, math.sin(i * 2.4) * .35, 1), size * rr(.85, 1.1), rr(.94, 1.05), .5) for i in range(n)]
def gum_vase(c=WHITE, h=.24, n=6, size=.42): vase(c, h, .07); [sprig('gum', (0, 0, h * .85), (.5 * math.cos(i * 2.4), .5 * math.sin(i * 2.4), 1), size * rr(.8, 1.1), rr(.95, 1.1), .5) for i in range(n)]

def build():
    planks(W, D, FLOOR, .16, 1.9, 'y', tone=.08); box(W, D, .02, W / 2, D / 2, -.055, '#7a5a3c', 0)
    hole = lambda q: (q[0], q[1], q[2], q[3])
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(*q) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3])], .3, CREAMY); laps(0, D, .7, H, CREAMY, [hole(q) for q in E_WIN] + [hole(E_DOOR)], h=.15, tone=.02)
        for a, b in ((0, .68), (1.72, D)): panelling(a, b, .66, SEA)
        big(*E_WIN[0], 2); big(*E_WIN[1], 2); a, b, _, t = E_DOOR
        for u in (a - .05, b + .05): box(.12, .36, t, u, .1, 0, SEA, .012)
        box(b - a + .34, .36, .15, (a + b) / 2, .1, t, SEA, .014); box(b - a, .36, .04, (a + b) / 2, .14, -.035, WOOD, .006)
        with at(a + .02, .3, .01, pi - 1.5): sea_door(b - a - .04, t - .03)
        quoins(D, H, -.02, -1)
        for u in (1.92, 4.15): put_at(u, -.03, 1.72, sconce, BRASS, .5)
    with wall('s', W, D):          # u = W - x
        slab(outline(-.3, W + .3, 0, H), [outline(*q) for q in S_WIN], .3, CREAMY); laps(0, W, .7, H, CREAMY, [hole(q) for q in S_WIN], h=.15, tone=.02); panelling(0, W, .66, SEA); big(*S_WIN[0], 3); big(*S_WIN[1], 3); quoins(0, H, -.02, 1)
        put_at(3.02, -.03, 1.75, sconce, BRASS, .5)
        for u, z_, k in ((6.15, 1.45, 0), (6.9, 1.35, 1), (6.9, 1.95, 2), (6.15, 2.02, 1)): put_at(u, -.03, z_, boat, .56, .44, k)
    with wall('n', W, D):          # the long soft bench, sails in frames, a board against the wall
        slab(outline(-.3, W + .3, 0, H), [], .2, CREAMY); laps(0, W, .7, H, CREAMY, h=.15, tone=.02); panelling(0, W, .66, SEA)
        for u, z_, w, h, k in ((3.0, 1.42, .62, .5, 0), (3.85, 1.36, .78, .62, 1), (4.7, 1.42, .62, .5, 2), (3.42, 2.12, .56, .44, 1), (4.28, 2.12, .56, .44, 0), (5.45, 1.5, .5, .6, 1)): put_at(u, -.03, z_, boat, w, h, k)
        with at(6.3, -.3, .0, 0, 1, -.11): surfboard(2.2, .5, WHITE, BLUE)
        put_at(1.95, -.03, 1.15, chalkboard, .8, 1.3, HONEY, '#3f4f58')
    with wall('w', W, D):          # u = y: bread shelves between two sandstone piers
        slab(outline(-.3, D + .3, 0, H), [], .2, CREAMY); laps(0, D, 0, H, CREAMY, h=.15, tone=.02)
        quoins(.02, H, -.02, 1); quoins(D - .02, H, -.02, -1)
        box(3.9, .44, .88, 2.95, -.22, 0, SEA, .012); box(4.0, .5, .05, 2.95, -.25, .88, HONEY, .014)
        for i in range(6): u = 1.0 + (i + .5) * 3.9 / 6; box(.54, .024, .64, u, -.45, .13, DEEP, .014); lathe([(0, 0), (.013, .004), (.013, .02), (0, .028)], u + .2, -.465, .5, BRASS, 10)
        glazed(1.0, 4.9, .94, 1.3, WHITE, .12)
        for z in (1.42, 1.85, 2.27): put_at(2.95, 0, z, shelf, 3.6, .28, HONEY, .04)
        for z, n in ((1.42, 7), (1.85, 6)):
            for i in range(n): loaf(1.35 + i * .27, -.15, z, rr(.2, .25), rr(.05, .065), vary('#c98a48', .1), rr(-.25, .25) + pi / 2 * (i % 3 == 0))
        with at(3.4, -.15, 1.42), put(dens=.8): crockery(1.25, .18, 'jcb', (WHITE, SEA, BLUE, PALE, '#dfe6e2'))
        with at(3.2, -.15, 1.85), put(dens=.8): crockery(1.45, .18, 'vjc', (WHITE, SEA, BLUE, PALE, LILY))
        with at(1.25, -.15, 2.27), put(dens=.8): crockery(3.4, .18, 'jjv', (WHITE, SEA, BLUE, PALE, NAVY))
        put_at(5.6, -.03, 1.35, frame, .5, .64, HONEY, WHITE, BLUE)
    # ---- white boards on pale beams
    with at(0, 0, H + .02), put(dens=.99): planks(W, D, '#f2e3c6', .18, 2.2, 'x', z=.06, tone=.04)
    box(W + .5, D + .5, .03, W / 2, D / 2, H + .1, '#efe0c8', 0)
    for i in range(6): box(.15, D + .1, .2, .65 + i * 1.3, D / 2, H - .18, vary(PALE, .04), .014, wob=.004)
    for y in (.05, D - .05): box(W, .1, .2, W / 2, y, H - .2, PALE, .012)
    # ---- outside: the deck round two sides, its white railing, the blue striped awning on posts with iron lace
    X1, Y1 = W + 3.0, -2.3
    box(2.75, 10.0, .03, W + 1.65, 2.6, -.08, '#7a5a3c', 0); box(W + 1.6, 2.1, .03, W / 2 - .5, -1.3, -.08, '#7a5a3c', 0)
    with at(W + .3, Y1, -.01): planks(2.75, 10.0, '#c08a58', .17, 1.9, 'y', tone=.1)
    with at(-1.3, Y1, -.01): planks(W + 1.6, 2.0, '#c08a58', .17, 1.9, 'y', tone=.1)
    for side_, holes, L in (('e', E_WIN + [E_DOOR], D), ('s', S_WIN, W)):
        with wall(side_, W, D), at(0, .3, 0, pi):
            [box(2.0, .03, 3.5, u, .02, 0, WHITE, .002) for u in (-L - 1.0, 1.0)] if side_ == 'e' else None
            laps(-L - (1.9 if side_ == 'e' else .3), 1.9 if side_ == 'e' else .3, .66, 3.5, WHITE, [(-q[1], -q[0], q[2], q[3]) for q in holes], h=.16, tone=.02)
            for q in holes: a, b, z, t = -q[1], -q[0], q[2], q[3]; [box(.13, .05, t - z + .1, u, -.03, z - .05, SEA, .012) for u in (a - .06, b + .06)]; box(b - a + .36, .06, .14, (a + b) / 2, -.03, t, SEA, .014); z and box(b - a + .34, .16, .08, (a + b) / 2, -.07, z - .08, SAND_, .014)
            quoins(-L - .3 if side_ == 'e' else .3, 3.5, -.02, 1 if side_ == 'e' else -1)
            if side_ == 's': panelling(-L, 0, .62, SEA)
            else: panelling(-L, -1.75, .62, SEA); panelling(-.68, 0, .62, SEA)
    with wall('e', W, D): striped_awning(-1.0, D + 2.2, 3.1, 1.95, .55, (BLUE, WHITE), y=.3, lip=.2)
    with wall('s', W, D): striped_awning(-2.2, W + .8, 3.1, 1.55, .5, (BLUE, WHITE), y=.3, lip=.2)
    for y in (-1.75, .9, 3.4, 5.9):
        box(.1, .1, 2.5, W + 2.2, y, 0, WHITE, .014); [put_at(W + 2.2, y + s * .05, 2.46, lambda s=s: None) for s in (-1, 1)]
        for s in (-1, 1):
            with at(W + 2.2, y + s * .05, 2.47, s * pi / 2): lace_bracket(.44, WHITE)
    for x in (.6, 3.2, 5.8):
        box(.1, .1, 2.52, x, -1.78, 0, WHITE, .014)
        for s, t in ((-1, pi), (1, 0)):
            with at(x + s * .05, -1.78, 2.5, t): lace_bracket(.44, WHITE)
    with at(W + 2.2, 0, 2.5, pi / 2): lace_fringe(-1.75, 7.4, WHITE)
    with at(0, -1.78, 2.52): lace_fringe(-.4, W + 2.1, WHITE)
    with at(X1, 0, 0, pi / 2):
        for a, b in ((-2.25, .4), (.4, 2.9), (2.9, 5.4), (5.4, 7.55)): white_rail(a, b, .98, WHITE)
    with at(0, -2.22, 0):
        for a, b in ((-1.2, 1.5), (1.5, 4.5), (4.5, 7.5), (7.5, X1)): white_rail(a, b, .98, WHITE)
    # ---- furniture
    with put(layer='stuff'):
        with at(1.5, 2.95, 0, pi / 2):      # the counter, faced in sea-green panels, looking at the water
            with put(layer='shell'):
                box(3.3, .6, .98, 0, 0, 0, SEA, .012); box(3.52, .82, .08, 0, 0, .98, HONEY, .026); box(3.34, .64, .1, 0, 0, 0, DEEP, .012)
                for i in range(5): box(.56, .03, .7, (i - 2) * .64, -.305, .18, CREAMY, .016); box(.42, .03, .54, (i - 2) * .64, -.315, .26, WHITE, .014)
                for s in (-1, 1): box(.03, .46, .7, s * 1.655, 0, .18, CREAMY, .014)
            with at(-.95, .02, 1.06): pastry_case(1.2, .56, .5, '#8a6a48')
            with at(.2, .05, 1.06): espresso('#a9a69c', HONEY)
            with at(.84, .0, 1.06): cake_dome('#e0b45c')
            put_at(1.38, .04, 1.06, gum_vase, BLUE, .22, 6, .36)
            for u in (.55, 1.06): put_at(u, -.26, 1.06, cup, WHITE)
        for y in (2.35, 3.15, 3.95): put_at(2.3, y, 0, stool, .7, HONEY, BLUE)
        for y, h, c in ((1.2, .24, WHITE), (1.45, .18, SEA), (4.65, .22, PALE)): put_at(.26, y, .93, jar, c, h, .075)
        # the harbour table, at the big east window
        with seat(1), at(6.72, 3.45, 0):
            round_table(.45, .75, PALE, IRON)
            with at(-.72, .05, 0, pi / 2 + .05): rattan(1)
            with at(-.02, -.74, 0, pi - .05): rattan(2)
            with at(.12, .2, .75): bud_vase(WHITE, .16, 'lily', 2, .26)
            with at(-.12, .16, .75): cup(SEA)
            with at(-.02, -.16, .75, -pi / 2 + .1): open_book(BLUE, .9)
        # the long bar under the south windows
        with seat(2):
            with at(4.9, .36, 0): box(4.5, .5, .055, 0, 0, .97, PALE, .018, wob=.004); [log((u, .18, 0), (u, .18, .97), .028, HONEY) for u in (-2.1, -.7, .7, 2.1)]
            for x, k in ((3.3, 0), (4.3, 1), (5.3, 2), (6.3, 1)): put_at(x, .92, 0, stool, .7, HONEY, (BLUE, WHITE, SEA)[k])
            with at(5.2, .44, 1.025, pi + .06): open_book(NAVY, 1)
            put_at(4.75, .38, 1.025, cup, WHITE); put_at(5.72, .32, 1.025, book_pile, 4, BOOKS_)
            with at(6.3, .3, 1.025): pot(.08, .13, TERRA, False); bush('fern', .12, .16, 12, .17, .1)
            with at(3.5, .3, 1.025): bud_vase(BLUE, .16, 'gum', 3, .3)
        # the bench along the north wall
        with seat(3), at(4.05, D - .36, 0):
            with put(layer='shell'): box(3.3, .64, .42, 0, 0, 0, SEA, .014); box(3.36, .7, .045, 0, -.01, .4, HONEY, .014); [box(.56, .016, .26, (i - 2) * .64, -.325, .08, CREAMY, .01) for i in range(5)]
            for i in range(3): soft(1.08, .6, .14, (i - 1) * 1.09, -.01, .43, vary('#f0e6d0', .02), e=5, puff=.15)
            for u, c, s in ((-1.42, BLUE, .44), (-.98, WHITE, .4), (-.54, SEA, .4), (.5, NAVY, .42), (.96, ROPE, .38), (1.42, BLUE, .44)): cushion(c, u, .17, .57, s, rr(-.12, .12), -.28)
        with at(3.5, 5.35, 0): round_table(.42, .7, PALE, IRON)
        with at(3.56, 5.48, .7): gum_vase(WHITE, .18, 4, .28)
        with at(3.3, 5.3, .7): cup(BLUE)
        with at(3.68, 5.24, .7, .4): book_pile(2, BOOKS_)
        with at(4.9, 5.35, 0): round_table(.4, .7, PALE, IRON); put_at(.05, .05, .7, bud_vase, SEA, .15, 'lily', 2, .24)
        with at(3.42, 4.62, 0, pi): rattan(0)
        with at(4.95, 4.62, 0, pi + .12): rattan(1)
        # a table to share in the middle
        rug(2.5, 1.9, BLUE, WHITE, 4.5, 2.75); [box(2.06, .05, .004, 4.5, 2.75 - .66 + i * .22, .0145, WHITE, .001) for i in range(7)]
        with at(4.5, 2.75, 0):
            plank_table(1.5, .82, .75, PALE, HONEY, 5)
            for x, y, t, k in ((-.4, .74, .06, 1), (.42, .74, -.08, 2), (-.42, -.74, pi - .1, 2), (.4, -.74, pi + .1, 1)):
                with at(x, y, 0, t): rattan(k)
            with at(0, .05, .75): bouquet(WHITE, ('lily', 'whitebou'), 7, .22, .07, .26, .1, 'gum')
            with at(.48, -.1, .75, .2): open_book(SEA, .9)
            put_at(-.45, .12, .75, cup, BLUE)
        put_at(7.25, 6.1, 0, tall_plant, .2, .4, WHITE, 1.25, 8, .5) if 0 else None
        put_at(2.0, 6.1, 0, tall_plant, .23, .44, TERRA, 1.4, 9, .5); put_at(.55, 5.9, 0, tall_plant, .2, .4, WHITE, 1.2, 8, .5); put_at(7.35, 1.5, 0, tall_plant, .18, .36, BLUE, 1.0, 7, .5)
        with at(6.95, 6.2, 0): basket(.2, .28)
        for y in (.75, 2.3): put_at(W + .04, y, .72, pot, .08, .13, (TERRA, WHITE)[int(y) % 2], False); put_at(W + .04, y, .72, bush, 'fern', .12, .16, 12, .17, .1)
        for x, y, z, d, s in ((3.8, 2.75, 3.0, .75, .27), (5.2, 2.75, 3.0, .75, .27), (1.55, 2.2, 3.0, .7, .2), (1.55, 3.7, 3.0, .7, .2), (6.7, 3.3, 3.0, .68, .22)):
            with at(x, y, 0): dome_lamp(z, d, NAVY, s, 1.0)
        for x in (3.5, 4.9):
            with at(x, 5.4, 0): woven(3.0, .72, .24, .2, '#cf9f5c', 1.0)
        for x, y, L in ((2.6, 4.9, .6), (5.85, 5.3, .6), (6.9, .5, .5)):
            with at(x, y, 2.4): lathe([(0, 0), (.09, .01), (.15, .1), (.16, .17), (.14, .17), (0, .13)], 0, 0, 0, WHITE, 24); [tube([(.15 * math.cos(a), .15 * math.sin(a), .17), (0, 0, .5)], .005, ROPE, n=1, res=5) for a in (.3, 2.4, 4.5)]; bush('ivy', .24, .24, 30, .18, .14); [trail([(.11 * math.cos(a), .11 * math.sin(a), .16), (.21 * math.cos(a), .21 * math.sin(a), .0), (.2 * math.cos(a), .2 * math.sin(a), -rr(.7, 1) * L)], 'ivy', .045, .15, .035) for a in [i * 2 * pi / 5 for i in range(5)]]
        # ---- the deck
        with seat(4), at(9.6, 2.3, 0):
            round_table(.46, .76, WHITE, IRON)
            with at(-.74, .0, 0, pi / 2): rattan(0)
            with at(.0, .76, 0, .05): rattan(0)
            with at(.14, .16, .76): bud_vase(BLUE, .15, 'lily', 2, .26)
            with at(-.1, .2, .76): lathe([(0, 0), (.032, 0), (.038, .12), (.034, .12), (.03, .01), (0, .01)], 0, 0, 0, '#7a4a2c', 18); disc(.03, .004, 0, 0, .1, '#5a3420')
            with at(-.02, -.14, .76, -pi / 2 + .1): open_book(SEA, .9)
        for x, y in ((9.5, 5.2), (9.3, -.9), (4.2, -1.2)):
            with at(x, y, 0):
                round_table(.42, .76, WHITE, IRON); put_at(.05, .05, .76, bud_vase, WHITE, .14, 'gum', 3, .26)
                for dx, dy, t in ((-.62, .3, 1.1), (.6, -.35, -2.1)):
                    with at(dx, dy, 0, t): rattan(0)
        for x, y, s in ((8.45, 2.45, .6), (10.45, .55, .55), (10.45, 4.1, .55), (8.45, 6.3, .6), (8.5, -.1, .6), (6.6, -.65, .6), (1.5, -.65, .6)): put_at(x, y, 0, lilies, .24, .42, TERRA, 6, s)

ARRIVE = dict(eye=(7.05, 5.35, 1.62), look=(3.9, 1.6, 1.42), fov=66)
SEATS = [dict(id='harbour-window', n=1, name='The harbour window', kind='Window seating', note='The bridge on one side, the sails on the other, your coffee in between.', spot=(6.72, 3.45, 1.1), eye=(5.95, 3.55, 1.32), look=(8.0, 3.2, 1.2), fov=68),
         dict(id='window-bar', n=2, name='The window bar', kind='Study table', note='A long plank, a row of stools and nothing in front of you but water.', spot=(5.2, .6, 1.3), eye=(5.25, 1.15, 1.5), look=(5.0, -1.0, 1.3), fov=70),
         dict(id='striped-cushions', n=3, name='The bench with blue cushions', kind='Reading corner', note='Out of the breeze, in the light. The ceiling ripples a little when a ferry goes by.', spot=(4.05, 6.1, 1.0), eye=(4.1, 5.85, 1.26), look=(5.3, 1.5, 1.24), fov=70),
         dict(id='deck-table', n=4, name='The table on the deck', kind='Outdoor table', note='Salt on the railing, stripes overhead, rigging tapping somewhere. Deadlines cannot swim.', spot=(9.6, 2.3, 1.1), eye=(8.8, 2.15, 1.32), look=(12.0, 2.5, 1.28), fov=68)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(1.0, 5.3, 1.6), look=(6.4, 1.8, 1.4), fov=70), dict(eye=(10.4, 5.6, 1.7), look=(7.8, 1.6, 1.6), fov=70)]
