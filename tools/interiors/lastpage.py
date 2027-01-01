"""The Last Page, New York: a red-brick corner bookshop with a counter. The street door is south at the western end, the tall round-headed windows are south and east, shelves to the ceiling west."""
from kit import *
W, D, H = 7.4, 6.9, 3.6
BRICK, MORTAR, GREEN, DEEP, LEAF, WOOD, DARK, CREAMY, BUTTER, GOLD, RUST, WINE = '#bd6650', '#cfae98', '#467260', '#33584a', '#5f8a6c', '#ae7446', '#6e452b', '#f3e6cd', '#ecd6ac', '#d9a441', '#c8703e', '#8a4038'
SUN = dict(dir=(-.70, .34, -.56), power=3.4, color='#ffe2b0', angle=3); SKY = ('#f6ead8', 1.15); FILL = 96; LAMPS = 11
BOUNDS = [(.6, 6.8, .5, 6.3)]
E_WIN = [(.55, 2.15, .72, 3.1), (2.65, 4.25, .72, 3.1), (4.75, 6.35, .72, 3.1)]; S_DOOR = (5.75, 6.8, 0, 3.1); S_WIN = [(1.1, 2.75, .72, 3.1), (3.35, 5.0, .72, 3.1)]; RISE = .62
head = lambda a, b, z, t: outline(a, b, z or .001, t, RISE)
TONES = ['#8d4438', '#467260', '#c08a3e', '#5f6f4d', '#6d5270', '#d2b287', '#46597a', '#b8643c', '#e0cba2', '#7a3a3f', '#39504a', '#cf8a58']

def arched(a, b, z, t):
    window(a, b, z, t, DEEP, 3, 3, arch=RISE, depth=.26, sill=False, trim=0); box(b - a + .3, .46, .07, (a + b) / 2, -.02, z - .07, GREEN, .014)
    m, r = (a + b) / 2, (b - a) / 2; [tube([(m, .143, t - RISE + .02), (m + r * .92 * math.cos(q), .143, t - RISE + RISE * .92 * math.sin(q))], .014, DEEP, n=1, res=6) for q in (pi / 4, 3 * pi / 4)]
    for s, u in ((-1, a), (1, b)): box(.05, .25, t - RISE - z, u - s * -.0, .125, z, GREEN, .006)
    with at(0, 0, 0): brick_arch(a, b, t - RISE, RISE, shade(BRICK, .92))
def pad_chair(): dining(WOOD, GREEN)
def hanging_ivy(x, y, z, drop, n=5, L=(.5, 1.0), c='#a9643f'):
    with at(x, y, z - drop):
        pot(.13, .18, c, False); [tube([(.12 * math.cos(a), .12 * math.sin(a), .17), (0, 0, min(.6, drop - .05)), (0, 0, drop)], .004, IRON, n=1, res=5) for a in (.3, 2.4, 4.5)]
        bush('ivy', .24, .24, 30, .17, .15); [trail([(.1 * math.cos(a), .1 * math.sin(a), .16), (.21 * math.cos(a), .21 * math.sin(a), .02), (.22 * math.cos(a), .22 * math.sin(a), -.25), (.2 * math.cos(a + .2), .2 * math.sin(a + .2), -rr(*L))], 'ivy', .035, .14, .035) for a in [i * 2 * pi / n for i in range(n)]]

