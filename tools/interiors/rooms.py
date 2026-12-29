"""jobs that paint every guide photograph of a café: python rooms.py <café> <work folder> <style folder> <paintings folder> > jobs.json"""
import json, sys
from PIL import Image
NAME, W, R, OUT = sys.argv[1:5]; views = json.load(open(f'{W}/views.json'))
LOOK = dict(lilas=(1, "deep teal blue doors, windows and wall panelling, warm brown wooden bar and shelves with painted grain, honey wood tables and chairs, creamy walls, pale warm stone floor, sunny afternoon light"),
            komorebi=(2, "warm reddish-brown timber posts, beams and window frames, cream paper screens and walls, red bench, dark wooden tables, honey-coloured plank floor with pools of soft daylight"),
            rain=(3, "dark walnut bookcases full of muted coloured books, warm brown plank floor, grey stone, glowing lamplight, deep muted cosy colours, cool rainy blue-grey light at the window"))[NAME]
KEEP = "Keep the composition of image 1 exactly: every wall, door, window, table, chair, shelf, lamp, book and pot stays in exactly the same place with the same shape, size and perspective. Paint only what is in image 1, add nothing. The painting fills the whole picture right to every edge, with no white border. No people, no text."
P = "Repaint image 1 as a hand-painted watercolour illustration with exactly the painting style, colours and brushwork of image 2: rich transparent watercolour washes, soft sepia ink outlines, wet edges, pigment variation, paper grain, painted shadows; " + LOOK[1] + ". " + KEEP
if NAME == 'rain': P = P.replace("with exactly the painting style, colours and brushwork of image 2", "with the colours and mood of image 2")
first = f'{NAME}_stuff0'; J = [dict(name=first, prompt=P, refs=[f'{W}/guide/stuff0.png', f'{R}/ref{LOOK[0]}.png'], refpx=[960, 416], w=1248, h=832, seed=5)]
# the first painting sets the colours for the rest; cut up and shuffled, so that its furniture is not copied too
SW = f'{OUT}/{NAME}_swatch.png'
if len(sys.argv) > 5:
    im = Image.open(f'{OUT}/{first}.png'); w, h = im.size; k = 6; s = min(w, h) // 4; sheet = Image.new('RGB', (k * s, 4 * s)); order = [(a * 7 + b * 5) % 24 for b in range(4) for a in range(k)]; spots = [(int((c % 6) / 5 * (w - s)), int((c // 6) / 3 * (h - s))) for c in range(24)]
    seen = sorted(range(24), key=lambda c: (c * 11) % 24)
    for n, c in enumerate(seen): sheet.paste(im.crop((*spots[c], spots[c][0] + s, spots[c][1] + s)).rotate(90 * (n % 4)), (n % k * s, n // k * s))
    sheet.save(SW)
P2 = P.replace('of image 2:', 'of the sample patches in image 2:').replace('mood of image 2;', 'mood of the sample patches in image 2;') + ' Image 2 is only a sheet of colour and brushwork samples: copy no object from it. Where image 1 is plain white outside the windows and doors, leave blank white paper.'
for i in range(len(views)):
    for L in ('stuff', 'shell') if i < 4 else ('stuff',):   # the bare room is only needed where furniture hides it, so four wide views do
        n = f'{NAME}_{L}{i}'
        if n != first: J.append(dict(name=n, prompt=P2, refs=[f'{W}/guide/{L}{i}.png', SW], refpx=[960, 416], w=1248, h=832, seed=5))
# where a view is mostly garden it takes its colours from the painted garden instead
GARDEN = dict(komorebi={7: 1, 8: 1}).get(NAME, {})
for j in J[1:]:
    i = int(''.join(c for c in j['name'] if c.isdigit()))
    if i in GARDEN and 'stuff' in j['name']: j['refs'][1] = f'{OUT}/view_kyoto{GARDEN[i]}.png'; j['prompt'] = 'Repaint image 1 as a hand-painted watercolour illustration with the brushwork and colours of image 2: a Japanese wooden veranda looking on to a garden of soft mossy green grass, green bamboo stems and a grey stone lantern; warm brown timber, honey plank floor, dark low table, soft daylight. The ground of the garden is green moss. The white sky stays blank white paper. ' + KEEP
json.dump(J if len(sys.argv) > 5 else J[:1], sys.stdout)
