# The Fountain Leopard, carved to pour water at Qasr al-Abd: python fountaincat.py STAR   (KEEP=1 keeps the carved solids, QUICK=1 leaves out the soft shading)
# One star: roughly cut pink and white stone, his mouth dry. Two: the stone has come alive, spotted, with water running from his jaws. Three: clear water before and
# carved marble behind, the palace's own frieze across his back, and the pool he stands in.
import bpy,sys,os,time,pickle;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from leopard import *;from beast import _o
from snarl import Fierce
from gear import *
STAR=int(sys.argv[1]);T0=time.time();P=Beast();now=lambda s:print(s,round(time.time()-T0),flush=True)
N1,N2,N3=Noise(6),Noise(14),Noise(29);H0=np.array([0,1.23,.68]);loc=lambda p:(lambda q:np.stack([q[...,0],q[...,1],np.where(q[...,2]>.12,.12+(q[...,2]-.12)/beast.MZ,q[...,2])],-1))((np.asarray(p,float)-H0)/HK)
FI=Fierce(12.,.40) if STAR==2 else Fierce(20.,1.)      # a stone mouth at one star; then a living, snarling face
if STAR>1:head,jaw,eyes,teeth,tongue,MOUTH=FI.head,FI.jaw,FI.eyes,FI.teeth,FI.tongue,FI.mouth
_c=f'cat-solid{STAR}.pkl'
if os.environ.get('KEEP') and os.path.exists(_c):S_=pickle.load(open(_c,'rb'))
else:
    from concurrent.futures import ProcessPoolExecutor;import multiprocessing as mp
    BOX=dict(body=(lambda p:body(p)-.004,(-.5,-.02,-1.05),(.5,1.46,1.0),.0088,21000),head=(head,(-.36,.86,.40),(.36,1.66,1.22),.0050,14000 if STAR<2 else 16500),jaw=(jaw,(-.22,.66,.52),(.22,1.26,1.22),.0050,3200 if STAR<2 else 4200),tail=(tail,(-.09,.22,-1.72),(.09,1.02,-.62),.007,1700))
    def carve(k):return k,mesh(*BOX[k])
    with ProcessPoolExecutor(4,mp_context=mp.get_context('fork')) as ex:S_=dict(ex.map(carve,BOX));pickle.dump(S_,open(_c,'wb'))
(bv,bf),(hv,hf),(jv,jf),(tv,tf)=[S_[k] for k in ('body','head','jaw','tail')]
bw,tw=follow(P,bv,bf),tailw(P,tv)
FALL=6;WY=np.linspace(MOUTH[1],-.12,FALL+1)
if STAR==2:
    for i in range(FALL+1):P.add(f'fall_{i}','root',(0,WY[i],MOUTH[2]+.010+.02*i/FALL))      # the falling water: each stands free, and is moved by where his mouth was
    P.add('splash','root',(0,.02,MOUTH[2]+.03))
grown=lambda w:np.pad(w,((0,0),(0,len(P.B)-w.shape[1])));bw,tw=grown(bw),grown(tw)
J=P.J;FG=Figure(f'w{STAR}',P.B,P.J);SM=Smith(FG,P.B);stuffs(FG.tex,seed=9,tarnish=.3,tag=FG.tag+'-');FG.tex['stone'].update(rough=.42,bump=.4);now('carved')
def chisel(V,F,size,much,seed=0,mask=None):   # as lion.py's: flat faces, each pressed toward a plane of its own
    r=np.random.default_rng(seed);c=V[r.permutation(len(V))];keep=[];T=cKDTree(c);dead=np.zeros(len(c),bool)
    for i in range(len(c)):
        if not dead[i]:keep.append(i);dead[T.query_ball_point(c[i],size)]=True
    c=c[keep];i=cKDTree(c).query(V+.03*size*np.stack([N2(V,30),N3(V,30),N1(V,30)],1))[1];N=normals(V,F);n=len(c);w=np.bincount(i,minlength=n)[:,None]+1e-9;C=np.stack([np.bincount(i,V[:,k],n) for k in range(3)],1)/w;M=n_(np.stack([np.bincount(i,N[:,k],n) for k in range(3)],1)+r.normal(size=(n,3))*w*.16)
    d=((C[i]-V)*M[i]).sum(1)[:,None]*M[i];d*=np.minimum(1,size*.26/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9));k=much*(1 if mask is None else mask[:,None]);FACE[len(FACE)]=(c,M);return V+d*k,n_(N*(1-k)+M[i]*k)
NN={};FACE={}
if STAR==1:
    bv,NN['b']=chisel(bv,bf,.135,.96,1,1-.45*smooth(-bv[:,1],-.16,-.06));hv,NN['h']=chisel(hv,hf,.056,.88,2,(1-.85*smooth(loc(hv)[:,1],.100,.120)*smooth(np.abs(loc(hv)[:,0]),.060,.075))*(1-.55*smooth(.13-np.linalg.norm((np.abs(hv)-np.abs(_o([.060,.056,.150])))*[1,1,1],axis=1),0,.06)));jv,NN['j']=chisel(jv,jf,.036,.65,3);tv,NN['t']=chisel(tv,tf,.075,.9,4)
