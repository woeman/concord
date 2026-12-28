# The Gallu, officers of the underworld in Inana's Descent (Sumer): python gallu.py STAR      (KEEP=1 keeps the carved body, KEEP=2 its painting too)
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from person import *;from clay import *;from gear import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(70+STAR);KEEP=int(os.environ.get('KEEP') or 0)
FACE={'nose/nose-scale-vert-incr':.3,'nose/nose-scale-depth-incr':.25,'eyebrows/eyebrows-trans-forward':.6,'eyebrows/eyebrows-angle-down':.25,'cheek/*-cheek-bones-incr':.7,'cheek/*-cheek-volume-decr':.45,'chin/chin-width-incr':.5,'chin/chin-prominent-incr':.45,'chin/chin-height-incr':.25,'head/head-square':.25,'mouth/mouth-scale-horiz-incr':.15,'mouth/mouth-angles-down':.35}
big={1:.80,2:1.0,3:.95}[STAR]
BODY={'neck/neck-scale-horiz-incr':.5*big+.2,'neck/neck-scale-depth-incr':.5*big,'torso/torso-vshape-incr':.75*big,'torso/torso-muscle-dorsi-incr':1.*big,'torso/torso-muscle-pectoral-incr':.95*big,'torso/torso-scale-depth-incr':.5*big-.1,'arms/*-upperarm-shoulder-muscle-incr':1.*big,'arms/*-upperarm-muscle-incr':1.15*big,'torso/torso-scale-horiz-incr':.6*big-.1,'arms/*-lowerarm-muscle-incr':1.1*big,'legs/*-lowerleg-muscle-incr':1.*big,'legs/*-upperleg-muscle-incr':.6*big,'stomach/stomach-tone-incr':.9}
fat={1:.95,2:1.3,3:1.1}[STAR]
P=Person(man(.2,{1:.12,2:.40,3:.40}[STAR],(.7,.3,0),FACE,BODY),head={1:1.26,2:1.24,3:1.26}[STAR],hand={1:1.38,2:1.46,3:1.55}[STAR],foot=1.24,thick={k:v*fat for k,v in {'arm_*_01':.012+.012*(STAR==3),'arm_*_02':.018+.016*(STAR==3),'arm_*_twist':.018+.014*(STAR==3),'arm_*_collar':.010,'leg_*_01':.014,'leg_*_02':.018,'spine_03':.010,'spine_02':.008,'spine_01':.006,'neck_01':.016}.items()});J=P.J
CLAY={1:G_(152,130,104),2:G_(54,46,41),3:G_(56,48,43)}[STAR];EMBER=G_(255,112,28)
# ------------------------------------------------------------------ the body: his own shape in clay, with no ears and no eyes, only two holes pressed in with a thumb
MF=np.array(tris([[c[0] for c in q] for q in P.F['body']]));S=P.S;V0=P.V;ex,ey,ez=(lambda E:(E.max(0)+E.min(0))/2)(S[np.unique([c[0] for q in P.F['helper-l-eye'] for c in q])])
EYE=[P.hd([m*ex,ey,ez]) for m in (1,-1)];hd_=lambda p:P.hd(p)
def carved():
    A=rings(V0,MF);hand=P.W[:,[i for i,b in enumerate(P.B) if b.startswith(('fist','index','thumb'))]].sum(1);head=P.W[:,[P.B.index('head'),P.B.index('jaw')]].sum(1);V=sharper(V0,MF,14,{1:.55,2:.85,3:.8}[STAR]*(1-.9*np.clip(hand*1.5,0,1))*(1-.45*P.W[:,[i for i,b in enumerate(P.B) if b.startswith('arm') and 'collar' not in b]].sum(1))*(1-.9*head));N=normals(V,MF);t=bvh(V,MF);drop=np.zeros(len(V),bool)
    for i in np.unique(MF):
        if S[i][1]>.70 and S[i][2]>.03:h=t.ray_cast(tuple(V[i]+N[i]*.002),tuple(N[i]),.05);drop[i]=h[0] is not None and np.linalg.norm(S[i]-[0,.752,.12])<.05
    for m in (1,-1):drop|=np.linalg.norm(S-[m*ex,ey,ez],axis=1)<.0175
    drop|=(np.abs(S[:,0])>.066)&(S[:,1]>.735)&(S[:,1]<.872)&(S[:,2]>-.03)&(S[:,2]<.082)|(np.linalg.norm(np.abs(S)-[.008,.772,.148],axis=1)<.009)|(np.linalg.norm((S-[0,.7475,.14])*[.6,1.5,.6],axis=1)<.013)
    MO=P.hd([0,.7475,.145]);R=P.head;skin=flesh(V,MF,drop,soft=lambda p:.0046+.007*np.exp(-(((p-MO)*[.55,1,.6]/(.016*R))**2).sum(1)))
    def solid(p):
        d=skin(p)
        q=np.abs(p[:,0]);m=(p[:,1]>J['head'][1]-.02)&(np.abs(p[:,2]-EYE[0][2])<.09)
        if m.any():
            e=p[m].copy();e[:,0]=np.abs(e[:,0]);k=join(d[m],ell(e,EYE[0]-[0,0,.004],np.array([.0175,.0135,.0150])*R),.010);k=cut(k,cap(e,EYE[0]+[0,.001,.03],EYE[0]+[0,0,-.016],.0112*R,.0092*R),{1:.005,2:.004,3:.004}[STAR]);d[m]=k
        return d
    lo,hi=V.min(0)-.02,V.max(0)+.02;b=np.unique(MF);lo,hi=V[b].min(0)-.02,V[b].max(0)+.02;hi[1]=max(hi[1],1.86);v,f=carve(solid,lo,hi,.0045,{1:24000,2:24000,3:26000}[STAR]);return v,f,facing(solid,v),share(P.W,v,V0[b] if False else V0)
