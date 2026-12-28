# Ashmedai, king of the demons, as the Talmud has him (Gittin 68): a smiling guest in a fine robe who never lets anyone see his feet: python ashmedai.py STAR
# One star: stockings. Two: black wings, a cock's feet, the chain that held him. Three: a stolen crown, one wing on the earth and one in the sky, wine jars and mirrors turning about him.
import bpy,sys,os,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from person import *;from skin import *;from gear import Surface,Smith,tidy;from robe import *;import bird as bd,clay;from scipy.spatial import cKDTree
from ash_shape import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);k1,k2,k3=[STAR==i for i in (1,2,3)];rng=np.random.default_rng(STAR)
U_='expression/units/caucasian/'
FACE={'nose/nose-hump-incr':.45,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.5,'nose/nose-point-down':.25,'nose/nose-width1-decr':.2,'eyebrows/eyebrows-trans-forward':.12,'eyebrows/eyebrows-angle-down':.45,'cheek/*-cheek-bones-incr':1.,'cheek/*-cheek-inner-decr':.45,'cheek/*-cheek-volume-decr':.95,'chin/chin-prominent-incr':.5,'chin/chin-height-incr':.35,'head/head-rectangular':.35,'head/head-age-incr':.12,
 'mouth/mouth-scale-horiz-incr':.55,'mouth/mouth-angles-up':.12,'mouth/mouth-laugh-lines-in':.25,'mouth/mouth-dimples-in':.2,U_+'mouth-corner-puller':.42,U_+'eye-left-slit':.12,U_+'eye-right-slit':.22,U_+'eyebrows-left-extern-up':.45,U_+'eyebrows-right-extern-up':.10}
if not k1:FACE.update({'ears/*-ear-shape-pointed':1.6,'ears/*-ear-scale-vert-incr':.9,'ears/*-ear-wing-incr':.5})
P=Person(man(.55,.18,(.85,.15,0),FACE),head=HEAD,hand=1.36,foot=1.2,thick={'arm_*_01':.006,'arm_*_02':.006,'neck_01':.006});V=P.V;J=P.J
for sg,am in ((1,.0108),(-1,-.0006)):      # half a smile: one corner of his mouth goes up further than the other, and the cheek with it
    c=P.hd([sg*.027,.7475,.128]);d=np.linalg.norm((V-c)*[1,1,.6],axis=1);V+=np.exp(-(d/(.0170*HEAD))**2)[:,None]*[sg*am*.35,am,-am*.15]
