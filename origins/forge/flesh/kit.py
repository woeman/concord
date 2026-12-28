# shared tools for the realistic champions: skin painting, strand hair on cards, simulated cloth, tubes, output
import numpy as np,json
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
from scipy.spatial import cKDTree
n_=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
smooth=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def tris(q):
    o=[]
    for f in q:
        for i in range(1,len(f)-1):o.append((f[0],f[i],f[i+1]))
    return o
def normals(P,F):
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
    for k in range(3):np.add.at(N,F[:,k],fn)
    return n_(N)
class Noise:
    def __init__(s,seed):s.g=np.random.default_rng(seed).normal(size=(48,48,48)).astype('f4')
    def __call__(s,p,f,oct=1,fall=.5):
        o=0;a=1;t=0
        for k in range(oct):o=o+a*nd.map_coordinates(s.g,(p*f*2**k+7.3*k).reshape(-1,3).T,order=1,mode='grid-wrap').reshape(p.shape[:-1]);t+=a*a;a*=fall
        return o/np.sqrt(t)*1.6
def raster(UV,F,vals,n):
    out=np.full((n,n,vals.shape[1]),np.nan,'f4');T=UV*[n,n]-.5
    for f in F:
        a,b,c=T[f];lo=np.floor(np.minimum(np.minimum(a,b),c)-1).astype(int).clip(0,n-1);hi=np.ceil(np.maximum(np.maximum(a,b),c)+1).astype(int).clip(0,n-1)
        D=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(D)<1e-9:continue
        gx,gy=np.meshgrid(np.arange(lo[0],hi[0]+1),np.arange(lo[1],hi[1]+1));u=((b[1]-c[1])*(gx-c[0])+(c[0]-b[0])*(gy-c[1]))/D;v=((c[1]-a[1])*(gx-c[0])+(a[0]-c[0])*(gy-c[1]))/D;w=1-u-v
        e=min(.35,1.2/np.sqrt(abs(D)+1));k=(u>-e)&(v>-e)&(w>-e);ins=(u>=0)&(v>=0)&(w>=0);k&=ins|np.isnan(out[gy,gx,0])
        if k.any():out[gy[k],gx[k]]=u[k][:,None]*vals[f[0]]+v[k][:,None]*vals[f[1]]+w[k][:,None]*vals[f[2]]
    return out
def spread(R):
    ok=~np.isnan(R[...,0]);i=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True);return R[i[0],i[1]],ok
def height_normal(h,P,scale=1.):
    # h in metres on a texture whose texels stand at P: the slope in the texture's own directions
    du=np.linalg.norm(np.gradient(P,axis=1),axis=-1);dv=np.linalg.norm(np.gradient(P,axis=0),axis=-1);m=np.median(du[(du>1e-6)&(du<.02)]);du=np.clip(du,m*.25,m*4);dv=np.clip(dv,m*.25,m*4)
    gx=np.clip(np.gradient(h,axis=1)/du*scale,-1.6,1.6);gy=np.clip(np.gradient(h,axis=0)/dv*scale,-1.6,1.6);z=1/np.sqrt(1+gx*gx+gy*gy);return np.stack([-gx*z,gy*z,z],-1)*.5+.5
def save(a,f,size=None):
    im=Image.fromarray(np.clip(a*255+.5,0,255).astype('u1'))
    if size:im=im.resize((size,size),Image.LANCZOS)
    im.save(f)
def bvh(P,F):
    from mathutils.bvhtree import BVHTree;return BVHTree.FromPolygons([tuple(p) for p in P],[tuple(map(int,f)) for f in F])
def ambient(P,N,F,trees,n=48,far=.30,seed=1):
    r=np.random.default_rng(seed);d=n_(r.normal(size=(n,3)));o=np.zeros(len(P))
    for i in range(len(P)):
        v=d[(d@N[i])>.08];p=P[i]+N[i]*.003;h=0
        for q in v:
            for t in trees:
                x=t.ray_cast(tuple(p),tuple(q),far)
                if x[0] is not None:h+=1-x[3]/far;break
        o[i]=1-h/max(1,len(v))
    return o
