"""Rain & Pages from the pavement: a dark green shopfront on the corner of a wet stone street, windows glowing, ivy over the sign."""
from kit import *
W, D, H = 14, 12, 6.0
GREEN, LIGHT, DEEP, STONE = '#3d5f50', '#4d7261', '#2f4a3f', '#b39e94'
SUN = None; SKY = ('#c9bccd', 1.0); FILL = 0; LAMPS = 60
BOUNDS = [(-2.8, 2.8, -7.0, -3.6), (-.6, .8, -3.4, -1.2)]
def pilaster(u, w=.3, top=2.95):
    box(w, .2, top, u, -.06, 0, GREEN, .012); box(w + .08, .26, .34, u, -.07, 0, DEEP, .014); box(w - .12, .03, top - 1.0, u, -.17, .55, LIGHT, .01); box(w + .08, .28, .1, u, -.08, top - .08, LIGHT, .014); box(w + .04, .25, .06, u, -.08, top - .24, LIGHT, .01)
def shopwindow(a, b, z0=.72, z1=2.85, n=2, tr=2.3):
    m, w = (a + b) / 2, b - a; box(w, .12, z0, m, .0, 0, GREEN, .01); box(w - .16, .03, z0 - .24, m, -.07, .14, LIGHT, .012); box(w - .3, .03, z0 - .38, m, -.085, .21, GREEN, .014); box(w + .04, .26, .07, m, -.07, z0, LIGHT, .012)
    for u in [a + .035, b - .035] + [a + w * i / n for i in range(1, n)]: box(.07, .09, z1 - z0, u, .0, z0, GREEN, .008)
    for z in (z0 + .05, tr, z1 - .06): box(w, .09, .07, m, 0, z, GREEN, .008)
def fascia(L, x, sign=False):
    box(L, .3, .7, x, -.08, 2.98, GREEN, .012); box(L + .12, .46, .1, x, -.12, 3.68, LIGHT, .016); box(L + .06, .38, .07, x, -.1, 3.6, GREEN, .014); box(L + .06, .38, .07, x, -.1, 2.94, LIGHT, .014); box(L - .3, .02, .5, x, -.24, 3.08, LIGHT, .01); box(L - .38, .03, .42, x, -.24, 3.12, DEEP if sign else GREEN, .01)