build_joints(P,STAR);B=P.B;IX=B.index;from move import Mover
M0=Mover(P);FG=Figure(f'a{STAR}',B,J);tg=FG.tag+'-';SM=Smith(FG,B,1.4)
F0=np.array(tri_([[c[0] for c in q] for q in P.F['body']]));ARM=P.W[:,[IX(b) for b in B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);body=Surface(V,F0,P.W)
SKIN=G_(196,142,104) if k1 else G_(190,136,102);HAIR=G_(122,96,74) if k1 else G_(98,68,50);RED=G_(150,26,24);DEEP=G_(104,16,20);GOLD=G_(214,152,62);SATIN=G_(206,150,58);BRONZE=G_(176,120,58)
# ------------------------------------------------------------------ skin: only his face, throat and hands are ever seen
show=(V[:,1]>1.36)&(ARM<.35)&(np.abs(V[:,0])<.16)|((V[:,1]>1.18)&(V[:,2]>.05)&(np.abs(V[:,0])<.11)&(ARM<.05))|(np.abs(V[:,0])>.40)
q=P.S[np.unique([c[0] for f in P.F['helper-l-eye'] for c in f])];EY=(q.max(0)+q.min(0))[1]/2;sx,sy,sz=np.abs(P.S[:,0]),P.S[:,1],P.S[:,2]      # nor what his hair covers
show&=~((sx<.0735)&(ARM<.2)&((sy-np.interp(sx,[0,.020,.036,.050,.062,.070,.078],EY+np.array([.064,.069,.080,.070,.042,.012,-.02]))>.010)|(sy>.715)&(sz<np.interp(sy,[.71,.76,EY-.01,EY+.02,EY+.05],[-.014,-.006,.012,.045,.09])-.012)))
skin(P,FG,FG.tag,dict(skin=SKIN,hair=HAIR,age=.22,dust=0.,bare=1.,stubble=0.,clean=.85,snug=1,lips=.95,nape=(.695,.710),trim=.84 if k1 else .92,iris=G_(150,86,20) if k1 else G_(230,150,30)),hide=~show,sizes=(1536,1536),out=(576,640));now('skin')
ey=P.eye[1];HEADT=bvh(V,F0[(P.S[F0][:,:,1].min(1)>.60)&(np.abs(P.S[F0][:,:,0]).max(1)<.074)]);BODYT=bvh(V,F0[(ARM[F0].max(1)<.35)])
# ------------------------------------------------------------------ the stuffs
def red(r,g):      # damask: a pomegranate net woven in the same red, shown only by its shine
    n=512;y,x=np.mgrid[:n,:n]/n;t=threads(n,n);q=0
    for ox,oy in ((0,0),(.5,.5)):
        dx=((x*2-ox+.5)%1-.5)*2;dy=((y*2-oy+.5)%1-.5)*2;rr=np.hypot(dx,dy);a=np.arctan2(dy,dx);q=np.maximum(q,smooth(.05-np.abs(rr-.62-.10*np.cos(6*a)),0,.03));q=np.maximum(q,smooth(.36*(.7+.3*np.cos(6*a))-rr,0,.04)*(1-smooth(.12-rr,0,.02)))
    return (.88+.055*q+.030*t+.03*g(2)+.05*g(24))[...,None]*np.array([1,.98,.97]),.55*t+nd.gaussian_filter(q,1.6)*.9+g(26)*3.0+.3*g(1.2)
clay.tile(tg+'cloth',FG.tex,red,rough=.80,bump=.24);FG.tex['cloth']=FG.tex.pop(tg+'cloth')|{'metal':.30}
def satin(r,g):n=256;y,x=np.mgrid[:n,:n];s1=nd.gaussian_filter(r.normal(size=(n,n)),(40,1.0),mode='wrap');s1/=s1.std();return (.84+.06*s1+.05*g(20))[...,None]*np.array([1,.97,.90]),s1*.6+g(3)*.3
clay.tile(tg+'satin',FG.tex,satin,n=256,size=256,rough=.42,bump=.35);FG.tex['satin']=FG.tex.pop(tg+'satin')
def ground(H,h,w,fine=.05):r=np.random.default_rng(9);t=threads(h,w);nz=nd.gaussian_filter(r.normal(size=(h,w)),1.2,mode='wrap');nz/=nz.std();low=G_(118,56,22);k=smooth(H,.06,.42)[...,None];c=low*(1+.10*t)[...,None]*(1-k)+GOLD*(.66+.44*H+fine*nz+.05*np.sin(np.arange(w)*1.3))[...,None]*k;return c,H*5+.35*t+.25*nz
H=vine(1024,256);c,h=ground(H,256,1024);relief(tg+'trim',c,h,.42,FG.tex,'trim',rough=.62,metal=.45,size=1024,bumps=768)
# ------------------------------------------------------------------ patterns for cutting
C=Cut(FG,B,TRUNK);NK=len(KA)
def trunkw(X):      # bones of the trunk by height, shoulders going a little with the arms
    y=X[:,1];W=np.zeros((len(X),len(B)));k=[('hips',.98),('spine_01',1.09),('spine_02',1.17),('spine_03',1.27)]
    for i,(n,h) in enumerate(k):W[:,IX(n)]=np.interp(y,[q[1] for q in k],np.eye(4)[i])
    sh=smooth(np.abs(X[:,0]),.10,.20)*smooth(y,1.28,1.40)*.62
    for S,m in (('L',1),('R',-1)):t=sh*(X[:,0]*m>0);W*=(1-t)[:,None];W[:,IX(f'arm_{S}_collar')]+=t*.65;W[:,IX(f'arm_{S}_01')]+=t*.35
    return W
def skirtw(X):      # below the waist: between the two nearest hanging chains
    a=np.arctan2(X[:,0],X[:,2])%(2*np.pi);f=a/(2*np.pi)*NK;i=np.floor(f).astype(int);t=f-i;t=t*t*(3-2*t);y=X[:,1];lo=smooth(-y,-(KNEE+.10),-(KNEE-.10));W=np.zeros((len(X),len(B)))
    for c,w in ((i%NK,1-t),((i+1)%NK,t)):
        for k,q in ((1,1-lo),(2,lo)):W[np.arange(len(X)),[IX(f'robe_{z}_{k}') for z in c]]+=w*q
    return W
def robew(G):X=G.reshape(-1,3);k=smooth(-X[:,1],-1.03,-.86)[:,None];return (trunkw(X)*(1-k)+skirtw(X)*k).reshape(*G.shape[:2],-1)
def folds(n,seed,sharp=.7):      # uneven folds round him: 0 in the valleys, 1 on the crests
    r=np.random.default_rng(seed);w=np.cumsum(r.uniform(.55,1.5,n));w=np.r_[0,w]/w[-1];hgt=r.uniform(.6,1.1,n+1)
    def f(u):u=np.clip(u,0,1);i=np.clip(np.searchsorted(w,u,'right')-1,0,n-1);t=(u-w[i])/(w[i+1]-w[i]);return np.sin(np.pi*t)**sharp*hgt[i]
    return f
out_=lambda G:G*[1,0,1]
# the gown under everything: from the waist to his shins, notched in front so that his feet are seen
nv,nu=30,110;u=np.linspace(-1,1,nu);th=u*np.pi;hem=GOWN-.03*np.cos(th)*0+.17*np.exp(-(th/.40)**2)+.02*np.sin(th*3);v=np.linspace(0,1,nv)[:,None];y=1.03-(1.03-hem)*v;s_=np.clip((1.0-y)/.8,0,1.2);fo=folds(17,3)((u+1)/2)
fl=.012+.115*s_+(.050*fo-.012)*smooth(s_,.03,.6);G=C.at(th,np.maximum(y,.80),fl);G[...,1]=y;W=robew(G);N=C.sheet(G,W,'silk|cloth',DEEP*(.80+.35*fo)[:,None],lining=DEEP*.45,out=out_(G),coarse=2);C.border(G,W,N,'bottom',.072,bead=.0075,step=1,btone=.9)
# the breast of it, left over right, with a deep opening at the throat
def breast(sg,off,ty):
    nv,nu=26,20;v=np.linspace(0,1,nv)[:,None];u=np.linspace(0,1,nu);y=1.475-(1.475-1.02)*v;x=np.interp(1.475-y,1.475-np.array([1.48,1.42,1.33,1.24,1.14,1.02]),[.088,.070,.036,-.002,-.045,-.100]);R=C.at(0,y,off)[...,2];e=np.arctan2(x,R);t=e+(1.75-e)*u;yy=y-.02*np.exp(-((t-1.5)/.4)**2)*0;pl=np.sin(u*9+v*3.)*.0035*smooth(v,.2,.8);G=C.at(t,yy,off+pl);G=G*[sg,1,1];W=trunkw(G.reshape(-1,3)).reshape(nv,nu,-1);N=C.sheet(G,W,'silk|cloth',RED*.92,lining=RED*.5,out=out_(G));C.border(G,W,N,'left',.052,bead=.006,btone=.9,rep=3.6)
breast(-1,.010,0);breast(1,.029,0)
# the great coat: open in front, over the shoulders, and long enough to trail
nv,nu=52,124;u=np.linspace(0,1,nu);top=1.485;e0=lambda y:np.interp(y,[0,.5,.95,1.10,1.30,1.42,1.49],[EDGE[0],EDGE[1],.80,.80,.66,.70,.95]);tr=lambda t:TRAIN[0]+TRAIN[1]*np.exp(-((t-np.pi)/1.0)**4);fo=folds(FOLDS,11,.65)
th0=.80+u*(2*np.pi-1.6);T_=tr(th0);L_=top-.02+T_;v=np.linspace(0,1,nv)[:,None]**1.08;d=v*L_;y=np.maximum(top-d,.02);run_=np.maximum(d-(top-.02),0);t=e0(y);t=t+u*(2*np.pi-2*t);s_=np.clip((1.06-y)/1.04,0,1);f_=fo(u)[None]
side=np.abs(np.sin(t));fl=.040+FLARE[0]*s_**1.25+FLARE[1]*side*s_**1.5+(.075*f_-.020)*smooth(s_,.0,.75)+run_*(1+.10*np.sin(t*9))
G=C.at(t,np.maximum(y,.80),fl);G[...,1]=y+.010*f_*(run_>0)+.006*np.sin(t*13)*(run_>0);G[...,1]=nd.gaussian_filter1d(G[...,1],.8,axis=0,mode='nearest');G=nd.gaussian_filter1d(G,.7,axis=1,mode='nearest');W=robew(G);tone=RED*(.72+.42*f_*smooth(s_,.1,.8)+.24*(1-smooth(s_,.1,.8)))[...,None]
N=C.sheet(G,W,'silk|cloth',tone,lining=DEEP*.55,out=out_(G),coarse=2)
C.border(G,W,N,'bottom',.095,tone=.78,bead=.0085,btone=.66,rep=4,lift=.008);C.border(G,W,N,'left',.078,bead=.0085,btone=.9,lift=.010);C.border(G,W,N,'right',.078,bead=.0085,btone=.9,lift=.010);C.border(G,W,N,'top',.045,bead=.010,btone=.95,lift=.009)
now('coat')
# sash, twisted satin, and the gold cloth that hangs from it
nv,nu=15,72;th=np.linspace(-np.pi,np.pi,nu);v=np.linspace(0,1,nv)[:,None];pl=np.abs(np.sin(v*3*np.pi+.55*np.sin(th*2+.6)+.3*np.sin(th*5)));G=C.at(th,1.115-.125*v,.030+.016*pl+.010*np.sin(np.pi*v));W=trunkw(G.reshape(-1,3)).reshape(nv,nu,-1);C.sheet(G,W,'silk|satin',SATIN*(.62+.45*pl)[...,None],out=out_(G),uv=5)
nv,nu=26,15;u=np.linspace(-1,1,nu);v=np.linspace(0,1,nv)[:,None];LP=PANEL;y=1.03-LP*v;hw=.092+.018*v;x=u*hw;s_=np.clip((1.0-y)/.8,0,1.2);wv=.5+.5*np.cos(u*3*np.pi+.5*np.sin(v*3));R=C.at(0,np.maximum(y,.80),.040+.135*s_+.012*wv*smooth(v,0,.4))[...,2];G=np.stack([np.broadcast_to(x,(nv,nu)),np.broadcast_to(y,(nv,nu)),R-.35*x**2/.1*1.],-1);W=robew(G)
def panel(h=1024,w=320):      # plain satin above, a tree and a band of lozenges below
    y,x=np.mgrid[0:h,0:w];X=(x+.5)/w*2-1;Y=(y+.5)/h;r=np.random.default_rng(5);u=lambda d,q:np.clip(1-(d/q)**2,0,1)**.5;H=np.zeros((h,w));asp=h/w*2
    for y0,y1 in ((.800,.955),):
        b=(Y-y0)/(y1-y0);a=((X*1.5+.5)%1-.5)*2;m=np.abs(a)+np.abs(b*2-1);ins=(b>0)&(b<1);H=np.maximum(H,ins*np.maximum.reduce([u(np.abs(m-.82),.10),u(np.abs(m-.46),.08),u(m,.20)]))
    for yy in (.785,.797,.958,.970,.985):H=np.maximum(H,u(np.abs(Y-yy)*asp,.018)*.9)
    for i in range(6):
        yy=.745-.032*i;k=1-i/6
        for sg in (1,-1):q=X*sg;c_=yy*asp-.20*np.sin(np.clip(q/(.62*k+.08),0,1)*np.pi*.9)*(.6+.4*k);H=np.maximum(H,u(np.abs(Y*asp-c_),.035)*(q>0)*(q<.62*k+.08));H=np.maximum(H,u(np.hypot(q-(.62*k+.08),Y*asp-(yy*asp-.05)),.075))
    H=np.maximum(H,u(np.abs(X),.035)*(Y>.55)*(Y<.785));H=np.maximum(H,u(np.hypot(X,(Y-.545)*asp),.12));H=np.maximum(H,u(np.abs(np.abs(X)-.94),.05)*.8)
    st=nd.gaussian_filter(r.normal(size=(h,w)),(60,1.2),mode='wrap');st/=st.std();t=threads(h,w);k=smooth(H,.1,.5)[...,None];c=SATIN*(.80+.05*st+.03*t)[...,None]*(1-.30*k)+G_(250,196,104)*(.20+.55*H)[...,None]*k*.75;relief(tg+'panel',c,H*4+.5*st+.3*t,.35,FG.tex,'panel',rough=.42,metal=.15,size=768,bumps=640)
panel();f=lambda A:A.reshape(-1,A.shape[-1]);N=gnormal(G);N=N if N[...,2].sum()>0 else -N;F=grid(nv,nu);P_=f(G);F=F if np.cross(P_[F[0,1]]-P_[F[0,0]],P_[F[0,2]]-P_[F[0,0]])[2]>0 else F[:,::-1];UV=np.stack(np.broadcast_arrays((u+1)/2*.98+.01,v*.995),-1);sh=(.72+.40*wv)*(1+.06*v)
FG.put('silk|panel',P_,F,f(UV),f(W),np.repeat(np.broadcast_to(sh,(nv,nu)).reshape(-1,1),3,1),f(N));FG.put('silk|satin',P_-f(N)*.007,F[:,::-1],f(UV)*2,f(W),SATIN*.45,-f(N))
for q in (0,-1):C.cord(G[:,q],.0060,'silk|satin',SATIN,W[:,q])
nt=11      # tassels along its foot, each a fat drop of twisted thread
for i in range(nt):
    j=i/(nt-1)*(nu-1);a=int(min(j,nu-2));r0=G[-1,a]*(1-(j-a))+G[-1,a+1]*(j-a);w_=W[-1,a];L=.078*rng.uniform(.92,1.08);Cn=np.array([r0+[0,.004-L*t,.004+.006*np.sin(t*3)] for t in np.linspace(0,1,8)]);P2,F2,U2,N2=tube(Cn,np.array([.0060,.0100,.0068,.0105,.0125,.0125,.0115,.0070])*1.05,7,lambda q,b:.12*np.cos(b*4+q*9));FG.put('silk|satin',P2,F2,U2*[1,.5],w_,SATIN*(.75+.35*(U2[:,1:2])),N2)
now('panel')
# ------------------------------------------------------------------ sleeves: close at the shoulder, wide at the wrist, and the left one hangs almost to his knee
def sleeve(S,m,bag,r1):
    a,b,c=[J[f'arm_{S}_0{i}'] for i in (1,2,3)];col=J[f'arm_{S}_collar'];L=bez([a*.72+col*.28,a*.4+b*.6,b*1.04-(a+c)*.02,c*1.0],34);L=nd.gaussian_filter1d(L,1.5,axis=0,mode='nearest');ax=n_(np.gradient(L,axis=0));dn=np.array([0,-1.,0])+np.array([0,0,-.12]);nv,nu=34,40;t=np.linspace(0,1,nv);ph=np.linspace(-np.pi,np.pi,nu);G=np.zeros((nv,nu,3));DP=np.zeros((nv,nu));r=np.interp(t,[0,.12,.35,.62,1],[.108,.112,.098,.090,r1]);bg=bag*smooth(t,.30,1.)**1.25
    for i in range(nv):
        D=n_(dn-ax[i]*(dn@ax[i]));l=np.cross(ax[i],D);cb=np.cos(ph);k=np.clip(cb,0,1)**1.5;wr=.007*np.sin(t[i]*34+ph*1.5+np.sin(ph*2)*1.2)*smooth(t[i],.05,.2)*(1-.5*t[i]);wide=1-.38*smooth(bg[i]/.3,.2,1.)*0-.0
        G[i]=L[i]+D*((r[i]+wr)*cb+bg[i]*k)[:,None]+l*((r[i]+wr)*np.sin(ph)*wide+.020*np.sin(ph*3+t[i]*5)*k*(bg[i]>.05))[:,None]-ax[i]*(.18*bg[i]*k)[:,None];DP[i]=bg[i]*k
    W=np.zeros((nv,nu,len(B)));q=np.zeros((nv,len(B)));tb=[0,.10,.40,.50,.60,.74,.86,1.]
    for n,y in ((f'arm_{S}_collar',[.7,.35,0,0,0,0,0,0]),(f'arm_{S}_01',[.3,.65,1,.5,0,0,0,0]),(f'arm_{S}_02',[0,0,0,.5,1,.6,.15,0]),(f'arm_{S}_twist',[0,0,0,0,0,.4,.85,1])):q[:,IX(n)]=np.interp(t,tb,y)
    W[:]=q[:,None];d=J[f'sleeve_{S}_1'];h1=smooth(DP,.02,.02+.30*bag);h2=smooth(DP,.40*bag,.85*bag)
    W*=(1-h1)[...,None];W[...,IX(f'sleeve_{S}_1')]+=h1*(1-h2);W[...,IX(f'sleeve_{S}_2')]+=h1*h2;cen=np.repeat(L[:,None],nu,1);fold_=np.clip(.80+.10*np.sin(t[:,None]*30+ph*1.5)+.12*np.sin(ph*3+t[:,None]*5)*(DP>.05),.5,1.1)
    N=C.sheet(G,W,'silk|cloth',RED*fold_[...,None],lining=DEEP*.6,out=G-cen,coarse=1);C.border(G,W,N,'bottom',.066,bead=.0085,btone=.9,rep=4,lift=.008)
    # the short stiff oversleeve, and the wing of cloth that stands out over the shoulder
    for r0,r1_,l0,l1,w_ in ((.098,.150,.02,.46,.060),(.082,.166,-.09,.17,.056)):
        nv,nu=12,34;v=np.linspace(0,1,nv);sd=ph=np.linspace(-np.pi,np.pi,nu);G=np.zeros((nv,nu,3));LL=[];up=np.array([0,1.,0])
        for i in range(nv):
            z=l0+(l1-l0)*v[i];x=np.interp(max(z,0),np.linspace(0,1,34),np.arange(34));k=int(min(x,32));p=L[k]*(1-x+k)+L[k+1]*(x-k)+ax[0]*min(z,0)*.45;D=n_(-up+ax[k]*(up@ax[k]));l=np.cross(ax[k],D);R=r0+(r1_-r0)*v[i]**1.3;G[i]=p+D*(R*np.cos(ph))[:,None]*.92+l*(R*np.sin(ph))[:,None]+up*(.010*v[i]);LL.append(p)
        w=np.zeros((nv,nu,len(B)));kk=np.interp(l0+(l1-l0)*v,[-.1,.0,.3],[.95,.7,.2])[:,None];w[...,IX(f'arm_{S}_collar')]=kk;w[...,IX(f'arm_{S}_01')]=1-kk;N=C.sheet(G,w,'silk|cloth',RED*1.0,lining=DEEP*.6,out=G-np.array(LL)[:,None],coarse=1);C.border(G,w,N,'bottom',w_,bead=.0085,btone=.95,rep=3.6,lift=.008)
sleeve('L',1,BAG[0],.098);sleeve('R',-1,BAG[1],.092);now('sleeves')
# ------------------------------------------------------------------ hair combed back, a pointed beard
clay.tile(tg+'hair',FG.tex,lambda r,g:(lambda s1,s2:(np.clip(.72+.15*s1+.10*s2,.2,1.1)[...,None]*np.array([1,.97,.93]),s1+s2*2))(*(lambda a,b:(a/a.std(),b/b.std()))(nd.gaussian_filter(r.normal(size=(256,256)),(60,1.1),mode='wrap'),nd.gaussian_filter(r.normal(size=(256,256)),(70,4),mode='wrap'))),n=256,size=256,rough=.86,bump=.55);FG.tex['headhair']=FG.tex.pop(tg+'hair')|{'metal':.35};HK='silk|headhair'      # a little metal: otherwise the night sky turns it blue
hd=P.hd;hp=hd(np.zeros(3));HI=lambda p:(np.asarray(p)-hp)/HEAD      # and back to the head's own measure
def soft(P_,N,Cn,sides,away):      # thin hairs are lit as part of what they lie on, or their edges sparkle
    if away is None:return N
    a=np.broadcast_to(np.asarray(away,float),(len(Cn),3));m=len(Cn);A=np.vstack([np.repeat(a,sides+1,0),a[:1],a[-1:]]);return n_(n_(A)+.30*N)
def lock(Cn,R,tone,W,sides=6,flat=.6,u0=None,away=None):P_,F_,U,N=tube(np.asarray(Cn),np.asarray(R),sides,lambda q,b:.16*np.cos(b*3+q*5),flat,u0=u0);N=soft(P_,N,Cn,sides,away);FG.put(HK,P_,F_,U*[.9,1.4]+rng.random(2),W if isinstance(W,str) else np.vstack([np.repeat(W,sides+1,0),W[:1],W[-1:]]),tone*(.80+.32*U[:,1:2]),N)
def hairw(C_):
    if k1:return 'head'
    y=C_[:,1];a,b=J['hair_1'][1],J['hair_2'][1];k=smooth(-y,-(a+.02),-(a-.06));l=smooth(-y,-(b+.05),-(b-.05));W=np.zeros((len(C_),len(B)));W[:,IX('head')]=1-k;W[:,IX('hair_1')]=k*(1-l);W[:,IX('hair_2')]=k*l;return W
# the hair is one combed cap over his skull, running from the brow to the nape, with loose locks laid along the same lines
HF=F0[(P.S[F0][:,:,1].min(1)>.66)&(np.abs(P.S[F0][:,:,0]).max(1)<.0745)];uq,iv=np.unique(HF,return_inverse=True);CV,CF=V[uq],iv.reshape(-1,3)
def finer(v,f):
    e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1);u,i=np.unique(e,axis=0,return_inverse=True);i=i.ravel()+len(v);n=len(f);a,b,c=i[:n],i[n:2*n],i[2*n:];return np.vstack([v,v[u].mean(1)]),np.concatenate([np.c_[f[:,0],a,c],np.c_[a,f[:,1],b],np.c_[c,b,f[:,2]],np.c_[a,b,c]])
