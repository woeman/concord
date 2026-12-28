# Tools for figures that are grown or built rather than born: a skeleton from a plain list of joints, roots and cords that creep over a
# carved solid, textures that repeat, a picture painted over a whole mesh, and soft shading. Used by baaras.py, bee.py and tombface.py.
import bpy,os,sys,json,time,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,os.path.join(HERE,'../flesh')]
from sculpt import *;from kit import *;from kit import n_
f4=np.float32;G_=lambda r,g,b:np.array([r,g,b])/255.
_T=time.time();now=lambda s:print(s,round(time.time()-_T),flush=True)
class Bones:
    """joints as (name, parent, place); radius: how far each bone's pull reaches; ends: where a bone with no child points"""
    def __init__(s,J):
        s.B=[];s.UP={};s.J={}
        for n,u,p in J:s.add(n,u,p)
    def add(s,n,u,p):s.B.append(n);s.UP[n]=u;s.J[n]=np.array(p,float)
    def one(s,n,k=1):W=np.zeros((k,len(s.B)));W[:,s.B.index(n)]=1;return W
    def follow(s,V,keep,rad={},ends={},power=5,r=.1):
        """weights from the nearest of the bones named: only those can pull, so a hand beside a thigh never sticks to it"""
        D=[]
        for n in keep:
            a=s.J[n];k=[c for c in s.B if s.UP[c]==n and c in keep];b=np.array(ends[n],float) if n in ends else s.J[k[0]] if k else a+[0,.01,0];t=np.clip((V-a)@(b-a)/((b-a)@(b-a)+1e-12),0,1);D.append(np.maximum(np.linalg.norm(V-a-t[:,None]*(b-a),axis=1),.004)/rad.get(n,r))
        w=1/np.array(D).T**power;w/=w.sum(1,keepdims=True);W=np.zeros((len(V),len(s.B)));W[:,[s.B.index(n) for n in keep]]=w;return W
def rnoise(n,fu,fv,seed,soft=.45):
    """noise that repeats at the edges: about fu bumps across and fv bumps down, spread 0, deviation 1"""
    r=np.random.default_rng(seed);k=np.fft.fftfreq(n)*n;X,Y=np.meshgrid(k,k);q=np.sqrt((X/fu)**2+(Y/fv)**2);a=np.exp(-((q-1)/soft)**2)+.35*np.exp(-((q-2)/.9)**2);a[0,0]=0;o=np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))*a).real;return (o/o.std()).astype('f4')
def tile_normal(h,size_u,size_v):   # h in metres on a repeating picture that covers size_u by size_v metres
    n=len(h);gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*size_u/n);gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*size_v/n);gx,gy=np.clip(gx,-1.8,1.8),np.clip(gy,-1.8,1.8);z=1/np.sqrt(1+gx*gx+gy*gy);return np.stack([-gx*z,gy*z,z],-1)*.5+.5
def cords(C,Nr,R,sides,flat=1.,k=0.):
    """many tubes at once. C (n,rows,3) middles, Nr which way is out, R (n,rows); the map's first quarter turn (u=.25) always faces out"""
    n,m=C.shape[:2];T=n_(np.gradient(C,axis=1));Nr=n_(Nr-T*(Nr*T).sum(-1,keepdims=True));L=np.cross(Nr,T);a=2*np.pi*np.arange(sides+1)/sides;co,si=np.cos(a),np.sin(a);rr=R[...,None]*(1+k*np.cos(3*a)[None,None])
    V=C[:,:,None]+(rr*co)[...,None]*L[:,:,None]+(rr*si*flat)[...,None]*Nr[:,:,None];N=n_(co[:,None]*L[:,:,None]*flat+si[:,None]*Nr[:,:,None]);s1=sides+1;i=np.arange(m-1)[:,None]*s1+np.arange(sides);f=np.stack([i,i+1,i+s1,i+1,i+s1+1,i+s1],-1).reshape(-1,3)
    f0=f;v0=V[0].reshape(-1,3);fn=np.cross(v0[f0[:,1]]-v0[f0[:,0]],v0[f0[:,2]]-v0[f0[:,0]]);f=f if (fn*N[0].reshape(-1,3)[f0[:,0]]).sum()>0 else f[:,::-1]
    F=(f[None]+np.arange(n)[:,None,None]*m*s1).reshape(-1,3);d=np.r_[0:m];ln=np.concatenate([np.zeros((n,1)),np.cumsum(np.linalg.norm(np.diff(C,axis=1),axis=-1),1)],1);U=np.stack([np.broadcast_to(np.arange(s1)/sides,(n,m,s1)),np.broadcast_to(ln[...,None],(n,m,s1))],-1);return V.reshape(-1,3),F,U.reshape(-1,2),N.reshape(-1,3)
def creep(sdf,p,flow,L,R,rows,seed,sink=.35,wander=.5,free=0.,wild=1.,noise=(3.,),taper=.75,head=.55):
    """roots that crawl over a solid: from p, the way flow(p, normal) says, L long and R thick. free: share of the length that lets go of the surface"""
    r=np.random.default_rng(seed);n=len(p);nz=[Noise(seed*3+i+1) for i in range(3)];p=p.astype(float).copy();C=[];M=[];d=None;st=(L/(rows-1))[:,None];g=slope(sdf,p);t=np.linspace(0,1,rows);prof=np.minimum(1,head+(1-head)*np.sin(np.minimum(t/.25,1)*np.pi/2))*(1-taper*smooth(t,.45,1.));dep=np.where(t<.12,-.5*(1-t/.12),0)-.55*smooth(t,.80,1.)*(free<=0)
    for i,u in enumerate(t):
        on=1-smooth(np.array(u),1-free-.12,1-free+.06) if free>0 else 1.
        for _ in range(2):g=slope(sdf,p);e=sdf(p.astype(f4))-(R*prof[i])*(sink+dep[i]*1.6);p=p-g*(np.clip(e,-.12,.12)*on)[:,None]
        C.append(p.copy());M.append(g);f=flow(p,g);f=f+wander*np.stack([z(p,noise[0]) for z in nz],-1);f=f-g*(f*g).sum(1,keepdims=True)*on
        if free>0:f=f+(1-on)*wild*(.6*g+.7*np.stack([z(p+9,noise[0]*2) for z in nz],-1))
        f=n_(f);d=f if d is None else n_(d*.45+f*.75);p=p+d*st
    return np.stack(C,1),np.stack(M,1),R[:,None]*prof
