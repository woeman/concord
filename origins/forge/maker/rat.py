# The Rat of the Dam (Sheba), from its painting: python rat.py STAR. A brown rat with chalky teeth; iron teeth and a collar of dam blocks; then as big as an ox, with the broken wall of Marib on its back and the water coming through.
import bpy,os,sys,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from murid import *
from grove import rope,rockpicture,rock,Rt,noise2
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(170+STAR)
LK={1:dict(girth=1.02,leg=1.12,hk=1.25),2:dict(girth=1.12,leg=1.27,head=(0,.915,.37),tilt=7.,hk=1.44),3:dict(girth=1.20,leg=1.22,head=(0,.70,.42),tilt=16.,hk=1.26,fierce=1)}[STAR]
C=Murid(LK);H=C.H;l_=C.k['leg'];g_=C.k['girth']
if STAR==3:C.add('wall','spine_02',(0,.90,-.12))
FG=Figure(f'm{STAR}',C.B,C.J);X_=Hide(FG,C);SM=Smith(X_,C.B,1.5);stuffs(FG.tex,seed=5,tarnish=.6,tag=FG.tag+'-');bn=lambda n,k=1:X_.bone(n,k);T_=FG.tag+'-'
PINK=G_(214,142,122)
# ---------------------------------------------------------------- the coat: long and rough on the back, short on the face, and bare pink skin on hands, nose and ears
EAR=C.o((.092+.055,.088+.07,-.03))
def paint(p,n,kind):
    y=p[:,1];z=p[:,2];hl=C.i(p.astype(f4)).astype(float);h=np.zeros(len(p));sf=smooth(hl[:,2],-.14,.06)*(z>.2)*smooth(hl[:,1],-.27,-.15);nn=np.abs(n)**3+1e-6;nn=nn/nn.sum(1,keepdims=True)
    X=p[:,0]+.014*N3(p,6.);leg=smooth(-y,-.42,-.20)*(1-sf);al=(.55*(1-leg)+.1*leg)*y*-1-(.84*(1-leg)+.12*leg)*z-leg*y*.6;cr=.84*y-.55*z
    def fl_(F,a,k):g=lambda u,v,w:F(np.c_[u*a,np.full(len(p),w)+u*.7,v*k],1.);b=nn[:,0]*g(cr,al,0)+nn[:,1]*g(X,z,7.3)+nn[:,2]*g(X,y,3.1);return (1-sf)*b/np.sqrt((nn**2).sum(1))+sf*F(hl*[a*1.15,a*1.15,k*1.5],1.)
    fine=fl_(N1,230,38);clump=fl_(N2,74,17);mid=fl_(N3,130,26);long_=(1-sf)*(1-leg);st=.65*fine+(.24+.40*long_)*clump+.34*mid;big=N1(p,2.4)+.5*N2(p,6.)
    A,B,D_,E_={1:(G_(112,78,54),G_(74,50,36),G_(162,118,80),G_(46,32,25)),2:(G_(118,92,68),G_(78,58,43),G_(170,140,104),G_(50,38,30)),3:(G_(106,68,43),G_(66,42,29),G_(170,112,62),G_(40,27,21))}[STAR]
    c=np.ones((len(p),3))*A;c=mixc(c,B,smooth(big,-.4,1.5)*.5);c=mixc(c,D_,np.clip(smooth(st,.3,1.9)*.55,0,1));c=mixc(c,E_,np.clip(-st*.5,0,1)*.62);c=mixc(c,D_,smooth(-n[:,1],.2,.9)*(1-leg)*.35);c=mixc(c,E_,np.exp(-(np.abs(p[:,0])/.11)**2)*smooth(n[:,1],.4,.95)*(1-sf)*.40)
    h+=(.0011*st+.0030*long_*clump)*(kind!=1)
    if STAR==2:dust=np.clip(smooth(n[:,1]+.35*N1(p,5),.0,1.3)*(.30+.14*clump)+smooth(N2(p,95)+.7*N1(p,8),1.3,2.2)*.42*(n[:,1]>-.3),0,.5);c=mixc(c,G_(190,172,138),dust*(kind!=1))
    ax=np.abs(hl[:,0]);spot=lambda a,s_:np.exp(-(((ax-a[0])/s_[0])**2+((hl[:,1]-a[1])/s_[1])**2+((hl[:,2]-a[2])/s_[2])**2));pk=PINK*(.92+.10*N3(p,40))[:,None]
    # bare skin
    hand=np.clip(smooth(-y,-.20*l_,-.10*l_)+(kind==1),0,1)*(sf<.1);bare=mixc(pk*{1:.96,2:.94,3:.86}[STAR],G_(150,88,72),np.clip(.4+.6*N2(p,30),0,1)*.45);c=mixc(c,bare,hand*.94);h=h*(1-hand*.9)+hand*.0012*N2(p*[1,1,2.2],44)
    ec=np.array([.092,.088,-.018]);nE=n_(np.array([.52,.10,.80]));ue=n_(np.array([.55,.80,-.40]));ue=n_(ue-nE*(ue@nE));hq=np.c_[ax,hl[:,1:]]-ec;eu_=hq@ue;er=np.linalg.norm(hq-ue*.040,axis=1);inear=smooth(-er,-.092,-.066)*(eu_>-.006)*(sf>.05);sideN=(n*np.c_[np.sign(p[:,0]+1e-9),np.ones(len(p)),np.ones(len(p))])@nE
    c=mixc(c,mixc(pk*1.02,G_(170,84,72),np.clip(smooth(-np.linalg.norm(hq-ue*.030,axis=1),-.046,-.012)*.75,0,1)),inear*np.where(sideN>.0,.96,.62));h=h*(1-inear*.85)
    nose=spot((.0,-.022,.372),(.036,.028,.030));c=mixc(c,G_(222,124,110),np.clip(nose*1.5,0,.95)*(kind!=1));h=h*(1-np.clip(nose*1.4,0,.9))
    muz=smooth(hl[:,2],.20,.33)*(hl[:,1]<-.030)*sf;c=mixc(c,G_(226,206,180) if STAR<3 else G_(196,140,92),muz*{1:.75,2:.45,3:.4}[STAR]);c=mixc(c,G_(120,58,52),np.clip(.9*spot((.018,-.024,.384),(.010,.008,.012)),0,.9)*(kind==0))
    c=mixc(c,G_(46,28,24),np.clip(spot((.076,.018,.155),(.030,.026,.030))*(.85 if STAR<3 else .5),0,.85)*sf)
    for i in range(3):
        for j in range(4):c=mixc(c,G_(60,38,30),.7*np.exp(-(((ax-(.052+.004*i))/.012)**2+((hl[:,1]+.030+.013*i)/.0035)**2+((hl[:,2]-(.345-.022*j))/.0045)**2))*sf)      # the dots its whiskers grow from
    if STAR==3:c=mixc(c,G_(255,190,96),np.clip(.85*spot((.082,.046,.150),(.040,.026,.040))+.45*spot((.078,.0,.17),(.045,.060,.055)),0,.85)*sf)      # lit by its own eyes
    mth=(hl[:,1]<-.070)*(np.abs(hl[:,0])<.036)*(hl[:,1]>-.13)*(hl[:,2]>.06)*(n[:,1]<-.2)*(kind==0)*sf;c=mixc(c,G_(112,44,42),mth*.9);jt=(kind==2)*(n[:,1]>.3);c=mixc(c,G_(150,66,60),jt*.85)
    return np.clip(c,0,1),h
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.115-m)&(q[:,1]>-.150-m)&(c[:,2]>.18))(C.i(c.astype(f4)))
nb,nh=(11000,6500) if STAR<3 else (10500,6000)
b=half(C.solid,(0,.0,-.86),(.56,1.20,.90),.0066,nb,keep=lambda c:~keep_h(-.008)(c));now('body')
hd=half(C.solid,(0,H[1]-.36,H[2]-.22),(.34,H[1]+.36,H[2]+.56),.0040,nh,keep=keep_h(0));jw=half(C.jaw,(0,H[1]-.44,H[2]-.12),(.20,H[1]+.1,H[2]+.52),.0050,900);now('head')
feet=[half(lambda p,f=f:C.foot(p,f),(.08,-.01,.24) if f else (.08,-.01,-.62),(.37,.17,.60) if f else (.37,.17,-.12),.0042,1700,mid=False) for f in (True,False)]
wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.03,.10);wj=bn('jaw',len(jw[0]))*jwt+bn('head',len(jw[0]))*(1-jwt)
fz=smooth(feet[1][0][:,2],-.46,-.38)[:,None];hf=bn('hind_L_4',len(fz))*fz+bn('hind_L_3',len(fz))*(1-fz)
X_.skin('body',[(*b,wb,0),(*feet[0],bn('fore_L_4',len(feet[0][0])),1),(*feet[1],hf,1)],paint,1536,size=832,bumps=704,rough=.80,q=88)
X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size=704,bumps=640,rough=.76,q=90);now('painted')
TR=X_.tree();two_=lambda a:np.vstack([a,a*[-1,1,1]]);BF=two_(b[0]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BW=np.vstack([wb,C.mirror(wb)]);HF=two_(hd[0]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HW=np.vstack([wh,C.mirror(wh)])
AV=np.vstack([BF,HF]);AF=np.vstack([BFf,HFf+len(BF)]);AW=np.vstack([BW,HW]);KT=cKDTree(AV);near_=lambda P:AW[KT.query(np.atleast_2d(P))[1]];hd_=lambda v:n_(np.asarray(C.o(tuple(v)),float)-np.asarray(C.o((0,0,0)),float));hk=C.k['hk']
FG.tex['eye']=dict(rough=.06,metal=0);FG.tex['lampeye']=dict(glow=[1.,.72,.34],rough=.4,metal=0)
for m in (1,-1):      # round black eyes; at the last, lamps
    c=C.o((m*.0700,.0205,.1430));r_=hk*.0325;q,qf=boss(r_,500,1.);f_=hd_((m*.80,.05,.52));z=q@f_/r_;X_.put('silk|eye' if STAR<3 else 'silk|lampeye',c+q,qf,None,'head',np.where((z>.80)[:,None],G_(8,6,6),np.where((z>.55)[:,None],G_(52,30,20),G_(20,14,12))) if STAR<3 else np.where((z>.6)[:,None],G_(255,240,196),G_(255,196,104)))
    # whiskers, in four rows, sweeping back
    for i in range(12):
        j,k_=i%4,i//4;p=C.o((m*(.056+.003*k_),-.030-.013*k_,.345-.022*j));d=hd_((m*(.80+.05*j),.16-.20*k_+.05*np.sin(i*2.3),.36-.26*j));L=hk*(.17+.045*j-.02*k_)*(1.1 if STAR==3 else 1.);bk=hd_((m*.2,-.35,-.55));P,F,U,N=tube([p,p+d*L*.35,p+d*L*.72+bk*L*.10,p+d*L+bk*L*.28],[.0021,.0017,.0012,.0005],4);X_.put('silk|eye',P,F,U,'head',G_(216,196,170)*(.8 if STAR<3 else .72),N)
    for f,q in C.claws():q=np.array(q)*[m,1,1];P,F,U,N=tube(curve(q,5),np.array([.0095,.0085,.0065,.004,.0012])*l_,6);S_='L' if m>0 else 'R';X_.put('metal|horn',P,F,U,f"{'fore' if f else 'hind'}_{S_}_4",G_(150,116,92),N)
# the teeth that went through the dam: long, flat and chisel cut
FG.tex['tooth']=dict(rough=.62,metal=0) if STAR==1 else dict(rough=.30,metal=.45)
tt=G_(236,226,204) if STAR==1 else G_(178,182,190);LT={1:.066,2:.076,3:.066}[STAR]
def incisor(root,tip,w,th,W,out):
    a,e=C.o(root),C.o(tip);d=n_(e-a);u=hd_((1,0,0));v=np.cross(d,u);v=v if v@hd_(out)>0 else -v;L=np.linalg.norm(e-a);P=[];n=7
    for i in range(n):
        t=i/(n-1);bow=v*.012*hk*t*(1-t)*2;hw=w*hk*(1-.10*t);ht=th*hk*(1-.35*t)
        for x,y in ((-1,.35),(-.62,1),(.62,1),(1,.35),(1,-.7),(-1,-.7)):P.append(a+d*L*(t if y>0 else min(t,.80+.0*t))+bow+u*hw*x+v*ht*y)
    P=np.array(P);k=6;F=[q for i in range(n-1) for j in range(k) for q in ((i*k+j,i*k+(j+1)%k,(i+1)*k+j),(i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))]+[((n-1)*k,(n-1)*k+j,(n-1)*k+j+1) for j in range(1,k-1)];F=np.array(F);cen=P.reshape(n,k,3).mean(1).repeat(k,0);T=P[F];fn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
    if (fn*(T.mean(1)-cen[F].mean(1))).sum()<0:F=F[:,::-1];fn=-fn
    fn=n_(fn);t_=np.repeat(np.arange(n)/(n-1),k)[F].reshape(-1,1);X_.put('metal|tooth',P[F].reshape(-1,3),np.arange(len(F)*3).reshape(-1,3),P[F].reshape(-1,3)[:,:2]*8,W,tt*(.62+.40*t_)*(1 if STAR==1 else .85+.25*np.repeat(np.abs(fn[:,1:2]),3,0)),np.repeat(fn,3,0))
for m in (1,-1):
    incisor((m*.0135,-.052,.338),(m*.0125,-.066-LT,.352),.0148,.0120,'head',(0,.2,1));incisor((m*.0100,-.098,.272),(m*.0095,-.098+LT*.55,.312),.0095,.0085,'jaw',(0,.2,1))
    if STAR==2:
        for i in range(4):x=(.030+.004*i,-.070,.290-.032*i);incisor((m*x[0],x[1],x[2]),(m*x[0],x[1]-.030+.002*i,x[2]+.004),.0080,.0080,'head',(m*1.,0,.2));incisor((m*(x[0]-.006),-.108,x[2]-.030),(m*(x[0]-.004),-.080,x[2]-.026),.0070,.0070,'jaw',(m*1.,0,.2))
now('head dressed')
# the tail: thick, ringed, bare
tl=curve([np.array([0,.40,-.50])]+[C.J[f'tail_{i}'] for i in range(1,6)]+[np.array(C.tip)],72);tl[:,1]=np.maximum(tl[:,1],np.interp(np.linspace(0,1,72),[0,.35,1],[.05,.050,.018]));R=np.interp(np.linspace(0,1,72),[0,.10,.35,.7,1],[.086,.074,.054,.034,.012])*l_
k_=np.arange(72);ringd=1-.045*(k_%2);Xt,Ft,Ut,Nt=tube(tl,R*ringd,14);r=np.random.default_rng(4);n=256;V,U=np.mgrid[0:n,0:n]/n;g=noise2(r,n);sc=np.abs(((V*32)%1)-.5)*2;ce=np.abs(((U*18+.5*(np.floor(V*32)%2))%1)-.5)*2;hh=np.minimum(np.clip((1-sc)*3,0,1),np.clip((1-ce)*4,0,1));cc=np.ones((n,n,3))*G_(255,246,240)*(.80+.20*hh+.05*g(9)+.04*g(2))[...,None];cc=mixc(cc,cc*G_(190,150,140),np.clip(g(20)*.4,0,.6));save(np.clip(cc,0,1),T_+'tail-c.png');save(bumpmap(nd.gaussian_filter(hh,.8),1.6),T_+'tail-n.png');FG.tex['tail']=dict(c=T_+'tail-c.png',n=T_+'tail-n.png',rough=.55,metal=0,size=256,bumps=256)
X_.put('hide|tail',Xt,Ft,Ut*[2,3.2],C.tailw(Xt),PINK*{1:.92,2:.90,3:.80}[STAR]*np.interp(Xt[:,1],[0,.05,.3],[.70,.95,1.])[:,None],Nt);now('tail')
# ---------------------------------------------------------------- dressed stone, from the dam at Marib
def sw(P):      # what lies on its back rides on its spine, and never on a leg
    P=np.atleast_2d(P);SP=[('hips',-.46),('spine_01',-.20),('spine_02',.02),('chest',.24)];k=np.interp(P[:,2],[s_[1] for s_ in SP],range(4));W=np.zeros((len(P),len(C.B)));i=np.minimum(2,k.astype(int));f=k-i
    for a in range(3):W[i==a,C.B.index(SP[a][0])]+=(1-f)[i==a];W[i==a,C.B.index(SP[a+1][0])]+=f[i==a]
    return W
from scipy.spatial import ConvexHull
def stone(c,size,R,W,seed,tone,jit=.05,ch=.10,mat='hide|stone',rep=2.6):      # a squared block: worn edges, a corner or two knocked off
    g=np.random.default_rng(seed);s_=np.asarray(size,float)*.5;v=[]
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                k=ch*g.uniform(.5,1.7)*(3.2 if g.random()<.10 else 1.);j=g.normal(size=3)*jit
                for ax in range(3):q=np.array([sx,sy,sz],float)+j;q[ax]-=np.sign(q[ax])*k*s_.min()/s_[ax];v.append(q)
    v=np.array(v)*s_;H_=ConvexHull(v);F=orient(v,H_.simplices);T_v=v[F];fn=n_(np.cross(T_v[:,1]-T_v[:,0],T_v[:,2]-T_v[:,0]));P=[];N=[];U=[];K=[];tn=np.asarray(tone)*g.uniform(.80,1.12)*(1+g.normal(size=3)*.02);of=g.random(2)
    for f,n0 in zip(F,fn):
        ax=np.argmax(np.abs(n0));o=[i for i in range(3) if i!=ax];n1=R@n0
        for i in f:P.append(c+R@v[i]);N.append(n1);U.append(v[i][o]*rep+of);K.append(tn*(.80+.24*n1[1]))
    X_.put(mat,np.array(P),np.arange(len(P)).reshape(-1,3),np.array(U),W,np.array(K),np.array(N))
if STAR>1:rockpicture(FG,'stone',(226,218,206) if STAR==2 else (236,222,198),n=512,seed=8)
if STAR==2:      # a collar gnawed out of the wall itself, strung on a cord
    cc=np.array([0,.745,.235]);ax_=n_(np.array([0,.42,.90]));R,D,ax=ringed(C,cc,ax_,.030,AV,AF,96);CL=np.array(R)[:-1] if np.allclose(R[0],R[-1]) else np.array(R);n=len(CL);wR=nd.gaussian_filter1d(near_(CL),3,axis=0,mode='wrap');kt=cKDTree(CL);rope(X_.put,list(CL)+[CL[0]],.016,lambda P:wR[kt.query(P)[1]],G_(150,112,72),sides=7,closed=True)
    ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(CL,axis=0),axis=1))];m_=10;tone=G_(172,162,146)
    for i in range(m_):
        k=int(np.searchsorted(ln,(i+.5)/m_*ln[-1]))%n;t=n_(CL[(k+2)%n]-CL[k-2]);d=n_(D[k]-t*(D[k]@t));B_=np.stack([t,np.cross(d,t),d],1)@Rt.from_euler('xyz',rng.uniform(-20,20,3)+[0,0,rng.uniform(-14,14)],degrees=True).as_matrix();e=rng.uniform(.128,.158);stone(CL[k]+d*.022,(e*1.02,e*1.10,e*.98),B_,wR[k][None],40+i,tone,jit=.10,ch=.17,rep=3.2)
    now('collar')
