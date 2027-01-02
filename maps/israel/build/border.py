"""Keeps every hill clear of its land's own cliff line, so the cliffs run unbroken. Run once after terrain.py: python build/border.py"""
import os, numpy as np, re, base64, scipy.ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)) + '/../'
s=open(HERE+'map.js').read(); W,H,U=130,226,4
g=base64.b64decode(re.search(r'''["']?\bg["']?\s*:\s*["'`]([A-Za-z0-9+/=]{200,})''',s).group(1))
G=np.repeat(np.frombuffer(g[::2],'u1'),np.frombuffer(g[1::2],'u1')).reshape(H,W)
# distance from every half-cell point to the nearest foreign cell (borders found on a fine grid)
F=np.kron(G,np.ones((U,U),'u1')); P=np.pad(F,1); q=np.stack([P[:-1,:-1],P[1:,:-1],P[:-1,1:],P[1:,1:]]); b=(q!=q[0]).any(0)
d=(nd.distance_transform_edt(~b)/U)[::2,::2]
p=HERE+'land/relief.bin'; a=np.fromfile(p,'u1').reshape(453,261).astype(float)
t=np.clip((d-.85)/1.15,0,1); k=t*t*(3-2*t); n=np.round(a*k); n[d<1.2]=0
n.astype('u1').tofile(p); print('squares raised',(a>0).sum(),'->',(n>0).sum(),'highest',a.max()/24,n.max()/24)
