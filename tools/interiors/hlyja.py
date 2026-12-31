"""Hlýja, Reykjavik: a timber café round an iron stove, snow against the windows. The red door is south, the bench with the sheepskins and the valley are east."""
from kit import *
W, D, H = 6.4, 7.0, 2.95
PINE, PALE, BEAM, DARK, BLUE, RED, FRAME, FUR, SNOW = '#c99f70', '#d9b78c', '#7d5233', '#6b452c', '#4472ae', '#a93743', '#dfe5ee', '#e2cfaf', '#ccd5ec'
SUN = None; SKY = ('#8fa6d8', .85); FILL = 85; LAMPS = 17
BOUNDS = [(.6, 5.8, .5, 6.2), (6.9, 9.0, 1.0, 6.4)]

def boards(L, z0, z1, c, holes=(), w=.15, y=-.012, th=.024, tone=.07, u0=0):
    """upright boards along a wall, cut away round its openings [(u0, u1, z0, z1)]"""
    n = max(1, round((L - u0) / w)); w = (L - u0) / n
    for i in range(n):
        a = u0 + i * w; m = a + w / 2; cut = sorted((e, f) for p, q, e, f in holes if p - .01 < m < q + .01); z = z0; k = vary(c, tone)
        for e, f in cut + [(z1, z1)]:
            if e - z > .03: box(w - .005, th, e - z, m, y, z, k, .004)
            z = max(z, f)
def ribs(u0, u1, z0, z1, c, holes=(), step=.11):
    """ribbed iron sheets on the outside of a wall"""
    n = round((u1 - u0) / step)
    for i in range(n):
        m = u0 + (i + .5) * (u1 - u0) / n; z = z0
        for e, f in sorted((e, f) for p, q, e, f in holes if p - .05 < m < q + .05) + [(z1, z1)]:
            if e - z > .03: tube([(m, .0, z), (m, .0, e)], step * .3, vary(c, .025), res=8, n=1, wob=.001)
            z = max(z, f)
def red_door(w=.95, h=2.08):
    box(w, .05, h, 0, 0, .02, RED, .008)
    for s in (-1, 1): box(.33, .02, .72, s * .21, -.025, 1.18, '#51485a', .004); box(.36, .03, .04, s * .21, -.03, 1.16, shade(RED, 1.12), .004); box(.36, .03, .04, s * .21, -.03, 1.89, shade(RED, 1.12), .004); box(.32, .024, .68, s * .21, -.028, .26, shade(RED, .86), .012); box(.24, .03, .58, s * .21, -.032, .31, shade(RED, 1.06), .012)
    lathe([(0, 0), (.028, .005), (.028, .03), (0, .05)], .41, -.08, 1.04, BRASS, 14)
def skin_chair():
    """a wooden chair with a sheepskin over the seat"""
    chair(DARK, None, 'slat'); fleece(.42, .52, FUR, .1, 0, -.03, .48)

