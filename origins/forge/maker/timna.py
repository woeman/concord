# The Copper Snake of Timna (from the mines of the Negev, 1100s BC): raw copper gone green; polished, with a gold head, on the striped cloth of its shrine; rising from the smelter.
# There is no pole: this is the snake the miners left at Timna, not the one in the Bible.      python timna.py STAR      (QUICK=1 leaves out the soft shading)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from viper import *
from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(4),Noise(19),Noise(37);B=['root','hips'];UPS={'root':None,'hips':'root'};J={'root':np.zeros(3),'hips':A_([0,{1:.15,2:.25,3:.55}[STAR],0])}
def bone(n,at,up='root'):B.append(n);UPS[n]=up;J[n]=A_(at,float)
r_={1:.150,2:.160,3:.168}[STAR];HS={1:.62,2:.52,3:.78}[STAR]
THICK=lambda f:r_*np.interp(f,[0,.03,.10,.22,.42,.70,.86,.94,1.],[.05,.16,.38,.66,.96,1.06,.92,.76,.74] if STAR!=2 else [.05,.18,.44,.76,1.,1.06,.90,.66,.52])
def rest_(P,make,floor,upto=9.):      # every coil sinks until it touches what it lies on: where he is thinner, he lies lower
    for _ in range(3):
        sn=make(P);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];C,T,D,kk,R=sn.rope();q=k-(kk[-1]-sn.L);t=THICK(np.clip(q/sn.L,0,1));Q=P0.copy();Q[:,1]=np.where(P0[:,1]<upto,P0[:,1]-(r_-t)-floor,P0[:,1]);P=Q
    return make(P)
COPPER,DARK,GOLD,GREEN,PALE=A_([.92,.53,.355]),A_([.42,.20,.11]),A_([1.04,.75,.33]),A_([.42,.76,.65]),A_([.72,.95,.84])
# ------------------------------------------------------------------ the line it lies on
if STAR==1:
    P=curve([[-1.55,r_,-1.05],[-1.15,r_,-1.00],[-.80,r_,-.80],[-.62,r_,-.50],[-.26,r_,-.40],[.08,r_,-.52],[.40,r_,-.56],[.60,r_,-.32],[.44,r_,-.06],[.08,r_,.0],[-.28,r_,.02],[-.50,r_,.22],[-.34,r_,.46],[-.06,r_*1.05,.44]],420);P0=P.copy();SN=rest_(P,lambda P:Laid('',P,UP,[.42,.28,.84],(5,24,0),r_,3.55,20,.75,.70),.018)
if STAR==2:
    h=lambda k:r_*k+.150;P=curve([[1.20,h(1),.86],[.92,h(1),.80],[.62,h(1),.70],[.30,h(1),.62],[-.10,h(1),.58],[-.48,h(1),.42],[-.66,h(1),.04],[-.54,h(1),-.36],[-.12,h(1.0),-.56],[.34,h(1.05),-.52],[.64,h(1.2),-.22],[.62,h(1.4),.16],[.32,h(2.0),.42],[-.12,h(2.42),.42],[-.44,h(2.62),.16],[-.42,h(2.75),-.20],[-.10,h(2.85),-.38],[.24,h(3.0),-.26],[.30,h(3.25),.02]],560);P0=P.copy();SN=rest_(P,lambda P:Laid('',P,UP,[-.02,1.22,.66],(8,-26,-4),r_,8.05,34,1.15,.95),.030)