CV,CF=finer(CV,CF);Hs=HI(CV);x_,y_,z_=np.abs(Hs[:,0]),Hs[:,1],Hs[:,2]
line=np.interp(x_,[0,.020,.036,.050,.062,.070,.078],[ey+.064,ey+.069,ey+.080,ey+.070,ey+.042,ey+.012,ey-.02])      # a widow's peak, high at the temples
front=np.minimum(y_-line,.05);ear=np.interp(y_,[.66,.71,.76,ey-.01,ey+.02,ey+.05],[-.02,-.014,-.006,.012,.045,.09])-z_;k=np.maximum(front,np.minimum(ear,y_-.695))
FP=np.array([0,.55,1.]);PO=np.array([0,ey+.035,.03]);ax_=n_(FP);q=Hs-PO;lon=np.arctan2(q[:,0],q@n_(np.array([0,1.,-.55])));lat=np.arccos(np.clip((q@ax_)/np.linalg.norm(q,axis=1),-1,1))
keep=(k[CF].max(1)>.0)&(k[CF].min(1)>-.006);CF=CF[keep];th=smooth(k,-.001,.016);wv=np.sin(lon*17+1.3*np.sin(lat*2.2)+.8*np.sin(lon*5));CN_=normals(CV,CF);CV=CV+CN_*((-.0012+(.0075 if k1 else .0095)*th+.0016*th*wv+.0006*th*np.sin(lon*41+lat*2))*1.)[:,None];uq,iv=np.unique(CF,return_inverse=True);CF=iv.reshape(-1,3);CV,lon,lat,wv,th=[a_[uq] for a_ in (CV,lon,lat,wv,th)]
FG.put(HK,CV,CF,np.c_[lon*1.9,lat*.55],FG.bone('head',len(CV)),HAIR*(.80+.18*wv+.12*th)[:,None]*(1.12 if k1 else 1.),normals(CV,CF));CAP=bvh(np.vstack([V[HF].reshape(-1,3),CV]),np.vstack([np.arange(len(HF)*3).reshape(-1,3),CF+len(HF)*3]))
rot=lambda a:n_(np.array([0,1.,-.55]))*np.cos(a)+np.array([1.,0,0])*np.sin(a)
def along(a,t0,t1,n,lift):      # a line on the cap from brow to nape
    o=[]
    for t in np.linspace(t0,t1,n):
        d=ax_*np.cos(t)+n_(rot(a)-ax_*(rot(a)@ax_))*np.sin(t);h=CAP.ray_cast(tuple(hd(PO+d*.3)),tuple(-d),1.)
        if h[0] is not None:o.append(np.array(h[0])+d*lift)
    return np.array(o)
