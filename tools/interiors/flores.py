"""Mar de Flores, Cartagena: a tall coral room in an old corner house. The glazed turquoise door is south at the eastern end, as on the front; the wide doors and the grilled windows open east on the street; over the counter on the north side runs a dark wooden gallery full of bougainvillea."""
from kit import *
W, D, H = 7.8, 6.8, 4.1
CORAL, PALE, CREAMY, TEAL, DEEP, TIMBER, WOOD, HONEY, TERRA, PINK, YELLOW, BLUE, RED, COBBLE = '#f09c8e', '#f4aea0', '#f8eedd', '#4fa09a', '#35807c', '#54362c', '#9a6239', '#c68f52', '#c9774a', '#c94f86', '#eebc4e', '#4f8fae', '#d9644a', '#dcb06a'
SUN = dict(dir=(-.64, .34, -.66), power=3.6, color='#ffeac4', angle=3); SKY = ('#eaf2f6', 1.3); FILL = 150; LAMPS = 9
BOUNDS = [(.7, 7.1, .6, 6.0), (8.4, 10.3, .8, 6.2)]
E_DOOR = (2.55, 4.15, 0, 2.62); E_WIN = [(.55, 1.85, .84, 2.5), (4.8, 6.1, .84, 2.5)]; S_DOOR = (1.0, 1.95, 0, 2.5); S_SHUT = (2.95, 4.25, 0, 2.5); S_WIN = (5.25, 6.45, .84, 2.5)
GAL = 2.62; GD = 1.5          # the gallery: how high, how deep
def put_at(x, y, z, f, *a, **k):
    with at(x, y, z): f(*a, **k)
def trim_(a, b, z, t, w=.13):
    """the white plaster border round every opening, as on the front of the house"""
    for s, u in ((-1, a), (1, b)): box(w, .05, t - z + w, u + s * w / 2, -.018, z, CREAMY, .01, wob=.004)
    box(b - a + .001, .05, w, (a + b) / 2, -.018, t, CREAMY, .01, wob=.004)
def boarded(w, h, c=TEAL):
    """half of a double door of upright boards, hinge at x = 0"""
    n = 4
    for i in range(n): box(w / n - .004, .05, h, (i + .5) * w / n, 0, 0, vary(c, .05), .006)
    for s in (-1, 1): [box(w - .03, .02, .11, w / 2, s * .034, z, DEEP, .006) for z in (.14, h * .5, h - .26)]
    lathe([(0, 0), (.026, .005), (.026, .03), (0, .045)], w - .07, -.06, 1.05, BRASS, 14)
def glass_door(w, h):
    """panels below, four panes above, hinge at x = 0"""
    box(w, .05, .86, w / 2, 0, 0, TEAL, .008)
    for s in (-1, 1): [box((w - .3) / 2, .02, .56, w / 2 + k * (w - .18) / 4, s * .03, .15, DEEP, .012) for k in (-1, 1)]
    for u in (.05, w - .05): box(.1, .05, h - .86, u, 0, .86, TEAL, .006)
    box(w, .05, .1, w / 2, 0, h - .1, TEAL, .006); box(.03, .03, h - .95, w / 2, 0, .86, TEAL, .004); box(w - .16, .03, .03, w / 2, 0, 1.64, TEAL, .004)
    for s in (-1, 1): lathe([(0, 0), (.022, .004), (.022, .03), (0, .04)], w - .06, s * .05, 1.02, BRASS, 12)
def wood_grille(a, b, z, t):
    """a turned wooden guard in the window, outside"""
    for k in (0, .33, .67, 1): box(b - a, .05, .05, (a + b) / 2, .34, z + k * (t - z - .05), TIMBER, .008)
    n = round((b - a) / .13); [tube([(a + .03 + i * (b - a - .06) / n, .34, z), (a + .03 + i * (b - a - .06) / n, .34, t)], .014, TIMBER, n=1, res=7) for i in range(n + 1)]
