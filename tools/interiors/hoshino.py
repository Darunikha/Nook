"""Hoshino, Tokyo: a tiny timber coffee house, long after ten at night. The door with the oval window is south, the bar along the street window is east."""
from kit import *
W, D, H = 5.8, 6.0, 2.9
CLAY, TIMBER, DARK, WOOD, AMBER, INDIGO, RED, PAPER, STRAW, POT = '#d9ab66', '#5a392a', '#46302a', '#8a5636', '#c98a2e', '#3d4f7c', '#b23a35', '#f3e0b8', '#c9b27a', '#b9694a'
SUN = None; SKY = ('#6a7fc4', .5); FILL = 74; LAMPS = 22
BOUNDS = [(.5, 5.3, .5, 5.4)]

def oval_door(w=.92, h=2.12):
    """the warm brown door with its oval pane"""
    m = [(0, .02), (w, .02), (w, h), (0, h)]; oval = [(w / 2 + .17 * math.cos(a), 1.42 + .33 * math.sin(a)) for a in [i * pi / 12 for i in range(24)]]
    slab(m, [oval], .05, WOOD, up=0); tube([(w / 2 + .18 * math.cos(a), -.008, 1.42 + .34 * math.sin(a)) for a in [i * pi / 12 for i in range(24)]], .02, shade(WOOD, 1.2), closed=True, n=1, res=8); tube([(w / 2, .02, 1.1), (w / 2, .02, 1.74)], .008, DARK, n=1, res=6); tube([(w / 2 - .16, .02, 1.42), (w / 2 + .16, .02, 1.42)], .008, DARK, n=1, res=6)
    box(w - .24, .02, .62, w / 2, -.012, .2, shade(WOOD, .88), .012); box(w - .4, .03, .46, w / 2, -.016, .28, shade(WOOD, 1.08), .014); tube([(w - .09, -.02, .98), (w - .09, -.075, 1.02), (w - .09, -.075, 1.3), (w - .09, -.02, 1.34)], .013, BRASS, n=2)
def slats(L, h, c, step=.075, d=.022):
    """upright battens over a darker board"""
    n = round(L / step); box(L, .02, h, 0, .0, 0, shade(c, .72), .002)
    for i in range(n): box(step * .56, d, h, -L / 2 + (i + .5) * L / n, -.018, 0, vary(c, .08), .004)
def shoji(w, h, nx=3, nz=6):
    box(w - .04, .008, h - .04, 0, .004, .02, PAPER, .001, glow=.22)
    for s in (-1, 1): box(.05, .035, h, s * (w / 2 - .025), 0, 0, DARK, .005)
    for z, t in ((0, .24), (h - .05, .05)): box(w, .034, t, 0, 0, z, DARK, .005)
    for i in range(1, nx): box(.014, .02, h - .28, (i / nx - .5) * w, -.006, .24, DARK, .002)
    for j in range(1, nz): box(w - .08, .02, .014, 0, -.006, .24 + (h - .28) * j / nz, DARK, .002)

