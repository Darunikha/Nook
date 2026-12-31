"""Mưa Nhỏ, Hanoi: the ground floor of a tall yellow house in the Old Quarter, small rain outside. The street doors are south, the pavement with the low stools is east."""
from kit import *
W, D, H = 6.8, 7.0, 3.35
YELLOW, OLD, CREAMY, GREEN, WOOD, DARK, BEAM, POT, RED, TEAL, GOLD = '#e6bd6c', '#cf9354', '#f0dcae', '#4f8468', '#8d4d2c', '#5f3422', '#6b432b', '#bd6a42', '#c8473a', '#4a9a94', '#dda944'
SUN = None; SKY = ('#dfe6e2', 1.5); FILL = 78; LAMPS = 13
BOUNDS = [(.5, 6.3, .5, 6.4), (7.2, 9.4, .6, 6.3)]

def louvres(u, z, w, h, side):
    """one green shutter folded back against the wall; side 1 opens to the right"""
    with at(u, -.035, z):
        if side < 0: S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0))
        shutter(w, h, GREEN)
def street_door(w, h, c=GREEN):
    """half of the street door: glass above, a panel below, hinge at x = 0"""
    for u in (.045, w - .045): box(.09, .05, h, u, 0, 0, c, .006)
    for z, t in ((0, .16), (.86, .12), (h - .1, .1)): box(w - .16, .048, t, w / 2, 0, z, c, .006)
    box(w - .18, .02, .72, w / 2, 0, .15, shade(c, .85), .004); box(w - .3, .036, .5, w / 2, 0, .25, c, .012); box(.022, .03, h - 1.05, w / 2, 0, .96, c, .003)
    for i in (1, 2): box(w - .16, .03, .022, w / 2, 0, .98 + (h - 1.08) * i / 3, c, .003)
    lathe([(0, 0), (.022, .004), (.022, .03), (0, .045)], w - .045, -.075, 1.04, BRASS, 12); box(.05, .02, h, w, .03, 0, c, .002)

