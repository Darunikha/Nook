"""jobs that paint every guide photograph of a café: python rooms.py <café> <work folder> <style folder> <paintings folder> > jobs.json"""
import json, os, sys
from PIL import Image
NAME, W, R, OUT = sys.argv[1:5]; views = json.load(open(f'{W}/views.json'))
# each room is painted in the hand of its own exterior: a piece of that painting, cut from inside its paper edge, is the style to follow
LOOK = dict(lilas=('paris', (.24, .6, .8, .82), "warm cream plaster walls and ceiling, deep muted sage-teal green woodwork, rich warm brown wooden bar and shelves, honey bentwood chairs, warm cream stone floor with soft grey-brown shadows, romantic late afternoon sunlight"),
            komorebi=('kyoto', (.2, .5, .8, .8), "dark reddish-brown timber posts and beams with visible grain, warm cream paper screens, deep red bench, dark wooden tables and chairs, honey-brown plank floor with long soft shadows, gentle daylight"),
            rain=('edinburgh', (.24, .36, .72, .8), "dark walnut brown bookcases full of muted coloured books, warm brown plank floor, brown-grey stone, warm golden lamplight pooling against deep brown shadows, muted earthy colours, cool blue rain light only at the window, no purple"))[NAME]
_e = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'../../src/art/{LOOK[0]}-1000.webp')).convert('RGBA'); _e = Image.alpha_composite(Image.new('RGBA', _e.size, 'white'), _e).convert('RGB'); STYLE = f'{OUT}/{NAME}_style.png'; _e.crop([int(_e.size[i % 2] * v) for i, v in enumerate(LOOK[1])]).save(STYLE)
KEEP = "Keep the composition of image 1 exactly: every wall, door, window, table, chair, shelf, lamp, book and pot stays in exactly the same place with the same shape, size and perspective. Paint only what is in image 1, add nothing. The painting fills the whole picture right to every edge, with no white border. No people, no text."
HAND = "confident dark sepia-black ink outlines of varying thickness around every object, fine pen lines for wood grain, joints and texture, rich saturated transparent watercolour washes, pigment pooling at the edges, deep soft painted shadows under and behind furniture, strong contrast between light and shade, slightly wobbly hand-drawn edges. "
P = "Repaint image 1 as a storybook illustration in pen, ink and watercolour, in exactly the drawing style of image 2: " + HAND + LOOK[2] + ". " + KEEP
first = f'{NAME}_stuff0'; J = [dict(name=first, prompt=P, refs=[f'{W}/guide/stuff0.png', STYLE], refpx=[960, 416], w=1248, h=832, seed=5)]
# the first painting sets the colours for the rest; cut up and shuffled, so that its furniture is not copied too
SW = f'{OUT}/{NAME}_swatch.png'
if len(sys.argv) > 5:
    im = Image.open(f'{OUT}/{first}.png'); im = im.crop((50, 50, im.width - 50, im.height - 50)); w, h = im.size; k = 6; s = min(w, h) // 4; sheet = Image.new('RGB', (k * s, 4 * s)); order = [(a * 7 + b * 5) % 24 for b in range(4) for a in range(k)]; spots = [(int((c % 6) / 5 * (w - s)), int((c // 6) / 3 * (h - s))) for c in range(24)]
    seen = sorted(range(24), key=lambda c: (c * 11) % 24)
    for n, c in enumerate(seen): sheet.paste(im.crop((*spots[c], spots[c][0] + s, spots[c][1] + s)).rotate(90 * (n % 4)), (n % k * s, n // k * s))
    sheet.save(SW)
P2 = P.replace('of image 2:', 'of the sample patches in image 2:') + ' Image 2 is only a sheet of colour and brushwork samples: copy no object from it. Where image 1 is plain white outside the windows and doors, leave blank white paper.'
for i in range(len(views)):
    for L in ('stuff', 'shell') if i < 4 else ('stuff',):   # the bare room is only needed where furniture hides it, so four wide views do
        n = f'{NAME}_{L}{i}'
        if n != first: J.append(dict(name=n, prompt=P2, refs=[f'{W}/guide/{L}{i}.png', SW], refpx=[960, 416], w=1248, h=832, seed=5))
# close to a table the bench's red tends to run into the wood
if NAME == 'komorebi':
    for j in J:
        if j['name'][-6:] in ('stuff5', 'stuff6'): j['prompt'] = j['prompt'].replace('deep red bench, dark wooden tables and chairs', 'every table top, counter and shelf in dark walnut brown wood with fine painted grain, no red wood, dark wooden chairs')
        if j['name'].endswith('stuff6'): j['prompt'] = j['prompt'].replace('no red wood, dark wooden chairs', 'no red wood; an empty counter top with only two cups, a small board and a vase, and no chair or stool in sight'); j['seed'] = 9
# where a view is mostly garden it takes its colours from the painted garden instead
GARDEN = dict(komorebi={7: 1, 8: 1}).get(NAME, {})
for j in J[1:]:
    i = int(''.join(c for c in j['name'] if c.isdigit()))
    if i in GARDEN and 'stuff' in j['name']: j['refs'][1] = f'{OUT}/view_kyoto{GARDEN[i]}.png'; j['prompt'] = 'Repaint image 1 as a storybook illustration in pen, ink and watercolour with the colours of image 2: ' + HAND + 'A Japanese wooden veranda looking on to a garden of soft mossy green grass, green bamboo stems and a grey stone lantern; dark reddish-brown timber, honey-brown plank floor, dark low table, soft daylight. The ground of the garden is green moss. The white sky stays blank white paper. ' + KEEP
json.dump(J if len(sys.argv) > 5 else J[:1], sys.stdout)