def wind(sdf,axis,n,L,R,rows,seed,turn=1.2,sink=.35,wander=.35,taper=.75,head=.55,reach=.35,span=(-.08,1.04),free=0.,wild=.10,freq=3.):
    """roots wound along a limb: evenly spread round it and down it, each pressed onto the solid. L: share of the limb each covers; free: share of its length that lets go"""
    r=np.random.default_rng(seed);C=curve(axis,60);T=n_(np.gradient(C,axis=0));u0=np.cross(T[0],[.13,.2,1.]);Fm=frame(T,n_(u0));A=np.array([f[0] for f in Fm]);B=np.array([f[1] for f in Fm]);t=np.linspace(0,1,rows);l=r.uniform(*L,n);k=(np.arange(n)+r.uniform(-.3,.3,n))/n;s0=span[0]+(span[1]-span[0]-l)*((k*7.13)%1);s=s0[:,None]+l[:,None]*t;a=(k*n*2.39996)[:,None]+r.choice([-1,1,1],n)[:,None]*turn*l[:,None]*(t-.5)*6.283*r.uniform(.3,1.,n)[:,None]+wander*np.sin(t*r.uniform(2,6,n)[:,None]+r.uniform(0,6.3,n)[:,None])
    x=np.clip(s,0,1)*59;i=np.minimum(x.astype(int),58);f=(x-i)[...,None];mix=lambda Q:Q[i]*(1-f)+Q[i+1]*f;ax=mix(C)+mix(T)*(s-np.clip(s,0,1))[...,None]*np.linalg.norm(np.diff(C,axis=0),axis=1).sum();rd=n_(np.cos(a)[...,None]*mix(A)+np.sin(a)[...,None]*mix(B));R=r.uniform(*R,n)[:,None]*np.minimum(1,head+(1-head)*np.sin(np.minimum(t/.25,1)*np.pi/2))*(1-taper*smooth(t,.45,1.))
    d=np.full(s.shape,.004)      # walk outward from the middle of the limb until its skin is met
    for _ in range(26):e=sdf((ax+rd*d[...,None]).astype(f4));d=np.clip(d-e*.8,.004,reach)
    dep=np.where(t<.12,-.9*(1-t/.12),0)-(.9*smooth(t,.82,1.) if free<=0 else 0);C_=ax+rd*(d+R*(sink+dep))[...,None];N=slope(sdf,C_.reshape(-1,3)).reshape(C_.shape)
    if free>0:o=smooth(t,1-free,1.)[None,:,None];C_=C_+o*wild*(rd*.6+.5*np.stack([Noise(seed+j)(C_*1.,freq) for j in range(3)],-1))
    return C_,n_(N*.7+rd*.3),R
def bake(FG,name,V,F,W,colour,n=1024,mat='hide',lift=None,scale=1.,N=None,**tex):
    """unwraps a mesh and paints it. colour(p, normal) gives (colour, height in metres, glow or None, roughness or None) for every spot"""
    m,i,uv=unwrap(V,F,n);N=normals(V,F) if N is None else N;Q,ok=spread(raster(uv,i,np.c_[V[m],N[m]],n));p=Q[...,:3].reshape(-1,3);nr=n_(Q[...,3:].reshape(-1,3));c,h,e,ro=colour(p,nr);h=h.reshape(n,n);cv=nd.gaussian_filter(h,6)-h;c=c.reshape(n,n,3)*(1-np.clip(cv*70,-.14,.42))[...,None];f=f'{FG.tag}-{name}'
    save(c,f+'-c.png');save(height_normal(h,Q[...,:3],scale),f+'-n.png');t=dict(c=f+'-c.png',n=f+'-n.png',rough=.9,metal=0,size=n,bumps=n,q=86);t.update(tex)
    if e is not None:save(e.reshape(n,n,3),f+'-e.png');t['e']=f+'-e.png'
    if ro is not None:ro=ro.reshape(n,n);save(np.stack([np.ones_like(ro),ro,np.zeros_like(ro)],-1),f+'-s.png');t['s']=f+'-s.png';t['shine']=256;t['rough']=1
    FG.tex[name]=t;FG.put(mat+'|'+name,V[m],i,uv,W[m],None,N[m])
def settle(FG,skip=(),n=14,far=.2,tint=(.90,1.05,1.12),low=.30,cards=()):
    """soft shade where things meet, kept in the corner colours; cards (thin leaves) neither cast nor take it"""
    al=[(k,q) for k,l in FG.p.items() for q in l if k.split('|')[1] not in (*cards,)];V=np.vstack([q[0] for k,q in al]);F=np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]);tr=bvh(V,F)
    for k,l in FG.p.items():
        if k.split('|')[1] in (*skip,*cards):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);l[i]=(X,F,N,U,W,np.asarray(C)*(low+(1-low)*np.clip(a*1.25,0,1))[:,None]**np.array(tint))
def done(FG,P):FG.out();json.dump(dict(up=P.UP,order=P.B),open(FG.tag+'-bones.json','w'));now('done')
