"""Riad Nour, Marrakech: a rose courtyard open to the sky, a tiled fountain in the middle, warm rooms behind scalloped arches on three sides. The plain door is south, the tea counter north, the long divan west, the lantern room east."""
from kit import *
W, D, H = 7.8, 7.8, 3.35
T_ = 6.1         # how high the upper storey goes
ROSE, DEEP, LACE, WOOD, DARK, TEAL, GREEN, SAND, GOLDEN, BRASS_, CLAY, RED, SAFFRON, PLUM, CREAMY, MAUVE = '#df9a8a', '#c47a6c', '#f2e8dd', '#a56a3c', '#6d4226', '#3f8f8a', '#2f7a66', '#e2b98a', '#e2ac62', '#b98d45', '#c0705a', '#b8474a', '#e09a45', '#8a4a6a', '#f0e2c6', '#8f7480'
SUN = dict(dir=(.50, .52, -.62), power=2.6, color='#ffe0b4', angle=3); SKY = ('#fbeadc', 1.0); FILL = 46; LAMPS = 15
BOUNDS = [(.4, 7.4, .4, 7.4), (-1.6, -.2, .8, 7.0), (8.0, 9.4, .8, 7.0), (2.0, 5.8, 7.4, 8.0)]
N_BIG = (2.05, 5.75, 0, 3.0); SIDE = [(.75, 3.35, 0, 2.95), (4.45, 7.05, 0, 2.95)]; UP = [(.8, 3.3, 3.62, 5.55), (4.5, 7.0, 3.62, 5.55)]
TILES = ('#3f8f8a', '#ece0c4', '#d9964a', '#2f6f74', '#7fb8a8')

def studded_door(w, h):
    """half of an old cedar door with brass studs and a carved star, hinge at x = 0"""
    box(w, .06, h, w / 2, 0, 0, WOOD, .008)
    for z, g in ((.1, h * .28), (.1 + h * .32, h * .28), (.1 + h * .64, h * .3)):
        box(w - .18, .03, g, w / 2, -.03, z, DARK, .012); box(w - .28, .03, g - .1, w / 2, -.042, z + .05, shade(WOOD, 1.12), .016)
        flat([[(w / 2 + .15 * (1 if k % 2 == 0 else .55) * math.cos(k * pi / 8), -.0585, z + g / 2 + .15 * (1 if k % 2 == 0 else .55) * math.sin(k * pi / 8)) for k in range(16)]], DARK); lathe([(0, 0), (.035, .004), (.02, .02), (0, .026)], w / 2, -.055, z + g / 2, BRASS_, 12)
    tube([(w - .1 + .05 * math.cos(a), -.06, 1.05 + .05 * math.sin(a)) for a in [k * pi / 6 for k in range(12)]], .009, BRASS_, closed=True, n=1)
def dado(u0, u1, h=.86):
    """painted stars along the foot of a wall, a green edge above"""
    with at((u0 + u1) / 2, -.012, .08): star_panel(u1 - u0, h - .08, CREAMY, (TEAL, SAFFRON))
    box(u1 - u0, .05, .05, (u0 + u1) / 2, -.018, h, GREEN, .01); box(u1 - u0, .04, .08, (u0 + u1) / 2, -.018, 0, GREEN, .008)
def column(x, y, h, c=LACE):
    """a slim white column with a carved head"""
    lathe([(0, 0), (.15, 0), (.15, .08), (.11, .13), (.085, .17), (.08, h * .5), (.075, h - .32), (.1, h - .3), (.095, h - .26), (.13, h - .1), (.15, h - .08), (.15, h), (0, h)], x, y, 0, c, 20)
def upper(u0, u1):
    """behind an upstairs arch: a shaded gallery, a glazed door, a wooden railing in front"""
    m = (u0 + u1) / 2; spindles(u0 - .12, u1 + .12, 3.62, .82, WOOD, -.1); box(u1 - u0 + .6, .34, .1, m, -.06, 3.5, LACE, .014)
    with at(m, 1.18, 3.62): box(1.05, .06, 1.62, 0, 0, 0, DARK, .01); [box(.42, .03, .92, s * .24, -.03, .62, '#7f9a98', .004) for s in (-1, 1)]; [box(.42, .03, .42, s * .24, -.035, .1, WOOD, .014) for s in (-1, 1)]; box(.03, .05, 1.0, 0, -.04, .58, DARK, .004); [box(.42, .04, .025, s * .24, -.04, 1.06, DARK, .004) for s in (-1, 1)]
