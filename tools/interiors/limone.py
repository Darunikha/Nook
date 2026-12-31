"""Casa del Limone, Val d'Orcia: a farmhouse café in late afternoon sun. The front door is south, the pergola and the hills are east."""
from kit import *
W, D, H = 7.8, 6.4, 3.35
WALLC, STONE, SAGE, WOOD, DARK, BEAM, CHAIR, POT = '#ecd09a', '#d9b27c', '#8aa07a', '#a8693c', '#7d4b2c', '#7a5236', '#6d4a34', '#c8784a'
SUN = dict(dir=(-.62, .50, -.52), power=4.0, color='#ffdfae', angle=2.5); SKY = ('#fdf3dd', 1.1); FILL = 100; LAMPS = 5
BOUNDS = [(.5, 7.3, .5, 5.7), (8.6, 10.9, .2, 6.2)]

def leaf_door(w, h, rise, c):
    """half of a round-headed plank door, hinge at x = 0"""
    top = lambda x: h - rise + rise * math.sqrt(max(0, 1 - (1 - x / w) ** 2)); n = 5
    for i in range(n): a, b = w * i / n, w * (i + 1) / n; slab([(a + .003, .02), (b - .003, .02), (b - .003, top(b)), ((a + b) / 2, top((a + b) / 2)), (a + .003, max(h - rise, top(a)))], [], .045, vary(c, .07), up=0)
    for z in (.3, 1.35): box(w - .06, .02, .11, w / 2, -.03, z, shade(c, .85), .006)
    box(.03, .03, .16, w - .07, -.05, 1.0, IRON, .004)
def lemon_picture(w, h):
    frame(w, h, DARK, '#f3e6c8')
    with at(0, -.022, h * .42): disc_ = lathe([(0, -w * .13), (w * .1, -w * .09), (w * .15, 0), (w * .1, w * .09), (0, w * .13)], 0, 0, 0, '#ecc743', 16) if 0 else flat([[(w * .15 * math.cos(a), 0, w * .2 * math.sin(a)) for a in [i * pi / 9 for i in range(18)]]], '#ecc743'); flat([[(0, 0, w * .2), (w * .1, 0, w * .32), (w * .22, 0, w * .3), (w * .12, 0, w * .2)]], '#7f9a5a')