def build():
    planks(W, D, '#7a4c33', .14, 1.9, 'y', tone=.11); box(W, D, .02, W / 2, D / 2, -.055, '#3f2a20', 0)
    e_open = [(.45, 1.5, .98, 2.12), (2.3, 5.25, .98, 2.12)]; s_open = [(.4, 1.08, .98, 2.12), (1.5, 2.42, 0, 2.12)]
    posts = lambda L, us: [box(.13, .09, H, u, -.03, 0, vary(TIMBER, .05), .012) for u in us]
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(*o) for o in e_open], .24, CLAY)
        window(.45, 1.5, .98, 2.12, TIMBER, 2, 2, depth=.2, trim=.08, inner=TIMBER); window(2.3, 5.25, .98, 2.12, TIMBER, 3, 1, depth=.2, trim=.08, inner=TIMBER, sill=False)
        with at(1.0, 0, 0): slats(1.72, .92, TIMBER)
        with at(4.0, 0, 0): slats(3.9, .92, TIMBER)
        posts(D, (.06, 1.92, 5.9)); box(D, .1, .14, D / 2, -.035, 2.24, TIMBER, .012)
        with at(3.78, 0, 2.44): shelf(3.2, .24, DARK, .032)      # the shelf of books over the window, as you see it from the street
        for u, L in ((2.25, 1.15), (3.75, .9), (4.75, .5)):
            with at(u, -.13, 2.442), put(dens=.8): book_row(L, .25, .17, full=.96)
        with at(3.55, -.13, 2.442): vase(INDIGO, .16, .055)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(.4, 1.08, .98, 2.12), outline(1.5, 2.42, .001, 2.12)], .24, CLAY); window(.4, 1.08, .98, 2.12, TIMBER, 1, 2, depth=.2, trim=.08, inner=TIMBER)
        with at(1.5, .1, 0): oval_door()
        for u in (1.44, 2.48): box(.12, .26, 2.2, u, .08, 0, DARK, .01)
        box(1.16, .26, .12, 1.96, .08, 2.12, DARK, .01); box(1.1, .4, .05, 1.96, .17, -.045, '#6f6a72', .006)
        glazed(.06, 1.34, .04, .94, AMBER, .16); glazed(.06, 1.34, 2.3, 2.74, AMBER, .16); glazed(1.14, 1.34, .98, 2.24, AMBER, .16)
        posts(W, (3.35, 5.74)); box(W, .1, .14, W / 2, -.035, 2.24, TIMBER, .012)
        with at(4.5, 0, 0): slats(2.2, .92, TIMBER)
        with at(4.0, -.02, 1.35): frame(.4, .52, DARK, PAPER, '#8f9fc0')
        with at(4.55, -.02, 1.5): frame(.34, .34, DARK, PAPER, '#c98a6a')
        with at(5.1, 0, 1.62): shelf(.8, .2, DARK)
        with at(4.76, -.1, 1.622), put(dens=.8): book_row(.42, .23, .15)
        with at(5.34, -.1, 1.622): vase('#e8dcc4', .18, .055)
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(4.45, 5.4, .001, 2.05)], .2, CLAY); box(1.4, .04, 2.4, 4.95, .7, 0, '#a86f3a', .001, glow=.25)
        for u in (4.39, 5.46): box(.12, .24, 2.12, u, .04, 0, DARK, .01)
        box(1.2, .24, .12, 4.92, .04, 2.05, DARK, .01)
        with at(4.925, -.04, 2.02): noren(.93, .82, INDIGO, 3, motif=False); five_petals(.12, PAPER, -.085, 0, -.42)
        glazed(.2, 4.2, .92, 1.56, AMBER, .16)
        with put(layer='shell'):
            box(4.0, .46, .86, 2.2, -.23, 0, TIMBER, .012); box(4.1, .52, .05, 2.2, -.26, .86, WOOD, .014)
            for i in range(6): box(.6, .024, .62, .25 + (i + .5) * 4.0 / 6, -.47, .14, shade(TIMBER, 1.16), .01)
        for z, L, u in ((1.62, 3.7, 2.2), (2.05, 3.7, 2.2)):
            with at(u, 0, z): shelf(L, .26, DARK, .035)
        with at(.42, -.13, 1.622), put(dens=.8): crockery(2.0, .2, 'cjct', ('#efe2c8', '#5a6b94', '#b08a5c', '#7f8f80', '#d9c39a'))
        with at(2.5, -.14, 1.622), put(dens=.8): book_row(1.5, .26, .17, full=.94)
        with at(.42, -.13, 2.052), put(dens=.8): crockery(3.5, .2, 'jjvjc', ('#8a5636', '#efe2c8', '#5a6b94', '#c9a05a', '#a86a48'))
        posts(W, (.06, 5.74)); box(W, .1, .14, W / 2, -.035, 2.44, TIMBER, .012)
    with wall('w', W, D):      # u = y
        slab(outline(-.3, D + .3, 0, H), [], .2, CLAY); posts(D, (.06, 4.42, 5.94)); box(D, .1, .14, D / 2, -.035, 2.44, TIMBER, .012)
        for u in (1.02, 3.78): 
            with at(u, 0, 0): bookcase(1.05, 2.32, .3, TIMBER, 6, .97, .5)
        with at(2.4, 0, 2.0): shelf(1.66, .26, DARK, .035)
        with at(1.6, -.14, 2.002), put(dens=.8): book_row(1.6, .27, .18, full=.97)
        with at(2.4, -.045, .98):      # a hanging scroll in the alcove
            box(.42, .006, .92, 0, 0, 0, PAPER, .001); box(.5, .004, .98, 0, .006, -.03, INDIGO, .001)
            for z in (-.04, .95): tube([(-.28, -.01, z), (.28, -.01, z)], .014, DARK, n=1, res=8)
            tube([(-.1, -.008, .12), (-.02, -.008, .4), (.08, -.008, .7)], .006, '#4a3a34', res=4); [five_petals(.045, '#d9848c', -.012, u, z, i, th=.002) for i, (u, z) in enumerate(((-.05, .36), (.06, .5), (.03, .62), (.12, .72), (-.02, .24)))]
        with at(5.18, -.02, 0): shoji(1.3, 2.2, 4, 6)
    with at(0, 0, H):
        box(W + .8, D + .8, .03, W / 2, D / 2, .14, shade(WOOD, .95), 0)
        for i in range(round(D / .24)): box(W + .4, .23, .03, W / 2, (i + .5) * .24, .1, vary(WOOD, .08), .003)
        for i in range(11): box(.07, D + .2, .09, .3 + i * (W - .6) / 10, D / 2, .01, vary(TIMBER, .06), .008)
        for y in (1.95, 4.05): box(W + .1, .18, .2, W / 2, y, -.18, vary(TIMBER, .05), .02, wob=.006)
    skirting(W, D, DARK, (('s', 1.45, 2.45), ('n', 4.4, 5.45)))
    with wall('n', W, D): box(1.2, .8, .03, 4.92, .4, -.03, '#6a4430', .003)
    # ---- the pavement and road under the windows
    with at(6.06, -4, -.05): flags(1.1, 15, '#8d8c9c', row=.6, tone=.07)
    box(8, 26, .03, 11.2, 3, -.2, '#6c6d84', 0)
    with at(-1, -3.2, -.05): flags(8, 2.94, '#8d8c9c', row=.6, tone=.07)
    with wall('e', W, D), at(0, .24, 0): slab(outline(-1.2, D + .24, 0, 4.6), [outline(*o) for o in e_open], .03, DARK); sheet(lambda s, t: Vector((1.9 + s * 3.8, .03 + .95 * t, 2.72 - .42 * t - .03 * math.sin(pi * t))), 12, 4, '#2f6a52', thick=.012); sheet(lambda s, t: Vector((1.9 + s * 3.8, .98, 2.3 - .14 * t)), 12, 1, '#2f6a52', thick=.012)
    # ---- furniture
    with put(layer='stuff'):
        with at(2.35, 4.35, 0):          # the coffee counter
            with put(layer='shell'):
                box(3.5, .5, .98, 0, .04, 0, TIMBER, .012); box(3.66, .74, .065, 0, 0, .98, WOOD, .02); box(3.5, .3, .04, 0, .16, 1.045, shade(WOOD, .85), .01)
                with at(0, -.21, .06): slats(3.5, .9, WOOD, .09, .026)
                box(3.52, .08, .08, 0, -.2, 0, DARK, .01)
                with at(1.75, .04, .06, pi / 2): slats(.5, .9, WOOD, .09, .02)
            with at(-.45, .1, 1.085): dripper(3, DARK)
            with at(-1.3, .1, 1.085): espresso('#a8a294', DARK) if 0 else pastry_case(.8, .42, .4, DARK)
            with at(.35, .12, 1.085): teapot('#4a4c50', 1.35, True)
            with at(.78, .1, 1.085): jar('#8a5636', .22, .07)
            with at(1.02, .12, 1.085): jar('#6b4430', .26, .075)
            with at(1.35, .08, 1.085): bud_vase('#5a6b94', .2, 'blossom', 5, .42)
            for u in (-.2, .75):
                with at(u, -.24, 1.045): cup('#efe2c8')
            with at(1.25, -.22, 1.045, .2): book_pile(3)
        with seat(2):
            for x in (1.55, 2.55, 3.5):
                with at(x, 3.58, 0): stool(.7, DARK, RED, .17)
        with seat(1):                     # the bar along the street window
            with put(layer='shell'): box(.46, 3.1, .055, W - .24, 2.2, .96, WOOD, .016); [box(.34, .05, .16, W - .18, y, .8, DARK, .01) for y in (.85, 2.2, 3.55)]
            for y in (1.55, 2.6, 3.4):
                with at(4.98, y, 0): stool(.7, DARK, RED, .17)
            with at(5.5, 2.62, 1.015, -pi / 2): open_book('#3e4f66', 1)
            with at(5.6, 2.28, 1.015): cup('#efe2c8')
            with at(5.62, 3.1, 1.015): shade_lamp(.36, '#f3cd80', BRASS, True, .7, .12)
            with at(5.6, 3.55, 1.015, -pi / 2 + .1): book_pile(5)
        with at(5.58, 1.2, 1.015, -pi / 2 - .5): sitting_cat()
        with at(5.62, 1.72, 1.015): bud_vase('#efe2c8', .16, 'blossom', 3, .3)
        with seat(3), at(.42, 2.4, 0, pi / 2):      # the seat between the bookcases
            with put(layer='shell'): box(1.66, .72, .36, 0, 0, 0, TIMBER, .012); [box(.72, .02, .24, s * .4, -.365, .06, shade(TIMBER, 1.15), .01) for s in (-1, 1)]
            for s in (-1, 1): soft(.82, .7, .14, s * .415, -.01, .36, vary(INDIGO, .03), e=5, puff=.16)
            for u, c, s in ((-.58, RED, .42), (-.12, '#e6d2a2', .38), (.5, '#6d7fa8', .42)): cushion(c, u, .18, .51, s, rr(-.1, .1), -.28)
        with at(1.42, 2.42, 0): low_table(.62, .78, .46, '#8a5636')
        with at(1.4, 2.6, .46): teapot('#4a4c50', .95, True)
        with at(1.52, 2.25, .46): cup('#5a6b94', '#7f9a5a', 1, False, False)
        with at(1.28, 2.3, .46, 1.4): book_pile(2)
        with seat(4), at(2.55, 1.35, 0):            # a table for two under the lantern
            box(.8, .8, .04, 0, 0, .7, WOOD, .014); box(.62, .62, .06, 0, 0, .64, DARK, .008); box(.1, .1, .64, 0, 0, .03, DARK, .01); box(.5, .5, .04, 0, 0, 0, DARK, .012)
            with at(-.68, .02, 0, pi / 2 - .05): dining(DARK, RED, 'splat')
            with at(.68, .04, 0, -pi / 2 + .1): dining(DARK, INDIGO, 'splat')
            with at(.02, .22, .74): bud_vase('#5a6b94', .17, 'blossom', 5, .34)
            with at(-.22, -.05, .74): cup('#efe2c8')
            with at(.12, -.18, .74, .12): open_book('#7a3a3f', 1)
            with at(.28, .1, .74, .4): book_pile(2)
        with at(.42, .32, 0):                        # the record player
            box(.62, .44, .62, 0, 0, 0, TIMBER, .012); [box(.26, .02, .46, s * .145, -.225, .08, shade(TIMBER, 1.16), .01) for s in (-1, 1)]
            with at(0, .0, .62): record_player('#8a5636')
        rug(1.9, 1.6, '#8f3f3c', '#3b4468', 2.55, 1.35)
        for x, y, d, r in ((2.5, 1.5, .5, .2), (1.2, 2.55, .5, .19), (4.6, 2.5, .42, .2), (3.95, .75, .4, .16)):
            with at(x, y, 0): moon_lantern(H, d, r, 1.0 if r > .195 else .75)
        for x, c in ((1.2, '#f0d49a'), (2.35, RED), (3.5, '#f0d49a')):
            with at(x, 4.2, 0): chochin(H, .5, .13, .32, c, .7)
        # ---- small green things
        with at(5.35, .38, 0): tall_plant(.18, .36, POT, 1.0, 7, .4)
        with at(5.4, 4.1, 0): tall_plant(.17, .34, '#8b8f98', .95, 7, .4)
        for y, k in ((5.3, 'fern'), (4.8, 'leaf')):
            with at(5.96, y, .985): pot(.07, .12, POT, False); bush(k, .11, .18, 14, .15, .1)
        with at(5.05, -.03, .985): pot(.07, .12, '#8b8f98', False); bush('leaf', .11, .18, 14, .13, .1)
        with at(4.05, 5.75, .912): pot(.08, .13, '#5a6b94', False); bush('fern', .13, .2, 14, .18, .11)
        with at(.22, 4.2, 2.35): pot(.08, .13, POT, False); trail([(0, 0, .13), (.14, -.03, .1), (.2, -.05, -.25), (.18, -.05, -.62)], 'ivy', .035, .13, .04)
        with at(.22, .72, 2.35): pot(.08, .13, '#8b8f98', False); trail([(0, 0, .13), (.14, .03, .1), (.2, .05, -.2), (.18, .05, -.5)], 'ivy', .035, .13, .04)
        for y in (.0, 1.0, 4.9): 
            with at(6.32, y, 0): pot(.17, .32, POT); bush('leaf', .28, .6, 30, .26, .28)
        for y in (2.0, 3.0):
            with at(6.5, y, 0): stool(.62, DARK, RED, .17)
        with at(8.6, 3.4, 0, pi / 2 + .06): bicycle('#8a8f9c', True) if 0 else None

