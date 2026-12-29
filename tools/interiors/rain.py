"""Rain & Pages, Edinburgh: a stone and timber bookshop café on a wet afternoon. The street is north, the fire south, books everywhere else."""
from kit import *
W, D, H = 6.8, 6.2, 3.05
WOOD, DARK, WALLC, STONE, ORANGE, GREEN = '#7a4d30', '#573722', '#c9a983', '#a59a8a', '#b8622f', '#7f8f5a'
SUN = None; SKY = ('#a9bcc6', 1.15); FILL = 62; LAMPS = 24
BOUNDS = [(.8, 6.0, .6, 5.6)]
def build():
    planks(W, D, '#8d5b39', .15, 1.7, 'y', tone=.12); box(W, D, .02, W / 2, D / 2, -.055, '#4a3020', 0)
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(.75, 1.85, .001, 2.15), outline(.75, 1.85, 2.3, 2.75), outline(2.05, 5.35, .85, 2.15), outline(2.05, 5.35, 2.3, 2.75)], .25, WALLC)
        window(2.05, 5.35, .85, 2.15, DARK, 1, 1, depth=.2, trim=.09); window(2.05, 5.35, 2.3, 2.75, DARK, 4, 1, depth=.2, sill=False, trim=.05); window(.75, 1.85, 2.3, 2.75, DARK, 2, 1, depth=.2, sill=False, trim=.05)
        with at(1.3, .08, 0):   # the street door
            for s in (-1, 1): box(.13, .05, 2.1, s * .46, 0, .02, WOOD); box(.09, .22, 2.15, s * .565, 0, 0, DARK); box(.09, .04, 2.2, s * .6, -.1, 0, DARK, .01)
            for z, h in ((.02, .22), (.92, .14), (1.98, .14)): box(.95, .048, h, 0, 0, z, WOOD)
            for s in (-1, 1): box(.34, .02, .68, s * .2, 0, .24, shade(WOOD, .88), .01); box(.24, .034, .5, s * .2, 0, .33, WOOD, .014)
            box(.05, .046, .7, 0, 0, .24, WOOD, .006); lathe([(0, 0), (.026, .005), (.026, .03), (0, .045)], .44, -.07, 1.02, BRASS, 14); box(.36, .012, .2, 0, -.035, 1.42, '#e9d6ae', .004); tube([(-.14, -.035, 1.62), (0, -.03, 1.78), (.14, -.035, 1.62)], .004, IRON, n=1)
        box(5.0, .05, .14, 2.95, -.02, 2.76, DARK, .012); stones(5.6, 6.8, 0, H, STONE, -.01, .24, .04); stones(-.0, .6, 0, H, STONE, -.01, .24, .04)
        with at(3.72, 0, 0):    # low shelves under the window
            with put(layer='shell'): box(3.5, .34, .05, 0, -.17, .8, WOOD, .012); box(3.5, .32, .08, 0, -.16, 0, DARK, .008); box(3.44, .3, .025, 0, -.16, .42, WOOD, .004); [box(.035, .32, .8, u, -.16, 0, WOOD, .006) for u in (-1.73, -.58, .58, 1.73)]
            for u in (-1.7, -.55, .6):
                for z in (.085, .45):
                    with at(u, -.17, z), put(dens=.8): book_row(1.1, .3, .22, full=rr(.85, 1))
            with put(layer='stuff'):
                for u, L in ((-1.55, .95), (.05, 1.3)):
                    with at(u, -.16, .851): book_row(L, .25, .16)
                with at(-.33, -.17, .85, .1): book_pile(5)
                with at(1.52, -.17, .85, .2): book_pile(4)
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .2, WALLC)
        for u in (2.35, 3.95, 5.4):
            with at(u, 0, 0): bookcase(1.5 if u < 5 else 1.35, 2.62, .3, WOOD, 7)
            with at(u, -.15, 2.68): book_pile(3); 
        with at(1.0, 0, 1.75): frame(.42, .56, DARK, '#e4d3ae', '#7d93a0')
        with at(1.0, 0, 1.25): frame(.42, .4, DARK, '#e4d3ae', '#a5644a')
        box(1.6, .03, .95, .78, -.015, 0, WOOD, .004)
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .2, WALLC)
        for u in (.85, 2.4):
            with at(u, 0, 0): bookcase(1.5, 2.62, .3, WOOD, 7)
        for u, z, w, h, c in ((3.75, 1.75, .44, .6, '#a5644a'), (4.3, 1.95, .5, .66, '#5f7884'), (4.35, 1.4, .36, .46, '#b98a43'), (3.72, 1.28, .32, .4, '#5f6f4d'), (4.95, 1.62, .4, .56, '#8d4438')):
            with at(u, 0, z): frame(w, h, DARK, '#ead9b4', c)
        box(3.0, .03, .95, 4.7, -.015, 0, WOOD, .004); box(3.0, .05, .05, 4.7, -.02, .95, DARK, .01)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [], .2, WALLC); stones(2.4, 4.4, 1.3, H, STONE, -.0, .24, .05)
        with at(3.4, 0, 0): fireplace(1.8, 1.22, .34, STONE, DARK)
        for u in (1.1, 5.7):
            with at(u, 0, 0): bookcase(1.9, 2.62, .3, WOOD, 7)
        with at(2.75, -.2, 1.32): book_row(.45, .24, .16)
        with at(3.4, -.1, 1.55): frame(.86, .62, BRASS, '#aebcbe', '#7d8f86')
        with at(3.95, -.2, 1.32): jar('#5f7884', .2, .06)
        with at(4.15, -.2, 1.32): lathe([(0, 0), (.05, 0), (.045, .015), (.012, .03), (.012, .12), (.022, .13), (0, .13)], 0, 0, 0, BRASS, 16); lathe([(0, .13), (.011, .13), (.011, .27), (0, .275)], 0, 0, 0, '#f4e8cc', 10)
    with at(0, 0, H):
        box(W + .4, D + .4, .05, W / 2, D / 2, .1, '#c3a07a', 0)
        for i in range(6): box(.17, D + .1, .2, .25 + i * (W - .5) / 5, D / 2, -.08, DARK, .02)
        box(W, .2, .24, W / 2, D / 2 + .1, -.22, DARK, .02)
    for x, c in ((.9, 0),): box(1.0, .5, .012, 1.3, 5.75, .001, '#8a6f52', .004)
    with at(-3, 6.4, -.12): flags(13, 3.0, '#8f9296', row=.5)
    with put(layer='stuff'):
        rug(2.5, 1.8, '#8d4a3c', '#5c3a34', 3.4, 1.75)
        with seat(1):       # the orange armchair by the window
            with at(5.05, 4.62, 0, -.95): armchair(ORANGE, DARK, '#d8c39c', False)
            with at(5.85, 5.0, 0): shade_lamp(1.62, '#f6d79a', BRASS, k=1.4, r=.25)
            with at(5.45, 3.78, 0, .3): book_pile(9, s=1.25)
            with at(4.35, 5.0, 0): stool(.5, WOOD, None, .17)
            with at(4.35, 5.0, .5): cup()
        with seat(2):       # the fireside
            with at(2.15, 1.75, 0, 1.95 - pi / 2 + .45): armchair('#54695a', DARK, '#c98b5a', True)
            with at(1.55, 1.15, 0): shade_lamp(1.55, '#f6d79a', BRASS, k=1.2, r=.23)
            with at(2.7, 2.35, 0): stool(.46, WOOD, None, .18)
            with at(2.68, 2.33, .46): cup()
            with at(1.5, 2.3, 0, .5): book_pile(8, s=1.2)
        with at(4.75, 1.6, 0, -1.95 + pi / 2 - .45): armchair('#7a3a3f', DARK, '#d8c39c', True)
        with at(5.4, 1.35, 0, .2): book_pile(11, s=1.25)
        with seat(3):       # the long table in the middle, half of it cleared for you
            with at(3.35, 3.65, 0): plank_table(1.9, .85, .76, '#8a5a38', DARK, 5)
            with at(2.7, 3.55, .76, .1): book_pile(5, s=1.15)
            with at(2.72, 3.55, .945, .3): cat()
            with at(3.02, 3.8, .76): book_row(.3, .24, .17)
            with at(4.05, 3.78, .76, -.2): book_pile(4, s=1.15)
            with at(3.65, 3.42, .76, .1): open_book('#48635f', 1.1)
            with at(3.35, 3.42, .76): cup()
            with at(4.12, 3.42, .76): shade_lamp(.44, '#7f9f86', BRASS, True, .9, .13)
            with at(3.6, 2.95, 0, pi + .08): dining('#6a4228', '#8d4a3c')
            with at(2.85, 2.98, 0, pi - .15): dining('#6a4228', '#8d4a3c')
            with at(3.35, 3.68, 0, .2): book_pile(7, s=1.2)
            with at(2.8, 3.75, 0, -.3): book_pile(6, s=1.2)
        with seat(4):       # the green chair beside the records
            with at(.42, 4.75, 0, -pi / 2): plank_table(1.15, .55, .74, '#8a5a38', DARK, 3)
            with at(.4, 4.98, .74, pi / 2 + .05): record_player()
            with at(.4, 4.42, .74): pot(.09, .15, '#c4714a', False); bush('leaf', .17, .32, 22, .18, .13)
            with at(1.35, 4.55, 0, -1.3): dining(GREEN, '#a5ad78')
            with at(.55, 5.5, 0): shade_lamp(1.6, '#f6d79a', BRASS, k=1.3, r=.25)
            with at(.45, 4.8, .22): book_row(.01, .2, .15)
            with at(.95, 5.25, 0, .2): book_pile(6, s=1.2)
        with at(.95, 3.45, 0, .1): book_pile(12, s=1.3)
        with at(5.95, 2.9, 0, .1): book_pile(8, s=1.25)
        for x, y, z in ((2.35, 5.72, 2.05), (4.95, 5.72, 2.1), (.62, 3.7, 2.2)):     # hanging baskets
            with at(x, y, z):
                pot(.12, .17, '#a9643f', False); [tube([(.11 * math.cos(a), .11 * math.sin(a), .16), (0, 0, .62), (0, 0, H - z)], .004, IRON, n=1, res=5) for a in (.3, 2.4, 4.5)]
                bush('ivy', .22, .22, 26, .16, .14); [trail([(.1 * math.cos(a), .1 * math.sin(a), .15), (.2 * math.cos(a), .2 * math.sin(a), .02), (.21 * math.cos(a), .21 * math.sin(a), -.25), (.19 * math.cos(a + .2), .19 * math.sin(a + .2), -rr(.4, .7))], 'ivy', .04, .13, .03) for a in (0, 1.3, 2.6, 3.9, 5.2)]
        with at(6.35, 5.55, 2.66): bush('ivy', .22, .2, 16, .16, 0); trail([(0, -.1, 0), (-.05, -.3, -.1), (-.08, -.32, -.6), (-.05, -.32, -1.0)], 'ivy', .035, .14, .05)
        with at(6.3, .55, 0): pass
        with at(3.4, 3.4, H - .1, scale=1.4): pendant(0, .45, 'dome', '#4f6358', 1.1)
