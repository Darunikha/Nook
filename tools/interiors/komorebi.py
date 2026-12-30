"""Komorebi, Kyoto: a timber tea room. You come in from the south; the garden is north through wide glass, the rose bench and the round window west, the tea counter east."""
from kit import *
W, D, H = 7.4, 6.2, 3.15
WOOD, DARK, PLASTER, PAPER, RED, PALE = '#8f5735', '#6a3d26', '#f0d8b4', '#fdeecb', '#b34b4e', '#c98079'
TOP, CLAY = '#a8703f', ('#f0e3cc', '#8f9a86', '#b5775a', '#6f7f80', '#d3ad7c', '#8a7568')
SUN = dict(dir=(.42, -.72, -.5), power=4.2, color='#ffd9a0', angle=3); SKY = ('#fff0d8', 1.15); FILL = 120; LAMPS = 7
BOUNDS = [(.7, 6.9, .4, 5.8), (3.2, 7.0, 6.6, 7.9)]
def shoji(u, w, z0, z1, y=.06, nx=3, nz=6, lit=.12, foot=.3):
    """a paper screen, centred on u"""
    h = z1 - z0; box(w, .012, h, u, y, z0, PAPER, .001, glow=lit)
    for s in (-1, 1): box(.045, .036, h, u + s * (w / 2 - .0225), y, z0, WOOD, .005)
    for z, q in ((z0, foot), (z1 - .05, .05)): box(w, .034, q, u, y, z, WOOD, .005)
    for i in range(1, nx): box(.014, .026, h - foot, u - w / 2 + i * w / nx, y, z0 + foot, WOOD, .003)
    for i in range(1, nz): box(w - .06, .026, .014, u, y, z0 + foot + i * (h - foot - .05) / nz, WOOD, .003)
def bays(us, L):
    """posts at us, and the long rails that tie them together"""
    for u in us: box(.14, .16, H, u, -.03, 0, vary(WOOD, .06), .014)
    for z, h in ((2.16, .11), (2.66, .09), (H - .16, .16)): box(L, .13, h, L / 2, -.03, z, WOOD, .012)
def moon(u, z, r):
    """a round paper window with a lattice"""
    with at(u, 0, z):
        lathe([(0, .0), (r, .0), (r, .012), (0, .012)], 0, 0, 0, PAPER, 48, glow=.5) if 0 else sheet(lambda a, b: Vector((r * b * math.cos(a * 2 * pi), -.012, r * b * math.sin(a * 2 * pi))), 48, 4, PAPER, thick=.004, glow=.5)
        for q, w in ((r + .03, .045), (r - .02, .02)): tube([(q * math.cos(a * pi / 24), -.03, q * math.sin(a * pi / 24)) for a in range(48)], w, WOOD, closed=True, n=1, flat=.9)
        for i in range(-2, 3): t = i * r / 2.6; L = 2 * math.sqrt(r * r - t * t); box(.016, .018, L, t, -.026, -L / 2, WOOD, .003); box(L, .018, .016, 0, -.026, t - .008, WOOD, .003)
def scroll(h=1.35, w=.62):
    """a hanging scroll with one branch of cherry"""
    box(w, .01, h, 0, -.014, 0, '#cdb489', .002); box(w * .84, .012, h * .72, 0, -.017, h * .12, '#f8e9cd', .001)
    for z in (0, h): tube([(-w / 2 - .05, -.02, z), (w / 2 + .05, -.02, z)], .017, DARK, n=1)
    tube([(-.12, -.02, h), (0, -.01, h + .13), (.12, -.02, h)], .004, DARK, n=1)
    for p, r in (([(.03, .16), (.0, .4), (.06, .62), (.0, .85), (.05, 1.0)], .012), ([(.02, .5), (-.1, .66), (-.13, .82)], .008), ([(.05, .62), (.15, .74), (.18, .9)], .008), ([(.02, .38), (.13, .47), (.2, .5)], .006), ([(.0, .8), (-.08, .9), (-.1, 1.0)], .005)):
        pts = [(x, -.026, z * h / 1.12) for x, z in p]; tube(pts, [r, r * .7, r * .4], '#6a4636'); P = smooth_path(pts, 8)
        for _ in range(6): q = P[int(len(P) * rr(.3, .99))]; five_petals(rr(.022, .034), rnd.choice(('#df8f95', '#eab0ae', '#cf6f7c')), -.036, q.x + rr(-.04, .04), q.z + rr(-.04, .04), rr(0, 1))
