# The Behemoth (Israel), from its painting: python behemoth.py STAR. A heavy river beast in the reeds; bronze showing at its knees and jaw and a tail like a cedar; then a hill of a body with its bronze bones laid bare, a garden on its back and a river running out between its legs.
import bpy,os,sys,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from river import *
from grove import wood,barkpicture,rockpicture,rock,noise2,Rt
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);rng=np.random.default_rng(270+STAR)
LK={1:dict(girth=1.03,leg=1.02,head=(0,.965,.56),hk=1.14),2:dict(girth=1.10,leg=1.08,head=(0,1.01,.57),up=.03,hk=1.20),3:dict(girth=1.13,leg=1.12,head=(0,1.22,.59),tilt=17.,up=.17,hk=1.24)}[STAR]
C=River(LK);H=C.H;l_=C.k['leg'];g_=C.k['girth'];up=C.k['up'];hk=C.k['hk']
FG=Figure(f'b{STAR}',C.B,C.J);X_=Hide(FG,C);stuffs(FG.tex,seed=5,tarnish=.6,tag=FG.tag+'-');bn=lambda n,k=1:X_.bone(n,k);T_=FG.tag+'-'
two_=lambda a:np.vstack([a,a*[-1,1,1]])
BRZ=G_(204,136,76);raise_=lambda y:np.where(np.asarray(y)>KN,np.asarray(y)+up,np.asarray(y)*(KN+up)/KN)
BONES=[]
if STAR==3:      # each bone is drawn as it is seen from the side, (z, y), then laid on the flank and let down into a trough in the hide
    _,_,pv,pf=C.proxy();PT=bvh(pv,pf)
    def bone(zy,rad,name,knob=0.,n=None,sink=.62,wide=.013,local=False,spine=None):
        zy=np.array(zy,float);L=np.linalg.norm(np.diff(zy,axis=0),axis=1).sum();c=curve(np.c_[np.zeros(len(zy)),zy[:,::-1]],n or max(6,int(L/.022)));P=[];Nn=[]
        for _,y,z in c:
            if local:o=np.asarray(C.o((.60,y,z)),float);d=-(C.R@np.array([1.,0,0]))
            else:o=np.array([.95,float(raise_(y)),z]);d=np.array([-1.,0,0])
            h=PT.ray_cast(tuple(o),tuple(d),1.2)
            if h[0] is None:continue
            P.append(h[0]);Nn.append(h[1])
        P=np.array(P);Nn=nd.gaussian_filter1d(np.array(Nn),1.5,axis=0);Nn=n_(Nn);Nn=Nn*np.where((Nn[:,:1]<0),-1,1);P=nd.gaussian_filter1d(P,1.,axis=0,mode='nearest');t=np.linspace(0,1,len(P));R=np.interp(t,np.linspace(0,1,len(rad)),rad);BONES.append((P-Nn*R[:,None]*sink,R,Nn,P,wide,knob,name))
    r3=np.random.default_rng(3)
    for i in range(8):      # ribs: long in front, short behind, hidden for a hand's breadth where the flesh is thickest
        z=.075-.082*i;top=.900-.008*i+.012*np.sin(i*2.6);bot=.415+.016*i+.03*np.sin(i*2.);br=.585+.035*np.sin(i*1.7);f=lambda y:z-.115*((.90-y)/.45)**1.4
        if i>0:bone([(f(y),y) for y in np.linspace(top,br,6)],[.008,.0165,.0195,.0175,.006],'rib')
        bone([(f(y)-.004,y) for y in np.linspace(br-.055,bot,5)],[.005,.0135,.0135,.004],'rib')
    bone([(.325,.700),(.335,.620),(.318,.540),(.300,.475)],[.044,.034,.028,.030,.040],'arm',.35);bone([(.300,.415),(.312,.330),(.325,.225)],[.034,.024,.021,.030],'fore',.3);bone([(.225,.425),(.250,.330),(.282,.225)],[.024,.017,.015,.020],'fore',.2)
    bone([(-.575,.760),(-.520,.665),(-.470,.570),(-.425,.490)],[.044,.031,.027,.030,.044],'thigh',.35);bone([(-.375,.452),(-.372,.440)],[.030,.030],'knee',.0,n=3,sink=.4);bone([(-.415,.415),(-.455,.330),(-.500,.225)],[.036,.024,.021,.029],'shin',.3);bone([(-.485,.410),(-.520,.330),(-.550,.235)],[.019,.014,.013,.017],'shin',.2)
    bone([(-.690,.700),(-.685,.800),(-.630,.875),(-.540,.900)],[.022,.034,.030,.016],'hip',.1);bone([(-.640,.840),(-.590,.790),(-.575,.755)],[.024,.022,.026],'hip')
    for z0,y0,y1 in ((.455,.900,.700),(.490,.640,.500),(.435,.600,.430)):bone([(z0+.05*(y0-y1)*0,y0),(z0+.022,(y0+y1)/2),(z0-.005,y1)],[.006,.0165,.018,.006],'neck')
    # the face: under the eye, down the cheek, and along the jaw
    bone([(.150,.000),(.205,-.022),(.262,-.020),(.300,-.060),(.316,-.120)],[.007,.013,.015,.012,.006],'face',local=True);bone([(.030,.040),(.022,-.030),(.040,-.090),(.018,-.140)],[.008,.015,.017,.007],'face',local=True)
    bone([(-.010,-.170),(.050,-.232),(.130,-.262),(.205,-.262)],[.008,.018,.021,.010],'jaw',local=True)
    for i in range(4):bone([(.028+.040*i,-.205-.012*i),(.012+.043*i,-.150-.014*i)],[.012,.010,.004],'face',local=True,n=5)
    bone([(.225,-.105),(.262,-.170),(.272,-.225),(.240,-.262)],[.007,.014,.014,.008],'face',local=True)
    C.open(np.vstack([b[3] for b in BONES]),np.concatenate([b[1]*np.interp(np.linspace(0,1,len(b[1])),[0,.08,.92,1],[.7,1,1,.7])+b[4]*np.clip(b[1]/.018,.35,1) for b in BONES]))
    BT=cKDTree(np.vstack([b[3] for b in BONES]));BR=np.concatenate([b[1] for b in BONES]);now(f'{len(BONES)} bones')
