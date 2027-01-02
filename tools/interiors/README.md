# Café interiors

Each café in Nook that can be entered is a real 3D room whose surfaces carry a watercolour painting.

1. **Model** (`<café>.py`, built from the joinery in `kit.py`). Runs inside Blender. `SEATS`, `ARRIVE` and the lamps, window panes and leaves are part of the layout, so the page never repeats them.
2. **Photograph and light** (`make.py`, started by `blend.sh`). `peek` gives quick small pictures to check a layout; `build guide bake` does the real thing.
3. **Paint** (`rooms.py` lists the pictures). A local image model repaints each photograph in ink and watercolour, taking its style from the reference picture. The first painting sets the colours for the rest.
4. **Lay the paint back on the room** (`depth.py`, `project.py`). Each spot takes its colour from the paintings that see it best; paint that does not agree with the model is ignored, and hidden spots take baked light in the paint's colours.
5. **Pack** (`export.py`) into `src/art/cafes/<café>`. `view.py` trims the view outside the windows; `plants.py` and `sprigs.py` make the shared sheet of leaves.

`cafe.sh <café> <work folder> <style folder> <painter folder>` runs steps 2 to 4.

To open another café: write its layout, add its look to `rooms.py`, run the steps, then add one entry to `src/site/data/interiors.js`. Its name, city and words come from `src/site/data/cafes.js`.

## The look: same hand as the exteriors
- `rooms.py` paints every view in pen, ink and watercolour, using a piece of the café's own exterior painting (`src/art/<city>-1000.webp`) as the style to follow.
- `repack.py` (once, after `make.py`) shares out the texture so that lawns and outward faces do not eat the sharpness of what is beside a seat. Running it twice is wrong; keep a copy of `shell.npz` and the `shell_*.png` bakes.
- `project.py` first slides each painting back under the shapes it was painted from (`settle`), otherwise edges look doubled.
- `inked.py` goes over the plants and window views with the same pen.
- In the browser, `src/site/interiors/ink.js` draws the outlines and the soft shade live from depth. `pen: { line, shade, deep, rich }` in `data/interiors.js` can change them for one café; `fire` places a painted fire.
- `dusk` bakes in the layout of `room.blend`, so bake it before `repack.py`, never after.

## The café from its street
- `<café>_out.py` is a second scene: the shopfront, its pavement and trees. Same steps, packed into `src/art/cafes/<café>-out`. It joins the café through `outside: { … }` in `data/interiors.js`; if it cannot load, the visitor simply arrives indoors.
- `ARRIVE` is where you stand in the street; `DOOR` is where the walk in ends. `fall` is what comes down (`petals` or `rain`), `turn` and `up` how far one may look round.
- Lettering (`letters()` in `kit.py`) is real geometry with its own flat colour, so signs stay readable; the painter cannot spell.
- `rooms.py` paints Rain & Pages and both streets in the warmer, softly shaded look (`WARM`). Komorebi's room keeps its soft watercolour: almost no drawn line, with the richer light added in the browser (`pen.shade`, `pen.tone`). Do not give it heavy outlines.
- `hangings` puts a flat painted cloth or scroll into a finished room without baking it again.
- Look at every painting before `project.py`: the painter now and then invents furniture or makes a collage. Move a bad one out of the painter's `out` folder (it skips pictures that exist) and paint it again with another seed.

## The drawing seen from where it was drawn (Komorebi; the way to do the other cafés)
Laying many paintings on a room and averaging them blurs the pen and muddies the washes, and live outlines on top make it look like another world. So:
- `make.py stand` photographs the room all round from the entrance and every seat; `stand_jobs.py` has each one painted in the hand of the café's own exterior; `stand.py` joins them into `stand-<n>.webp`, one picture all the way round each place.
- In the browser `src/site/interiors/stand.js` throws that picture from the seat on to the real 3D room, so the drawing is seen as it was made. The room's own texture (`project.py`, which uses the same paintings when there is a `stand` folder) only shows on the way between seats and where the painter could not see.
- Switch it on with `stands: true` and `pen: { line: 0 }`: every line is in the painting.
- Name views after `rest` in `stand_jobs.py` to paint them again from a scrap of material only; nearly empty views need a line in `bare`, or the painter invents things. `SEED` tries another hand; keep the one that `straight()` scores best.
- For a new café, write what is in every view in `stand_say.py`: told outright, the painter invents far less. Views that are mostly sky go in `strip` (only the lower part is painted, the rest stays blank). Check every painting against its photograph for extra cats, frames and wrong colours before joining.

## Casa del Limone, Thalassa and Hlýja