def build():
    tiles(W, D, ['#c9794f', '#bd6b45', '#d08860'], .34, tone=.09)
    e_open = [(.55, 1.95, .8, 2.5), (2.55, 4.15, 0, 2.62), (4.7, 6.0, .8, 2.5)]; s_open = [(5.75, 6.95, 0, 2.5), (3.4, 4.8, .85, 2.35), (1.1, 2.3, .85, 2.35)]
    box(.5, 1.6, .05, W + .2, 3.05, -.045, '#cfa77a', .004); box(1.2, .5, .05, 1.45, -.2, -.045, '#cfa77a', .004)
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(a, b, z if z else .001, t, (b - a) / 2 if not z else .5) for a, b, z, t in e_open], .42, WALLC)
        for a, b, z, t in e_open:
            if z: window(a, b, z, t, WOOD, 2, 3, .5, depth=.3, trim=0, sill=True, inner=STONE); surround(a, b, z, t, .5, STONE)
            else: surround(a, b, 0, t, .8, STONE, .2)
        patches(.1, 6.3, .1, 3.0, STONE, 10, [(a, b, z, t) for a, b, z, t in e_open])
        for s, u in ((1, 4.15), (-1, 2.55)):
            with at(u, .5, 0, 0): 
                with at(.02 * s, 0, 0): S['m'] = S['m'] @ Matrix.Scale(s, 4, (1, 0, 0)); leaf_door(.8, 2.6, .8, WOOD)
        with at(2.25, -.01, 1.85): sconce(IRON)
        with at(4.43, -.01, 1.85): sconce(IRON)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(5.75, 6.95, .001, 2.5, .6)] + [outline(a, b, z, t) for a, b, z, t in s_open[1:]], .42, WALLC)
        surround(5.75, 6.95, 0, 2.5, .6, STONE, .19)
        for a, b, z, t in s_open[1:]: window(a, b, z, t, WOOD, 2, 2, depth=.3, trim=.0, inner=WOOD); box(b - a + .4, .06, .2, (a + b) / 2, -.012, t, STONE, .02)
        with at(5.75, .46, 0): leaf_door(.6, 2.48, .6, WOOD)
        box(1.5, .03, 2.7, 6.35, .56, 0, DARK, .004)     # no daylight round the door
        with at(6.95, .46, 0): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); leaf_door(.6, 2.48, .6, WOOD)
        patches(.1, 7.7, .1, 3.0, STONE, 10, s_open)
        for u, z, w, h in ((5.2, 1.55, .42, .54),):
            with at(u, 0, z): lemon_picture(w, h)
    with wall('w', W, D):       # the old outside wall of the farm: stone from floor to beams
        slab(outline(-.3, D + .3, 0, H), [], .2, shade(STONE, .8)); stones(0, D, 0, H, '#dcb986', -.0, .27, .035, cw=(.3, .72))
        with at(4.15, -.07, 1.25): chalkboard(1.15, 1.45, DARK)
        for u, z, w, h in ((2.35, 1.62, .5, .64), (3.05, 1.45, .4, .5), (3.02, 2.1, .36, .42), (1.55, 1.5, .44, .56)):
            with at(u, -.06, z): lemon_picture(w, h)
        with at(2.72, -.07, 1.3): pass
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [], .2, WALLC); patches(5.4, 7.7, 1.3, 3.0, STONE, 5); patches(.2, 5.2, 2.65, 3.1, STONE, 3)
        # the kitchen side: a long dresser, tiles above it and three shelves of pottery
        box(5.0, .52, .88, 2.75, -.26, 0, WOOD, .01); box(5.1, .6, .055, 2.75, -.29, .88, '#c08a58', .014)
        for i in range(8): u = .25 + (i + .5) * 5.0 / 8; box(.56, .03, .7, u, -.525, .1, DARK, .014); box(.44, .03, .56, u, -.54, .17, WOOD, .012); lathe([(0, 0), (.014, .004), (0, .022)], u + .2, -.565, .5, BRASS, 10)
        for i in range(25):
            for j in range(2): box(.192, .014, .192, .35 + i * .2, -.006, .95 + j * .2, vary('#f2e6c6' if (i + j) % 3 else '#d9bd5c', .04), .004)
        for z, L, u in ((1.52, 2.9, 3.6), (1.95, 2.9, 3.6), (2.38, 2.9, 3.6)):
            with at(u, 0, z): shelf(L, .26, DARK, .035)
            with at(u - L / 2, 0, z), put(dens=.8): crockery(L, .24, 'cjvtp', ('#f1e4c4', '#e3c25a', '#a9b98a', '#7f9fae', '#d8936a', '#f1e4c4'))
        with at(1.15, 0, 1.42):    # the copper hood
            slab([(-.62, 0), (.62, 0), (.62, .22), (.3, .95), (.3, 1.85), (-.3, 1.85), (-.3, .95), (-.62, .22)], [], .4, '#e6c78e', up=0) if 0 else box(1.24, .5, .2, 0, -.25, 0, '#c98f5c', .02); box(.8, .42, .5, 0, -.21, .2, '#dcb57c', .03, taper=1); box(.62, .36, 1.3, 0, -.18, .7, '#e6c78e', .03)
            for u in (-.45, -.15, .15, .45): tube([(u, -.5, .0), (u, -.52, -.05), (u + .01, -.5, -.1)], .005, IRON, res=5); lathe([(0, 0), (.055, .004), (.06, .06), (.055, .06), (.05, .01), (0, .01)], u, -.5, -.2, '#c07a45', 18)
        with at(6.35, 0, 1.5): frame(1.0, .72, DARK, '#f3e2b8', '#b9c48c')
        with at(7.25, 0, 1.75): lemon_picture(.42, .54)
        with at(5.55, -.01, 1.95): sconce(IRON)
        panel = None
    with at(0, 0, H):       # beams
        box(W + .6, D + .6, .04, W / 2, D / 2, .17, '#b98757', 0)
        for i in range(17): box(.09, D + .1, .1, .25 + i * (W - .5) / 16, D / 2, .07, vary('#94643f', .08), .01)
        for i in range(4): box(W + .1, .2, .24, W / 2, .75 + i * (D - 1.5) / 3, -.17, vary(BEAM, .05), .025, wob=.008)
    skirting(W, D, '#c69a68', (('e', 2.5, 4.2), ('s', 5.7, 7.0)))
    with wall('s', W, D): box(W + .5, .05, .95, W / 2, .2, 2.51, WALLC, 0)
    # ---- outside: terracotta terrace, pergola, a low dry-stone wall and the hills beyond
    with at(8.22, -1.6, -.02): tiles(3.6, 9.6, ['#cf9a70', '#c48a62', '#d8a981'], .4, tone=.1)
    with at(-1.5, -4.2, -.02): flags(11.4, 3.78, '#dcc08e', row=.5)
    with wall('e', W, D), at(0, .42, 0):
        slab(outline(-1.4, D + 1.4, 0, 5.2), [outline(a, b, z if z else .001, t, .5 if z else .8) for a, b, z, t in e_open], .04, WALLC); 
        with at(0, .04, 0, pi):
            for a, b, z, t in e_open: surround(-b, -a, z, t, .5 if z else .8, STONE, .19)
            patches(-7.6, 1.2, .2, 3.3, STONE, 22, [(-b, -a, z, t) for a, b, z, t in e_open])
            for a, b, z, t in e_open:
                if not z: continue
                with at(-b - .03, -.03, z): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); shutter(.62, 1.5, SAGE)
                with at(-a + .03, -.03, z): shutter(.62, 1.5, SAGE)
    for y0, y1 in ((-1.6, 8.0),):
        with at(11.75, y0, 0, pi / 2): stones(0, y1 - y0, 0, .62, '#d6b483', 0, .2, .05, cw=(.25, .55)); box(y1 - y0, .3, .6, (y1 - y0) / 2, .16, 0, '#c9a574', .02); box(y1 - y0 + .04, .42, .07, (y1 - y0) / 2, .14, .62, '#dfc295', .02)
    for y in (-.6, 3.1, 6.7): log((11.2, y, 0), (11.2, y, 2.62), .075, BEAM); log((8.1, y, 2.78), (11.75, y, 2.6), .06, BEAM)
    for x, z in ((8.35, 2.86), (9.3, 2.82), (10.25, 2.78), (11.2, 2.74)): log((x, -1.3, z), (x, 7.4, z), .045, vary(BEAM, .08))
    # ---- furniture
    with put(layer='stuff'):
        with at(2.55, 4.55, 0):      # the counter, with the glass case and the coffee machine
            with put(layer='shell'):
                box(3.3, .64, .98, 0, 0, 0, WOOD, .012); box(3.36, .7, .1, 0, 0, 0, DARK, .012); box(3.5, .82, .06, 0, 0, .98, '#c08a58', .018)
                for i in range(5): u = (i + .5) * 3.3 / 5 - 1.65; box(.56, .03, .66, u, -.32, .18, DARK, .016); box(.44, .03, .52, u, -.335, .25, shade(WOOD, 1.05), .014)
                for s in (-1, 1): box(.03, .42, .66, s * 1.66, 0, .18, DARK, .014)
            with at(.62, .0, 1.04): pastry_case(1.35, .56, .5, '#5d4230')
            with at(-1.05, .06, 1.04): espresso('#cfc7b6', '#a8693c')
            with at(-.4, .0, 1.04): lemon_bowl('#7f9fae', .16, 9)
            with at(1.5, -.05, 1.04): cake_dome('#e8c258')
            with at(-.42, -.28, 1.04): cup()
        with at(4.75, 6.05, .935): lemon_bowl('#f1e4c4', .17, 9)
        for x, h, r in ((3.6, .26, .07), (3.85, .2, .06), (4.05, .3, .065)):
            with at(x, 6.12, .935): bottle('#c9a24e' if h < .28 else '#8a9a5a', h, r * .7)
        with at(2.7, 6.08, .935): amphora(.42, '#d9b27c')
        for x in (1.9, 2.9):
            with at(x, 3.75, 0, pi + rr(-.3, .3)): barstool('#54453a', '#a8693c')
        with seat(1), at(6.75, 1.15, 0):       # by the sunny window
            cloth_table(.78, .78)
            with at(0, .62, 0, .1): chair(CHAIR, '#d8b45c', 'slat')
            with at(-.05, -.62, 0, pi + .1): chair(CHAIR, '#d8b45c', 'slat')
            with at(.12, .16, .755): bouquet('#e9e0c8', ('yellow', 'white'), 8, .16, .05, .12, .09)
            with at(-.2, -.02, .755, .5): cup()
            with at(.12, -.2, .755, .2): open_book('#7f8f5a', .95)
        with seat(2), at(4.55, 2.35, 0, .3):    # the big checked table
            cloth_table(1.0, .84)
            with at(.0, .66, 0, .05): chair(CHAIR, '#8aa07a', 'slat')
            with at(-.08, -.66, 0, pi - .15): chair(CHAIR, '#8aa07a', 'slat')
            with at(.76, .02, 0, -pi / 2 + .1): chair(CHAIR, '#8aa07a', 'slat')
            with at(.02, .14, .755): bouquet('#d9b27c', ('redrose', 'white', 'yellow'), 10, .18, .055, .13, .11)
            with at(-.3, .02, .755, 2.2): cup()
            with at(.3, -.14, .755, -.2): book_pile(3, ['#8d4438', '#7f8f5a', '#d8b45c'])
            with at(-.08, -.22, .755, .1): open_book('#8d4438', .95)
        with seat(3):                           # the farmhouse settle along the stone wall
            with at(.42, 1.75, 0, pi / 2):
                box(2.3, .52, .34, 0, 0, .04, WOOD, .012); box(2.4, .05, 1.08, 0, .27, 0, DARK, .012); box(2.44, .09, .05, 0, .27, 1.08, WOOD, .014)
                for i in range(7): box(.24, .02, .5, (i - 3) * .32, .24, .52, shade(WOOD, 1.06), .008)
                for s in (-1, 1): box(.06, .54, .62, s * 1.18, 0, 0, DARK, .014); box(.09, .6, .045, s * 1.18, -.01, .62, WOOD, .014)
                for i in range(3): soft(.755, .5, .13, (i - 1) * .76, -.02, .37, vary('#e8dcc0', .02), e=5, puff=.16)
            cushion('#e6bf4c', .5, .95, .5, .42, pi / 2 + .1); cushion('#a9b98a', .5, 1.4, .5, .4, pi / 2 - .15); cushion('#c8684a', .5, 2.5, .5, .42, pi / 2 - .1)
            with at(1.32, 1.7, 0): cloth_table(.7, .7, .72)
            with at(1.98, 1.72, 0, -pi / 2 + .08): chair(CHAIR, '#d8b45c', 'slat')
            with at(1.4, 1.86, .725): lemon_bowl('#f1e4c4', .13, 7)
            with at(1.18, 1.55, .725, 1): cup()
            with at(1.45, 1.5, .725, .4): book_pile(2, ['#7f8f5a', '#c8784a'])
        with at(6.6, 5.0, 0, -.35):             # one more table by the far window
            cloth_table(.8, .8)
            with at(-.64, 0, 0, pi / 2): chair(CHAIR, '#8aa07a', 'slat')
            with at(.05, .64, 0, .1): chair(CHAIR, '#8aa07a', 'slat')
            with at(.04, .05, .755): shade_lamp(.42, '#f6dd9c', BRASS, True, .5, .13)
            with at(-.2, -.12, .755): cup()
        with seat(4), at(9.55, 1.55, 0, .1):    # under the vines
            cloth_table(.84, .84)
            with at(0, -.68, 0, pi): chair('#5b4636', None, 'slat')
            with at(.05, .66, 0, .15): chair('#5b4636', None, 'slat')
            with at(.1, .14, .755): bouquet('#e9e0c8', ('lavender', 'white'), 8, .15, .05, .13, .08)
            with at(-.18, -.1, .755, 1.2): cup()
            with at(.2, -.16, .755): cake_dome('#e8c258', .8)
        with at(9.6, 4.7, 0, -.1):
            cloth_table(.84, .84)
            with at(0, -.68, 0, pi): chair('#5b4636', None, 'slat')
            with at(.05, .66, 0, .15): chair('#5b4636', None, 'slat')
            with at(-.68, .02, 0, pi / 2): chair('#5b4636', None, 'slat')
            with at(0, .05, .755): lemon_bowl('#7f9fae', .14, 7)
        for x, y, d in ((2.55, 3.7, .75), (5.0, 2.4, .82), (6.4, 4.7, .75)): woven(H - .15, d, .27, .25, '#c99a58', 1.1) if 0 else None
        for x, y, d in ((2.3, 4.2, .62), (4.6, 2.45, .72), (6.35, 4.7, .62)):
            with at(x, y, 0): woven(H - .1, d, .28, .25, '#cc9c5a', 1.0)
        # ---- things that grow
        with at(7.2, 6.0, 0): pot(.22, .38, POT); bush('citrus', .34, .9, 34, .3, .34, 'lemon', 9, .3)
        with at(5.62, 6.02, 0): pot(.2, .36, '#d9b27c'); bush('leaf', .36, .85, 44, .26, .3)
        with at(.42, .35, 0): amphora(.75, '#cf8a56'); bush('olive', .34, .7, 26, .42, .7)
        with at(7.42, 2.95 - .55, 0): pot(.18, .32, POT); bush('leaf', .26, .5, 30, .22, .28, 'yellow', 8, .16)
        with at(.45, 3.35, 0): pot(.2, .36, POT); bush('fern', .4, .7, 32, .42, .32)
        for y in (.75, 1.35, 4.8, 5.5):
            with at(7.98, y, .8): pot(.075, .13, POT, False); bush('leaf', .11, .18, 14, .11, .12, 'geranium', 6, .1)
        for x in (3.3, 4.0, 5.9, 6.4):
            with at(x, -.04, .85): pot(.075, .13, POT, False); bush('leaf', .12, .2, 16, .12, .12, 'geranium' if x < 5 else 'yellow', 5, .1)
        with at(3.6, 6.24, 2.41):
            for k in range(3):
                with at(-1.1 + k * 1.1, 0, 0): pot(.075, .11, POT, False); bush('ivy', .15, .16, 14, .13, .09); trail([(.05, -.1, .1), (.12, -.2, 0), (.16, -.22, -.3), (.14, -.2, -.6)], 'ivy', .04, .13, .04)
        trail([(.1, 6.0, H - .3), (.14, 5.4, H - .22), (.12, 4.6, H - .3), (.14, 4.1, H - .55)], 'vine', .05, .2, .07); trail([(.12, 5.6, H - .3), (.14, 5.55, 2.4), (.12, 5.6, 1.9)], 'vine', .06, .18, .05)
        trail([(7.7, 3.95, 1.2), (7.68, 3.98, 2.2), (7.7, 3.6, 2.78), (7.68, 3.05, 2.86), (7.7, 2.5, 2.74), (7.68, 2.15, 2.2), (7.7, 2.12, 1.6)], 'citrus', .035, .2, .06); [sprig('lemon', (7.62, 3.05 + rr(-1, 1), 2.7 - rr(0, .2)), (-.4, 0, -.6), .26, 1, .3) for _ in range(7)]
        for x, z in ((8.35, 2.86), (9.3, 2.82), (10.25, 2.78), (11.2, 2.74)): trail([(x, -1.2, z), (x + rr(-.2, .2), 1.2, z + .1), (x + rr(-.2, .2), 3.4, z + .1), (x, 5.6, z + .1), (x, 7.2, z)], 'vine', .036, .32, .22)
        for _ in range(24): sprig('lemon', (rr(8.4, 11.2), rr(-1, 7), 2.72), (rr(-.3, .3), rr(-.3, .3), -1), rr(.26, .34), 1, .4)
        for y in (-.6, 3.1, 6.7): trail([(11.25, y, .1), (11.12, y + .08, 1), (11.28, y - .06, 1.8), (11.2, y, 2.6)], 'vine', .06, .2, .08)
        for y in (3.95, 2.55 - .3, 5.75, .3): trail([(8.36, y, .1), (8.38, y + .1, 1.0), (8.36, y - .05, 1.9), (8.38, y + .15, 2.7)], 'ivy', .045, .17, .07); [sprig('redrose', (8.45, y + rr(-.16, .16), rr(.5, 2.6)), (1, 0, .4), rr(.13, .19), 1, .3) for _ in range(9)]
        for x, y, h in ((11.3, .55, 1.9), (11.3, 4.35, 1.75), (8.75, 6.6, 1.7)):
            with at(x, y, 0): lemon_tree(h, .52)
        for y in [-1.1 + i * .42 for i in range(20)]: [sprig('lavender', (11.5 + rr(-.1, .12), y + rr(-.15, .15), .0 if rr(0, 1) < 0 else .62), (rr(-.2, .2), rr(-.3, .3), 1), rr(.3, .42), rr(.85, 1.05), .8) for _ in range(3)]
        for x, y in ((8.62, 1.0), (8.62, 5.05), (10.9, 2.5)):
            with at(x, y, 0): pot(.19, .34, POT); [sprig('lavender', (rr(-.1, .1), rr(-.1, .1), .3), (rr(-.4, .4), rr(-.4, .4), 1), rr(.34, .46), rr(.85, 1.05), .8) for _ in range(14)]
        with at(6.4, -.75, 0): lemon_tree(1.7, .5)
        with at(3.6, -.8, 0): pot(.2, .34, POT); [sprig('lavender', (rr(-.1, .1), rr(-.1, .1), .3), (rr(-.4, .4), rr(-.4, .4), 1), rr(.36, .48), rr(.85, 1.05), .8) for _ in range(14)]