# ---------------------------------------------------------------- the hide: wet, thick, nearly hairless; slate above, rose in the folds and under the belly
def paint(p,n,kind):
    lp=C.low(p.astype(f4)).astype(float);y,z=lp[:,1],lp[:,2];hl=C.i(p.astype(f4)).astype(float);ax=np.abs(hl[:,0]);sf=smooth(hl[:,2],-.10,.08)*smooth(hl[:,1],-.42,-.30)
    big=N1(p,2.2)+.5*N2(p,5.);mid=N3(p,13.);fine=N2(p,60.);pore=N1(p,150.);cell=1-np.abs(N3(p*[1,1.5,1],34.));wr=1-np.abs(N1(p*[1,2.4,1.],20.))      # wr: fine wrinkles, running round the body
    A,B,ROSE,D_={1:(G_(108,98,97),G_(76,68,70),G_(150,98,88),G_(40,34,35)),2:(G_(82,68,65),G_(50,42,43),G_(132,76,64),G_(28,22,22)),3:(G_(78,60,53),G_(46,36,34),G_(134,74,52),G_(26,19,17))}[STAR]
    c=np.ones((len(p),3))*A;c=mixc(c,B,smooth(big+.6*N3(p,4.7),-.9,1.9)*.30);c=mixc(c,G_(124,120,130),smooth(n[:,1]+.07*mid,.30,1.15)*.40)      # the wet back takes the sky
    under=smooth(-n[:,1]+.25*mid,-.05,.95)*smooth(y,.22,.36);c=mixc(c,ROSE,under*.62*(1-sf*.4));ne=np.exp(-((z+.30*y-.68)/.17)**2)*(1-sf);c=mixc(c,ROSE,ne*np.clip(.30+.40*mid,0,.7))
    sp=lambda a,s_:np.exp(-(((ax-a[0])/s_[0])**2+((hl[:,1]-a[1])/s_[1])**2+((hl[:,2]-a[2])/s_[2])**2))
    eye=sp((.158,.040,.235),(.050,.055,.060));c=mixc(c,ROSE*1.08,np.clip(eye*1.1,0,.85)*sf*np.clip(.7+.4*mid,.3,1));c=mixc(c,D_*.7,np.clip(sp((.163,.046,.236),(.024,.026,.036))*1.1,0,.8)*sf)
    c=mixc(c,ROSE*1.0,sp((.165,.150,.04),(.045,.050,.05))*.85);c=mixc(c,ROSE,np.clip(sp((.19,-.18,.30),(.05,.09,.07))+.6*sp((.15,-.19,.12),(.09,.10,.12)),0,1)*.5*sf)
    c=mixc(c,D_*.6,np.clip(1.2*sp((.100,.012,.585),(.022,.014,.022)),0,.92)*(kind==0));mz=smooth(hl[:,2],.40,.52)*sf;c=mixc(c,G_(70,60,60),mz*.45);dots=(N3(p,120.)>1.35)*mz;c=mixc(c,D_*.9,dots*.30)
    if STAR==1:mud=smooth(-y+.10*big,-.40,-.10)*.65+smooth(N1(p*[1,.45,1],7.),1.0,1.8)*.35*(y<.75);c=mixc(c,G_(78,66,44),np.clip(mud,0,.7)*(1-sf))
    c=c*(1+.045*fine+.035*mid+.03*big)[:,None];c=mixc(c,D_,np.clip(-cell*.0+smooth(wr,.90,1.)*.16,0,1)*(1-.5*sf))
    h=.0005*np.clip(cell,-1,1)+.00035*pore+.0005*fine-.0008*smooth(wr,.90,1.)+.0011*mid-.0008*dots
    inside=((hl[:,1]<-.160)*(ax<.098)*(hl[:,2]>.10)*(hl[:,2]<.525)*(n[:,1]<-.2)*(kind==0)*sf);c=mixc(c,G_(150,78,76),inside*.9);jt=(kind==2)*(n[:,1]>.35)*smooth(-ax,-.108,-.090)*smooth(-hl[:,2],-.515,-.47);c=mixc(c,D_*.8,(kind==2)*smooth(n[:,1],.2,.6)*.8);c=mixc(c,G_(158,82,78),jt*.95);h=h*(1-.8*np.maximum(inside,jt))
    if STAR==3:      # the bronze throws its light on the edges of the hide
        e,i=BT.query(p*[1,1,1] if (p[:,0]>=-.01).all() else np.c_[np.abs(p[:,0]),p[:,1:]]);e=e-BR[i];c=mixc(c,G_(150,84,44),np.clip(np.exp(-np.maximum(0,e-.004)/.009)*.42+.07*np.exp(-np.maximum(0,e)/.05),0,.6));c=mixc(c,G_(38,20,14),smooth(-e,-.005,.005)*.75)
    return np.clip(c,0,1),h
