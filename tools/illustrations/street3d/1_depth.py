"""Estimate how near every brushstroke is, and fit flat planes to the two rows of houses and the road."""
import numpy as np,cv2,onnxruntime as o
im=cv2.imread('../street-source.png')[:,:,::-1]; H,W=768,1376
s=o.InferenceSession('models/depth-anything-v2-small/onnx/model.onnx')
def run(im,w,h):
    x=cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC)/255.
    x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype('f')
    return s.run(None,{s.get_inputs()[0].name:x})[0].squeeze()
d0=cv2.resize(run(im,1386,770),(W,H))
# finer look, tile by tile, each matched back to the whole
acc=np.zeros((H*2,W*2));wt=np.zeros((H*2,W*2)); D0=cv2.resize(d0,(W*2,H*2))
T=440
for y in np.linspace(0,H-T,3).astype(int):
    for x in np.linspace(0,W-T,6).astype(int):
        t=run(im[y:y+T,x:x+T],1008,1008); t=cv2.resize(t,(2*T,2*T)); r=D0[2*y:2*y+2*T,2*x:2*x+2*T]
        A=np.stack([t.ravel(),np.ones(t.size)],1)[::37]; b=r.ravel()[::37]; w=np.ones(len(b))
        for _ in range(12):
            c=np.linalg.lstsq(A*w[:,None],b*w,rcond=None)[0]; e=abs(A@c-b); w=1/np.sqrt(e+.05)
        f=np.minimum.outer(np.minimum(np.arange(2*T),np.arange(2*T)[::-1]),np.full(2*T,1e9)); f=np.minimum(f,f.T)+1.
        acc[2*y:2*y+2*T,2*x:2*x+2*T]+=(t*c[0]+c[1])*f; wt[2*y:2*y+2*T,2*x:2*x+2*T]+=f
hi=acc/wt; np.save('hi.npy',hi.astype('f'))
h1=cv2.resize(hi,(W,H),interpolation=cv2.INTER_AREA)
def fit(polys,q=.35):
    m=np.zeros((H,W),'uint8')
    for p in polys: cv2.fillPoly(m,[np.array(p)],1)
    y,x=np.nonzero(m); z=d0[y,x]; A=np.stack([x/W,y/H,np.ones(len(x))],1); w=np.ones(len(x))
    for _ in range(40):
        c=np.linalg.lstsq(A*w[:,None],z*w,rcond=None)[0]; e=z-A@c; w=np.sqrt(np.where(e>0,q,1-q)/(abs(e)+.02))
    print(c,np.percentile(e,[5,50,95])); return c
Lp=fit([[(260,60),(800,60),(800,440),(520,540),(260,480)]]);Rp=fit([[(960,120),(1190,60),(1190,600),(1000,540)]]);Gp=fit([[(840,500),(900,500),(930,750),(560,750)]],.5)
Y,X=np.mgrid[:H,:W]; P=lambda c:c[0]*X/W+c[1]*Y/H+c[2]
base=np.maximum.reduce([P(Lp),P(Rp),P(Gp),np.full((H,W),.21)]); np.savez('planes',L=Lp,R=Rp,G=Gp)
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(81,81)); s=cv2.resize(hi,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
bg=cv2.resize(cv2.GaussianBlur(cv2.morphologyEx(s.astype('f'),cv2.MORPH_OPEN,k),(0,0),4),(2752,1536)); np.save('th.npy',hi-bg)