# ------------------------------------------------------------------ his spots: rings along the back and sides, solid on the head, legs and belly
ALL=np.vstack([bv,tv,hv,jv]);AF=np.vstack([bf,tf+len(bv),hf+len(bv)+len(tv),jf+len(bv)+len(tv)+len(hv)])
def spots(p):      # how dark, 0 to 1, and how far inside a ring (its warm middle)
    p=np.asarray(p,float)
    if not hasattr(spots,'T'):
        big=lambda q:smooth(q[:,1],.58,.72)*(1-smooth(q[:,2],.30,.46))*smooth(q[:,2],-.95,-.80);b=big(ALL);A=scatter(ALL,AF,np.where(b>.5,1,0.),.094,3)[0];B_=scatter(ALL,AF,np.where((b<=.5)&(np.linalg.norm(ALL-_o([0,0,.10]),axis=1)>.34),1,0.),.060,4)[0];C=scatter(ALL,AF,np.where(np.linalg.norm(ALL-_o([0,0,.10]),axis=1)<=.36,1,0.),.0285,5)[0]
        S=np.vstack([A,B_,C]);r=np.random.default_rng(8);spots.T=cKDTree(S);spots.R=np.r_[np.full(len(A),.0415),np.full(len(B_),.0205),np.full(len(C),.0092)]*r.uniform(.86,1.12,len(S));spots.K=np.r_[np.ones(len(A)),np.zeros(len(B_)+len(C))];spots.P=r.uniform(0,6.28,len(S));spots.S=S
    w=p+.010*np.stack([N2(p,15),N3(p,15),N1(p,15)],-1);d,i=spots.T.query(w,workers=4);R=spots.R[i];v=w-spots.S[i];a=np.arctan2(v[:,1],v[:,2]+.6*v[:,0]);e=.004
    solid=1-smooth(d,R-e,R+e*.6);gap=smooth(np.cos(a*3+spots.P[i])+.5*np.cos(a*2+2*spots.P[i]),-1.05,-.55);ring=(1-smooth(np.abs(d-R*.74),R*.235,R*.235+e))*gap;k=spots.K[i];inn=k*(1-smooth(d,R*.55,R*.9));return np.where(k>0,ring,solid),inn
ROSE,CREAM,RUST=np.array([.745,.485,.415]),np.array([.900,.765,.665]),np.array([.50,.215,.165])
def pink(p):      # the pink and white stone of the palace
    p=np.asarray(p,float);a=N1(p,2.6)+.45*N2(p,7);w=smooth(a,-.55,.95)[...,None];c=ROSE*(1+.07*N3(p,24)[...,None])*(1-w*.85)+CREAM*w*.85;v=np.abs(N1(p+2.,3.6)+.4*N2(p,9)+.10*N3(p,30));c=c*(1-.55*(1-smooth(v,.015,.09))[...,None])+RUST*.55*(1-smooth(v,.015,.09))[...,None];return c
def marble(p):p=np.asarray(p,float);c=np.array([.850,.690,.535])*(1+.05*N2(p,6)[...,None]+.03*N3(p,26)[...,None]);v=np.abs(N1(p+4.,3.2)+.5*N2(p,8));return c*(1-.24*(1-smooth(v,.01,.10))[...,None])
def flow(p):      # clear water in a few broad, twisting currents that follow his limbs: white crests, how light the body of it is, and the height of the surface
    p=np.asarray(p,float);leg=1-smooth(p[...,1],.46,.74);q=p*[1,1.,1]+.105*np.stack([N1(p,4.),N2(p,4.),N3(p,4.)],-1)+.030*np.stack([N2(p,11.),N3(p,11.),N1(p,11.)],-1);d=np.array([0,.50,.866])
    B=q-.62*(q@d)[...,None]*d;L=q*[1.05,.36,1.05];q=B*(1-leg[...,None])+L*leg[...,None]
    a,b,c=N1(q,8.6),N2(q+3.,15.),N3(q+1.,6.);w=.27+.20*np.clip(N2(p+5.,5.),-1,1.6);e1=smooth(N3(p+2.,5.),-1.2,.4);e2=smooth(N1(p+7.,6.)+.3*c,-.4,.8);w=np.maximum(w,.06)
    crest=np.exp(-(a/w)**2)*(.30+.70*e1);thin=np.exp(-(b/.15)**2)*e2;return np.clip(crest+.40*thin,0,1),np.clip(smooth(c+.55*a+.25*b,-1.25,1.35),0,1)**1.25,np.tanh(a*.9),np.tanh(b)
def wet(p):      # 1 where he is water: before the shoulder line, and his tail
    p=np.asarray(p,float);u=p[...,2]-.06+.28*(.80-p[...,1])*smooth(p[...,2],-.2,.1)+.075*N1(p,4)+.040*N2(p,11);t=-(p[...,2]+.90)+.03*N2(p,12)+.05*N1(p,6);return np.maximum(smooth(u,-.022,.022),smooth(t,-.02,.02))
