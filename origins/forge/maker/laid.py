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
        kb=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];W=np.stack([np.interp(k,kb,O[:,i]) for i in range(3)],1);T=n_(np.gradient(C,axis=0));D=n_(W-T*(W*T).sum(1,keepdims=True));D=n_(nd.gaussian_filter1d(D,5,axis=0));D=n_(D-T*(D*T).sum(1,keepdims=True))
        # along the neck his back is carried round from where he lies, and what is left over of the turn to the head is shared out, so the neck never wrings
        a=max(1,int(np.searchsorted(k,k0-.06)))
        for i in range(a,len(C)):D[i]=least(T[i-1],T[i])@D[i-1]
        u=n_(R@A_([0,1.,0])-T[-1]*(T[-1]@(R@A_([0,1.,0]))));an=np.arctan2(np.cross(D[-1],u)@T[-1],D[-1]@u);f=smooth(k[a:],k[a],k[-1]-(k[-1]-k[a])*.12)*an;D[a:]=D[a:]*np.cos(f)[:,None]+np.cross(T[a:],D[a:])*np.sin(f)[:,None];D=n_(D-T*(D*T).sum(1,keepdims=True));return C,T,D,k,R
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
class Vine(Laid):      # a snake that grows out of a body: both ends are held, and what lies between is shared out along whatever line it takes. grip: how far each base point goes with the body it grows from
    def __init__(s,pre,base,out,head,look,n,grip=None,a=.45,b=.45):
        s.pre=pre;s.base=np.asarray(base,float);s.out=np.broadcast_to(np.asarray(out,float),s.base.shape).copy();s.head=np.asarray(head,float);s.look=np.asarray(look,float);s.a=a;s.b=b;s.grip=np.zeros(len(s.base)) if grip is None else np.asarray(grip,float);s.n=n;s.names=[f'{pre}b{i}' for i in range(n)]+[pre+'head']
        C,T,D,k,R=s.rope();s.L=L=k[-1];s.s=np.linspace(L/(2*n)*.6,L,n+1);s.R0=R;s.rest=s.sample(C,T,D,k,s.s);q=np.linspace(0,L,max(60,int(L/.01)));p,t,d=s.sample(C,T,D,k,q);s.S=Serpent(p,L*.5,2,2,pre);S=s.S;S.T=n_(np.stack([np.interp(S.t,q,t[:,i]) for i in range(3)],1));S.D=n_(np.stack([np.interp(S.t,q,d[:,i]) for i in range(3)],1));S.L=S.t[-1]
    def sample(s,C,T,D,k,q):z=np.asarray(q)/s.L*k[-1];return tuple(np.stack([np.interp(z,k,M[:,i]) for i in range(3)],1) for M in (C,T,D))
    def dump(s):return dict(pre=s.pre,base=s.base,out=s.out,head=s.head,look=s.look,n=s.n,grip=s.grip,a=s.a,b=s.b)
def footing(C,T,D,h,top,r):      # a neck's root inside the trunk: where it runs before it comes out, from wherever the trunk is now. h: where the head rests; top: the trunk's top at rest
    d=np.asarray(h,float)-top;side=np.cross(T,D);g=r*.50*np.linspace(.15,1.,len(C))[:,None];dx=np.clip(d[0]/.7,-1.1,1.1)*(-1 if FACE@side[-1]<0 else 1);dz=np.clip((d[2]-.31)/.5,-.8,.8)-.35*(d[1]>.9);return C+side*dx*g-D*dz*g*.8,D
