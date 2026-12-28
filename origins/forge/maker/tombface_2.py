# Two and three stars: a tomb front from Hegra with his head over the door. (run by tombface.py)
B3=STAR==3;WH=P.one('hips');zf=DZ      # zf: the plane of the front wall
# ------------------------------------------------------------------ the rough rock: two great pillars, the wall between, and at three stars the cliff behind and two legs
top=DY+DH;hw={2:.50,3:.60}[STAR];y0={2:0.,3:.86}[STAR];y1={2:1.36,3:2.02}[STAR]
def boxy(p,c,h,k=.03):q=np.abs(p-np.array(c,f4))-np.array(h,f4)+k;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-k
def trunk(p):
    x=np.abs(p[...,0]);y=p[...,1];m=np.stack([x,y,p[...,2]],-1);fl=.10*smooth(-(y-y0),-.42,-.05)*(STAR==2);pw=.120 if STAR==2 else .145
    d=boxy(m,(hw-pw+.03+0*fl.mean(),(y0+y1)/2,-.015),(pw,(y1-y0)/2,.285),.03)-fl;d=np.minimum(d,boxy(m,(0,(y0+y1)/2+.02,-.10),(hw-.05,(y1-y0)/2-.02,.21),.02))
    if B3:d=join(d,ell(m,(.30,.93,-.02),(.34,.17,.30)),.08)
    d=d-beds(p,.155,.24,.060)-.014*N1(p,5);hole=boxy(m,(0,DY+DH/2-.02,zf-.02),(DW+.165,DH/2+.06,.24),.01);d=np.maximum(d,-hole);return np.maximum(d,-y+.004) if STAR==2 else d
def headrock(p):
    q=p-HC.astype(f4);d=join(ell(q,(0,.03,-.04),(.33*g_,.40*g_,.27*g_)),ell(q,(0,-.22*g_,-.02),(.30*g_,.24*g_,.24*g_)),.1);return d-.35*beds(p,.13,.2,.05)
def crown(p):      # three stars: the cliff he was cut from, rising to a stair
    m=np.stack([np.abs(p[...,0]),p[...,1],p[...,2]],-1);d=boxy(m,(0,2.34,-.26),(.74,.42,.17),.05);d=join(d,ell(m,(.60,2.10,-.20),(.34,.44,.24)),.12);return d-beds(p,.15,.24,.075)-.02*N1(p,5)
sdr=lambda p:np.minimum(trunk(p),1e3).astype('f4')
V,F=mesh(sdr,(-.92,y0-.12,-.60),(.92,y1+.12,.62),.0125 if not QUICK else .016,13000 if STAR==2 else 11000);V,Nn=hew(V,F,.062,.72,2)
parts=[(V,F,P.one('hips',len(V)),Nn)]
if B3:
    V,F=mesh(lambda p:crown(p).astype('f4'),(-1.2,1.4,-.66),(1.2,3.0,.24),.016,7500);V,Nn=hew(V,F,.07,.75,4);parts.append((V,F,P.one('hips',len(V))*.35+P.one('head',len(V))*.65,Nn))
    for S,m in (('L',1),('R',-1)):
        a=[V3(m*x,y,z) for x,y,z in LEG]
        def leg(p):
            d=path(p,[tuple(a[0]+[m*-.02,.02,0]),tuple(a[1]),tuple(a[2]+[0,-.02,0])],[.25,.265,.30]);d=join(d,ell(p,tuple(a[2]+[m*.02,-.07,.06]),(.38,.19,.40)),.09);d=d-beds(p,.125,.23,.085,m*2.)-.022*N1(p,5);return np.maximum(d,-p[...,1]+.004).astype('f4')
        lo=np.min(a,0)-[.60,.2,.60];hi=np.max(a,0)+[.60,.38,.66];lo[1]=-.03;V,F=mesh(leg,lo,hi,.014 if not QUICK else .02,9500);V,Nn=hew(V,F,.075,.80,6+m);y=V[:,1];w2=smooth(-y,-.80,-.62)[:,None];w3=smooth(-y,-.36,-.22)[:,None];parts.append((V,F,P.one(f'leg_{S}_01')*(1-w2)+P.one(f'leg_{S}_02')*w2*(1-w3)+P.one(f'leg_{S}_03')*w3,Nn))