c_=f'/tmp/gallu-body{STAR}.pkl'
if KEEP and os.path.exists(c_):bv,bf,bn,bw=pickle.load(open(c_,'rb'))
else:bv,bf,bn,bw=carved();pickle.dump((bv,bf,bn,bw),open(c_,'wb'))
now(f'carved {len(bf)}');BF0=bf

# ------------------------------------------------------------------ joints for what he holds and what hangs from him
from move import Mover
M0=Mover(P);HR,HL=M0.hand['R'],M0.hand['L'];P.add('staff','arm_R_03',HR['at'])
BB=Surface(bv,bf,bw);ARM=bw[:,[i for i,b in enumerate(P.B) if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);TR=bf[(ARM[bf].max(1)<.35)];TORSO=bvh(bv,TR[bv[TR][:,:,1].max(1)>.70])
def girth(y,a,far=.6):
    o=[];a=np.atleast_1d(a);y=np.broadcast_to(y,a.shape)
    for q,h in zip(a,y):d=np.array([np.sin(q),0,np.cos(q)]);t=TORSO.ray_cast(tuple(np.array([0,h,-.005])+d*far),tuple(-d),far);o.append(far-t[3] if t[0] is not None else np.nan)
    o=np.array(o);b=np.isnan(o)
    if b.any() and not b.all():o[b]=np.interp(np.where(b)[0],np.where(~b)[0],o[~b])
    return o
TOPK={1:1.045,2:1.065,3:1.05}[STAR];HEM={1:.33,2:.36,3:.5}[STAR];NK=10
if STAR<3:
    KA=np.arange(NK)/NK*2*np.pi;kr=girth(TOPK-.03,KA)+.03
    for i,a in enumerate(KA):d=np.array([np.sin(a),0,np.cos(a)]);p=lambda y,o:np.array([0,y,-.005])+d*(kr[i]+o);P.add(f'kilt_{i}_1','hips',p(TOPK-.04,0));P.add(f'kilt_{i}_2',f'kilt_{i}_1',p((TOPK+HEM)/2-.02,.05))
    P.add('knot_1','hips',[.05,TOPK-.05,.175]);P.add('knot_2','knot_1',J['knot_1']+[.0,-.17,.03])
if STAR==2:P.add('mace_1','hips',[.165,TOPK-.02,.150]);P.add('mace_2','mace_1',J['mace_1']+[.02,-.12,.02])
if STAR==3:exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gallu_joints.py')).read())
bw=np.c_[bw,np.zeros((len(bw),len(P.B)-bw.shape[1]))]
FG=Figure(f'g{STAR}',P.B,P.J);SM=Smith(FG,P.B,1.4);W1=lambda n:FG.bone(n,1)[0];pick=lambda n,k:np.repeat(W1(n)[None],k,0)
# ------------------------------------------------------------------ his skin: clay pressed and smoothed by hand, dried and cracking; at two stars it is black, and there is fire under it
NZ=[Noise(90+i) for i in range(4)];CR=Craze(bv,{1:.085,2:.058,3:.058}[STAR],1,{1:.45,2:.75,3:.75}[STAR]);CF=Craze(bv,{1:.026,2:.021,3:.021}[STAR],2,.7);HC,FC=J['head'],P.hd([0,ey-.02,.16])
SHD=eased(np.clip(((bv-eased(bv,bf,25))*bn).sum(1)/.0065,-1.6,1.6),bf,2)
SHT=cKDTree(bv)
def look(p,n):
    form=np.concatenate([share(SHD[:,None],q,bv)[:,0] for q in np.array_split(p,8)])*(1-.8*np.exp(-(((p-FC)/[.08,.11,.09])**2).sum(1)))
    y=p[:,1];face=np.exp(-(((p-FC)/[.075,.10,.07])**2).sum(1)*1.1);d,k=CR(p);d2,k2=CF(p);a,b,c_,e_=[NZ[i](p,f,2) for i,f in enumerate((4.,9.,30.,120.))];r=np.random.default_rng(5).random(4000);lim=smooth(np.abs(p[:,0]),.26,.45)+smooth(-y,-.42,-.12)
    if STAR==1:
        big=np.exp(-(d/.0014)**2)*smooth(a+.3*b,-.1,.9)*(1-.95*face);fine=np.exp(-(d2/.0008)**2)*smooth(b-.3*a,-.1,1.)*(1-.95*face);comb=np.sin((p[:,1]*.75+p[:,0]*.3+p[:,2]*.6)*640+2.5*b)*smooth(NZ[2](p,6.),.2,1.2)*(y<J['neck_01'][1])      # the drag of fingers
        h=.0011*b*(1-.6*face)+.00050*c_+.00016*e_-.0026*big-.0009*fine+.00022*comb;c=CLAY*(1+.07*a+.06*b+.035*c_)[:,None];damp=smooth(lim+.35*a,.35,1.15)[:,None];c=c*(1-damp*np.array([.40,.45,.50]));pale=smooth(b+.5*c_,.7,1.9)[:,None];c=c*(1-.35*pale)+G_(214,202,182)*.35*pale;c=c*(1-.52*big-.30*fine)[:,None];c=c*(1+.16*np.clip(form,0,1.3)-.42*np.clip(-form,0,1.3))[:,None]**np.array([.9,1.05,1.2]);return c,h,None
    hot=smooth(lim*.75+.60*a+.35*b,.55,1.35)*(1-face)+.10*(1-face);hot=np.clip(hot,0,1);big=np.exp(-(d/(.0022+.0018*smooth(b,-1,1)))**2)*(1-.80*face)*(.45+.55*smooth(a-.4*b,-.8,.3));fine=np.exp(-(d2/.0011)**2)*smooth(b,-.6,.8)*(1-.55*face);dome=np.minimum(d/.018,1)**.6
    h=.0034*dome*(1-.8*face)+.0009*b*(1-.5*face)+.0006*c_+.00018*e_-.0040*big-.0012*fine;seam=np.exp(-((p[:,0]+.002*b)/.0013)**2)*(y>FC[1]+.055)*(p[:,2]>HC[2]-.02);h-=.003*seam
    c=CLAY*(1+.10*a+.09*b+.05*c_+.16*(r[k%4000]-.5))[:,None];top=(smooth(dome,.55,1.)*smooth(b+.6*c_,-.2,1.3))[:,None];c=c*(1-.34*top)+G_(120,96,74)*.34*top;c=c*(1-.60*big*(1-.3*hot)-.35*fine-.6*seam)[:,None]
    c=c*(1+.22*np.clip(form,0,1.3)-.40*np.clip(-form,0,1.2))[:,None];w=.0014+.0034*hot*smooth(b+.4*a,-1.2,1.2);e=np.exp(-(d/w)**2)*hot*smooth(hot,.08,.5)+.35*np.exp(-(d2/.0012)**2)*smooth(hot,.75,1.)*smooth(a,.1,1.);e=np.clip(e*(.75+.45*NZ[3](p,14.)),0,1);halo=np.exp(-(d/.013)**2)*hot*.16;q=e+halo;return c*(1-.5*e[:,None]),h,np.stack([np.clip(q*1.15,0,1),np.clip(q**1.7*.62,0,1),np.clip(q**3*.22,0,1)],-1)
def closer(V):k=smooth(V[:,1],J['neck_01'][1]+.02,J['neck_01'][1]+.09)[:,None]*.75;return V+(V-J['head'])*k
s_=f'/tmp/gallu-skin{STAR}.pkl'
if KEEP>1 and os.path.exists(s_):(m_,bi_,buv),FG.tex['clay']=pickle.load(open(s_,'rb'))
else:
    if STAR==3:bf=bf[(bv[bf][:,:,1].min(1)>J['neck_01'][1]-.07)&(ARM[bf].max(1)<.05)|(bv[bf][:,:,1].max(1)<.68)&(ARM[bf].max(1)<.05)|(ARM[bf].min(1)>.75)]
    m_,bi_,buv=coat(FG,'clay',bv,bf,bw,bn,look,2048,1024 if STAR<3 else 896,768 if STAR<3 else 640,boost=closer,rough=.88 if STAR==1 else .74,cav=60,es=640);bf=BF0;pickle.dump(((m_,bi_,buv),FG.tex['clay']),open(s_,'wb'))
if STAR<3:
    seen=~((bv[:,1]<TOPK-.12)&(bv[:,1]>.55)&(ARM<.05))[m_][bi_].all(1);FG.put('hide|clay',bv[m_],bi_[seen],buv,bw[m_],np.ones(3),bn[m_])
now('painted')
stuffs(FG.tex,seed=8,tarnish={1:1.,2:.8,3:.6}[STAR],tag=FG.tag+'-')
def mud(r,g):      # coarse cloth stiff with dried clay
    n=512;y,x=np.mgrid[:n,:n];w=np.sin(x*np.pi/3.2)*np.where((y//3.2)%2<1,1,-1);d,k=crazed(r,n,46);cake=smooth(g(26)+.5*g(9),-.5,.5);cr=np.exp(-(d/1.7)**2)*cake;c=(.80+.05*g(22)+.05*g(4)+.05*w*(1-cake)-.42*cr+.05*cake)[...,None]*np.array([1,.985,.96]);return c,2.2*w*(1-cake)*.5+3.6*cake-5*cr+1.0*g(4)
tile(FG.tag+'-mud',FG.tex,mud,512,384,.95,.35,two=1);FG.tex['mud']=FG.tex.pop(FG.tag+'-mud')
LIN={1:G_(176,142,102),2:G_(112,86,62),3:G_(90,70,54)}[STAR];BRZ=G_(172,116,58);STRAW=G_(196,154,88)
# ------------------------------------------------------------------ the cloth round his hips: long, heavy and torn, hung by the simulation
def kweights(X):
    a=np.arctan2(X[:,0],X[:,2]+.005)%(2*np.pi);f=a/(2*np.pi)*NK;i=np.floor(f).astype(int);t=f-i;t=t*t*(3-2*t);y=X[:,1];mid=(TOPK+HEM)/2-.02;lo=smooth(-y,-(mid+.07),-(mid-.07));hip=smooth(y,TOPK-.11,TOPK-.03);W=np.zeros((len(X),len(P.B)))
    for c,w in ((i%NK,1-t),((i+1)%NK,t)):
        for k,q in ((1,1-lo),(2,lo)):W[np.arange(len(X)),[P.B.index(f'kilt_{z}_{k}') for z in c]]+=w*q*(1-hip)
    W[:,P.B.index('hips')]+=hip;return W
def skirt(top,nU,nV,folds,over=.42,flare=.10,rag=.21,seed=1,frames=24):
    r=np.random.default_rng(seed);TH=np.linspace(-.18,2*np.pi-.18+over,nU);fo=np.cumsum(r.uniform(.45,1.55,nU));fo=fo/fo[-1]*2*np.pi*folds;leg=bv[np.unique(TR)];g=lambda s_:(lambda b:b/b.std())(nd.gaussian_filter1d(r.normal(size=nU),s_));tear=np.zeros(nU);i=0
    while i<nU:      # torn into tongues, each ending in a point of its own
        w=int(r.integers(4,13));k=np.arange(w);tip=r.uniform(.25,.75)*w;tear[i:i+w]=(r.uniform(0,.75)+r.uniform(.45,1.25)*np.abs((k-tip)/w)**1.2*1.6)[:max(0,min(w,nU-i))];i+=w
    ln=(top-HEM)*(1-rag*np.clip(.15*g(9)+tear,-.2,2.2))+.05*np.cos(TH-.5);out=smooth(TH,2*np.pi-.45,2*np.pi-.05)*.022;X=[]
    ys=np.linspace(0,1,nV)
    base=[((lambda q:(lambda D:((q[:,[0,2]]+[0,.005])@D.T).max(0))(np.c_[np.sin(TH),np.cos(TH)]))(leg[np.abs(leg[:,1]-(top-(top-HEM)*v))<.035])) for v in ys];base=np.maximum.accumulate(nd.gaussian_filter1d(np.array(base),1.5,axis=0),axis=0)*.35+np.array(base)*.65
    cone=base[1]+ys[:,None]*nd.gaussian_filter1d(np.max((base-base[1])[6:]/ys[6:,None],axis=0),9);base=base*(1-smooth(ys,.1,.45)[:,None])+cone*smooth(ys,.1,.45)[:,None]      # it falls straight from the hip, not round the calf
    for v,b in zip(ys,base):rr=b+.018+out+flare*v+.024*(np.sin(fo)*.5+.5)*smooth(v,.02,.35);X.append(np.c_[np.sin(TH)*rr,top-ln*v,np.cos(TH)*rr-.005])
    X=np.array(X).reshape(-1,3);F=np.array([q for i in range(nV-1) for j in range(nU-1) for q in ((i*nU+j,i*nU+nU+j,i*nU+j+1),(i*nU+j+1,i*nU+nU+j,i*nU+nU+1+j))]);v=np.repeat(ys,nU);u=np.tile(np.linspace(0,1,nU),nV);lf=TR[(bv[TR][:,:,1].max(1)<1.12)];X=drape(X,F,(v<.07)*1.,[(bv,lf)],frames=frames,thick=.009,stiff=14.);N=normals(X,F)
    if (N*(X*[1,0,1])).sum()<0:F=F[:,::-1];N=-N
    fold=np.sin(np.tile(fo,nV))*.5+.5;c=LIN*(.62+.46*fold)[:,None]*(1-.42*smooth(v,.55,1.05)[:,None]*np.array([.8,1,1.1]))*(1+.05*r.normal(size=(len(v),1)));FG.put('silk|mud',X,F,np.c_[u*7.,v*3.2],kweights(X),c,N);G=X.reshape(nV,nU,3)[-1];SM.bead(G,.0075,'silk|mud',LIN*.55,kweights(G),5,False,step=.014);return X.reshape(nV,nU,3),N.reshape(nV,nU,3)
def roll(y,r,tone,seed,lift=0.,amp=.012,mat='silk|mud',bone=None):      # twisted cloth round the waist
    A=np.linspace(0,2*np.pi,61);q=np.random.default_rng(seed).uniform(0,6.28,2);R=nd.gaussian_filter1d(girth(y,A[:-1]),1.5,mode='wrap');R=np.r_[R,R[:1]]+r*.55+lift;C=np.c_[np.sin(A)*R,y+amp*np.sin(A*2+q[0])+.006*np.sin(A*5+q[1]),np.cos(A)*R-.005];w=np.zeros((61,len(P.B)));w[:,P.B.index('hips')]=.7;w[:,P.B.index('spine_01')]=.3;SM.bead(C,r,mat,tone,w,9,True,twist=46,step=.022)
def hang(names,root,L,w,seed,tone,n=10,m=7,lean=(0,0,0)):      # a torn end of cloth
    r=np.random.default_rng(seed);u=np.linspace(-1,1,m);X=[];C=[]
    for i in range(n):
        t=i/(n-1)
        for j,x in enumerate(u):ln=L*(1-.30*r.random()*(i==n-1)-.12*abs(x)*(j%2));X.append(np.array(root)+np.array([x*w*(.45+.55*min(1,t*2.2)),-t*ln,.022*np.cos(x*5+seed)*(.4+t)+.035*np.sin(np.pi*t)])+np.array(lean)*t);C.append(tone*(.72+.35*np.cos(x*5+seed)*.5+.1)*(1-.35*t))
    X=np.array(X);F=np.array([q for i in range(n-1) for j in range(m-1) for q in ((i*m+j,i*m+m+j,i*m+j+1),(i*m+j+1,i*m+m+j,i*m+m+1+j))]);N=normals(X,F)
    if N[:,2].sum()<0:F=F[:,::-1];N=-N
    k=smooth(-(X[:,1]-J[names[1]][1]),-.05,.05)[:,None];FG.put('silk|mud',X,F,np.c_[np.tile(u*.5,n),np.repeat(np.linspace(0,1,n),m)*L*3.4],W1(names[0])*(1-k)+W1(names[1])*k,np.array(C),N)
if STAR<3:
    skirt(TOPK,{1:150,2:150}[STAR],{1:26,2:26}[STAR],{1:15,2:14}[STAR]);now('skirt')
    for i,(dy,r_,l_) in enumerate(((-.034,.026,.004),(.004,.030,.010),(.040,.022,.004))):roll(TOPK-.02+dy,r_,LIN*(.95-.10*i),i,l_)
    k0=J['knot_1']+[0,.03,.012];r=np.random.default_rng(3)
    for i in range(3):      # the knot itself: three fat turns of cloth over each other
        a=np.linspace(0,2*np.pi,15);t_=[.4,-.9,1.7][i];C=k0+np.c_[np.cos(a)*.044*np.cos(t_)-np.sin(a)*.016*np.sin(t_),np.cos(a)*.044*np.sin(t_)+np.sin(a)*.016*np.cos(t_),.022+.016*np.sin(a+i*2)];SM.bead(C,.019,'silk|mud',LIN*[1.05,.9,.97][i],pick('hips',15),8,True,twist=20,step=.016)
    hang(('knot_1','knot_2'),J['knot_1']+[-.015,.01,.02],.40,.060,2,LIN*1.02,lean=(-.02,0,.03));hang(('knot_1','knot_2'),J['knot_1']+[.045,.01,.01],.29,.050,5,LIN*.9,lean=(.04,0,.02))
# ------------------------------------------------------------------ what he holds
at,g_,f_=HR['at'],HR['g'],HR['f'];s_g=np.cross(g_,f_);on_=lambda t:at+np.asarray(t)[...,None]*g_
if STAR==1:      # a reed as tall as a wall: they hemmed her in as a reed fence would
    lo,hi=-1.02,.86;t=np.linspace(lo,hi,60);nodes=np.linspace(lo+.09,hi-.05,9);R=.0175*(1-.22*(t-lo)/(hi-lo));C=on_(t)+f_*(.010*np.sin((t-lo)*2.6))[:,None]-f_*.010*np.sin(-lo*2.6)
    kn=lambda q:np.exp(-((q[:,None]-nodes)/.010)**2).max(1);SM.tube(C,R*(1+.32*kn(t)),'silk|wood','staff',lambda v:STRAW*(1-.38*kn(lo+v*(hi-lo))[:,None])*(1.02-.35*smooth(v,.25,0)[:,None]),9,uv=(1,5))
    top=C[-1]
    def blade(p,d,L,w,bend,tone,seed,rows=9):
        r=np.random.default_rng(seed);d=n_(d);p=np.array(p,float);X=[];q=n_(np.cross(d,g_)+1e-3);ts=np.linspace(0,1,rows);C=[]
        for i,s in enumerate(ts):
            wd=w*(.55+.9*np.sin(np.pi*min(1,s*.75+.12)))*(1-s**3)+.0006;up=n_(np.cross(q,d));X+=[p-q*wd,p+up*wd*.35,p+q*wd];C+=[tone*.82,tone*(1.0+.12*s),tone*.88];d=n_(d+np.array(bend)*(.5+s)/rows);p=p+d*L/(rows-1)
        F=[z for i in range(rows-1) for j in (0,1) for z in ((i*3+j,i*3+j+1,i*3+3+j),(i*3+j+1,i*3+4+j,i*3+3+j))];FG.put('silk|blade',np.array(X),F,np.c_[np.tile([0,.5,1],rows)*.4+r.random(),np.repeat(ts,3)*1.4],'staff',np.array(C))
    FG.tex['blade']={**FG.tex['wood'],'two':1};r=np.random.default_rng(12)
    for i in range(26):      # the head of the reed: a full brush of leaves, longest in the middle
        a=i*2.4;u=(i+.5)/26;o=np.cos(a)*f_+np.sin(a)*s_g;blade(top-g_*(.16*u),g_*(1.7-.55*u)+o*(.05+.42*u),r.uniform(.42,.60)*(1-.25*u),.0135,o*(.15+1.15*u)-g_*(.8*u**2),STRAW*r.uniform(.80,1.18),i)
    for i,(t_,a) in enumerate(((.52,.4),(.60,2.6),(.36,4.4),(.44,1.5),(.22,5.6))):o=np.cos(a)*f_+np.sin(a)*s_g;blade(on_(t_),g_*1.2+o*.6,.34,.0120,o*1.4-g_*2.2,STRAW*.86,60+i,10)
if STAR==2:      # a sceptre that is half a mace, its head a ring of spikes over a ribbed column
    ft=1.25;lo,hi=-1.0,.42;SM.tube(on_(np.linspace(lo,hi,26)),np.full(26,.0195),'metal|metal','staff',BRZ*.72,12,uv=(1,4))
    for q in (-.93,-.62,-.12,.12,.34):SM.lathe([(-.022,.0195),(-.017,.029),(-.006,.033),(.006,.033),(.017,.029),(.022,.0195)],on_(q),g_,'metal|metal','staff',BRZ,12)
    pr=[(.38,.020),(.39,.044),(.41,.050),(.43,.042),(.44,.036)]+[z for i in range(5) for z in ((.450+i*.052,.040+i*.0045),(.462+i*.052,.052+i*.0045),(.486+i*.052,.052+i*.0045),(.497+i*.052,.041+i*.0045))]+[(.715,.066),(.735,.078),(.760,.078),(.775,.055),(.79,.030)];SM.lathe(pr,at,g_,'metal|engraved','staff',BRZ*1.05,16,uv=(3,6))
    for i in range(6):a=i/6*2*np.pi;o=np.cos(a)*f_+np.sin(a)*s_g;SM.tube(bez([on_(.44)+o*.050,on_(.58)+o*.070,on_(.70)+o*.075,on_(.77)+o*.105],7),np.array([.010,.013,.013,.013,.012,.009,.003]),'metal|metal','staff',BRZ*1.1,6)
    c0=on_(.905);A=np.linspace(0,2*np.pi,33);ring=c0+np.c_[np.cos(A)]*f_*.115+np.c_[np.sin(A)]*g_*.120;SM.bead(ring,.0190,'metal|metal',BRZ,pick('staff',33),8,True,step=.022)
    for i in range(9):a=-.62+i/8*(np.pi+1.24);o=np.cos(a)*f_+np.sin(a)*g_;SM.tube(np.array([c0+o*.125,c0+o*.150,c0+o*.172,c0+o*.205]),np.array([.019,.0165,.0105,.0015]),'metal|metal','staff',BRZ*1.12,7)
    SM.lathe([(-.115,.010),(-.10,.024),(-.03,.030),(.01,.022),(.03,.026),(.05,.017),(.085,.002)],c0,g_,'metal|metal','staff',BRZ*1.1,10)
    # the chain: thick rings of fired clay from his left shoulder, across his breast, to the mace at his belt
    front=np.array([[.155,1.545,-.02],[.150,1.52,.10],[.095,1.42,.22],[.015,1.32,.24],[-.035,1.235,.22],[-.01,1.16,.21],[.07,1.10,.20],[.150,1.075,.17]]);back=np.array([[.155,1.545,-.02],[.16,1.50,-.16],[.13,1.36,-.24],[.12,1.22,-.24],[.17,1.08,-.18],[.21,1.05,-.05]]);CLN=np.array([G_(150,126,100),G_(132,108,84),G_(160,134,104)])
    def links(path,n0,seed):
        C=curve(path,200);C=np.array([np.array((lambda q:np.array(q[0])+np.array(q[1])*.026)(TORSO.find_nearest(tuple(p)))) for p in C]);C=nd.gaussian_filter1d(C,5,axis=0,mode='nearest');k=tidy(C);n=int(k[-1]/.062);r=np.random.default_rng(seed)
        for i in range(n):
            s=(i+.5)/n*k[-1];p=np.array([np.interp(s,k,C[:,j]) for j in range(3)]);p2=np.array([np.interp(s+.02,k,C[:,j]) for j in range(3)]);d=n_(p2-np.array([np.interp(s-.02,k,C[:,j]) for j in range(3)]));q=TORSO.find_nearest(tuple(p));n1=n_(np.array(q[1])-d*(np.array(q[1])@d));l=np.cross(d,n1);a_=(.42 if i%2 else -.62)+r.normal()*.06;u=l*np.cos(a_)+n1*np.sin(a_);A=np.linspace(0,2*np.pi,15);X=p+n1*.012+np.cos(A)[:,None]*d*.046+np.sin(A)[:,None]*u*.034;w=share(bw,p[None],bv)[0];w[ARM_I]=0;w/=w.sum();SM.bead(X,.0150,'silk|stone',CLN[i%3],np.repeat(w[None],15,0),7,True,step=.017)
    ARM_I=[i for i,b in enumerate(P.B) if b.startswith(('arm','fist','index','thumb'))];links(front,0,1);links(back,0,2)
    # and the mace that hangs there, a lump of rough stone on a bound handle
    m0=J['mace_1'];d=n_(np.array([.24,-.93,.10]));SM.bead(m0+np.c_[np.cos(A)]*n_(np.cross(d,[0,0,1]))*.036+np.c_[np.sin(A)]*d*.045+d*.02,.0135,'silk|stone',CLN[0],pick('mace_1',33),7,True,step=.018)
    SM.lathe([(.055,.012),(.06,.030),(.075,.034),(.09,.026),(.10,.021),(.20,.022),(.205,.029),(.22,.029),(.225,.022),(.30,.024),(.31,.036),(.335,.040),(.36,.034)],m0,d,'metal|metal','mace_2',BRZ,12);r=np.random.default_rng(4);v,f=boss(1.,260,1.);kn=n_(np.array([[np.cos(i*2.4)*np.sqrt(1-y*y),y,np.sin(i*2.4)*np.sqrt(1-y*y)] for i,y in enumerate(np.linspace(-.9,.9,17))]));spk=np.exp((v@kn.T-1)*26).max(1);X=v*(.066+.050*spk*(1+.12*r.normal(size=len(v))))[:,None]*[1,1.12,1]+m0+d*.435;T=X[f];fn=n_(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]));vn=normals(X,f)
    FG.put('silk|stone',T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),(T.reshape(-1,3)[:,:2]+T.reshape(-1,3)[:,2:])*5,'mace_2',(G_(150,124,96)*(.60+.5*spk[:,None]))[f.ravel()],n_(np.repeat(fn,3,0)*.6+vn[f.ravel()]*.5))
if STAR==3:exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gallu_four.py')).read())
now('dressed')
if not os.environ.get('QUICK'):settle(FG,skip=())
FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
