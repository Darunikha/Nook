"""prompts.json {key: prompt} -> emb/<hash>.pt"""
import json, sys, torch, hashlib, os
from transformers import Qwen3ForCausalLM, AutoTokenizer
from diffusers import Flux2KleinPipeline
jobs = json.load(open(sys.argv[1], encoding='utf8'))
h = lambda p: hashlib.md5(p.encode()).hexdigest()[:12]
todo = {h(j['prompt']): j['prompt'] for j in jobs if not os.path.exists(f"emb/{h(j['prompt'])}.pt")}
if not todo: sys.exit()
te = Qwen3ForCausalLM.from_pretrained('../models/qwen3', device_map={'': 0}, dtype=torch.bfloat16)
pipe = Flux2KleinPipeline.from_pretrained('../models/klein', text_encoder=te, tokenizer=AutoTokenizer.from_pretrained('../models/klein/tokenizer'), transformer=None, vae=None)
with torch.no_grad():
    for k, p in todo.items():
        e, _ = pipe.encode_prompt(prompt=p, device='cuda'); torch.save(e.cpu(), f'emb/{k}.pt'); print(k, tuple(e.shape), flush=True)