def tea_glass(c='#c98a3c'):
    lathe([(0, 0), (.022, 0), (.026, .02), (.022, .045), (.03, .085), (.027, .085), (.02, .046), (0, .07)], 0, 0, 0, '#e8e2cc', 14); disc(.021, .002, 0, 0, .066, c, .0005, 12); tube([(.0285 * math.cos(a), .0285 * math.sin(a), .072) for a in [k * pi / 7 for k in range(14)]], .002, BRASS_, closed=True, n=1, res=4); STEAM.append([round(v, 3) for v in S['m'] @ Vector((0, 0, .1))])
def tray(r=.24, n=3):
    disc(r, .012, 0, 0, 0, BRASS_, .005, 36); tube([(r * math.cos(a), r * math.sin(a), .014) for a in [k * pi / 14 for k in range(28)]], .007, BRASS_, closed=True, n=1, res=6)
    with at(-.05, .06, .013): teapot('#c9c9c0', 1.25)
    for i in range(n):
        with at(.13 * math.cos(-1.9 + i * .75), .13 * math.sin(-1.9 + i * .75), .013): tea_glass()
def divan(L, c, cushions, n=None):
    """a low built-in seat, its back to +y"""
    n = n or round(L / .95)
    with put(layer='shell'): box(L, .86, .3, 0, 0, 0, SAND, .014); tube([(-L / 2, -.436, .27), (L / 2, -.436, .27)], .012, GREEN, n=1)
    for i in range(n): w = L / n; soft(w - .008, .84, .16, (i + .5) * w - L / 2, 0, .29, vary(c, .03), e=5, puff=.15)
    for u, k, s in cushions: cushion(k, u, .27, .46, s, rr(-.12, .12), -.26)