FACE=np.array([1.,0,0])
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
def stonepic(file,base=(.62,.43,.30),n=768,seed=4,size=512):      # sandstone as a chisel leaves it: fine sharp grain, short strokes, chipped hollows, no blotches
    r=np.random.default_rng(seed);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));a0,a1,a3,a40=r.normal(size=(n,n)),g(.7),g(2.4),g(60)
    pt=r.random((420,2))*n;tl=r.normal(size=(420,3));q=np.vstack([pt+[i*n,j*n] for i in (-1,0,1) for j in (-1,0,1)]);yy,xx=np.mgrid[0:n,0:n];wp=np.stack([xx+3*g(7),yy+3*g(7)],-1).reshape(-1,2);d,k=cKDTree(q).query(wp,2);f=((wp-q[k[:,0]])*tl[k[:,0]%420,:2]).sum(1).reshape(n,n)*.030+tl[k[:,0]%420,2].reshape(n,n)*.45;f=nd.gaussian_filter(f,.7,mode='wrap')      # little broken planes
    st=np.zeros((n,n))
    for _ in range(300):x,y,l,w=r.random()*n,r.random()*n,r.uniform(10,34),r.uniform(1.,2.2);t=np.arange(0,l,.5);px=(x+t*.62).astype(int)%n;py=(y+t*.78).astype(int)%n;st[py,px]=1.
    st=nd.gaussian_filter(st,.9,mode='wrap');st=st/st.max();pit=smooth(a1+.5*a3,1.7,2.6);H=f*.9+.20*a1+.10*a0-.9*st-1.2*pit;hh=H*1.9;gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*.5;gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*.5;z=1/np.sqrt(1+gx**2+gy**2);save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png')
    oc=np.clip(nd.gaussian_filter(H,4,mode='wrap')-H,-1.2,1.6);c=A_(base)*(1-.20*oc+.035*a1+.022*a0+.05*a40-.10*pit)[...,None]*(1+A_([.02,0,-.03])*a40[...,None]);save(np.clip(c,0,1),file+'-c.png');return dict(c=file+'-c.png',n=file+'-n.png',rough=.90,metal=0,size=size,bumps=size)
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
                k0=[0]*3;k0[a]=sa;k0[b]=sb;k1=list(k0);k0[c]=-1;k1[c]=1;k0,k1=tuple(k0),tuple(k1);na,nb=fn[(a,sa)],fn[(b,sb)];add([f(pt(k0,a)),f(pt(k1,a)),f(pt(k1,b)),f(pt(k0,b))],[na,na,nb,nb],[pr(pt(k0,a),a),pr(pt(k1,a),a),pr(pt(k1,b),a),pr(pt(k0,b),a)],[(0,1,2),(0,2,3)])
    for c in be:add([f(pt(c,i)) for i in range(3)],[fn[(i,c[i])] for i in range(3)],[pr(pt(c,i),0) for i in range(3)],[(0,1,2)])
    return A_(P),A_(F),A_(U),A_(N)
def hewn(size,f=lambda p:p,bevel=.012,seed=0,uv=2.2,m=5,rag=.0035,nz=None):
    """a block cut by hand, about 400 faces: flat sides, sharp edges with bites out of them. Corners, faces, map, facing"""
    r=np.random.default_rng(seed);nz=nz or Noise(77);h=A_(size,float)/2;o=r.random(3)*9;P=[];N=[];U=[];F=[]
    for ax in range(3):
        b,c=[i for i in range(3) if i!=ax]
        for sg in (-1,1):
            g=lambda e:np.r_[-e,np.linspace(-e+bevel,e-bevel,m),e];y,x=np.meshgrid(g(h[b]),g(h[c]),indexing='ij');q=np.zeros((m+2,m+2,3));q[...,ax]=sg*h[ax];q[...,b]=y;q[...,c]=x;q=q.reshape(-1,3);k=q+o;bite=1+3.0*np.clip(nz(k,5.)-.55,0,1.6);be=(bevel*bite)[:,None];inn=np.clip(q,-h+be,h-be);d=q-inn;l=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;p=inn+d/l*be*.92;n=d/l;p=p+n*(rag*nz(k,9.)+rag*.6*nz(k,21.))[:,None]
            i=np.arange((m+2)**2).reshape(m+2,m+2);t=np.vstack([np.c_[i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[:-1,1:].ravel()],np.c_[i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel()]]);a_=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]])
            if (a_[:,ax]*sg).sum()<0:t=t[:,::-1]
            p=A_([f(z) for z in p]);nn=normals(p,t);e_=np.zeros(3);e_[ax]=sg*1.;F.append(t+sum(len(z) for z in P));P.append(p);N.append(nn);U.append(np.stack([q[:,c]+o[0],q[:,b]+o[1]],1)*uv+ax*.37)
    return np.vstack(P),np.vstack(F),np.vstack(U),np.vstack(N)
def boxmap(V,F,uv=2.2):      # a tiled picture laid on from whichever side each face looks to; corners are parted where the side changes
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);ax=np.abs(n).argmax(1);k=F*3+ax[:,None];u,i=np.unique(k.ravel(),return_inverse=True);v,a=u//3,u%3;p=V[v];U=np.where((a==0)[:,None],p[:,[2,1]],np.where((a==1)[:,None],p[:,[0,2]],p[:,[0,1]]))*uv+a[:,None]*.37;return v,i.reshape(-1,3),U
def settle(FG,n=16,far=.22,skip=(),floor=.32,cast=lambda k:True):      # soft shading laid into the corners
    al=[(k,q) for k,l in FG.p.items() for q in l];so=[(k,q) for k,q in al if cast(k)];tr=bvh(np.vstack([q[0] for k,q in so]),np.vstack([q[1]+o for (k,q),o in zip(so,np.r_[0,np.cumsum([len(q[0]) for k,q in so])[:-1]])]))
    for k,l in FG.p.items():
        if any(w in k for w in skip):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(floor+(1-floor)*np.clip(a*1.25,0,1))[:,None]**A_([.92,1.0,1.08]))