def scroll(p):      # leaves and tendrils cut into his hind legs: height
    z,y=p[:,2],p[:,1];h=np.zeros(len(p))
    for cz,cy,r,t in ((-.56,.80,.120,1),(-.50,.60,.085,-1),(-.70,.66,.070,-1),(-.62,.44,.060,1),(-.72,.30,.040,-1)):
        a=np.arctan2(y-cy,(z-cz)*t);d=np.hypot(y-cy,z-cz);s=(d/r*2.0-a/(2*np.pi))%1;g=np.exp(-((s-.5)/.20)**2)*smooth(r*1.06-d,0,.012);lf=np.maximum(0,np.sin(a*3+cz*30))**2;rim=np.where(d>r*.98,np.clip(1.5*lf*np.exp(-((d-r*1.16)/(.17*r))**2),0,1),0);h=np.maximum(h,np.maximum(g,.8*rim))
    for S_ in ([(-.40,.88),(-.45,.74),(-.60,.68),(-.70,.56),(-.62,.52),(-.55,.50)],[(-.70,.92),(-.72,.78),(-.64,.72)],[(-.55,.50),(-.68,.40),(-.70,.34),(-.76,.24)]):
        c=bez([(0,b,a) for a,b in S_],40)[:,1:];d,i=cKDTree(c).query(np.c_[y,z]);h=np.maximum(h,np.exp(-(d/.011)**2));s=i/39*9;h=np.maximum(h,.85*np.exp(-((d-.026)/.012)**2)*np.maximum(0,np.sin(s*np.pi))**1.5)      # the stem, and leaves along it
    return h*smooth(np.abs(p[:,0]),.06,.12)*smooth(p[:,1],.20,.28)
