# Carving and painting for bodies of clay and stone. `flesh` turns a MakeHuman body into a smooth solid that can be cut and joined with the
# shapes in ../flesh/sculpt.py; `carve` meshes any solid, looking closely only near its surface; `coat` paints one picture over a carved piece.
import os,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,os.path.join(H,'../flesh')]
from sculpt import *;from kit import *
f4=np.float32
def rings(V,F):
    import scipy.sparse as sp
    E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(V),)*2).tocsr();A=((A+A.T)>0).astype(float);return A,np.maximum(np.asarray(A.sum(1)).ravel(),1)
def eased(V,F,n,k=.6,A=None):
    A,d=A or rings(np.asarray(V),F);X=np.array(V,float);d=d[:,None] if X.ndim>1 else d
    for _ in range(n):X=X+k*(A@X/d-X)
    return X
def sharper(V,F,n,much):      # muscles stand further out and the hollows between them go deeper
    return V+(V-eased(V,F,n))*(much[:,None] if np.ndim(much) else much)
class flesh:
    """distance to a skin given by points scattered over it: smooth, closes small holes, and can be joined and cut"""
    def __init__(s,V,F,drop=None,n=260000,soft=.005,seed=0):
        N=normals(V,F);r=np.random.default_rng(seed);F=F if drop is None else F[~drop[F].any(1)];A=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1);f=F[r.choice(len(F),n,p=A/A.sum())];u=r.random((n,2));u=np.where(u.sum(1,keepdims=True)>1,1-u,u);b=np.c_[1-u.sum(1),u][...,None];s.q=(V[f]*b).sum(1);s.n=n_((N[f]*b).sum(1));s.t=cKDTree(s.q);s.h=soft      # soft may be a function of place
    def __call__(s,p):
        d,i=s.t.query(p,k=16,workers=-1);h=s.h(p)[:,None] if callable(s.h) else s.h;w=np.exp(-(d*d-d[:,:1]**2)/(h**2+(.35*d[:,:1])**2));return (((p[:,None]-s.q[i])*s.n[i]).sum(-1)*w).sum(1)/w.sum(1)
def whittled(V,F,faces):      # fewer faces by Blender's own way, slower, but it never folds a face over or lays two on one another: for faces, where a fold shows as a black speck
    import bpy
    u=np.unique(F);k=np.zeros(len(V),int);k[u]=range(len(u));me=bpy.data.meshes.new('w');me.from_pydata(V[u].tolist(),[],k[F].tolist());ob=bpy.data.objects.new('w',me);bpy.context.scene.collection.objects.link(ob)
    m=ob.modifiers.new('d','DECIMATE');m.ratio=faces/len(F);m.use_collapse_triangulate=True;e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles()
    v=np.array([q.co[:] for q in e.vertices],float);f=np.array([t.vertices[:] for t in e.loop_triangles],int);bpy.data.objects.remove(ob);bpy.data.meshes.remove(me);return v,f
def carve(sdf,lo,hi,step,faces,coarse=5,keep='big',whole=False):
    from skimage.measure import marching_cubes
    import fast_simplification as fs
    lo,hi=np.array(lo,float),np.array(hi,float);n=(np.ceil((hi-lo)/(step*coarse)).astype(int)+1);ax=[lo[i]+np.arange(n[i])*step*coarse for i in range(3)];g=np.stack(np.meshgrid(*ax,indexing='ij'),-1);c=sdf(g.reshape(-1,3)).reshape(n);m=(n-1)*coarse+1
    v=c
    for a in range(3):
        k=np.arange(m[a])/coarse;i=np.minimum(k.astype(int),n[a]-2);t=(k-i).reshape([-1 if q==a else 1 for q in range(3)]);v=np.take(v,i,a)*(1-t)+np.take(v,i+1,a)*t
    v=v.astype(f4);near=np.argwhere(np.abs(v)<step*coarse*1.45)
    for k in range(0,len(near),400000):q=near[k:k+400000];v[q[:,0],q[:,1],q[:,2]]=sdf(lo+q*step)
    V,F,_,_=marching_cubes(v,0,spacing=(step,)*3);V=V+lo;F=F[:,::-1]
    if keep=='big':
        import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
        l=cc(sp.coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(len(V),)*2),False)[1];F=F[l[F[:,0]]==np.bincount(l[F[:,0]]).argmax()]
    u=np.unique(F);m=np.zeros(len(V),int);m[u]=range(len(u));V,F=V[u],m[F]
    if whole:V,F=whittled(V,F,faces)
    elif len(F)>faces:V,F=fs.simplify(V.astype(f4),F.astype(np.int32),target_count=faces,agg=4)
    V=V.astype(float);F=F.astype(int);a=V[F]
    if np.einsum('ij,ij->',np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),a.mean(1)-V.mean(0))<0:F=F[:,::-1]
    return V,F