def build():
    planks(W, D, '#b57f50', .15, 1.8, 'y', tone=.12); box(W, D, .02, W / 2, D / 2, -.055, '#5a3c28', 0)
    e_open = [(1.3, 2.95, .8, 2.3), (3.25, 4.9, .8, 2.3)]; s_open = [(1.35, 2.35, 0, 2.12), (3.55, 5.85, .85, 2.2)]
    with wall('e', W, D):
        slab(outline(-.3, D + .3, 0, H), [outline(*h) for h in e_open], .3, PINE); boards(D, 0, H, PINE, e_open)
        for a, b, z, t in e_open: window(a, b, z, t, FRAME, 2, 3, depth=.22, trim=.1, inner=PALE)
        for u, s in ((1.24, -1), (4.96, 1)): curtain(u, .82, 2.36, .55, '#efe3cd', .5, s)
        rail(1.05, 5.15, 2.4, DARK)
        for u, w, h, c in ((.62, .42, .54, '#8fa3c4'), (5.72, .5, .4, '#a9b7c9')):
            with at(u, -.02, 1.6): frame(w, h, DARK, '#f0e6d2', c)
        with at(5.72, -.03, 2.12): sconce(BRASS)
    with wall('s', W, D):
        slab(outline(-.3, W + .3, 0, H), [outline(1.35, 2.35, .001, 2.12), outline(3.55, 5.85, .85, 2.2)], .3, PINE); boards(W, 0, H, PINE, s_open)
        window(3.55, 5.85, .85, 2.2, FRAME, 2, 2, depth=.22, trim=.1, inner=PALE)
        for u, s in ((3.48, -1), (5.92, 1)): curtain(u, .87, 2.26, .62, '#efe3cd', .5, s)
        rail(3.3, 6.1, 2.3, DARK)
        with at(1.85, .07, 0):
            red_door()
            for s in (-1, 1): box(.1, .2, 2.16, s * .53, -.04, 0, FRAME, .008)
            box(1.16, .2, .1, 0, -.04, 2.09, FRAME, .008)
        with at(1.85, .02, 1.66), put(layer='stuff'): wreath(.2)
        with at(.68, -.02, 1.7):    # pegs with a coat and scarves
            box(1.0, .03, .1, 0, 0, 0, DARK, .008)
            for u in (-.36, -.12, .12, .36): tube([(u, -.02, .05), (u, -.09, .04), (u, -.1, .08)], .009, IRON, n=2)
            soft(.42, .16, .82, -.34, -.1, -.84, '#6f7f9c', e=3.2); soft(.13, .07, .95, .12, -.09, -.92, '#b5474a', e=3); soft(.12, .07, .8, .36, -.09, -.76, '#d9c39a', e=3)
        with at(2.92, -.03, 1.75): sconce(BRASS)
    with wall('n', W, D):
        slab(outline(-.3, W + .3, 0, H), [], .3, PINE); boards(W, 0, H, PINE)
        with put(layer='shell'): box(4.0, .46, .88, 4.0, -.23, 0, BEAM, .012); box(4.1, .52, .05, 4.0, -.26, .88, '#a36d42', .014)
        for i in range(6): box(.58, .024, .64, 2.0 + (i + .5) * 4.0 / 6, -.47, .14, shade(BEAM, 1.12), .012)
        for z, L in ((1.42, 3.4), (1.86, 3.4), (2.28, 3.0)):
            with at(4.05, 0, z): shelf(L, .24, DARK)
            with at(4.05 - L / 2 + .08, -.12, z + .002), put(dens=.8): crockery(L - .16, .2, 'cjcpb' if z < 1.8 else 'jcjb' if z < 2.1 else 'jvj', ('#f0e6d2', '#a9b7c9', '#b5474a', '#d9b18c', '#6f87a8', '#e7d3a6'))
        with at(1.62, -.045, 1.3): chalkboard(.62, .9, DARK)
    with wall('w', W, D):
        slab(outline(-.3, D + .3, 0, H), [], .3, PINE); boards(D, 0, H, PINE)
        stones(3.85, 5.75, 0, 2.0, '#8b8a90', -.01, .2, .04, .12); box(1.98, .2, .07, 4.8, -.08, 2.0, BEAM, .014)       # dark stones behind the stove
        with at(4.05, -.12, 2.072), put(dens=.8): crockery(.45, .16, 'cjc', ('#f0e6d2', '#6f87a8'))
        for u, h in ((5.3, .16), (5.42, .1), (5.55, .2)):
            with at(u, -.1, 2.072): candle(h, .028)
        with at(2.75, 0, 0): bookcase(1.5, 1.95, .3, BEAM, 5, .96, tones=['#a8483f', '#4e6f98', '#e3cfa6', '#6f8a6a', '#c98a4a', '#7a5a78', '#d9d3c4'])
        for u, z, w, h, c in ((.55, 1.85, .4, .5, '#8fa3c4'), (1.15, 1.7, .5, .66, '#a8b8b0'), (1.7, 1.95, .32, .38, '#d99a7a')):
            with at(u, -.02, z): frame(w, h, DARK, '#f0e6d2', c)
    with at(0, 0, H):
        for i in range(round(D / .16)): box(W + .5, .155, .04, W / 2, (i + .5) * D / round(D / .16), .17, vary(PALE, .06), .003)
        box(W + .8, D + .8, .03, W / 2, D / 2, .22, PALE, 0)
        for i in range(7): x = .35 + i * (W - .7) / 6; box(.14, D + .2, .18, x, D / 2, .0, vary(BEAM, .05), .02, wob=.006)
        for y in (1.6, 3.9, 5.88): box(W + .1, .22, .24, W / 2, y, -.16, vary(BEAM, .05), .026, wob=.008)
    for x in (.1, W - .1):
        for y in (3.9, 5.88): box(.17, .19, H - .14, x, y, 0, BEAM, .02, wob=.007)
    skirting(W, D, DARK, (('s', 1.3, 2.4),))
    box(1.35, 2.0, .05, .68, 4.8, 0, '#77767d', .014)     # the stove stands on slate
    with at(.62, 4.8, .05, pi / 2), put(layer='shell'): stove(H - .05)
    # ---- outside: ribbed blue iron, a red eave under snow, the garden and its bank of snow
    with wall('e', W, D), at(0, .3, 0):
        holes = [(a, b, z, t) for a, b, z, t in e_open]; slab(outline(-1.2, D + 1.6, 0, 3.7), [outline(*h) for h in e_open], .04, shade(BLUE, .92))
        with at(0, .05, 0): ribs(-1.2, D + 1.6, .1, 3.5, BLUE, [(a - .1, b + .1, z - .1, t + .12) for a, b, z, t in e_open])
        for a, b, z, t in e_open:
            for s, u in ((-1, a), (1, b)): box(.12, .1, t - z + .2, u + s * .05, .07, z - .08, FRAME, .008)
            box(b - a + .34, .14, .12, (a + b) / 2, .08, t, FRAME, .01); box(b - a + .34, .2, .07, (a + b) / 2, .1, z - .08, FRAME, .01); snowcap(b - a + .3, .2, .05, (a + b) / 2, .1, t + .12, SNOW)
        for u in (-1.15, 7.4): tube([(u, .12, 0), (u, .12, 3.3)], .045, '#8494b0', n=1)
        box(D + 3.6, .55, .12, D / 2, .3, 3.42, RED, .015); box(D + 3.6, .06, .26, D / 2, .58, 3.34, RED, .015); soft(D + 3.6, .85, .36, D / 2, .2, 3.5, SNOW, e=5, puff=.3)
        for i in range(46): u = -1.6 + i * .235 + rr(-.08, .08); q = rr(.06, .24); lathe([(0, -q), (.006, -q * .7), (.016, 0), (0, 0)], u, .6, 3.36, '#dbe6f5', 6)
    N = lambda x, y, s: noise.noise(Vector((x * s, y * s, 1.7)))
    def ground(x, y):
        t = max(0, min(1, (x - 9.0) / 1.5)); t = t * t * (3 - 2 * t); e = max(0, min(1, (abs(y - 3.6) - 3.2) / 1.6)); e = e * e * (3 - 2 * e); near = max(0, 1 - (x - 6.7) / .5)
        return -.02 + max(t * .72, e * .62) * (1 + .22 * N(x, y, .7)) + .035 * N(x, y, 1.6) + .05 * near * (.6 + N(x, y, 1.1))
    snow(ground, 6.68, 11.9, -3.0, 10.4, 64, SNOW)
    snow(lambda x, y: -.03 + .05 * N(x, y, .9) + .5 * max(0, min(1, (-2.3 - y) / 1.2)), -1.8, 6.7, -4.4, -.3, 44, SNOW)
    for i, z in ((0, -.02), (1, -.14)): box(1.5 + i * .3, .4, .14, 4.55, -.5 - i * .36, z - .02, '#8a8894', .012)
    for i in range(15):         # a snowed-in fence on the bank
        y = -1.8 + i * .78
        if abs(y - 3.7) < .75: continue
        x = 10.35; z = ground(x, y); box(.07, .08, .62, x, y, z - .2, vary('#8a6448', .08), .008); snowcap(.12, .12, .05, x, y, z + .43, SNOW)
        if i and abs(y - .78 - 3.7) >= .75: log((x + .02, y - .78, ground(x, y - .78) + .24), (x + .02, y, z + .24), .025, '#8a6448')
    # ---- furniture
    with put(layer='stuff'):
        with at(3.75, 5.45, 0):         # the counter
            with put(layer='shell'):
                box(3.2, .6, .98, 0, 0, 0, '#a06c42', .012); box(3.26, .66, .1, 0, 0, 0, DARK, .012); box(3.4, .78, .06, 0, 0, .98, '#b98350', .02)
                for i in range(18): box(.168, .022, .84, -1.6 + (i + .5) * 3.2 / 18, -.305, .12, vary('#a87347', .06), .006)
            with at(.55, 0, 1.04): pastry_case(1.35, .54, .5, DARK)
            with at(-1.05, .04, 1.04): espresso('#c9c4bb', RED)
            with at(-.42, .02, 1.04): cake_dome('#e6cfa8')
            with at(1.45, .05, 1.04): candle(.16, .035)
            with at(1.4, -.2, 1.04): jar('#d9a060', .15, .05)
            with at(-.45, -.27, 1.04): cup(RED)
        for x in (2.75, 3.75, 4.7):
            with at(x, 4.62, 0, pi + rr(-.3, .3)): barstool(DARK, '#a8693c')
        with seat(1):                           # two deep chairs by the stove
            rug(2.0, 2.0, '#a8483f', '#d9c39a', 1.75, 3.55, True)
            with at(1.2, 3.1, 0, pi - .55): armchair('#8f4a3f', DARK, '#e3cfa6')
            with at(2.35, 4.0, 0, -pi / 2 - .1): armchair('#5f7899', DARK, '#c95f4a'); fleece(.5, .62, FUR, .08, 0, -.08, .56)
            with at(1.98, 3.02, 0):
                disc(.27, .035, 0, 0, .46, '#a36d42', .01); [log((.18 * math.cos(a), .18 * math.sin(a), 0), (.12 * math.cos(a), .12 * math.sin(a), .47), .018, DARK) for a in (.4, 2.5, 4.6)]
                with at(.08, .06, .495): candle(.1, .03)
                with at(-.1, -.02, .495, 1): cup('#f0e6d2')
                with at(.06, -.13, .495, .5): book_pile(2, ['#4e6f98', '#e3cfa6'])
        with at(.42, 5.98, 0): box(.6, .5, .04, 0, 0, 0, DARK, .008); [box(.04, .5, .6, s * .3, 0, 0, DARK, .008) for s in (-1, 1)]; firewood(5, .056, .42)
        with at(.42, 3.72, 0): lathe([(0, 0), (.17, 0), (.21, .3), (.2, .3), (.165, .02), (0, .02)], 0, 0, 0, '#b98a58', 24); [cushion_ for cushion_ in ()]; soft(.32, .3, .2, 0, 0, .2, '#d9d3c4', e=2.6); soft(.2, .2, .14, .05, -.04, .32, '#a8483f', e=2.4)
        with seat(2), at(5.55, 2.35, 0):        # the table in the snow light
            plank_table(.78, .8, .74, '#a36d42', DARK, 4)
            with at(0, .72, 0, .06): skin_chair()
            with at(0, -.72, 0, pi - .08): skin_chair()
            with at(.16, .2, .74): storm_lantern(.27)
            with at(-.16, .04, .74, .6): cup('#a9b7c9')
            with at(.02, -.2, .74, .2): open_book('#4e6f98', .95)
        with at(5.6, 4.2, 0, .05):
            plank_table(.74, .78, .74, '#a36d42', DARK, 4)
            with at(-.68, 0, 0, pi / 2 + .1): skin_chair()
            with at(0, .7, 0, .08): skin_chair()
            with at(.1, .1, .74): candle(.13, .032)
            with at(-.12, -.12, .74): cup()
            with at(.16, -.18, .74, .3): book_pile(3, ['#a8483f', '#e3cfa6', '#6f8a6a'])
        with seat(3), at(3.75, 2.35, 0, .06):    # the long table under the lamp
            plank_table(.95, 1.75, .75, '#a87347', DARK, 5)
            for x, y, t in ((.72, .42, -pi / 2), (.72, -.42, -pi / 2 + .1), (-.74, .4, pi / 2 - .06), (-.74, -.42, pi / 2)):
                with at(x, y, 0, t): skin_chair() if x > 0 else chair(DARK, '#a8483f', 'slat')
            with at(.02, .5, .75): bouquet('#6f87a8', ('fir', 'berry'), 9, .19, .06, .2, .07, 'fir')
            with at(0, .08, .75): candle(.15, .034)
            with at(.12, .17, .75): candle(.09, .03)
            with at(-.22, -.08, .75, 1): cup()
            with at(.22, -.3, .75, -.15): book_pile(4, ['#4e6f98', '#a8483f', '#e3cfa6', '#6f8a6a'])
            with at(-.24, -.4, .75, pi / 2 - .1): open_book('#a8483f', 1)
        with at(1.7, .42, 0):                   # the bench under the big window
            with put(layer='shell'): box(2.5, .56, .4, 0, 0, 0, '#a87347', .012); [box(.78, .02, .28, (i - 1) * .82, .285, .06, shade('#a87347', .9), .012) for i in range(3)]
            for i in range(3): soft(.82, .54, .12, (i - 1) * .83, 0, .4, vary('#8795ad', .03), e=5, puff=.16)
            for u, c, s in ((-1.0, '#a8483f', .42), (-.62, '#e8dcc4', .36), (.1, '#d9a060', .38), (.7, '#6f87a8', .42), (1.05, '#a8483f', .36)): cushion(c, u, -.13, .53, s, pi + rr(-.12, .12), -.3)
        with at(1.55, 1.28, 0):
            round_table(.36, .7, '#a36d42', DARK)
            with at(.04, .1, .7): candle(.12, .03)
            with at(-.14, -.06, .7): cup(RED)
        for x, y, d in ((3.75, 2.35, .72), (1.75, 3.5, .62), (5.5, 4.1, .66), (3.1, 5.3, .5), (4.5, 5.3, .5)):
            with at(x, y, 0): dome_lamp(H, d, '#4c5f7d' if y < 5 else '#a8483f', .23 if y < 5 else .17, 1.0 if y < 5 else .7)
        with seat(4):                            # outside: sheepskins, and something hot
            with at(7.12, 4.2, 0, pi / 2):
                outdoor_bench(1.8, '#9a6a44'); box(1.8, .05, .16, 0, .2, .62, '#9a6a44', .01); box(1.8, .05, .16, 0, .23, .84, '#9a6a44', .01); [box(.07, .07, 1.02, s * .82, .22, 0, DARK, .01) for s in (-1, 1)]
                for i, u in enumerate((-.44, .44)): fleece(.86, .62, vary(FUR, .03), .14, u, .02, .5)
                with at(-.45, .1, .6, 0, 1, 1.25): fleece(.8, .5, vary(FUR, .03))
                with at(.42, .1, .6, 0, 1, 1.25): fleece(.8, .5, vary(FUR, .03))
            with at(8.05, 4.25, 0, pi / 2):
                plank_table(1.05, .6, .46, '#a8744a', DARK, 4)
                with at(-.25, .02, .46, .5): cup('#f4ead8')
                with at(.02, -.1, .46): cup('#c4694a', saucer=False)
                with at(.3, .06, .46, 2): cup('#f4ead8')
                with at(-.02, .16, .46): storm_lantern(.26)
            with at(8.35, 2.75, 0, .5): outdoor_bench(1.05, '#9a6a44'); fleece(.98, .52, FUR, .12, 0, 0, .5)
        for x, y, h in ((7.0, 5.5, .44), (7.2, 5.72, .32), (7.05, 2.7, .4), (9.35, 3.3, .36), (9.45, 4.35, .36)):
            with at(x, y, ground(x, y) + .01): storm_lantern(h)
        with at(7.05, 6.4, 0): [box(.05, .42, .95, s * .5, 0, 0, DARK, .01) for s in (-1, 1)]; firewood(6, .075, .4); snowcap(1.1, .46, .09, 0, 0, .86, SNOW)
        # ---- evergreens
        with wall('e', W, D):
            for a, b, z, t in e_open:
                with at((a + b) / 2, .47, z - .32): box(b - a, .22, .2, 0, 0, 0, '#9a5a3c', .012); [sprig('berry' if i % 3 == 0 else 'fir', (rr(-(b - a) / 2, (b - a) / 2), rr(-.05, .08), .16), (rr(-.6, .6), rr(-.1, .9), .8), rr(.24, .34), rr(.85, 1.05), .3) for i in range(34)]
                with at((a + b) / 2, .1, z + .03): [sprig('fir', (rr(-(b - a) / 2 + .2, (b - a) / 2 - .2), 0, 0), (rr(-1, 1), -.2, .4), .15, 1, .2) for i in range(0)]
        with wall('n', W, D): trail([(2.4, -.2, 2.52), (3.2, -.22, 2.46), (4.05, -.2, 2.53), (4.9, -.22, 2.46), (5.7, -.2, 2.52)], 'fir', .03, .17, .03); trail([(2.5, -.22, 2.48), (4.05, -.22, 2.5), (5.6, -.22, 2.48)], 'berry', .26, .17, .03)
        with wall('w', W, D): trail([(3.9, -.2, 2.1), (4.8, -.21, 2.08), (5.2, -.2, 2.1)], 'fir', .035, .16, .03); trail([(4.0, -.21, 2.1), (5.1, -.21, 2.1)], 'berry', .22, .16, .03)
        for x, y, h, r in ((9.6, 6.6, 2.7, .8), (10.9, 5.8, 3.1, .9), (9.9, .55, 2.5, .75), (11.1, 1.3, 3.2, .95), (8.4, 7.6, 2.2, .7), (8.7, -.7, 2.4, .75)):
            with at(x, y, ground(x, y) - .08): fir_tree(h, r, 150)
        with at(6.05, .45, 0): lathe([(0, 0), (.17, 0), (.2, .32), (.185, .32), (.15, .02), (0, .02)], 0, 0, 0, '#a36d42', 24); disc(.18, .01, 0, 0, .27, '#5a4030'); fir_tree(1.35, .4, 90)
        with at(5.95, 6.15, .93): bush('fir', .1, .3, 12, .24, .05, 'berry', 6, .22); vase('#6f87a8', .18, .07)

