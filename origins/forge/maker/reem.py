# The Re'em (ancient Israel), from his painting: python reem.py STAR. A wild ox calf; the full aurochs, wet from the rain, his rope broken; then an ox like a hill, trees on his back and the ark's timbers on his horns.
import bpy,os,sys,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from grove import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(120+STAR)
LK={1:dict(muz=.80,hump=.055,ribs=.75,bone=1.,girth=.94,leg=1.06,head=(0,1.30,.80),tilt=33.,hk=1.42,lap=.55,haunch=.85,nape=(0,1.15,.57),throat=(0,.94,.62)),2:dict(muz=.76,hump=.125,ribs=.40,bone=.75,girth=1.10,leg=1.26,head=(0,1.36,.87),tilt=32.,hk=1.50,lap=.9,haunch=.85,brow=.78,nape=(0,1.22,.60),throat=(0,.97,.66)),3:dict(muz=.78,hump=.22,ribs=.25,bone=.55,girth=1.24,leg=1.46,head=(0,1.40,.94),tilt=33.,hk=1.60,lap=1.,haunch=.88,brow=.85,nape=(0,1.27,.62),throat=(0,1.00,.70))}[STAR]
C=Cattle(LK);H=C.H
if STAR==3:
    for i,(p,z) in enumerate(((.0,.02),(-.02,-.40))):C.add(f'tree_{i+1}','spine_02' if i==0 else 'spine_01',(p,1.45 if i==0 else 1.25,z))
    HANG=dict(beard=(.47,-.02,.075),rope=(-.40,-.04,.075))
    for k,a in HANG.items():
        for i in range(3):C.add(f'{k}_{i+1}','head' if i==0 else f'{k}_{i}',H+np.array(a)+[0,-.05-.16*i,0])