def facing(sdf,V,e=.003):return n_(np.stack([sdf(V+e*np.eye(3)[i])-sdf(V-e*np.eye(3)[i]) for i in range(3)],-1))
def thinned(P,gap,seed=0):      # points no nearer to each other than gap
    P=P[np.random.default_rng(seed).permutation(len(P))];T=cKDTree(P);dead=np.zeros(len(P),bool);o=[]
    for i in range(len(P)):
        if not dead[i]:o.append(i);dead[T.query_ball_point(P[i],gap)]=True
    return P[o]
class Craze:
    """the plates dried mud breaks into: distance to the nearest crack, and which plate"""
    def __init__(s,V,gap,seed=0,warp=.22):s.c=thinned(V,gap,seed);s.t=cKDTree(s.c);s.gap=gap;s.w=warp;s.z=Noise(seed+50)
    def __call__(s,p):q=p+s.w*s.gap*np.stack([s.z(p+k*3.7,1.6/s.gap*.12,3) for k in range(3)],-1);d,i=s.t.query(q,k=2,workers=-1);return (d[:,1]-d[:,0])*.5,i[:,0]
def coat(FG,key,V,F,W,N,look,n=2048,size=1024,bumps=1024,glow=None,rough=.9,boost=None,bump=1.,cav=30,tone=None,q=88,es=512):
    """look(points, normals) gives colour, height in metres, and glow or None. boost: how much larger each corner is laid on the picture"""
    X=V if boost is None else boost(V);m,i,uv=unwrap(X,F,n);R,ok=spread(raster(uv,i,np.c_[V[m],N[m]],n));p=R[...,:3].reshape(-1,3).astype(float);nr=n_(R[...,3:].reshape(-1,3).astype(float));c,h,e=look(p,nr);h=h.reshape(n,n);c=c.reshape(n,n,3);cv=nd.gaussian_filter(h,n/300)-h;c=c*(1-np.clip(cv*cav,-.16,.45))[...,None];f=f'{FG.tag}-{key}'
    save(c,f+'-c.png');save(height_normal(h,R[...,:3]),f+'-n.png');t=dict(c=f+'-c.png',n=f+'-n.png',rough=rough,metal=0,size=size,bumps=bumps,q=q,bump=bump)
    if e is not None:save(nd.gaussian_filter(e.reshape(n,n,3),(.8,.8,0)),f+'-e.png');t.update(e=f+'-e.png',es=es)
    FG.tex[key]=t;return m,i,uv
def share(P,V,at,k=4):      # weights for new corners from the nearest of the old
    d,i=cKDTree(at).query(V,k=k);w=1/(d+1e-4)**2;return (P[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
def tile(name,tex,look,n=512,size=512,rough=.9,bump=.3,**k):      # a small picture that repeats: look(rng, g) gives colour and height, g(s) is even noise of size s
    r=np.random.default_rng(len(name)*7);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));c,h=look(r,g);gx,gy=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*bump,(np.roll(h,-1,0)-np.roll(h,1,0))*.5*bump;z=1/np.sqrt(1+gx**2+gy**2);save(np.clip(c,0,1),name+'-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),name+'-n.png');tex[name]=dict(c=name+'-c.png',n=name+'-n.png',rough=rough,metal=0,size=size,**k)
def crazed(r,n,cells):      # a repeating net of cracks: distance to the nearest, in pixels, and which plate
    pt=r.random((cells,2))*n;al=np.vstack([pt+[i*n,j*n] for i in (-1,0,1) for j in (-1,0,1)]);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));y,x=np.mgrid[:n,:n];s=n/np.sqrt(cells);d,i=cKDTree(al).query(np.stack([x+g(s*.3)*s*.07,y+g(s*.3)*s*.07],-1).reshape(-1,2),k=2);return ((d[:,1]-d[:,0])*.5).reshape(n,n),(i[:,0]%cells).reshape(n,n)
def settle(FG,n=20,far=.16,dark=.28,skip=()):      # light and shade over everything
    al=[(k,q) for k,l in FG.p.items() for q in l];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        if k in skip:continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(dark+(1-dark)*np.clip(a*1.2,0,1))[:,None]**np.array([.92,1.03,1.08]))
