"""jobs that paint every guide photograph of a café: python rooms.py <café> <work folder> <style folder> <paintings folder> > jobs.json"""
import json, os, sys
from PIL import Image
NAME, W, R, OUT = sys.argv[1:5]; views = json.load(open(f'{W}/views.json'))
# each room is painted in the hand of its own exterior: a piece of that painting, cut from inside its paper edge, is the style to follow
# the two cafés repainted in the warm, softly shaded manner of the reference pictures in style/
WARM = dict(komorebi=('komorebi_in', "warm reddish-brown timber posts, beams and shelves with fine grain, cream plaster and glowing paper screens, muted rose-red bench and seat pads, honey-brown wooden tables, golden paper lanterns, soft pink cherry blossom light"),
            komorebi_out=('komorebi_out', "a traditional Kyoto timber café at golden hour: warm reddish-brown wood, slate blue-grey clay roof tiles, cream plaster, rose-red cloth curtain, golden light glowing through every window and paper lantern, warm pinkish-beige stone paving with soft long shadows, mossy green grass"),
            rain=('rain_in', "rich warm brown wooden bookcases full of muted coloured books, brown plank floor, sage green armchairs, dark green window frames, warm amber lamplight pooling against deep soft brown shadows, ochre plaster; the only cool light is at the window"),
            rain_out=('rain_out', "a dark muted green painted wooden shopfront on an old Edinburgh corner at rainy dusk: green wood with crisp mouldings, warm golden light glowing through every shop window, weathered mauve-grey stone blocks, wet dark paving stones with soft golden reflections, a black iron street lamp"))
LOOK = dict(lilas=('paris', (.24, .6, .8, .82), "warm cream plaster walls and ceiling, deep muted sage-teal green woodwork, rich warm brown wooden bar and shelves, honey bentwood chairs, warm cream stone floor with soft grey-brown shadows, romantic late afternoon sunlight"),
            komorebi=('kyoto', (.2, .5, .8, .8), "dark reddish-brown timber posts and beams with visible grain, warm cream paper screens, deep red bench, dark wooden tables and chairs, honey-brown plank floor with long soft shadows, gentle daylight"),
            rain=('edinburgh', (.24, .36, .72, .8), "dark walnut brown bookcases full of muted coloured books, warm brown plank floor, brown-grey stone, warm golden lamplight pooling against deep brown shadows, muted earthy colours, cool blue rain light only at the window, no purple")).get(NAME)
if NAME not in WARM: _e = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'../../src/art/{LOOK[0]}-1000.webp')).convert('RGBA'); _e = Image.alpha_composite(Image.new('RGBA', _e.size, 'white'), _e).convert('RGB'); STYLE = f'{OUT}/{NAME}_style.png'; _e.crop([int(_e.size[i % 2] * v) for i, v in enumerate(LOOK[1])]).save(STYLE)
if NAME in WARM: STYLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), f'style/{WARM[NAME][0]}.webp')
KEEP = "Keep the composition of image 1 exactly: every wall, door, window, table, chair, shelf, lamp, book and pot stays in exactly the same place with the same shape, size and perspective. Paint only what is in image 1, add nothing. The painting fills the whole picture right to every edge, with no white border. No people, no text."
HAND = "confident dark sepia-black ink outlines of varying thickness around every object, fine pen lines for wood grain, joints and texture, rich saturated transparent watercolour washes, pigment pooling at the edges, deep soft painted shadows under and behind furniture, strong contrast between light and shade, slightly wobbly hand-drawn edges. "
P = "Repaint image 1 as a storybook illustration in pen, ink and watercolour, in exactly the drawing style of image 2: " + HAND + (LOOK or ("", "", ""))[2] + ". " + KEEP
PX = [960, 416]
if NAME in WARM:
    P = "Repaint image 1 as a finished background painting from a cosy hand-painted animated film, in exactly the painting style of image 2: soft smooth painted shading, rich materials with fine painted texture, delicate thin brown contour lines, glowing golden lamplight, gentle bounce light, deep soft shadows, highly detailed and polished; " + WARM[NAME][1] + ". " + KEEP; PX = [960, 512]
