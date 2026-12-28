# A snake laid along anything: a line that rests on something (a stone, a pile, a tower, the lip of a furnace) and then lifts into a neck that ends
# where the head is put. Its bones hang from nothing: each is set on the line afresh in every frame, measured back from the head, so the body is always
# the same length, slides over whatever it lies on when the head is thrown, and never stretches. First used by shamir.py.
from serpent import *
from move import frame as pair_
from PIL import Image
A_=np.array;tau=2*np.pi
class Laid:
    def __init__(s,pre,base,out,head,look,r,L,n,a=.45,b=.45):
        """base: where it rests, tail first, with a good length to spare behind the tail. out: which way is away from what it lies on, at each of those points.
        head, look: where the head's joint is and how it faces (nod, turn, lean). r: how thick it is. L: how long. n: bones. a, b: how far the neck keeps on before it turns, and how straight it comes to the head"""
        s.pre=pre;s.base=np.asarray(base,float);s.out=np.broadcast_to(np.asarray(out,float),s.base.shape).copy();s.head=np.asarray(head,float);s.look=np.asarray(look,float);s.r=r;s.L=L;s.a=a;s.b=b;s.names=[f'{pre}b{i}' for i in range(n)]+[pre+'head'];s.s=np.linspace(L/(2*n)*.6,L,n+1)
        C,T,D,k,R=s.rope();s.R0=R;s.rest=s.sample(C,T,D,k,s.s);q=np.linspace(0,L,max(60,int(L/.01)));p,t,d=s.sample(C,T,D,k,q);s.S=Serpent(p,L*.5,2,2,pre);S=s.S;S.T=n_(np.stack([np.interp(S.t,q,t[:,i]) for i in range(3)],1));S.D=n_(np.stack([np.interp(S.t,q,d[:,i]) for i in range(3)],1));S.L=S.t[-1]
    def rope(s,hd=(0,0,0),look=(0,0,0),shape=None):
        P,O=(s.base,s.out) if shape is None else shape(s.base.copy(),s.out.copy());H=s.head+hd;R=eu(s.look+look);t=n_(P[-1]-P[-5]);d=np.linalg.norm(H-P[-1]);z=bez([P[-1],P[-1]+t*d*s.a,H-R@A_([0,0,1.])*d*s.b,H],70)[1:];C,k=even(np.vstack([P,z]),.015);k0=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()
        kb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];W=np.stack([np.interp(k,kb,O[:,i]) for i in range(3)],1);f=smooth(k,k0-.02,k0+(k[-1]-k0)*.75)[:,None];W=W*(1-f)+(R@A_([0,1.,0]))*f*1.2;T=n_(np.gradient(C,axis=0));D=n_(W-T*(W*T).sum(1,keepdims=True));D=n_(nd.gaussian_filter1d(D,5,axis=0));D=n_(D-T*(D*T).sum(1,keepdims=True));return C,T,D,k,R
    def sample(s,C,T,D,k,q):z=k[-1]-(s.L-np.asarray(q));return tuple(np.stack([np.interp(z,k,M[:,i]) for i in range(3)],1) for M in (C,T,D))
    def bones(s,B,UPS,J,jaw=None):
        for n,p in zip(s.names,s.rest[0]):B.append(n);UPS[n]='root';J[n]=p.copy()
        if jaw is not None:B.append(s.pre+'jaw');UPS[s.pre+'jaw']=s.pre+'head';J[s.pre+'jaw']=J[s.pre+'head']+s.R0@np.asarray(jaw,float)
    def weigh(s,q,B):
        q=np.asarray(q,float);W=np.zeros((len(q),len(B)));i=np.clip(np.searchsorted(s.s,q)-1,0,len(s.s)-2);f=smooth((q-s.s[i])/(s.s[i+1]-s.s[i]),.12,.88);ix=A_([B.index(n) for n in s.names]);r=np.arange(len(q));W[r,ix[i]]+=1-f;W[r,ix[i+1]]+=f;return W
    def pose(s,G,X,hd=(0,0,0),look=(0,0,0),shape=None,jaw=0.):
        C,T,D,k,R=s.rope(hd,look,shape);p,t,d=s.sample(C,T,D,k,s.s);p0,t0,d0=s.rest
        for i,n in enumerate(s.names[:-1]):X[n]=p[i];G[n]=pair_(t[i],d[i])@pair_(t0[i],d0[i]).T
        h=s.names[-1];X[h]=C[-1];G[h]=R@s.R0.T;j=s.pre+'jaw'
        if j in s.J:X[j]=X[h]+G[h]@(s.J[j]-s.J[h]);G[j]=R@eu((jaw,0,0))@s.R0.T
