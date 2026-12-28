# Costume and arms, made to measure. A shell is cut from the body's own surface along an exact line and lifted off it, so armour, straps and
# clinging stone always fit and bend with him. Everything is written into kit.Figure as parts named "finish|map".
from kit import *
from scipy.spatial import cKDTree
G_=lambda *c:np.array(c,float)/255
class Surface:
    """the body as something to cut from: corners, faces, skin weights, and any measure along it"""
    def __init__(s,V,F,W,**m):s.V=V;s.F=F;s.W=W;s.N=normals(V,F);s.m=m
    def tree(s):
        if not hasattr(s,'_t'):s._t=bvh(s.V,s.F)
        return s._t
    def part(s,mask):F=s.F[mask[s.F].all(1)];u=np.unique(F);k=np.zeros(len(s.V),int);k[u]=range(len(u));o=Surface(s.V[u],k[F],s.W[u],**{a:b[u] for a,b in s.m.items()});o.N=s.N[u];return o
    def finer(s,times=1,soft=.5):    # each face in four, then eased, so a cut edge and a lifted plate look turned rather than faceted
        V,F,W,M=s.V,s.F,s.W,dict(s.m)
        for _ in range(times):
            E=np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);u,i=np.unique(E,axis=0,return_inverse=True);i=i.ravel();n=len(V);k=len(F);a,b,c=[n+i[j*k:(j+1)*k] for j in range(3)];mid=lambda A:np.concatenate([A,(A[u[:,0]]+A[u[:,1]])/2])
            V,W=mid(V),mid(W);M={q:mid(z) for q,z in M.items()};F=np.vstack([np.c_[F[:,0],a,c],np.c_[a,F[:,1],b],np.c_[c,b,F[:,2]],np.c_[a,b,c]])
        o=Surface(V,F,W,**M);return o.eased(3,soft) if times else o
    def eased(s,n=3,k=.5):
        import scipy.sparse as sp
        E=np.vstack([s.F[:,[0,1]],s.F[:,[1,2]],s.F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(s.V),)*2).tocsr();A.data[:]=1;d=np.maximum(np.asarray(A.sum(1)).ravel(),1)[:,None];V=s.V
        for _ in range(n):V=V+k*(A@V/d-V);V=V-(k*.95)*(A@V/d-V)*1.02
        s.V=V;s.N=normals(V,s.F);return s
    def cut(s,f):    # keeps the side where f>0, cutting faces along the line f=0; loops are the cut edge, in order
        F=s.F;g=f[F]>0;c=g.sum(1);keep=F[c==3];new=[];ed={};V,W,N=[s.V],[s.W],[s.N];M={k:[v] for k,v in s.m.items()};n=len(s.V);add=[]
        def at(a,b):
            k=(min(a,b),max(a,b))
            if k not in ed:ed[k]=n+len(add);add.append((a,b,f[a]/(f[a]-f[b])))
            return ed[k]
        rim=[]
        for t,q in zip(F[(c==1)|(c==2)],g[(c==1)|(c==2)]):
            one=q.sum()==1;i=int(np.where(q==one)[0][0]);a,b,d=t[i],t[(i+1)%3],t[(i+2)%3];x,y=at(a,b),at(a,d)
            if one:new.append((a,x,y));rim.append((x,y))
            else:new+=[(x,b,d),(x,d,y)];rim.append((y,x))
        if add:
            a,b,t=map(np.array,zip(*add));t=t[:,None];mix=lambda A:A[a]*(1-(t if A.ndim>1 else t[:,0]))+A[b]*(t if A.ndim>1 else t[:,0]);V.append(mix(s.V));W.append(mix(s.W));N.append(n_(mix(s.N)))
            for k in M:M[k].append(mix(s.m[k]))
        F=np.vstack([keep]+([np.array(new)] if new else []));V,W,N=map(np.concatenate,(V,W,N));M={k:np.concatenate(v) for k,v in M.items()};nx=dict(rim);loops=[]
        while nx:
            a=next(iter(nx));L=[a]
            while L[-1] in nx:L.append(nx.pop(L[-1]))
            loops.append(np.array(L))
        o=Surface(V,F.astype(int),W,**M);o.N=N;o.loops=[l for l in loops if len(l)>4];return o
    def split(s,L):return s.V[L]