ARRIVE = dict(eye=(3.75, .6, 1.62), look=(3.1, 4.9, 1.2), fov=60)
SEATS = [dict(id='stove', n=1, name='The chair by the stove', kind='Sofa corner', note='Socks drying, wood ticking as it burns. Stay as long as you like.', spot=(1.2, 3.1, 1.1), eye=(1.3, 2.75, 1.2), look=(1.7, 5.4, 1.0), fov=64),
         dict(id='snow-window', n=2, name='The table by the snow', kind='Window seating', note='Watch it fall and fall, and write another page.', spot=(5.55, 2.35, 1.15), eye=(5.15, 1.45, 1.3), look=(6.6, 4.0, 1.15), fov=62),
         dict(id='long-table', n=3, name='The long table', kind='Study table', note='Candles, coffee and room for the whole stack of books.', spot=(3.75, 2.35, 1.15), eye=(3.1, 1.35, 1.32), look=(4.3, 5.0, 1.05), fov=62),
         dict(id='sheepskins', n=4, name='The bench with the sheepskins', kind='Outdoor seating', note='Wrap up. If the sky is kind, it will dance for you.', spot=(7.12, 4.2, 1.05), eye=(7.25, 4.75, 1.26), look=(9.6, 3.35, .98), fov=66)]
VIEWS = [ARRIVE, *[{k: s[k] for k in ('eye', 'look', 'fov')} for s in SEATS], dict(eye=(5.6, 6.1, 1.6), look=(1.8, 1.0, 1.1), fov=66), dict(eye=(9.4, 6.2, 1.6), look=(6.9, 2.9, 1.3), fov=66)]