def build():
    motif_tiles(W, D, .34, ['#efe0bd', '#e6d2a6'], ('#6f9279', '#c98a55', '#efe0bd'))
    e_open = [(.8, 2.5, .82, 2.55), (3.0, 4.4, 0, 2.55), (4.95, 6.35, .82, 2.55)]; s_open = [(1.0, 2.75, 0, 2.42), (3.95, 5.55, .85, 2.42)]
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(a, b, z if z else .001, t) for a, b, z, t in e_open] + [outline(a, b, 2.66, 3.02) for a, b, z, t in e_open], .34, YELLOW)
        for a, b, z, t in e_open:
            if z: window(a, b, z, t, GREEN, 2, 1, depth=.25, trim=.09, inner=GREEN)
            else: box(.09, .3, 2.6, a - .02, .1, 0, GREEN, .008); box(.09, .3, 2.6, b + .02, .1, 0, GREEN, .008); box(b - a + .24, .3, .1, (a + b) / 2, .1, 2.54, GREEN, .008)
            window(a, b, 2.66, 3.02, GREEN, 4, 1, depth=.25, sill=False, trim=.0)
        louvres(.72, .84, .56, 1.7, -1); louvres(2.58, .84, .3, 1.7, 1); louvres(4.86, .84, .32, 1.7, -1); louvres(6.42, .84, .5, 1.7, 1)
        patches(.1, 6.9, .15, 3.0, OLD, 9, [(a, b, z, 3.05) for a, b, z, t in e_open], y=.004, tight=True)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(1.0, 2.75, .001, 2.42), outline(1.0, 2.75, 2.54, 2.96), outline(3.95, 5.55, .85, 2.42), outline(3.95, 5.55, 2.54, 2.96)], .34, YELLOW)
        window(3.95, 5.55, .85, 2.42, GREEN, 2, 1, depth=.25, trim=.09, inner=GREEN)
        for a, b in ((1.0, 2.75), (3.95, 5.55)): window(a, b, 2.54, 2.96, GREEN, 4, 1, depth=.25, sill=False, trim=0)
        for u in (.98, 2.77): box(.1, .3, 2.46, u, .1, 0, GREEN, .008)
        box(1.95, .3, .1, 1.875, .1, 2.42, GREEN, .008)
        with at(1.03, .18, 0): street_door(.84, 2.42)
        with at(2.72, .18, 0): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); street_door(.84, 2.42)
        louvres(3.87, .87, .5, 1.55, -1); louvres(5.63, .87, .5, 1.55, 1)
        patches(.1, 6.7, .15, 3.0, OLD, 8, [(a, b, z, 3.0) for a, b, z, t in s_open], y=.004, tight=True)
    for side, m, w in (('e', 3.7, 1.36), ('s', 1.875, 1.72)):     # stone sills under the doors
        with wall(side, W, D): box(w + .1, .44, .05, m, .19, -.045, '#d9c6a4', .006)
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [], .2, YELLOW); patches(.1, 1.1, .4, 3.0, OLD, 3, y=.004); patches(4.9, 6.7, .3, 3.0, OLD, 4, y=.004)
        with put(layer='shell'):       # the dresser behind the counter
            box(4.0, .48, .88, 2.75, -.24, 0, WOOD, .012); box(4.1, .54, .05, 2.75, -.27, .88, DARK, .014)
            for i in range(6): box(.58, .024, .64, .75 + (i + .5) * 4.0 / 6, -.485, .14, shade(WOOD, 1.1), .012); box(.42, .02, .48, .75 + (i + .5) * 4.0 / 6, -.5, .22, shade(WOOD, .88), .01)
        for z, L, u in ((1.42, 2.3, 1.95), (1.85, 2.3, 1.95), (2.28, 2.3, 1.95)):
            with at(u, 0, z): shelf(L, .25, DARK, .035)
            with at(u - L / 2 + .06, -.125, z + .002), put(dens=.8): crockery(L - .12, .2, 'jcjv' if z < 2 else 'vjtv', ('#f0e3c6', '#5f8f9c', '#c98a55', '#7f9f7a', '#d9b45c', '#b5533c'))
        with at(3.95, -.03, 1.3): chalkboard(.98, 1.3, DARK)
        with at(5.55, -.02, 1.5): frame(.62, .8, DARK, '#efdcb0', '#7fa08a')
        with at(6.25, -.02, 1.72): frame(.4, .5, DARK, '#efdcb0', '#c98a55')
        with at(5.55, 0, 2.62), put(dens=.8): shelf(1.2, .22, DARK, .03); 
        for u, h, r, c in ((5.1, .3, .09, '#5f8f9c'), (5.45, .22, .08, '#f0e3c6'), (5.95, .28, .085, '#7f9f7a')):
            with at(u, -.12, 2.622): vase(c, h, r)
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .2, YELLOW); patches(.1, 6.9, .3, 3.05, OLD, 9, y=.004); panelling(.3, 3.9, 1.0, GREEN, 6)
        for u, z, w, h, c in ((.75, 1.55, .46, .6, '#7fa08a'), (1.35, 1.75, .38, .48, '#c98a55'), (1.33, 1.3, .32, .38, '#7f9fae'), (1.9, 1.5, .52, .68, '#b5bf8a')):
            with at(u, -.02, z): frame(w, h, DARK, '#efdcb0', c)
        with at(3.1, 0, 1.6): shelf(1.15, .22, DARK, .032)
        with at(3.1, 0, 2.05): shelf(1.15, .22, DARK, .032)
        with at(2.58, -.11, 1.602), put(dens=.8): book_row(.62, .24, .16, ['#8d4438', '#4f7f6a', '#c9983f', '#5a6f86', '#e0cda0'])
        with at(3.42, -.12, 1.602): vase('#5f8f9c', .22, .075)
        with at(2.62, -.12, 2.052), put(dens=.8): crockery(.95, .16, 'vtv', ('#f0e3c6', '#5f8f9c', '#7f9f7a'))
        with at(4.95, 0, 0): bookcase(1.2, 1.5, .3, WOOD, 4, .92, tones=['#8d4438', '#4f7f6a', '#c9983f', '#5a6f86', '#e0cda0', '#a8643f'])
        with at(4.62, -.16, 1.55): vase('#f0e3c6', .34, .11)
        with at(5.1, -.16, 1.55): teapot('#5f8f9c', 1.2)
        with at(5.35, -.16, 1.55): cup('#f0e3c6', saucer=False)
        with at(4.95, -.02, 2.0): frame(.8, .58, DARK, '#efdcb0', '#7fa08a')
    with at(0, 0, H):
        box(W + .8, D + .8, .03, W / 2, D / 2, .16, '#c9a06a', 0)
        for i in range(round(D / .2)): box(W + .4, .19, .03, W / 2, (i + .5) * .2, .12, vary('#b98a55', .08), .003)
        for i in range(8): box(.13, D + .2, .17, .35 + i * (W - .7) / 7, D / 2, -.04, vary(BEAM, .06), .018, wob=.006)
        for y in (2.35, 4.65): box(W + .1, .2, .24, W / 2, y, -.24, vary(BEAM, .05), .024, wob=.008)
    skirting(W, D, DARK, (('e', 2.95, 4.45), ('s', .95, 2.8)))
    # ---- outside: the wet pavement, its kerb and the road; the front of the house with its awning
    with at(7.14, -5.0, -.03): flags(3.1, 16.0, '#c2b3a2', row=.52, tone=.1)
    box(.18, 16, .16, 10.3, 3, -.17, '#a89c90', .015); box(7, 26, .03, 13.9, 3.5, -.17, '#9a9298', 0)
    with at(-1.2, -3.4, -.03): flags(8.3, 3.05, '#c2b3a2', row=.52, tone=.1)
    with wall('e', W, D), at(0, .34, 0):
        slab(outline(-1.4, D + .34, 0, 5.4), [outline(a, b, z if z else .001, t) for a, b, z, t in e_open] + [outline(a, b, 2.66, 3.02) for a, b, z, t in e_open], .04, YELLOW)
        with at(0, .04, 0, pi):
            patches(-7.2, 1.3, .2, 3.1, OLD, 20, [(-b, -a, z, 3.05) for a, b, z, t in e_open], tight=True)
            for a, b, z, t in e_open:
                q = z if z else .06; w = .5 if z else .42; louvres(-b - .05, q, w, t - q, -1); louvres(-a + .05, q, w, t - q, 1)
            box(9.0, .16, .2, -3.2, -.08, 3.32, '#d9b57a', .03); box(9.0, .24, .06, -3.2, -.12, 3.52, '#e6c78e', .02); box(8.8, .05, .3, -3.2, -.02, -.02, '#a87a52', .01)
        striped_awning(.35, 6.75, 3.18, 1.55, .62, ('#3f8a68', '#f1ead6'), y=.06)
    # ---- furniture
    with put(layer='stuff'):
        with at(2.85, 5.05, 0):       # the counter of carved dark wood that you see from the street
            with put(layer='shell'):
                box(3.4, .62, .98, 0, 0, 0, WOOD, .012); box(3.46, .68, .1, 0, 0, 0, DARK, .012); box(3.62, .8, .06, 0, 0, .98, '#a8643c', .018); box(3.44, .03, .16, 0, -.33, .8, DARK, .006); frieze(3.4, .9, '#b06a3e', -.36)
                for i in range(5): u = (i + .5) * 3.3 / 5 - 1.65; box(.56, .03, .6, u, -.315, .14, DARK, .016); box(.44, .03, .46, u, -.33, .21, shade(WOOD, 1.12), .014)
                for s in (-1, 1): box(.03, .42, .66, s * 1.71, 0, .14, DARK, .014)
            with at(-.95, .02, 1.04): pastry_case(1.2, .54, .5, '#5a3826')
            with at(.32, .04, 1.04): espresso('#c9c6ba', '#8d4d2c')
            for u in (.92, 1.1, 1.28):
                with at(u, -.14, 1.04): phin(1.15)
            with at(1.18, .16, 1.04): box(.52, .2, .02, 0, 0, 0, DARK, .004); [lathe([(0, 0), (.03, 0), (.036, .09), (.032, .09), (0, .02)], u, 0, .02, '#dfe7e2', 16) for u in (-.17, -.06, .06, .17)]
            with at(1.58, -.02, 1.04): vase('#f0e3c6', .2, .06); [sprig('tulip', (.01 * i, 0, .16), (.5 * math.cos(i * 2.1), .5 * math.sin(i * 2.1), 1), .3, 1, .4) for i in range(4)]
        for u, z in ((3.3, .935), (3.6, .935)):
            with at(u + .9, 6.72, z): jar('#c98a55', .2, .07, DARK)
        with at(1.2, 6.7, .935): teapot('#b9bdb8', 1.5)
        with at(1.75, 6.72, .935): dripper(2, DARK)
        for x in (2.0, 3.0, 3.9):
            with at(x, 4.3, 0, rr(-.4, .4)): square_stool(.62, .3, '#96552f')
        with seat(1), at(5.85, 5.35, 0):       # by the big window with the shutters
            plank_table(.72, .8, .74, '#9a5c36', DARK, 4)
            with at(-.02, .72, 0, .06): dining(DARK, '#4f8468', 'splat')
            with at(.02, -.72, 0, pi + .1): dining(DARK, '#4f8468', 'splat')
            with at(.16, .16, .74): vase('#f0e3c6', .2, .06); [sprig('tulip', (.012 * i, 0, .16), (.55 * math.cos(i * 1.4), .55 * math.sin(i * 1.4), 1), .29, 1, .4) for i in range(5)]
            with at(-.16, .02, .74): phin(1.1)
            with at(.05, -.2, .74, .15): open_book('#c8473a', .95)
        with seat(2), at(3.1, 2.75, 0):         # the long table under the lanterns
            plank_table(1.95, .82, .75, '#9a5c36', DARK, 5)
            for x, y, t in ((-.55, .74, .06), (.5, .74, -.08), (-.5, -.74, pi - .1), (.52, -.74, pi + .1)):
                with at(x, y, 0, t): dining(DARK, '#c8473a' if x * y > 0 else '#4f8468', 'splat')
            with at(-.1, .1, .75): bouquet('#5f8f9c', ('rose', 'white'), 9, .19, .06, .13, .12)
            with at(-.62, .1, .75, .3): book_pile(4, ['#8d4438', '#4f7f6a', '#c9983f', '#5a6f86'])
            with at(.46, .12, .75): phin(1.1)
            with at(.72, .02, .75): cup('#f0e3c6')
            with at(.42, -.18, .75, -.1): open_book('#4f7f6a', 1)
            with at(-.42, -.18, .75, .1): open_book('#8d4438', 1)
        with seat(3), at(.46, 2.0, 0, pi / 2):   # the quiet corner: a long bench against the green panels
            with put(layer='shell'): box(2.9, .56, .4, 0, 0, 0, WOOD, .012); [box(.84, .02, .28, (i - 1) * .94, -.29, .06, shade(WOOD, 1.12), .012) for i in range(3)]
            for i in range(3): soft(.95, .54, .12, (i - 1) * .955, -.01, .4, vary('#e3cf9f', .03), e=5, puff=.16)
            for u, c, s in ((-1.2, RED, .42), (-.8, '#e8d6a4', .36), (.0, TEAL, .4), (.62, GOLD, .38), (1.15, GREEN, .42)): cushion(c, u, .14, .54, s, rr(-.12, .12), -.28)
        with at(1.35, 1.75, 0): round_table(.36, .7, '#9a5c36', DARK)
        with at(1.52, 1.52, .7): shade_lamp(.3, '#f3cf86', BRASS, True, .6, .1)
        with at(1.2, 1.62, .7): cup('#5f8f9c')
        with at(1.3, 1.96, .7, 1.3): book_pile(2, ['#4f7f6a', '#c9983f'])
        with at(2.02, 1.62, 0, -pi / 2 + .1): dining(DARK, RED, 'splat')
        with at(5.95, 1.5, 0):                  # the little table inside the front window
            plank_table(.7, .7, .7, '#9a5c36', DARK, 4)
            with at(-.05, .62, 0): square_stool(.44, .32, '#96552f')
            with at(-.62, .02, 0, .2): square_stool(.44, .32, '#96552f')
            with at(.08, .1, .7): vase('#7f9f7a', .18, .06); [sprig('tulip', (0, 0, .15), (.5 * math.cos(i * 2.1), .5 * math.sin(i * 2.1), 1), .27, 1, .4) for i in range(3)]
            with at(-.15, -.12, .7): phin(1.05)
        # lanterns: silk ones in the windows and over the long table, a big woven shade by the counter
        for x, y, d, r, c in ((6.25, 5.9, .5, .16, RED), (6.25, 4.75, .62, .14, GOLD), (6.3, 3.3, .42, .17, RED), (6.25, 2.0, .55, .14, TEAL), (6.25, 1.05, .42, .16, RED), (3.95, 2.8, .72, .17, TEAL), (2.45, 2.7, .62, .19, RED), (3.2, 3.15, .42, .14, GOLD), (4.9, .5, .42, .16, GOLD), (.75, .6, .72, .15, GOLD), (1.0, 3.1, .55, .16, RED)):
            with at(x, y, 0): silk_lantern(H - .05, d, r, c, .62)
        for x in (1.85, 3.75):
            with at(x, 5.0, 0): woven(H - .1, .62, .3, .24, '#cf9f5c', 1.0)
        # ---- outside
        with seat(4), at(8.05, 3.2, 0):         # low stools under the awning
            square_stool(.42, .56, '#96552f')
            with at(-.02, .62, 0, .1): square_stool(.3, .32, '#8a4f30')
            with at(.1, -.62, 0, -.2): square_stool(.3, .32, '#8a4f30')
            with at(-.1, .08, .42): phin(1.1)
            with at(.14, -.06, .42): cup('#f0e3c6')
        with at(8.2, 5.35, 0):
            square_stool(.42, .56, '#96552f')
            with at(-.1, .6, 0, .3): square_stool(.3, .32, '#8a4f30')
            with at(.55, -.1, 0, .1): square_stool(.3, .32, '#8a4f30')
            with at(.02, .02, .42): phin(1.1)
        with at(9.45, 1.0, 0, pi / 2 - .12, 1, .0, .06): bicycle('#4b4540'); [sprig('rose' if i % 2 else 'white', (.56 + rr(-.1, .1), rr(-.13, .13), .95), (rr(-.5, .5), rr(-.5, .5), 1), .19, 1, .4) for i in range(9)]
        for y, d, r, c in ((6.0, .3, .15, GOLD), (4.55, .34, .17, RED), (2.4, .32, .17, RED), (.95, .3, .15, TEAL)):
            with at(7.72, y, 0): silk_lantern(2.92, d, r, c, .55)
        tube([(9.7, 6.7, -.1), (9.62, 6.74, 1.2), (9.74, 6.66, 2.4), (9.6, 6.8, 3.6)], [.2, .14, .12, .1], '#7a6048', res=12)      # a street tree, and another further down
        tube([(9.75, -1.6, -.1), (9.85, -1.55, 1.3), (9.7, -1.65, 2.5), (9.85, -1.5, 3.7)], [.18, .13, .12, .09], '#7a6048', res=12)
        for cx, cy, n in ((9.5, 6.7, 120), (9.8, -1.6, 90)):
            for i in range(n): d = Vector((rr(-1, 1), rr(-1, 1), rr(-.55, .7))); sprig('leaf', (cx + d.x * 1.5, cy + d.y * 1.5, 3.5 + d.z * 1.0), (d.x, d.y, d.z + .3), rr(.42, .64), rr(.75, 1.0) + d.z * .1, .6)
        # ---- green things
        with at(.5, 6.45, 0): tall_plant(.2, .36, '#5f8f9c', 1.15, 8, .5)
        with at(6.35, 6.6, 0): tall_plant(.18, .34, POT, 1.0, 7, .4)
        with at(.42, .32, 0): tall_plant(.17, .32, POT, .95, 7, .45)
        with at(3.3, .32, 0): pot(.17, .32, POT); bush('fern', .34, .6, 26, .4, .28)
        with at(6.42, 4.27, 0): pot(.13, .26, POT); bush('leaf', .2, .44, 24, .2, .22)
        for y, k in ((5.8, 'fern'), (4.9, 'leaf'), (1.8, 'fern'), (1.0, 'leaf')):
            with at(6.96, y, .82): pot(.075, .13, POT, False); bush(k, .12, .2, 14, .16, .11)
        for u, s in ((1.0, 1), (3.0, 1)):
            with at(u, 6.86, 2.32): pot(.07, .1, POT, False); trail([(.0, -.04, .1), (.06, -.16, .02), (.1, -.18, -.3), (.08, -.16, -.7 * s)], 'ivy', .035, .13, .04)
        trail([(6.68, 6.8, 3.12), (6.66, 5.6, 3.16), (6.68, 4.6, 3.1), (6.66, 3.7, 3.16), (6.68, 2.6, 3.12), (6.66, 1.6, 3.16), (6.68, .4, 3.1)], 'ivy', .036, .17, .07)
        trail([(.1, 3.95, 3.1), (.12, 4.7, 3.05), (.1, 5.6, 3.1), (.12, 6.3, 2.7), (.14, 6.5, 2.0)], 'ivy', .036, .17, .07); trail([(6.62, 2.32, 3.1), (6.6, 2.3, 2.3), (6.62, 2.36, 1.6)], 'ivy', .04, .15, .05)
        with at(7.5, 6.55, 0): tall_plant(.22, .4, POT, 1.25, 9, .6)
        with at(7.45, 4.25, 0): pot(.17, .32, POT); bush('fern', .36, .6, 26, .44, .28)
        with at(7.45, 2.28, 0): pot(.16, .3, POT); bush('leaf', .28, .6, 34, .26, .26)
        with at(7.5, .2, 0): tall_plant(.2, .38, '#5f8f9c', 1.1, 8, .55)
        trail([(7.3, -.5, .1), (7.26, -.45, 1.2), (7.32, -.5, 2.2), (7.28, -.1, 2.95), (7.3, .5, 3.35)], 'ivy', .034, .2, .1); trail([(7.32, -.4, 1.6), (7.34, -.4, 2.5), (7.32, .0, 3.1), (7.34, .8, 3.42), (7.36, 2.0, 3.6)], 'bloom', .06, .3, .12)