first = f'{NAME}_stuff0'; J = [dict(name=first, prompt=P, refs=[f'{W}/guide/stuff0.png', STYLE], refpx=PX, w=1248, h=832, seed=5)]
# the first painting sets the colours for the rest; cut up and shuffled, so that its furniture is not copied too
SW = f'{OUT}/{NAME}_swatch.png'
if len(sys.argv) > 5:
    im = Image.open(f'{OUT}/{first}.png'); im = im.crop((50, 50, im.width - 50, im.height - 50)); w, h = im.size; k = 6; s = min(w, h) // 4; sheet = Image.new('RGB', (k * s, 4 * s)); order = [(a * 7 + b * 5) % 24 for b in range(4) for a in range(k)]; spots = [(int((c % 6) / 5 * (w - s)), int((c // 6) / 3 * (h - s))) for c in range(24)]
    seen = sorted(range(24), key=lambda c: (c * 11) % 24)
    for n, c in enumerate(seen): sheet.paste(im.crop((*spots[c], spots[c][0] + s, spots[c][1] + s)).rotate(90 * (n % 4)), (n % k * s, n // k * s))
    sheet.save(SW)
P2 = P.replace('of image 2:', 'and colours of the sample patches in image 2:') + ' Image 2 is only a sheet of colour and brushwork samples: copy no object from it. Where image 1 is plain white outside the windows and doors, leave blank white paper.'
for i in range(len(views)):
    for L in ('stuff', 'shell') if i < 4 else ('stuff',):   # the bare room is only needed where furniture hides it, so four wide views do
        n = f'{NAME}_{L}{i}'
        if n != first: J.append(dict(name=n, prompt=P2, refs=[f'{W}/guide/{L}{i}.png', SW], refpx=PX, w=1248, h=832, seed=5))
# close to a table the bench's red tends to run into the wood
if NAME == 'komorebi' and NAME not in WARM:
    for j in J:
        if j['name'][-6:] in ('stuff5', 'stuff6'): j['prompt'] = j['prompt'].replace('deep red bench, dark wooden tables and chairs', 'every table top, counter and shelf in dark walnut brown wood with fine painted grain, no red wood, dark wooden chairs')
        if j['name'].endswith('stuff6'): j['prompt'] = j['prompt'].replace('no red wood, dark wooden chairs', 'no red wood; an empty counter top with only two cups, a small board and a vase, and no chair or stool in sight'); j['seed'] = 9
if NAME in WARM:
    _s = Image.open(STYLE).convert('RGB'); WOOD = f'{OUT}/{NAME}_wood.png'; _s.crop([int(_s.size[i % 2] * v) for i, v in enumerate((.55, 0, .8, .35) if 'komo' in NAME else (.0, 0, .4, .6))]).save(WOOD)
    for j in J[1:]:
        if '_shell' in j['name'] and not NAME.endswith('_out'):   # an empty room: left alone, the painter furnishes it
            j['refs'] = [j['refs'][0], WOOD]; j['seed'] = 9; j['prompt'] = j['prompt'].replace('the sample patches in image 2', 'the woodwork in image 2').replace('Image 2 is only a sheet of colour and brushwork samples: copy no object from it.', 'Take only colour and brushwork from image 2 and copy no object from it.')
            for w in ("muted rose-red bench and seat pads, honey-brown wooden tables, ", "sage green armchairs, "): j['prompt'] = j['prompt'].replace(w, '')
            j['prompt'] += ' The room is empty and unfurnished, with bare clean floor boards and bare clean counter tops: no cushions, no mats, no dark spots on the floor.' + (' The low corner platform has pale straw-green tatami mats; the low wall panelling is warm brown wood.' if NAME == 'komorebi' else '')
        if NAME == 'rain' and j['name'].split('_')[-1] in ('stuff1', 'stuff2', 'stuff5', 'stuff7', 'shell1', 'shell2'):   # towards the hearth: say "window" here and the painter puts one in the chimney
            for a, b in ((', dark green window frames', ''), ('; the only cool light is at the window', '; a chimney breast of warm grey stone blocks from floor to ceiling, with a framed picture hanging on the stone, a dark wooden mantel shelf and an open fireplace with a small burning fire')): j['prompt'] = j['prompt'].replace(a, b)
            j['prompt'] += ' There is no window anywhere in this view, only the stone chimney and its fireplace.'
        if NAME == 'komorebi' and j['name'][-6:] in ('stuff7', 'stuff8'):   # out on the veranda
            j['refs'][1] = STYLE.replace('_in', '_out'); j['refpx'] = [960, 416]; j['prompt'] = P.replace(WARM[NAME][1], 'an open-air wooden veranda beside a Japanese garden at golden hour: fresh mossy green grass, grey stone lantern, grey rocks, pale stepping stones, brown bamboo fence, red paper parasol, reddish-brown timber; the sky is plain blank white') + ' Outdoors under an open sky: no walls, no windows and no lanterns that are not in image 1.'
# where a view is mostly garden it takes its colours from the painted garden instead
GARDEN = dict().get(NAME, {})
for j in J[1:]:
    i = int(''.join(c for c in j['name'] if c.isdigit()))
    if i in GARDEN and 'stuff' in j['name']: j['refs'][1] = f'{OUT}/view_kyoto{GARDEN[i]}.png'; j['prompt'] = 'Repaint image 1 as a storybook illustration in pen, ink and watercolour with the colours of image 2: ' + HAND + 'A Japanese wooden veranda looking on to a garden of soft mossy green grass, green bamboo stems and a grey stone lantern; dark reddish-brown timber, honey-brown plank floor, dark low table, soft daylight. The ground of the garden is green moss. The white sky stays blank white paper. ' + KEEP
J = J if len(sys.argv) > 5 else J[:1]
if len(sys.argv) > 6: J = [j for j in J if j['name'].split('_')[-1] in sys.argv[6:]]   # only these
json.dump(J, sys.stdout)