def chair_(k=0): dining(WOOD, (YELLOW, BLUE, PINK, TEAL)[k % 4])
def picture(w, h, k=0):
    """a small bright painting: a house, a sail or a flower"""
    frame(w, h, TIMBER, CREAMY); q = lambda a, b, c, d, t=0: [(a * w, -.0155 - t, b * h), (c * w, -.0155 - t, b * h), (c * w, -.0155 - t, d * h), (a * w, -.0155 - t, d * h)]
    flat([q(-.36, .5, .36, .88)], '#a9d3dc'); flat([q(-.36, .12, .36, .5)], (COBBLE, BLUE, '#8fae6a')[k % 3])
    if k % 3 == 0: flat([q(-.26, .22, .0, .68, .001)], CORAL); flat([q(.02, .22, .28, .6, .001)], YELLOW); flat([q(-.17, .22, -.08, .42, .002), q(.1, .22, .2, .4, .002)], DEEP)
    elif k % 3 == 1: flat([[(-.02 * w, -.0165, .4 * h), (.26 * w, -.0165, .4 * h), (-.02 * w, -.0165, .8 * h)], [(-.05 * w, -.0165, .4 * h), (-.05 * w, -.0165, .72 * h), (-.24 * w, -.0165, .4 * h)]], CREAMY); flat([[(-.26 * w, -.0165, .37 * h), (-.18 * w, -.0165, .28 * h), (.2 * w, -.0165, .28 * h), (.28 * w, -.0165, .37 * h)]], RED)
    else: flat([[(.16 * w * math.cos(i * 2 * pi / 5 + d), -.0165, .56 * h + .16 * w * math.sin(i * 2 * pi / 5 + d)) if d else (.3 * w * math.cos(i * 2 * pi / 5 + .3), -.0165, .56 * h + .3 * w * math.sin(i * 2 * pi / 5 + .3)) for i in range(5) for d in (0, .9)]], PINK); flat([[(.07 * w * math.cos(i * pi / 5), -.0175, .56 * h + .07 * w * math.sin(i * pi / 5)) for i in range(10)]], YELLOW)
def flowering(L, n, drop=.5, y=0):
    """bougainvillea tumbling over a rail that runs along x at z = 0, its front to -y"""
    for i in range(n):
        x = rr(-L / 2, L / 2); t = rr(0, 1) ** 1.6; sprig('leaf' if i % 4 == 0 else 'whitebou' if math.sin(x * 2.1 + 1) > .55 else 'bougain', (x, y - .06 - .1 * math.sin(t * 2.4) - rr(0, .1), .16 - t * drop), (rr(-.4, .4), -.8, .7 - t * 1.1), rr(.22, .34), rr(.9, 1.05), .6)
def palm_(r, h, c, size, n=8):
    pot(r, h, c); [sprig('palm', (.03 * math.cos(i * 2.4), .03 * math.sin(i * 2.4), h * .9 + (i % 3) * size * .16), (math.cos(i * 2.4) * .34 * (i / n), math.sin(i * 2.4) * .34 * (i / n), 1), size * rr(.85, 1.1), rr(.86, 1.04), .6) for i in range(n)]
def awning(u0, u1, z, run, drop): striped_awning(u0, u1, z, run, drop, (YELLOW, '#fbf4e4'), y=.3)

