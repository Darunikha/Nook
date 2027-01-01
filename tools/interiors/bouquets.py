"""python tools/interiors/bouquets.py <art folder> (from the project folder), once after export.py: makes some table bouquets smaller, so that they do not hide the mountain or the fire."""
import json, math, sys
POTS = {'protea': ((6.88, 1.32, .93, .5, .5), (3.82, 2.6, .96, .55, .72), (10.03, 3.3, .95, .5, .66)), 'cedar': ((4.86, 2.75, .95, .5, .55),)}   # x, y, mouth of the vase, reach, how much smaller
f = f'src/art/cafes/{sys.argv[1]}/room.json'; R = json.load(open(f)); n = 0
for x0, y0, z0, reach, k in POTS[sys.argv[1]]:
    b = (x0, z0, -y0)
    for s in R['sprigs']:
        if math.hypot(s[1] - b[0], s[3] - b[2]) < reach and .7 < s[2] < 1.75:
            for i in range(3): s[1 + i] = round(b[i] + (s[1 + i] - b[i]) * k, 3)
            s[7] = round(s[7] * k, 3); n += 1
json.dump(R, open(f, 'w'), separators=(',', ':')); print(n)