def paint(parts,name,n,size,bumps):
    V=np.vstack([v for v,f,w,q in parts]);k=np.r_[0,np.cumsum([len(v) for v,f,w,q in parts])];F=np.vstack([f+a for (v,f,w,q),a in zip(parts,k)]);W=np.vstack([w for v,f,w,q in parts]);N=normals(V,F) if parts[0][3] is None else np.vstack([q for v,f,w,q in parts]);m,i,uv=unwrap(V,F,n);Q,ok=spread(raster(uv,i,np.c_[V[m],N[m]].astype('f4'),n));p=Q[...,:3].reshape(-1,3).astype(float);nr=n_(Q[...,3:6].reshape(-1,3));y=p[:,1];e=None;rg=None
    q=loc(p);X,Y,Z=np.abs(q[:,0]),q[:,1],q[:,2];hd=name=='head';under=smooth(-nr[:,1],-.15,.65)[:,None];back=smooth(nr[:,1],.1,.95)[:,None]
    inm=(smooth(.044-X,0,.010)*(Z>.0)*(Z<.262)*np.where(nr[:,1]<-.2,(Y>-.09)*(Y<-.020),0)+smooth(.040-X,0,.010)*(Z>.0)*(Z<.220)*(nr[:,1]>.1)*(Y<-.060)) if hd else np.zeros(len(p))      # the inside of his mouth
    if STAR==1:
        c=pink(p);h=.0004*N3(p,48)-.0008*smooth(N2(p,22)-1.0,0,.9);g=np.sin((p[:,1]*.7+p[:,2]*.7+.03*N1(p,8))*430+3*N2(p,7));h+=.0006*g*smooth(N1(p,5),.2,.8);fc_=n_(nr);c=c*(1+.16*np.clip(nr[:,1],-.9,1)+.10*fc_[:,2]+.06*np.sin(fc_@np.array([9.,7.,11.])))[:,None];bmp=1.;rf=.92
        for F_,(cc,MM) in FACE.items():      # each cut of the chisel: a tone of its own, and a pale worn edge where two meet
            if (F_ in (1,2))!=hd or (hd and len(FACE)>2 and F_==2):continue
            sz={0:.135,1:.056,3:.075}[F_];w=p+.03*sz*np.stack([N2(p,30),N3(p,30),N1(p,30)],1);dd,ii=cKDTree(cc).query(w,k=2,workers=4);on_=(dd[:,0]<sz*1.3)
            if not hd:on_&=(p[:,2]<-.86)==(F_==3)
            rg_=np.random.default_rng(F_).uniform(.93,1.08,len(cc));ed=1-smooth(dd[:,1]-dd[:,0],.0,.012 if not hd else .006);g_=(rg_*(1+.16*MM[:,1]))[ii[:,0]];c=np.where(on_[:,None],c*g_[:,None]*(1-.0*ed[:,None])+np.array([.95,.80,.70])*.12*ed[:,None],c);h=h-np.where(on_,.0012*ed,0)
        if hd:c=c*(1-.55*np.clip(inm,0,1))[:,None]
    elif STAR==2:
        s,inn=spots(p);c=pink(p)*.42+(np.array([.630,.355,.295])*(1+.06*N1(p,3)[:,None]))*.58;fr=smooth(p[:,2]*.9-.6*(y-.80),.30,.60)[:,None]*(1-smooth(y,1.0,1.16))[:,None];c=c*(1-np.maximum(under*.75,fr*.72))+CREAM*np.maximum(under*.75,fr*.72);c=c*(1-.10*back);c=c*(1-.62*inn[:,None])+np.array([.47,.185,.125])*.62*inn[:,None]
        fur=N3(p*[1.,.6,.15],92)*smooth(y,.5,.7)+N3(p*[1.,.15,1.],96)*(1-smooth(y,.5,.7));c=c*(1+.05*fur[:,None]);h=.0008*fur+.0004*N2(p,130)-.0006*s
        if hd:
            s=s*smooth(np.hypot((X-.0545)*1.0,(Y-.063)*1.4),.030,.040)*(1-smooth(Z,.195,.225)*smooth(.06-Y,0,.02));fc=np.maximum(smooth(np.maximum(Z-.10,0)*3-np.abs(Y+.03)*4,-.05,.20),smooth(-.05-Y,0,.03))[:,None]*.75;c=c*(1-fc)+CREAM*fc
        tl=smooth(-p[:,2],1.02,1.12)*(np.sin(np.linalg.norm(p-np.array([0,.45,-1.35]),axis=1)*42)>.0)*0;c=c*(1-.93*s[:,None])+np.array([.085,.050,.045])*.93*s[:,None];bmp=.8;rf=.50
    else:
        k=wet(p)[:,None];s,inn=spots(p);b,deep,a_,b_=flow(p)      # clear water, its own light and shade painted in: the courts' lamps turn anything wet to metal, so none of this is lit by them
        sh=np.clip(.84+.24*nr[:,1]+.12*nr[:,2],.55,1.10)[:,None];w=np.array([.325,.425,.455])*(1-deep[:,None])+np.array([.655,.755,.785])*deep[:,None];tn=smooth(N2(p*[1,.6,1],3.4)+.35*N1(p,9)+(.55 if hd else .15),.0,1.3)[:,None]*(.62 if hd else .42);w=w*(1-tn)+np.array([.860,.670,.520])*(.74+.32*deep[:,None])*tn      # the warm stone behind, seen through it
        w=w*(1-(.60 if hd else .24)*s[:,None])+np.array([.260,.225,.215])*(.60 if hd else .24)*s[:,None];w=w*sh;lin=np.exp(-(a_/.13)**2)*smooth(b,.25,.8)+.55*np.exp(-(b_/.11)**2)*smooth(b,.12,.5);lin=np.clip(lin,0,1)[:,None]*(.55 if hd else .75);w=w*(1-lin)+np.array([.97,.995,.99])*(.72+.28*sh)*lin
        c=marble(p);c=c*(1-.60*s[:,None]*.75)+np.array([.33,.20,.13])*.45*s[:,None];sc=scroll(p) if name=='body' else np.zeros(len(p));c=c*(1-.40*(1-sc[:,None])*(smooth(-p[:,2],.36,.46)*smooth(y,.22,.30)*(np.abs(p[:,0])>.07))[:,None]);c=c*(1+.10*sc[:,None]);edge=np.exp(-((k-.5)/.22)**2);c=c*(1-k)+w*k;c=c*(1-.5*edge)+np.array([.93,.97,.94])*.5*edge
        h=(1-k[:,0])*(.0110*sc+.0007*N3(p,60)-.0006*s)+k[:,0]*(.0052*a_+.0018*b_+.0030*b);bmp=1.;rf=.5
        if hd:st=smooth(.55*N1(p,5.)+.4*N2(p,11)+3.2*(np.abs(Y-.055)<.06)*0+(.5-6*np.hypot(X-.0,(Y-.01)))*smooth(Z,.14,.22),.45,1.0)[:,None]*.45;c=c*(1-st)+(marble(p)*np.array([1.,.88,.78])*(1-.8*s[:,None])+np.array([.10,.06,.05])*.8*s[:,None])*st
        rf=.62
    if hd and STAR==1:
        re=np.linalg.norm(np.c_[(X-.060)*.82,Y-.0565,(Z-.149)*.7],axis=1);ey=(1-smooth(re,.0200,.0265))*(Z>.09);tear=np.exp(-((X-.030-.40*(Y-.006))/.0046)**2)*smooth(Y,.004,.024)*smooth(.062-Y,0,.01)*(Z>.14);ns=smooth(1-np.linalg.norm(np.c_[X/.036,(Y-.021)/.023,(Z-.315)/.050],axis=1),-.05,.12);lip=np.exp(-((Y+.066)/.0085)**2)*(Z>.10)*(X>.038)
        wh=np.exp(-((((Y+.026+.012*np.sin(X*60))*105)%1-.5)/.17)**2)*np.exp(-((((X+Z)*88)%1-.5)/.20)**2)*(X>.024)*(X<.076)*(Y<-.018)*(Y>-.054)*(Z>.19)
        a={1:.30,2:.9,3:.75}[STAR];dk=np.clip(a*(.92*ey+.40*tear+.80*lip+.8*wh)+{1:.15,2:.0,3:.7}[STAR]*ns,0,.95)[:,None];c=c*(1-dk)+np.array([.075,.045,.042])*dk
        if STAR==2:c=c*(1-.9*ns[:,None])+np.array([.62,.29,.25])*.9*ns[:,None]
        if STAR>1:g=np.clip(inm,0,1)[:,None];c=c*(1-g)+np.array([.36,.105,.095])*(.8+.25*np.sin(Z*260)[:,None])*g
    if hd and STAR>1:
        M=FI.marks(q,nr);INK=np.array([.055,.036,.036]);dark=lambda c,m,a,k=INK:c*(1-a*m[:,None])+k*a*m[:,None]
        c=dark(c,M['fold'],.55 if STAR==2 else .42);br_=smooth(Y-.066-.10*(X-.02),0,.010)*(1-smooth(Y,.098,.108))*(X>.022)*(X<.075)*(Z>.12);c=dark(c,br_,.30);c=dark(c,M['tear'],.85 if STAR==2 else .55);c=dark(c,M['dots'],.85);c=dark(c,M['nose'],1.,np.array([.16,.070,.065]) if STAR==2 else np.array([.10,.065,.060]));c=dark(c,M['split'],.8);c=dark(c,M['lip'],.95,np.array([.050,.028,.030]));c=dark(c,M['eye'],.95)
        g=M['mouth'][:,None];rid=np.sin(np.where(M['low'],X*0+Z,Z)*330)*(nr[:,1]<0);c=c*(1-g)+np.array([.40,.095,.090])*(.80+.22*rid[:,None])*(1-.6*smooth(.17-Z,0,.10))[:,None]*g
        if e is not None:m_=1-np.max([M[k_] for k_ in ('fold','mouth','lip','eye','nose','tear')],axis=0)*.95;e=e*m_[:,None]
    nm=height_normal(h.reshape(n,n),Q[...,:3],bmp);cv=nd.gaussian_filter(h.reshape(n,n),6)-h.reshape(n,n);c=c.reshape(n,n,3)*(1-np.clip(cv*{1:34,2:30,3:40}[STAR],-.12,.38))[...,None];f=f'{FG.tag}-{name}';save(np.clip(c,0,1),f+'-c.png');save(nm,f+'-n.png');t=dict(c=f+'-c.png',n=f+'-n.png',rough=rf,metal=0,size=size,bumps=bumps,q=88)
    if e is not None:save(nd.gaussian_filter(np.clip(e,0,1).reshape(n,n,3),(1,1,0)),f+'-e.png');save(rg.reshape(n,n,3),f+'-s.png');t.update(e=f+'-e.png',s=f+'-s.png')
    FG.tex[name]=t
    if STAR==3:      # the same picture on two skins: the marble takes the light of the court, the water carries its own
        kv=wet(V)>.5;ww=kv[F].all(1);FG.tex[name+'water']=dict(c=t['c'],q=88,size=size,rough=1.,metal=0,unlit=1)
        for key,on in (('silk|'+name+'water',ww),('hide|'+name,~ww)):
            if on.any():FG.put(key,V[m],i[on],uv,W[m],np.ones(3),N[m])
    else:FG.put('hide|'+name,V[m],i,uv,W[m],np.ones(3),N[m])
    now('painted '+name)