def table_for_two(y, x=1.3): 
    with at(x, y, 0, pi / 2): plank_table(1.2, .76, .73, TOP, '#7d4a2c', 4)
def garden_table(x, y):
    with at(x, y, -.34):
        parasol(1.2, 2.35, '#c2474f'); disc(.48, .045, 0, 0, .66, TOP, .01, 36)
        for a in (.6, 2.7, 4.8):
            with at(.85 * math.cos(a), .85 * math.sin(a), 0): stool(.44, '#7d4a2c', '#c96a72')
        with at(.18, -.12, .705): bud_vase()
        with at(-.16, -.1, .705): cup('#f0e3cc', '#8a9a4a', 1.1)
def build():
    planks(W, D, '#bd8450', .17, 1.9, 'y', tone=.09); box(W, D, .02, W / 2, D / 2, -.055, '#8a5c3a', 0)
    with wall('w', W, D):       # shelves, scroll and the round window, above the rose bench
        slab(outline(-.3, D + .3, 0, H), [], .2, PLASTER); bays((.07, 1.55, 3.1, 4.2, 5.55, 6.13), D); box(D, .03, .1, D / 2, -.01, .98, WOOD, .006)
        for z in (1.32, 1.7, 2.08):
            with at(2.32, 0, z): shelf(1.44, .24, WOOD, .034, False)
        box(.05, .22, 1.08, 2.32, -.12, 1.08, WOOD, .008); box(1.5, .014, 1.1, 2.32, -.004, 1.06, '#e2bd8e', .001)
        with put(dens=.9):
            for x, z, L, k in ((1.64, 1.321, .62, 'cjt'), (2.38, 1.321, .34, 'ct'), (2.38, 1.701, .62, 'jtc'), (1.64, 2.081, .3, 'jv')):
                with at(x, 0, z): crockery(L, .22, k, CLAY)
            with at(1.66, -.12, 1.701): book_row(.36, .26, .17, ['#8d4438', '#5f7466', '#c9a87c', '#7a5a45', '#d8c39c'])
            with at(2.72, -.12, 1.321): book_row(.26, .26, .17, ['#a5644a', '#5f7466', '#c9a87c'])
            with at(2.14, -.12, 1.701): box(.17, .17, .19, 0, 0, 0, '#7d4a2c', .008); box(.14, .01, .06, 0, -.087, .1, '#a36a42', .003)
        with at(3.65, 0, 1.06, scale=.98): scroll(1.0 * 1.05, .66)
        moon(4.88, 1.64, .44)
        with at(.8, 0, 1.36): shelf(1.0, .22, WOOD, .034); 
        with at(.34, 0, 1.361): crockery(.9, .2, 'jvc', CLAY)
    with wall('n', W, D):       # wide glass onto the garden
        slab(outline(-.3, W + .3, 0, H), [outline(.32, 1.6, .5, 2.14), outline(1.74, 2.85, .5, 2.14), outline(3.05, 5.55, .001, 2.14), outline(.32, 1.6, 2.29, 2.64), outline(1.74, 2.85, 2.29, 2.64), outline(3.05, 5.55, 2.29, 2.64)], .2, PLASTER); bays((.22, 1.67, 2.95, 5.65, 7.33), W)
        for a, b in ((.32, 1.6), (1.74, 2.85)): window(a, b, .5, 2.14, WOOD, 1, 1, depth=.2, trim=.03); window(a, b, 2.29, 2.64, WOOD, 4, 2, depth=.2, sill=False, trim=.02); box(b - a, .05, .4, (a + b) / 2, -.03, .05, DARK, .008); box(b - a, .025, .025, (a + b) / 2, .11, 1.72, WOOD, .003)
        window(3.05, 5.55, 2.29, 2.64, WOOD, 8, 2, depth=.2, sill=False, trim=.02); box(2.55, .26, .05, 4.3, .1, -.03, DARK, .006)
        for u, y in ((3.42, .06), (5.18, .06)):     # glazed doors slid to either side
            for s in (-1, 1): box(.05, .04, 2.12, u + s * .345, y, .02, WOOD, .006)
            for z, h in ((.02, .34), (2.09, .05), (1.72, .025)): box(.7, .036, h, u, y, z, WOOD, .005)
            box(.016, .02, .37, u, y, 1.73, WOOD, .003)
        with at(6.5, 0, 1.45): shelf(1.4, .22, DARK, .034)
        with at(5.85, 0, 1.451): crockery(1.3, .2, 'jtv', CLAY)
        with at(6.5, 0, 1.86): shelf(1.4, .22, DARK, .034)
    with wall('e', W, D):       # shelves of teaware behind the counter, and the curtained way to the kitchen
        slab(outline(-.3, D + .3, 0, H), [], .2, PLASTER); bays((.07, 1.0, 2.7, 4.35, 6.13), D); box(3.2, .03, 1.2, 2.68, -.015, .95, '#c08c5a', .002)
        for z in (1.34, 1.72, 2.1):
            for a, b in ((1.08, 2.62), (2.78, 4.27)):
                with at((a + b) / 2, 0, z): shelf(b - a, .27, DARK, .036, False)
                with at(a, 0, z + .001), put(dens=.8): crockery(b - a, .25, 'cjptc' if z < 2 else 'jtvj', CLAY, gap=.045)
        box(3.2, .48, .9, 2.68, -.24, 0, WOOD, .01); box(3.26, .52, .045, 2.68, -.26, .9, DARK, .01)
        for i in range(6): box(.49, .02, .7, 1.35 + i * .532, -.485, .1, shade(WOOD, 1.12), .01)
        with at(2.1, -.27, .945): teapot('#3b3733', 1.3, True); 
        with at(3.7, -.27, .945): crockery(.5, .1, 'j', CLAY, 0)
        shoji(5.25, 1.6, .02, 2.14, -.02, 5, lit=.3)
        with at(5.25, -.09, 2.2): noren(1.35, .62, '#c25a5c')
        with at(.55, 0, 1.0): box(.5, .012, .62, 0, -.012, .3, '#c9a27a', .002); box(.42, .014, .54, 0, -.014, .34, '#f6e6c8', .001); five_petals(.13, '#d5828a', -.026, 0, .61)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(3.9, 5.5, .001, 2.14), outline(3.9, 5.5, 2.29, 2.64)], .2, PLASTER); bays((.07, 1.9, 3.8, 5.6, 7.33), W); window(3.9, 5.5, 2.29, 2.64, WOOD, 6, 2, depth=.2, sill=False, trim=.02)
        shoji(4.3, .84, .02, 2.14, .06, 3); shoji(5.1, .84, .02, 2.14, .1, 3)
        # the alcove: one scroll, one branch
        box(1.7, .5, .14, 2.85, -.25, 0, DARK, .012); box(1.62, .46, .03, 2.85, -.25, .14, '#d9c48c', .006)
        with at(2.85, 0, .85): scroll(1.15, .56)
        for z, L in ((1.3, 1.3), (1.75, 1.0)):
            with at(.95, 0, z): shelf(L, .22, WOOD, .032)
            with at(.95 - L / 2 + .05, -.12, z + .001): book_row(L * .45, .24, .16, ['#8d4438', '#48635f', '#c9a87c', '#5f6f4d', '#d8c39c'])
        with at(1.25, -.11, 1.31): teapot('#8f9a86', .9)
        shoji(6.45, 1.5, .02, 2.14, -.02, 4, lit=.2)
    with at(0, 0, H):
        box(W + .8, D + .8, .05, W / 2, D / 2, .26, '#7a4c2e', 0)
        with at(0, 0, .19): planks(W + .2, D + .2, '#a8703f', .22, 2.4, 'y', tone=.08)
        for i in range(5): box(.15, D + .1, .2, .12 + i * (W - .24) / 4, D / 2, -.04, DARK, .014)
        for i in range(5): box(W, .11, .13, W / 2, .3 + i * (D - .6) / 4, .02, WOOD, .01)
        box(W, .19, .25, W / 2, D / 2, -.2, DARK, .016)
    # ---- a raised corner with straw mats and a low table
    box(1.95, 1.4, .2, 1.05, .76, 0, WOOD, .012)
    for i in range(2): box(.93, 1.32, .03, .57 + i * .955, .76, .2, '#d8c587', .006); [box(.035, 1.32, .034, .57 + i * .955 + s * .45, .76, .2, '#7c6a45', .003) for s in (-1, 1)]
    # ---- the veranda and the edge of the garden
    with at(2.3, D + .2, -.03): planks(5.4, 1.75, '#b07847', .15, 2.4, 'x', tone=.08); box(5.4, 1.75, .02, 2.7, .87, -.06, '#6b4029', 0); box(5.4, .06, .3, 2.7, 1.74, -.33, DARK, .01)
    for x in (2.4, 7.6): box(.13, .13, 2.75, x, 7.85, -.3, WOOD, .012)
    for z in (.36, .72): box(1.3, .05, .05, 6.95, 7.88, z, WOOD, .01)
    for i in range(5): box(.03, .03, .4, 6.35 + i * .26, 7.88, .36, WOOD, .004)
    box(5.6, 1.9, .06, 5.0, 7.45, 2.66, WOOD, .01, tilt=-.12)
    for i in range(12): box(.06, 1.9, .07, 2.4 + i * .48, 7.45, 2.59, DARK, .008, tilt=-.12)
    box(14, 15, .1, 3.0, 5.0, -.4, '#a3a868', .02)
    for i in range(9): x = 4.3 + .35 * math.sin(i * 1.7); soft(.55, .42, .07, x - .1 * i, 8.35 + i * .42, -.35, vary('#c3b49a', .06), e=2.8)
    for x, y, s in ((2.7, 8.5, 1), (2.2, 9.1, .8), (6.6, 8.6, .9), (.9, 8.2, .8)): soft(.75 * s, .55 * s, .34 * s, x, y, -.36, '#b3a792', e=2.6)
    with at(5.75, 9.2, -.3): stone_lantern()
    for i in range(24): box(.05, .04, 1.55, -2.2 + i * .5, 12.0, -.35, WOOD, .006); box(.47, .02, 1.35, -1.95 + i * .5, 12.02, -.3, vary('#b98a5c', .08), .004)
    for z in (.1, .7, 1.12): box(12.4, .06, .07, 3.6, 11.96, z, DARK, .008)
    with put(layer='stuff'):
        with seat(1):       # the rose bench
            with at(.36, 3.72, 0, pi / 2): banquette(4.3, RED, DARK, .94)
            for y in (2.6, 3.7, 4.9):
                with at(.36 + .2, y, .47 + .29, pi / 2): five_petals(.09, '#d58a92', .055, 0, 0)
            table_for_two(2.6)
            with at(2.05, 2.3, 0, -pi / 2 + .1): dining('#74452b', PALE)
            with at(2.08, 2.92, 0, -pi / 2 - .12): dining('#74452b', PALE)
            with at(1.2, 2.85, .73, -.5): teapot('#7f927c', 1.35)
            with at(1.45, 2.42, .73, .4): cup('#b5775a', '#8a9a4a', 1.1)
            with at(1.12, 2.25, .73): cup('#f0e3cc', '#8a9a4a', 1.1)
            with at(1.35, 2.68, .73): bud_vase()
        table_for_two(4.75)
        with at(2.06, 4.45, 0, -pi / 2): dining('#74452b', PALE)
        with at(2.04, 5.08, 0, -pi / 2 + .2): dining('#74452b', PALE)
        with at(1.25, 4.98, .73): cup('#6f7f80', '#8a9a4a', 1.1)
        with at(1.32, 4.7, .73): bud_vase()
        with seat(2):       # the table before the garden doors
            with at(3.75, 3.05, 0, .06): plank_table(1.2, .8, .73, TOP, '#7d4a2c', 4)
            with at(3.5, 3.7, 0, .1): dining('#74452b', PALE)
            with at(4.05, 3.68, 0, -.12): dining('#74452b', PALE)
            with at(3.75, 2.38, 0, pi + .1): dining('#74452b', PALE)
            with at(4.1, 3.12, .73, .8): teapot('#b5775a', 1.0)
            with at(3.6, 2.88, .73): cup('#8f9a86', '#8a9a4a', 1.1)
            with at(3.32, 3.2, .73, .2): book_pile(2, ['#48635f', '#c9a87c'])
            with at(3.78, 3.16, .73): bud_vase()
        with seat(3):       # the counter
            with at(5.75, 3.4, 0), put(layer='shell'): box(.55, 3.5, .93, 0, 0, 0, WOOD, .012); box(.72, 3.65, .055, -.04, 0, .93, DARK, .014); [box(.022, .5, .74, -.285, -1.46 + i * .584, .1, shade(WOOD, 1.1), .01) for i in range(6)]
            with at(5.76, 2.4, .985, -pi / 2): pastry_case(1.35, .52, .54)
            for y in (3.7, 4.55):
                with at(5.12, y, 0, -pi / 2 + rr(-.2, .2)): stool(.66, '#6b4029', PALE)
            with at(5.8, 3.4, .985, 2.4): teapot('#3b3733', 1.15, True)
            with at(5.62, 3.72, .985): cup('#b5775a', '#8a9a4a', 1.1)
            with at(5.62, 4.5, .985): cup('#8f9a86', '#8a9a4a', 1.1)
            with at(5.85, 5.0, .985): vase('#8f9a86', .26, .07); [sprig('blossom', (0, 0, .24), (rr(-.6, .6), rr(-.6, .6), 1), .42) for _ in range(6)]
            with at(5.85, 4.1, .985): box(.3, .2, .03, 0, 0, 0, '#c98f5c', .006); [soft(.06, .06, .045, -.09 + i * .09, 0, .03, c, e=2.2) for i, c in enumerate(('#e8a6a0', '#a9b97a', '#f3e6d0'))]
        with seat(4):       # the veranda
            with at(4.9, 7.0, 0, .05): low_table(1.0, .62, .33, '#8d5a38')
            for x, y, t, c in ((4.75, 6.5, .1, PALE), (5.15, 7.52, pi - .1, RED), (5.75, 7.0, -1.5, '#e2cf9e')): soft(.52, .52, .1, x, y, 0, c, e=4, puff=.2, turn=t)
            with at(5.05, 7.05, .33, .6): teapot('#7f927c', 1.05)
            with at(4.72, 6.86, .33): cup('#e9dcc0', '#8a9a4a', 1.1)
            with at(5.2, 6.82, .33): cup('#b5775a', '#8a9a4a', 1.1)
        with at(1.05, .74, .23): low_table(.95, .6, .33, '#8d5a38')     # tea on the straw mats
        for x, t in ((.36, -pi / 2), (1.72, pi / 2)): soft(.44, .5, .09, x, .74, .23, PALE if x < 1 else '#9aa58a', e=4, puff=.2, turn=t)
        with at(.95, .74, .56, .7): teapot('#3b3733', 1.05, True)
        with at(1.25, .62, .56): cup('#b5775a', '#8a9a4a', 1.1, False, False)
        with at(1.2, .9, .56): cup('#f0e3cc', '#8a9a4a', 1.1, False, False)
        for x, y, d, r in ((1.75, 3.1, .5, .27), (4.15, 2.75, .42, .3), (5.3, 4.5, .55, .24)):
            with at(x, y, H - .1): moon_lantern(0, d, r, 1.15)
        for y in (5.0, 5.6): 
            with at(6.95, y - .3 if y < 5.5 else 5.92, 2.2): pendant(0, .12, 'lantern', IRON, .5)
        with at(.42, 6.0 - .2, 0): tall_plant(.18, .34, '#c9a27a', .95, 7)
        with at(2.35, 5.72, 0): tall_plant(.15, .28, '#a7674a', .75, 6)
        with at(6.95, .55, 0): tall_plant(.23, .4, '#c9a27a', 1.15, 9)
        with at(2.85, .32, .17): vase('#6a5a50', .3, .09, .4); branch([(0, 0, .28), (.1, .02, .6), (.3, .05, .95)], .012, 'blossom', n=9, size=.22, spread=.05)
        with at(.13, 1.84, 2.09): pot(.075, .11, '#c08a68', False); bush('leaf', .13, .2, 14, .16, .08)
        with at(.13, 2.75, 2.09): pot(.075, .1, '#f0e3cc', False); bush('leaf', .13, .18, 14, .15, .08)
        with at(6.4, 6.05, 1.861): pot(.09, .13, '#b5775a', False); trail([(-.3, -.12, .16), (0, -.14, .18), (.25, -.17, .0), (.3, -.18, -.35)], 'ivy', .03, .15, .06); bush('leaf', .18, .25, 18, .18, .1)
        with at(5.9, 6.05, 1.861): pot(.08, .12, '#f0e3cc', False); trail([(0, -.1, .14), (-.06, -.17, .0), (-.1, -.17, -.3), (-.08, -.17, -.62)], 'ivy', .025, .15, .05)
        with at(5.65, 6.02, 2.72): trail([(-1.0, -.1, .06), (-.4, -.12, .1), (.3, -.12, .02), (.35, -.12, -.45)], 'ivy', .03, .16, .07)
        for x, y in ((2.62, 6.65), (7.35, 6.75)):
            with at(x, y, 0): tall_plant(.18, .3, '#c9a27a', .8, 6)
        garden_table(2.6, 10.1)
        for i in range(11):      # azaleas and clipped bushes along the fence
            with at(-1.8 + i * 1.0, 11.2 + rr(-.25, .25), -.34): bush('leaf' if i % 3 else 'fern', rr(.5, .7), rr(.8, 1.1), 34, .36, 0, 'azalea' if i % 2 else None, 12, .24)
        for x, y in ((1.2, 8.6), (6.8, 9.4), (.2, 9.4), (7.4, 8.3)):
            with at(x, y, -.34): bush('leaf', .5, .7, 34, .3, 0, 'azalea', 12, .22)
        for x, y, s, t in ((.6, 10.6, 1.05, .3), (6.9, 10.8, 1.1, 2.7), (4.6, 12.6, 1.0, 1.4)):
            with at(x, y, -.35, t, s): cherry()