if STAR==3:
    RB,RT,FH=.66,.50,.80
    KP=[([-1.22,.12,1.16],UP),([-1.10,.11,.92],UP),([-.98,.11,.66],UP),([-.88,.14,.42],[-.6,.8,0]),([-.735,.34,.24],[-1,.35,0]),([-.665,.60,.10],[-1,.35,0]),([-.60,.82,-.02],[-.8,.7,0]),([-.45,.955,-.18],[-.2,1,-.1]),([-.20,.965,-.38],[0,1,-.3]),([.10,.955,-.46],[.1,1,-.4]),([.38,.96,-.32],[.4,1,-.3]),([.52,.965,-.02],[.5,1,0]),([.44,.95,.22],[.4,1,.3]),([.24,.91,.26],[.2,1,.3]),([.06,.88,.10],[0,.8,-.5]),([.02,1.00,-.06],[0,.2,-1])]
    P=curve([k[0] for k in KP],520);kq=A_([k[0] for k in KP]);io=np.maximum.accumulate(cKDTree(P).query(kq)[1]);io=io+np.arange(len(io))*1e-3;O=np.stack([np.interp(np.arange(520),io,[float(k[1][i]) for k in KP]) for i in range(3)],1);SN=Laid('',P,n_(O),[-.02,2.06,.28],(10,-6,0),r_,5.10,27,.60,.40)
SN.J=J;SN.bones(B,UPS,J,[0,-.07*HS,-.05*HS])
if STAR==2:bone('cloth',[0,.02,.10])
if STAR==3:
    bone('kiln',[0,.02,0]);bone('spill',[0,.01,0])
    nb=len(SN.names)-1;up_=SN.names[nb-4]
    for k,m in (('L',1),('R',-1)):q=SN.L-.50;p,o,t=SN.S.spot(q,0,0);bone('hood'+k,p+np.cross(n_(A_([np.interp(q,SN.S.t,SN.S.T[:,i]) for i in range(3)])),n_(A_([np.interp(q,SN.S.t,SN.S.D[:,i]) for i in range(3)])))*m*r_*.7,up_)
FG=Figure(f'tm{STAR}',B,J);S=SN.S;L=S.L;now(f'{len(B)} bones, spare {round(len(SN.base)and SN.rope()[3][-1]-SN.L,2)}')
stuffs(FG.tex,seed=5,tarnish=.5,tag=FG.tag+'-')
# ------------------------------------------------------------------ cast scales: near white, so copper, gold and green are laid over one picture
def tone(K,a,I,y,x):c=A_([.80,.78,.76])*(.62+.46*smooth(y,.05,.9)[...,None])*(1+.10*I[...,:1])+(smooth(y,.62,.97)*(1-.4*x))[...,None]*A_([.22,.20,.17]);b=A_([.86,.84,.80])*(.55+.50*smooth(y,.1,.9)[...,None])*(1-.25*smooth(x,.6,1.)[...,None]);return np.where((K==2)[...,None],b,c)
FG.tex['skin']=scales(FG.tag+'-skin',768,768,back=22,rows=18,belly=.150,tone=tone,rough=((.42,.78) if STAR==1 else (.17,.40)),deep=(1.3 if STAR==1 else 1.0),keel=.22,scute=1.4);FG.tex['skin'].update(size=640,bumps=640,shine=256,metal=.45 if STAR==1 else .85);now('scales')
def coat(V,q,a,N):      # what it is made of, and how far the green has got
    n=.28*N1(V,5.)+.62*N2(V,13.)+.75*N3(V,24.)+.45*N1(V,48.);be=smooth(np.abs(a)/np.pi,.55,.85)[:,None]
    if STAR==1:t=smooth(n+.12*N[:,1],-.20,.42)[:,None]*(1-.45*be);u=smooth(N2(V,11.)+.6*N3(V,30.),.45,1.5)[:,None];c=(COPPER*A_([.86,.88,.90]))*(1-t)+(GREEN*(1-u)+PALE*u)*t;return c*(.92+.10*N3(V,9.))[:,None]
    c=COPPER*(1-(.10 if STAR==2 else .24)*smooth(n,-.2,1.3)[:,None])*(1+.05*N2(V,4.)[:,None])*(.80+.30*smooth(N[:,1],-.3,.9))[:,None];c=c*(1-be*.55)+A_([1.10,.70,.50])*be*.55;g=smooth(q,L-.62+.05*N2(V,6.),L-.14+.05*N2(V,6.))[:,None];c=c*(1-g)+GOLD*g
    if STAR==3:hot=(1-smooth(V[:,1],.84,1.30))*(np.hypot(V[:,0],V[:,2])<.56)*smooth(V[:,1],.70,.80);c=c*(1-.72*hot[:,None])+A_([.55,.10,.03])*.72*hot[:,None];c=c*(1-.38*smooth(-V[:,1],-1.05,-.2)[:,None])
    return c
