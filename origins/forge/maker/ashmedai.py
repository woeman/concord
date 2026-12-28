# Ashmedai, king of the demons, as the Talmud has him (Gittin 68): a smiling guest in a fine robe who never lets anyone see his feet: python ashmedai.py STAR
# One star: stockings. Two: black wings, a cock's feet, the chain that held him. Three: a stolen crown, one wing on the earth and one in the sky, wine jars and mirrors turning about him.
import bpy,sys,os,time,json;sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from person import *;from skin import *;from gear import Surface,Smith,tidy;from robe import *;import bird as bd,clay;from scipy.spatial import cKDTree
from ash_shape import *
STAR=int(sys.argv[1]);T0=time.time();now=lambda s:print(s,round(time.time()-T0),flush=True);k1,k2,k3=[STAR==i for i in (1,2,3)];rng=np.random.default_rng(STAR)
U_='expression/units/caucasian/'
FACE={'nose/nose-hump-incr':.75,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.5,'nose/nose-point-down':.5,'nose/nose-width1-decr':.2,'eyebrows/eyebrows-trans-forward':.6,'eyebrows/eyebrows-angle-down':.7,'cheek/*-cheek-bones-incr':1.,'cheek/*-cheek-inner-decr':.6,'cheek/*-cheek-volume-decr':.7,'chin/chin-prominent-incr':.5,'chin/chin-height-incr':.35,'head/head-rectangular':.35,'head/head-age-incr':.35,
 'mouth/mouth-scale-horiz-incr':.8,'mouth/mouth-angles-up':.55,'mouth/mouth-laugh-lines-in':.25,'mouth/mouth-dimples-in':.5,U_+'mouth-corner-puller':1.15,U_+'eye-left-slit':.45,U_+'eye-right-slit':.45,U_+'eyebrows-left-extern-up':.8,U_+'eyebrows-right-extern-up':.35 if k1 else .8}
if not k1:FACE.update({'ears/*-ear-shape-pointed':1.6,'ears/*-ear-scale-vert-incr':.9,'ears/*-ear-wing-incr':.5})
P=Person(man(.55,.18,(.85,.15,0),FACE),head=HEAD,hand=1.36,foot=1.2,thick={'arm_*_01':.006,'arm_*_02':.006,'neck_01':.006});V=P.V;J=P.J
build_joints(P,STAR);B=P.B;IX=B.index;from move import Mover
M0=Mover(P);FG=Figure(f'a{STAR}',B,J);tg=FG.tag+'-';SM=Smith(FG,B,1.4)
F0=np.array(tri_([[c[0] for c in q] for q in P.F['body']]));ARM=P.W[:,[IX(b) for b in B if b.startswith(('arm','fist','index','thumb')) and 'collar' not in b]].sum(1);body=Surface(V,F0,P.W)
SKIN=G_(190,136,98) if k1 else G_(176,128,100);HAIR=G_(112,99,88) if k1 else G_(34,29,28);RED=G_(150,26,24);DEEP=G_(104,16,20);GOLD=G_(214,152,62);SATIN=G_(206,150,58);BRONZE=G_(176,120,58)
# ------------------------------------------------------------------ skin: only his face, throat and hands are ever seen
show=(V[:,1]>1.36)&(ARM<.35)&(np.abs(V[:,0])<.16)|((V[:,1]>1.18)&(V[:,2]>.05)&(np.abs(V[:,0])<.11)&(ARM<.05))|(np.abs(V[:,0])>.40)
skin(P,FG,FG.tag,dict(skin=SKIN,hair=HAIR,age=.34,dust=0.,bare=1.,stubble=1.15,beard=1.,iris=G_(150,86,20) if k1 else G_(230,150,30)),hide=~show,sizes=(1536,1536),out=(576,640));now('skin')
ey=P.eye[1];HEADT=bvh(V,F0[(P.S[F0][:,:,1].min(1)>.60)&(np.abs(P.S[F0][:,:,0]).max(1)<.074)]);BODYT=bvh(V,F0[(ARM[F0].max(1)<.35)])
# ------------------------------------------------------------------ the stuffs
def red(r,g):      # damask: a pomegranate net woven in the same red, shown only by its shine
    n=512;y,x=np.mgrid[:n,:n]/n;t=threads(n,n);q=0
    for ox,oy in ((0,0),(.5,.5)):
        dx=((x*2-ox+.5)%1-.5)*2;dy=((y*2-oy+.5)%1-.5)*2;rr=np.hypot(dx,dy);a=np.arctan2(dy,dx);q=np.maximum(q,smooth(.05-np.abs(rr-.62-.10*np.cos(6*a)),0,.03));q=np.maximum(q,smooth(.36*(.7+.3*np.cos(6*a))-rr,0,.04)*(1-smooth(.12-rr,0,.02)))
    return (.88+.055*q+.030*t+.03*g(2)+.05*g(24))[...,None]*np.array([1,.98,.97]),.55*t+nd.gaussian_filter(q,1.6)*.9+g(26)*3.0+.3*g(1.2)