def tidy(L):    # a run of points spaced evenly
    k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))];return k
class Smith:
    def __init__(s,FG,B,fat=1.):s.FG=FG;s.B=B;s.fat=fat      # fat: how much thicker than life every run of metal edging is
    def shell(s,Q,mat,tone,off=.006,th=.004,uv=6.,rim=None,rimmat=None,rimtone=None,bulge=None,W=None,inside=True):
        """Q: a cut Surface, lifted by off (a number or one a corner) with a turned-in edge; rim: thickness of a bead run along every cut edge"""
        o=np.broadcast_to(np.asarray(off,float),(len(Q.V),)).copy();P=Q.V+Q.N*o[:,None];w=Q.W if W is None else (s.FG.bone(W,len(P)) if isinstance(W,str) else W);c=np.arctan2(P[:,0]-P[:,0].mean()*0,P[:,2])*.16;U=np.c_[c,P[:,1]]*uv;N=normals(P,Q.F);s.FG.put(mat,P,Q.F,U,w,tone,N)
        for L in getattr(Q,'loops',[]):
            if tidy(Q.V[L])[-1]<.16:continue
            a=P[L];b=a-N[L]*(th+.0)-0;m=len(L);F=[]
            for i in range(m-1):F+=[(i,i+1,m+i),(i+1,m+i+1,m+i)]
            F=np.array(F);X=np.vstack([a,b]);out=n_(np.cross(np.gradient(a,axis=0),N[L]));nn=normals(X,F);
            if (nn[:m]*out).sum()<0:pass
            for f in (F,):s.FG.put(mat,X,f,np.vstack([U[L],U[L]]),np.vstack([w[L],w[L]]),tone if np.ndim(tone)<2 else np.vstack([tone[L]]*2),nn)
            if rim:s.bead(a-N[L]*rim*.3,rim,rimmat or mat,rimtone if rimtone is not None else tone,w[L])
        return P,N,w
    def bead(s,pts,r,mat,tone,W,sides=6,closed=None,twist=0,step=None):
        if mat.startswith('metal'):r=r*s.fat
        pts=np.asarray(pts,float);k=tidy(pts);n=max(6,int(k[-1]/(step or max(.007,r*3))));t=np.linspace(0,k[-1],n);C=np.stack([np.interp(t,k,pts[:,i]) for i in range(3)],1);cl=np.linalg.norm(pts[0]-pts[-1])<1e-4 if closed is None else closed
        C=nd.gaussian_filter1d(C,1.2,axis=0,mode='wrap' if cl else 'nearest')
        if cl:C[-1]=C[0]
        w=np.stack([np.interp(t,k,W[:,i]) for i in range(W.shape[1])],1) if not isinstance(W,str) else None
        ridge=(lambda q,a:.18*np.sin(a*2+q*twist)) if twist else None;P,F,U,N=tube(C,np.full(n,r),sides,ridge,cap=not cl);j=np.r_[np.repeat(np.arange(n),sides+1),[0,n-1] if not cl else []].astype(int);s.FG.put(mat,P,F,U*[1,k[-1]*12],W if w is None else w[j],tone,N)
    def scales(s,pts,nor,down,W,size,mat,tone,vary=.10,lift=.0035,tilt=.16,seed=0,point=.0,rows=5,cols=5):
        """one curved plate a point, laid like roof tiles; size (width, height)"""
        r=np.random.default_rng(seed);n=len(pts);w,h=[np.broadcast_to(np.asarray(q,float),(n,)) for q in size];u=np.linspace(-1,1,cols);v=np.linspace(0,1,rows) if rows!=4 else np.array([0,.58,.87,1.]);d=n_(down-nor*(down*nor).sum(1,keepdims=True));lat=np.cross(d,nor);P=[];N=[];C=[]
        T=np.broadcast_to(np.asarray(tone,float),(n,3))*(1+vary*r.normal(size=(n,1)))
        for j in v:
            half=np.sqrt(max(0,1-max(0,(j-.55)/.45)**2)) if point==0 else 1-max(0,(j-.45)/.55)**1.4;half=max(half,.12 if rows!=4 else .42)
            for i in u:
                x=i*half;bul=(1-x*x)*.10+.07*np.sin(np.pi*min(1,j*1.05))+.055*np.exp(-(x/.13)**2)*(j<.9);P.append(pts+lat*(x*w*.5)[:,None]+d*((j-.12)*h)[:,None]+nor*(lift+bul*w+j*h*tilt)[:,None]);N.append(n_(nor+lat*(x*.75)+d*(.55*(j-.45))-lat*(.5*np.sign(x)*np.exp(-((abs(x)-.13)/.1)**2)*(j<.9))));C.append(T*(.50+.5*smooth(j,.10,.55))*(1-.16*abs(x)**3))
        k=rows*cols;P=np.array(P).transpose(1,0,2).reshape(-1,3);N=np.array(N).transpose(1,0,2).reshape(-1,3);C=np.array(C).transpose(1,0,2).reshape(-1,3);f=np.array([q for a in range(rows-1) for b in range(cols-1) for q in ((a*cols+b,a*cols+b+1,(a+1)*cols+b),(a*cols+b+1,(a+1)*cols+b+1,(a+1)*cols+b))]);F=(f[None]+np.arange(n)[:,None,None]*k).reshape(-1,3)
        fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
        if (fn*N[F[:,0]]).sum()<0:F=F[:,::-1]
        U=np.tile(np.array([(i*.5+.5,j) for j in v for i in u])*.35,(n,1))+np.repeat(r.random((n,2)),k,0);s.FG.put(mat,P,F,U,np.repeat(W,k,0),C,N)
    def tube(s,C,R,mat,W,tone,sides=12,ridge=None,flat=1.,uv=(1,1),u0=None,shade=None):
        P,F,U,N=tube(C,R,sides,ridge,flat,u0=u0);t=U[:,1:2]
        if callable(tone):tone=tone(U[:,1])
        s.FG.put(mat,P,F,U*uv,W,tone,N);return P,F
    def lathe(s,prof,origin,axis,mat,W,tone,sides=24,uv=(4,8),front=None):    # prof: (along, radius) pairs turned about an axis
        prof=np.array(prof,float);ax=n_(np.array(axis,float));u=n_(np.cross(ax,front if front is not None else ([0,0,1] if abs(ax[2])<.9 else [1,0,0])));v=np.cross(ax,u);A=np.linspace(0,2*np.pi,sides+1);P=(np.asarray(origin)+prof[:,None,0:1]*ax+prof[:,None,1:2]*(np.cos(A)[:,None]*u+np.sin(A)[:,None]*v)).reshape(-1,3);m=sides+1;F=np.array([q for i in range(len(prof)-1) for j in range(sides) for q in ((i*m+j,i*m+j+1,(i+1)*m+j),(i*m+j+1,(i+1)*m+j+1,(i+1)*m+j))])
        k=tidy(prof);U=np.c_[np.tile(A/6.283,len(prof))*uv[0],np.repeat(k,m)*uv[1]];N=normals(P,F);c=np.asarray(origin)+((P-origin)@ax)[:,None]*ax
        if ((P-c)*N).sum()<0:F=F[:,::-1];N=-N
        for i in range(len(prof)):N[i*m]=N[i*m+sides]=n_(N[i*m]+N[i*m+sides])
        s.FG.put(mat,P,F,U,W,tone,N)
    def flat(s,sd,box,step,th,slope,place,mat,W,tone,edge=None,edgetone=None,uv=6.,boss=None):
        """a plate given by a distance field in its own plane (inside negative), as thick as th and ground down to a sharp edge by slope. place: (x,y,z) of the plate to the figure"""
        xs=np.arange(box[0],box[2]+step,step);ys=np.arange(box[1],box[3]+step,step);X,Y=np.meshgrid(xs,ys);V=np.c_[X.ravel(),Y.ravel(),np.zeros(X.size)];n=len(xs);i=np.arange(X.size).reshape(X.shape);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();F=np.vstack([np.c_[a,b,d],np.c_[a,d,c]]);f=-sd(X.ravel(),Y.ravel());Q=Surface(V,F,np.zeros((len(V),1)),d=f).cut(f);u=np.unique(Q.F);k=np.zeros(len(Q.V),int);k[u]=range(len(u));p=Q.V[u];F=k[Q.F];dd=np.maximum(-sd(p[:,0],p[:,1]),0);z=th*(1-np.exp(-dd*slope/th))
        if boss is not None:z=z+boss(p[:,0],p[:,1])*np.minimum(1,dd/.004)
        for sg in (1,-1):
            P=p.copy();P[:,2]=z*sg;R=place(P);f_=F if sg>0 else F[:,::-1];N=normals(R,f_);c=np.broadcast_to(np.asarray(tone,float),(len(P),3)).copy()
            if edge:m=np.exp(-(dd/edge)**2)[:,None];c=c*(1-m)+np.asarray(edgetone)*m
            if (N@n_(place(np.array([[0,0,1.]]))-place(np.zeros((1,3))))[0]).sum()*sg<0:f_=f_[:,::-1];N=-N
            s.FG.put(mat,R,f_,p[:,:2]*uv,W,c,N)