one=lambda b,v:FG.bone(b,len(v))
paint([(bv,bf,bw,NN.get('b')),(tv,tf,tw,NN.get('t'))],'body',2048,1024,768);paint([(hv,hf,one('head',hv),NN.get('h')),(jv,jf,one('jaw',jv),NN.get('j'))],'head',1024,768 if STAR>1 else 640,512)
ST='hide|stone';ec,er=eyes()
FG.tex['eye']=dict(rough=.10,metal=0,**({} if STAR==1 else dict(glow=[.10,.085,.03] if STAR==2 else [.42,.50,.34])))
for c in ec:
    b,bq=boss(er,360,1.);z=(b/er)@n_(np.array([np.sign(c[0])*.30,.0,1.]));T_1=(G_(196,132,110),G_(176,110,90),G_(150,90,74)) if STAR==1 else (G_(14,10,8),G_(206,170,74) if STAR==2 else G_(196,216,170),G_(92,58,34));FG.put('silk|eye' if STAR>1 else ST,b+c,bq,None,'head',np.where((z>.955)[:,None],T_1[0],np.where((z>.66)[:,None],T_1[1],T_1[2])))
TC={1:G_(226,186,160),2:G_(244,232,206),3:G_(248,238,214)}[STAR]
for a,b,r,n in teeth():X,F,U,N=tube(bez([a,(a*.45+b*.55)+[0,0,.006],b],7),r*np.array([1.05,1,.90,.74,.52,.28,.04]),8);FG.put(ST,X,F,U,n,TC*(.80+.25*U[:,1:2]),N)
X,F,U,N=tube(bez(tongue(),9),HK*np.array([.026,.031,.032,.032,.031,.029,.024,.016,.005]),10,flat=.36 if STAR==1 else .28,u0=np.array([1.,0,0]));FG.put(ST,X,F,U,'jaw',{1:G_(196,120,100),2:G_(190,84,82),3:G_(190,104,92)}[STAR],N)
for S,m in (('L',1),('R',-1)):
    for leg,x,z,s_ in (('fore',.175,.455,1.34),('hind',.165,-.625,1.18)):
        for i,o in enumerate((-.051,-.018,.018,.051)):a=np.array([m*(x+o*1.05*s_),.040,z+(.062-.016*abs(i-1.5)+.040)*s_]);X,F,U,N=tube(bez([a,a+[0,.008,.026],a+[0,-.028,.036]],6),np.array([.0125,.0120,.0100,.007,.004,.0008])*s_,7);FG.put(ST,X,F,U,f'{leg}_{S}_4',{1:G_(196,142,120),2:G_(70,48,42),3:G_(226,214,190)}[STAR],N)