def build():
    away = lambda x, y: math.hypot(x - W / 2, y - D / 2) < 1.2
    zellige(-.3, W + .3, -.3, D + .3, .21, ('#3f8f8a', '#e6dcc2', '#d9a04e', '#2f6f74', '#7fb8a8'), 0, away)
    for r, c in ((1.5, GREEN), (1.9, SAFFRON)): tube([(W / 2 + r * math.cos(a), D / 2 + r * math.sin(a), .0) for a in [k * pi / 32 for k in range(64)]], .022, c, closed=True, n=1, res=6)
    # ---- the three arcades, with a storey above, and the lower wall by the street
    for side in 'we':
        with wall(side, W, D):
            slab(outline(-.3, D + .3, 0, T_), [cusped(a, b, .001, z1, 1.15) for a, b, _, z1 in SIDE] + [cusped(a, b, z, t, .95) for a, b, z, t in UP], .32, ROSE, up=0)
            for a, b, z, t in SIDE: lacework(a, b, 0, t, 1.15, LACE); cusp_trim(a, b, 0, t, 1.15, LACE, y=-.05)
            for a, b, z, t in UP: cusp_trim(a, b, z, t, .95, LACE, r=.05); upper(a, b)
            for a, b in ((.06, .5), (3.6, 4.2), (7.3, D - .06)): dado(a, b)
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, T_), [cusped(N_BIG[0], N_BIG[1], .001, N_BIG[3], 1.3, 9), cusped(.5, 1.35, .001, 2.45, .6, 5), cusped(6.45, 7.3, .001, 2.45, .6, 5)] + [cusped(a, b, z, t, .95) for a, b, z, t in UP], .32, ROSE, up=0)
        lacework(N_BIG[0], N_BIG[1], 0, N_BIG[3], 1.3, LACE, (.26, .28), 9); cusp_trim(N_BIG[0], N_BIG[1], 0, N_BIG[3], 1.3, LACE, 9, y=-.05)
        for a, b in ((.5, 1.35), (6.45, 7.3)):
            cusp_trim(a, b, 0, 2.45, .6, LACE, 5, box_=(.13, .06)); box(b - a + .2, .05, 2.6, (a + b) / 2, .3, 0, DARK, .004)
            with at(a, .22, 0): studded_door((b - a) / 2, 2.36)
            with at(b, .22, 0): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); studded_door((b - a) / 2, 2.36)
        for a, b, z, t in UP: cusp_trim(a, b, z, t, .95, LACE, r=.05); upper(a, b)
        for a, b in ((.03, .3), (1.55, 1.75), (6.05, 6.25), (7.5, W - .03)): dado(a, b)
    with wall('s', W, D):          # u = W - x
        slab(outline(-.3, W + .3, 0, 3.9), [cusped(3.1, 4.7, .001, 2.75, .85)], .32, ROSE, up=0); lacework(3.1, 4.7, 0, 2.75, .85, LACE, (.26, .28)); cusp_trim(3.1, 4.7, 0, 2.75, .85, LACE, y=-.05); box(1.9, .05, 3.0, 3.9, .3, 0, DARK, .004)
        with at(3.1, .2, 0): studded_door(.8, 2.66)
        with at(4.7, .2, 0): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); studded_door(.8, 2.66)
        dado(.06, 2.78); dado(5.02, W - .06)
        for u in (1.45, 6.35): cusp_trim(u - .42, u + .42, 1.25, 2.4, .5, LACE, 5, box_=(.12, .05)); slab_at(-.018, cusped(u - .41, u + .41, 1.26, 2.39, .49, 5)); [box(.7, .2, .03, u, -.08, z, WOOD, .005) for z in (1.27,)]
        with at(1.2, -.09, 1.3): vase(TEAL, .3, .09)
        with at(1.6, -.09, 1.3): jug(CLAY, .24, .08)
        with at(6.15, -.09, 1.3): jug(SAFFRON, .22, .075)
        with at(6.5, -.09, 1.3): vase(CLAY, .32, .09)
    # a green glazed roof runs along the top of the walls, a terracotta edge under it
    for side, L, z in (('n', W, T_), ('w', D, T_), ('e', D, T_), ('s', W, 3.9)):
        with wall(side, W, D):
            box(L + .6, .5, .07, L / 2, .06, z, CLAY, .014); box(L + .6, .1, .1, L / 2, -.05, z - .13, LACE, .02)
            for i in range(round(L / .17)): u = (i + .5) * .17; tube([(u, -.24, z + .08), (u, .3, z + .3)], .075, vary(GREEN, .1), n=1, res=8)
    # ---- behind the arches: golden rooms with wooden ceilings; galleries upstairs
    def room(x0, x1, y0, y1, open_, back=GOLDEN):
        box(x1 - x0, y1 - y0, .05, (x0 + x1) / 2, (y0 + y1) / 2, -.05, SAND, 0); z = 3.12
        for s, w in (('n', x1 - x0), ('s', x1 - x0), ('e', y1 - y0), ('w', y1 - y0)):
            if s == open_: continue
            with at(x0, y0, 0), wall(s, x1 - x0, y1 - y0):
                slab(outline(-.1, w + .1, 0, z), [], .08, back, up=.1); box(w, .03, .08, w / 2, -.012, 1.06, GREEN, .01)
                with at(w / 2, -.004, .02): star_panel(w - .02, 1.04, CREAMY, (TEAL, SAFFRON))
                if open_ != 's':      # brass trays and painted niches over the seats
                    n = max(1, round(w / 1.9))
                    for i in range(n):
                        u = (i + .5) * w / n
                        if i % 2 or n == 1: lozenge_tray(u, 1.85, .27)
                        else: slab_at(-.016, cusped(u - .3, u + .3, 1.4, 2.35, .42, 5)); cusp_trim(u - .31, u + .31, 1.4, 2.36, .42, LACE, 5, y=-.02); box(.7, .2, .035, u, -.09, 1.36, WOOD, .006); [put_at(u + q, -.1, 1.395, vase, k, h, .07) for q, k, h in ((-.14, TEAL, .26), (.12, CLAY, .2))]

            with at(x0, y0, 0), wall(s, x1 - x0, y1 - y0): box(w, .05, .1, w / 2, -.02, z - .12, LACE, .014)
        n = round(max(x1 - x0, y1 - y0) / .5); box(x1 - x0 + .1, y1 - y0 + .1, .04, (x0 + x1) / 2, (y0 + y1) / 2, z, shade(WOOD, .9), 0)
        for i in range(n):
            if x1 - x0 > y1 - y0: box(.1, y1 - y0, .12, x0 + (i + .5) * (x1 - x0) / n, (y0 + y1) / 2, z - .1, DARK, .012)
            else: box(x1 - x0, .1, .12, (x0 + x1) / 2, y0 + (i + .5) * (y1 - y0) / n, z - .1, DARK, .012)
    room(-2.35, -.32, .1, D - .1, 'e'); room(W + .32, W + 2.35, .1, D - .1, 'w'); room(1.5, 6.3, D + .32, D + 2.5, 's')
    for x, y, w, d in ((-.95, D / 2, 1.3, D + .4), (W + .95, D / 2, 1.3, D + .4), (W / 2, D + .95, W + .4, 1.3)): box(w, d, .06, x, y, 3.5, DEEP, .001); box(w, d, .05, x, y, 5.95, DEEP, .001)
    for side, L in (('w', D), ('e', D), ('n', W)):
        with wall(side, W, D): box(L + .4, .06, 2.6, L / 2, 1.25, 3.5, '#c98a80', .001); [box(.06, 1.0, 2.5, u, .8, 3.5, '#c98a80', .001) for u in (-.05, L / 2, L + .05)]
    GLASS.append([[-1.1, 1.8, 4.3], [-1.1, 2.2, 4.3], [-1.1, 2.2, 5.0], [-1.1, 1.8, 5.0]])
    # ---- furniture
    with put(layer='stuff'):
        with at(W / 2, D / 2, 0): put_shell(fountain, .95)
        with seat(1), at(1.85, 1.95, 0):        # rattan chairs beside the water, as you see them from the door
            round_table(.46, .72, WOOD, DARK, .035)
            for a, c in ((.35, RED), (2.5, TEAL), (4.4, RED)):
                with at(.8 * math.sin(a), .8 * math.cos(a), 0, -a): chair('#a8743c', c, 'splat')
            with at(-.06, .12, .72): tray(.21, 2)
            with at(.12, -.24, .72, .1): open_book(PLUM, .95)
            with at(.32, .02, .72, .4): book_pile(2, [TEAL, SAFFRON])
        with seat(2):                           # the long divan in the western arcade
            with at(-1.88, D / 2, 0, pi / 2): divan(6.6, '#c9605a', [(-3.0, SAFFRON, .5), (-2.55, CREAMY, .44), (-1.9, PLUM, .46), (-1.0, TEAL, .46), (-.55, SAFFRON, .42), (.2, CREAMY, .46), (.9, RED, .48), (1.35, TEAL, .42), (2.2, SAFFRON, .48), (2.65, CREAMY, .42), (3.05, PLUM, .48)], 7)
            for y in (2.0, 5.6):
                with at(-.98, y, 0): round_table(.36, .46, BRASS_, DARK, .03)
            with at(-1.0, 2.05, .46): tray(.2, 2)
            with at(-.9, 5.62, .46): tea_glass()
            with at(-1.08, 5.55, .46, .5): book_pile(3, [PLUM, TEAL, SAFFRON])
        with at(-.7, 3.9, 0): pouf(PLUM, SAFFRON)
        with seat(3):                           # the lantern room: floor seats round a low carved table
            with at(W + 1.88, D / 2 + .1, 0, -pi / 2): divan(6.4, '#d08a5a', [(-2.9, RED, .5), (-2.4, CREAMY, .44), (-1.4, TEAL, .48), (-.6, SAFFRON, .44), (.3, PLUM, .48), (.8, CREAMY, .42), (1.7, RED, .48), (2.3, TEAL, .44), (2.85, SAFFRON, .5)], 7)
            with at(W + .92, 4.65, 0): octagon_table(.4, .42)
            with at(W + .92, 4.65, .42): tray(.21, 3)
            for x, y, c, c2 in ((W + .95, 5.5, RED, SAFFRON), (W + .55, 3.98, TEAL, CREAMY), (W + 1.25, 3.88, SAFFRON, RED)):
                with at(x, y, 0): pouf(c, c2)
            with at(W + .9, 2.0, 0): octagon_table(.36, .42)
            with at(W + .85, 2.05, .42, .4): book_pile(3, [RED, TEAL, SAFFRON])
        for x, y0, c in ((-.95, 1.9, '#a8444a'), (-.95, 5.5, '#3f7f86'), (W + .95, 4.7, '#a8444a'), (W + .95, 1.9, '#3f7f86')):
            rug(1.15, 2.3, c, SAFFRON, x, y0); flat([[(x + .13 * math.cos(k * pi / 2), y0 + y + .2 * math.sin(k * pi / 2), .0195) for k in range(4)] for y in (-.6, 0, .6)], CREAMY)
        with at(3.9, D + 1.02, 0):              # the counter for tea and coffee
            with put(layer='shell'):
                box(3.5, .6, 1.0, 0, 0, 0, CREAMY, .012); box(3.72, .8, .07, 0, 0, 1.0, WOOD, .02)
                with at(0, -.305, .08): star_panel(3.46, .84, CREAMY, (TEAL, SAFFRON))
                box(3.56, .04, .07, 0, -.32, .93, GREEN, .01); box(3.56, .04, .08, 0, -.32, 0, GREEN, .01)
            with at(-1.05, .02, 1.07): pastry_case(1.1, .52, .48, DARK)
            with at(.08, .04, 1.07): espresso(BRASS_, TEAL)
            with at(.82, -.06, 1.07): tray(.24, 3)
            for i, (u, c) in enumerate(((1.25, SAFFRON), (1.45, RED), (1.62, TEAL))):
                with at(u, .1, 1.07): lathe([(0, 0), (.075, 0), (.085, .02), (.08, .03), (.05, .09), (.02, .16), (.008, .2), (0, .2)], 0, 0, 0, c, 20); lathe([(0, .2), (.012, .205), (0, .222)], 0, 0, 0, BRASS_, 8)
        for x in (2.9, 3.9, 4.9):
            with at(x, D + .32, 0, rr(-.3, .3)): stool(.7, WOOD, (RED, TEAL, SAFFRON)[int(x) % 3])
        with put(layer='shell'), at(1.5, D + 2.5, 0):      # the shelves behind: brass, clay and painted bowls
            for z in (1.35, 1.8, 2.25): box(3.9, .28, .035, 2.4, -.14, z, DARK, .006)
            for u in (.45, 1.75, 3.05, 4.35): box(.06, .28, 1.35, u, -.14, 1.1, DARK, .008)
            box(4.1, .4, .9, 2.4, -.2, 0, WOOD, .012); box(4.2, .46, .05, 2.4, -.22, .9, DARK, .014)
            for i in range(7): box(.46, .024, .6, .55 + i * .62, -.412, .16, shade(WOOD, 1.14), .014)
            for z, k in ((.95, 'jvj'), (1.385, 'jbvt'), (1.835, 'vjj'), (2.285, 'bjv')):
                for a in (.52, 1.82, 3.12):
                    with at(a, -.14, z), put(dens=.8): crockery(1.16, .18, k, (BRASS_, CLAY, TEAL, CREAMY, SAFFRON, '#c9c9c0'))
        # lanterns in every arch and room
        with wall('w', W, D):
            for u, d, s in ((2.05, .5, 1.25), (5.75, .5, 1.25)):
                with at(u, .16, 0): brass_lantern(2.95, d, s, .9)
        with wall('e', W, D):
            for u, d, s in ((2.05, .5, 1.25), (5.75, .5, 1.25)):
                with at(u, .16, 0): brass_lantern(2.95, d, s, .9)
        for x, y, d, s in ((-1.35, 3.9, .9, 1.1), (-1.3, .9, .8, .95), (-1.3, 6.9, .8, .95), (W + 1.3, 4.5, .8, 1.25), (W + 1.45, 3.2, .7, 1.0), (W + 1.35, 6.3, .7, 1.05), (W + 1.35, 1.5, .85, 1.1), (2.75, D + 1.0, .75, 1.1), (3.9, D + 1.0, .72, 1.15), (5.05, D + 1.0, .75, 1.1)):
            with at(x, y, 0): brass_lantern(3.08, d, s, .95)
        with wall('n', W, D):
            for u in (2.05, 5.75):
                with at(u, .6, 0): brass_lantern(5.9, .55, 1.2, .5)
        for x, y in ((1.55, 7.35), (6.25, 7.35), (2.85, .32), (4.95, .32)):
            with at(x, y, 0): storm_lantern(.42, BRASS_)
        for x, y, c, c2 in ((6.1, 1.75, RED, SAFFRON), (6.75, 2.35, PLUM, CREAMY)):
            with at(x, y, 0): pouf(c, c2, .3, .36)
        with at(6.75, 1.5, 0): octagon_table(.32, .4)
        with at(6.75, 1.5, .4): tea_glass()
        # ---- palms, an orange-blossom tree, bougainvillea from the balconies
        def palm(x, y, h, n, c, r=.24, ph=.5):
            with at(x, y, 0):
                amphora_pot(r, ph, c)
                for i in range(n): a = i * 2.4; e = .18 + .55 * (i / n); sprig('palm', (.05 * math.cos(a), .05 * math.sin(a), ph * .92), (math.cos(a) * e, math.sin(a) * e, 1), h * rr(.75, 1.05), rr(.85, 1.05), .5)
        palm(7.25, 7.2, 1.9, 9, CLAY, .28, .62); palm(.5, 7.2, 1.6, 8, TEAL, .24, .5); palm(7.3, .5, 1.7, 8, TEAL, .24, .5); palm(7.35, 3.9, 1.15, 7, CLAY, .19, .38); palm(-2.0, .4, 1.3, 7, CLAY, .19, .38); palm(W + 2.0, 7.35, 1.3, 7, CLAY, .19, .38)
        with at(.55, .55, 0):
            amphora_pot(.26, .55, CLAY); tube([(0, 0, .45), (.03, .02, 1.1), (-.03, .05, 1.7)], [.04, .032, .02], '#7a5a48')
            for p in ((.35, .1, 2.1), (-.2, .35, 2.2), (.1, -.25, 2.05)): tube([(0, .02, 1.2), (p[0] * .5, p[1] * .5, 1.7), p], [.024, .016, .008], '#7a5a48', res=6)
            for i in range(34): d = Vector((rr(-1, 1), rr(-1, 1), rr(-.6, .8))); sprig('orange', (d.x * .5 + .1, d.y * .5 + .1, 1.95 + d.z * .5), (d.x, d.y, d.z + .5), rr(.32, .46), rr(.9, 1.05), .5)
        for x, y in ((.42, 3.9), (1.62, 7.45), (6.18, 7.45)): pass
        with at(.42, 3.9, 0): pot(.19, .38, CLAY); bush('leaf', .26, .6, 32, .26, .3)
        with wall('n', W, D): trail([(3.55, -.1, 6.0), (3.8, -.12, 5.4), (3.95, -.12, 4.7), (3.8, -.12, 4.1)], 'bloom', .045, .34, .16); trail([(3.8, -.12, 6.0), (4.5, -.16, 5.95), (5.6, -.16, 6.02), (7.0, -.16, 5.95)], 'bloom', .05, .34, .13)
        with wall('w', W, D): trail([(3.75, -.12, 6.0), (3.85, -.14, 5.2), (3.95, -.12, 4.5)], 'bloom', .05, .34, .15)
        with wall('e', W, D): trail([(.4, -.12, 6.0), (.2, -.14, 5.0), (.3, -.12, 4.0), (.2, -.12, 3.4)], 'bloom', .042, .36, .17); trail([(.4, -.14, 6.0), (1.6, -.16, 5.95), (2.8, -.16, 6.0), (4.0, -.14, 5.7)], 'bloom', .05, .34, .13)
        with wall('s', W, D): trail([(.1, -.1, 3.95), (1.4, -.14, 3.9), (2.6, -.14, 3.98)], 'bloom', .045, .34, .14); trail([(5.4, -.12, 3.95), (6.6, -.14, 3.9), (7.7, -.14, 3.98)], 'ivy', .04, .22, .1)
        for side in 'we':
            with wall(side, W, D):
                for u in (1.2, 2.9, 5.0, 6.6):
                    with at(u, .16, 3.62): pot(.09, .15, CLAY, False); bush('fern', .16, .3, 14, .24, .12)