clay.tile(tg+'cloth',FG.tex,red,rough=.62,bump=.24);FG.tex['cloth']=FG.tex.pop(tg+'cloth')
def satin(r,g):n=256;y,x=np.mgrid[:n,:n];s1=nd.gaussian_filter(r.normal(size=(n,n)),(40,1.0),mode='wrap');s1/=s1.std();return (.84+.06*s1+.05*g(20))[...,None]*np.array([1,.97,.90]),s1*.6+g(3)*.3
clay.tile(tg+'satin',FG.tex,satin,n=256,size=256,rough=.42,bump=.35);FG.tex['satin']=FG.tex.pop(tg+'satin')
def ground(H,h,w,fine=.05):r=np.random.default_rng(9);t=threads(h,w);nz=nd.gaussian_filter(r.normal(size=(h,w)),1.2,mode='wrap');nz/=nz.std();low=G_(118,56,22);k=smooth(H,.06,.42)[...,None];c=low*(1+.10*t)[...,None]*(1-k)+GOLD*(.66+.44*H+fine*nz+.05*np.sin(np.arange(w)*1.3))[...,None]*k;return c,H*5+.35*t+.25*nz
H=vine(1024,256);c,h=ground(H,256,1024);relief(tg+'trim',c,h,.42,FG.tex,'trim',rough=.44,metal=.25,size=1024,bumps=768)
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
C.border(G,W,N,'bottom',.095,bead=.0085,btone=.9,rep=4,lift=.008);C.border(G,W,N,'left',.078,bead=.0085,btone=.9,lift=.010);C.border(G,W,N,'right',.078,bead=.0085,btone=.9,lift=.010);C.border(G,W,N,'top',.045,bead=.010,btone=.95,lift=.009)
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
clay.tile(tg+'hair',FG.tex,lambda r,g:(lambda s1,s2:(np.clip(.66+.20*s1+.14*s2,.12,1.1)[...,None]*np.array([1,.985,.97]),s1+s2*2))(*(lambda a,b:(a/a.std(),b/b.std()))(nd.gaussian_filter(r.normal(size=(256,256)),(50,.9),mode='wrap'),nd.gaussian_filter(r.normal(size=(256,256)),(60,4),mode='wrap'))),n=256,size=256,rough=.74,bump=.7);FG.tex['headhair']=FG.tex.pop(tg+'hair')
def lock(Cn,R,tone,W,sides=6,flat=.6,u0=None):P_,F_,U,N=tube(np.asarray(Cn),np.asarray(R),sides,lambda q,b:.20*np.cos(b*3+q*5),flat,u0=u0);FG.put('silk|headhair',P_,F_,U*[.9,1.4]+rng.random(2),W if isinstance(W,str) else np.vstack([np.repeat(W,sides+1,0),W[:1],W[-1:]]),tone*(.70+.5*U[:,1:2]),N)
def hairw(C_):
    if k1:return 'head'
    y=C_[:,1];a,b=J['hair_1'][1],J['hair_2'][1];k=smooth(-y,-(a+.02),-(a-.06));l=smooth(-y,-(b+.05),-(b-.05));W=np.zeros((len(C_),len(B)));W[:,IX('head')]=1-k;W[:,IX('hair_1')]=k*(1-l);W[:,IX('hair_2')]=k*l;return W
def comb(p,v,n,L,lift,tone,r,pull=.28):      # one lock laid along his skull, back and down
    p=np.array(p,float);v=n_(np.array(v,float));o=[];st=L/n;low=J['neck_01'][1]+.02
    for i in range(n+1):
        q=HEADT.find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);free=p[1]<low-.02
        if not free:p=c+no*lift*(1 if i else .2)
        else:
            q=BODYT.find_nearest(tuple(p));c,no=np.array(q[0]),np.array(q[1]);s=(p-c)@no;p=p+no*max(0,.058-s)
        o.append(p.copy());g=np.array([-.9*p[0] if free else 0,-1.,-.9 if p[2]>-.10 else -.1]) if p[2]<J['head'][2]-.05 or free else np.array([0,.0,-1.]);v=n_(v*(1-pull)+g*pull);v=n_(v-no*(v@no)) if not free else v;p=p+v*st
    o=nd.gaussian_filter1d(np.array(o),.8,axis=0,mode='nearest');t=np.linspace(0,1,len(o));R=r*np.interp(t,[0,.10,.25,.6,.88,1],[.12,.6,1.,1,.75,.10]);lock(o,R,tone,hairw(o),sides=5,flat=.55)
