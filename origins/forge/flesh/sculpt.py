# carving with distance fields: shapes are smooth solids, joined and cut softly, then meshed, thinned and unwrapped
import numpy as np
from scipy import ndimage as nd
f4=np.float32
def ell(p,c,r):q=(p-np.array(c,f4))/np.array(r,f4);k=np.linalg.norm(q,axis=-1);g=np.linalg.norm(q/np.array(r,f4),axis=-1)+1e-6;return k*(k-1)/g
def cap(p,a,b,ra,rb):a,b=np.array(a,f4),np.array(b,f4);t=np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1);return np.linalg.norm(p-a-t[...,None]*(b-a),axis=-1)-(ra+(rb-ra)*t)
def path(p,pts,rs):
    d=None
    for i in range(len(pts)-1):q=cap(p,pts[i],pts[i+1],rs[i],rs[i+1]);d=q if d is None else np.minimum(d,q)
    return d
def join(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def cut(a,b,k):return -join(-a,b,k)
def curve(P,n):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(k/k[-1],P)(np.linspace(0,1,n))
def coil(p,c,n,R,w,hand=1,turn=0):   # height of a coiled rope lying in a disc, 0..1, and how far inside the disc
    n=np.array(n,float);n/=np.linalg.norm(n);u=np.cross([0,1,0],n);u/=np.linalg.norm(u);v=np.cross(n,u);q=p-np.array(c,f4);x,y=q@u.astype(f4),q@v.astype(f4);r=np.hypot(x,y);t=np.arctan2(y,x)*hand
    f=(r/w-(t+turn)/(2*np.pi))%1;h=np.sqrt(np.clip(1-(2*f-1)**2,0,1));h=np.where(r<w*.5,np.maximum(h,np.sqrt(np.clip(1-(r/(w*.6))**2,0,1))),h);m=np.clip((R-r)/(R*.18),0,1);return h.astype(f4),(m*m*(3-2*m)*(np.abs(q@n.astype(f4))<R*.9)).astype(f4)
def mesh(sdf,lo,hi,step,faces,seed=0):
    from skimage.measure import marching_cubes
    import fast_simplification as fs
    ax=[np.arange(a,b+step,step,dtype=f4) for a,b in zip(lo,hi)];V=np.empty([len(a) for a in ax],f4)
    Y,Z=np.meshgrid(ax[1],ax[2],indexing='ij')
    for i in range(0,len(ax[0]),8):
        X=ax[0][i:i+8];p=np.stack(np.broadcast_arrays(X[:,None,None],Y[None],Z[None]),-1).astype(f4);V[i:i+8]=sdf(p)
    v,f,_,_=marching_cubes(V,0,spacing=(step,)*3);v=v+np.array(lo);f=f[:,::-1]
    import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    n,l=cc(sp.coo_matrix((np.ones(len(f)),(f[:,0],f[:,1])),shape=(len(v),)*2)+sp.coo_matrix((np.ones(len(f)),(f[:,1],f[:,2])),shape=(len(v),)*2),False);big=np.bincount(l).argmax();f=f[l[f[:,0]]==big]
    if len(f)>faces:v,f=fs.simplify(v.astype(f4),f.astype(np.int32),target_count=faces,agg=4)
    a=v[f];s=np.einsum('ij,ij->',np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),a.mean(1)-v.mean(0));f=f if s>0 else f[:,::-1];return v.astype(float),f
def slope(sdf,v,e=.004):
    g=np.stack([sdf((v+e*np.eye(3)[i]).astype(f4))-sdf((v-e*np.eye(3)[i]).astype(f4)) for i in range(3)],-1);return g/(np.linalg.norm(g,axis=-1,keepdims=True)+1e-9)
def unwrap(v,f,res=1024):
    import xatlas
    A=xatlas.Atlas();A.add_mesh(v.astype(f4),f.astype(np.uint32));c=xatlas.ChartOptions();c.max_iterations=2;p=xatlas.PackOptions();p.resolution=res;p.padding=4;A.generate(c,p);m,i,uv=A[0];return m,i.astype(int),uv.astype(float)     # which old corner each new one was, faces, map