APPROACH = dict(eye=(1.3, 8.6, 1.6), look=(1.6, 4.0, 1.3), fov=52)
ARRIVE = dict(eye=(3.2, 1.15, 1.62), look=(3.35, 5.6, 1.18), fov=58)
SEATS = [dict(id='window-chair', n=1, name='The window armchair', kind='Window seating', note='The good lamp, the wet street, and the castle when the mist lifts.', spot=(5.05, 4.62, 1.2), eye=(4.75, 4.4, 1.2), look=(3.2, 6.4, 1.2), fov=62),
         dict(id='fireside', n=2, name='The fireside chair', kind='Sofa corner', note='Warm toes, a full lamp and nobody asking you anything.', spot=(2.15, 1.75, 1.25), eye=(2.35, 1.95, 1.18), look=(3.9, .3, .85), fov=62),
         dict(id='long-table', n=3, name='The long table', kind='Study table', note='Half of it is yours. The other half belongs to the cat.', spot=(3.35, 3.55, 1.25), eye=(3.55, 2.75, 1.28), look=(3.25, 5.0, 1.0), fov=62),
         dict(id='records', n=4, name='The green chair', kind='Reading corner', note='Beside the record player, with the shelves at your back.', spot=(1.35, 4.55, 1.15), eye=(1.5, 4.25, 1.24), look=(2.5, 6.4, 1.15), fov=66)]
VIEWS = [dict(eye=(3.2, 1.15, 1.62), look=(3.35, 5.6, 1.18), fov=71), dict(eye=(4.55, 5.45, 1.65), look=(1.9, 1.5, .95), fov=70), dict(eye=(1.6, 5.4, 1.6), look=(5.2, 1.8, 1.0), fov=70), dict(eye=(1.0, 2.9, 1.6), look=(5.6, 4.6, 1.1), fov=70), dict(eye=(5.7, 2.6, 1.6), look=(1.0, 4.6, 1.1), fov=70), dict(eye=(3.4, 4.9, 1.5), look=(3.4, .4, .95), fov=68), dict(eye=(4.75, 4.4, 1.2), look=(3.2, 6.4, 1.2), fov=68), dict(eye=(2.35, 1.95, 1.18), look=(3.9, .3, .85), fov=68), dict(eye=(3.55, 2.75, 1.28), look=(3.25, 5.0, 1.0), fov=66), dict(eye=(3.3, 2.0, 1.4), look=(3.3, 4.2, 3.2), fov=72)]
