"""Cut the painting into four pieces, paint in what they hid, and write src/art/street3d/. Delete st_*.npy to redo a cached step."""
from fill import *
im=cv2.imread('../street-source.png')[:,:,::-1]; hi=np.load('hi.npy'); th=np.load('th.npy')
sm=dict(np.load('sam.npz')); up=lambda a:cv2.resize(a,(2*W,2*H),interpolation=cv2.INTER_CUBIC)
luma=up(im).astype(float).mean(2)
el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); dil=lambda m,n:cv2.dilate(m.astype('uint8'),el(n))>0
clo=lambda m,n:cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,el(n))>0
def clean(m,a=40):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype('uint8')); return np.isin(l,[i for i in range(1,n) if s[i,4]>=a])
def disc(cx,cy,a,b): m=np.zeros((2*H,2*W),'uint8'); cv2.ellipse(m,(int(2*cx),int(2*cy)),(int(2*a),int(2*b)),0,0,360,1,-1); return m>0
# ---- first peel: what stands nearest
chair=poly((254,545),(268,522),(300,516),(324,533),(334,590),(338,622),(392,624),(408,640),(406,660),(415,700),(418,738),(403,738),(391,690),(386,672),(385,764),(368,766),(363,700),(350,670),(336,670),(334,726),(317,726),(315,682),(306,690),(291,752),(272,752),(284,690),(293,650),(285,612),(262,580))
lowr=np.indices((2*H,2*W))[0]>2*684; C=clean(chair&(((th>.22)&~lowr)|(luma<78)))
top=disc(428,567,79,19.5); T=(top|poly((388,541),(424,541),(424,566),(388,566))&((th>.3)|disc(407,552,18,12))|box(438,532,459,566)|poly((420,582),(436,582),(438,640),(437,688),(444,700),(414,700),(420,688),(420,640)))
feet=poly((372,714),(400,698),(416,688),(440,688),(458,702),(494,706),(494,719),(470,719),(436,706),(428,714),(400,716),(380,726)); T|=feet&(clo(luma<92,5))
T&=~(chair&C&(np.indices((2*H,2*W))[0]>2*600)&(np.indices((2*H,2*W))[1]<2*410))
pot=sm['potL']&poly((110,570),(250,570),(268,640),(262,700),(236,712),(228,768),(135,768),(110,680))&((hi>5.55)|(th>.2)|poly((132,704),(236,704),(228,768),(140,768)))
pot|=clo(poly((108,585),(152,585),(152,705),(108,705))&(luma<150),9)|clo(poly((238,598),(272,598),(272,705),(238,705))&(luma<85),7)
pole=poly((205,168),(232,172),(262,180),(382,216),(512,256),(512,270),(500,274),(478,268),(382,240),(250,206),(228,240),(212,240)); rail=pole&((th>.16)|(luma<95))
ropes=poly((250,195),(268,195),(300,300),(215,300))|poly((360,222),(380,222),(400,300),(338,300))|poly((486,258),(508,258),(526,312),(476,312)); rail|=ropes&(luma<112)&~poly((376,240),(420,240),(420,290),(384,290))
b12=(sm['basket1']&poly((185,240),(330,240),(342,300),(345,350),(322,376),(215,376),(185,330)))|(sm['basket2']&(th>.2)&poly((330,280),(415,280),(425,350),(395,374),(345,374),(325,350)))
b3=sm['basket3']&(th>.13)&poly((457,300),(540,300),(543,365),(520,380),(470,380),(452,350)); b=(th>.3)&box(185,250,330,374)&~box(296,250,345,290); 
P1=clean(C|T|pot|rail|b12|b3|b,60); names=dict(chair=C,table=T,pot=pot,sign=rail|b12|b3|b)
m1=cv2.resize(dil(P1,5).astype('uint8'),(W,H),interpolation=cv2.INTER_AREA)>0
print("masks1",flush=True)
thin=cv2.resize(dil((rail&~b12)|b3|pot|C&(np.indices((2*H,2*W))[0]<2*620),5).astype('uint8'),(W,H),interpolation=cv2.INTER_AREA)>0
I0=harmonic(im,m1,use=im.mean(2)>118).clip(0,255).astype('uint8'); I0=np.where(thin[...,None],I0,im)
I1=step('I1',lambda:patch(patch(I0,m1&~thin,(60,430,700,768)),m1&~thin,(130,120,640,440)))
print("lama1",flush=True)
D1=hi; t1=th; bg=hi-th; l1=luma; vis=~dil(P1,3)
# what the table hides of the chair and bush behind it
I1=I1.copy(); v=im[545:595,472+42:510+42]; ub=poly((474,540),(510,540),(510,594),(488,594),(476,578)); ub1=cv2.resize(ub.astype('uint8'),(W,H),interpolation=cv2.INTER_AREA)>0
t=I1[545:595,472:510]; k=ub1[545:595,472:510]&~vis[::2,::2][545:595,472:510]; t[k]=v[k]
hid=np.zeros((2*H,2*W),'uint8'); J=up(I1)
for p in [((361,543),(367,566),(377,594),(394,612)),((371,543),(379,570),(393,602)),((384,545),(392,574),(402,602)),((432,540),(434,566),(433,604))]:
    q=(np.array(p)*2).astype(int); cv2.polylines(hid,[q],False,1,9); cv2.polylines(J,[q],False,(38,32,28),9,cv2.LINE_AA); cv2.polylines(J,[q],False,(92,76,66),3,cv2.LINE_AA)
