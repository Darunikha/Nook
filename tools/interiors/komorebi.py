"""Komorebi, Kyoto: a timber tea room looking into a garden. You come in from the south; the garden is west and north, the counter east."""
from kit import *
W, D, H = 7.4, 6.2, 3.15
WOOD, DARK, PLASTER, PAPER, RED, PALE = '#9a5f3a', '#6b4029', '#f3e6c8', '#fbf3df', '#c0453a', '#a9c2cb'
SUN = dict(dir=(.80, -.34, -.62), power=3.6, color='#ffe9c8', angle=3); SKY = ('#f7f6ec', 1.45); FILL = 130; LAMPS = 4
BOUNDS = [(.7, 6.9, .4, 5.8), (3.2, 7.0, 6.6, 7.9)]
def shoji(u, w, z0, z1, y=.06, nx=3, nz=6):
    """a paper screen, centred on u"""
    h = z1 - z0; box(w, .012, h, u, y, z0, PAPER, .001)
    for s in (-1, 1): box(.045, .036, h, u + s * (w / 2 - .0225), y, z0, WOOD, .005)
    for z, q in ((z0, .3), (z1 - .05, .05)): box(w, .034, q, u, y, z, WOOD, .005)
    for i in range(1, nx): box(.014, .026, h - .3, u - w / 2 + i * w / nx, y, z0 + .3, WOOD, .003)
    for i in range(1, nz): box(w - .06, .026, .014, u, y, z0 + .3 + i * (h - .35) / nz, WOOD, .003)
def bays(us, L, low=.0):
    """posts at us, and the two long rails that tie them together"""
    for u in us: box(.13, .15, H, u, -.03, 0, vary(WOOD, .06), .012)
    for z, h in ((2.12, .11), (2.62, .09), (H - .16, .16)): box(L, .12, h, L / 2, -.03, z, WOOD, .01)