- Made entirely with the drawing seen from where it was drawn: `make.py build`, `peek` until the layout is right, `scout` (every seat's views, small, on the processor, to write `stand_say.py` by), then `bake stand`, `repack.py <work> shell` once, `depth.py <work>/stand`, `stand_jobs.py`, `stand.py`, `project.py`, `export.py`. No `guide` pictures are needed.
- Their exteriors are only as large as `-1500` for two of them: `size` in `stand_say.py` picks the file.
- `plants_two.py` paints their plants and window views. `sprigs.py` cuts the plants out into a sheet of their own, and `join_sprigs.py` puts them together with the older leaves as `sprigs-travel`. Never write over `sprigs`: the first three cafés use it.
- Say the colour of the walls in every view where they show. Left out, the painter leaves them white.
- Always build again before `bake` after changing a model or `make.py`: the texture layout changes with it, and `repack.py`, the photographs and the paintings have to follow. Leaves can be changed on their own in `export.py`.
- `tone.py` turns a colour that came out wrong towards the exterior (Thalassa's blue); `snowy.py` lays snow on the leaves for outdoors at Hlýja.
- `snow` and `aurora` in `src/site/data/interiors.js` are Hlýja's weather. The snow keeps out of the house by its floor plan.

## Mưa Nhỏ, Gulab and Hoshino

- Made in the same way as the three above: `mua.py`, `gulab.py`, `hoshino.py`, with their arches, lattices, lanterns, coffee filters and the cat at the end of `kit.py`.
- `plants_three.py` paints their plants and streets; the cut-out leaves are the sheet `sprigs-asia`.
- In their exteriors the café stands on a corner, its door on the left face and its window on the right. In the rooms that is the door to the south and the window to the east, so that the two agree.
- Give `patches()` `tight=True` wherever a wall has windows, or a stone may hang into the opening.
- `fall: 'rain'` with `dry` in `src/site/data/interiors.js` is the rain in the street at Mưa Nhỏ. `dry` takes in the awning as well as the house.
- Paintings of a dark or strongly coloured room are matched in brightness by multiplying only (`stand.py`, the list with `hoshino` and `mua`): lifting the shadows stains beams and floors teal.
- A wide road outside comes back blank from the painter. `ROAD` in `export.py` leaves it out, and `fold` in `interiors.js` lets the painted street carry on down to the kerb.

## El Último Tango, La Jacaranda and Riad Nour

- Made in the same way: `tango.py`, `jacaranda.py`, `riad.py`, with their chandeliers, painted tiles, grilles, paper flags, scalloped arches, star tiles and fountain at the end of `kit.py`.
- `plants_four.py` paints their plants and views; the cut-out leaves are the sheet `sprigs-south`.
- All three are in the multiply-only list in `stand.py`.
- `light_in` in `stand_say.py` gives some views another wall colour (the ochre rooms round the pink courtyard of the riad). A wall that differs from what `light` says comes out in the wrong colour otherwise.
- `wood` in `stand_say.py` is the scrap of the first painting that the others take their colours from. Keep it to wall and tile: lamps and pictures in it get copied.
- `fall: 'petals'` in `interiors.js` is the jacaranda blossom in the street at La Jacaranda.
- The riad has no roof over the courtyard, so its `view` is what shows above the walls.

## The Last Page, Protea and Cedar & Salt

- Made in the same way: `lastpage.py`, `protea.py`, `cedar.py`, with their bricks, cedar boards, thatch, timber frames, parasols, sofas and lanterns at the end of `kit.py`.
- `plants_five.py` paints their plants and views; the cut-out leaves are the sheet `sprigs-north`.
- The Last Page and Cedar & Salt are in the multiply-only list in `stand.py`. Protea is a pale room and is not.
- Protea has two steps of its own: `warm.py` before `stand.py`, and `bouquets.py protea` after `export.py` (the other two have `bouquets.py cedar` and `bouquets.py lastpage`).
- Cedar & Salt's fire moves. The modelled flames are left out by `HEARTH` in `export.py`, and `fire` in `interiors.js` says where the painted ones burn.
- `horizon` in `interiors.js` is the height of the far shore or vanishing point in the painted view, counted from the bottom edge.

## Buna Bet, Mar de Flores and Salt Light

- Made in the same way: `buna.py`, `flores.py`, `salt.py`, with their jebena, basket tables, woven cloths, painted bands, acacia, fruit baskets, ceiling fan, surfboard, white railing and iron lace at the end of `kit.py`.
- Buna Bet is round: sixteen walls in a ring. `side(i)` stands you in front of wall `i`, counted anticlockwise from the door, and everything on a wall is placed from there.
- `plants_six.py` paints their plants and views; the cut-out leaves are the sheet `sprigs-sun`.
- Buna Bet and Mar de Flores are in the multiply-only list in `stand.py`. Salt Light is a pale room and is not. It has `harbour.py` before `stand.py`: it learns each thing's colour from the first views, brings the paler views to it, and keeps the deck railings white.
- Mar de Flores has a step of its own before `stand.py`: `coral.py` brings all its paintings to one turquoise and takes the violet out of the shadows. After `export.py`, run `bouquets.py flores`. Its street carries on below the painted view as flat paving: `ground.webp` in its art folder, switched on by `ground` (its width in metres) in `interiors.js`.
- `alone` in `stand_say.py` lists open-air views with no building in them. For those the painter is not told that it is a café at all: one word about a house and he builds one in the meadow.
- A café's model must not use the name `DOOR` for anything but the end of the walk in from the street.
- Salt Light looks at the harbour on two sides, so its `view` is centred on the south-east corner and reaches further round.

## Little Lane and Alpenglow

- Made in the same way: `lane.py`, `alpen.py`, with `plants_seven.py` for their two window views (the leaves are the sheet `sprigs-north`). Both are in the multiply-only list in `stand.py`.
- Little Lane needs `bouquets.py lane` after `export.py`. Its paving outside is `ground.webp`, like the street of Mar de Flores. Keep that picture low in contrast and colour: seen from low down, blue blotches look like water.
- Alpenglow has two fires, so `fire` in `interiors.js` is a list of lists. The modelled flames in the hearth are taken out in `export.py` (`HEARTH`); the page draws its own.
- `view` in `interiors.js` is [centre, reach] in degrees, and the painting is mirrored beyond it. Turn the centre so that the mirror line is not in sight from an outdoor seat.
