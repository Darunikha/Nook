"""python tools/interiors/bouquets.py <art folder> (from the project folder), once after export.py: makes some table bouquets smaller, and the floor plants by the camera in The Last Page, Mar de Flores and Little Lane, so that they do not hide the view."""
import json, math, sys
POTS = {'protea': ((6.88, 1.32, .93, .5, .5), (3.82, 2.6, .96, .55, .72), (10.03, 3.3, .95, .5, .66)), 'cedar': ((4.86, 2.75, .95, .5, .55),), 'buna': ((4.37, 3.85, .95, .5, .5),), 'flores': ((5.95, .5, .34, .35, .42), (4.05, 2.45, .95, .45, .68)), 'lane': ((5.99, 5.76, .877, .3, .5), (4.68, 1.3, .877, .3, .55), (8.49, 2.52, .81, .3, .6), (6.3, 1.75, .34, .4, .55)), 'lastpage': ((.62, .62, .42, .7, .5), (6.98, .42, .4, .6, .5))}   # x, y, mouth of the vase, reach, how much smaller
f = f'src/art/cafes/{sys.argv[1]}/room.json'; R = json.load(open(f)); n = 0
for x0, y0, z0, reach, k in POTS[sys.argv[1]]:
    b = (x0, z0, -y0)
    for s in R['sprigs']:
        if math.hypot(s[1] - b[0], s[3] - b[2]) < reach and z0 - .1 < s[2] < z0 + 1.7:
            for i in range(3): s[1 + i] = round(b[i] + (s[1 + i] - b[i]) * k, 3)
            s[7] = round(s[7] * k, 3); n += 1
if sys.argv[1] == 'buna':   # fewer, larger twigs on the coffee bushes in the garden
    c = R['kinds'].index('coffee'); i = 0; keep = []
    for s in R['sprigs']:
        if s[0] == c and s[1] > 9 and s[7] > .3:
            i += 1
            if i % 5 > 1: continue
            s[7] = round(s[7] * 1.55, 3)
        keep.append(s)
    R['sprigs'] = keep
json.dump(R, open(f, 'w'), separators=(',', ':')); print(n)