def build():
    motif_tiles(W, D, .36, [CREAMY, '#e9d3b2'], (TEAL, '#e59a72', YELLOW))
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(*q) for q in E_WIN] + [outline(E_DOOR[0], E_DOOR[1], .001, E_DOOR[3])], .3, CORAL)
        for q in E_WIN: a, b, z, t = q; window(a, b, z, t, TEAL, 2, 3, depth=.22, sill=False, trim=0); trim_(a, b, z, t); box(b - a + .4, .52, .07, (a + b) / 2, .0, z - .07, CREAMY, .014)
        wood_grille(*E_WIN[0])
        a, b, _, t = E_DOOR; trim_(a, b, 0, t); box(b - a, .36, .04, (a + b) / 2, .14, -.035, '#d8c6a8', .008)
        for s, u in ((-1, a), (1, b)): box(.06, .3, t, u - s * .03, .14, 0, TEAL, .006)
        with at(a + .05, .3, .01, pi - 1.45): boarded(.74, t - .03)
        with at(b - .05, .3, .01, 1.45): boarded(.74, t - .03)
        for u in (2.2, 4.48):
            with at(u, -.01, 1.9): sconce(IRON, .5)
        for u, z_, w, h, k in ((3.35, 2.98, .6, .5, 1), (2.55, 3.02, .42, .42, 2), (4.15, 3.02, .42, .42, 0)):
            with at(u, -.004, z_): picture(w, h, k)
    with wall('s', W, D):          # u = W - x
        box(1.5, .03, 2.7, 3.6, .2, 0, DEEP, .004)
        slab(outline(-.3, W + .3, 0, H), [outline(S_DOOR[0], S_DOOR[1], .001, S_DOOR[3]), outline(S_SHUT[0], S_SHUT[1], .001, S_SHUT[3]), outline(*S_WIN)], .3, CORAL)
        a, b, _, t = S_DOOR; trim_(a, b, 0, t); box(b - a, .36, .04, (a + b) / 2, .14, -.035, '#d8c6a8', .008)
        for s, u in ((-1, a), (1, b)): box(.05, .2, t, u - s * .025, .1, 0, TEAL, .006)
        with at(a + .04, .1, .01): glass_door(b - a - .08, t - .03)
        a, b, _, t = S_SHUT; trim_(a, b, 0, t); m = (a + b) / 2
        with at(a, .08, .01): boarded(m - a - .004, t - .01)
        with at(b, .08, .01, pi), at(0, 0, 0): boarded(m - a - .004, t - .01)
        a, b, z, t = S_WIN; window(a, b, z, t, TEAL, 2, 3, depth=.22, sill=False, trim=0); trim_(a, b, z, t); box(b - a + .4, .52, .07, (a + b) / 2, 0, z - .07, CREAMY, .014)
        for u, z_, w, h, k in ((2.45, 1.35, .42, .54, 2), (4.75, 1.4, .4, .5, 1), (2.45, 2.02, .42, .42, 0), (7.15, 1.5, .46, .56, 0)):
            with at(u, -.004, z_): picture(w, h, k)
    with wall('n', W, D):          # the coffee wall, under the gallery
        slab(outline(-.3, W + .3, 0, H), [], .2, CORAL)
        box(3.8, .44, .88, 3.7, -.22, 0, WOOD, .012); box(3.9, .5, .05, 3.7, -.25, .88, HONEY, .014)
        nx = 24; s = 3.8 / nx
        for i in range(nx):       # a strip of painted tiles behind the cupboard
            for j in range(2): x = 1.8 + i * s; z = .94 + j * s; c = (CREAMY, '#dff0ea')[(i + j) % 2]; box(s - .004, .014, s - .004, x + s / 2, -.008, z, c, .002); flat([[(x + s / 2 + s * .36 * math.cos(k * pi / 2), -.0165, z + s / 2 + s * .36 * math.sin(k * pi / 2)) for k in range(4)]], (TEAL, '#e0885e', YELLOW)[(i + 2 * j) % 3])
        for i in range(6): u = 1.8 + (i + .5) * 3.8 / 6; box(.55, .024, .64, u, -.45, .13, TEAL, .014); lathe([(0, 0), (.013, .004), (.013, .02), (0, .028)], u + .2, -.465, .5, BRASS, 10)
        for z, k in ((1.5, 'jcb'), (1.92, 'vjc'), (2.28, 'jj')):
            with at(3.35, 0, z): shelf(2.8, .26, HONEY, .038)
            with at(2.0, -.135, z), put(dens=.8): crockery(2.7, .18, k, (CREAMY, TEAL, TERRA, YELLOW, '#f0a8a0', BLUE))
        with at(5.35, -.004, 1.42): chalkboard(.66, .96, WOOD, '#3f4a4a')
        for u, z_, w, h, k in ((.62, 1.35, .5, .62, 1), (1.25, 1.35, .46, .56, 2), (6.25, 1.35, .48, .6, 0), (6.95, 1.3, .5, .66, 2), (1.6, 2.95, .5, .62, 0), (6.2, 2.95, .5, .62, 1)):
            with at(u, -.004, z_): picture(w, h, k)
        for a, b in ((2.5, 3.45), (4.35, 5.3)):     # shuttered doors up on the gallery
            box(b - a + .2, .03, 1.36, (a + b) / 2, -.012, GAL + .02, CREAMY, .008); [(box((b - a) / 2 - .02, .03, 1.24, (a + b) / 2 + s * (b - a) / 4, -.035, GAL + .04, TEAL, .006), [box((b - a) / 2 - .12, .012, .04, (a + b) / 2 + s * (b - a) / 4, -.055, GAL + .14 + j * .085, DEEP, .003) for j in range(13)]) for s in (-1, 1)]
    with wall('w', W, D):          # pictures over the long flowery bench
        slab(outline(-.3, D + .3, 0, H), [], .2, CORAL)
        for u, z_, w, h, k in ((1.5, 1.35, .56, .7, 0), (2.3, 1.3, .7, .86, 1), (3.1, 1.35, .56, .7, 2), (3.85, 1.38, .5, .62, 0), (1.9, 2.4, .5, .6, 2), (2.72, 2.42, .62, .56, 0), (3.5, 2.4, .5, .6, 1), (4.65, 1.5, .46, .58, 2)):
            with at(u, -.004, z_): picture(w, h, k)
    # ---- turquoise beams under pale boards
    with at(0, 0, H - .02), put(dens=.99): planks(W, D, '#f4e6cf', .2, 2.2, 'y', z=.06, tone=.04)
    box(W + .5, D + .5, .03, W / 2, D / 2, H + .06, '#efe0c8', 0)
    for i in range(7): box(W + .1, .15, .2, W / 2, .55 + i * .96, H - .2, vary(TEAL, .04), .014, wob=.005)
    for y in (.05, D - .05): box(W, .1, .24, W / 2, y, H - .24, TEAL, .012)
    # ---- the gallery
    y0 = D - GD; box(W, GD, .06, W / 2, D - GD / 2, GAL - .06, '#7a5038', .006); box(W, .13, .24, W / 2, y0, GAL - .24, TIMBER, .016, wob=.005); box(W, .2, .05, W / 2, y0 - .02, GAL, TIMBER, .012)
    for i in range(10): box(.1, GD - .1, .14, .4 + i * (W - .8) / 9, D - GD / 2, GAL - .2, TIMBER, .01)
    with at(0, y0, GAL + .04):
        for a, b in ((.02, 2.6), (2.6, 5.2), (5.2, W - .02)): spindles(a, b, 0, .84, TIMBER, 0, .125, .1)
    for x in (.9, 2.1, 5.9, 7.0):     # brackets
        with at(x, y0, 0): box(.13, .13, 2.4, 0, .02, 0, TIMBER, .02, wob=.004) if x in (.9, 7.0) else None; [log((s * .05, .02, 1.95), (s * .42, .02, 2.38), .042, TIMBER) for s in (-1, 1)] if x in (.9, 7.0) else None
    # ---- outside: the pavement, the front, the awning, the flowered balcony above
    with at(W + .3, -2.4, -.04): flags(3.0, 11.6, COBBLE, row=.24, tone=.12)
    with at(-1.4, -2.4, -.04): flags(W + 1.7, 2.1, COBBLE, row=.24, tone=.12)
    with wall('e', W, D), at(0, .3, 0, pi):
        for q in E_WIN + [E_DOOR]: a, b, z, t = -q[1], -q[0], q[2], q[3]; trim_(a, b, z, t, .15); z and box(b - a + .44, .24, .08, (a + b) / 2, -.1, z - .08, CREAMY, .014)
        box(2.6, .3, 4.3, 1.55, .15, 0, CORAL, .004)
        for u in (-2.2, -4.48):
            with at(u, -.01, 2.0): sconce(IRON, .5)
    with wall('e', W, D): awning(.3, 6.45, 3.1, 1.25, .52)
    with at(W + .3, 0, 3.36):
        box(1.15, D + 4.6, .16, .55, D / 2, 0, TIMBER, .014); [box(1.1, .09, .1, .55, -2 + i * .9, -.09, TIMBER, .01) for i in range(13)]
        with at(1.1, D / 2, .14, pi / 2): spindles(-D / 2 - 2.2, D / 2 + 2.2, 0, .9, TIMBER, 0, .16, .1)
    # ---- furniture
    with put(layer='stuff'):
        with at(W / 2, y0 - .02, GAL + .84): flowering(W - .3, 200, .95)
        with at(W + 1.42, D / 2, 4.3, pi / 2): flowering(D + 3.6, 190, 1.2)
        with at(3.7, 4.95, 0):      # the counter
            with put(layer='shell'):
                box(3.2, .6, .98, 0, 0, 0, WOOD, .012); box(3.42, .82, .08, 0, 0, .98, HONEY, .026); box(3.24, .64, .1, 0, 0, 0, TIMBER, .012); nx = 15; s = 3.16 / nx
                for i in range(nx):
                    for j in range(4): x = -1.58 + i * s; z = .12 + j * s * .98; box(s - .005, .014, s * .98 - .005, x + s / 2, -.306, z, (CREAMY, '#dff0ea')[(i + j) % 2], .002); flat([[(x + s / 2 + s * .4 * (1 if k % 2 == 0 else .42) * math.cos(k * pi / 4), -.3145, z + s / 2 + s * .4 * (1 if k % 2 == 0 else .42) * math.sin(k * pi / 4)) for k in range(8)]], (TEAL, '#e0785a', YELLOW)[(i + j) % 3])
                for q in (-1, 1): box(.03, .5, .8, q * 1.61, 0, .13, TEAL, .014)
            with at(-.85, .02, 1.06): pastry_case(1.2, .56, .5, '#7a5236')
            with at(.25, .05, 1.06): espresso('#9a958a', TIMBER)
            with at(.86, .0, 1.06): cake_dome('#e0a24c')
            put_at(1.3, .02, 1.06, fruit, .22, 15)
            for u in (.58, 1.06): put_at(u, -.26, 1.06, cup, CREAMY)
        for x in (3.3, 4.15, 5.0): put_at(x, 4.2, 0, stool, .7, WOOD, (BLUE, RED, YELLOW)[int(x) % 3])
        for u, h, c in ((2.0, .24, CREAMY), (2.25, .18, TEAL), (5.35, .22, YELLOW)): put_at(u, D - .26, .93, jar, c, h, .075)
        # the round table under the basket lamps
        with seat(2), at(4.05, 2.45, 0):
            round_table(.6, .75, HONEY, TIMBER, .04)
            for k, a in enumerate((.5, 2.05, 3.7, 5.25)):
                with at(.86 * math.cos(a), .86 * math.sin(a), 0, a - pi / 2): chair_(k)
            with at(.1, .16, .75): bouquet(TEAL, ('hibiscus', 'bougain', 'whitebou'), 7, .2, .065, .22, .1)
            with at(-.3, .06, .75, .2): book_pile(3, [TEAL, YELLOW, CORAL, BLUE])
            with at(-.08, -.26, .75, .05): open_book(TEAL, .95)
            with at(.34, -.1, .75): cup(CREAMY)
        # the long bench, all cushions
        with seat(3), at(.42, 2.75, 0, pi / 2):
            with put(layer='shell'): box(3.5, .68, .42, 0, 0, 0, CREAMY, .04); box(3.56, .74, .045, 0, -.01, .4, HONEY, .014)
            with put(layer='shell'): [box(.5, .016, .24, (i - 2.5) * .57, -.345, .08, TEAL, .01) for i in range(6)]
            for i in range(3): soft(1.14, .64, .14, (i - 1) * 1.15, -.01, .43, vary('#7fbdb4', .03), e=5, puff=.15)
            for u, c, s in ((-1.48, YELLOW, .46), (-1.02, PINK, .42), (-.56, CREAMY, .38), (.5, BLUE, .44), (.98, '#ef9a62', .4), (1.46, PINK, .46)): cushion(c, u, .18, .57, s, rr(-.12, .12), -.28)
        with at(1.42, 2.35, 0): round_table(.4, .68, HONEY, TIMBER)
        with at(1.5, 2.55, .68): bud_vase(CORAL, .15, 'hibiscus', 2, .24)
        with at(1.28, 2.22, .68): cup(CREAMY)
        with at(1.56, 2.18, .68, .5): book_pile(2, [BLUE, YELLOW])
        with at(2.05, 1.95, 0, -pi / 2 - .5): chair_(1)
        # beside the open doors
        with seat(1), at(6.7, 4.15, 0):
            round_table(.42, .75, HONEY, TIMBER)
            with at(-.68, .02, 0, pi / 2 + .05): chair_(0)
            with at(.0, .7, 0, .08): chair_(2)
            with at(.14, .12, .75): bud_vase(CREAMY, .15, 'bougain', 3, .22)
            with at(-.14, .14, .75): cup(TEAL)
            with at(-.04, -.16, .75, -pi / 2 + .15): open_book(CORAL, .9)
        with at(6.75, 1.45, 0):
            round_table(.4, .75, HONEY, TIMBER)
            with at(-.68, .05, 0, pi / 2 - .1): chair_(3)
            with at(.0, -.68, 0, pi): chair_(1)
            with at(.05, .05, .75): bud_vase(YELLOW, .15, 'hibiscus', 2, .24)
        put_at(.6, 5.95, 0, palm_, .26, .46, TERRA, 1.5, 9); put_at(.55, .55, 0, palm_, .24, .44, TERRA, 1.35, 8); put_at(5.95, .5, 0, tall_plant, .2, .4, TEAL, 1.2, 8, .5); put_at(7.25, 5.65, 0, palm_, .24, .44, TERRA, 1.4, 8); put_at(2.55, .45, 0, palm_, .2, .38, YELLOW, 1.05, 7)
        for a, b, _, _ in E_WIN: put_at(W + .05, D - (a + b) / 2, .84, fruit, .2, 14) if a < 2 else put_at(W + .05, D - (a + b) / 2, .84, pot, .09, .15, TEAL, False)
        with at(W - (S_WIN[0] + S_WIN[1]) / 2 - .3, -.05, .84): pot(.08, .14, TERRA, False); bush('leaf', .12, .2, 12, .15, .1, 'hibiscus', 3, .13)
        with at(W - (S_WIN[0] + S_WIN[1]) / 2 + .3, -.05, .84): pot(.07, .12, YELLOW, False); bush('fern', .12, .16, 12, .17, .1)
        with at(W + .05, D - 5.45, .99): bush('leaf', .13, .22, 12, .16, 0, 'bougain', 4, .14)
        for x, y, z, d, r in ((3.6, 2.9, 4.0, 1.5, .36), (4.55, 2.1, 4.0, 1.75, .32), (1.4, 2.4, 4.0, 1.7, .3), (6.7, 4.1, 4.0, 1.75, .26), (6.7, 1.45, 4.0, 1.75, .26), (3.0, 5.0, GAL - .06, .42, .2), (4.4, 5.0, GAL - .06, .42, .2)):
            with at(x, y, 0): woven(z, d, r, r * .9, '#cf9f5c', 1.0)
        put_at(5.6, 3.0, 0, ceiling_fan, H - .1, .45, .62, TIMBER)
        # ---- the street corner table
        with seat(4), at(9.7, 1.95, 0):
            round_table(.42, .76, HONEY, IRON)
            with at(-.05, .72, 0, .1): chair(RED, None, 'loop')
            with at(-.72, -.05, 0, pi / 2): chair(BLUE, None, 'loop')
            with at(.12, .12, .76): bud_vase(CREAMY, .15, 'hibiscus', 2, .24)
            with at(-.14, .12, .76): cup(CREAMY)
            with at(-.05, -.16, .76, -pi / 2 + .1): open_book(TEAL, .9)
        with at(9.35, 5.5, 0):
            round_table(.4, .76, HONEY, IRON)
            with at(.0, -.7, 0, pi): chair(BLUE, None, 'loop')
            with at(-.1, .7, 0, .1): chair(RED, None, 'loop')
        for x, y, s in ((8.5, .2, 1.5), (8.5, 6.7, 1.5), (10.3, 3.9, 1.2), (10.4, -.8, 1.3)): put_at(x, y, 0, palm_, .26, .48, TERRA, s, 9)