hd=P.hd;LN=.30 if k1 else .62;nst=27
for lay in range(4):
    for i in range(nst+lay%2):
        x=(i-(nst-1+lay%2)/2)/((nst-1)/2);x=np.clip(x,-1,1);a=abs(x);sx=np.sign(x)
        px=.066*np.sin(a*np.pi/2)**.9*sx;py=ey+np.interp(a,[0,.45,.7,.88,1],[.062,.070,.055,.036,.020])+lay*.003;pz=np.interp(a,[0,.45,.75,1],[.132,.118,.082,.048])-lay*.022-.012*rng.random()
        comb(hd([px,py,pz]),[sx*.25*a,.55*(1-a),-1],10 if k1 else 13,LN*rng.uniform(.85,1.05)*(1-.12*lay)*(1-.15*a),.003+(.0035 if k1 else .0045)*lay+.004*rng.random(),HAIR*rng.uniform(.75,1.5)*(1.25 if i%4==1 and k1 else 1),(.0088 if k1 else .0095)*rng.uniform(.75,1.25))
def face(x,y):h=HEADT.ray_cast((x,y,.6),(0,0,-1),.6);return np.array(h[0]) if h[0] is not None else None
CH=hd([0,.705,.12]);mo=hd([0,.7475,.14])[1];BR=HAIR*(1.15 if k1 else 1.1)
def tuft(p,no,d,L,r,tone,bone,n=5,lift=.0030,curl=0.):d=n_(d-no*(d@no));t=np.linspace(0,1,n);Cn=p-no*.0015+d*(L*t)[:,None]+no*(lift*np.sin(np.pi*np.minimum(t*1.1,1))+curl*t**2)[:,None];lock(Cn,r*np.interp(t,[0,.35,.75,1],[.7,1,.75,.06]),tone,bone,sides=4,flat=.6)
bl=.085 if k1 else .115
for i in range(44):      # the beard: from under his lip to one point
    a=i*2.4;q=np.sqrt((i+.5)/44);x,yy=.029*q*np.cos(a),.021*q*np.sin(a);p=face(x*HEAD,mo-.036*HEAD+yy*HEAD)
    if p is None:continue
    tip=np.array([x*.30*HEAD+rng.normal()*.004,CH[1]-(bl-.02+.030*rng.random())*(1-.45*q),p[2]+.012-.022*q]);mid=p*.5+tip*.5+[x*.35,0,.012];lock(bez([p-[0,-.004,.005],mid,tip],7),.0078*np.array([.7,1.,1.05,.95,.8,.5,.06]),BR*rng.uniform(.7,1.6),'jaw',sides=5)
for sg in (1,-1):
    for k in range(16):      # moustache, thin, following his lip down into the beard
        t=k/15;x_=.003+.033*t;y_=.0110-.004*t-.016*t**3+rng.normal()*.0012;p=face(sg*x_*HEAD,mo+y_*HEAD);p2=face(sg*(x_+.002)*HEAD,mo+y_*HEAD)
        if p is None or p2 is None:continue
        no=n_(np.array([sg*.9*t,.1,1.]));tuft(p,no,np.array([sg*(1-.55*t),-.35-.9*t,0]),.021*rng.uniform(.8,1.15),.0036,BR*rng.uniform(.75,1.5),'head',lift=.0036)
    for k in range(9):      # corners of the mouth
        p=face(sg*(.0355+rng.normal()*.0018)*HEAD,mo-(.004+.0032*k)*HEAD)
        if p is not None:tuft(p,n_(np.array([sg*.7,-.1,1.])),np.array([-sg*.25,-1,.1]),.022,.0038,BR*rng.uniform(.75,1.4),'jaw')
    for k in range(66):      # and short along the jaw, up to the ear
        t=(k+rng.random())/66;w_=rng.uniform(-1,1);c=bez([[.0735,ey-.010,.040],[.071,ey-.048,.050],[.058,ey-.078,.078],[.034,ey-.100,.108]],21)[int(t*20)];h=HEADT.find_nearest(tuple(hd([sg*c[0],c[1]+w_*(.004+.012*t),c[2]+w_*.007*(1-t)])));p=np.array(h[0]);no=np.array(h[1]);tuft(p,no,np.array([-sg*.3*t,-1,.25+.7*t]),rng.uniform(.018,.026)*(1+.4*t),.0036,BR*rng.uniform(.7,1.4),'head' if t<.45 else 'jaw',lift=.0026)
    for k in range(17):      # brows, drawn down to the nose and swept up like wings
        t=k/16;x_=.010+.044*t;y_=ey+(.0155 if k1 else .0135)+.0135*t-.012*t**3+rng.normal()*.0009;p=face(sg*x_*HEAD,hd([0,y_,0])[1])
        if p is not None:tuft(p,n_(np.array([sg*.5*t,.25,1.])),np.array([sg*(.75+.4*t),.75-.95*t,0]),.0165*(1.1-.35*t),.0034,BR*.8*rng.uniform(.8,1.2),'head',lift=.0024)
now('hair')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ash_more.py')).read())
clay.settle(FG,20,.16,.34,skip=('silk|eye',));FG.tex['cloth'].update(q=80,nq=80)
bd.footing(FG);FG.out();json.dump(dict(up=P.UP,order=P.B,hands={k:{a:list(map(float,b)) for a,b in v.items()} for k,v in M0.hand.items()}),open(FG.tag+'-bones.json','w'));now('done')
