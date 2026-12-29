"""Café Lilas, Paris: a corner café on a bright afternoon. South is x to the right as you come in at the door (y = 0); the terrace is east."""
from kit import *
W, D, H = 8.0, 6.2, 3.45
SAGE, DEEP, WALLC, STONE, GILT, ROSE = '#5f8799', '#3b6177', '#f5e9d3', '#eadcc4', '#c7a05a', '#d99a96'
WOOD, DARK, CHAIR, SLATE = '#b27544', '#8f5733', '#a06a42', '#3d5563'
SUN = dict(dir=(-.42, .80, -.60), power=4.2, color='#ffe6c2', angle=2.5); SKY = ('#fbf6ee', 1.15); FILL = 105; LAMPS = 4
BOUNDS = [(.5, 7.6, .45, 5.6), (8.5, 10.4, -.3, 6.0)]

def build():
    # ---- the room
    flags(W, D, '#ecdcc6', row=.52, tone=.05)
    e_open = [(4.55, 5.75, .75, 2.9), (2.1, 4.1, 0, 2.95), (.45, 1.65, .75, 2.9)]; s_open = [(.6, 2.3, .75, 2.9), (3.0, 4.8, .75, 2.9), (5.7, 6.8, 0, 2.9)]
    box(.36, 2.0, .05, 8.15, 3.1, -.045, '#d8c6aa', .004); box(1.1, .36, .05, 6.25, -.15, -.045, '#d8c6aa', .004)
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(a, b, z if z else .001, t, .35 if z else 0) for a, b, z, t in e_open], .3, WALLC)
        for a, b, z, t in e_open:
            if z: window(a, b, z, t, DEEP, 2, 3, .35, inner=SAGE); 
        u = 0
        for a, b in ((0, .35), (1.75, 2.0), (4.2, 4.45), (5.85, 6.2)): panelling(a, b, 1.0, SAGE, 1)
        for a, b in ((.35, 1.75), (4.45, 5.85)): panelling(a, b, .7, SAGE, 2)
        # French doors, folded back on to the terrace
        a, b, m = 2.1, 4.1, 3.1
        for s, u in ((-1, a), (1, b)): box(.08, .1, 2.95, u - s * .04, .14, 0, DEEP); box(.12, .04, 2.98, u + s * .05, -.015, 0, SAGE, .01)
        box(2.0, .1, .1, m, .14, 2.3, DEEP); box(2.0, .1, .08, m, .14, 2.87, DEEP); box(2.24, .04, .13, m, -.015, 2.93, SAGE, .01)
        for x in (-.5, 0, .5): box(.035 if x else .06, .05, .5, m + x, .14, 2.38, DEEP, .004)
        for s, u in ((-1, a), (1, b)):
            with at(u, .24, 0, 1.95 if s < 0 else pi - 1.95):
                L = .94
                for x in (.045, L - .045): box(.09, .05, 2.26, x, 0, .02, DEEP)
                for z, h in ((.02, .2), (.8, .12), (2.12, .16)): box(L, .046, h, L / 2, 0, z, DEEP)
                box(L - .16, .022, .6, L / 2, 0, .21, SAGE, .01); box(L - .3, .036, .42, L / 2, 0, .3, DEEP, .014); box(.026, .036, 1.22, L / 2, 0, .92, DEEP, .004)
                for z in (1.3, 1.7): box(L - .16, .036, .024, L / 2, 0, z, DEEP, .004)
                for q in (-1, 1): tube([(L / 2 + q * (L / 2 - .09), 0, 1.88), (L / 2 + q * (L / 2 - .12), 0, 2.04), (L / 2 + q * (L / 2 - .24), 0, 2.13)], .026, DEEP)
                lathe([(0, 0), (.022, .01), (.022, .03), (0, .04)], L - .045, -.05, 1.04, GILT, 12)
        cornice(-.02, D + .02, H, '#f7eedb')
        for u in (1.87, 4.33):
            with at(u, -.01, 1.8): sconce(IRON)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(a, b, z if z else .001, t, .35) for a, b, z, t in s_open], .3, WALLC)
        for a, b, z, t in s_open:
            if z: window(a, b, z, t, DEEP, 3, 3, .35, inner=SAGE)
        for a, b in ((0, .5), (2.4, 2.9), (4.9, 5.6), (6.9, 8.0)): panelling(a, b, 1.0, SAGE, 1)
        for a, b in ((.5, 2.4), (2.9, 4.9)): panelling(a, b, .7, SAGE, 3)
        window(5.7, 6.8, 2.2, 2.9, DEEP, 2, 1, .35, sill=False, inner=SAGE)
        with at(6.25, .12, 0):      # the front door
            for s in (-1, 1): box(.1, .05, 2.18, s * .46, 0, .02, DEEP); box(.07, .08, 2.2, s * .55, 0, 0, DEEP); box(.1, .035, 2.55, s * .6, -.13, 0, SAGE, .01)
            for z, h in ((.02, .2), (.82, .1), (2.1, .1)): box(.94, .048, h, 0, 0, z, DEEP)
            box(.84, .02, .6, 0, 0, .22, SAGE, .01); box(.02, .035, 1.2, 0, 0, .92, DEEP, .004); box(.84, .035, .02, 0, 0, 1.5, DEEP, .004); lathe([(0, 0), (.012, .0), (.024, .03), (.02, .05), (0, .056)], .43, -.06, 1.02, GILT, 14); tube([(.43, -.02, 1.0), (.43, -.07, 1.0), (.43, -.075, 1.16), (.43, -.02, 1.16)], .009, GILT)
        cornice(-.02, W + .02, H, '#f7eedb')
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [], .2, WALLC); panelling(0, 1.0, 1.0, SAGE, 1); panelling(5.9, 8.0, 1.0, SAGE, 3); cornice(-.02, W + .02, H, '#f7eedb')
        # the dresser behind the counter
        box(4.7, .42, .92, 3.4, -.21, 0, DARK, .01); box(4.8, .5, .04, 3.4, -.24, .92, WOOD, .012)
        for i in range(7): u = 1.05 + (i + .5) * 4.7 / 7; box(.6, .025, .7, u, -.425, .12, WOOD, .014); lathe([(0, 0), (.013, .004), (0, .02)], u + .22, -.445, .52, GILT, 10)
        box(4.7, .02, 1.85, 3.4, -.01, .96, '#c98f5e', .002)
        for u in (1.08, 2.62, 4.18, 5.72): box(.07, .26, 1.85, u, -.13, .96, DARK, .008)
        for z in (1.42, 1.84, 2.26): box(4.64, .25, .03, 3.4, -.125, z, DARK, .006)
        box(4.86, .34, .07, 3.4, -.17, 2.8, DARK, .02); box(4.95, .4, .035, 3.4, -.2, 2.87, WOOD, .014)
        for i, z in enumerate((.965, 1.452, 1.872, 2.292)):
            for u, L in ((1.14, 1.42), (2.68, 1.42), (4.24, 1.42)):
                with at(u, 0, z), put(dens=.8): crockery(L, .22, ['cjtp', 'cjbv', 'jbjt', 'jbvp'][i], (CREAM, '#a9bdc4', '#e2b9a4', '#6d8ca0', '#ead9ae', CREAM))
        with at(6.95, 0, 1.32): frame(1.0, 1.35, GILT, '#dfe6dc'); tube([(-.3, -.03, 1.37), (-.12, -.035, 1.47), (0, -.04, 1.42), (.12, -.035, 1.47), (.3, -.03, 1.37)], .022, GILT)
        for u in (6.2, 7.7):
            with at(u, -.01, 1.85): sconce(GILT)
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .2, WALLC); panelling(0, D, 1.0, SAGE, 10); cornice(-.02, D + .02, H, '#f7eedb')
        for u, w, h, z, c, mt in ((1.05, .5, .64, 1.5, GILT, '#c9a89a'), (1.05, .4, .32, 2.25, WALNUT, '#9fb0a0'), (2.0, .95, 1.2, 1.4, GILT, None), (3.35, .95, 1.2, 1.4, GILT, None), (4.35, .46, .6, 1.72, WALNUT, '#8fa9ad'), (4.95, .44, .56, 1.45, GILT, '#d3b27e'), (4.95, .34, .3, 2.12, WALNUT, '#c99a94')):
            with at(u, 0, z): frame(w, h, c, '#dde5da' if mt is None else '#f1e6cf', mt)
        with at(2.68, -.01, 1.85): sconce(GILT)
    with at(0, 0, H):
        with at(0, 0, 0): box(W + .5, D + .5, .1, W / 2, D / 2, 0, '#f8efdc', 0)
        for x, y in ((2.6, 2.5), (5.6, 2.5), (4.1, 3.7)): lathe([(0, -.045), (.05, -.05), (.12, -.03), (.2, -.034), (.26, -.015), (.3, -.018), (.34, 0)], x, y, 0, '#fbf4e4', 36)
        for a, b in ((.7, .012), (.85, .007)):
            for y in (a, D - a): box(W - 2 * a, .05, b * 2, W / 2, y, -b * 2, '#fbf4e4', .005)
            for x in (a, W - a): box(.05, D - 2 * a, b * 2, x, D / 2, -b * 2, '#fbf4e4', .005)
    # ---- outside: the terrace, awning and shopfront
    with at(8.3, -3.2, -.02): flags(4.2, 12.4, '#d9cbb2', row=.42)
    with at(-1.5, -4.3, -.02): flags(9.8, 4.0, '#d9cbb2', row=.42)
    with wall('e', W, D), at(0, .3, 0):
        for u in (-.1, .32, 1.87, 4.33, 6.0): box(.3 if u != .32 else .12, .1, 3.0, u, .05, 0, DEEP, .02); box(.36, .14, .1, u, .05, 0, DEEP, .02); box(.36, .14, .09, u, .05, 2.86, SAGE, .02)
        for a, b in ((.42, 1.7), (4.5, 5.85)): box(b - a, .05, .72, (a + b) / 2, .025, 0, DEEP, .01); box(b - a - .3, .03, .44, (a + b) / 2, .055, .14, SAGE, .014); box(b - a, .16, .05, (a + b) / 2, .06, .7, SAGE, .014)
        box(6.6, .13, .42, 3.0, .065, 2.98, DEEP, .02); box(6.8, .2, .06, 3.0, .1, 3.4, SAGE, .02); box(6.8, .2, 2.6, 3.0, -.1, 3.46, STONE, .02)
        n = 22; w = 6.5 / n
        for i in range(n):
            c = '#f6ead6' if i % 2 else '#d99a96'; u = -.25 + i * w
            sheet(lambda a, b, u=u: Vector((u + a * w, .08 + b * 1.45, 2.98 - .5 * b - .05 * math.sin(b * pi))), 1, 8, c, wob=.001); sheet(lambda a, b, u=u: Vector((u + a * w, 1.53 + .01 * b, 2.48 - b * (.17 + .05 * math.sin(pi * a))), ), 6, 2, c, wob=.001)
        for u in (-.2, 6.2): tube([(u, .05, 2.2), (u, 1.5, 2.47)], .012, IRON, n=1)
    # ---- furniture
    with put(layer='stuff'):
        with at(3.4, 4.72, 0):      # the counter
            with put(layer='shell'):
                box(4.4, .62, 1.0, 0, 0, 0, WOOD, .012); box(4.46, .68, .1, 0, 0, 0, DARK, .012); box(4.62, .8, .05, 0, 0, 1.0, '#c48a57', .016)
                for i in range(6): u = (i + .5) * 4.4 / 6 - 2.2; box(.58, .03, .64, u, -.312, .2, DARK, .016); box(.46, .03, .52, u, -.325, .26, WOOD, .014)
                box(.03, .4, .64, -2.21, 0, .2, DARK, .014); box(.03, .4, .64, 2.21, 0, .2, DARK, .014); tube([(-2.1, -.46, .2), (2.1, -.46, .2)], .016, GILT, n=1)
                for u in (-1.8, 0, 1.8): tube([(u, -.32, .2), (u, -.46, .2)], .01, GILT, n=1)
            with at(-1.45, .08, 1.05): espresso('#c9c4b8', '#3d5563')
            with at(-.55, -.02, 1.05): cake_dome('#c98a4a')
            with at(.02, .1, 1.05): cake_dome('#7a4a34')
            with at(.55, -.1, 1.05): pastries(6, .46)
            with at(.55, .2, 1.05): pastries(6, .46)
            with at(1.9, .08, 1.05): bouquet('#8fb0a8', ('peony', 'white', 'rose'), 13, .24, .065, .16, .15)
            with at(1.2, .12, 1.05): jar(CREAM, .2, .07)
            with at(1.4, .1, 1.05): jar('#d3a262', .16, .06)
            with at(-.85, -.26, 1.05): cup()
        for x in (2.35, 3.2, 4.05, 4.9):
            with at(x, 3.95, 0, pi + rr(-.3, .3)): barstool('#4a4541', '#6b5a50')
        with seat(1), at(6.93, 1.2, 0):     # by the window
            round_table(.38, .74, '#c99b6b', SLATE); 
            with at(0, .56, 0, .0): chair(CHAIR, '#a9c0cb', 'cross')
            with at(-.03, -.6, 0, pi + .15): chair(CHAIR, '#a9c0cb', 'cross')
            with at(.02, .1, .74): bouquet('#d9b8a6', ('rose', 'white'), 7, .13, .04, .1, .08)
            with at(-.15, -.12, .74, .5): cup()
            with at(.14, -.17, .74, .3): open_book('#5d8076', .9)
        with seat(2), at(4.75, 2.25, 0, .35):   # the little round table
            round_table(.42, .74, '#c99b6b', SLATE)
            with at(.02, .6, 0, .1): chair(CHAIR, None, 'cross')
            with at(-.05, -.62, 0, pi - .2): chair(CHAIR, None, 'cross')
            with at(.1, .12, .74): bouquet('#7fa0a0', ('white', 'peony', 'lilac'), 9, .16, .045, .12, .1)
            with at(-.17, .02, .74, 2.4): cup()
            with at(.05, -.2, .74, -.3): book_pile(2, ['#8d4438', '#c9a87c'])
        with seat(3):                        # the banquette
            with at(.4, 3.0, 0, pi / 2): banquette(3.2, '#6f93a0', DARK)
            for y in (2.25, 3.65):
                with at(1.05, y, 0): plank_table(.62, .62, .73, WALNUT, boards=1, th=.03) if 0 else round_table(.33, .73, '#c99b6b', SLATE)
            with at(1.62, 2.2, 0, -pi / 2 + .1): chair(CHAIR, None, 'cross')
            with at(1.62, 3.72, 0, -pi / 2 - .15): chair(CHAIR, None, 'cross')
            cushion('#d9a29a', .42, 1.75, .5, .4, pi / 2 + .1); cushion('#e9d7ae', .45, 4.2, .5, .38, pi / 2 - .2)
            with at(.95, 2.15, .73, 1): cup()
            with at(1.15, 3.7, .73): bouquet('#ead9ae', ('rose', 'lilac'), 7, .12, .04, .1, .07)
            with at(1.0, 3.5, .73, .4): cup()
        with at(6.95, 4.85, 0, -.5):          # a fourth table, for company
            round_table(.38, .74, '#c99b6b', SLATE)
            with at(-.55, .1, 0, pi / 2 + .1): chair(CHAIR, '#a9c0cb', 'cross')
            with at(.1, -.58, 0, pi): chair(CHAIR, '#a9c0cb', 'cross')
            with at(0, .05, .74): shade_lamp(.42, '#f4d9a4', GILT, True, .5, .13)
            with at(-.18, -.08, .74): cup()
        with at(3.2, 1.35, 0, -.3):
            round_table(.38, .74, '#c99b6b', SLATE)
            with at(.58, .1, 0, -pi / 2): chair(CHAIR, '#a9c0cb', 'cross')
            with at(-.08, .6, 0, .1): chair(CHAIR, '#a9c0cb', 'cross')
            with at(.05, 0, .74): bouquet('#c98f84', ('white', 'rose'), 7, .13, .04, .1, .08)
        with seat(4):                         # the terrace
            with at(9.35, 1.75, 0, .1):
                round_table(.4, .74, '#c99b6b', SLATE)
                with at(0, -.6, 0, pi): chair(CHAIR, '#5f7484', 'cross')
                with at(.05, .6, 0, .2): chair(CHAIR, '#5f7484', 'cross')
                with at(.1, .08, .74): bouquet('#8fb0a8', ('lilac', 'white'), 7, .12, .04, .1, .08)
                with at(-.14, -.1, .74, 1.2): cup()
        with at(9.45, 4.6, 0, .4):
            round_table(.4, .74, '#c99b6b', SLATE)
            with at(0, -.6, 0, pi): chair(CHAIR, '#5f7484', 'cross')
            with at(.05, .6, 0, .2): chair(CHAIR, '#5f7484', 'cross')
        for x, y, z, k, kind in ((2.6, 2.5, H, .72, 'lantern'), (5.6, 2.5, H, .72, 'lantern'), (4.1, 3.7, H, .6, 'lantern')):
            with at(x, y, z, scale=1.5): pendant(0, k / 1.5, kind, IRON)
        # green things
        with at(.42, 5.35, 0): pot(.2, .34, '#c98a68'); bush('leaf', .42, .95, 46, .3, .3)
        with at(.42, .75, 0): pot(.19, .32, '#8fb0a8'); bush('fern', .45, .6, 34, .42, .28)
        with at(7.55, 4.55, 0): pot(.19, .34, '#c98a68'); bush('leaf', .32, .8, 40, .26, .3)
        with at(7.5, 5.75, 0): pot(.2, .36, '#d9b8a6'); bush('fern', .4, .8, 34, .42, .32)
        with at(5.35, .38, 0): pot(.17, .3, '#c98a68'); bush('leaf', .28, .55, 34, .22, .26, 'peony', 9, .14)
        for x in (3.5, 4.1, 4.7, 6.2, 6.9): 
            with at(x, .0, .75): pot(.075, .13, '#c98a68', False); bush('leaf', .12, .2, 16, .12, .12, 'geranium', 6, .1)
        for y in (.75, 1.65, 4.45, 5.35):
            with at(8.02, y, .75): pot(.075, .13, '#c98a68', False); bush('leaf', .12, .2, 16, .12, .12, 'geranium', 6, .1)
        with at(3.4, 5.98, 2.905):
            for k in range(9):
                u = -2.2 + k * .55; q = rr(.35, .95)
                with at(u, 0, 0): pot(.09, .13, '#c98a68', False); bush('ivy' if k % 3 else 'leaf', .2, .2, 18, .15, .1); trail([(-.08, -.15, .12), (-.16, -.25, -.05), (-.2, -.27, -q * .6), (-.24, -.27, -q)], 'ivy', .04, .15, .045); trail([(.1, -.15, .12), (.2, -.25, 0), (.26, -.27, -q * .5)], 'ivy', .04, .15, .045)
            trail([(2.4, -.2, .05), (2.5, -.24, -.4), (2.46, -.22, -.9), (2.52, -.2, -1.35)], 'ivy', .03, .18, .06); trail([(2.36, -.25, .05), (2.42, -.3, -.3), (2.36, -.3, -.75)], 'leaf', .035, .16, .06)
        with at(5.98, 5.3, 0): pot(.23, .4, '#e6d6bd'); bush('leaf', .5, 1.15, 74, .32, .34)          # the tall one at the end of the bar
        with at(6.55, .5, 0): lathe([(.2, 0), (.2, .04), (.06, .09), (.05, .2), (.1, .34), (.09, .5), (.05, .58), (.24, .62), (.25, .65), (0, .65)], 0, 0, 0, SLATE, 28)
        for x, y, z in ((6.46, .46, .65), (6.65, .56, .65)):
            with at(x, y, z): pot(.085, .13, '#c98a68', False); bush('leaf', .22, .3, 26, .2, .12)
        trail([(7.86, 2.0, .9), (7.88, 1.98, 1.7), (7.86, 2.0, 2.4), (7.88, 2.2, 3.02), (7.88, 2.8, 3.08)], 'ivy', .03, .17, .06); trail([(7.88, 4.2, 3.1), (7.86, 4.22, 2.5), (7.88, 4.2, 1.9)], 'ivy', .03, .17, .06)
        with at(8.36, 0, 0):
            for y in (-.2, 6.2): pass
        for y, L in ((.25, 1.2), (5.9, 1.0), (3.2, .0)):
            if L:
                with at(10.35, y, 0): box(.36, L, .42, 0, 0, 0, DEEP, .02); box(.4, L + .04, .05, 0, 0, .4, SAGE, .015)
                for k in range(int(L / .22)):
                    with at(10.35, y - L / 2 + .16 + k * .24, .36): bush('leaf', .2, .34, 18, .19, 0, 'geranium', 7, .12)
        for y in (-.35, 1.55, 4.65, 6.45):
            with at(8.75, y, 0): pot(.2, .36, '#c98a68'); bush('leaf', .27, .62, 40, .21, .32, 'lilac' if y in (1.55, 4.65) else 'peony', 10, .16)
        for q in (1, -1):
            Y = lambda d: 3.1 + q * d
            trail([(8.42, Y(1.22), .5), (8.4, Y(1.26), 1.4), (8.42, Y(1.22), 2.3), (8.42, Y(1.0), 2.98), (8.42, Y(.45), 3.04)], 'ivy', .022, .19, .08); trail([(8.4, Y(1.3), 1.1), (8.44, Y(1.32), 2.0), (8.42, Y(1.7), 2.96), (8.42, Y(2.6), 3.04)], 'leaf', .035, .17, .08)
            with at(8.5, Y(1.34), 2.05): pot(.1, .16, '#c98a68', False); bush('leaf', .24, .28, 26, .2, .1, 'geranium', 8, .12)