ARRIVE = dict(eye=(1.45, .62, 1.62), look=(4.7, 4.8, 1.25), fov=56)
SEATS = [dict(id='sunny-window', n=1, name='The sunny window', kind='Window seating', note='Lemon light on the page, and the hills whenever you look up.', spot=(6.75, 1.15, 1.15), eye=(6.2, .6, 1.3), look=(7.35, 3.6, 1.1), fov=62),
         dict(id='checked-table', n=2, name='The checked table', kind='Study table', note='Room for every book you brought, and a jug of flowers.', spot=(4.55, 2.35, 1.15), eye=(4.35, 1.55, 1.3), look=(4.3, 4.6, 1.08), fov=60),
         dict(id='settle', n=3, name='The farmhouse settle', kind='Sofa corner', note='Cushions, warm stone at your back and the whole room to look at.', spot=(.6, 1.75, 1.15), eye=(.66, 1.7, 1.24), look=(4.6, 2.7, 1.08), fov=62),
         dict(id='pergola', n=4, name='The table under the vines', kind='Outdoor seating', note='Shade, lavender and the long white road winding away.', spot=(9.55, 1.55, 1.15), eye=(9.0, .72, 1.34), look=(11.0, 4.4, 1.3), fov=64)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(7.0, 5.6, 1.6), look=(2.5, 1.4, 1.1), fov=66), dict(eye=(10.9, 6.3, 1.6), look=(8.6, 1.5, 1.4), fov=66), dict(eye=(4.0, .5, 1.6), look=(1.0, 4.2, 1.2), fov=66)]
