"""La Jacaranda, Mexico City: cobalt walls over painted tiles, a neighbourhood café with its door open. The carved door is south near the corner, the grilled windows and the pavement under the jacaranda are east."""
from kit import *
W, D, H = 6.9, 6.7, 3.35
COBALT, NIGHT, TERRA, SUNNY, WOOD, DARK, TURQ, CLAY, CREAMY, PINK, IVORY, GOLD, CANE = '#3458b0', '#27448f', '#b0583c', '#f0cf8e', '#b47a44', '#6b4128', '#3f9fa0', '#bd6a42', '#f3e8d0', '#d9608c', '#efe9dc', '#e3a93c', '#d8b878'
SUN = dict(dir=(-.72, .22, -.56), power=3.8, color='#fff0cc', angle=3); SKY = ('#e4eefa', 1.3); FILL = 112; LAMPS = 8
BOUNDS = [(.5, 6.4, .5, 6.1), (7.4, 9.6, .8, 6.2)]
E_WIN = [(.75, 2.2, .98, 2.6), (2.65, 4.1, .98, 2.6)]; E_DOOR = (4.75, 5.95, 0, 2.55); S_DOOR = (1.05, 2.3, 0, 2.6); S_WIN = (3.7, 5.35, .98, 2.6)

def framed_window(a, b, z, t):
    """a terracotta surround, wooden panes, and the white iron guard outside"""
    window(a, b, z, t, WOOD, 2, 3, arch=.2, depth=.24, sill=False, trim=0); box(b - a + .34, .46, .07, (a + b) / 2, .05, z - .07, TERRA, .014); grille(a + .02, b - .02, z, t - .1, IVORY, .31)
    for u in (a - .07, b + .07): box(.14, .05, t - .2 - z, u, -.018, z, TERRA, .01)
    m, w = (a + b) / 2, (b - a) / 2; tube([(m + (w + .07) * math.cos(q), -.018, t - .2 + .27 * math.sin(q)) for q in [pi * i / 14 for i in range(15)]], .07, TERRA, n=1, flat=.4)
def carved_door(w, h):
    """dark honey wood with round-headed panels, hinge at x = 0"""
    box(w, .055, h, w / 2, 0, 0, WOOD, .008)
    for z, g in ((.12, .62), (.86, .5), (1.5, h - 1.64)):
        box(w - .2, .03, g, w / 2, -.028, z, shade(WOOD, .82), .012); box(w - .32, .03, g - .12, w / 2, -.042, z + .06, shade(WOOD, 1.12), .02); lathe([(0, 0), (.05, .004), (.03, .018), (0, .022)], w / 2, -.05, z + g / 2, WOOD, 14)
    tube([(w - .09, -.05, 1.0), (w - .09, -.1, 1.06), (w - .09, -.05, 1.14)], .013, IRON, n=2)
def cactus_pot(h=.3, r=.09, c=CLAY, n=1):
    pot(r, r * 1.7, c)
    for i in range(n): sprig('cactus', ((i - (n - 1) / 2) * r * .8, 0, r * 1.45), (rr(-.1, .1), 0, 1), h * rr(.85, 1.1), 1, .05)
def mexican_chair(pad=CANE, c='#a8703c'): chair(c, pad, 'cross')

