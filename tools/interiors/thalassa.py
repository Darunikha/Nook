"""Thalassa, Naxos: a whitewashed café over the water on a clear morning. The front door is south, the terrace and the sea are east."""
from kit import *
W, D, H = 7.6, 6.2, 3.3
WHITE, BLUE, DEEP, WOOD, STONE, CLAY, PAD = '#f4f1ea', '#3f7db5', '#2f639a', '#b98a58', '#ddcfb8', '#cd8455', '#5b93c4'
SUN = dict(dir=(-.66, .42, -.55), power=3.6, color='#fff0d6', angle=2.2); SKY = ('#eaf4fa', 1.1); FILL = 85; LAMPS = 4
BOUNDS = [(.5, 7.1, .5, 5.6), (8.4, 11.0, .0, 6.2)]

def patterned(W, D, s=.4):
    """white floor tiles with a blue star on each"""
    tiles(W, D, ['#f1eee6', '#ece9e2'], s, tone=.03); nx, ny = round(W / s), round(D / s); A, B, C_ = [], [], []
    for i in range(nx):
        for j in range(ny):
            x, y, r = (i + .5) * W / nx, (j + .5) * D / ny, s * .5 - .006; z = .0025; P = lambda q: [(x + r * a, y + r * b, z) for a, b in q]
            for k in range(4):
                c, n = math.cos(k * pi / 2), math.sin(k * pi / 2); R = lambda q: P([(a * c - b * n, a * n + b * c) for a, b in q])
                A.append(R([(.12, 0), (.42, -.13), (.8, 0), (.42, .13)])); B.append(R([(.98, .98), (.98, .5), (.82, .82), (.5, .98)][::-1])); C_.append(R([(.16, .16), (.42, .26), (.6, .6), (.26, .42)]))
    flat(A, BLUE); flat(B, DEEP); flat(C_, '#8fb4d2')
def plank_door(w, h, c, panes=False):
    """facing -y, centred"""
    box(w, .02, h - .02, 0, .035, .02, shade(c, .6), 0)     # no daylight between the planks
    for i in range(5): box(w / 5 - .006, .045, h - .02, -w / 2 + (i + .5) * w / 5, 0, .02, vary(c, .05), .006)
    for z in (.25, h - .4): box(w - .08, .025, .12, 0, -.03, z, shade(c, .9), .006)
    if panes: box(w - .24, .03, .72, 0, -.02, h - 1.0, '#cfe0ea', .004); box(.03, .05, .72, 0, -.03, h - 1.0, c, .003); [box(w - .22, .05, .035, 0, -.03, z, c, .003) for z in (h - 1.02, h - .66, h - .3)]
    tube([(w / 2 - .1, -.05, .98), (w / 2 - .1, -.09, 1.06), (w / 2 - .1, -.05, 1.14)], .01, IRON)
def arch_frame(u0, u1, z1, arch, c, y=.3):
    """a blue frame in a big round-headed opening, with a fan of bars in its head"""
    m, r, zs = (u0 + u1) / 2, (u1 - u0) / 2, z1 - arch
    for s in (-1, 1): box(.09, .12, zs, m + s * (r - .045), y, 0, c, .01)
    tube([(m + (r - .045) * math.cos(pi * i / 24), y, zs + (arch - .045) * math.sin(pi * i / 24)) for i in range(25)], .05, c, n=1); box(u1 - u0, .09, .08, m, y, zs - .04, c, .01); tube([(m + r * .36 * math.cos(pi * i / 12), y, zs + arch * .36 * math.sin(pi * i / 12)) for i in range(13)], .022, c, n=1)
    for i in range(1, 6): a = pi * i / 6; tube([(m + r * .36 * math.cos(a), y, zs + arch * .36 * math.sin(a)), (m + (r - .05) * math.cos(a), y, zs + (arch - .05) * math.sin(a))], .018, c, n=1)
def niche(u0, u1, z0, z1, arch, shelves, d=.3):
    """a rounded recess in a thick wall, with shelves in it"""
    box(u1 - u0 + .1, .03, z1 - z0 + .1, (u0 + u1) / 2, d, z0 - .05, shade(WHITE, .97), 0)
    for z in shelves:
        box(u1 - u0 - .01, d, .045, (u0 + u1) / 2, d / 2 + .0, z, WOOD, .01)