def build():
    planks(W, D, '#c98f5c', .16, 1.9, 'y', tone=.09); box(W, D, .02, W / 2, D / 2, -.055, '#8a5c3a', 0)
    wn = [(.15, 1.95), (2.1, 4.05), (4.2, 6.05)]
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(a, b, z, t) for a, b in wn for z, t in ((.62, 2.1), (2.25, 2.6))], .2, PLASTER); bays((.07, 2.02, 4.12, 6.13), D)
        for a, b in wn: window(a, b, .62, 2.1, WOOD, 2, 1, depth=.2, trim=.03); window(a, b, 2.25, 2.6, WOOD, 4, 1, depth=.2, sill=False, trim=.02); box(b - a, .03, .1, (a + b) / 2, .02, 1.98, RED, .004); box(b - a + .06, .05, .5, (a + b) / 2, -.03, .06, DARK, .008)
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(.3, 1.6, .62, 2.1), outline(.3, 1.6, 2.25, 2.6), outline(1.75, 2.75, 2.25, 2.6), outline(2.95, 5.6, .001, 2.1), outline(2.95, 5.6, 2.25, 2.6)], .2, PLASTER); bays((.22, 1.67, 2.85, 5.7, 7.33), W)
        window(.3, 1.6, .62, 2.1, WOOD, 1, 1, depth=.2, trim=.03); window(.3, 1.6, 2.25, 2.6, WOOD, 3, 1, depth=.2, sill=False, trim=.02); window(1.75, 2.75, 2.25, 2.6, WOOD, 2, 1, depth=.2, sill=False, trim=.02); window(2.95, 5.6, 2.25, 2.6, WOOD, 6, 1, depth=.2, sill=False, trim=.02)
        shoji(2.26, 1.06, .02, 2.1, -.02); shoji(3.3, .72, .03, 2.1, .06, 2); shoji(5.28, .66, .03, 2.1, .1, 2); box(2.66, .26, .05, 4.27, .1, -.03, DARK, .006); box(1.3, .05, .5, .95, -.03, .06, DARK, .008)
        with at(6.5, 0, 1.15): box(.44, .012, .95, 0, -.01, 0, '#fbf3df', .002); box(.36, .014, .5, 0, -.012, .26, '#dfe6d8', .001); tube([(-.27, -.012, .95), (.27, -.012, .95)], .012, DARK, n=1); tube([(-.27, -.014, 0), (.27, -.014, 0)], .014, DARK, n=1); tube([(-.1, -.022, .34), (-.02, -.022, .5), (.1, -.022, .56), (.06, -.022, .7)], [.012, .009, .005], '#5f7a66')
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .2, PLASTER); bays((.07, 1.0, 4.35, 6.13), D); box(3.2, .03, 1.0, 2.68, -.015, .95, '#b98458', .002)
        for z in (1.32, 1.72, 2.12):
            with at(2.68, 0, z): shelf(3.2, .26, DARK, .035, False)
            with at(1.12, 0, z + .001), put(dens=.8): crockery(3.1, .24, 'cjptc' if z < 2 else 'jpjb', ('#e9dcc0', '#7f9a8a', '#a9643f', '#56707c', '#caa26b', '#d8cbb4'))
        box(3.2, .48, .9, 2.68, -.24, 0, WOOD, .01); box(3.26, .52, .045, 2.68, -.26, .9, DARK, .01)
        for i in range(6): box(.49, .02, .7, 1.35 + i * .532, -.485, .1, shade(WOOD, 1.12), .01)
        shoji(5.25, 1.6, .02, 2.1, -.02, 5)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(3.9, 5.5, .001, 2.1), outline(3.9, 5.5, 2.25, 2.6)], .2, PLASTER); bays((.07, 2.0, 3.8, 5.6, 7.33), W); window(3.9, 5.5, 2.25, 2.6, WOOD, 4, 1, depth=.2, sill=False, trim=.02)
        shoji(4.3, .84, .02, 2.1, .06, 3); shoji(5.1, .84, .02, 2.1, .1, 3)
        # the alcove: one scroll, one branch
        box(1.7, .5, .14, 2.9, -.25, 0, DARK, .012); box(1.62, .46, .03, 2.9, -.25, .14, '#cdbb86', .006)
        with at(2.9, 0, .85): box(.42, .012, 1.15, 0, -.01, 0, '#fbf3df', .002); disc(.11, .004, 0, -.02, .7, '#c8574a', .001) if 0 else box(.3, .014, .6, 0, -.012, .3, '#e2dcc2', .001); tube([(-.25, -.012, 1.15), (.25, -.012, 1.15)], .012, DARK, n=1); tube([(-.25, -.014, 0), (.25, -.014, 0)], .014, DARK, n=1)
        for z, L in ((1.3, 1.3), (1.75, 1.0)):
            with at(.95, 0, z): shelf(L, .22, WOOD, .032)
            with at(.95 - L / 2 + .05, 0, z + .001): book_row(L * .45, .24, .16, ['#8d4438', '#48635f', '#c9a87c', '#5f6f4d', '#d8c39c'])
        with at(1.25, -.11, 1.31): teapot('#56707c', .9)
    with at(0, 0, H):
        box(W + .4, D + .4, .05, W / 2, D / 2, .16, '#ead3b8', 0)
        for i in range(5): box(.13, D + .1, .19, .12 + i * (W - .24) / 4, D / 2, -.03, DARK, .012)
        for i in range(9): box(W, .05, .07, W / 2, .2 + i * (D - .4) / 8, .1, WOOD, .008)
        box(W, .17, .22, W / 2, D / 2, -.17, DARK, .014)
    # ---- the veranda and the edge of the garden
    with at(2.3, D + .2, -.03): planks(5.4, 1.75, '#b98458', .15, 2.4, 'x', tone=.08); box(5.4, 1.75, .02, 2.7, .87, -.06, '#6b4029', 0); box(5.4, .06, .3, 2.7, 1.74, -.33, DARK, .01)
    for x in (2.4, 5.0, 7.6): box(.13, .13, 2.75, x, 7.85, -.3, WOOD, .012)
    for z in (.36, .72): box(2.55, .05, .05, 6.3, 7.88, z, WOOD, .01)
    for i in range(10): box(.03, .03, .4, 5.1 + i * .26, 7.88, .36, WOOD, .004)
    box(5.6, 1.9, .06, 5.0, 7.45, 2.62, WOOD, .01, tilt=-.12)
    for i in range(12): box(.06, 1.9, .07, 2.4 + i * .48, 7.45, 2.55, DARK, .008, tilt=-.12)
    box(14, 15, .1, 3.0, 5.0, -.4, '#a9b07c', .02)
    for i, (x, y, s) in enumerate(((3.6, 8.5, 1), (4.0, 9.1, .9), (3.5, 9.7, .8), (-1.0, 1.2, .9), (-1.2, 3.8, 1.1), (-1.1, 5.4, .8))): soft(.75 * s, .55 * s, .28 * s, x, y, -.36, '#b8ad9a', e=2.6)
    with at(5.6, 9.1, -.28): lathe([(0, 0), (.22, 0), (.2, .1), (.09, .14), (.08, .62), (.2, .7), (.2, .76), (0, .76)], 0, 0, 0, '#a9a08e', 6, smooth=False); box(.26, .26, .24, 0, 0, .76, '#b5ab98', .02); lathe([(0, 1.0), (.34, 1.0), (.3, 1.06), (.08, 1.2), (.05, 1.3), (0, 1.34)], 0, 0, 0, '#a09784', 6, smooth=False)
    with put(layer='stuff'):
        with seat(1):       # the red bench under the garden windows
            with at(.36, 3.1, 0, pi / 2): banquette(5.6, RED, DARK, .86)
            with at(1.28, 2.0, 0, pi / 2): plank_table(1.25, .74, .73, '#7a4a30', '#5a3a28', 4)
            with at(2.05, 1.72, 0, -pi / 2 + .1): dining()
            with at(2.08, 2.34, 0, -pi / 2 - .12): dining()
            with at(1.2, 2.2, .73, -.5): teapot('#4f7d68', 1.35)
            with at(1.42, 1.75, .73, .4): cup('#a9643f', '#8a9a4a', 1.1)
            with at(1.15, 1.62, .73): cup('#e9dcc0', '#8a9a4a', 1.1)
            with at(1.05, 2.47, .73): vase('#e9dcc0', .15, .05); sprig('blossom', (0, 0, .13), (.2, .1, 1), .3); sprig('blossom', (0, 0, .13), (-.3, -.1, 1), .24)
        with at(1.28, 4.35, 0, pi / 2): plank_table(1.25, .74, .73, '#7a4a30', '#5a3a28', 4)
        with at(2.06, 4.05, 0, -pi / 2): dining()
        with at(2.04, 4.68, 0, -pi / 2 + .2): dining()
        with at(1.25, 4.6, .73): cup('#56707c', '#8a9a4a', 1.1)
        with at(1.35, 4.2, .73): pot(.09, .15, '#d9b28a', False); bush('leaf', .15, .24, 20, .14, .13, 'geranium', 6, .1)
        with seat(2):       # the table before the paper screens
            with at(3.75, 3.05, 0, .06): plank_table(1.15, .76, .73, '#7a4a30', '#5a3a28', 4)
            with at(3.5, 3.68, 0, .1): dining()
            with at(4.05, 3.66, 0, -.12): dining()
            with at(3.75, 2.42, 0, pi + .1): dining()
            with at(3.95, 3.1, .73, .8): teapot('#a9643f', 1.0)
            with at(3.6, 2.9, .73): cup('#7f9a8a', '#8a9a4a', 1.1)
            with at(3.35, 3.2, .73, .2): book_pile(2, ['#48635f', '#c9a87c'])
        with seat(3):       # the counter
            with at(5.75, 3.55, 0), put(layer='shell'): box(.55, 3.1, .93, 0, 0, 0, WOOD, .012); box(.72, 3.25, .055, -.04, 0, .93, DARK, .014); [box(.022, .47, .74, -.285, -1.3 + i * .52, .1, shade(WOOD, 1.1), .01) for i in range(6)]
            for y in (2.6, 3.5, 4.4):
                with at(5.12, y, 0, -pi / 2 + rr(-.2, .2)): stool(.66, '#6b4029', PALE)
            with at(5.8, 2.45, .985, 2.4): teapot('#3b3733', 1.15, True)
            with at(5.62, 3.4, .985): cup('#a9643f', '#8a9a4a', 1.1)
            with at(5.62, 4.35, .985): cup('#7f9a8a', '#8a9a4a', 1.1)
            with at(5.85, 4.85, .985): vase('#56707c', .26, .07); [sprig('maple', (0, 0, .24), (rr(-.6, .6), rr(-.6, .6), 1), .36) for _ in range(6)]
            with at(5.85, 3.75, .985): box(.3, .2, .03, 0, 0, 0, '#c98f5c', .006); [soft(.06, .06, .045, -.09 + i * .09, 0, .03, c, e=2.2) for i, c in enumerate(('#e8a6a0', '#a9b97a', '#f3e6d0'))]
        with seat(4):       # the veranda
            with at(4.9, 7.0, 0, .05): low_table(1.0, .62, .33, '#8d5a38')
            for x, y, t, c in ((4.75, 6.5, .1, PALE), (5.15, 7.52, pi - .1, RED), (5.75, 7.0, -1.5, '#e2cf9e')): soft(.52, .52, .1, x, y, 0, c, e=4, puff=.2, turn=t)
            with at(5.05, 7.05, .33, .6): teapot('#4f7d68', 1.05)
            with at(4.72, 6.86, .33): cup('#e9dcc0', '#8a9a4a', 1.1)
            with at(5.2, 6.82, .33): cup('#a9643f', '#8a9a4a', 1.1)
        for x, y, k in ((1.6, 3.1, 'lantern'), (3.75, 3.0, 'paper'), (5.3, 2.5, 'paper'), (5.3, 4.6, 'paper')):
            with at(x, y, H - .1, scale=1.35): pendant(0, .62 if k == 'paper' else .55, k, IRON)
        with at(.42, 5.78, 0): pot(.17, .3, '#56707c'); bush('leaf', .3, .7, 34, .24, .3)
        with at(6.95, .55, 0): pot(.22, .38, '#a9643f'); bush('bamboo', .42, 1.5, 60, .4, .32)
        with at(4.5, .32, .17): vase('#4a4541', .3, .09, .4); branch([(0, 0, .28), (.1, .02, .6), (.3, .05, .95)], .012, 'blossom', n=9, size=.2, spread=.05)
        with at(2.45, 5.85, 0): pot(.15, .26, '#7f9a8a'); bush('fern', .3, .5, 26, .36, .22)
        for x, y in ((2.62, 6.65), (7.35, 6.75)):
            with at(x, y, 0): pot(.19, .32, '#56707c'); bush('maple' if x > 5 else 'fern', .34, .8, 34, .3, .3)
        for i in range(9):      # clipped bushes, bamboo and a maple in the garden
            with at(-1.6 + rr(-.3, .3), .2 + i * .72, -.3): bush('leaf' if i % 3 else 'fern', rr(.4, .6), rr(.6, .85), 34, .3, 0, 'geranium' if i % 3 == 1 else None, 10, .13)
        for i in range(6):
            with at(1.2 + i * 1.3, 10.2 + rr(-.3, .3), -.3): bush('leaf', .6, .8, 34, .34, 0)
        for x, y in ((-2.2, 1.0), (-2.4, 4.9), (7.9, 9.6)):
            with at(x, y, -.3): branch([(0, 0, 0), (.1, .1, 1.2), (.4, -.1, 2.3), (.9, .2, 3.0)], .07, 'maple', n=70, size=.5, spread=.55)
        for i in range(14): x = 1.6 + i * .16; tube([(x, 9.6 + rr(-.3, .3), -.3), (x + rr(-.1, .1), 9.7, 3.2)], .022, '#93a463', n=1); [sprig('bamboo', (x + rr(-.2, .2), 9.6 + rr(-.3, .2), rr(1.2, 3.1)), (rr(-1, 1), rr(-.5, .5), rr(-.2, .6)), .42, rr(.8, 1.05)) for _ in range(6)]