# ------------------------------------------------------------------ hair: four kinds of lock on one sheet, root at the top
def atlas(file,seed=3,n=1024,kinds=('wave','loose','curl','fur')):
    r=np.random.default_rng(seed);S=2;w=n//4;out=np.zeros((n,n),'f4');al=np.zeros((n,n),'f4')
    for k,kind in enumerate(kinds):
        im=Image.new('LA',(w*S,n*S),(120,0));d=ImageDraw.Draw(im);m={'wave':170,'loose':74,'curl':120,'fur':120}[kind]
        L=np.linspace(0,1,70);amp={'wave':.055,'loose':.08,'curl':.10,'fur':.03}[kind];fq={'wave':1.6,'loose':1.3,'curl':2.7,'fur':.8}[kind];ph=r.uniform(0,6)
        groups=[(r.uniform(-.24,.24),r.uniform(-.7,.7),r.uniform(.75,1.)) for _ in range({'wave':5,'loose':7,'curl':3,'fur':9}[kind])]
        for i in range(m):
            q=i/m;g=groups[r.integers(len(groups))];x0=r.uniform(-.40,.40);len_=g[2]*r.uniform(.72,1.) if kind!='fur' else r.uniform(.45,1.)
            t=L*len_+(1-L)*(abs(r.normal())*.035 if kind!='fur' else r.uniform(0,.22));pull=smooth(t,0,.75)*.80;x=x0*(1-pull)+g[0]*pull+amp*np.sin(6.283*fq*t+ph+g[1])*smooth(t,0,.3)+r.normal()*.03*t+.012*np.sin(30*t+i)*(kind!='fur')
            if kind=='curl':x=x0*(1-pull)*.8+g[0]*.5*pull+amp*np.sin(6.283*fq*t+ph+g[1]*1.3+x0*3.)*smooth(t,0,.2)
            c=int(np.clip(40+150*q**1.3+r.normal()*34,14,250));X=(x*.96+.5)*w*S;Y=(.004+t*.985)*n*S
            for a in range(0,69,3):wd=max(1,int(round((3.0 if kind!='fur' else 2.7)*S*(1-.8*(a/69)**2)*.62)));d.line([(X[j],Y[j]) for j in range(a,min(70,a+4))],fill=(int(c*(.86+.14*np.sin(6.283*fq*t[a]*1.+ph+1.2))),255),width=wd)
        a=np.asarray(im.resize((w,n),Image.LANCZOS)).astype('f4')/255;out[:,k*w:(k+1)*w]=a[...,0];al[:,k*w:(k+1)*w]=a[...,1]
    ok=al>.5;i=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True);c=np.where(al>.35,out,nd.gaussian_filter(out[i[0],i[1]],2));v=np.linspace(0,1,n)[:,None]
    c=np.clip(c*1.05,0,1);rgb=np.stack([c,c,c],-1);save(np.concatenate([rgb,np.clip(al*1.25,0,1)[...,None]],-1),file+'-c.png')
    g=np.gradient(nd.gaussian_filter(c,(3,.7)),axis=1)*3.2;z=1/np.sqrt(1+g*g);save(np.stack([-g*z*.5+.5,np.full_like(g,.5),z*.5+.5],-1),file+'-n.png')
def cards(roots,nor,flow,length,width,tone,tree,kind=0,seg=6,lift=.5,grav=.5,gap=.010,wave=.0,seed=0,soft=.65,vary=.16,cup=.25):
    """one bent strip a lock. flow: which way it leaves the skin; it falls, keeps off the body, and is lit like the coat it lies in"""
    r=np.random.default_rng(seed);P=[];N=[];U=[];F=[];C=[];R=[];k0=0
    for i in range(len(roots)):
        L=length[i]*r.uniform(.8,1.2);w=width[i]*r.uniform(.8,1.25);nn=nor[i];d=n_(flow[i]+nn*lift+r.normal(size=3)*.10);p=roots[i]-nn*.004;st=L/seg;pts=[p.copy()];ns=[nn]
        ph=r.uniform(0,6.28);g_=gap*r.uniform(.4,1.7)
        for s in range(seg):
            d=n_(d+np.array([0,-1.,0])*grav*(s+1)/seg);p=p+d*st;h=tree.find_nearest(tuple(p)) if tree else (None,)
            if h[0] is not None:
                q=np.array(h[0]);m=np.array(h[1]);sd=(p-q)@m
                if sd<g_ and np.linalg.norm(p-q)<.12:p=p+m*(g_-sd);d=n_(d-m*min(0,d@m));
                if np.linalg.norm(p-q)<.10:nn=n_(nn*.4+m*.6)
            pts.append(p.copy());ns.append(nn)
        pts=np.array(pts);ns=np.array(ns);t=n_(np.gradient(pts,axis=0));lat=n_(np.cross(t,ns));up=n_(np.cross(lat,t));s=np.linspace(0,1,seg+1)
        pts=pts+lat*(wave*w*np.sin(s*7+ph))[:,None]*s[:,None];K=kind if np.isscalar(kind) else kind[i];flip=r.random()<.5;ww=w*(.70+.5*np.sin(np.pi*np.clip(s*.75+.12,0,1)))
        c=np.asarray(tone[i] if np.ndim(tone)>1 else tone,float)*r.uniform(1-vary,1+vary)*np.array([1+.10*r.normal()*.5,1,1-.10*r.normal()*.5])
        for a in range(seg+1):
            for j,u in enumerate((-1,0,1)):
                P.append(pts[a]+lat[a]*u*ww[a]*.5-up[a]*cup*ww[a]*.5*abs(u));N.append(n_(up[a]*(1-soft)+ns[a]*soft+lat[a]*u*.35));uu=(u+1)/2;uu=1-uu if flip else uu;U.append(((K+.03+.94*uu)/4,.004+s[a]*.99));C.append(c*(.55+.45*smooth(s[a],0,.45)));R.append(i)
        for a in range(seg):
            for j in range(2):o=k0+a*3+j;F+=[(o,o+1,o+3),(o+1,o+4,o+3)]
        k0+=(seg+1)*3
    return np.array(P),np.array(F),np.array(N),np.array(U),np.clip(np.array(C),0,1),np.array(R)