def join_(ps):o=np.r_[0,np.cumsum([len(q[0]) for q in ps])];return np.vstack([q[0] for q in ps]),np.vstack([q[1]+k for q,k in zip(ps,o)]),np.vstack([q[2] for q in ps]),np.vstack([q[3] for q in ps])
V,F,W,Nn=join_(parts);bake(FG,'rock',V,F,W,lambda p,n:stone(p,n),n=2048 if not QUICK else 1024,N=Nn,rough=.92,size={2:896,3:1024}[STAR],bumps={2:640,3:768}[STAR],q={2:86,3:80}[STAR]);now('rock')
# ------------------------------------------------------------------ his face and the rock it is cut in
sh=lambda p:join(headrock(p),facesdf(p),.05).astype('f4');r_=.0068 if not QUICK else .010
V,F=mesh(sh,tuple(HC-V3(.46,.64,.36)*g_),tuple(HC+V3(.46,.58,.46)*g_),r_,17000 if STAR==2 else 15000);m=np.clip(faceon(V),0,1);V,Nn=hew(V,F,.05,.7,3,m*.95+.02)
bake(FG,'face',V,F,P.one('head',len(V)),lambda p,n:stone(p,n,{2:.55,3:1.}[STAR]),n=2048 if not QUICK else 1024,N=Nn,rough=.86,size={2:768,3:896}[STAR],bumps={2:576,3:576}[STAR]);small(tag+'-face-e.png',320);now('face')
# ------------------------------------------------------------------ the mason's work, all of it chipped at the edges
MA=[]
def add(X,F,W,N,k=1.):MA.append((X,F,W,N,np.full((len(X),1),k)))
def box(c,h,bone='hips',bev=.010,k=1.,rot=None):
    c=np.array(c,float);h=np.array(h,float);r=np.random.default_rng(len(MA)*7+STAR);b=min(bev,h.min()*.45);pts=[]
    for ax in range(3):
        u,v=[i for i in range(3) if i!=ax]
        for su in (-1,1):
            for sv in (-1,1):
                for t in np.linspace(-1,1,max(3,min(7,int(h[ax]/.05)+2))):
                    q=b*(.35+1.5*r.random()**2.5);e=np.zeros(3);e[ax]=t*(h[ax]-b);e[u]=su*h[u];e[v]=sv*(h[v]-q);pts.append(e.copy());e[u]=su*(h[u]-q);e[v]=sv*h[v];pts.append(e)
    V=np.array(pts);H=ConvexHull(V);F=orient(V,H.simplices);X=V[F].reshape(-1,3);X=X@rot.T if rot is not None else X;f=np.arange(len(X)).reshape(-1,3);N=np.repeat(n_(np.cross(X[f[:,1]]-X[f[:,0]],X[f[:,2]]-X[f[:,0]])),3,0);w=P.one(bone,len(X)) if isinstance(bone,str) else np.repeat(bone,len(X),0);add(X+c,f,w,N,k)
def turned(prof,c,sides=14,bone='hips',k=1.,flat=1.):      # a round shape from a list of (height, radius)
    a=np.linspace(0,2*np.pi,sides+1);y=np.array([q[0] for q in prof]);r=np.array([q[1] for q in prof]);X=np.stack([np.outer(r,np.cos(a)),np.repeat(y[:,None],sides+1,1),np.outer(r,np.sin(a))*flat],-1).reshape(-1,3)+c;i=(np.arange(len(y)-1)[:,None]*(sides+1)+np.arange(sides)).ravel();F=np.vstack([np.c_[i,i+sides+1,i+1],np.c_[i+1,i+sides+1,i+sides+2]]);N=normals(X,F)
    if (N*(X-c)*[1,0,1]).sum()<0:F=F[:,::-1];N=-N
    add(X,F,P.one(bone,len(X)),N,k)
