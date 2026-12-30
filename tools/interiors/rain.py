"""Rain & Pages, Edinburgh: a timber bookshop café on a wet afternoon. The street is north behind tall green-framed glass, the fire south, a small coffee counter east, books everywhere else."""
from kit import *
W, D, H = 6.8, 6.2, 3.05
WOOD, DARK, WALLC, STONE, SAGE, GREEN, FRAME = '#7d4d30', '#5a3824', '#d2ab7e', '#a59584', '#6f8069', '#5d7560', '#3c5a4c'
MIX = ['#8d4438', '#4f655c', '#b98a43', '#6a6f4d', '#7a5548', '#c9a87c', '#4b5a66', '#a5644a', '#d8c39c', '#7a3a3a', '#46574a']
SUN = None; SKY = ('#b9b6cc', 1.25); FILL = 74; LAMPS = 26
BOUNDS = [(.8, 6.0, .6, 5.6)]
def picture(u, z, w, h, c, m): 
    with at(u, 0, z): frame(w, h, c, '#e6d3ac', m)
def build():
    planks(W, D, '#94603c', .15, 1.7, 'y', tone=.12); box(W + .3, D + .3, .02, W / 2, D / 2, -.055, '#4a3020', 0)
    for x, y, w, d in ((W / 2, .02, W, .04), (W - .02, D / 2, .04, D), (.02, D / 2, .04, D)): box(w, d, .12, x, y, -.02, '#5a3824', .006)
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(.75, 1.85, .001, 2.15), outline(.75, 1.85, 2.3, 2.8), outline(2.05, 6.1, .85, 2.8)], .25, WALLC)
        window(2.05, 6.1, .85, 2.8, FRAME, 4, 1, depth=.2, trim=.09, bar=.05); box(4.0, .055, .06, 4.075, .11, 2.18, FRAME, .006); window(.75, 1.85, 2.3, 2.8, FRAME, 2, 1, depth=.2, sill=False, trim=.05)
        with at(1.3, .08, 0):   # the street door, glazed above
            for s in (-1, 1): box(.13, .05, 2.1, s * .46, 0, .02, FRAME); box(.09, .22, 2.15, s * .565, 0, 0, FRAME); box(.09, .04, 2.2, s * .6, -.1, 0, FRAME, .01)
            for z, h in ((.02, .2), (.86, .12), (2.0, .12)): box(.95, .048, h, 0, 0, z, FRAME)
            for s in (-1, 1): box(.34, .02, .66, s * .2, 0, .22, shade(FRAME, .88), .01); box(.24, .034, .48, s * .2, 0, .31, FRAME, .014)
            box(.05, .046, .66, 0, 0, .22, FRAME, .006); box(.03, .04, 1.04, 0, 0, .97, FRAME, .004); tube([(.44, -.05, .92), (.44, -.09, .95), (.44, -.09, 1.2), (.44, -.05, 1.23)], .011, BRASS)
            box(.34, .012, .2, 0, -.035, 1.5, '#e9d6ae', .004); tube([(-.14, -.035, 1.7), (0, -.03, 1.86), (.14, -.035, 1.7)], .004, IRON, n=1)
        for u in (.68, 1.95, 6.2): box(.13, .06, H, u, -.02, 0, FRAME, .012); box(.17, .08, .14, u, -.03, 2.82, shade(FRAME, 1.15), .012)
        box(5.8, .07, .16, 3.5, -.03, 2.86, FRAME, .014)
        with at(3.72, 0, 0):    # low shelves under the window
            with put(layer='shell'): box(3.5, .34, .05, 0, -.17, .8, WOOD, .012); box(3.5, .32, .08, 0, -.16, 0, DARK, .008); box(3.44, .3, .025, 0, -.16, .42, WOOD, .004); [box(.035, .32, .8, u, -.16, 0, WOOD, .006) for u in (-1.73, -.58, .58, 1.73)]
            for u in (-1.7, -.55, .6):
                for z in (.085, .45):
                    with at(u, -.17, z), put(dens=.8): book_row(1.1, .3, .22, MIX, rr(.85, 1))
            with put(layer='stuff'):
                with at(-1.55, -.17, .851): book_row(.55, .24, .16, MIX)
                with at(-.6, -.17, .85, .1): book_pile(4, MIX)
                with at(.35, -.17, .85): bouquet('#8fa08c', ('hydrangea',), 7, .19, .06, .19, .11)
                with at(1.4, -.17, .85, .2): book_pile(4, MIX)
                with at(1.0, -.17, .85): shade_lamp(.42, '#f3cf86', BRASS, True, .7, .13)
    with wall('e', W, D):       # the coffee counter, then books
        slab(outline(-.3, D + .3, 0, H), [], .2, WALLC); box(2.3, .03, 1.25, 1.75, -.015, 0, WOOD, .004); box(2.3, .012, 1.5, 1.75, -.008, 1.25, '#b98a5c', .002)
        for z in (1.38, 1.76, 2.14):
            with at(1.75, 0, z): shelf(2.1, .24, DARK, .034, False)
            with at(.75, 0, z + .001), put(dens=.8): crockery(2.0, .22, 'cjptc' if z < 2 else 'jbtj', ('#f0e3cc', '#8fa08c', '#b5775a', '#7d8a86', '#d3ad7c'), gap=.045)
        for u in (.68, 2.82): box(.07, .27, 1.65, u, -.135, .98, DARK, .008)
        box(2.24, .29, .07, 1.75, -.145, 2.6, DARK, .014)
        for u, w in ((3.85, 1.6), (5.4, 1.45)):
            with at(u, 0, 0): bookcase(w, 2.62, .3, WOOD, 7, 1, .62, MIX)
            with at(u, -.15, 2.68): book_pile(3, MIX)
        with at(1.75, -1.02, 0):     # the counter itself
            box(1.95, .5, .96, 0, 0, 0, WOOD, .012); box(2.1, .62, .055, 0, -.02, .96, DARK, .014); box(1.98, .53, .1, 0, 0, 0, DARK, .01)
            for i in range(4): box(.44, .02, .66, -.73 + i * .487, -.26, .18, shade(WOOD, 1.12), .012); box(.32, .03, .54, -.73 + i * .487, -.262, .24, shade(WOOD, .97), .014)
        with at(1.05, -.27, 1.0): pass
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .2, WALLC); box(D, .035, 1.0, D / 2, -.017, 0, WOOD, .004); box(D, .07, .05, D / 2, -.03, 1.0, DARK, .01)
        for i in range(11): box(.44, .02, .62, .3 + i * .56, -.04, .22, shade(WOOD, 1.1), .012)
        for u in (.95, 2.6):
            with at(u, 0, 0): bookcase(1.58, 2.62, .32, WOOD, 7, 1, .62, MIX)
        for u in (.12, 1.775, 3.44): box(.1, .36, 2.72, u, -.18, 0, DARK, .014)
        box(3.5, .4, .12, 1.78, -.2, 2.7, DARK, .016)
        for u, z, w, h, c in ((3.85, 1.95, .44, .58, '#a5795a'), (4.42, 1.72, .5, .68, '#7d8f86'), (3.85, 1.3, .36, .46, '#b98a43'), (4.98, 2.02, .38, .48, '#8d6a5a'), (4.98, 1.4, .38, .48, '#6f7f80')): picture(u, z, w, h, DARK, c)
        with at(5.6, 0, 1.95): sconce(BRASS, .8)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [], .2, WALLC); stones(2.4, 4.4, 1.3, H, STONE, -.0, .24, .05)
        with at(3.4, 0, 0): fireplace(1.8, 1.22, .34, STONE, DARK)
        for u in (1.1, 5.7):
            with at(u, 0, 0): bookcase(1.9, 2.62, .3, WOOD, 7, 1, .62, MIX)
        with at(2.75, -.2, 1.32): book_row(.45, .24, .16, MIX)
        with at(3.4, -.1, 1.55): frame(.86, .62, BRASS, '#aebcbe', '#7d8f86')
        with at(3.95, -.2, 1.32): jar('#6f8069', .2, .06)
        with at(4.15, -.2, 1.32): lathe([(0, 0), (.05, 0), (.045, .015), (.012, .03), (.012, .12), (.022, .13), (0, .13)], 0, 0, 0, BRASS, 16); lathe([(0, .13), (.011, .13), (.011, .27), (0, .275)], 0, 0, 0, '#f4e8cc', 10)
    with at(0, 0, H):
        box(W + .8, D + .8, .05, W / 2, D / 2, .26, '#7a5236', 0)
        with at(0, 0, .15): planks(W + .1, D + .1, '#b98a60', .3, 3, 'y', tone=.05)
        for i in range(6): box(.17, D + .1, .2, .25 + i * (W - .5) / 5, D / 2, -.08, DARK, .02)
        for y in (.2, D / 2 + .1, D - .1): box(W, .2, .24, W / 2, y, -.22, DARK, .02)
    box(1.0, .5, .012, 1.3, 5.75, .001, '#8a6f52', .004)
    with at(-3, 6.4, -.12): flags(13, 3.0, '#8a8a98', row=.5)
    with put(layer='stuff'):
        rug(2.5, 1.8, '#8d5444', '#5c3f34', 3.4, 1.75)
        with seat(1):       # the armchair by the window
            with at(4.95, 4.75, 0, -.95): armchair(SAGE, DARK, '#d3a876', False)
            with at(5.75, 5.35, 0): shade_lamp(1.62, '#f3cf86', BRASS, k=1.4, r=.25)
            with at(4.2, 5.2, 0): round_table(.3, .56, '#a06a42', DARK)
            with at(4.27, 5.12, .56): cup()
            with at(4.1, 5.28, .56, .4): book_pile(2, MIX)
        with seat(2):       # the fireside
            with at(2.15, 1.75, 0, 1.95 - pi / 2 + .45): armchair(GREEN, DARK, '#c98b5a', True)
            with at(1.55, 1.15, 0): shade_lamp(1.55, '#f3cf86', BRASS, k=1.2, r=.23)
            with at(2.7, 2.35, 0): stool(.46, WOOD, None, .18)
            with at(2.68, 2.33, .46): cup()
            with at(1.5, 2.3, 0, .5): book_pile(6, MIX, 1.2)
        with at(4.75, 1.6, 0, -1.95 + pi / 2 - .45): armchair('#8a5a44', DARK, '#d8c39c', True)
        with at(5.35, 1.1, 0, .2): book_pile(8, MIX, 1.25)
        with seat(3):       # the long table in the middle, half of it cleared for you
            with at(3.35, 3.65, 0): plank_table(1.9, .85, .76, '#a06a42', DARK, 5)
            with at(2.7, 3.55, .76, .1): book_pile(4, MIX, 1.15)
            with at(2.72, 3.55, .91, .3): cat()
            with at(3.1, 3.86, .76): bouquet('#8fa08c', ('hydrangea',), 9, .22, .07, .2, .13)
            with at(4.05, 3.8, .76, -.2): book_pile(4, MIX, 1.15)
            with at(3.65, 3.42, .76, .1): open_book('#4f655c', 1.1)
            with at(3.35, 3.42, .76): cup()
            with at(4.12, 3.42, .76): shade_lamp(.44, '#f3cf86', BRASS, True, .9, .13)
            with at(3.6, 2.95, 0, pi + .08): dining('#6f4429', '#7d8a6a')
            with at(2.85, 2.98, 0, pi - .15): dining('#6f4429', '#7d8a6a')
            with at(3.0, 4.38, 0, .1): dining('#6f4429', '#7d8a6a')
        with seat(4):       # the green chair beside the gramophone
            with at(.42, 4.75, 0, -pi / 2): plank_table(1.15, .55, .74, '#a06a42', DARK, 3)
            with at(.4, 4.98, .74, pi / 2 + .5): gramophone()
            with at(.4, 4.42, .74): pot(.1, .16, '#b5775a', False); bush('leaf', .2, .36, 24, .22, .13)
            with at(1.45, 4.6, 0, -1.1): armchair(GREEN, DARK, None, False)
            with at(.5, 5.6, 0): shade_lamp(1.6, '#f3cf86', BRASS, k=1.3, r=.25)
            with at(.75, 5.3, 0, .2): book_pile(5, MIX, 1.2)
        # a little table for two in the window
        with at(2.75, 5.2, 0): round_table(.38, .74, '#a06a42', DARK)
        with at(2.75, 5.2, .74): bouquet('#a9b0a0', ('hydrangea',), 7, .18, .06, .18, .11)
        with at(2.98, 5.1, .74): cup()
        with at(3.38, 5.25, 0, -pi / 2 + .1): dining('#6f4429', '#7d8a6a')
        with at(2.68, 4.62, 0, pi + .1): dining('#6f4429', '#7d8a6a')
        # on and about the counter: it stands at x = 5.78, y = 4.45, its front to the west
        with at(5.76, 4.0, 1.015, -pi / 2): espresso('#b7ab98', '#6b3f28')
        with at(5.76, 4.62, 1.015): cake_dome('#c58a4d', 1.1)
        with at(5.72, 5.0, 1.015, -pi / 2): pastries(5)
        with at(.95, 3.3, 0, .1): book_pile(8, MIX, 1.3)
        with at(6.2, .62, 0): tall_plant(.2, .36, '#b98a68', .9, 7)
        with at(.42, 3.95, 0): tall_plant(.19, .34, '#a59584', .95, 8)
        for x, y, z in ((3.05, 5.78, 2.2), (5.1, 5.78, 2.2), (6.35, 5.6, 2.25)):     # hanging baskets
            with at(x, y, z):
                pot(.13, .17, '#8a5a3c', False); [tube([(.11 * math.cos(a), .11 * math.sin(a), .16), (0, 0, .5), (0, 0, H - z)], .004, IRON, n=1, res=5) for a in (.3, 2.4, 4.5)]
                bush('ivy', .24, .24, 28, .19, .14); [trail([(.1 * math.cos(a), .1 * math.sin(a), .15), (.2 * math.cos(a), .2 * math.sin(a), .02), (.21 * math.cos(a), .21 * math.sin(a), -.25), (.19 * math.cos(a + .2), .19 * math.sin(a + .2), -rr(.45, .75))], 'ivy', .035, .15, .035) for a in (0, 1.3, 2.6, 3.9, 5.2)]
        for u, x in ((0, .5), (1, 1.6)):
            with at(.18, D - (5.25 if u else 3.6) - (0 if u else .1), 2.82): bush('ivy', .22, .2, 14, .17, 0); trail([(.0, 0, 0), (.22, 0, -.02), (.26, .02, -.5), (.25, 0, -.95)], 'ivy', .035, .15, .05)
        for x, y, d in ((2.55, 3.5, .5), (4.1, 3.6, .62), (5.35, 4.5, .55)):
            with at(x, y, H - .1): dome_lamp(0, d, '#55605a', .24, 1.0)