def slab_at(y, P):
    with at(0, y, 0): slab(P, [], .01, DEEP, up=0)
def put_at(x, y, z, f, *a):
    with at(x, y, z): f(*a)
def lozenge_tray(u, z, r):
    """a round engraved brass tray on the wall"""
    ring = lambda q, n=28: [(u + q * math.cos(k * 2 * pi / n), -.026, z + q * math.sin(k * 2 * pi / n)) for k in range(n)]
    with at(u, 0, z, 0, 1, pi / 2): lathe([(0, 0), (r, .004), (r, .02), (r * .94, .026), (0, .022)], 0, 0, 0, BRASS_, 36)
    [tube(ring(q), .006, shade(BRASS_, .7), closed=True, n=1, res=5) for q in (r * .9, r * .5)]; flat([[(u + r * (.8 if k % 2 == 0 else .58) * math.cos(k * pi / 12), -.03, z + r * (.8 if k % 2 == 0 else .58) * math.sin(k * pi / 12)) for k in range(24)]], shade(BRASS_, .78)); flat([[(u + r * (.42 if k % 2 == 0 else .2) * math.cos(k * pi / 8), -.032, z + r * (.42 if k % 2 == 0 else .2) * math.sin(k * pi / 8)) for k in range(16)]], SAFFRON)
