"""jobs: [{name, prompt, refs:[path], w, h, seed}] -> out/<name>.png"""
import json, sys, torch, hashlib, os, time, gc
from PIL import Image
from diffusers import Flux2KleinPipeline, Flux2Transformer2DModel, GGUFQuantizationConfig, AutoencoderKLFlux2
jobs = json.load(open(sys.argv[1], encoding='utf8')); h = lambda p: hashlib.md5(p.encode()).hexdigest()[:12]
tr = Flux2Transformer2DModel.from_single_file('../models/klein-gguf/flux-2-klein-4b-Q6_K.gguf', config='../models/klein', subfolder='transformer', quantization_config=GGUFQuantizationConfig(compute_dtype=torch.bfloat16), torch_dtype=torch.bfloat16)
vae = AutoencoderKLFlux2.from_pretrained('../models/klein/vae', torch_dtype=torch.bfloat16)
pipe = Flux2KleinPipeline.from_pretrained('../models/klein', transformer=tr, vae=vae, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16)
pipe.vae.enable_tiling(); pipe.enable_model_cpu_offload(); pipe.set_progress_bar_config(disable=True)
for j in jobs:
    p = f"out/{j['name']}.png"
    if os.path.exists(p) and not j.get('again'): continue
    t = time.time(); refs = []
    for r in j.get('refs', []):
        im = Image.open(r); 
        if im.mode == 'RGBA': im = Image.alpha_composite(Image.new('RGBA', im.size, 'white'), im)
        im = im.convert('RGB'); s = (j.get('refpx', 640) ** 2 / (im.width * im.height)) ** .5; refs.append(im.resize((round(im.width * s / 16) * 16, round(im.height * s / 16) * 16), Image.LANCZOS))
    im = pipe(image=refs or None, prompt=None, prompt_embeds=torch.load(f"emb/{h(j['prompt'])}.pt").to('cuda', torch.bfloat16), width=j['w'], height=j['h'], num_inference_steps=j.get('steps', 4), generator=torch.Generator('cpu').manual_seed(j['seed'])).images[0]
    im.save(p); print(j['name'], round(time.time() - t), 's', round(torch.cuda.max_memory_allocated() / 1e9, 1), 'GB', flush=True)