# id, name, kind, note, eye, look, field of view
ARRIVE = dict(eye=(1.75, .62, 1.62), look=(5.0, 4.6, 1.22), fov=55)
APPROACH = dict(eye=(11.2, 3.15, 1.6), look=(5.0, 3.6, 1.35), fov=52)
SEATS = [dict(id='window', n=1, name='The window table', kind='Window seating', note='Street light on the page, geraniums on the sill.', spot=(6.93, 1.2, 1.12), eye=(7.0, .78, 1.27), look=(7.05, 3.2, 1.0), fov=58),
         dict(id='little-table', n=2, name='The little round table', kind='Study table', note='In the middle of the room, with fresh flowers.', spot=(4.75, 2.25, 1.15), eye=(4.35, 1.5, 1.28), look=(5.35, 3.9, 1.02), fov=56),
         dict(id='banquette', n=3, name='The blue banquette', kind='Sofa corner', note='Your back to the wall and the whole café in front of you.', spot=(.75, 3.0, 1.2), eye=(.62, 2.75, 1.24), look=(4.2, 2.85, 1.0), fov=60),
         dict(id='terrace', n=4, name='The pavement table', kind='Outdoor seating', note='Under the striped awning, watching the street go by.', spot=(9.35, 1.75, 1.15), eye=(9.9, 1.3, 1.3), look=(7.5, 4.2, 1.25), fov=62)]
VIEWS = [dict(eye=(1.75, .62, 1.62), look=(5.0, 4.6, 1.22), fov=68), dict(eye=(7.3, 5.3, 1.6), look=(3.2, 1.6, 1.1), fov=66), dict(eye=(1.0, 4.0, 1.7), look=(5.6, 1.2, 1.0), fov=66), dict(eye=(7.0, .8, 1.6), look=(2.6, 4.6, 1.1), fov=66),
         dict(eye=(6.62, .5, 1.24), look=(7.15, 2.9, .98), fov=62), dict(eye=(4.35, 1.5, 1.28), look=(5.35, 3.9, 1.02), fov=62), dict(eye=(.62, 2.75, 1.24), look=(4.2, 2.85, 1.0), fov=66), dict(eye=(9.2, .5, 1.35), look=(9.0, 4.2, 1.15), fov=68), dict(eye=(9.8, 5.6, 1.5), look=(8.8, 1.5, 1.2), fov=66), dict(eye=(9.9, 1.2, 1.35), look=(7.4, 3.7, 1.25), fov=66), dict(eye=(11.2, 3.15, 1.6), look=(5.0, 3.6, 1.35), fov=56)]