def scatter(P,F,mask,gap,seed=0,over=14):
    # points spread evenly over the faces whose corners carry mask>0 (mask thins them)
    r=np.random.default_rng(seed);A=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)/2*(mask[F].min(1)>.02);n=int(A.sum()/(gap*gap)*over);f=r.choice(len(F),n,p=A/A.sum());u=r.random((n,2));u=np.where(u.sum(1,keepdims=True)>1,1-u,u);b=np.c_[1-u.sum(1),u];p=np.einsum('ij,ijk->ik',b,P[F[f]]);m=(b*mask[F[f]]).sum(1);k=r.random(n)<m;p,f,b=p[k],f[k],b[k]
    T=cKDTree(p);dead=np.zeros(len(p),bool);out=[]
    for i in range(len(p)):
        if not dead[i]:out.append(i);dead[T.query_ball_point(p[i],gap)]=True
    return p[out],f[out],b[out]
# ------------------------------------------------------------------ tubes
def frame(T,u0=None):
    out=[];u=np.cross(T[0],[0,1,.03]) if u0 is None else u0;u=n_(u if np.linalg.norm(u)>.1 else np.cross(T[0],[1,0,0]))
    for t in T:u=n_((u0 if u0 is not None else u)-t*((u0 if u0 is not None else u)@t));out.append((u,np.cross(t,u)))
    return out
def tube(C,R,sides=12,ridge=None,flat=1.,cap=True,u0=None):
    C=np.asarray(C,float);T=n_(np.gradient(C,axis=0));Fm=frame(T,u0);P=[];UV=[];m=len(C)
    for i in range(m):
        for j in range(sides+1):a=2*np.pi*j/sides;r=R[i]*(1+(ridge(i/(m-1),a) if ridge else 0));P.append(C[i]+r*(np.cos(a)*Fm[i][0]+flat*np.sin(a)*Fm[i][1]));UV.append((j/sides,i/(m-1)))
    F=[];q=sides+1
    for i in range(m-1):
        for j in range(sides):a=i*q+j;F+=[(a,a+1,a+q),(a+1,a+q+1,a+q)]
    P=np.array(P);UV=np.array(UV)
    if cap:
        for i,s in ((0,1),(m-1,-1)):
            c=len(P);P=np.vstack([P,C[i]]);UV=np.vstack([UV,(.5,i/(m-1))])
            for j in range(sides):a=i*q+j;F.append((c,a+1,a) if s>0 else (c,a,a+1))
    F=np.array(F);N=normals(P,F);e=[(i*q,i*q+sides) for i in range(m)]
    for a,b in e:N[a]=N[b]=n_(N[a]+N[b])
    return P,F,UV,N
def bez(p,n=20):
    from math import comb
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None];k=len(p)-1;return sum(comb(k,i)*t**i*(1-t)**(k-i)*p[i] for i in range(k+1))
def orient(P,F):    # a small closed shape, turned to face outwards
    F=np.array(F);c=P.mean(0);s=np.einsum('ij,ij->i',np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),P[F].mean(1)-c);F[s<0]=F[s<0][:,::-1];return F
