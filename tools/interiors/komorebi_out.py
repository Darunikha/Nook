"""Komorebi from the lane: a timber house with a tiled roof, a curtained lattice door, a stone lantern, a cherry tree and a parasol table."""
from kit import *
W, D, H = 14, 12, 6.0
WOOD, DARK, PLASTER, TILE, ROSE = '#8f5735', '#6a3d26', '#f0dab8', '#62647a', '#c25a5c'
SUN = dict(dir=(.62, .62, -.52), power=2.7, color='#ffd6a0', angle=4); SKY = ('#ffdfd2', .8); FILL = 0; LAMPS = 26
BOUNDS = [(-2.8, 2.8, -7.0, -3.6), (-.6, .6, -3.4, -1.2)]
def lattice(u0, u1, z0, z1, nx, nz, y=.05, fr=.06, foot=0):
    """a glazed wooden lattice; foot is how much of it is boarded"""
    w, h, m = u1 - u0, z1 - z0, (u0 + u1) / 2
    for s in (-1, 1): box(fr, .07, h, m + s * (w / 2 - fr / 2), y, z0, WOOD, .007)
    for z in (z0, z1 - fr): box(w, .07, fr, m, y, z, WOOD, .007)
    if foot: box(w, .04, foot, m, y, z0, shade(WOOD, .94), .004); box(w, .075, .07, m, y, z0 + foot, WOOD, .007); k = max(2, round(w / .17)); [box(w / k - .012, .012, foot - .12, u0 + (i + .5) * w / k, y - .026, z0 + .07, vary(WOOD, .08), .004) for i in range(k)]
    a = z0 + (foot + .07 if foot else fr)
    for i in range(1, nx): box(.022, .04, z1 - a - .03, u0 + w * i / nx, y, a, WOOD, .004)
    for j in range(1, nz): box(w - .06, .04, .022, m, y, a + (z1 - a - fr) * j / nz, WOOD, .004)
def front(us, L, x0, top=2.75):
    for u in us: box(.17, .18, top, u, -.02, 0, vary(WOOD, .05), .016)
    for z, h in ((.0, .12), (2.12, .1), (top - .13, .16)): box(L, .14, h, x0 + L / 2, -.01, z, WOOD, .012)
