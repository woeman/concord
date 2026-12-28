# The Rat of the Dam (Sheba), from its painting: python rat.py STAR. A brown rat with chalky teeth; iron teeth and a collar of dam blocks; then as big as an ox, with the broken wall of Marib on its back and the water coming through.
import bpy,os,sys,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from murid import *
from grove import rope,rockpicture,rock,Rt,noise2
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(170+STAR)
LK={1:dict(girth=.96,leg=1.12,hk=1.20),2:dict(girth=1.07,leg=1.27,head=(0,.880,.41),tilt=8.,hk=1.36),3:dict(girth=1.18,leg=1.22,head=(0,.70,.42),tilt=16.,hk=1.24,fierce=1)}[STAR]
C=Murid(LK);H=C.H;l_=C.k['leg'];g_=C.k['girth']
if STAR==3:C.add('wall','spine_02',(0,.90,-.12))
FG=Figure(f'm{STAR}',C.B,C.J);X_=Hide(FG,C);SM=Smith(X_,C.B,1.5);stuffs(FG.tex,seed=5,tarnish=.6,tag=FG.tag+'-');bn=lambda n,k=1:X_.bone(n,k);T_=FG.tag+'-'
PINK=G_(196,134,116)
# ---------------------------------------------------------------- the coat: long and rough on the back, short on the face, and bare pink skin on hands, nose and ears
EAR=C.o((.092+.055,.088+.07,-.03))
def paint(p,n,kind):
    y=p[:,1];z=p[:,2];hl=C.i(p.astype(f4)).astype(float);h=np.zeros(len(p));sf=smooth(hl[:,2],-.14,.06)*(z>.2)*smooth(hl[:,1],-.27,-.15);nn=np.abs(n)**3+1e-6;nn=nn/nn.sum(1,keepdims=True)
    X=p[:,0]+.014*N3(p,6.);leg=smooth(-y,-.42,-.20)*(1-sf);al=(.55*(1-leg)+.1*leg)*y*-1-(.84*(1-leg)+.12*leg)*z-leg*y*.6;cr=.84*y-.55*z
    def fl_(F,a,k):g=lambda u,v,w:F(np.c_[u*a,np.full(len(p),w)+u*.7,v*k],1.);b=nn[:,0]*g(cr,al,0)+nn[:,1]*g(X,z,7.3)+nn[:,2]*g(X,y,3.1);return (1-sf)*b/np.sqrt((nn**2).sum(1))+sf*F(hl*[a*1.15,a*1.15,k*1.5],1.)
    fine=fl_(N1,200,34);clump=fl_(N2,100,20);mid=fl_(N3,135,25);long_=(1-sf)*(1-leg);st=.80*fine+(.20+.08*long_)*clump+.40*mid;big=N1(p,2.4)+.5*N2(p,6.)
    A,B,D_,E_={1:(G_(112,78,54),G_(74,50,36),G_(162,118,80),G_(46,32,25)),2:(G_(118,92,68),G_(78,58,43),G_(170,140,104),G_(50,38,30)),3:(G_(106,68,43),G_(66,42,29),G_(170,112,62),G_(40,27,21))}[STAR]
    c=np.ones((len(p),3))*A;c=mixc(c,B,smooth(big,-.4,1.5)*.5);c=mixc(c,D_,np.clip(smooth(st,.3,1.9)*.55,0,1));c=mixc(c,E_,np.clip(-st*.5,0,1)*.62);c=mixc(c,D_,smooth(-n[:,1],.2,.9)*(1-leg)*.35);c=mixc(c,E_,np.exp(-(np.abs(p[:,0])/.11)**2)*smooth(n[:,1],.4,.95)*(1-sf)*.40)
    h+=(.0006*st+.0011*long_*clump)*(kind!=1)
    if STAR==2:dust=np.clip(smooth(n[:,1]+.35*N1(p,5),.0,1.3)*(.30+.14*clump)+smooth(N2(p,95)+.7*N1(p,8),1.3,2.2)*.42*(n[:,1]>-.3),0,.5);c=mixc(c,G_(190,172,138),dust*(kind!=1))
    ax=np.abs(hl[:,0]);spot=lambda a,s_:np.exp(-(((ax-a[0])/s_[0])**2+((hl[:,1]-a[1])/s_[1])**2+((hl[:,2]-a[2])/s_[2])**2));pk=PINK*(.92+.10*N3(p,40))[:,None]
    # bare skin
    hand=np.clip(smooth(-y,-.20*l_,-.10*l_)+(kind==1),0,1)*(sf<.1);bare=mixc(pk*{1:.96,2:.94,3:.86}[STAR],G_(150,88,72),np.clip(.4+.6*N2(p,30),0,1)*.45);c=mixc(c,bare,hand*.94);h=h*(1-hand*.9)+hand*.0012*N2(p*[1,1,2.2],44)
    ec,nE,ue=EARC,EARN,EARU;hq=np.c_[ax,hl[:,1:]]-ec;eu_=hq@ue;er=np.linalg.norm(hq-ue*.028,axis=1);inear=smooth(-er,-.062,-.046)*(eu_>-.006)*(sf>.05);sideN=(n*np.c_[np.sign(p[:,0]+1e-9),np.ones(len(p)),np.ones(len(p))])@nE
    c=mixc(c,mixc(pk*G_(236,226,226)*.98,G_(140,82,72),np.clip(smooth(-np.linalg.norm(hq-ue*.022,axis=1),-.032,-.008)*.75,0,1)),inear*np.where(sideN>.0,.96,.62));h=h*(1-inear*.85)
    nose=spot((.0,-.022,.372),(.036,.028,.030));c=mixc(c,G_(222,124,110),np.clip(nose*1.5,0,.95)*(kind!=1));h=h*(1-np.clip(nose*1.4,0,.9))
    muz=smooth(hl[:,2],.20,.33)*(hl[:,1]<-.030)*sf;c=mixc(c,G_(226,206,180) if STAR<3 else G_(196,140,92),muz*{1:.75,2:.45,3:.4}[STAR]);c=mixc(c,G_(120,58,52),np.clip(.9*spot((.018,-.024,.384),(.010,.008,.012)),0,.9)*(kind==0))
    c=mixc(c,G_(46,28,24),np.clip(spot((.076,.016,.150),(.024,.017,.026))*(.85 if STAR<3 else .5),0,.85)*sf)
    for i in range(3):
        for j in range(4):c=mixc(c,G_(60,38,30),.7*np.exp(-(((ax-(.052+.004*i))/.012)**2+((hl[:,1]+.030+.013*i)/.0035)**2+((hl[:,2]-(.345-.022*j))/.0045)**2))*sf)      # the dots its whiskers grow from
    if STAR==3:c=mixc(c,G_(255,190,96),np.clip(.85*spot((.082,.046,.150),(.040,.026,.040))+.45*spot((.078,.0,.17),(.045,.060,.055)),0,.85)*sf)      # lit by its own eyes
    mth=(hl[:,1]<-.070)*(np.abs(hl[:,0])<.036)*(hl[:,1]>-.13)*(hl[:,2]>.06)*(n[:,1]<-.2)*(kind==0)*sf;c=mixc(c,G_(112,44,42),mth*.9);jt=(kind==2)*(n[:,1]>.3);c=mixc(c,G_(150,66,60),jt*.85)
    return np.clip(c,0,1),h
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.115-m)&(q[:,1]>-.150-m)&(c[:,2]>.18))(C.i(c.astype(f4)))
nb,nh=(11000,6500) if STAR<3 else (10500,6000)
b=half(C.solid,(0,.0,-.86),(.56,1.20,.90),.0066,nb,keep=lambda c:~keep_h(-.008)(c));now('body')
hd=half(C.solid,(0,H[1]-.36,H[2]-.22),(.34,H[1]+.36,H[2]+.72),.0040,nh,keep=keep_h(0));jw=half(C.jaw,(0,H[1]-.44,H[2]-.12),(.20,H[1]+.1,H[2]+.66),.0050,900);now('head')
feet=[half(lambda p,f=f:C.foot(p,f),(.08,-.01,.24) if f else (.08,-.01,-.62),(.37,.17,.60) if f else (.37,.17,-.12),.0042,1700,mid=False) for f in (True,False)]
wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.03,.10);wj=bn('jaw',len(jw[0]))*jwt+bn('head',len(jw[0]))*(1-jwt)
fz=smooth(feet[1][0][:,2],-.46,-.38)[:,None];hf=bn('hind_L_4',len(fz))*fz+bn('hind_L_3',len(fz))*(1-fz)
X_.skin('body',[(*b,wb,0),(*feet[0],bn('fore_L_4',len(feet[0][0])),1),(*feet[1],hf,1)],paint,1536,size=1024,bumps=832,rough=.80,q=88)
X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size=704,bumps=640,rough=.76,q=90);now('painted')
TR=X_.tree();two_=lambda a:np.vstack([a,a*[-1,1,1]]);BF=two_(b[0]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BW=np.vstack([wb,C.mirror(wb)]);HF=two_(hd[0]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HW=np.vstack([wh,C.mirror(wh)])
AV=np.vstack([BF,HF]);AF=np.vstack([BFf,HFf+len(BF)]);AW=np.vstack([BW,HW]);KT=cKDTree(AV);near_=lambda P:AW[KT.query(np.atleast_2d(P))[1]];hd_=lambda v:n_(np.asarray(C.o(tuple(v)),float)-np.asarray(C.o((0,0,0)),float));hk=C.k['hk']
FG.tex['eye']=dict(rough=.06,metal=0);FG.tex['lampeye']=dict(glow=[1.,.72,.34],rough=.4,metal=0)
for m in (1,-1):      # round black eyes; at the last, lamps
    c=C.o((m*.0725,.0165,.1430));r_=hk*.0245;q,qf=boss(r_,500,1.);f_=hd_((m*.80,.05,.52));z=q@f_/r_;X_.put('silk|eye' if STAR<3 else 'silk|lampeye',c+q,qf,None,'head',np.where((z>.84)[:,None],G_(8,5,5),np.where((z>.30)[:,None],G_(158,88,44),G_(30,18,14))) if STAR<3 else np.where((z>.6)[:,None],G_(255,240,196),G_(255,196,104)))
    if STAR<3:      # a spark of light on the eye, and a brown one lower down
        FG.tex['glint']=dict(unlit=1,rough=.4,metal=0)
        for d_,k_,tn in ((hd_((m*.62,.42,.66)),.20,G_(255,244,226)),(hd_((m*.86,-.22,.46)),.27,G_(150,84,42))):d_=n_(d_);v,f=boss(r_*k_,60,1.);v=v-d_*(v@d_)[:,None]*.75;X_.put('silk|glint',c+d_*r_*.985+v,f,None,'head',tn)
    # whiskers, in four rows, sweeping back
    for i in (0,1,3,4,6,7,9):
        j,k_=i%4,i//4;p=C.o((m*(.056+.003*k_),-.030-.013*k_,.345-.022*j));d=hd_((m*(.80+.05*j),.16-.20*k_+.05*np.sin(i*2.3),.36-.26*j));L=hk*(.17+.045*j-.02*k_)*(1.1 if STAR==3 else 1.);bk=hd_((m*.2,-.35,-.55));P,F,U,N=tube([p,p+d*L*.35,p+d*L*.72+bk*L*.10,p+d*L+bk*L*.28],[.0013,.0011,.0008,.0003],4);X_.put('silk|eye',P,F,U,'head',G_(216,196,170)*(.8 if STAR<3 else .72),N)
    for f,q in C.claws():q=np.array(q)*[m,1,1];P,F,U,N=tube(curve(q,5),np.array([.0095,.0085,.0065,.004,.0012])*l_,6);S_='L' if m>0 else 'R';X_.put('metal|horn',P,F,U,f"{'fore' if f else 'hind'}_{S_}_4",G_(150,116,92),N)
# the teeth that went through the dam: long, flat and chisel cut
FG.tex['tooth']=dict(rough=.62,metal=0) if STAR==1 else dict(rough=.30,metal=.45)
tt=G_(236,226,204) if STAR==1 else G_(178,182,190);LT={1:.058,2:.064,3:.066}[STAR]
def incisor(root,tip,w,th,W,out):
    a,e=C.o(root),C.o(tip);d=n_(e-a);u=hd_((1,0,0));v=np.cross(d,u);v=v if v@hd_(out)>0 else -v;L=np.linalg.norm(e-a);P=[];n=7
    for i in range(n):
        t=i/(n-1);bow=v*.012*hk*t*(1-t)*2;hw=w*hk*(1-.10*t);ht=th*hk*(1-.35*t)
        for x,y in ((-1,.35),(-.62,1),(.62,1),(1,.35),(1,-.7),(-1,-.7)):P.append(a+d*L*(t if y>0 else min(t,.80+.0*t))+bow+u*hw*x+v*ht*y)
    P=np.array(P);k=6;F=[q for i in range(n-1) for j in range(k) for q in ((i*k+j,i*k+(j+1)%k,(i+1)*k+j),(i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))]+[((n-1)*k,(n-1)*k+j,(n-1)*k+j+1) for j in range(1,k-1)];F=np.array(F);cen=P.reshape(n,k,3).mean(1).repeat(k,0);T=P[F];fn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
    if (fn*(T.mean(1)-cen[F].mean(1))).sum()<0:F=F[:,::-1];fn=-fn
    fn=n_(fn);t_=np.repeat(np.arange(n)/(n-1),k)[F].reshape(-1,1);X_.put('metal|tooth',P[F].reshape(-1,3),np.arange(len(F)*3).reshape(-1,3),P[F].reshape(-1,3)[:,:2]*8,W,tt*(.62+.40*t_)*(1 if STAR==1 else .85+.25*np.repeat(np.abs(fn[:,1:2]),3,0)),np.repeat(fn,3,0))
for m in (1,-1):
    incisor((m*.0140,-.052,.358),(m*.0130,-.070-LT,.374),.0148,.0120,'head',(0,.2,1));incisor((m*.0100,-.098,.272),(m*.0095,-.098+LT*.55,.312),.0095,.0085,'jaw',(0,.2,1))
    if STAR==2:
        for i in range(4):x=(.030+.004*i,-.070,.290-.032*i);incisor((m*x[0],x[1],x[2]),(m*x[0],x[1]-.030+.002*i,x[2]+.004),.0080,.0080,'head',(m*1.,0,.2));incisor((m*(x[0]-.006),-.108,x[2]-.030),(m*(x[0]-.004),-.080,x[2]-.026),.0070,.0070,'jaw',(m*1.,0,.2))
# long coarse fur over his back, neck and haunches, so he is as fat and rough as he is painted
def tuftpicture(n=512):      # two narrow tufts side by side; each parts into three fine points, and hair by hair the skin shows between them
    from PIL import Image,ImageDraw
    g=np.random.default_rng(6);q=4;N=n*q;im=Image.new('RGBA',(N,N),(150,140,132,0));D=ImageDraw.Draw(im)
    for t in range(2):
        for i in range(66):
            a=int(g.integers(3));u=g.uniform(-1,1);end=(-.62,.05,.66)[a]+g.normal()*.05;L=(.80,.98,.70)[a]*g.uniform(.62,1.);v=np.linspace(0,1,16);x=N*(.25+.5*t)+N*.17*(u*(1-v**.8)+end*v**.8)+N*.004*np.sin(v*6+g.uniform(0,6));y=v*L*N;b=g.uniform(.74,1.)
            for k in range(15):c=int(255*np.clip(b*(.78+.22*v[k]),0,1));D.line([x[k],y[k],x[k+1],y[k+1]],fill=(c,c,c,255),width=max(3,int(N*.0080*(1-.80*v[k]**1.3))))
    a=np.asarray(im).astype(float);al=a[...,3:]/255;b=nd.gaussian_filter(a[...,:3]*al,(9,9,0))/np.maximum(nd.gaussian_filter(al,(9,9,0)),1e-3);a[...,:3]=np.where(al>.5,a[...,:3],b);f=T_+'fur-c.png';Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((n,n),Image.LANCZOS).save(f);FG.tex['fur']=dict(c=f,unlit=1,mask=1,cut=.40,two=1,size=n)
tuftpicture();BN=two_(b[2]);TRb=TR;q_=C.i(BF.astype(f4)).astype(float);y_,z_=BF[:,1],BF[:,2]
LT_={1:np.array([1.12,1.13,1.18]),2:np.array([1.14,1.17,1.27]),3:np.array([1.26,1.22,1.22])}[STAR];lift_={1:.10,2:.14,3:.12}[STAR];CB=paint(BF,BN,np.zeros(len(BF),int))[0];HN=two_(hd[2]);CH=paint(HF,HN,np.zeros(len(HF),int))[0]
def tone_(V,K):T=cKDTree(V);return lambda p:K[T.query(p,k=24)[1]].mean(0)*LT_      # each tuft takes the colour of the skin about its root, so there is no line where the long hair ends
furm=smooth(y_,.24*l_,.38*l_)*(1-smooth(q_[:,2],-.12,-.04)*smooth(q_[:,1],-.24,-.14))*(z_>-.60)*smooth(BN[:,1],-.85,-.5)*(1-(np.abs(q_[:,0])>.075)*(q_[:,1]>.03)*(q_[:,2]>-.10))
furm=furm*np.clip(smooth(BN[:,1],.72,.93)+smooth(BN[:,1],-.05,-.35)*0+smooth(-BN[:,1],.10,.40)*smooth(y_,.26*l_,.34*l_)+smooth(z_,.05,.25)*smooth(BN[:,1],.05,.5)+smooth(-z_,.50,.60),0,1)      # only where its outline shows: the ridge of the back, the neck, the edge of the belly and the rump; elsewhere the coat is painted sleek
back=lambda p:np.array([np.sign(p[0]+.001)*.12,-.55 if p[1]>.55 else -.9,-1. if p[2]<.25 else -.7])
LIE=.38;nf=X_.fur(BF,BFf,BN,BW,furm,{1:.021,2:.022,3:.022}[STAR],back,{1:(.055,.095),2:(.065,.115),3:(.07,.115)}[STAR],(.012,.018),tone_(BF,CB),TR,9,tip=np.array([1.13,1.11,1.08]),lift=lift_,fall=.28,root=.93,lie=lambda p:LIE)
qh=C.i(HF.astype(f4)).astype(float);cheek=smooth(-qh[:,2]-.45*np.maximum(0,np.abs(qh[:,0])-.06),-.11,-.01)*(np.linalg.norm(np.c_[np.abs(qh[:,0]),qh[:,1:]]-[.105,.115,-.030],axis=1)>.082)
now(f'fur {nf}')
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
def stonepicture(n=512):      # dressed limestone: pecked all over with a point, pitted, a little weathered
    r=np.random.default_rng(8);g=noise2(r,n);f,a,k=g(1),g(4.2),g(46);pit=np.clip(g(3.4)-1.55,0,1);c=np.ones((n,n,3))*(G_(232,226,216) if STAR==2 else G_(240,228,206))*(.95+.03*f+.055*a+.06*k)[...,None];c=mixc(c,G_(120,100,78),np.clip(pit*1.2,0,.6));c=mixc(c,G_(168,142,108),np.clip(k-.9,0,1)*.30);h=.42*a+.14*f-1.5*pit
    T=FG.tag+'-stone';save(np.clip(c,0,1),T+'-c.png');save(bumpmap(nd.gaussian_filter(h,.6),1.6),T+'-n.png');FG.tex['stone']=dict(c=T+'-c.png',n=T+'-n.png',rough=.90,metal=0,size=n//2,bumps=n//2)
if STAR>1:stonepicture()
if STAR==2:      # a collar gnawed out of the wall itself, strung on a cord
    cc=np.array([0,.745,.235]);ax_=n_(np.array([0,.42,.90]));R,D,ax=ringed(C,cc,ax_,.030,AV,AF,96);CL=np.array(R)[:-1] if np.allclose(R[0],R[-1]) else np.array(R);n=len(CL);wR=nd.gaussian_filter1d(near_(CL),3,axis=0,mode='wrap');kt=cKDTree(CL);rope(X_.put,list(CL)+[CL[0]],.016,lambda P:wR[kt.query(P)[1]],G_(150,112,72),sides=7,closed=True)
    ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(CL,axis=0),axis=1))];m_=10;tone=G_(172,162,146)
    for i in range(m_):
        k=int(np.searchsorted(ln,(i+.5)/m_*ln[-1]))%n;t=n_(CL[(k+2)%n]-CL[k-2]);d=n_(D[k]-t*(D[k]@t));B_=np.stack([t,np.cross(d,t),d],1)@Rt.from_euler('xyz',rng.uniform(-20,20,3)+[0,0,rng.uniform(-14,14)],degrees=True).as_matrix();e=rng.uniform(.128,.158);stone(CL[k]+d*.022,(e*1.02,e*1.10,e*.98),B_,wR[k][None],40+i,tone,jit=.10,ch=.17,rep=3.2)
    now('collar')