for i in range(46):
    a=(i/45*2-1)*1.75+rng.normal()*.03;s0=1.02+.10*abs(a)+.35*rng.random();C_=along(a,s0,s0+rng.uniform(.7,1.2),9,.0006)
    if len(C_)>6 and HI(C_[0])[1]>ey+(.03 if abs(HI(C_[0])[0])>.06 else .055):n=len(C_);lock(C_,(.0052)*rng.uniform(.7,1.2)*np.interp(np.linspace(0,1,n),[0,.3,.7,1],[.2,1,.9,.06]),HAIR*rng.uniform(.85,1.35)*(1.2 if k1 and i%3==0 else 1),'head',sides=5,flat=.38,away=C_-hd(PO))
if not k1:      # and at the back it is long, and lies on his shoulders behind the collar
    for lay in range(2):
        for i in range(17):
            x=(i-8)/8*(1-.12*lay);a=abs(x);yt=hd([0,.760-.0+.020*a,0])[1];h=BODYT.ray_cast((x*.056*HEAD,yt,-.8),(0,0,1.),1.);h0=HEADT.ray_cast((x*.056*HEAD,yt,-.8),(0,0,1.),1.);z0=(h0[0] or h[0] or (0,0,J['head'][2]-.06))[2];p0=np.array([x*.056*HEAD,yt,z0+.004]);Lh=(.36-.05*a)*rng.uniform(.88,1.05);o=[];
            for t in np.linspace(0,1,12):
                y=yt-Lh*t;xx=x*(.056*HEAD+.035*smooth(t,.1,.7))+.004*np.sin(t*7+i*1.7);h=BODYT.ray_cast((xx,y,-.8),(0,0,1.),1.);zz=(h[0][2] if h[0] is not None else p0[2])-.012-.068*smooth(J['neck_01'][1]+.075-y,0,.07)-.006*lay;o.append([xx,y,min(zz,p0[2]+.0) if t<.25 else zz])
            o=nd.gaussian_filter1d(np.array(o),1.1,axis=0,mode='nearest');o[0]=p0;t=np.linspace(0,1,12);lock(o,.0150*rng.uniform(.8,1.15)*np.interp(t,[0,.12,.5,.85,1],[.55,1,1.,.62,.05]),HAIR*rng.uniform(.75,1.25),hairw(o),sides=6,flat=.5,u0=np.array([1.,0,0]))