if STAR==3:
    WL=bn('wall');SAND=G_(226,190,138);zc=-.20;TH=.44
    def chunk(m,x0,x1,top,seed,yaw,roll,lean):      # one side of the break: big fitted stones, a cornice near the top, and a ragged edge where the water came through
        g=np.random.default_rng(seed);R=Rt.from_euler('YZX',[yaw,roll,lean],degrees=True).as_matrix();pv=np.array([m*(x0+x1)/2,.90,zc]);y0=.82;rh=.074;cw_=.05;nr=int((top-y0)/rh);nc=int((x1-x0)/cw_);cor=int(nr*.72);i=0
        lo=[];hi=[]
        for r_ in range(nr):u=r_/(nr-1);lo.append(x0+.035*np.sin(r_*1.3+seed)+g.uniform(-.02,.03)+.05*(u<.25));hi.append(x1-.24*(1-smooth(u,-.05,.50))+g.uniform(-.035,.03)-.09*(u>.86))
        put=lambda x,e,y,h,z,d,i,tone,**k:stone(pv+R@(np.array([m*(x+e)/2,y+h/2,z])-pv),(e-x,h,d),R@Rt.from_euler('xyz',g.normal(size=3)*.7,degrees=True).as_matrix(),WL,seed*100+i,tone,**k)
        put(x0+.05,x1-.22,y0,(top-y0)*.80,zc,TH*.84,999,SAND*.30,jit=.02,ch=.05)      # the dark behind the joints
        for side in (1,-1):
            busy=np.zeros((nr,nc+3),bool)
            for r_ in range(nr):
                c_=0;hh=1
                while c_<nc+1:
                    if busy[r_,c_]:c_+=1;continue
                    f=1
                    while f<6 and c_+f<nc+1 and not busy[r_,c_+f]:f+=1
                    w=min(f,int(g.integers(3,6)));w=f if f-w==1 else w;h=1 if r_ in (cor-1,cor) or r_>=nr-1 else min(int(g.choice([1,2,2,3])),(cor-r_ if r_<cor else nr-r_));busy[r_:r_+h,c_:c_+w]=True
                    a=x0+c_*cw_;e=a+w*cw_;q=slice(r_,r_+h);a=max(a,np.mean(lo[q]));e=min(e,np.mean(hi[q]))
                    if e-a>.045 and not(r_>=nr-2 and g.random()<.35):out=.030 if r_==cor else 0.;d=TH*.5+out+g.uniform(-.010,.012);put(a+.003,e-.003+out,y0+r_*rh+.003,h*rh-.006 if r_!=cor else rh*.8,zc+side*d/2,d,i,SAND*(1.10 if r_==cor else g.uniform(.86,1.08)),jit=.045,ch=.085);i+=1
                    c_+=w
        for j in range(13):c=np.array([m*g.uniform(x0,x1-.16),.88+g.uniform(-.07,.05),zc+g.choice([-1,1])*g.uniform(.15,.24)]);rock(X_.put,c,g.uniform(.12,.22,3),WL,seed*7+j,moss=0,mat='hide|stone',tone=SAND*.74)
    chunk(1,.13,.76,1.60,3,-13,-4,-4);chunk(-1,.15,.72,1.68,5,10,5,-3)
    for i,(x,y) in enumerate([(x,y) for y in (.90,1.03,1.15,1.26) for x in (-.13,.0,.13)]):stone(np.array([x+.03*(i//3%2),y,zc-.12+.02*np.sin(i*2.)]),(.14,.125,.17),np.eye(3),WL,900+i,SAND*.80,jit=.04,ch=.08)      # what still stands between them
    for i,(x,y,z,s_) in enumerate(((.235,1.02,.12,.15),(-.10,1.035,.20,.14),(-.27,.98,.14,.16),(.08,1.02,.27,.10),(-.40,.86,.17,.12))):h=TR.find_nearest((x,y,z));q=np.array(h[0]);nr=np.array(h[1]);stone(q+nr*s_*.32,(s_*1.35,s_*.8,s_),Rt.from_euler('YXZ',[35*i-50,20*np.sin(i*3),25*np.cos(i*2)],degrees=True).as_matrix(),sw(q),950+i,SAND*.84,jit=.07,ch=.13)
    for z in (-.33,-.27):      # tied on, round the belly
        R,D,ax=ringed(C,np.array([0,.62,z]),(0,.0,1.),.012,AV,AF,72);kt=cKDTree(R);wR=sw(R);rope(X_.put,list(R),.017,lambda P:wR[kt.query(P)[1]],G_(138,100,64),sides=8,closed=True)
    now('wall')
    # ------------------------------------------------ the water: over the crest, down on its shoulders, and off both sides to the ground
    r=np.random.default_rng(12);n=512;g=lambda a,b:(lambda q:q/q.std())(nd.gaussian_filter(r.normal(size=(n,n//2)),(a,b),mode='wrap'));s1,s2,s3=g(52,3.2),g(30,8),g(16,1.5);st=.55*s1+.5*s2+.35*s3;fo=np.clip(.5+.42*st,0,1);cw=np.ones((n,n//2,3))*G_(118,140,144);cw=mixc(cw,G_(168,188,190),smooth(st,-.6,.6));cw=mixc(cw,G_(236,242,240),smooth(st,.45,1.5));cw=mixc(cw,G_(74,94,100),smooth(-st,.6,1.6)*.7);al=np.clip(.78+.50*st+.15*s2,0,1)
    from PIL import Image as I_
    I_.fromarray((np.dstack([np.clip(cw,0,1),al])*255).astype('u1'),'RGBA').save(T_+'water-c.png');FG.tex['water']=dict(c=T_+'water-c.png',mask=1,cut=.45,two=1,unlit=1,size=512);save(np.clip(np.dstack([cw]),0,1),T_+'pool-c.png');FG.tex['pool']=dict(c=T_+'pool-c.png',unlit=1,size=256);FG.tex['foam']=dict(c=T_+'pool-c.png',unlit=1,size=256)
    def wW(P):P=np.atleast_2d(P);a=smooth(P[:,1],.93,1.12)[:,None];b_=smooth(P[:,1],.10,.62)[:,None];return a*WL+(1-a)*(b_*sw(P)+(1-b_)*bn('root'))
    def sheet(pts,wid,side,seed,lift=0.,nl=30,nw=10,rep=1.5,wave=.016,tone=1.):      # a falling sheet; side: which way is across, at each point
        c=curve(pts,nl);sd=np.array([np.interp(np.linspace(0,1,nl),np.linspace(0,1,len(side)),[s_[j] for s_ in side]) for j in range(3)]).T;T=n_(np.gradient(c,axis=0));sd=n_(sd-T*(sd*T).sum(1,keepdims=True));up=np.cross(sd,T);w=np.interp(np.linspace(0,1,nl),np.linspace(0,1,len(wid)),wid);Lg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];g_=np.random.default_rng(seed);ph=g_.uniform(0,6,4);P=[];U=[];K=[]
        for i in range(nl):
            for j in range(nw):a=j/(nw-1)*2-1;P.append(c[i]+sd[i]*w[i]*(a+.05*np.sin(i*.9+ph[0]+a*3))+up[i]*(lift+.10*w[i]*(1-a*a)+wave*np.sin(a*6+ph[1]+i*.45)+wave*.6*np.sin(a*11+ph[2]-i*.3)));U.append((a*.5*max(.35,w[i]/.16)*.8+seed*.31,Lg[i]*rep*.75+seed*.17));K.append(tone*(.90+.14*np.sin(a*6+ph[1]+i*.45)))
        P=np.array(P);F=np.array([q for i in range(nl-1) for j in range(nw-1) for q in ((i*nw+j,i*nw+j+1,(i+1)*nw+j),(i*nw+j+1,(i+1)*nw+j+1,(i+1)*nw+j))]);X_.put('silk|water',P,F,np.array(U),wW(P),np.array(K)[:,None]*np.ones(3),normals(P,F))
    X1=(1,0,0)
    for lf,sd_,tn in ((0,1,.80),(.022,2,1.06)):
        sheet([(0,1.24,-.38),(0,1.335,-.28),(0,1.33,-.12),(0,1.20,.02),(0,1.07,.12),(0,1.02,.22)],[.15,.155,.17,.20,.25,.24],[X1,X1],sd_,lf,24,12,tone=tn)
        for m in (1,-1):
            k=1. if m>0 else .72;q=[(m*.10,1.12,.06),(m*.26,1.02,.09),(m*.40,.86,.10),(m*.485,.66,.09),(m*.515,.36,.08),(m*.53,.02,.08)];sheet([np.array(v)+[m*lf,0,0] for v in q],[.14,.165,.155,.135*k,.125*k,.15*k],[(0,0,1),(0,0,1)],sd_+3*m+4,lf,34,8,tone=tn)
    for m,z in ((1,.40),(-1,.43)):sheet([(m*.10,.36,z-.10),(m*.105,.24,z-.095),(m*.11,.01,z-.09)],[.030,.034,.050],[X1,X1],11+m,0,10,5,tone=1.)
    def splash(c,R_,seed,k=16,h=.13):      # where it lands: a pool, a crown of tongues, and drops
        g_=np.random.default_rng(seed);c=np.array(c,float);a=np.linspace(0,6.283,41)[:-1];rr=R_*(1+.13*np.sin(a*3+seed)+.08*np.sin(a*7+2*seed));P=np.vstack([[c+[0,.030,0]],c+np.c_[np.cos(a)*rr*.6,np.full(40,.024),np.sin(a)*rr*.6],c+np.c_[np.cos(a)*rr,np.full(40,.006),np.sin(a)*rr]]);F=np.array([(0,1+(j+1)%40,1+j) for j in range(40)]+[q for j in range(40) for q in ((1+j,1+(j+1)%40,41+j),(1+(j+1)%40,41+(j+1)%40,41+j))]);X_.put('silk|pool',P,F,P[:,[0,2]]*1.8,'root',np.r_[[1.1],np.full(40,1.0),np.full(40,.82)][:,None]*np.ones(3),np.tile([0,1.,0],(81,1)))
        for i in range(k):
            b_=i/k*6.283+g_.normal()*.12;d=np.array([np.cos(b_),0,np.sin(b_)]);r0=R_*g_.uniform(.30,.62);hh=h*g_.uniform(.45,1.25);P,F,U,N=tube([c+d*r0+[0,.0,0],c+d*(r0+.030)+[0,hh*.55,0],c+d*(r0+.085)+[0,hh,0]],[.026,.017,.003],5,flat=.6);X_.put('silk|foam',P,F,U,'root',np.ones(3)*g_.uniform(1.0,1.35),N)
            for _ in range(2):v,f=boss(g_.uniform(.006,.013),14,1.);X_.put('silk|foam',v+c+d*(r0+g_.uniform(.05,.17))+[0,hh*g_.uniform(.7,1.7),0],f,v[:,:2]*4,'root',np.ones(3)*1.35)
    splash((.54,0,.08),.24,1);splash((-.54,0,.08),.20,2,13,.10)
    for i in range(46):      # spray thrown off the crest and the shoulders
        a_=rng.uniform(0,6.283);c=np.array([rng.normal()*.16,1.16+rng.uniform(-.08,.26),.10+rng.normal()*.10])+[.12*np.cos(a_),0,.10*np.sin(a_)];v,f=boss(rng.uniform(.005,.012),12,1.);X_.put('silk|foam',v+c,f,v[:,:2]*4,WL,np.ones(3)*1.35)
    now('water')
if not os.environ.get('QUICK'):settle(FG,skip=('lampeye','water','foam','pool'))
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,muzzle=list(map(float,C.o((0,-.06,.37))))),open(FG.tag+'-bones.json','w'));now('done')