APPROACH = dict(eye=(1.3, 8.6, 1.6), look=(1.6, 4.0, 1.3), fov=52)
ARRIVE = dict(eye=(3.7, .95, 1.62), look=(2.75, 5.4, 1.25), fov=64)
SEATS = [dict(id='window-chair', n=1, name='The window armchair', kind='Window seating', note='The good lamp, the wet street, and the castle when the mist lifts.', spot=(4.95, 4.75, 1.2), eye=(4.65, 4.55, 1.22), look=(3.0, 6.4, 1.28), fov=64),
         dict(id='fireside', n=2, name='The fireside chair', kind='Sofa corner', note='Warm toes, a full lamp and nobody asking you anything.', spot=(2.15, 1.75, 1.25), eye=(2.35, 1.95, 1.18), look=(3.9, .3, .85), fov=62),
         dict(id='long-table', n=3, name='The long table', kind='Study table', note='Half of it is yours. The other half belongs to the cat.', spot=(3.35, 3.55, 1.25), eye=(3.5, 2.7, 1.3), look=(3.25, 5.0, 1.06), fov=64),
         dict(id='records', n=4, name='The green chair', kind='Reading corner', note='Beside the gramophone, with the shelves at your back.', spot=(1.45, 4.6, 1.15), eye=(1.6, 4.2, 1.26), look=(2.9, 6.4, 1.2), fov=66)]
VIEWS = [dict(eye=(3.7, .95, 1.62), look=(2.75, 5.4, 1.2), fov=76), dict(eye=(4.4, 5.4, 1.65), look=(1.9, 1.5, .95), fov=70), dict(eye=(1.7, 5.4, 1.6), look=(5.6, 2.0, 1.0), fov=70), dict(eye=(1.0, 2.6, 1.6), look=(5.8, 4.7, 1.15), fov=72), dict(eye=(5.3, 2.6, 1.6), look=(.9, 4.0, 1.2), fov=70), dict(eye=(3.4, 4.9, 1.5), look=(3.4, .4, .95), fov=68), dict(eye=(4.65, 4.55, 1.25), look=(3.0, 6.4, 1.2), fov=70), dict(eye=(2.35, 1.95, 1.18), look=(3.9, .3, .85), fov=68), dict(eye=(3.5, 2.7, 1.3), look=(3.25, 5.0, 1.0), fov=70), dict(eye=(3.3, 2.0, 1.4), look=(3.3, 4.2, 3.2), fov=74), dict(eye=(3.9, 3.0, 1.6), look=(6.5, 4.6, 1.2), fov=66), dict(eye=(2.4, 4.9, 1.5), look=(.3, 4.3, 1.15), fov=68)]