def face(x,y):h=HEADT.ray_cast((x,y,.6),(0,0,-1),.6);return np.array(h[0]) if h[0] is not None else None
CH=hd([0,.705,.12]);mo=hd([0,.7475,.14])[1];BR=HAIR*(.95 if k1 else .9)
def tuft(p,no,d,L,r,tone,bone,n=5,lift=.0030,curl=0.):d=n_(d-no*(d@no));t=np.linspace(0,1,n);Cn=p-no*.0012+d*(L*t)[:,None]+no*(lift*np.sin(np.pi*np.minimum(t*1.1,1))+curl*t**2)[:,None];lock(Cn,r*np.interp(t,[0,.35,.75,1],[.7,1,.75,.06]),tone,bone,sides=4,flat=.6)
bl=.070 if k1 else .098      # the beard: one trim, pointed shape, with fine hair laid over it
top=face(0,mo-.0150*HEAD);cz=top[2];tip=np.array([0,CH[1]-bl,cz-.004]);t=np.linspace(0,1,15);yc=top[1]+.001-(top[1]-tip[1])*t;rx=np.interp(t,[0,.12,.30,.50,.72,.90,1],[.0140,.0290,.0278,.0212,.0128,.0052,.0008])*HEAD;zc=np.interp(t,[0,.15,.35,.6,1],[cz-.0095*HEAD,cz-.0125*HEAD,cz-.013*HEAD,cz-.009*HEAD,tip[2]]);rz=np.interp(t,[0,.12,.30,.50,.72,.90,1],[.0100,.0150,.0180,.0155,.0105,.0050,.0008])*HEAD
an=np.linspace(0,2*np.pi,33)
def goat(tt,b,o=0.):f=lambda c:np.interp(tt,t,c);w=1+.055*np.sin(b*9+1.4*np.sin(tt*4))+.03*np.sin(b*17+tt*3);return np.stack([(f(rx)*w+o)*np.sin(b),f(yc)+0*b,f(zc)+(f(rz)*w+o)*np.cos(b)],-1)
Gv=np.linspace(0,1,24);BG=np.stack([goat(np.full(33,q),an) for q in Gv]);BU=np.stack([np.tile(an/6.283*1.6,(24,1)),np.tile(Gv[:,None]*.55,(1,33))],-1);bf=np.array([[i*33+j,i*33+j+1,(i+1)*33+j+1,(i+1)*33+j] for i in range(23) for j in range(32)]);bf=np.vstack([bf[:,[0,1,2]],bf[:,[0,2,3]]]);bv=BG.reshape(-1,3);cen_=np.repeat(np.c_[0*Gv,np.interp(Gv,t,yc),np.interp(Gv,t,zc)],33,0);bf=orient_out(bv,bf,cen_) if 'orient_out' in globals() else bf;bn=normals(bv,bf)
if ((bv-cen_)*bn).sum()<0:bf=bf[:,::-1];bn=-bn
bn=bn.reshape(24,33,3);bn[:,0]=bn[:,-1]=n_(bn[:,0]+bn[:,-1]);bn=bn.reshape(-1,3);FG.put(HK,bv,bf,BU.reshape(-1,2),FG.bone('jaw',len(bv)),np.repeat(BR[None]*1.0,len(bv),0)*(.80+.25*np.sin(np.tile(an,24)*9)[:,None]*.5+.18*np.repeat(Gv,33)[:,None]),bn)
for i in range(46):
    b=rng.uniform(-1.9,1.9);t0=rng.uniform(.02,.62);t1=min(t0+rng.uniform(.28,.5),1.06);tt=np.linspace(t0,t1,7);C_=np.stack([goat(min(q,1.),b*(1-.12*m),.0004+.0016*m) for m,q in zip(np.linspace(0,1,7),tt)]);C_[:,1]-=np.maximum(tt-1,0)*.12;lock(C_,.0030*rng.uniform(.7,1.2)*np.array([.3,.9,1.,.95,.8,.5,.06]),BR*rng.uniform(.8,1.4),'jaw',sides=4,flat=.5,away=C_-np.stack([0*C_[:,1],C_[:,1]-.004,np.interp(-C_[:,1],-yc,zc)],1))
