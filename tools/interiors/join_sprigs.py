"""python join_sprigs.py <out sheet, no extension> <sheet>:kind,kind... <sheet>:kind,...: gathers cells from sheets made by sprigs.py on to a new one. The first of each kind counts."""
import json, sys
from PIL import Image
C = 512; cells = {}
for a in sys.argv[2:]:
    f, ks = a.rsplit(':', 1); im = Image.open(f + '.webp').convert('RGBA'); have = json.load(open(f + '.json'))['kinds']
    for k in ks.split(','): k, _, name = k.partition('='); i = have.index(k); cells.setdefault(name or k, im.crop((i % 4 * C, i // 4 * C, (i % 4 + 1) * C, (i // 4 + 1) * C)))
rows = -(-len(cells) // 4); out = Image.new('RGBA', (4 * C, rows * C))
for i, c in enumerate(cells.values()): out.paste(c, (i % 4 * C, i // 4 * C))
out.save(sys.argv[1] + '.webp', quality=88, method=6, exact=True); json.dump(dict(kinds=list(cells), rows=rows), open(sys.argv[1] + '.json', 'w')); print(list(cells), rows)