def build():
    harlequin(W, D, .36, '#dfae84', ['#c9825a', '#d29068', '#c07850'])
    nx, ny = round(W / .36), round(D / .36); flat([[(i * W / nx + .06 * math.cos(k * pi / 2), j * D / ny + .06 * math.sin(k * pi / 2), .003) for k in range(4)] for i in range(1, nx) for j in range(1, ny)], COBALT)
    head = lambda a, b, z, t: outline(a, b, z, t, .2)
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [head(*q) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3])], .34, COBALT); [framed_window(*q) for q in E_WIN]
        talavera(-.0, E_DOOR[0] - .12, .1, .82, .24, border=NIGHT); talavera(E_DOOR[1] + .12, D, .1, .82, .24, border=NIGHT)
        for u in E_DOOR[:2]: box(.14, .4, 2.6, u, .13, 0, TERRA, .012)
        box(E_DOOR[1] - E_DOOR[0] + .28, .4, .15, sum(E_DOOR[:2]) / 2, .13, 2.5, TERRA, .012); box(1.5, .5, .05, sum(E_DOOR[:2]) / 2, .22, -.045, TERRA, .008)
        with at(E_DOOR[1] - .06, .34, 0, .25): carved_door(.6, 2.46)
        with at(E_DOOR[0] + .06, .34, 0, -.25): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); S['m'] = S['m'] @ Matrix.Rotation(pi, 4, 'Z'); carved_door(.6, 2.46)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(S_DOOR[0], S_DOOR[1], .001, S_DOOR[3]), head(*S_WIN)], .34, COBALT); framed_window(*S_WIN); talavera(0, S_DOOR[0] - .12, .1, .82, .24, border=NIGHT); talavera(S_DOOR[1] + .12, W, .1, .82, .24, border=NIGHT)
        for u in S_DOOR[:2]: box(.14, .4, 2.66, u, .13, 0, TERRA, .012)
        m = sum(S_DOOR[:2]) / 2; box(S_DOOR[1] - S_DOOR[0] + .28, .4, .15, m, .13, 2.55, TERRA, .012); box(1.6, .5, .05, m, .22, -.045, TERRA, .008)
        with at(S_DOOR[0] + .07, .16, 0): carved_door(.555, 2.54)
        with at(S_DOOR[1] - .07, .16, 0): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); carved_door(.555, 2.54)
    with wall('n', W, D):          # behind the counter: sunny plaster, shelves of pottery, clay jugs on pegs
        slab(outline(-.3, W + .3, 0, H), [], .1, SUNNY); talavera(1.0, 5.2, .92, 1.4, .24, border=COBALT); talavera(0, .95, .1, .82, .24, border=NIGHT); talavera(5.25, W, .1, .82, .24, border=NIGHT)
        box(4.1, .42, .86, 3.1, -.21, 0, TURQ, .012); box(4.2, .48, .05, 3.1, -.24, .86, WOOD, .014)
        for i in range(6): u = 1.1 + (i + .5) * 4.0 / 6; box(.56, .024, .6, u, -.43, .14, shade(TURQ, 1.14), .014); lathe([(0, 0), (.02, .004), (.02, .016), (0, .026)], u + .2, -.445, .46, GOLD, 10)
        for z in (1.72, 2.2):
            with at(1.12, 0, z): shelf(2.5, .24, WOOD, .035)
            with at(1.18, -.12, z + .0), put(dens=.8): crockery(2.36, .17, 'jvbt' if z < 2 else 'vjj', (CLAY, '#f0e0c0', COBALT, TURQ, GOLD, '#c96a5a', '#e9d2b0'))
        for u, z, c in ((4.05, 2.12, CLAY), (4.5, 2.2, '#c98050'), (4.95, 2.1, CLAY), (4.28, 1.66, '#c98050'), (4.75, 1.68, CLAY)):
            tube([(u + .02, 0, z + .23), (u + .02, -.09, z + .25)], .012, DARK, n=1)
            with at(u, -.11, z): jug(c, .25, .085)
        box(1.35, .05, .07, 4.5, -.015, 2.41, WOOD, .01)
        for u, c in ((5.75, COBALT), (6.35, GOLD), (6.05, PINK)):
            with at(u, -.02, 1.75 if c == PINK else 1.3): lathe_plate(.19, CREAMY, c)
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .1, COBALT); talavera(0, D, .1, .82, .24, border=NIGHT)
        for u, w, h, c in ((1.35, .62, .8, '#8f70b8'), (2.2, .5, .64, '#e0a05a'), (2.95, .5, .64, '#5aa8a0')):
            with at(u, 0, 1.45): frame(w, h, WOOD, CREAMY, c); folk_flower(w * .3, h / 2, ('#f3e4c8', PINK, GOLD)[int(u) % 3])
        with at(4.35, 0, 1.4): shelf(1.5, .24, WOOD, .035)
        with at(4.42, -.13, 1.4), put(dens=.8): book_row(.72, .25, .17, ['#b0583c', '#3f9fa0', '#e3a93c', '#d9608c', '#f0dfc0', '#5a6fb0'])
        for u, r in ((4.35, .17), (4.8, .2), (5.25, .17)):
            with at(u + .35, -.02, 2.3): lathe_plate(r, CREAMY, (GOLD, TURQ, PINK)[int(r * 100) % 3])
    with at(0, 0, H):
        box(W + .9, D + .9, .04, W / 2, D / 2, .075, '#a8713f', 0)
        for i in range(24): box(W + .5, .285, .03, W / 2, .14 + i * .29, .04, vary('#d6a56c', .06), .004)
        for i in range(7): tube([((.45 + i * (W - .9) / 6), -.05, -.06), ((.45 + i * (W - .9) / 6), D + .05, -.06)], .095, vary(DARK, .05), n=1, res=12, wob=.004)
    for side, L in (('e', D), ('s', W), ('w', D), ('n', W)):
        with wall(side, W, D): box(L, .06, .13, L / 2, -.02, H - .27, TERRA, .012)
    skirting(W, D, NIGHT, (('s', *S_DOOR[:2]), ('e', *E_DOOR[:2])))
    # ---- outside: old paving, the blue front of the house and its balcony
    with at(7.24, -5, -.03): flags(3.5, 17, '#d9c3ae', row=.42, tone=.1)
    with at(-1.2, -3.3, -.03): flags(8.44, 2.96, '#d9c3ae', row=.42, tone=.1)
    with wall('e', W, D), at(0, .34, 0):
        slab(outline(-1.3, D + .34, 0, 5.0), [head(*q) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3])], .04, COBALT)
        with at(0, .04, 0, pi):
            for q in E_WIN: a, b = -q[1], -q[0]; box(b - a + .3, .16, .07, (a + b) / 2, -.06, .91, TERRA, .014); [box(.13, .05, 1.5, u, -.012, .95, TERRA, .01) for u in (a - .06, b + .06)]; box(b - a + .26, .06, .13, (a + b) / 2, -.015, 2.6, TERRA, .02)
            talavera(-E_DOOR[0] + .1, 1.3, .0, .84, .28, border=NIGHT); talavera(-D - .3, -E_DOOR[1] - .1, .0, .84, .28, border=NIGHT); [box(.15, .06, 2.62, -u, -.02, 0, TERRA, .012) for u in E_DOOR[:2]]; box(1.5, .06, .15, -sum(E_DOOR[:2]) / 2, -.02, 2.55, TERRA, .012)
            box(9.0, .2, .24, -2.8, -.1, 3.9, TERRA, .03)
    # ---- furniture
    with put(layer='stuff'):
        with at(3.05, 5.1, 0):       # the counter, all painted tiles under a thick wooden top
            with put(layer='shell'):
                box(3.2, .6, .98, 0, 0, 0, CREAMY, .012); box(3.42, .8, .075, 0, 0, .98, WOOD, .022)
                with at(0, -.3, 0): talavera(-1.6, 1.6, .06, .92, .286, y=-.01); box(3.24, .03, .06, 0, -.018, .92, COBALT, .008); box(3.24, .04, .08, 0, -.015, 0, COBALT, .008)
                for s in (-1, 1):
                    with at(s * 1.6, 0, 0, s * pi / 2): talavera(-.28, .28, .06, .92, .28, y=-.01)
            with at(-.9, .02, 1.055): pastry_case(1.15, .54, .5, DARK)
            with at(.32, .04, 1.055): espresso('#b9c4c0', COBALT)
            with at(.92, -.08, 1.055): basket(.19, .13); 
            with at(.92, -.08, 1.16): sweet_bread(8)
            with at(1.36, .06, 1.055): jug(TURQ, .24, .08); [sprig('jacaranda', (.02 * math.cos(i * 1.7), .02 * math.sin(i * 1.7), .22), (.6 * math.cos(i * 1.7), .6 * math.sin(i * 1.7), 1), .27, 1, .4) for i in range(4)]
            for u, y in ((.62, -.22), (1.32, -.22), (1.48, -.16)):
                with at(u, y, 1.055): cup(CLAY, '#6a3a22', 1, False)
        for x in (2.2, 3.05, 3.9):
            with at(x, 4.35, 0, rr(-.4, .4)): stool(.7, '#a8703c', TURQ if x == 3.05 else PINK)
        with at(2.0, 6.42, .91): jug(COBALT, .3, .1)
        with at(4.3, 6.42, .91): jug(CLAY, .26, .09)
        with seat(1), at(6.0, 4.75, 0):        # by the grilled window, looking into the jacaranda
            plank_table(.78, .82, .75, WOOD, DARK, 4)
            with at(-.02, .72, 0, .06): mexican_chair()
            with at(.02, -.72, 0, pi + .1): mexican_chair()
            with at(.18, .2, .75): jug('#f0e0c0', .2, .07); [sprig('jacaranda', (.01 * i, 0, .18), (.55 * math.cos(i * 1.4), .55 * math.sin(i * 1.4), 1), .24, 1, .4) for i in range(5)]
            with at(-.16, .1, .75): cup(CLAY, '#6a3a22', 1, True)
            with at(.0, -.2, .75, .12): open_book(TURQ, .95)
        with seat(2), at(3.35, 2.6, 0):         # the long shared table under the woven lamps
            plank_table(1.9, .86, .75, WOOD, DARK, 5)
            for x, y, t, c in ((-.55, .76, .06, CANE), (.5, .76, -.08, CANE), (-.5, -.76, pi - .1, CANE), (.52, -.76, pi + .1, CANE)):
                with at(x, y, 0, t): mexican_chair(c)
            with at(-.15, .08, .75): bouquet(TURQ, ('jacaranda', 'geranium', 'yellow'), 9, .2, .065, .15, .12)
            with at(-.62, .1, .75, .3): book_pile(4, [COBALT, TERRA, GOLD, PINK])
            with at(.5, .16, .75): lathe_dish(.17, TURQ); sweet_bread(5)
            with at(.76, -.04, .75): cup(CLAY, '#6a3a22', 1, True)
            with at(.4, -.2, .75, -.1): open_book(PINK, 1)
            with at(-.45, -.2, .75, .1): open_book(COBALT, 1)
        with seat(3), at(.42, 2.05, 0, pi / 2):    # a built-in bench heaped with woven cushions under the painted flowers
            with put(layer='shell'): box(3.0, .66, .4, 0, 0, 0, TERRA, .014); [star_tile(u, -.335, .2, .12) for u in (-1.2, -.6, 0, .6, 1.2)]
            for i in range(3): soft(.985, .64, .13, (i - 1) * .99, 0, .39, vary('#f0dfbc', .03), e=5, puff=.15)
            for u, c, s in ((-1.25, PINK, .44), (-.82, GOLD, .38), (-.3, TURQ, .42), (.35, '#f0dfbc', .38), (.8, TERRA, .42), (1.22, COBALT, .42)): cushion(c, u, .17, .52, s, rr(-.12, .12), -.28)
        with at(1.38, 1.85, 0): round_table(.38, .66, WOOD, DARK)
        with at(1.5, 2.02, .66): jug('#f0e0c0', .17, .06); [sprig('geranium', (.01 * i, 0, .15), (.5 * math.cos(i * 2.1), .5 * math.sin(i * 2.1), 1), .15, 1, .4) for i in range(3)]
        with at(1.24, 1.72, .66): cup(CLAY, '#6a3a22', 1, True)
        with at(1.5, 1.66, .66, .5): book_pile(2, [TURQ, PINK])
        with at(2.02, 1.45, 0, -pi / 2 - .3): mexican_chair()
        with at(6.05, 3.2, 0):
            round_table(.34, .74, WOOD, DARK)
            with at(.05, .66, 0): mexican_chair()
            with at(.02, .02, .74): cactus_pot(.26, .07, TURQ)
        rug(2.5, 1.7, '#c9566a', '#2f8f92', 3.35, 2.6); flat([[(3.35 + x + .13 * math.cos(k * pi / 2), 2.6 + y + .13 * math.sin(k * pi / 2), .0195) for k in range(4)] for x in (-.9, -.45, 0, .45, .9) for y in (-.5, .5)], GOLD)
        # lamps: basketwork over the tables, tin stars in the windows
        for x, y, d, r in ((2.75, 2.65, .85, .33), (4.0, 2.65, .7, .29), (1.2, 2.1, .95, .25), (3.05, 4.95, .75, .28)):
            with at(x, y, 0): woven(H - .1, d, r, r * .85, '#cf9f5c', 1.1)
        for x, y, d, r in ((6.3, 5.25, .75, .2), (6.35, 3.25, .8, .2), (5.7, .9, .7, .18), (2.3, .7, .75, .18)):
            with at(x, y, 0): star_lantern(H - .1, d, r, .6)
        # strings of cut paper under the beams
        for a, b, n in (((.15, 3.55, 2.98), (6.75, 3.95, 2.98), 16), ((.15, 1.05, 2.98), (6.75, 1.5, 2.98), 16)): picado(a, b, n, ('#f6efe4', '#ea9cbc', '#f6efe4', '#8fc9c4', '#f6efe4', '#f0c25c'), .27, .14)
        # ---- outside
        with seat(4), at(8.65, 3.1, 0):         # the wooden table under the tree
            plank_table(1.05, .8, .75, WOOD, DARK, 4)
            for x, y, t in ((-.05, .74, .1), (.1, -.74, pi - .12), (.86, .05, -pi / 2)):
                with at(x, y, 0, t): mexican_chair()
            with at(.25, .16, .75): jug(COBALT, .2, .07); [sprig('jacaranda', (.01 * i, 0, .18), (.6 * math.cos(i * 1.7), .6 * math.sin(i * 1.7), 1), .22, 1, .4) for i in range(4)]
            with at(-.2, .12, .75): cup(CLAY, '#6a3a22', 1, True)
            with at(-.12, -.18, .75, .2): open_book(PINK, .95)
            with at(.24, -.2, .75): lathe_dish(.13, CREAMY); sweet_bread(3)
        with at(9.7, 5.1, 0):                   # the jacaranda itself
            tube([(0, 0, -.1), (-.05, .05, .9), (.08, -.02, 1.8), (-.1, .1, 2.7)], [.24, .17, .15, .12], '#6e5f63', res=12)
            for p, q in (((-.9, -.9, 3.6), 1), ((.9, -.4, 3.7), 1), ((-.3, 1.0, 3.8), 1), ((-1.2, .4, 3.4), 1)): tube([(-.05, .05, 2.3), (p[0] * .5, p[1] * .5, 3.0), p], [.1, .07, .03], '#6e5f63', res=8)
            for i in range(230): d = Vector((rr(-1, 1), rr(-1, 1), rr(-.45, .7))); sprig('jacaranda', (d.x * 1.9 - .1, d.y * 1.9, 3.6 + d.z * 1.1), (d.x, d.y, d.z + .3), rr(.42, .66), rr(.8, 1.0) + d.z * .1, .6)
        picado((7.3, 6.3, 2.95), (9.6, 4.9, 2.85), 7, ('#f6efe4', '#f0c0d4')); picado((7.3, .6, 2.95), (9.65, 4.9, 2.95), 13, ('#f6efe4', '#f0c0d4'))
        flat([[(x + .035 * math.cos(k * pi / 3 + t), y + .02 * math.sin(k * pi / 3 + t), -.024) for k in range(6)] for x, y, t in [(rr(7.4, 10.4), rr(-1, 8), rr(0, 6)) for _ in range(190)]], '#a583cf')      # fallen petals
        # ---- green things
        with at(6.5, 6.28, 0): tall_plant(.23, .42, COBALT, 1.2, 9, .5)
        with at(.45, .42, 0): tall_plant(.2, .38, CLAY, 1.1, 8, .45)
        with at(.42, 4.15, 0): cactus_pot(1.05, .2, CLAY, 2)
        with at(5.0, 6.25, 0): cactus_pot(.8, .17, TURQ, 2)
        with at(6.5, 2.15, 0): pot(.17, .32, CLAY); bush('fern', .34, .6, 26, .42, .28)
        for u in (1.1, 1.85, 3.0, 3.75):
            with at(W + .22, D - u, .985): pot(.085, .13, CLAY, False); bush('leaf', .12, .2, 14, .13, .12, 'geranium', 6, .12)
        for u in (4.1, 4.95):
            with at(W - u, -.2, .985): pot(.085, .13, CLAY, False); bush('leaf', .12, .2, 14, .13, .12, 'geranium', 6, .12)
        with at(1.05, 6.6, 2.235): pot(.07, .1, CLAY, False)
        for x, z in ((.92, 2.55),):
            with at(x, 6.62, z): trail([(0, -.02, .1), (-.05, -.1, 0), (-.08, -.12, -.4), (-.06, -.1, -.9)], 'ivy', .035, .13, .04)
        trail([(6.82, 6.6, 3.0), (6.8, 5.6, 2.98), (6.82, 4.4, 3.02), (6.8, 3.0, 2.98), (6.82, 1.9, 3.02)], 'ivy', .036, .16, .06)
        with at(7.6, 5.9, 0): cactus_pot(.7, .17, CLAY, 2)
        with at(7.62, 2.35, 0): pot(.2, .38, CLAY); bush('leaf', .26, .6, 30, .24, .3, 'geranium', 12, .15)
        with at(7.62, .55, 0): tall_plant(.2, .38, TURQ, 1.0, 8, .5)