hid=(hid>0)&~vis; J=np.where(hid[...,None],J,up(I1)); I1=cv2.resize(J,(W,H),interpolation=cv2.INTER_AREA)
bc=poly((354,540),(366,508),(395,499),(424,510),(432,545),(434,600),(484,602),(486,625),(480,632),(494,690),(480,694),(468,640),(452,632),(450,690),(436,690),(434,640),(412,636),(392,640),(384,694),(370,694),(378,640),(370,600)); BC=clean(bc&vis&((t1>.17)|(l1<78)))|hid|(disc(434,608,49,13)&~vis&poly((390,590),(490,590),(490,625),(390,625)))
bush=(sm['bush']&vis&((t1>.1)|poly((478,572),(580,572),(580,640),(478,640)))&poly((466,490),(602,490),(604,600),(570,628),(530,638),(480,638),(466,570)))|(ub&~vis)
wb=sm['winbox']&((t1>.1)|poly((342,138),(440,160),(440,200),(350,165)))&poly((338,118),(350,98),(400,95),(478,128),(480,165),(455,236),(438,200),(428,192),(352,168),(338,140))
lamp=(sm['lamp']&poly((572,80),(642,80),(645,205),(596,206),(574,130))&((np.indices((2*H,2*W))[0]>2*136)&(np.indices((2*H,2*W))[1]>2*584)|(l1<110)))|(box(512,196,612,248)&((t1>.18)|(l1<85)))
pm=sm['potM']&box(612,480,684,566); pr=sm['potR']&poly((930,485),(1000,485),(1000,576),(945,576),(930,545))&~box(966,480,1000,500)
br=sm['boxR']&poly((1098,400),(1160,388),(1196,400),(1194,470),(1190,512),(1144,512),(1136,545),(1118,545),(1098,470)); br&=(t1>.12)|poly((1142,466),(1192,466),(1188,512),(1146,512)); br=clo(br,7)
bal=clean(((D1-np.minimum(bg,1.6)>.35)&poly((898,166),(962,166),(962,198),(1012,198),(1012,268),(1022,268),(1022,300),(985,330),(992,360),(965,460),(945,460),(925,400),(884,410),(884,300),(925,280),(925,250),(898,245))))
P2=clean(BC|bush|wb|lamp|pm|pr|br|bal,260)
m2=cv2.resize(dil(P2,5).astype('uint8'),(W,H),interpolation=cv2.INTER_AREA)>0
print("masks2",flush=True)
I2=step('I2',lambda:patch(patch(patch(I1,m2,(300,440,720,768)),m2,(300,60,720,260)),m2,(850,140,1260,620)))
D2=hi
print("depth2",flush=True)
# ---- third: the end of the street and the sky
far=poly((738,8),(738,52),(762,64),(800,112),(831,156),(826,162),(812,162),(812,482),(890,476),(955,476),(955,300),(940,240),(941,112),(915,92),(930,20),(936,8))
F=far&(D2<.95)&~dil(P2,1); F=clean(clo(F,7),500); 
# drop ink of the near roofs from the far layer, then carry the sky on behind them
near=cv2.resize((~F).astype('uint8'),(W,H),interpolation=cv2.INTER_AREA)>0; ring=near&(cv2.resize(dil(F,110).astype('uint8'),(W,H))>0); ring|=near&(cv2.resize(dil(F,9).astype('uint8'),(W,H))>0)
nr=cv2.dilate(near.astype('uint8'),el(7))>0; I3=step('I3',lambda:harmonic(I2,nr,use=I2.mean(2)>120).clip(0,255).astype('uint8'))
np.savez_compressed('peel.npz',P1=P1,P2=P2,F=F,I1=I1,I2=I2,I3=I3,D1=D1,D2=D2)
def show(I,m,n): 
    v=up(I); 
    if m is not None: w=np.full_like(v,150); w[m]=v[m]; v=w
    return cv2.resize(v,(1376,768),interpolation=cv2.INTER_AREA)[:,:,::-1]
cv2.imwrite('q1.png',np.vstack([np.hstack([show(im,P1,0),show(I1,P2,0)]),np.hstack([show(I2,None,0),show(I3,None,0)])]))
#cv2.imwrite('q2.png',cv2.applyColorMap((np.clip((cv2.resize(D2,(W,H))-.2)/6.1,0,1)*255).astype('uint8'),cv2.COLORMAP_INFERNO))

