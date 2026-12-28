# The Ziz, the bird of the Talmud whose ankles stand in the sea while its head reaches the sky (Bava Batra 73b): python ziz.py STAR
# One star: travellers think it is a heron in shallow water. Two: it has just broken its egg. Three: legs like towers, ships at its feet, day under one wing and night under the other.
import bpy,sys,os,time;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from bird import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True)
from ziz_shape import spec,SHIPS
S=spec(STAR);bird=Bird(S);J=bird.J;B=bird.B;HS=S['head']
bird.add('crest_1','head',bird.H((0,.055,-.075)));bird.add('crest_2','crest_1',bird.H((0,.030,-.20)))
if STAR==1:bird.add('pool','root',(0,0,0))
if STAR==2:bird.add('egg','root',(0,0,0))
if STAR==3:
    bird.add('sea','root',(0,0,0));bird.add('foam','sea',(0,0,0));bird.add('stars','head',bird.H((0,.06,-.02)))
    for i in range(len(SHIPS)):bird.add(f'ship_{i+1}','sea',(0,.03,0))
FG=Figure(f'z{STAR}',B,J);tg=FG.tag+'-';N1,N2,N3=Noise(6),Noise(19),Noise(31)
SLATE=G_(122,130,144);PALE=G_(188,184,176);INK=G_(34,36,46);RUST=G_(150,98,66);BLUE=G_(52,100,160);SKY=G_(92,152,204);NAVY=G_(26,42,78);BRONZE=G_(164,100,56);DAY=G_(226,184,116);NIGHT=G_(24,56,128);WARM=G_(158,134,104)
feathersheet(tg+'feather',1024,23+STAR);FG.tex['feather']=dict(c=tg+'feather-c.png',n=tg+'feather-n.png',rough={1:.70,2:.66,3:.88}[STAR],metal=0,size=768 if STAR<3 else 640,bumps=512,bump=1.)
hy=J['head'][1];n1=J['neck_1']
# ------------------------------------------------------------------ how he is coloured
def coatcol(p):
    x,y,z=p[:,0],p[:,1],p[:,2];b=(1+.10*N1(p,5)+.06*N2(p,14))[:,None];up=smooth(y,n1[1]-.10,n1[1]+.12)[:,None];th=smooth(-y,-S['leg']['hip'][1]+.06,-S['leg']['knee'][1]+.02)[:,None]*smooth(z,-.22,-.05)[:,None]
    if STAR==1:c=SLATE*(1-up)+PALE*.96*up;fr=(smooth(z,.10,.24)*(1-up[:,0]))[:,None];c=c*(1-.5*fr)+PALE*.5*fr;c=c*(1-.55*th)+RUST*.55*th
    elif STAR==2:c=BLUE*(1-.45*up)+SKY*.45*up;m=smooth(N1(p*[1,.5,1],7),.2,1.3)[:,None]*.45*(1-up);c=c*(1-m)+BRONZE*m;c=c*(1-.85*th)+BRONZE*.85*th
    else:
        k=smooth(x,-.06,.24)[:,None];c=(WARM*(1-k)+G_(66,94,146)*k);c=c*(1-.40*up)+(DAY*(1-k)+G_(128,140,166)*k)*.40*up
        g=smooth(-x,.05,.22)[:,None]*.45;c=c*(1-g)+DAY*g
    if STAR<3:      # the dashes down the front of a heron's neck
        w=np.abs(np.abs(x)-.020);l=np.exp(-(w/.010)**2)*smooth(z-np.interp(y,[L_[0][1] for L_ in NK],[L_[0][2] for L_ in NK]),.015,.05)*smooth(y,n1[1]-.06,n1[1]+.04)*smooth(-y,-hy+.06,-hy+.12)*(np.sin(y*105+N1(p,9)*2)>-.25);c=c*(1-.55*l[:,None])+(INK if STAR==1 else NAVY*.8)*.55*l[:,None]
    return c*b
