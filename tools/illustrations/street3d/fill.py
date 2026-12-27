from lib import *
def harmonic(a,mask,use=None):
    """smooth surface through the known pixels (push-pull)"""
    a=a.astype('f'); a=a if a.ndim==3 else a[...,None]; w=(~mask if use is None else use&~mask).astype('f')[...,None]
    lv=[(a*w,w)]
    while min(lv[-1][0].shape[:2])>4:
        p,q=lv[-1]; sz=((p.shape[1]+1)//2,(p.shape[0]+1)//2); f=lambda z:cv2.resize(cv2.GaussianBlur(z,(0,0),1),sz,interpolation=cv2.INTER_LINEAR).reshape(sz[1],sz[0],-1)
        P,Q=f(p),f(q); k=np.minimum(1,Q*4)/np.maximum(Q,1e-6); lv.append((P*k,Q*k))
    p,q=lv[-1]; x=p/np.maximum(q,1e-6)
    for p,q in lv[-2::-1]:
        u=cv2.resize(x,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_LINEAR).reshape(p.shape); u=cv2.GaussianBlur(u,(0,0),1).reshape(p.shape); x=p+u*(1-np.minimum(q,1))
    out=np.where(mask[...,None],x,a); return out if out.shape[2]>1 else out[...,0]
def patch(im,mask,crop):
    """fill with brushwork copied from elsewhere in the picture"""
    x0,y0,x1,y1=crop; c=im[y0:y1,x0:x1]; m=mask[y0:y1,x0:x1]
    lab=cv2.cvtColor(c,cv2.COLOR_RGB2LAB); dst=np.zeros_like(lab); cv2.xphoto.inpaint(lab,((~m)*255).astype('uint8'),dst,cv2.xphoto.INPAINT_SHIFTMAP)
    r=cv2.cvtColor(dst,cv2.COLOR_LAB2RGB).astype('f')
    # keep its texture and line, take the broad colour from the surroundings
    smooth=harmonic(c,m,use=c.mean(2)>105); lo=cv2.GaussianBlur(r,(0,0),14); r=np.clip(r-lo*.75+smooth*.75,0,255)
    f=cv2.GaussianBlur(m.astype('f'),(0,0),1.5); f=np.maximum(f,m)[...,None]; o_=im.copy(); o_[y0:y1,x0:x1]=np.clip(c*(1-f)+r*f,0,255); return o_