def lathe_plate(r, c, c2):
    """a painted plate hung on the wall"""
    with at(0, 0, 0, 0, 1, pi / 2): lathe([(0, .0), (r, .012), (r, .03), (r * .97, .036), (r * .7, .026), (0, .026)], 0, 0, 0, c, 28)
    flat([[(r * (.52 if k % 2 == 0 else .2) * math.cos(k * pi / 8), -.033, r * (.52 if k % 2 == 0 else .2) * math.sin(k * pi / 8)) for k in range(16)]], c2); tube([(r * .82 * math.cos(a), -.032, r * .82 * math.sin(a)) for a in [k * pi / 12 for k in range(24)]], .006, c2, closed=True, n=1, res=5)
def lathe_dish(r, c): lathe([(0, 0), (r * .6, 0), (r, .025), (r * .98, .032), (r * .55, .01), (0, .01)], 0, 0, 0, c, 28)
def star_tile(u, y, z, r): flat([[(u + r * (1 if k % 2 == 0 else .45) * math.cos(k * pi / 8), y - .004, z + r * (1 if k % 2 == 0 else .45) * math.sin(k * pi / 8)) for k in range(16)]], GOLD)
def folk_flower(r, z, c):
    """a bold painted flower inside a frame"""
    P = [[(r * (.55 * math.cos(w) + .4 * math.cos(s) * math.cos(w) - .2 * math.sin(s) * math.sin(w)), -.036, z + r * .25 + r * (.55 * math.sin(w) + .4 * math.cos(s) * math.sin(w) + .2 * math.sin(s) * math.cos(w))) for s in [i * pi / 5 for i in range(10)]] for w in [k * pi / 3 for k in range(6)]]
    flat(P, c); flat([[(r * .24 * math.cos(k * pi / 5), -.0375, z + r * .25 + r * .24 * math.sin(k * pi / 5)) for k in range(10)]], TERRA); flat([[(-.012, -.035, z - r * 1.3), (.012, -.035, z - r * 1.3), (.012, -.035, z - r * .7), (-.012, -.035, z - r * .7)]], '#4f7f58')