class Loose(Mover):      # a figure whose bones are all set by hand: put(v) gives every bone its turn and its place
    def __init__(s,P,stand,put):s.P=P;s.J=P.J;s.UP=P.UP;s.chains=[];s.stand=stand;s.put=put
    def solve(s,v):
        G={'root':np.eye(3)};X={'root':np.zeros(3)};s.put(v,G,X)
        for b in s.P.B:
            if b not in G:u=s.UP[b];G[b]=G[u];X[b]=X[u]+G[u]@(s.J[b]-s.J[u])
        return G,X
# ------------------------------------------------------------------ a picture painted straight onto a carved piece
def picture(FG,name,parts,colour,n=1024,size=640,scale=1.,place=lambda p:p,relief=1.1,mat='hide',turn=np.eye(3),bumps=None):
    """parts: (corners, faces, weights). colour(p, n, which) gives a tint, a height, how rough, and a glow or None. place and turn put it on the figure"""
    Vs=np.vstack([v for v,f,b in parts]);o=np.r_[0,np.cumsum([len(v) for v,f,b in parts])];Fs=np.vstack([f+k for (v,f,b),k in zip(parts,o)]);W=np.vstack([FG.bone(b,len(v)) if isinstance(b,str) else b for v,f,b in parts]);Nn=np.vstack([normals(v,f) for v,f,b in parts]);wh=np.repeat(np.arange(len(parts)),[len(v) for v,f,b in parts])*1.;m,i,uv=unwrap(Vs,Fs,n);Q,ok=spread(raster(uv,i,np.c_[Vs[m],Nn[m],wh[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:6].reshape(-1,3));c,h,ro,gl=colour(p,nr,np.rint(Q[...,6].ravel()).astype(int));h=h.reshape(n,n);cv=np.clip((nd.gaussian_filter(h,6)-h)*70*scale,-.12,.55)[...,None];c=c.reshape(n,n,3)*(1-cv);f=FG.tag+'-'+name
    save(np.clip(c,0,1),f+'-c.png');save(height_normal(h*scale,Q[...,:3]*scale,relief),f+'-n.png');save(np.stack([np.ones(n*n),np.clip(ro,.05,.95),np.zeros(n*n)],-1).reshape(n,n,3),f+'-s.png');t=dict(c=f+'-c.png',n=f+'-n.png',s=f+'-s.png',rough=1,metal=0,size=size,bumps=bumps or size,shine=256,q=90)
    if gl is not None:save(np.clip(gl,0,1).reshape(n,n,3),f+'-e.png');t['e']=f+'-e.png'
    FG.tex[name]=t;FG.put(mat+'|'+name,place(Vs[m]),i,uv,W[m],np.ones(3),Nn[m]@turn.T)
# ------------------------------------------------------------------ cut stone
def stonepic(file,base=(.66,.415,.245),n=512,seed=4,marks=1.):
    r=np.random.default_rng(seed);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));a1,a2,a5,a14,a40=g(.8),g(2.2),g(5),g(14),g(44);tool=nd.gaussian_filter(r.normal(size=(n,n)),(1.6,11),mode='wrap');tool=np.roll(tool/tool.std(),0);pit=smooth(a2+.4*a1,1.35,2.2);H=.10*a5+.07*a2+.035*a1+.10*tool*marks*.5*smooth(a14,-.6,.8)-.40*pit+.10*a14
    hh=H*3.4;gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5;gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png');c=A_(base)*(1+.07*a5+.05*a2+.04*a1+.08*a40+.05*tool)[...,None]*(1+A_([.03,0,-.05])*a14[...,None]);c=c*(1-.28*pit)[...,None];save(np.clip(c,0,1),file+'-c.png');return dict(c=file+'-c.png',n=file+'-n.png',rough=.88,metal=0,size=384,bumps=384)
