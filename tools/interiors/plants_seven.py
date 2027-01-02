"""jobs for the window views of Little Lane and Alpenglow: python plants_seven.py <paintings folder> > jobs.json"""
import json, os, sys
from PIL import Image
OUT = sys.argv[1]; ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../src/art'); J = []
def piece(name, art, box):
    e = Image.open(f'{ART}/{art}.webp').convert('RGBA'); e = Image.alpha_composite(Image.new('RGBA', e.size, 'white'), e).convert('RGB'); f = f'{OUT}/{name}.png'; e.crop([int(e.size[i % 2] * v) for i, v in enumerate(box)]).save(f); return f
HAND = 'thin crisp black ink pen outlines, transparent granulating watercolour washes, pigment pooling at the edges, painted shadow side'
V = 'A very wide panorama drawn in exactly the pen, ink and watercolour technique, line weight, paper and colours of image 1: ' + HAND + '. {} The painting fills the whole picture right to every edge, with no white border. No people, no text, no lettering, no signs, no window frame.'
EYE = ' Seen from eye level, the horizon perfectly level across the middle of the picture. Softer and paler with distance.'
for n, art, box, what in (('melbourne', 'melbourne-1000', (.08, .1, .95, .92), 'The opposite side of a narrow old laneway in Melbourne: a long row of two-storey red and brown brick warehouses with arched iron windows, dark teal and bottle-green wooden shopfronts with glowing warm windows, striped awnings, one pale plaster wall painted with a large mural of pink and orange flowers, leaves and birds, black drainpipes, hanging ferns, potted plants and wooden crates along the walls, strings of small warm light bulbs crossing above, grey-blue bluestone cobbles in front, a soft pale blue and peach sky above the roofs.' + EYE.replace('eye level', 'eye level standing in the lane')),
                          ('queenstown', 'queenstown-1500', (.58, .1, .94, .78), 'The view across Lake Wakatipu in Queenstown at last light: calm turquoise water with soft white glints filling the lower third, a long range of jagged snowy mountains glowing pink and lilac with violet shadows, dark blue-green forested slopes running down to the far shore, a pink and peach sky with soft clouds, a few golden grasses and purple lupins along the near shore at the very bottom. No building, no deck, no boat.' + EYE)):
    ref = piece(f'sv_ref_{n}', art, box); J.extend(dict(name=f'sv_view_{n}{k}', prompt=V.format(what), refs=[ref], refpx=560, w=1792, h=768, seed=k) for k in (1, 2, 3))
json.dump(J, sys.stdout)