keep_h=lambda m:lambda c:(lambda q:(q[:,2]>-.075-m)&(q[:,1]>-.36-m)&(c[:,2]>.35))(C.i(c.astype(f4)))
nb,nh={1:(11500,7000),2:(11000,6600),3:(13200,6200)}[STAR]
b=half(C.solid,(0,.0,-.98),(.60,1.50+up,1.10),.0076,nb,keep=lambda c:~np.where(np.abs(c[:,0])<.06,keep_h(-.05)(c),keep_h(-.016)(c))&(c[:,1]>.10));now('body')
hd=half(C.solid,(0,H[1]-.76,H[2]-.24),(.52,H[1]+.36,H[2]+.90),.0052,nh,keep=keep_h(0));jw=half(C.jaw,(0,H[1]-.70,H[2]-.10),(.30,H[1]+.1,H[2]+.90),.0056,1500);now('head')
feet=[half(lambda p,f=f:C.foot(p,f),(.07,-.01,.14) if f else (.07,-.01,-.70),(.46,.30,.60) if f else (.46,.30,-.24),.0056,1700,mid=False) for f in (True,False)]
wb,wh=C.weights(b[0]),C.weights(hd[0]);jwt=smooth(C.i(jw[0].astype(f4))[:,2:3].astype(float),.05,.16);wj=bn('jaw',len(jw[0]))*jwt+bn('head',len(jw[0]))*(1-jwt)
def fw(V,s):t=smooth(V[:,1],.06,.17)[:,None];return bn(s+'_4',len(V))*(1-t)+bn(s+'_3',len(V))*t
X_.skin('body',[(*b,wb,0),(*feet[0],fw(feet[0][0],'fore_L'),1),(*feet[1],fw(feet[1][0],'hind_L'),1)],paint,1536,size=1024,bumps=832,rough=.42,q=88,cavity=80)
X_.skin('head',[(*hd,wh,0),(*jw,wj,2)],paint,1024,size=768,bumps=704,rough=.40,q=90,cavity=80);now('painted')
TR=X_.tree();BF=two_(b[0]);BFf=np.vstack([b[1],b[1][:,::-1]+len(b[0])]);BW=np.vstack([wb,C.mirror(wb)]);HF=two_(hd[0]);HFf=np.vstack([hd[1],hd[1][:,::-1]+len(hd[0])]);HW=np.vstack([wh,C.mirror(wh)])
AV=np.vstack([BF,HF]);AF=np.vstack([BFf,HFf+len(BF)]);AW=np.vstack([BW,HW]);KT=cKDTree(AV);near_=lambda P:AW[KT.query(np.atleast_2d(P))[1]];hd_=lambda v:n_(C.R@np.asarray(v,float))
FG.tex['eye']=dict(rough=.06,metal=0);FG.tex['nail']=dict(rough=.45,metal=0);FG.tex['ivory']=dict(rough=.35,metal=0)
for m in (1,-1):
    S_='L' if m>0 else 'R';c=C.o((m*EYE[0],EYE[1],EYE[2]));r_=hk*.0315;q,qf=boss(r_,340,1.);f_=hd_((m*.72,.12,.68));zz=q@f_/r_;X_.put('silk|eye',c+q,qf,None,'head',np.where((zz>.90)[:,None],G_(8,5,4),np.where((zz>.66)[:,None],G_(120,70,34) if STAR<3 else G_(190,104,34),G_(40,28,24))))
    for f,at,u in C.nails():
        at=at*[m,(KN+up)/KN,1];u=u*[m,1,1];v,vf=boss(.034*l_,60,1.);x=np.cross([0,1,0],u);P=v@np.stack([x*.98,np.array([0,1.,0])*.92,u*.62]);P[:,1]=np.maximum(P[:,1],-.026*l_);X_.put('hide|nail',at+P,vf,None,f"{'fore' if f else 'hind'}_{S_}_4",G_(136,112,92)*(.62+.38*smooth(v[:,1]/.034,-.8,.6))[:,None],n_(P))
    for a,e,r0,W in (((.098,-.215,.490),(.112,-.075,.515),.028,'jaw'),((.045,-.225,.535),(.045,-.160,.560),.013,'jaw'),((.105,-.165,.500),(.105,-.235,.490),.017,'head')):P,F,U,N=tube(curve([C.o((m*a[0],a[1],a[2])),C.o((m*(a[0]+e[0])/2*1.04,(a[1]+e[1])/2,(a[2]+e[2])/2+.004)),C.o((m*e[0],e[1],e[2]))],7),np.array([1,1,.96,.88,.74,.5,.1])*r0*hk,9);X_.put('silk|ivory',P,F,U,W,G_(222,204,166)*(.6+.4*U[:,1:]),N)
    for i in range(14):a=rng.uniform(-.5,.5);p=C.o((m*rng.uniform(.03,.17),-.10+rng.uniform(-.06,.05),.0));h=TR.ray_cast(tuple(p+hd_((0,0,1))*1.2),tuple(-hd_((0,0,1))),1.2);p=np.array(h[0]) if h[0] is not None else p;d=n_(np.array(h[1])+rng.normal(size=3)*.3+[0,-.2,0]);P,F,U,N=tube([p,p+d*.035,p+d*.06+[0,-.012,0]],[.0011,.0008,.0003],4);X_.put('silk|eye',P,F,U,'head',G_(92,80,70),N)
now('head dressed')
# ---------------------------------------------------------------- bronze
BASE_=G_(104,70,40);WARM_=G_(176,116,62);GLINT=G_(255,236,192);DEEP=G_(34,21,14)
def bronzepicture(n=512,seed=6):      # dark old bronze, beaten: its light is painted in, hard and bright on the side of every dent that faces up, so it is metal in any court
    r=np.random.default_rng(seed);g=noise2(r,n);h=g(22)+.35*g(9);gy=np.gradient(nd.gaussian_filter(h,1.5,mode='wrap'),axis=0);gx=np.gradient(nd.gaussian_filter(h,1.5,mode='wrap'),axis=1);gy/=gy.std();gx/=gx.std();f=g(1);k=g(40)
    lit=.8*gy+.35*gx;c=np.ones((n,n,3))*G_(200,190,178)*(1+.03*f+.07*k)[...,None];c=mixc(c,G_(92,78,66),smooth(-lit,.4,2.)*.45);c=mixc(c,G_(255,240,214),smooth(lit,.5,1.8)*.3);c=mixc(c,G_(84,92,78),smooth(-h+.8*k,1.8,2.8)*.3)
    spark=smooth(gy+.35*gx,2.1,2.5)*.5;sp=np.stack([np.ones((n,n)),np.clip(.34+.05*f,.2,.9),np.full((n,n),.15)],-1)
    T=T_+'bronze';save(np.clip(c*.86+spark[...,None]*.5,0,1),T+'-c.png');save(bumpmap(nd.gaussian_filter(h,.8),.9),T+'-n.png');save(sp,T+'-s.png');FG.tex['bronze']=dict(c=T+'-c.png',n=T+'-n.png',s=T+'-s.png',size=384,bumps=256,shine=128,glow=[.050,.028,.011] if STAR==2 else [.030,.017,.007])
def bonepicture(n=256,seed=9):      # the same bronze as a polished rod: u goes round it, and the middle of the picture faces out
    r=np.random.default_rng(seed);g=noise2(r,n);f=g((7,1.2));k=g((16,3));u=(np.arange(n)+.5)/n-.5;u=u[None]+.010*k;L=lambda a,w,p=2:np.exp(-np.abs((u-a)/w)**p);c=np.ones((n,n,3))*BASE_*(1+.05*f+.06*k)[...,None]
    c=mixc(c,DEEP,smooth(np.abs(u),.16,.30)*.9);c=mixc(c,DEEP,L(-.085,.030)*.55);c=mixc(c,WARM_,L(.055,.060)*.85);c=mixc(c,WARM_,L(-.150,.022)*.6);c=mixc(c,GLINT,np.clip(L(.050,.017,4)*(.82+.16*k),0,1));pit=smooth(g(2.4)+.4*k,1.7,2.4);c=mixc(c,DEEP,pit*.6)
    T=T_+'rod';save(np.clip(c,0,1),T+'-c.png');FG.tex['rod']=dict(c=T+'-c.png',rough=.32,metal=.12,size=256,glow=[.018,.011,.005])
def cap_(N):      # how bright a sheet of metal is, by the way it faces: bright to the sky, darkest at the skyline, a little warm light from the ground
    y=N[:,1];return (.50+.62*smooth(y,.10,.62)+.18*smooth(-y,.25,.9)-.16*np.exp(-((y-.02)/.14)**2))