APPROACH = dict(eye=(2.75, -2.2, 1.6), look=(2.75, 3.0, 1.3), fov=52)
ARRIVE = dict(eye=(5.6, .75, 1.58), look=(2.3, 4.4, 1.2), fov=56)
SEATS = [dict(id='bench', n=1, name='The red bench', kind='Window seating', note='The whole garden behind your shoulder, tea within reach.', spot=(1.28, 2.0, 1.15), eye=(.62, 1.65, 1.18), look=(2.6, 4.6, 1.0), fov=62),
         dict(id='screens', n=2, name='The table by the screens', kind='Study table', note='Paper-soft light and room for all your books.', spot=(3.75, 3.05, 1.15), eye=(3.75, 2.3, 1.24), look=(3.7, 5.0, 1.0), fov=60),
         dict(id='counter', n=3, name='The tea counter', kind='Counter stool', note='Close to the kettle and the shelves of pottery.', spot=(5.4, 3.5, 1.35), eye=(5.0, 3.45, 1.3), look=(6.9, 3.95, 1.25), fov=62),
         dict(id='veranda', n=4, name='The garden veranda', kind='Garden seating', note='A cushion on the boards, just outside the open screens.', spot=(4.9, 7.0, .7), eye=(5.75, 6.85, 1.05), look=(3.9, 8.9, .72), fov=64)]
VIEWS = [dict(eye=(5.6, .75, 1.58), look=(2.3, 4.4, 1.2), fov=70), dict(eye=(1.0, 5.4, 1.6), look=(5.0, 1.6, 1.1), fov=68), dict(eye=(1.1, .7, 1.6), look=(5.2, 4.4, 1.1), fov=68), dict(eye=(4.7, 5.5, 1.6), look=(2.2, 1.0, 1.0), fov=68), dict(eye=(.62, 1.65, 1.2), look=(2.6, 4.6, 1.0), fov=66), dict(eye=(3.75, 2.2, 1.35), look=(3.7, 5.0, 1.0), fov=66), dict(eye=(4.7, 3.3, 1.45), look=(6.9, 3.8, 1.2), fov=70), dict(eye=(5.95, 6.75, 1.3), look=(4.0, 8.7, .55), fov=70), dict(eye=(3.0, 7.7, 1.4), look=(5.8, 6.4, .8), fov=68), dict(eye=(3.9, 1.0, 1.7), look=(4.1, 3.6, 3.0), fov=72)]