ARRIVE = dict(eye=(6.45, .8, 1.64), look=(3.0, 4.9, 1.72), fov=66)
SEATS = [dict(id='open-doors', n=1, name='By the open doors', kind='Window seating', note='The whole street walks past your table, humming. You do not have to hum back.', spot=(6.7, 4.15, 1.1), eye=(5.95, 4.3, 1.32), look=(8.6, 3.3, 1.2), fov=70),
         dict(id='round-table', n=2, name='The round table', kind='Study table', note='Under the slow fan, with a hibiscus that takes itself very seriously.', spot=(4.05, 2.45, 1.15), eye=(4.25, 1.55, 1.38), look=(3.7, 5.0, 1.62), fov=68),
         dict(id='flower-bench', n=3, name='The cushioned bench', kind='Reading corner', note='Every cushion a different colour, and petals drifting down from the balcony.', spot=(.6, 2.75, 1.0), eye=(.75, 2.5, 1.26), look=(5.4, 3.6, 1.45), fov=68),
         dict(id='street-table', n=4, name='The corner table', kind='Outdoor table', note='One red chair, one blue. Yellow stripes overhead, warm stones underfoot.', spot=(9.7, 1.95, 1.1), eye=(9.0, 1.45, 1.34), look=(11.0, 3.5, 1.24), fov=68)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(1.0, 5.0, 1.6), look=(6.6, 1.2, 1.6), fov=70), dict(eye=(10.3, 5.0, 1.6), look=(8.0, 2.4, 1.8), fov=70)]