BS=Surface(bv,bf,bw)
# ------------------------------------------------------------------ water
def ripples(n=512):      # rings going out from where it lands, as a colour and a height
    y,x=np.mgrid[0:n,0:n]/(n-1)*2-1;P_=np.stack([x,y,0*x],-1).reshape(-1,3);r=np.hypot(x,y);t=np.arctan2(y,x);w=.05*N1(P_,2.5).reshape(n,n)+.02*N2(P_,6).reshape(n,n);return r,t,w,P_
if STAR==2:
    n=256;yy,xx=np.mgrid[0:n,0:n]/n;r=np.random.default_rng(5);h=sum(np.sin(2*np.pi*(f*xx+a*np.sin(2*np.pi*yy)*.2+b))/f**.4 for f,a,b in [(int(r.integers(2,12)),r.integers(1,3),r.random()) for _ in range(12)]);h/=h.std();b=np.clip(smooth(h,.1,1.7),0,1);save(np.stack([.56+.44*b,.70+.30*b,.73+.27*b],-1),FG.tag+'-water-c.png');gx=(np.roll(h,-1,1)-np.roll(h,1,1))*1.1;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*1.1;save(n_(np.stack([-gx,gy,np.ones_like(h)],-1))*.5+.5,FG.tag+'-water-n.png');save(np.stack([.10+.26*b,.16+.34*b,.18+.34*b],-1),FG.tag+'-water-e.png')
    FG.tex['water']=dict(c=FG.tag+'-water-c.png',n=FG.tag+'-water-n.png',e=FG.tag+'-water-e.png',rough=.08,metal=0,size=256,bumps=256)
    WF=lambda ys:np.stack([np.clip(1-np.abs((WY[0]-ys)/(WY[0]-WY[-1])*FALL-i),0,1)@np.eye(1) if False else np.clip(1-np.abs(np.clip((WY[0]-ys)/(WY[0]-WY[-1])*FALL,0,FALL)-i),0,1) for i in range(FALL+1)],1)
    for j,(ox,oz,r0,r1,y0) in enumerate(((0,0,.030,.021,.0),(.024,-.004,.013,.008,.012),(-.022,.004,.014,.007,.012),(.010,.020,.009,.006,.02),(-.030,-.014,.006,.004,.10),(.036,.010,.005,.004,.22))):
        ys=np.linspace(MOUTH[1]+.004-y0,-.10,24);v=np.linspace(0,1,24);C=np.c_[MOUTH[0]+ox*(1-.45*v)+.004*np.sin(v*17+j),ys,MOUTH[2]+.010+oz*(1-.3*v)+.020*v+.004*np.cos(v*14+j*2)];R=(r0+(r1-r0)*v)*(1+.16*np.sin(v*31+j*2)+.10*np.sin(v*53+j))
        X,F,U,N=tube(C,R,12,lambda v_,a:.16*np.sin(3*a+v_*9+j)+.08*np.sin(5*a-v_*13),1.,u0=np.array([1.,0,0]));w=np.zeros((len(X),len(P.B)));wf=WF(X[:,1])
        for i in range(FALL+1):w[:,P.B.index(f'fall_{i}')]=wf[:,i]
        FG.put('silk|water',X,F,U*[2,2.4],w,np.ones(3),N)
    # the bit of the stream inside his mouth
    a=FI.put([0,-.034,.15],1);X,F,U,N=tube(bez([a,FI.put([0,-.030,.225],1),MOUTH+[0,.012,.004],MOUTH+[0,-.03,.012]],9),np.array([.020,.028,.032,.034,.034,.033,.031,.029,.024]),12,lambda v_,a:.12*np.sin(3*a+v_*6),.62,u0=np.array([1.,0,0]));FG.put('silk|water',X,F,U*[2,1.],'jaw',np.ones(3),N)
    c0=np.array([0,.006,MOUTH[2]+.03]);nr,na=13,49;X=[];
    for i in range(nr):
        for j in range(na):q=i/(nr-1);a=j/(na-1)*2*np.pi;rr=.27*q*(1+.10*np.sin(3*a+1)+.07*np.sin(5*a)+.04*np.sin(9*a+2));X.append(c0+[np.sin(a)*rr,.010+.012*np.cos(q*17)*(1-q)-.016*q**6,np.cos(a)*rr*.85])
    X=np.array(X);F=np.array([f for i in range(nr-1) for j in range(na-1) for a in [i*na+j] for f in ((a,a+na,a+1),(a+1,a+na,a+na+1))]);U=np.array([[j/(na-1)*3,i/(nr-1)*.5] for i in range(nr) for j in range(na)]);N=normals(X,F)
    if N[:,1].mean()<0:F=F[:,::-1];N=-N
    FG.put('silk|water',X,F,U,'splash',np.array([.78,.88,.90]),N);g=np.random.default_rng(4)
    for i in range(16):a=i/16*2*np.pi+g.uniform(-.2,.2);rr=g.uniform(.035,.085);b_=c0+[np.sin(a)*rr,.01,np.cos(a)*rr];o=np.array([np.sin(a),0,np.cos(a)]);hh=g.uniform(.03,.085);X,F,U,N=tube(bez([b_,b_+o*.012+[0,hh*.7,0],b_+o*.045+[0,hh,0]],6),np.array([.012,.009,.006,.005,.008,.002]),6);FG.put('silk|water',X,F,U,'splash',np.ones(3),N)