thick=lambda s:THICK(np.asarray(s,float)/L)
V,F,U,q,a,N=S.skin(thick,sides={1:36,2:34,3:32}[STAR],ring={1:.13,2:.14,3:.15}[STAR],s0=.004,s1=L+.012);FG.put('metal|skin',V,F,U*[1,1.2],SN.weigh(q,B),np.clip(coat(V,q,a,N),0,1.3),N);now(f'body {len(F)}')
# ------------------------------------------------------------------ the head
def headcolour(p,n,d):
    d['inside']=A_([.62,.20,.12]);y=p[:,1]
    if STAR==1:t=smooth(.3*d['n1'](p,5.)+.7*d['n2'](p,12.)+.7*d['n1'](p,23.)+.15*d['rand'][:,1],-.20,.42)[:,None];u=smooth(d['n2'](p,5.),.4,1.2)[:,None];c=COPPER*A_([.86,.88,.90])*(1-t)+(GREEN*(1-u)+PALE*u)*t;return c*(1-.35*d['stripe'])[:,None]
    c=GOLD*(1+.10*d['n1'](p,4.))[:,None]*A_([.76,.72,.62]);k=smooth(-p[:,2],.12,.30)[:,None]*(STAR==2)*.0;return c*(1-.30*d['stripe'][:,None])
VP=Viper(FG,(6200,2500),headcolour,squash=((.90,.92,1.02) if STAR!=2 else (.86,.86,1.12)),mat='metal|head',rough=((.58,.30) if STAR==1 else (.20,.22)),n=1024,size=640,cell=(.050,.055),seam=(.75 if STAR==1 else .13));FG.tex['head']['metal']=.40 if STAR==1 else .85
FG.tex['eye']=dict(rough=.08,metal=0,glow=[.10,.05,.01] if STAR<3 else [.85,.30,.05]);FG.tex['bone']=dict(rough=.30,metal=0);VP.place(J['head'],SN.R0,HS,'head','jaw',eye={1:(.62,.30,.14),2:(.95,.55,.12),3:(1.,.62,.16)}[STAR],big=1.06,fangs=(.95,.72,.30) if STAR>1 else (.75,.62,.42),tongue=(.40,.12,.08));now('head')
FG.tex['hot']=dict(rough=.45,metal=0,glow=[1.,.36,.06]);FG.tex['ore']=None
def ingot(p,s,seed,tint,mat='metal|metal',bn='root'):      # a lump: beads of copper, slag, or ore
    g=np.random.default_rng(seed);v,f=boss(1.,160,1.);n=n_(v);k=1+.18*Noise(seed)(v,1.7)+.07*Noise(seed+1)(v,5.);v=v*k[:,None]*A_([1.1,.62,.9])*s;v[:,1]=np.maximum(v[:,1],-.42*s);R=eu((0,g.uniform(0,360),0));N=normals(v,f);FG.put(mat,v@R.T+p+[0,.42*s,0],f,np.c_[n[:,0],n[:,2]]*.6,bn,tint*(.85+.25*Noise(seed+3)(v/s,3.))[:,None],N@R.T)
del FG.tex['ore']
if STAR==1:
    for i,(x,z,s) in enumerate(((.62,.36,.095),(.74,.22,.055),(-.74,-.12,.085),(-.66,.56,.060),(.80,-.62,.070),(.46,.62,.045),(-.30,-.72,.06))):ingot(A_([x,0,z]),s,20+i,[GREEN*1.05,DARK*1.3,PALE*.8][i%3],'hide|stone' if i%3!=1 else 'metal|metal')