NK=[bird.L[n] for n in bird.L if n[:4]=='neck']
def body(p,H,I,b):c=coatcol(p)*(.62+.42*H+.10*(I-.5))[:,None]*(1+.10*np.clip(b,-2,2))[:,None];return c,.0065*H,.66+.1*(1-H),0*H
def head(q,p,H,I,b,bk):
    x,y,z=np.abs(q[:,0]),q[:,1],q[:,2];face={1:PALE*1.06,2:G_(206,214,220),3:G_(150,160,178)}[STAR];cap={1:INK,2:NAVY,3:G_(34,44,68)}[STAR];f=.74+.30*H+.06*(I-.5)
    c=coatcol(p);k=smooth(-y,.055,.10)[:,None];c=np.ones_like(p)*face*(1-k)+c*k
    s=smooth(y-.032-.10*np.clip(-z-.02,0,1)*0,-.004,.010)*smooth(-z,-.115,-.09)      # the dark stripe runs from the eye over the back of the head
    crown=smooth(y,.066,.078)*smooth(z,-.06,.0)*{1:.85,2:0.,3:.7}[STAR];s=s*(1-crown);s=np.maximum(s,smooth(-z,.040,.075)*smooth(y,.0,.03));c=c*(1-s[:,None])+cap*s[:,None]
    if STAR==2:g=smooth(y,.050,.075)[:,None]*smooth(z,-.05,.02)[:,None]*.9;c=c*(1-g)+G_(64,130,200)*g
    if STAR==3:g=smooth(y,.050,.080)[:,None]*smooth(z,-.03,.03)[:,None]*.9;c=c*(1-g)+G_(246,226,170)*g
    e=np.linalg.norm(np.c_[x-.0455,y-.028,z-.068],axis=1);dark=np.exp(-(np.maximum(e-.017,0)/.007)**2);lore=np.exp(-((y-.022)/.010)**2)*smooth(z,.070,.085);c=c*f[:,None]*(1-.62*np.maximum(dark,.75*lore))[:,None]*(1+.10*np.clip(b,-1.5,2))[:,None]
    up=smooth(y-(-.004-.16*np.clip(z-.10,0,1)),-.010,.012);tip=smooth(z,.26,.40);hi={1:G_(92,88,86),2:G_(96,96,104),3:G_(110,100,84)}[STAR];lo={1:G_(196,124,56),2:G_(206,118,50),3:G_(206,150,76)}[STAR];bc=(hi*up[:,None]+lo*(1-up[:,None]))*(1-.28*tip+.06*N1(p*[1,1,.2],60))[:,None]
    return np.where(bk[:,None],bc,c),np.where(bk,.0008*N1(p*[1,1,.15],70),.0036*H),np.where(bk,.34,.66),0*z
def foot(p,front,fr,b):bead=N1(p,75);y=p[:,1];c={1:G_(118,98,74),2:G_(128,86,56),3:WARM}[STAR]*(1-.46*smooth(fr,.72,1.)*front+.07*bead+.08*N2(p,18)+.10*np.clip(b,-2,2))[:,None];return c,.0026*np.sqrt(np.clip(1-fr**2,0,1))*front+.001*bead*(1-front),.58-.12*front,0*fr
part=dress(FG,bird,body,head,foot,claw=G_(40,34,32),iris={1:G_(214,176,72),2:G_(226,160,60),3:G_(255,196,84)}[STAR],glow=STAR==3,sizes=(1024,512,448),necks=('neck_4','head'),faces=(11000,5600),lapse=(.045,.055,.062,.045),feet=STAR<3,tall=.72);now('dressed')
# ------------------------------------------------------------------ feathers that stand off him: long soft ones on the breast and back, as herons have
def sizes(V):
    y=V[:,1];r=np.interp(y,[S['leg']['end'][1],S['leg']['hip'][1],n1[1]-.10,n1[1]+.06,hy-.12,hy],[.060,.095,.105,.072,.052,.046]);return r*(1.25 if STAR==3 else 1.)
DAYC=lambda p,u:DAY*1.0+0*p
def shoulder(p,u):
    c=coatcol(p);t=smooth(u,.2,.75)
    if STAR==3:o=DAY*1.05 if p[0,0]<0 else NIGHT*1.25
    else:o={1:SLATE*.95,2:BLUE*.9}[STAR]
    return c*(1-t)+o*t
plumage(FG,bird,part,lambda p:coatcol(p),shoulder=shoulder,size=.80 if STAR<3 else 1.,sizes=sizes,shade=.80,skirt=.70 if STAR<3 else .78,cover=1.05,seed=8)
V,F,W,N=part
def lappets(zone,L,seed,col,ratio=.24,gap=.24,**k):      # long narrow plumes
    s=np.where(zone,L,0.);p,f,b=sow(V,F,s,gap,seed,7);m=lambda A:np.einsum('ij,ijk->ik',b,A[F[f]]);n=n_(m(N));d=np.stack([p[:,0]*.6,np.full(len(p),-1.),np.where(p[:,2]>.05,.10,-.75)],1);FG.put('hide|feather',**tips(p,n,d,np.full(len(p),L),m(W),col,ratio=ratio,cell=3,seed=seed,shade=.84,**k))
