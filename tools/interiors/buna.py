"""Buna Bet, Addis Ababa: a round house of ochre clay under a cone of thatch. The plank door is south, the wide opening and its windows look east over the veranda to the garden; coffee is made on the north side, a curved bench runs along the west."""
from kit import *
W, D, H = 8.0, 8.0, 3.6; CX, CY, R, N = 4.0, 4.0, 3.72, 16
CLAY, CREAMY, TIMBER, POLE, WOOD, HONEY, STRAW, TERRA, RED, GREEN, GOLD, EARTH, GRASS = '#d9925f', '#f3e4c6', '#6d4630', '#8a5d3e', '#93603c', '#bb8350', '#c9a061', '#c0693f', '#b8483a', '#5f8a66', '#e0b04c', '#c99a72', '#9fb06c'
TOP = 2.78; PITCH = .66; roof = lambda r: TOP + PITCH * (R + .06 - r)
SUN = dict(dir=(-.66, .32, -.56), power=3.4, color='#ffe9c2', angle=4); SKY = ('#e9f0ea', 1.25); FILL = 140; LAMPS = 9
BOUNDS = [(1.3, 6.7, 1.7, 6.3), (2.3, 5.7, .8, 7.0), (7.9, 13.4, 1.6, 6.8)]
CH = 2 * R * math.tan(pi / N); ang = lambda i: -pi / 2 + i * 2 * pi / N
WIN = {1: (-.5, .5, .92, 1.92), 15: (-.5, .5, .92, 1.92), 3: (-.58, .58, .8, 2.02), 5: (-.58, .58, .8, 2.02)}; FRONT = (-.46, .46, 0, 2.08); OPEN = (-.68, .68, 0, 2.16)

@contextmanager
def side(i, r=R):
    """stand before wall number i, counted anticlockwise from the door"""
    a = ang(i)
    with at(CX + r * math.cos(a), CY + r * math.sin(a), 0, a - pi / 2): yield
def put_at(x, y, z, f, *a, **k):
    with at(x, y, z): f(*a, **k)
def plank_door(w, h, c=WOOD):
    """old boards with a carved panel, hinge at x = 0"""
    for i in range(5): box(w / 5 - .004, .05, h, (i + .5) * w / 5, 0, 0, vary(c, .07), .006)
    for s in (-1, 1):
        for z in (.12, h * .46, h - .2): box(w - .06, .03, .1, w / 2, s * .035, z, shade(c, .85), .008)
        flat([[(w / 2 + .15 * math.cos(k * pi / 8) * (1 if k % 2 == 0 else .6), s * .034, h * .72 + .15 * math.sin(k * pi / 8) * (1 if k % 2 == 0 else .6)) for k in range(16)][::-s]], GOLD)
    tube([(w - .08, -.05, .95), (w - .08, -.1, 1.0), (w - .08, -.1, 1.12), (w - .08, -.05, 1.17)], .012, IRON, n=2)
def chair_(k=0): dining(WOOD, (RED, GREEN, GOLD, '#56707a')[k % 4])
def low_stool(h=.4, r=.19): disc(r, .05, 0, 0, h - .05, HONEY, .014, 30); [tube([(r * .6 * math.cos(a), r * .6 * math.sin(a), h - .04), (r * .95 * math.cos(a), r * .95 * math.sin(a), 0)], .024, WOOD, n=1) for a in (.6, 2.17, 3.74, 5.31)]
def cini(n=3, r=.09):
    for i in range(n):
        with at(r * math.cos(i * 2 * pi / n + .4), r * math.sin(i * 2 * pi / n + .4), 0): cup(CREAM, saucer=i == 0, handle=False, s=.8)
def clay_jar(h, r, c): lathe([(0, 0), (r * .55, 0), (r, h * .4), (r * .95, h * .58), (r * .45, h * .84), (r * .55, h), (r * .46, h), (r * .36, h * .84), (0, h * .7)], 0, 0, 0, c, 26)

