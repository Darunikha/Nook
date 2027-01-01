"""python warm.py <paintings folder>: warms all of Protea's paintings by the same amount, so that whitewash reads as sunlit cream. Run once before stand.py; the originals are kept in old3/protea_raw."""
import glob, os, shutil, sys, numpy as np
from PIL import Image
G=sys.argv[1]; R=G+'/old3/protea_raw'; os.makedirs(R,exist_ok=True)
for f in sorted(glob.glob(G+'/protea_s[0-4][0-6].png')):
    b=R+'/'+os.path.basename(f)
    if not os.path.exists(b): shutil.copy(f,b)
    a=np.asarray(Image.open(b).convert('RGB')).astype('f4')/255; n=f[-7:-4]
    if n=='s44':
        k=np.clip((a[...,1]-np.maximum(a[...,0],a[...,2])-.05)/.12,0,1)[...,None]; l=a.mean(-1,keepdims=True); a=a*(1-k)+np.clip(l*np.float32([.72,1.12,.98]),0,1)*k
    o=n[1]=='4'; a=a**(1.12 if not o else 1.1)*np.float32([1.,.972,.905] if not o else [1.,.98,.935]); Image.fromarray((a.clip(0,1)*255).astype('u1')).save(f)