APPROACH = dict(eye=(4.7, -2.2, 1.6), look=(4.4, 3.0, 1.3), fov=52)
ARRIVE = dict(eye=(3.95, .5, 1.6), look=(3.9, 4.6, 1.34), fov=64)
SEATS = [dict(id='bench', n=1, name='The red bench', kind='Window seating', note='Beneath the scroll and the round window, with the garden across the room.', spot=(1.3, 2.6, 1.15), eye=(.7, 2.15, 1.22), look=(3.3, 5.6, 1.1), fov=64),
         dict(id='screens', n=2, name='The table by the screens', kind='Study table', note='Soft garden light and room for all your books.', spot=(3.75, 3.05, 1.15), eye=(3.75, 2.3, 1.26), look=(3.9, 5.6, 1.06), fov=62),
         dict(id='counter', n=3, name='The tea counter', kind='Counter stool', note='Close to the kettle, the cakes and the shelves of pottery.', spot=(5.4, 3.7, 1.35), eye=(4.95, 3.9, 1.38), look=(6.9, 3.2, 1.25), fov=64),
         dict(id='veranda', n=4, name='The garden veranda', kind='Garden seating', note='A cushion on the boards, just outside the open screens.', spot=(4.9, 7.0, .7), eye=(5.75, 6.85, 1.05), look=(3.4, 9.6, .85), fov=66)]
VIEWS = [dict(eye=(3.95, .5, 1.6), look=(3.9, 4.6, 1.3), fov=78), dict(eye=(1.0, 5.4, 1.6), look=(5.0, 1.6, 1.1), fov=70), dict(eye=(1.3, 1.5, 1.6), look=(5.8, 4.3, 1.2), fov=70), dict(eye=(4.8, 4.6, 1.6), look=(.6, 2.9, 1.15), fov=74), dict(eye=(.7, 2.15, 1.25), look=(3.3, 5.6, 1.05), fov=68), dict(eye=(3.75, 2.2, 1.36), look=(3.9, 5.6, 1.0), fov=68), dict(eye=(4.8, 3.9, 1.45), look=(6.9, 3.2, 1.2), fov=74), dict(eye=(5.95, 6.75, 1.3), look=(3.5, 9.6, .75), fov=72), dict(eye=(3.0, 7.7, 1.4), look=(5.8, 6.4, .8), fov=68), dict(eye=(3.9, 1.0, 1.7), look=(4.1, 3.6, 3.0), fov=74), dict(eye=(3.9, 1.5, 1.55), look=(6.6, 2.6, 1.2), fov=66)]