def build():
    with at(-9, -9, 0): flags(18, 10.4, '#7f7885', row=.6, tone=.12)
    box(60, 40, .1, 0, 6, -.2, '#77717f', .02)
    # ---- the middle: window, double door, fanlight
    for u in (-2.1, -.62, 1.52): pilaster(u)
    shopwindow(-1.95, -.77); shopfloor(-2.05, 1.5, .25, 2.9, '#f0b765', '#8a5634', True, 2.4, back=(-4.2, 3.6)); box(7.8, 1.2, .03, -.3, 2.05, 2.9, '#d9a062', .001, glow=.21); [box(.05, 1.3, 2.9, x, 2.05, 0, '#e0a45c', .001, glow=.32) for x in (-4.2, 3.6)]; box(.05, .08, 2.2, .45, .06, .07, GREEN, .004); [box(w, .1, .35, x, .06, 2.82, DEEP, .004) for x, w in ((-1.36, 1.3), (.45, 2.1))]
    box(2.0, .1, .07, .45, 0, 2.3, GREEN, .008); box(2.0, .1, .08, .45, 0, 2.86, GREEN, .008)
    for s in (-1, 1):
        u = .45 + s * .485
        for q in (-1, 1): box(.1, .07, 2.22, u + q * .425, .03, .07, GREEN, .008)
        for z, h in ((.07, .2), (.86, .13), (2.17, .12)): box(.95, .07, h, u, .03, z, GREEN, .008)
        box(.76, .03, .62, u, .03, .25, LIGHT, .008); box(.58, .05, .46, u, .03, .33, GREEN, .014); box(.025, .05, 1.2, u, .03, .98, GREEN, .003); box(.76, .05, .025, u, .03, 1.62, GREEN, .003)
        tube([(.45 + s * .07, -.02, .98), (.45 + s * .07, -.07, 1.02), (.45 + s * .07, -.07, 1.32), (.45 + s * .07, -.02, 1.36)], .013, BRASS)
    for s in (-1, 1): box(.06, .1, 2.9, .45 + s * .97, 0, 0, GREEN, .006)
    box(2.3, .5, .1, .45, -.4, 0, '#a59aa0', .02)
    fascia(3.95, -.3, True)
    with at(-.3, -.27, 3.13): letters('Rain & Pages', .36, '#f1c78a', 0, .15, -.02, 'georgiab.ttf'); letters('Edinburgh, Scotland', .125, '#f1c78a', 0, .015, -.02, 'georgia.ttf', 1.08)
    with at(-.3, -.12, 3.74):      # an open book in a little pediment
        box(1.1, .16, .4, 0, -.02, 0, GREEN, .02); box(1.2, .24, .07, 0, -.03, .4, LIGHT, .014)
        for s in (-1, 1): sheet(lambda a, b, s=s: Vector((s * a * .25, -.125 - .02 * math.sin(a * pi), .08 + b * .22 + .035 * math.sin(a * pi * .8))), 8, 4, '#f3dcae', thick=.01)
        tube([(0, -.13, .07), (0, -.13, .31)], .008, '#b98a43', n=1)
    # ---- the wing going back to the left, and the one going back to the right
    with at(-2.2 - 2.5 * math.cos(.62), 2.5 * math.sin(.62), 0, -.62):
        pilaster(.12); pilaster(2.35, .24); shopwindow(.28, 2.22); shopfloor(.1, 2.4, .25, 2.9, '#f0b765', '#8a5634', True, 1.2, back=False); box(2.2, .1, .35, 1.25, .06, 2.82, DEEP, .004); fascia(2.6, 1.22)
        with at(1.25, -.42, 0): window_box(1.75, GREEN, 'hydrangea', 40)
    with at(-2.2 - 2.5 * math.cos(.62), 2.5 * math.sin(.62), 0, -.62), at(-7.0, .12, 0):
        slab(outline(0, 9.6, 3.6, 8.2), [], .2, STONE, 0) if 0 else None; stones(0, 6.95, 0, 9.4, STONE, 0, .36, .05, .1, [(4.6, 5.55, 1.1, 2.7), (4.6, 5.55, 4.4, 5.95), (1.4, 2.35, 4.4, 5.95), (1.4, 2.35, 1.1, 2.7)], (.5, 1.0)); stones(6.95, 9.6, 3.75, 9.4, STONE, 0, .36, .05, .1, [(7.7, 8.65, 4.5, 6.05)], (.5, 1.0)); sash(8.17, 4.5); sash(5.07, 4.4, lit=.5); sash(5.07, 1.1); sash(1.87, 4.4); sash(1.87, 1.1, lit=.45); box(9.7, .2, 7.6, 4.8, .16, 0, shade(STONE, .8), 0) if 0 else box(6.9, .1, 9.4, 3.45, .06, 0, shade(STONE, .92), 0); box(2.7, .1, 5.8, 8.25, .06, 3.7, shade(STONE, .92), 0)
    with at(1.62, 0, 0, .62):
        pilaster(.14, .24); pilaster(2.5); shopwindow(.3, 2.34); shopfloor(.1, 2.5, .25, 2.9, '#f0b765', '#8a5634', True, 1.2, back=False); box(2.3, .1, .35, 1.32, .06, 2.82, DEEP, .004); fascia(2.6, 1.3)
        with at(1.35, -.42, 0): window_box(1.75, GREEN, 'hydrangea', 40)
        with at(0, .12, 0): stones(0, 2.65, 3.75, 9.4, STONE, 0, .36, .05, .1, [(.85, 1.8, 4.5, 6.05)], (.5, 1.0)); sash(1.32, 4.5, lit=.5); box(2.7, .1, 5.8, 1.3, .06, 3.7, shade(STONE, .92), 0); stones(2.65, 9.5, 0, 9.4, STONE, 0, .36, .05, .1, [(4.1, 5.05, 1.1, 2.7), (4.1, 5.05, 4.4, 5.95), (7.1, 8.05, 1.1, 2.7), (7.1, 8.05, 4.4, 5.95)], (.5, 1.0)); sash(4.57, 1.1, lit=.5); sash(4.57, 4.4); sash(7.57, 1.1); sash(7.57, 4.4, lit=.45); box(6.9, .1, 9.4, 6.1, .06, 0, shade(STONE, .92), 0)
    stones(-2.25, 1.65, 3.8, 9.4, STONE, .1, .36, .05, .1, [(-1.7, -.75, 4.6, 6.15), (.2, 1.15, 4.6, 6.15)], (.5, 1.0)); sash(-1.22, 4.6, lit=.5); sash(.67, 4.6); box(4.1, .1, 5.8, -.3, .16, 3.7, shade(STONE, .92), 0)
    for s in (-1, 1): box(9.6, 2.6, .16, s * 6.2, 1.0, 0, '#8d8590', .02) if 0 else None
    with at(4.05, -1.55, 0): street_lamp(3.7)
    with put(layer='stuff'):
        with at(-2.85, -2.2, 0, .2): easel(.8, 1.25, '#7d4a2c', '#3b3a40')
        with at(-2.85, -2.2, 0, .2), at(0, -.27, 0, 0, 1, -.2): letters('Books', .17, '#f1e2cc', 0, .84, -.03, 'segoepr.ttf'); letters('Coffee', .17, '#f1e2cc', 0, .6, -.03, 'segoepr.ttf'); letters('Always', .17, '#f1e2cc', 0, .36, -.03, 'segoepr.ttf')
        with at(-3.35, -.35, 0): tall_plant(.25, .44, '#9a8f92', .75, 5); bush('leaf', .42, .9, 46, .3, .3, 'hydrangea', 12, .22)
        with at(4.35, .75, 0): tall_plant(.25, .44, '#9a8f92', .6, 4); bush('leaf', .42, .9, 46, .3, .3, 'hydrangea', 14, .22)
        with at(-1.36, -.3, 0): window_box(1.0, GREEN, 'hydrangea', 24, .28, .3)
        # ivy: over the cornice, down the pilasters, up the stone
        def climb(pts, step=.016, size=.26, spread=.12): trail(pts, 'ivy', step, size, spread)
        with at(0, -.3, 0):
            climb([(-2.4, 0, 3.75), (-1.9, -.05, 3.95), (-1.35, 0, 3.8)]); climb([(1.0, 0, 3.8), (1.45, -.05, 3.95), (1.75, 0, 3.6)]); climb([(1.55, -.03, 3.7), (1.6, -.08, 3.1), (1.5, -.04, 2.5), (1.58, -.03, 1.85)], .017, .23, .1); climb([(-2.15, -.03, 3.7), (-2.2, -.08, 3.2), (-2.1, -.04, 2.75)], .018, .23, .1)
        with at(-2.2 - 2.5 * math.cos(.62), 2.5 * math.sin(.62), 0, -.62):
            climb([(-.3, -.3, 3.7), (.5, -.35, 3.9), (1.5, -.35, 3.75), (2.4, -.3, 3.9)]); climb([(.1, -.3, 3.6), (.05, -.32, 2.9), (.15, -.3, 2.1)], .017, .24, .13); climb([(-.6, -.1, 6.4), (-.3, -.12, 5.2), (-.5, -.1, 4.0), (-.3, -.12, 3.2)], .018, .28, .24); climb([(-3.6, -.1, 6.8), (-3.4, -.1, 5), (-3.7, -.1, 3), (-3.5, -.1, .6)], .02, .32, .32); climb([(-3.2, -.1, 5.6), (-2.7, -.1, 5.2), (-1.9, -.1, 5.6)], .025, .3, .22)
        with at(1.62, 0, 0, .62):
            climb([(.9, -.3, 3.8), (1.7, -.35, 3.95), (2.6, -.3, 3.75)]); climb([(2.75, -.12, 6.6), (3.0, -.12, 5.2), (2.8, -.12, 3.8), (3.1, -.12, 2.4), (2.95, -.12, 1.0)], .018, .3, .26); climb([(3.0, -.1, 4.6), (3.6, -.1, 4.9), (4.0, -.1, 5.6)], .024, .28, .2); climb([(5.9, -.1, 6.4), (6.1, -.1, 4.4), (5.8, -.1, 2.0), (6.0, -.1, .4)], .022, .32, .32)
    GLASS.clear(); STEAM.clear()
ARRIVE = dict(eye=(.1, -6.5, 1.62), look=(-.1, 0, 2.05), fov=54)
DOOR = dict(eye=(.45, -1.3, 1.6), look=(.45, 1.2, 1.5), fov=60)
SEATS = []
VIEWS = [dict(eye=(.1, -6.6, 1.65), look=(-.1, 0, 2.0), fov=60), dict(eye=(1.4, -5.2, 1.6), look=(-3.4, .4, 1.9), fov=62), dict(eye=(-1.2, -5.2, 1.6), look=(3.4, .4, 1.9), fov=62), dict(eye=(0, -5.0, 1.65), look=(-.2, .3, 4.2), fov=62), dict(eye=(.2, -3.4, 1.6), look=(.2, .3, 1.6), fov=64), dict(eye=(-1.6, -3.9, 1.5), look=(-3.1, .2, 1.3), fov=62), dict(eye=(1.6, -3.9, 1.5), look=(3.3, .4, 1.4), fov=62), dict(eye=(0, -6.6, 1.65), look=(0, -3.0, .0), fov=66)]