cx=DW+.105;ch=DH+.02
for m in (1,-1):
    box((m*(DW+.030),DY+DH/2,zf-.05),(.030,DH/2+.015,.090));box((m*(DW+.052),DY+DH/2+.01,zf-.08),(.022,DH/2+.02,.085),k=.92)      # the frame, in two steps
    y=DY-.01;turned([(0,.058),(.030,.060),(.045,.050),(.062,.055),(.080,.046),(.10,.041),(ch*.5,.040),(ch-.13,.036),(ch-.115,.044),(ch-.10,.036),(ch-.07,.044),(ch-.045,.062),(ch-.03,.060)],(m*cx,y,zf+.045));box((m*cx,y+ch-.012,zf+.045),(.070,.020,.068));box((m*cx,y-.015,zf+.04),(.072,.028,.075))
    px=hw-(.120 if STAR==2 else .145);zp=.285
    for k_,(w,h,yy,d) in enumerate(((.165,.055,y0+.055,.055),(.152,.030,y0+.140,.044),(.140,.022,y0+.192,.034)) if STAR==2 else ((.160,.040,y0+.12,.040),(.148,.024,y0+.184,.030))):box((m*(px+.03),yy,zp-.03-.10),(w,h,d+.13),k=.95+.05*k_)
    for w,h,yy,d in ((.150,.020,top+.010,.030),(.166,.026,top+.056,.045)):box((m*(px+.03),yy+(.02 if STAR==2 else 0),zp-.14),(w,h,d+.13),k=1.04)
yb=top+.035;box((0,yb,zf+.0),(cx+.085,.034,.112),k=1.02);box((0,yb+.050,zf+.01),(cx+.105,.018,.124),k=1.08);box((0,DY-.030,zf-.02),(DW+.07,.030,.16),k=.9)
ph={2:.165,3:.15}[STAR];pw=cx+.10;yp=yb+.068;a=np.arctan2(ph,pw);L=np.hypot(ph,pw)/2
for m in (1,-1):      # the gable: two raking bars over a sunk panel
    c,s=np.cos(m*a),np.sin(m*-a)*1.;R=np.array([[np.cos(a),m*np.sin(a),0],[-m*np.sin(a),np.cos(a),0],[0,0,1.]]);box((m*pw/2,yp+ph/2+.012,zf+.02),(L+.012,.022,.120),rot=R,k=1.08)
X=np.array([[-pw,0,.06],[pw,0,.06],[0,ph,.06]])+[0,yp-.005,zf];add(X,np.array([[0,1,2]]),P.one('hips',3),np.tile([[0,0,1.]],(3,1)),.72)
turned([(0,.0),(.010,.026),(.024,.030),(.040,.022),(.060,.030),(.075,.012),(.082,0)],(0,yp+ph+.02,zf+.06),10)
if B3:      # the stair that crowns every great tomb at Hegra
    w=P.one('hips')*.35+P.one('head')*.65;n=7
    for i in range(n):
        x=.80-.100*i;yy=2.72+.090*i
        for m in (1,-1):box((m*x,yy-.02,-.235),(.058,.110,.150),w,.013,k=.96+.08*rng.random())
    for j in range(5):box((0,2.74+.120*j,-.235),(.80-.100*(j*1.35+.6),.068,.142),w,.014,k=.9+.1*rng.random())
    box((0,3.38,-.235),(.150,.115,.155),w,.016,k=1.05)
V,F,W,Nn=join_([q[:4] for q in MA]);K=np.vstack([q[4] for q in MA])
def ao_front(p,n):
    c,h,e,r=stone(p,n,0,.55);c=c*.45+V3(.66,.40,.245)*(1+.10*N1(p,5)+.08*N3(p,30))[:,None]*.55;c=c*(1+.10*smooth(N2(p,6),.2,1.))[:,None];return c,h*.8,None,None
from scipy.spatial import cKDTree
bake(FG,'front',V,F,W,ao_front,n=1024,N=Nn,rough=.88,size=704,bumps=512);x=FG.p['hide|front'][-1];FG.p['hide|front'][-1]=(*x[:5],np.asarray(x[5])*K[cKDTree(V).query(x[0])[1]]);now('front')
# ------------------------------------------------------------------ the door: two leaves of old cedar that open when he looks, and what is behind them
n=512;y,x=np.mgrid[0:n,0:n]/n;g=rnoise(n,26,2,5);f=rnoise(n,60,5,6);pl=np.abs(((x*3)%1)-.5)*2;gap=smooth(pl,.93,.985);h=.0016*g*.5+.0008*f-.006*gap;t=np.clip(.45+.16*g+.10*f,0,1)[...,None];c=(G_(84,50,30)*(1-t)+G_(158,100,60)*t)*(1-.75*gap[...,None]);save(np.clip(c,0,1),tag+'-wood-c.png');save(tile_normal(h,.15,.5),tag+'-wood-n.png');FG.tex['wood']=dict(c=tag+'-wood-c.png',n=tag+'-wood-n.png',rough=.80,metal=0,size=256,bumps=256)
FG.tex['ember']=dict(rough=.6,metal=0,glow={2:[.80,.27,.035],3:[1.,.36,.05]}[STAR]);FG.tex['bronze']=dict(rough=.42,metal=1)
def plain(mat,c,h,bone,col,uvs=(1,1)):
    s=np.array([[a,b,c_] for a in (-1,1) for b in (-1,1) for c_ in (-1,1)],float);H=ConvexHull(s);F=orient(s,H.simplices);X=(s*h)[F].reshape(-1,3);N=np.repeat(n_(np.cross(X[1::3]-X[::3],X[2::3]-X[::3])),3,0);U=np.stack([(X[:,0]/h[0]+1)/2*uvs[0],(X[:,1]/h[1]+1)/2*uvs[1]],1);FG.put(mat,X+c,np.arange(len(X)).reshape(-1,3),U,P.one(bone,len(X)),np.asarray(col,float),N)