y,z=V[:,1],V[:,2];bz=np.interp(y,[a[0][1] for a in NK],[a[0][2] for a in NK]);big=1.35 if STAR==3 else 1.
lappets((np.abs(y-(n1[1]-.02))<.075*big)&(z>n1[2]-.02),.21*big,3,lambda p:coatcol(p)*1.08,tilt=.16,bend=.05,lift=.006)
lappets((np.abs(y-(J['chest'][1]+.02))<.06*big)&(z<J['chest'][2]-.10)&(N[:,1]>0),.24*big,4,lambda p:coatcol(p)*({1:1.12,2:1.15,3:1.05}[STAR]),tilt=.10,bend=.04,lift=.010);now('plumed')
# the two long plumes behind his head
def cw(t):W=np.zeros((len(t),len(B)));h=.9*smooth(np.asarray(t),.25,.7);W[:,B.index('crest_1')]=1-h;W[:,B.index('crest_2')]=h;return W
def strand(C,w,col,mat='hide|feather',weight=cw,flat=.45,cell=3):P,F_,U,N_=lick(C,w,flat,6);tt=np.linspace(0,1,len(C));q=np.clip((U[:,1]*(len(C)-1)).round().astype(int),0,len(C)-1);FG.put(mat,P,F_,np.c_[(cell+.1+.8*np.abs(U[:,0]*2-1))/4,.25+.7*U[:,1]],weight(tt)[q] if callable(weight) else weight,col,N_)
r=np.random.default_rng(5)
for i,(x,L,dy) in enumerate(((.012,.36,.0),(-.014,.32,.012),(.03,.20,.02),(-.03,.18,.0)) if STAR<3 else ((.012,.40,.0),(-.016,.36,.012),(.034,.27,.024),(-.034,.25,.02),(.0,.30,.03))):strand(sway(bird.H((x,.055+dy,-.080)),n_(np.array([x*4,-.10+dy*6,-1.])),(0,1,0),L*HS*.78,.012,.6,11,up=(x*3,-.42+dy*4,0)),.0105*HS,{1:INK*1.1,2:NAVY*1.1,3:G_(48,60,92)}[STAR])
for i in range(9):b_=i/8;a=r.uniform(-1,1);strand(sway(bird.H((a*.022,.082-.035*b_,.02-.10*b_)),n_(np.array([a*.3,.34-.3*b_,-1.])),(0,1,0),r.uniform(.05,.09)*HS,.004,.5,6),.0085*HS,({1:PALE,2:G_(64,130,200),3:G_(240,216,156)}[STAR] if b_<.4 else {1:INK*1.2,2:NAVY*1.2,3:G_(52,64,96)}[STAR]),weight='head')
# ------------------------------------------------------------------ wings
BL={};bl=lambda name:(lambda kind:BL.setdefault(name,Blades()))
def plume(a,b,lo=.62,edge=None):
    def f(kind,c,i):
        j=np.random.default_rng(int(900+i*7+abs(c)*31)).uniform(.88,1.10)
        def g(t,x):
            k=smooth(t,.30,.95)[:,None];o=a*(1-k)+b*k
            if edge is not None:e=(smooth(np.abs(x),.35,1.)*.75+.25*smooth(t,.6,1.))[:,None]*.8;o=o*(1-e)+edge*e
            return o*((lo+(1.02-lo)*smooth(t,0,.45))*j)[:,None]
        return g
    return f
pick=lambda great,cover:(lambda kind,c,i:great(kind,c,i) if kind=='great' else cover(kind,c,i))
if STAR==1:wc=plume(SLATE*.62,INK*1.1);cv=plume(SLATE,SLATE*1.12,edge=PALE);arm=lambda p,t:SLATE*(.86+.24*t)[:,None]
if STAR==2:wc=plume(G_(44,62,104),G_(74,62,72),edge=BRONZE);cv=plume(BLUE*.86,G_(60,118,186),edge=BRONZE*1.05);arm=lambda p,t:BRONZE*(.80+.30*t)[:,None]*.6+BLUE*(.8+.3*t)[:,None]*.4
def daysheet(file,n=1024):      # feathers with the sun behind them: amber at the quill, white gold along the vane
    a=np.asarray(__import__('PIL.Image',fromlist=['x']).open(tg+'feather-c.png').convert('RGB'),float)/255;w=n//4;v,u=np.mgrid[0:n,0:w];v=(v+.5)/n;u=(u+.5)/w*2-1;au=np.abs(u);P=np.stack([u*.5,v*3,0*u],-1);nz=N1(P,3.,4);o=np.zeros((n,n,3))
    for c in range(4):
        k=np.clip(.20+.62*smooth(v+.10*nz,.05,.75)-.34*np.exp(-(u/.07)**2)*(1-.6*v)-.20*smooth(au,.80,1.)+.08*nz,0,1)[...,None];s=[G_(128,74,30),G_(206,142,66),G_(248,208,132),G_(255,240,198)];x=k*3;i=np.clip(x.astype(int),0,2);f=x-i;s=np.array(s);g=s[i[...,0]]*(1-f)+s[i[...,0]+1]*f;o[:,c*w:(c+1)*w]=g*(.42+.72*a[:,c*w:(c+1)*w])
    save(np.clip(o,0,1),file)
if STAR<3:
    for m in (1,-1):wing(bird,m,pick(wc,cv),bl('f'),th=.012,seed=5+m,covers=(.48,.29));armcoat(FG,bird,m,arm,.075,under=(SLATE if STAR==1 else BRONZE)*.7)