if STAR==3:
    WL=bn('wall');SAND=G_(214,186,144);zc=-.20;TH=.44
    def clip2(P,a,n):      # the part of a flat outline on this side of a line
        o=[]
        for i in range(len(P)):
            p,q=P[i],P[(i+1)%len(P)];u,v=(p-a)@n,(q-a)@n
            if u<=0:o.append(p)
            if u*v<0:o.append(p+(q-p)*u/(u-v))
        return np.array(o)
    def fitted(P,z0,z1,at,R,seed,tone,cut):      # one stone of the wall: it fills the outline P, with worn edges and a face of its own
        g=np.random.default_rng(seed);c=P.mean(0);r=np.linalg.norm(P-c,axis=1).min();sg=np.sign(z1-z0);v=[];tl=g.normal(size=2)*.10
        for p in P:
            e=n_(p-c)*[1,1];q=p-e*.0022;w=cut*g.uniform(.6,1.8)*(2.6 if g.random()<.14 else 1.);v+=[[*q,z0],[*q,z1-sg*w*.8],[*(q-e*min(w,r*.5)),z1+(q-c)@tl*.35]]
        v=np.array(v);H_=ConvexHull(v,qhull_options='QJ');F=orient(v,H_.simplices);T=v[F];fn=n_(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]));tn=np.asarray(tone)*g.uniform(.80,1.14)*(1+g.normal(size=3)*.025);of=g.random(2);X=[];N=[];U=[];K=[]
        for f,n0 in zip(F,fn):
            ax=np.argmax(np.abs(n0));o=[a for a in range(3) if a!=ax];n1=R@n0
            for a in (f if np.linalg.det(R)>0 else f[::-1]):X.append(at(v[a]));N.append(n1);U.append(v[a][o]*2.6+of);K.append(tn*(.80+.24*n1[1])*(1. if abs(n0[2])>.8 else .84))
        X_.put('hide|stone',np.array(X),np.arange(len(X)).reshape(-1,3),np.array(U),WL,np.array(K),np.array(N))
    def chunk(m,x0,x1,top,seed,yaw,roll,lean):      # one side of the break: old masonry of fitted stones, no two alike, a cornice near the top, and a ragged edge where the water came through
        g=np.random.default_rng(seed);R=Rt.from_euler('YZX',[yaw,roll,lean],degrees=True).as_matrix();pv=np.array([m*(x0+x1)/2,.90,zc]);y0=.80;at=lambda q:pv+R@(np.array([m*q[0],q[1],zc+q[2]])-pv) if m>0 else pv+R@(np.array([-q[0],q[1],zc+q[2]])-pv);yc=y0+(top-y0)*.70;yd=yc+.085
        Rm=R@np.diag([m,1.,1.])
        lo=lambda y:x0+.03*np.sin(y*17+seed)+.07*(1-smooth(np.array(y),y0,y0+.30))+.05*smooth(np.array(y),yd,top);hi=lambda y:x1+.028*np.sin(y*23+seed*2)-.22*(1-smooth(np.array(y),y0-.05,y0+.40))-.07*smooth(np.array(y),yd+.05,top)
        for side in (1,-1):
            for ya,yb in ((y0,yc),(yd,top)):
                S=[];nr=max(2,int(round((yb-ya)/.088)));rh=(yb-ya)/nr
                for r_ in range(-1,nr+1):
                    x=x0-.35+g.uniform(0,.12)
                    while x<x1+.35:w=g.choice([.085,.12,.155,.20]);S.append((x+w/2,ya+(r_+.5)*rh+g.uniform(-.020,.020)));x+=w
                S=np.array(S)
                for a,(sx,sy) in enumerate(S):
                    if not(lo(sy)<sx<hi(sy)) or not ya<sy<yb or (yb==top and sy>yb-rh and g.random()<.30):continue
                    P=np.array([[sx-.2,ya-.03 if ya==y0 else ya],[sx+.2,ya-.03 if ya==y0 else ya],[sx+.2,yb if yb!=top else yb+.02],[sx-.2,yb if yb!=top else yb+.02]])
                    for b in np.argsort(((S-[sx,sy])**2).sum(1))[1:15]:
                        d_=(S[b]-[sx,sy])*[1.,1.7];P=clip2(P,(S[b]+[sx,sy])/2,d_)
                        if len(P)<3:break
                    if len(P)<3:continue
                    d=TH*.5*g.uniform(.93,1.05)*(1-.10*(yb==top));fitted(P,-side*.06,side*d,at,Rm,seed*1000+a+500*(side>0)+(7000 if yb==top else 0),SAND,.011)
        x=float(lo(yc))-.035;b=0
        while x<hi(yd)+.01:      # the cornice, in two courses, the upper standing further out
            w=g.uniform(.13,.24);e=min(x+w,float(hi(yd))+.035)
            for y_,h_,o_ in ((yc,.040,.020),(yc+.040,.045,.048)):
                P=np.array([[x,y_],[e,y_],[e,y_+h_],[x,y_+h_]])
                for side in (1,-1):fitted(P,-side*.01,side*(TH*.5+o_+g.uniform(-.006,.006)),at,Rm,seed*77+b,SAND*1.08,.008);b+=1
            x=e
            if e>=hi(yd)+.03:break
        for j in range(12):c=np.array([m*g.uniform(x0+.05,x1-.20),.86+g.uniform(-.06,.05),zc+g.choice([-1,1])*g.uniform(.12,.22)]);rock(X_.put,c,g.uniform(.12,.21,3),WL,seed*7+j,moss=0,mat='hide|stone',tone=SAND*.70)
    chunk(1,.13,.70,1.66,3,-13,-6,-4);chunk(-1,.15,.68,1.74,5,10,7,-3)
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
if not os.environ.get('QUICK'):settle(FG,skip=('lampeye','fur','water','foam','pool'))
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,muzzle=list(map(float,C.o((0,-.06,.37))))),open(FG.tag+'-bones.json','w'));now('done')