def strip_(pts,R,tone,bone,flat,lift):      # one smooth band of hair lying on his face
    o=[]
    for x,y in pts:
        p=face(x*HEAD,y)
        if p is not None:o.append(p)
    o=np.array(o);o=nd.gaussian_filter1d(o,1.0,axis=0,mode='nearest')+n_(np.stack([o[:,0]*6,0*o[:,0]+.1,0*o[:,0]+1],1))*lift;n=len(o);t=np.linspace(0,1,n);P_,F_,U,N=tube(o,np.interp(t,*R)*HEAD,10,lambda q,b:.07*np.cos(b*5+q*6),flat,u0=np.array([0,1.,0]));N=soft(P_,N,o,10,np.stack([o[:,0]*6,0*o[:,0]+.1,0*o[:,0]+1],1));FG.put(HK,P_,F_,U*[1.3,.5],bone,tone*(.92+.12*np.cos(U[:,:1]*6.283*3)),N)
for sg in (1,-1):
    up=.0074 if sg>0 else 0;tt=np.linspace(0,1,17)      # a neat moustache, one shape on each side, out and down into the beard
    mx=sg*np.interp(tt,[0,.25,.5,.68,.85,1],[.0012,.0125,.0260,.0342,.0330,.0235]);my=mo+(np.interp(tt,[0,.25,.5,.68,.85,1],[.0128,.0125,.0080,-.0010,-.0125,-.0225])+up*np.exp(-((tt-.6)/.25)**2))*HEAD
    strip_(np.c_[mx,my],([0,.12,.35,.6,.85,1],[.0028,.0050,.0054,.0044,.0048,.0060]),BR,'head',.36,.0004)
    for k in range(14):t0=rng.uniform(.0,.62);q=np.linspace(t0,t0+.26,6);j=rng.normal()*.0022*HEAD;strip_(np.c_[np.interp(q,tt,mx),np.interp(q,tt,my)+j-np.linspace(0,.0015,6)],([0,.4,1],[.0006,.0012,.0002]),BR*rng.uniform(.9,1.45),'head',.6,.0024)
    bx=sg*np.linspace(.0100,.0500,13);by=hd([0,1.,0])[1]*0+np.array([hd([0,ey+np.interp(q,[0,.35,.68,1],[.0112,.0150,.0180,.0118]),0])[1] for q in np.linspace(0,1,13)])      # brows, low over the eyes and lifting outward
    strip_(np.c_[bx,by],([0,.12,.4,.75,1],[.0020,.0044,.0046,.0032,.0004]),BR*.80,'head',.62,.0004)
    for k in range(34):      # short hairs standing over it, up at the nose and swept outward after
        t0=(k+.5)/34*.86;q=np.linspace(t0,min(t0+.17+.06*(k%3),1.02),5);up_=np.interp(t0,[0,.25,.6,1],[.0052,.0030,.0008,-.0010])*np.linspace(0,1,5);j=((k*.618)%1-.5)*.0050*np.interp(t0,[0,.5,1],[1,.9,.3]);strip_(np.c_[np.interp(q,np.linspace(0,1,13),bx),np.interp(q,np.linspace(0,1,13),by)+(j+up_)*HEAD],([0,.35,1],[.0005,.0010,.0001]),BR*rng.uniform(.85,1.5),'head',.7,.0030)
now('hair')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ash_more.py')).read())
clay.settle(FG,20,.16,.34,skip=('silk|eye',));FG.tex['cloth'].update(q=80,nq=80)
bd.footing(FG);FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
