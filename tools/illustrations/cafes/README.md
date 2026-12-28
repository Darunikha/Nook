# How the cafés were painted

The twenty café pictures (`src/art/<name>-*.webp`) and the little buildings on the map (`../world/cafes/*.png`) were painted with FLUX.2 [klein] 4B, an open image model (Apache 2.0), run on this laptop. Nook's home page street was its style guide.

- `prompts.json`: the style, a description of every café and the seeds that were kept (first the postcard, then the miniature). The miniature is painted from the finished postcard, so both show the same building.
- `encode.py`, `paint.py`: read the descriptions, then paint. They expect the model files in `../models`.
- `letter.py`: repaints five signs the model misspelled.
- `export.py`: evens out the paper and saves the web sizes.
- `cut.py`: takes the white paper off the miniatures. `../world/2_scenery.py` then packs them for the map.

These are the working scripts as they were used, a record rather than a one-click tool: file names and paths inside them point at the folder they ran in.