def put_shell(f, *a):
    with put(layer='shell'): f(*a)
def octagon_table(r, h):
    """a low carved wooden table with eight sides, little arches at its foot"""
    lathe([(0, h - .03), (r, h - .03), (r + .01, h - .015), (r, h), (0, h)], 0, 0, 0, WOOD, 8, smooth=False); flat([[(r * .55 * (1 if k % 2 == 0 else .55) * math.cos(k * pi / 8), r * .55 * (1 if k % 2 == 0 else .55) * math.sin(k * pi / 8), h + .001) for k in range(16)]], CREAMY)
    q = r * .84; w = 2 * q * math.sin(pi / 8)
    for i in range(8):
        a = i * pi / 4 + pi / 8
        with at(q * math.cos(pi / 8) * math.cos(a), q * math.cos(pi / 8) * math.sin(a), 0, a + pi / 2): slab(outline(-w / 2, w / 2, 0, h - .03), [cusped(-w * .32, w * .32, .001, h * .7, h * .3, 5)], .02, shade(WOOD, .86), up=0); five_petals(.03, CREAMY, -.002, 0, h * .8, th=.002)
def amphora_pot(r, h, c):
    lathe([(0, 0), (r * .55, 0), (r * .6, .02), (r * .95, h * .4), (r, h * .58), (r * .82, h * .82), (r * .72, h * .9), (r * .86, h * .97), (r * .84, h), (r * .7, h), (r * .66, h * .92), (0, h * .9)], 0, 0, 0, c, 28)
    tube([(r * .985 * math.cos(a), r * .985 * math.sin(a), h * .66) for a in [k * pi / 12 for k in range(24)]], .008, shade(c, 1.2), closed=True, n=1, res=5)