# ------------------------------------------------------------------ the cloth of the shrine: red wool with yellow bands, woven at Timna
if STAR>1:
    n=768;r=np.random.default_rng(3);y,x=np.mgrid[0:n,0:n]/n;g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));RED,YEL,WINE=A_([.60,.062,.034]),A_([.78,.47,.085]),A_([.20,.018,.022]);c=np.broadcast_to(RED,(n,n,3)).copy()
    for a_,b_,k in ((.05,.075,YEL),(.09,.10,WINE),(.115,.17,YEL),(.185,.195,WINE),(.21,.225,YEL),(.36,.37,WINE),(.40,.425,YEL),(.44,.45,WINE)):
        for v_ in (y,1-y):c[(v_>a_)&(v_<b_)]=k
    th=np.sin(x*n*np.pi/3)*np.where(np.floor(y*n/3)%2,1,-1);c=c*(.86+.12*th+.07*g((1,18))+.06*g(28))[...,None];H=th*.9+.5*g((2,.8));gx,gy=np.gradient(H,axis=1)*.32,np.gradient(H,axis=0)*.32;z=1/np.sqrt(1+gx**2+gy**2);f=FG.tag+'-cloth';save(np.clip(c,0,1),f+'-c.png');save(np.stack([-gx*z*.5+.5,gy*z*.5+.5,z*.5+.5],-1),f+'-n.png');FG.tex['cloth']=dict(c=f+'-c.png',n=f+'-n.png',rough=.88,metal=0,size=512,bumps=512,two=1)