else:
    daysheet(tg+'day-c.png');FG.tex['day']=dict(c=tg+'day-c.png',n=tg+'feather-n.png',rough=.6,metal=0,size=640,bumps=512,bump=.8,lift=.62,q=90)
    lit=lambda kind,c,i:(lambda t,x:np.ones((len(t),3))*np.array([1,.97,.92])*np.random.default_rng(i+int(abs(c)*40)).uniform(.84,1.))
    dark=pick(plume(NIGHT*.70,G_(12,30,84),edge=G_(38,82,160)),plume(NIGHT*1.05,G_(30,70,146),edge=G_(64,118,204)))
    wing(bird,-1,lit,bl('day'),th=.012,seed=4,covers=(.50,.30));armcoat(FG,bird,-1,lambda p,t:DAY*(.86+.3*t)[:,None],.135,under=DAY*.8)
    wing(bird,1,dark,bl('f'),th=.012,seed=6,covers=(.48,.29));armcoat(FG,bird,1,lambda p,t:NIGHT*(1.0+.5*t)[:,None],.135,under=NIGHT)
tc={1:plume(SLATE*.7,SLATE*.95),2:plume(NAVY*1.1,BLUE*.8,edge=BRONZE),3:lambda k,c,i:(plume(DAY*.75,DAY) if c<0 else plume(NIGHT,NIGHT*1.3))(k,c,i)}[STAR]
tail(bird,tc,bl('f'),th=.012)
for a,b in BL.items():b.put(FG,'silk|day' if a=='day' else 'hide|feather')
now('winged')
# ------------------------------------------------------------------ what he stands in
def disc(R,rings,segs,wob,h,seed):      # a round sheet of water: ragged at the rim, y from h(x,z)
    r=np.random.default_rng(seed);a=np.linspace(0,2*np.pi,segs,endpoint=False);ed=R*(1+wob*(.6*np.sin(a*3+1)+.5*np.sin(a*5+2.2)+.35*np.sin(a*9+.4)));t=np.linspace(0,1,rings+1)[1:]**.8;P=[np.array([[0,0,0]])]
    for u in t:P.append(np.stack([np.cos(a)*ed*u,0*a,np.sin(a)*ed*u],1))
    P=np.vstack(P);e=np.r_[0,np.repeat(t,segs)];P[:,1]=h(P[:,0],P[:,2])*(1-smooth(e,.80,1.))+.004;F=[(0,1+(j+1)%segs,1+j) for j in range(segs)]
    for i in range(rings-1):
        for j in range(segs):k=(j+1)%segs;o=1+i*segs;F+=[(o+j,o+k,o+segs+j),(o+k,o+segs+k,o+segs+j)]
    F=np.array(F);n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])[:,1];F[n<0]=F[n<0][:,::-1];return P,F,np.c_[P[:,0],P[:,2]]/(2.3*R)+.5
if STAR==1:
    n=512;v,u=np.mgrid[0:n,0:n]/n*2-1;P=np.stack([u,v,0*u],-1);d=np.minimum(np.hypot(u-.36,v-.03),np.hypot(u+.36,v-.03));rip=np.sin(d*46)*np.exp(-d*2.6);wv=N1(P*[1,2.6,1],3.5,4);c=G_(34,48,58)*(1+.25*wv)[...,None];g=smooth(N2(P*[.8,3.2,1],2.6,4)+.5*rip,.55,1.5)[...,None];c=c*(1-g*.62)+G_(226,170,104)*g*.62;s=smooth(rip,.45,.95)[...,None]*.5;c=c*(1-s)+G_(170,190,204)*s;h=.010*rip+.004*wv
    save(np.clip(c,0,1),tg+'pool-c.png');X=np.stack([u*.46,0*u,v*.46],-1);save(height_normal(h,X,1.),tg+'pool-n.png');FG.tex['pool']=dict(c=tg+'pool-c.png',n=tg+'pool-n.png',rough=.34,metal=0,size=512,bumps=384,bump=.7,lift=.16)
    P,F_,U=disc(.44,7,44,.13,lambda x,z:.008+.004*np.sin(x*22)*np.cos(z*19),2);FG.put('silk|pool',P,F_,U,'pool',(1,1,1))