ARRIVE = dict(eye=(4.95, .62, 1.62), look=(2.7, 5.0, 1.2), fov=58)
SEATS = [dict(id='shutter-window', n=1, name='The shutter window', kind='Window seating', note='Lanterns at your shoulder, and the whole wet street to look at.', spot=(5.85, 5.35, 1.15), eye=(5.25, 6.05, 1.3), look=(6.75, 3.5, 1.15), fov=64),
         dict(id='lantern-table', n=2, name='The lantern table', kind='Study table', note='Wide enough for every page. The coffee drips while you think.', spot=(3.1, 2.75, 1.15), eye=(3.55, 1.75, 1.32), look=(2.7, 5.0, 1.12), fov=62),
         dict(id='quiet-corner', n=3, name='The quiet corner', kind='Sofa corner', note='A lamp, some cushions, and the rain going on without you.', spot=(.6, 2.0, 1.15), eye=(.68, 1.5, 1.24), look=(4.6, 3.6, 1.12), fov=64),
         dict(id='low-stools', n=4, name='The low stools', kind='Outdoor seating', note='Knees up, umbrella down. The awning keeps you dry.', spot=(8.05, 3.2, .85), eye=(7.72, 4.0, 1.06), look=(9.0, .6, 1.08), fov=68)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(.8, 6.0, 1.6), look=(5.2, 1.4, 1.1), fov=66), dict(eye=(9.6, 6.0, 1.6), look=(7.2, 1.5, 1.3), fov=66)]
