# Café interiors

Each café in Nook that can be entered is a real 3D room whose surfaces carry a watercolour painting.

1. **Model** (`<café>.py`, built from the joinery in `kit.py`). Runs inside Blender. `SEATS`, `ARRIVE` and the lamps, window panes and leaves are part of the layout, so the page never repeats them.
2. **Photograph and light** (`make.py`, started by `blend.sh`). `peek` gives quick small pictures to check a layout; `build guide bake` does the real thing.
3. **Paint** (`rooms.py` lists the pictures). A local image model repaints each photograph in ink and watercolour, taking its style from the reference picture. The first painting sets the colours for the rest.
4. **Lay the paint back on the room** (`depth.py`, `project.py`). Each spot takes its colour from the paintings that see it best; paint that does not agree with the model is ignored, and hidden spots take baked light in the paint's colours.
5. **Pack** (`export.py`) into `src/art/cafes/<café>`. `view.py` trims the view outside the windows; `plants.py` and `sprigs.py` make the shared sheet of leaves.

`cafe.sh <café> <work folder> <style folder> <painter folder>` runs steps 2 to 4.

To open another café: write its layout, add its look to `rooms.py`, run the steps, then add one entry to `src/site/data/interiors.js`. Its name, city and words come from `src/site/data/cafes.js`.
