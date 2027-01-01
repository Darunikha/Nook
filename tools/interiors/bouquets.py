"""python tools/interiors/bouquets.py (from the project folder), once after export.py protea: makes three table bouquets smaller, so they do not hide the mountain."""
import json,math,sys
f='src/art/cafes/protea/room.json'; R=json.load(open(f)); n=0
for x0,y0,z0,rad,k in ((6.88,1.32,.93,.5,.5),(3.82,2.6,.96,.55,.72),(10.03,3.3,.95,.5,.66)):
    b=(x0,z0,-y0)
    for s in R['sprigs']:
        if math.hypot(s[1]-b[0],s[3]-b[2])<rad and .7<s[2]<1.75:
            for i in range(3): s[1+i]=round(b[i]+(s[1+i]-b[i])*k,3)
            s[7]=round(s[7]*k,3); n+=1
json.dump(R,open(f,'w'),separators=(',',':')); print(n)
