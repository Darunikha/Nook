"""El Último Tango, Buenos Aires: the tall café on the corner, amber wood above and burgundy below. The leaded doors are south at the far end, the windows run round the corner to the east, where the pavement tables stand."""
from kit import *
W, D, H = 7.6, 7.0, 3.9
WINE, DEEP, AMBER, HONEY, CREAMY, WOOD, DARK, GOLD, MARBLE, RED, ROSEY, OCHRE = '#7f3448', '#5e2436', '#d49a58', '#b87a42', '#f0dfbc', '#8a4a2e', '#54301f', '#c39a4c', '#efe6d6', '#b22f3a', '#c98078', '#d9ad66'
SUN = dict(dir=(-.78, .12, -.46), power=2.6, color='#ffd9a4', angle=3); SKY = ('#f8e8d2', 1.1); FILL = 92; LAMPS = 12
BOUNDS = [(.5, 7.1, .5, 6.4)]
E_WIN = (.75, 5.95, .95, 3.0); S_WIN = (.55, 4.35, .95, 3.0); DOOR_ = (5.15, 6.55, 0, 2.85)

def bow_window(u0, u1, z0, z1, n):
    """tall panes under one long head, a curved branch of wood in the top of each"""
    window(u0, u1, z0, z1, WINE, n, 1, depth=.3, trim=.12, inner=WINE, sill=False, bar=.06); w = (u1 - u0) / n
    for i in range(n):
        a = u0 + i * w; tube([(a + .03, .165, z1 - .62), (a + w * .2, .165, z1 - .3), (a + w * .5, .165, z1 - .17), (a + w * .8, .165, z1 - .3), (a + w - .03, .165, z1 - .62)], .016, WINE, res=8)
        tube([(a + w * .2, .165, z1 - .3), (a + w * .3, .165, z1 - .1), (a + w * .24, .165, z1 - .03)], .01, WINE, res=6); tube([(a + w * .8, .165, z1 - .3), (a + w * .7, .165, z1 - .1), (a + w * .76, .165, z1 - .03)], .01, WINE, res=6)
def wood_panel(u0, u1, z0, z1, n=None, c=AMBER, line=HONEY):
    """tall panels of golden wood"""
    n = n or max(1, round((u1 - u0) / .78)); w = (u1 - u0) / n
    for i in range(n):
        m = u0 + (i + .5) * w; a, b = w - .2, z1 - z0 - .2
        for h in (z0 + .1, z1 - .1): box(a, .03, .026, m, -.012, h - .013, line, .008)
        for s in (-1, 1): box(.026, .03, b, m + s * a / 2, -.012, z0 + .1, line, .008)
def print_(w, h, bg, kind):
    """a framed print: a rose, a pair of dancing shoes, a lantern or a half moon"""
    frame(w, h, GOLD, CREAMY, bg); y = -.034; m = h / 2; e = lambda cx, cz, rx, rz, t=0, n=14: [(cx + rx * math.cos(a) * math.cos(t) - rz * math.sin(a) * math.sin(t), y, cz + rx * math.cos(a) * math.sin(t) + rz * math.sin(a) * math.cos(t)) for a in [i * 2 * pi / n for i in range(n)]]; s = w * .3
    if kind == 'rose': flat([e(0, m + s * .35, s * .42, s * .4)], RED); flat([[(p[0], y - .001, p[2]) for p in e(0, m + s * .38, s * .2, s * .17)]], '#7e2230'); flat([e(0, m - s * .45, s * .035, s * .5), e(s * .2, m - s * .4, s * .22, s * .09, .6), e(-s * .2, m - s * .6, s * .22, s * .09, 2.5)], '#4f7050')
    elif kind == 'shoes':
        for q, z in ((-.28, .12), (.3, -.12)): flat([[(s * (q + u), y, m + s * (z + v)) for u, v in ((-.42, -.3), (-.1, -.3), (.05, -.12), (.32, .02), (.36, -.3), (.42, -.3), (.46, .16), (.3, .24), (.02, .06), (-.3, -.12), (-.44, -.18))]], RED if q < 0 else '#3a2a2a')
    elif kind == 'moon': flat([e(s * .1, m + s * .3, s * .4, s * .4)], CREAMY); flat([[(-w * .28, y, m - h * .3), (w * .28, y, m - h * .3), (w * .28, y, m - h * .1), (w * .12, y, m - h * .02), (0, y, m - h * .12), (-w * .16, y, m), (-w * .28, y, m - h * .08)]], '#5b4a5e')