def cloth(w,h,at,turn,nx,ny,rise,seed,ends=True):
    n1,n2=Noise(seed),Noise(seed+1);u,v=np.meshgrid(np.linspace(-.5,.5,nx),np.linspace(-.5,.5,ny),indexing='ij');X,Z=u*w,v*h;pu=(np.stack([X,0*X,Z],-1)).reshape(-1,3);ph=X*12.5+2.6*n1(pu,1.1).reshape(nx,ny)+1.1*Z*np.sign(X+.05);fold=1-np.abs(np.sin(ph))**.75;edge=smooth(np.maximum(np.abs(u),np.abs(v))*2,.30,.95);rd=(np.abs(u*2)**3.2+np.abs(v*2)**3.2)**(1/3.2);mound=1-smooth(rd,.80,.97);drop=smooth(rd,.74,.93);th=np.arctan2(u,v);fr=.5+.5*np.sin(th*17+2.2*n1(pu,2.0).reshape(nx,ny));fold=np.where(drop>0,fold*(1-drop)+fr*drop,fold);out=.055*(fr-.45)*drop+.035*n2(pu,2.).reshape(nx,ny)*drop;Y=.008+.150*mound+.020*fold*(1-drop)+.034*fr*smooth(rd,.80,.92)+.010*np.maximum(0,n2(pu,4.).reshape(nx,ny));X=X*(1-.10*drop)+out*np.sin(th);Z=Z*(1-.10*drop)+out*np.cos(th);R=eu((0,turn,0));P=np.stack([X,Y,Z],-1).reshape(-1,3)@R.T+at;k_=(SN.S.t<SN.L*.62);dd,ii=cKDTree(SN.S.at(SN.S.t[k_])[:,[0,2]]).query(P[:,[0,2]]);tt=THICK(SN.S.t[k_][ii]/SN.L);bt=SN.S.at(SN.S.t[k_])[ii][:,1]-np.sqrt(np.maximum(0,tt**2-np.minimum(dd,tt)**2));P[:,1]=np.where(dd<tt*.92,np.minimum(P[:,1],np.maximum(bt+.004,.006)),P[:,1]+.040*np.exp(-((dd-tt*1.12)/.05)**2)*smooth(P[:,1],.05,.14)*(.6+.5*fold.ravel()));i=np.arange(nx*ny).reshape(nx,ny);F=np.vstack([np.c_[i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel()],np.c_[i[1:,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel()]]);N=normals(P,F)
    if N[:,1].sum()<0:F=F[:,::-1];N=-N
    FG.put('hide|cloth',P,F,np.c_[u.ravel()+.5,v.ravel()+.5],'cloth',(.74+.46*fold.ravel()*np.clip(.5+edge.ravel(),0,1))[:,None]*np.ones(3),N)
    for s_ in ((0,-1) if ends else ()):      # its fringe
        k=np.arange(0,nx);e=P.reshape(nx,ny,3)[:,s_];d=n_(R@A_([0,0,1. if s_ else -1.]));P_=np.vstack([e-d*.004,e+d*.045-[0,.004,0],e+d*.085-[0,.010,0]]);P_[:,1]=np.maximum(P_[:,1],.004);j=np.arange(2*nx).reshape(2,nx)[:,:-1].ravel();F_=np.vstack([np.c_[j,j+1,j+nx],np.c_[j+1,j+nx+1,j+nx]]);N_=normals(P_,F_);flip=N_[:,1].sum()<0;FG.tex['fringe']['two']=1;FG.put('silk|fringe',P_,F_[:,::-1] if flip else F_,np.c_[np.tile(np.linspace(0,w*2.2,nx),3),np.repeat([.01,.5,.99],nx)],'cloth',A_([.80,.20,.10]),-N_ if flip else N_)
if STAR==2:cloth(1.70,1.58,A_([.0,0,.04]),24,112,90,.135,5)
# ------------------------------------------------------------------ the smelter
if STAR==3:
    rg=np.random.default_rng(5);ang=np.linspace(0,tau,9,endpoint=False)+rg.uniform(-.17,.17,9);ARCH=A_([.20,.17,0])
    cr=lambda th,y:np.min(np.abs((th[...,None]-(ang+.16*np.sin(y[...,None]*7+np.arange(9)*2.1))+np.pi)%tau-np.pi),-1)      # how far from the nearest crack
    hy=rg.uniform(.26,.58,(9,2));hy[:,1]=np.where(hy[:,0]>.42,hy[:,0]-.27,hy[:,0]+.27)
    def cross(th,y):      # how far from the breaks that run across each slab
        dt=(th[...,None]-(ang+.16*np.sin(y[...,None]*7+np.arange(9)*2.1)))%tau;k=dt.argmin(-1);return np.minimum(np.abs(y-hy[k,0]-.05*np.sin(th*7+k)),np.abs(y-hy[k,1]-.05*np.sin(th*6+2*k)))
    def kiln(p):
        x,y,z=p[...,0],p[...,1],p[...,2];R=np.hypot(x,z);th=np.arctan2(x,z);rad=np.interp(y,[0,.1,FH],[RB+.03,RB,RT]);c_=cr(th,y);half=tau/18;dt=np.clip(half-c_,0,half);d=(R*np.cos(dt)-rad*.975)*.92;d=d+.085*np.exp(-(c_*R/.034)**2)*smooth(y,.02,.22)+.055*np.exp(-(cross(th,y+.012*N1(p,9.)+.006*N2(p,21.))/.022)**2)*smooth(R,RT-.08,RT)+.030*np.clip(1-np.minimum(c_*R,cross(th,y))/.10,0,1)**2-.020*N1(p,2.4)-.010*np.abs(N2(p,6.))-.004*N3(p,16.);d=np.maximum(d,y-FH-.035*np.sin(th*6+1)-.02*N1(p,4.));d=np.maximum(d,-(R-RT+.12)*.95-9*(y<FH-.17));a=np.hypot(x-.18,np.maximum(y-.16,0)*1.0+np.minimum(y-.16,0)*.0)-.155;return np.maximum(np.maximum(d,-np.maximum(a,.30-z)),-y).astype(f4)
    kv,kf=mesh(kiln,(-.80,-.02,-.80),(.80,.95,.80),.0115,12000);now('smelter')
    def clay(p,nr,wh):
        th=np.arctan2(p[:,0],p[:,2]);R=np.hypot(p[:,0],p[:,2]);c0=cr(th,p[:,1])*R;yj=p[:,1]+.012*N1(p,9.)+.006*N2(p,21.);cx=cross(th,yj);c_=np.minimum(c0,cx*1.15+.002);dim=np.where(c0<cx,1.,.55*smooth(N2(p,2.1),.1,.9));h=.0022*N2(p,12.)+.0012*N3(p,28.)+.0007*N3(p,60.)-.003*smooth(N3(p,15.),1.4,2.2);c=A_([.45,.365,.285])*(1+.10*N1(p,2.4)+.035*N3(p,22.))[:,None]*(1+.06*N2(p,6.)[:,None]);soot=smooth(p[:,1],FH-.34,FH+.02)[:,None]*.55;c=c*(1-soot);inside=(R<RT-.07)*smooth(p[:,1],FH-.24,FH-.12);mouth=np.exp(-(np.hypot(p[:,0]-.18,np.maximum(p[:,1]-.16,0))/.20)**4)*(p[:,2]>.15);c=c*(1-.62*np.exp(-(c_/.045)**2)*smooth(p[:,1],.05,.2))[:,None];hot=dim*np.exp(-(c_/.013)**2)*smooth(p[:,1],.06,.34)*(.45+.55*smooth(N1(p,2.7),-.6,.3))*(R>RT-.12);gl=np.clip(hot+.75*inside+.85*mouth*smooth(-R,-.60,-.42),0,1);near=np.clip(dim*np.exp(-(c_/.055)**2)*smooth(p[:,1],.1,.5)*.22+.30*np.exp(-(np.hypot(p[:,0]-.18,p[:,1]-.16)/.27)**4)*(p[:,2]>.2),0,1);g=gl[:,None]*A_([1.,.34,.05])+near[:,None]*A_([.42,.10,.015]);return c,h,.88-.3*gl,g
    picture(FG,'kiln',[(kv,kf,'kiln')],clay,1024,704,1.);now('smelter painted')
    # copper running: a pool in the top, a pool at its foot, runs down its sides and off the snake
    def lava(n=384):
        r=np.random.default_rng(9);g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter(r.normal(size=(n,n)),s_,mode='wrap'));w=g(26)+.35*g((12,9));k=smooth(np.abs(w),.02,.55);cr_=1-k;t=np.clip(.45+.40*cr_+.16*g(5),0,1)[...,None];e=A_([.60,.045,.0])*(1-t)+A_([1.,.36,.03])*t+A_([.0,.26,.06])*t**4;sk=smooth(g(12)+.3*g(4),.9,1.7)[...,None]*.75;save(np.clip(e*(1-sk)+A_([.16,.02,.0])*sk,0,1),FG.tag+'-lava-e.png');save(np.clip(e*.5*(1-sk)+.02,0,1),FG.tag+'-lava-c.png');FG.tex['lava']=dict(c=FG.tag+'-lava-c.png',e=FG.tag+'-lava-e.png',rough=.35,metal=0,size=256,two=1)
    lava()
    m_=256;yy,xx=np.mgrid[0:m_,0:m_]/m_*2-1;rr=np.hypot(xx,yy);nn_=Noise(12)(np.stack([xx*3,yy*3,0*xx],-1).astype(f4),1.);k_=np.clip((.93+.07*nn_-rr)/.42,0,1);ch=smooth(np.abs(Noise(13)(np.stack([xx*2.2,yy*2.2,0*xx],-1).astype(f4),1.)),.0,.35);t=(k_**1.3*(.62+.38*(1-ch)))[...,None];save(np.clip(A_([1.,.30,.02])*t+A_([0,.30,.06])*t**4,0,1),FG.tag+'-pool-e.png');save(np.clip(A_([.13,.06,.035])*(1-t)+A_([.5,.12,.02])*t,0,1),FG.tag+'-pool-c.png');FG.tex['pool']=dict(c=FG.tag+'-pool-c.png',e=FG.tag+'-pool-e.png',rough=.55,metal=0,size=256)
    def pool(c,rx,rz,seed,n=30,h=.02,bn='spill'):
        nn=Noise(seed);a_=np.linspace(0,tau,n,endpoint=False);P=[c+[0,h,0]];k=1+.16*np.sin(a_*3+seed)+.09*np.sin(a_*5+2*seed)
        for f_,y in ((.55,h),(.90,h*.8),(1.,0.)):P+=[c+[np.sin(b)*rx*f_*q,y,np.cos(b)*rz*f_*q] for b,q in zip(a_,k)]
        F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[t for l in (0,1) for i in range(n) for t in ((1+l*n+i,1+(l+1)*n+i,1+(l+1)*n+(i+1)%n),(1+l*n+i,1+(l+1)*n+(i+1)%n,1+l*n+(i+1)%n))];P=A_(P);F=A_(F);N=normals(P,F)
        if N[:,1].sum()<0:F=F[:,::-1];N=-N
        FG.put('silk|pool',P,F,.5+.485*A_([[0,0]]+[[np.sin(b)*f_,np.cos(b)*f_] for f_ in (.55,.90,1.) for b in a_]),bn,np.ones(3),N)
    pool(A_([0,FH-.10,0]),RT-.06,RT-.06,1,36,bn='kiln');pool(A_([.26,.004,.78]),.25,.17,4,h=.022);pool(A_([.52,.004,.94]),.10,.06,7,h=.016);pool(A_([-.42,.004,.66]),.13,.08,9,h=.018)
    P_,f_,u_,n__=tube(curve([[.18,.10,.45],[.19,.085,.60],[.22,.03,.72],[.26,.012,.80]],14),A_([.10]*5+[.09]*5+[.075]*4),10,None,.45,u0=A_([1.,0,0]));FG.put('silk|lava',P_,f_,u_*[1,2],'kiln',np.ones(3),n__)
    kt=bvh(kv,kf)
    def run_(want,y1,w,seed):      # a run down the outside, in the nearest crack
        k_=int(np.abs((ang-want+np.pi)%tau-np.pi).argmin());y=np.linspace(FH+.015,y1,16);C=[]
        for i,yy in enumerate(y):
            t_=ang[k_]+.16*np.sin(yy*7+k_*2.1);o=A_([np.sin(t_),0,np.cos(t_)]);hit=kt.ray_cast(tuple(o*1.2+[0,min(yy,FH-.03),0]),tuple(-o))[0];C.append((A_(hit) if hit is not None else o*RT+[0,yy,0])*[1,0,1]+[0,yy,0]+o*(.004 if w>.025 else -.004))
        C=A_([C[0]-n_(C[0]*[1,0,1])*.10-[0,.03,0]]+C);R_=w*np.interp(np.linspace(0,1,17),[0,.2,.75,.92,1],[1.,.9,.75,1.35,.25]);P_,f_,u_,n__=tube(C,R_,8);FG.put('silk|lava',P_,f_,u_*[1,3],'kiln',np.ones(3),n__)
    for th,y1,w,s_ in ((-.45,.02,.030,1),(.75,.34,.020,2),(-1.4,.42,.019,5),(2.6,.34,.02,6)):run_(th,y1,w,s_)
    for i in range(16):b=rg.uniform(0,tau);k=rg.uniform(.74,.95);s=rg.uniform(.035,.085);ingot(A_([np.sin(b)*k,0,np.cos(b)*k*.92]),s,40+i,A_([.52,.40,.30])*rg.uniform(.7,1.) if i%4 else GREEN*.9,'hide|stone','spill')
    # -------------------------------------------------------------- the hood: a broad sheet of gold either side of its neck
    HL=1.42;s0,s1=L-HL,L-.01;nu,nv=26,15;uu=np.linspace(0,1,nu);wide=.74*np.sin(np.pi*np.clip(uu*.955,0,1)**2.1)**.55*(.35+.65*smooth(uu,0,.55));qq=s0+(s1-s0)*uu;Tq=n_(np.stack([np.interp(qq,S.t,S.T[:,i]) for i in range(3)],1));Dq=np.stack([np.interp(qq,S.t,S.D[:,i]) for i in range(3)],1);Dq=n_(Dq-Tq*(Dq*Tq).sum(1,keepdims=True));Sq=np.cross(Tq,Dq);C=S.at(qq);rr=thick(qq);WN=SN.weigh(qq,B)
    for m,k in ((1,'L'),(-1,'R')):
        v=np.linspace(0,1,nv);bi=B.index('hood'+k);out=[]
        for side in (1,-1):      # front, then back
            P=C[:,None]+Sq[:,None]*m*(rr[:,None]*.35+(wide[:,None]+rr[:,None]*.35)*v[None])[...,None]+Dq[:,None]*(rr[:,None]*.10*(1-v[None])-.24*wide[:,None]*v[None]**2.2-side*(.020*(1-v[None]**4)+.006)*(wide[:,None]/.47)**.5)[...,None]+(UP*.75+Tq*.25)[:,None]*(.50*v[None]**1.3*wide[:,None]*smooth(uu,.35,1.)[:,None])[...,None];out.append(P)
        i=np.arange(nu*nv).reshape(nu,nv);q4=np.vstack([np.c_[i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[:-1,1:].ravel()],np.c_[i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel()]])
        for side,P in zip((1,-1),out):
            P=P.reshape(-1,3);F_=q4.copy();N_=normals(P,F_);w_=np.repeat(-Dq*side,nv,0)
            if (N_*w_).sum()<0:F_=F_[:,::-1];N_=-N_
            vv=np.tile(v,nu);uv=np.repeat(uu,nv);W=np.repeat(WN,nv,0);t=smooth(vv,.10,.75)*np.sin(np.pi*np.clip(uv,0,1))**.5;W=W*(1-t)[:,None];W[:,bi]+=t
            if side>0:hot=np.exp(-((vv-.20)/.22)**2)*.55*smooth(uv,.05,.4);c=GOLD*(.62+.42*smooth(vv,.15,.95))[:,None]*(1-hot)[:,None]+A_([.78,.24,.07])*hot[:,None]
            else:c=(COPPER*.75)*(1-smooth(vv,.2,.8))[:,None]+GOLD*.85*smooth(vv,.2,.8)[:,None]
            c=c*(1+.10*N2(P,6.))[:,None];FG.put('metal|skin',P,F_,np.c_[.02+vv*.44+.0,uv*1.9],W,c,N_)
        e=(out[0][:,-1]+out[1][:,-1])/2;P_,f_,u_,n__=tube(e[1:-1],np.interp(uu[1:-1],[0,.15,.8,1],[.010,.020,.024,.010]),7);t=np.sin(np.pi*np.clip(np.interp(u_[:,1],[0,1],[uu[1],uu[-2]]),0,1))**.5;W=WN[1+np.clip(np.rint(u_[:,1]*(nu-3)).astype(int),0,nu-3)]*(1-t)[:,None];W[:,bi]+=t;FG.put('metal|metal',P_,f_,u_*[1,5],W,GOLD*1.02,n__)
    now('hood')
if not os.environ.get('QUICK'):settle(FG,skip=('eye','hot','lava','pool','head','fringe'),floor=.40,cast=lambda k:'lava' not in k and 'pool' not in k);now('settled')
FG.out();json.dump(dict(up=UPS,order=B),open(FG.tag+'-bones.json','w'));pickle.dump(dict(base=SN.base,out=SN.out,head=SN.head,look=SN.look,r=SN.r,L=SN.L,n=len(SN.names)-1,a=SN.a,b=SN.b),open(FG.tag+'-line.pkl','wb'));now('done')