def build():
    patterned(W, D)
    e_open = [(.6, 1.7, .85, 2.35), (2.1, 4.5, 0, 2.85), (4.9, 5.8, .85, 2.35)]; s_open = [(5.75, 6.85, 0, 2.2), (3.3, 4.7, .85, 2.2), (1.0, 2.1, .85, 2.2)]
    n_open = [(.95, 3.25, 1.12, 2.75), (4.15, 5.15, 0, 2.15), (5.75, 6.85, 1.2, 2.35)]
    box(.6, 2.4, .05, W + .22, 2.9, -.045, '#ddd3c2', .004); box(1.1, .5, .05, 1.3, -.2, -.045, '#ddd3c2', .004)
    with wall('e', W, D):
        slab(outline(-.4, D + .4, 0, H), [outline(.6, 1.7, .85, 2.35), outline(2.1, 4.5, .001, 2.85, 1.05), outline(4.9, 5.8, .85, 2.35)], .45, WHITE)
        window(.6, 1.7, .85, 2.35, BLUE, 2, 3, depth=.3, trim=.0, inner=WHITE); window(4.9, 5.8, .85, 2.35, BLUE, 2, 3, depth=.3, trim=.0, inner=WHITE)
        arch_frame(2.1, 4.5, 2.85, 1.05, BLUE)
        with at(1.9, -.01, 1.85): sconce(BRASS)
    with wall('s', W, D):
        slab(outline(-.4, W + .4, 0, H), [outline(5.75, 6.85, .001, 2.2), outline(3.3, 4.7, .85, 2.2), outline(1.0, 2.1, .85, 2.2)], .45, WHITE)
        for a, b, z, t in s_open[1:]: window(a, b, z, t, BLUE, 2, 2, depth=.3, trim=0, inner=WHITE)
        with at(6.3, .16, 0): plank_door(1.0, 2.15, BLUE, True); [box(.09, .16, 2.2, s * .54, .02, 0, DEEP, .008) for s in (-1, 1)]; box(1.16, .16, .09, 0, .02, 2.12, DEEP, .008)
        for a, b, z, t in s_open[1:]:       # jars on a shelf across the window, as outside
            with at(a + .02, .12, 1.52): box(b - a - .04, .2, .03, (b - a - .04) / 2, -.02, -.03, BLUE, .006)
            with at(a + .06, .2, 1.52), put(layer='stuff'): crockery(b - a - .12, .2, 'jj', ('#e3a3a6', '#9cc7c9', '#e8d3a0', '#c98f8a'), y=-.09)
        with at(5.2, 0, 1.45): frame(.42, .58, DEEP, '#eef2f0', '#7fa9c9')
        with at(2.7, 0, 1.5): frame(.36, .46, WOOD, '#f3ead8', '#d98a8f')
    with wall('n', W, D):
        slab(outline(-.4, W + .4, 0, H), [outline(.95, 3.25, 1.12, 2.75, .62), outline(4.15, 5.15, .001, 2.15), outline(5.75, 6.85, 1.2, 2.35, .5)], .4, WHITE)
        niche(.95, 3.25, 1.12, 2.75, .62, (1.12, 1.6, 2.06)); niche(5.75, 6.85, 1.2, 2.35, .5, (1.2, 1.72))
        for z, L in ((1.165, 2.1), (1.645, 2.1), (2.105, 1.9)):
            with at(1.05 + (2.1 - L) / 2, .3, z), put(dens=.8): crockery(L, .24, 'cjvtp' if z < 2 else 'vjv', ('#f2ede0', '#5b93c4', '#a9c8dc', '#d9a77c', '#f2ede0', '#2f639a'))
        with at(5.85, .3, 1.245), put(dens=.8): crockery(.9, .24, 'vpj', ('#d99a66', '#5b93c4', '#f2ede0'))
        with at(6.05, .15, 1.765): amphora(.36, CLAY)
        with at(6.5, .15, 1.765): vase('#5b93c4', .24, .08)
        with at(4.65, .1, 0): plank_door(.98, 2.13, BLUE, True)
        for s in (-1, 1): box(.1, .05, 2.2, 4.65 + s * .55, -.012, 0, DEEP, .01)
        box(1.24, .06, .11, 4.65, -.015, 2.16, DEEP, .01)
        for u, z, w, h, c in ((3.72, 1.55, .4, .5, '#7fa9c9'), (3.72, 2.15, .32, .34, '#e0b48a'), (5.45, 1.75, .3, .4, '#8fb4d2')):
            with at(u, 0, z): frame(w, h, WOOD, '#f3ead8', c)
        with at(5.45, -.01, 2.35): sconce(BRASS)
        with put(layer='shell'): box(3.3, .5, .88, 2.1, -.25, 0, WHITE, .03); box(3.4, .56, .06, 2.1, -.28, .88, WOOD, .016)
        for i in range(5): box(.52, .02, .6, .45 + (i + .5) * 3.3 / 5, -.51, .14, BLUE, .012); box(.4, .03, .48, .45 + (i + .5) * 3.3 / 5, -.52, .2, PAD, .012)
    with wall('w', W, D):
        slab(outline(-.4, D + .4, 0, H), [outline(3.7, 4.5, 1.15, 2.15)], .4, WHITE); box(.9, .03, 1.1, 4.1, .3, 1.1, shade(WHITE, .97), 0); box(.79, .3, .04, 4.1, .15, 1.6, WOOD, .01)
        # 4.1 up the wall (u runs south to north here... from the settee): a small square niche with pottery
        with at(3.85, .15, 1.15): amphora(.34, CLAY)
        with at(4.25, .15, 1.15): vase('#5b93c4', .26, .09)
        with at(3.85, .3, 1.64), put(dens=.8): book_row(.5, .28, .2, tones=['#5b93c4', '#f2ede0', '#d9a77c', '#2f639a', '#a9c8dc'])
        for u, z, w, h, c in ((1.1, 1.65, .5, .64, '#7fa9c9'), (1.75, 1.8, .4, .46, '#e0b48a'), (2.4, 1.6, .56, .7, '#8fc0c4'), (3.05, 1.85, .36, .44, '#d98a8f')):
            with at(u, 0, z): frame(w, h, DEEP if u in (1.1, 2.4) else WOOD, '#f6f1e6', c)
        with at(3.4, -.01, 1.8): sconce(BRASS)
    with at(0, 0, H):
        box(W + .8, D + .8, .05, W / 2, D / 2, .19, '#f3f0e8', 0)
        for i in range(13): x = .15 + i * (W - .3) / 12; log((x, -.1, .1), (x, D + .1, .1), .075, vary(BLUE, .05))
        box(W + .2, .22, .24, W / 2, D / 2, -.14, DEEP, .03)
    skirting(W, D, '#d9dfe2', (('e', 2.05, 4.55), ('s', 5.7, 6.9), ('n', 4.1, 5.2)))
    # a masonry settee grows out of the west wall
    box(.72, 3.1, .4, .36, 1.95, 0, WHITE, .05, seg=4); box(.2, 3.1, .48, .1, 1.95, .4, WHITE, .06, seg=4); [box(.72, .24, .62, .36, y, 0, WHITE, .07, seg=4) for y in (.4, 3.5)]
    # ---- outside: flags, reed pergola, a low white wall and then the sea
    with at(8.05, -1.8, -.02): flags(3.55, 9.6, '#e2d2b4', row=.6, tone=.12)
    with at(-1.5, -4.2, -.02): flags(11.4, 3.75, '#e2d2b4', row=.6, tone=.12)
    with wall('e', W, D), at(0, .45, 0):
        slab(outline(-1.6, D + 1.8, 0, 4.4), [outline(.6, 1.7, .85, 2.35), outline(2.1, 4.5, .001, 2.85, 1.05), outline(4.9, 5.8, .85, 2.35)], .04, WHITE)
        for a, b in ((.6, 1.7), (4.9, 5.8)):
            for s, u in ((-1, a), (1, b)): box(.5, .045, 1.5, u + s * .27, .07, .85, BLUE, .01); [box(.38, .03, .6, u + s * .27, .1, z, PAD, .01) for z in (.95, 1.65)]
            box(b - a + .16, .16, .06, (a + b) / 2, .08, .8, BLUE, .012)
    soft(.46, 9.8, .86, 11.75, 3.1, -.1, WHITE, e=7); soft(.6, 9.8, .16, 11.75, 3.1, .66, shade(WHITE, 1.0), e=4)
    for y in (-.7, 2.9, 6.4): log((11.15, y, 0), (11.15, y, 2.62), .075, '#9a7850'); log((8.0, y, 2.82), (11.75, y, 2.66), .06, '#9a7850'); log((11.15, y, 1.95), (10.6, y, 2.68), .035, '#9a7850')
    for x in (8.4, 9.75, 11.15): log((x, -1.1, 2.9 - (x - 8) * .045), (x, 6.9, 2.9 - (x - 8) * .045), .05, '#a5835a')
    with at(9.85, 2.9, 2.88, 0, 1, 0, .045): reeds(8.0, 3.5) if 0 else None
    with at(9.85, 2.9, 2.9, pi / 2, 1, .045 if 0 else -.045): reeds(8.2, 3.6, '#c2a066', .04)
    # ---- furniture
    with put(layer='stuff'):
        with at(2.35, 4.35, 0):         # the counter, a block of whitewash with a wooden top
            with put(layer='shell'):
                box(3.0, .62, .98, 0, 0, 0, WHITE, .05, seg=4); box(3.16, .8, .065, 0, 0, .98, WOOD, .02)
                for i in range(4): u = (i + .5) * 2.9 / 4 - 1.45; box(.62, .024, .62, u, -.31, .2, '#e2e7e8', .014); box(.5, .03, .5, u, -.318, .26, WHITE, .014)
                box(3.0, .64, .09, 0, 0, 0, BLUE, .012)
            with at(-.85, .05, 1.045): espresso('#d8d6ce', BLUE)
            with at(.55, 0, 1.045): pastry_case(1.15, .52, .46, '#3a6d9c')
            with at(-.2, .0, 1.045): lemon_bowl('#5b93c4', .15, 8)
            with at(1.36, .0, 1.045): amphora(.36, CLAY)
            with at(-.25, -.28, 1.045): iced()
            with at(-.4, -.24, 1.045): cup('#5b93c4')
        for x in (1.45, 2.35, 3.2):
            with at(x, 3.55, 0, pi + rr(-.3, .3)): barstool(DEEP, WOOD)
        def btable(r=.4): round_table(r, .74, WOOD, '#5d666e')
        with seat(1), at(6.5, 1.2, 0):          # by the little sea window
            btable(.42)
            with at(.0, .64, 0, .1): chair(BLUE, PAD, 'slat')
            with at(-.06, -.62, 0, pi + .12): chair(BLUE, PAD, 'slat')
            with at(.1, .14, .74): bouquet('#f2ede0', ('bloom', 'white'), 7, .16, .05, .13, .08)
            with at(-.2, .02, .74, .5): cup('#5b93c4')
            with at(.12, -.18, .74, .2): open_book('#2f639a', .95)
        with seat(2), at(4.55, 2.45, 0, .3):    # the round table in the middle
            btable(.5)
            with at(0, .72, 0, .05): chair(BLUE, PAD, 'slat')
            with at(-.08, -.7, 0, pi - .15): chair(BLUE, PAD, 'slat')
            with at(.74, .02, 0, -pi / 2 + .1): chair(BLUE, PAD, 'slat')
            with at(.02, .18, .74): bouquet('#5b93c4', ('white', 'bloom'), 8, .18, .055, .13, .1)
            with at(-.28, .02, .74, 2.2): iced()
            with at(.28, -.1, .74, -.2): book_pile(3, ['#5b93c4', '#e8dcc0', '#d9a77c'])
            with at(-.06, -.24, .74, .1): open_book('#5b93c4', .95)
        with seat(3):                            # the whitewashed settee
            for i in range(3): soft(.52, .86, .13, .44, 1.05 + i * .9, .4, vary('#6c9cc6', .03), e=5, puff=.16)
            for y, c in ((.78, '#f2ede0'), (1.32, BLUE), (1.95, '#e6a7b4'), (2.55, '#a9c8dc'), (3.05, '#f2ede0')): cushion(c, .34, y, .54, .4, pi / 2 + rr(-.12, .12), -.3)
            with at(1.3, 1.85, 0): btable(.36)
            with at(1.98, 1.9, 0, -pi / 2 + .08): chair(BLUE, PAD, 'slat')
            with at(1.36, 2.0, .74): vase('#cd8455', .18, .06); [sprig('olive', (0, 0, .15), (math.cos(a) * .5, math.sin(a) * .5, 1), .3, 1, .5) for a in (0, 1.6, 3.2, 4.8)]
            with at(1.16, 1.72, .74, 1): cup()
            with at(1.42, 1.66, .74, .4): book_pile(2, ['#2f639a', '#e0b48a'])
        with at(6.45, 5.05, 0, -.35):
            btable(.4)
            with at(-.62, 0, 0, pi / 2): chair(BLUE, PAD, 'slat')
            with at(.05, .62, 0, .1): chair(BLUE, PAD, 'slat')
            with at(.02, .06, .74): candle(.12, .035)
            with at(-.2, -.1, .74): cup()
        with seat(4), at(9.6, 1.7, 0, .1):       # over the water
            plank_table(.84, .84, .74, WOOD, '#5d666e', 5) if 0 else (box(.86, .86, .04, 0, 0, .7, WOOD, .012), round_table(.3, .71, WOOD, '#5d666e'))
            with at(0, -.72, 0, pi): chair(BLUE, None, 'slat')
            with at(.05, .7, 0, .15): chair(BLUE, None, 'slat')
            with at(.14, .16, .74): bouquet('#cd8455', ('bloom',), 6, .14, .05, .13, .07)
            with at(-.18, -.08, .74): iced()
            with at(.14, -.16, .74, .3): book_pile(2, ['#5b93c4', '#e8dcc0'])
        with at(9.6, 4.75, 0, -.15):
            box(.86, .86, .04, 0, 0, .7, WOOD, .012); round_table(.3, .71, WOOD, '#5d666e')
            with at(0, -.72, 0, pi): chair(BLUE, None, 'slat')
            with at(.05, .7, 0, .15): chair(BLUE, None, 'slat')
            with at(-.72, .02, 0, pi / 2): chair(BLUE, None, 'slat')
            with at(-.1, .1, .74): iced()
        for x, y, d, r in ((4.5, 2.55, .72, .42), (2.2, 4.3, .8, .25), (6.4, 4.85, .75, .25)):
            with at(x, y, 0): woven(H - .1, d, r, r * .95, '#d0a262', 1.0)
        # ---- pottery and growing things
        for x, y, h in ((7.05, 3.85, .0), (.5, 5.6, .95), (5.35, 5.85, .7), (8.45, .9, .85), (8.5, 6.2, .95), (8.85, 6.35, .6), (11.2, -.35, .8)):
            if h:
                with at(x, y, 0): amphora(h, vary(CLAY, .08))
        with at(.5, 5.6, 0): bush('olive', .3, .5, 22, .42, .85)
        with at(5.35, 5.85, 0): bush('leaf', .22, .4, 24, .22, .6)
        with at(8.45, .9, 0): bush('leaf', .26, .4, 22, .22, .75, 'bloom', 9, .2)
        with at(7.12, 5.85, 0): pot(.2, .36, CLAY); bush('fern', .4, .7, 32, .42, .32)
        with at(7.2, 2.4 - .85, 0): pot(.0001, .0001, CLAY, False) if 0 else None
        with at(3.7, .4, 0): pot(.19, .34, CLAY); bush('leaf', .3, .6, 36, .24, .3, 'bloom', 8, .2)
        for y in (4.9, 5.35, .65, 1.05):
            with at(7.76, y, .85): pot(.075, .13, CLAY, False); bush('leaf', .11, .18, 14, .11, .12, 'geranium' if y > 2 else 'bloom', 6, .12)
        for x in (5.75, 6.3, 3.1, 4.05):
            with at(x, -.08, .85): pot(.075, .13, CLAY, False); bush('leaf', .12, .2, 16, .12, .12, 'geranium', 6, .1)
        q = [(7.5, 4.35, 1.0), (7.45, 4.3, 1.9), (7.45, 3.9, 2.75), (7.45, 3.1, 3.02), (7.45, 2.2, 2.85), (7.45, 1.7, 2.2), (7.5, 1.66, 1.5)]
        trail(q, 'leaf', .05, .17, .07); trail(q[1:], 'bloom', .042, .27, .11)
        trail([(.1, 4.2, 3.05), (.16, 4.9, 3.0), (.3, 5.8, 3.05), (1.4, 6.05, 3.1)], 'leaf', .05, .17, .07); trail([(.12, 4.3, 3.0), (.18, 5.0, 2.95), (.35, 5.85, 3.0), (1.3, 6.05, 3.05)], 'bloom', .06, .25, .1)
        for y in (4.55, 1.3):       # two old stems climb on to the reeds
            tube([(8.3, y, 0), (8.38, y + .1, .8), (8.3, y - .05, 1.6), (8.45, y + .1, 2.7)], [.05, .04, .035, .03], '#7a5a40'); trail([(8.35, y, 1.5), (8.4, y, 2.2), (8.45, y, 2.7)], 'leaf', .05, .18, .1); trail([(8.35, y, 1.6), (8.4, y, 2.3), (8.5, y, 2.75)], 'bloom', .05, .26, .14)
        trail([(8.35, -1.1, 3.05), (8.4, 1, 3.05), (8.35, 3.2, 3.1), (8.4, 5.2, 3.05), (8.35, 7, 3.05)], 'bloom', .03, .32, .2); trail([(11.45, -1.1, 2.72), (11.5, 1.2, 2.74), (11.45, 3.4, 2.7), (11.5, 5.4, 2.74), (11.45, 7, 2.7)], 'bloom', .036, .3, .15); trail([(11.45, -1.1, 2.7), (11.5, 3, 2.7), (11.45, 7, 2.7)], 'leaf', .09, .2, .15)
        for y in (-.7, 2.9, 6.4): trail([(11.2, y, 2.6), (11.12, y + .05, 2.1), (11.2, y, 1.6)], 'bloom', .06, .22, .08)
        for x, y in ((11.2, 4.1), (11.2, .9), (8.6, 3.95 - 1.95)):
            with at(x, y, 0): pot(.2, .36, CLAY); bush('leaf', .27, .5, 32, .21, .32, 'bloom' if x > 9 else 'geranium', 11, .2)
        with at(11.4, 2.35, .74, pi / 2 + .2): cat('#cf8a4a', '#f0dcc0')       # asleep on the wall, as in the painting outside
        for y in (.2, 3.4, 5.4):
            with at(11.72, y, .8): pot(.085, .14, CLAY, False); bush('leaf', .14, .2, 16, .13, .12, 'geranium', 6, .11)
        with at(5.6, -.9, 0): pot(.2, .36, CLAY); bush('leaf', .3, .7, 36, .24, .3, 'bloom', 12, .22)