# ---------------------------------------------------------------- stuffs: small tiling pictures shared by the parts
def stuffs(tex,seed=2,n=512,tarnish=1.,tag=''):    # tarnish: how blotchy the metal is, 0 to 1. Each star keeps its own metal pictures, so stars can be built side by side
    r=np.random.default_rng(seed);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));b1,b2,b3,b4=g(2),g(14),g(.8),g(40)
    def bump(h,k):gx,gy=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k,(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k;z=1/np.sqrt(1+gx**2+gy**2);return np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1)
    pt=r.random((260,2))*n;pt=np.vstack([pt+[i*n,j*n] for i in (-1,0,1) for j in (-1,0,1)]);d=cKDTree(pt).query(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2))[0].reshape(n,n);ham=np.minimum(d,22)**2/22
    scr=np.zeros((n,n));from PIL import Image,ImageDraw;im=Image.new('L',(n,n));D=ImageDraw.Draw(im)
    for _ in range(150):x,y,a,l=r.random()*n,r.random()*n,r.normal()*.5+.6,r.uniform(8,50);D.line([(x,y),(x+np.cos(a)*l,y+np.sin(a)*l)],fill=int(r.uniform(60,220)))
    scr=np.asarray(im)/255.;tar=tarnish*smooth(b2*.7+b4*.6,.1,1.7);save(np.stack([.97-.40*tar+.03*b3+.05*scr,.95-.36*tar+.03*b3+.05*scr,.92-.27*tar+.03*b3+.05*scr],-1),tag+'metal-c.png');save(bump(ham*.55+.10*b1-1.1*scr,.12),tag+'metal-n.png');save(np.stack([np.ones((n,n)),np.clip(.30+.30*tar+.04*b1-.05*scr,.16,.9),1-.45*smooth(tar,.5,1)],-1),tag+'metal-s.png')
    tex['metal']=dict(c=tag+'metal-c.png',n=tag+'metal-n.png',s=tag+'metal-s.png',size=512,bumps=384)
    # engraved bronze: vines that run along the level lines of a smooth field, raised, with dark old wax lying in the ground between them
    q=g(15)*1.25+g(30)*.8;ln=np.abs(q%1-.5);vine=np.exp(-((.5-ln)/.13)**2);q2=g(6);leaf=np.exp(-((np.abs(q2%1.4-.7))/.13)**2)*(ln<.27)*.75;up=nd.gaussian_filter(np.maximum(vine,leaf),1.0,mode='wrap');lo=(1-up)
    save(np.clip(np.stack([1.02-.60*lo-.14*tar,1.0-.62*lo-.14*tar,.97-.62*lo-.12*tar],-1)+.03*b3[...,None],0,1),tag+'engraved-c.png');save(bump(up*7+.10*b1,.22),tag+'engraved-n.png');save(np.stack([np.ones((n,n)),np.clip(.30+.30*lo+.15*tar,.16,.9),1-.35*lo],-1),tag+'engraved-s.png')
    tex['engraved']=dict(c=tag+'engraved-c.png',n=tag+'engraved-n.png',s=tag+'engraved-s.png',size=512,bumps=384)
    # a fringe: twisted cords hanging from a woven edge, each its own length
    fw,fh=1024,192;cw=8;nc=fw//cw;k=np.repeat(np.arange(nc),cw);xx=(np.arange(fw)%cw+.5)/cw*2-1;ln_=np.repeat(.80+.20*r.random(nc)-.22*(r.random(nc)>.9),cw);yy=(np.arange(fh)[:,None]+.5)/fh;sh=np.sqrt(np.clip(1-xx**2,0,1))[None]*(.80+.20*np.sin(yy*90+xx*2.2+np.repeat(r.random(nc)*6,cw)));tn=np.repeat(r.uniform(.72,1.05,nc),cw)[None];al=((yy<ln_)&(np.abs(xx)<.80)|(yy<.07))*1.;top_=np.exp(-(yy/.10)**2)
    save(np.dstack([np.clip((.35+.65*sh)*tn*(1-.30*yy)*(1-.35*top_),0,1)[...,None]*np.array([1,.96,.90]),al]),'fringe-c.png');save(np.dstack([.5+.42*np.broadcast_to(xx,(fh,fw)),np.full((fh,fw),.5),np.full((fh,fw),.86)]),'fringe-n.png');tex['fringe']=dict(c='fringe-c.png',n='fringe-n.png',rough=.9,metal=0,mask=1,size=512,bumps=256)
    save(np.clip(.80+.05*b1+.10*b2+.03*b3,0,1)[...,None]*np.ones(3),'leather-c.png');save(bump(.8*b1+.4*b3+2*b2,.22),'leather-n.png');tex['leather']=dict(c='leather-c.png',n='leather-n.png',rough=.60,metal=0,size=256)
    y=np.arange(n)[:,None]/n;st=nd.gaussian_filter(r.normal(size=(n,n)),(46,.9),mode='wrap');st/=st.std();s2=nd.gaussian_filter(r.normal(size=(n,n)),(70,5),mode='wrap');s2/=s2.std();save(np.clip(.70+.17*st+.12*s2,.12,1)[...,None]*np.array([1,.985,.97]),'hair-c.png');save(bump(st*1.0+s2*2.2,.50),'hair-n.png');tex['hair']=dict(c='hair-c.png',n='hair-n.png',rough=.66,metal=0,size=256)
    save(np.clip(.78+.08*st+.10*s2+.04*b1,0,1)[...,None]*np.ones(3),'wood-c.png');save(bump(st*.5+s2,.3),'wood-n.png');tex['wood']=dict(c='wood-c.png',n='wood-n.png',rough=.55,metal=0,size=256)
    pit=np.clip(b1-1.1,0,2);save(np.clip(np.stack([.84+.05*b2+.06*b4+.035*b3-.10*pit,.83+.05*b2+.055*b4+.035*b3-.10*pit,.81+.05*b2+.04*b4+.035*b3-.10*pit],-1),0,1),'stone-c.png');save(bump(b2*2.4+b1*.5+b3*.35-1.6*pit,.30),'stone-n.png');tex['stone']=dict(c='stone-c.png',n='stone-n.png',rough=.93,metal=0,size=256)
    ph=y*26;saw=ph%1;ring=smooth(saw,0,.75)*smooth(1-saw,0,.12)*(1-smooth(y,.35,.75));save(np.clip((.74+.22*ring+.05*st)[...,None]*np.array([1,.97,.92]),0,1),'horn-c.png');save(bump(3.0*ring*np.ones((1,n))+.25*st,.5),'horn-n.png');tex['horn']=dict(c='horn-c.png',n='horn-n.png',rough=.40,metal=0,size=256)