def cutblock(size,f=lambda p:p,bevel=.014,seed=0,uv=2.6,chip=1.):
    """a block with worn edges, 44 faces. size: its three sides; f bends it into place. Corners, faces, map, facing"""
    r=np.random.default_rng(seed);h=A_(size,float)/2;P=[];N=[];U=[];F=[];ix={}
    be={c:bevel*(1+chip*r.random()**4*3.2) for c in [(a,b,d) for a in (-1,1) for b in (-1,1) for d in (-1,1)]};o=r.random(2)
    pt=lambda c,ax:A_([c[i]*(h[i]-(0 if i==ax else min(be[c],h[i]*.45))) for i in range(3)])
    def add(ps,ns,us,tri):
        k=len(P);P.extend(ps);N.extend(ns);U.extend(us);q=A_(P[k:]);m=np.mean([n for n in ns],0)
        for t in tri:F.append(tuple(k+j for j in (t if np.cross(q[t[1]]-q[t[0]],q[t[2]]-q[t[0]])@m>0 else t[::-1])))
    pr=lambda p,ax:A_([p[2] if ax==0 else p[0],p[1] if ax!=1 else p[2]])*uv+o+ax*.37
    fn={}
    for ax in range(3):
        for sg in (-1,1):
            e=np.zeros(3);e[ax]=sg;b,c=[i for i in range(3) if i!=ax];cs=[]
            for x,y in ((-1,-1),(1,-1),(1,1),(-1,1)):k=[0]*3;k[ax]=sg;k[b]=x;k[c]=y;cs.append(tuple(k))
            q=[f(pt(k,ax)) for k in cs];n=np.cross(q[1]-q[0],q[2]-q[0]);mid=f(np.zeros(3));n=n_(n if n@(np.mean(q,0)-mid)>0 else -n);fn[(ax,sg)]=n;add(q,[n]*4,[pr(pt(k,ax),ax) for k in cs],[(0,1,2),(0,2,3)])
    for a,b in ((0,1),(1,2),(0,2)):
        c=3-a-b
        for sa in (-1,1):
            for sb in (-1,1):
                k0=[0]*3;k0[a]=sa;k0[b]=sb;k1=list(k0);k0[c]=-1;k1[c]=1;k0,k1=tuple(k0),tuple(k1);na,nb=fn[(a,sa)],fn[(b,sb)];add([f(pt(k0,a)),f(pt(k1,a)),f(pt(k1,b)),f(pt(k0,b))],[na,na,nb,nb],[pr(pt(k0,a),a),pr(pt(k1,a),a),pr(pt(k1,a),a)+.03,pr(pt(k0,a),a)+.03],[(0,1,2),(0,2,3)])
    for c in be:add([f(pt(c,i)) for i in range(3)],[fn[(i,c[i])] for i in range(3)],[pr(pt(c,0),0)+[.01*i,.02*(i==1)] for i in range(3)],[(0,1,2)])
    return A_(P),A_(F),A_(U),A_(N)
def settle(FG,n=16,far=.22,skip=(),floor=.32,cast=lambda k:True):      # soft shading laid into the corners
    al=[(k,q) for k,l in FG.p.items() for q in l];so=[(k,q) for k,q in al if cast(k)];tr=bvh(np.vstack([q[0] for k,q in so]),np.vstack([q[1]+o for (k,q),o in zip(so,np.r_[0,np.cumsum([len(q[0]) for k,q in so])[:-1]])]))
    for k,l in FG.p.items():
        if any(w in k for w in skip):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(floor+(1-floor)*np.clip(a*1.25,0,1))[:,None]**A_([.92,1.0,1.08]))