def build():
    harlequin(W, D, .42, '#efe2cb', [WINE, '#9a5058', ROSEY, OCHRE, '#8a4a56'])
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(*E_WIN)], .32, AMBER); bow_window(*E_WIN, 4); panelling(-.02, D + .02, .9, WINE, 11)
        box(E_WIN[1] - E_WIN[0] + .24, .42, .06, (E_WIN[0] + E_WIN[1]) / 2, -.05, .9, MARBLE, .014); wood_panel(6.12, D - .04, 1.0, 3.3, 1); wood_panel(.06, .6, 1.0, 3.3, 1); wood_panel(.0, D, 3.18, 3.62, 9)
        rail(.42, 6.3, 3.24, GOLD, -.12); curtain(.42, .98, 3.24, .62, RED, .5, -1, -.13); curtain(6.3, .98, 3.24, .62, RED, .5, 1, -.13)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(*S_WIN), outline(DOOR_[0], DOOR_[1], .001, DOOR_[3])], .32, AMBER); bow_window(*S_WIN, 3); panelling(-.02, DOOR_[0] - .1, .9, WINE, 8); panelling(DOOR_[1] + .1, W + .02, .9, WINE, 2)
        box(S_WIN[1] - S_WIN[0] + .24, .42, .06, (S_WIN[0] + S_WIN[1]) / 2, -.05, .9, MARBLE, .014); wood_panel(DOOR_[1] + .14, W - .04, 1.0, 3.3, 1); wood_panel(.0, W, 3.18, 3.62, 10); wood_panel(4.5, 5.0, 1.0, 3.1, 1)
        m = (DOOR_[0] + DOOR_[1]) / 2; w = DOOR_[1] - DOOR_[0]
        for u in (DOOR_[0], DOOR_[1]): box(.13, .36, 2.92, u, .12, 0, WINE, .01)
        box(w + .13, .36, .13, m, .12, 2.8, WINE, .01); box(w, .3, .08, m, .16, 2.34, WINE, .008); leaded(DOOR_[0] + .06, DOOR_[1] - .06, 2.42, 2.8, GOLD, .17); GLASS.append([[W - DOOR_[1], -.17, .95], [W - DOOR_[0], -.17, .95], [W - DOOR_[0], -.17, 2.3], [W - DOOR_[1], -.17, 2.3]])
        with at(DOOR_[0] + .065, .16, 0): leaf_door(w / 2 - .067, 2.35, WINE, DEEP, .95, GOLD)
        with at(DOOR_[1] - .065, .16, 0): S['m'] = S['m'] @ Matrix.Scale(-1, 4, (1, 0, 0)); leaf_door(w / 2 - .067, 2.35, WINE, DEEP, .95, GOLD)
        box(w + .3, .5, .05, m, .2, -.045, MARBLE, .006)
    with wall('n', W, D):          # behind the bar: a carved wooden back with an arched mirror and bottles
        slab(outline(-.3, W + .3, 0, H), [], .1, AMBER); panelling(-.02, W + .02, 1.0, WINE, 12); wood_panel(.1, 2.3, 1.1, 3.4, 3); wood_panel(6.7, W - .05, 1.1, 3.4, 1); wood_panel(.0, W, 3.42, 3.66, 10)
        box(4.1, .3, .98, 4.55, -.15, 0, WOOD, .012); box(4.2, .4, .05, 4.55, -.18, .98, MARBLE, .012)
        for i in range(6): box(.56, .03, .66, 2.55 + (i + .5) * 4.0 / 6, -.31, .18, shade(WOOD, 1.12), .014)
        for u in (2.55, 3.72, 5.38, 6.55): box(.14, .2, 2.2, u, -.1, 1.03, WOOD, .012); box(.2, .26, .1, u, -.12, 3.2, shade(WOOD, 1.15), .014)
        box(4.24, .3, .12, 4.55, -.14, 3.28, WOOD, .02); box(4.4, .36, .05, 4.55, -.17, 3.4, shade(WOOD, 1.15), .014)
        with at(0, -.07, 0): slab(outline(3.78, 5.32, 1.03, 3.29), [outline(3.92, 5.18, 1.25, 3.08, .6)], .05, shade(WOOD, 1.1), up=0)
        box(1.4, .02, 2.0, 4.55, -.01, 1.2, '#d8d5c4', .002); tube([(4.55 + .65 * math.cos(a), -.08, 2.48 + .6 * math.sin(a)) for a in [i * pi / 14 for i in range(15)]], .022, GOLD, n=1)
        for a, b in ((2.62, 3.65), (5.45, 6.48)):
            for z in (1.5, 1.98, 2.46): box(b - a, .2, .03, (a + b) / 2, -.1, z - .03, WOOD, .005)
            for j, z in enumerate((1.03, 1.5, 1.98, 2.46)):
                n = 8
                for i in range(n):
                    with at(a + (i + .5) * (b - a) / n, -.11, z), put(dens=.8): bottle(['#7c3040', '#4f6b50', '#c08a3c', '#8a5030', '#d9c58c', '#5f3a2a'][(i * 5 + j * 3) % 6], rr(.26, .34), .036) if j != 1 else lathe([(0, 0), (.028, 0), (.006, .01), (.006, .06), (.034, .09), (.036, .14), (.032, .14), (0, .07)], 0, 0, 0, '#e6e2d6', 14)
        for z in (1.62,): box(1.26, .16, .025, 4.55, -.09, z, WOOD, .004)
        with at(3.98, -.09, 1.645), put(dens=.8): crockery(1.14, .13, 'cjc', (CREAM, '#c06c50', GOLD, CREAM))
        for u, k, bg, w, h in ((.55, 'rose', '#e3c08a', .5, .66), (1.32, 'shoes', '#e9cfa0', .62, .82), (2.02, 'moon', '#a87a7c', .44, .58)):
            with at(u, -.03, 1.55): print_(w, h, bg, k)
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .1, AMBER); panelling(-.02, D + .02, 1.0, WINE, 11); wood_panel(.1, 1.0, 1.1, 3.4, 1); wood_panel(3.5, 4.3, 1.1, 3.4, 1); wood_panel(1.1, 3.4, 3.12, 3.4, 2); wood_panel(.0, D, 3.42, 3.66, 9); wood_panel(5.05, D - .08, 1.1, 3.4, 2)
        for u, w, h, bg, k in ((.62, .5, .66, '#a87a7c', 'moon'), (3.88, .52, .7, '#e3c08a', 'rose'), (5.95, .7, .92, '#e9cfa0', 'shoes')):
            with at(u, -.03, 1.6): print_(w, h, bg, k)
        with at(0, -.055, 0): slab(outline(1.22, 3.28, 1.4, 3.1), [outline(1.34, 3.16, 1.52, 2.98, .5)], .05, GOLD, up=0)
        box(1.96, .02, 1.6, 2.25, -.008, 1.45, '#d8d5c4', .002)     # an old mirror
        for u in (1.05, 3.45, 5.3):
            with at(u, 0, 2.05): sconce(GOLD, .7)
    with at(0, 0, H):
        box(W + .8, D + .8, .04, W / 2, D / 2, .1, CREAMY, 0); nx, ny = 4, 4      # a coffered ceiling, cream and gold
        for i in range(nx + 1): box(.17, D, .12, .08 + i * (W - .16) / nx, D / 2, -.02, '#e6cd9c', .016)
        for j in range(ny + 1): box(W, .17, .12, W / 2, .08 + j * (D - .16) / ny, -.022, '#e6cd9c', .016)
        for i in range(nx):
            for j in range(ny):
                x, y = .08 + (i + .5) * (W - .16) / nx, .08 + (j + .5) * (D - .16) / ny; lathe([(0, .0), (.2, .0), (.22, .02), (.12, .03), (0, .02)], x, y, .06, '#dcb877', 24)
        for side, L in (('n', W), ('s', W), ('e', D), ('w', D)):
            with wall(side, W, D): cornice(0, L, 0, '#e6cd9c')
    skirting(W, D, DEEP, (('s', DOOR_[0], DOOR_[1]),))
    # ---- outside: the checkered pavement and the awning
    with at(7.92, -4.2, -.03): harlequin(2.55, 15.12, .42, '#ead9bd', [WINE, ROSEY, OCHRE, '#a9a08c'])
    with at(-1.26, -2.86, -.03): harlequin(9.18, 2.52, .42, '#ead9bd', [WINE, ROSEY, OCHRE, '#a9a08c'])
    with wall('e', W, D), at(0, .32, 0): slab(outline(-1.2, D + .32, 0, 5.0), [outline(*E_WIN)], .04, '#e6d3ae'); striped_awning(.3, 6.7, 3.42, 1.3, .62, (WINE, CREAMY), y=.05)
    with wall('s', W, D), at(0, .32, 0): slab(outline(-.36, W + .4, 0, 5.0), [outline(*S_WIN), outline(DOOR_[0], DOOR_[1], .001, DOOR_[3])], .04, '#e6d3ae'); striped_awning(.2, 6.8, 3.42, 1.3, .62, (WINE, CREAMY), y=.05)
    # ---- furniture
    with put(layer='stuff'):
        with at(4.6, 5.1, 0):       # the bar: burgundy panels, brass rail, a marble top
            with put(layer='shell'):
                box(3.7, .62, 1.0, 0, 0, 0, WOOD, .012); box(3.76, .68, .12, 0, 0, 0, DARK, .012); box(3.94, .82, .065, 0, 0, 1.0, MARBLE, .02); box(3.76, .68, .07, 0, 0, .93, shade(WOOD, 1.15), .014)
                for i in range(5): u = (i + .5) * 3.6 / 5 - 1.8; box(.6, .03, .68, u, -.315, .18, shade(WOOD, .82), .014); box(.46, .03, .54, u, -.33, .25, shade(WOOD, 1.18), .016); box(.07, .05, .78, u - .36, -.33, .13, shade(WOOD, 1.05), .012)
                box(.07, .05, .78, 1.8, -.33, .13, shade(WOOD, 1.05), .012); [box(.03, .44, .66, s * 1.86, 0, .2, shade(WOOD, 1.18), .014) for s in (-1, 1)]
            tube([(-1.85, -.47, .2), (1.85, -.47, .2)], .018, GOLD, n=1); [tube([(u, -.47, .2), (u, -.34, .2)], .013, GOLD, n=1) for u in (-1.7, 0, 1.7)]
            with at(-1.1, .02, 1.065): pastry_case(1.25, .54, .5, DARK)
            with at(.25, .04, 1.065): espresso('#4a4540', GOLD)
            for u, y in ((.78, -.18), (.9, -.06), (.8, .06)):
                with at(u, y, 1.065): cup(CREAM)
            with at(1.18, .0, 1.065): cake_dome('#c98a4a', .9)
            with at(1.6, .02, 1.065): vase('#e2ddd0', .24, .06); [sprig('redrose', (.02 * math.cos(i * 1.7), .02 * math.sin(i * 1.7), .22), (.6 * math.cos(i * 1.7), .6 * math.sin(i * 1.7), 1), .2, 1, .4) for i in range(4)]; sprig('leaf', (0, 0, .2), (.4, -.2, 1), .24, .9, .4)
        for x in (3.5, 4.5, 5.5):
            with at(x, 4.3, 0, rr(-.2, .2)): barstool(DARK, RED, .72)
        def cafe_table(r=.36, rose=True, n=2):
            round_table(r, .74, MARBLE, IRON, .032)
            if rose:
                with at(.06, .12, .74): vase('#cfdcd6', .19, .045); [sprig('redrose', (0, 0, .17), (.35 * math.cos(i * 2.4), .35 * math.sin(i * 2.4), 1), .19, 1, .4) for i in range(n)]; sprig('leaf', (0, 0, .15), (.5, .1, 1), .2, .9, .4)
        with seat(1), at(6.6, 3.05, 0):         # by the long window
            cafe_table(.38, True, 3)
            with at(-.12, -.12, .74): cup(CREAM)
            with at(.2, -.14, .74, .4): book_pile(2, [WINE, '#c9983f'])
            for a in (.25, 3.3):
                with at(.72 * math.sin(a), .72 * math.cos(a), 0, -a): chair('#9a5c34', RED, 'loop')
        with at(6.6, 1.35, 0):
            cafe_table(.36, True, 1)
            for a in (.2, 3.1):
                with at(.7 * math.sin(a), .7 * math.cos(a), 0, -a): chair('#9a5c34', RED, 'loop')
        with seat(2), at(3.95, 2.6, 0):         # the round table under the great chandelier
            round_table(.52, .75, '#9a5a36', DARK, .035)
            for a in (.25, 1.75, 4.6):
                with at(.82 * math.sin(a), .82 * math.cos(a), 0, -a): chair('#7a4028', RED, 'loop')
            with at(.1, .2, .75): vase('#cfdcd6', .22, .05); [sprig('redrose', (.01 * i, 0, .2), (.5 * math.cos(i * 1.4), .5 * math.sin(i * 1.4), 1), .2, 1, .4) for i in range(5)]; [sprig('leaf', (0, 0, .17), (.7 * math.cos(i * 2), .7 * math.sin(i * 2), 1), .2, .9, .4) for i in range(3)]
            with at(-.26, .06, .75): cup(CREAM)
            with at(-.05, -.24, .75, .08): open_book(WINE, 1)
            with at(.32, -.04, .75, .4): book_pile(3, [WINE, '#c9983f', '#4f6b5c'])
        with seat(3), at(.36, 2.25, 0, pi / 2):    # the long burgundy bench under the mirror
            with put(layer='shell'): banquette(3.1, '#8e3348', WOOD, 1.0)
            for u, c, s in ((-1.25, OCHRE, .4), (-.85, '#efe0c0', .36), (.95, RED, .4), (1.3, '#efe0c0', .38)): cushion(c, u, .02, .5, s, rr(-.12, .12), -.28)
        for y, r in ((1.5, .34), (2.95, .34)):
            with at(1.22, y, 0): cafe_table(r, y > 2, 2)
        with at(1.12, 1.42, .74): shade_lamp(.32, '#f3cf86', GOLD, True, .6, .1)
        with at(1.3, 1.66, .74): cup(CREAM)
        with at(1.28, 2.8, .74): cup(CREAM)
        for y in (1.45, 3.0):
            with at(1.92, y, 0, -pi / 2 + rr(-.15, .15)): chair('#7a4028', '#8e3348', 'loop')
        with seat(4):                           # the corner where the gramophone stands, behind a red curtain
            with at(.62, 6.42, 0, pi / 4):
                box(.78, .5, .78, 0, 0, 0, WOOD, .012); box(.86, .56, .04, 0, 0, .78, shade(WOOD, 1.15), .012); [box(.3, .03, .56, s * .18, -.25, .12, shade(WOOD, 1.18), .014) for s in (-1, 1)]
                with at(-.06, .0, .82): gramophone(GOLD, '#6b3a28')
            with at(1.55, 6.58, 0):
                box(.9, .5, .52, 0, 0, 0, WOOD, .014); box(.96, .54, .04, 0, 0, .52, shade(WOOD, 1.15), .012); [box(.38, .03, .34, s * .22, -.25, .1, shade(WOOD, 1.18), .014) for s in (-1, 1)]
                with at(-.08, -.02, .56, .15): bandoneon()
            with at(1.35, 4.95, 0):
                cafe_table(.36, True, 2)
                with at(-.16, -.08, .74): cup(CREAM)
                with at(.1, -.2, .74, .1): open_book(WINE, .85)
                with at(-.05, .72, 0, .1): chair('#7a4028', RED, 'loop')
                with at(.7, .05, 0, -pi / 2): chair('#7a4028', RED, 'loop')
        # the red curtains that part in front of the corner, on a brass pole from wall to wall
        with at(.0, 5.72, 0): tube([(.02, 0, 3.0), (2.42, 0, 3.0)], .02, GOLD, n=1); lathe([(0, -.05), (.035, -.03), (.045, 0), (.035, .03), (0, .05)], 2.45, 0, 3.0, GOLD, 14); tube([(2.4, .0, 3.0), (2.4, .1, 3.3), (2.4, 1.2, 3.35)], .014, GOLD, n=1); curtain(.04, .03, 3.0, .62, RED, .55, -1, .0, 6); curtain(2.4, .03, 3.0, .62, RED, .55, 1, .0, 6)
        for x, y, d, r, n, k in ((3.85, 2.55, 1.25, .52, 8, 3.0), (1.55, 2.3, 1.1, .36, 6, 1.6), (6.2, 2.3, 1.1, .36, 6, 1.6), (4.6, 4.9, 1.0, .38, 6, 1.7)):
            with at(x, y, 0): chandelier(H, d, r, n, k, GOLD)
        with at(1.05, 6.05, 0): chandelier(H, 1.0, .26, 5, 1.0, GOLD)
        # ---- green things
        with at(7.1, 6.45, 0): tall_plant(.23, .44, '#8a4a56', 1.3, 9, .5)
        with at(.42, .42, 0): tall_plant(.2, .4, GOLD, 1.15, 8, .45)
        with at(2.62, 6.35, 0): pot(.17, .34, '#8a4a56'); bush('fern', .34, .6, 26, .44, .28)
        with at(.42, 4.1, 0): pot(.18, .4, GOLD); bush('fern', .36, .6, 26, .46, .3)
        for u in (1.35, 3.2, 5.2):
            with at(W + .05, D - u, .96): pot(.085, .14, '#b5714a', False); bush('leaf', .12, .2, 14, .13, .12, 'geranium', 5, .12)
        for u in (1.4, 3.4):
            with at(W - u, .05, .96): pot(.085, .14, '#b5714a', False); bush('leaf', .12, .2, 14, .13, .12, 'geranium', 5, .12)
        # ---- pavement tables
        for y in (1.1, 3.4, 5.6):
            with at(9.05, y, 0):
                round_table(.36, .74, MARBLE, IRON)
                for a in (.3, 2.9):
                    with at(.68 * math.sin(a), .68 * math.cos(a), 0, -a): chair('#a8663a', None, 'loop')
                with at(.05, .1, .74): cup(CREAM)
        with at(10.1, 4.6, 0): street_lamp(3.5)

