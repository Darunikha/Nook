# The street in 3D

These scripts turn `../street-source.png` into the pieces that `src/site/street3d.js` assembles. You only need them if the painting changes. The outlines are hand-fitted to this picture, so a new one needs new coordinates.

1. `pip install onnxruntime "opencv-contrib-python-headless<5" pillow scipy`
2. Download into `models/` (Hugging Face): `onnx-community/depth-anything-v2-small` (`onnx/model.onnx`, in `depth-anything-v2-small/`) and `Xenova/sam-vit-base` (`onnx/vision_encoder.onnx` and `onnx/prompt_encoder_mask_decoder.onnx`, in `sam-vit-base/`).
3. From this folder run `1_depth.py`, `2_segment.py`, `3_layers.py`.

Output: `far`, `walls`, `mid` and `front` in two sizes, and `depth.webp`, a 2 x 2 sheet of relief maps (far, walls / mid, front) where brighter is nearer.
