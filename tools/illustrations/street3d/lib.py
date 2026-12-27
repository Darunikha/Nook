"""Helpers: segmentation (SAM), depth (Depth Anything V2 small) and polygon masks. Models go in ./models, see README.md."""
import numpy as np,cv2,onnxruntime as o
H,W=768,1376
_s={}
def sess(p):
    if p not in _s:
        fam=p.split('/')[0]
        for q in [q for q in _s if q.split('/')[0]!=fam]: del _s[q]
        so=o.SessionOptions(); so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False; _s[p]=o.InferenceSession('models/'+p,so)
    return _s[p]
def sam(im,box,pts=(),neg=(),pad=.45):
    x0,y0,x1,y1=box; S=int(max(x1-x0,y1-y0)*(1+2*pad)); cx,cy=(x0+x1)//2,(y0+y1)//2
    X=int(np.clip(cx-S//2,0,W-1));Y=int(np.clip(cy-S//2,0,H-1)); c=im[Y:Y+S,X:X+S]; k=1024/max(c.shape[:2])
    r=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)[:1024,:1024]; x=np.zeros((1024,1024,3)); x[:r.shape[0],:r.shape[1]]=(r-[123.675,116.28,103.53])/[58.395,57.12,57.375]
    e=sess('sam-vit-base/onnx/vision_encoder.onnx').run(None,{'pixel_values':x.transpose(2,0,1)[None].astype('f')})
    P=[(x0,y0),(x1,y1),*pts,*neg]; lab=[2,3]+[1]*len(pts)+[0]*len(neg)
    p=np.array([[(a-X)*k,(b-Y)*k] for a,b in P],'f')[None,None]
    iou,m=sess('sam-vit-base/onnx/prompt_encoder_mask_decoder.onnx').run(None,{'input_points':p,'input_labels':np.array(lab,'int64')[None,None],'image_embeddings':e[0],'image_positional_embeddings':e[1]})
    b=m[0,0,int(iou[0,0].argmax())]; b=cv2.resize(b,(1024,1024),interpolation=cv2.INTER_CUBIC)[:r.shape[0],:r.shape[1]]
    out=np.full((2*H,2*W),-9.,'f'); q=cv2.resize(b,(2*c.shape[1],2*c.shape[0]),interpolation=cv2.INTER_AREA); out[2*Y:2*Y+q.shape[0],2*X:2*X+q.shape[1]]=q
    return out>0
def depth_tiles(im,ref):
    s=sess('depth-anything-v2-small/onnx/model.onnx'); T=440; acc=np.zeros((H*2,W*2));wt=acc.copy()
    for y in np.linspace(0,H-T,3).astype(int):
        for x in np.linspace(0,W-T,6).astype(int):
            c=cv2.resize(im[y:y+T,x:x+T],(700,700),interpolation=cv2.INTER_CUBIC)/255.
            t=s.run(None,{'pixel_values':((c-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f')})[0].squeeze()
            t=cv2.resize(t,(2*T,2*T)); r=ref[2*y:2*y+2*T,2*x:2*x+2*T]; A=np.stack([t.ravel(),np.ones(t.size)],1)[::37]; b=r.ravel()[::37]; w=np.ones(len(b))
            for _ in range(15):
                k=np.linalg.lstsq(A*w[:,None],b*w,rcond=None)[0]; e=abs(A@k-b); w=1/np.sqrt(e+.05)
            f=np.minimum(np.arange(2*T),np.arange(2*T)[::-1]); f=np.minimum.outer(f,f)+1.
            acc[2*y:2*y+2*T,2*x:2*x+2*T]+=(t*k[0]+k[1])*f; wt[2*y:2*y+2*T,2*x:2*x+2*T]+=f
    return (acc/wt).astype('f')
def poly(*p):
    m=np.zeros((2*H,2*W),'uint8'); cv2.fillPoly(m,[(np.array(p)*2).astype(int)],1); return m>0
def box(x0,y0,x1,y1): return poly((x0,y0),(x1,y0),(x1,y1),(x0,y1))

import os,time
def step(name,f):
    p='st_'+name+'.npy'
    if not os.path.exists(p):
        t=time.time(); np.save(p,f()); print(name,round(time.time()-t),'s',flush=True)
    return np.load(p)