ARRIVE = dict(eye=(3.8, .62, 1.6), look=(2.2, 4.6, 1.2), fov=62)
SEATS = [dict(id='window-bar', n=1, name='The street window', kind='Window seating', note='A red stool, one lamp, and the cat for company.', spot=(5.0, 2.6, 1.1), eye=(4.8, 2.95, 1.36), look=(6.2, 1.2, 1.22), fov=66),
         dict(id='coffee-counter', n=2, name='The coffee counter', kind='Study table', note='Watch the water go through, slowly. Nobody minds how late it is.', spot=(2.55, 3.58, 1.1), eye=(2.75, 3.2, 1.38), look=(2.1, 5.6, 1.3), fov=66),
         dict(id='borrowed-novels', n=3, name='The borrowed novels', kind='Reading corner', note='A quiet seat with a bookcase at each shoulder. Other people finished these here.', spot=(.6, 2.4, 1.1), eye=(.72, 2.35, 1.24), look=(4.6, 2.75, 1.15), fov=66),
         dict(id='record-table', n=4, name='The table by the record', kind='Study table', note='Something turned low, a lantern overhead, and time.', spot=(2.55, 1.35, 1.12), eye=(1.75, 1.0, 1.3), look=(4.6, 3.1, 1.14), fov=64)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(4.9, 5.2, 1.6), look=(1.2, 1.2, 1.1), fov=66), dict(eye=(3.4, 3.4, 1.6), look=(4.6, .0, 1.2), fov=70)]