if STAR==3:
    # ---------------- the pool: a low marble kerb, and rings on the water round each paw
    cx,cz,rx,rz=0,-.075,.60,.86;n=768;yy,xx=np.mgrid[0:n,0:n]/(n-1)*2-1;PX=np.stack([xx*rx*1.0,0*xx,yy*rz],-1).reshape(-1,3);w=(.05*N1(PX,2.2)+.022*N2(PX,5.5)).reshape(n,n);h=np.zeros((n,n))
    for fx,fz,a in ((.175,.53,1.),(-.175,.53,1.),(.165,-.50,.8),(-.165,-.50,.8)):d=np.hypot(xx*rx-fx,yy*rz-fz)+w*.35;h+=a*np.sin(d*88)*np.exp(-d*6.5)*smooth(d,.03,.09)
    h+=.35*np.sin((yy*rz*1.2+w*2.4)*26)*.35;b=smooth(h,.02,.62);dp=smooth(np.hypot(xx,yy)+w,.2,1.);c=np.array([.055,.200,.250])*(1-dp[...,None]*.5)+np.array([.12,.33,.38])*dp[...,None]*.5;c=c*(1-.6*b[...,None])+np.array([.66,.90,.94])*.6*b[...,None];save(c,FG.tag+'-pool-c.png');gx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.4;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*2.4;save(n_(np.stack([-gx,-gy,np.ones_like(h)],-1))*.5+.5,FG.tag+'-pool-n.png');save(np.stack([.01+b*.20,.05+b*.38,.07+b*.42],-1),FG.tag+'-pool-e.png');FG.tex['pool']=dict(c=FG.tag+'-pool-c.png',unlit=1,rough=.40,metal=0,size=512,bumps=512)
    nr,na=6,73;X=np.array([[cx+np.sin(a)*rx*q,.026,cz+np.cos(a)*rz*q] for q in np.linspace(0,1,nr) for a in np.linspace(0,2*np.pi,na)]);F=np.array([f for i in range(nr-1) for j in range(na-1) for a in [i*na+j] for f in ((a,a+na,a+1),(a+1,a+na,a+na+1))]);U=np.c_[(X[:,0]-cx)/rx*.5+.5,(X[:,2]-cz)/rz*.5+.5];N=np.tile([0,1.,0],(len(X),1));FG.put('hide|pool',X,F,U,'root',np.ones(3),N)
    a=np.linspace(0,2*np.pi,97);C=np.c_[cx+np.sin(a)*(rx+.022),np.full(97,.020),cz+np.cos(a)*(rz+.022)];X,F,U,N=tube(C,np.full(97,.034),10,lambda v,a:.12*np.cos(4*a),1.,u0=np.array([0,1.,0]));FG.put(ST,X,F,U*[1,26],'root',marble(X)*(.86+.10*(np.sin(U[:,1:2]*2*np.pi*32)>-.92)),N)
    # ---------------- the frieze off the palace wall, laid across his back: a cornice, a procession, a band of flowers
    from PIL import Image as I_,ImageDraw as D_,ImageFilter as Fl
    Wd,Hd=2048,512;im=I_.new('L',(Wd,Hd),60);d=D_.Draw(im);g=np.random.default_rng(12)
    for y0,y1,v in ((0,26,190),(34,58,150),(430,452,160),(500,512,190)):d.rectangle([0,y0,Wd,y1],fill=v)
    for x in range(0,Wd,64):d.rectangle([x+8,62,x+40,84],fill=175)      # dentils
    for x in range(0,Wd,64):
        for k in range(8):a=k*np.pi/4;d.ellipse([x+32+15*np.cos(a)-7,476+15*np.sin(a)-7,x+32+15*np.cos(a)+7,476+15*np.sin(a)+7],fill=180)
        d.ellipse([x+25,469,x+39,483],fill=215)
    def man(x,s=1.,arm=0,f=1):
        P_=lambda a,b:(x+f*a*s,424-b*s);d.polygon([P_(-34,0),P_(34,0),P_(24,150),P_(-24,150)],fill=165)
        for k in (-20,-6,10,24):d.line([P_(k,4),P_(k*.6,146)],fill=120,width=5)
        d.polygon([P_(-32,140),P_(32,140),P_(38,232),P_(-38,232)],fill=190);d.ellipse([*P_(-27*f,312)[:1],424-312*s,x+27*s,424-250*s],fill=215) if f>0 else d.ellipse([x-27*s,424-312*s,x+27*s,424-250*s],fill=215);d.pieslice([x-32*s,424-326*s,x+32*s,424-262*s],180,360,fill=150)
        if arm==0:d.line([P_(30,214),P_(62,180),P_(84,222)],fill=205,width=int(20*s))
        elif arm==1:d.line([P_(30,214),P_(60,250),P_(70,300)],fill=205,width=int(20*s));d.ellipse([x+f*70*s-16,424-330*s,x+f*70*s+16,424-296*s],fill=215)
        else:d.line([P_(30,214),P_(48,150),P_(40,100)],fill=205,width=int(20*s))
        d.line([P_(-30,214),P_(-50,150),P_(-36,104)],fill=185,width=int(18*s));d.rectangle([x-34*s,418,x+34*s,430],fill=170)
    def goat(x,f=1):
        P_=lambda a,b:(x+f*a,424-b);d.ellipse([x-76,424-190,x+70,424-100],fill=195);[d.line([P_(k,130),P_(k+6,0)],fill=180,width=20) for k in (-56,-34,38,56)];d.line([P_(56,160),P_(90,228)],fill=200,width=40);d.ellipse([x+f*104-34,424-258,x+f*104+34,424-212],fill=215);d.arc([x+f*70-44,424-330,x+f*70+44,424-236],180,350,fill=215,width=13)
    x=70
    for i,k in enumerate('mmgmmpmmgmmmpmg'):
        if x>Wd-90:break
        if k=='m':man(x,g.uniform(.92,1.02),i%3,1 if i%5 else -1);x+=118
        elif k=='g':goat(x+50,1);x+=230
        else:d.rectangle([x-18,92,x+18,424],fill=200);d.rectangle([x-32,92,x+32,116],fill=225);d.rectangle([x-32,402,x+32,424],fill=225);x+=92
    hh=np.asarray(im.filter(Fl.GaussianBlur(3.2))).astype(float)/255;hh=.75*hh+.25*np.asarray(im.filter(Fl.GaussianBlur(9))).astype(float)/255;pz=np.stack(np.broadcast_arrays(np.linspace(0,3,Wd)[None],np.linspace(0,.75,Hd)[:,None],0.),-1).reshape(-1,3);hh=hh+.018*N2(pz,14).reshape(Hd,Wd);sh=nd.gaussian_filter(hh,14)-hh;c=marble(pz).reshape(Hd,Wd,3)*(np.clip(.16+1.50*(hh-.24)-1.9*np.clip(sh,-.1,.5),.40,1.20))[...,None];save(np.clip(c,0,1),FG.tag+'-frieze-c.png');gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))*17;gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))*17;save(n_(np.stack([-gx,gy,np.ones_like(hh)],-1))*.5+.5,FG.tag+'-frieze-n.png');FG.tex['frieze']=dict(c=FG.tag+'-frieze-c.png',n=FG.tag+'-frieze-n.png',rough=.66,metal=0,size=1024,bumps=1024)
    lo=lambda q:.745+.05*smooth(-q[:,2],.1,.6);f_=lambda q:np.minimum(np.minimum(q[:,1]-lo(q),.045-q[:,2]+.02*np.sin(q[:,1]*40)),q[:,2]+.700)
    Q=BS.part((bv[:,1]>.66)&(bv[:,2]<.12)&(bv[:,2]>-.78)).finer(1,.4);Q=Q.cut(f_(Q.V));up=np.array([0,1.,0]);P0=Q.V+Q.N*.022;N=normals(P0,Q.F)
    top=1.0+.0*P0[:,1];ag=np.abs(P0[:,0]);ytop=P0[:,1].max();arc=np.where(P0[:,1]>.97,.97+np.maximum(0,.20-ag)*.9,P0[:,1]);v_=np.clip((arc-lo(P0))/(1.13-.76),0,1)
    FG.put('hide|frieze',P0,Q.F,np.c_[np.where(P0[:,0]>0,-P0[:,2],P0[:,2])*1.0/1.45+.5,1-v_],Q.W,np.ones(3),N)
    for L in Q.loops:SM.bead(P0[L]-N[L]*.010,.0170,ST,G_(222,184,146),Q.W[L])
    for t_ in (.0,):
        q=Q.V;row=[]
        for z in np.linspace(.035,-.69,40):
            h_=BS.tree().ray_cast((0,1.6,z),(0,-1,0),2.);row.append(np.array(h_[0])+[0,.030,0])
        row=np.array(row);W=BS.W[cKDTree(bv).query(row)[1]];X,F,U,N=tube(row,np.full(40,.020),8);FG.put(ST,X,F,U*[1,14],BS.W[cKDTree(bv).query(X)[1]],G_(226,188,150)*(.80+.25*(np.sin(U[:,1:2]*2*np.pi*24)>0)),N)
now('dressed')
def settle(n=16,far=.20):
    al=[(k,q) for k,l in FG.p.items() for q in l if k not in ('silk|water','hide|pool')];tr=bvh(np.vstack([q[0] for k,q in al]),np.vstack([q[1]+o for (k,q),o in zip(al,np.r_[0,np.cumsum([len(q[0]) for k,q in al])[:-1]])]))
    for k,l in FG.p.items():
        if k in ('silk|water','silk|eye'):continue
        for i,(X,F,N,U,W,C) in enumerate(l):a=ambient(X,N,F,[tr],n,far);lo=.50 if k.endswith('water') else .36;l[i]=(X,F,N,U,W,np.asarray(C)*(lo+(1-lo)*np.clip(a*1.25,0,1))[:,None]**np.array([1.,1.05,1.05]))
if not os.environ.get('QUICK'):settle()
TALL.fit(FG);FG.out();json.dump(dict(up=P.UP,order=P.B),open(FG.tag+'-bones.json','w'));now('done')