FG=Figure(f'r{STAR}',C.B,C.J);X_=Hide(FG,C);SM=Smith(X_,C.B,1.5);stuffs(FG.tex,seed=5,tarnish=.6,tag=FG.tag+'-');bn=lambda n,k=1:X_.bone(n,k)
FG.tex['rope']=dict(rough=.85,metal=0);ROPE=G_(226,176,112)*(.74 if STAR==2 else 1.)
# ---------------------------------------------------------------- the hide: combed hair, falling long from his neck
def paint(p,n,kind):
    y=p[:,1];z=p[:,2];hl=C.i(p.astype(f4)).astype(float);f=lambda P:C.solid(P.astype(f4)).astype(float);skin=kind==0;h=np.zeros(len(p));h[skin]=-.4*np.clip(f(p[skin]),-.007,.007);on=np.where(kind==2,1.,smooth(hl[:,2],-.13,.02)*smooth(hl[:,1],-.26,-.13))
    sf=smooth(hl[:,2],-.18,.08)*smooth(hl[:,1],-.32,-.12);nn=np.abs(n)**3+1e-6;nn=nn/nn.sum(1,keepdims=True);wob=.012*N3(p,6.);X=p[:,0]+wob;dn=smooth(z,-.2,.35);al=-(.62+.33*dn)*y-(.78-.55*dn)*z;cr=.78*y*(1-.75*dn)-(.62+.33*dn)*z+wob
    def fl_(F,a,k):
        g=lambda u,v,w:F(np.c_[u*a,np.full(len(p),w)+u*.7,v*k],1.);b=nn[:,0]*g(cr,al,0)+nn[:,1]*g(X,z,7.3)+nn[:,2]*g(X,y,3.1);return (1-sf)*b/np.sqrt((nn**2).sum(1))+sf*F(hl*[a,a,k*1.2],1.)
    whorl=np.exp(-((np.hypot(hl[:,0],hl[:,2]-.09))/.085)**2)*(hl[:,1]>0)*skin;rr=np.hypot(hl[:,0],hl[:,2]-.09);an=np.arctan2(hl[:,2]-.09,hl[:,0]);curl=np.sin(an*9+rr*70+2.5*N1(p,11))      # the hair of his brow turns about one point
    fine=fl_(N1,190,40);clump=fl_(N2,64,26);st=.85*fine+.26*clump+.40*fl_(N3,120,40);st=st*(1-whorl)+whorl*(curl*1.1+.4*fine);shag=(smooth(z,-.10,.30)*smooth(y,.60,.90)*(1-sf)+.40-.30*sf)*(1 if STAR>1 else 1.25)
    leg=smooth(-y,-.62,-.34);belly=smooth(-n[:,1],.25,.75)*(y>.45)*(np.abs(z)<.62)*(1-leg);nose=np.clip(smooth(hl[:,2]-.25*np.abs(hl[:,0]),.360,.385)*smooth(hl[:,1],-.085,-.055)*skin,0,1);ring=np.exp(-((hl[:,2]-.315)/.040)**2)*on*(hl[:,1]<.0);eye=np.clip(np.exp(-(np.linalg.norm((np.abs(hl)-[.095,.010,.150])/[.032,.024,.034],axis=1))**2)*(hl[:,1]>-.1)*skin,0,1);big=N1(p,2.3)+.5*N2(p,6.1)
    h+=(.0010*st+.0011*shag*(np.abs(clump)**.7*np.sign(clump)))*np.where(skin,1,.3)*(1-.6*leg)*(1-.6*whorl)+.0014*whorl*curl
    A,B,D_,E_={1:(G_(74,57,45),G_(46,36,30),G_(112,88,66),G_(34,27,23)),2:(G_(72,48,34),G_(42,30,24),G_(118,78,50),G_(30,22,19)),3:(G_(74,53,40),G_(45,34,29),G_(118,82,54),G_(36,28,24))}[STAR]
    c=np.ones((len(p),3))*A;c=mixc(c,B,smooth(big,-.6,1.5)*.55);c=mixc(c,D_,smooth(n[:,1],.30,.95)*(1-leg)*.30+smooth(clump,.2,1.5)*.14);c=mixc(c,D_,sf*smooth(n[:,1]+.2*n[:,2],.45,1.1)*smooth(-hl[:,2],-.30,-.12)*.60);c=mixc(c,E_,sf*smooth(hl[:,2],.16,.36)*.50+sf*smooth(-n[:,1],-.35,.3)*.35);c=mixc(c,c*.50,np.clip(-st*.55,0,1)*.50);c=mixc(c,D_*.95,np.clip(st*.6-.25,0,1)*.42)
    c=mixc(c,E_,leg*.42+smooth(-hl[:,1],.02,.10)*sf*.35);c=mixc(c,G_(196,156,118),belly*.10);c=mixc(c,G_(150,122,96),ring*.30);c=mixc(c,{1:G_(40,31,30),2:G_(40,30,29),3:G_(58,42,38)}[STAR],nose*.92);c=mixc(c,G_(46,32,28),eye*.80)
    c=mixc(c,G_(150,92,52),np.clip(whorl*(.55+.35*curl),0,1)*(.25 if STAR==1 else .50))      # the lit whorl of his brow
    if STAR==2:      # rain runs down him in dark strings
        wet=smooth(fl_(N3,30,6.)+.6*big,.35,1.4)*(1-leg*.4);c=mixc(c,c*G_(170,166,176),wet*.5)
    if STAR==3:      # where the hill begins: cracks with moss in them
        hill=smooth(y,.86,1.14)*smooth(z,-.86,-.6)*smooth(-z,-.44,-.24);q=np.abs(N1(p,6.3)+.5*N2(p,13)+.2*N3(p,30));k=np.exp(-(q/.085)**2)*hill;ms=smooth(N2(p,7)+.5*N3(p,19)+hill*1.2,.9,1.7)*hill;c=mixc(c,G_(128,130,66),ms*.62);c=mixc(c,G_(46,38,28),k*.92);h-=.010*k-.0016*ms*(1+N3(p,70)*.6);c=mixc(c,G_(150,136,116),hill*smooth(N3(p,4.1),.2,1.)*.35)
        wl=smooth(.30+.03*N1(p,9)-y,-.03,.06);c=mixc(c,c*.52,wl*.8)
    hv=kind==1
    if hv.any():
        b=.5+.5*np.sin(y*520+2*N1(p,20));ch=np.ones((len(p),3))*{1:G_(104,82,64),2:G_(112,82,60),3:G_(104,80,62)}[STAR];ch=ch*(1-.16*b+.10*N3(p,24))[:,None];ch=mixc(ch,ch*.5,smooth(y,.05,.11)*.7);c=np.where(hv[:,None],ch,c);h=np.where(hv,.0009*b,h)
    return np.clip(c,0,1),h
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.075-m)&(q[:,1]>-.17-m)&(np.abs(q[:,0])<.34))(C.i(c.astype(f4)))
nb,nh={1:(12500,6000),2:(14000,6500),3:(15000,7000)}[STAR]
b=half(C.solid,(0,.0,-1.0),(.52,1.90,1.50),.0076,nb,keep=lambda c:~keep_h(-.008)(c));now('body')
hd=half(C.solid,(0,H[1]-.62,H[2]-.26),(.54,H[1]+.36,H[2]+.72),.0052,nh,keep=keep_h(0));jw=half(C.jaw,(0,H[1]-.66,H[2]-.14),(.26,H[1]+.1,H[2]+.66),.007,700);now('head')
hoof=lambda fr:half(lambda p:C.hoof(p,fr),(.05,-.012,.22) if fr else (.05,-.012,-.75),(.36,.15,.58) if fr else (.36,.15,-.38),.0046,700,mid=False)
hf,hb=hoof(True),hoof(False);wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.03,.10);wj=bn('jaw',len(jw[0]))*jwt+bn('head',len(jw[0]))*(1-jwt)
X_.skin('body',[(*b,wb,0),(*hf,bn('fore_L_4',len(hf[0])),1),(*hb,bn('hind_L_4',len(hb[0])),1)],paint,1536,size={1:832,2:832,3:832}[STAR],bumps=704,rough={1:.88,2:.72,3:.82}[STAR],q=88)
X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size=640,bumps=640,rough={1:.84,2:.68,3:.78}[STAR],q=90);now('painted')
TR=X_.tree();two_=lambda a:np.vstack([a,a*[-1,1,1]]);BF=two_(b[0]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BN=two_(b[2]);BW=np.vstack([wb,C.mirror(wb)]);HF=two_(hd[0]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HN=two_(hd[2]);HW=np.vstack([wh,C.mirror(wh)])
hd_=lambda v:n_(np.asarray(C.o(tuple(v)),float)-np.asarray(C.o((0,0,0)),float))
for m in (1,-1):
    c=C.o((m*.0835,.012,.149));r_=C.k['hk']*(.0225 if STAR==1 else .0205);q,qf=boss(r_,500,1.);f_=hd_((m*.78,.02,.62));z=q@f_/r_;FG.tex['eye']=dict(rough=.10,metal=0);X_.put('silk|eye',c+q,qf,None,'head',np.where((z>.84)[:,None],G_(12,8,7),np.where((z>.60)[:,None],G_(136,80,40),G_(40,26,22))))
# ---------------------------------------------------------------- hair: curls on the brow, a calf's rough dewlap, his tail
DK={1:G_(76,58,45),2:G_(68,45,32),3:G_(76,53,39)}[STAR];TP={1:G_(126,98,72),2:G_(122,80,50),3:G_(130,88,56)}[STAR];kw=dict(rows=5,sides=4)
q=C.i(HF.astype(f4)).astype(float);poll=smooth(q[:,1],.030,.055)*smooth(.105-np.abs(q[:,0]),0,.03)*smooth(.085-q[:,2],0,.04)
n1=0 if STAR<3 else X_.coat(HF,HFf,HN,HW,poll,.029,lambda p:C.R@np.array([np.sign(p[0]+.001)*.35+.75*np.sin(p[0]*61+p[2]*47),.15,1.+.4*np.sin(p[0]*83)]),(.05,.10),(.020,.032),DK*1.18,TR,5,tip=DK*1.34,lift=.09,fall=.60,curl=.30,**kw)
lap=smooth(.035-np.abs(BF[:,0]),0,.02)*smooth(-BN[:,1]+.4*BN[:,2],.2,.7)*smooth(BF[:,2],.44,.52)*(BF[:,1]<1.0);n3=0 if STAR else X_.coat(BF,BFf,BN,BW,lap,.040,lambda p:np.array([np.sign(p[0]+.001)*.10,-1.,-.1]),(.07,.12),(.032,.044),DK*.8,TR,4,tip=DK,lift=.18,fall=.5,curl=.12,**kw)
# long coarse fur: down his forehead, and in overlapping rows from his neck, shoulders and chest, thinning out over his back
furpicture(FG);dk,tp=DK*[1.62,1.90,2.20],TP*[1.38,1.58,1.80]
fore=smooth(q[:,1],-.02,.03)*smooth(HN@(C.R[:,2]+C.R[:,1]),.2,.7)*smooth((.078 if STAR<3 else .062)-np.abs(q[:,0])+.4*np.maximum(0,.08-q[:,2]),0,.03)*smooth(q[:,2],-.12,-.075)*smooth(.19-q[:,2],0,.05);n5=X_.fur(HF,HFf,HN,HW,fore,.017,lambda p:C.R@np.array([np.sign(p[0]+.001)*.25+.5*np.sin(p[0]*70),-.1,1.]),(.07,.11),(.020,.030),dk*1.1,TR,8,tip=tp*1.1,lift=.22,fall=.30)
BL=C.i(BF.astype(f4)).astype(float);ear=1.*~((np.abs(BL[:,0])>.10)&(BL[:,1]>-.10)&(BL[:,2]>-.30));z_,y_=BF[:,2],BF[:,1]
mane=ear*smooth(z_,.02,.18)*smooth(y_,.56,.70)*((BL[:,2]<.03)|(BL[:,1]<-.17));rest=ear*(1-smooth(z_,.02,.18))*smooth(y_,.56,.72)*smooth(z_,-.84,-.76)*smooth(BN[:,1],-.75,-.35)
if STAR==3:mane=mane*smooth(-y_,-1.34,-1.22)
lo_=lambda p:DK*0+dk*(.78+.40*smooth(p[1:2],.7,1.35)[0])
n6=X_.fur(BF,BFf,BN,BW,mane,{1:.031,2:.034,3:.036}[STAR],lambda p:np.array([np.sign(p[0]+.001)*.06,-1.,-.50-.6*(p[2]<.1)]),{1:(.12,.19),2:(.14,.23),3:(.15,.25)}[STAR],(.032,.048),lo_,TR,9,tip=tp,lift=.14,fall=.45)
n7=0 if STAR==3 else X_.fur(BF,BFf,BN,BW,rest,{1:.034,2:.042}[STAR],lambda p:np.array([np.sign(p[0]+.001)*.10,-.75,-1.]),(.10,.17),(.032,.046),lo_,TR,10,tip=tp*.92,lift=.09,fall=.30)
if STAR==3:crown=0*BF[:,0]
else:crown=smooth(.13-np.abs(BF[:,0]),0,.05)*smooth(BN[:,1],.2,.6)*(BL[:,2]<.03)*(BL[:,2]>-.42)*smooth(z_,.10,.20)
if STAR<3:n6+=X_.fur(BF,BFf,BN,BW,crown,.026,lambda p:np.array([.35*np.sin(p[0]*40),-.25,-1.]),(.10,.16),(.030,.042),lo_,TR,11,tip=tp,lift=.16,fall=.25)
now(f'fur {n5} {n6} {n7}')
tl=curve([np.array([0,1.10,-.74])]+[C.J[f'tail_{i}'] for i in range(1,6)]+[np.array(C.tip)],26);Xt,Ft,Ut,Nt=tube(tl,np.interp(np.linspace(0,1,26),[0,.12,.5,1],[.050,.040,.026,.020])*C.k['leg'],9);X_.put('silk|hair',Xt,Ft,Ut*[2,5],C.tailw(Xt),DK*.8,Nt)
for i in range({1:16,2:20,3:26}[STAR]):a=i*2.4;u=(i%7)/7;p=tl[17]*(1-u)+tl[25]*u;d=np.array([0,-1.,-.06]);nn=np.array([np.cos(a),0,np.sin(a)]);X_.lock(p+nn*.012,nn,d,rng.uniform(.15,.24)*(1+.12*STAR),rng.uniform(.042,.058),bn('tail_5')[0],DK*rng.uniform(.6,.9),None,i,6,5,lift=.42*(1-u*.5),fall=.25,tip=TP*.8)
now(f'hair {n1} {n3}')
# ---------------------------------------------------------------- horns: out, forward and up, pale at the root and dark at the point
r0=C.o((.105,.046,.008))-H;hs={1:.60,2:1.08,3:1.42}[STAR];PTS=[tuple(H+r0*[.6,1,1])]+[tuple(H+r0+np.array(v)*hs) for v in [(.10,-.012,.02),(.26,-.005,.07),(.375,.085,.125),(.425,.235,.13),(.415,.390,.09),(.365,.520,.04)]]
def horntone(v,X):
    c=np.ones((len(v),3))*G_(214,180,132);c=mixc(c,G_(150,112,78),smooth(N1(X*[1,1,1],16)+.5*N2(X,40),.0,1.3)*.55);c=mixc(c,G_(98,72,54),smooth(v,.48,.80)*.85);c=mixc(c,G_(52,40,34),smooth(v,.72,.95)*.85);return mixc(c,G_(120,88,62),(1-smooth(v,.02,.14))*.7)
hr={1:.044,2:.066,3:.100}[STAR];X_.horn(PTS,[hr*1.12,hr*1.08,hr,hr*.86,hr*.66,hr*.40,.003],'silk|oxhorn',horntone,{1:14,2:16,3:20}[STAR],30,(3,3.))
def hornpicture(n=256):
    r=np.random.default_rng(3);g=noise2(r,n);a=g((22,1.6));b=g((2,18));k=g(20);h=.6*a+.45*b;c=np.ones((n,n,3))*(.90+.05*a+.05*b+.04*k)[...,None];T=FG.tag+'-oxhorn';save(np.clip(c,0,1),T+'-c.png');save(bumpmap(h,.9),T+'-n.png');FG.tex['oxhorn']=dict(c=T+'-c.png',n=T+'-n.png',rough=.46,metal=0,size=n,bumps=n)
hornpicture();HC={m:curve(np.array(PTS)*[m,1,1],101) for m in (1,-1)};hrad=lambda t:np.interp(t,np.linspace(0,1,7),[hr*1.12,hr*1.08,hr,hr*.86,hr*.66,hr*.40,.003])
chainw=lambda names,top:(lambda P:(lambda k:sum(((np.clip(1-np.abs(k-i),0,1) if 0<i<len(names)-1 else np.clip(1-np.maximum((i-k) if i else (k-i),0),0,1) if i==0 else np.clip(1-np.maximum(i-k,0),0,1))[:,None]*bn(nm)) for i,nm in enumerate(names)))(np.clip((top-P[:,1])/.16,0,len(names)-1)))
if STAR==2:      # a rope that did not hold him
    AV,AF,AW=BF,BFf,BW;keepv=(AV[:,2]>.20)&(AV[:,1]>.50)&(np.abs(AV[:,0])<.44);R,D,ax=ringed(C,np.array([0,1.02,.54]),(0,.40,.92),.058,AV,AF[keepv[AF].all(1)],n=72,ease=3.);kt=cKDTree(AV)
    def ww(P):return nd.gaussian_filter1d(AW[kt.query(np.atleast_2d(P))[1]],0) if False else AW[kt.query(np.atleast_2d(P))[1]]
    W1=nd.gaussian_filter1d(ww(R[:-1]),4,axis=0,mode='wrap');kr=cKDTree(R[:-1]);wr=lambda P:W1[kr.query(np.atleast_2d(P))[1]]
    rope(X_.put,R[:-1].tolist()+[R[0].tolist()],.021,wr,ROPE,closed=True)      # one loop, tied at his throat, and one end left to hang
    i=int(np.argmin(np.linalg.norm(R[:-1]-np.array([.07,R[:,1].min(),R[:,2].max()]),axis=1)));K0=R[i]+D[i]*.014;w0=wr(K0[None])
    for a in range(3):lashing(X_.put,K0+rng.normal(size=3)*.006,n_(rng.normal(size=3)),.021,.019,1.3,w0,tone=ROPE)
    TA=bvh(AV,AF);L=[K0]
    for k in range(1,6):      # it lies against his breast all the way down
        y=K0[1]-.052*k;x=K0[0]+.012*np.sin(k*1.1);h=TA.ray_cast((x,y,1.6),(0,0,-1.),1.4);z=h[0][2]+.036 if h[0] is not None and h[0][2]>.30 else L[-1][2]-.01;L.append(np.array([x,y,max(z,L[-1][2]-.045)]))
    L=[np.array(v) for v in L];wl=lambda P:np.repeat(w0,len(np.atleast_2d(P)),0);rope(X_.put,L,.020,wl,ROPE);e_=n_(L[-1]-L[-2]);lashing(X_.put,L[-1],e_,.017,.013,2.2,w0,tone=ROPE);tassel(X_.put,L[-1],e_,.15,.024,w0[0],3,ROPE,14)
    for k in range(11):      # drops from his chin and belly
        p=C.o((rng.uniform(-.03,.03),-.165,rng.uniform(.20,.40))) if k<3 else None
        if p is None:continue
        X,F,U,N=tube([p,p+[0,-.010,0],p+[0,-.022,0]],[.0008,.0016,.0034],6);FG.tex['drop']=dict(rough=.06,metal=0,glow=[.10,.13,.15]);X_.put('silk|drop',X,F,U,'jaw',G_(206,222,232),N)
if STAR==3:
    barkpicture(FG);leafpicture(FG);rockpicture(FG,base=(172,144,112));barkpicture(FG,'plank',(170,118,76),(60,38,26),256,37)
    # ------------------------------------------------ the hill: stones heaped on his back
    T_b=bvh(BF,BFf);spine=[('hips',-.54),('spine_01',-.26),('spine_02',.02),('chest',.28)]
    def sw(z):
        w=np.zeros((1,len(C.B)));Z=[s_[1] for s_ in spine];k=np.interp(z,Z,range(4));i=min(2,int(k));w[0,C.B.index(spine[i][0])]=1-(k-i);w[0,C.B.index(spine[i+1][0])]=k-i;return w
    def ground(x,z):h=T_b.ray_cast((x,3.,z),(0,-1.,0),4.);return h[0][1] if h[0] is not None else None
    peak=lambda x,z:.21*np.exp(-((z-.04)/.30)**2-(x/.27)**2)+.12*np.exp(-((z+.42)/.24)**2-(x/.24)**2);ns=0
    for z in np.arange(-.74,.40,.118):
        for x in np.arange(-.36,.37,.12):
            x_,z_=x+rng.uniform(-.035,.035),z+rng.uniform(-.035,.035);g=ground(x_,z_)
            if g is None or g<1.0-.10*(z_<-.5) or abs(x_)>.32+.05*np.sin(z*9):continue
            top=g+peak(x_,z_);yy=g-.01;lay=0
            while yy<=top+.03 and lay<5:
                sz=rng.uniform(.17,.28)*(1.1 if lay else 1.);out=np.array([x_*1.4,.6,(z_-.0)*.4]);rock(X_.put,np.array([x_*(1-.10*lay),yy,z_]),(sz*rng.uniform(.9,1.3),sz*rng.uniform(.65,.95),sz*rng.uniform(.9,1.35)),sw(z_),int(rng.integers(1e6)),n=16,moss=.45,turn=Rt.from_euler('YXZ',[rng.uniform(0,360),rng.uniform(-28,28),rng.uniform(-28,28)-x_*110],degrees=True).as_matrix());yy+=.12;lay+=1;ns+=1
    now(f'{ns} stones')
    # ------------------------------------------------ the trees, their roots over the stone
    hill=lambda x,z:(ground(x,z) or 1.3)+peak(x,z)
    def tree(x,z,ht,r,lean,bone,boughs,seed,roots=6):
        g=np.random.default_rng(seed);b0=np.array([x,hill(x,z)-.03,z]);W=bn(bone);ln=np.array(lean,float);tk=[b0,b0+[-ln[0]*.6,ht*.15,ln[1]*.2],b0+[ln[0]*.7,ht*.30,-ln[1]*.3],b0+[ln[0]*.2,ht*.45,ln[1]*.8],b0+[ln[0]*1.2,ht*.60,ln[1]]]
        c=wood(X_.put,tk,[r*1.5,r*1.02,r*.86,r*.72,r*.50],W,sides=14,strands=4,twist=6.,n=24)
        for i in range(roots):
            a=i/roots*6.283+g.uniform(-.3,.3);d=np.array([np.cos(a),0,np.sin(a)]);q=[b0+d*r*.4+[0,ht*.12,0]]
            for k in (1.6,3.0,4.6):e=b0+d*r*k+g.normal(size=3)*[.02,0,.02];e[1]=hill(e[0],e[2])+.035-.012*k;q.append(e)
            wood(X_.put,q,[r*.55,r*.50,r*.34,r*.10],W*.35+sw(z)*.65,sides=7,n=9)
        for j,(t,d,l,cr) in enumerate(boughs):
            p=c[int(t*23)];d=n_(np.array(d,float));s_=n_(np.cross(d,g.normal(size=3)));l*=ht;m1=p+d*l*.38+s_*l*.12-[0,l*.06,0];m2=p+d*l*.72-s_*l*.10+[0,l*.05,0];e=p+d*l+[0,l*.16,0];wood(X_.put,[p-d*r*.3,m1,m2,e],[r*.52,r*.42,r*.30,r*.12],W,sides=8,n=12)
            for w_ in (-1,1):q=m2+n_(d+s_*w_*.9+[0,.35,0])*l*.42;wood(X_.put,[m1*.35+m2*.65,m2*.5+q*.5+[0,.01,0],q],[r*.22,r*.15,r*.05],W,sides=5,n=5)
            cr=cr*ht;cloud(X_.put,e+[0,cr*.10,0],[cr*1.30,cr*.56,cr*1.15],int(70*(cr/.2)**1.2),W,seed*31+j,size=.150)
            for v in (-1,1):cloud(X_.put,e+s_*v*cr*.85-[0,cr*.10,0]-d*cr*.2,[cr*.72,cr*.45,cr*.72],int(26*(cr/.2)**1.2),W,seed*37+j+v,size=.135)
    tree(.0,.06,1.00,.078,(.07,-.10),'tree_1',[(.50,(.95,.42,.10),.56,.20),(.62,(-.95,.45,.15),.54,.21),(.99,(.25,1.,.25),.32,.23),(.99,(-.55,.8,-.35),.42,.21),(.85,(.55,.55,-.75),.48,.19),(.55,(.10,.42,.95),.46,.17),(.75,(-.2,.5,-.95),.50,.18)],3,9)
    tree(-.05,-.40,.76,.056,(-.08,-.14),'tree_2',[(.60,(-.95,.45,-.1),.56,.21),(.70,(.92,.5,-.25),.52,.20),(.99,(.1,.8,-.5),.38,.23),(.99,(-.3,.8,.4),.30,.20)],5,7)
    tree(.20,.26,.46,.034,(.10,.05),'tree_1',[(.7,(.9,.4,.2),.46,.25),(.99,(-.2,1,.2),.28,.28)],7,5);tree(.05,-.68,.46,.034,(.05,-.14),'tree_2',[(.7,(.8,.4,-.5),.48,.25),(.99,(-.6,.7,-.4),.36,.27)],9,5)
    now('trees')
    # ------------------------------------------------ what is left of the ark, lashed between his horns
    hb_=bn('head');o=lambda *v:H+np.array(v);plank(X_.put,o(-.74,-.05,-.10),o(.44,.22,-.15),.125,.070,hb_,3);plank(X_.put,o(-.20,.22,-.20),o(.72,.16,-.06),.105,.060,hb_,4,tone=.88);plank(X_.put,o(-.46,.14,-.24),o(.22,.26,-.24),.080,.045,hb_,6,tone=.95)
    m0,m1=o(.10,.12,-.17),o(.36,.98,-.30);wood(X_.put,[m0,(m0+m1)/2+[.008,0,0],m1],[.026,.021,.012],hb_,'hide|plank',sides=8,rough=.05);md=n_(m1-m0);y0,y1=m0+md*.64+[-.26,.12,.03],m0+md*.64+[.30,-.14,-.02];wood(X_.put,[y0,(y0+y1)/2,y1],[.010,.016,.009],hb_,'hide|plank',sides=6,rough=.05);y2,y3=m0+md*.36+[-.30,.10,.05],m0+md*.36+[.08,-.05,0];wood(X_.put,[y2,(y2+y3)/2,y3],[.009,.013,.010],hb_,'hide|plank',sides=6,rough=.05)
    FG.tex['sail']=dict(rough=.9,metal=0,two=1)
    for a,e,s_ in ((y0,y1,1),(y2,y3,2)):      # what the wind has left of the sails
        g=np.random.default_rng(s_);k=15;t=np.linspace(.04,.96,k);L=.035+.13*np.abs(nd.gaussian_filter1d(g.normal(size=k),.9))+.05*g.random(k);P=[];
        for i in range(k):q=a+(e-a)*t[i];P+= [q,q+[.0,-L[i]*.5,.018*np.sin(i*1.7)],q+[.01*np.sin(i),-L[i],-.012*np.cos(i*1.3)]]
        P=np.array(P);F=np.array([z for i in range(k-1) if g.random()>.12 for j in range(2) for z in ((i*3+j,i*3+3+j,i*3+j+1),(i*3+j+1,i*3+3+j,i*3+4+j))]);N=normals(P,F);X_.put('silk|sail',P,F,None,hb_,G_(196,168,130)*g.uniform(.75,1.1,len(P))[:,None],N)
    for a,e in ((m1-md*.03,HC[1][70]),(m1-md*.05,HC[-1][62]),(y0,HC[-1][74]),(y1,HC[1][58]),(m0+md*.6,o(-.30,.05,-.12))):a,e=np.array(a),np.array(e);rope(X_.put,[a,(a+e)/2-[0,.05,0],e],.0048,hb_,ROPE*.85,sides=5)
    for m,t,k in ((1,.34,4.2),(1,.60,2.6),(-1,.30,4.6),(-1,.56,2.6)):i=int(t*100);lashing(X_.put,HC[m][i],HC[m][i+1]-HC[m][i-1],hrad(t)*1.03,.0155,k,hb_,tone=ROPE)
    for (k,a),m in zip(HANG.items(),(1,-1)):
        i=np.argmin(np.abs(HC[m][:60,0]-a[0]));p=HC[m][i]-[0,hrad(i/100)*.9,0];off=p-(np.array(H)+a)
        for j in range(3):FG.J[f'{k}_{j+1}']=FG.J[f'{k}_{j+1}']+off
        cw=chainw([f'{k}_1',f'{k}_2',f'{k}_3'],p[1]-.05);L=[p+[0,.02,0],p+[.01,-.14,.012],p+[-.01,-.30,0],p+[.004,-.44,.008]];rope(X_.put,L,.0155,cw,ROPE);lashing(X_.put,p+[-.008,-.27,.0],(0,1,.05),.011,.012,2.,cw,tone=ROPE);tassel(X_.put,np.array(L[-1]),np.array([0,-1.,.04]),.12,.019,bn(f'{k}_3'),m+5,ROPE,11)
        e=HC[m][min(62,i+20)];e=e-[0,.02,0];rope(X_.put,[p+[0,.01,.01],(p+e)/2-[0,.17,-.02],e],.0125,hb_,ROPE)      # a loop that has slipped
    now('ark')
    # ------------------------------------------------ the flood about his feet
    r=np.random.default_rng(12);n=256;g=noise2(r,n);a=np.abs(g((5,11))+.5*g((3,5)));hw=1-np.clip(a,0,1.4);save(np.clip(np.ones((n,n,3))*G_(92,130,142)*(.55+.40*hw+1.1*np.clip(hw-.72,0,1)**1.5*2)[...,None],0,1),FG.tag+'-water-c.png');save(bumpmap(nd.gaussian_filter(hw,1.2),3.4),FG.tag+'-water-n.png');FG.tex['water']=dict(c=FG.tag+'-water-c.png',n=FG.tag+'-water-n.png',unlit=1,size=n);LG=[(.196,.39),(-.196,.39),(.186,-.59),(-.186,-.59)]
    na,nr=64,13;P=[];K=[]
    for i in range(nr):
        for j in range(na):a=j/na*6.283;R_=(.80+.05*np.sin(3*a+1)+.035*np.sin(7*a)+.03*np.sin(11*a+2))*np.sqrt(i/(nr-1));x,z=np.sin(a)*R_*.86,np.cos(a)*R_*1.22-.06;d=min(np.hypot(x-u,z-v) for u,v in LG);e=1-(i/(nr-1))**6;P.append((x,(.050+.012*np.sin(x*17+z*9)+.010*np.sin(z*23-x*7)+.030*np.exp(-((d-.125)/.045)**2))*e+.002,z));K.append(.50+.55*np.exp(-((d-.13)/.05)**2)+.35*np.exp(-((i/(nr-1)-.90)/.10)**2))
    P=np.array(P);F=np.array([q for i in range(nr-1) for j in range(na) for q in ((i*na+j,(i+1)*na+j,i*na+(j+1)%na),(i*na+(j+1)%na,(i+1)*na+j,(i+1)*na+(j+1)%na))]);N=normals(P,F)
    if N[:,1].mean()<0:F=F[:,::-1];N=-N
    X_.put('silk|water',P,F,P[:,[0,2]]*1.4,'root',np.array(K)[:,None]*np.ones(3),N);FG.tex['foam']=dict(rough=.4,metal=0,glow=[.03,.04,.045])
    for u,v in LG:
        for i in range(9):a=i/9*6.283+rng.uniform(-.3,.3);d=np.array([np.cos(a),0,np.sin(a)]);h_=rng.uniform(.03,.085)*(1.5 if v>0 and d[2]>0 else 1);p=np.array([u,.05,v])+d*.105;X,F,U,N=tube([p,p+d*.018+[0,h_*.55,0],p+d*.075+[0,h_*.9,0]],[.030,.015,.004],6);X_.put('silk|foam',X,F,U,'root',G_(170,192,198),N);q,qf=boss(rng.uniform(.006,.012),12,1.);X_.put('silk|foam',p+d*rng.uniform(.06,.12)+[0,h_*rng.uniform(.9,1.6),0]+q,qf,None,'root',G_(214,228,230))
now('dressed')
if not os.environ.get('QUICK'):settle(FG,skip=('moon','crackle','water','foam','drop','foliage','fur'))
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,muzzle=list(map(float,C.o((0,-.12,.43))))),open(FG.tag+'-bones.json','w'));now('done')