def build():
    planks(W, D, '#a96f45', .15, 1.7, 'y', tone=.1); box(W, D, .02, W / 2, D / 2, -.055, '#5a3c28', 0)
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [head(*q) for q in E_WIN], .32, MORTAR); bricks(0, D, .72, H, BRICK, holes=[(*q, RISE) for q in E_WIN]); [arched(*q) for q in E_WIN]; panelling(0, D, .64, GREEN, 11)
        for u in (2.4, 4.5):
            with at(u, -.01, 1.95): sconce(BRASS, .5)
    with wall('s', W, D):          # u = W - x
        slab(outline(-.3, W + .3, 0, H), [head(*q) for q in S_WIN] + [head(*S_DOOR)], .32, MORTAR); bricks(0, W, .72, H, BRICK, holes=[(*q, RISE) for q in S_WIN + [S_DOOR]]); [arched(*q) for q in S_WIN]; panelling(0, 5.62, .64, GREEN, 9); panelling(6.93, W, .64, GREEN, 1)
        a, b, _, t = S_DOOR; m = (a + b) / 2; window(a, b, 2.3, t, DEEP, 2, 1, arch=RISE, depth=.26, sill=False, trim=0); brick_arch(a, b, t - RISE, RISE, shade(BRICK, .92)); box(1.3, .5, .05, m, .2, -.045, '#b7a694', .008)
        for s, u in ((-1, a), (1, b)): box(.1, .2, t - RISE, u - s * .04, .1, 0, GREEN, .01)
        with at(m, .13, 0):
            for s in (-1, 1): box(.12, .055, 2.2, s * .41, 0, .02, DEEP, .008)
            for z, h in ((.02, .24), (.86, .13), (2.1, .14)): box(.94, .052, h, 0, 0, z, DEEP, .008)
            box(.72, .026, .62, 0, 0, .25, GREEN, .012); box(.5, .04, .42, 0, 0, .35, shade(GREEN, 1.12), .014); box(.026, .036, 1.12, 0, 0, .98, DEEP, .004); box(.74, .036, .026, 0, 0, 1.58, DEEP, .004)
            lathe([(0, 0), (.028, .005), (.028, .03), (0, .05)], .41, -.08, 1.04, BRASS, 14)
        with at(5.38, -.02, 1.55): frame(.34, .46, WOOD, CREAMY, '#7d93a0')
        with at(.55, -.02, 1.35): frame(.5, .66, DARK, CREAMY, RUST)
        with at(.55, -.02, 2.15): frame(.38, .34, WOOD, CREAMY, LEAF)
    with wall('n', W, D):          # brick behind the counter, shelves of books and jars, the slate
        slab(outline(-.3, W + .3, 0, H), [], .2, MORTAR); bricks(1.9, W, 1.0, H, BRICK); glazed(2.0, 5.75, .95, 1.4, '#e9dcc0', .15)
        box(3.85, .44, .88, 3.9, -.22, 0, GREEN, .012); box(3.95, .5, .05, 3.9, -.25, .88, WOOD, .014)
        for i in range(6): u = 2.0 + (i + .5) * 3.75 / 6; box(.54, .024, .64, u, -.45, .13, shade(GREEN, 1.13), .014); lathe([(0, 0), (.013, .004), (.013, .02), (0, .028)], u + .2, -.465, .5, BRASS, 10)
        for z in (1.62, 2.06, 2.5, 2.94):
            with at(3.5, 0, z): shelf(3.0, .26, WOOD, .038, brackets=z < 1.7)
        for u in (2.02, 4.98): box(.045, .27, 1.72, u, -.135, 1.5, WOOD, .008)
        for z, parts in ((1.62, 'jb'), (2.06, 'bj'), (2.5, 'jb'), (2.94, 'bb')):
            for i, p in enumerate(parts):
                with at(2.06 + i * 1.46, -.135, z), put(dens=.8): book_row(1.38, .3, .19, TONES, .96) if p == 'b' else crockery(1.4, .18, 'jjcv' if z < 2 else 'jjv', (CREAMY, '#d9b18c', LEAF, '#e7d3a6', GOLD, '#b9c4b4'))
        with at(5.85, 0, 1.3): chalkboard(.86, 1.35, WOOD, '#3a4440')
        with at(6.82, -.01, 1.45): frame(.5, .64, WOOD, CREAMY, GOLD)
        with at(6.78, -.01, 2.22): frame(.6, .44, DARK, CREAMY, '#a06a5a')
        with at(6.82, -.01, .78): frame(.36, .46, DARK, CREAMY, LEAF)
        with at(.95, 0, 0): bookcase(1.84, 3.16, .36, GREEN, 8, .98, tones=TONES)
    with wall('w', W, D):          # books from the floor to the beams
        slab(outline(-.3, D + .3, 0, H), [], .2, MORTAR); bricks(0, D, 3.1, H, BRICK)
        for i in range(3):
            with at(1.12 + i * 1.86, 0, 0): bookcase(1.8, 3.16, .36, GREEN, 8, .98, tones=TONES)
        with at(5.84 + .47, 0, 0): bookcase(.94, 3.16, .36, GREEN, 8, .98, tones=TONES)
        box(D - .1, .5, .07, D / 2, -.2, 3.24, DEEP, .016); tube([(.2, -.43, 2.72), (6.7, -.43, 2.72)], .014, BRASS, n=1)
        with at(3.05, -.4, 0): library_ladder(2.76, WOOD, .62)
    with at(0, 0, H):
        for i in range(round(D / .2)): box(W + .5, .194, .04, W / 2, (i + .5) * D / round(D / .2), .14, vary('#c79562', .06), .004)
        box(W + .8, D + .8, .03, W / 2, D / 2, .19, '#a8713f', 0)
        for i in range(6): box(.17, D + .1, .2, .45 + i * (W - .9) / 5, D / 2, -.06, vary(DARK, .05), .022, wob=.005)
        box(W, .22, .26, W / 2, 3.45, -.24, DARK, .024, wob=.005)
    # ---- outside: pavement, striped blinds, a golden tree, pumpkins by the door
    with at(7.72, -5, -.05): flags(3.0, 17, '#cdbfb0', row=.55, tone=.08)
    with at(-1.5, -3.3, -.05): flags(9.22, 2.96, '#cdbfb0', row=.55, tone=.08)
    with wall('e', W, D): [striped_awning(a - .2, b + .2, 3.42, .85, .42, (GREEN, CREAMY), 8, y=.36) for a, b, _, _ in E_WIN]
    with wall('s', W, D): [striped_awning(a - .2, b + .2, 3.42, .85, .42, (GREEN, CREAMY), 8, y=.36) for a, b, _, _ in S_WIN]
    with put(layer='stuff'):
        with at(4.0, 5.2, 0):       # the counter
            with put(layer='shell'):
                box(3.3, .6, 1.0, 0, 0, 0, GREEN, .012); box(3.5, .8, .07, 0, 0, 1.0, WOOD, .022); box(3.36, .66, .11, 0, 0, 0, DEEP, .012)
                with at(0, -.3, .1): [(box(.56, .03, .68, (i - 2) * .64, -.012, .08, shade(GREEN, 1.14), .016), box(.42, .03, .52, (i - 2) * .64, -.022, .16, GREEN, .014)) for i in range(5)]
                for s in (-1, 1): box(.03, .46, .68, s * 1.655, 0, .18, shade(GREEN, 1.14), .014)
            with at(-.95, .02, 1.07): pastry_case(1.25, .56, .52, DARK)
            with at(.25, .05, 1.07): espresso('#6e6a64', GREEN)
            with at(.88, .02, 1.07): cake_dome('#c98a4a')
            with at(1.28, .06, 1.07): bouquet('#dfe6da', ('maple', 'yellow'), 7, .2, .06, .2, .12)
            with at(1.5, -.2, 1.07, .3): book_pile(4, TONES)
            for u in (.72, 1.08):
                with at(u, -.24, 1.07): cup(CREAMY)
        for x in (3.5, 4.3, 5.1):
            with at(x, 4.42, 0, rr(-.4, .4)): stool(.7, WOOD, GREEN)
        for u, h, c in ((2.35, .2, CREAMY), (2.62, .26, LEAF), (5.35, .22, GOLD)):
            with at(u, 6.62, .93): jar(c, h, .075)
        with at(4.1, 6.62, .93): [(lambda i: put_at(i * .11, 0, 0, cup, CREAMY))(i) for i in range(5)]
        # the round table in the middle
        rug(2.7, 2.2, '#a8503f', '#d3a868', 3.9, 2.75); flat([[(3.9 + x + .1 * math.cos(k * pi / 2), 2.75 + y + .13 * math.sin(k * pi / 2), .0195) for k in range(4)] for x in (-1.0, -.5, 0, .5, 1.0) for y in (-.72, .72)], GOLD)
        with seat(2), at(3.9, 2.85, 0):
            round_table(.56, .75, WOOD, DARK, .04)
            for a in (.5, 2.1, 3.7, 5.2):
                with at(.84 * math.sin(a), .84 * math.cos(a), 0, -a): pad_chair()
            with at(.05, .14, .75): bouquet('#e9efe6', ('white', 'maple'), 8, .19, .058, .15, .1)
            with at(-.26, .1, .75): candle(.1, .035)
            with at(.28, -.06, .75, .6): cup(CREAMY)
            with at(-.1, -.26, .75, .1): open_book(WINE, 1.05)
            with at(.32, .22, .75, .3): book_pile(3, TONES)
        # the armchairs in the window
        with seat(1):
            with at(6.72, 3.45, 0, -pi / 2): button_sofa(1.75, GREEN, WALNUT, [(-.45, GOLD, .42), (.42, RUST, .4)])
            with at(6.1, 1.25, 0, -2.45): armchair('#a9603c', WALNUT, CREAMY)
            with at(5.62, 2.1, 0): round_table(.3, .5, WOOD, DARK)
            with at(5.55, 2.16, .5): cup(LEAF)
            with at(5.7, 2.0, .5, .5): book_pile(3, TONES)
        with at(6.95, 2.05, 0): shade_lamp(1.6, '#f6dfae', BRASS, k=1.1, r=.24)
        with at(6.9, 4.85, 0): low_table(.42, .42, .5, WOOD)
        with at(6.9, 4.85, .5): shade_lamp(.46, '#f6dfae', GREEN, True, .8, .15)
        with at(6.15, 5.65, 0): round_table(.34, .75, WOOD, DARK)
        with at(6.1, 5.7, .75): candle(.09, .034)
        with at(6.25, 5.55, .75, .3): open_book(GREEN, .85)
        for x, y, t in ((5.62, 5.9, 1.25), (6.5, 6.2, -.6)):
            with at(x, y, 0, t): pad_chair()
        # a table for two under the south window
        with seat(4), at(4.95, .78, 0):
            round_table(.38, .75, WOOD, DARK)
            with at(.68, .1, 0, -pi / 2 - .1): pad_chair()
            with at(-.68, .12, 0, pi / 2 + .12): pad_chair()
            with at(.1, .1, .75): bud_vase('#dfe6da', .15, 'maple', 3, .26)
            with at(-.12, -.12, .75, .2): cup(CREAMY)
            with at(.12, -.16, .75, -.15): open_book(RUST, .8)
        with at(2.75, .72, 0):
            round_table(.36, .75, WOOD, DARK)
            with at(.0, .1, .75): candle(.11, .035)
            with at(-.14, -.1, .75, .4): book_pile(3, TONES)
        with at(3.4, .85, 0, -pi / 2 - .15): pad_chair()
        # the quiet corner among the shelves
        with seat(3):
            with at(1.28, 4.95, 0): plank_table(1.35, .74, .76, WOOD, DARK, 4)
            with at(1.3, 5.72, 0, .05): pad_chair()
            with at(1.0, 4.2, 0, pi - .1): pad_chair()
            with at(.86, 4.78, .76, .15): reading_lamp()
            with at(1.34, 5.08, .76, .04): open_book(GREEN, 1.1)
            with at(1.75, 4.85, .76, .2): book_pile(6, TONES, 1.1)
            with at(1.72, 5.14, .76): cup(CREAMY)
            with at(1.28, 4.72, .76): bud_vase(LEAF, .13, 'maple', 2, .2)
        with at(2.15, 5.95, 0, .2): book_pile(9, TONES, 1.25)
        with at(.72, 3.2, 0, .3): book_pile(7, TONES, 1.25)
        with at(.62, .62, 0): tall_plant(.22, .42, '#b8643c', 1.25, 9, .5)
        with at(2.0, .5, 0): crate(.5, .36, .32); 
        for x, y, z, r in ((1.9, .5, .3, .13), (2.12, .46, .3, .1), (2.02, .62, .3, .08), (2.42, .38, 0, .15)):
            with at(x, y, z, rr(0, 3)): pumpkin(r, vary('#d97c36', .08))
        with at(6.98, .42, 0): tall_plant(.2, .4, GREEN, 1.3, 8, .45)
        with at(7.0, 6.5, 0): tall_plant(.22, .42, '#b8643c', 1.3, 9, .5)
        with at(5.95, 5.1, 0): pass
        for u in (.85, 1.35, 1.85, 2.95, 3.45, 3.95, 5.05, 5.55, 6.05):       # pots and books along the sills
            with at(W + .09, D - u, .73):
                if round(u * 20) % 3 == 1: pot(.075, .12, '#b8643c', False); bush('leaf', .11, .2, 14, .14, .1)
                elif round(u * 20) % 3 == 2: book_pile(3, TONES, .8)
                else: pot(.07, .11, CREAMY, False); bush('fern', .12, .16, 14, .18, .1)
        for x in (4.9, 6.0, 2.7, 3.7):
            with at(x, -.1, .73): pot(.075, .12, '#b8643c', False); bush('leaf', .11, .2, 14, .14, .1, 'geranium' if x > 5 else None, 5, .11)
        # lamps and hanging green
        for x, y, d in ((3.9, 2.85, .85), (2.9, 4.9, .7), (4.1, 4.9, .7), (5.3, 4.9, .7), (1.4, 4.7, .8), (5.8, 1.7, .8), (2.5, 1.6, .8)):
            with at(x, y, 0): globe_lamp(H - .08, d, .16, .9)
        for x, y, d in ((2.55, 3.45, .55), (5.0, 3.45, .5), (6.6, 4.3, .5), (4.15, .55, .5)): hanging_ivy(x, y, H - .1, d + .3)
        for y, L in ((1.1, .9), (3.9, .7), (5.6, 1.0)):
            with at(.2, y, 3.33): bush('ivy', .22, .2, 20, .17, 0); trail([(.05, 0, 0), (.25, .05, -.05), (.3, .08, -.4), (.28, .05, -L)], 'ivy', .032, .14, .05)
        with at(2.6, 6.74, 2.98): pass
        with at(4.7, 6.7, 2.98): trail([(0, 0, 0), (.05, -.16, -.02), (.1, -.2, -.45), (.05, -.2, -.8)], 'ivy', .03, .13, .04)
        with wall('e', W, D): trail([(.2, -.1, 3.42), (1.35, -.13, 3.3), (2.5, -.1, 3.42), (3.5, -.13, 3.3), (4.6, -.1, 3.42), (5.6, -.13, 3.3), (6.7, -.1, 3.42)], 'maple', .085, .2, .06)
        # ---- the street
        with at(10.1, 1.0, 0):
            tube([(0, 0, -.1), (.04, .02, 1.0), (-.05, .04, 2.2), (.03, 0, 3.0)], [.2, .15, .13, .1], '#8a7766', res=12)
            for p in ((-.9, -.9, 4.0), (.8, -.6, 4.2), (-.5, .9, 4.1), (.6, .8, 3.9)): tube([(0, .02, 2.5), (p[0] * .5, p[1] * .5, 3.3), p], [.09, .06, .025], '#8a7766', res=8)
            for i in range(190): d = Vector((rr(-1, 1), rr(-1, 1), rr(-.45, .7))); sprig('maple', (d.x * 1.8, d.y * 1.8, 3.9 + d.z * 1.1), (d.x, d.y, d.z + .3), rr(.5, .75), rr(.85, 1.05), .6)
        with at(10.2, 5.6, 0): street_lamp(3.5)
        flat([[(x + .05 * math.cos(k * pi / 3 + t), y + .035 * math.sin(k * pi / 3 + t), -.045) for k in range(6)] for x, y, t in [(rr(7.9, 10.6), rr(-2, 8), rr(0, 6)) for _ in range(150)] + [(rr(.5, 7), rr(-3, -.6), rr(0, 6)) for _ in range(60)]], GOLD)
        with at(9.0, 3.5, 0):
            round_table(.32, .74, '#4a5a50', IRON)
            for a in (1.2, 4.2):
                with at(.62 * math.sin(a), .62 * math.cos(a), 0, -a): chair(IRON, None, 'slat')
        for x, y, c in ((8.1, 2.4, '#6f8f96'), (8.1, 4.5, '#b8643c'), (1.95, -.75, '#b8643c'), (5.9, -.75, '#6f8f96'), (3.05, -.8, '#b8643c')):
            with at(x, y, 0): pot(.2, .36, c); bush('leaf', .26, .55, 28, .22, .28, 'orange', 12, .2)