if STAR==2:      # the egg it came out of, in two halves, and the chips
    n=512;yy,xx=np.mgrid[0:n//2,0:n];la=(yy+.5)/(n//2)*np.pi;lo=xx/n*2*np.pi;D=np.stack([np.sin(la)*np.cos(lo),np.cos(la),np.sin(la)*np.sin(lo)],-1).reshape(-1,3);a=N1(D,2.2,4);b=N2(D,7.,3);cr=np.abs(N3(D,1.7)+.35*N1(D,5));l=np.exp(-(cr/.022)**2);sp=smooth(N3(D+4,9.),1.0,1.7);c=G_(214,196,162)*(1+.09*a+.05*b)[:,None]*(1-.62*l-.30*sp)[:,None];h=-.006*l+.001*b
    save(np.clip(c,0,1).reshape(n//2,n,3),tg+'shell-c.png');save(height_normal(h.reshape(n//2,n),(D*.24).reshape(n//2,n,3),1.1),tg+'shell-n.png');FG.tex['shell']=dict(c=tg+'shell-c.png',n=tg+'shell-n.png',rough=.62,metal=0,size=512,bumps=384)
    def half(c,R,E,cut_,rot,seed):      # a cup with a broken rim
        r=np.random.default_rng(seed);nu,nv=52,13;a=np.arange(nu)/nu*2*np.pi;z_=np.array([r.uniform(-1,1) for _ in range(nu)]);rim=cut_+.13*np.repeat(z_[::4],4)[:nu]*np.tile([1,.35,-.5,.4],nu//4)+.10*np.sin(a*2+seed);Q=[]
        for k in (1.,.93):
            for i in range(nv+1):th=np.pi-(np.pi-rim)*i/nv;Q.append(np.stack([np.sin(th)*np.cos(a),np.cos(th),np.sin(th)*np.sin(a)],1)*E*R*k)
        P=np.vstack(Q);F=[]
        for s in (0,1):
            for i in range(nv):
                for j in range(nu):k=(j+1)%nu;o=(s*(nv+1)+i)*nu;q=[(o+j,o+nu+j,o+k),(o+k,o+nu+j,o+nu+k)];F+=q if s==0 else [t[::-1] for t in q]
        o=nv*nu;o2=(2*nv+1)*nu
        for j in range(nu):k=(j+1)%nu;F+=[(o+j,o2+j,o+k),(o+k,o2+j,o2+k)]
        P0=P;P=P@rot.T;F=np.array(F);P[:,1]-=P[:,1].min();P=P+np.array(c);D_=n_(P0/E);uv=np.c_[(np.arctan2(D_[:,2],D_[:,0])/6.2832)%1,np.arccos(np.clip(D_[:,1],-1,1))/np.pi];C=np.where((np.arange(len(P))<(nv+1)*nu)[:,None],np.ones(3),np.array([.62,.52,.42]));N_=normals(P,F);out=(N_*(P-P.mean(0))).sum(1)[:(nv+1)*nu].mean()
        if out<0:F=F[:,::-1];N_=-N_
        FG.put('silk|shell',P,F,uv,'egg',C,N_)
    e_=eu if 'eu' in globals() else None;from scipy.spatial.transform import Rotation as Rt;rot=lambda *a:Rt.from_euler('xyz',a,degrees=True).as_matrix()
    half((-.44,.002,.20),.235,np.array([1,1.18,1]),1.02,rot(24,20,-46),3);half((.46,.002,.12),.205,np.array([1,1.15,1]),1.30,rot(12,-40,38),8)
    r=np.random.default_rng(2)
    for i in range(13):
        a=r.uniform(-.2,3.4);R_=r.uniform(.20,.60);s=r.uniform(.025,.060);k=r.integers(4,6);an=np.sort(r.uniform(0,6.28,k));q=np.c_[np.cos(an)*s*r.uniform(.6,1.2,k),0*an,np.sin(an)*s*r.uniform(.6,1.2,k)];q[:,1]=.012+.16*(q[:,0]**2+q[:,2]**2)/s*-1+.012;c=np.array([R_*np.cos(a),0,R_*np.sin(a)+.05]);P=np.vstack([q,[[0,.022,0]],q*[1,0,1]+[0,.002,0]])+c;F_=np.array([(j,(j+1)%k,k) for j in range(k)]+[z for j in range(k) for z in ((j,k+1+j,(j+1)%k),((j+1)%k,k+1+j,k+1+(j+1)%k))]);FG.put('silk|shell',P,orient(P-c-[0,.008,0],F_),np.c_[P[:,0],P[:,2]]*.3+.4,'egg',(1,1,1))
if STAR==3:
    # ---------------------------------------------------------------- towers: courses of cut stone, windows, galleries, turrets round the door
    n=1024;yy,xx=np.mgrid[0:n,0:n]/n;TH=.62;rad=lambda v:np.interp(v,[0,.30,.34,1.],[.150,.132,.122,.104]);co=yy*34;row=np.floor(co);fx=co-row;bx=xx*18+.5*(row%2)+.15*np.sin(row*7.3);k=np.floor(bx);fu=bx-k;tone=np.modf(np.abs(np.sin(k%18*12.9+row*78.2)*43758.5))[0];e=np.minimum(np.minimum(fx,1-fx)*.9,np.minimum(fu,1-fu)*1.9);jo=1-smooth(e,.03,.13);P=np.stack([np.cos(xx*6.2832),yy*5,np.sin(xx*6.2832)],-1);a=N1(P,2.2,4);b=N2(P,9.,3)
    c=(G_(152,130,102)*(.80+.30*tone)[...,None])*(1+.10*a+.07*b)[...,None]*(1-.52*jo)[...,None];h=-.007*jo+.003*tone+.0012*b;v_=1-yy;wins=[(.12+.2*i,.40+.105*i,.016,.034) for i in range(5)]+[(.62-.17*i,.47+.12*i,.016,.034) for i in range(4)]+[(.25,.10,.050,.10),(.75,.13,.018,.036),(.0,.16,.018,.036),(.5,.15,.018,.036)]
    lamp=np.zeros((n,n,3))
    for i,(wx,wy,ww,wh) in enumerate(wins):
        du=np.abs((xx-wx%1+.5)%1-.5)/ww;dv=(v_-wy)/wh;ins=(du<1)&(dv>-1)&(np.where(dv>.2,du**2+((dv-.2)/.8)**2,0)<1);fr=(du<1.5)&(dv>-1.15)&(np.where(dv>.2,(du/1.5)**2+((dv-.2)/1.2)**2,0)<1)&~ins;c[fr]=c[fr]*1.25;h[fr]+=.004;c[ins]=G_(26,20,18);h[ins]=-.016
        if i%3==0 and i!=9:lamp[ins]=G_(255,160,60)*.6;c[ins]=G_(190,110,40)
    dm=smooth(-v_,-.16,-.0)[...,None]*.5;c=c*(1-dm)+G_(52,60,54)*dm;save(np.clip(c,0,1),tg+'tower-c.png');save(np.clip(lamp,0,1)[::4,::4],tg+'tower-e.png');X=np.stack([np.cos(xx*6.2832)*.13,v_*TH,np.sin(xx*6.2832)*.13],-1);save(height_normal(h,X,1.2),tg+'tower-n.png');FG.tex['tower']=dict(c=tg+'tower-c.png',n=tg+'tower-n.png',e=tg+'tower-e.png',rough=.88,metal=0,size=768,bumps=512)
    FG.tex['rock']=dict(rough=.86,metal=0,c=tg+'rock-c.png',size=256);yy,xx=np.mgrid[0:256,0:256]/256;P=np.stack([xx*3,yy*3,0*xx],-1);g=.78+.14*N1(P,2.,4)+.08*N2(P,7.,3);save(np.clip(g[...,None]*np.ones(3),0,1),tg+'rock-c.png')
    ST=G_(150,128,100)
    def box(c,s,R,bone,col,mat='hide|rock'):
        v=np.array([(x,y_,z) for x in (-1,1) for y_ in (-1,1) for z in (-1,1)])*np.array(s)*.5;f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];P=np.vstack([v[list(q)] for q in f]);F=np.array([t for i in range(6) for t in ((i*4,i*4+1,i*4+2),(i*4,i*4+2,i*4+3))]);n_c=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);bad=(n_c*P[F].mean(1)).sum(1)<0;F[bad]=F[bad][:,::-1];FG.put(mat,P@R.T+c,F,P[:,[0,1]]*4+.5+P[:,2:]*2,bone,col)
    def rocky(c,r_,seed,bone,col,sq=(1,.8,1)):      # a boulder split along planes
        r=np.random.default_rng(seed);v,q=boss(1.,260,1.);v=n_(v);pl=n_(r.normal(size=(15,3)));d=r.uniform(.72,1.,15);t=(d/np.maximum(v@pl.T,1e-3));t=np.where(v@pl.T>.05,t,9).min(1);P=v*np.minimum(t,1.12)[:,None]*np.array(sq)*r_;q=orient(P,q);P2=P[q].reshape(-1,3);F=np.arange(len(P2)).reshape(-1,3);nn=np.repeat(n_(np.cross(P2[1::3]-P2[::3],P2[2::3]-P2[::3])),3,0);tone=np.repeat(r.uniform(.85,1.1,len(q)),3)[:,None];wet=smooth(-(P2[:,1]+c[1]),-.07,-.01)[:,None];FG.put('hide|rock',P2+c,F,P2[:,[0,1]]*2.2+.5+P2[:,2:],bone,np.array(col)*tone*(1-.45*wet),nn)
    for q,m in SIDES:
        A,Ft=J[f'leg_{q}_3'],J[f'leg_{q}_4'];base=np.array([Ft[0],.055,Ft[2]]);ax=n_(A-base);L=np.linalg.norm(A-base)+.045;s1=n_(np.cross(ax,[0,0,1.]));s1=s1 if s1[0]>0 else -s1;s2=n_(np.cross(s1,ax));s2=s2 if s2[2]>0 else -s2;R=np.stack([s1,ax,s2],1);bone=f'leg_{q}_3';k=36
        prof=[(0,.158),(.06,.152),(.27,.140),(.285,.166),(.315,.166),(.33,.128),(.58,.119),(.592,.134),(.618,.134),(.63,.116),(.86,.110),(.872,.128),(.90,.128),(.912,.106),(1.,.102)];an=np.linspace(0,2*np.pi,k+1);P=np.vstack([np.stack([np.cos(an)*r_,0*an+v*L,np.sin(an)*r_],1) for v,r_ in prof]);F=np.array([t for i in range(len(prof)-1) for j in range(k) for t in ((i*(k+1)+j,(i+1)*(k+1)+j,i*(k+1)+j+1),(i*(k+1)+j+1,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1))]);U=np.vstack([np.c_[an/6.2832,0*an+1-v] for v,_ in prof]);Nn=np.stack([np.cos(np.tile(an,len(prof))),.12+0*np.tile(an,len(prof)),np.sin(np.tile(an,len(prof)))],1);nf=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);o=(nf*np.c_[P[F].mean(1)[:,0],0*F[:,0],P[F].mean(1)[:,2]]).sum(1).mean();F=F if o>0 else F[:,::-1];FG.put('silk|tower',P@R.T+base,F,U,bone,(1,1,1),n_(Nn)@R.T)
        for v,r_,cn in ((.33,.156,14),(.63,.126,12),(.912,.120,12)):      # battlements along each gallery
            for i in range(cn):t=i/cn*6.2832;d=np.array([np.cos(t),0,np.sin(t)]);side=np.array([-np.sin(t),0,np.cos(t)]);M=np.stack([side,[0,1.,0],d],1);box(base+R@(d*r_+np.array([0,v*L+.004,0])),(.032,.034,.018),R@M,bone,ST*(.92+.16*((i*7)%5)/5))
        for i in range(4):      # turrets with pointed roofs at the corners of the foot
            t=(i+.5)*np.pi/2;d=np.array([np.cos(t),0,np.sin(t)])*.158;h_=.235+.05*(i%2);tt=np.array([-.01,.0,h_*.80,h_*.82,h_*.90,h_*.905,h_*1.22]);rr=[.038,.036,.031,.038,.038,.034,.001];P,F,U_,N_=tube(np.array([d+[0,v,0] for v in tt]),np.array(rr),10,None,1.);FG.put('silk|tower',P@R.T+base,F,np.c_[U_[:,0]*.25,.55-.4*P[:,1]/TH],bone,np.where((P[:,1:2]>h_*.904),np.array([.62,.52,.46]),np.ones(3)),N_@R.T)
        r=np.random.default_rng(31)
        for i in range(8):t=i/8*6.2832+r.uniform(-.3,.3);rr=r.uniform(.12,.20);rocky(np.array([Ft[0]+np.cos(t)*rr,r.uniform(.0,.045),Ft[2]+np.sin(t)*rr]),r.uniform(.075,.120),int(100+i+(m>0)*20),f'leg_{q}_4',G_(112,98,80)*r.uniform(.85,1.1),(1,r.uniform(.8,1.15),1))
    # ---------------------------------------------------------------- the sea, with foam round the rocks and three ships
    n=1024;v,u=np.mgrid[0:n,0:n]/n*2-1;R0=.80;X=u*1.15*R0;Z=v*1.15*R0;P=np.stack([X*3,Z*3,0*u],-1);wv=N1(P*[1.,2.0,1],1.6,5);w2=N2(P*[1.,1.9,1],4.,4);cr=np.exp(-(np.abs(wv-.35)/.10)**2)*smooth(w2,-.4,.8)+.6*np.exp(-(np.abs(w2-.5)/.12)**2)*smooth(wv,.0,1.);fd=np.minimum(np.hypot(X-Ft[0],Z-Ft[2]),np.hypot(X+Ft[0],Z-Ft[2]))-.205;fo=np.exp(-(np.maximum(fd,0)/.045)**2)*smooth(w2+.6*wv,-.9,.5)+.6*np.exp(-((fd-.10+.02*wv)/.014)**2)*smooth(w2,-.2,.6);rim=smooth(np.hypot(X,Z)/R0+.05*w2,.88,.98)*.6
    c=G_(22,66,84)*(1+.30*wv)[...,None];g=smooth(wv+.4*w2,.3,1.6)[...,None];c=c*(1-g*.55)+G_(52,132,142)*g*.55;f=np.clip(.75*cr*.6+fo+rim*smooth(w2,-.2,.9),0,1)[...,None];c=c*(1-f)+G_(222,230,226)*f;h=.018*wv+.006*w2+.008*f[...,0]
    save(np.clip(c,0,1),tg+'sea-c.png');save(height_normal(h,np.stack([X,0*X,Z],-1),1.),tg+'sea-n.png');FG.tex['sea']=dict(c=tg+'sea-c.png',n=tg+'sea-n.png',rough=.44,metal=0,size=640,bumps=384,bump=.55,lift=.16)
    wave=lambda x,z:.030+.013*np.sin(x*15+z*6)+.009*np.sin(z*19-x*7+1);P,F_,_=disc(R0,13,56,.05,wave,4);P[:,1]=np.maximum(P[:,1],.004);FG.put('silk|sea',P,F_,np.c_[P[:,0],P[:,2]]/(2.3*R0)+.5,'sea',(1,1,1))
    r=np.random.default_rng(9)      # spray thrown up where the waves break on the rock
    FG.tex['spray']=dict(rough=.9,metal=0,c=tg+'claw-c.png',lift=.25,size=8);save(np.ones((8,8,3)),tg+'claw-c.png')
    for m in (1,-1):
        for i in range(15):t=r.uniform(0,6.28);d=np.array([np.cos(t),0,np.sin(t)]);c=np.array([m*Ft[0],.02,Ft[2]])+d*r.uniform(.205,.235);P,F,U_,N_=lick(sway(c,n_(d*.35+[0,1,0]),(np.sin(t),0,-np.cos(t)),r.uniform(.05,.13),.010,.8,6,up=d*.5),r.uniform(.012,.024),.7,5);FG.put('hide|spray',P,F,None,'foam',G_(226,234,232),N_)
    WOOD=G_(104,68,42)
    for i,(a,R_,k) in enumerate(SHIPS):
        t=np.radians(a);c=np.array([np.cos(t)*R_,.040,np.sin(t)*R_]);d=np.array([-np.sin(t),0,np.cos(t)]);side=np.array([np.cos(t),0,np.sin(t)]);M=np.stack([side,[0,1.,0],d],1)*k;b=f'ship_{i+1}';ln=np.linspace(-1,1,13);hw=.036*(1-np.abs(ln)**2.6)**.7+.002;sh=.030+.040*np.abs(ln)**2.4;ke=-.012+.026*np.abs(ln)**3;Q=[]
        for x,yk in ((1,1),(.86,.25),(0,0),(-.86,.25),(-1,1)):Q.append(np.stack([hw*x,ke+(sh-ke)*yk,ln*.105],1))
        for x in (-.84,.84):Q.append(np.stack([hw*x,sh-.004,ln*.103],1))
        for x in (-.84,.84):Q.append(np.stack([hw*x,sh*0+.012,ln*.100],1))
        P=np.vstack(Q);F=[]
        for u,v in ((0,1),(1,2),(2,3),(3,4),(4,5),(5,7),(7,8),(8,6),(6,0)):F+=[t_ for j in range(12) for t_ in ((u*13+j,u*13+j+1,v*13+j),(u*13+j+1,v*13+j+1,v*13+j))]
        F=np.array(F);P2=P[F].reshape(-1,3);F2=np.arange(len(P2)).reshape(-1,3);nn=np.cross(P2[1::3]-P2[::3],P2[2::3]-P2[::3]);FG.put('hide|rock',P2@M.T+c,F2,P2[:,[2,1]]*[2,9]+.5,b,WOOD*np.where(P2[:,1:2]>.034,1.25,.95),None)
        def rod(p,q,w,col):P,F,U_,N_=tube(np.array([p,q])@M.T+c,np.array([w,w*.7])*k,5,None,1.);FG.put('hide|rock',P,F,U_,b,col,N_)
        rod([0,.0,0],[0,.215,0],.0050,WOOD*.8);rod([-.072,.185,.004],[.072,.185,.004],.0036,WOOD*.8);nu,nv=9,8;vv,uu=np.mgrid[0:nv,0:nu];x=uu/(nu-1)*2-1;y_=vv/(nv-1);sl=np.stack([x*(.066-.006*y_),.186-.125*y_-.010*(1-x*x)*y_*0,.010+.034*np.sin(np.pi*y_**.8)*(1-.5*x*x)],-1).reshape(-1,3);F=np.array([t_ for a_ in range(nv-1) for b_ in range(nu-1) for t_ in ((a_*nu+b_,a_*nu+b_+1,(a_+1)*nu+b_),(a_*nu+b_+1,(a_+1)*nu+b_+1,(a_+1)*nu+b_))]);col=np.where(((uu//2)%2==0).ravel()[:,None],G_(222,202,164),G_(186,150,108))
        for s_ in (1,-1):FG.put('hide|rock',(sl+[0,0,.0016*s_])@M.T+c,F if s_>0 else F[:,::-1],sl[:,:2]*3+.5,b,col)
        fl=np.array([[0,.215,0],[0,.195,0],[0,.206,.050]]);FG.put('hide|rock',np.vstack([fl,fl+[.0015,0,0]])@M.T+c,[(0,1,2),(5,4,3)],np.full((6,2),.5),b,G_(178,54,34))
    # ---------------------------------------------------------------- a ring of stars round his head
    FG.tex['star']=dict(rough=.5,metal=0,glow=[1.,.93,.70]);c0=J['stars']
    def star(c,s):
        for ax_,L in (((0,1,0),1.),((1,0,0),1.),((0,0,1),.62),((.7,.7,0),.42),((.7,-.7,0),.42)):
            d=n_(np.array(ax_,float));u=n_(np.cross(d,[.31,.2,.93]));w=np.cross(d,u);P=np.array([d*L,-d*L,u*.10,w*.10,-u*.10,-w*.10])*s;F=[t for j in range(4) for t in ((0,2+j,2+(j+1)%4),(1,2+(j+1)%4,2+j))];FG.put('silk|star',P+c,orient(P,np.array(F)),None,'stars',(1,1,1))
    r=np.random.default_rng(12)
    for i in range(12):t=i/12*6.2832+.2;R_=.36;star(c0+np.array([np.cos(t)*R_,np.sin(t)*R_,-.05]),.072 if i%3==0 else .042)
    for i in range(7):a=r.uniform(-1,1);strand(sway(bird.H((a*.03,.075,-.03)),n_(np.array([a*.8,.75,-.7])),(np.sign(a) or 1,0,0),r.uniform(.12,.20)*HS,.035,.8,10,up=(a*.4,.1,-.2)),.0042*HS,(1,.92,.75),'silk|day')
now('set')
for t_ in FG.tex.values():      # he is the widest thing on the board, so his pictures are pressed a little harder to keep the file under two megabytes a star
    if t_.get('n'):t_.update(q=78,nq=80)
footing(FG);FG.out();save_bones(FG,bird,star=STAR);now('done')