# ================= export =================
from PIL import Image,ImageFilter
pl=np.load('planes.npz'); Y,X=np.mgrid[:H,:W]; P=lambda c:c[0]*X/W+c[1]*Y/H+c[2]
base=np.maximum.reduce([P(pl['L']),P(pl['R']),P(pl['G']),np.full((H,W),.21)])
h1=cv2.resize(hi,(W,H),interpolation=cv2.INTER_AREA); hole=cv2.resize(dil(P1|P2,17).astype('uint8'),(W,H),interpolation=cv2.INTER_AREA)>0
f1=cv2.resize(dil(F,3).astype('uint8'),(W,H),interpolation=cv2.INTER_AREA)>0
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
res=harmonic(h1-base,hole|dil(f1,5)); res*=ss(110,300,X)*ss(1290,1180,X)*ss(8,50,Y); d_wall=cv2.GaussianBlur((base+res).astype('f'),(0,0),1)
inner=lambda m:cv2.resize(cv2.erode(m.astype('uint8'),el(3)),(W,H),interpolation=cv2.INTER_AREA)>0
v1=vis[::2,::2]

def solid(m):
    # rims take the depth of the thing they belong to, not the wall behind it
    z=np.where(m,hi,0).astype('f'); z=cv2.dilate(z,el(13)); z=np.where(m,z,0); g=cv2.GaussianBlur(z,(0,0),3)/np.maximum(cv2.GaussianBlur(m.astype('f'),(0,0),3),1e-3)
    q=cv2.resize(np.where(m,g,0).astype('f'),(W,H),interpolation=cv2.INTER_NEAREST); return harmonic(q,~(m[::2,::2]))
d1=solid(P1); d2=solid(P2&vis)
# a cup, a glass and a table leg each stand upright, so each is one distance away from top to bottom
t0=float(d1[567,428])
for x0,y0,x1,y1 in ((386,536,426,560),(436,528,462,560),(414,591,444,700)): d1[y0:y1,x0:x1]=t0
d1=cv2.GaussianBlur(d1.astype('f'),(0,0),1.2); d0=np.minimum(harmonic(h1,~(cv2.erode(f1.astype('uint8'),el(9))>0)),1.1)
d0=np.where(Y>470,np.maximum(d0,np.minimum(P(pl['G']),1.1)),d0)
MAXD=7.; at=np.vstack([np.hstack([d0,d_wall]),np.hstack([d2,d1])]); at=cv2.resize(at.astype('f'),(W,H),interpolation=cv2.INTER_AREA)
OUT='../../../src/art/street3d/'; os.makedirs(OUT,exist_ok=True)
Image.fromarray((np.clip(at/MAXD,0,1)*255+.5).astype('uint8')).save(OUT+'depth.webp',lossless=True,method=6)
# the same white paper and brushed-out foot as render.py gives the flat picture
a=im.astype('f'); paper=np.median(np.concatenate([a[200:600,:50].reshape(-1,3),a[200:600,-50:].reshape(-1,3)]),axis=0)
rng=np.random.default_rng(5)
def noise(h,w,cell):
    g=rng.random((h//cell+3,w//cell+3)).astype('float32'); return np.asarray(Image.fromarray(g).resize(((w//cell+3)*cell,(h//cell+3)*cell),Image.BICUBIC))[:h,:w]
n=noise(H,W,60)*.6+noise(H,W,22)*.3+noise(H,W,8)*.1; keep=np.clip((H-6-n*46-Y)/3,0,1)
def white(I): return np.clip(I.astype('f')/(paper-4)*255,0,255)
def enlarge(I): return Image.fromarray(I.astype('uint8')).resize((2064,1152),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2))
def alpha(m): g=cv2.GaussianBlur(dil(m,5).astype('f'),(0,0),.8); return cv2.resize(g,(2064,1152),interpolation=cv2.INTER_AREA)
K=cv2.resize(keep.astype('f'),(2064,1152),interpolation=cv2.INTER_CUBIC).clip(0,1)
def out(name,I,al=None,foot=True):
    w=white(I); w=255*(1-keep[...,None])+w*keep[...,None] if foot else w
    e=enlarge(w)
    if al is not None:
        A=np.asarray(e).copy(); hide=cv2.dilate((al>.004).astype('uint8'),el(25))==0; A[hide]=255; e=Image.fromarray(np.dstack([A,(al*255+.5).astype('uint8')]))
    for size in (2064,1376):
        q=e if size==2064 else e.resize((1376,768),Image.LANCZOS); p=f'{OUT}{name}-{size}.webp'; q.save(p,quality=82,method=6,exact=True); print(name,size,os.path.getsize(p)//1024,'KB')
fa=cv2.resize(cv2.GaussianBlur(F.astype('f'),(0,0),.8),(2064,1152),interpolation=cv2.INTER_AREA)
top=(ss(30,14,Y)*(1-cv2.GaussianBlur(f1.astype('f'),(0,0),1.5)))[...,None]; I3=np.clip(I3*(1-top)+paper*top,0,255)
out('far',I3,cv2.resize(cv2.GaussianBlur(dil(F,121).astype('f'),(0,0),.8),(2064,1152),interpolation=cv2.INTER_AREA),False)
out('walls',I2,1-fa); out('mid',I1,alpha(P2)*K,False); out('front',im,alpha(P1)*K,False)
