"""python stand_jobs.py <café> <work folder> <paintings folder> [rest [names...]] > jobs.json
The view all round from the entrance and from every seat (make.py stand), each painted in the hand of the café's own exterior.
The first painting is made straight from the exterior; the rest take their colours from it, so that they join up."""
import json, os, sys
from PIL import Image
from stand_say import SAY
NAME, W, OUT = sys.argv[1:4]; HERE = os.path.dirname(os.path.abspath(__file__)); views = json.load(open(f'{W}/stand/views.json'))
CAFE = dict(komorebi=dict(art='kyoto', crop=(.16, .448, .9, .872), inside='The inside of the wooden Japanese café in image 2: ',
    look='weathered dark brown timber posts and beams with visible grain, warm pale cream plaster walls and ceiling, paper screens glowing soft gold, red bench, brown wooden tables, chairs and tea counter, honey-brown plank floor with long cool shadows. ',
    plain='The tea counter, its cupboard doors and the shelves are plain brown wood; the low platform is pale straw-green matting. ', bench=('s11', 's12', 's13', 's14', 's21', 's22', 's32', 's33'), wood=(690, 130, 990, 500), ground=(180, 960, 560, 1200),
    up=' We look up at the ceiling: pale cream panels between dark brown beams.', down=' We look down at the furniture and the honey-brown plank floor.',
    # nearly empty views, where the painter would otherwise make something up
    bare=dict(s06='Seen from above: a wide empty floor of honey-brown wooden boards with long soft shadows fills the left half and the bottom. At the top a brown table with chairs, on the right a dark wooden tea counter with round stools. No doors, no windows and no lamps.',
              s26='Seen from above: a wide brown table with a book, a cup and a teapot, brown chairs and round stools around it, on a wide floor of honey-brown wooden boards with long soft shadows. No doors, no screens and no lamps.',
              s02='A very close view of a bare cream plaster wall with two short dark wooden shelves on the left, a blue-grey teapot standing on the lower one, and one plain dark brown timber post.',
              s42='A bare cream plaster wall seen from close by, and along the right edge a paper screen with thin dark timber bars.',
              s43='A wide bare cream plaster wall fills the right half. On the left a dark timber post and railing, a strip of green grass, and one blue-grey flower pot on brown floor boards.'),
    garden='The wooden veranda and garden of the Japanese café: weathered dark brown timber posts and railing, honey-brown floor boards with long cool shadows, soft mossy green grass, green bamboo stems, grey stone lantern, pale cream plaster and paper screens. ', outdoors=4), **SAY)[NAME]