def build():
    # ---- the floor: stones laid in rings
    disc(R + .3, .02, CX, CY, -.03, '#a07a58', 0, 48)
    for j in range(8):
        a, b = j * .49, (j + 1) * .49; n = max(3, round(2 * pi * (a + .3) / .62)); o = rr(0, 1)
        for i in range(n):
            p, q = (i + o) * 2 * pi / n, (i + 1 + o) * 2 * pi / n; g = .008; m = 5; r0, r1 = a + g, b - g; e = g / max(.25, (a + b) / 2)
            flat([[(CX + r1 * math.cos(p + e + (q - p - 2 * e) * t / m), CY + r1 * math.sin(p + e + (q - p - 2 * e) * t / m), 0) for t in range(m + 1)] + ([(CX + r0 * math.cos(q - e - (q - p - 2 * e) * t / m), CY + r0 * math.sin(q - e - (q - p - 2 * e) * t / m), 0) for t in range(m + 1)] if r0 > .05 else [(CX, CY, 0)])], vary('#cf9f78', .09))
    # ---- the walls
    for i in range(N):
        holes = [outline(*WIN[i])] if i in WIN else [outline(FRONT[0], FRONT[1], .001, FRONT[3])] if i == 0 else [outline(OPEN[0], OPEN[1], .001, OPEN[3], .0)] if i == 4 else []; w = CH / 2
        with side(i):
            slab(outline(-w - .06, w + .06, 0, TOP), holes, .3, CLAY, up=.1); zigzag(-w, w, 2.26, .2)
            if i in WIN:
                a, b, z, t = WIN[i]; window(a, b, z, t, TIMBER, 2, 2, depth=.2, sill=False, trim=0); box(b - a + .26, .52, .07, 0, .0, z - .07, HONEY, .016, wob=.005); box(b - a + .3, .1, .12, 0, -.015, t, TIMBER, .014, wob=.005)
                for s in (-1, 1): box(.1, .08, t - z, s * (b + .05), -.015, z, TIMBER, .012, wob=.004)
            if i not in (0, 4, 7, 8, 9): zigzag(-w, w, .5, .17)
            if i == 0:
                for s in (-1, 1): box(.11, .36, 2.1, s * .5, .12, 0, TIMBER, .014, wob=.005)
                box(1.3, .36, .15, 0, .12, 2.06, TIMBER, .016)
                with at(-.43, .1, .01): plank_door(.86, 2.02)
            if i == 4:
                for s in (-1, 1): box(.13, .36, 2.18, s * .74, .12, 0, TIMBER, .016, wob=.006)
                box(1.7, .36, .17, 0, .12, 2.14, TIMBER, .018); box(1.4, .36, .04, 0, .14, -.035, '#b08a68', .008)
            if i in (2, 3, 4, 5, 6):
                with at(0, .3, 0, pi): zigzag(-w - .05, w + .05, 2.24, .2); zigzag(-w - .05, w + .05, .5, .17) if i != 4 else None
    for s in (-1, 1):       # the two leaves of the garden door, folded back on the veranda
        with at(CX + R + .32, CY + s * .7, .01, s * .16): plank_door(.64, 2.06)
    # ---- what hangs on them
    with side(2):
        with at(0, 0, 2.02): kilim(.8, 1.15)
    with side(6):
        for z in (1.15, 1.55, 1.95):
            with at(0, 0, z): shelf(1.1, .2, HONEY, .04)
        for z, L in ((1.15, ((-.36, .22, .08, TERRA), (-.08, .28, .09, '#8a4a34'), (.22, .18, .07, CREAMY), (.42, .2, .06, '#3a3436'))), (1.55, ((-.38, .18, .07, '#56707a'), (-.12, .24, .08, TERRA), (.2, .28, .085, GOLD))), (1.95, ((-.3, .2, .08, '#8a4a34'), (.02, .16, .07, GREEN), (.32, .2, .08, TERRA)))):
            for x, h, r, c in L: put_at(x, -.11, z, clay_jar, h, r, c)
    for i, L in ((14, ((-.3, 1.72, .22), (.22, 1.9, .17), (.12, 1.35, .25), (-.38, 1.2, .16))), (10, ((-.32, 1.85, .2), (.26, 1.72, .26), (-.18, 1.35, .2)))):
        with side(i):
            for x, z, r in L: put_at(x, -.004, z, sefed, r)
    with side(12):
        with at(0, 0, 2.12): kilim(1.02, .95)
    with side(11):
        put_at(-.25, -.004, 1.55, frame, .5, .46, TIMBER, CREAMY, GREEN); put_at(.33, -.004, 1.72, sefed, .2)
    with side(13):
        put_at(.25, -.004, 1.5, frame, .44, .56, TIMBER, CREAMY, RED); put_at(-.34, -.004, 1.75, sefed, .21)
    for i in (7, 8, 9):       # the coffee wall: shelves of pots, a low cupboard
        with side(i):
            box(CH - .02, .4, .86, 0, -.2, 0, WOOD, .012); box(CH + .04, .46, .05, 0, -.22, .86, HONEY, .014)
            for s in (-1, 1): box(CH / 2 - .1, .024, .64, s * CH / 4, -.41, .12, HONEY, .014); lathe([(0, 0), (.014, .004), (.014, .02), (0, .03)], s * .12, -.43, .5, IRON, 10)
            for z, k in ((1.3, 'jcb'), (1.72, 'jcv'), (2.12, 'jjv')):
                with at(0, 0, z): shelf(CH - .14, .24, HONEY, .04)
                with at(-CH / 2 + .14, -.12, z), put(dens=.8): crockery(CH - .32, .16, k, (CREAMY, TERRA, '#8a4a34', GOLD, GREEN, '#d8b48c')) if z < 2 else None
                if z > 2: [put_at(x, -.12, z, clay_jar, h, r, c) for x, h, r, c in ((-.45, .16, .07, TERRA), (-.16, .13, .08, '#8a4a34'), (.16, .15, .06, CREAMY), (.44, .16, .075, '#3a3436'))]
    for i in (3, 13): 
        with side(i + .5), at(0, -.02, 1.72): sconce(IRON, .5)
    # ---- the roof: poles to a point, hoops, straw
    ring = lambda r, z, t, c: tube([(CX + r * math.cos(k * pi / 20), CY + r * math.sin(k * pi / 20), z) for k in range(40)], t, c, closed=True, n=1, res=7)
    east = lambda a: abs((a + pi) % (2 * pi) - pi) < .66      # where the veranda roof takes over
    with put(dens=.99):
        for i in range(240):
            a = i * 2 * pi / 240; r1 = 3.9 if east(a) else 4.62; P = lambda r: (CX + r * math.cos(a), CY + r * math.sin(a), roof(r) + .05 + rr(-.008, .008)); tube([P(.1), P(r1 * .5), P(r1)], [.012, .034, .062], vary(STRAW, .12), n=1, res=6, flat=.7, wob=.004)
    for i in range(32):
        a, b = i * pi / 16, (i + 1) * pi / 16; r1 = 3.95 if east((a + b) / 2) else 4.6; A, B = [(CX + r1 * math.cos(q), CY + r1 * math.sin(q), roof(r1) + .1) for q in (a, b)]; C = (CX, CY, roof(0) + .1); sheet(lambda s, t, A=A, B=B, C=C: (Vector(A).lerp(Vector(B), s)).lerp(Vector(C), t * .99), 1, 2, '#a98048', thick=.03)
    for i in range(24): a = (i + .5) * 2 * pi / 24; log((CX + 3.85 * math.cos(a), CY + 3.85 * math.sin(a), roof(3.85) - .07), (CX + .16 * math.cos(a), CY + .16 * math.sin(a), roof(.16) - .07), .045, vary(POLE, .07))
    for r in (.75, 1.35, 1.95, 2.55, 3.15): ring(r, roof(r) - .005, .018, '#a87a4c')
    ring(R - .03, TOP - .06, .07, POLE); ring(.3, roof(.3) - .15, .05, TIMBER); disc(.3, .06, CX, CY, roof(.3) - .17, TIMBER)
    # ---- the veranda: thatch on carved posts, a stone floor, and the garden round it
    zv = lambda x: 2.86 - .13 * (x - 7.4)
    with put(dens=.99):
        for i in range(120):
            a = -.66 + i * 1.32 / 119; r1 = min(7.1 / math.cos(a), 3.35 / max(.01, abs(math.sin(a)))); P = lambda r: (CX + r * math.cos(a), CY + r * math.sin(a), zv(CX + r * math.cos(a)) + rr(-.008, .008)); tube([P(3.8), P((3.8 + r1) / 2), P(r1)], [.036, .048, .06], vary(STRAW, .12), n=1, res=6, flat=.7, wob=.004)
    for i in range(8):
        A = lambda s, i=i: -.67 + (i + s) * 1.34 / 8
        def F(s, t): a = A(s); r1 = min(7.1 / math.cos(a), 3.35 / max(.01, abs(math.sin(a)))); r = 3.8 + (r1 - 3.8) * t; return Vector((CX + r * math.cos(a), CY + r * math.sin(a), zv(CX + r * math.cos(a)) + .07))
        sheet(F, 2, 2, '#a98048', thick=.03)
    for i in range(9): a = -.6 + i * .15; r1 = min(6.9 / math.cos(a), 3.2 / max(.01, abs(math.sin(a)))); log((CX + 3.8 * math.cos(a), CY + 3.8 * math.sin(a), zv(CX + 3.8 * math.cos(a)) - .1), (CX + r1 * math.cos(a), CY + r1 * math.sin(a), zv(CX + r1 * math.cos(a)) - .1), .05, vary(POLE, .06))
    PX = 10.75
    for y in (.95, 2.95, 5.05, 7.05):
        box(.17, .17, 2.26, PX, y, 0, POLE, .03, wob=.008)
        for s in (-1, 1): log((PX, y + s * .05, 1.8), (PX, y + s * .4, 2.2), .045, TIMBER)
    log((PX, .6, 2.28), (PX, 7.4, 2.28), .075, TIMBER)
    for y in (.95, 7.05): log((7.6, y, 2.45), (PX, y, 2.28), .065, TIMBER)
    with at(7.3, .55, -.03): flags(3.75, 6.9, '#d8b898', row=.5, tone=.09)
    box(.22, 7.1, .1, 11.1, 4.0, -.1, '#c9a888', .03, wob=.008)
    box(11.9, 12.6, .04, 10.8, 4.0, -.13, GRASS, .01)
    for x, y, r, c in ((11.9, 4.4, .34, 0), (12.5, 4.1, .3, 1), (13.0, 4.55, .36, 0), (13.9, 4.0, .3, 1), (14.6, 4.3, .36, 0)): disc(r, .03, x, y, -.1, vary('#d9c0a0', .06), .01, 11, wob=.02)
    # ---- furniture
    with put(layer='stuff'):
        with at(4.15, 6.1, 0):      # the counter
            with put(layer='shell'):
                box(2.6, .56, .96, 0, 0, 0, WOOD, .012); box(2.8, .78, .08, 0, 0, .96, HONEY, .028, wob=.006)
                with at(0, -.3, 0): [box(2.56 / 15 - .006, .028, .84, -1.28 + (k + .5) * 2.56 / 15, 0, .06, vary(WOOD, .08), .005) for k in range(15)]; zigzag(-1.26, 1.26, .64, .18, y=-.02)
            with at(-.55, .04, 1.04): espresso('#8a8378', TIMBER)
            with at(.15, .02, 1.04): basket(.17, .09); pastries(6, .22, .2)
            put_at(.55, .08, 1.04, jebena, 1.05)
            with at(.82, -.1, 1.04): cini(4, .1)
            with at(1.16, .05, 1.04): bouquet(TERRA, ('daisy', 'white'), 6, .2, .065, .26, .1)
            put_at(-1.12, .02, 1.04, clay_jar, .28, .11, TERRA)
        for x in (3.5, 4.35): put_at(x, 5.42, 0, stool, .68, WOOD)
        # the coffee ceremony: a low tray of little cups, the pot on its coals, grass strewn on the floor
        with at(2.35, 5.75, 0, .5):
            disc(.78, .012, 0, 0, .002, '#b7bf74', .004, 40); low_table(.74, .46, .3, TIMBER)
            with at(0, 0, .3):
                for k in range(8): put_at(-.28 + (k % 4) * .17, -.1 + (k // 4) * .17, 0, cup, CREAM, saucer=False, handle=False, s=.72)
            with at(.58, .18, 0): lathe([(0, 0), (.12, 0), (.1, .1), (.15, .2), (.13, .2), (.08, .12), (0, .12)], 0, 0, 0, TERRA, 24); disc(.12, .02, 0, 0, .17, '#e2703a', .004, 20, glow=1.6); put_at(0, 0, .2, jebena, 1.25)
            with at(-.02, .62, 0): low_stool(.34, .18)
            with at(-.62, .2, 0): lathe([(0, 0), (.07, 0), (.05, .05), (.09, .13), (.08, .13), (0, .08)], 0, 0, 0, '#8a4a34', 20); STEAM.append([round(q, 3) for q in S['m'] @ Vector((0, 0, .15))])
        # the big round table under the woven lamps
        rug(2.7, 2.7, RED, GOLD, 4.35, 3.75, True); flat([[(4.35 + 1.0 * math.cos(k * pi / 8 + d), 3.75 + 1.0 * math.sin(k * pi / 8 + d), .0165) if t == 0 else (4.35 + .74 * math.cos(k * pi / 8 + d2), 3.75 + .74 * math.sin(k * pi / 8 + d2), .0165) for t, d, d2 in ((0, -.13, 0), (0, .13, 0), (1, 0, 0))] for k in range(16)], CREAMY); flat([[(4.35 + .64 * (1 if k % 2 == 0 else .7) * math.cos(k * pi / 12), 3.75 + .64 * (1 if k % 2 == 0 else .7) * math.sin(k * pi / 12), .0165) for k in range(24)]], GREEN)
        with seat(2), at(4.35, 3.75, 0):
            disc(.62, .05, 0, 0, .7, HONEY, .014, 44); lathe([(0, 0), (.3, 0), (.28, .05), (.1, .12), (.08, .4), (.14, .6), (.24, .7), (0, .7)], 0, 0, 0, WOOD, 28)
            for k, a in enumerate((.35, 1.95, 3.5, 5.05)):
                with at(.88 * math.cos(a), .88 * math.sin(a), 0, a - pi / 2): chair_(k)
            with at(.02, .1, .75): bouquet(CREAMY, ('daisy',), 6, .2, .065, .26, .1)
            put_at(-.32, .18, .75, jebena, .9)
            with at(-.3, -.14, .75): cini(3, .075)
            with at(.3, -.2, .75, .3): open_book(GREEN, .95)
            with at(.34, .2, .75, .4): book_pile(2, [RED, GREEN, GOLD])
        # the curved bench against the clay, all cushions
        with seat(3):
            for k, i in enumerate((11, 12, 13)):
                with side(i):
                    with put(layer='shell'): box(1.37, .58, .4, 0, -.29, 0, CLAY, .04, wob=.006); box(1.36, .62, .05, 0, -.3, .38, HONEY, .016)
                    soft(1.28, .56, .12, 0, -.3, .42, (GREEN, RED, '#c98a3c')[k], e=5, puff=.15)
                    for u, c, s in ((-.42, GOLD, .4), (.02, (CREAMY, GREEN, CREAMY)[k], .36), (.42, (RED, '#56707a', GREEN)[k], .4)): cushion(c, u, -.12, .54, s, rr(-.12, .12), -.28)
        for x, y, r in ((1.42, 4.35, .36), (1.5, 2.95, .34)):
            with at(x, y, 0): mesob(r, .54)
        with at(1.38, 4.3, .555): cini(3, .085)
        put_at(1.56, 4.5, .555, jebena, .8)
        with at(1.5, 2.95, .555): bud_vase(CREAMY, .14, 'daisy', 3, .22)
        with at(2.12, 3.35, 0): low_stool(.42, .2)
        with at(2.1, 4.75, 0): low_stool(.42, .2)
        # the table at the garden window
        with seat(1), at(6.42, 5.15, 0, pi / 8 * 0):
            round_table(.42, .75, HONEY, TIMBER)
            with at(-.68, -.1, 0, pi / 2 + .15): chair_(1)
            with at(-.05, .7, 0, .1): chair_(2)
            with at(.12, .1, .75): bud_vase(TERRA, .15, 'coffee', 3, .26)
            with at(-.16, .08, .75): cup(CREAM, handle=False)
            with at(-.05, -.18, .75, -pi / 2 + .25): open_book(RED, .9)
        with at(6.35, 2.6, 0):
            round_table(.4, .75, HONEY, TIMBER)
            with at(-.66, .1, 0, pi / 2 - .1): chair_(0)
            with at(-.05, -.68, 0, pi - .2): chair_(3)
            with at(.05, .05, .75): bud_vase(GREEN, .15, 'daisy', 3, .24)
        for i, kind, c in ((1, 'coffee', TERRA), (15, 'fern', CREAMY), (3, 'coffee', '#8a4a34'), (5, 'fern', TERRA)):
            with side(i):
                with at(-.3, -.02, .92 if i in (1, 15) else .8): pot(.08, .13, c, False); bush(kind, .12, .2, 12, .17, .1)
                with at(.28, -.02, .92 if i in (1, 15) else .8): clay_jar(.18, .07, '#3a3436' if i % 2 else TERRA)
        for x, y, r, h, n in ((2.05, 1.6, .22, .42, 9), (6.05, 1.55, .2, .38, 8), (1.62, 6.55, .2, .4, 8)): put_at(x, y, 0, tall_plant, r, h, TERRA, 1.3, n, .5)
        with at(6.45, 6.35, 0): pot(.24, .42, '#8a4a34'); bush('coffee', .34, .9, 34, .3, .34)
        with at(5.55, 1.05, 0): basket(.2, .28)
        with at(2.75, .95, 0): clay_jar(.56, .2, TERRA)
        with at(3.05, 1.3, 0): clay_jar(.34, .14, '#3a3436')
        for x, y, z, d, r in ((4.0, 3.55, 5.1, 2.35, .36), (4.75, 4.15, 4.9, 1.95, .3), (1.75, 3.7, 3.9, 1.35, .26), (3.45, 6.0, 4.0, 1.45, .24), (4.8, 6.0, 4.0, 1.45, .24), (6.3, 5.0, 3.6, 1.15, .22), (6.3, 2.75, 3.6, 1.15, .22)):
            with at(x, y, 0): woven(z, d, r, r * .8, '#cf9f5c', 1.0)
        for i, L in ((2, .5), (6, .8), (10, .7), (14, .6), (8, .7)):      # green trailing down from the top of the wall
            with side(i): trail([(-CH / 2, -.08, 2.56), (-.2, -.12, 2.5), (.3, -.1, 2.58), (CH / 2, -.1, 2.48)], 'ivy', .05, .15, .05); [trail([(u, -.1, 2.5), (u + .04, -.13, 2.5 - L * .5), (u, -.1, 2.5 - L * q)], 'ivy', .05, .14, .035) for u, q in ((-.6, 1), (.62, .8))]
        # ---- the veranda
        with at(9.25, 5.75, 0):
            plank_table(1.5, .7, .74, HONEY, WOOD, 4); put_at(.1, .05, .74, jebena, 1.1)
            with at(-.3, .0, .74): cini(3, .1)
            for x, y in ((-.5, -.65), (.15, -.68), (.6, .62), (-.4, .64)): put_at(x, y, 0, low_stool, .44, .18)
        with at(9.3, 2.0, 0):
            round_table(.42, .75, HONEY, TIMBER)
            with at(.0, .7, 0, .05): chair_(0)
            with at(-.68, -.1, 0, pi / 2): chair_(1)
            with at(.05, .05, .75): bud_vase(CREAMY, .15, 'daisy', 3, .24)
        with at(8.25, 1.35, 0): pot(.22, .38, TERRA); bush('coffee', .32, .8, 30, .3, .3)
        with at(8.25, 6.75, 0): pot(.22, .38, TERRA); bush('fern', .3, .5, 26, .34, .3)
        for y in (1.95, 6.05):
            with at(10.45, y, 1.72): lathe([(0, 0), (.1, .01), (.16, .12), (.15, .18), (0, .14)], 0, 0, 0, '#c79a5c', 22); [tube([(.14 * math.cos(a), .14 * math.sin(a), .17), (0, 0, .5)], .005, '#b99a6a', n=1, res=5) for a in (.3, 2.4, 4.5)]; bush('fern', .3, .3, 26, .28, .14, droop=.3)
        # ---- the garden table, under the acacia
        with seat(4), at(13.0, 3.1, -.09):
            mesob(.5, .58)
            put_at(.14, .22, .59, jebena, 1.05)
            with at(.2, -.16, .595): cini(3, .1)
            for a in (.5, 1.75, 2.9, 5.2): put_at(.86 * math.cos(a), .86 * math.sin(a), 0, low_stool, .42, .2)
            with at(-.2, .0, .595, -pi / 2 + .3): open_book(GREEN, .8)
        with at(14.6, 5.4, -.1): acacia(3.5, 2.2)
        with at(15.2, .2, -.1): acacia(3.7, 2.2)
        with at(12.0, 1.6, -.1): basket(.24, .34)
        for x, y, h in ((15.9, 2.2, 1.3), (15.9, 3.6, 1.1), (15.9, 7.2, 1.4), (14.4, 8.2, 1.3), (12.4, 8.6, 1.4), (13.4, -1.2, 1.3), (11.6, -1.5, 1.4), (10.0, 8.8, 1.2), (9.6, -1.1, 1.2)):
            with at(x, y, -.1): bush('coffee', .7, h, 62, .46, 0)
        for x, y in ((11.5, .5), (11.5, 7.5), (12.3, 6.6), (14.9, 1.7), (11.5, 5.6), (15.2, 4.4), (13.9, 6.9), (12.6, .2), (14.2, 1.0)):
            with at(x, y, -.1): [sprig('daisy', (rr(-.28, .28), rr(-.28, .28), 0), (rr(-.2, .2), rr(-.2, .2), 1), rr(.36, .5), 1, .5) for _ in range(5)]; bush('fern', .26, .24, 9, .26, 0)

ARRIVE = dict(eye=(3.55, 1.05, 1.62), look=(4.75, 5.3, 1.62), fov=66)
SEATS = [dict(id='garden-window', n=1, name='The garden window', kind='Window seating', note='Coffee bushes on the other side of the glass. It does not get fresher than this.', spot=(6.42, 5.15, 1.1), eye=(5.6, 4.95, 1.34), look=(7.6, 5.0, 1.24), fov=68),
         dict(id='round-table', n=2, name='The round table', kind='Study table', note='Under the point of the roof, where the whole house seems to lean in and listen.', spot=(4.35, 3.75, 1.15), eye=(4.1, 2.85, 1.36), look=(4.45, 6.0, 1.4), fov=66),
         dict(id='curved-bench', n=3, name='The curved bench', kind='Reading corner', note='Warm clay at your back, cushions all round, and coffee being poured from a height.', spot=(.95, 3.9, 1.0), eye=(.98, 3.7, 1.24), look=(4.9, 4.9, 1.25), fov=68),
         dict(id='acacia-table', n=4, name='Under the acacia', kind='Outdoor table', note='Three cups, a patch of shade, and hills that have been doing this for centuries.', spot=(13.0, 3.1, .95), eye=(12.0, 2.75, 1.26), look=(15.6, 4.3, 1.2), fov=68)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(5.9, 6.0, 1.6), look=(1.6, 2.6, 1.5), fov=70), dict(eye=(14.8, 4.2, 1.6), look=(8.0, 3.6, 1.5), fov=66)]