# ---------------------------------------------------------------- woven patterns: madder red on cream, in bands
def weave(file,w,h,bands,ground,red,dark,seed=4,fray=.02,wear=.5,border=None,size=1024,tex=None,name='cloth',rep=24):
    """bands: (top, bottom, kind) down the cloth, 0 to 1. kinds: line, diamonds, rings, stars, steps, waves, keys, dots, solid. border adds the same down both sides"""
    r=np.random.default_rng(seed);U,V=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(h,w)),s_,mode='wrap'));s1,s2,big=g((1,22)),g((22,1)),g(40);thr=np.sin(U*w*np.pi/2.5)*np.where(np.floor(V*h/2.5)%2,1,-1);R=np.zeros((h,w));Dk=np.zeros((h,w))
    fld=nd.zoom((lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(h//4,w//4)),2.6*(h/768),mode='wrap')),4,order=1);fld=np.pad(fld,((0,h-fld.shape[0]),(0,w-fld.shape[1])),mode='edge')
    def motif(kind,a,b):     # a runs along the band in cells, b across it 0..1
        u=a%1;x,y=(u-.5)*2,(b-.5)*2;rr=np.hypot(x,y);an=np.arctan2(y,x);k=np.floor(a)
        if kind=='solid':return np.ones_like(x),0*x
        if kind=='sparse':return (np.abs(fld*.55%1-.5)<np.clip(.13+.10*big,0,.24))*1.,0*x
        if kind=='vines':return (np.abs(fld%1-.5)<.27)*1.,0*x
        if kind=='line':return (np.abs(y)<.55)*1.,0*x
        if kind=='diamonds':m=np.abs(x)+np.abs(y);return ((m<.92)&(m>.62)|(m<.32))*1.,((m>=.32)&(m<.42))*1.
        if kind=='rings':return ((rr<.88)&(rr>.62)|(rr<.24))*1.,((rr<.46)&(rr>.36))*1.
        if kind=='stars':return ((rr<.92*(.60+.40*np.cos(8*an)))&(rr>.20))*1.,(rr<.15)*1.
        if kind=='steps':q=np.floor(np.abs(x)*4)/4;return (y>q*2-1.)*1.,0*x
        if kind=='waves':return (np.abs(y-.55*np.sin(x*np.pi))<.28)*1.,0*x
        if kind=='keys':return ((np.abs(x)<.72)&(np.abs(y)<.8)&~((np.abs(x)<.42)&(y>-.45)&(y<.8))|((np.abs(x)<.14)&(y>-.1)&(y<.8)))*1.,0*x
        if kind=='dots':return (rr<.42)*1.,0*x
        if kind=='checks':return (((a*2).astype(int)+(b*2).astype(int))%2)*1.,0*x
    for a,b,kind in bands:
        if kind=='vines':     # a broken scrolling pattern, more red than cream at the top and thinning downwards
            m=(V>=a)&(V<b);t_=(V-a)/(b-a);R=np.where(m,(np.abs(fld%1-.5)<.40-.27*t_)*1.,R);continue
        m=(V>=a)&(V<b);cell=round(rep*.05/(b-a)) if kind not in('line','solid') else 1;r_,d_=motif(kind,U*max(1,cell),(V-a)/(b-a));R=np.where(m,r_,R);Dk=np.where(m,d_,Dk)
    if border:
        for (a,b,kind) in border:
            for uu in (U,1-U):
                m=(uu>=a)&(uu<b)&(V<.99);r_,d_=motif(kind,V*max(1,round((h/w)/(b-a))),(uu-a)/(b-a));R=np.where(m,r_,R);Dk=np.where(m,d_,Dk)
    R=nd.gaussian_filter(R.astype('f4'),.9);Dk=nd.gaussian_filter(Dk.astype('f4'),.9);R*=np.clip(1-.18*wear*(1+s2*.6+big*.5),0,1);c=ground*(1-R[...,None])+red*R[...,None];c=c*(1-Dk[...,None])+dark*Dk[...,None];c=c*(1+.10*thr+.07*s1+.07*s2+.07*big)[...,None];dirt=smooth(V+.10*big,.55,1.05)*wear;c*=1-dirt[...,None]*np.array([.22,.28,.34])
    e=1-fray*(.35+np.clip(nd.gaussian_filter1d(r.normal(size=w),7,mode='wrap')*3,-.2,2));al=(V<e[None])*1.;th=(r.random(w//3+1)>.42).repeat(3)[:w]*(e+fray*1.2*np.repeat(r.random(w//3+1),3)[:w]);al=np.maximum(al,(V<np.minimum(th,.999)[None])*1.)
    hh=.5*thr+.35*s1+.35*s2+1.2*R;gx,gy=np.gradient(hh,axis=1)*.30,np.gradient(hh,axis=0)*.30;z=1/np.sqrt(1+gx**2+gy**2);save(np.dstack([np.clip(c,0,1),al]),file+'-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),file+'-n.png')
    if tex is not None:tex[name]=dict(c=file+'-c.png',n=file+'-n.png',rough=.88,metal=0,mask=1,size=size,bumps=size//2)