def boss(r,n=40,flat=.5):
    from scipy.spatial import ConvexHull
    i=np.arange(n);y=1-2*(i+.5)/n;a=i*2.39996;q=np.sqrt(1-y*y);v=np.c_[np.cos(a)*q,np.sin(a)*q,y*flat]*r;return v,orient(v,ConvexHull(v).simplices)
# ------------------------------------------------------------------ cloth, by Blender's own simulation
def drape(P,F,pin,colliders,frames=45,steps=8,stiff=6.,mass=.25,thick=.006,gravity=1.):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;Z=lambda V:[(x,-z,y) for x,y,z in V];s.gravity=(0,0,-9.8*gravity)
    def add(n,V,f):m=bpy.data.meshes.new(n);m.from_pydata(Z(V),[],[tuple(map(int,q)) for q in f]);o=bpy.data.objects.new(n,m);s.collection.objects.link(o);return o
    for i,(V,f) in enumerate(colliders):o=add('c%d'%i,V,f);o.modifiers.new('c','COLLISION');o.collision.thickness_outer=thick;o.collision.cloth_friction=12
    o=add('cloth',P,F);g=o.vertex_groups.new(name='pin')
    for i,w in enumerate(pin):
        if w>0:g.add([i],float(w),'REPLACE')
    c=o.modifiers.new('c','CLOTH');t=c.settings;t.vertex_group_mass='pin';t.quality=steps;t.mass=mass;t.tension_stiffness=t.compression_stiffness=stiff*3;t.shear_stiffness=stiff;t.bending_stiffness=.35;t.air_damping=2.5;c.collision_settings.distance_min=thick;c.collision_settings.use_self_collision=True;c.collision_settings.self_distance_min=.004;c.point_cache.frame_end=frames
    s.frame_end=frames
    for f in range(1,frames+1):s.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;V=np.array([v.co[:] for v in e.vertices]);return np.c_[V[:,0],V[:,2],-V[:,1]]
# ------------------------------------------------------------------ out
class Figure:
    def __init__(s,tag,B,J):s.tag=tag;s.B=B;s.J=J;s.p={};s.tex={}
    def bone(s,n,k):W=np.zeros((k,len(s.B)));W[:,s.B.index(n)]=1;return W
    def put(s,mat,P,F,UV=None,W=None,C=None,N=None):
        P=np.asarray(P,float);F=np.asarray(F,int);assert F.max()<len(P),(mat,F.max(),len(P));N=normals(P,F) if N is None else N;W=s.bone(W,len(P)) if isinstance(W,str) else W;W=np.asarray(W);W=W[None] if W.ndim==1 else W;W=np.repeat(W,len(P),0) if len(W)==1 else W
        C=np.ones((len(P),3)) if C is None else np.broadcast_to(np.asarray(C,float),(len(P),3));s.p.setdefault(mat,[]).append((P,F,N,np.zeros((len(P),2)) if UV is None else UV,W,C))
        for q in s.p[mat][-1][2:]:assert len(q)==len(P),(mat,len(P),[len(z) for z in s.p[mat][-1]])
    def out(s):
        man=[]
        for k,L in s.p.items():
            off=0;Q=[[] for _ in range(6)]
            for P,F,N,U,W,C in L:
                for q,v in zip(Q,(P,F+off,N,U,W,C)):q.append(v)
                off+=len(P)
            P,F,N,U,W,C=map(np.vstack,Q);use=np.unique(F);m=np.zeros(len(P),int);m[use]=range(len(use));F=m[F];P,N,U,W,C=[z[use] for z in (P,N,U,W,C)]
            o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w=w/w.sum(1,keepdims=True);o[w<=0]=0;f=f'{s.tag}-'+k.replace('|','-').replace(' ','_');C=np.clip(C,0,1);C=np.where(C<=.04045,C/12.92,((C+.055)/1.055)**2.4)
            for e,a,t in (('P',P,'<f4'),('N',N,'<f4'),('U',U,'<f4'),('J',o,'<u2'),('W',w,'<f4'),('C',C,'<f4'),('F',F,'<u4')):a.astype(t).tofile(f+'.'+e)
            man.append(dict(key=k,file=f,verts=len(P),tris=len(F)))
        json.dump(dict(parts=man,joints={b:list(map(float,v)) for b,v in s.J.items()},tex=s.tex),open(s.tag+'.json','w'));print({m['key']:m['tris'] for m in man},sum(m['tris'] for m in man))