ARRIVE = dict(eye=(5.35, .75, 1.64), look=(3.3, 5.6, 1.72), fov=66)
SEATS = [dict(id='fountain-table', n=1, name='The table by the fountain', kind='Outdoor seating', note='Water, birds, and mint tea poured from a great height.', spot=(1.85, 1.95, 1.1), eye=(1.35, 1.15, 1.34), look=(4.3, 5.3, 1.5), fov=66),
         dict(id='long-divan', n=2, name='The long divan', kind='Sofa corner', note='In the shade, with the whole courtyard to look at.', spot=(-1.7, 2.2, 1.0), eye=(-1.35, 1.45, 1.24), look=(3.2, 3.3, 1.45), fov=66),
         dict(id='lantern-room', n=3, name='The lantern room', kind='Reading corner', note='Low seats and warm brass light. Shoes off, if you like.', spot=(8.85, 5.2, .95), eye=(9.35, 6.3, 1.2), look=(8.05, 2.6, 1.2), fov=66),
         dict(id='tea-counter', n=4, name='The tea counter', kind='Study table', note='Shelves of brass and clay, and someone who remembers your sugar.', spot=(3.9, 8.1, 1.25), eye=(2.75, 7.5, 1.46), look=(4.2, 9.9, 1.3), fov=66)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(1.2, 6.8, 1.6), look=(6.2, 1.2, 1.8), fov=70), dict(eye=(3.9, 1.6, 1.5), look=(3.9, 6.0, 3.2), fov=80)]
