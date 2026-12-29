"""python inked.py <paintings folder> > jobs.json: goes over the painted leaves, flowers and window views with the pen of the exterior paintings.
Run after sprigs.py and view.py; needs <café>_style.png from rooms.py. Then: sprigs.py <paintings> <art> leaf=ink_leaf:1:.26 fern=ink_fern:1:.36 ivy=ink_ivy:1:.32 geranium=ink_geranium:1:.3 peony=ink_peony:1:.22 rose=ink_rose:1:.24 white=ink_white:1:.24 lilac=ink_lilac:1:.24 blossom=ink_blossom:1:.22 bamboo=ink_bamboo:1:.3 maple=ink_maple:1:.36 moss=ink_moss:1:.36 and view.py for ink_view_<café>."""
import json, os, sys
from PIL import Image
OUT = sys.argv[1]; ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../src/art/cafes'); J = []
HAND = "as a storybook illustration in pen, ink and watercolour, in exactly the drawing style of image 2: confident thin dark sepia-black ink outlines, fine pen veins and folds, rich saturated transparent watercolour, pigment pooling at the edges, painted shadow side, slightly wobbly hand-drawn edges. "
S = json.load(open(f'{ART}/sprigs.json')); sheet = Image.open(f'{ART}/sprigs.webp').convert('RGBA')
NAMES = dict(leaf='sprig of broad green leaves', fern='green fern fronds', ivy='sprig of green ivy', geranium='red geranium flower', peony='pink peony flower', rose='pale pink rose', white='small white daisy with a muted yellow centre', lilac='soft purple lilac flower', blossom='twig of pale pink cherry blossom', bamboo='sprig of slender bamboo leaves', maple='sprig of maple leaves in green and burnt orange', moss='tuft of green grass')
for i, k in enumerate(S['kinds']):
    c = sheet.crop((i % 4 * 512, i // 4 * 512, i % 4 * 512 + 512, i // 4 * 512 + 512)); b = Image.new('RGBA', (608, 608), 'white'); b.alpha_composite(c, (48, 48)); b.convert('RGB').save(f'{OUT}/pre_{k}.png')
    J.append(dict(name=f'ink_{k}', prompt=f"Redraw image 1, a {NAMES[k]}, {HAND}Keep its shape, pose, size and place exactly as in image 1, on a pure plain white background. No frame, no shadow, no text, nothing else.", refs=[f'{OUT}/pre_{k}.png', f'{OUT}/lilas_style.png'], refpx=[608, 320], w=768, h=768, seed=3))
for n, what in (('lilas', 'a sunny Paris street of cream stone houses, soft hazy light'), ('komorebi', 'a Japanese garden with a tiled garden wall, bamboo, maple and misty green hills, soft hazy light'), ('rain', 'a rainy Edinburgh street of grey stone houses with golden lit shop windows and street lamps, wet reflections, mist')):
    v = Image.open(f'{ART}/{n}/view.webp').convert('RGB'); v.save(f'{OUT}/pre_view_{n}.png'); w = 1664; h = round(w * v.height / v.width / 16) * 16
    J.append(dict(name=f'ink_view_{n}', prompt=f"Redraw image 1, {what}, {HAND}Lighter and calmer than image 2, paler with distance. Keep the composition of image 1 exactly. The painting fills the whole picture right to every edge, with no white border. No people, no text.", refs=[f'{OUT}/pre_view_{n}.png', f'{OUT}/{n}_style.png'], refpx=[960, 320], w=w, h=h, seed=3))
json.dump(J, sys.stdout)