e = Image.open(f"{HERE}/../../src/art/{CAFE['art']}-{CAFE.get('size', 1000)}.webp").convert('RGBA'); e = Image.alpha_composite(Image.new('RGBA', e.size, 'white'), e).convert('RGB'); STYLE = f'{OUT}/{NAME}_s_style.png'; e.crop([int(e.size[i % 2] * v) for i, v in enumerate(CAFE['crop'])]).save(STYLE)
HAND = 'thin crisp black ink pen outlines, fine pen lines for wood grain and joints, transparent granulating watercolour washes on textured paper, pigment pooling at the edges, cool violet-grey shadows, soft warm golden light. '
if 'light' in CAFE: HAND = HAND.replace('cool violet-grey shadows, soft warm golden light', CAFE['light'])     # its own shadows and light, where the usual ones wash the colour out
KEEP = 'Keep the composition of image 1 exactly: every wall, door, window, table, chair, shelf, lamp, book and pot stays in exactly the same place with the same shape, size and perspective. Paint only what is in image 1, add nothing. The painting fills the whole picture right to every edge, with no white border and no torn paper edge. Where image 1 is plain white outside the windows and doors, leave blank white paper. No people, no text.'
P = 'Repaint image 1 as an illustration by the same artist as image 2, in exactly the same pen, ink and watercolour technique, line weight, paper texture and colour palette as image 2: '
first = f'{NAME}_s00'; SW = f'{OUT}/{NAME}_s_swatch.png'; rest = len(sys.argv) > 4; AGAIN = len(sys.argv) > 5   # painted again: from the exterior itself, with every colour spelled out
if rest: HAND = HAND.replace(', as on the front of the house in image 2', '')
SEED = int(os.environ.get('SEED', 5)); J = []
if rest and 'views' not in CAFE:   # pieces of the first painting, shuffled so that its furniture is not copied too
    im = Image.open(f'{OUT}/{first}.png').convert('RGB'); im = im.crop((60, 50, im.width - 60, im.height - 50)); w, h = im.size; s = h // 3; sheet = Image.new('RGB', (5 * s, 3 * s)); spots = [(int(i / 4 * (w - s)), int(j / 2 * (h - s))) for j in range(3) for i in range(5)]
    for n in range(15): x, y = spots[(n * 7) % 15]; sheet.paste(im.crop((x, y, x + s, y + s)).rotate(90 * (n % 4)), (n % 5 * s, n // 5 * s))
    sheet.save(SW)
for v in views:
    n = f"s{v['stand']}{v['k']}"; name = f'{NAME}_{n}'; out = v['stand'] == CAFE['outdoors']
    if (name == first) == rest or (len(sys.argv) > 5 and n not in sys.argv[5:]): continue
    if 'views' in CAFE:
        ref, px = (STYLE, 560) if not rest else (f"{OUT}/{NAME}_s_{'ground' if out else 'wood'}.png", 320)
        if rest: (e.crop(CAFE['ground']) if out else Image.open(f'{OUT}/{first}.png').convert('RGB').crop(CAFE['wood'])).save(ref)
        if n in CAFE.get('plain_ground', {}): f, box = CAFE['plain_ground'][n]; ref = f'{OUT}/{NAME}_s_plain.png'; px = 256; Image.open(f'{OUT}/{NAME}_{f}.png').convert('RGB').crop(box).save(ref)   # a bare bit of floor from a painting that is done
        p = P + HAND + CAFE['first'] + KEEP if not rest else P.replace('as an illustration by the same artist as image 2, in exactly the same', 'as an ink and watercolour illustration, with the').replace('as image 2: ', 'of the small sample in image 2: ') + (HAND.replace(CAFE.get('light', '-').replace(', as on the front of the house in image 2', ''), CAFE['light_out'] if out and 'light_out' in CAFE else CAFE['light_in']['say'].replace(', as behind the arches in image 2', '')) if (out and 'light_out' in CAFE) or n in CAFE.get('light_in', {}).get('views', ()) else HAND) + ('' if n in CAFE.get('alone', ()) else CAFE['kind']) + CAFE['views'][n] + ' ' + (KEEP.replace('every wall, door, window, table, chair, shelf, lamp, book and pot', 'everything') if n in CAFE.get('alone', ()) else KEEP) + ' Image 2 is only a sample of paint: copy nothing from it.'
        if n in CAFE.get('strip', {}) and CAFE['strip'][n]: p = 'Repaint image 1 as an ink and watercolour drawing of a stone pavement seen from above, with the paint and paper of the small sample in image 2: thin crisp black ink lines between the slabs, transparent granulating watercolour washes. ' + CAFE['views'][n] + ' Every slab keeps its place and shape. The slabs run right up to the top edge, and the blank parts of image 1 stay blank white paper.'   # not a word about cafés or furniture
        photo, top = f'{W}/stand/{n}.png', CAFE.get('strip', {}).get(n, 0)
        if top: Image.open(photo).convert('RGB').crop((0, top, *v['size'])).save(f'{OUT}/{name}_strip.png'); photo = f'{OUT}/{name}_strip.png'
        J.append(dict(name=name, prompt=p, refs=[photo, ref], refpx=[960, px], w=v['size'][0], h=v['size'][1] - top, seed=SEED)); continue
    p = P + HAND + (CAFE['garden'] if out else CAFE['inside'] + CAFE['look']) + KEEP
    if rest: p = p.replace('The inside of the wooden Japanese café in image 2', 'The inside of a wooden Japanese café') + ' Image 2 is only a sheet of colour and brushwork samples: copy no object from it.'
    ref, px = (SW, 480) if rest else (STYLE, 560)
    if AGAIN:   # with so little in view the painter copies whatever picture it is shown, so it only gets a scrap of the same materials
        part, src = (CAFE['ground'], e) if out else (CAFE['wood'], Image.open(f'{OUT}/{first}.png').convert('RGB')); ref = f"{OUT}/{NAME}_s_{'ground' if out else 'wood'}.png"; px = 320; src.crop(part).save(ref)
        p = P.replace('as an illustration by the same artist as image 2, in exactly the same', 'as an ink and watercolour illustration, with the').replace('as image 2: ', 'of the small sample in image 2: ') + HAND + (CAFE['garden'] if out else 'The inside of a wooden Japanese café: ' + (CAFE['look'] if n in CAFE['bench'] else CAFE['look'].replace(' red bench,', '')) + CAFE['plain']) + KEEP + ' Image 2 is only a sample of paint: copy nothing from it.'
    if v['k'] > 4: p += CAFE['up' if v['k'] == 5 else 'down']
    if n in CAFE['bare']: p = P.replace('as an illustration by the same artist as image 2, in exactly the same', 'as an ink and watercolour illustration, with the').replace('as image 2: ', 'of the small sample in image 2: ') + HAND + CAFE['bare'][n] + ' Nothing else at all is in the picture: large plain areas stay empty, with only soft uneven washes. ' + KEEP + ' Image 2 is only a sample of paint: copy nothing from it.'
    J.append(dict(name=name, prompt=p, refs=[f'{W}/stand/{n}.png', ref], refpx=[960, px], w=v['size'][0], h=v['size'][1], seed=SEED))
json.dump(J, sys.stdout)