ARRIVE = dict(eye=(5.1, .7, 1.6), look=(2.7, 5.0, 1.22), fov=60)
SEATS = [dict(id='grille-window', n=1, name='The grilled window', kind='Window seating', note='White ironwork, a clay cup, and a whole tree of purple outside.', spot=(6.0, 4.75, 1.15), eye=(5.35, 5.55, 1.36), look=(7.7, 3.4, 1.22), fov=64),
         dict(id='shared-table', n=2, name='The shared table', kind='Study table', note='Room for every notebook. Somebody will pass you the sweet bread.', spot=(3.35, 2.6, 1.15), eye=(3.75, 1.5, 1.36), look=(2.75, 5.0, 1.2), fov=62),
         dict(id='painted-bench', n=3, name='The painted bench', kind='Sofa corner', note='Six cushions, three paintings, no hurry.', spot=(.55, 2.05, 1.1), eye=(.68, 1.75, 1.24), look=(5.2, 3.4, 1.18), fov=64),
         dict(id='under-the-jacaranda', n=4, name='Under the jacaranda', kind='Outdoor seating', note='Petals fall in your coffee. Leave them.', spot=(8.65, 3.1, 1.05), eye=(8.35, 1.75, 1.34), look=(8.95, 5.2, 1.5), fov=64)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(1.0, 5.6, 1.6), look=(5.6, 1.6, 1.2), fov=66), dict(eye=(5.9, 1.4, 1.6), look=(.6, 3.2, 1.2), fov=66)]