for S,m in (('L',1),('R',-1)):
    c0=V3(m*DW/2,DY+DH/2+.0,zf-.045);plain('hide|wood',c0,(DW/2-.002,DH/2-.004,.016),f'door_{S}',V3(1,1,1),(1,DH/.5))
    for yy in (.16,.50,.84):plain('hide|wood',(m*DW/2,DY+DH*yy,zf-.024),(DW/2-.008,.024,.008),f'door_{S}',V3(.80,.78,.76),(.3,.1))
    for yy in (.16,.50,.84):
        for xx in (.25,.75):b,q=boss(.0125,24,.7);FG.put('metal|bronze',b+[m*DW*xx,DY+DH*yy,zf-.015],q,None,P.one(f'door_{S}',len(b)),G_(170,112,54))
    a=np.linspace(0,2*np.pi,15);C=V3(m*.030,DY+DH*.50,zf-.004)+np.stack([.022*np.cos(a),.022*np.sin(a)-.020,0*a+.004],1);X,F,U,N=tube(C,np.full(15,.0048),6);FG.put('metal|bronze',X,F,U,P.one(f'door_{S}',len(X)),G_(182,122,58),N)
plain('hide|ember',(0,DY+DH/2,zf-.17),(DW-.004,DH/2-.004,.004),'hips',V3(1,.5,.15));plain('hide|ember',(0,DY+.006,zf-.06),(DW-.004,.004,.075),'hips',V3(1,.5,.15))
if B3:plain('hide|ember',(0,DY-.075,zf-.06),(DW+.03,.014,.10),'hips',V3(1,.5,.15))
now('doors')
# ------------------------------------------------------------------ the coils that lie on his head for hair
hr=lambda p:np.minimum(headrock(p),facesdf(p)+.02).astype('f4');N_={2:74,3:70}[STAR];pt=[]
for i in range(N_*4):
    y=1-1.75*(i+.5)/(N_*4);a=i*2.39996;q=np.sqrt(max(0,1-y*y));v=V3(np.cos(a)*q,y,np.sin(a)*q);p=HC+v*V3(.36,.44,.30)*g_
    if edge(p[None])[0]<.12 and v[2]>-.1:continue
    if v[2]<-.92 or (abs(v[0])<.42 and v[1]<-.30):continue
    pt.append(p)
pt=np.array(pt);pt=pt[np.random.default_rng(3).permutation(len(pt))[:N_]]
def flow(p,g):o=p-(HC+[0,-.02,.08]);o=o*[1,1,.2];return n_(o)*.55+V3(0,-.45,0)*smooth(np.abs(p[:,0]-HC[0]),.12,.30)[:,None]+V3(0,0,-.35)
a=np.radians(np.linspace(-138,138,21));rim=EYE+np.stack([np.sin(a)*.074*1.20,np.where(np.cos(a)>0,.092,.110)*np.cos(a)*1.17,0*a-.055],1)*FS;pt=np.vstack([rim,pt])      # first a row that leaves from the edge of his face, then the rest
C,M,R=creep(hr,pt,flow,rng.uniform(.42,.70,len(pt)),np.r_[rng.uniform(.066,.088,21),rng.uniform(.050,.074,len(pt)-21)],11,5,sink=.5,wander=.85,taper=.55,noise=(3.4,))
ok=np.array([(np.where(c[:,2]>EYE[2]-.10*FS,edge(c),9)>.02).all() for c in C]);C,M,R=C[ok],M[ok],R[ok];SK=(C,M,R)