ARRIVE = dict(eye=(1.5, .62, 1.62), look=(4.9, 4.4, 1.2), fov=57)
SEATS = [dict(id='sea-window', n=1, name='The sea window', kind='Window seating', note='Salt on the sill and a clear line of blue to rest your eyes on.', spot=(6.5, 1.2, 1.15), eye=(5.95, .75, 1.3), look=(7.7, 3.2, 1.12), fov=62),
         dict(id='round-table', n=2, name='The big round table', kind='Study table', note='Under the woven lamp, with room to spread everything out.', spot=(4.55, 2.45, 1.15), eye=(3.7, 1.95, 1.32), look=(7.0, 3.55, 1.08), fov=62),
         dict(id='settee', n=3, name='The whitewashed settee', kind='Sofa corner', note='Blue cushions, cool walls and the sea through the arch.', spot=(.6, 1.95, 1.1), eye=(.72, 2.3, 1.24), look=(4.8, 3.2, 1.08), fov=62),
         dict(id='terrace', n=4, name='The table over the water', kind='Outdoor seating', note='Shade from the reeds, wind off the sea. Borrow a pebble for your pages.', spot=(9.6, 1.7, 1.15), eye=(8.95, .85, 1.34), look=(11.3, 4.3, 1.25), fov=64)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(6.9, 5.5, 1.6), look=(1.8, 1.4, 1.1), fov=66), dict(eye=(10.8, 6.2, 1.6), look=(8.4, 1.5, 1.4), fov=66)]