ARRIVE = dict(eye=(1.85, .72, 1.62), look=(4.1, 4.9, 1.42), fov=62)
SEATS = [dict(id='long-window', n=1, name='The long window', kind='Window seating', note='One rose, one cortado, and the whole avenue going by.', spot=(6.6, 3.05, 1.15), eye=(5.95, 3.95, 1.36), look=(8.1, 1.6, 1.22), fov=64),
         dict(id='chandelier-table', n=2, name='The chandelier table', kind='Study table', note='The good light. The waiter will not ask when you are leaving.', spot=(3.95, 2.6, 1.15), eye=(3.4, 1.62, 1.36), look=(4.7, 5.1, 1.34), fov=62),
         dict(id='burgundy-bench', n=3, name='The burgundy bench', kind='Sofa corner', note='An old mirror behind you, a small lamp beside you.', spot=(.55, 2.25, 1.15), eye=(.62, 2.2, 1.28), look=(5.2, 3.5, 1.3), fov=64),
         dict(id='gramophone', n=4, name='The gramophone corner', kind='Study table', note='Behind the red curtain. The song is nearly the one you remember.', spot=(1.35, 4.95, 1.15), eye=(2.15, 4.2, 1.36), look=(.75, 6.5, 1.26), fov=62)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(6.9, 6.2, 1.7), look=(1.8, 1.4, 1.3), fov=66), dict(eye=(5.6, 1.0, 1.6), look=(1.0, 5.5, 1.4), fov=66)]