def closed(sdf,lo,hi,step,r):      # the same shape with every fold narrower than r filled over, for metal to lie on
    ax=[np.arange(a-3*step-r,b+4*step+r,step) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(f4);d=np.stack([sdf(q) for q in G]);e=r-nd.distance_transform_edt(d<r)*step;e=nd.gaussian_filter(e,1.2).astype(f4);o=np.array([a[0] for a in ax])
    return lambda p:np.minimum(nd.map_coordinates(e,np.moveaxis((p-o)/step,-1,0),order=1,mode='nearest').astype(f4),sdf(p))
def poly2(P,x,y):      # signed distance to a flat outline
    P=np.asarray(P,f4);d=np.full(x.shape,1e9,f4);s=np.ones(x.shape,f4)
    for i in range(len(P)):
        a,b=P[i],P[i-1];e=b-a;wx,wy=x-a[0],y-a[1];t=np.clip((wx*e[0]+wy*e[1])/(e@e),0,1);d=np.minimum(d,(wx-e[0]*t)**2+(wy-e[1]*t)**2);c1=y>=a[1];c2=y<b[1];c3=e[0]*wy>e[1]*wx;s=np.where((c1&c2&c3)|(~c1&~c2&~c3),-s,s)
    return s*np.sqrt(d)
def plate(base,mask,lo,hi,step,n,W,thick=.013,mid=False,tone=BRZ,rim=.010,under=None):      # a sheet of bronze that follows what is under it, with a rolled edge
    def f(p):
        d=base(p);m=mask(p);t=thick+.006*np.exp(-((m+rim)/.007)**2);return np.maximum(np.maximum(d-t.astype(f4),-((under or base)(p)+.012)),m)
    v,F,N=half(f,lo,hi,step,n,mid=mid);m=mask(v.astype(f4)).astype(float);w=W(v);k=(.45+.55*smooth(-m,.002,.012)+.75*np.exp(-((m+rim)/.0045)**2)*smooth(N[:,1],-.3,.5))*cap_(N);dg=np.sin((v[:,2]*.80-v[:,1]*.60)*34+.8*np.sin(v[:,1]*21)+1.2);K=np.asarray(tone)*k[:,None];K=mixc(K,DEEP,smooth(-dg,.25,.95)*.45);K=mixc(K,GLINT,np.clip(smooth(dg,.80,.95)*.50*smooth(-m,.008,.02)+np.exp(-((m+rim)/.0050)**2)*(.35+.4*smooth(N[:,1],-.2,.6)),0,.85));K=np.clip(K,0,1)      # bands of light across it, and a bright rolled edge
    U=np.c_[v[:,2]*2.2+v[:,0],v[:,1]*2.2]
    X_.put('metal|bronze',v,F,U,w,K,N);X_.put('metal|bronze',v*[-1,1,1],F[:,::-1],U,C.mirror(w),K,N*[-1,1,1])
if STAR>1:bronzepicture()
if STAR==3:bonepicture()
if STAR==2:
    JP=[(.004,-.090),(.045,-.150),(.105,-.185),(.160,-.187),(.198,-.162),(.230,-.095),(.246,-.150),(.285,-.205),(.340,-.222),(.460,-.228),(.560,-.226),(.660,-.222),(.660,-.262),(.560,-.268),(.440,-.272),(.340,-.292),(.250,-.322),(.160,-.312),(.075,-.250),(.018,-.165)]
    def jmask(p):q=C.i(p);return poly2(JP,q[...,2]+.006*np.sin(q[...,1]*50),q[...,1])*f4(hk)
    SK=np.vstack([hd[0],jw[0]]);SW=np.vstack([wh,wj]);ST=cKDTree(SK)
    def jw_(V):d,i=ST.query(V,k=10);k=np.exp(-(d/.022)**2)+1e-9;return (SW[i]*(k/k.sum(1,keepdims=True))[...,None]).sum(1)      # it moves with whatever skin is under it, so nothing comes through when the mouth opens
    both=lambda p:join(C.solid(p),C.jaw(p),.012);jl,jh=(0,H[1]-.76,H[2]-.10),(.42,H[1]+.05,H[2]+.90);plate(closed(both,jl,jh,.0065,.045),jmask,jl,jh,.0046,3000,jw_,mid=True,under=both,thick=.018)
    BW_=wb;BT_=cKDTree(b[0])
    for cx,cz,S,hi_ in ((.262,.335,'fore',.285),(.254,-.480,'hind',.315)):      # the knees
        def base(p,cx=cx,cz=cz,hi_=hi_):q=C.low(p);return join(C.solid(p),ell(q,(cx,hi_-.055,cz+.070),(.066,.058,.050)),.03)
        def mask(p,cx=cx,cz=cz,hi_=hi_):
            q=C.low(p);a=np.arctan2(q[...,0]-cx,q[...,2]-cz);r_=np.sqrt((q[...,0]-cx)**2+(q[...,2]-cz)**2);t=hi_-.012+.030*np.cos(a)+.020*np.abs(np.sin(a*2.));b_=hi_-.098-.022*np.cos(a)+.014*np.cos(a*3);return np.maximum(np.maximum(q[...,1]-t,b_-q[...,1]),np.maximum(r_-.185,.120-q[...,0])).astype(f4)
        def W(V):d,i=BT_.query(V,k=10);k=np.exp(-(d/.022)**2)+1e-9;return (BW_[i]*(k/k.sum(1,keepdims=True))[...,None]).sum(1)
        lo_,hi2=(cx-.21,.10,cz-.22),(cx+.21,.46,cz+.24);plate(closed(base,lo_,hi2,.0065,.035),mask,lo_,hi2,.0050,1700,W,thick=.018,under=base)
    now('bronze')
if STAR==3:
    for P,R,Nn,_,_,kb,nm in BONES:
        t=np.linspace(0,1,len(P));k=1+kb*(np.exp(-((t-.05)/.07)**2)+np.exp(-((t-.95)/.07)**2));side=n_(np.cross(np.gradient(P,axis=0),Nn));r_=R*k
        for m in (1,-1):
            X,F,U,N=tube(P,r_,7);X=X*[m,1,1];N=N*[m,1,1];F=F if m>0 else F[:,::-1];ot=np.repeat(P*[m,1,1],8,0);sd=np.repeat(side*[m,1,1],8,0);sd=sd*np.where(np.abs(sd[:,1:2])>.5,np.sign(sd[:,1:2]),np.sign(sd[:,2:3]+1e-9));nn=np.repeat(Nn*[m,1,1],8,0);nn=np.vstack([nn,nn[:1],nn[-1:]])[:len(X)];li=(N*nn).sum(1);w=near_(P);w=w if m>0 else C.mirror(w)
            if nm=='jaw':w=w*0+(lambda q:q)(w)
            w=np.vstack([np.repeat(w,8,0),w[:1],w[-1:]]);q=X[:len(ot)]-ot;an=np.arctan2((q*sd).sum(1),(q*nn[:len(ot)]).sum(1))/6.2832+.5;an=np.r_[an,[.5]*(len(X)-len(an))];X_.put('metal|rod',X,F,np.c_[an,U[:,1]*max(.2,len(P)*.05)],w,np.clip(.55+.62*smooth(li,-.4,.3),0,1.15)[:,None]*np.ones(3)*np.clip(.80+.24*N[:,1:2],0,1),N)
        if kb>.25:      # a joint has two rounded heads
            for j,sg in ((0,1),(0,-1),(-1,1),(-1,-1)):
                for m in (1,-1):v,vf=boss(R[j]*.95,34,1.);w=near_(P[j][None]);X_.put('metal|bronze',(P[j]+side[j]*sg*R[j]*.72)*[m,1,1]+v,vf,v[:,:2]*4,w if m>0 else C.mirror(w),np.clip(mixc(BRZ*cap_(n_(v))[:,None]*(.45+.5*smooth((v@(Nn[j]*[m,1,1]))/R[j],-.5,.6))[:,None],GLINT,np.exp(-((n_(v)-n_(Nn[j]*[m,1,1]+[0,.75,.15]))**2).sum(1)/.10)*.9),0,1),n_(v))
    SC=[(-.020,.835),(.000,.890),(.070,.930),(.170,.960),(.270,.965),(.300,.930),(.300,.850),(.318,.785),(.366,.752),(.372,.705),(.325,.686),(.285,.700),(.258,.730),(.180,.770),(.070,.800)]
    bare=C.bare;del C.bare
    def smask(p):q=C.low(p);return poly2(SC,q[...,2],q[...,1])
    plate(C.solid,smask,(.05,.66+up,.0),(.50,1.02+up,.42),.0046,1500,lambda V:near_(V),thick=.012,tone=G_(190,126,72))
    bone_=curve([np.array([0,float(raise_(y)),z]) for z,y in ((.215,.960),(.232,.880),(.268,.800),(.300,.745))],12);Pq=[]
    for q in bone_:h=PT.ray_cast((.95,q[1],q[2]),(-1.,0,0),1.2);Pq.append(np.array(h[0])+np.array(h[1])*.010)
    for m in (1,-1):X,F,U,N=tube(np.array(Pq)*[m,1,1],np.interp(np.linspace(0,1,12),[0,.3,1],[.006,.013,.017]),8);w=near_(np.array(Pq)*[m,1,1]);X_.put('metal|bronze',X,F,U,np.vstack([np.repeat(w,9,0),w[:1],w[-1:]]),np.clip(BRZ*(cap_(N)*.8)[:,None]+GLINT*(np.exp(-((N[:,1]-.72)/.18)**2)*.45)[:,None],0,1),N)
    C.bare=bare;now('bronze')
# ---------------------------------------------------------------- the tail: a wisp, then a cedar
tl=curve([np.array([0,raise_(.72),-.70])]+[C.J[f'tail_{i}'] for i in range(1,6)]+[np.array(C.tip)],60)
if STAR==1:
    X,F,U,N=tube(tl,np.interp(np.linspace(0,1,60),[0,.12,.4,.85,1],[.070,.050,.030,.015,.008]),10);X_.put('hide|nail',X,F,U,C.tailw(X),G_(80,68,64)*(.75+.25*N[:,1:2]),N)
    for i in range(16):d=n_(tl[-1]-tl[-4]);p=tl[-1-(i%5)];e=n_(d+rng.normal(size=3)*.35);P,F,U,N=tube([p,p+e*.07,p+e*.14+[0,-.02,0]],[.006,.0045,.001],4);X_.put('hide|nail',P,F,U,C.tailw(P),G_(44,36,34),N)
else:
    barkpicture(FG,base=(168,126,90),deep=(58,38,28));tt=np.linspace(0,1,60);T=n_(np.gradient(tl,axis=0));sx=np.array([1.,0,0]);uy=n_(np.cross(T,sx));wd=np.interp(tt,[0,.2,.5,.8,1],[.085,.088,.115,.165,.205]);ht=np.interp(tt,[0,.2,.5,.8,1],[.080,.085,.100,.115,.120]);k_=[]
    wood(X_.put,tl[:54:3],[.085,.088,.095,.105,.10,.07],C.tailw,sides=12,strands=6,twist=1.6,tone=np.ones(3)*.86,rough=.05)
    for i in range(17):      # its grain opens at the end like a felled trunk
        a=i/17*6.283+.2*rng.normal();tw=.9;e=rng.uniform(.86,1.0);m_=int(59*e);j=np.arange(6,m_,3);aa=a+tw*tt[j];pt=tl[j]+sx*(np.cos(aa)*wd[j]*.80)[:,None]+uy[j]*(np.sin(aa)*ht[j]*.80)[:,None];r0=rng.uniform(.040,.056);wood(X_.put,pt,[r0*.65,r0*.8,r0,r0*1.15,r0*.98,r0*.45],C.tailw,sides=7,n=14,tone=np.ones(3)*rng.uniform(.62,.86)*np.array([1,.98,.95]),rough=.12,rep=2.8)
now('tail')
# ---------------------------------------------------------------- water, reeds, and the garden
def unlit(name,img,**k):f=T_+name+'-c.png';I_.fromarray((np.clip(img,0,1)*255).astype('u1'),'RGBA' if img.shape[2]==4 else 'RGB').save(f);FG.tex[name]=dict(c=f,unlit=1,**k)
from PIL import Image as I_,ImageDraw
def waters():
    r=np.random.default_rng(12);n=512;g=lambda a,b:(lambda q:q/q.std())(nd.gaussian_filter(r.normal(size=(n,n//2)),(a,b),mode='wrap'));st=.55*g(46,4)+.5*g(26,9)+.35*g(14,2);c=np.ones((n,n//2,3))*G_(70,98,112);c=mixc(c,G_(120,152,164),smooth(st,-.5,.8));c=mixc(c,G_(214,230,232),smooth(st,.75,1.7));c=mixc(c,G_(40,62,74),smooth(-st,.5,1.6)*.8);unlit('pool',c,size=256);unlit('water',np.dstack([c*1.12,np.clip(.80+.5*st,0,1)]),mask=1,cut=.45,two=1,size=256)
if STAR!=2:waters()
if STAR==1:      # shallow brown water over mud, with a little sky in it
    g=noise2(np.random.default_rng(5),256);k=g(26)+.35*g((3,18));c=np.ones((256,256,3))*G_(44,42,34)*(1+.05*g(3))[...,None];c=mixc(c,G_(62,74,82),smooth(k,.3,1.6)*.7);c=mixc(c,G_(150,166,170),smooth(k,1.7,2.3)*.45);c=mixc(c,G_(34,30,22),smooth(-k,.4,1.6)*.6);unlit('mire',c,size=128)
def blade(p,d,L,w,seed,W='root',tone=G_(96,110,54),tip=G_(168,158,84),bend=.5):
    g=np.random.default_rng(seed);d=n_(np.asarray(d,float));s=n_(np.cross(d,[g.normal(),.0,g.normal()]));o=n_(np.array([d[0],0,d[2]])+1e-6);P=[];K=[]
    for i in range(5):t=i/4;c=p+d*L*t+(o*.55-np.array([0,.5,0]))*L*bend*t**2.4;P+=[c-s*w*(1-t)**.7*(.6+.4*min(1,t*4)),c+s*w*(1-t)**.7*(.6+.4*min(1,t*4))+np.cross(s,d)*w*.4*(1-t)];K+=[(tone*(1-t)+tip*t)*(.45+.6*t)*g.uniform(.92,1.08)]*2
    X_.put('silk|reed',np.array(P),np.array([q for i in range(4) for q in ((2*i,2*i+1,2*i+2),(2*i+1,2*i+3,2*i+2))]),np.zeros((10,2)),W,np.clip(K,0,1))
unlit('reed',np.ones((8,8,3)),two=1)
def ragged(c,R,seed,mat,y,tone,rep=.9,W='root',n=44,squash=1.):
    a=np.linspace(0,6.283,n+1)[:-1];g=np.random.default_rng(seed);rr=1+.12*np.sin(a*3+seed)+.09*np.sin(a*5+2.3*seed)+.05*np.sin(a*9+seed);P=np.vstack([[c]]+[np.asarray(c)+np.c_[np.cos(a)*R*rr*q,np.zeros(n),np.sin(a)*R*squash*rr*q] for q in (.55,1.)]);P[:,1]=np.r_[[y],np.full(n,y),np.full(n,.004)];F=np.array([(0,1+(j+1)%n,1+j) for j in range(n)]+[q for j in range(n) for q in ((1+j,1+(j+1)%n,n+1+j),(1+(j+1)%n,n+1+(j+1)%n,n+1+j))]);X_.put(mat,P,F,P[:,[0,2]]*rep,W,np.r_[[1.],np.ones(n),np.full(n,.7)][:,None]*tone,np.tile([0,1.,0],(len(P),1)))
if STAR==1:
    for i,(x,z,R) in enumerate(((.30,.42,.30),(-.32,.20,.30),(.26,-.52,.32),(-.26,-.60,.27),(.0,-.05,.30))):ragged((x,0,z),R,i+1,'silk|mire',.007+.001*i,1.)
    for i,(x,z,k,h) in enumerate(((.52,.18,11,.34),(-.50,.42,12,.40),(.46,-.66,13,.44),(-.46,-.72,12,.40),(.10,-.96,8,.36),(-.52,-.12,7,.26),(.48,.62,8,.28))):
        for j in range(k):a=rng.uniform(0,6.283);r_=rng.uniform(.01,.07);p=np.array([x+r_*np.cos(a),0,z+r_*np.sin(a)]);blade(p,(np.cos(a)*.34,1.,np.sin(a)*.34),h*rng.uniform(.6,1.15),rng.uniform(.007,.012),i*50+j,bend=rng.uniform(.2,.75))
        for j in range(2 if h>.3 else 0):      # bulrushes
            a=rng.uniform(0,6.283);p=np.array([x,0,z]);e=p+np.array([np.cos(a)*.10,h*rng.uniform(1.25,1.5),np.sin(a)*.10]);P,F,U,N=tube(curve([p,(p+e)/2+[.0,.01,0],e],7),np.full(7,.0045),4);X_.put('silk|reed',P,F,U*0,'root',G_(116,112,60)*(.5+.5*U[:,1:]),N);d=n_(e-p);P,F,U,N=tube([e-d*.10,e-d*.09,e-d*.045,e-d*.005,e],[.004,.0125,.0135,.012,.003],7);X_.put('silk|reed',P,F,U*0,'root',G_(118,66,38)*(.55+.45*np.clip(N[:,1:2]*.5+N[:,2:3]*.5+.5,0,1)),N)
    now('reeds')
if STAR==3:
    def shell(z0,z1,xm,amp):      # wet moss over his back, thinning out at a ragged edge
        def f(p):
            q=p.copy();q[...,0]=np.abs(q[...,0]);d=C.solid(p);x,z=q[...,0],q[...,2];e=x-xm*np.sqrt(np.clip(1-((z-(z0+z1)/2)/((z1-z0)/2))**2,0,1))-amp*np.sin(z*23+x*9)-amp*.6*np.sin(z*51);t=.030*np.clip(-e/.10,0,1)**.6+.006*np.sin(x*60)*np.sin(z*55)+.002;return np.maximum(np.maximum(d-t.astype(f4),-(d+.014)),e.astype(f4))
        return f
    b_=C.bare;del C.bare;v,F,N=half(shell(-.74,.40,.265,.022),(0,.80+up,-.86),(.40,1.10+up,.52),.0095,3000);C.bare=b_;w=near_(v);kk=N1(v,14.)*.5+N2(v,40.)*.4;K=mixc(np.ones((len(v),1))*G_(84,98,42),G_(136,140,62),smooth(kk,-.2,1.))*(.62+.40*N[:,1:2]);K=mixc(K,G_(66,54,38),smooth(-kk,.3,1.1)*.6);unlit('mossy',np.ones((64,64,1))*(.80+.20*np.random.default_rng(2).random((64,64,1)))*np.ones(3),size=64);U=v[:,[0,2]]*5
    X_.put('silk|mossy',v,F,U,w,np.clip(K,0,1),N);X_.put('silk|mossy',v*[-1,1,1],F[:,::-1],U,C.mirror(w),np.clip(K,0,1),N*[-1,1,1]);TR=X_.tree()
    def on(x,z,h=.018):
        q=TR.ray_cast((x,2.6,z),(0,-1.,0),2.4);q=q if q[0] is not None else TR.find_nearest((x,.9+up,z));return np.array(q[0])+[0,h,0],np.array(q[1])
    def leaf(c,nr,R,seed,W,flat=.10,lily=False):      # a lotus leaf: a shallow dish with a wavy rim; a lily pad has a notch
        g=np.random.default_rng(seed);nr=n_(np.asarray(nr,float));x=n_(np.cross(nr,[.2,.3,1.]));y=np.cross(nr,x);n=18;P=[c-nr*R*flat];K=[.72];st=g.uniform(0,6.28);tone=mixc(G_(66,112,70)[None],G_(150,150,66)[None],np.array([g.random()**2.2*.8]))[0]
        for q in (.55,1.):
            for j in range(n):a=st+j/n*6.283;rr=R*q*(1+.05*np.sin(a*3+seed));rr*=.35 if lily and j==0 and q==1. else 1.;P.append(c+(x*np.cos(a)+y*np.sin(a))*rr+nr*R*(flat*(q*q-1)*.6+.07*q*np.sin(a*4+seed)));K.append((.80 if q<1 else 1.02)*(1+.10*np.cos(a*9)))
        F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[q for j in range(n) for q in ((1+j,n+1+j,1+(j+1)%n),(1+(j+1)%n,n+1+j,n+1+(j+1)%n))];li=.70+.36*np.clip(nr[1],0,1);X_.put('silk|reed',np.array(P),np.array(F),np.zeros((len(P),2)),W,np.clip(np.array(K)[:,None]*tone*li,0,1),np.tile(nr,(len(P),1)))
    def stem(a,b,W,r_=.0045):P,F,U,N=tube(curve([a,(a+b)/2+rng.normal(size=3)*.01,b],6),np.full(6,r_),5);X_.put('silk|reed',P,F,U*0,W,G_(104,120,58)*(.5+.5*U[:,1:]),N)
    def lotus(c,R,W,seed,pink=True,up_=np.array([0,1.,0])):
        g=np.random.default_rng(seed);x=n_(np.cross(up_,[.3,.2,1.]));y=np.cross(up_,x);A,B=(G_(216,112,140),G_(255,214,216)) if pink else (G_(226,202,140),G_(255,246,222))
        for lay,(m,op,L) in enumerate(((9,1.18,1.),(8,.78,.95),(6,.36,.80))):
            for j in range(m):
                a=(j+.5*(lay%2))/m*6.283+g.normal()*.06;o=x*np.cos(a)+y*np.sin(a);s=np.cross(up_,o);P=[];K=[]
                for t,w in ((0,.10),(.35,.21),(.72,.17),(1.,.0)):q=op*(.55+.45*t);p=c+(o*np.sin(q)+up_*np.cos(q))*R*L*t;inn=(up_*np.sin(q)-o*np.cos(q))*0;P+=[p-s*w*R,p+(o*np.cos(q)-up_*np.sin(q))*R*.045,p+s*w*R];K+=[(B*(1-t)+A*t)*(.72+.12*lay)*k for k in (.92,1.06,.92)]
                X_.put('silk|reed',np.array(P),np.array([q for i in range(3) for k in range(2) for q in ((3*i+k,3*i+k+1,3*i+3+k),(3*i+k+1,3*i+4+k,3*i+3+k))]),np.zeros((12,2)),W,np.clip(K,0,1))
        v,f=boss(R*.17,26,.8);X_.put('silk|reed',c+up_*R*.12+v[:,[0,2,1]],orient(v[:,[0,2,1]],f),np.zeros((len(v),2)),W,G_(238,196,84))
    g=np.random.default_rng(21)
    for i in range(56):x,z=g.normal()*.19,g.uniform(-.72,.38);p,nn=on(np.clip(x,-.33,.33),z,.012+.004*(i%4));leaf(p,nn+g.normal(size=3)*.10,g.uniform(.030,.060),i,near_(p),.05,True)
    for i,(x,z,h,R) in enumerate(((.13,-.12,.13,.115),(-.10,-.02,.16,.105),(.06,-.30,.17,.100),(-.16,-.24,.12,.095),(.17,.10,.14,.085),(-.05,.13,.12,.080),(.20,-.38,.09,.075),(-.19,.10,.10,.080),(.02,-.46,.13,.075),(.22,-.02,.07,.070),(-.22,-.42,.07,.070),(.09,.02,.22,.075))):
        p,nn=on(x,z,0);t=p+[x*.35,h,g.normal()*.03];stem(p,t,near_(p));leaf(t,(x*1.7+g.normal()*.15,1.,.45+g.normal()*.25),R,100+i,near_(p),.20)
    for i,(x,z,h,R,pk) in enumerate(((.03,-.14,.25,.075,False),(.12,-.30,.16,.060,True),(-.14,-.12,.20,.062,True),(.19,.17,.15,.066,True),(.25,-.10,.05,.052,True),(-.24,-.30,.06,.054,True),(.20,-.56,.07,.055,True),(-.10,.22,.14,.056,False))):
        p,nn=on(x,z,0);t=p+[x*.25,h,.02];stem(p,t,near_(p));lotus(t,R,near_(p),200+i,pk,n_(np.array([x*1.2,1.,.35])))
    for i,(x,z,h) in enumerate(((.07,.0,.27),(-.05,-.22,.25),(.15,-.05,.22))):      # buds
        p,nn=on(x,z,0);t=p+[x*.2,h,.0];stem(p,t,near_(p));P,F,U,N=tube([t-[0,.012,0],t+[0,.010,0],t+[0,.035,0],t+[0,.062,0]],[.006,.016,.013,.002],7);X_.put('silk|reed',P,F,U*0,near_(p),mixc(np.ones((len(P),1))*G_(150,154,90),G_(236,176,176),U[:,1])*(.6+.4*N[:,2:3]),N)
    for i in range(70):x,z=g.normal()*.17,g.uniform(-.74,.40);p,nn=on(np.clip(x,-.32,.32),z,-.004);blade(p,nn+g.normal(size=3)*.45,g.uniform(.05,.12),.0055,300+i,near_(p),bend=.4)
    # willows
    def willowpicture(n=512):      # two hanging withies, leaf by leaf
        r=np.random.default_rng(3);q=3;Nn=n*q;im=I_.new('RGBA',(Nn,Nn),(110,124,52,0));D=ImageDraw.Draw(im)
        for t in range(4):
            x0=Nn*(.125+.25*t);tw=[(x0+Nn*.018*np.sin(v*5+t),v*Nn*.98) for v in np.linspace(0,1,24)];D.line(tw,fill=(112,98,48,255),width=q*3)
            for i in range(230):
                v=r.uniform(.0,1.);k=int(v*23);bx,by=tw[k];s=1 if i%2 else -1;L=Nn*r.uniform(.055,.100)*(1.05-.45*v);a=r.uniform(.25,.75);dx,dy=s*np.sin(a),np.cos(a);w=L*.155;ex=np.clip(bx+dx*L,x0-Nn*.118,x0+Nn*.118);ey=min(Nn-2,by+dy*L);mx,my=(bx+ex)/2,(by+ey)/2;c=np.array([(88,106,46),(112,124,56),(140,140,68),(68,88,38)][r.integers(4)])*r.uniform(.85,1.12);D.polygon([(bx,by),(mx+dy*w,my-dx*w),(ex,ey),(mx-dy*w,my+dx*w)],fill=tuple(int(min(255,z)) for z in c)+(255,))
        im=im.resize((n,n),I_.LANCZOS);f=T_+'willow-c.png';im.save(f);FG.tex['willow']=dict(c=f,unlit=1,mask=1,cut=.40,two=1,size=n)
    willowpicture()
    def frond(p,o,L,w,W,seed,lit):      # it leaves the bough outward, then hangs
        g=np.random.default_rng(seed);o=n_(o);d=n_(o+[0,.35,0]);s=n_(np.cross(d,[0,1.,0])+g.normal(size=3)*.5);P=[];U=[];K=[];q=g.integers(4)*.25;c=p.copy();n=6;st=L/(n-1);fl=g.random()<.5
        for i in range(n):
            t=i/(n-1);ww=w*(.75+.5*np.sin(np.pi*min(1,t*1.2)))
            for m in (-1,1):P.append(c+s*m*ww);U.append((q+.125+(m if fl else -m)*.122,.01+.98*t));K.append(lit*(.70+.42*np.sin(np.pi*min(1,.15+t*.75)))*g.uniform(.96,1.04))
            d=n_(d+np.array([0,-1.,0])*(.95 if i<3 else .5));c=c+d*st
        P=np.array(P);X_.put('silk|willow',P,np.array([q for i in range(n-1) for q in ((2*i,2*i+1,2*i+2),(2*i+1,2*i+3,2*i+2))]),np.array(U),W,np.clip(np.array(K)[:,None]*np.ones(3),0,1))
    def willow(x,z,lean,h,seed,crown,r0):
        g=np.random.default_rng(seed);p,nn=on(x,z,-.04);W=near_(p);lean=np.asarray(lean,float);top=p+lean+[0,h,0];wood(X_.put,[p,p+lean*.45+[0,h*.30,0],p+lean*.70+[0,h*.62,0],top],[r0*1.5,r0,r0*.75,r0*.35],W,sides=8,strands=3,twist=2.,tone=np.ones(3)*.80,n=12)
        for a in range(3):e=p+nn*0+np.array([np.cos(a*2.1+seed),.0,np.sin(a*2.1+seed)])*r0*3.2;q,_=on(np.clip(e[0],-.33,.33),e[2],-.012);wood(X_.put,[p+[0,.07,0],(p+q)/2+[0,.030,0],q],[r0*.8,r0*.55,r0*.15],W,sides=6,tone=np.ones(3)*.74,n=6)
        for (dx,dy,dz,R,k) in crown:      # each head of leaves hangs from a bough of its own
            c=top+[dx,dy,dz];b0=p+lean*.62+[0,h*.52,0];wood(X_.put,[b0,(b0+c)/2+[0,-.01,0],c],[r0*.50,r0*.34,r0*.12],W,sides=5,tone=np.ones(3)*.80,n=6)
            for i in range(int(k*1.5)):y=1-1.05*(i+.5)/k;a=i*2.39996;o=np.array([np.sqrt(max(0,1-y*y))*np.cos(a),y,np.sqrt(max(0,1-y*y))*np.sin(a)]);rr=g.uniform(.55,1.);q=c+o*R*rr*[1,.62,1]+[0,R*.22*np.sin(a*3+seed),0];frond(q,o*[1,.3,1]+g.normal(size=3)*.12,R*g.uniform(1.2,3.1),R*.30,W,int(g.integers(1e9)),(.56+.44*rr)*(.80+.24*max(0,o[1])+.12*o[2]))
    willow(.05,.16,(.03,0,.09),.47,1,((.0,.12,.02,.150,46),(.17,.0,.06,.115,30),(-.17,.02,-.03,.120,32),(.02,-.05,.23,.105,26)),.034)
    willow(.03,-.60,(.0,0,-.13),.38,2,((.0,.10,-.02,.135,38),(.14,-.02,-.05,.105,26),(-.14,.0,.0,.105,26),(.0,-.07,-.20,.105,26)),.030)
    willow(-.12,-.40,(-.03,0,.04),.36,3,((.0,.06,.0,.100,26),(-.09,-.02,.04,.075,16)),.019)
    now('garden')
    # the river: it falls from under him and runs out between his legs
    rockpicture(FG,base=(128,112,84));mid=curve([(0,0,-.30),(.03,0,-.12),(-.05,0,.08),(.05,0,.28),(.0,0,.52),(.10,0,.80)],30);wdt=np.interp(np.linspace(0,1,30),[0,.25,.6,.84,.93,.98,1],[.10,.095,.125,.17,.15,.09,.02]);P=[];U=[];K=[];T=n_(np.gradient(mid,axis=0));s_=np.c_[T[:,2],np.zeros(30),-T[:,0]]
    for i in range(30):
        for j in range(9):a=j/4-1;P.append(mid[i]+s_[i]*a*wdt[i]*(1+.10*np.sin(i*.9+a*2))+[0,.016-.012*a*a+.004*np.sin(i*1.1+j*1.7),0]);U.append((a*.35+.5,i*.085));K.append(.98-.20*abs(a)**3)
    P=np.array(P);F=np.array([q for i in range(29) for j in range(8) for q in ((i*9+j,(i+1)*9+j,i*9+j+1),(i*9+j+1,(i+1)*9+j,(i+1)*9+j+1))]);N=normals(P,F);F=F if N[:,1].mean()>0 else F[:,::-1];X_.put('silk|pool',P,F,np.array(U),'root',np.array(K)[:,None]*np.ones(3),np.tile([0,1.,0],(len(P),1)))
    for l,(z,x,wd_) in enumerate(((-.19,.015,.055),(-.175,.03,.035),(-.20,-.045,.026))):      # the fall
        h=TR.ray_cast((x,.02,z),(0,1.,0),1.);y1=h[0][1]+.03;P=[];U=[];K=[]
        for i in range(12):
            t=i/11
            for j in range(5):a=j/2-1;P.append([x+a*wd_*(1+.35*t)+.006*np.sin(i+j*2.),y1*(1-t)+.012*t,z+.03*t*t+.012*np.cos(a*2+i*.7)+.012*l]);U.append((.1+.3*l+a*.12,t*.55));K.append(.92+.18*t)
        P=np.array(P);F=np.array([q for i in range(11) for j in range(4) for q in ((i*5+j,i*5+j+1,(i+1)*5+j),(i*5+j+1,(i+1)*5+j+1,(i+1)*5+j))]);X_.put('silk|water',P,F,np.array(U),bn('spine_01')*0+(lambda y:bn('spine_01',len(P))*y+bn('root',len(P))*(1-y))(smooth(P[:,1:2],.10,.42)),np.array(K)[:,None]*np.ones(3))
    for i in range(26):v,f=boss(rng.uniform(.006,.012),14,1.);a=rng.uniform(0,6.283);r_=rng.uniform(.05,.12);X_.put('silk|pool',v+[.01+r_*np.cos(a),rng.uniform(.015,.09),-.16+r_*np.sin(a)],f,np.full((len(v),2),.31),'root',np.ones(3))
    for i in range(15):
        k=int(rng.uniform(1,28));m=1 if i%2 else -1;c=mid[k]+s_[k]*m*(wdt[k]+.055);sz=rng.uniform(.08,.17);rock(X_.put,c+[0,sz*.12,0],(sz*1.2,sz*.62,sz),'root',500+i,moss=.7,tone=.86)
    now('river')
SK=('mire','foliage','willow','water','pool','reed','mossy')
if not os.environ.get('QUICK'):settle(FG,skip=SK)
FG.out();json.dump(dict(up=C.UP,order=C.B,tip=C.tip,star=STAR,muzzle=list(map(float,C.o((0,-.16,.62))))),open(FG.tag+'-bones.json','w'));now('done')