def build():
    # ---- the lane and the garden ground
    with at(-8, -9, 0): flags(17, 9.0, '#c9ae98', row=.62, tone=.1)
    box(60, 40, .1, 0, 8, -.2, '#9aa066', .02); box(26, 9, .1, 1, 4.6, -.115, '#93a05e', .02); box(4.6, 5.4, .12, -5.9, -.9, -.07, '#93a05e', .05)
    # ---- the ground floor: a plain bay, the door between two lattices, and a wing that turns away to the right
    slab(outline(-3.5, 2.35, 0, 2.75), [outline(-2.3, -1.4, .02, 2.66), outline(-1.27, 1.27, .02, 2.66), outline(1.4, 2.26, .02, 2.66)], .12, PLASTER, 0); front((-3.45, -2.38, -1.33, 1.33, 2.35), 5.85, -3.47)
    for a, b in ((-2.3, -1.4), (1.4, 2.26)): lattice(a, b, .1, 2.12, 4, 6, foot=.62); lattice(a, b, 2.22, 2.64, 2, 1)
    lattice(-1.27, 1.27, 2.22, 2.64, 6, 1)
    for s in (-1, 1): lattice(min(0, s * 1.24), max(0, s * 1.24), .08, 2.12, 4, 4, y=.09, foot=.66, fr=.1); box(.03, .05, .28, s * .09, .03, .98, BRASS, .008)
    shopfloor(-2.3, 2.3, .2, 2.7, depth=2.2, back=(-2.3, 6.1)); box(8.4, .9, .03, 1.9, 1.95, 2.7, '#d9a062', .001, glow=.21); box(.05, 1.0, 2.7, 6.1, 1.95, 0, '#d9a062', .001, glow=.3); box(.05, 2.2, 2.7, -2.3, 1.3, 0, '#d9a062', .001, glow=.3)
    with at(0, -.12, 2.3): noren(2.15, .82, ROSE, 3)
    box(3.0, .55, .13, 0, -.36, 0, '#b5a798', .02); box(3.7, .35, .06, 0, -.75, 0, '#a89b8c', .02)
    box(5.9, .1, .4, -.55, .12, 2.7, shade(WOOD, .8), .01)
    with at(2.35, 0, 0, .42):
        box(4.1, .1, .4, 2.05, .12, 2.7, shade(WOOD, .8), .01)
        slab(outline(0, 4.1, 0, 2.75), [outline(.16, 3.94, .72, 2.66)], .12, PLASTER, 0); front((.08, 1.38, 2.7, 4.02), 4.1, 0); box(4.1, .16, .08, 2.05, -.03, .7, WOOD, .01)
        for i in range(24): box(.158, .03, .6, .11 + i * .17, -.02, .11, vary(shade(WOOD, .92), .07), .005)
        for a, b in ((.16, 1.3), (1.46, 2.62), (2.78, 3.94)): lattice(a, b, .78, 2.12, 3, 3, fr=.05); lattice(a, b, 2.22, 2.64, 3, 1, fr=.05)
        shopfloor(.1, 4.0, .2, 2.7, depth=1.1, back=False)
        with at(2.05, -1.0, 2.62): tile_roof(4.9, 2.4, 1.05, TILE)
        with at(1.75, -.62, 0): outdoor_bench(1.9)
        with at(.62, -.52, 2.62): box_lantern(.16)
    with at(-3.47, 0, 0, pi / 2 + .0): pass
    with at(-3.47, 2.6, 0, -pi / 2): slab(outline(0, 2.6, 0, 2.75), [], .12, PLASTER, 0); front((.1, 1.3, 2.5), 2.6, 0)
    with at(-.65, -1.05, 2.62): tile_roof(6.6, 2.4, 1.05, TILE)
    for x in (-3.45, -2.38, -1.33, 1.33, 2.3): box(.1, .9, .12, x, -.5, 2.5, DARK, .012); box(.09, .12, .32, x, -.12, 2.24, DARK, .01, tilt=.6)
    with at(-1.86, -.55, 2.52): box_lantern(.12)
    with at(1.86, -.55, 2.52): box_lantern(.12)
    # ---- the sign above the eave
    with at(0, -.72, 2.98, 0, 1, -.1):
        box(3.1, .09, .92, 0, 0, 0, '#f3dfba', .006)
        for z in (-.05, .88): box(3.3, .15, .1, 0, 0, z, WOOD, .012)
        for s in (-1, 1): box(.1, .15, 1.0, s * 1.58, 0, -.05, WOOD, .012); box(.07, .6, .07, s * 1.2, .3, .3, DARK, .008)
        letters('Komorebi', .5, '#4a2c22', -.08, .37, -.052, 'segoeprb.ttf'); letters('Kyoto, Japan', .17, '#5f3b2c', 0, .13, -.052, 'segoepr.ttf'); five_petals(.19, '#cf6468', -.052, 1.26, .5); five_petals(.12, '#d98a86', -.052, -1.3, .42, .4)
    # ---- upstairs, set back under its own roof
    with at(-.3, 1.35, 3.62):
        slab(outline(-2.9, 2.9, 0, 1.9), [outline(-1.7, 1.7, .5, 1.55)], .12, PLASTER, 0)
        for u in (-2.85, -1.78, 0, 1.78, 2.85): box(.15, .16, 1.9, u, -.02, 0, vary(WOOD, .05), .014)
        for z in (0, .42, 1.6): box(5.8, .13, .11, 0, -.02, z, WOOD, .012)
        for a, b in ((-1.7, -.08), (.08, 1.7)): lattice(a, b, .5, 1.6, 6, 3)
        shopfloor(-1.7, 1.7, .16, 1.75, depth=.8)
        box(5.8, .1, .46, 0, .12, 1.85, shade(WOOD, .8), .01)
        for z in (.15, .55): box(6.1, .06, .06, 0, -.62, z, WOOD, .01)
        for i in range(25): box(.035, .035, .42, -3 + i * .25, -.62, .16, WOOD, .004)
        with at(0, -.95, 1.85): tile_roof(7.4, 2.6, 1.25, TILE)
    # ---- the fences and the hill side
    for x, y, t, L in ((-3.7, 1.5, 0, -5.2), (6.0, 1.7, 0, 6.5)):
        s = 1 if L > 0 else -1; n = round(abs(L) / .16)
        for i in range(n): box(.145, .03, 1.7, x + s * (i + .5) * .16, y, 0, vary('#b5875c', .08), .005)
        for z in (.25, .95, 1.55): box(abs(L), .06, .08, x + L / 2, y - .035, z, DARK, .008)
        for i in range(round(abs(L) / 1.3) + 1): box(.13, .13, 1.95, x + s * i * 1.3, y - .03, 0, WOOD, .014)
    for x, y, s in ((-4.6, -1.7, 1.35), (-5.7, -1.1, .9), (6.9, -.4, .9), (7.7, -.9, .7), (-3.9, -2.1, .5)): soft(1.05 * s, .75 * s, .62 * s, x, y, -.08, '#a69a90', e=2.7, n=12)
    with at(-3.55, -1.15, 0), at(scale=1.28): stone_lantern()
    with put(layer='stuff'):
        with at(-2.35, -2.35, 0, .16): easel(.82, 1.3); 
        with at(-2.35, -2.35, 0, .16), at(0, -.27, 0, 0, 1, -.2): five_petals(.15, '#f6e6d2', -.03, 0, .92); letters('コーヒー', .13, '#f6e6d2', 0, .56, -.03, 'YuGothM.ttc'); letters('ケーキ', .13, '#f6e6d2', 0, .36, -.03, 'YuGothM.ttc')
        with at(-1.95, -.62, 0): tall_plant(.23, .42, '#d8c6ac', .95, 8)
        with at(1.75, -.72, 0): tall_plant(.2, .36, '#d8c6ac', .8, 8)
        with at(2.45, -.35, 0): tall_plant(.2, .36, '#c98f66', .75, 7)
        with at(4.6, -1.65, 0):
            parasol(1.35, 2.5, '#c2474f'); disc(.68, .055, 0, 0, .68, '#a8703f', .012, 40); [box(.09, .09, .66, .45 * math.cos(a), .45 * math.sin(a), 0, '#7d4a2c', .01) for a in (.8, 2.4, 3.9, 5.5)]
            for a in (-2.5, -.7, 1.3):
                with at(1.0 * math.cos(a), 1.0 * math.sin(a), 0): disc(.2, .06, 0, 0, .43, '#c96a68', .025, 26); disc(.21, .05, 0, 0, .38, '#7d4a2c', .01, 26); [box(.06, .06, .38, .13 * u, .13 * v, 0, '#7d4a2c', .008) for u in (-1, 1) for v in (-1, 1)]
            with at(-.25, -.2, .735): bud_vase('#f1ead9', .17, 'blossom', 4, .27)
            with at(.2, -.22, .735): cup('#f0e3cc', '#8a9a4a', 1.15)
            with at(.05, .3, .735): teapot('#8f9a86', 1.1)
        with at(-5.0, .1, -.05, .4): cherry(4.2, 300, .8)
        with at(-7.6, 2.9, -.1, 2, 1.2): cherry(4, 170, .85)
        with at(7.6, 3.6, -.1, 1.1, 1.25): cherry(4, 230, .9)
        with at(3.9, 5.2, .6, 2.2, 1.5): cherry(4, 170, .9)
        for x, y, r in ((-4.9, -.95, .5), (-4.1, -.55, .42), (-5.9, -.4, .55), (-3.9, .55, .45), (-6.6, .6, .6)):
            with at(x, y, .1): bush('leaf', r, r * 1.5, 44, .3, 0, 'azalea', 18, .27)
        for x, y, r in ((6.7, .6, .5), (7.7, .3, .55), (5.9, .9, .45), (8.7, .5, .55)):
            with at(x, y, 0): bush('leaf', r, r * 1.7, 44, .32, 0, 'azalea' if x < 7 else None, 10, .24)
        for i in range(16): bx = -4.2 + rr(-1, 1) * 1.3; sprig('moss', (bx, -2.1 + rr(-.4, .4), -.02), (0, 0, 1), rr(.14, .24), 1., .5)
        # climbers on the roof's edge
        with at(2.5, -.95, 2.85): trail([(-.5, .2, .3), (0, 0, .15), (.4, -.02, .1), (.9, .15, .2)], 'ivy', .045, .24, .13, tint=.74); trail([(.1, -.05, .1), (.15, -.12, -.4), (.1, -.1, -.95)], 'ivy', .045, .21, .09, tint=.74); trail([(.5, .0, .1), (.55, -.05, -.3), (.5, -.03, -.6)], 'ivy', .045, .2, .07, tint=.74)
        with at(6.0, .7, 2.9): trail([(-.7, -.4, .2), (0, 0, .15), (.35, .2, .1)], 'ivy', .045, .24, .13, tint=.74); trail([(0, -.05, .1), (.05, -.1, -.5), (.0, -.05, -1.1)], 'ivy', .045, .21, .1, tint=.74)
        for i in range(90): x, y = rr(-6, 5), rr(-6.5, -.9); soft(.055, .04, .008, x, y, .002, rnd.choice(('#efb3b4', '#f6cfca', '#e79aa2')), e=2, n=2, turn=rr(0, 3))
    GLASS.clear(); STEAM.clear()
ARRIVE = dict(eye=(-.1, -6.5, 1.62), look=(.35, 0, 1.98), fov=54)
DOOR = dict(eye=(0, -1.35, 1.6), look=(0, 1.2, 1.5), fov=60)
SEATS = []
VIEWS = [dict(eye=(-.1, -6.6, 1.65), look=(.35, 0, 1.95), fov=60), dict(eye=(-1.6, -5.4, 1.6), look=(-4.3, 0, 1.7), fov=60), dict(eye=(1.4, -5.4, 1.6), look=(4.6, 0, 1.6), fov=60), dict(eye=(0, -5.0, 1.65), look=(-.2, .6, 3.9), fov=58), dict(eye=(0, -3.4, 1.6), look=(0, .3, 1.5), fov=62), dict(eye=(-2.4, -4.2, 1.5), look=(-2.9, -.6, .9), fov=60), dict(eye=(3.0, -4.4, 1.5), look=(4.3, -1.0, 1.0), fov=60), dict(eye=(0, -6.6, 1.65), look=(0, -3.0, .0), fov=66)]