def put_at(x, y, z, f, *a):
    with at(x, y, z): f(*a)

ARRIVE = dict(eye=(1.55, .8, 1.62), look=(4.0, 5.0, 1.42), fov=62)
SEATS = [dict(id='window-armchair', n=1, name='The window armchair', kind='Window seating', note='Golden leaves on one side, a sofa full of cushions on the other. Five minutes, you said.', spot=(6.1, 1.25, 1.1), eye=(5.75, .95, 1.24), look=(7.0, 4.0, 1.3), fov=66),
         dict(id='round-table', n=2, name='The round table', kind='Study table', note='In the middle of everything, and the coffee is right there.', spot=(3.9, 2.85, 1.15), eye=(3.45, 1.75, 1.36), look=(4.2, 5.2, 1.35), fov=64),
         dict(id='quiet-corner', n=3, name='The quiet corner', kind='Reading corner', note='A green lamp, a ladder, and more chapters than you have evenings.', spot=(1.28, 4.95, 1.15), eye=(1.5, 5.85, 1.3), look=(1.3, 2.2, 1.3), fov=66),
         dict(id='table-for-two', n=4, name='The table for two', kind='Window seating', note='Watch the dogs go by. They are all on their way somewhere important.', spot=(4.95, .78, 1.1), eye=(5.75, 1.3, 1.32), look=(3.9, -.9, 1.3), fov=66)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(6.3, 5.9, 1.6), look=(1.4, 1.8, 1.3), fov=70), dict(eye=(5.2, 2.2, 1.6), look=(.6, 4.2, 1.5), fov=70)]
